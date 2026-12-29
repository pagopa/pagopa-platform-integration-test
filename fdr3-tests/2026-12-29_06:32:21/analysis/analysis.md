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
Payment gateway (NPG) rejected the transaction with "Poste" card configuration, causing a failure message instead of success.

### Category
application bug

### Recommended action
Check NPG gateway logs and mock configurations for "Poste" card scheme handling.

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
The creditor institution returned a generic system error instead of the expected unknown payment error for an invalid notice code.

### Category
application bug

### Recommended action
Verify the creditor institution node mapping for invalid notice code ranges to ensure proper error code propagation.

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
Repeated failure of the "Poste" card payment flow due to transaction rejection at the gateway level.

### Category
application bug

### Recommended action
Investigate NPG integration parameters and test credentials for "Poste" cards.

---

## Common patterns
Checkout failures are split between NPG payment gateway rejections for specific card types ("Poste") and incorrect error translation/propagation from creditor institutions.

## Suite: fdr3
The execution of the 'FDR-3' suite was complete, and no tests were unintentionally skipped.

## Suite: gec

# 1. Bundle del creditore multipli con un solo avviso di pagamento
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con un solo avviso di pagamento`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC returned fewer fee bundles than expected due to outdated test data configuration or filtering logic.

### Category
test data

### Recommended action
Update the test data setup in the GEC environment to ensure all required creditor bundles are present.

---

# 2. Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 372, in step_assert_payment_methods_absent
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Payment method configurations incorrectly include test methods that should be absent for the specified WEB user device.

### Category
test data

### Recommended action
Review and correct the payment method availability matrix for WEB touchpoints in the test database.

---

# 3. Commissione inferiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Query for specific PSP fee bundles returned an empty result set, likely due to missing configuration entries.

### Category
test data

### Recommended action
Populate the missing PSP bundle configurations in the GEC test environment.

---

# 4. Recupero delle commissioni oltre il limite
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni oltre il limite`
- **message**: AssertionError: Expected 8 bundle options, got 6
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 254, in step_assert_ordered_bundle_field_backtick
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Fee bundle pagination or filtering limits are returning an incorrect total count of options.

### Category
application bug

### Recommended action
Debug the fee retrieval service logic handling threshold limits and bundle option filtering.

---

# 5. Ordinamento delle opzioni bundle per criterio e priorità onUsFirst -- @1.4
- **status**: failed
- **fullName**: `Ordinamento delle opzioni bundle nel recupero delle commissioni: Ordinamento delle opzioni bundle per criterio e priorità onUsFirst`
- **message**: AssertionError: Expected at least 3 bundle rows, got 2
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 295, in step_assert_ordered_first_bundle_field
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Insufficient bundle rows returned to validate the `onUsFirst` sorting priority criteria.

### Category
test data

### Recommended action
Ensure the test environment contains the necessary on-us and off-us bundle configurations.

---

# 6. Commissione superiore alla somma delle commissioni con un solo PSP richiesto
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con un solo PSP richiesto`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Expected bundle rows for single-PSP multi-notice queries are absent in the database.

### Category
test data

### Recommended action
Add the required single-PSP bundle configurations for multi-notice test scenarios.

---

# 7. Più bundle disponibili ma ne viene restituito uno solo con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Query filtering for specific PSP bundles returned zero results instead of the expected rows.

### Category
test data

### Recommended action
Verify and seed the GEC database with valid PSP-specific bundle relationships.

---

# 8. Recupero delle commissioni per CI, importo, metodo e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP: Recupero delle commissioni per CI, importo, metodo e singolo PSP`
- **message**: AssertionError: Expected 2 bundle options, got 0
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 254, in step_assert_ordered_bundle_field_backtick
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Zero bundle options returned for the specific combination of creditor institution, amount, method, and PSP.

### Category
test data

### Recommended action
Check test data setup for specific PSP-method-CI fee associations.

---

# 9. Ricerca con importo negativo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo negativo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected [...], got [...]
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Alphabetical sorting logic in the payment methods API output differs from the test expectation due to case sensitivity or localized sorting.

### Category
application bug

### Recommended action
Align the API sorting implementation with the expected case-insensitive or standardized alphabetical order.

---

# 10. Nessun bundle del creditore presente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Nessun bundle del creditore presente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Mismatch in the number of creditor bundles returned when testing scenarios with absent creditor bundles.

### Category
test data

### Recommended action
Review test data constraints for negative creditor bundle test cases.

---

