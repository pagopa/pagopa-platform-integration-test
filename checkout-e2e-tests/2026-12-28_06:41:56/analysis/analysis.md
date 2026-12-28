## Suite: checkout

# 1. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
```
### Root cause
The creditor institution mock returned a general error instead of the expected 'not found' status for an invalid notice code.

### Category
application bug

### Recommended action
Verify the creditor institution simulator mapping for the specified notice code range to ensure it returns the correct PAA_PAGAMENTO_SCONOSCIUTO fault.

---

# 2. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
```
### Root cause
The payment gateway rejected the 'Poste' card transaction, leading to a failure message on the checkout page.

### Category
environment

### Recommended action
Check NPG sandbox availability and configuration parameters for the 'Poste' card payment method.

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
```
### Root cause
Authenticated payment flow with 'Poste' card failed due to payment gateway rejection or session issues.

### Category
environment

### Recommended action
Ensure NPG test accounts and redirect URLs are properly configured for authenticated flows.

---

## Common patterns
- External dependencies (NPG gateway and Creditor Institution simulators) are returning unexpected error states, causing UI assertions to fail.

## Suite: fdr3
The execution was complete and no tests were unintentionally skipped, with zero test failures reported in the 'FDR-3' suite.

## Suite: gec

# 1. Ordinamento delle opzioni bundle per criterio e priorità onUsFirst -- @1.1
- **status**: failed
- **fullName**: `Ordinamento delle opzioni bundle nel recupero delle commissioni: Ordinamento delle opzioni bundle per criterio e priorità onUsFirst`
- **message**: AssertionError: Expected at least 3 bundle rows, got 2
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing fee bundle configurations in the database for the specific test scenario.

### Category
test data

### Recommended action
Seed the GEC database with the required bundle configurations matching the expected row count.

---

# 2. Recupero delle commissioni per CI, importo, touchpoint e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per CI, importo, touchpoint e singolo PSP`
- **message**: AssertionError: Expected 3 bundle options, got 0
- **trace**:
```
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Query returned no bundle options due to missing or misconfigured PSP/CI associations.

### Category
test data

### Recommended action
Verify and update test data setup scripts to ensure PSP-CI mappings are active for fee retrieval.

---

# 3. Più bundle disponibili ma ne viene restituito uno solo con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Absence of matching bundles for the specified PSP and multiple payment notices.

### Category
test data

### Recommended action
Add appropriate bundle configurations for the specified PSP in the test environment.

---

# 4. Bundle del creditore e avvisi di pagamento multipli con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing creditor bundle data for multi-notice requests with a targeted PSP.

### Category
test data

### Recommended action
Populate creditor bundles covering multi-notice test cases.

---

# 5. Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Case sensitivity or sorting logic discrepancy in the API response for payment methods ordering.

### Category
application bug

### Recommended action
Fix sorting implementation in the payment methods retrieval endpoint to ensure case-insensitive alphabetical ordering.

---

# 6. Ricerca con importo negativo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo negativo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Same sorting discrepancy as above in payment methods response.

### Category
application bug

### Recommended action
Ensure consistent alphabetical sorting in payment method list endpoints.

---

# 7. Bundle del creditore con più attributi e prodotto cartesiano restituito
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano restituito`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Incomplete cartesian product calculation or missing attributes in creditor bundle definitions.

### Category
test data

### Recommended action
Update test data to include all required attribute combinations for creditor bundles.

---

# 8. Bundle del creditore e avvisi di pagamento multipli
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing secondary bundle configuration for multi-notice payment scenarios.

### Category
test data

### Recommended action
Add corresponding secondary bundles in the test dataset.

---

# 9. Recupero delle commissioni per importo, metodo e touchpoint
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per importo, metodo e touchpoint`
- **message**: AssertionError: Expected 3 bundle options, got 2
- **trace**:
```
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
One expected bundle option is missing from the fee calculation response due to setup gaps.

### Category
test data

### Recommended action
Review and complete the bundle option records for the given import/method/touchpoint combination.

---

# 10. Commissione superiore alla somma delle commissioni con un solo PSP richiesto
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con un solo PSP richiesto`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing fee configuration matching the specific fee comparison criteria for the single PSP.

### Category
test data

### Recommended action
Insert appropriate bundle configurations for the fee comparison test case.

---

# 11. Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP: Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP`
- **message**: AssertionError: Response body mismatch for payload 'commissioni_ci_importo_metodo_touchpoint_response'
- **trace**:
```
    assert json.dumps(actual_body, sort_keys=True) == json.dumps(expected_payload, sort_keys=True), (
```
### Root cause
API response payload differs from the expected mock/contract payload structure.

### Category
application bug

