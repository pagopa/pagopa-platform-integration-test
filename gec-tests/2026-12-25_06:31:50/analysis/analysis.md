## Suite: checkout

# 1. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
NPG payment transaction failed during execution with "Poste" card configuration instead of succeeding.

### Category
application bug

### Recommended action
Inspect NPG gateway integration logs and downstream simulator responses for Poste card authorizations.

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
The backend returned a generic timeout/communication error instead of mapping `PAA_PAGAMENTO_SCONOSCIUTO` to the unknown notice UI error modal.

### Category
application bug

### Recommended action
Verify notice activation fault mapping logic in the Checkout backend when receiving unknown notice errors.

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
NPG payment transaction failed during execution with "Poste" card configuration instead of succeeding.

### Category
application bug

### Recommended action
Inspect NPG gateway integration logs and downstream simulator responses for Poste card authorizations.

---

## Common patterns
- **NPG Poste Card Payment Failures**: Multiple tests expecting payment completion using "Poste" card configuration failed with 'Il pagamento non è andato a buon fine'.

---

## Suite: fdr3

Execution completed successfully; no test failures occurred in the FDR-3 suite.

---

## Suite: gec

# 1. Ordinamento delle opzioni bundle per criterio e priorità onUsFirst -- @1.3
- **status**: failed
- **fullName**: `Ordinamento delle opzioni bundle nel recupero delle commissioni: Ordinamento delle opzioni bundle per criterio e priorità onUsFirst`
- **message**: AssertionError: Expected at least 3 bundle rows, got 2
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC service returned fewer payment options/bundles than required by the test expectations.

### Category
application bug

### Recommended action
Verify bundle calculation and filtering rules in GEC for fee retrieval criteria.

---

# 2. Ricerca senza indicare il dispositivo utente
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
Returned payment method list places 'Paypal' out of expected alphabetical position at the end.

### Category
application bug

### Recommended action
Ensure case-insensitive alphabetical sorting is correctly implemented across payment method response lists.

---

# 3. Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC returned 0 bundles for multi-notice fee calculation with specific PSP.

### Category
application bug

### Recommended action
Check PSP fee bundle matching algorithm when handling multiple notice Cartesian products.

---

# 4. Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento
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
Alphabetical sorting mismatch in returned payment method list due to case sensitivity.

### Category
application bug

### Recommended action
Enforce consistent case-insensitive ordering on GEC payment method API responses.

---

# 5. Nessun bundle del creditore presente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Nessun bundle del creditore presente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fewer bundle options returned than expected when no creditor bundle is present.

### Category
application bug

### Recommended action
Review fee calculation query logic when creditor bundles are absent.

---

# 6. Commissione superiore alla somma delle commissioni con un solo PSP richiesto
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni con un solo PSP richiesto`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
GEC returned 0 bundles for single requested PSP multi-notice fee query.

### Category
application bug

### Recommended action
Investigate PSP filtering and fee aggregation logic for multi-notice requests.

---

# 7. Bundle del creditore multipli con codice EC di un avviso non corrispondente
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore multipli con codice EC di un avviso non corrispondente`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Insufficient bundle rows returned for multi-notice query with non-matching EC code.

### Category
application bug

### Recommended action
Audit bundle filtering rules when EC code does not match across notices.

---

