# 1. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("#frame_CARD_NUMBER") to be visible
    11 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER"></iframe>
    53 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER" src="https://stg-ta.nexigroup.com/phoenix-0.0/v3/?id=CARD_NUMBER&lang=ITA&correlationid=62a76862-207f-4d2d-b67c-6c72685d4277&sessionid=38cbc049-1ea7-4c74-a47d-8dfcfb7eaa29&placeholder=Y"></iframe>
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_client.py", line 108, in __send
    raise error
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
The payment gateway iframe (`#frame_CARD_NUMBER`) failed to become visible within the 30-second timeout, likely due to external service slowness or rendering issues with Nexi/Wordline.

### Category
environment

### Recommended action
Check the third-party gateway (Nexi/Wordline) status in staging and consider increasing the timeout or adding a retry mechanism.

---

# 2. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("#frame_CARD_NUMBER") to be visible
    5 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER"></iframe>
    59 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER" src="https://stg-ta.nexigroup.com/phoenix-0.0/v3/?id=CARD_NUMBER&lang=ITA&correlationid=d6e71db0-054a-428e-b3da-fc7773d4102b&sessionid=9bcf052a-b557-4c41-9b3e-169d0c9c3e0a&placeholder=Y"></iframe>
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_client.py", line 108, in __send
    raise error
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
The payment gateway iframe (`#frame_CARD_NUMBER`) failed to render or become visible within the timeout limit.

### Category
environment

### Recommended action
Verify third-party staging environment stability for the Poste card configuration.

---

# 3. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("#frame_CARD_NUMBER") to be visible
    5 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER"></iframe>
    59 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER" src="https://stg-ta.nexigroup.com/phoenix-0.0/v3/?id=CARD_NUMBER&lang=ITA&correlationid=9074a252-d91e-4e6e-aae4-2b35563cf878&sessionid=9a245b38-1852-4ba8-a4f8-c9067dde13df&placeholder=Y"></iframe>
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_client.py", line 108, in __send
    raise error
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Timeout waiting for the payment iframe (`#frame_CARD_NUMBER`) to appear during Worldpay card test execution.

### Category
environment

### Recommended action
Investigate potential network latency or issues with the Nexi/Worldpay staging integration.

---

# 4. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("#frame_CARD_NUMBER") to be visible
    6 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER"></iframe>
    58 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER" src="https://stg-ta.nexigroup.com/phoenix-0.0/v3/?id=CARD_NUMBER&lang=ITA&correlationid=65aee7b6-2c71-4d3e-b7c7-41078b0483fb&sessionid=30b52090-0dc1-4fcd-8cf8-cc7883e6ee77&placeholder=Y"></iframe>
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_client.py", line 108, in __send
    raise error
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
The card number iframe remained hidden and timed out while waiting for visibility.

### Category
environment

### Recommended action
Check external gateway availability and logs for any rendering bottlenecks.

---

# 5. Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
  File "src/e2e/checkout/steps/back_navigation.py", line 88, in step_click_button
    locate_and_click(page, BUTTON_SELECTORS[button_text])
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
```
### Root cause
The "Indietro" (Back) button was not found or clickable within 5 seconds on the checkout page, causing navigation to fail.

### Category
application bug

### Recommended action
Verify if recent UI changes altered the back button selector or if the page redirected unexpectedly to `dev.checkout.pagopa.it/`.

---

# 6. Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
  File "src/e2e/checkout/steps/back_navigation.py", line 88, in step_click_button
    locate_and_click(page, BUTTON_SELECTORS[button_text])
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
```
### Root cause
Timeout trying to locate and click the "Indietro" button during back-navigation from the payment method selection screen.

### Category
application bug

### Recommended action
Check front-end changes regarding back button rendering and routing logic when `enablePspPage=true`.

---

# 7. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
- **trace**:
```
  File "src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
The system returned a generic creditor issuer error ("L’Ente Creditore sta avendo problemi nella risposta") instead of the expected "Non riusciamo a trovare l’avviso" error modal header for an invalid notice code.

### Category
application bug

### Recommended action
Verify backend error mapping for invalid notice codes in the specified range to ensure correct error messages are displayed.

---

# 8. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("#frame_CARD_NUMBER") to be visible
    5 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER"></iframe>
    59 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER" src="https://stg-ta.nexigroup.com/phoenix-0.0/v3/?id=CARD_NUMBER&lang=ITA&correlationid=bab4307b-0a87-467b-8407-11704163a066&sessionid=f4862db1-a088-4e12-8974-e8c746facfc5&placeholder=Y"></iframe>
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_client.py", line 108, in __send
    raise error
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Timeout waiting for the `#frame_CARD_NUMBER` iframe to become visible in the authenticated Worldpay payment flow.

### Category
environment

### Recommended action
Monitor external payment gateway rendering performance and verify staging environment stability.

---

# 9. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 30000ms exceeded.
Call log:
  - waiting for locator("#frame_CARD_NUMBER") to be visible
    5 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER"></iframe>
    59 × locator resolved to hidden <iframe seamless="" id="frame_CARD_NUMBER" src="https://stg-ta.nexigroup.com/phoenix-0.0/v3/?id=CARD_NUMBER&lang=ITA&correlationid=a00dcab4-106a-447f-a9b2-47b99ea44fd4&sessionid=52a8e152-988b-4264-a817-4449d45be6fc&placeholder=Y"></iframe>
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_client.py", line 108, in __send
    raise error
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Timeout waiting for the `#frame_CARD_NUMBER` iframe to become visible in the authenticated Wordline payment flow.

### Category
environment

### Recommended action
Verify external gateway health and network conditions between the test runner and Nexi/Wordline staging servers.

---

## Common patterns
- **External Gateway Timeouts**: Multiple tests fail due to timeouts waiting for the third-party iframe (`#frame_CARD_NUMBER`) provided by Nexi/Wordline/Worldpay to become visible. This points to external environment/gateway instability.
- **Navigation Timeouts**: Back-navigation tests consistently fail to locate the "Indietro" button within the 5-second threshold, suggesting potential UI regressions or redirection issues.