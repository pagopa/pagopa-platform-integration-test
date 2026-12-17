---
schema: uc-workflow/v1
artifact: context
producer_skill: uc-scenario-context
task_id: "odp-uc-payopt-003"
uc_id: "UC-PAYOPT-003"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-003 - Attivare il pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-17T09:26:02+01:00"
inputs: []
---

# UC - Functional context

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | `src/integration/OdP/UC-PAYOPT-003 - Attivare il pagamento.md` | Intero UC (precondizioni, flusso principale, AF-01, AF-02, EF-01..EF-03, postcondizioni, AC-01..AC-06) | 2026-12-17 | Ambiente `unknown`; `uc_revision` `unknown` | provided | Richiesta orchestratore ACE `2026-12-17-uc-payopt-003-to-feature` (Q-003) |
| S-002 | Risposte umane del form riportate nella richiesta dell'orchestratore | «Dati dell'avviso da verificare» e «Esito atteso EF-02/EF-03» (entrambe vuote) | 2026-12-17 | Non applicabile | provided | Q-001, Q-002 del registro |

Nessuna documentazione funzionale e nessuna altra fonte sono state fornite o cercate: lo UC e le due risposte umane sono le sole fonti.

## Functional evidence
| Evidence id | Scenario id | UC element | Question | Supported detail | Source id and passage | State |
| --- | --- | --- | --- | --- | --- | --- |
| F-001 | SC-001 | Flusso principale passi 1 e 6 | Quale azione e quale esito osservabile ha il flusso principale? | Il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata acconto precedentemente valorizzata; pagoPA restituisce al Touchpoint una risposta positiva di attivazione contenente i dati dell'avviso da pagare | S-001, Flusso principale passi 1 e 6 | supported |
| F-002 | SC-001, SC-002, SC-003, SC-004, SC-005, SC-006 | Precondizioni 1 e 2 | Quali stati iniziali condividono tutti i flussi? | Il Touchpoint ha individuato la rata da pagare; la rata appartiene a un'opzione di pagamento | S-001, Precondizioni 1-2 | supported |
| F-003 | SC-001, SC-004, SC-005, SC-006 | Precondizione 3 e passo 1 | A quali flussi si applica la valorizzazione completata? | «Per una rata acconto, la valorizzazione e stata completata»: vale per la rata acconto del flusso principale (e delle EF ancorate al passo 3 del flusso principale); non per AF-01 (SINGLE, «senza valorizzazione dell'acconto») ne per AF-02 (INSTALLMENTS) | S-001, Precondizione 3; Flusso principale passo 1; AF-01; AF-02 | supported |
| F-004 | SC-002 | AF-01 | Come cambia il flusso per la soluzione unica? | Al passo 1 il Touchpoint richiede l'attivazione della rata SINGLE, senza valorizzazione dell'acconto; l'EC verifica pagabilita e restituisce i dati avviso; rientro al passo 6 | S-001, AF-01 | supported |
| F-005 | SC-003 | AF-02 | Come cambia il flusso per la rata ordinaria? | Al passo 1 il Touchpoint richiede l'attivazione di una rata INSTALLMENTS; l'EC verifica quella rata e restituisce i dati avviso; rientro al passo 6 | S-001, AF-02 | supported |
| F-006 | SC-004 | EF-01 | Qual e la reazione alla rata scaduta? | Al passo 3 l'EC restituisce `PAA_PAGAMENTO_SCADUTO`; pagoPA inoltra l'errore al Touchpoint, senza attivazione riuscita | S-001, EF-01; AC-04 | supported |
| F-007 | SC-005 | EF-02 | Qual e la reazione alla rata non pagabile? | Al passo 3 l'EC rileva lo stato bloccante; l'attivazione non viene completata. Esito verificabile solo come «nessuna risposta di attivazione riuscita» (AC-05, Q-002). Gli stati «bloccanti» non sono elencati | S-001, EF-02; AC-05; S-002 | supported |
| F-008 | SC-006 | EF-03 | Qual e la reazione all'opzione mutuamente esclusa? | Al passo 3 l'EC rileva che l'opzione e stata resa non pagabile dal pagamento di un'alternativa; l'attivazione non viene completata e non si restituisce una conferma positiva. Nessun codice o messaggio (Q-002) | S-001, EF-03; AC-06; S-002 | supported |
| F-009 | SC-001, SC-002, SC-003 | Postcondizione | Cosa vale dopo il successo? | Il Touchpoint ha ricevuto i dati necessari per procedere al pagamento. Il testo termina con «;» e i «dati necessari» non sono definiti (Q-004). Verificabile solo indirettamente attraverso i dati dell'avviso ricevuti | S-001, Postcondizioni | supported |
| F-010 | SC-001, SC-002, SC-003 | AC-01, AC-02, AC-03, passo 6 | Quali proprieta dei dati dell'avviso si verificano? | Solo la presenza dei dati dell'avviso nella risposta; nessuna proprieta o valore indicati. Copertura parziale delle proprieta; la provenienza «ricevuti dall'Ente Creditore» (passo 6) non e verificabile dal Touchpoint | S-002 (Q-001); S-001, AC-01..AC-03, passo 6 | unresolved |
| F-011 | SC-001, SC-002, SC-003, SC-004, SC-005, SC-006 | Passi 2-5 | Quali passi sono osservabili dal Touchpoint? | Inoltro all'EC, individuazione e verifica della rata, blocco della posizione sono controlli interni: non sono step, si osservano attraverso l'esito. Il blocco della posizione non e verificato (non osservabile) | S-001, Flusso principale passi 2-5 | supported |
| F-012 | SC-002 | AC-02 | Che cosa significa «senza una richiesta di valorizzazione acconto»? | La rata SINGLE viene attivata senza valorizzazione dell'acconto (AF-01); l'AC lo ribadisce sull'esito. Formulazione mantenuta come nello UC; come verificarla e un dubbio implementativo | S-001, AF-01; AC-02 | supported |

## Mapping
| Scenario id | UC step | Proposed action or check | Evidence ids | Reason for granularity |
| --- | --- | --- | --- | --- |
| SC-001 | Precondizioni 1-3 | Contesto condiviso: il Touchpoint ha individuato la rata; la rata appartiene a un'opzione di pagamento. Given di scenario: la valorizzazione della rata acconto e stata completata | F-002, F-003 | Precondizioni 1-2 comuni a ogni scenario (Contesto); la 3 vale solo per la rata acconto |
| SC-001 | Flusso principale passo 1 | When: il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata acconto (rata da reperire, D-001); la «primitiva di attivazione» non e nominata, dettaglio implementativo | F-001 | Un unico step funzionale: l'azione dell'attore |
| SC-001 | Passi 2-5 | Nessuno step: controlli interni | F-011 | Verificati attraverso l'esito |
| SC-001 | Passo 6, AC-01, postcondizione | Then: risposta positiva di attivazione; la risposta contiene i dati dell'avviso da pagare (solo presenza); il Touchpoint ha ricevuto i dati necessari per procedere al pagamento | F-001, F-009, F-010, O-001, O-002 | Tre verifiche distinte: esito, contenuto, postcondizione |
| SC-002 | Passo 1 (AF-01), rientro al passo 6 | When: il Touchpoint richiede l'attivazione della rata SINGLE (D-002), senza valorizzazione dell'acconto. Then: risposta positiva con i dati dell'avviso; l'attivazione avviene senza una richiesta di valorizzazione dell'acconto; postcondizione | F-004, F-009, F-010, F-012, O-003, O-004 | AF-01 sostituisce il passo 1 e rientra al passo 6; nessun Given per la valorizzazione |
| SC-003 | Passo 1 (AF-02), rientro al passo 6 | When: il Touchpoint richiede l'attivazione della rata INSTALLMENTS (D-003). Then: risposta positiva con i dati dell'avviso; postcondizione | F-005, F-009, F-010, O-005, O-006 | AF-02 sostituisce il passo 1 e rientra al passo 6; verifiche diverse da SC-002 (AC-02 e solo di AF-01) |
| SC-004 | Passo 3 (EF-01) | Given valorizzazione completata (flusso principale). When: richiesta di attivazione della rata acconto scaduta (D-004). Then: il Touchpoint riceve l'errore `PAA_PAGAMENTO_SCADUTO`; nessuna risposta di attivazione riuscita | F-003, F-006, O-007 | EF dal flusso principale fino al passo 3; il codice e parte dell'esito (AC-04) |
| SC-005 | Passo 3 (EF-02) | Given valorizzazione completata. When: richiesta di attivazione della rata acconto in stato non pagabile (D-005). Then: il Touchpoint non riceve una risposta di attivazione riuscita | F-003, F-007, O-008 | Esito generico, nessun codice (Q-002) |
| SC-006 | Passo 3 (EF-03) | Given valorizzazione completata. When: richiesta di attivazione della rata acconto di un'opzione resa non pagabile dal pagamento di un'alternativa (D-006). Then: il Touchpoint non riceve una risposta di attivazione riuscita | F-003, F-008, O-009 | Esito generico, nessun codice (Q-002); condizione diversa da EF-02: scenari separati |

## Oracles
| Oracle id | Scenario id | AC or postcondition | Property and expected value | Timing semantics | Evidence ids | State |
| --- | --- | --- | --- | --- | --- | --- |
| O-001 | SC-001 | AC-01 (FP) | Il Touchpoint riceve una risposta positiva di attivazione con i dati dell'avviso; verificata solo la presenza dei dati (Q-001) | not-applicable | F-001, F-010 | supported |
| O-002 | SC-001 | Postcondizione | Il Touchpoint ha ricevuto i dati necessari per procedere al pagamento (testo dello UC; contenuto non definito, Q-004) | not-applicable | F-009 | supported |
| O-003 | SC-002 | AC-02 (AF-01) | Risposta positiva (rientro al passo 6) con i dati dell'avviso, senza una richiesta di valorizzazione acconto; verificata solo la presenza dei dati (Q-001) | not-applicable | F-004, F-010, F-012 | supported |
| O-004 | SC-002 | Postcondizione | Come O-002 | not-applicable | F-009 | supported |
| O-005 | SC-003 | AC-03 (AF-02) | Risposta positiva (rientro al passo 6) con i dati dell'avviso; verificata solo la presenza dei dati (Q-001) | not-applicable | F-005, F-010 | supported |
| O-006 | SC-003 | Postcondizione | Come O-002 | not-applicable | F-009 | supported |
| O-007 | SC-004 | AC-04 (EF-01) | Il Touchpoint riceve l'errore `PAA_PAGAMENTO_SCADUTO` (codice parte dell'esito per lo UC); nessuna attivazione riuscita (EF-01) | not-applicable | F-006 | supported |
| O-008 | SC-005 | AC-05 (EF-02) | Il Touchpoint non riceve una risposta di attivazione riuscita; nessun codice o messaggio (Q-002) | not-applicable | F-007 | supported |
| O-009 | SC-006 | AC-06 (EF-03) | Il Touchpoint non riceve una risposta di attivazione riuscita (nessuna conferma positiva); nessun codice o messaggio (Q-002) | not-applicable | F-008 | supported |

