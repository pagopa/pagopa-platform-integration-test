## Suite: fdr3

# 1. Creazione della revisione 3
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Creazione della revisione 3`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Pubblicazione della revisione 2" è stato eseguito con successo... Flow with ID not found (FDR-3001)
- **trace**:
```
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status
```
### Root cause
The referenced reporting flow ID does not exist in the database, causing a 404 Not Found (FDR-3001) during prerequisite step execution.
### Category
test data
### Recommended action
Ensure that prerequisite flows are correctly created and seeded before executing dependent revision workflows.

---

# 2. Pubblicazione della revisione 2
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Pubblicazione della revisione 2`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Creazione della revisione 2 confermata" è stato eseguito con successo... Flow with ID not found (FDR-3001)
- **trace**:
```
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status
```
### Root cause
Prerequisite flow ID is missing or expired, leading to a 404 Not Found error when attempting to publish revision 2.
### Category
test data
### Recommended action
Verify test setup steps to ensure flow creation precedes publication steps within the same test context.

---

# 3. Aggiunta di 2 pagamenti alla revisione 2
- **status**: failed
- **fullName**: `Workflow di creazione e gestione delle revisioni di un flusso di rendicontazione: Aggiunta di 2 pagamenti alla revisione 2`
- **message**: AssertionError: FAILED SUB-STEP: Dato che lo scenario "Verifica revisione dopo prima pubblicazione" è stato eseguito con successo... Flow with ID not found (FDR-3001)
- **trace**:
```
  File "src/integration/fdr3/steps/feat_001_common_steps.py", line 191, in step_assert_status
    assert context.response.status_code == status
```
### Root cause
The target flow for adding payments cannot be found, resulting in error FDR-3001.
### Category
test data
### Recommended action
Check test execution order and ensure state persistence between dependent feature scenarios.

### Common patterns
All failures across the suite stem from missing flow IDs (error FDR-3001, HTTP 404) during prerequisite verification steps in chained Behave scenarios.

## Cross-suite correlation
- **Shared Root Causes**: Failures are predominantly driven by missing test data or broken setup dependencies where preceding flows are not found in the target environment.
- **Recommended Action**: Review test data setup scripts and environment cleanup routines to guarantee reliable state propagation across dependent test steps.