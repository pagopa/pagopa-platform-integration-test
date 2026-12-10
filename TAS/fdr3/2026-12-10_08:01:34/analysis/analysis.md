# 1. Recupero di tutti i FdR pubblicati filtrati per PSP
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
The API returned an unexpected 403 Forbidden status code instead of 200 due to invalid or missing access permissions/API keys in the request headers.

### Category
environment

### Recommended action
Verify that the test execution environment is configured with valid credentials, API subscription keys, and authorization roles to access the organization FdR endpoints.

---

# 2. Verifica paginazione FdR pubblicati pagina 1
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
The request failed with HTTP 403 Forbidden due to access restrictions or missing/expired authorization credentials on the targeted endpoint.

### Category
environment

### Recommended action
Check authorization policies and ensure test accounts/headers have appropriate permissions for the organization pagination endpoints.

---

# 3. Verifica paginazione pagamenti pubblicati pagina 1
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
The endpoint rejected the request with HTTP 403 Forbidden due to insufficient permissions or invalid authentication token.

### Category
environment

### Recommended action
Ensure valid credentials and active API keys with organization-level access permissions are being supplied during test setup.

---

# 4. Recupero di tutti i FdR pubblicati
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
HTTP 403 Forbidden error returned by the API gateway/backend due to unauthorized access attempt.

### Category
environment

### Recommended action
Validate environmental secrets and API gateway authorization policies for FdR published endpoints.

---

# 5. Verifica paginazione FdR pubblicati pagina 2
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
The endpoint returned HTTP 403 Forbidden due to missing or invalid authorization headers.

### Category
environment

### Recommended action
Verify authentication tokens and access control configuration in the test environment for pagination requests.

---

# 6. Verifica paginazione pagamenti pubblicati pagina 2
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
Request rejected with HTTP 403 Forbidden error because authorization credentials failed or lacked scope.

### Category
environment

### Recommended action
Check test environment setup to ensure authorization headers are properly populated and authorized for organization endpoints.

---

# 7. Recupero di tutti i FdR pubblicati da ieri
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
Access to the requested endpoint was forbidden (HTTP 403) due to an authorization issue.

### Category
environment

### Recommended action
Verify API key validity, subscription credentials, and permissions configured for the test environment.

---

## Common patterns

All 7 test failures across the `TAS - fdr3 integration` suite share an identical failure mode: the API requests return an HTTP `403 Forbidden` (`{"statusCode": 403, "message": "You are not allowed to access this resource."}`) instead of the expected `200 OK`. 

This points directly to an **environment / configuration issue** regarding authentication or authorization:
- Expiry or invalidation of API subscription keys or OAuth tokens used in test headers.
- Missing or misconfigured access control list (ACL) / RBAC permissions on API Gateway endpoints for the test organization entity.