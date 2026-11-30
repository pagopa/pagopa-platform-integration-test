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
The payment attempt failed at the gateway/NPG level for card brand "Poste", returning an unexpected failure message instead of success confirmation.

### Category
application bug

### Recommended action
Inspect NPG payment gateway backend logs for the transaction ID to identify why the Poste card configuration transaction was rejected.

---

# 2. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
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
The backend downstream service returned a creditor entity timeout/error instead of handling the invalid notice code with `PAA_PAGAMENTO_SCONOSCIUTO`.

### Category
environment

### Recommended action
Check mock/stub responsiveness for the Creditor Entity in the test environment to ensure deterministic unknown notice responses.

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
The unauthenticated payment scenario for card brand "Poste" also failed during authorization processing.

### Category
application bug

### Recommended action
Verify NPG test environment credentials and backend authorization handlers for Poste card configurations.

---

## Common patterns
- **Poste Card Failure**: Both authenticated and unauthenticated test flows for "Poste" card payments consistently fail during authorization/completion.

---

## Suite: fdr3

# 1. Aggiunta di 2 pagamenti alla revisione 2
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Aggiunta di 2 pagamenti alla revisione 2`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Verifica revisione dopo prima pubblicazione" è stato eseguito con successo... Codice di stato atteso 200 ma ottenuto 404: Flow with ID [2026-11-3088888888888-064438084164] not found.
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status
```
### Root cause
The flow entity was not persisted or was deleted prior to execution, causing prerequisite sub-steps expecting HTTP 200 to fail with 404 (`FDR-3001`).

### Category
environment

### Recommended action
Verify database state persistence and lifecycle management for reporting flows in the FDR-3 test environment.

---

# 2. Aggiunta di 2 pagamenti invece di 1 nella revisione 3
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Aggiunta di 2 pagamenti invece di 1 nella revisione 3`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Verifica revisione dopo prima pubblicazione" è stato eseguito con successo... Codice di stato atteso 200 ma ottenuto 404: Flow with ID [2026-11-3088888888888-064439789885] not found.
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status
```
### Root cause
Cascading prerequisite failure; downstream step failed because the underlying reporting flow instance returned 404 (`FDR-3001`).

### Category
environment

### Recommended action
Ensure setup steps properly create and verify reporting flows before sub-step execution.

---

# 3. Tentativo di pubblicazione della revisione 3 non valido
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Tentativo di pubblicazione della revisione 3 non valido`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Verifica revisione dopo prima pubblicazione" è stato eseguito con successo... Codice di stato atteso 200 ma ottenuto 404: Flow with ID [2026-11-3088888888888-064440220412] not found.
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status
```
### Root cause
Prerequisite workflow scenario failed due to missing reporting flow entity (404 `FDR-3001`).

### Category
environment

### Recommended action
Investigate FDR-3 service storage layer to ensure newly generated flow IDs are available immediately.

---

## Common patterns
- **FDR-3001 Flow Not Found**: Cascading failures in multi-revision test workflows caused by reporting flows returning HTTP 404 on initial validation steps.

---

## Suite: wisp

# 1. L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
The backend event hub / logging system did not record a `receipt-ok` event (`RT_SEND_SUCCESS`) following payment redirection.

### Category
application bug

### Recommended action
Check the event store service and asynchronous receipt processing worker for missing `RT_SEND_SUCCESS` event publications.

---

# 2. Utente paga un pagamento singolo con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo con marca da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con due versamenti semplici e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
Receipt generation or delivery failed to trigger the required `receipt-ok` event during single RPT execution.

### Category
application bug

### Recommended action
Verify receipt generation logic for single RPTs containing revenue stamps.

---

# 3. Utente esegue un primo reindirizzamento, poi ripete il reindirizzamento e completa il flusso di pagamento
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente esegue un primo reindirizzamento, poi ripete il reindirizzamento e completa il flusso di pagamento`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "src/integration/wisp/steps/steps.py", line 184, in user_redirected_again_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
Re-redirection flow completed without generating the `receipt-ok` telemetry event.

### Category
application bug

### Recommended action
Ensure session timer deletion and RT dispatch logic are correctly invoked when handling duplicate checkout redirects.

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
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
Multi-RPT cart processing failed to emit expected `receipt-ok` business events.

### Category
application bug

### Recommended action
Inspect event streaming component for failures in propagating receipt events for multi-RPT transactions.

---

## Common patterns
- **Missing `receipt-ok` Events**: Across all WISP scenarios, tests fail because `check_wisp_session_timers_del_and_rts_were_sent` cannot locate `receipt-ok` events (`RT_SEND_SUCCESS`), indicating a systematic event dispatch or event store latency issue.

---

## Cross-suite correlation

1. **Payment Execution & Event Flow Disruptions (checkout & wisp)**:
   - Both `checkout` and `wisp` suites exhibit downstream failures post-payment authorization. While `checkout` experiences payment completion failures ('Il pagamento non è andato a buon fine'), `wisp` fails to verify corresponding successful receipt events (`RT_SEND_SUCCESS`). This points to potential integration failures between the payment gateway (NPG) and the receipt/event distribution subsystem.

2. **Backend Persistence & State Failures (fdr3 & checkout)**:
   - `fdr3` failures stem from entities not being found (`404 FDR-3001`), and `checkout` experienced backend failure responses ('L’Ente Creditore sta avendo problemi nella risposta'). Both indicate infrastructure/stub instability or database latency in the shared execution environment.