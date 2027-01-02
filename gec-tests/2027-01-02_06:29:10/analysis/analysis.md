## Suite: checkout

# 1. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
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
The PSP selection element `#psp-radio-WOLLNLB1` failed to appear in the UI within 5 seconds on the UAT environment page.

### Category
environment

### Recommended action
Verify if Worldpay PSP is correctly active and configured in the UAT environment, or increase locator timeout if UI rendering is slow.

---

# 2. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Wordline" viene completato con successo`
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
Payment processing via Wordline provider failed at downstream gateway level during authenticated checkout.

### Category
application bug

### Recommended action
Check backend logs for payment authorization failures under Wordline gateway and verify sandbox integration credentials.

---

# 3. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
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
The Creditor Institution returned a generic unreachable error instead of the specific unknown payment notice error (`PAA_PAGAMENTO_SCONOSCIUTO`).

### Category
application bug

### Recommended action
Inspect error code mapping service between Creditor Institution responses and Checkout UI modal triggers.

---

# 4. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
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
PSP selection element `#psp-radio-WOLLNLB1` timed out in non-authenticated checkout flow.

### Category
environment

### Recommended action
Check UAT availability for Worldpay radio option in PSP list API.

---

# 5. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Payment transaction failed when using Poste gateway card configuration.

### Category
application bug

### Recommended action
Check NPG integration services and logs for Poste card processor errors.

---

# 6. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Payment processing failed for Poste card in authenticated checkout mode.

### Category
application bug

### Recommended action
Investigate NPG/Poste gateway responses for authorization failures.

---

# 7. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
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
Payment transaction failed for Wordline provider configuration in standard checkout flow.

### Category
application bug

### Recommended action
Review transaction logs for Wordline gateway interactions in UAT.

---

## Common patterns
- **Gateway Payment Failures**: Card payments configured with Wordline and Poste consistently fail at authorization/completion stage.
- **PSP Selection Timeouts**: Worldpay PSP option (`#psp-radio-WOLLNLB1`) is missing or failing to render in the UI within timeout limits.

## Suite: fdr3

No test failures found in the 'FDR-3' suite. Execution was complete and no tests were skipped.

## Suite: gec

# 1. Ricerca senza indicare il dispositivo utente
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca senza indicare il dispositivo utente`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical sorting logic for payment method list returned from GEC API failed due to casing/ordering discrepancies on 'PayPal' vs 'Paypal'.

### Category
application bug

### Recommended action
Standardize string naming/casing for payment methods in GEC API and verify sorting implementation.

---

# 2. Bundle del creditore con più attributi e prodotto cartesiano restituito
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano restituito`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC bundle calculation API returned fewer bundles than expected for multi-attribute cartesian product logic.

### Category
application bug

### Recommended action
Verify GEC bundle engine calculation logic when handling multiple creditor attributes.

---

# 3. Bundle del creditore multipli con codice EC di un avviso non corrispondente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con codice EC di un avviso non corrispondente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Bundle matching failed to return required minimum bundle rows when notice EC code does not match across notices.

### Category
application bug

### Recommended action
Check fee calculation logic for multi-notice bundles with mismatched EC codes in GEC.

---

# 4. Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP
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
Fee recovery endpoint returned JSON payload inconsistent with fixture expectations.

### Category
application bug

### Recommended action
Compare actual GEC response structure against expected payload fixture and update schema/logic accordingly.

---

# 5. Più bundle disponibili ma ne viene restituito uno solo per PSP
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo per PSP`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fee search filtering incorrectly collapses or omits valid secondary bundles per PSP.

### Category
application bug

### Recommended action
Review GEC PSP bundle grouping and deduplication rules.

---

# 6. Bundle del creditore e avvisi di pagamento multipli
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Calculation engine did not return all valid bundles for multiple payment notices.

### Category
application bug

### Recommended action
Validate multi-notice fee calculation rules in GEC core service.

---

# 7. Recupero delle commissioni oltre il limite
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
Fee options returned are missing expected configuration bundles.

### Category
test data

### Recommended action
Ensure test configuration bundles for GEC threshold scenarios are correctly seeded in target database.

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
Insufficient bundle options returned when evaluating fee bounds across multi-notice payments.

### Category
application bug

### Recommended action
Check fee evaluation logic when cumulative fees exceed single-notice thresholds.

---

# 9. Ordinamento delle opzioni bundle per criterio e priorità onUsFirst -- @1.1
- **status**: failed
- **fullName**: `Ordinamento delle opzioni bundle nel recupero delle commissioni: Ordinamento delle opzioni bundle per criterio e priorità onUsFirst`
- **message**: AssertionError: Expected at least 3 bundle rows, got 2
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
OnUs ordering logic returned fewer bundle candidates than required.

### Category
application bug

### Recommended action
Review OnUs filtering logic in bundle selection service.

---

# 10. Recupero delle commissioni per importo, metodo e touchpoint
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
Missing configured bundle in response for given amount and touchpoint parameters.

### Category
test data

### Recommended action
Verify GEC matrix dataset setup for the specific touchpoint and payment method combination.

---

# 11. Commissione superiore alla somma delle commissioni con un solo PSP richiesto
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con un solo PSP richiesto`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundle returned when target single PSP fee sum exceeds threshold logic.

### Category
application bug

### Recommended action
Investigate PSP-specific bundle filtering rules when fee capping logic is triggered.

---

# 12. Nessun bundle del creditore presente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Nessun bundle del creditore presente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fallback bundle resolution returned insufficient rows in absence of creditor bundles.

### Category
application bug

### Recommended action
Verify global bundle resolution fallback logic in GEC.

---

# 13. Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
GEC payment method search did not disable out-of-range payment method (`PAYPAL-test`).

