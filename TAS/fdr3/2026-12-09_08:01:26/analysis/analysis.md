# 1. Verifica paginazione pagamenti pubblicati pagina 1
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione pagamenti pubblicati pagina 1`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
The endpoint returned an HTTP 403 Forbidden error due to invalid/missing authorization credentials or insufficient access permissions for the requested resource.

### Category
environment

### Recommended action
Verify that the test execution environment has valid API keys/tokens configured and that the target organization role permissions are correctly provisioned in the gateway.

---

# 2. Recupero di tutti i FdR pubblicati filtrati per PSP
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati filtrati per PSP`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
HTTP 403 Forbidden received instead of HTTP 200, indicating permission/authorization misconfiguration for organization API queries.

### Category
environment

### Recommended action
Check API Gateway subscription keys and authorization headers used in the test suite setup.

---

# 3. Recupero di tutti i FdR pubblicati da ieri
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati da ieri`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
HTTP 403 Access Denied returned from the API endpoint.

### Category
environment

### Recommended action
Ensure authorization credentials for the organization endpoint are active and correctly set in the test environment configuration.

---

# 4. Verifica paginazione FdR pubblicati pagina 1
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione FdR pubblicati pagina 1`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
API request rejected with HTTP 403 Forbidden due to authorization access restrictions.

### Category
environment

### Recommended action
Verify organization client credentials and access policies on the target gateway environment.

---

# 5. Verifica paginazione pagamenti pubblicati pagina 2
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione pagamenti pubblicati pagina 2`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
Request blocked with HTTP 403 Forbidden owing to invalid or missing permissions for organization API endpoints.

### Category
environment

### Recommended action
Check environment configuration and refresh secret tokens or subscription keys used for organization API tests.

---

# 6. Verifica paginazione FdR pubblicati pagina 2
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione FdR pubblicati pagina 2`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
Access denied (HTTP 403) when querying the pagination endpoint for published FdR.

### Category
environment

### Recommended action
Verify that the test context has appropriate authorization tokens assigned for accessing organization resources.

---

# 7. Recupero di tutti i FdR pubblicati
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
    ~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

### Root cause
Authorization failure (HTTP 403) across organization query endpoints.

### Category
environment

### Recommended action
Inspect API Gateway policies and secrets in CI/CD pipeline variables to restore proper authorization access for integration tests.

---

## Common patterns

All 7 test failures across the suite failed with the exact same error: `AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }`.

This indicates a systematic authorization or environment configuration issue. The subscription key or Bearer token assigned to the organization API endpoints in the test environment has either expired, been misconfigured, or lacks the necessary RBAC permissions to access the published FdR and payments resources.