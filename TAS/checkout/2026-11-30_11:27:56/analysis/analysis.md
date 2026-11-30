# 1. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
- **status**: failed
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999`
- **message**: AssertionError: Expected modal header to contain 'Non riusciamo a trovare l’avviso', but got: 'L’Ente Creditore sta avendo problemi nella risposta'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 245, in step_error_modal_header
    assert expected_header in header_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
The application returned a generic Creditor Institution error modal instead of the expected unknown payment (`PAA_PAGAMENTO_SCONOSCIUTO`) modal header.

### Category
application bug

### Recommended action
Investigate backend error mapping for the notice code range `302400000000000000-302409999999999999` to ensure `PAA_PAGAMENTO_SCONOSCIUTO` maps to the correct modal title in the UI.

---

# 2. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 120000ms exceeded.
Call log:
  - waiting for locator("#responsePageMessageTitle") to be visible
    - waiting for" https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/init?TK=A1DD38AF7C911E0D7B48A266C3A8CF065FAC5019702697C0A8CC79995B92C56E31E8B4B7938A5C16" navigation to finish...
    - navigated to "https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/init?TK=A1DD38AF7C911E0D7B48A266C3A8CF065FAC5019702697C0A8CC79995B92C56E31E8B4B7938A5C16"
    - waiting for" https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/check?TK=A1DD38AF7C911E0D7B48A266C3A8CF065FAC5019702697C0A8CC79995B92C56E31E8B4B7938A5C16" navigation to finish...
    - navigated to "https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/check?TK=A1DD38AF7C911E0D7B48A266C3A8CF065FAC5019702697C0A8CC79995B92C56E31E8B4B7938A5C16"
    - waiting for" https://stg3dserver.nexi.it/IGFS_3DS_SERVER_GUI/brw/auth/notify?TK=C8390D60CDF8FBCD818C350EE3CF55901EDC3FDE77347DAC7499E63560CC37793C76052634AE5F04" navigation to finish...
    - navigated to "https://stg3dserver.nexi.it/IGFS_3DS_SERVER_GUI/brw/auth/notify?TK=C8390D60CDF8FBCD818C350EE3CF55901EDC3FDE77347DAC7499E63560CC37793C76052634AE5F04"
- **trace**:
```
[... earlier frames omitted ...]
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 20298, in wait_for
    self._sync(
    ~~~~~~~~~~^
        self._impl_obj.wait_for(timeout=to_milliseconds(timeout), state=state)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
           ~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_locator.py", line 741, in wait_for
    await self._frame.wait_for_selector(
        self._selector, strict=True, timeout=timeout, state=state
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 394, in wait_for_selector
    await self._channel.send(
        "waitForSelector", self._timeout, locals_to_params(locals())
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<3 lines>...
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Timed out after 120 seconds waiting for `#responsePageMessageTitle` during the 3DS authentication flow on Nexi/ACS external endpoints.

### Category
environment

### Recommended action
Check the availability and latency of the external 3DS ACS test environment (`nexigroup.com` / `nexi.it`).

---

# 3. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 120000ms exceeded.
Call log:
  - waiting for locator("#responsePageMessageTitle") to be visible
- **trace**:
```
[... earlier frames omitted ...]
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 20298, in wait_for
    self._sync(
    ~~~~~~~~~~^
        self._impl_obj.wait_for(timeout=to_milliseconds(timeout), state=state)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
           ~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_locator.py", line 741, in wait_for
    await self._frame.wait_for_selector(
        self._selector, strict=True, timeout=timeout, state=state
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 394, in wait_for_selector
    await self._channel.send(
        "waitForSelector", self._timeout, locals_to_params(locals())
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<3 lines>...
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Timed out after 120 seconds waiting for `#responsePageMessageTitle` to display following the 3DS payment auth process.

### Category
environment

### Recommended action
Verify 3DS provider callback processing and check if test environment services or 3DS gateways are responding slowly.

---

# 4. Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/e2e/checkout/steps/back_navigation.py", line 88, in step_click_button
    locate_and_click(page, BUTTON_SELECTORS[button_text])
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
The step failed to locate the back button (`button:has-text('Indietro')`) because the page remained stuck on the root URL (`https://dev.checkout.pagopa.it/`).

### Category
application bug

### Recommended action
Verify why navigation to `/scegli-metodo` failed or timed out before reaching the page containing the 'Indietro' button.

---

# 5. Viene mostrato l'errore PAA_PAGAMENTO_DUPLICATO per codice avviso non valido nell'intervallo 302950100443009424-302950100443009424 -- @1.4
- **status**: broken
- **fullName**: `Attivazione pagamento: Viene mostrato l'errore PAA_PAGAMENTO_DUPLICATO per codice avviso non valido nell'intervallo 302950100443009424-302950100443009424`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 5000ms exceeded.
Call log:
  - waiting for locator("#verifyPaymentTitleError") to be visible
- **trace**:
```
[... earlier frames omitted ...]
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 20298, in wait_for
    self._sync(
    ~~~~~~~~~~^
        self._impl_obj.wait_for(timeout=to_milliseconds(timeout), state=state)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
           ~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_locator.py", line 741, in wait_for
    await self._frame.wait_for_selector(
        self._selector, strict=True, timeout=timeout, state=state
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 394, in wait_for_selector
    await self._channel.send(
        "waitForSelector", self._timeout, locals_to_params(locals())
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<3 lines>...
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
The payment verification error element `#verifyPaymentTitleError` did not appear within the 5-second timeout.

### Category
flaky

### Recommended action
Increase the wait timeout for error modal elements or investigate potential API response latency when checking duplicate payments.

---

# 6. Un pagamento con configurazione carta "Wordline" viene completato con successo -- @1.2
- **status**: failed
- **fullName**: `Attivazione pagamento Autenticato: Un pagamento con configurazione carta "Wordline" viene completato con successo`
- **message**: AssertionError: Expected 'Hai pagato' in result message, but got: 'Il pagamento non è andato a buon fine'
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/steps/checkout_npg.py", line 309, in step_check_payment_success
    assert "Hai pagato" in message_text, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
### Root cause
The Worldline card payment transaction failed on the backend/gateway level, displaying an error message instead of success.

### Category
application bug

### Recommended action
Inspect payment gateway integration logs for Worldline authenticated card flows to determine why authorization failed.

---

# 7. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
- **status**: broken
- **fullName**: `Attivazione pagamento: Un pagamento con configurazione carta "Poste" viene completato con successo`
- **message**: playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 120000ms exceeded.
Call log:
  - waiting for locator("#responsePageMessageTitle") to be visible
    - waiting for" https://stg3dserver.nexi.it/IGFS_3DS_SERVER_GUI/brw/auth/init?TK=4950071389DB3B9EE7F6109A250E0AA76EAB77E6402E7460134AAC2B13AEEE3DBA949B51D2F06383" navigation to finish...
    - navigated to "https://stg3dserver.nexi.it/IGFS_3DS_SERVER_GUI/brw/auth/init?TK=4950071389DB3B9EE7F6109A250E0AA76EAB77E6402E7460134AAC2B13AEEE3DBA949B51D2F06383"
    - waiting for" https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/init?TK=220D439AD6C70AB7E166E458E31A925B5E35101F0C9C1F90FF82B6C50D47B702867581B625D24D8C" navigation to finish...
    - navigated to "https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/init?TK=220D439AD6C70AB7E166E458E31A925B5E35101F0C9C1F90FF82B6C50D47B702867581B625D24D8C"
    - waiting for" https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/check?TK=220D439AD6C70AB7E166E458E31A925B5E35101F0C9C1F90FF82B6C50D47B702867581B625D24D8C" navigation to finish...
    - navigated to "https://3ds1test.nexigroup.com/ACFS_3DS_ACS_GUI/brw/auth/oob/check?TK=220D439AD6C70AB7E166E458E31A925B5E35101F0C9C1F90FF82B6C50D47B702867581B625D24D8C"
    - waiting for" https://stg3dserver.nexi.it/IGFS_3DS_SERVER_GUI/brw/auth/notify?TK=4950071389DB3B9EE7F6109A250E0AA76EAB77E6402E7460134AAC2B13AEEE3DBA949B51D2F06383" navigation to finish...
    - navigated to "https://stg3dserver.nexi.it/IGFS_3DS_SERVER_GUI/brw/auth/notify?TK=4950071389DB3B9EE7F6109A250E0AA76EAB77E6402E7460134AAC2B13AEEE3DBA949B51D2F06383"
- **trace**:
```
[... earlier frames omitted ...]
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/sync_api/_generated.py", line 20298, in wait_for
    self._sync(
    ~~~~~~~~~~^
        self._impl_obj.wait_for(timeout=to_milliseconds(timeout), state=state)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_sync_base.py", line 115, in _sync
    return task.result()
           ~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_locator.py", line 741, in wait_for
    await self._frame.wait_for_selector(
        self._selector, strict=True, timeout=timeout, state=state
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_frame.py", line 394, in wait_for_selector
    await self._channel.send(
        "waitForSelector", self._timeout, locals_to_params(locals())
    )
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 69, in send
    return await self._connection.wrap_api_call(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<3 lines>...
    )
    ^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/playwright/_impl/_connection.py", line 563, in wrap_api_call
    raise rewrite_error(error, f"{parsed_st['apiName']}: {error}") from None
```
### Root cause
Timed out after 120 seconds waiting for `#responsePageMessageTitle` while navigating external Nexi 3DS authentication flow URLs.

### Category
environment

### Recommended action
Check external Nexi 3DS ACS test endpoint stability and performance.

---

# 8. Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/e2e/checkout/steps/back_navigation.py", line 88, in step_click_button
    locate_and_click(page, BUTTON_SELECTORS[button_text])
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/pagopa-platform-integration-test/pagopa-platform-integration-test/src/e2e/checkout/helper.py", line 129, in locate_and_click
    raise RuntimeError(
        f"Timeout on locator '{locator}' after {timeout} ms (url: {current_url})"
    ) from exc
```
### Root cause
Failed to locate `button:has-text('Indietro')` as the page remained stuck on the main URL (`https://dev.checkout.pagopa.it/`) instead of `/inserisci-carta`.

### Category
application bug

### Recommended action
Investigate why routing/navigation to the card insertion step (`/inserisci-carta`) did not occur when `enablePspPage=true`.

---

## Common patterns

1. **Nexi 3DS ACS Environment Timeouts**: Multiple card payment completion tests (Failures #2, #3, #7) timed out after 120,000ms while waiting for `#responsePageMessageTitle` during the 3DS authentication redirect loop involving `stg3dserver.nexi.it` and `3ds1test.nexigroup.com`.
2. **Navigation & Back Button Failures**: Linear flow tests for back navigation (Failures #4 and #8) failed because the browser stayed at the root URL (`https://dev.checkout.pagopa.it/`) rather than transitioning to expected sub-routes (`/scegli-metodo` and `/inserisci-carta`), rendering the `Indietro` button unlocatable.