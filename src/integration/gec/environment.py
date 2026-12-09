"""Behave hooks for GEC integration suite."""

import json
import logging
import os
from types import SimpleNamespace

from src.conf.configuration import load_commondata, load_configurations
from src.integration.gec.helper import _config_value
from src.utility.rest import build_api_key_auth_from_config, build_rest_client


LOGGER = logging.getLogger("gec")


def _ensure_actor(context, name: str):
    """Ensure context actor namespace exists."""
    if not hasattr(context, name) or getattr(context, name) is None:
        setattr(context, name, SimpleNamespace(rest=SimpleNamespace()))


def _populate_placeholder_vars(context):
    """Expose runtime placeholder variables to step payload substitution."""
    if not hasattr(context, "vars"):
        context.vars = {}
    context.vars["environment"] = os.environ.get("TARGET_ENV", "dev")


def _build_service_config(base_url: str, gec_config) -> dict:
    """Build rest_client_factory-compatible service config."""
    return {
        "url": base_url,
        "timeout": _config_value(gec_config, "timeout", "request_timeout") or 30,
        "verify_ssl": _config_value(gec_config, "verify_ssl", "ssl_verify")
        if _config_value(gec_config, "verify_ssl", "ssl_verify") is not None
        else True,
        "default_headers": _config_value(gec_config, "default_headers") or {},
    }


def _build_clients(context):
    """Create V1, V2 and marketplace clients from suite configuration."""
    gec_config = _config_value(context.config, "gec")
    if not gec_config:
        raise AssertionError("Missing 'gec' configuration section")

    auth_config = _config_value(gec_config, "auth")
    if not auth_config:
        raise AssertionError("Missing gec.auth configuration")
    if hasattr(auth_config, "to_dict"):
        auth_config = auth_config.to_dict()
    v1_auth = build_api_key_auth_from_config(auth_config)

    v1_url = _config_value(gec_config, "url")
    v2_url = _config_value(gec_config, "url_v2")
    marketplace_url = _config_value(gec_config, "marketplace_host")
    marketplace_key = _config_value(gec_config, "marketplace_key")

    if not v1_url or not v2_url or not marketplace_url:
        raise AssertionError("Missing one or more required hosts: gec.url, gec.url_v2, gec.marketplace_host")
    if not marketplace_key:
        raise AssertionError("Missing required marketplace key: gec.marketplace_key")

    v2_auth = build_api_key_auth_from_config(auth_config)
    marketplace_auth_cfg = dict(auth_config)
    marketplace_auth_cfg["key_value"] = marketplace_key
    marketplace_auth = build_api_key_auth_from_config(marketplace_auth_cfg)

    rest = context.gec.rest
    rest.client_v1 = build_rest_client(_build_service_config(v1_url, gec_config), v1_auth)
    rest.client_v2 = build_rest_client(_build_service_config(v2_url, gec_config), v2_auth)
    rest.client_marketplace = build_rest_client(
        _build_service_config(marketplace_url, gec_config), marketplace_auth
    )
    rest.client = rest.client_v1


