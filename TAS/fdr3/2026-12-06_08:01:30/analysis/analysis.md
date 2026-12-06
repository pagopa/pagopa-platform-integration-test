# 1. Recupero di tutti i FdR pubblicati filtrati per PSP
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
The test authentication token lacks the necessary permissions or roles to access the organization's published FdR resources, resulting in an unauthorized (403) response.

### Category
test data

### Recommended action
Verify that the test user or API key has been correctly provisioned with the required roles and permissions for accessing organization APIs.

---

# 2. Verifica paginazione pagamenti pubblicati pagina 1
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
The API request to verify pagination for published payments was rejected with a 403 Forbidden due to insufficient authorization credentials.

### Category
test data

### Recommended action
Check the authorization header and ensure the test context uses a valid role configuration that permits reading organization payment data.

---

# 3. Verifica paginazione FdR pubblicati pagina 1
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
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.text}"
```
### Root cause
Access to page 1 of published FdR endpoints was denied with a 403 Forbidden status code because of missing permissions in the test identity.

### Category
test data

### Recommended action
Ensure the test setup correctly authenticates with an authorized profile capable of querying organization-level FdR endpoints.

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
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.text}"
```
### Root cause
Unauthorized access (403 Forbidden) encountered when attempting to query page 2 of published FdR reports for the organization.

### Category
test data

### Recommended action
Review the test execution configuration to ensure proper credentials and access tokens are injected before hitting organization API routes.

---

# 5. Recupero di tutti i FdR pubblicati da ieri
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
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.text}"
```
### Root cause
The request to retrieve published FdR filtered by date returned a 403 Forbidden response due to authorization restrictions on the endpoint.

### Category
test data

### Recommended action
Validate that the test credentials used possess the necessary API roles to execute date-filtered organization queries.

---

# 6. Verifica paginazione pagamenti pubblicati pagina 2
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
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.text}"
```
### Root cause
Endpoint access denied with a 403 status code when validating the second page of published payments for the organization.

### Category
test data

### Recommended action
Check environment configuration files to ensure the correct authorization tokens or API keys are provisioned for organization pagination tests.

---

# 7. Recupero di tutti i FdR pubblicati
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
    assert context.response.status_code == status, f"Codice di stato atteso {status} ma ottenuto {context.response.text}"
```
### Root cause
The generic retrieval of all published FdR for the organization failed with a 403 Forbidden error indicating an authorization failure.

### Category
test data

### Recommended action
Verify that the test suite is configured with an active user session or client certificate that grants access to organization-level FdR APIs.

---

## Common patterns
All 7 failures across the suite stem from a uniform authorization issue (HTTP 403: "You are not allowed to access this resource.") specifically targeting the organization API feature set. This indicates that either the test credentials, tokens, or role assignments used for the `Verifica paginazione per le API organizzazione` and `Recupero FdR pubblicati per organizzazione` feature files are invalid, expired, or lack the required permissions.