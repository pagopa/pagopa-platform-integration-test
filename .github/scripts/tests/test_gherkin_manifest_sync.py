"""Unit tests for gherkin_manifest_sync.py: ids, discovery, reconciliation, validation and CLI."""
from __future__ import annotations

import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

import pytest
import yaml

SCRIPT = Path(__file__).resolve().parents[1] / "gherkin_manifest_sync.py"
REPO_ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ".github/gherkin-manifest.yml"
REGISTRY = ".github/nrt-suites.json"


@pytest.fixture(scope="module")
def sync():
    """Load gherkin_manifest_sync.py as a module without running its main()."""
    spec = importlib.util.spec_from_file_location("gherkin_manifest_sync", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["gherkin_manifest_sync"] = module
    spec.loader.exec_module(module)
    return module


def write(path: Path, text: str) -> Path:
    """Create a UTF-8 file with the given text, creating its parent folders first."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def feature(tag: str | None = None, keyword: str = "Funzionalità:", code: str | None = None) -> str:
    """Return a minimal feature file with a QA Hub header and an optional first tag."""
    if code is None:
        code = tag if tag and re.fullmatch(r"FEAT_(?!000)[0-9]{3}_[A-Za-z][A-Za-z0-9]{1,19}", tag) else "FEAT_001_Test"
    head = f"@{tag}\n" if tag else ""
    return f"# qa-hub: {code}\n# language: it\n{head}{keyword} Esempio\n\n  Scenario: uno\n    Given qualcosa\n"


def write_registry(repo: Path, entries: list[dict]) -> None:
    """Write the NRT registry with the given suite entries."""
    write(repo / REGISTRY, json.dumps({"suites": entries}))


def base_repo(repo: Path) -> Path:
    """Create a repository with one registered checkout suite and one feature."""
    write(repo / "src/e2e/checkout/features/login.feature", feature("FEAT_001_Checkout"))
    write_registry(repo, [{"id": "checkout", "label": "Checkout E2E", "behave_path": "src/e2e/checkout"}])
    return repo


def run_sync(sync, repo: Path, *extra: str) -> int:
    """Run the command-line entry point against repo and return its exit code."""
    return sync.main(["--repo-root", str(repo), *extra])


def read_manifest(repo: Path) -> dict:
    """Parse the manifest written in repo with the standard YAML loader."""
    return yaml.safe_load((repo / MANIFEST).read_text(encoding="utf-8"))


def edit_manifest(repo: Path, mutate) -> None:
    """Load the manifest, apply mutate to it and write it back as test setup."""
    data = read_manifest(repo)
    mutate(data)
    write(repo / MANIFEST, yaml.safe_dump(data, allow_unicode=True, sort_keys=False))


def suite_by_id(manifest: dict, suite_id: str) -> dict:
    """Return the suite with the given id from a parsed manifest."""
    return next(suite for suite in manifest["suites"] if suite["id"] == suite_id)


# ---------------------------------------------------------------- feature id resolution


def test_header_id_is_authoritative_over_feature_tags(sync, tmp_path):
    """The QA Hub header supplies the id even when the feature tag differs."""
    path = write(tmp_path / "a.feature", "# qa-hub: FEAT_001_Checkout\n@OLD_ID\nFunzionalità: x\n")
    assert sync._feature_id_from_file(path) == "FEAT_001_Checkout"


@pytest.mark.parametrize("keyword", ["Feature:", "Funzionalita:", "funzionalità :"])
def test_header_id_does_not_depend_on_the_feature_keyword(sync, tmp_path, keyword):
    """The QA Hub id is read from the header regardless of the Gherkin language."""
    path = write(tmp_path / "a.feature", f"# qa-hub: FEAT_001_Test\n{keyword} x\n")
    assert sync._feature_id_from_file(path) == "FEAT_001_Test"


def test_header_id_reads_file_with_byte_order_mark(sync, tmp_path):
    """A UTF-8 byte order mark at the start of the file does not hide the header."""
    path = tmp_path / "a.feature"
    path.write_bytes(b"\xef\xbb\xbf# qa-hub: FEAT_001_Test\nFeature: x\n")
    assert sync._feature_id_from_file(path) == "FEAT_001_Test"


@pytest.mark.parametrize(
    "header",
    ["# qa-hub: FEAT_000_Test", "# qa-hub: FEAT_01_Test", "# qa-hub: FEAT_001_A"],
)
def test_invalid_header_is_rejected_instead_of_falling_back(sync, tmp_path, header):
    """A malformed QA Hub header is an error rather than a legacy-ID fallback."""
    path = write(tmp_path / "a.feature", f"{header}\n@VALID_TAG\nFeature: x\n")
    with pytest.raises(sync.ManifestError, match="first line must be"):
        sync._feature_id_from_file(path)


def test_legacy_feature_tag_is_used_when_header_is_absent(sync, tmp_path):
    """A headerless feature keeps its first feature-level tag as its manifest id."""
    path = write(tmp_path / "a.feature", "@LegacyFeature_007\nFunzionalità: x\n")
    assert sync._feature_id_from_file(path) == "LegacyFeature_007"


def test_non_identity_feature_tags_do_not_replace_the_filename_fallback(sync, tmp_path):
    """Descriptive labels without an identity progressive leave the filename as the id."""
    path = write(tmp_path / "citizen_buys_ebollo.feature", "@eBollo\nFeature: purchase\n")
    assert sync._feature_id_from_file(path) == "citizen_buys_ebollo"


def test_scenario_tags_are_not_used_without_a_feature_keyword(sync, tmp_path):
    """Tags on a malformed file are not mistaken for feature-level legacy identity."""
    path = write(tmp_path / "malformed.feature", "@LegacyFeature_007\nScenario: x\n")
    assert sync._feature_id_from_file(path) == "malformed"


def test_legacy_filename_is_used_when_header_and_feature_tags_are_absent(sync, tmp_path):
    """A headerless feature without tags uses a safe form of its filename as its id."""
    path = write(tmp_path / "Feature name.feature", "# language: it\nFunzionalità: x\n")
    assert sync._feature_id_from_file(path) == "Feature_name"


def test_qa_hub_header_must_be_first_and_unique(sync, tmp_path):
    """A misplaced or repeated QA Hub header is rejected rather than ignored."""
    path = write(tmp_path / "a.feature", "# language: it\n# qa-hub: FEAT_001_Test\nFeature: x\n")
    with pytest.raises(sync.ManifestError, match="must appear once on the first line"):
        sync._feature_id_from_file(path)


# ---------------------------------------------------------------- discovery


def test_discovery_keeps_only_files_below_the_suite_features_folder(sync, tmp_path):
    """Only files in the suite-root features folder are found; nested and ignored paths behave consistently."""
    base = tmp_path / "src/integration/wisp"
    write(base / "features/a.feature", feature())
    write(base / "features/sub/b/c.feature", feature())
    write(base / "feature/single.feature", feature())
    write(base / "other/d.feature", feature())
    write(base / "other/features/ignored.feature", feature())
    write(base / "features/.hidden/e.feature", feature())
    write(base / "features/__pycache__/f.feature", feature())
    suites = sync.discover_suites(tmp_path)
    assert [(suite.root, suite.feature_paths) for suite in suites] == [
        ("src/integration/wisp", ("features/a.feature", "features/sub/b/c.feature"))
    ]


def test_discovery_ignores_unknown_types_and_folders_without_features(sync, tmp_path):
    """Only api, integration and e2e folders are scanned, and a folder with no feature is not a suite."""
    write(tmp_path / "src/other/x/features/a.feature", feature())
    write(tmp_path / "src/api/empty/README.md", "no features here")
    assert sync.discover_suites(tmp_path) == []


# ---------------------------------------------------------------- suites and registry


def test_suite_id_is_sanitized_folder_name(sync):
    """Folder names are lowercased and unsafe characters become '-'."""
    assert sync._suite_id_from_name("My Suite") == "my-suite"


def test_colliding_folder_names_use_type_prefix(sync, tmp_path):
    """Two folders with the same name in different types both take the <type>-<name> id."""
    base_repo(tmp_path)
    write(tmp_path / "src/api/wisp/features/a.feature", feature("A_1"))
    write(tmp_path / "src/integration/wisp/features/b.feature", feature("B_1"))
    assert run_sync(sync, tmp_path) == 0
    ids = {suite["id"] for suite in read_manifest(tmp_path)["suites"]}
    assert {"api-wisp", "integration-wisp"} <= ids


def test_registry_supplies_label_without_controlling_activation(sync, tmp_path):
    """Registered and unregistered suites are listed without any activation flag."""
    base_repo(tmp_path)
    write(tmp_path / "src/api/cart/features/cart.feature", feature("FEAT_007"))
    assert run_sync(sync, tmp_path) == 0
    manifest = read_manifest(tmp_path)
    checkout = suite_by_id(manifest, "checkout")
    cart = suite_by_id(manifest, "cart")
    assert checkout["label"] == "Checkout E2E"
    assert "label" not in cart
    assert "enabled" not in checkout and "enabled" not in cart


def test_missing_or_broken_registry_stops_generation(sync, tmp_path):
    """Unavailable membership is an error, never an empty NRT registry."""
    with pytest.raises(sync.ManifestError, match="not found"):
        sync.load_registry(tmp_path / "missing.json")
    write(tmp_path / "broken.json", "{not json")
    with pytest.raises(sync.ManifestError, match="unreadable"):
        sync.load_registry(tmp_path / "broken.json")


@pytest.mark.parametrize("data", [
    {},
    {"suites": [None]},
    {"suites": [{"id": "invalid", "behave_path": None}]},
    {"suites": [{"id": "INVALID", "behave_path": "src/api/cart"}]},
    {"suites": [
        {"id": "one", "behave_path": "src/api/cart"},
        {"id": "two", "behave_path": "src/api/cart/"},
    ]},
])
def test_invalid_registry_does_not_overwrite_manifest(sync, tmp_path, data):
    """Malformed or ambiguous membership leaves the previous manifest untouched."""
    base_repo(tmp_path)
    assert run_sync(sync, tmp_path) == 0
    before = (tmp_path / MANIFEST).read_bytes()
    write(tmp_path / REGISTRY, json.dumps(data))
    assert run_sync(sync, tmp_path) == 2
    assert (tmp_path / MANIFEST).read_bytes() == before


@pytest.mark.parametrize("source_type,name,expected", [
    ("api", "cart", "api"),
    ("integration", "wisp", "integration"),
    ("e2e", "checkout", "e2e"),
    ("integration", "tas_pass", "tas"),
    ("integration", "tas_mixed", "tas"),
    ("integration", "tas_fail", "tas"),
    ("integration", "tasmania", "integration"),
])
def test_suite_metadata_is_derived_from_paths(sync, tmp_path, source_type, name, expected):
    """Type comes from the source path; registration, not suite id, determines NRT."""
    root = f"src/{source_type}/{name}"
    write(tmp_path / root / "features/a.feature", feature())
    write_registry(tmp_path, [{"id": "custom-id", "behave_path": root + "/"}])
    assert run_sync(sync, tmp_path) == 0
    suite = suite_by_id(read_manifest(tmp_path), "custom-id")
    assert suite["test_type"] == expected
    assert suite["nrt"] is True


def test_sync_migrates_and_recomputes_metadata_on_registry_changes(sync, tmp_path):
    """Legacy manifests migrate; manual metadata and stale registration are corrected."""
    base_repo(tmp_path)
    assert run_sync(sync, tmp_path) == 0

    def remove_metadata(data):
        """Simulate a manifest written before suite metadata was introduced."""
        suite = suite_by_id(data, "checkout")
        del suite["test_type"]
        del suite["nrt"]

    edit_manifest(tmp_path, remove_metadata)
    before = (tmp_path / MANIFEST).read_bytes()
    assert run_sync(sync, tmp_path, "--check") == 1
    assert (tmp_path / MANIFEST).read_bytes() == before
    assert run_sync(sync, tmp_path) == 0
    suite = suite_by_id(read_manifest(tmp_path), "checkout")
    assert (suite["test_type"], suite["nrt"]) == ("e2e", True)
    edit_manifest(tmp_path, lambda data: suite_by_id(data, "checkout").update(test_type="tas", nrt=False))
    assert run_sync(sync, tmp_path) == 0
    suite = suite_by_id(read_manifest(tmp_path), "checkout")
    assert (suite["test_type"], suite["nrt"]) == ("e2e", True)
    write_registry(tmp_path, [])
    assert run_sync(sync, tmp_path, "--check") == 1
    assert run_sync(sync, tmp_path) == 0
    assert suite_by_id(read_manifest(tmp_path), "checkout")["nrt"] is False
    write_registry(tmp_path, [{"id": "different-id", "behave_path": "src/e2e/checkout"}])
    assert run_sync(sync, tmp_path) == 0
    assert suite_by_id(read_manifest(tmp_path), "checkout")["nrt"] is True
    assert run_sync(sync, tmp_path, "--check") == 0


# ---------------------------------------------------------------- reconciliation


def test_missing_manifest_is_created_with_all_features(sync, tmp_path):
    """Without a manifest the script creates one listing every discovered feature."""
    base_repo(tmp_path)
    assert run_sync(sync, tmp_path) == 0
    checkout = suite_by_id(read_manifest(tmp_path), "checkout")
    assert [feature_entry["id"] for feature_entry in checkout["features"]] == ["FEAT_001_Checkout"]


def test_added_file_appears_and_deleted_file_is_removed(sync, tmp_path):
    """New feature files are added on the next run and deleted ones disappear."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    write(tmp_path / "src/e2e/checkout/features/new_one.feature", feature("FEAT_002_Checkout"))
    assert run_sync(sync, tmp_path) == 0
    ids = [entry["id"] for entry in suite_by_id(read_manifest(tmp_path), "checkout")["features"]]
    assert "FEAT_002_Checkout" in ids
    (tmp_path / "src/e2e/checkout/features/login.feature").unlink()
    assert run_sync(sync, tmp_path) == 0
    ids = [entry["id"] for entry in suite_by_id(read_manifest(tmp_path), "checkout")["features"]]
    assert ids == ["FEAT_002_Checkout"]


def test_legacy_disabled_entry_is_removed_when_its_file_is_gone(sync, tmp_path):
    """A legacy disabled entry is removed when its file is gone."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    edit_manifest(tmp_path, lambda data: suite_by_id(data, "checkout")["features"][0].update(enabled=False))
    (tmp_path / "src/e2e/checkout/features/login.feature").unlink()
    write(tmp_path / "src/e2e/checkout/features/other.feature", feature("FEAT_009_Checkout"))
    assert run_sync(sync, tmp_path) == 0
    ids = [entry["id"] for entry in suite_by_id(read_manifest(tmp_path), "checkout")["features"]]
    assert ids == ["FEAT_009_Checkout"]


def test_renamed_file_keeps_id_and_drops_retired_fields(sync, tmp_path):
    """A moved feature keeps its id but no longer exports status or estimate."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)

    def hand_edit(data):
        """Create a legacy feature entry with hub-owned fields."""
        entry = suite_by_id(data, "checkout")["features"][0]
        entry.update(estimate_days=0.5, enabled=False)

    edit_manifest(tmp_path, hand_edit)
    source = tmp_path / "src/e2e/checkout/features/login.feature"
    target = tmp_path / "src/e2e/checkout/features/moved/login_renamed.feature"
    target.parent.mkdir(parents=True)
    source.rename(target)
    assert run_sync(sync, tmp_path) == 0
    entry = suite_by_id(read_manifest(tmp_path), "checkout")["features"][0]
    assert entry == {
        "id": "FEAT_001_Checkout",
        "path": "features/moved/login_renamed.feature",
        "raw": sync._raw_url("src/e2e/checkout/features/moved/login_renamed.feature"),
        "tags": ["FEAT_001_Checkout"],
    }


def test_header_id_change_removes_legacy_status_and_estimate(sync, tmp_path):
    """A changed header id is adopted while suite and feature hub-owned fields are removed."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    def add_legacy_fields(data):
        """Add the fields present in older manifests."""
        suite = suite_by_id(data, "checkout")
        suite["enabled"] = False
        suite["features"][0].update(estimate_days=0.5, enabled=False)

    edit_manifest(tmp_path, add_legacy_fields)
    path = tmp_path / "src/e2e/checkout/features/login.feature"
    write(path, feature("FEAT_001_Checkout", code="FEAT_007_Checkout"))

    assert run_sync(sync, tmp_path) == 0
    suite = suite_by_id(read_manifest(tmp_path), "checkout")
    assert suite["label"] == "Checkout E2E"
    assert "enabled" not in suite
    entry = suite["features"][0]
    assert entry == {
        "id": "FEAT_007_Checkout",
        "path": "features/login.feature",
        "raw": sync._raw_url("src/e2e/checkout/features/login.feature"),
        "tags": ["FEAT_001_Checkout"],
    }


def test_discovered_headerless_features_use_legacy_ids(sync, tmp_path):
    """Headerless features are included using their first tag or filename."""
    base_repo(tmp_path)
    tagged = write(
        tmp_path / "src/e2e/checkout/features/unmanaged.feature",
        "@LegacyFeature_007\nFunzionalità: feature senza header\n",
    )
    untagged = write(
        tmp_path / "src/e2e/checkout/features/no_tag.feature",
        "# language: it\nFunzionalità: feature senza tag\n",
    )

    assert run_sync(sync, tmp_path) == 0
    entries = suite_by_id(read_manifest(tmp_path), "checkout")["features"]
    assert {entry["id"] for entry in entries} >= {
        sync._feature_id_from_file(tagged),
        sync._feature_id_from_file(untagged),
    }


def test_feature_test_type_is_dropped_and_second_run_is_stable(sync, tmp_path):
    """Retired feature-level test_type is dropped without affecting suite metadata."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    edit_manifest(tmp_path, lambda data: suite_by_id(data, "checkout")["features"][0].update(test_type="AUTOMATICO"))
    assert run_sync(sync, tmp_path) == 0
    suite = suite_by_id(read_manifest(tmp_path), "checkout")
    assert "test_type" not in suite["features"][0]
    assert suite["test_type"] == "e2e"
    before = (tmp_path / MANIFEST).read_bytes()
    assert run_sync(sync, tmp_path) == 0
    assert (tmp_path / MANIFEST).read_bytes() == before


def test_suite_without_feature_files_is_removed(sync, tmp_path):
    """When every feature of a suite is gone and its folder is deleted, the suite leaves the manifest."""
    base_repo(tmp_path)
    write(tmp_path / "src/api/cart/features/cart.feature", feature("FEAT_007"))
    run_sync(sync, tmp_path)
    assert {suite["id"] for suite in read_manifest(tmp_path)["suites"]} >= {"cart", "checkout"}
    shutil.rmtree(tmp_path / "src/api/cart")
    assert run_sync(sync, tmp_path) == 0
    assert "cart" not in {suite["id"] for suite in read_manifest(tmp_path)["suites"]}


def test_manual_suite_is_only_pruned_and_does_not_claim_files(sync, tmp_path):
    """A suite with a root that is not a discovered suite keeps its entries, loses dead ones, and gets no new files."""
    base_repo(tmp_path)
    write(tmp_path / "src/e2e/checkout/features/nested.feature", feature("NESTED_1"))

    def move_nested_to_manual(data):
        """Move the nested file from the discovered suite to a manual suite rooted in a sub-folder, with one dead entry."""
        checkout = suite_by_id(data, "checkout")
        checkout["features"] = [entry for entry in checkout["features"] if entry["path"] != "features/nested.feature"]
        data["suites"].append(
            {
                "id": "manual",
                "root": "src/e2e/checkout/features",
                "features": [
                    {"id": "NESTED_1", "path": "nested.feature"},
                    {"id": "GONE_1", "path": "gone.feature"},
                ],
            }
        )

    run_sync(sync, tmp_path)
    edit_manifest(tmp_path, move_nested_to_manual)
    assert run_sync(sync, tmp_path) == 0
    manifest = read_manifest(tmp_path)
    assert [entry["id"] for entry in suite_by_id(manifest, "manual")["features"]] == ["NESTED_1"]
    assert suite_by_id(manifest, "manual")["test_type"] == "e2e"
    assert suite_by_id(manifest, "manual")["nrt"] is True
    checkout_paths = [entry["path"] for entry in suite_by_id(manifest, "checkout")["features"]]
    assert "features/nested.feature" not in checkout_paths


def test_hand_written_label_and_feature_order_are_preserved(sync, tmp_path):
    """A label typed by hand survives regeneration, and features are sorted by path ignoring case."""
    base_repo(tmp_path)
    write(tmp_path / "src/e2e/checkout/features/Zeta.feature", feature("FEAT_002_Zeta"))
    write(tmp_path / "src/e2e/checkout/features/alfa.feature", feature("FEAT_003_Alfa"))
    run_sync(sync, tmp_path)
    edit_manifest(tmp_path, lambda data: suite_by_id(data, "checkout").update(label="Custom"))
    assert run_sync(sync, tmp_path) == 0
    checkout = suite_by_id(read_manifest(tmp_path), "checkout")
    assert checkout["label"] == "Custom"
    paths = [entry["path"] for entry in checkout["features"]]
    assert paths == sorted(paths, key=str.casefold)


def test_invalid_existing_manifest_fails_and_is_not_overwritten(sync, tmp_path):
    """A manifest that breaks the rules stops the run with exit code 2 and stays untouched."""
    base_repo(tmp_path)
    write(tmp_path / MANIFEST, "version: 2\nsuites: []\n")
    assert run_sync(sync, tmp_path) == 2
    assert (tmp_path / MANIFEST).read_text(encoding="utf-8") == "version: 2\nsuites: []\n"


def test_repeated_key_in_existing_manifest_is_rejected(sync, tmp_path):
    """A repeated key in the existing manifest is refused rather than silently merged."""
    base_repo(tmp_path)
    write(tmp_path / MANIFEST, "version: 1\nversion: 1\nsuites: []\n")
    assert run_sync(sync, tmp_path) == 2


# ---------------------------------------------------------------- emission


def test_paths_with_spaces_apostrophes_and_accents_round_trip(sync, tmp_path):
    """Paths are double-quoted, keep accents and apostrophes, and parse back to the same value."""
    name = "FEAT_005 - Checkout dell'EC è più.feature"
    base_repo(tmp_path)
    write(tmp_path / "src/e2e/checkout/features" / name, feature("FEAT_005_Checkout"))
    assert run_sync(sync, tmp_path) == 0
    text = (tmp_path / MANIFEST).read_text(encoding="utf-8")
    assert f'path: "features/{name}"' in text
    paths = [entry["path"] for entry in read_manifest(tmp_path)["suites"][0]["features"]]
    assert f"features/{name}" in paths


def test_quote_escapes_backslash_and_double_quote(sync):
    """Backslashes and double quotes are escaped inside the YAML double-quoted scalar."""
    assert sync._quote('a"b\\c') == '"a\\"b\\\\c"'


# ---------------------------------------------------------------- validation


VALID_RAW = (
    "https://raw.githubusercontent.com/pagopa/pagopa-platform-integration-test/main/"
    "src/integration/wisp/features/a.feature"
)


def valid_manifest() -> dict:
    """Return a minimal manifest that passes every rule, as a fresh dictionary."""
    return {
        "version": 1,
        "suites": [
            {"id": "wisp", "root": "src/integration/wisp", "test_type": "integration",
             "nrt": True, "features": [{
                 "id": "F_1",
                 "path": "features/a.feature",
                 "raw": VALID_RAW,
                 "tags": ["wisp", "positive"],
             }]}
        ],
    }


def test_valid_manifest_has_no_errors(sync):
    """The baseline manifest used by the validation cases is itself valid."""
    assert sync.validate_manifest(valid_manifest()) == []


VALIDATION_CASES = [
    ("unknown top-level key", lambda d: d.update(extra=1)),
    ("version other than 1", lambda d: d.update(version=2)),
    ("suite id with uppercase", lambda d: d["suites"][0].update(id="Wisp")),
    ("suite id duplicated ignoring case", lambda d: d["suites"].append(
        {"id": "WISP", "root": "src/other", "features": [{"id": "X", "path": "features/x.feature"}]})),
    ("feature id with a dot", lambda d: d["suites"][0]["features"][0].update(id="F.1")),
    ("feature id duplicated ignoring case", lambda d: d["suites"][0]["features"].append(
        {"id": "f_1", "path": "features/b.feature"})),
    ("path with '..'", lambda d: d["suites"][0]["features"][0].update(path="features/../a.feature")),
    ("path with a backslash", lambda d: d["suites"][0]["features"][0].update(path="features\\a.feature")),
    ("path with '//'", lambda d: d["suites"][0]["features"][0].update(path="features//a.feature")),
    ("path without .feature", lambda d: d["suites"][0]["features"][0].update(path="features/a.txt")),
    ("path with a leading slash", lambda d: d["suites"][0]["features"][0].update(path="/features/a.feature")),
    ("test_type present", lambda d: d["suites"][0]["features"][0].update(test_type="AUTOMATICO")),
    ("missing suite test_type", lambda d: d["suites"][0].pop("test_type")),
    ("invalid suite test_type", lambda d: d["suites"][0].update(test_type="automatic")),
    ("non-text suite test_type", lambda d: d["suites"][0].update(test_type=[])),
    ("missing nrt", lambda d: d["suites"][0].pop("nrt")),
    ("text nrt", lambda d: d["suites"][0].update(nrt="false")),
    ("integer nrt", lambda d: d["suites"][0].update(nrt=1)),
    ("null nrt", lambda d: d["suites"][0].update(nrt=None)),
    ("retired estimate", lambda d: d["suites"][0]["features"][0].update(estimate_days=1)),
    ("retired suite status", lambda d: d["suites"][0].update(enabled=False)),
    ("retired feature status", lambda d: d["suites"][0]["features"][0].update(enabled=False)),
    ("feature raw missing", lambda d: d["suites"][0]["features"][0].pop("raw")),
    ("feature raw on another branch", lambda d: d["suites"][0]["features"][0].update(
        raw=VALID_RAW.replace("/main/", "/feature-x/"))),
    ("feature raw not on raw.githubusercontent.com", lambda d: d["suites"][0]["features"][0].update(
        raw="https://github.com/pagopa/x/blob/main/src/integration/wisp/features/a.feature")),
    ("feature raw pointing to another path", lambda d: d["suites"][0]["features"][0].update(
        raw=VALID_RAW.replace("a.feature", "b.feature"))),
    ("feature tags missing", lambda d: d["suites"][0]["features"][0].pop("tags")),
    ("feature tags not a list", lambda d: d["suites"][0]["features"][0].update(tags="wisp")),
    ("feature tag with '@'", lambda d: d["suites"][0]["features"][0].update(tags=["@wisp"])),
    ("feature tag with a space", lambda d: d["suites"][0]["features"][0].update(tags=["wisp x"])),
    ("feature tags repeat a tag", lambda d: d["suites"][0]["features"][0].update(tags=["wisp", "wisp"])),
    ("full path repeated in another suite", lambda d: d["suites"].append(
        {"id": "other", "root": "src/integration/wisp", "features": [{"id": "Y", "path": "features/a.feature"}]})),
]


@pytest.mark.parametrize("mutate", [case[1] for case in VALIDATION_CASES], ids=[case[0] for case in VALIDATION_CASES])
def test_each_rule_violation_is_reported(sync, mutate):
    """Every rule of the manifest contract produces at least one error when broken."""
    data = valid_manifest()
    mutate(data)
    assert sync.validate_manifest(data) != []


# ---------------------------------------------------------------- command line


def test_check_reports_drift_without_writing(sync, tmp_path):
    """--check returns 0 when the manifest matches, and 1 after a new feature appears, without writing."""
    base_repo(tmp_path)
    assert run_sync(sync, tmp_path) == 0
    assert run_sync(sync, tmp_path, "--check") == 0
    write(tmp_path / "src/e2e/checkout/features/extra.feature", feature("FEAT_004_Checkout"))
    before = (tmp_path / MANIFEST).read_bytes()
    assert run_sync(sync, tmp_path, "--check") == 1
    assert (tmp_path / MANIFEST).read_bytes() == before


def test_dry_run_does_not_write(sync, tmp_path):
    """--dry-run prints the summary and leaves no manifest behind."""
    base_repo(tmp_path)
    assert run_sync(sync, tmp_path, "--dry-run") == 0
    assert not (tmp_path / MANIFEST).exists()


def test_second_consecutive_run_does_not_modify_the_file(sync, tmp_path, capsys):
    """Running twice in a row writes the same bytes and reports the manifest as unchanged the second time."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    first = (tmp_path / MANIFEST).read_bytes()
    capsys.readouterr()
    assert run_sync(sync, tmp_path) == 0
    assert (tmp_path / MANIFEST).read_bytes() == first
    assert "manifest unchanged" in capsys.readouterr().out


# ---------------------------------------------------------------- real repository


@pytest.mark.skipif(not (REPO_ROOT / "src").is_dir(), reason="src/ is not part of this checkout")
def test_real_repository_produces_the_expected_manifest_in_memory(sync):
    """On the real src/ tree all 14 suites and 50 features have valid unique ids, raw addresses and tags."""
    discovered = sync.discover_suites(REPO_ROOT)
    registry = sync.load_registry(REPO_ROOT / REGISTRY)
    suites, _changes = sync.reconcile_suites([], discovered, REPO_ROOT, registry)
    assert len(suites) == 14
    assert sum(len(suite["features"]) for suite in suites) == 50
    assert sync.validate_manifest({"version": 1, "suites": suites}) == []
    assert {suite["id"] for suite in suites if suite["nrt"]} == {"checkout", "fdr3", "wisp"}
    assert {suite["id"] for suite in suites if suite["test_type"] == "tas"} == {
        "tas_pass", "tas_mixed", "tas_fail",
    }
    for suite in suites:
        ids = [entry["id"].casefold() for entry in suite["features"]]
        assert len(ids) == len(set(ids))
        for entry in suite["features"]:
            assert (REPO_ROOT / suite["root"] / entry["path"]).is_file()


# ---------------------------------------------------------------- raw address and tags


def test_feature_tags_are_distinct_and_in_order_of_appearance(sync, tmp_path):
    """Feature and scenario tags are listed once, in first-appearance order; comments and docstrings are skipped."""
    text = (
        "# qa-hub: FEAT_001_Checkout\n"
        "@checkout @positive # comment after tags\n"
        "# @commented_out\n"
        "@negative @checkout\n"
        "Feature: Esempio\n"
        "  Scenario: uno\n"
        "    Given qualcosa\n"
        '    """\n'
        "    @not_a_tag\n"
        '    """\n'
        "  @positive @extra nota libera\n"
        "  Scenario: due\n"
    )
    path = write(tmp_path / "a.feature", text)
    assert sync._feature_tags(path) == ["checkout", "positive", "negative", "extra"]


