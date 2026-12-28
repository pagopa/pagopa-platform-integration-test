# 1. Viene mostrato l'errore PAA_PAGAMENTO_SCONOSCIUTO per codice avviso non valido nell'intervallo 302400000000000000-302409999999999999 -- @1.1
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
```
### Root cause
The application displayed the creditor error modal instead of the unknown payment notice error modal when triggering an invalid notice code.

### Category
application bug

### Recommended action
Verify mapping of PAA_PAGAMENTO_SCONOSCIUTO error codes to ensure the UI renders the correct error modal.

---

# 2. Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /inserisci-carta (flusso carta con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
```
### Root cause
The 'Indietro' button was not rendered or visible within 5000 ms on the page URL `https://dev.checkout.pagopa.it/`.

### Category
application bug

### Recommended action
Check back-navigation rendering logic on `/inserisci-carta` when `enablePspPage=true` is set.

---

# 3. La lista PSP è ordinata per nome in ordine crescente nella pagina di riepilogo
- **status**: failed
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per nome in ordine crescente nella pagina di riepilogo`
- **message**: AssertionError: Name list not ascending at index 0: 'NEXI PAYMENTS S.P.A.' > 'Mooney S.p.A.'
Full list: ['NEXI PAYMENTS S.P.A.', 'Mooney S.p.A.', 'Intesa Sanpaolo S.p.A.']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
```
### Root cause
The PSP list was returned in descending order ('NEXI' > 'Mooney' > 'Intesa Sanpaolo') instead of ascending order.

### Category
application bug

### Recommended action
Inspect the PSP list sorting implementation in the summary page to ensure ascending sorting is correctly applied.

---

# 4. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
```
### Root cause
Payment transaction failed during checkout processing for Poste card configuration.

### Category
application bug

### Recommended action
Investigate backend integration logs and gateway responses for Poste card payment processing failures.

---

# 5. Un pagamento con configurazione carta "Poste" viene completato con successo -- @1.1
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
```
### Root cause
Authenticated checkout payment flow failed when processing transactions with Poste card configuration.

### Category
application bug

### Recommended action
Check authentication handoff and payment gateway authorization for Poste card transactions in dev environment.

---

# 6. La lista PSP è ordinata per nome in ordine decrescente nella pagina di riepilogo
- **status**: failed
- **fullName**: `Ordinamento della lista di PSP: La lista PSP è ordinata per nome in ordine decrescente nella pagina di riepilogo`
- **message**: AssertionError: Name list not descending at index 0: 'Intesa Sanpaolo S.p.A.' < 'Mooney S.p.A.'
Full list: ['Intesa Sanpaolo S.p.A.', 'Mooney S.p.A.', 'NEXI PAYMENTS S.P.A.']
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
```
### Root cause
The PSP list was returned in ascending order ('Intesa Sanpaolo' < 'Mooney' < 'NEXI') instead of descending order.

### Category
application bug

### Recommended action
Review the descending sort comparator parameter passed to the PSP sorting service/component.

---

# 7. Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)
- **status**: broken
- **fullName**: `Navigazione Lineare per il flusso di Pagamento: Flusso lista PSP - indietro da /scegli-metodo (wallet salvato con enablePspPage=true)`
- **message**: RuntimeError: Timeout on locator 'button:has-text('Indietro')' after 5000 ms (url: https://dev.checkout.pagopa.it/)
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.3/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
```
### Root cause
The 'Indietro' back button could not be located within the 5-second timeout on the main checkout page.

### Category
application bug

### Recommended action
Verify back button visibility and selector state during step transitions with `enablePspPage=true`.

---

## Common patterns

- **Poste Card Payment Failures**: Both standard and authenticated payment flows using the "Poste" card configuration failed with the result message `'Il pagamento non è andato a buon fine'`, indicating a potential issue with the Poste payment integration/gateway mock.
- **PSP Sorting Logic Reversal**: PSP list ordering tests failed in both ascending and descending scenarios because the sorting order returned by the application was inverted.
- **UI Navigation Timeouts**: Linear navigation tests failed due to timeouts locating the `'Indietro'` button, suggesting UI routing or button rendering issues when `enablePspPage=true`.