---
schema: uc-workflow/v1
artifact: feature-report
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-002"
uc_id: "UC-PAYOPT-002"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-16T15:20:00+01:00"
inputs:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/01-context.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/02-test-data.md"
    revision: 1
---

# UC - Feature report

## Feature outputs
| Root-relative feature path | Producer skill | Write result |
| --- | --- | --- |
| src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | uc-to-feature | written |

## Mapping
| Scenario id | UC steps | Resulting Gherkin steps | Evidence ids | Granularity rationale |
| --- | --- | --- | --- | --- |
| SC-001 | Precondizioni 1-4; passi 1, 7, 8 | Scenario `@odp_002_01` (outline, riga 1): quattro Given per le precondizioni piu un Given sui limiti ammessi; un When per la richiesta; Then/And per risposta, acconto, saldo e postcondizione | F-001, F-002, F-014, F-016 | Un'operazione sotto test, un When. I passi 2-6 sono interni e osservati tramite l'esito, senza step dedicati. Gli AC compatibili (AC-01, AC-02, postcondizione) sono Then/And dello stesso scenario |
| SC-002 | AF-01; passi 1, 5, 7, 8 | Scenario `@odp_002_01`, riga 2 dell'outline: `minAmount` 1 e importo scelto 1 | F-003 | AF-01 cambia solo i valori (stesso percorso e stesse verifiche del FP): variante dati, riga dell'outline; tracciabilita conservata qui e in Coverage. Deviazione dalla lettura predefinita "AF = scenario distinto", prevista dalla skill per le AF solo-valori |
| SC-003 | AF-02; passi 1, 5, 7, 8 | Scenario `@odp_002_02`: limite massimo come relazione (totale - 1 eurocent), importo scelto pari al massimo, Then aggiuntivo "saldo di 1 eurocent" | F-004 | Variante dati con verifica aggiuntiva (AC-04): non e riga dell'outline di SC-001/002, che condivide un solo insieme di verifiche. Deviazione motivata dalla regola "verifiche diverse o aggiuntive = scenario separato" |
| SC-004 | Passo 5; EF-01 | Scenario `@odp_002_03`: Given con importo scelto inferiore al minimo; stesso When; Then errore HTTP 422 e valorizzazione non completata | F-005 | L'anomalia e introdotta al passo 5; il flusso termina li |
| SC-005 | Passo 5; EF-02 | Scenario `@odp_002_04`: importo scelto superiore al massimo; Then errore HTTP 422 | F-006 | Come SC-004; la verifica "non si completa" e dichiarata solo da EF-01 e non e estesa a EF-02 |
| SC-006 | Passo 4; EF-03 | Scenario `@odp_002_05`: Given "la PD indicata non esiste" e importo scelto; Then errore HTTP 404 | F-007, F-016 | EF-03 nega la precondizione 1; le precondizioni 2 e 3 presuppongono la PD e non vengono affermate |
| SC-007 | Passo 4; EF-04 | Scenario `@odp_002_06`: Given con pagatore diverso dal debitore; Then errore HTTP 403 | F-008, F-016 | EF-04 nega la precondizione 3, che e specifica del FP/AF |
| SC-008 | Passo 4; EF-05 | Scenario `@odp_002_07`: Given con NAV non associato all'acconto; Then errore HTTP 422 | F-009 | L'anomalia e introdotta al passo 4 |
| SC-009 | Passo 4; EF-06 | Nessuno scenario | F-010 | Esito previsto e stati non validi non definiti (Q-001 "non presente"): non si inventano Given/Then |
| SC-010 | Passo 2; EF-07 | Scenario `@odp_002_08`: la concorrenza e nel When; Then errore `ODP_DOWNPAYMENT_IN_CORSO` e nessuna seconda valorizzazione riuscita | F-011 | La concorrenza e parte del trigger (una richiesta mentre un'altra e in corso), non uno stato iniziale |
| SC-011 | Passo 2; EF-08 | Scenario `@odp_002_09`, riga 1 dell'outline: token scaduto, `ODP_TOKEN_SCADUTO` | F-012 | Stessa struttura e stesse verifiche di SC-012 (cambiano condizione del token e codice): righe dello stesso outline |
| SC-012 | Passo 2; EF-09 | Scenario `@odp_002_09`, riga 2 dell'outline: token privo di autorizzazione, `ODP_TOKEN_NON_AUTORIZZATO` | F-013 | Come SC-011 |

Contesto operativo (README, sezioni "Configurazione > Integration test" e "Suite disponibili > Integration"): le suite `src/integration/` usano `config.yaml`, `commondata.yaml` e `config/.secrets.yaml`, con `TARGET_ENV` che per default e `uat`; la tabella delle suite integration elenca solo `wisp`, `fdr` ed `ebollo`, non `OdP`. Nessun hostname o ambiente e fissato negli step. Nessun Background: le precondizioni non sono comuni a tutti gli scenari (EF-03 nega la 1, EF-04 la 3).

## Coverage
| UC element | Scenario id | Feature path | Scenario title | Examples row or not-applicable | Coverage and reason |
| --- | --- | --- | --- | --- | --- |
| Flusso principale (passi 1-8) | SC-001 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo ammesso | riga 1 | covered: passi 2-6 osservati tramite l'esito |
| Precondizioni 1-4 | SC-001, SC-002, SC-003, SC-004, SC-005, SC-007, SC-008, SC-010, SC-011, SC-012 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Tutti gli scenari tranne EF-03 | not-applicable | covered come Given; come prepararle e implementativo. EF-03 nega la 1 e EF-04 la 3 come propria anomalia |
| AF-01 | SC-002 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo ammesso | riga 2 | covered come variante dati del FP (AF solo-valori), `maxAmount` irrisolto (D-003) |
| AF-02 | SC-003 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo pari al massimo ammesso | not-applicable | covered come variante dati con verifica aggiuntiva; `maxAmount` irrisolto (D-003) |
| EF-01 | SC-004 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Importo di acconto inferiore al minimo ammesso | not-applicable | covered |
| EF-02 | SC-005 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Importo di acconto superiore al massimo ammesso | not-applicable | covered |
| EF-03 | SC-006 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta per una PD inesistente | not-applicable | covered |
| EF-04 | SC-007 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con pagatore diverso dal debitore | not-applicable | covered |
| EF-05 | SC-008 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con un NAV non associato all'acconto | not-applicable | covered |
| EF-06 | SC-009 | Nessuno | Nessuno scenario | not-applicable | uncovered: esito previsto non definito dallo UC ("restituisce l'esito previsto;") e risposta umana "non presente" (Q-001); nessun AC; funzionale-aperto, non inventato |
| EF-07 | SC-010 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta mentre è in corso una valorizzazione concorrente | not-applicable | covered; status HTTP non definito (Q-003), verificato solo il codice `ODP_*` |
| EF-08 | SC-011 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con un token non valido | riga 1 | covered; status HTTP non definito (Q-003) |
| EF-09 | SC-012 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con un token non valido | riga 2 | covered; status HTTP non definito (Q-003) |
| Postcondizione | SC-001, SC-002, SC-003 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo ammesso; Valorizzazione dell'acconto con importo pari al massimo ammesso | righe 1 e 2 (SC-001, SC-002) | partial: verificata solo la parte dichiarata e solo tramite la risposta (stato persistito non osservabile con un'interfaccia nominata dallo UC); seguito della frase troncata non noto (Q-002) |
| AC-01 (FP) | SC-001, SC-002, SC-003 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo ammesso; Valorizzazione dell'acconto con importo pari al massimo ammesso | righe 1 e 2 | covered (varianti dati AF-01/AF-02 incluse); valori irrisolti |
| AC-02 (FP) | SC-001, SC-002, SC-003 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo ammesso; Valorizzazione dell'acconto con importo pari al massimo ammesso | righe 1 e 2 | covered; valori irrisolti |
| AC-03 (AF-01) | SC-002 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo ammesso | riga 2 | covered: accettazione = risposta con l'opzione valorizzata; `maxAmount` irrisolto |
| AC-04 (AF-02) | SC-003 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione dell'acconto con importo pari al massimo ammesso | not-applicable | covered; D-003 irrisolto |
| AC-05 (EF-01) | SC-004 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Importo di acconto inferiore al minimo ammesso | not-applicable | covered; D-002, D-004 irrisolti |
| AC-06 (EF-02) | SC-005 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Importo di acconto superiore al massimo ammesso | not-applicable | covered; D-003, D-004 irrisolti |
| AC-07 (EF-05) | SC-008 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con un NAV non associato all'acconto | not-applicable | covered |
| AC-08 (EF-04) | SC-007 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con pagatore diverso dal debitore | not-applicable | covered |
| AC-09 (EF-03) | SC-006 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta per una PD inesistente | not-applicable | covered |
| AC-10 (EF-07) | SC-010 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta mentre è in corso una valorizzazione concorrente | not-applicable | covered |
| AC-11 (EF-08) | SC-011 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con un token non valido | riga 1 | covered |
| AC-12 (EF-09) | SC-012 | src/integration/OdP/features/FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature | Valorizzazione richiesta con un token non valido | riga 2 | covered |

