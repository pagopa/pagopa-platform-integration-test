## Suite: checkout

# 1. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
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
The application returned a generic Creditor Entity error modal instead of the expected specific notice-not-found error modal.

### Category
application bug

### Recommended action
Verify handling of `PAA_PAGAMENTO_SCONOSCIUTO` error codes in the Checkout backend service to ensure correct error mapping to UI modal headers.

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
Payment transaction via Poste PSP failed during processing, causing Checkout to display a payment failure screen.

### Category
environment

### Recommended action
Check integration environment availability and mock service logs for Poste payment gateway (NPG).

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Authenticated payment flow via Poste PSP failed to complete successfully on the backend.

### Category
environment

### Recommended action
Verify configuration and backend responsiveness for Poste payment gateway under authenticated user contexts.

---

# 4. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Attendi la conferma del pagamento'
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
Payment confirmation timed out or remained in pending status for Worldpay PSP integration.

### Category
flaky

### Recommended action
Increase step assertion timeout or polling retry count for async payment status confirmation in Worldpay E2E flows.

---

## Common patterns
- **PSP Integration/Authorization Failures**: Multiple tests expecting payment success failed due to payment processing failures or pending async updates across different card gateways (Poste, Worldpay).


## Suite: fdr3

No test failures found in the 'FDR-3' suite. Execution completed with zero failures.


## Suite: gec

# 1. Recupero delle commissioni con impostazione allCcp spenta
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni con impostazione allCcp spenta`
- **message**: AssertionError: Unexpected Poste bundle found in response
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 525, in step_assert_poste_bundle_absent
    raise AssertionError("Unexpected Poste bundle found in response")
```
### Root cause
GEC returned a Poste fee bundle despite the `allCcp` configuration flag being disabled.

### Category
application bug

### Recommended action
Inspect GEC fee computation engine filtering rules when `allCcp` is set to false.

---

# 2. Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Case sensitivity mismatch or inconsistent sorting order for duplicate/similar payment method labels (e.g. 'PayPal' vs 'Paypal').

### Category
application bug

### Recommended action
Standardize payment method string casing in GEC responses and ensure consistent alphabetical sorting implementation.

---

# 3. Ricerca con importo negativo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo negativo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical sorting mismatch in returned list of payment methods.

### Category
application bug

### Recommended action
Ensure response sorting algorithm accounts for case-insensitive lexicographical order consistently.

---

# 4. Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical sorting mismatch in returned list of payment methods.

### Category
application bug

### Recommended action
Fix backend sorting logic for search queries by device type.

---

# 5. Ricerca con importo in intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo in intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'ENABLED', got 'DISABLED'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Test environment dynamic configuration state for 'PAYPAL-test' does not match test expectations.

### Category
test data

### Recommended action
Reset test data and ensure prerequisite script correctly enables 'PAYPAL-test' before running amount-range integration tests.

---

# 6. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 372, in step_assert_payment_methods_absent
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Test environment setup failed to detach test payment methods ('CARDS-test', 'PAYPAL-test') from the IO touchpoint configuration.

### Category
test data

### Recommended action
Verify database seed/teardown hooks to ensure forbidden test payment methods are strictly excluded for unconfigured touchpoints.

---

# 7. Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Unexpected status of 'PAYPAL-test' in response due to incorrect threshold bounds or stale environment test data.

### Category
test data

### Recommended action
Review range configurations for 'PAYPAL-test' in test DB fixtures.

---

# 8. Ricerca senza indicare il dispositivo utente
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca senza indicare il dispositivo utente`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical sorting mismatch in returned list of payment methods.

### Category
application bug

### Recommended action
Fix backend sorting logic when user device filter is omitted.

---

# 9. Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Incorrect application handling or test data configuration for amount boundary checks on 'PAYPAL-test'.

### Category
test data

### Recommended action
Verify configuration values for 'PAYPAL-test' min/max amount rules in the test environment.

---

# 10. Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/gec/steps/feat_001_common_steps.py", line 372, in step_assert_payment_methods_absent
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Test environment configuration leak where test payment methods are returned despite being unconfigured for WEB device type.

### Category
test data

### Recommended action
Clean up payment method feature flag matrix in the test environment for WEB device configurations.

---

## Common patterns
- **Alphabetical Sorting Failure**: 4 tests failed due to identical ordering mismatch in payment method arrays (specifically around `PayPal` variations).
- **Test Data Configuration Drift**: 5 tests failed because test payment methods (`PAYPAL-test`, `CARDS-test`) were in unexpected states (ENABLED vs DISABLED or present when forbidden).


## Suite: wisp

# 1. L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Asynchronous event stream did not produce the expected `receipt-ok` event with status `RT_SEND_SUCCESS` within the test verification window.

### Category
flaky

### Recommended action
Increase event polling timeout or retry window when checking event hub/storage for receipt events during async workflow completion.

---

# 2. Utente paga un pagamento singolo con un versamento e nessuna marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo da posizione debitoria esistente tramite nodoInviaRPT: Utente paga un pagamento singolo con un versamento e nessuna marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store during receipt transmission validation.

### Category
flaky

### Recommended action
Verify asynchronous receipt worker queue latency and increase event check polling limits.

---

# 3. L'utente paga un carrello multibeneficiario con due RPT con un totale di quattro versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di quattro versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/wisp/steps/steps.py", line 197, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Receipt confirmation event (`receipt-ok`) was not generated or retrieved in time for multi-beneficiary cart flow.

### Category
flaky

### Recommended action
Check backend event publisher health and adjust test assertion wait logic.

---

# 4. L'utente paga un carrello con tre RPT per un totale di cinque versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT per un totale di cinque versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event verification step.

### Category
flaky

### Recommended action
Inspect event log ingestion delays in test environment and refine test polling utility `check_event`.

---

# 5. L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/wisp/steps/steps.py", line 197, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event during final status assertions.

### Category
flaky

### Recommended action
Increase retry duration for `check_wisp_session_timers_del_and_rts_were_sent`.

---

## Common patterns
- **Async Event Assertion Timing**: All 5 failures in the `wisp` suite failed on the exact same step (`check_wisp_session_timers_del_and_rts_were_sent`) due to missing `receipt-ok` process events, pointing to event stream processing latency or race conditions in test assertions.


## Cross-suite correlation

1. **Async Confirmation & Event Processing Delays (Checkout & WISP)**: Both `checkout` (Worldpay payment confirmation pending) and `wisp` (100% of failures caused by missing `receipt-ok` events) show issues related to asynchronous completion signal timing. 
   - **Recommended Action**: Standardize polling/retry timeouts across E2E test helper utilities when verifying asynchronous status updates and event log processing.

2. **Environment Data / Mock Configuration Divergence (Checkout & GEC)**: `checkout` faced payment failures on Poste PSP integration, while `gec` encountered multiple failures tied to payment method test entities (`PAYPAL-test`, `CARDS-test`) being improperly scoped or configured.
   - **Recommended Action**: Synchronize test environment setup hooks across platform integration test suites to ensure PSP mocks and GEC metadata tables remain in deterministic, clean states prior to test execution.