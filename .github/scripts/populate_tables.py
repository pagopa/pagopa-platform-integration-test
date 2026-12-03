import os
import json
import sys
from pathlib import Path
import argparse
import requests
from datetime import datetime, timedelta

from dynaconf import Dynaconf

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from src.models.test_models import Test_suites, Test_runs, Test_executions
from src.utility.constants  import GITHUB_ROOT, SUMMARY_FILE_PATH, TEST_CASES_PATH, NRT_SUITES_FILE, ALLURE_BASE_URL
from src.conf.configuration import load_configurations

# the location of the allure results when we execute the tests with the TAS
ALLURE_RESULT_PATH = "allure-results"

# Seconds to wait for the QA Hub when looking up a product version.
REQUEST_TIMEOUT_SECONDS = 30

# Version stored on a suite when the product version cannot be determined and no suite exists yet.
UNKNOWN_SUITE_VERSION = "unknown"


def get_gha_run_url() -> str | None:
    """Return the URL of the GitHub Actions run executing this script, if available.

    Reusable workflows share the run of their caller, so for the TAS workflow this is the
    run that executed the tests. Returns None outside GitHub Actions (for example locally)
    or when any of the GitHub variables is missing.
    """
    server = os.environ.get("GITHUB_SERVER_URL")
    repository = os.environ.get("GITHUB_REPOSITORY")
    run_id = os.environ.get("GITHUB_RUN_ID")
    if not (server and repository and run_id):
        return None
    return f"{server}/{repository}/actions/runs/{run_id}"


def calculate_total_failures(test_run: Test_runs) -> int:
    """
    Calculate the total number of failed scenarios for a given test run.

    Args:
        test_run (Test_runs): The test run object.

    Returns:
        int: The total number of failed, broken, and skipped scenarios.
    """
    return (test_run.failed_scenario or 0) + (test_run.broken_scenario or 0) + (test_run.skipped_scenario or 0)


def populate_test_run(test_run: Test_runs, summary_path: str, version: str | None, test_object: str, allure_subfolder: str | None) -> Test_runs:
    '''
    Populate statistics and report links, requiring the test object for QG URLs.

    Args:
        test_run (Test_runs): The test run object to populate.
        summary_path (str): The path to the summary.json file.
        test_object (str): Suite name; required for QG, whose history is grouped by suite.

    Returns:
        The populated test_run object.
    '''
    if test_run.test_origin == "QG" and not test_object:
        raise ValueError("QG report links require a test object")
    with open(summary_path, 'r', encoding="utf-8") as f:
        summary_data = json.load(f)
        statistics = summary_data.get("statistic") or {}
        if isinstance(statistics, list):
            statistics = statistics[0] if statistics else {}
        time_data = summary_data.get("time") or {}
        if isinstance(time_data, list):
            time_data = time_data[0] if time_data else {}
        summary_data["time"] = time_data
        test_run.scenario_qty = statistics.get("total", 0)
        test_run.passed_scenario = statistics.get("passed", 0)
        test_run.failed_scenario = statistics.get("failed", 0)
        test_run.broken_scenario = statistics.get("broken", 0)
        test_run.skipped_scenario = statistics.get("skipped", 0)
        test_run.timestamp_start = datetime.fromtimestamp((time_data.get('start') or 0)/1000.0).isoformat()
        test_run.timestamp_end = datetime.fromtimestamp((time_data.get('stop') or 0)/1000.0).isoformat()
        test_run.duration_ms = time_data.get('duration') or 0
        if version is not None:
            test_run.test_version = str(version)

        subfolder = ""
        if test_run.test_origin == "QG":
            subfolder = f"QG/{test_object}"
        elif test_run.test_origin == "TAS":
            subfolder = f"TAS/{test_object}"
        elif allure_subfolder is not None:
            subfolder = allure_subfolder
        if subfolder != "":
            allure_start = datetime.fromtimestamp((time_data.get('start') or 0) / 1000.0).strftime("%Y-%m-%d_%H:%M:%S")
            test_run.allure_url = f"{ALLURE_BASE_URL}{subfolder}/{allure_start}/index.html"
        
        test_run.total_failures = calculate_total_failures(test_run)
        if test_run.total_failures == 0:
            test_run.revision_result = "OK"
            test_run.revisioned = True
            test_run.revision_date = datetime.now().isoformat()
            test_run.revisioned_by = "SYSTEM"
        else:
             test_run.revision_result = "PENDING"

    return test_run