## Data requirements
| Data id | Scenario id | Parameter and meaning | Constraints and relationships | Required entity state | Evidence ids |
| --- | --- | --- | --- | --- | --- |
| D-001 | SC-001 | Rata da attivare (identificazione della rata individuata dal Touchpoint) | Rata acconto; appartiene a un'opzione di pagamento; distinta dalle rate degli altri requisiti | Pagabile e valorizzata (valorizzazione completata) | F-001, F-002, F-003 |
| D-002 | SC-002 | Rata da attivare | Rata di tipo SINGLE; appartiene a un'opzione di pagamento | Pagabile; senza valorizzazione dell'acconto | F-002, F-004 |
| D-003 | SC-003 | Rata da attivare | Rata di tipo INSTALLMENTS; appartiene a un'opzione di pagamento | Pagabile | F-002, F-005 |
| D-004 | SC-004 | Rata da attivare | Rata acconto con valorizzazione completata; appartiene a un'opzione di pagamento | Scaduta, non pagabile: l'EC risponde `PAA_PAGAMENTO_SCADUTO` | F-002, F-003, F-006 |
| D-005 | SC-005 | Rata da attivare | Rata acconto con valorizzazione completata; appartiene a un'opzione di pagamento | In stato non pagabile («stato bloccante»); gli stati specifici non sono indicati dallo UC | F-002, F-003, F-007 |
| D-006 | SC-006 | Rata da attivare | Rata acconto con valorizzazione completata, di un'opzione con alternative mutuamente escluse | Opzione resa non pagabile dal pagamento di un'alternativa | F-002, F-003, F-008 |

