## Suite: checkout

# 1. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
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
The application returned a generic creditor institution error modal instead of the expected unknown payment error modal (`PAA_PAGAMENTO_SCONOSCIUTO`).

### Category
application bug

### Recommended action
Verify the backend error mapping logic for invalid notice codes in the specified range to ensure it correctly returns unknown payment status instead of service error.

---

# 2. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Payment authorization or execution failed during NPG card flow with Poste card configuration in authenticated context.

### Category
environment

### Recommended action
Check NPG gateway logs and mock service/sandbox responses for Poste card authorization failures during testing.

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Payment authorization or execution failed during NPG card flow with Poste card configuration in unauthenticated context.

### Category
environment

### Recommended action
Check NPG integration mocks and payment gateway connectivity for Poste payment method configuration.

---

## Common patterns
- **NPG Integration Failures**: Multiple tests executing payments with "Poste" cards failed with generic failure messages, indicating an issue with downstream NPG mock/sandbox payment processing for that provider.


## Suite: fdr3

No test failures found in the 'FDR-3' suite. Execution completed with all tests passing.


## Suite: gec

# 1. Recupero delle commissioni per CI, importo, metodo e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per CI, importo, metodo e singolo PSP`
- **message**: AssertionError: Expected 2 bundle options, got 0
- **trace**:
```
[... earlier frames omitted ...]
    assert len(ordered_bundles) == len(expected_rows), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Fee calculation service returned 0 bundle options instead of the expected 2.

### Category
test data

### Recommended action
Verify active bundles configuration and test setup data in GEC for the targeted PSP, CI, and payment method.

---

# 2. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Payment methods configured as forbidden for touchpoint `IO` (`CARDS-test`, `PAYPAL-test`) were returned in search results.

### Category
application bug

### Recommended action
Inspect filtering logic in GEC payment method search API when evaluating touchpoint constraints.

---

# 3. Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP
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
Actual GEC API response JSON did not match the expected static fixture payload.

### Category
test data

### Recommended action
Compare actual response body against expected fixture payload and update test expectations or system environment state.

---

# 4. Recupero delle commissioni per importo, metodo e touchpoint
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per importo, metodo e touchpoint`
- **message**: AssertionError: Expected 3 bundle options, got 2
- **trace**:
```
[... earlier frames omitted ...]
    assert len(ordered_bundles) == len(expected_rows), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
GEC returned 2 matching bundles instead of expected 3.

### Category
test data

### Recommended action
Check environment bundle configuration data for missing active test bundle matching criteria.

---

# 5. Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'PayPal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Returned payment methods array failed alphabetical ordering assertion due to case-sensitivity or unexpected sorting key logic (`Paypal` vs `PayPal`).

### Category
application bug

### Recommended action
Ensure GEC response sorting applies consistent case-insensitive locale sorting on payment method display names.

---

# 6. Recupero delle commissioni oltre il limite
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni oltre il limite`
- **message**: AssertionError: Expected 8 bundle options, got 6
- **trace**:
```
[... earlier frames omitted ...]
    assert len(ordered_bundles) == len(expected_rows), (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Returned bundle count (6) was less than expected (8).

### Category
test data

### Recommended action
Re-verify GEC database seed data for bundles matching queries beyond normal threshold limits.

---

# 7. Commissione inferiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Multi-notice fee calculation returned fewer bundle rows (1) than expected (2).

### Category
test data

### Recommended action
Inspect seed configuration for multi-notice test bundles in GEC database.

---

# 8. Recupero delle commissioni per CI, importo, touchpoint e singolo PSP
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
Fee query returned 0 bundles instead of 3 expected options.

### Category
test data

### Recommended action
Ensure test environment data contains necessary PSP touchpoint configuration and active bundles.

---

# 9. Ricerca con importo in intervallo per entrambi i metodi di pagamento di test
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
Payment method `PAYPAL-test` was returned as `DISABLED` instead of expected status `ENABLED`.

### Category
test data

### Recommended action
Update status of `PAYPAL-test` payment method configuration in target environment database to `ENABLED`.

---

# 10. Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundle rows returned when retrieving fees for specified PSP with multiple CI bundles.

### Category
test data

### Recommended action
Ensure valid active bundles exist in the test environment for specified PSP and CI parameters.

---

# 11. Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundle options returned for targeted PSP multi-attribute Cartesian product calculation.

### Category
test data

### Recommended action
Verify multi-attribute bundle rule setups in test environment GEC storage.

---

# 12. Più bundle disponibili ma ne viene restituito uno solo con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Query for specified PSP returned 0 bundles instead of at least 1 expected row.

### Category
test data

### Recommended action
Check test data setup for targeted PSP multi-notice bundles.

---

# 13. Commissione superiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Multi-notice fee query returned 1 bundle row instead of expected minimum of 2.

### Category
test data

### Recommended action
Ensure test environment GEC dataset contains required active comparison bundles.

---

# 14. Recupero delle commissioni per CI, importo, metodo e singolo PSP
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
Single PSP fee calculation returned zero bundle options.

### Category
test data

### Recommended action
Check PSP bundle mapping rules in GEC for the requested payment method and amount.

---

# 15. Commissione superiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Specified PSP multi-notice query returned no valid bundle options.

### Category
test data

### Recommended action
Verify bundle eligibility rules and date windows for specified PSP multi-notice scenarios.

---

# 16. Recupero delle commissioni per importo e metodo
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
Fee response contained 6 bundles instead of expected 8.

### Category
test data

### Recommended action
Audit environment bundle database to ensure all expected test bundles are populated and unexpired.

---

# 17. Commissione superiore alla somma delle commissioni con un solo PSP richiesto
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con un solo PSP richiesto`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Single-PSP multi-notice query returned zero bundle options.

