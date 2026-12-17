---
schema: uc-workflow/v1
artifact: run
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-001"
uc_id: "UC-PAYOPT-001"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-001 - Ricercare e verificare le opzioni di pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 4
status: draft
updated_at: "2026-12-16T12:45:38+01:00"
inputs: []
---

# UC - Run

## Agreed inputs
| Item | Value | Human confirmation |
| --- | --- | --- |
| Functional sources | Solo lo UC `src/integration/OdP/UC-PAYOPT-001 - Ricercare e verificare le opzioni di pagamento.md`; nessuna documentazione aggiuntiva (PFM-1 inesistente) | Richiesta dell'orchestratore del 2026-12-16 e risposte umane riportate verbatim (Q-001) |
| Data sources | Nessuna: valori di input mancanti resi con placeholder `__TODO_Dnnn__` | Richiesta dell'orchestratore del 2026-12-16 (Q-001) |
| Feature paths | `src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature` | Risposta umana Q-001 (cartella scelta dall'umano; nome file confermato) |
| Run directory | `docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/` | Risposta umana Q-001 (task-id `odp-uc-payopt-001`, run `20261216-01`) |
| Gherkin profile inputs | Suite token `OdP`; progressivo feature `001`; slug breve `Ricerca_opzioni_di_pagamento`; tipo suite `@integration`; scenari numerati da `01`; lingua `it` dal profilo | Risposta umana Q-001 (nome file) e profilo `.github/profiles/gherkin.profile.yaml` |
| Functional focus | Intero UC: flusso principale, AF-01..AF-08, EF-01..EF-03, postcondizione, AC-01..AC-10. Precondizioni 2 e 3 specifiche del solo FP (Q-002); AF-02 coincide con la precondizione 3 (Q-003) | Risposte umane Q-002 e Q-003 |
| Identita distinte | Jira: ramo `PQ-449-Progettazione-scenari-di-test-per-OdP` (confermato dall'umano, workflow 2); identita UC: `odp-uc-payopt-001` / `UC-PAYOPT-001` / `20261216-01`; ACE request ID: `2026-12-16-uc-payopt-001-to-feature` | Richiesta dell'orchestratore del 2026-12-16 |
| Environment | `unknown` (non indicato dall'umano) | Q-001: nessun ambiente indicato |

## Scenario inventory
| Scenario id | UC elements | Behaviour to cover |
| --- | --- | --- |
| SC-001 | Flusso principale 1-5, precondizioni 1-3, AC-01, AC-02, postcondizione | Ricerca delle opzioni di una DOWNPAYMENT con acconto non pagato e pagabile e saldo non pagabile |
| SC-002 | AF-01, AC-04 | Pagatore diverso dal debitore: DOWNPAYMENT assente dalle opzioni restituite |
| SC-003 | AF-02, AC-03 | Acconto non pagato (coincide con la precondizione 3 per decisione umana Q-003): raggruppato nello scenario di SC-001 |
| SC-004 | AF-03, AC-03 | Acconto scaduto e non pagato, saldo non pagabile |
| SC-005 | AF-04, AC-09 | Opzioni mutuamente esclusive rese non pagabili dopo il pagamento di un'alternativa |
| SC-006 | AF-05, AC-05 | Posizione Debitoria con solo SINGLE |
| SC-007 | AF-06, AC-06 | Posizione Debitoria con solo INSTALLMENTS |
| SC-008 | AF-07, AC-07 | Posizione Debitoria con SINGLE e INSTALLMENTS |
| SC-009 | AF-08, AC-08 | Piu SINGLE con scadenze differenti |
| SC-010 | EF-01, AC-10 | Posizione Debitoria non trovata |
| SC-011 | EF-02 | Errore tecnico dell'Ente Creditore |
| SC-012 | EF-03 | Risposta dell'Ente Creditore non conforme |

## Artifacts
| Artifact | Producer skill | Path | Revision | State |
| --- | --- | --- | --- | --- |
| context | uc-scenario-context | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/01-context.md | 1 | incomplete |
| test-data | uc-test-data | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/02-test-data.md | 1 | incomplete |
| feature-report | uc-to-feature | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/03-feature-report.md | 1 | incomplete |
| feature | uc-to-feature | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | 1 | incomplete |

## Questions
| Question id | Stage | Question | Decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | uc-to-feature | Conferma di identita, percorsi e revisione UC | Risposta umana (via orchestratore, 2026-12-16): task-id `odp-uc-payopt-001`, run `20261216-01`, file `FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature` in `src/integration/OdP/features/`, `uc_revision` `unknown`. Run nuova: il tentativo precedente era `blocked` senza file scritti, quindi nessuna ripresa e nessuna conferma di continuita richiesta | answered |
| Q-002 | uc-scenario-context | Le precondizioni 2 e 3 valgono per tutti i flussi? | Risposta umana verbatim: "Sono specifiche dell'FP". Ambito: solo il flusso principale; le AF non ereditano la configurazione DOWNPAYMENT ne lo stato dell'acconto | answered |
| Q-003 | uc-scenario-context | Valore di pagabilita dell'acconto in AF-02 | Risposta umana verbatim: "AF-02 coincide con la precondizione 3; in questi casi acconto non è stato ancora pagato". Ambito: AF-02 = acconto non pagato e pagabile, saldo non pagabile; non e un percorso distinto dal FP | answered |
| Q-004 | uc-scenario-context | AF-01: quali altre opzioni oltre DOWNPAYMENT | Risposta umana verbatim: "solo la downpayment". In contrasto con AF-01 (restituisce le altre opzioni escludendo DOWNPAYMENT) e con AC-04 (DOWNPAYMENT assente). Nessun lato scelto: lo scenario copre AF-01/AC-04 come da UC in bozza; richiesta revisione UC e/o chiarimento (cosa viene restituito per una Posizione Debitoria con la sola DOWNPAYMENT quando pagatore e debitore differiscono) | open |
| Q-005 | uc-scenario-context | EF-02: esito atteso dell'errore tecnico EC | Risposta umana verbatim: "500 Internal Server Error / ODP-103 / PAA_SYSTEM_ERROR / Errore generico". Usato come valore atteso dichiarato dall'umano per EF-02 | answered |

## History
| Timestamp | Skill or human | Action | Output path and revision | Invalidated outputs |
| --- | --- | --- | --- | --- |
| 2026-12-16T12:45:38+01:00 | uc-to-feature | Registro inizializzato dopo il tentativo precedente `blocked` (nessun file scritto); identita e percorsi dalle risposte umane Q-001..Q-005 portate dall'orchestratore (ACE request `2026-12-16-uc-payopt-001-to-feature`) | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/00-run.md, rev 1 | Nessuno |
| 2026-12-16T12:45:38+01:00 | uc-scenario-context | Contesto scritto (status incomplete: conflitto aperto Q-004; postcondizione "nessun pagamento avviato" non osservabile); inventario SC-001..SC-012 confermato senza nuovi SC | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/01-context.md, rev 1 | Nessuno |
| 2026-12-16T12:45:38+01:00 | uc-test-data | Report dati scritto dopo lettura e validazione di 01-context.md rev 1 (identita, produttore, stato incomplete coerenti con il registro); D-001..D-003 irrisolti con TODO; unica raccolta del repository (Checkout) ispezionata, non applicabile, non proposta; nessun nuovo SC o D | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/02-test-data.md, rev 1 | Nessuno |
| 2026-12-16T12:45:38+01:00 | uc-to-feature | Riletti 01-context.md rev 1 e 02-test-data.md rev 1 ai percorsi registrati e validati; scritte la feature (11 scenari, tutti bozza) e 03-feature-report.md (status incomplete); Q-004 resta open | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature, rev 1; docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/03-feature-report.md, rev 1 | Nessuno |
| 2026-12-16T12:45:38+01:00 | uc-to-feature | Scritto report_traduzione_uc-payopt-001.md (15 finding, 0 proposte di scenario); non e un artefatto del registro | docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/report_traduzione_uc-payopt-001.md, rev 1 | Nessuno |