## Data and oracles
| Scenario id | Combination id or not-applicable | Data ids | Oracle ids | Applied values or unresolved ids |
| --- | --- | --- | --- | --- |
| SC-001 | C-001 | D-001, D-002, D-003, D-004 | O-001, O-002, O-005 | `__TODO_D002__`, `__TODO_D003__`, `__TODO_D004__` (riga 1); entita D-001 da predisporre |
| SC-002 | C-002 | D-001, D-002, D-003, D-004 | O-001, O-002, O-003, O-005 | D-002 = `1`, D-004 = `1` (da UC, idoneita non verificata); `__TODO_D003__` (riga 2); entita D-001 da predisporre |
| SC-003 | C-003 | D-001, D-003 | O-001, O-002, O-004, O-005 | `__TODO_D003__`; entita D-001 con `maxAmount` = totale - 1 da predisporre |
| SC-004 | C-004 | D-001, D-002, D-004 | O-006 | `__TODO_D002__`, `__TODO_D004__`; entita D-001 da predisporre |
| SC-005 | C-005 | D-001, D-003, D-004 | O-007 | `__TODO_D003__`, `__TODO_D004__`; entita D-001 da predisporre |
| SC-006 | not-applicable | Nessuno | O-008 | Nessun dato allocato (PD inesistente: implementativo) |
| SC-007 | C-006 | D-005 | O-009 | Entita D-005 da predisporre (nessun token) |
| SC-008 | C-007 | D-001, D-006 | O-010 | Entita D-001 e NAV D-006 da predisporre (nessun token) |
| SC-009 | not-applicable | Nessuno | O-011 | Nessuno scenario; oracolo irrisolto |
| SC-010 | C-008 | D-001 | O-012 | Entita D-001 da predisporre (nessun token) |
| SC-011 | C-009 | D-001 | O-013 | Entita D-001 da predisporre (nessun token) |
| SC-012 | C-010 | D-001 | O-014 | Entita D-001 da predisporre (nessun token) |

