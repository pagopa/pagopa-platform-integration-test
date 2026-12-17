---
schema: uc-workflow/v1
artifact: test-data
producer_skill: uc-test-data
task_id: "odp-uc-payopt-002"
uc_id: "UC-PAYOPT-002"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-16T15:00:00+01:00"
inputs:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/01-context.md"
    revision: 1
---

# UC - Test data

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md | AF-01 (`minAmount` = 1 eurocent, `amount` = 1), AF-02 (`maxAmount` = totale - 1 eurocent) | 2026-12-16T15:00:00+01:00 | Ambiente `unknown`; revisione UC `unknown` | provided | Richiesta di delega del 2026-12-16 (orchestratore) |
| S-002 | Risposta umana verbatim nella richiesta di delega del 2026-12-16 (non e un file) | Fonte dati di test: "nessuna" | 2026-12-16T15:00:00+01:00 | Non applicabile | provided | Richiesta di delega del 2026-12-16 |
| S-003 | docs/use-cases/test-data/ (solo elenco dei file: `checkout/checkout-test-data.md`) | Ricerca di record candidati per OdP/PAYOPT | 2026-12-16T15:00:00+01:00 | Non applicabile | unknown | Nessuna: il solo record presente riguarda l'ambito `checkout`, non applicabile allo UC; non letto, non proposto come candidato |

