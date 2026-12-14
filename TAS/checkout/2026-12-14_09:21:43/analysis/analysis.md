# 1. Viene mostrato l'errore PAA_PAGAMENTO_DUPLICATO per codice avviso non valido nell'intervallo 302950100443009424-302950100443009424 -- @1.4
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
The specific error response for duplicate payment (`PAA_PAGAMENTO_DUPLICATO`) is not handled in the frontend error mapping, causing it to render the generic error modal instead of the expected duplicate payment message.

### Category
application bug

### Recommended action
Update the UI error handler to properly map `PAA_PAGAMENTO_DUPLICATO` to the modal containing "Questo avviso è stato già pagato!".

---

# 2. Click sul tasto indietro riporta alla pagina precedente del flusso -- @1.5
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
Page load navigation timed out (15000ms) after clicking the back button during linear navigation.

### Category
environment

### Recommended action
Investigate DEV environment latency and page transition overhead, or adjust navigation timeout limits for slow test environments.

---

# 3. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '[data-testid='KeyboardIcon']' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Element `[data-testid='KeyboardIcon']` failed to render within the 5-second locator timeout on the landing page during authenticated payment activation.

### Category
environment

### Recommended action
Verify frontend component rendering speeds and API call responsiveness on authenticated initialization in DEV.

---

# 4. Navigazione - Conferma pagina di riepilogo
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
Navigation timed out while waiting for the target page to trigger the `load` event upon confirming the summary page.

### Category
environment

### Recommended action
Check backend response times and server health for summary confirmation requests in the DEV environment.

---

# 5. Inserimento dati - errori -  Click sul tasto continua con campo non compilato -- @1.3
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
Test timed out expecting a page load event when clicking continue on an uncompiled field, likely because client validation stopped form submission without navigating.

### Category
environment

### Recommended action
Align test assertion to check for inline validation messages instead of waiting for full page load navigation events.

---

# 6. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
The payment summary pay button (`#paymentSummaryButtonPay`) was not displayed within 5000ms on `/inserisci-dati-avviso`.

### Category
environment

### Recommended action
Inspect backend API performance and notice activation response times on the dev environment.

---

# 7. Viene mostrato l'errore PAA_PAGAMENTO_SCADUTO per codice avviso non valido nell'intervallo 302990000000000000-302999999999999999 -- @1.2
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
Expired payment response (`PAA_PAGAMENTO_SCADUTO`) falls back to a generic error message modal instead of displaying the expired notice warning.

### Category
application bug

### Recommended action
Ensure frontend translation mapping handles `PAA_PAGAMENTO_SCADUTO` error codes to display the appropriate modal header.

---

# 8. Inserimento dati - errori -  Inserimento indirizzo email non valido -- @1.3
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
Navigation wait timed out because submitting an invalid email address triggers inline form errors without initiating a page navigation load.

### Category
environment

### Recommended action
Refactor the test step to assert inline validation elements rather than waiting for page load navigation.

---

# 9. La lista PSP è ordinata per commissione nella pagina di selezione PSP
- **status**: broken
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per commissione nella pagina di selezione PSP`
- **message**: RuntimeError: Timeout on locator '#paymentSummaryButtonPay' after 5000 ms (url: https://dev.checkout.pagopa.it/inserisci-dati-avviso)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
The payment button `#paymentSummaryButtonPay` timed out waiting to render on the notice entry page.

### Category
environment

### Recommended action
Check backend service health and API network calls occurring on `/inserisci-dati-avviso`.

---

# 10. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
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
Locator `#paymentSummaryButtonPay` was not available within 5 seconds on the notice data entry page.

### Category
environment

### Recommended action
Ensure dev environment payment activation services are responding within expected SLAs.

---

# 11. Opzione login disponibile durante l'inserimento dell'email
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
Form submit element `#paymentSummaryButtonPay` timed out on `/inserisci-dati-avviso`.

### Category
environment

### Recommended action
Verify downstream dependency services and frontend rendering performance on the initial notice page.

---