### Category
test data

### Recommended action
Verify seed configuration for single PSP bundle options under multi-notice criteria.

---

# 18. Ricerca senza indicare il dispositivo utente
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca senza indicare il dispositivo utente`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'PayPal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Payment method search results were returned with incorrect/non-alphabetical ordering.

### Category
application bug

### Recommended action
Fix backend sorting algorithm for payment method search when user device is unmapped.

---

# 19. Commissione inferiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Query returned 0 bundle rows for specified PSP multi-notice fee calculation.

### Category
test data

### Recommended action
Seed required test bundles for specified PSP multi-notice scenarios in test database.

---

# 20. Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Forbidden test payment methods (`CARDS-test`, `PAYPAL-test`) were improperly included in search results for device type `WEB`.

### Category
application bug

### Recommended action
Fix filtering logic for excluded payment methods when user device `WEB` is specified.

---

## Common patterns
- **Missing or Incomplete Bundle Data**: The majority of failures stem from GEC bundle calculation endpoints returning fewer bundles than expected (often 0), indicating stale, missing, or misconfigured bundle test data in the environment database.
- **Alphabetical Sorting Bug**: Payment method search endpoint fails to return methods in alphabetical order due to case sensitivity handling.
- **Touchpoint/Device Filter Exclusion Bug**: Forbidden payment methods (`CARDS-test`, `PAYPAL-test`) are returned despite touchpoint or user device exclusions.


## Suite: wisp

# 1. Utente tenta due volte di pagare la stessa RPT ma la conversione al nuovo modello fallisce
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente tenta due volte di pagare la stessa RPT ma la conversione al nuovo modello fallisce`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
The expected `receipt-ok` event (`RT_SEND_SUCCESS`) was missing from event logs during double payment attempt conversion verification.

### Category
flaky

### Recommended action
Check event streaming/ingestion latency or async process timing before asserting receipt event presence.

---

# 2. L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
Async event `receipt-ok` with status `RT_SEND_SUCCESS` was not registered when paying RPT basket with stamp duty.

### Category
flaky

### Recommended action
Investigate async receipt delivery event delays and add polling retry logic around event log assertion.

---

# 3. Utente paga un pagamento singolo con due versamenti e nessuna marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con due versamenti e nessuna marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
```
### Root cause
Async event `receipt-ok` (`RT_SEND_SUCCESS`) was not emitted or received in time during WISP session completion check.

### Category
flaky

### Recommended action
Ensure event processing queue for receipt generation is functioning and introduce retry waits in step helper `check_event`.

---

## Common patterns
- **Missing Asynchronous Receipt Events**: All WISP failures share the exact same root cause: `check_wisp_session_timers_del_and_rts_were_sent` failed to find `receipt-ok` events with status `RT_SEND_SUCCESS`. This indicates async event processing lag or missing event propagation during test execution.


## Cross-suite correlation

Across the analyzed suites, failures cluster around three distinct systemic root cause patterns:

1. **Test Data / Environment Configuration Drift (GEC & Checkout)**:
   - **Pattern**: GEC suite failures are heavily driven by missing or un-seeded bundle data leading to empty/reduced bundle responses, along with misconfigured payment method status (`PAYPAL-test`). Checkout failures similarly trace back to invalid/unsupported configuration for specific payment cards ("Poste").
   - **Recommended Action**: Implement automated pre-test data seeding and environment validation checks to ensure required bundles, payment methods, and provider gateways are active before running integration suites.

2. **Backend API Validation & Logic Bugs (GEC & Checkout)**:
   - **Pattern**: Checkout exhibits an error mapping bug (showing creditor generic error instead of unknown payment modal). GEC exhibits repeated functional filtering bugs (forbidden methods returned for IO/WEB touchpoints) and sorting bugs (case-sensitive ordering mismatches).
   - **Recommended Action**: Log backend bug tickets for GEC touchpoint/device exclusion filters, payment method alphabetical sorting logic, and Checkout error code mapping.

3. **Asynchronous Event Processing / Race Conditions (WISP)**:
   - **Pattern**: 100% of WISP failures are caused by missing asynchronous `receipt-ok` (`RT_SEND_SUCCESS`) business process events during session verification steps.
   - **Recommended Action**: Update test utility step `check_event` to use eventual consistency polling (retry with timeout) rather than single-shot event checks to account for event stream processing latency.