## Data resolution
| Data id | Scenario id | Parameter and constraints | Value or TODO token | Source id and passage | Admission | Fitness | Availability evidence | Unresolved reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-001 | SC-001, SC-004, SC-005, SC-008, SC-010, SC-011, SC-012 | PD con DOWNPAYMENT (acconto e saldo), opzione e rata acconto valorizzabili, pagatore = debitore. Requisito di stato, nessun letterale nella feature | Nessun token (nessun valore nella feature) | S-002: nessuna fonte dati | unknown | unverified | unknown-to-prepare | Nessuna fonte dati; entita da reperire/predisporre | 
| D-001 | SC-002 | Come sopra, con `minAmount` della rata acconto = 1 eurocent (C-002) | Nessun token | S-001, AF-01 (condizione) | provided | unverified | unknown-to-prepare | Nessuna fonte dati per un'entita con questo `minAmount`; da reperire/predisporre |
| D-001 | SC-003 | Come sopra, con `maxAmount` della rata acconto = totale opzione - 1 eurocent (C-003) | Nessun token | S-001, AF-02 (condizione) | provided | unverified | unknown-to-prepare | Nessuna fonte dati per un'entita con questo `maxAmount`; da reperire/predisporre |
| D-002 | SC-001, SC-004 | `minAmount` in eurocent; intero positivo <= D-003; in SC-004 l'importo scelto D-004 e strettamente inferiore (C-001, C-004) | `__TODO_D002__` | S-002: nessuna fonte dati | unknown | unverified | unknown-to-prepare | Nessun valore documentato ne fonte dati |
| D-002 | SC-002 | `minAmount` = 1 eurocent (C-002) | `1` | S-001, AF-01 | provided | unverified | unknown-to-prepare | Valore fissato dallo UC; la disponibilita di una rata acconto con `minAmount` = 1 non e stabilita |
| D-003 | SC-001, SC-002, SC-005 | `maxAmount` in eurocent; intero >= D-002; in SC-005 l'importo scelto D-004 e strettamente superiore (C-001, C-002, C-005) | `__TODO_D003__` | S-002: nessuna fonte dati | unknown | unverified | unknown-to-prepare | Nessun valore documentato ne fonte dati |
| D-003 | SC-003 | `maxAmount` = totale opzione - 1 eurocent (relazione dell'AF-02, C-003); il totale appartiene all'entita D-001 | `__TODO_D003__` | S-001, AF-02 (relazione); S-002 | unknown | unverified | unknown-to-prepare | La relazione e fissata dallo UC ma il valore concreto dipende dal totale dell'entita, non documentato |
| D-004 | SC-001, SC-004, SC-005 | Importo scelto in eurocent: SC-001 D-002 <= valore <= D-003; SC-004 < D-002; SC-005 > D-003 (C-001, C-004, C-005) | `__TODO_D004__` | S-002: nessuna fonte dati | unknown | unverified | unknown-to-prepare | Nessun valore documentato ne fonte dati |
| D-004 | SC-002 | Importo scelto = 1 eurocent (C-002) | `1` | S-001, AF-01 | provided | unverified | unknown-to-prepare | Valore fissato dallo UC; coerenza con `minAmount` = 1 e `maxAmount` dell'entita non stabilita |
| D-005 | SC-007 | PD con DOWNPAYMENT valorizzabile e pagatore diverso dal debitore. Requisito di stato, nessun letterale nella feature | Nessun token | S-002: nessuna fonte dati | unknown | unverified | unknown-to-prepare | Nessuna fonte dati; entita da reperire/predisporre |
| D-006 | SC-008 | NAV non associato alla rata acconto dell'opzione di D-001. Requisito di stato, nessun letterale nella feature | Nessun token | S-002: nessuna fonte dati | unknown | unverified | unknown-to-prepare | Nessuna fonte dati; NAV da reperire/predisporre |

## Combinations
| Combination id | Scenario id | Data ids and selected values | Relationship evidence | Fitness | Unresolved reason |
| --- | --- | --- | --- | --- | --- |
| C-001 | SC-001 | D-001 (entita), D-002 = `__TODO_D002__`, D-003 = `__TODO_D003__`, D-004 = `__TODO_D004__` | F-002 (`minAmount <= amount <= maxAmount`) | unverified | Valori numerici e entita non documentati |
| C-002 | SC-002 | D-001 (entita con `minAmount` = 1), D-002 = `1`, D-003 = `__TODO_D003__`, D-004 = `1` | F-003 (AF-01) | unverified | `maxAmount` e entita non documentati |
| C-003 | SC-003 | D-001 (entita con `maxAmount` = totale - 1), D-003 = `__TODO_D003__`; importo scelto = D-003 per relazione | F-004 (AF-02) | unverified | Totale e `maxAmount` non documentati |
| C-004 | SC-004 | D-001 (entita), D-002 = `__TODO_D002__`, D-004 = `__TODO_D004__` (< D-002) | F-005 (EF-01) | unverified | Valori numerici e entita non documentati |
| C-005 | SC-005 | D-001 (entita), D-003 = `__TODO_D003__`, D-004 = `__TODO_D004__` (> D-003) | F-006 (EF-02) | unverified | Valori numerici e entita non documentati |
| C-006 | SC-007 | D-005 (entita con pagatore diverso dal debitore) | F-008 (EF-04) | unverified | Entita non documentata |
| C-007 | SC-008 | D-001 (entita), D-006 (NAV non associato all'acconto) | F-009 (EF-05) | unverified | Entita e NAV non documentati |
| C-008 | SC-010 | D-001 (entita) | F-011 (EF-07) | unverified | Entita non documentata |
| C-009 | SC-011 | D-001 (entita) | F-012 (EF-08) | unverified | Entita non documentata |
| C-010 | SC-012 | D-001 (entita) | F-013 (EF-09) | unverified | Entita non documentata |

## Decisions
| Question id | Candidate or data ids | Human decision and date | Scope | State |
| --- | --- | --- | --- | --- |
| Q-004 | Tutti i D-001..D-006 | Fonte dati di test: "nessuna" (richiesta di delega del 2026-12-16); uso dei token `__TODO_Dnnn__`. Nessun candidato scoperto da approvare: l'unico record del catalogo (`checkout`) non e applicabile | Valori e stati di input per SC-001..SC-008, SC-010..SC-012 | answered |

## Scenario warnings
| Scenario id | Affected combinations or all | Data ids | Required comment |
| --- | --- | --- | --- |
| SC-001 | C-001 (riga 1 dell'outline) | D-002, D-003, D-004 | Dati irrisolti D-002, D-003, D-004 (riga 1) e D-003 (riga 2); scenario non pronto all'esecuzione |
| SC-002 | C-002 (riga 2 dell'outline) | D-003 (D-002 e D-004 hanno il valore dello UC) | Stesso commento dell'outline di SC-001 |
| SC-003 | C-003 | D-003 | Dato irrisolto D-003; scenario non pronto all'esecuzione |
| SC-004 | C-004 | D-002, D-004 | Dati irrisolti D-002, D-004; scenario non pronto all'esecuzione |
| SC-005 | C-005 | D-003, D-004 | Dati irrisolti D-003, D-004; scenario non pronto all'esecuzione |
| SC-006 | all | Nessuno | not-applicable |
| SC-007 | C-006 | D-005 | not-applicable (stato dell'entita irrisolto, nessun placeholder nella feature) |
| SC-008 | C-007 | D-001, D-006 | not-applicable (stato dell'entita irrisolto, nessun placeholder nella feature) |
| SC-009 | all | Nessuno | not-applicable (nessuno scenario: esito di EF-06 non definito) |
| SC-010 | C-008 | D-001 | not-applicable (stato dell'entita irrisolto, nessun placeholder nella feature) |
| SC-011 | C-009 | D-001 | not-applicable (stato dell'entita irrisolto, nessun placeholder nella feature) |
| SC-012 | C-010 | D-001 | not-applicable (stato dell'entita irrisolto, nessun placeholder nella feature) |

Le incertezze senza placeholder (entita D-001, D-005, D-006) restano in Data resolution e Readiness. SC-011 e SC-012 saranno righe dello stesso outline.

## Optional catalogue
not-requested

## Readiness
Stato `incomplete`. Valori irrisolti con token: D-002, D-003, D-004 (importi in eurocent) in SC-001, SC-004, SC-005 e, per D-003, in SC-002 e SC-003. Stati di entita da reperire/predisporre senza token (nessun letterale nella feature): D-001 (PD/DOWNPAYMENT valorizzabile, pagatore = debitore, anche con `minAmount` = 1 per SC-002 e `maxAmount` = totale - 1 per SC-003), D-005 (pagatore diverso dal debitore), D-006 (NAV non associato). Valori fissati dallo UC (`1` in SC-002) ammessi come `provided`, con idoneita e disponibilita non verificate. Nessuna verifica su ambiente o su sistemi eseguita; nessun dato generato; nessun catalogo salvato.

Non allocati come requisiti dati, perche gli step Python possono fissarli o produrli: l'identificativo di una PD inesistente (SC-006), i token scaduto/non autorizzato (SC-011, SC-012), la condizione di concorrenza (SC-010).

Rilievo implementativo: Come reperire o predisporre le entita D-001, D-005, D-006 e come ricavare dall'entita gli importi `minAmount`, `maxAmount` e il totale. Fonte: nessuna. Proposta: a carico della fase di implementazione, insieme alla scelta dei valori per i token `__TODO_D002__`, `__TODO_D003__`, `__TODO_D004__`.
Rilievo implementativo: Come ottenere un identificativo di PD inesistente (SC-006) e come ottenere un token scaduto e uno privo di autorizzazione (SC-011, SC-012) senza esporre segreti. Fonte: nessuna. Proposta: gestione in configurazione/segreti dell'implementazione.
