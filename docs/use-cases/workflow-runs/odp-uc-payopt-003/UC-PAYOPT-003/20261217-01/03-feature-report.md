---
schema: uc-workflow/v1
artifact: feature-report
producer_skill: uc-to-feature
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
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/02-test-data.md"
    revision: 1
---

# UC - Feature report

## Feature outputs
| Root-relative feature path | Producer skill | Write result |
| --- | --- | --- |
| src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | uc-to-feature | written |

## Mapping
| Scenario id | UC steps | Resulting Gherkin steps | Evidence ids | Granularity rationale |
| --- | --- | --- | --- | --- |
| Contesto (tutti) | Precondizioni 1 e 2 | `Dato che` il Touchpoint ha individuato la rata da pagare; `E` la rata appartiene a un'opzione di pagamento | F-002 | Condivise da ogni scenario: Contesto. Non contiene placeholder. Come individuare la rata e verificarne l'appartenenza e un dubbio implementativo (FND-002) |
| SC-001 (odp_003_01) | Precondizione 3; passo 1; passi 2-5; passo 6; AC-01; postcondizione | `Dato che` valorizzazione completata; `Quando` richiesta di attivazione della rata acconto `__TODO_D001__`; `Allora` risposta positiva; `E` la risposta contiene i dati dell'avviso; `E` il Touchpoint ha ricevuto i dati necessari | F-001, F-003, F-009, F-010, F-011, O-001, O-002 | Passo 1 = un solo When (azione dell'attore). Passi 2-5 senza step (controlli interni, F-011). Il passo 6 e diviso in esito positivo e contenuto (AC-01) e la postcondizione e una terza verifica separata dallo UC. La «primitiva di attivazione» non e nel testo dello step (FND-001) |
| SC-002 (odp_003_02) | AF-01 (passo 1, rientro al passo 6); AC-02; postcondizione | `Quando` richiesta della rata SINGLE `__TODO_D002__` senza valorizzazione dell'acconto; `Allora` risposta positiva; `E` dati dell'avviso; `E` attivazione senza richiesta di valorizzazione; `E` dati necessari | F-004, F-009, F-010, F-012, O-003, O-004 | AF-01 sostituisce il passo 1 e rientra al passo 6; nessun Given sulla valorizzazione (precondizione 3 solo per la rata acconto). Verifica aggiuntiva da AC-02, non applicabile a SC-003 |
| SC-003 (odp_003_03) | AF-02 (passo 1, rientro al passo 6); AC-03; postcondizione | `Quando` richiesta della rata INSTALLMENTS `__TODO_D003__`; `Allora` risposta positiva; `E` dati dell'avviso; `E` dati necessari | F-005, F-009, F-010, O-005, O-006 | Insieme di verifiche diverso da SC-002: scenari separati, non righe di un Outline. Nessun Given sulla valorizzazione |
| SC-004 (odp_003_04) | Flusso principale fino al passo 3; EF-01; AC-04 | `Dato che` valorizzazione completata; `Quando` richiesta della rata acconto scaduta `__TODO_D004__`; `Allora` errore `PAA_PAGAMENTO_SCADUTO`; `E` nessuna risposta di attivazione riuscita | F-003, F-006, O-007 | EF = flusso principale fino al passo 3 con l'anomalia nel passo; la scadenza e nel When come caratteristica del dato (non e una precondizione dello UC, quindi non e un Given) |
| SC-005 (odp_003_05) | Flusso principale fino al passo 3; EF-02; AC-05 | `Dato che` valorizzazione completata; `Quando` richiesta della rata acconto `__TODO_D005__` in stato non pagabile; `Allora` nessuna risposta di attivazione riuscita | F-003, F-007, O-008 | Esito generico (Q-002); un solo Then perche AC-05 coincide con la reazione dell'EF-02 |
| SC-006 (odp_003_06) | Flusso principale fino al passo 3; EF-03; AC-06 | `Dato che` valorizzazione completata; `Quando` richiesta della rata acconto `__TODO_D006__` di un'opzione resa non pagabile dal pagamento di un'alternativa; `Allora` nessuna risposta di attivazione riuscita | F-003, F-008, O-009 | Condizione e causa diverse da EF-02: scenario separato; non una riga Examples (la causa e funzionale, non un valore) |

Struttura scelta: sei Scenario, nessuno Scenario Outline (nessun gruppo di casi con le stesse azioni e verifiche), nessun Background con placeholder. Contesto operativo consultato (README, sezioni «Integration test», «Suite disponibili» tipo Integration, «Convenzioni Gherkin», «Linee guida per i tag»): la suite `OdP` non e elencata nella tabella Integration e la configurazione specifica non e documentata (FND-006); nessun vincolo operativo e stato desunto per la suite. Non si e ricavato alcun contenuto funzionale dal README.

