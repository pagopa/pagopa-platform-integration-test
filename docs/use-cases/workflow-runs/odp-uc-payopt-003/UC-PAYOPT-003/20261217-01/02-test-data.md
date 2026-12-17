---
schema: uc-workflow/v1
artifact: test-data
producer_skill: uc-test-data
task_id: "odp-uc-payopt-003"
uc_id: "UC-PAYOPT-003"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-003 - Attivare il pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-17T09:26:02+01:00"
inputs:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/01-context.md"
    revision: 1
---

# UC - Test data

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | `docs/use-cases/test-data/checkout/checkout-test-data.md` (unico record del catalogo `docs/use-cases/test-data/`) | Intestazione e ricerca per parole chiave `rata`, `acconto`, `installment`, `opzion*`, `OdP`: nessun riferimento a rate, acconto o opzioni di pagamento (solo dati Checkout e etichette UI) | 2026-12-17 | dev e uat per il solo scope Checkout | unknown | Non e un candidato applicabile: nessuna approvazione richiesta |

Nessuna fonte dati e stata fornita dall'umano per questa run (Agreed inputs). La ricerca nel catalogo del repository non ha trovato record per rate, opzioni di pagamento o acconto.

## Data resolution
| Data id | Scenario id | Parameter and constraints | Value or TODO token | Source id and passage | Admission | Fitness | Availability evidence | Unresolved reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-001 | SC-001 | Rata acconto, pagabile e con valorizzazione completata, appartenente a un'opzione di pagamento | `__TODO_D001__` | Nessuna | unknown | unverified | unknown-to-prepare | Nessuna fonte dati fornita; nessun record applicabile nel catalogo (S-001) |
| D-002 | SC-002 | Rata SINGLE pagabile, senza valorizzazione dell'acconto | `__TODO_D002__` | Nessuna | unknown | unverified | unknown-to-prepare | Come D-001 |
| D-003 | SC-003 | Rata INSTALLMENTS pagabile | `__TODO_D003__` | Nessuna | unknown | unverified | unknown-to-prepare | Come D-001 |
| D-004 | SC-004 | Rata acconto valorizzata, scaduta, per cui l'EC risponde `PAA_PAGAMENTO_SCADUTO` | `__TODO_D004__` | Nessuna | unknown | unverified | unknown-to-prepare | Come D-001; la rata scaduta va reperita o predisposta (rilievo implementativo) |
| D-005 | SC-005 | Rata acconto valorizzata in stato non pagabile («stato bloccante»); gli stati specifici non sono indicati dallo UC | `__TODO_D005__` | Nessuna | unknown | unverified | unknown-to-prepare | Come D-001; stati bloccanti non elencati nello UC |
| D-006 | SC-006 | Rata acconto valorizzata di un'opzione resa non pagabile dal pagamento di un'alternativa | `__TODO_D006__` | Nessuna | unknown | unverified | unknown-to-prepare | Come D-001; serve un'opzione con alternativa mutuamente esclusa gia pagata |

## Combinations
| Combination id | Scenario id | Data ids and selected values | Relationship evidence | Fitness | Unresolved reason |
| --- | --- | --- | --- | --- | --- |
| C-001 | SC-001 | D-001 = `__TODO_D001__` | Nessuna relazione tra requisiti (un solo D) | unverified | D-001 irrisolto |
| C-002 | SC-002 | D-002 = `__TODO_D002__` | Come C-001 | unverified | D-002 irrisolto |
| C-003 | SC-003 | D-003 = `__TODO_D003__` | Come C-001 | unverified | D-003 irrisolto |
| C-004 | SC-004 | D-004 = `__TODO_D004__` | Come C-001 | unverified | D-004 irrisolto |
| C-005 | SC-005 | D-005 = `__TODO_D005__` | Come C-001 | unverified | D-005 irrisolto |
| C-006 | SC-006 | D-006 = `__TODO_D006__` | Come C-001 | unverified | D-006 irrisolto |

## Decisions
| Question id | Candidate or data ids | Human decision and date | Scope | State |
| --- | --- | --- | --- | --- |

Nessuno

## Scenario warnings
| Scenario id | Affected combinations or all | Data ids | Required comment |
| --- | --- | --- | --- |
| SC-001 | all (C-001) | D-001 | Dati irrisolti: D-001; scenario non pronto all'esecuzione |
| SC-002 | all (C-002) | D-002 | Dati irrisolti: D-002; scenario non pronto all'esecuzione |
| SC-003 | all (C-003) | D-003 | Dati irrisolti: D-003; scenario non pronto all'esecuzione |
| SC-004 | all (C-004) | D-004 | Dati irrisolti: D-004; scenario non pronto all'esecuzione |
| SC-005 | all (C-005) | D-005 | Dati irrisolti: D-005; scenario non pronto all'esecuzione |
| SC-006 | all (C-006) | D-006 | Dati irrisolti: D-006; scenario non pronto all'esecuzione |

Registrare qui anche le incertezze senza placeholder, mantenendo i dettagli
in Data resolution e Readiness. In Required comment usare `not-applicable`
quando non occorre un commento nella feature; solo i placeholder irrisolti
richiedono commenti con id e righe interessate.

## Optional catalogue
not-requested

## Readiness
Stato `incomplete` (bozza): tutti i sei requisiti dati D-001..D-006 restano `__TODO_Dnnn__`, nessuna fonte dati e stata fornita e il catalogo del repository non contiene record applicabili. Fitness `unverified` e disponibilita `unknown-to-prepare` per ogni requisito; nessun controllo sull'ambiente e stato svolto. Nessuna domanda funzionale nuova: le Q-004 e Q-005 restano nel contesto.

Rilievo implementativo: D-001..D-006 - quale rata, di quale ente e opzione, realizza ciascun requisito e come reperirla o predisporla (compresi i campi di identificazione richiesti dalla primitiva di attivazione, non indicati dallo UC); fonte nessuna; proposta: a cura dell'implementazione, con fonte dati da fornire.
Rilievo implementativo: D-004, D-005, D-006 - come indurre lo stato scaduto, non pagabile o di opzione resa non pagabile da un'alternativa (in particolare per D-006 il pagamento dell'alternativa), senza assumere uno stato garantito prima dell'operazione; fonte nessuna; proposta: a cura dell'implementazione.
Proposta di scenario: Nessuna.
