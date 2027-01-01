## Suite: checkout

# 1. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Payment transaction failed downstream during NPG/Poste processing, causing Checkout to display a payment failure result page instead of success.

### Category
environment

### Recommended action
Check NPG gateway logs and test provider availability for Poste card payments in UAT environment.

---

# 2. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemas nella risposta'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Creditor Entity (EC) mock/service timed out or threw an unexpected error, causing a generic EC error modal instead of the specific unknown payment modal.

### Category
environment

### Recommended action
Verify Creditor Entity mock/simulator availability and verify response handling for notice code range checks.

---

# 3. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#psp-radio-WOLLNLB1' after 5000 ms (url: https://uat.checkout.pagopa.it/lista-psp)
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 188, in step_select_psp
    locate_and_click(page, f"#psp-radio-{psp_id}")
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
PSP `WOLLNLB1` radio element was not present or visible on the `/lista-psp` page within the 5-second timeout window.

### Category
flaky

### Recommended action
Check if the Worldpay PSP option is conditionally missing due to GEC configuration or increase element wait timeout.

---

# 4. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Authenticated payment flow via Poste card configuration failed during execution, returning a failure page.

### Category
environment

### Recommended action
Investigate NPG service logs for authenticated Poste card integration in UAT.

---

# 5. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#psp-radio-WOLLNLB1' after 5000 ms (url: https://uat.checkout.pagopa.it/lista-psp)
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 188, in step_select_psp
    locate_and_click(page, f"#psp-radio-{psp_id}")
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
PSP `WOLLNLB1` radio element was not rendered on the `/lista-psp` page within timeout limit.

### Category
flaky

### Recommended action
Ensure PSP list loading is completed before locating the radio button or check baseline test data for Worldpay PSP.

---

## Common patterns
- **NPG / Payment Gateway failures**: Card payments using Poste configuration fail at the final confirmation step across both guest and authenticated scenarios.
- **Missing UI elements / PSP list timing out**: UI locator timeouts on specific PSP selection elements (`WOLLNLB1`), indicating potential dynamic rendering delays or missing test data configurations in target environments.

---

## Suite: fdr3

No test failures found in the 'FDR-3' suite. Execution was complete and no tests were skipped.

---

## Suite: gec

# 1. Ordinamento delle opzioni bundle per criterio e priorità onUsFirst -- @1.2
- **status**: failed
- **fullName**: `Ordinamento delle opzioni bundle nel recupero delle commissioni: Ordinamento delle opzioni bundle per criterio e priorità onUsFirst`
- **message**: AssertionError: Expected at least 3 bundle rows, got 2
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC fee calculator returned fewer bundle options than expected by test baseline configuration.

### Category
test data

### Recommended action
Update test bundle configurations or adjust test expectations to match current environment rules.

---

