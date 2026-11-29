## Suite: checkout

# 1. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Payment authorization failed unexpectedly on the gateway/NPG side for Poste card configuration, leading to a payment failure UI message.

### Category
application bug

### Recommended action
Check gateway/NPG logs for authorization failure reasons on Poste card payments and verify payment provider downstream connectivity.

---

# 2. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Payment authorization failed on NPG/gateway for unauthenticated Poste card payment flow.

### Category
application bug

### Recommended action
Verify NPG integrations and environment mock services for Poste card transactions.

---

# 3. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
The system returned a Creditor Institution timeout/error response instead of handling the unknown notice code correctly with PAA_PAGAMENTO_SCONOSCIUTO.

### Category
application bug

### Recommended action
Ensure mock services or backend APIs correctly map unknown notice codes to `PAA_PAGAMENTO_SCONOSCIUTO` instead of returning generic gateway/EC communication errors.

---

## Common patterns
- **Poste Card Payment Failures**: Multiple scenarios attempting to process payments with "Poste" card configurations received generic payment failures (`Il pagamento non è andato a buon fine`).

---

## Suite: fdr3

# 1. Verifica revisione dopo seconda pubblicazione
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Verifica revisione dopo seconda pubblicazione`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Aggiunta di 2 pagamenti alla revisione 2" è stato eseguito con successo... Codice di stato atteso 200 ma ottenuto 404: Flow with ID not found.
- **trace**:
```
File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
  assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
File "src/integration/fdr3/steps/feat_001_common_steps.py", line 100, in step_prior_scenario_executed
  context.execute_steps(steps_text)
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/runner.py", line 404, in execute_steps
  assert False, message
```
### Root cause
FDR-3 service returned HTTP 404 (`FDR-3001`: Flow not found) during dependency execution steps across reporting flow revisions.

### Category
application bug

### Recommended action
Investigate flow persistence and lifecycle handling in the FDR-3 service to ensure revisions do not lose flow reference.

---

# 2. Creazione del flusso e inserimento pagamenti preliminari
- **status**: broken
- **fullName**: `Cancellazione di un flusso di rendicontazione: Creazione del flusso e inserimento pagamenti preliminari`
- **message**: json.decoder.JSONDecodeError: Expecting value: line 21 column 18 (char 578)
- **trace**:
```
json.decoder.JSONDecodeError: Expecting value: line 21 column 18 (char 578)
```
### Root cause
Test fixture JSON payload or response parsing failed due to malformed JSON data.

### Category
test data

### Recommended action
Validate JSON payload files and backend response formats for line 21 syntax issues.

---

# 3. Creazione del flusso di rendicontazione per il test di aggiunta pagamenti
- **status**: broken
- **fullName**: `Aggiunta di pagamenti a un flusso di rendicontazione: Creazione del flusso di rendicontazione per il test di aggiunta pagamenti`
- **message**: json.decoder.JSONDecodeError: Expecting value: line 21 column 18 (char 578)
- **trace**:
```
json.decoder.JSONDecodeError: Expecting value: line 21 column 18 (char 578)
```
### Root cause
Test data file used during reporting flow creation contains invalid JSON syntax.

### Category
test data

### Recommended action
Fix syntax/formatting errors in the JSON payload template for FDR flow creation steps.

---

# 4. Aggiunta di 2 pagamenti invece di 1 nella revisione 3
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Aggiunta di 2 pagamenti invece di 1 nella revisione 3`
- **message**: AssertionError: FAILED SUB-STEP: E che lo scenario "Verifica revisione dopo seconda pubblicazione" è stato eseguito con successo... Codice di stato atteso 200 ma ottenuto 404: Flow with ID not found.
- **trace**:
```
File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
  assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
File "src/integration/fdr3/steps/feat_001_common_steps.py", line 100, in step_prior_scenario_executed
  context.execute_steps(steps_text)
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/runner.py", line 404, in execute_steps
  assert False, message
```
### Root cause
Target reporting flow ID was not found (HTTP 404 `FDR-3001`) during nested step execution.

### Category
application bug

### Recommended action
Check FDR-3 storage layer to verify why flows created in earlier revision steps are missing or expired.

---

# 5. Pubblicazione della revisione 2
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Pubblicazione della revisione 2`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Creazione della revisione 2 confermata" è stato eseguito con successo... Codice di stato atteso 200 ma ottenuto 404: Flow with ID not found.
- **trace**:
```
File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
  assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