## Coverage
| UC element | Scenario id | Feature path | Scenario title | Examples row or not-applicable | Coverage and reason |
| --- | --- | --- | --- | --- | --- |
| Precondizione 1 (rata individuata) | SC-001..SC-006 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Contesto (tutti gli scenari) | not-applicable | covered: Given del Contesto |
| Precondizione 2 (appartenenza a un'opzione) | SC-001..SC-006 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Contesto (tutti gli scenari) | not-applicable | covered: Given del Contesto |
| Precondizione 3 (valorizzazione completata, solo rata acconto) | SC-001, SC-004, SC-005, SC-006 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Scenari 01, 04, 05, 06 | not-applicable | covered: Given di scenario; volutamente assente in SC-002 e SC-003 (FND-012) |
| Flusso principale passo 1 | SC-001 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto valorizzata e pagabile | not-applicable | covered |
| Flusso principale passi 2-5 | SC-001 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto valorizzata e pagabile | not-applicable | partial: controlli interni, osservati solo attraverso l'esito; il blocco della posizione (passo 4) non e verificato (FND-004) |
| Flusso principale passo 6 | SC-001 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto valorizzata e pagabile | not-applicable | partial: risposta positiva e presenza dei dati dell'avviso; proprieta non indicate (Q-001) e provenienza dall'EC non verificata |
| AC-01 (FP) | SC-001 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto valorizzata e pagabile | not-applicable | partial: solo presenza dei dati dell'avviso (Q-001, FND-007) |
| AF-01 | SC-002 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata SINGLE pagabile senza valorizzazione dell'acconto | not-applicable | covered |
| AC-02 (AF-01) | SC-002 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata SINGLE pagabile senza valorizzazione dell'acconto | not-applicable | partial: solo presenza dei dati dell'avviso (Q-001); l'assenza di richiesta di valorizzazione e verificata con la formulazione dello UC (FND-004) |
| AF-02 | SC-003 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata INSTALLMENTS pagabile | not-applicable | covered |
| AC-03 (AF-02) | SC-003 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata INSTALLMENTS pagabile | not-applicable | partial: solo presenza dei dati dell'avviso (Q-001, FND-007) |
| EF-01 | SC-004 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto scaduta | not-applicable | covered: tipo di rata dedotto dal flusso principale (Q-005, FND-010) |
| AC-04 (EF-01) | SC-004 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto scaduta | not-applicable | covered |
| EF-02 | SC-005 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto in stato non pagabile | not-applicable | covered: esito generico come da UC; tipo di rata come da Q-005 |
| AC-05 (EF-02) | SC-005 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto in stato non pagabile | not-applicable | covered |
| EF-03 | SC-006 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto di un'opzione resa non pagabile da un'alternativa | not-applicable | covered: esito generico come da UC; tipo di rata come da Q-005 |
| AC-06 (EF-03) | SC-006 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Attivazione del pagamento di una rata acconto di un'opzione resa non pagabile da un'alternativa | not-applicable | covered |
| Postcondizione (successo) | SC-001, SC-002, SC-003 | src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature | Scenari 01, 02, 03 | not-applicable | partial: testo troncato e «dati necessari» non definiti, osservabile solo indirettamente attraverso la risposta (Q-004, FND-008) |

## Data and oracles
| Scenario id | Combination id or not-applicable | Data ids | Oracle ids | Applied values or unresolved ids |
| --- | --- | --- | --- | --- |
| SC-001 | C-001 | D-001 | O-001, O-002 | D-001 irrisolto: `__TODO_D001__` |
| SC-002 | C-002 | D-002 | O-003, O-004 | D-002 irrisolto: `__TODO_D002__`; valore fisso `SINGLE` |
| SC-003 | C-003 | D-003 | O-005, O-006 | D-003 irrisolto: `__TODO_D003__`; valore fisso `INSTALLMENTS` |
| SC-004 | C-004 | D-004 | O-007 | D-004 irrisolto: `__TODO_D004__`; codice atteso `PAA_PAGAMENTO_SCADUTO` (dallo UC) |
| SC-005 | C-005 | D-005 | O-008 | D-005 irrisolto: `__TODO_D005__` |
| SC-006 | C-006 | D-006 | O-009 | D-006 irrisolto: `__TODO_D006__` |

## Questions
| Question id | Scenario id | Missing detail or conflict | State |
| --- | --- | --- | --- |
| Q-001 | SC-001, SC-002, SC-003 | Proprieta dei dati dell'avviso: risposta umana vuota, si verifica solo la presenza | answered |
| Q-002 | SC-005, SC-006 | Esito atteso di EF-02/EF-03: risposta umana vuota, solo attivazione non riuscita | answered |
| Q-004 | SC-001, SC-002, SC-003 | Postcondizione troncata («;») e «dati necessari» non definiti | open |
| Q-005 | SC-004, SC-005, SC-006 | Tipo di rata a cui si applicano EF-01..EF-03 | open |

## Checks
| Check | Method actually used | Result | Evidence |
| --- | --- | --- | --- |
| Identita, revisioni e stati dei report consumati | Rilettura dei file scritti nella run: frontmatter di `01-context.md` (r1, incomplete) e `02-test-data.md` (r1, incomplete, input contesto r1) coerenti con il registro | passed | Registro Artifacts e History |
| Conformita al profilo Gherkin (nome file, tag feature e scenario, tag di esecuzione e di flusso, indentazione, limite scenari) | Lettura statica del profilo e confronto manuale con il file | passed | `FEAT_003_OdP_Attivazione_pagamento.feature`, tag `@odp_003_Attivazione_pagamento`, `@odp_003_01`..`@odp_003_06`; 6 definizioni (limite 12); 6 casi espansi, nessun Examples |
| Parole chiave italiane | `behave --lang-help it` tentato | not-run | Comando non eseguibile: `behave` non e riconosciuto nell'ambiente; si sono usate `Funzionalità`, `Contesto`, `Scenario`, `Dato che`, `Quando`, `Allora`, `E` dalla conoscenza del dizionario italiano e dall'esempio README, non verificate dal comando |
| Copertura di tutti gli AC, AF, EF e della postcondizione | Confronto manuale UC / matrice Coverage | passed | AC-01..AC-06, AF-01, AF-02, EF-01..EF-03, postcondizione e precondizioni presenti; nessun elemento `uncovered`; copertura parziale dichiarata |
| Commenti sui placeholder | Controllo manuale | passed | Commento «Dati irrisolti: D-00n; scenario non pronto all'esecuzione» prima dei tag di ciascuno dei 6 scenari; Contesto senza placeholder |
| Nessuno scenario non coperto dallo UC; nessuna fonte eseguibile | Controllo manuale | passed | Nessuna proposta SP; nessuna feature o step esistente usato come fonte |
| Null negli Examples (ADR-44) | Controllo manuale | not-applicable | Nessun Examples |
| Esecuzione, parser Gherkin, disponibilita dei dati | Non eseguiti (vietato all'analista) | not-run | La sintassi controllata a vista non prova binding, ambiente o dati |

## Engineer handoff
Feature `FEAT_003_OdP_Attivazione_pagamento.feature`, sei scenari, tutti `@skip` perche contengono placeholder `__TODO_Dnnn__`: il tag di esecuzione va riportato a `@runnable` solo dopo la risoluzione dei dati e l'implementazione degli step (scelta dell'analista, FND-014).

- Contesto (ogni scenario): `il Touchpoint ha individuato la rata da pagare`, `la rata appartiene a un'opzione di pagamento`. Preparazione o osservazione a cura dell'implementazione (FND-002).
- `odp_003_01` (@positive, FP): rata acconto pagabile e valorizzata (D-001). Il Given `la valorizzazione della rata acconto è stata completata` e la precondizione 3. Il When e l'unica azione; l'esito e risposta positiva, presenza dei dati dell'avviso, postcondizione («dati necessari»: da leggere come i dati dell'avviso ricevuti, perche il testo non li definisce, Q-004).
- `odp_003_02` (@positive, AF-01): rata `SINGLE` (D-002) senza valorizzazione dell'acconto, nessun Given sulla valorizzazione. Oltre alle verifiche comuni, `l'attivazione avviene senza una richiesta di valorizzazione dell'acconto` (AC-02): come osservarlo e un dubbio implementativo (FND-004).
- `odp_003_03` (@positive, AF-02): rata `INSTALLMENTS` (D-003), verifiche comuni.
- `odp_003_04` (@negative, EF-01): rata acconto scaduta (D-004); si attende l'errore `PAA_PAGAMENTO_SCADUTO` e nessuna risposta di attivazione riuscita.
- `odp_003_05` (@negative, EF-02): rata acconto in stato non pagabile (D-005); si attende solo che non arrivi una risposta di attivazione riuscita (nessun codice, Q-002).
- `odp_003_06` (@negative, EF-03): rata di un'opzione resa non pagabile dal pagamento di un'alternativa (D-006); stesso esito di EF-02.