# 8. Bundle del creditore e avvisi di pagamento multipli
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Bundle del creditore e avvisi di pagamento multipli`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Incorrect bundle evaluation count on multiple payment notices.

### Category
application bug

### Recommended action
Verify bundle aggregation logic for multi-notice payment scenarios.

---

# 9. Commissione superiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione superiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Fewer bundles returned than expected when calculated fee exceeds individual sums.

### Category
application bug

### Recommended action
Inspect bundle eligibility and fee threshold logic in GEC service.

---

# 10. Recupero delle commissioni oltre il limite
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
Fee evaluation returned 6 bundle options instead of expected 8 when exceeding limits.

### Category
application bug

### Recommended action
Verify upper bound limit evaluation and pagination/result truncation in GEC.

---

# 11. Commissione inferiore alla somma delle commissioni
- **status**: failed
- **fullName**: `Recupero delle commissioni per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni`
- **message**: AssertionError: Expected at least 2 bundle rows, got 1
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Missing expected bundle rows in multi-notice fee calculation response.

### Category
application bug

### Recommended action
Check fee calculation and bundle inclusion criteria when fee is below sum.

---

# 12. Ricerca con importo negativo per entrambi i metodi di pagamento di test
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
Payment method list failed alphabetical sorting assertion.

### Category
application bug

### Recommended action
Fix string sorting algorithm for payment method names in backend response serialization.

---

# 13. Recupero delle commissioni per importo e metodo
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
GEC fee lookup returned 6 bundles instead of expected 8 for specified amount and method.

### Category
application bug

### Recommended action
Check configured bundle datasets and fee search logic in GEC environment.

---

# 14. Commissione inferiore alla somma delle commissioni con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Commissione inferiore alla somma delle commissioni con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
Zero bundles returned for multi-notice query filtered by specific PSP.

### Category
application bug

### Recommended action
Investigate PSP-specific bundle matching for multi-notice fee queries.

---

# 15. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Forbidden test payment methods were returned by GEC when querying for an unsupported touchpoint (IO).

### Category
application bug

### Recommended action
Ensure touchpoint filtering rules strictly exclude unconfigured payment methods.

---

# 16. Più bundle disponibili ma ne viene restituito uno solo con PSP specificato
- **status**: failed
- **fullName**: `Recupero delle commissioni del PSP per più avvisi di pagamento: Più bundle disponibili ma ne viene restituito uno solo con PSP specificato`
- **message**: AssertionError: Expected at least 1 bundle rows, got 0
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f"Expected at least {len(expected_rows)} bundle rows, got {len(bundles)}")
```
### Root cause
No bundles returned when filtering by specific PSP across multiple notices.

### Category
application bug

### Recommended action
Debug PSP-filtered multi-notice fee evaluation logic in GEC.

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
Expected 2 bundle rows but received only 1 for single notice with multiple creditor bundles.

### Category
application bug

### Recommended action
Review creditor bundle matching for single notice requests.

---

# 18. Recupero delle commissioni per CI, importo, touchpoint e singolo PSP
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
GEC failed to return any bundle options for specific CI, amount, touchpoint, and single PSP parameters.

### Category
application bug

### Recommended action
Verify configuration and availability of target PSP bundles for given CI and touchpoint.

---

# 19. Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test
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
Method `PAYPAL-test` remained `ENABLED` despite amount being outside configured range.

### Category
application bug

### Recommended action
Fix amount boundary enforcement for payment method availability in GEC.

---

# 20. Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
[... earlier frames omitted ...]
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Method `PAYPAL-test` was not correctly marked `DISABLED` for out-of-range amounts.

### Category
application bug

### Recommended action
Ensure GEC updates method status to `DISABLED` when amount limits are exceeded.

---

## Common patterns
- **Missing or Insufficient Bundle Results**: Multiple GEC scenarios expected N bundle rows but received fewer or 0, particularly during multi-notice or PSP-specific fee queries.
- **Alphabetical Sorting Mismatches**: Payment method search endpoints failed alphabetical ordering checks due to case placement of 'Paypal'.
- **Amount Boundary Status Errors**: Out-of-bound amount queries failed to disable `PAYPAL-test`.

---

## Suite: wisp

# 1. Utente paga un pagamento singolo senza versamenti semplici e una marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo da posizione debitoria esistente tramite nodoInviaRPT: Utente paga un pagamento singolo senza versamenti semplici e una marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Investigate receipt generation and event publication pipeline in WISP/Node.

---

# 2. L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Inspect event processor logs for receipt publishing failures on cart payments with stamp duty.

---

# 3. L'utente paga un carrello con singola RPT con una marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con una marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Verify GPD existing debt position receipt propagation to event streaming services.

---

# 4. L'utente paga un carrello con due RPT con almeno una marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT con almeno una marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Check multi-RPT cart processing for missing receipt event emissions.

---

# 5. Utente paga un pagamento singolo con un versamento e una marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo da posizione debitoria esistente tramite nodoInviaRPT: Utente paga un pagamento singolo con un versamento e una marca da bollo gia esistente in GPD`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Verify receipt-ok event publication when single payments involve existing GPD debt positions.

---

# 6. L'utente paga un carrello con due RPT, entrambe senza versamento semplice e con una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe senza versamento semplice e con una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Review stamp-duty-only multi-RPT handling and receipt event publication.

---