# 12. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'Si è verificato un errore imprevisto'
- **trace**:
```
[... earlier frames omitted ...]
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
Unknown payment code error (`PAA_PAGAMENTO_SCONOSCIUTO`) renders generic fallback modal instead of "Non riusciamo a trovare l’avviso".

### Category
application bug

### Recommended action
Map `PAA_PAGAMENTO_SCONOSCIUTO` backend error to the specific user error modal in frontend code.

---

# 13. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: RuntimeError: Timeout on locator '[data-testid='KeyboardIcon']' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
`[data-testid='KeyboardIcon']` locator failed to load within 5000 ms timeout on landing page.

### Category
environment

### Recommended action
Investigate frontend bundle loading and DOM rendering performance on authenticated flows.

---

# 14. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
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
Button `#paymentSummaryButtonPay` timed out on `/inserisci-dati-avviso`.

### Category
environment

### Recommended action
Verify dev environment backend activation service status.

---

# 15. Logout SPID completato con successo
- **status**: broken
- **fullName**: `Autenticazione con SPID: Logout SPID completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 10000ms exceeded.
Call log:
  - waiting for locator("svg[data-testid='AccountCircleRoundedIcon']").first to be visible
- **trace**:
```
[... earlier frames omitted ...]
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
SPID account icon `svg[data-testid='AccountCircleRoundedIcon']` was not visible within 10 seconds during the SPID logout flow.

### Category
environment

### Recommended action
Check mock SPID identity provider uptime and responsiveness in the DEV test environment.

---

# 16. Accesso SPID completato con successo
- **status**: broken
- **fullName**: `Autenticazione con SPID: Accesso SPID completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 10000ms exceeded.
Call log:
  - waiting for locator("svg[data-testid='AccountCircleRoundedIcon']").first to be visible
- **trace**:
```
[... earlier frames omitted ...]
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Target header icon `AccountCircleRoundedIcon` failed to become visible after completing SPID login.

### Category
environment

### Recommended action
Inspect SPID mock authentication backend response times and callback processing in DEV.

---

# 17. Assenza loop di navigazione per indietro successivi da pagina Modifica metodo di pagamento
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Assenza loop di navigazione per indietro successivi da pagina Modifica metodo di pagamento`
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
Playwright timed out (15000ms) waiting for navigation load event when pressing back from payment method modification page.

### Category
environment

### Recommended action
Verify client history navigation events to ensure no hanging routing promises occur when navigating backwards.

---

# 18. Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
[... earlier frames omitted ...]
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Back button `button:has-text('Indietro')` was missing because the application stayed on `https://dev.checkout.pagopa.it/` instead of navigating to `/scegli-metodo`.

### Category
environment

### Recommended action
Investigate page state redirection triggers when wallet flag `enablePspPage=true` is set.

---

# 19. Navigazione - Scelta metodo di pagamento “Carte di Credito”
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Navigazione - Scelta metodo di pagamento “Carte di Credito”`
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
Timeout waiting for page load navigation upon selecting credit card payment method.

### Category
environment

### Recommended action
Check backend response times and API endpoints called when selecting payment methods.

---

# 20. Viene mostrato il codice di errore per ente creditore non raggiungibile -- @1.1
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
Unreachable creditor error triggers generic unexpected error modal instead of specific failure header.

### Category
application bug

### Recommended action
Ensure frontend translation/mapping component handles unreachable creditor response codes properly.

---

## Common patterns

1. **Unmapped Domain Error Codes (Application Bug)**:
   Multiple assertion failures (`#1`, `#7`, `#12`, `#20`) occur because specific backend error codes (`PAA_PAGAMENTO_DUPLICATO`, `PAA_PAGAMENTO_SCADUTO`, `PAA_PAGAMENTO_SCONOSCIUTO`, unreachable creditor) are not correctly mapped in the UI layer. Instead of displaying user-friendly error headers, the frontend renders a fallback generic error header: `'Si è verificato un errore imprevisto'`.

2. **Environment & Navigation Timeouts (Environment)**:
   The majority of broken tests (`#2`, `#3`, `#4`, `#5`, `#6`, `#8`, `#9`, `#10`, `#11`, `#13`, `#14`, `#15`, `#16`, `#17`, `#18`, `#19`) fail due to timeouts on key UI locators (`#paymentSummaryButtonPay`, `AccountCircleRoundedIcon`, `KeyboardIcon`) or navigation load triggers. This points to high latency or instability in the `dev.checkout.pagopa.it` environment and its underlying mock/backend services.