Impatto sugli step: tutti gli step sono nuovi (feature nuova), nessuno step esistente e stato modificato. Il parametro quotato `"__TODO_Dnnn__"` e un segnaposto da sostituire; il testo degli step con la rata (`...della rata acconto "<rata>"`, `della rata SINGLE`, `della rata INSTALLMENTS`, `della rata acconto scaduta`, `... in stato non pagabile`, `... di un'opzione resa non pagabile dal pagamento di un'alternativa`) distingue la caratteristica del dato nel testo, non in un parametro. I valori `SINGLE`, `INSTALLMENTS` e `PAA_PAGAMENTO_SCADUTO` sono letterali dello UC. Nessun Examples, quindi nessuna conversione a `None`. I dubbi implementativi sono in `report_traduzione_uc-payopt-003.md`; la bozza non autorizza implementazione automatica o esecuzione.

## Readiness
Feature `FEAT_003_OdP_Attivazione_pagamento.feature`: **bozza**.

Motivi: (1) i sei requisiti dati D-001..D-006 sono irrisolti (`__TODO_D001__`..`__TODO_D006__`), senza fonte dati; (2) copertura parziale per proprieta dei dati dell'avviso (Q-001), postcondizione troncata e indiretta (Q-004), esiti generici di EF-02/EF-03 (Q-002); (3) questioni aperte Q-004 e Q-005. Nessun conflitto UC/documentazione (non esiste documentazione). I rilievi implementativi e le proposte di scenario (nessuna) non incidono sulla readiness. La sintassi controllata non e prova di esecuzione, step Python o ambiente disponibile.
