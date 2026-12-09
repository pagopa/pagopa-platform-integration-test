## Suite: checkout

# 1. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded.
=========================== logs ===========================
waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
============================================================
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 9924, in wait_for_url
    self._sync(
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_page.py", line 588, in wait_for_url
    return await self._main_frame.wait_for_url(**locals_to_params(locals()))
```
### Root cause
Timeout during navigation to the external SPID Identity Provider (`idp.uat.oneid.pagopa.it`).

### Category
environment

### Recommended action
Verify availability and response times of the UAT OneID/SPID IDP service.

---

# 2. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#psp-radio-BNLIITRR' after 5000 ms (url: https://uat.checkout.pagopa.it/lista-psp)
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 188, in step_select_psp
    locate_and_click(page, f"#psp-radio-{psp_id}")
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
PSP radio button `#psp-radio-BNLIITRR` did not appear on the `/lista-psp` page within the 5000ms timeout.

### Category
environment

### Recommended action
Check if the PSP `BNLIITRR` is active and returned by the GEC/PSP discovery API in the UAT environment.

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded.
=========================== logs ===========================
waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
============================================================
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 9924, in wait_for_url
    self._sync(
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_page.py", line 588, in wait_for_url
    return await self._main_frame.wait_for_url(**locals_to_params(locals()))
```
### Root cause
Timeout during navigation to the external SPID Identity Provider (`idp.uat.oneid.pagopa.it`).

### Category
environment

### Recommended action
Verify availability and response times of the UAT OneID/SPID IDP service.

---

# 4. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
```
### Root cause
Unexpected error modal title returned by the UI, indicating a creditor institution timeout/error instead of an unknown payment notice.

### Category
application bug

### Recommended action
Investigate backend error mapping for invalid notice code responses under the `3024` prefix range.

---

# 5. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded.
=========================== logs ===========================
waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
============================================================
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 9924, in wait_for_url
    self._sync(
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_page.py", line 588, in wait_for_url
    return await self._main_frame.wait_for_url(**locals_to_params(locals()))
```
### Root cause
Timeout during navigation to the external SPID Identity Provider (`idp.uat.oneid.pagopa.it`).

### Category
environment

### Recommended action
Verify availability and response times of the UAT OneID/SPID IDP service.

---

# 6. Logout SPID completato con successo
- **status**: broken
- **fullName**: `Autenticazione con SPID: Logout SPID completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded.
=========================== logs ===========================
waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
============================================================
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 9924, in wait_for_url
    self._sync(
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_page.py", line 588, in wait_for_url
    return await self._main_frame.wait_for_url(**locals_to_params(locals()))
```
### Root cause
Timeout during navigation to the external SPID Identity Provider (`idp.uat.oneid.pagopa.it`).

### Category
environment

### Recommended action
Verify availability and response times of the UAT OneID/SPID IDP service.

---

# 7. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#psp-radio-BPPIITRRXXX' after 5000 ms (url: https://uat.checkout.pagopa.it/lista-psp)
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 188, in step_select_psp
    locate_and_click(page, f"#psp-radio-{psp_id}")
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
PSP radio button `#psp-radio-BPPIITRRXXX` did not appear on the `/lista-psp` page within the 5000ms timeout.

### Category
environment

### Recommended action
Check if the PSP `BPPIITRRXXX` is configured and available in UAT GEC/PSP listings.

---

# 8. Accesso SPID completato con successo
- **status**: broken
- **fullName**: `Autenticazione con SPID: Accesso SPID completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded.
=========================== logs ===========================
waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
============================================================
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 9924, in wait_for_url
    self._sync(
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_page.py", line 588, in wait_for_url
    return await self._main_frame.wait_for_url(**locals_to_params(locals()))
```
### Root cause
Timeout during navigation to the external SPID Identity Provider (`idp.uat.oneid.pagopa.it`).

### Category
environment

### Recommended action
Verify availability and response times of the UAT OneID/SPID IDP service.

---

# 9. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#psp-radio-WOLLNLB1' after 5000 ms (url: https://uat.checkout.pagopa.it/lista-psp)
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 188, in step_select_psp
    locate_and_click(page, f"#psp-radio-{psp_id}")
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
PSP radio button `#psp-radio-WOLLNLB1` did not appear on the `/lista-psp` page within the 5000ms timeout.

### Category
environment

### Recommended action
Check if the PSP `WOLLNLB1` is configured and available in UAT GEC/PSP listings.

---

## Common patterns
- **SPID OneID Unavailability**: 5 tests timed out while waiting for navigation to `idp.uat.oneid.pagopa.it/samlsso`.
- **Missing PSP Options in UI**: 3 tests failed because specific PSP radio buttons (`BNLIITRR`, `BPPIITRRXXX`, `WOLLNLB1`) were not rendered in the `/lista-psp` view.


## Suite: fdr3

No test failures found in the 'FDR-3' suite. Execution was complete and no failures were reported.


## Suite: gec

# 1. Grouped HTTP 500 Internal Server Errors (44 tests)
- **status**: failed
- **fullName**: `Recupero delle commissioni / Fee Calculation Endpoints (44 scenarios)`
- **message**: AssertionError: Expected status 200, got 500
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 231, in step_assert_status_code
    assert actual == status_code, f"Expected status {status_code}, got {actual}"
```
### Root cause
GEC service returned HTTP 500 internal server error across fee calculation and bundle retrieval endpoints.

### Category
application bug

### Recommended action
Check GEC application logs for unhandled exceptions or database connectivity issues during fee calculation requests.

---

# 2. Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
Payment method status for 'PAYPAL-test' was expected to be DISABLED due to amount out-of-range, but returned ENABLED.

### Category
application bug

### Recommended action
Verify fee/range validation logic in GEC for `PAYPAL-test` when amounts exceed limits.

---

# 3. Ricerca con importo in intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo in intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'ENABLED', got 'DISABLED'
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
Payment method status for 'PAYPAL-test' was expected to be ENABLED for valid amount range, but returned DISABLED.

### Category
application bug

### Recommended action
Inspect configuration/data setup for `PAYPAL-test` in the GEC database to ensure valid range boundaries.

---

# 4. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 372, in step_assert_payment_methods_absent
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
GEC returned forbidden payment methods (`CARDS-test`, `PAYPAL-test`) despite touchpoint `IO` not being configured for them.

### Category
application bug

### Recommended action
Fix touchpoint filtering logic in GEC search endpoints to exclude unconfigured payment methods.

---

## Common patterns
- **GEC Service Outage / HTTP 500**: 44 out of 47 failures are identical HTTP 500 errors from GEC fee calculation endpoints.
- **Payment Method Configuration Mismatch**: Failed assertions on enabled/disabled states and forbidden touchpoints point to inconsistent test data configuration or regression in GEC filtering algorithms.


## Suite: wisp

# 1. L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Expected business process event `receipt-ok` with status `RT_SEND_SUCCESS` was not found in event logs.

### Category
application bug

### Recommended action
Investigate RT (Ricevuta Telematica) generation and event publishing service for WISP workflows.

---

# 2. L'utente paga un carrello con due RPT, entrambe senza versamento semplice e con una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe senza versamento semplice e con una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Expected business process event `receipt-ok` with status `RT_SEND_SUCCESS` was not found in event logs.

### Category
application bug

### Recommended action
Investigate RT generation and event publishing service for multi-RPT WISP workflows.

---

# 3. L'utente paga un carrello con singola RPT con due versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con due versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Expected business process event `receipt-ok` with status `RT_SEND_SUCCESS` was not found in event logs.

### Category
application bug

### Recommended action
Investigate RT generation and event publishing service for multi-transfer WISP workflows.

---

# 4. Utente esegue un primo reindirizzamento, poi ripete il reindirizzamento e completa il flusso di pagamento
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente esegue un primo reindirizzamento, poi ripete il reindirizzamento e completa il flusso di pagamento`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Expected business process event `receipt-ok` with status `RT_SEND_SUCCESS` was not found in event logs.

### Category
application bug

### Recommended action
Check handling of duplicate redirection flows and RT delivery in WISP.

---

# 5. Utente paga un pagamento singolo con un versamento e una marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo da posizione debitoria esistente tramite nodoInviaRPT: Utente paga un pagamento singolo con un versamento e una marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Expected business process event `receipt-ok` with status `RT_SEND_SUCCESS` was not found in event logs.

### Category
application bug

### Recommended action
Verify integration between GPD positions and WISP receipt generation.

---

# 6. L'utente paga un carrello con quattro RPT con un versamento ciascuna
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con quattro RPT con un versamento ciascuna`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Expected business process event `receipt-ok` with status `RT_SEND_SUCCESS` was not found in event logs.

### Category
application bug

### Recommended action
Verify handling of multi-RPT cart processing and RT notification generation in WISP.

---

## Common patterns
- **Systemic Failure in Receipt (RT) Event Generation**: All 6 failed scenarios in WISP failed at the exact same verification step (`check_wisp_session_timers_del_and_rts_were_sent`), missing the `receipt-ok` event (`RT_SEND_SUCCESS`).


## Cross-suite correlation

Analyzing failures across `checkout`, `gec`, and `wisp` reveals strong correlation around backend service dependencies and availability:

1. **GEC Service & Checkout PSP Discovery Correlation**:
   - In `checkout`, 3 tests failed due to timeouts waiting for specific PSP options (`BNLIITRR`, `BPPIITRRXXX`, `WOLLNLB1`) on the UI.
   - In `gec`, 44 tests failed with HTTP 500 errors on fee calculation endpoints.
   - *Correlation*: The failure of GEC endpoints in UAT directly impacts PSP retrieval and fee lookup in Checkout, causing PSP list rendering timeouts in the UI.

2. **Downstream Event Processing / Receipt Generation Issues**:
   - In `wisp`, 100% of failures stem from missing `receipt-ok` (`RT_SEND_SUCCESS`) events.
   - *Correlation*: Indicates an environment-wide backlog or failure in event streaming/processing queues (e.g., Event Hubs / Kafka / async workers responsible for posting receipt status events).

### Recommended Action Plan Across Suites
1. **Restore GEC Core Service**: Priority 1 action to fix GEC internal errors (HTTP 500), which will resolve GEC test failures and unblock PSP selection in Checkout tests.
2. **Inspect UAT Infrastructure Services**:
   - Check status and network access to SPID OneID (`idp.uat.oneid.pagopa.it`).
   - Check event streaming services for asynchronous receipt (`RT`) processing across WISP.