# 2. Recupero delle commissioni per CI, importo, metodo e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP: Recupero delle commissioni per CI, importo, metodo e singolo PSP`
- **message**: AssertionError: Expected 2 bundle options, got 0
- **trace**:
```
[... earlier frames omitted ...]
    assert len(ordered_bundles) == len(expected_rows), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
No bundle options were returned for the specific Creditor Institution and PSP parameters.

### Category
test data

### Recommended action
Verify bundle validity dates and applicability rules in GEC database for the target PSP.

---

# 3. Recupero delle commissioni per importo e metodo
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per importo e metodo`
- **message**: AssertionError: Expected 8 bundle options, got 6
- **trace**:
```
[... earlier frames omitted ...]
    assert len(ordered_bundles) == len(expected_rows), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Mismatch between active bundles in the environment and hardcoded expected bundle count in test fixtures.

### Category
test data

### Recommended action
Synchronize GEC database seeds with test assertion fixtures.

---

# 4. Bundle del creditore e avvisi di pagamento multipli
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Multi-notice fee calculation engine returned fewer bundles than expected.

### Category
test data

### Recommended action
Ensure required creditor bundles exist for all test notices in the test suite setup.

---

# 5. Bundle del creditore multipli con codice EC di un avviso non corrispondente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con codice EC di un avviso non corrispondente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Mismatch between calculated bundle results and baseline expected counts.

### Category
test data

### Recommended action
Audit bundle configurations for multi-notice test cases.

---

# 6. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Test payment methods (`CARDS-test`, `PAYPAL-test`) were unexpectedly included in response for IO touchpoint.

### Category
application bug

### Recommended action
Investigate GEC touchpoint filtering logic to ensure test payment methods configured as excluded are properly filtered.

---

# 7. Ricerca con importo in intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo in intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'ENABLED', got 'DISABLED'
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
`PAYPAL-test` payment method state in the environment is `DISABLED` instead of expected `ENABLED`.

### Category
test data

### Recommended action
Enable `PAYPAL-test` payment method in GEC environment prior to running integration tests.

---

# 8. Commissione superiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fee calculation engine returned fewer bundles than required by test assertion.

### Category
test data

### Recommended action
Check environment baseline data for multi-notice fee calculation tests.

---

# 9. Commissione inferiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No active bundles matched the specific PSP fee query for multiple payment notices.

### Category
test data

### Recommended action
Seed required PSP multi-notice bundles into GEC test DB.

---

# 10. Commissione superiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundles were returned for target PSP in multi-notice fee calculation.

### Category
test data

### Recommended action
Ensure target PSP bundles exist in database configuration.

---

# 11. Bundle del creditore con più attributi e prodotto cartesiano restituito
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano restituito`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing expected bundle data combinations in calculation output.

### Category
test data

### Recommended action
Verify multi-attribute bundle rule setups.

---

# 12. Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fee engine yielded 0 bundles for specified PSP multi-attribute scenario.

### Category
test data

### Recommended action
Check database configuration for PSP-specific multi-attribute bundles.

---

# 13. Nessun bundle del creditore presente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Nessun bundle del creditore presente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fewer global bundles returned than test threshold expects.

### Category
test data

### Recommended action
Re-evaluate static bundle count assertions against dynamic environment state.

---

# 14. Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Zero bundles found for single-notice query with specified PSP.

### Category
test data

### Recommended action
Verify bundle configurations for target PSP in test environment.

---

# 15. Ricerca con importo negativo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo negativo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical sorting check failed because payment methods contain mixed case strings ('Paypal' vs 'PayPal') and 'Carte' is placed first instead of sorted alphabetically.

### Category
application bug

### Recommended action
Fix sorting logic in GEC API implementation to ensure case-insensitive alphabetical ordering.

---

# 16. Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP: Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP`
- **message**: AssertionError: Response body mismatch for payload 'commissioni_ci_importo_metodo_touchpoint_response'
- **trace**:
```
[... earlier frames omitted ...]
    assert json.dumps(actual_body, sort_keys=True) == json.dumps(expected_payload, sort_keys=True), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
API response payload does not strictly match reference JSON payload file.

### Category
test data

### Recommended action
Update snapshot payload baseline file to reflect recent schema or response field updates.

---

# 17. Bundle del creditore multipli con un solo avviso di pagamento
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Insufficient bundle rows returned for single-notice evaluation.

### Category
test data

### Recommended action
Check environment seed data for creditor bundles.

---

# 18. Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Payment method list returned by GEC API violates case-insensitive alphabetical sorting expectations.

### Category
application bug

### Recommended action
Standardize payment method sorting and case normalization in the response handler.

---

# 19. Recupero delle commissioni per CI, importo, touchpoint e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per CI, importo, touchpoint e singolo PSP`
- **message**: AssertionError: Expected 3 bundle options, got 0
- **trace**:
```
[... earlier frames omitted ...]
    assert len(ordered_bundles) == len(expected_rows), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
No active fee bundles found for specified CI, touchpoint, and PSP combination.

### Category
test data

### Recommended action
Refresh test database seeds for CI/PSP/Touchpoint bundles.

---

# 20. Più bundle disponibili ma ne viene restituito uno solo per PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo per PSP`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fee engine returned 1 bundle row instead of at least 2.

### Category
test data

### Recommended action
Ensure multiple bundles per PSP are configured in the target environment.

---