# 7. L'utente paga un carrello con tre RPT con un versamento ciascuna
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT con un versamento ciascuna`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Check 3-RPT cart payment flow for missing receipt generation.

---

# 8. L'utente paga un carrello con tre RPT, con quantita diverse di versamenti semplici e marche da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con tre RPT, con quantita diverse di versamenti semplici e marche da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Investigate event ingestion pipeline during complex 3-RPT mixed payments.

---

# 9. L'utente paga un carrello con due RPT, con quantita diverse di versamenti semplici e marche da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, con quantita diverse di versamenti semplici e marche da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
                        f'There are not events with business process {business_process}.')
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/utility/assertions.py", line 7, in assert_show_message
    assert assertion_value, message
           ^^^^^^^^^^^^^^^
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Verify receipt-ok event generation for multi-RPT payment flows.

---

# 10. L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe con un versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f'There are not events with business process {business_process}.')
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Audit receipt generation service for multi-RPT cart payments.

---

# 11. Utente esegue un primo reindirizzamento, poi ripete il reindirizzamento e completa il flusso di pagamento
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo senza marche da bollo tramite nodoInviaRPT: Utente esegue un primo reindirizzamento, poi ripete il reindirizzamento e completa il flusso di pagamento`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f'There are not events with business process {business_process}.')
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Verify redirect retry flow handling to ensure receipts are published correctly upon completion.

---

# 12. L'utente paga un carrello con singola RPT senza versamento semplice e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT senza versamento semplice e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f'There are not events with business process {business_process}.')
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Inspect event store streaming for single RPT stamp duty payments.

---

# 13. L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento multi-beneficiari su nodoInviaCarrelloRPT: L'utente paga un carrello multibeneficiario con due RPT con un totale di tre versamenti`
- **message**: AssertionError: Response is not valid XML. HTTP status: 500. Body: { "statusCode": 500, "message": "Internal server error", "activityId": "6a9b5d5d-f3dc-4c75-8dc2-ab40279bdd88" }
- **trace**:
```
[... earlier frames omitted ...]
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/integration/wisp/utility/utils.py", line 50, in execute_request
    raise AssertionError(f'Response is not valid XML. HTTP status: {response.status_code}. '
                         f'Body: {response.text[:NON_XML_BODY_MAX_CHARS]}') from error
```
### Root cause
HTTP 500 Internal Server Error returned by `node-for-psp/v1` during Checkout redirection step (activityId `6a9b5d5d-f3dc-4c75-8dc2-ab40279bdd88`).

### Category
application bug

### Recommended action
Check application logs for `node-for-psp/v1` corresponding to activityId `6a9b5d5d-f3dc-4c75-8dc2-ab40279bdd88` to resolve the unhandled server exception.

---

# 14. L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con due versamenti semplici e una marca da bollo`
- **message**: AssertionError: There are not events with business process receipt-ok.
- **trace**:
```
[... earlier frames omitted ...]
    raise AssertionError(f'There are not events with business process {business_process}.')
```
### Root cause
Missing `receipt-ok` event in event store following payment execution.

### Category
application bug

### Recommended action
Verify event publication for multi-transfer single RPT payments.

---

## Common patterns
- **Missing `receipt-ok` Business Process Events**: 13 out of 14 WISP failures were caused by the event store failing to return `receipt-ok` events after payment scenarios completed.

---

## Cross-suite correlation

Across the analysed test suites (`checkout`, `gec`, and `wisp`), failures are concentrated within core backend integration points:

1. **Event Streaming and Asynchronous Receipting (WISP)**:
   - Almost all failures in WISP stem from missing `receipt-ok` events. This points to a shared underlying issue in downstream event generation/ingestion (e.g., event-hub or event-store service) following successful payment execution.
   
2. **Fee Matching and Domain Configuration (GEC)**:
   - GEC failures are heavily pattern-based around fee option counts (returning fewer or 0 bundle rows for multi-notice/PSP-filtered requests) and ordering/status logic (case-sensitive sorting and out-of-range status updates).

3. **Payment Authorization & Error Handling (Checkout & WISP)**:
   - Checkout exhibits failure in NPG card authorization flows ("Poste") and improper error mapping for notice activations, while WISP experienced an unhandled HTTP 500 in `node-for-psp/v1`.

### Recommended Action Plan Across Suites
- **Event Pipeline**: Check event hub/store consumers responsible for indexing `receipt-ok` events for WISP payment flows.
- **GEC Bundle & Sorting Engine**: Audit GEC bundle calculation algorithms for multi-notice fee queries and standardize alphabetical sorting logic across payment method endpoints.
- **Gateway & Redirects**: Investigate NPG Poste card mock/integration error handling and examine `node-for-psp/v1` server logs for HTTP 500 exceptions.