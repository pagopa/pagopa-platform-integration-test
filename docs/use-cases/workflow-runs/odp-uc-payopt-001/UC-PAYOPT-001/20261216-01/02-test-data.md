---
schema: uc-workflow/v1
artifact: test-data
producer_skill: uc-test-data
task_id: "odp-uc-payopt-001"
uc_id: "UC-PAYOPT-001"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-001 - Ricercare e verificare le opzioni di pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-16T12:45:38+01:00"
inputs:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/01-context.md"
    revision: 1
---

# UC - Test data

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | Richiesta dell'orchestratore del 2026-12-16 (chat): nessuna fonte dati fornita, usare placeholder TODO | Intera richiesta | 2026-12-16T12:45:38+01:00 | Ambiente unknown | provided | Q-001 |
| S-002 | docs/use-cases/test-data/checkout/checkout-test-data.md | Intestazioni, "Scopo e condizioni di utilizzo", "Ente creditore e lingua"; ricerca per OdP, DOWNPAYMENT, rata, acconto, installment | 2026-12-16T12:45:38+01:00 | Valori dichiarati per dev e uat; ambito Checkout | unknown | Nessuna: non proposto all'umano |

Ricerca di completezza: l'unica raccolta presente sotto `docs/use-cases/test-data/` e quella del Checkout (ambito pagamento via Checkout). Non contiene dati su Posizioni Debitorie, DOWNPAYMENT, rate, INSTALLMENTS, SINGLE, scadenze o pagatore/debitore; contiene un codice fiscale di ente creditore di prova, il cui ambito e il Checkout e la cui idoneita per OdP non e stabilita. Non e stato proposto come candidato ne usato. Fonti `01-context.md#S-001`, `01-context.md#S-002` sono funzionali, non dati.

## Data resolution
| Data id | Scenario id | Parameter and constraints | Value or TODO token | Source id and passage | Admission | Fitness | Availability evidence | Unresolved reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-001 | SC-001..SC-012 (C-001..C-011) | Codice fiscale dell'Ente Creditore titolare della PD cercata; coerente con il NAV | `__TODO_D001__` | S-001 (nessuna fonte dati); S-002 non applicabile | unknown | unverified | unknown-to-prepare | Nessun valore fornito per l'ambito OdP; l'unico valore in repository e del Checkout e non e stato ammesso |
| D-002 | SC-001, SC-003 (C-001) | NAV di PD con DOWNPAYMENT; acconto non pagato e pagabile; saldo non pagabile | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato della PD da predisporre |
| D-002 | SC-002 (C-002) | NAV di PD con DOWNPAYMENT e pagatore diverso dal debitore | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-004 (C-003) | NAV di PD con acconto scaduto e non pagato | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-005 (C-004) | NAV di PD con opzioni mutuamente esclusive di cui una pagata | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-006 (C-005) | NAV di PD con una sola opzione SINGLE con una rata | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-007 (C-006) | NAV di PD con solo piano INSTALLMENTS | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-008 (C-007) | NAV di PD con SINGLE e INSTALLMENTS | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-009 (C-008) | NAV di PD con piu SINGLE con scadenze differenti | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; stato da predisporre |
| D-002 | SC-011 (C-010) | NAV con cui l'EC restituisce un errore tecnico | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; come provocare l'errore e un dubbio implementativo |
| D-002 | SC-012 (C-011) | NAV con cui l'EC restituisce una risposta non conforme | `__TODO_D002__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; come provocare la risposta non conforme e un dubbio implementativo |
| D-003 | SC-010 (C-009) | NAV che non corrisponde ad alcuna PD | `__TODO_D003__` | S-001 | unknown | unverified | unknown-to-prepare | Nessun NAV fornito; inesistenza da garantire nell'ambiente |

