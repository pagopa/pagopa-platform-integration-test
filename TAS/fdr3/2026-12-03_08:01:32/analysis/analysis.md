# 1. Recupero di tutti i FdR pubblicati da ieri
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati da ieri`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```

```
### Root cause
The endpoint returned an HTTP 403 Forbidden status code instead of the expected 200 OK due to missing or invalid authorization credentials/permissions.

### Category
environment

### Recommended action
Verify that the test suite is configured with valid API keys/tokens and that the target role has access permissions to the endpoint.

---

# 2. Verifica paginazione FdR pubblicati pagina 1
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione FdR pubblicati pagina 1`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Inserimento pagamenti per test paginazione" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: E che lo scenario "Creazione del flusso di rendicontazione per test paginazione" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Allora il PSP riceve il codice di stato HTTP 201
Substep info: Assertion Failed: Codice di stato atteso 201 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- **trace**:
```
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
```
### Root cause
Prerequisite setup step failed with HTTP 403 Forbidden while attempting to create a reporting flow.

### Category
environment

### Recommended action
Ensure authorization headers or API keys are properly injected for setup requests.

---

# 3. Pubblicazione della revisione 2
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Pubblicazione della revisione 2`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Creazione della revisione 2 confermata" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Dato che lo scenario "Verifica revisione dopo prima pubblicazione" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Dato che lo scenario "Pubblicazione della prima revisione" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Dato che lo scenario "Aggiunta di 3 pagamenti alla revisione iniziale" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: E che lo scenario "Creazione del flusso iniziale utilizzato per i test di revisione" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Allora il PSP riceve il codice di stato HTTP 201
Substep info: Assertion Failed: Codice di stato atteso 201 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- **trace**:
```
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
```
### Root cause
Prerequisite chain failed because creating the initial flow returned HTTP 403 Forbidden instead of HTTP 201.

### Category
environment

### Recommended action
Verify authentication setup and permissions for PSP flow creation endpoints in the test environment.

---

# 4. Creazione del flusso di rendicontazione per il test di aggiunta pagamenti
- **status**: failed
- **fullName**: `Aggiunta di pagamenti a un flusso di rendicontazione: Creazione del flusso di rendicontazione per il test di aggiunta pagamenti`
- **message**: AssertionError: Codice di stato atteso 201 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```

```
### Root cause
Flow creation endpoint denied access with an HTTP 403 Forbidden error response.

### Category
environment

### Recommended action
Check environment gateway configurations and test token scope permissions for creating flows.

---

# 5. Pubblicazione della prima revisione
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Pubblicazione della prima revisione`
- **message**: AssertionError: FAILED SUB-STEP: E che lo scenario "Creazione del flusso iniziale utilizzato per i test di revisione" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Allora il PSP riceve il codice di stato HTTP 201
Substep info: Assertion Failed: Codice di stato atteso 201 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- **trace**:
```
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
```
### Root cause
Initial flow creation prerequisite failed due to an HTTP 403 Forbidden response.

### Category
environment

### Recommended action
Verify authorization configuration and service permissions in the integration environment.

---

# 6. Recupero di tutti i FdR pubblicati filtrati per PSP
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati filtrati per PSP`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```

```
### Root cause
The endpoint returned HTTP 403 Forbidden when retrieving published FdR records filtered by PSP.

### Category
environment

### Recommended action
Update test credentials and subscription keys required for organization API queries.

---

# 7. Verifica paginazione FdR creati pagina 2
- **status**: failed
- **fullName**: `Verifica paginazione per le API PSP: Verifica paginazione FdR creati pagina 2`
- **message**: AssertionError: FAILED SUB-STEP: E che lo scenario "Creazione del flusso di rendicontazione per test paginazione PSP" è stato eseguito con successo
Substep info: Assertion Failed: FAILED SUB-STEP: Allora il PSP riceve il codice di stato HTTP 201
Substep info: Assertion Failed: Codice di stato atteso 201 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
- **trace**:
```
Traceback (of failed substep):
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
```
### Root cause
Prerequisite scenario failed during PSP flow creation due to HTTP 403 Forbidden.

### Category
environment

### Recommended action
Ensure test runner credentials have write permissions for PSP APIs in the test environment.

---

## Common patterns
- **Environment Access Authorization Failure**: All reported test failures are triggered by HTTP 403 Forbidden errors (`"You are not allowed to access this resource."`), indicating either expired/missing API tokens, incorrect subscription keys, or misconfigured access policies in the target environment API Gateway.