def populate_test_executions(test_cases_dir: str, allure_url:str) -> list[Test_executions]:
    '''
    Populate a list of Test_executions objects based on the data found in the test cases directory.

    Args:
        test_cases_dir (str): The path to the directory containing test case result folders.
    Returns:
        A list of populated Test_executions objects.
    '''
    test_executions = []
    for scenario in os.listdir(test_cases_dir):
        with open(os.path.join(test_cases_dir, scenario), 'r', encoding="utf-8") as f:  
            test_execution_data = json.load(f)
            test_execution = Test_executions()
            test_execution.allure_id = test_execution_data.get("uid", "")
            test_execution.scenario_name = test_execution_data.get("name", "")
            test_execution.allure_report = test_execution_data
            test_execution.duration_ms = test_execution_data.get("time", {}).get("duration",0)
            test_execution.status = test_execution_data.get("status", "").upper()
            test_execution.error_message = test_execution_data.get("statusMessage", "")
            test_execution.allure_url = f"{allure_url}#suites/{test_execution_data.get('historyId', '')}/{test_execution_data.get('uid', '')}/"
            test_executions.append(test_execution) 
    return test_executions

def populate_test_suite(config: Dynaconf, test_suite: Test_suites = None) -> Test_suites:
    '''
    Populate a Test_suites object based on the mapped configurations values

    Args:
        suite_dir (str): The path to the directory containing the test suite data, used to obtain the suite name.
        config (Dynaconf): The configuration object.

    Returns:
        A populated Test_suites object.
    '''
    # Assuming the suite_dir name is the test_object name
    if not test_suite.test_type:
        test_suite.test_type = config.get(test_suite.test_object, {}).get("test_type", None)
    # Owner team can be set based on some logic or configuration
    test_suite.owner_team = config.get(test_suite.test_object, {}).get("owner_team", None)
    return test_suite


def find_nrt_suite(dir_name: str, suites: dict) -> dict | None:
    '''
    Resolve the NRT suite definition for an artifact directory.

    Supports both the legacy processed reports layout (artifacts/<suite id>) and the
    NRT per-suite artifacts layout (artifacts/<report_artifact>, e.g. allure-report-wisp).
    '''
    for suite in suites.get('suites', []):
        if dir_name in (suite.get('report_artifact'), suite.get('id')):
            return suite
    return None


def find_test_cases_dir(run_dir: str) -> str | None:
    '''
    Return the directory with the per-scenario result files of an artifact, or None if absent.

    Prefers the processed TEST_CASES_PATH layout and falls back to the raw ALLURE_RESULT_PATH.
    '''
    for candidate in (TEST_CASES_PATH, ALLURE_RESULT_PATH):
        path = os.path.join(run_dir, candidate)
        if os.path.isdir(path):
            return path
    return None


def get_test_type_from_behave_path(behave_path: str | None) -> str | None:
    # behave_path has the form src/<test_type>/<suite>, e.g. src/integration/wisp
    if not behave_path:
        return None
    parts = Path(behave_path).parts
    return parts[1] if len(parts) > 2 and parts[0] == 'src' else None