def test_raw_address_encodes_path_and_follows_github_repository(sync, monkeypatch):
    """The raw address points at main, percent-encodes each path character and honours GITHUB_REPOSITORY."""
    monkeypatch.delenv("GITHUB_REPOSITORY", raising=False)
    path = "src/e2e/checkout/features/FEAT 005 - dell'EC.feature"
    assert sync._raw_url(path) == (
        "https://raw.githubusercontent.com/pagopa/pagopa-platform-integration-test/main/"
        "src/e2e/checkout/features/FEAT%20005%20-%20dell%27EC.feature"
    )
    monkeypatch.setenv("GITHUB_REPOSITORY", "fork-owner/fork-repo")
    assert sync._raw_url(path).startswith("https://raw.githubusercontent.com/fork-owner/fork-repo/main/src/")


def test_tags_change_with_the_feature_and_are_logged(sync, tmp_path, capsys):
    """A new tag in a feature file updates its tags on the next run; a second run changes nothing."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    write(
        tmp_path / "src/e2e/checkout/features/login.feature",
        feature("FEAT_001_Checkout") + "\n  @added\n  Scenario: tre\n",
    )
    capsys.readouterr()
    assert run_sync(sync, tmp_path) == 0
    assert "tags updated" in capsys.readouterr().out
    entry = suite_by_id(read_manifest(tmp_path), "checkout")["features"][0]
    assert entry["tags"] == ["FEAT_001_Checkout", "added"]
    assert run_sync(sync, tmp_path) == 0
    assert "manifest unchanged" in capsys.readouterr().out


def test_manifest_without_raw_and_tags_is_completed_on_next_run(sync, tmp_path):
    """A manifest written before raw and tags existed is accepted and completed without manual steps."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)

    def drop_new_fields(data):
        """Remove the fields that older manifests do not have."""
        for entry in suite_by_id(data, "checkout")["features"]:
            entry.pop("raw")
            entry.pop("tags")

    edit_manifest(tmp_path, drop_new_fields)
    assert run_sync(sync, tmp_path) == 0
    entry = suite_by_id(read_manifest(tmp_path), "checkout")["features"][0]
    assert entry["tags"] == ["FEAT_001_Checkout"]
    assert entry["raw"] == sync._raw_url("src/e2e/checkout/features/login.feature")