def _setup_azure_storage(context):
    """Snapshot and set up issuer data when Azure storage is configured."""
    gec_config = _config_value(context.config, "gec")
    global_conf = _config_value(context.config, "global_configuration")
    connection_string = _config_value(gec_config, "azure_connection_string")
    if not connection_string:
        LOGGER.info("Azure issuer setup skipped: no connection string configured")
        return

    from src.integration.gec.azure_table_client import ISSUER_ENTITIES
    from src.utility.blob import build_issuer_table_client

    table_name = _config_value(global_conf, "issuer_range_table") or "issuerrangetable"
    table_client = build_issuer_table_client(connection_string, table_name=table_name)
    if table_client is None:
        raise AssertionError(
            f"Azure issuer setup failed: issuer table client is unavailable for table '{table_name}'"
        )

    try:
        fixture_partitions = sorted({str(entity["partition_key"]) for entity in ISSUER_ENTITIES})
        issuer_snapshot = _snapshot_issuer_entities(table_client, fixture_partitions)
    except Exception as error:
        raise AssertionError(
            f"Azure issuer setup failed before mutation ({error.__class__.__name__}: {error})"
        ) from error

    context.gec.azure_table_client = table_client
    context.gec.azure_issuer_snapshot = issuer_snapshot
    context.gec.azure_snapshot_restored = False
    LOGGER.info(
        "Azure issuer snapshot captured on table '%s': %d row(s) in partitions %s",
        table_name,
        len(issuer_snapshot),
        fixture_partitions,
    )

    try:
        context.gec.azure_mutation_started = True
        _delete_issuer_entities_by_partition(table_client, ISSUER_ENTITIES)
        table_client.setup_issuer_ranges(ISSUER_ENTITIES)
    except Exception as error:
        restore_attempted = False
        restore_succeeded = False
        if getattr(context.gec, "azure_mutation_started", False):
            restore_attempted = True
            restore_succeeded = _restore_issuer_snapshot(context)
            if restore_succeeded:
                context.gec.azure_mutation_started = False
        raise AssertionError(
            "Azure issuer setup failed after mutation "
            f"({error.__class__.__name__}: {error}); "
            f"restore attempted={restore_attempted}, succeeded={restore_succeeded}"
        ) from error

    context.gec.azure_setup_succeeded = True
    LOGGER.info(
        "Azure issuer setup completed on table '%s': partitions %s cleared, %d fixture row(s) inserted",
        table_name,
        fixture_partitions,
        len(ISSUER_ENTITIES),
    )


def _snapshot_issuer_entities(table_client, partition_keys) -> list:
    """Capture existing issuer rows in the selected partitions."""
    snapshot = []
    for partition_key in partition_keys:
        for entity in table_client.list_entities(partition_key=partition_key):
            entity_partition_key = entity.get("PartitionKey")
            entity_row_key = entity.get("RowKey")
            if entity_partition_key is None or entity_row_key is None:
                continue
            original = table_client.get_entity(str(entity_partition_key), str(entity_row_key))
            if original is None:
                continue
            entity_data = {
                key: value
                for key, value in dict(original).items()
                if key not in ("PartitionKey", "RowKey", "Timestamp", "etag", "odata.etag")
            }
            snapshot.append(
                {
                    "partition_key": str(entity_partition_key),
                    "row_key": str(entity_row_key),
                    "entity_data": entity_data,
                }
            )
    return snapshot


def _delete_issuer_entities_by_partition(table_client, issuer_entities):
    """Delete all entities by partition key before issuer setup."""
    partition_keys = {
        str(entity.get("partition_key")).strip()
        for entity in issuer_entities
        if entity.get("partition_key") is not None
    }
    if not partition_keys:
        return
    if not hasattr(table_client, "list_entities") or not hasattr(table_client, "delete_entity"):
        LOGGER.warning("Issuer table client does not expose list/delete APIs for delete-by-partition")
        return

    for partition_key in partition_keys:
        for entity in table_client.list_entities(partition_key=partition_key):
            entity_partition_key = entity.get("PartitionKey") or entity.get("partitionKey") or entity.get("partition_key")
            entity_row_key = entity.get("RowKey") or entity.get("rowKey") or entity.get("row_key")
            if entity_partition_key is None or entity_row_key is None:
                continue
            table_client.delete_entity(str(entity_partition_key), str(entity_row_key))