### Category
application bug

### Recommended action
Fix min/max amount threshold evaluation rules for payment methods in GEC API.

---

# 14. Recupero delle commissioni per CI, importo, metodo e singolo PSP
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
No bundles were matched for the specified CI and single PSP query.

### Category
test data

### Recommended action
Ensure test environment contains active bundles for the queried CI and PSP key.

---

# 15. Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'Paypal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical sorting mismatch in payment methods list when touchpoint `IO` is specified.

### Category
application bug

### Recommended action
Fix sorting algorithm in GEC payment methods endpoint to correctly sort case-insensitive names.

---

# 16. Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
PSP specific search with multi-attribute creditor bundles returned 0 results.

### Category
application bug

### Recommended action
Investigate PSP filter application over multi-attribute cartesian bundles.

---

# 17. Commissione superiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Specific PSP query returned 0 bundles when fee sum exceeds threshold.

### Category
application bug

### Recommended action
Review GEC handling of specific PSP fee constraints on multi-notice payments.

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
Incorrect ordering of payment method names in search response for WEB user device.

### Category
application bug

### Recommended action
Ensure consistent alphabetical order logic in payment method search responses.

---

# 19. Recupero delle commissioni per CI, importo, metodo e singolo PSP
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
Zero bundles matched for valid CI + single PSP query.

### Category
test data

### Recommended action
Seed required test bundles for target CI and PSP in GEC database.

---

# 20. Ricerca con importo negativo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo negativo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order: expected ['APPLEPAY', 'BANCOMATPAY', 'Carte', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'PayPal', 'SATISPAY'], got ['Carte', 'APPLEPAY', 'BANCOMATPAY', 'Conto Banca Popolare di Sondrio', 'Conto BancoPosta', 'Conto BancoPosta Impresa', 'Conto ICONTO', 'Conto Intesa Sanpaolo', 'Fabrick Pay By Bank', 'GOOGLEPAY', 'KLARNA', 'MyBank', 'Paga con Postepay', 'PayPal', 'PayPal', 'SATISPAY', 'Paypal']
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
           ^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Alphabetical ordering of payment methods failed when searching with negative amount parameters.

### Category
application bug

### Recommended action
Fix payment method list comparator in GEC service backend.

---

## Common patterns
- **Payment Method Sorting Mismatch**: Multiple search tests fail because `SATISPAY` and `Paypal` are returned out of expected alphabetical order.
- **Bundle Count Discrepancies**: Numerous fee calculation tests fail expecting more bundle rows than returned (e.g., getting 0 or 1 instead of expected counts).

## Suite: wisp

# 1. Utente paga un pagamento singolo con un versamento e nessuna marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con un versamento e nessuna marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
The payment completion flow did not produce the expected `receipt-ok` business process event.

### Category
application bug

### Recommended action
Investigate event streaming and receipt generation processor in WISP workflow.

---

# 2. L'utente paga un carrello con tre RPT per un totale di dieci versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT per un totale di dieci versamenti`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
Missing `receipt-ok` event following multi-RPT payment execution via `nodoInviaCarrelloRPT`.

### Category
application bug

### Recommended action
Verify async receipt generation service for multi-RPT cart payments.

---

# 3. L'utente paga un carrello con singola RPT con versamenti multipli gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con versamenti multipli gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
Receipt processing event `receipt-ok` was not emitted for GPD-based existing debt position cart payment.

### Category
application bug

### Recommended action
Check downstream event publishing integration between GPD and WISP event hub.

---

# 4. L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
No `receipt-ok` event found after paying a cart containing revenue stamps (marche da bollo).

### Category
application bug

### Recommended action
Inspect WISP processing flow when processing payments with revenue stamp attachments.

---

# 5. L'utente paga un carrello con due RPT con versamenti multipli gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT con versamenti multipli gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
Receipt confirmation event `receipt-ok` missing for double RPT payment flow attached to GPD position.

### Category
application bug

### Recommended action
Verify receipt event propagation in multi-RPT GPD cart flows.

---

# 6. Utente paga un pagamento singolo con quattro versamenti e nessuna marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con quattro versamenti e nessuna marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
Single payment with multiple transfers failed to emit `receipt-ok` event.

### Category
application bug

### Recommended action
Investigate event store ingestion for multi-transfer single payments.

---

# 7. L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
Missing `receipt-ok` event on single RPT cart payment with stamp.

### Category
application bug

### Recommended action
Check receipt generation service for stamp-based payments.

---

# 8. L'utente paga un carrello con singola RPT senza marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT senza marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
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
No `receipt-ok` event emitted for single RPT existing GPD payment position.

### Category
application bug

### Recommended action
Verify receipt-ok event publication pipeline across WISP engine.

---

## Common patterns
- **Missing `receipt-ok` Events**: 100% of failures in the WISP suite stem from the missing `receipt-ok` business process event across various payment types (single/cart/GPD/stamps).

## Cross-suite correlation

Across the analyzed suites (**checkout**, **fdr3**, **gec**, and **wisp**), common cross-suite patterns are observed:

1. **End-to-End Payment Completion Issues**:
   - Both **checkout** (card authorization failures for Poste/Wordline) and **wisp** (missing `receipt-ok` events) show systemic breakdowns during the post-activation payment processing phase.
   - *Action*: Check core payment orchestration and notification/receipt event pipelines shared across Checkout and WISP services.

2. **Catalog / Configuration Dependencies**:
   - Both **checkout** (missing Worldpay PSP radio element) and **gec** (missing bundle option count failures) depend heavily on target environment seed data (PSP profiles and bundle tables).
   - *Action*: Validate environment-level configuration data synchronizations in UAT for PSPs and bundle availability matrices before running integration test suites.