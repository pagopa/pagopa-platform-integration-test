---
schema: uc-workflow/v1
artifact: context
producer_skill: uc-scenario-context
task_id: "odp-uc-payopt-004"
uc_id: "UC-PAYOPT-004"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-004 - Gestire il pagamento del saldo residuo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-17T09:41:58+01:00"
inputs: []
---

# UC - Functional context

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | `src/integration/OdP/UC-PAYOPT-004 - Gestire il pagamento del saldo residuo.md` | Intero documento: Precondizioni, Flusso principale, AF-01, AF-02, EF-01, EF-02, Postcondizioni, AC-01..AC-05 | 2026-12-17 | environment unknown; `uc_revision` unknown | provided | UC indicato dall'orchestratore nella richiesta 2026-12-17-uc-payopt-004-to-feature; nessuna conferma umana diretta (Q-001) |

Nessuna altra fonte funzionale: documentazione funzionale dichiarata «NESSUNA» dall'orchestratore. Nessuna fonte esterna e stata cercata, letta o inferita; il README e le instructions Gherkin sono stati consultati solo per il contesto operativo e le convenzioni (vedi `03-feature-report.md`, Checks) e non sono evidenza funzionale. Feature e step definition esistenti della suite `OdP` (incluse FEAT_001/002/003 e le run precedenti) non sono state lette ne usate come fonte.