### Recommended action
Align the GEC fee calculation response structure with the expected API specification.

---

# 12. Commissione inferiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Insufficient bundle rows returned for the lower-than-sum fee rule.

### Category
test data

### Recommended action
Add the secondary bundle required for the fee summation rule test.

---

# 13. Nessun bundle del creditore presente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Nessun bundle del creditore presente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing test data records simulating the absence of creditor bundles alongside default bundles.

### Category
test data

### Recommended action
Setup the correct baseline bundle records without creditor associations.

---

# 14. Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Alphabetical sorting bug in payment methods API response.

### Category
application bug

### Recommended action
Fix sorting logic in the payment methods service.

---

# 15. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Forbidden payment methods are incorrectly exposed when filtering by unconfigured touchpoints.

### Category
application bug

### Recommended action
Update filtering logic to strictly exclude forbidden methods for unconfigured touchpoints.

---

# 16. Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing test bundle configurations for single notice with multiple creditor bundles.

### Category
test data

### Recommended action
Populate the required multiple creditor bundles for the given PSP.

---

# 17. Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
Payment method status is not correctly evaluated as DISABLED when out of range for PAYPAL-test.

### Category
application bug

### Recommended action
Fix boundary condition evaluation for payment method status based on amount ranges.

---

# 18. Commissione superiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing bundle data for fee summation rules.

### Category
test data

### Recommended action
Add the missing bundle configuration to satisfy the fee summation test.

---

# 19. Bundle del creditore multipli con codice EC di un avviso non corrispondente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con codice EC di un avviso non corrispondente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Incomplete test data setup for non-matching EC codes with multiple creditor bundles.

### Category
test data

### Recommended action
Provision the necessary test bundles with mismatched EC codes.

---

# 20. Commissione superiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing bundle entry for the specified PSP in fee comparison scenarios.

### Category
test data

### Recommended action
Configure the required bundle for the specified PSP.

---

## Common patterns
- GEC suite failures are predominantly driven by missing test data (bundle configurations, PSP-CI associations) and specific application logic issues around sorting, filtering, and boundary checks.

## Suite: wisp

# 1. L'utente paga un carrello con tre RPT per un totale di cinque versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT per un totale di cinque versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
The receipt-ok (RT_SEND_SUCCESS) event was not generated, indicating the payment flow did not complete end-to-end or notification failed.

### Category
application bug

### Recommended action
 Inspect WISP and Nodo event logs to trace why the receipt was not successfully sent/processed for multi-RPT carts.

---

# 2. L'utente paga un carrello con cinque RPT con un versamento ciascuna
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con cinque RPT con un versamento ciascuna`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Missing receipt-ok event for cart payment with five RPTs.

### Category
application bug

### Recommended action
Check async notification queues for WISP cart completions.

---

# 3. L'utente paga un carrello con tre RPT, con quantita diverse di versamenti semplici e marche da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT, con quantita diverse di versamenti semplici e marche da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Receipt transmission failed for cart containing stamp duties (marche da bollo).

### Category
application bug

### Recommended action
Verify stamp duty handling and receipt generation logic in WISP for complex carts.

---

# 4. L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Multi-beneficiary cart payment failed to trigger the receipt-ok event.

### Category
application bug

### Recommended action
Debug multi-beneficiary flow event propagation in WISP backend.

---

# 5. L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Receipt-ok event missing for single RPT cart with stamp duty.

### Category
application bug

### Recommended action
Check WISP integration logs for stamp duty cart receipt delivery errors.

---

# 6. L'utente paga un carrello con due RPT senza marca da bollo di cui una gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT senza marca da bollo di cui una gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
                        f'There are not events with business process {business_process}.')
```
### Root cause
Cart payment involving an existing GPD debt position failed to complete the receipt notification step.

### Category
application bug

### Recommended action
Investigate GPD synchronization and WISP receipt generation for pre-existing debt positions.

---

## Common patterns
- All WISP failures consistently stem from missing `receipt-ok` (`RT_SEND_SUCCESS`) events during cart payment flows, pointing to a systemic issue in receipt dispatch or event tracking for `nodoInviaCarrelloRPT`.

## Cross-suite correlation
- **External Mock / Simulator Reliability**: Failures in `checkout` and `wisp` indicate that end-to-end flows are breaking due to downstream mock/simulator responses or missing event acknowledgments (e.g., receipt sending).
- **Test Data Maintenance**: The `gec` suite suffers heavily from missing database configurations and test data entities, requiring an automated seeding overhaul.
- **API Contract Drift**: Both `gec` and `checkout` exhibit assertion mismatches on response bodies and error headers, pointing to potential drift between expected test assertions and current microservice implementations.