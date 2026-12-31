## Suite: checkout

# 1. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
The payment gateway rejected the "Poste" card transaction, resulting in a failure message instead of success.

### Category
application bug

### Recommended action
Verify NPG sandbox integration and mock configurations for "Poste" card payments.

---

# 2. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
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
The creditor institution node returned a generic communication error instead of the expected unknown payment error code.

### Category
environment

### Recommended action
Check the upstream mock responses for invalid notice codes to ensure proper error mapping.

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Intermittent or persistent failure in completing "Poste" card transactions through the payment gateway.

### Category
application bug

### Recommended action
Investigate NPG payment authorization logs for "Poste" branded cards.

---

## Suite: fdr3

Execution was complete and no tests were unintentionally skipped, with zero test failures reported.

## Suite: gec

# 1. Commissione superiore alla somma delle commissioni con un solo PSP richiesto
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con un solo PSP richiesto`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC failed to return any bundle rows for the specified PSP configuration and multi-notice fee calculation.

### Category
test data

### Recommended action
Check GEC fee configuration data and bundle associations for the test PSPs.

---

# 2. Bundle del creditore multipli con un solo avviso di pagamento
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fewer creditor bundles were returned than expected due to outdated or missing test data entries.

### Category
test data

### Recommended action
Update test data setups to ensure multiple creditor bundles are active for the test creditor institution.

---

# 3. Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Payment methods configured as forbidden were returned during the search query for the WEB user device.

### Category
application bug

### Recommended action
Review touchpoint and user device filtering logic in the payment methods search service.

---

# 4. Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Cartesian product query for creditor bundles with multiple attributes yielded no results.

### Category
test data

### Recommended action
Verify attribute mappings and bundle configurations for the target creditor institution and PSP.

---

# 5. Recupero delle commissioni oltre il limite
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni oltre il limite`
- **message**: AssertionError: Expected 8 bundle options, got 6
- **trace**:
```
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Pagination or limit constraints truncated the returned bundle options unexpectedly.

### Category
application bug

### Recommended action
Inspect limit handling in the fee calculation service to ensure all valid options are retrieved.

---

# 6. Ricerca senza indicare il dispositivo utente
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca senza indicare il dispositivo utente`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Sorting logic failed to handle case sensitivity or duplicate entries correctly, resulting in misordered payment methods.

### Category
application bug

### Recommended action
Fix sorting implementation in the payment methods API to ensure case-insensitive alphabetical ordering.

---

# 7. Bundle del creditore e avvisi di pagamento multipli con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundle rows returned for multiple payment notices with a specified PSP.

### Category
test data

### Recommended action
Ensure test PSPs have active bundles configured for multi-notice scenarios.

---

# 8. Ricerca con importo in intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo in intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'ENABLED', got 'DISABLED'
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
The PAYPAL-test payment method was disabled in the environment configuration during the test run.

### Category
environment

### Recommended action
Check environment configuration and ensure test payment methods remain enabled.

---

# 9. Bundle del creditore multipli con codice EC di un avviso non corrispondente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con codice EC di un avviso non corrispondente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Mismatch in creditor institution codes led to fewer bundle rows being matched and returned.

### Category
test data

### Recommended action
Verify creditor institution identifiers used in multi-notice bundle test data.

---

# 10. Più bundle disponibili ma ne viene restituito uno solo con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Zero bundle rows returned instead of the expected filtered results for the specified PSP.

### Category
test data

### Recommended action
Review test data configurations for PSP-specific bundle availability.

---