## Combinations
| Combination id | Scenario id | Data ids and selected values | Relationship evidence | Fitness | Unresolved reason |
| --- | --- | --- | --- | --- | --- |
| C-001 | SC-001, SC-003 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | NAV appartenente all'EC di D-001 (01-context.md#F-001, F-004) | unverified | D-001 e D-002 irrisolti |
| C-002 | SC-002 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con pagatore diverso dal debitore (01-context.md#F-005) | unverified | D-001 e D-002 irrisolti |
| C-003 | SC-004 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con acconto scaduto (01-context.md#F-006) | unverified | D-001 e D-002 irrisolti |
| C-004 | SC-005 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con alternativa pagata (01-context.md#F-007) | unverified | D-001 e D-002 irrisolti |
| C-005 | SC-006 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con sola SINGLE (01-context.md#F-008) | unverified | D-001 e D-002 irrisolti |
| C-006 | SC-007 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con solo INSTALLMENTS (01-context.md#F-009) | unverified | D-001 e D-002 irrisolti |
| C-007 | SC-008 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con SINGLE e INSTALLMENTS (01-context.md#F-010) | unverified | D-001 e D-002 irrisolti |
| C-008 | SC-009 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | PD con piu SINGLE a scadenze diverse (01-context.md#F-011) | unverified | D-001 e D-002 irrisolti |
| C-009 | SC-010 | D-001=`__TODO_D001__`; D-003=`__TODO_D003__` | NAV inesistente (01-context.md#F-012) | unverified | D-001 e D-003 irrisolti |
| C-010 | SC-011 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | Errore tecnico EC (01-context.md#F-013) | unverified | D-001 e D-002 irrisolti |
| C-011 | SC-012 | D-001=`__TODO_D001__`; D-002=`__TODO_D002__` | Risposta EC non conforme (01-context.md#F-015) | unverified | D-001 e D-002 irrisolti |

Nessun prodotto cartesiano e nessun caso aggiuntivo: un solo insieme di dati per SC, nessuna variante di dato ricavabile da fonti ammesse. SC-003 condivide C-001 con SC-001 (Q-003, 01-context.md#F-004).

## Decisions
| Question id | Candidate or data ids | Human decision and date | Scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | D-001, D-002, D-003 | Nessuna fonte dati fornita; usare TODO (richiesta umana via orchestratore, 2026-12-16) | Tutti gli input della run | answered |

## Scenario warnings
| Scenario id | Affected combinations or all | Data ids | Required comment |
| --- | --- | --- | --- |
| SC-001, SC-003 | C-001 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-002 | C-002 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-004 | C-003 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-005 | C-004 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-006 | C-005 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-007 | C-006 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-008 | C-007 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-009 | C-008 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-010 | C-009 | D-001, D-003 | Dati irrisolti: D-001, D-003; scenario non pronto all'esecuzione |
| SC-011 | C-010 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |
| SC-012 | C-011 | D-001, D-002 | Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione |

Incertezze senza placeholder: la disponibilita corrente di Enti Creditori e Posizioni Debitorie negli stati richiesti non e nota (`unknown-to-prepare`) e resta in Data resolution e Readiness; nessun commento aggiuntivo nella feature.

## Optional catalogue
not-requested

## Readiness
Stato: `incomplete`. Tutti i requisiti D-001, D-002, D-003 sono irrisolti e resi con placeholder; nessuna fonte dati e stata fornita e l'unica raccolta del repository non e applicabile all'ambito OdP (non proposta, non ammessa). Gli stati delle Posizioni Debitorie richiesti restano da predisporre (`unknown-to-prepare`); nessun controllo live e stato svolto. Nessun nuovo requisito o caso e emerso: il contesto non richiede aggiornamenti.

Rilievo implementativo: SC-001..SC-009, quale Ente Creditore e quali Posizioni Debitorie dell'ambiente realizzano gli stati richiesti (D-001, D-002) e come predisporli; fonte nessuna; proposta: definirli in fase implementativa con dati sintetici autorizzati o fixture.
Rilievo implementativo: SC-010..SC-012, come ottenere un NAV inesistente (D-003), un errore tecnico dell'EC e una risposta EC non conforme; fonte nessuna; proposta: simulazione dell'EC o NAV dedicati.
Proposta di scenario: Nessuna.
