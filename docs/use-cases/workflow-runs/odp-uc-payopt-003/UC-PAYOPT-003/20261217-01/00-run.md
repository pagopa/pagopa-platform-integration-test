---
schema: uc-workflow/v1
artifact: run
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-003"
uc_id: "UC-PAYOPT-003"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-003 - Attivare il pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 4
status: draft
updated_at: "2026-12-17T09:26:02+01:00"
inputs: []
---

# UC - Run

## Agreed inputs
| Item | Value | Human confirmation |
| --- | --- | --- |
| Functional sources | Solo lo UC `src/integration/OdP/UC-PAYOPT-003 - Attivare il pagamento.md`; nessuna documentazione funzionale fornita | Richiesta orchestratore (ACE request task_id `2026-12-17-uc-payopt-003-to-feature`), 2026-12-17: conferma umana riportata dall'orchestratore, nessun canale diretto con l'analista |
| Data sources | Nessuna fonte dati fornita: i valori in ingresso restano `__TODO_Dnnn__` | Come sopra |
| Feature paths | `src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature` (cartella scelta dall'umano; nome proposto dall'analista, progressivo 003) | Cartella: come sopra; nome file: proposta dell'analista, da confermare |
| Run directory | `docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/` | Come sopra (directory creata dall'orchestratore) |
| Gherkin profile inputs | Suite `OdP` (tipo integration), token canonico `OdP`, tag suite `@integration`, lingua `it`; branch `PQ-449-Progettazione-scenari-di-test-per-OdP` (workflow 2, Jira PQ-449 distinto dal task id della run e dall'ACE task_id) | Come sopra |
| Focus e confini | Obiettivo: attivazione del pagamento di una rata (FP, AF-01, AF-02, EF-01, EF-02, EF-03, postcondizione e AC-01..AC-06 dello UC). Fuori scope: UC-PAYOPT-001/002/004, loro artefatti e feature esistenti (non modificati, non usati come fonte) | Come sopra |
| Chiarimenti umani (form, testuali) | «Dati dell'avviso da verificare»: vuoto, nessuna proprieta indicata (si verifica solo la presenza dei dati dell'avviso, copertura parziale). «Esito atteso EF-02/EF-03»: vuoto (si verifica solo che l'attivazione non sia riuscita, come da AC-05/AC-06) | Come sopra (Q-001, Q-002) |

## Scenario inventory
| Scenario id | UC elements | Behaviour to cover |
| --- | --- | --- |
| SC-001 | Flusso principale passi 1-6, precondizioni 1-3, AC-01, postcondizione | Attivazione del pagamento di una rata acconto valorizzata e pagabile: risposta positiva con i dati dell'avviso |
| SC-002 | AF-01, AC-02, postcondizione | Attivazione di una rata SINGLE pagabile, senza valorizzazione dell'acconto |
| SC-003 | AF-02, AC-03, postcondizione | Attivazione di una rata INSTALLMENTS pagabile |
| SC-004 | EF-01, AC-04 | Rata scaduta non pagabile: il Touchpoint riceve `PAA_PAGAMENTO_SCADUTO` e nessuna attivazione riuscita |
| SC-005 | EF-02, AC-05 | Rata in stato non pagabile: nessuna risposta di attivazione riuscita |
| SC-006 | EF-03, AC-06 | Rata di un'opzione resa non pagabile per mutua esclusione: nessuna risposta di attivazione riuscita |

## Artifacts
| Artifact | Producer skill | Path | Revision | State |
| --- | --- | --- | --- | --- |
| context | uc-scenario-context | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/01-context.md | 1 | incomplete |
| test-data | uc-test-data | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/02-test-data.md | 1 | incomplete |
| feature-report | uc-to-feature | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/03-feature-report.md | 1 | incomplete |
| feature | uc-to-feature | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | 1 | incomplete |

## Questions
| Question id | Stage | Question | Decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | context | Quali proprieta dei dati dell'avviso devono essere verificate (AC-01, AC-02, AC-03, passo 6)? | Risposta umana (form, via orchestratore): vuoto. Si verifica solo la presenza dei dati dell'avviso; copertura parziale e gap funzionale registrato; nessun campo inventato. Scope: SC-001, SC-002, SC-003 | answered |
| Q-002 | context | Quale esito atteso per EF-02 ed EF-03 (codice o messaggio)? | Risposta umana (form, via orchestratore): vuoto. Si verifica solo che l'attivazione non sia riuscita (AC-05, AC-06); nessun codice errore. Scope: SC-005, SC-006 | answered |
| Q-003 | workflow | Conferma di task id `odp-uc-payopt-003`, run `20261217-01`, `uc_revision` `unknown`, percorso feature | Trattati come confermati dall'umano per la delega (riferimento: richiesta orchestratore ACE `2026-12-17-uc-payopt-003-to-feature`); nessuna conferma diretta all'analista | answered |
| Q-004 | context | La postcondizione dello UC termina con «;»: manca del testo o altre postcondizioni? Cosa sono i «dati necessari per procedere al pagamento»? | Nessuna risposta disponibile; non bloccante: si verifica solo quanto dichiarato. Pendente verso l'umano (tramite orchestratore) | open |
| Q-005 | context | EF-01, EF-02 ed EF-03 valgono anche per rate SINGLE e INSTALLMENTS? Gli AC non indicano il tipo di rata | Nessuna risposta disponibile; non bloccante: le EF sono scritte sul flusso principale (rata acconto) come da mappatura. Pendente verso l'umano (tramite orchestratore) | open |

## History
| Timestamp | Skill or human | Action | Output path and revision | Invalidated outputs |
| --- | --- | --- | --- | --- |
| 2026-12-17T09:26:02+01:00 | uc-to-feature | Inizializzazione registro, validazione dello UC e inventario SC-001..SC-006 (modalita automatica); identita e chiarimenti registrati come da richiesta dell'orchestratore | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/00-run.md r1 | Nessuno |
| 2026-12-17T09:26:02+01:00 | uc-scenario-context | Scrittura del contesto funzionale (solo UC e risposte umane); Q-004 e Q-005 aperte non bloccanti | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/01-context.md r1 | Nessuno |
| 2026-12-17T09:26:02+01:00 | uc-test-data | Scrittura del report dati: D-001..D-006 tutti `__TODO_Dnnn__`, nessuna fonte dati, nessun candidato applicabile nel catalogo | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/02-test-data.md r1 | Nessuno |
| 2026-12-17T09:26:02+01:00 | uc-to-feature | Scrittura della feature (6 scenari, bozza con placeholder) e di `03-feature-report.md`; stato registro `draft` | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature r1; docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/03-feature-report.md r1 | Nessuno |
| 2026-12-17T09:26:02+01:00 | uc-to-feature | Scrittura del report di traduzione (15 finding, 0 proposte) | docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/report_traduzione_uc-payopt-003.md r1 | Nessuno |