# 11. Recupero delle commissioni per importo e metodo
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per importo e metodo`
- **message**: AssertionError: Expected 8 bundle options, got 6
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 254, in step_assert_ordered_bundle_field_backtick
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Incorrect number of bundle options returned for the given amount and payment method filter.

### Category
test data

### Recommended action
Update test datasets to ensure all 8 expected bundle options are active and matching.

---

# 12. Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP: Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP`
- **message**: AssertionError: Response body mismatch for payload 'commissioni_ci_importo_metodo_touchpoint_response'
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 239, in step_assert_response_matches_payload
    assert json.dumps(actual_body, sort_keys=True) == json.dumps(expected_payload, sort_keys=True), (
```
### Root cause
Actual response body fields or ordering differ from the expected JSON payload schema definition.

### Category
application bug

### Recommended action
Verify recent API changes against the expected payload contract and update either the implementation or test payload.

---

# 13. Commissione superiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Returned bundle rows count is lower than expected for multi-notice fee summation tests.

### Category
test data

### Recommended action
Seed the environment with additional bundle rows matching the test criteria.

---

# 14. Più bundle disponibili ma ne viene restituito uno solo per PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo per PSP`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Single bundle returned instead of multiple expected bundles per PSP.

### Category
test data

### Recommended action
Check PSP bundle configurations to ensure multiple overlapping bundles are active.

---

# 15. Recupero delle commissioni per CI, importo, metodo e singolo PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni: Recupero delle commissioni per CI, importo, metodo e singolo PSP`
- **message**: AssertionError: Expected 2 bundle options, got 0
- **trace**:
```
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 254, in step_assert_ordered_bundle_field_backtick
    assert len(ordered_bundles) == len(expected_rows), (
```
### Root cause
Zero bundle options returned for the given query parameters.

### Category
test data

### Recommended action
Restore missing test data records for the targeted CI and PSP combination.

---

# 16. Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
Payment method evaluation logic failed to disable 'PAYPAL-test' when the amount was out of range.

### Category
application bug

### Recommended action
Investigate amount boundary validation logic for payment methods in GEC.

---

# 17. Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
Payment method state calculation incorrectly keeps 'PAYPAL-test' enabled for out-of-range amounts.

### Category
application bug

### Recommended action
Fix out-of-range filtering rules for test payment methods.

---

# 18. Ricerca senza indicare il dispositivo utente
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca senza indicare il dispositivo utente`
- **message**: AssertionError: Missing expected payment methods: ['PAYPAL-test']
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 358, in step_assert_payment_methods_present
    raise AssertionError(f"Missing expected payment methods: {sorted(expected - ids)}")
```
### Root cause
Expected payment method 'PAYPAL-test' was omitted from the response when user device was not specified.

### Category
test data

### Recommended action
Check default device mapping rules in payment method configurations.

---

# 19. Commissione superiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Zero rows returned for PSP-specific fee calculation query.

### Category
test data

### Recommended action
Ensure valid fee bundle configurations exist for the specified PSP and criteria.

---

# 20. Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 278, in step_assert_ordered_field_values
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Cartesian product query for multi-attribute creditor bundles returned no rows.

### Category
test data

### Recommended action
Re-seed test database with complete multi-attribute bundle combinations.

---

## Common patterns
The GEC suite failures primarily stem from incomplete test data seeding (missing bundle rows or incorrect payment method configurations) alongside a few application logic bugs regarding list sorting and out-of-range status evaluations.

## Suite: wisp

# 1. L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
The payment receipt generation or transmission event (`receipt-ok` with status `RT_SEND_SUCCESS`) was not emitted during the WISP cart payment flow.

### Category
application bug

### Recommended action
Inspect WISP backend event publisher and receipt dispatch logs to determine why RT send success events are missing.

---

# 2. L'utente paga un carrello con singola RPT con un versamento
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con un versamento`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
Cart payment flow completed without triggering the expected receipt transmission event in WISP.

### Category
application bug

### Recommended action
Verify WISP session timer handling and receipt notification dispatch logic.

---

# 3. L'utente paga un carrello con tre RPT per un totale di cinque versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT per un totale di cinque versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/wisp/steps/steps.py", line 172, in user_redirected_to_checkout
    steputils.check_wisp_session_timers_del_and_rts_were_sent(context)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 926, in check_wisp_session_timers_del_and_rts_were_sent
    check_event(context, 'receipt-ok', 'status', 'RT_SEND_SUCCESS')
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/steps_utils.py", line 431, in check_event
    assert_show_message(len(needed_process_events) > 0,
```
### Root cause
Multi-RPT cart payment failed to generate the required `receipt-ok` event with `RT_SEND_SUCCESS`.

### Category
application bug

### Recommended action
Debug WISP cart processing for multi-RPT transactions to ensure receipt events are properly recorded.

---

## Common patterns
All WISP suite failures share the exact same root cause: the failure of the integration environment to record or emit the `receipt-ok` business process event (`RT_SEND_SUCCESS`) during cart payment flows.

## Cross-suite correlation

- **Checkout & WISP**: Both suites involve end-to-end payment flows where final transaction confirmation or receipt generation steps fail (Checkout fails at payment success message due to gateway rejection, while WISP fails to detect the `receipt-ok` event). This points to potential upstream/downstream communication issues or gateway processing failures in the integration environment.
- **GEC**: Failures are heavily concentrated around test data inconsistencies (missing bundle configurations and incorrect payment method mappings), indicating that environment data seeding scripts need to be updated to match current test assertions.