def get_latest_saved_suite_version(
    test_object: str,
    config: Dynaconf,
    test_object_version: str | None = None,
    test_type: str | None = None,
) -> Test_suites | None:
    """Retrieve a saved suite of a test object from the QA HUB API.

    Without filters the QA HUB returns the latest suite (ordered by version string). With
    ``test_object_version`` and/or ``test_type`` it returns the exact matching suite, so callers can
    check whether a given product version is already saved.

    Returns None when no suite matches (404); raises for any other unexpected response.
    """
    api = config.get("qa_hub_apis", None).get("latest_suite_version", None)
    params = {"test_object": test_object}
    if test_object_version is not None:
        params["test_object_version"] = test_object_version
    if test_type is not None:
        params["test_type"] = test_type
    try:
        test_suite = requests.request(
            method=api.get("method"),
            url=api.get("url"),
            params=params
        )
    except (requests.exceptions.RequestException, requests.exceptions.HTTPError) as e:
        raise Exception(f"Failed to retrieve latest suite version for test_object: {test_object}. Error: {str(e)}")

    if test_suite.status_code == 404:
        return None
    if test_suite.status_code != 200:
        raise Exception(f"Failed to retrieve latest suite version for test_object: {test_object}. Response: {test_suite.status_code}: {test_suite.text}")
    return Test_suites(**test_suite.json())

def save_test_suite(test_suite: Test_suites, config: Dynaconf):
    api = config.get("qa_hub_apis", None).get("save_test_suite", None)
    test_suite.id = ''
    try:
        test_suite_out = requests.request(
            method=api.get("method"),
            url=api.get("url"),
            headers={"Ocp-Apim-Subscription-Key": api.get("api_key", "")},
            json=test_suite.__dict__
        )
        if test_suite_out.status_code != 200:
            raise Exception(f"Failed to save test suite for test_object: {test_suite.test_object}. Response: {test_suite_out.status_code}: {test_suite_out.text}")

    except (requests.exceptions.RequestException, requests.exceptions.HTTPError) as e:
        raise Exception(f"Failed to save test suite for test_object: {test_suite.test_object}. Error: {str(e)}")
    
    return Test_suites(**test_suite_out.json())

def save_test_runs(test_run: Test_runs,  config: Dynaconf):
    """Save a test run with datetime fields serialized as ISO 8601 strings."""
    api = config.get("qa_hub_apis", None).get("save_test_runs", None)
    test_run.id = ''    
    test_run.suite_id = str(test_run.suite_id)
    try:
        test_run_out = requests.request(
            method=api.get("method"),
            url=api.get("url"),
            headers={"Ocp-Apim-Subscription-Key": api.get("api_key", "")},
            json=test_run.__dict__
        )
        if test_run_out.status_code != 200:
            raise Exception(f"Failed to save test run for test_run: {test_run}. Response: {test_run_out.status_code}: {test_run_out.text}")

    except (requests.exceptions.RequestException, requests.exceptions.HTTPError) as e:
        raise Exception(f"Failed to save test run for test_run: {test_run}. Error: {str(e)}")

    return Test_runs(**test_run_out.json())

def save_test_executions(test_executions: list[Test_executions],  config: Dynaconf):
    api = config.get("qa_hub_apis", None).get("save_test_executions", None)
    [setattr(te, 'id', '') for te in test_executions]
    try:
        test_executions_out = requests.request(
            method=api.get("method"),
            url=api.get("url"),
            headers={"Ocp-Apim-Subscription-Key": api.get("api_key", "")},
            json=[te.__dict__ for te in test_executions]
        )
        if test_executions_out.status_code != 200:
            raise Exception(f"Failed to save test executions. Response: {test_executions_out.status_code}: {test_executions_out.text}")

    except (requests.exceptions.RequestException, requests.exceptions.HTTPError) as e:
        raise Exception(f"Failed to save test executions. Error: {str(e)}")

    return [Test_executions(**te) for te in test_executions_out.json()]


def normalize_product_version(raw: str) -> str:
    """Trim a version string and strip a leading ``Release `` and a leading ``v``/``V``."""
    value = raw.strip()
    if value.startswith("Release "):
        value = value[len("Release "):].strip()
    if value[:1] in ("v", "V"):
        value = value[1:]
    return value


