---
schema: uc-workflow/v1
artifact: run
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-004"
uc_id: "UC-PAYOPT-004"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-004 - Gestire il pagamento del saldo residuo.md"
uc_revision: "unknown"
environment: unknown
revision: 4
status: draft
updated_at: "2026-12-17T09:41:58+01:00"
inputs: []
---

# UC - Run

## Agreed inputs
| Item | Value | Human confirmation |
| --- | --- | --- |
| Identita della lavorazione UC | task_id `odp-uc-payopt-004`, uc_id `UC-PAYOPT-004`, run_id `20261217-01`, uc_revision `unknown`, environment `unknown`; ACE request id (distinto, non Jira) `2026-12-17-uc-payopt-004-to-feature`; Jira PQ-449 (branch `PQ-449-Progettazione-scenari-di-test-per-OdP`) | Confermata dall'orchestratore nella richiesta del 2026-12-17; nessuna conferma umana diretta su questo UC (Q-001) |
| UC input | `src/integration/OdP/UC-PAYOPT-004 - Gestire il pagamento del saldo residuo.md` (UC-PAYOPT-004, suite `OdP`, tipo integration) | Indicato dall'orchestratore nella richiesta; revisione UC non nota (`unknown`) |
| Functional sources | Nessuna oltre allo UC | Dichiarato dall'orchestratore nella richiesta (Q-001) |
| Data sources | Nessuna | Dichiarato dall'orchestratore nella richiesta (Q-001) |
| Feature paths | `src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature` (cartella scelta dall'umano nei giri precedenti sulla stessa suite e riusata, come riferito dall'orchestratore; nome file e progressivo 004 proposti dall'analista) | Cartella: riferita dall'orchestratore; nome file: proposta dell'analista, non confermata dall'umano |
| Run directory | `docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/` (esistente e vuota alla ripresa del lavoro; nessuna ripresa di report precedenti) | Confermata dall'orchestratore nella richiesta; nessuna conferma umana diretta |
| Gherkin profile inputs | Suite token `OdP`; progressivo feature `004`; lingua `it` (profilo); tag di esecuzione `@skip` scelto dall'analista per una bozza con placeholder e senza step implementati | Suite e progressivo: indicati dall'orchestratore; tag di esecuzione: scelta dell'analista, da confermare |
| Obiettivo funzionale e confini | Coprire UC-PAYOPT-004 per intero (FP, AF-01, AF-02, EF-01, EF-02, postcondizione, AC-01..AC-05); nessun percorso fuori UC nella feature; UC-PAYOPT-001/002/003 e relativi artefatti/feature esclusi da modifica e da fonte | Indicato dall'orchestratore nella richiesta |

## Scenario inventory
| Scenario id | UC elements | Behaviour to cover |
| --- | --- | --- |
| SC-001 | FP passi 1-9, postcondizione, AC-01, AC-02 | Ricerca delle opzioni dell'avviso e successiva attivazione della rata saldo pagabile: il Touchpoint riceve la risposta di ricerca con acconto pagato e saldo pagabile e poi la risposta positiva di attivazione con i dati dell'avviso |
| SC-002 | AF-01, rientro al passo 5, postcondizione, AC-03 | Saldo di 0,01 € (acconto pagato pari al totale dell'opzione meno 0,01 €): ricerca con saldo di 1 eurocent pagabile, poi attivazione con esito positivo |
| SC-003 | AF-02, rientro al passo 5, postcondizione, AC-04 | Saldo derivante da acconto di 0,01 € con `minAmount` di 1 eurocent: ricerca con saldo pari al totale dell'opzione meno 0,01 €, poi attivazione con esito positivo se pagabile |
| SC-004 | EF-01, AC-05 | Tentativo di attivare un saldo non pagabile (stato bloccante): il Touchpoint non riceve una risposta di attivazione riuscita |
| SC-005 | EF-02, AC-05 | Saldo scaduto e non pagabile: pagoPA inoltra al Touchpoint l'errore `PAA_PAGAMENTO_SCADUTO` e non c'e risposta di attivazione riuscita |

## Artifacts
| Artifact | Producer skill | Path | Revision | State |
| --- | --- | --- | --- | --- |
| context | uc-scenario-context | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/01-context.md | 1 | incomplete |
| test-data | uc-test-data | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/02-test-data.md | 1 | incomplete |
| feature-report | uc-to-feature | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/03-feature-report.md | 1 | incomplete |
| feature | uc-to-feature | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | 1 | incomplete |

## Questions
| Question id | Stage | Question | Decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | run | Conferma umana diretta di identita della lavorazione (task, UC, run, `uc_revision` unknown, environment unknown), percorso della run, assenza di fonti funzionali e di dati | Dati trattati come confermati via orchestratore su sua indicazione esplicita; nessuna risposta umana diretta ricevuta su questo UC. Non blocca la bozza | pending-approval |
| Q-002 | context | Proprieta dei «dati dell'avviso» (passo 9, AC-02) da verificare, con valori e fonte (SC-001, SC-002, SC-003) | Nessuna risposta umana; non bloccante (`01-context.md` Q-002) | open |
| Q-003 | context | Postcondizione troncata da «;»: ulteriori postcondizioni? (SC-001, SC-002, SC-003) | Nessuna risposta umana; non bloccante | open |
| Q-004 | context | EF-01: «stato bloccante» e esiti oltre «non riuscita» (SC-004) | Nessuna risposta umana; non bloccante | open |
| Q-005 | context | EF-02 termina con «;»: seguito? (SC-005) | Nessuna risposta umana; non bloccante | open |
| Q-006 | context | EF al passo 8 vs passi 3-4 con saldo pagabile; la ricerca precede l'attivazione negli EF? (SC-004, SC-005) | Nessuna risposta umana; non bloccante; scenari con sola richiesta di attivazione | open |
| Q-007 | context | Precondizione 3 («importo > 1 cent») vs AF-01 (saldo 1 eurocent) (SC-002, SC-003) | Nessuna risposta umana; non bloccante | open |
| Q-008 | context | AF-02 (`minAmount`) vs AC-04: coerenza dei valori e pagabilita (SC-003) | Nessuna risposta umana; non bloccante | open |
| Q-009 | context | Passo 1: parentesi aperta dopo `searchPaymentOptions` non chiusa (SC-001, SC-002, SC-003) | Nessuna risposta umana; non bloccante | open |

## History
| Timestamp | Skill or human | Action | Output path and revision | Invalidated outputs |
| --- | --- | --- | --- | --- |
| 2026-12-17T09:41:58+01:00 | uc-to-feature (QA-analyst) | Inizializzazione registro in modalita automatica; run directory preesistente e vuota; identita ricevuta dall'orchestratore (ACE request id `2026-12-17-uc-payopt-004-to-feature`, distinto dall'identita UC e da Jira PQ-449); Q-001 registrata | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/00-run.md rev 1 | Nessuno |
| 2026-12-17T09:41:58+01:00 | uc-scenario-context (QA-analyst) | Scrittura `01-context.md` (UC come sola fonte; 11 oracle, 13 evidenze, D-001 per SC-001..SC-005); Q-002..Q-009 registrate come open non bloccanti | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/01-context.md rev 1 (incomplete); registro rev 2 | Nessuno (nessun output a valle esistente) |
| 2026-12-17T09:41:58+01:00 | uc-test-data (QA-analyst) | Lettura di `01-context.md` rev 1 e scrittura `02-test-data.md`: nessuna fonte dati, ricerca nel catalogo `docs/use-cases/test-data/` senza candidati pertinenti, D-001 = `__TODO_D001__` in C-001..C-005 | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/02-test-data.md rev 1 (incomplete); registro rev 3 | Nessuno (nessun output a valle esistente) |
| 2026-12-17T09:41:58+01:00 | uc-to-feature (QA-analyst) | Lettura di `01-context.md` rev 1 e `02-test-data.md` rev 1 dai percorsi registrati; scrittura della feature (5 scenari, bozza) e di `03-feature-report.md` | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature rev 1 (incomplete); docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/03-feature-report.md rev 1 (incomplete); registro rev 4 | Nessuno |
| 2026-12-17T09:41:58+01:00 | uc-to-feature (QA-analyst) | Scrittura di `report_traduzione_uc-payopt-004.md` (19 finding, 0 proposte); file di accompagnamento fuori dagli Artifacts | docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/report_traduzione_uc-payopt-004.md rev 1 | Nessuno |
