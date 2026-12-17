---
schema: uc-workflow/v1
artifact: feature-report
producer_skill: uc-to-feature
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
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/02-test-data.md"
    revision: 1
---

# UC - Feature report

## Feature outputs
| Root-relative feature path | Producer skill | Write result |
| --- | --- | --- |
| src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | uc-to-feature | written |

## Mapping
| Scenario id | UC steps | Resulting Gherkin steps | Evidence ids | Granularity rationale |
| --- | --- | --- | --- | --- |
| SC-001, SC-003 (scenario 01) | Precondizioni 1-3; passi 1-5; AF-02 | Contesto (precondizione 1); Dato che PD con DOWNPAYMENT acconto+saldo / E acconto non pagato e pagabile / E saldo non pagabile; Quando il Touchpoint cerca le opzioni con CF EC e NAV; Allora struttura con DOWNPAYMENT / E una rata DOWNPAYMENT e una BALANCE / E importi e costi presenti / E acconto pagabile / E saldo non pagabile / E risposta con opzioni, rate e stati | F-001..F-004, F-016, O-001..O-004, O-015 | Un'unica azione dell'attore (passo 1); passi 2-4 sono scambi interni osservati tramite l'esito, senza step dedicati. AF-02 coincide con la precondizione 3 (Q-003): stesso scenario, nessun percorso distinto. Precondizioni 2-3 nel solo scenario FP (Q-002); la precondizione 1 e nel Background perche comune, con i valori nello step di ricerca perche variano per scenario |
| SC-002 (scenario 02) | AF-01 (passo 3), passo 5 | Dato che pagatore diverso dal debitore; Quando ricerca; Allora DOWNPAYMENT assente / E risposta di ricerca disponibile | F-005, F-016, O-005, O-015 | Scenario separato (verifiche diverse). Nessuna asserzione sulle altre opzioni per il conflitto Q-004; la postcondizione e limitata alla "risposta di ricerca" per lo stesso motivo |
| SC-004 (scenario 03) | AF-03 (passo 4) | Dato che PD con DOWNPAYMENT / E acconto scaduto e non pagato; Quando ricerca; Allora acconto scaduto / E saldo non pagabile / E risposta con opzioni, rate e stati | F-006, F-016, O-003, O-006, O-015 | AC-01 e AC-02 sono riferiti al solo FP e non estesi ad AF-03 |
| SC-005 (scenario 04) | AF-04 (passo 4) | Dato che opzioni mutuamente esclusive / E una alternativa pagata; Quando ricerca; Allora stati aggiornati / E alternative rese non pagabili in stato non pagabile / E risposta | F-007, F-016, O-007, O-015 | "Non selezionabili" coincide con lo stato non pagabile osservabile (AC-09); il pagamento dell'alternativa e stato iniziale (storia fuori dal comportamento verificato: la ricerca mostra stati aggiornati) |
| SC-006 (scenario 05) | AF-05 | Dato che sola opzione SINGLE con una rata; Quando ricerca; Allora solo quella opzione e rata / E risposta | F-008, F-016, O-008, O-015 | Verifiche diverse da AF-06..AF-08: scenario separato; cardinalita dell'AF (una opzione) |
| SC-007 (scenario 06) | AF-06 | Dato che soltanto un piano INSTALLMENTS; Quando ricerca; Allora piano / E tutte le rate della configurazione / E risposta | F-009, F-016, O-009, O-015 | Come sopra; nessuna asserzione "nessun'altra opzione" oltre AC-06 |
| SC-008 (scenario 07) | AF-07 | Dato che SINGLE e INSTALLMENTS; Quando ricerca; Allora entrambe le opzioni / E rate relative / E risposta | F-010, F-016, O-010, O-015 | Come sopra |
| SC-009 (scenario 08) | AF-08 | Dato che piu SINGLE con scadenze differenti; Quando ricerca; Allora tutte le opzioni SINGLE / E ciascuna conserva la propria scadenza / E risposta | F-011, F-016, O-011, O-015 | Come sopra; scadenze attese = quelle configurate nella PD (D-002) |
| SC-010 (scenario 09) | EF-01 (passo 3) | Dato che NAV senza PD; Quando ricerca con D-003; Allora errore di avviso o PD inesistente / E nessuna risposta riuscita / E nessun elenco valido | F-012, O-012 | Il flusso termina; nessun codice asserito (non specificato dallo UC) |
| SC-011 (scenario 10) | EF-02 (passo 3) | Dato che l'EC restituisce un errore tecnico; Quando ricerca; Allora errore 500 Internal Server Error, ODP-103, PAA_SYSTEM_ERROR, "Errore generico" | F-013, F-014, O-013 | La condizione dell'EC e un Given (non un trigger indipendente); esito da risposta umana Q-005 |
| SC-012 (scenario 11) | EF-03 (passo 5) | Dato che l'EC restituisce una risposta non conforme; Quando ricerca; Allora errore "ODP_INVALID_CI_RESPONSE" | F-015, O-014 | Il codice e parte dell'esito dichiarato dallo UC; nessun altro valore e specificato |

