# 1. Inserimento dati - errori -  Inserimento indirizzo email non valido -- @1.2
- **status**: broken
- **fullName**: `Validazione sintattica dei campi: Inserimento dati - errori -  Inserimento indirizzo email non valido`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Page navigation timed out after 15000ms while waiting for the 'load' event.

### Category
environment

### Recommended action
Investigate target environment responsiveness or increase navigation timeouts in Playwright setup.

---

# 2. Navigazione - Conferma pagina di riepilogo
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Navigazione - Conferma pagina di riepilogo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Page navigation timed out after 15000ms waiting for the 'load' event during checkout step navigation.

### Category
environment

### Recommended action
Verify app backend latency during navigation and check network stability in the CI pipeline.

---

# 3. Viene mostrato l'errore PAA_PAGAMENTO_DUPLICATO per codice avviso non valido nell'intervallo 302950100443009424-302950100443009424 -- @1.4
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_DUPLICATO per codice avviso non valido nell'intervallo 302950100443009424-302950100443009424`
- **message**: AssertionError: Expected modal header to contain 'Questo avviso è stato già pagato!', but got: 'Si è verificato un errore imprevisto'
- **trace**:
```
[... earlier frames omitted ...]
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Application returned generic error modal instead of specific domain error modal for duplicate payment.

### Category
application bug

### Recommended action
Fix error handling mapping in backend/frontend to properly render specific error messages instead of generic errors.

---

# 4. Viene mostrato l'errore PAA_PAGAMENTO_SCADUTO per codice avviso non valido nell'intervallo 302990000000000000-302999999999999999 -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCADUTO per codice avviso non valido nell'intervallo 302990000000000000-302999999999999999`
- **message**: AssertionError: Expected modal header to contain 'L’avviso è scaduto e non è più possibile pagarlo', but got: 'Si è verificato un errore imprevisto'
- **trace**:
```
[... earlier frames omitted ...]
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Application returned generic fallback error modal instead of specific expired notice error message.

### Category
application bug

### Recommended action
Ensure error code `PAA_PAGAMENTO_SCADUTO` is properly handled and mapped to the expected UI modal content.

---

# 5. La lista PSP è ordinata per nome nella pagina di selezione PSP
- **status**: broken
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per nome nella pagina di selezione PSP`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Test got stuck on `/inserisci-dati-avviso` page because action button `#paymentSummaryButtonPay` was not available within 5s.

### Category
environment

### Recommended action
Investigate why frontend flow transitions stall or increase explicit locator timeouts for slow environment responses.

---

# 6. La lista PSP è ordinata per commissione in ordine crescente nella pagina di riepilogo
- **status**: broken
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per commissione in ordine crescente nella pagina di riepilogo`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Element `#paymentSummaryButtonPay` timed out waiting to appear on page `/inserisci-dati-avviso`.

### Category
environment

### Recommended action
Check environment performance and API availability for step initialization.

---

# 7. Opzione login disponibile durante l'inserimento dell'email
- **status**: broken
- **fullName**: `Verifica disponibilità login: Opzione login disponibile durante l'inserimento dell'email`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Payment summary pay button locator timed out on notice data entry page.

### Category
environment

### Recommended action
Ensure test setup correctly fills prerequisite notice data before asserting login availability elements.

---

# 8. Click sul tasto indietro riporta alla pagina precedente del flusso -- @1.5
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Click sul tasto indietro riporta alla pagina precedente del flusso`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Playwright navigation timeout exceeded 15000ms when handling back navigation.

### Category
environment

### Recommended action
Verify client-side routing behavior on back button click and review environment response times.

---

# 9. Navigazione - pagina dati avviso
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Navigazione - pagina dati avviso`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Timeout waiting for page load event when navigating to notice data page.

### Category
environment

### Recommended action
Check dev environment network connectivity and page load events.

---

# 10. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Button locator `#paymentSummaryButtonPay` timed out after 5000ms during payment activation setup.

### Category
environment

### Recommended action
Review if API responses required to render `#paymentSummaryButtonPay` are delayed or failing in DEV environment.

---

# 11. Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Locator `button:has-text('Indietro')` failed to appear within 5000ms on the root route.

