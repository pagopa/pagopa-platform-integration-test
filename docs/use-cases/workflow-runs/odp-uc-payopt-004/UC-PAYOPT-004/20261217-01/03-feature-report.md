---
schema: uc-workflow/v1
artifact: feature-report
producer_skill: uc-to-feature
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
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/02-test-data.md"
    revision: 1
---

# UC - Feature report

## Feature outputs
| Root-relative feature path | Producer skill | Write result |
| --- | --- | --- |
| src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | uc-to-feature | written |

## Mapping
| Scenario id | UC steps | Resulting Gherkin steps | Evidence ids | Granularity rationale |
| --- | --- | --- | --- | --- |
| SC-001 | Precondizioni 1-4; FP 1-9; postcondizione; AC-01, AC-02 | Contesto: 3 Given (precondizioni 1, 2, 4). Scenario: 1 Given (precondizione 3); When ricerca (passi 1-4); 2 Then (passo 5, AC-01); When attivazione (passi 6-8); Then + And (passo 9, AC-02, postcondizione) | F-001, F-002, F-003, F-004, F-009, F-010, O-001, O-002, O-003, O-004 | Sequenza cohesive con osservazione intermedia (pattern C): AC-01 e AC-02 sono entrambi FP e prescrivono la verifica della risposta di ricerca prima dell'attivazione. Una ricerca, una attivazione. Passo 1 e 2-4 in un solo When (interazioni interne osservate tramite la risposta); idem passi 6-8. Il passo 5 diventa 2 Then (acconto pagato; saldo con importo e stato pagabile) perche AC-01 prescrive due proprieta distinte della stessa risposta |
| SC-002 | Precondizioni 1-4 (3 senza importo > 1 cent); AF-01; FP 1, 5-9; postcondizione; AC-03 | Contesto come SC-001; 2 Given (saldo valorizzato e pagabile; acconto pari al totale meno 0,01 €); When ricerca; Then saldo di 1 eurocent pagabile (esito AF-01 al passo 5); When attivazione; Then + And (AC-03, postcondizione) | F-001, F-002, F-005, F-009, F-013, O-004, O-005, O-006 | AF-01 sostituisce 3-4 e rientra al 5: la sequenza prosegue con 6-9 come nel flusso principale. Esito dell'AF osservato al passo 5 (intermedio) e esito finale dopo il rientro. Scenario distinto dall'FP perche lo stato iniziale e il valore atteso intermedio sono specifici dell'AF (non riga di un outline: vedi Readiness) |
| SC-003 | Precondizioni 1-4 (3 senza importo > 1 cent); AF-02; FP 1, 5-9; postcondizione; AC-04 | Contesto come SC-001; 3 Given (saldo valorizzato e pagabile; `minAmount` pari a 1 eurocent; acconto di 0,01 €); When ricerca; Then saldo pari al totale meno 0,01 €; When attivazione; Then + And (AC-04, postcondizione) | F-001, F-002, F-006, F-009, F-013, O-004, O-007, O-008 | Come SC-002; il Given sulla pagabilita deriva da AC-04 («quando il saldo e pagabile») e dalla precondizione 3 |
| SC-004 | Precondizioni 1, 2, 4; FP 6-8; EF-01; AC-05 | Contesto come SC-001; 1 Given (saldo non pagabile); When attivazione dell'avviso (passi 6-8); Then (non riceve una risposta di attivazione riuscita) | F-007, F-012, O-009 | Anomalia al passo 8; la ricerca (passi 1-5) non e riprodotta perche nessun AC o testo dell'EF la verifica e lo UC non dice come il saldo risulti non pagabile dopo che i passi 3-4 lo restituiscono pagabile (Q-006). Scelta da riconfermare con il titolare dello UC |
| SC-005 | Precondizioni 1, 2, 4; FP 6-8; EF-02; AC-05 | Contesto come SC-001; 1 Given (saldo scaduto e non pagabile); When attivazione dell'avviso; Then + And (nessuna risposta riuscita, AC-05; errore `PAA_PAGAMENTO_SCADUTO`) | F-008, F-012, O-010, O-011 | Come SC-004. EF-02 resta separato da EF-01: ha una verifica in piu (codice di errore) che non si estende a EF-01 |

