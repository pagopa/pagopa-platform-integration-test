---
schema: uc-workflow/v1
artifact: test-data
producer_skill: uc-test-data
task_id: "odp-uc-payopt-004"
uc_id: "UC-PAYOPT-004"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-004 - Gestire il pagamento del saldo residuo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-17T09:41:58+01:00"
inputs:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/01-context.md"
    revision: 1
---

# UC - Test data

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |

Nessuno. Fonte dati di test dichiarata «NESSUNA» dall'orchestratore (Q-001). Ricerca di candidati nel repository secondo la policy fonti: la directory `docs/use-cases/test-data/` esiste e contiene un solo catalogo, `checkout/checkout-test-data.md`; una ricerca testuale dei termini DOWNPAYMENT, acconto, saldo, OdP, payment option e opzioni di pagamento non ha dato corrispondenze. Nessun candidato pertinente, quindi nessuna richiesta di approvazione. Nessuna altra directory e stata esplorata ne alcuna suite eseguibile.

## Data resolution
| Data id | Scenario id | Parameter and constraints | Value or TODO token | Source id and passage | Admission | Fitness | Availability evidence | Unresolved reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-001 | SC-001 | Identificativo dell'avviso; PD con DOWNPAYMENT, acconto pagato, saldo valorizzato, pagabile e > 1 cent (C-001) | `__TODO_D001__` | nessuna | unknown | unverified | unknown-to-prepare | Nessuna fonte dati; nessun avviso con le proprieta richieste e documentato; proprieta che identificano un avviso non definite dallo UC |
| D-001 | SC-002 | Identificativo dell'avviso; acconto pagato = totale dell'opzione meno 0,01 €; saldo di 1 eurocent, pagabile (C-002) | `__TODO_D001__` | nessuna | unknown | unverified | unknown-to-prepare | Come SC-001; stato dell'avviso diverso e non documentato |
| D-001 | SC-003 | Identificativo dell'avviso; `minAmount` = 1 eurocent, acconto pagato di 0,01 €, saldo = totale meno 0,01 €, pagabile (C-003) | `__TODO_D001__` | nessuna | unknown | unverified | unknown-to-prepare | Come SC-001; stato dell'avviso diverso e non documentato |
| D-001 | SC-004 | Identificativo dell'avviso; PD con DOWNPAYMENT, acconto pagato, saldo in stato bloccante non definito dallo UC (C-004) | `__TODO_D001__` | nessuna | unknown | unverified | unknown-to-prepare | Come SC-001; stato bloccante non definito (Q-004) |
| D-001 | SC-005 | Identificativo dell'avviso; PD con DOWNPAYMENT, acconto pagato, saldo scaduto e non pagabile (C-005) | `__TODO_D001__` | nessuna | unknown | unverified | unknown-to-prepare | Come SC-001; stato dell'avviso non documentato |

Il token `__TODO_D001__` identifica D-001 e si ripete nei cinque scenari senza asserire uguaglianza fra i valori concreti: ciascuna combinazione C resta irrisolta separatamente. Nessun valore concreto e stato inventato; nessun valore e stato generato (nessuna autorizzazione a generare dati sintetici).

## Combinations
| Combination id | Scenario id | Data ids and selected values | Relationship evidence | Fitness | Unresolved reason |
| --- | --- | --- | --- | --- | --- |
| C-001 | SC-001 | D-001 = `__TODO_D001__` | `01-context.md` D-001/SC-001, F-003, F-004 | unverified | D-001 irrisolto |
| C-002 | SC-002 | D-001 = `__TODO_D001__` | `01-context.md` D-001/SC-002, F-003, F-005 | unverified | D-001 irrisolto |
| C-003 | SC-003 | D-001 = `__TODO_D001__` | `01-context.md` D-001/SC-003, F-003, F-006 | unverified | D-001 irrisolto |
| C-004 | SC-004 | D-001 = `__TODO_D001__` | `01-context.md` D-001/SC-004, F-003, F-007 | unverified | D-001 irrisolto |
| C-005 | SC-005 | D-001 = `__TODO_D001__` | `01-context.md` D-001/SC-005, F-003, F-008 | unverified | D-001 irrisolto |

## Decisions
| Question id | Candidate or data ids | Human decision and date | Scope | State |
| --- | --- | --- | --- | --- |

Nessuno. Nessun candidato scoperto; nessuna decisione umana su fonti o dati (vedi Q-001 nel registro).

## Scenario warnings
| Scenario id | Affected combinations or all | Data ids | Required comment |
| --- | --- | --- | --- |
| SC-001 | all (C-001) | D-001 | `# Dati irrisolti: D-001; scenario non pronto all'esecuzione` |
| SC-002 | all (C-002) | D-001 | `# Dati irrisolti: D-001; scenario non pronto all'esecuzione` |
| SC-003 | all (C-003) | D-001 | `# Dati irrisolti: D-001; scenario non pronto all'esecuzione` |
| SC-004 | all (C-004) | D-001 | `# Dati irrisolti: D-001; scenario non pronto all'esecuzione` |
| SC-005 | all (C-005) | D-001 | `# Dati irrisolti: D-001; scenario non pronto all'esecuzione` |

Registrare qui anche le incertezze senza placeholder, mantenendo i dettagli
in Data resolution e Readiness. In Required comment usare `not-applicable`
quando non occorre un commento nella feature; solo i placeholder irrisolti
richiedono commenti con id e righe interessate.

## Optional catalogue
not-requested

## Readiness
Stato `incomplete`: D-001 e irrisolto in tutti i casi (SC-001..SC-005, C-001..C-005); nessuna fonte dati, nessun candidato, nessun valore generato. Stati richiesti da predisporre per ogni caso (PD con DOWNPAYMENT e acconto pagato; saldo pagabile > 1 cent in SC-001, di 1 eurocent in SC-002, uguale al totale meno 0,01 € con `minAmount` = 1 eurocent e acconto di 0,01 € in SC-003; saldo non pagabile in SC-004; saldo scaduto in SC-005): disponibilita `unknown-to-prepare`, nessuna verifica live. Nessuna domanda dati aperta oltre alla mancanza di fonte, gia dichiarata nella richiesta. Nessun nuovo caso proposto al contesto.

Rilievo implementativo: D-001, SC-001..SC-005. Quale entita o ambiente realizzi un avviso con ciascuno degli stati richiesti, e come predisporre uno stato bloccante o scaduto, non e documentato. Fonte: nessuna. Proposta: la fase implementativa individua o predispone gli avvisi; il titolare dei dati fornisce un catalogo (`docs/use-cases/test-data/`) o i valori per sostituire `__TODO_D001__`.
Rilievo implementativo: D-001. Le proprieta che identificano un avviso (campi, numero) non sono definite dallo UC: se servono piu campi, il contesto dovra estendere i requisiti. Fonte: nessuna. Proposta: chiarire con il titolare dello UC al momento della predisposizione dei dati.
Proposta di scenario: nessuna (nessuna fonte dati che suggerisca casi non coperti dallo UC).