def before_all(context):
    """Configure logging, load suite configuration and initialize all required clients.

    Defining a custom ``before_all`` replaces Behave's default hook, which is the
    one that sets up logging from ``behave.ini``; it is called explicitly here,
    before ``context.config`` is replaced by the suite configuration.
    """
    context.config.setup_logging()
    # The Azure SDK logs every HTTP request/response (headers included) at INFO.
    logging.getLogger("azure").setLevel(logging.WARNING)
    suite_path = os.path.dirname(os.path.abspath(__file__))
    context.config = load_configurations(suite_path)
    context.config["suite_path"] = suite_path
    context.payload_templates = load_commondata("payload.yaml", suite_path)

    _ensure_actor(context, "gec")
    _build_clients(context)
    context.gec.uploaded_bundles = []
    context.gec.uploaded_payment_methods = []
    context.gec.azure_setup_succeeded = False
    context.gec.azure_mutation_started = False
    context.gec.azure_snapshot_restored = False
    context.gec.azure_table_client = None
    context.gec.azure_issuer_snapshot = []
    _setup_azure_storage(context)
    _populate_placeholder_vars(context)


def before_scenario(context, scenario):
    """Reset scenario state."""
    LOGGER.info("Starting scenario: %s", scenario.name)
    environment_value = None
    if hasattr(context, "vars") and isinstance(context.vars, dict):
        environment_value = context.vars.get("environment")
    if environment_value is None:
        environment_value = os.environ.get("TARGET_ENV", "dev")
    context.vars = {
        "environment": environment_value,
        "request_params": {},
        "scenario_data_loaded": False,
    }
    context.response = None


def after_scenario(context, scenario):
    """Log scenario completion status."""
    LOGGER.info("Scenario %s finished with status: %s", scenario.name, getattr(scenario, "status", "unknown"))


def _delete_uploaded_bundles(context) -> tuple:
    """Delete tracked bundles from configuration service, sending each bundle once.

    Returns a ``(deleted, total)`` pair; the single delete request either removes
    all unique bundles (HTTP 200) or none of them as far as this suite can tell.
    """
    uploaded = getattr(context.gec, "uploaded_bundles", []) or []
    unique_bundles = list({json.dumps(bundle, sort_keys=True): bundle for bundle in uploaded}.values())
    if not unique_bundles:
        LOGGER.info("Bundle teardown: no uploaded bundles to delete")
        return 0, 0
    bundle_ids = [str(bundle.get("id")) for bundle in unique_bundles]
    LOGGER.info("Bundle teardown: deleting %d unique bundle(s): %s", len(unique_bundles), bundle_ids)
    client = context.gec.rest.client_v1
    response = client.post("/configuration/bundles/delete", json_body=unique_bundles)
    if response.status_code != 200:
        LOGGER.warning(
            "Bundle teardown returned status %s (expected 200): %s",
            response.status_code,
            response.text,
        )
        return 0, len(unique_bundles)
    LOGGER.info("Bundle teardown: %d bundle(s) deleted (status %s)", len(unique_bundles), response.status_code)
    return len(unique_bundles), len(unique_bundles)


def _delete_payment_methods(context) -> tuple:
    """Delete tracked marketplace payment methods once for this run.

    Returns a ``(deleted, total)`` pair counting the unique payment methods.
    """
    payment_methods = getattr(context.gec, "uploaded_payment_methods", []) or []
    unique_payment_methods = list({payment_method: payment_method for payment_method in payment_methods}.values())
    if not unique_payment_methods:
        LOGGER.info("Payment method teardown: no uploaded payment methods to delete")
        return 0, 0
    LOGGER.info(
        "Payment method teardown: deleting %d payment method(s): %s",
        len(unique_payment_methods),
        unique_payment_methods,
    )
    client = context.gec.rest.client_marketplace
    deleted = 0
    for payment_method in unique_payment_methods:
        response = client.delete(f"/payment-methods/{payment_method}")
        if response.status_code != 200:
            LOGGER.warning(
                "Payment method teardown for '%s' returned status %s (expected 200): %s",
                payment_method,
                response.status_code,
                response.text,
            )
            continue
        deleted += 1
        LOGGER.info("Payment method teardown: '%s' deleted (status %s)", payment_method, response.status_code)
    return deleted, len(unique_payment_methods)