### Category
application bug

### Recommended action
Verify if page redirection redirected back to root URL unexpected due to state loss or missing UI element.

---

# 12. La lista PSP è ordinata per nome in ordine crescente nella pagina di riepilogo
- **status**: broken
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per nome in ordine crescente nella pagina di riepilogo`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Locator `#paymentSummaryButtonPay` timed out on `/inserisci-dati-avviso`.

### Category
environment

### Recommended action
Increase standard element wait timeout or investigate backend latency on dev environment.

---

# 13. Inserimento dati - errori -  Click sul tasto continua con campo non compilato -- @1.3
- **status**: broken
- **fullName**: `Validazione sintattica dei campi: Inserimento dati - errori -  Click sul tasto continua con campo non compilato`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Playwright navigation timeout (15000ms) triggered while performing test step.

### Category
environment

### Recommended action
Investigate environment response stability and consider optimizing page load strategy.

---

# 14. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Timeout on locator `#paymentSummaryButtonPay` during Worldpay card flow activation.

### Category
environment

### Recommended action
Investigate downstream service dependencies causing delay in enabling payment summary action button.

---

# 15. Viene mostrato il codice di errore per ente creditore non raggiungibile -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato il codice di errore per ente creditore non raggiungibile`
- **message**: AssertionError: Expected modal header to contain 'L’Ente Creditore sta avendo problemi nella risposta', but got: 'Si è verificato un errore imprevisto'
- **trace**:
```
[... earlier frames omitted ...]
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Application returned generic error banner instead of specific unreachable creditor entity message.

### Category
application bug

### Recommended action
Fix error handling code for unreachable creditor responses to display the targeted error message modal.

---

# 16. La lista PSP è ordinata per nome in ordine decrescente nella pagina di riepilogo
- **status**: broken
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per nome in ordine decrescente nella pagina di riepilogo`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Locator `#paymentSummaryButtonPay` did not render within 5000ms.

### Category
environment

### Recommended action
Ensure environment stability and review network requests triggering DOM updates.

---

# 17. Navigazione - Inserimento email
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Navigazione - Inserimento email`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Page load navigation exceeded Playwright timeout limit of 15000ms.

### Category
environment

### Recommended action
Verify host availability and responsiveness during execution.

---

# 18. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
[... earlier frames omitted ...]
    assert "Hai pagato" in message_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Payment transaction failed during authenticated Poste card flow execution instead of succeeding.

### Category
application bug

### Recommended action
Inspect payment gateway integration logs for authenticated Poste card transactions to resolve failure cause.

---

# 19. Inserimento dati - errori - indirizzo email diverso da ripeti
- **status**: broken
- **fullName**: `Validazione sintattica dei campi: Inserimento dati - errori - indirizzo email diverso da ripeti`
- **message**: playwright._impl._errors.TimeoutError: Timeout 15000ms exceeded.
=========================== logs ===========================
waiting for navigation until 'load'
============================================================
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 264, in continuation
    event = await waiter.result()
            ^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Page navigation timed out after 15000ms waiting for the 'load' event.

### Category
environment

### Recommended action
Check environment load and latency; increase standard Playwright navigation timeout if necessary.

---

# 20. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Locator `#paymentSummaryButtonPay` timed out after 5000ms on initial notice entry page.

### Category
environment

### Recommended action
Investigate API/rendering delays on `https://dev.checkout.pagopa.it/inserisci-dati-avviso`.

---

## Common patterns

- **Environment Uninstability & Page Timeouts**: A majority of broken tests were caused by `TimeoutError: Timeout 15000ms exceeded` waiting for navigation load events, or explicit 5000ms timeouts on locator `#paymentSummaryButtonPay` at `https://dev.checkout.pagopa.it/inserisci-dati-avviso`. This indicates high response latency or backend slowness in the `dev` test environment.
- **Generic Error Fallbacks (Application Bugs)**: Multiple functional test failures occurred because the frontend application displays a generic error message (`'Si è verificato un errore imprevisto'`) instead of rendering specific expected business error modals (e.g., `PAA_PAGAMENTO_DUPLICATO`, `PAA_PAGAMENTO_SCADUTO`, unreachable creditor errors).