## Questions
| Question id | Scenario id | Missing detail or conflict | State |
| --- | --- | --- | --- |
| Q-001 | SC-009 | EF-06: esito previsto e stati non validi non definiti; risposta umana "non presente" | answered (copertura mancante) |
| Q-002 | SC-001, SC-002, SC-003 | Postcondizione troncata: esiste un seguito? | open |
| Q-003 | SC-010, SC-011, SC-012 | Status HTTP di EF-07/08/09 non definiti; nessuno fornito, verificati solo i codici `ODP_*` | answered |

## Checks
| Check | Method actually used | Result | Evidence |
| --- | --- | --- | --- |
| Identita e revisioni dei report a monte | Lettura dei due file ai percorsi del registro prima dell'assemblaggio | pass | `01-context.md` rev 1 `incomplete`, `02-test-data.md` rev 1 `incomplete`; task, UC, run, ambiente coincidenti |
| Convenzioni Gherkin e profilo | Lettura di `gherkin.instructions.md` e `gherkin.profile.yaml` e confronto statico con il file | pass | Nome file e tag feature/scenario conformi alle regex; lingua `it`; indentazione 0/2/4/4/6/2; un `@skip`, un ID e un tag di flusso per scenario; 9 definizioni <= 12; 11 casi espansi (non eseguiti) |
| Parole chiave italiane | `behave --lang-help it` tentato | not-run | Comando non riconosciuto nell'ambiente (`behave` non installato nel PATH): usate le keyword delle instructions (`Funzionalità`, `Schema dello scenario`, `Esempi`, `Dato che`, `Quando`, `Allora`, `E`) |
| Sintassi e parametri degli outline | Lettura statica | pass | Colonne e `<parametri>` coincidenti in entrambi gli outline; nessuna cella vuota (nessun null ADR-44); nessun parser eseguito |
| Segnaposto e commenti | Lettura statica | pass | Commento prima dei tag per gli scenari 01-04; nessun segnaposto negli altri; token D-002/003/004 coerenti con `02-test-data.md` |
| Fonti escluse | Verifica del processo | pass | Nessuna feature, step o file di run esistenti (UC-PAYOPT-001, FEAT_001) letti come fonte; di FEAT_001 e noto solo il nome del file, per l'allocazione del progressivo |
| Allocazione progressivo 002 | Indicazione umana + elenco dei nomi file nella cartella | partial | `FEAT_001` esiste; 002 indicato dalla richiesta; non verificate allocazioni concorrenti per UC-PAYOPT-003/004 |
| Copertura | Confronto con SC-001..SC-012 e gli AC | pass | Ogni AC-01..AC-12, AF e EF compare in Coverage; EF-06 come `uncovered` con motivo; postcondizione `partial` |
| Esecuzione dei test | Non eseguita | not-run | L'analista non esegue test ne parser |

