# 1. Un pagamento con configurazione carta "Worldpay" viene completato con successo -- @1.3
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Worldpay" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded. logs: waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 288, in wait_for_url
    async with self.expect_navigation(
        url=url, waitUntil=waitUntil, timeout=timeout
    ):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_event_context_manager.py", line 33, in __aexit__
    await self._future
```
### Root cause
Navigation to SPID IDP SAML SSO endpoint (`idp.uat.oneid.pagopa.it`) timed out after 80 seconds.

### Category
environment

### Recommended action
Verify availability and response latency of the UAT SPID IDP endpoint; consider extending timeout or investigating provider downtime.

---

# 2. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded. logs: waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 288, in wait_for_url
    async with self.expect_navigation(
        url=url, waitUntil=waitUntil, timeout=timeout
    ):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_event_context_manager.py", line 33, in __aexit__
    await self._future
```
### Root cause
Navigation to SPID IDP SAML SSO endpoint (`idp.uat.oneid.pagopa.it`) timed out after 80 seconds.

### Category
environment

### Recommended action
Verify health of the UAT SPID authentication provider and check network connectivity between test runners and the IDP.

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
```
### Root cause
Payment transaction failed downstream during authorization/capture via the Poste gateway, returning an unsuccessful payment status UI message.

### Category
application bug

### Recommended action
Investigate payment gateway authorization logs for Poste integration in UAT to determine why transaction authorization failed.

---

# 4. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded. logs: waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 288, in wait_for_url
    async with self.expect_navigation(
        url=url, waitUntil=waitUntil, timeout=timeout
    ):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_event_context_manager.py", line 33, in __aexit__
    await self._future
```
### Root cause
Navigation to SPID IDP SAML SSO endpoint (`idp.uat.oneid.pagopa.it`) timed out after 80 seconds.

### Category
environment

### Recommended action
Check SPID IDP service availability in UAT environment.

---

# 5. Accesso SPID completato con successo
- **status**: broken
- **fullName**: `Autenticazione con SPID: Accesso SPID completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded. logs: waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 288, in wait_for_url
    async with self.expect_navigation(
        url=url, waitUntil=waitUntil, timeout=timeout
    ):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_event_context_manager.py", line 33, in __aexit__
    await self._future
```
### Root cause
Navigation to SPID IDP SAML SSO endpoint (`idp.uat.oneid.pagopa.it`) timed out after 80 seconds.

### Category
environment

### Recommended action
Inspect mock/test SPID IDP provider status and retry after confirming endpoint responsiveness.

---

# 6. Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://uat.checkout.pagopa.it/)
- **trace**:
```
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/e2e/checkout/steps/back_navigation.py", line 88, in step_click_button
    locate_and_click(page, BUTTON_SELECTORS[button_text])
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
```
### Root cause
The "Indietro" button was not visible or available on the page within 5 seconds because the app remained at `https://uat.checkout.pagopa.it/` instead of navigating to `/scegli-metodo`.

### Category
flaky

### Recommended action
Ensure pre-requisite page navigation renders before attempting interaction, or increase element wait timeout for step transitions.

---

# 7. Logout SPID completato con successo
- **status**: broken
- **fullName**: `Autenticazione con SPID: Logout SPID completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Timeout 80000ms exceeded. logs: waiting for navigation to "***/idp.uat.oneid.pagopa.it/samlsso" until 'load'
- **trace**:
```
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 288, in wait_for_url
    async with self.expect_navigation(
        url=url, waitUntil=waitUntil, timeout=timeout
    ):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_event_context_manager.py", line 33, in __aexit__
    await self._future
```
### Root cause
Navigation to SPID IDP SAML SSO endpoint (`idp.uat.oneid.pagopa.it`) timed out after 80 seconds.

### Category
environment

### Recommended action
Verify UAT SPID IDP service availability and response behavior.

---

# 8. Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://uat.checkout.pagopa.it/)
- **trace**:
```
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/e2e/checkout/steps/back_navigation.py", line 88, in step_click_button
    locate_and_click(page, BUTTON_SELECTORS[button_text])
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
```
### Root cause
The "Indietro" button locator timed out (5000 ms) because page context stayed at `https://uat.checkout.pagopa.it/` instead of reaching `/inserisci-carta`.

### Category
flaky

### Recommended action
Verify step initialization logic and wait explicitly for the targeted route (`/inserisci-carta`) before looking for UI elements.

---

# 9. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
```
### Root cause
Payment transaction failed downstream during authorization/capture via Wordline gateway, displaying failure message instead of success.

### Category
application bug

### Recommended action
Check backend logs for Wordline gateway payment processing errors in the UAT environment.

---

# 10. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
```
### Root cause
The backend returned a Creditor Institution error instead of the expected unknown payment error (`PAA_PAGAMENTO_SCONOSCIUTO`), causing a modal title mismatch.

### Category
application bug

### Recommended action
Verify whether mock/stub services for Creditor Institution in UAT are misconfigured or returning generic errors instead of `PAA_PAGAMENTO_SCONOSCIUTO`.

---

## Common patterns

- **SPID IDP Environment Unavailability / Timeout (Failures 1, 2, 4, 5, 7)**: 5 out of 10 failures were caused by `TimeoutError` (80000 ms) waiting for navigation to `idp.uat.oneid.pagopa.it/samlsso`, pointing to an outage or severe latency in the UAT SPID IDP service.
- **Payment Gateway Authorization Failures (Failures 3, 9)**: Unauthenticated payment activation tests for specific card providers (Poste, Wordline) failed on step assertion due to receiving `"Il pagamento non è andato a buon fine"`.
- **Navigation Timing/Flakiness (Failures 6, 8)**: Back navigation tests failed to locate the `'Indietro'` button because the application did not navigate past the root URL `https://uat.checkout.pagopa.it/` prior to the interaction attempt.