I D distinti riflettono vincoli di stato diversi per lo stesso ruolo (rata da attivare); le rate dei sei casi sono indipendenti.
Valori fissi dello UC (`SINGLE`, `INSTALLMENTS`, `PAA_PAGAMENTO_SCADUTO`) non sono D: restano letterali.

## Questions
| Question id | Scenario id | Missing detail or conflict | Human decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | SC-001, SC-002, SC-003 | Proprieta dei dati dell'avviso da verificare | Risposta umana vuota: verifica della sola presenza; copertura parziale (F-010) | answered |
| Q-002 | SC-005, SC-006 | Esito atteso di EF-02/EF-03 | Risposta umana vuota: solo attivazione non riuscita (AC-05, AC-06) | answered |
| Q-004 | SC-001, SC-002, SC-003 | Postcondizione troncata («;») e «dati necessari» non definiti | Nessuna risposta; non bloccante, si verifica solo quanto dichiarato | open |
| Q-005 | SC-004, SC-005, SC-006 | Tipo di rata a cui si applicano EF-01..EF-03 (gli AC non lo indicano) | Nessuna risposta; non bloccante, EF scritte sul flusso principale (rata acconto) | open |

## Readiness
Stato `incomplete`: copertura funzionale parziale esplicita, nessun conflitto tra UC e fonti (non esistono altre fonti).