## Engineer handoff
Bozza: non e un permesso di implementare ne di eseguire. Tutti gli scenari sono `@skip` (decisione provvisoria dell'analista, vedi FND-010).

Scenari:
- `@odp_002_01` (positivo, outline, 2 casi): FP e AF-01 come varianti dati. Il Touchpoint richiede la valorizzazione della rata acconto con l'importo scelto; pagoPA restituisce l'opzione valorizzata con acconto = importo scelto, saldo = totale - acconto e DOWNPAYMENT valorizzata. Parametri dell'outline: `importo minimo`, `importo massimo`, `importo scelto`, in eurocent; riga 1 con token `__TODO_D002__`, `__TODO_D003__`, `__TODO_D004__` (da sostituire), riga 2 con `1`, `__TODO_D003__`, `1`. Nessuna cella vuota.
- `@odp_002_02` (positivo): AF-02; `maxAmount` = totale - 1 eurocent (token `__TODO_D003__`), importo scelto = massimo, verifica aggiuntiva saldo di 1 eurocent.
- `@odp_002_03`, `@odp_002_04` (negativi): importo sotto il minimo / sopra il massimo, HTTP 422 inoltrato; solo il primo verifica anche "la valorizzazione non si completa".
- `@odp_002_05`, `@odp_002_06`, `@odp_002_07` (negativi): PD inesistente (404), pagatore diverso dal debitore (403), NAV non associato (422).
- `@odp_002_08` (negativo): richiesta concorrente, errore `ODP_DOWNPAYMENT_IN_CORSO`, nessuna seconda valorizzazione riuscita; il When include la concorrenza.
- `@odp_002_09` (negativo, outline, 2 casi): token scaduto / privo di autorizzazione, con codice errore `ODP_TOKEN_SCADUTO` / `ODP_TOKEN_NON_AUTORIZZATO`; solo i codici sono verificati.

Binding: gli step sono nuovi (nessuna modifica a testi esistenti). Attenzione ai parametri tra virgolette (`"<importo minimo>"` ecc.) e al passaggio degli step con e senza importo (`il Touchpoint dispone dell'importo scelto` / `... di "X" eurocent`). I rilievi implementativi, i dati e le friction sono in `report_traduzione_uc-payopt-002.md`.

## Readiness
`bozza`. Motivi: (1) EF-06 non coperta (esito non definito, risposta umana "non presente", Q-001); (2) postcondizione parziale e troncata (Q-002); (3) dati irrisolti: token `__TODO_D002__`, `__TODO_D003__`, `__TODO_D004__` negli scenari 01-04 e stati di entita D-001, D-005, D-006 da reperire/predisporre senza token (nessuna fonte dati); (4) tag di esecuzione `@skip` da confermare. La sintassi controllata staticamente non implica step Python, ambiente disponibile o test eseguiti.
