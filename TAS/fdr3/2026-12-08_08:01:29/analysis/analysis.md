# 1. Recupero di tutti i FdR pubblicati
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
The API request returned a 403 Forbidden error, indicating that the test credentials or API key lack the necessary permissions to access the organization resource.

### Category
environment

### Recommended action
Verify that the test environment is provisioned with the correct roles/permissions and that valid authorization tokens are being injected during test execution.

---

# 2. Verifica paginazione FdR pubblicati pagina 1
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione FdR pubblicati pagina 1`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
Authorization failure (403 Forbidden) when attempting to access the paginated organization endpoint due to insufficient permissions.

### Category
environment

### Recommended action
Check test configuration to ensure proper authorization headers and scopes are applied for organization-level API tests.

---

# 3. Verifica paginazione pagamenti pubblicati pagina 2
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione pagamenti pubblicati pagina 2`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
The test user or API client is unauthorized (403 Forbidden) to retrieve published payments for the organization.

### Category
environment

### Recommended action
Ensure the test execution context correctly authenticates with an authorized profile that has access to organization payment endpoints.

---

# 4. Verifica paginazione FdR pubblicati pagina 2
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione FdR pubblicati pagina 2`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
Access denied (403 Forbidden) encountered during pagination of published FdR endpoints.

### Category
environment

### Recommended action
Validate environment security policies and ensure test user roles include permissions for paginated organization FdR resources.

---

# 5. Verifica paginazione pagamenti pubblicati pagina 1
- **status**: failed
- **fullName**: `Verifica paginazione per le API organizzazione: Verifica paginazione pagamenti pubblicati pagina 1`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
Request rejected with a 403 Forbidden status due to lack of access permissions for the organization's published payments.

### Category
environment

### Recommended action
Review API gateway and service authorization rules to ensure test credentials possess appropriate scopes.

---

# 6. Recupero di tutti i FdR pubblicati filtrati per PSP
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati filtrati per PSP`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
The filtered query for published FdR by PSP failed with a 403 Forbidden response because of insufficient permissions.

### Category
environment

### Recommended action
Check that the authorization token used in the test suite grants access to PSP-filtered organization endpoints.

---

# 7. Recupero di tutti i FdR pubblicati da ieri
- **status**: failed
- **fullName**: `Recupero FdR pubblicati per organizzazione: Recupero di tutti i FdR pubblicati da ieri`
- **message**: AssertionError: Codice di stato atteso 200 ma ottenuto 403: { "statusCode": 403, "message": "You are not allowed to access this resource." }
- **trace**:
```
File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/model.py", line 1329, in run
    match.run(runner.context)
  File "/opt/hostedtoolcache/Python/3.15.2/x64/lib/python3.15/site-packages/behave/matchers.py", line 98, in run
    self.func(context, *args, **kwargs)
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.status_code}: {context.response.text}"
```
### Root cause
Date-filtered organization FdR retrieval failed due to a 403 Forbidden authorization error.

### Category
environment

### Recommended action
Verify test environment secrets, roles, and API authorization configuration to ensure the test runner has valid access rights.

---

## Common patterns
All 7 failures across the test suite stem from the exact same root cause: a `403 Forbidden` (`You are not allowed to access this resource.`) response when attempting to call organization-level integration APIs. This indicates a systemic environment or configuration issue regarding test authentication, expired tokens, or missing RBAC permissions for the test identity across all organization endpoints.