def get_current_product_version(product_key: str | None, env: str, config: Dynaconf) -> str | None:
    """Return the version of a product in an environment, as stored by the QA HUB status page.

    The QA HUB keeps the last good version of each application per environment, so a recent read
    failure still yields the last known version. Returns None (never a default version) when the
    product has no key, is not cataloged, or the HUB cannot provide a version: the caller decides
    how to handle an unknown version. A missing endpoint configuration raises ValueError.
    """
    api = config.get("qa_hub_apis", None).get("product_version", None)
    if not api:
        raise ValueError("Missing 'qa_hub_apis.product_version' configuration")
    if not product_key:
        print("[WARNING][get_current_product_version] No product_key for this suite: product version unknown.")
        return None

    try:
        response = requests.request(
            method=api.get("method"),
            url=api.get("url"),
            headers={"Ocp-Apim-Subscription-Key": api.get("api_key", "")},
            params={"product_key": product_key, "env": str(env).upper()},
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
    except requests.exceptions.RequestException as e:
        print(f"[WARNING][get_current_product_version] QA HUB unreachable for product_key {product_key}: {type(e).__name__}. Product version unknown.")
        return None

    if response.status_code != 200:
        print(f"[WARNING][get_current_product_version] No version for product_key {product_key} in {env}. Response: {response.status_code}: {response.text}. Product version unknown.")
        return None

    body = response.json()
    version = body.get("version") if isinstance(body, dict) else None
    if not isinstance(version, str) or not normalize_product_version(version):
        print(f"[WARNING][get_current_product_version] The QA HUB has no version for product_key {product_key} in {env}. Product version unknown.")
        return None
    if body.get("read_status") != "OK":
        print(f"[WARNING][get_current_product_version] Last read for product_key {product_key} in {env} was {body.get('read_status')}; using the last known version.")
    return normalize_product_version(version)


def ensure_suite_version(test_suite: Test_suites, current_version: str | None, config: Dynaconf) -> Test_suites:
    """Return the saved suite a run must be attached to, creating it when needed.

    With a known product version the suite is looked up exactly by (test object, type, version) and
    created only if that version was never saved; this also handles rollbacks. With an unknown
    version the latest saved suite is reused, or a placeholder suite is created if there is none.
    """
    if current_version is None:
        latest = get_latest_saved_suite_version(test_suite.test_object, config)
        if latest is not None:
            print(f"[WARNING][ensure_suite_version] Product version unknown for {test_suite.test_object}: reusing the latest saved suite version {latest.test_object_version}.")
            return latest
        print(f"[WARNING][ensure_suite_version] Product version unknown for {test_suite.test_object} and no suite saved yet: creating suite version '{UNKNOWN_SUITE_VERSION}'.")
        current_version = UNKNOWN_SUITE_VERSION
    else:
        existing = get_latest_saved_suite_version(
            test_suite.test_object, config, current_version, test_suite.test_type or None
        )
        if existing is not None:
            return existing

    print(f"[INFO][ensure_suite_version] Creating suite version {current_version} for test_object {test_suite.test_object}.")
    test_suite.test_object_version = current_version
    return save_test_suite(test_suite, config)


def main():
    """Persist suite artifacts with report links matching their publication origin.

    The tested environment (--env) is only recorded on the run: the QA HUB that receives the data is
    chosen by --hub-env (UAT by default), so dev and uat runs end up on the same HUB.
    """
    parser = argparse.ArgumentParser(description='Populate tables with test run data.')
    parser.add_argument('--run-type', '-t', default='CRON', help='Type of run (CRON, MANUAL, CI_PIPELINE)')
    parser.add_argument('--env', '-e', default='DEV', help='ENV of the test run (DEV, UAT, PROD)')
    parser.add_argument('--hub-env', default='UAT', help='ENV of the QA HUB receiving the data, regardless of the tested --env (default: UAT)')
    parser.add_argument('--suite', '-s',  help='Suite being tested')
    parser.add_argument('--test_type', '-tt',  help='Type of the suite being tested (integration, e2e, ecc...)')
    parser.add_argument('--origin', '-o', default='NRT', help='Origin of the test run (NRT, TAS, etc.)')

    args = parser.parse_args()


    processed_dir = "artifacts"
    if not os.path.isdir(processed_dir) or os.listdir(processed_dir) == []:
        print(f"[INFO][main] No processed reports found in {processed_dir}. Exiting.")
        return
      
    print(f"[INFO][main] Found processed reports in {processed_dir}.")

    # TARGET_ENV selects the config file holding the QA HUB endpoints: it must follow the HUB, not the tested env.
    os.environ['TARGET_ENV'] = args.hub_env.lower()

    full_config = load_configurations(GITHUB_ROOT)
    with open(NRT_SUITES_FILE, 'r') as f:
        suites = json.load(f)

    failed_artifacts = []
    for dir in sorted(os.listdir(processed_dir)):

        if args.suite and args.test_type and (dir != f"{args.suite}-{args.test_type}"):
            continue
            
        run_dir = os.path.join(processed_dir, dir)
        if os.path.isdir(run_dir):
            test_run = Test_runs()
            test_suite = Test_suites()
            test_executions = list()

            test_run.env = str(args.env).upper()
            test_run.trigger_type = str(args.run_type).upper()
            test_run.test_origin = str(args.origin).upper()
            test_run.gha_run_url = get_gha_run_url()


            nrt_suite = find_nrt_suite(dir, suites)

            if args.suite:
                test_suite.test_type = args.test_type
                test_suite.test_object = args.suite
            elif nrt_suite is not None:
                test_suite.test_object = nrt_suite.get('id')
            else:
                test_suite.test_object = str(dir)
            print(f"[INFO][main] Processing artifact directory {dir} as test_object {test_suite.test_object}.")

            # Validate the artifact before any API call so an incomplete one never leaves partial records.
            summary_path = os.path.join(run_dir, SUMMARY_FILE_PATH)
            test_cases_dir = find_test_cases_dir(run_dir)
            if not os.path.isfile(summary_path) or test_cases_dir is None:
                print(f"[ERROR][main] Incomplete artifact {dir}: summary found={os.path.isfile(summary_path)}, "
                      f"test cases directory found={test_cases_dir is not None}. Nothing saved for it; skipping.")
                failed_artifacts.append(dir)
                continue


            # Resolve the suite definition: type and owner come from the configuration, the type falls
            # back to the behave path of the NRT suite.
            nrt_definition = nrt_suite or find_nrt_suite(test_suite.test_object.lower(), suites)
            test_suite = populate_test_suite(full_config, test_suite)
            if not test_suite.test_type and nrt_suite is not None:
                test_suite.test_type = get_test_type_from_behave_path(nrt_suite.get('behave_path'))

            # The product version comes from the QA HUB status page (last version read per environment).
            product_key = (nrt_definition or {}).get('product_key')
            current_product_version = get_current_product_version(product_key, args.env, full_config)
            latest_suite_version_obj = ensure_suite_version(test_suite, current_product_version, full_config)

            # Populate the test run object based on the summary.json file 
            test_run.suite_id = latest_suite_version_obj.id
            test_version = (nrt_definition or {}).get('version')
            test_run = populate_test_run(test_run, summary_path, test_version, test_suite.test_object, nrt_suite.get('allure_subfolder') if nrt_suite else None)
            # Populating test executions based on the test cases JSON files
            test_executions = populate_test_executions(test_cases_dir, test_run.allure_url)

            # Save the newly created test run in the database and get the generated ID to associate with test executions
            test_run = save_test_runs(test_run, full_config)
            print(f"[INFO][main] Saved new test run for test_object {latest_suite_version_obj.test_object} with run ID {test_run.id}")
            for te in test_executions:
                te.run_id = test_run.id
            # Save all the test executions in the database
            test_executions = save_test_executions(test_executions, full_config)
            print(f"[INFO][main] Saved all new test executions for test_object {latest_suite_version_obj.test_object} for run ID {test_run.id}")
          
    if failed_artifacts:
        raise RuntimeError(f"Skipped incomplete artifacts (nothing saved for them): {', '.join(failed_artifacts)}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"[ERROR][populate_tables] {str(e)}")
        raise
    