File "src/integration/fdr3/steps/feat_001_common_steps.py", line 100, in step_prior_scenario_executed
  context.execute_steps(steps_text)
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/runner.py", line 404, in execute_steps
  assert False, message
```
### Root cause
FDR-3 flow reference missing (`FDR-3001` / HTTP 404) during flow revision publication chain.

### Category
application bug

### Recommended action
Review FDR-3 service database transaction boundaries and entity propagation across flow revision states.

---

## Common patterns
- **Flow Not Found (FDR-3001)**: Multiple dependent revision workflows fail because prerequisite reporting flows return HTTP 404.
- **Malformed JSON Data**: Invalid JSON structure (`JSONDecodeError` at line 21) blocking flow setup steps.

---

## Suite: wisp

# 1. L'utente paga un carrello con singola RPT con quattro versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con quattro versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
The expected `receipt-ok` event with status `RT_SEND_SUCCESS` was not emitted/recorded for the WISP payment session.

### Category
application bug

### Recommended action
Check asynchronous receipt (RT) processing and event hub/telemetry streaming for WISP payment flows.

---

# 2. Utente paga un pagamento singolo con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo con marca da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
Missing `receipt-ok` event (`RT_SEND_SUCCESS`) in event history after completing payment with a revenue stamp.

### Category
application bug

### Recommended action
Investigate RT dispatching worker and receipt generation services post-payment execution.

---

# 3. L'utente paga un carrello multibeneficiario con due RPT con un totale di cinque versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di cinque versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 197, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
Receipt confirmation events (`receipt-ok`) missing for multi-beneficiary RPT cart payment.

### Category
application bug

### Recommended action
Verify multi-beneficiary RT generation logic and ensure all beneficiary RTs trigger proper event logging.

---

# 4. L'utente paga un carrello con tre RPT, con quantita diverse di versamenti semplici e marche da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT, con quantita diverse di versamenti semplici e marche da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
`receipt-ok` event missing during event assertions for multi-RPT cart with mixed payment types and stamps.

### Category
application bug

### Recommended action
Ensure RT status listener service correctly indexes and updates events for complex multi-RPT transactions.

---

# 5. L'utente paga un carrello con tre RPT per un totale di cinque versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT per un totale di cinque versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
System failed to issue or log `receipt-ok` events for 3-RPT payment cart.

### Category
application bug

### Recommended action
Check backend RT queuing service latency or failure in forwarding successful receipts to event store.

---

# 6. Utente paga un pagamento singolo con nessun versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo con marca da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con nessun versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
`receipt-ok` event not logged following single payment containing only revenue stamps.

### Category
application bug

### Recommended action
Verify receipt generation flow specifically for standalone stamp payment transactions.

---

## Common patterns
- **Missing Receipt Events (`receipt-ok`)**: Across all failed WISP test cases, the system failed to produce or record the expected `receipt-ok` event (`RT_SEND_SUCCESS`), indicating a potential systematic breakdown in receipt processing/event publishing post-payment.

---

## Cross-suite correlation

Across the analyzed suites (`checkout`, `fdr3`, and `wisp`), failures exhibit distinct suite-level patterns rather than shared service dependencies:

1. **Receipt Generation & Event Publishing Failure (`wisp`)**: All failures in the `wisp` suite stem from a uniform issue where payment completion does not register the `receipt-ok` event (`RT_SEND_SUCCESS`). This points to an issue in the asynchronous RT (Ricevuta Telematica) generation or event transmission pipeline downstream of payment completion.
2. **Entity Lifecycle and Persistence Issues (`fdr3`)**: The `fdr3` failures consistently fail with HTTP 404 (`Flow not found`), indicating flow persistence issues across sequential lifecycle test steps, alongside static test data errors (`JSONDecodeError`).
3. **Payment Execution & Failure Handling (`checkout`)**: The `checkout` suite fails primarily on card payment processing (specifically Poste card integration) and unexpected error propagation when attempting notice lookup.

### Recommended overall action:
- Prioritize investigating the **WISP receipt/event pipeline** as 100% of WISP failures share a single failure point (`receipt-ok` event missing).
- Fix corrupted **JSON fixtures** in `fdr3` to unblock setup steps, then investigate FDR-3 backend session/database retention for flow revisions.
- Inspect **NPG gateway integrations for Poste cards** in `checkout` environments.