def test_feature_identifier_tag_is_kept_and_scenario_identifier_tags_are_dropped(sync, tmp_path):
    """@CHECKOUT_001 stays, @CHECKOUT_001_01 goes, and every other tag is kept, even on scenarios."""
    text = (
        "@CHECKOUT_001 @runnable\n"
        "Feature: Esempio\n"
        "  @CHECKOUT_001_01 @negative\n"
        "  Scenario: uno\n"
        "    Given qualcosa\n"
        "  @CHECKOUT_001_02 @runnable @flaky\n"
        "  Scenario: due\n"
    )
    path = write(tmp_path / "a.feature", text)
    assert sync._feature_tags(path) == ["CHECKOUT_001", "runnable", "negative", "flaky"]


def test_stale_at_prefixed_tags_in_manifest_are_recomputed(sync, tmp_path):
    """A manifest whose tags were written with '@' is accepted and rewritten without it."""
    base_repo(tmp_path)
    run_sync(sync, tmp_path)
    edit_manifest(
        tmp_path,
        lambda data: suite_by_id(data, "checkout")["features"][0].update(tags=["@FEAT_001_Checkout"]),
    )
    assert run_sync(sync, tmp_path) == 0
    entry = suite_by_id(read_manifest(tmp_path), "checkout")["features"][0]
    assert entry["tags"] == ["FEAT_001_Checkout"]