Consultazione README (contesto operativo, non evidenza funzionale): sezione "Integration test" (configurazione `config.yaml`/`commondata.yaml`, `TARGET_ENV` con default `uat` risolto dalla configurazione Python: l'ambiente non compare negli step), tabella "Integration" (la suite `OdP` non e elencata: dubbio implementativo, FND-014), "Linee guida per i tag" e "Processo consigliato" (tag di esecuzione, massimo 12 scenari per file, estratti applicati). Nessun valore funzionale o dato di test e stato preso dal README.

Nessuna `Scenario Outline`: per ogni SC un solo insieme di dati e nessuna variante ammessa; nessuna colonna Examples e quindi nessuna cella vuota (nessun parametro nullo ADR-44).

## Coverage
| UC element | Scenario id | Feature path | Scenario title | Examples row or not-applicable | Coverage and reason |
| --- | --- | --- | --- | --- | --- |
| Precondizione 1 | SC-001..SC-012 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Contesto (tutti gli scenari) | not-applicable | covered |
| Precondizioni 2-3 | SC-001 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | covered: Given come da UC, specifiche del FP (Q-002); come predisporle e un dubbio implementativo (FND-001) |
| Flusso principale 1-5 | SC-001 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | covered: passi 2-4 osservati tramite l'esito |
| AF-01 | SC-002 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni quando il pagatore è diverso dal debitore | not-applicable | partial: conflitto aperto Q-004 con la risposta umana "solo la downpayment"; nessuna asserzione sulle altre opzioni |
| AF-02 | SC-003 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | covered: coincide con la precondizione 3 (Q-003); stesso scenario del FP |
| AF-03 | SC-004 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto scaduto e non pagato | not-applicable | covered |
| AF-04 | SC-005 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni dopo il pagamento di un'alternativa mutuamente esclusiva | not-applicable | covered |
| AF-05 | SC-006 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con solo SINGLE | not-applicable | covered |
| AF-06 | SC-007 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con solo INSTALLMENTS | not-applicable | covered |
| AF-07 | SC-008 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con SINGLE e INSTALLMENTS | not-applicable | covered |
| AF-08 | SC-009 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con più SINGLE con scadenze differenti | not-applicable | covered |
| EF-01 | SC-010 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni per una Posizione Debitoria non trovata | not-applicable | covered: codice/stato dell'errore non specificati, non asseriti (FND-008) |
| EF-02 | SC-011 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni con errore tecnico dell'Ente Creditore | not-applicable | covered: esito dalla risposta umana Q-005, non dallo UC (FND-007) |
| EF-03 | SC-012 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni con risposta non conforme dell'Ente Creditore | not-applicable | covered: codice dello UC; Design Review non fornita (FND-009) |
| AC-01 | SC-001 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | covered |
| AC-02 | SC-001 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | covered: verificata la presenza; nessun valore atteso fornito (FND-012) |
| AC-03 | SC-001, SC-003 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | covered (AF-02) |
| AC-03 | SC-004 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto scaduto e non pagato | not-applicable | covered (AF-03) |
| AC-04 | SC-002 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni quando il pagatore è diverso dal debitore | not-applicable | partial: verificata l'assenza di DOWNPAYMENT come da UC; conflitto aperto Q-004 |
| AC-05 | SC-006 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con solo SINGLE | not-applicable | covered |
| AC-06 | SC-007 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con solo INSTALLMENTS | not-applicable | covered |
| AC-07 | SC-008 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con SINGLE e INSTALLMENTS | not-applicable | covered |
| AC-08 | SC-009 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con più SINGLE con scadenze differenti | not-applicable | covered |
| AC-09 | SC-005 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni dopo il pagamento di un'alternativa mutuamente esclusiva | not-applicable | covered |
| AC-10 | SC-010 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni per una Posizione Debitoria non trovata | not-applicable | covered |
| Postcondizione | SC-001 (e SC-003) | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile | not-applicable | partial: verificata la risposta con opzioni, rate e stati; "senza avviare un pagamento" non osservabile con le informazioni ammesse (FND-010) |
| Postcondizione | SC-002 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni quando il pagatore è diverso dal debitore | not-applicable | partial: solo la risposta di ricerca (Q-004); "senza avviare un pagamento" non osservabile (FND-010) |
| Postcondizione | SC-004 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una DOWNPAYMENT con acconto scaduto e non pagato | not-applicable | partial: seconda parte non osservabile (FND-010) |
| Postcondizione | SC-005 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni dopo il pagamento di un'alternativa mutuamente esclusiva | not-applicable | partial: seconda parte non osservabile (FND-010) |
| Postcondizione | SC-006 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con solo SINGLE | not-applicable | partial: seconda parte non osservabile (FND-010) |
| Postcondizione | SC-007 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con solo INSTALLMENTS | not-applicable | partial: seconda parte non osservabile (FND-010) |
| Postcondizione | SC-008 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con SINGLE e INSTALLMENTS | not-applicable | partial: seconda parte non osservabile (FND-010) |
| Postcondizione | SC-009 | src/integration/OdP/features/FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature | Ricerca delle opzioni di una Posizione Debitoria con più SINGLE con scadenze differenti | not-applicable | partial: seconda parte non osservabile (FND-010) |

## Data and oracles
| Scenario id | Combination id or not-applicable | Data ids | Oracle ids | Applied values or unresolved ids |
| --- | --- | --- | --- | --- |
| SC-001, SC-003 | C-001 | D-001, D-002 | O-001, O-002, O-003, O-004, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-002 | C-002 | D-001, D-002 | O-005, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-004 | C-003 | D-001, D-002 | O-003, O-006, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-005 | C-004 | D-001, D-002 | O-007, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-006 | C-005 | D-001, D-002 | O-008, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-007 | C-006 | D-001, D-002 | O-009, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-008 | C-007 | D-001, D-002 | O-010, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-009 | C-008 | D-001, D-002 | O-011, O-015, O-016 | Irrisolti: `__TODO_D001__`, `__TODO_D002__` |
| SC-010 | C-009 | D-001, D-003 | O-012 | Irrisolti: `__TODO_D001__`, `__TODO_D003__` |
| SC-011 | C-010 | D-001, D-002 | O-013 | Irrisolti: `__TODO_D001__`, `__TODO_D002__`; atteso applicato: 500 Internal Server Error, ODP-103, PAA_SYSTEM_ERROR, "Errore generico" (Q-005) |
| SC-012 | C-011 | D-001, D-002 | O-014 | Irrisolti: `__TODO_D001__`, `__TODO_D002__`; atteso applicato: `ODP_INVALID_CI_RESPONSE` |

O-016 (postcondizione, seconda parte) e unresolved nel contesto e non ha uno step nella feature.

## Questions
| Question id | Scenario id | Missing detail or conflict | State |
| --- | --- | --- | --- |
| Q-004 | SC-002 | Conflitto tra la risposta umana "solo la downpayment" e AF-01/AC-04; esito per PD con la sola DOWNPAYMENT e pagatore diverso dal debitore non definito. Richiesta revisione di UC e/o risposta e ripetizione del task sulla revisione | open |
| Q-002 | SC-001, SC-003 | Ambito precondizioni 2-3 (specifiche del FP): applicato | answered |
| Q-003 | SC-003 | AF-02 coincide con la precondizione 3: applicato, raggruppato con SC-001 | answered |
| Q-005 | SC-011 | Esito atteso di EF-02 dalla risposta umana: applicato | answered |

## Checks
| Check | Method actually used | Result | Evidence |
| --- | --- | --- | --- |
| Identita, produttori, revisioni e stati dei report a monte | Lettura dei file ai percorsi registrati (frontmatter di 01-context.md e 02-test-data.md) e confronto con 00-run.md | Coerenti: context rev 1 `incomplete`, test-data rev 1 `incomplete` con `inputs` = context rev 1 | Letture di 00-run.md, 01-context.md, 02-test-data.md |
| Conformita al profilo Gherkin (nome file, tag, indentazione, limite scenari) | Verifica statica manuale su `gherkin.profile.yaml` | Nome file e tag feature/scenario coerenti con le regex; feature a indentazione 0, scenari/commenti 2, step 4; 11 definizioni (limite 12), 11 casi espansi; un tag di esecuzione e uno di flusso per scenario | Lettura del profilo e della feature |
| Parole chiave italiane | Tentato `behave --lang-help it` | Non eseguito: comando `behave` non riconosciuto nell'ambiente. Parole chiave usate (Funzionalità, Contesto, Scenario, Dato che, Quando, Allora, E) prese dagli esempi del README e delle instructions; verifica con behave non svolta | Output del terminale |
| Copertura di tutti gli elementi UC | Confronto manuale dello UC con la tabella Coverage | Ogni precondizione, FP, AF-01..AF-08, EF-01..EF-03, AC-01..AC-10 e postcondizione ha almeno una riga; nessun elemento escluso | Tabella Coverage |
| Scenari non coperti dallo UC | Confronto manuale | Nessuno scenario oltre lo UC; nessuna proposta SP | Feature, report di traduzione |
| Placeholder e commenti | Verifica statica | Ogni scenario con TODO ha il commento prima dei tag con gli id corretti; nessun commento di provenienza o disponibilita | Feature, 02-test-data.md Scenario warnings |
| Granularita, parole chiave e confini degli scenari | Verifica semantica manuale secondo le instructions | Given = precondizioni/condizioni UC; azioni nel When; Then solo esiti osservabili; scenari autonomi; nessuna verifica interna del sistema come step | Feature |
| Sintassi Gherkin, parser, esecuzione | Non svolti (nessun terminale autorizzato oltre `behave --lang-help`) | Non verificato: la sintassi non implica step Python, ambiente o test eseguiti | n/a |
| Esistenza dei file dichiarati | Rilettura con lo strumento di lettura dopo la scrittura | Vedi ultimo controllo registrato nella History del registro | 00-run.md |

## Engineer handoff
Feature nuova: nessuno step esistente e stato modificato. Tutte le 11 definizioni sono `@skip` (provvisorio, bozze con placeholder e senza binding: vedi FND-013); la sintassi non autorizza implementazione o esecuzione.

Step riusabili e parametri: `il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "<cf>" e Numero Avviso "<nav>"` (11 scenari; `__TODO_D001__`, `__TODO_D002__` o `__TODO_D003__` da sostituire); `il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati` (7 scenari; nello scenario 02 e `il Touchpoint dispone della risposta di ricerca`); gli esiti EF-02 usano letterali `"ODP-103"`, `"PAA_SYSTEM_ERROR"`, `"Errore generico"` e stato 500 Internal Server Error; EF-03 `"ODP_INVALID_CI_RESPONSE"`. Nessun `Examples`, quindi nessun parametro nullo (ADR-44). Identificativo PSP e dettagli di chiamata non compaiono negli step.

Scenari:
- 01 (SC-001, SC-003): FP e AF-02; PD con DOWNPAYMENT, acconto pagabile, saldo non pagabile; verifica AC-01, AC-02, AC-03, passo 5, postcondizione (prima parte).
- 02 (SC-002): AF-01; DOWNPAYMENT assente (AC-04); in bozza per Q-004.
- 03 (SC-004): AF-03; acconto scaduto, saldo non pagabile (AC-03).
- 04 (SC-005): AF-04; alternative rese non pagabili in stato non pagabile (AC-09); lo stato "alternativa pagata" va predisposto.
- 05..08 (SC-006..SC-009): AF-05..AF-08; AC-05..AC-08.
- 09 (SC-010): EF-01; errore di avviso/posizione inesistente e nessuna risposta riuscita (AC-10).
- 10 (SC-011): EF-02; esito dichiarato dall'umano (Q-005).
- 11 (SC-012): EF-03; errore `ODP_INVALID_CI_RESPONSE`.

I dubbi implementativi, i dati da reperire e le proposte sono nel `report_traduzione_uc-payopt-001.md` nella directory della run.

## Readiness
`bozza` per tutte le 11 definizioni di `FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature` (11 casi espansi). Motivi: (1) placeholder irrisolti `__TODO_D001__`, `__TODO_D002__`, `__TODO_D003__` in tutti gli scenari (nessuna fonte dati; stati delle PD da predisporre); (2) Q-004 aperta sul conflitto AF-01/AC-04 con la risposta umana (scenario 02 parziale); (3) postcondizione "senza avviare un pagamento" non osservabile, copertura parziale negli scenari 01..08; (4) tag di esecuzione `@skip` provvisorio. Nessuna lacuna funzionale blocca gli altri scenari. La sintassi non e stata verificata con un parser e non implica esecuzione o ambiente pronto. Implementazione e proposte non cambiano la readiness.