# 11. Recupero delle commissioni per CI, importo, metodo e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP: Recupero delle commissioni per CI, importo, metodo e singolo PSP`
- **message**: AssertionError: Expected 2 bundle options, got 0
- **trace**:
```
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
No bundle options were returned for the specific combination of creditor institution, amount, method, and PSP.

### Category
test data

### Recommended action
Verify that the test database contains active bundles matching the requested parameters.

---

# 12. Ordinamento delle opzioni bundle per criterio e priorità onUsFirst -- @1.4
- **status**: failed
- **fullName**: `Ordinamento delle opzioni bundle nel recupero delle commissioni: Ordinamento delle opzioni bundle per criterio e priorità onUsFirst`
- **message**: AssertionError: Expected at least 3 bundle rows, got 2
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Insufficient bundle rows returned to validate the `onUsFirst` priority sorting criteria.

### Category
test data

### Recommended action
Add additional test bundles to meet the minimum row requirement for priority sorting tests.

---

# 13. Bundle del creditore e avvisi di pagamento multipli
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Only a single bundle row was returned for multi-notice queries requiring multiple rows.

### Category
test data

### Recommended action
Populate additional creditor bundles for multi-notice test cases.

---

# 14. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Forbidden payment methods were incorrectly included in the search results for the IO touchpoint.

### Category
application bug

### Recommended action
Ensure touchpoint-based filtering correctly excludes unauthorized payment methods.

---

# 15. Recupero delle commissioni per importo, metodo e touchpoint
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per importo, metodo e touchpoint`
- **message**: AssertionError: Expected 3 bundle options, got 2
- **trace**:
```
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Fewer bundle options returned than expected when filtering by amount, method, and touchpoint.

### Category
test data

### Recommended action
Check touchpoint-specific bundle configurations in the test environment.

---

# 16. Commissione inferiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundle rows returned for the specific PSP fee comparison test case.

### Category
test data

### Recommended action
Verify bundle setup for PSP fee summation rules.

---

# 17. Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Payment method list returned by the API is not strictly sorted alphabetically.

### Category
application bug

### Recommended action
Fix sorting logic in the payment methods response mapper.

---

# 18. Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Query returned zero bundle rows for a single payment notice with specified PSP and multiple creditor bundles.

### Category
test data

### Recommended action
Check test data setup for single-notice multi-bundle configurations.

---

# 19. Nessun bundle del creditore presente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Nessun bundle del creditore presente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Unexpected number of bundle rows returned when testing scenarios with missing creditor bundles.

### Category
test data

### Recommended action
Adjust test expectations or test data to match the absence of creditor bundles correctly.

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
No bundle rows returned for the fee comparison test case with a specified PSP.

### Category
test data

### Recommended action
Verify bundle configurations for the specified PSP in fee comparison scenarios.

---

## Suite: wisp

# 1. L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo`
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
The receipt-ok event with status `RT_SEND_SUCCESS` was not generated, indicating failure in completing the WISP payment flow for cart RPTs.

### Category
application bug

### Recommended action
Investigate WISP session handling and RT sending mechanisms for multi-RPT carts.

---

# 2. L'utente paga un carrello con due RPT per un totale di cinque versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT per un totale di cinque versamenti`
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
Missing `RT_SEND_SUCCESS` event for cart payment without stamps, pointing to an interruption in the receipt submission phase.

### Category
application bug

### Recommended action
Review WISP backend logs to trace why the receipt transmission event failed for multi-payment carts.

---

# 3. Utente paga un pagamento singolo con nessun versamento semplice e una marca da bollo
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
Single payment with stamp failed to trigger the successful receipt transmission event.

### Category
application bug

### Recommended action
Verify stamp management and RT generation logic for single RPT payments in WISP.

---

# 4. L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0 -> AssertionError: There are not events with business process receipt-ok.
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
Multi-beneficiary cart payment failed to complete, resulting in missing `RT_SEND_SUCCESS` events.

### Category
application bug

### Recommended action
Debug multi-beneficiary cart flow execution and receipt dispatching in WISP.

---

## Cross-suite correlation

- **Test Data Inconsistencies (GEC Suite)**: A large portion of GEC failures stem from missing or misconfigured bundle rows and test data parameters, indicating that test environments require a refresh or alignment with updated schema requirements.
- **Payment Execution Failures (Checkout & WISP Suites)**: Both Checkout and WISP suites exhibit failures during payment completion and receipt/confirmation steps, suggesting potential integration bottlenecks between the platform, payment gateways (NPG), and notification services.
- **Sorting and Filtering Logic (GEC Suite)**: Multiple failures related to alphabetical ordering and forbidden payment method filtering point to backend API response mapping defects.