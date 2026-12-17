---
schema: uc-workflow/v1
artifact: run
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-002"
uc_id: "UC-PAYOPT-002"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md"
uc_revision: "unknown"
environment: unknown
revision: 4
status: draft
updated_at: "2026-12-16T15:30:00+01:00"
inputs: []
---

# UC - Run

## Agreed inputs
| Item | Value | Human confirmation |
| --- | --- | --- |
| Functional sources | Solo lo UC `src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md`; documentazione funzionale aggiuntiva: nessuna | Richiesta di delega del 2026-12-16 (orchestratore, risposta umana "no" alla documentazione aggiuntiva) |
| Data sources | Nessuna ("nessuna"): i valori di input irrisolti usano i token `__TODO_Dnnn__` | Richiesta di delega del 2026-12-16 (orchestratore) |
| Feature paths | `src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature` (cartella scelta dall'umano; nome e progressivo 002 proposti dall'analista; `FEAT_001` esiste gia nella cartella) | Cartella e progressivo: richiesta di delega del 2026-12-16; nome file: proposto dall'analista, non ancora confermato |
| Run directory | `docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/` | Richiesta di delega del 2026-12-16 (cartella creata dall'orchestratore) |
| Gherkin profile inputs | Lingua `it`; suite `OdP` (tag `odp`); progressivo feature `002`; tag di tipo suite `@integration`; tag di esecuzione `@skip` proposto per la bozza (vedi FND-010 del report di traduzione) | Suite e cartella: richiesta di delega del 2026-12-16; tag di esecuzione: da confermare |
| Task id, UC id, run id, revisione UC | `odp-uc-payopt-002`, `UC-PAYOPT-002`, `20261216-01`, `unknown` (identita UC distinta dal Jira PQ-449 e dall'ACE task_id `2026-12-16-uc-payopt-002-to-feature`) | Richiesta di delega del 2026-12-16: trattati come confermati |
| Obiettivo funzionale e confini | Valorizzazione dell'acconto di una DOWNPAYMENT da parte del Touchpoint verso pagoPA: FP, AF-01, AF-02, EF-01..EF-09, tutti gli AC. EF-06: l'umano non definisce l'esito previsto ("non presente"): copertura mancante. EF-07/08/09: nessuno status HTTP fornito, si verificano solo i codici `ODP_*` dello UC | Richiesta di delega del 2026-12-16 (risposte umane verbatim riportate dall'orchestratore) |

## Scenario inventory
| Scenario id | UC elements | Behaviour to cover |
| --- | --- | --- |
| SC-001 | Flusso principale 1-8; AC-01; AC-02; postcondizione | Valorizzazione della rata acconto con importo ammesso, risposta con acconto e saldo |
| SC-002 | AF-01; AC-03 (e AC-01, AC-02, postcondizione come variante dati del FP) | Acconto di 0,01 € con `minAmount` = 1 eurocent e `amount` = 1 (AF dichiarata nello UC, solo valori) |
| SC-003 | AF-02; AC-04 (e AC-01, AC-02, postcondizione come variante dati del FP) | Acconto massimo: `maxAmount` = totale opzione - 1 eurocent, saldo di 1 eurocent (AF dichiarata nello UC, solo valori) |
| SC-004 | EF-01; AC-05 | Importo sotto `minAmount`: HTTP 422 inoltrato, valorizzazione non completata |
| SC-005 | EF-02; AC-06 | Importo sopra `maxAmount`: HTTP 422 inoltrato |
| SC-006 | EF-03; AC-09 | PD inesistente: HTTP 404 inoltrato |
| SC-007 | EF-04; AC-08 | Pagatore diverso dal debitore: HTTP 403 inoltrato |
| SC-008 | EF-05; AC-07 | NAV non associato all'acconto: HTTP 422 inoltrato |
| SC-009 | EF-06 | Stato non valido: esito previsto non definito (copertura mancante, nessun AC) |
| SC-010 | EF-07; AC-10 | Richiesta concorrente: errore `ODP_DOWNPAYMENT_IN_CORSO`, nessuna seconda valorizzazione riuscita |
| SC-011 | EF-08; AC-11 | Token scaduto: `ODP_TOKEN_SCADUTO` |
| SC-012 | EF-09; AC-12 | Token non autorizzato: `ODP_TOKEN_NON_AUTORIZZATO` |

## Artifacts
| Artifact | Producer skill | Path | Revision | State |
| --- | --- | --- | --- | --- |
| context | uc-scenario-context | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/01-context.md | 1 | incomplete |
| test-data | uc-test-data | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/02-test-data.md | 1 | incomplete |
| feature-report | uc-to-feature | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/03-feature-report.md | 1 | incomplete |
| feature | uc-to-feature | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | 1 | incomplete |

## Questions
| Question id | Stage | Question | Decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | context | EF-06: esito previsto per stato non valido (frase troncata) e stati non validi | Risposta umana verbatim "non presente" (richiesta di delega del 2026-12-16): nessun esito definito, EF-06 resta copertura mancante senza scenario | answered |
| Q-002 | context | La postcondizione e troncata ("…saldo residuo; "): esiste un seguito? | Non ancora posta all'umano; la parte dichiarata e coperta. Non blocca | open |
| Q-003 | context | Status HTTP di EF-07/EF-08/EF-09 | Risposta umana verbatim: nessuno fornito (richiesta di delega del 2026-12-16): si verificano solo i codici `ODP_*` | answered |
| Q-004 | test-data | Fonte dati di test e candidati | Risposta umana verbatim: "nessuna" (richiesta di delega del 2026-12-16): token `__TODO_Dnnn__`; nessun candidato applicabile nel catalogo (solo `checkout`) | answered |

## History
| Timestamp | Skill or human | Action | Output path and revision | Invalidated outputs |
| --- | --- | --- | --- | --- |
| 2026-12-16T14:40:00+01:00 | uc-to-feature (QA-analyst) | Inizializzato il registro con gli input concordati dalla richiesta di delega e l'inventario SC-001..SC-012 dallo UC | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/00-run.md rev 1 | Nessuno |
| 2026-12-16T14:50:00+01:00 | uc-scenario-context (QA-analyst) | Scritto il contesto funzionale (status incomplete: EF-06 e postcondizione troncata); allocate Q-001..Q-003 | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/01-context.md rev 1 | Nessuno |
| 2026-12-16T15:02:00+01:00 | uc-test-data (QA-analyst) | Scritto il report dati (status incomplete: token D-002, D-003, D-004 e stati entita D-001, D-005, D-006 irrisolti); allocata Q-004; combinazioni C-001..C-010 | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/02-test-data.md rev 1 | Nessuno |
| 2026-12-16T15:20:00+01:00 | uc-to-feature (QA-analyst) | Scritti la feature (9 scenari, 11 casi espansi) e il report finale (status incomplete, readiness bozza) | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature rev 1; docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/03-feature-report.md rev 1 | Nessuno |
| 2026-12-16T15:30:00+01:00 | uc-to-feature (QA-analyst) | Scritto il report di traduzione (13 finding, 0 proposte) | docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/report_traduzione_uc-payopt-002.md rev 1 | Nessuno |