## Coverage
| UC element | Scenario id | Feature path | Scenario title | Examples row or not-applicable | Coverage and reason |
| --- | --- | --- | --- | --- | --- |
| Precondizione 1 (PD con DOWNPAYMENT) | SC-001..SC-005 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Contesto (tutti gli scenari) | not-applicable | covered |
| Precondizione 2 (acconto pagato) | SC-001..SC-005 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Contesto (tutti gli scenari) | not-applicable | covered |
| Precondizione 3 (FP: saldo valorizzato, pagabile, > 1 cent) | SC-001 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo pagabile | not-applicable | covered |
| Precondizione 3 (in AF-01/AF-02) | SC-002, SC-003 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo di 0,01 €; Pagamento del saldo residuo derivante da acconto di 0,01 € | not-applicable | partial: restano «valorizzata e pagabile», la clausola «importo maggiore di 1 cent» non puo valere con saldo di 1 eurocent (Q-007) |
| Precondizione 4 (responsabilita dell'EC) | SC-001..SC-005 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Contesto (tutti gli scenari) | not-applicable | covered: Given non osservabile ne preparabile (rilievo implementativo) |
| Flusso principale passi 1-5 | SC-001 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo pagabile | not-applicable | covered (passo 1 con parentesi aperta, Q-009) |
| Flusso principale passi 6-9 | SC-001 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo pagabile | not-applicable | covered |
| AF-01 | SC-002 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo di 0,01 € | not-applicable | covered |
| AF-02 | SC-003 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo derivante da acconto di 0,01 € | not-applicable | covered (coerenza con AC-04, Q-008) |
| EF-01 | SC-004 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Tentativo di attivare un saldo non pagabile | not-applicable | covered per quanto dichiarato dall'EF («non riuscita»); stato bloccante e altri esiti non definiti (Q-004, Q-006) |
| EF-02 | SC-005 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Tentativo di attivare un saldo scaduto e non pagabile | not-applicable | covered per quanto dichiarato; testo terminante con «;» (Q-005, Q-006) |
| Postcondizione (dati per procedere al pagamento del saldo) | SC-001 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo pagabile | not-applicable | partial: osservabile solo indirettamente tramite la risposta di attivazione; elenco troncato da «;» (Q-003) |
| Postcondizione | SC-002 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo di 0,01 € | not-applicable | partial: come SC-001 |
| Postcondizione | SC-003 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo derivante da acconto di 0,01 € | not-applicable | partial: come SC-001 |
| AC-01 (FP) | SC-001 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo pagabile | not-applicable | covered: verifica intermedia della risposta di ricerca (2 Then) |
| AC-02 (FP) | SC-001 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo pagabile | not-applicable | partial: la risposta positiva e verificata; le proprieta dei «dati dell'avviso» non sono definite (Q-002) |
| AC-03 (AF-01) | SC-002 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo con saldo di 0,01 € | not-applicable | covered |
| AC-04 (AF-02) | SC-003 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Pagamento del saldo residuo derivante da acconto di 0,01 € | not-applicable | covered: la condizione di pagabilita e nel Given |
| AC-05 (EF-01) | SC-004 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Tentativo di attivare un saldo non pagabile | not-applicable | covered |
| AC-05 (EF-02) | SC-005 | src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature | Tentativo di attivare un saldo scaduto e non pagabile | not-applicable | covered: verifica comune; il codice `PAA_PAGAMENTO_SCADUTO` e l'esito proprio di EF-02 e non e esteso a EF-01 |

## Data and oracles
| Scenario id | Combination id or not-applicable | Data ids | Oracle ids | Applied values or unresolved ids |
| --- | --- | --- | --- | --- |
| SC-001 | C-001 | D-001 | O-001, O-002, O-003, O-004 | D-001 irrisolto (`__TODO_D001__`); O-003 non risolto; valori fissi dello UC: 1 cent |
| SC-002 | C-002 | D-001 | O-004, O-005, O-006 | D-001 irrisolto (`__TODO_D001__`); valori fissi dello UC: 0,01 €, 1 eurocent |
| SC-003 | C-003 | D-001 | O-004, O-007, O-008 | D-001 irrisolto (`__TODO_D001__`); valori fissi dello UC: `minAmount` = 1 eurocent, 0,01 € |
| SC-004 | C-004 | D-001 | O-009 | D-001 irrisolto (`__TODO_D001__`) |
| SC-005 | C-005 | D-001 | O-010, O-011 | D-001 irrisolto (`__TODO_D001__`); valore atteso: `PAA_PAGAMENTO_SCADUTO` |

## Questions
| Question id | Scenario id | Missing detail or conflict | State |
| --- | --- | --- | --- |
| Q-001 | tutti | Conferma umana diretta di identita, percorso run e assenza di fonti (confermati solo via orchestratore) | pending-approval |
| Q-002 | SC-001, SC-002, SC-003 | Proprieta dei «dati dell'avviso» (passo 9, AC-02) | open |
| Q-003 | SC-001, SC-002, SC-003 | Postcondizione troncata da «;» | open |
| Q-004 | SC-004 | EF-01: stato bloccante ed esiti oltre «non riuscita» | open |
| Q-005 | SC-005 | EF-02 termina con «;» | open |
| Q-006 | SC-004, SC-005 | EF al passo 8 vs passi 3-4; la ricerca precede l'attivazione negli EF | open |
| Q-007 | SC-002, SC-003 | Precondizione 3 (importo > 1 cent) vs AF-01/AF-02 | open |
| Q-008 | SC-003 | AF-02 (`minAmount`) vs AC-04: coerenza dei valori e pagabilita | open |
| Q-009 | SC-001, SC-002, SC-003 | Passo 1: parentesi aperta non chiusa | open |

## Checks
| Check | Method actually used | Result | Evidence |
| --- | --- | --- | --- |
| Identita, produttori, revisioni e stati dei report | Lettura dei file scritti (00-run, 01-context, 02-test-data) e confronto di frontmatter e riga Artifacts | Coerenti: context rev 1 incomplete, test-data rev 1 incomplete (inputs: context rev 1); registro rev 3 prima di questa scrittura | Percorsi registrati |
| Continuita alla ripresa | Verifica dell'inventario della run | Non applicabile: run directory esistente ma vuota, nessun report ne feature precedenti da riusare | Q-001 per la conferma umana diretta, solo pending-approval |
| Conformita al profilo Gherkin: nome file | Confronto manuale con la regex del profilo | `FEAT_004_OdP_Pagamento_saldo_residuo.feature` conforme (progressivo 004, suite `OdP`, slug iniziale maiuscolo); l'unicita del progressivo 004 si basa sull'indicazione dell'orchestratore e sull'elenco dei nomi file nella cartella (FEAT_001..003), senza leggerne il contenuto | Elenco nomi con glob |
| Conformita al profilo: tag | Ispezione manuale | `@integration` e `@odp_004_Pagamento_saldo_residuo` (3 parole <= 5) a livello feature; ogni scenario ha un tag di esecuzione (`@skip`), `@odp_004_NN` (01-05) e un tag di flusso | Feature |
| Conformita al profilo: indentazione e numero scenari | Ispezione manuale | Feature 0, Contesto/Scenario/commenti/tag 2, step 4; 5 definizioni <= 12; nessun Scenario Outline, quindi 5 casi espansi (non eseguiti) | Feature |
| Parole chiave italiane | `behave --lang-help it` tentato | NON VERIFICATO con il comando: `behave` non e installato nell'ambiente (CommandNotFound). Le parole chiave usate (`Funzionalità`, `Contesto`, `Scenario`, `Dato che`, `Quando`, `Allora`, `E`) coincidono con gli esempi in italiano di README e instructions Gherkin | Esito del comando |
| Stile: niente punti finali, cifre per i numeri, terza persona | Ispezione manuale | Conforme | Feature |
| Struttura semantica (Given genuine, Then senza azioni nascoste, cardinalita, indipendenza degli scenari, And/But coerenti) | Ispezione manuale | Conforme: ogni scenario stabilisce da se i propri prerequisiti; una ricerca e una attivazione in SC-001..SC-003; le precondizioni sono Given e non scenari; nessun host o URL negli step | Feature |
| Ogni AC e postcondizione ha almeno un Then | Ispezione manuale | AC-01..AC-05 e postcondizione in SC-001..SC-003 soddisfatti (vedi Coverage) | Coverage |
| Placeholder e commenti | Ispezione manuale | `__TODO_D001__` in ogni scenario, con commento dati irrisolti prima dei tag; nessuna cella vuota (nessun null intenzionale) | Feature, 02-test-data.md |
| Contesto operativo dal README | Lettura mirata delle sezioni Configurazione > Integration test, Suite disponibili > Integration, Convenzioni Gherkin e Linee guida per i tag | La suite `OdP` non e elencata: runner, configurazione e ambiente non documentati per questa suite (rilievo implementativo); `TARGET_ENV` ha default `uat` per le suite sotto `src/integration/` ma non e un requisito funzionale e non compare nella feature; il README non fornisce regole funzionali ne valori di test | README |
| Sintassi Gherkin con parser | Non eseguita | Nessun controllo da parser: l'analista non esegue comandi oltre a `behave --lang-help` | n/a |

## Engineer handoff
Bozza: non e un permesso a implementare ne a eseguire. Nessuna esecuzione, nessuna verifica di ambiente, nessun Python scritto. Tutti gli scenari sono `@skip` (scelta dell'analista per una bozza con placeholder e senza step implementati, da confermare) e portano il commento dei dati irrisolti. Gli step sono tutti nuovi (nessuno step esistente e stato letto o riusato): non c'e nulla da modificare in decoratori esistenti; il QA engineer deve implementare i testi sotto.

Step del Contesto (tutti gli scenari):
- `la PD contiene una DOWNPAYMENT`; `la rata acconto risulta pagata`; `l'EC mantiene la responsabilità della pagabilità del saldo`: precondizioni dello UC (come predisporle o osservarle: vedi report di traduzione).

SC-001 `@odp_004_01` (FP, positivo): Given saldo valorizzato, pagabile, > 1 cent; When richiesta delle opzioni dell'avviso con l'identificativo `"__TODO_D001__"` (parametro stringa); Then due verifiche sulla risposta di ricerca (acconto pagato; saldo con importo e stato pagabile); When richiesta di attivazione della rata saldo (stesso avviso del When precedente: il contesto va conservato nello scenario); Then risposta positiva di attivazione con i dati dell'avviso (proprieta non definite, Q-002) e postcondizione sulla stessa risposta.

SC-002 `@odp_004_02` (AF-01, positivo): Given saldo valorizzato e pagabile e acconto pari al totale dell'opzione meno 0,01 €; stessa richiesta di ricerca; Then saldo di 1 eurocent e pagabile; stessa richiesta di attivazione; Then risposta positiva (AC-03) e postcondizione.

SC-003 `@odp_004_03` (AF-02, positivo): Given saldo valorizzato e pagabile, `minAmount` pari a 1 eurocent, acconto di 0,01 €; stessa ricerca; Then saldo pari al totale meno 0,01 €; stessa attivazione; Then risposta positiva (AC-04) e postcondizione.

SC-004 `@odp_004_04` (EF-01, negativo): Given saldo non in stato pagabile; When `il Touchpoint richiede a pagoPA l'attivazione della rata saldo dell'avviso "__TODO_D001__"` (testo diverso dallo step di attivazione senza avviso degli SC-001..003, perche qui l'avviso e identificato nello stesso step: i due step vanno legati alla stessa logica); Then nessuna risposta di attivazione riuscita (AC-05).

SC-005 `@odp_004_05` (EF-02, negativo): come SC-004; Then nessuna risposta riuscita e il Touchpoint riceve l'errore `"PAA_PAGAMENTO_SCADUTO"` (parametro stringa).

Binding: nessun Scenario Outline, nessuna cella Examples vuota, nessuna conversione a `None` richiesta. Il token `__TODO_D001__` e un marcatore da sostituire, non un valore. Vedi `report_traduzione_uc-payopt-004.md` per i rilievi implementativi (chiamata di ricerca, `minAmount`, predisposizione degli stati, step documentale della precondizione 4, suite non documentata nel README) e le friction.

## Readiness
Feature `src/integration/OdP/features/FEAT_004_OdP_Pagamento_saldo_residuo.feature`: **bozza**. Motivi: (1) D-001 irrisolto in tutti e 5 gli scenari (`__TODO_D001__`, nessuna fonte dati, disponibilita `unknown-to-prepare`); (2) lacune funzionali non bloccanti aperte: proprieta dei «dati dell'avviso» (Q-002), postcondizione ed EF-02 troncate da «;» (Q-003, Q-005), stato bloccante ed esiti di EF-01 (Q-004), EF al passo 8 vs passi 3-4 (Q-006), precondizione 3 vs AF-01/AF-02 (Q-007), AF-02 vs AC-04 (Q-008), parentesi aperta al passo 1 (Q-009); (3) identita e fonti confermate solo via orchestratore (Q-001); (4) tag di esecuzione `@skip` da confermare. Copertura: 5 scenari su 5 casi dello UC; AC-02 e postcondizione parziali. Gli AF-01/AF-02 sono stati mantenuti scenari distinti (con tracciabilita) anche se cambiano solo valori rispetto all'FP: se il titolare dello UC li riclassifica come varianti dati dell'FP, diventeranno righe di un outline. Sintassi controllata solo per ispezione; non implica step Python, ambiente disponibile o test eseguiti. Rilievi implementativi e proposte non influenzano la readiness.