Supportato: tutti i sei casi SC-001..SC-006 con azione e oracle ricavati dallo UC; AC-01..AC-06, AF-01, AF-02, EF-01..EF-03 e postcondizione coperti. Copertura parziale: proprieta dei dati dell'avviso (solo presenza, Q-001/F-010), postcondizione solo indiretta (Q-004), esiti generici EF-02/EF-03 (Q-002). Nessun blocco: le questioni aperte Q-004 e Q-005 non impediscono la bozza. I dati in ingresso (D-001..D-006) passano a uc-test-data. Nessuna esecuzione o verifica sull'ambiente e stata svolta.

Rilievo implementativo: Flusso principale passo 1 - la «primitiva di attivazione prevista dal flusso di pagamento pagoPA» non e nominata; fonte nessuna; proposta: l'implementazione individua la primitiva e i suoi parametri, lo step resta con parole funzionali.
Rilievo implementativo: Precondizioni 1-3 - come individuare la rata, verificarne l'appartenenza a un'opzione e stabilire la valorizzazione completata; fonte nessuna; proposta: preparazione o osservazione a cura dell'implementazione.
Rilievo implementativo: EF-01, EF-02, EF-03 - come ottenere una rata scaduta, in stato non pagabile o di un'opzione resa non pagabile da un'alternativa pagata; fonte nessuna; proposta: definire in fase implementativa come predisporre o indurre lo stato.
Rilievo implementativo: Passi 2-5 e AC-02 - inoltro all'EC, verifica, blocco della posizione e provenienza dei dati avviso (passo 6) sono interni o non osservabili dal Touchpoint; l'assenza di una richiesta di valorizzazione (AC-02) va osservata in modo definito dall'implementazione; fonte nessuna; proposta: non verificati o verificati solo indirettamente.
Rilievo implementativo: Attore secondario GPD «quando applicabile» - nessun passo o AC lo riguarda; fonte nessuna; proposta: nessuno step, da chiarire in fase implementativa se serve.
Rilievo implementativo: Tipo di suite `OdP` - la suite non compare nella tabella Integration del README ne risultano configurazioni dedicate documentate; fonte `README.md` sezioni «Integration test» e «Suite disponibili»; proposta: chi implementa verifichi configurazione ed esecuzione.
Rilievo implementativo: Attore principale dello UC - indicato «pagoPA», ma il flusso e avviato dal Touchpoint; fonte S-001; proposta: friction per chi mantiene lo UC; gli step usano il Touchpoint come soggetto dell'azione.
Rilievo implementativo: Precondizione 3 - formulata in modo condizionato («per una rata acconto») invece che riferita al solo flusso principale; fonte S-001; proposta: friction per chi mantiene lo UC; mappata solo sul flusso principale e sulle EF ancorate ad esso.
Proposta di scenario: Nessuna (nessuna documentazione funzionale fornita).