def _restore_issuer_snapshot(context) -> bool:
    """Remove fixtures and restore captured issuer rows, returning restore success."""
    gec_context = getattr(context, "gec", None)
    if gec_context is None:
        LOGGER.warning("Issuer teardown skipped: no GEC context")
        return False

    table_client = getattr(gec_context, "azure_table_client", None)
    if table_client is None:
        LOGGER.warning("Issuer teardown skipped: no Azure table client")
        return False

    restore_succeeded = True
    fixtures_removed = 0
    rows_restored = 0
    snapshot_rows = getattr(gec_context, "azure_issuer_snapshot", []) or []
    LOGGER.info("Issuer teardown: removing fixtures and restoring %d snapshot row(s)", len(snapshot_rows))
    try:
        from src.integration.gec.azure_table_client import ISSUER_ENTITIES

        for fixture in ISSUER_ENTITIES:
            partition_key = fixture.get("partition_key")
            row_key = fixture.get("row_key")
            if partition_key is None or row_key is None:
                continue
            try:
                table_client.delete_entity(str(partition_key), str(row_key))
                fixtures_removed += 1
            except Exception as error:
                restore_succeeded = False
                LOGGER.warning("Issuer fixture deletion failed for %s/%s: %s", partition_key, row_key, error)

        for entity in getattr(gec_context, "azure_issuer_snapshot", []) or []:
            try:
                table_client.create_entity(
                    entity["partition_key"], entity["row_key"], entity["entity_data"]
                )
                rows_restored += 1
            except Exception as error:
                restore_succeeded = False
                LOGGER.warning(
                    "Issuer snapshot restore failed for %s/%s: %s",
                    entity.get("partition_key"),
                    entity.get("row_key"),
                    error,
                )
    except Exception as error:
        LOGGER.warning("Issuer teardown failed: %s", error)
        return False

    if restore_succeeded:
        gec_context.azure_snapshot_restored = True
        gec_context.azure_mutation_started = False
    LOGGER.log(
        logging.INFO if restore_succeeded else logging.WARNING,
        "Issuer teardown %s: %d fixture(s) removed, %d/%d snapshot row(s) restored",
        "completed" if restore_succeeded else "incomplete",
        fixtures_removed,
        rows_restored,
        len(snapshot_rows),
    )
    return restore_succeeded


def after_all(context):
    """Clean up run-owned bundles, payment methods, and issuer fixtures safely."""
    gec_context = getattr(context, "gec", None)
    if gec_context is None:
        LOGGER.warning("Skipping after_all teardown: no GEC client context")
        return

    LOGGER.info("GEC teardown started")
    bundles_result = None
    payment_methods_result = None
    try:
        bundles_result = _delete_uploaded_bundles(context)
    except Exception as error:
        LOGGER.warning("Bundle teardown failed: %s", error)
    try:
        payment_methods_result = _delete_payment_methods(context)
    except Exception as error:
        LOGGER.warning("Payment method teardown failed: %s", error)

    issuer_status = "not needed (no issuer mutation)"
    if getattr(gec_context, "azure_mutation_started", False) and not getattr(
        gec_context, "azure_snapshot_restored", False
    ):
        issuer_status = "restored" if _restore_issuer_snapshot(context) else "FAILED"
    elif getattr(gec_context, "azure_snapshot_restored", False):
        issuer_status = "restored"

    def _format(result):
        """Format a ``(done, total)`` teardown result, flagging unexpected errors."""
        return "ERROR" if result is None else f"{result[0]}/{result[1]}"

    clean = (
        bundles_result is not None
        and bundles_result[0] == bundles_result[1]
        and payment_methods_result is not None
        and payment_methods_result[0] == payment_methods_result[1]
        and issuer_status != "FAILED"
    )
    LOGGER.log(
        logging.INFO if clean else logging.WARNING,
        "GEC teardown summary: bundles deleted=%s, payment methods deleted=%s, issuer=%s; "
        "touchpoints, payment types and other payment methods are intentionally left in place",
        _format(bundles_result),
        _format(payment_methods_result),
        issuer_status,
    )