## Common patterns
- **Missing or stale Bundle Test Data**: The vast majority of GEC failures stem from missing, expired, or incomplete bundle data setup in the environment database (`Expected X bundle options, got Y`).
- **Payment Method Sorting & Filtering Bugs**: API failures regarding alphabetical ordering ('Carte' placed first, case mismatch on 'PayPal' vs 'Paypal') and touchpoint inclusion indicate application-level logic issues in response serialization/sorting.

---

## Suite: wisp

# 1. Utente paga un pagamento singolo con tre versamenti e nessuna marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con tre versamenti e nessuna marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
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
Event streaming/logging pipeline did not produce or publish the expected `receipt-ok` event (`RT_SEND_SUCCESS`) following payment.

### Category
environment

### Recommended action
Verify event hub consumer/producer pipelines and WISP session event logger status in test environment.

---

# 2. L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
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
Receipt confirmation event (`receipt-ok`) was not detected in telemetry/event storage.

### Category
environment

### Recommended action
Inspect event store/stream indexing latency and check RT sending service health.

---

# 3. L'utente paga un carrello multibeneficiario con due RPT con un totale di cinque versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di cinque versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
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
Missing `receipt-ok` event in event stream following multi-beneficiary cart checkout.

### Category
environment

### Recommended action
Check RT transmission worker for multi-RPT handling and audit event bus delivery.

---

# 4. L'utente paga un carrello multibeneficiario con due RPT con un totale di due versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di due versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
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
No event with business process `receipt-ok` logged for the session.

### Category
environment

### Recommended action
Verify asynchronous receipt generation flow and event publishing infrastructure.

---

# 5. Utente paga un pagamento singolo con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo con marca da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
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
 missing `receipt-ok` / `RT_SEND_SUCCESS` event in WISP session verification.

### Category
environment

### Recommended action
Audit event streaming pipeline to ensure RT completion events are correctly ingested and readable by test assertions.

---

## Common patterns
- **Systemic Failure in Receipt Event Ingestion/Generation**: All 5 failures in the `wisp` suite consistently fail at `check_wisp_session_timers_del_and_rts_were_sent` due to a missing `receipt-ok` business process event with status `RT_SEND_SUCCESS`. This indicates an environment-wide outage or delay in the receipt dispatching/event-logging pipeline.

---

## Cross-suite correlation

Analyzing the failure reports across suites reveals three overarching system-level issues:

1. **Environment Infrastructure & Asynchronous Event Processing Outages**:
   - **WISP & Checkout Suites**: Both suites exhibit failures related to downstream asynchronous process handling and payment completion. `wisp` suffers from a suite-wide failure where receipt confirmation events (`receipt-ok` / `RT_SEND_SUCCESS`) are not recorded. Concurrently, `checkout` encounters failures during payment completion ("Il pagamento non è andato a buon fine") and Creditor Entity modal errors.
   - **Recommended Action**: Inspect the messaging/event stream pipeline (e.g., Event Hubs / Kafka consumers) for WISP receipt events and check the health/connectivity of payment gateway integrations (NPG / Poste) in the UAT environment.

2. **Test Data Drift in GEC Database**:
   - **GEC & Checkout Suites**: The `gec` suite suffers from widespread assertions failing on expected bundle counts (`Expected X bundle options, got Y`), which directly correlates with the `checkout` suite failing to locate specific PSP options (`#psp-radio-WOLLNLB1`).
   - **Recommended Action**: Re-seed and re-synchronize active PSP bundle contracts, fee configurations, and test payment method states (`PAYPAL-test`) in the GEC environment database to align with the automated test suite baselines.

3. **Application Sorting & Filtering Logic Deficiencies**:
   - **GEC Suite**: Independent of test data issues, GEC exhibits recurring application-level bugs where returned payment methods are improperly sorted (e.g., 'Carte' appearing first, inconsistent string casing for 'PayPal' vs 'Paypal') and touchpoint inclusion rules are violated.
   - **Recommended Action**: Open a defect for the core GEC backend team to standardize response normalization and case-insensitive alphabetical sorting across payment method search APIs.