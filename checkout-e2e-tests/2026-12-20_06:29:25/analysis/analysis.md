## Suite: checkout

# 1. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Wordline" viene completato con successo`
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
Payment execution failed during NPG card authorization, resulting in a payment failure message.
### Category
application bug
### Recommended action
Check NPG gateway logs and mock configurations for Wordline/Poste payment flows.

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
The creditor institution mock returned a generic communication error instead of the expected unknown payment error.
### Category
test data
### Recommended action
Update or verify the mock creditor institution response mappings for invalid notice code ranges.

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
Payment execution failed during NPG card authorization for Poste configuration.
### Category
application bug
### Recommended action
Verify NPG gateway connectivity and validity of test merchant credentials for Poste.

---

# 4. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
Authenticated payment execution failed during NPG card authorization for Poste configuration.
### Category
application bug
### Recommended action
Inspect checkout backend logs for NPG callback handling errors during authenticated flows.

---

# 5. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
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
Payment execution failed during NPG card authorization for Wordline configuration.
### Category
application bug
### Recommended action
Check NPG integration status and environment variables for Wordline merchant parameters.

---

## Common patterns
Failures in the checkout suite are heavily concentrated on NPG payment execution errors (Wordline and Poste methods) failing to complete successfully, alongside an incorrect error modal header mapping from a mock service.

## Suite: fdr3
No test failures found in the 'FDR-3' suite. Confirm that the execution was complete and that no tests were unintentionally skipped.

## Suite: gec

# 1. Ricerca con importo negativo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo negativo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order...
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Payment methods sorting logic returned items out of the expected alphabetical order due to case sensitivity or list ordering bugs.
### Category
application bug
### Recommended action
Fix sorting implementation in the GEC payment methods API response builder to handle casing consistently.

---

# 2. Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 372, in step_assert_payment_methods_absent
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
GEC configuration returned test payment methods that should have been excluded for the specified user device.
### Category
test data
### Recommended action
Review and correct GEC configuration data for device-specific payment method mappings.

---

# 3. Ricerca con importo in intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo in intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'ENABLED', got 'DISABLED'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
PAYPAL-test method status evaluation failed incorrectly evaluating amount ranges.
### Category
application bug
### Recommended action
Verify amount range evaluation logic in GEC for payment method availability.

---

# 4. Ricerca senza indicare il dispositivo utente
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca senza indicare il dispositivo utente`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order...
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Payment methods list ordering does not match the expected alphabetical sequence.
### Category
application bug
### Recommended action
Ensure the sorting algorithm normalizes strings alphabetically without case-sensitivity issues.

---

# 5. Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Forbidden payment methods found: ['CARDS-test', 'PAYPAL-test']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 372, in step_assert_payment_methods_absent
    raise AssertionError(f"Forbidden payment methods found: {sorted(ids.intersection(forbidden))}")
```
### Root cause
Test payment methods were returned despite touchpoint filtering rules.
### Category
test data
### Recommended action
Correct touchpoint configuration rules in GEC for test payment methods.

---

# 6. Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
PAYPAL-test remained enabled when evaluated against out-of-range amounts.
### Category
application bug
### Recommended action
Fix amount validation logic for payment method enabling/disabling in GEC.

---

# 7. Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per importo: Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test`
- **message**: AssertionError: Method 'PAYPAL-test': expected status 'DISABLED', got 'ENABLED'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 501, in step_assert_payment_method_states
    assert actual_status == expected_status, (
```
### Root cause
PAYPAL-test status was not correctly disabled when tested with out-of-range amounts.
### Category
application bug
### Recommended action
Review range validation implementation for PAYPAL-test in GEC.

---

# 8. Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order...
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Alphabetical sorting order failed due to case sensitivity in payment method descriptions.
### Category
application bug
### Recommended action
Apply case-insensitive sorting on payment method lists.

---

# 9. Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento
- **status**: failed
- **fullName**: `Ricerca dei metodi di pagamento per touchpoint e dispositivo utente: Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento`
- **message**: AssertionError: Payment methods after the first are not in alphabetical order...
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/gec/steps/feat_001_common_steps.py", line 409, in step_assert_alphabetic_order
    assert names == expected_order, (
```
### Root cause
Alphabetical sorting order failed due to case sensitivity in payment method descriptions.
### Category
application bug
### Recommended action
Apply case-insensitive sorting on payment method lists.

---

## Common patterns
GEC failures cluster around two main issues: sorting order assertions failing due to case-sensitivity handling in payment method names, and incorrect status/presence filtering for test payment methods (specifically PAYPAL-test).

## Suite: wisp

# 1. L'utente paga un carrello con singola RPT con tre versamenti
- **status**: failed
- **fullName**: `NoStamp_L'utente paga carrelli di pagamento senza marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con tre versamenti`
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
Missing `receipt-ok` business process events indicates that payment receipts (RT) were not successfully sent or processed.
### Category
application bug
### Recommended action
Inspect WISP and Nodo event store logs to trace why RT sending failed for multi-payment carts.

---

# 2. L'utente paga un carrello con due RPT con versamenti multipli gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT con versamenti multipli gia esistente in GPD`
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
The receipt generation and sending step failed for a pre-existing GPD debt position cart payment.
### Category
application bug
### Recommended action
Verify GPD and WISP integration for cart payment completion and RT notification triggers.

---

# 3. L'utente paga un carrello con due RPT, entrambe senza versamento semplice e con una marca da bollo
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento con marche da bollo su nodoInviaCarrelloRPT: L'utente paga un carrello con due RPT, entrambe senza versamento semplice e con una marca da bollo`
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
Carts containing stamps (marche da bollo) failed to produce successful receipt transmission events.
### Category
application bug
### Recommended action
Check stamp (marca da bollo) validation and receipt forwarding logic in WISP.

---

# 4. L'utente paga un carrello con singola RPT con una marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT con una marca da bollo gia esistente in GPD`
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
Receipt-ok event was missing after paying an existing GPD debt position with a stamp.
### Category
application bug
### Recommended action
Investigate WISP-GPD synchronization for stamped payments.

---

# 5. L'utente paga un carrello con singola RPT senza marca da bollo gia esistente in GPD
- **status**: failed
- **fullName**: `L'utente paga carrelli di pagamento da posizione debitoria esistente tramite nodoInviaCarrelloRPT: L'utente paga un carrello con singola RPT senza marca da bollo gia esistente in GPD`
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
Receipt transmission failed for an existing GPD debt position payment.
### Category
application bug
### Recommended action
Review WISP session completion and RT dispatch mechanisms.

---

# 6. Utente paga un pagamento singolo con due versamenti semplici e una marca da bollo
- **status**: failed
- **fullName**: `Utente paga un pagamento singolo con marca da bollo tramite nodoInviaRPT: Utente paga un pagamento singolo con due versamenti semplici e una marca da bollo`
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
Single payment with multiple transfers and a stamp failed to complete the receipt dispatch phase.
### Category
application bug
### Recommended action
Check WISP event generation for single RPT flows with multiple transfers and stamps.

---

## Common patterns
All WISP suite failures share the exact same root cause: the failure to generate and register `receipt-ok` (`RT_SEND_SUCCESS`) events following payment redirection and completion.

## Cross-suite correlation
- **Checkout & WISP Correlation**: Both suites interact closely with payment completion and checkout flows. The checkout failures show actual payment authorization rejections/failures, which directly explains the lack of successful receipt events (`receipt-ok`) observed in the WISP suite tests. 
- **Recommended Action**: Investigate the downstream payment gateway (NPG) and checkout callback stability, as failures in payment execution cascade into missing receipt generation across integration suites.