## Functional evidence
| Evidence id | Scenario id | UC element | Question | Supported detail | Source id and passage | State |
| --- | --- | --- | --- | --- | --- | --- |
| F-001 | SC-001, SC-002, SC-003 | FP passi 1-5 | Quali azioni e quali risposte osservabili ha la ricerca? | Il Touchpoint richiede a pagoPA le opzioni associate all'avviso (passo 1); pagoPA inoltra all'EC/GPD (2); l'EC/GPD recupera DOWNPAYMENT, stato PAID dell'acconto e importo/stato corrente del saldo (3) e restituisce a pagoPA l'opzione aggiornata con acconto pagato e saldo valorizzato e pagabile (4); pagoPA restituisce le opzioni al Touchpoint (5). Osservabile dal Touchpoint: la risposta del passo 5. I passi 2-4 sono interazioni interne tra sistemi | S-001, Flusso principale 1-5 | supported |
| F-002 | SC-001, SC-002, SC-003 | FP passi 6-9 | Quali azioni e quali risposte osservabili ha l'attivazione? | Il Touchpoint richiede a pagoPA l'attivazione della rata saldo (6); pagoPA inoltra all'EC (7); l'EC verifica che il saldo sia pagabile e conferma la disponibilita con i dati dell'avviso (8); pagoPA restituisce i dati dell'avviso al Touchpoint (9). Osservabile dal Touchpoint: la risposta del passo 9. Il passo 8 e una verifica interna, osservata attraverso l'esito | S-001, Flusso principale 6-9 | supported |
| F-003 | SC-001..SC-005 | Precondizioni 1, 2, 4 | Quali stati iniziali sono comuni a tutti gli scenari? | La PD contiene una DOWNPAYMENT; la rata acconto risulta pagata; l'EC mantiene la responsabilita della pagabilita del saldo. La precondizione 4 non e uno stato osservabile di un'entita di business (e una responsabilita dell'EC); resta come Given per non eliminare una precondizione esplicita | S-001, Precondizioni 1, 2, 4 | supported |
| F-004 | SC-001 | Precondizione 3 (FP) | Quale stato ha la rata saldo nel flusso principale? | La rata saldo e valorizzata, in stato pagabile, con importo maggiore di 1 cent | S-001, Precondizione 3 | supported |
| F-005 | SC-002 | AF-01 | Cosa sostituisce e dove rientra? | Al passo 3 l'acconto gia pagato e pari al totale dell'opzione meno 0,01 €; l'EC/GPD restituisce saldo di 1 eurocent e pagabile; rientro al passo 5, quindi proseguono i passi 6-9 del flusso principale. AF-01 cambia solo i valori rispetto al flusso principale (stessi passi, stesso esito positivo): classificazione come variante dati, vedi Readiness | S-001, AF-01 | supported |
| F-006 | SC-003 | AF-02 | Cosa sostituisce e dove rientra? | Al passo 3 con `minAmount` = 1 eurocent e acconto pagato di 0,01 €, l'EC/GPD restituisce saldo pari al totale dell'opzione meno 0,01 €; rientro al passo 5, quindi proseguono i passi 6-9. AF-02 non dice che il saldo e pagabile (lo dice AC-04: «quando il saldo e pagabile»). Come AF-01 cambia solo i valori | S-001, AF-02, AC-04 | supported |
| F-007 | SC-004 | EF-01 | Quale reazione e osservabile? | Al passo 8 l'EC rileva lo stato bloccante e non conferma l'attivazione; pagoPA non restituisce una risposta di attivazione riuscita. Non sono definiti quale sia lo stato bloccante ne cosa riceva il Touchpoint oltre a «non riuscita» | S-001, EF-01, AC-05 | supported |
| F-008 | SC-005 | EF-02 | Quale reazione e osservabile? | Al passo 8 l'EC restituisce l'errore previsto `PAA_PAGAMENTO_SCADUTO`, che pagoPA inoltra al Touchpoint. Il testo dell'EF termina con «;»: eventuale seguito non noto | S-001, EF-02 | supported |
| F-009 | SC-001, SC-002, SC-003 | Postcondizione | Cosa si verifica a fine flusso positivo? | Il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo. Osservabile indirettamente attraverso la risposta di attivazione del passo 9. L'elenco termina con «;»: eventuali altre postcondizioni non note | S-001, Postcondizioni | supported |
| F-010 | SC-001..SC-005 | AC-01..AC-05 | A quali flussi si riferiscono gli AC? | Riferimenti verbali risolti secondo ac-flow-references.md: AC-01 e AC-02 -> FP; AC-03 -> AF-01; AC-04 -> AF-02; AC-05 -> EF-01 ed EF-02 (due bersagli espliciti: la verifica si applica a entrambi, ciascuno con il proprio esito proprio) | S-001, Acceptance Criteria | supported |
| F-011 | SC-001, SC-002, SC-003 | AC-02, passo 9, postcondizione | Quali proprieta dei «dati dell'avviso» si verificano? | Non determinabile: lo UC parla di «dati dell'avviso» senza elencare proprieta, valori o fonte | S-001, AC-02, passo 9 | unresolved |
| F-012 | SC-004, SC-005 | EF-01, EF-02, passi 3-4, passo 8 | Come risulta non pagabile il saldo al passo 8 se i passi 3-4 lo restituiscono pagabile? La ricerca precede l'attivazione anche negli EF? | Non determinabile dallo UC | S-001, Flusso principale 3-4 e 8, EF-01, EF-02 | unresolved |
| F-013 | SC-002, SC-003 | Precondizione 3, AF-01, AF-02 | La precondizione «importo maggiore di 1 cent» vale anche in AF-01/AF-02? | Con AF-01 il saldo e di 1 eurocent: la clausola dell'importo non puo valere in AF-01. Si legge la precondizione 3 come specifica del flusso principale; le clausole «valorizzata ed e pagabile» restano. Lettura non confermata | S-001, Precondizione 3, AF-01 | unresolved |

## Mapping
| Scenario id | UC step | Proposed action or check | Evidence ids | Reason for granularity |
| --- | --- | --- | --- | --- |
| SC-001 | Precondizioni 1, 2, 4 | Given (Contesto): la PD contiene una DOWNPAYMENT; la rata acconto risulta pagata; l'EC mantiene la responsabilita della pagabilita del saldo | F-003 | Precondizioni comuni a tutti gli scenari; l'identita dell'avviso non e nel Contesto perche varia per scenario (D-001) |
| SC-001 | Precondizione 3 | Given: la rata saldo e valorizzata, in stato pagabile e di importo maggiore di 1 cent | F-004 | Specifica del flusso principale; non e Given in AF e EF, dove lo stato differisce |
| SC-001 | FP passo 1 (e 2-4 interni) | When: il Touchpoint richiede a pagoPA le opzioni associate all'avviso (D-001) | F-001 | I passi 2-4 sono interazioni interne, osservate tramite la risposta; il nome dell'operazione tecnica `searchPaymentOptions` non e nella feature (rilievo implementativo) |
| SC-001 | FP passo 5 | Then (osservazione intermedia): la risposta riporta la rata acconto in stato pagato; e riporta la rata saldo con importo e stato pagabile | F-001, O-001 | AC-01 (FP) prescrive la verifica della risposta di ricerca prima di proseguire; la continuita ricerca -> attivazione appartiene al requisito perche AC-01 e AC-02 sono entrambi FP |
| SC-001 | FP passo 6 (e 7-8 interni) | When: il Touchpoint richiede a pagoPA l'attivazione della rata saldo | F-002 | Una sola ricerca e una sola attivazione: cardinalita dello UC preservata, nessuna sequenza ripetuta |
| SC-001 | FP passo 9, postcondizione, AC-02 | Then: il Touchpoint riceve una risposta positiva di attivazione con i dati dell'avviso; il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo | F-002, F-009, F-011, O-002, O-003, O-004 | Compatibili e verificabili sulla stessa risposta; Coverage conserva AC-02 e postcondizione separati |
| SC-002 | Precondizioni 1, 2, 4; precondizione 3 (senza clausola dell'importo) | Given (Contesto): come SC-001; Given: la rata saldo e valorizzata e in stato pagabile | F-003, F-013 | L'importo > 1 cent non vale in AF-01 (saldo 1 eurocent) |
| SC-002 | AF-01 (passo 3) | Given: l'acconto pagato e pari al totale dell'opzione meno 0,01 € | F-005 | Condizione dello stato dell'acconto prima del flusso |
| SC-002 | FP passo 1; AF-01 passo 3-4 sostituiti; passo 5 | When: richiesta opzioni dell'avviso (D-001); Then: la risposta riporta la rata saldo con importo di 1 eurocent e stato pagabile | F-001, F-005, O-005 | Esito specifico dell'AF osservabile al passo 5 (rientro) |
| SC-002 | FP passi 6-9, postcondizione, AC-03 | When: richiesta di attivazione della rata saldo; Then: il Touchpoint riceve una risposta positiva di attivazione; il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo | F-002, F-009, O-004, O-006 | Esito finale dopo il rientro; AC-02 e scoped FP e non si estende a AF-01 come AC separato: la verifica dei «dati dell'avviso» (F-011) non e ripetuta, resta la postcondizione |
| SC-003 | Precondizioni 1, 2, 4; precondizione 3 (senza clausola dell'importo) | Given (Contesto): come SC-001; Given: la rata saldo e valorizzata e in stato pagabile | F-003, F-006, F-013 | AC-04 condiziona l'esito positivo alla pagabilita del saldo |
| SC-003 | AF-02 (passo 3) | Given: l'opzione ha `minAmount` pari a 1 eurocent; l'acconto pagato e di 0,01 € | F-006 | `minAmount` mantenuto alla lettera: definisce la condizione dell'AF; il suo significato non e documentato (Q-008) |
| SC-003 | FP passo 1; AF-02 passo 3-4 sostituiti; passo 5 | When: richiesta opzioni dell'avviso (D-001); Then: la risposta riporta la rata saldo con importo pari al totale dell'opzione meno 0,01 € | F-001, F-006, O-007 | Esito specifico dell'AF al passo 5; la pagabilita non e nell'AF ed e Given |
| SC-003 | FP passi 6-9, postcondizione, AC-04 | When: richiesta di attivazione; Then: risposta positiva di attivazione; dati per procedere al pagamento ricevuti | F-002, F-009, O-004, O-008 | Come SC-002 |
| SC-004 | Precondizioni 1, 2, 4; EF-01 | Given (Contesto): come SC-001; Given: la rata saldo non e in stato pagabile | F-003, F-007 | Condizione anomala dell'EF; lo stato bloccante concreto non e definito (Q-004) |
| SC-004 | EF-01 passo 6 (7-8 interni) | When: il Touchpoint richiede a pagoPA l'attivazione della rata saldo dell'avviso (D-001) | F-007, F-012 | EF al passo 8 senza AC sulla ricerca: la ricerca (passi 1-5) non e riprodotta; scelta documentata in Q-006 |
| SC-004 | EF-01, AC-05 | Then: il Touchpoint non riceve una risposta di attivazione riuscita | F-007, O-009 | Solo l'esito dichiarato dall'EF e dall'AC-05; nessun codice o testo inventato |
| SC-005 | Precondizioni 1, 2, 4; EF-02 | Given (Contesto): come SC-001; Given: la rata saldo e scaduta e non pagabile | F-003, F-008 | Condizione anomala dell'EF |
| SC-005 | EF-02 passo 6 (7-8 interni) | When: richiesta di attivazione della rata saldo dell'avviso (D-001) | F-008, F-012 | Come SC-004 |
| SC-005 | EF-02, AC-05 | Then: il Touchpoint non riceve una risposta di attivazione riuscita; il Touchpoint riceve l'errore `PAA_PAGAMENTO_SCADUTO` | F-008, O-010, O-011 | AC-05 vale per EF-02; il codice e verificato perche lo UC lo indica come esito dell'EF. EF-01 ed EF-02 restano scenari separati: insiemi di verifiche diversi |

Struttura scelta e valutazione delle osservazioni dell'orchestratore (deviazioni dalla lettura di default, con motivo):
- Flusso principale: sequenza ricerca + attivazione come un solo scenario con osservazione intermedia (pattern C del Gherkin): AC-01 (risposta di ricerca) e AC-02 (risposta di attivazione) sono entrambi FP; una ricerca e una attivazione, senza ripetizioni.
- AF-01 e AF-02: cambiano solo valori rispetto al flusso principale (stessi passi, stesso esito positivo): sono varianti dati classificate come AF (le AF non specificano varianti dati). Sono mantenuti come scenari distinti con tracciabilita AF-01/AF-02 e non come righe di un outline perche portano stati iniziali eterogenei (relazione con il totale dell'opzione, `minAmount` solo in AF-02) che una colonna di Examples nasconderebbe, e perche la precondizione 3 (importo > 1 cent) e specifica dell'FP. Se il titolare dello UC li riclassifica come varianti dati dell'FP, diventano righe di un outline (colonne acconto, saldo, `minAmount`): vedi Rilievo implementativo sotto.
- EF-01 ed EF-02: scenari negativi separati, perche EF-02 ha una verifica in piu (`PAA_PAGAMENTO_SCADUTO`) che non va estesa a EF-01.
- Nessun Background con precondizione 3: differisce fra FP, AF ed EF.

## Oracles
| Oracle id | Scenario id | AC or postcondition | Property and expected value | Timing semantics | Evidence ids | State |
| --- | --- | --- | --- | --- | --- | --- |
| O-001 | SC-001 | AC-01 (FP) | La risposta di ricerca riporta la rata acconto in stato pagato e la rata saldo con importo e stato pagabile (nessun valore concreto dell'importo nell'AC) | not-applicable | F-001 | supported |
| O-002 | SC-001 | AC-02 (FP) | Il Touchpoint riceve una risposta positiva di attivazione | not-applicable | F-002 | supported |
| O-003 | SC-001 | AC-02 (FP) | La risposta di attivazione riporta i «dati dell'avviso»: proprieta, valori e fonte non definiti | not-applicable | F-011 | unresolved |
| O-004 | SC-001, SC-002, SC-003 | Postcondizione | Il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo (osservabile indirettamente tramite la risposta di attivazione; copertura parziale) | not-applicable | F-009 | supported |
| O-005 | SC-002 | AF-01 (esito intermedio al passo 5) | La risposta di ricerca riporta la rata saldo di 1 eurocent e in stato pagabile | not-applicable | F-005 | supported |
| O-006 | SC-002 | AC-03 (AF-01) | L'attivazione restituisce esito positivo | not-applicable | F-002, F-005 | supported |
| O-007 | SC-003 | AF-02 (esito intermedio al passo 5) | La risposta di ricerca riporta la rata saldo pari al totale dell'opzione meno 0,01 € | not-applicable | F-006 | supported |
| O-008 | SC-003 | AC-04 (AF-02) | L'attivazione restituisce esito positivo quando il saldo e pagabile | not-applicable | F-002, F-006 | supported |
| O-009 | SC-004 | AC-05 (EF-01) | Il Touchpoint non riceve una risposta di attivazione riuscita (altri esiti non definiti, Q-004) | not-applicable | F-007 | supported |
| O-010 | SC-005 | AC-05 (EF-02) | Il Touchpoint non riceve una risposta di attivazione riuscita | not-applicable | F-008, F-010 | supported |
| O-011 | SC-005 | EF-02 (nessun AC dedicato) | Il Touchpoint riceve l'errore `PAA_PAGAMENTO_SCADUTO` inoltrato da pagoPA | not-applicable | F-008 | supported |

## Data requirements
| Data id | Scenario id | Parameter and meaning | Constraints and relationships | Required entity state | Evidence ids |
| --- | --- | --- | --- | --- | --- |
| D-001 | SC-001 | Identificativo dell'avviso (con la sua PD) usato nella richiesta di ricerca; l'attivazione riguarda lo stesso avviso. Le proprieta che identificano un avviso non sono definite dallo UC | Un solo avviso per caso; deve soddisfare gli stati della colonna successiva | PD con DOWNPAYMENT; acconto pagato; rata saldo valorizzata, pagabile e di importo > 1 cent; responsabilita della pagabilita in capo all'EC | F-001, F-003, F-004 |
| D-001 | SC-002 | Come sopra | Come sopra; acconto pagato = totale dell'opzione meno 0,01 € | PD con DOWNPAYMENT; acconto pagato; saldo di 1 eurocent, valorizzato e pagabile | F-003, F-005 |
| D-001 | SC-003 | Come sopra | Come sopra; `minAmount` = 1 eurocent; acconto pagato = 0,01 € | PD con DOWNPAYMENT; acconto pagato di 0,01 €; saldo = totale dell'opzione meno 0,01 €, pagabile | F-003, F-006 |
| D-001 | SC-004 | Come sopra | Come sopra; la rata saldo e in uno stato bloccante non definito dallo UC | PD con DOWNPAYMENT; acconto pagato; saldo non pagabile | F-003, F-007 |
| D-001 | SC-005 | Come sopra | Come sopra; la rata saldo e scaduta | PD con DOWNPAYMENT; acconto pagato; saldo scaduto e non pagabile | F-003, F-008 |

Valori fissi dello UC (0,01 €, 1 eurocent, `minAmount` = 1, `PAA_PAGAMENTO_SCADUTO`) sono regole funzionali o oracle e non requisiti dati. Il totale dell'opzione compare solo come relazione (totale meno 0,01 €) e non e un requisito dati.

## Questions
| Question id | Scenario id | Missing detail or conflict | Human decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-002 | SC-001, SC-002, SC-003 | Quali proprieta dei «dati dell'avviso» restituiti al Touchpoint (passo 9, AC-02) si verificano, con quali valori e da quale fonte | Nessuna risposta umana; non bloccante: la feature verifica «con i dati dell'avviso» come scritto dallo UC | open |
| Q-003 | SC-001, SC-002, SC-003 | La postcondizione termina con «;»: esistono ulteriori postcondizioni dopo «Il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo» | Nessuna risposta umana; non bloccante | open |
| Q-004 | SC-004 | EF-01: quale e lo «stato bloccante» che rende il saldo non pagabile e quale esito riceve il Touchpoint oltre a «non riuscita» | Nessuna risposta umana; non bloccante: la feature verifica solo l'assenza di una risposta di attivazione riuscita (AC-05) | open |
| Q-005 | SC-005 | EF-02 termina con «;»: esiste un seguito alla frase «che pagoPA inoltra al Touchpoint» | Nessuna risposta umana; non bloccante | open |
| Q-006 | SC-004, SC-005 | EF-01/EF-02 al passo 8 mentre i passi 3-4 restituiscono il saldo pagabile: come il saldo risulta non pagabile al passo 8 e se la ricerca (passi 1-5) precede la richiesta di attivazione negli EF | Nessuna risposta umana; non bloccante: scenari costruiti con la sola richiesta di attivazione (la ricerca non e riprodotta) | open |
| Q-007 | SC-002, SC-003 | La precondizione 3 («importo maggiore di 1 cent») contrasta con AF-01 (saldo di 1 eurocent): si conferma che e specifica dell'FP | Nessuna risposta umana; non bloccante: nei Given di AF-01/AF-02 resta solo «valorizzata e pagabile» | open |
| Q-008 | SC-003 | AF-02 cita `minAmount` = 1 eurocent che AC-04 non cita, e AC-04 condiziona l'esito alla pagabilita che AF-02 non dichiara: coerenza dei valori e significato di `minAmount` | Nessuna risposta umana; non bloccante | open |
| Q-009 | SC-001, SC-002, SC-003 | Passo 1 del flusso principale: la parentesi aperta dopo `searchPaymentOptions` ( non e chiusa; il testo dopo la parentesi manca | Nessuna risposta umana; non bloccante | open |

## Readiness
Stato `incomplete`: tutte le azioni e le verifiche dello UC hanno evidenza `supported` nello UC (S-001) tranne i «dati dell'avviso» (F-011, O-003) e le questioni aperte Q-002..Q-009, nessuna delle quali rende impossibile scrivere uno scenario intero. Copertura supportata: SC-001..SC-005. Copertura parziale: postcondizione (osservabile solo tramite la risposta di attivazione; elenco troncato), AC-02 (proprieta dei «dati dell'avviso» non definite), EF-01 (solo «non riuscita»). Requisiti dati: D-001 in tutti gli scenari, da risolvere dal report dati. Nessuna esecuzione, nessuna verifica di ambiente.

Osservazioni dell'orchestratore valutate: sequenza FP (cohesive, SC-001); precondizione 3 vs AF-01 (Q-007); precondizione 4 non verificabile (rilievo sotto); AF-01/AF-02 solo valori (rilievo sotto); EF-01 solo «non riuscita» e EF-02 con `PAA_PAGAMENTO_SCADUTO` (Q-004, O-011); `searchPaymentOptions` e dettagli tecnici (rilievo sotto).

Rilievo implementativo: FP passo 1, SC-001..SC-003. Lo UC cita l'operazione `searchPaymentOptions`; il nome dell'operazione e i suoi parametri non compaiono nella feature (step in parole funzionali). Fonte: nessuna. Proposta: la fase implementativa sceglie la chiamata e i parametri.
Rilievo implementativo: Precondizione 4 (responsabilita dell'EC sulla pagabilita), SC-001..SC-005. Non e uno stato osservabile ne preparabile di un'entita; resta come Given nel Contesto per non eliminare una precondizione esplicita. Fonte: nessuna. Proposta: la fase implementativa puo realizzarlo come step documentale (senza azione), e il titolare dello UC valuta se spostarla in una nota.
Rilievo implementativo: Precondizioni 1-3, SC-001..SC-005. Come predisporre o osservare una PD con DOWNPAYMENT, acconto pagato e saldo nello stato richiesto non e documentato. Fonte: nessuna. Proposta: demandare alla fase implementativa e al report dati.
Rilievo implementativo: EF-01 ed EF-02, SC-004 e SC-005. Come indurre uno stato bloccante e un saldo scaduto non e documentato. Fonte: nessuna. Proposta: demandare alla fase implementativa.
Rilievo implementativo: AF-02, SC-003. `minAmount` e un nome di campo tecnico mantenuto alla lettera nello step perche definisce la condizione dell'AF; significato e campo di appartenenza non sono documentati. Fonte: nessuna. Proposta: la fase implementativa lo mappa sul campo corrispondente.
Rilievo implementativo: AF-01 e AF-02, SC-002 e SC-003. Entrambe le AF cambiano solo valori rispetto al flusso principale (stessi passi, stesso esito): classificazione errata come flusso alternativo; la tracciabilita AF-01/AF-02 e preservata in scenari distinti (friction). Fonte: nessuna. Proposta: il titolare dello UC li riclassifica come varianti dati dell'FP, oppure conferma che sono percorsi distinti; in caso di riclassificazione diventano righe di un outline.
Rilievo implementativo: Attori, UC intero. L'attore principale e pagoPA ma le azioni dei passi 1 e 6 sono del Touchpoint: i soggetti degli step seguono i passi del flusso. «PD», «DOWNPAYMENT», «EC», «GPD» e «avviso» non sono definiti nello UC e non sono tradotti (friction). Fonte: nessuna. Proposta: il titolare dello UC verifica attore principale e glossario.
Rilievo implementativo: Suite `OdP`, UC intero. La suite `OdP` non compare nel README (Configurazione/Integration test e Suite disponibili/Integration): runner, configurazione e ambiente non sono documentati per questa suite. Fonte: README, sezioni consultate. Proposta: la fase implementativa chiarisce configurazione e ambiente.
Proposta di scenario: nessuna (nessuna documentazione funzionale oltre allo UC; nessun percorso documentato non coperto).
