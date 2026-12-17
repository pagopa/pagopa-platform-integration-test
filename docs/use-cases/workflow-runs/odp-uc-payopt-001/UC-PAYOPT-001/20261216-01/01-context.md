---
schema: uc-workflow/v1
artifact: context
producer_skill: uc-scenario-context
task_id: "odp-uc-payopt-001"
uc_id: "UC-PAYOPT-001"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-001 - Ricercare e verificare le opzioni di pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-16T12:45:38+01:00"
inputs: []
---

# UC - Functional context

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | src/integration/OdP/UC-PAYOPT-001 - Ricercare e verificare le opzioni di pagamento.md | Intero UC: precondizioni, flusso principale, AF-01..AF-08, EF-01..EF-03, postcondizioni, AC-01..AC-10 | 2026-12-16T12:45:38+01:00 | Ambiente unknown; revisione UC unknown | provided | Q-001 (UC indicato esplicitamente dall'orchestratore) |
| S-002 | Risposte umane per la richiesta `2026-12-16-uc-payopt-001-to-feature` (chat, riportate verbatim dall'orchestratore) | Q-002 (precondizioni 2 e 3), Q-003 (AF-02), Q-004 (AF-01), Q-005 (EF-02) | 2026-12-16T12:45:38+01:00 | Ambiente unknown | provided | Q-002, Q-003, Q-004, Q-005 |

Nessuna documentazione funzionale ulteriore e stata fornita (PFM-1 inesistente): non e stata cercata ne ammessa alcuna altra fonte.

## Functional evidence
| Evidence id | Scenario id | UC element | Question | Supported detail | Source id and passage | State |
| --- | --- | --- | --- | --- | --- | --- |
| F-001 | SC-001 | Flusso principale passo 1; precondizione 1 | Quale azione avvia il flusso e con quali ingressi funzionali? | Il Touchpoint cerca le opzioni di pagamento indicando codice fiscale dell'Ente Creditore e Numero Avviso (NAV); l'identificativo PSP e un header della richiesta | S-001 Flusso principale 1; Precondizioni 1 | supported |
| F-002 | SC-001 | Flusso principale passi 2-4 | Che cosa avviene tra pagoPA e EC/GPD? | pagoPA inoltra la ricerca all'EC (o la instrada a GPD); l'EC/GPD individua la Posizione Debitoria tramite NAV e restituisce opzioni, rate e stati. Scambio interno non osservabile dal Touchpoint: si osserva tramite l'esito | S-001 Flusso principale 2-4 | supported |
| F-003 | SC-001 | Flusso principale passo 5; AC-01; AC-02; precondizioni 2-3 | Che cosa restituisce pagoPA al Touchpoint? | Struttura della Posizione Debitoria con la DOWNPAYMENT; esattamente una rata DOWNPAYMENT e una BALANCE; importo totale dell'opzione, minAmount, maxAmount e costi di gestione dell'acconto; rata acconto pagabile, rata saldo non pagabile | S-001 Flusso principale 5; AC-01; AC-02 | supported |
| F-004 | SC-001, SC-003 | Precondizioni 2 e 3; AF-02; AC-03 | Ambito delle precondizioni 2-3 e valore di pagabilita dell'acconto in AF-02 | Precondizioni 2 e 3 specifiche del solo FP. AF-02 coincide con la precondizione 3: acconto non pagato e pagabile, saldo non pagabile. AF-02 non e un percorso distinto dal FP (stessi passi ed esito): copertura raggruppata nello scenario di SC-001 | S-002 Q-002, Q-003; S-001 AF-02, AC-03 | supported |
| F-005 | SC-002 | AF-01; AC-04 | Che cosa restituisce pagoPA quando pagatore e debitore differiscono? | UC: l'EC/GPD restituisce le altre opzioni eventualmente disponibili escludendo DOWNPAYMENT; pagoPA riprende dal passo 5; DOWNPAYMENT assente dalle opzioni (AC-04). La risposta umana "solo la downpayment" esclude le altre opzioni ed e in contrasto con l'UC: nessun lato scelto | S-001 AF-01, AC-04; S-002 Q-004 | conflict |
| F-006 | SC-004 | AF-03; AC-03 | Che cosa restituisce con acconto scaduto e non pagato? | L'acconto e restituito scaduto, il saldo non pagabile; l'UC non specifica la rappresentazione dello stato scaduto | S-001 AF-03, AC-03 | supported |
| F-007 | SC-005 | AF-04; AC-09 | Che cosa restituisce dopo il pagamento di un'alternativa mutuamente esclusiva? | Stati aggiornati delle opzioni; le alternative rese non pagabili sono riportate in stato non pagabile (e quindi non selezionabili) | S-001 AF-04, AC-09 | supported |
| F-008 | SC-006 | AF-05; AC-05 | Che cosa restituisce per una PD con sole opzioni SINGLE? | Una sola opzione SINGLE con una rata (AF-05); la risposta contiene soltanto quelle opzioni e le relative rate (AC-05). AF in singolare, AC in plurale | S-001 AF-05, AC-05 | supported |
| F-009 | SC-007 | AF-06; AC-06 | Che cosa restituisce per una PD con solo INSTALLMENTS? | Il piano INSTALLMENTS con tutte le rate previste dalla configurazione | S-001 AF-06, AC-06 | supported |
| F-010 | SC-008 | AF-07; AC-07 | Che cosa restituisce per una PD con SINGLE e INSTALLMENTS? | Entrambe le opzioni presenti con le relative rate | S-001 AF-07, AC-07 | supported |
| F-011 | SC-009 | AF-08; AC-08 | Che cosa restituisce per piu SINGLE con scadenze differenti? | Ciascuna opzione conserva la propria scadenza | S-001 AF-08, AC-08 | supported |
| F-012 | SC-010 | EF-01; AC-10 | Che cosa avviene se la PD non e trovata? | L'EC/GPD restituisce l'errore di avviso/posizione inesistente; pagoPA lo inoltra al Touchpoint; il flusso termina senza elenco valido di opzioni e senza risposta di ricerca riuscita. Codice/stato dell'errore non specificati | S-001 EF-01, AC-10 | supported |
| F-013 | SC-011 | EF-02 | Che cosa avviene con un errore tecnico dell'EC? | Al passo 3 l'EC restituisce errore tecnico; pagoPA inoltra l'esito previsto al Touchpoint; il flusso termina | S-001 EF-02 | supported |
| F-014 | SC-011 | EF-02 | Qual e l'esito previsto? | 500 Internal Server Error, codice ODP-103, PAA_SYSTEM_ERROR, "Errore generico" (valore atteso dichiarato dall'umano; non presente nello UC) | S-002 Q-005 | supported |
| F-015 | SC-012 | EF-03 | Che cosa avviene con una risposta EC non conforme? | Al passo 5 pagoPA rileva la non conformita e restituisce l'errore previsto `ODP_INVALID_CI_RESPONSE`; il flusso termina. Il codice e citato dallo UC "nella Design Review", documento non fornito; stato HTTP e messaggio non specificati | S-001 EF-03 | supported |
| F-016 | SC-001, SC-002, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009 | Postcondizioni (prima parte) | Che cosa deve avere il Touchpoint a fine flusso positivo? | Il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati | S-001 Postcondizioni | supported |
| F-017 | SC-001, SC-002, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009 | Postcondizioni (seconda parte) | Come si osserva che la ricerca non abbia avviato un pagamento? | Lo UC non indica un'interfaccia di osservazione ne la documentazione ammessa la definisce: verifica non esprimibile, copertura parziale | S-001 Postcondizioni | unresolved |

## Mapping
| Scenario id | UC step | Proposed action or check | Evidence ids | Reason for granularity |
| --- | --- | --- | --- | --- |
| SC-001, SC-003 | Precondizione 1 | Contesto: il Touchpoint dispone del codice fiscale dell'Ente Creditore e del Numero Avviso | F-001 | Precondizione valida per tutti gli scenari (Background); i valori restano nello step di invocazione perche variano per scenario |
| SC-001, SC-003 | Precondizioni 2-3 | Given: PD con DOWNPAYMENT (rata acconto e rata saldo); acconto non pagato e pagabile; saldo non pagabile | F-003, F-004 | Specifiche del FP (Q-002); AF-02 coincide con esse (Q-003) |
| SC-001, SC-003 | Passo 1 | When: il Touchpoint cerca le opzioni di pagamento con CF EC e NAV | F-001 | Unica azione dell'attore; passi 2-4 sono scambi interni osservati tramite l'esito (F-002) |
| SC-001, SC-003 | Passo 5; AC-01; AC-02; AC-03 | Then: struttura con DOWNPAYMENT; una rata DOWNPAYMENT e una BALANCE; importi e costi presenti; acconto pagabile; saldo non pagabile; risposta con opzioni, rate e stati | F-003, F-016 | AC compatibili dello stesso caso nello stesso scenario |
| SC-002 | AF-01 (passo 3) | Given: pagatore diverso dal debitore; When: ricerca come al passo 1; Then: DOWNPAYMENT assente (AC-04); il Touchpoint dispone della risposta di ricerca | F-005, F-016 | Passo 5 invariato; conflitto Q-004 sulle altre opzioni: nessuna asserzione sulle altre opzioni |
| SC-004 | AF-03 (passo 4) | Given: PD con DOWNPAYMENT con acconto scaduto e non pagato; When: ricerca; Then: acconto scaduto, saldo non pagabile (AC-03), risposta con opzioni, rate e stati | F-006, F-016 | Esito specifico di AF-03; AC-01/AC-02 sono riferiti al solo FP e non estesi |
| SC-005 | AF-04 (passo 4) | Given: opzioni mutuamente esclusive di cui una alternativa e stata pagata; When: ricerca; Then: stati aggiornati; alternative rese non pagabili riportate non pagabili (AC-09) | F-007, F-016 | "non selezionabili" coincide con lo stato non pagabile osservabile |
| SC-006 | AF-05 (passo 4) | Given: PD con una sola opzione SINGLE con una rata; Then: solo quella opzione e la relativa rata (AC-05) | F-008, F-016 | Esito distinto da AF-06..AF-08: verifiche diverse, scenario separato |
| SC-007 | AF-06 (passo 4) | Given: PD con piano INSTALLMENTS; Then: piano e tutte le rate previste dalla configurazione (AC-06) | F-009, F-016 | Come sopra |
| SC-008 | AF-07 (passo 4) | Given: PD con SINGLE e INSTALLMENTS; Then: entrambe le opzioni con le relative rate (AC-07) | F-010, F-016 | Come sopra |
| SC-009 | AF-08 (passo 4) | Given: PD con piu SINGLE con scadenze differenti; Then: ciascuna opzione conserva la propria scadenza (AC-08) | F-011, F-016 | Come sopra |
| SC-010 | EF-01 (passo 3) | Given: nessuna PD per il NAV; When: ricerca; Then: errore di avviso/posizione inesistente, nessuna risposta di ricerca riuscita, nessun elenco valido (AC-10) | F-012 | Flusso termina; nessun codice asserito perche non specificato |
| SC-011 | EF-02 (passo 3) | Given: l'EC restituisce un errore tecnico; When: ricerca; Then: esito 500 Internal Server Error, ODP-103, PAA_SYSTEM_ERROR, "Errore generico" | F-013, F-014 | Condizione dell'attore secondario come Given (non e un trigger indipendente) |
| SC-012 | EF-03 (passo 5) | Given: l'EC restituisce una risposta non conforme; When: ricerca; Then: errore `ODP_INVALID_CI_RESPONSE` | F-015 | Il codice e parte dell'esito dichiarato dallo UC |

## Oracles
| Oracle id | Scenario id | AC or postcondition | Property and expected value | Timing semantics | Evidence ids | State |
| --- | --- | --- | --- | --- | --- | --- |
| O-001 | SC-001 | AC-01 (FP) | La risposta per la DOWNPAYMENT contiene esattamente una rata di tipo DOWNPAYMENT e una di tipo BALANCE | not-applicable | F-003 | supported |
| O-002 | SC-001 | AC-02 (FP) | La risposta contiene importo totale dell'opzione, minAmount, maxAmount e costi di gestione dell'acconto (presenza; nessun valore atteso fornito) | not-applicable | F-003 | supported |
| O-003 | SC-001, SC-003, SC-004 | AC-03 (AF-02, AF-03) | Con acconto non pagato la rata saldo e restituita in stato non pagabile | not-applicable | F-003, F-004, F-006 | supported |
| O-004 | SC-001, SC-003 | Flusso principale passo 5 | Rata acconto pagabile, rata saldo non pagabile; struttura della PD con la DOWNPAYMENT | not-applicable | F-003, F-004 | supported |
| O-005 | SC-002 | AC-04 (AF-01) | DOWNPAYMENT assente dalle opzioni restituite | not-applicable | F-005 | conflict |
| O-006 | SC-004 | AF-03 passo 4 | Rata acconto restituita scaduta | not-applicable | F-006 | supported |
| O-007 | SC-005 | AC-09 (AF-04) | Le alternative rese non pagabili sono riportate in stato non pagabile | not-applicable | F-007 | supported |
| O-008 | SC-006 | AC-05 (AF-05) | La risposta contiene soltanto le opzioni SINGLE e le relative rate | not-applicable | F-008 | supported |
| O-009 | SC-007 | AC-06 (AF-06) | La risposta contiene il piano INSTALLMENTS e tutte le rate previste dalla configurazione della PD | not-applicable | F-009 | supported |
| O-010 | SC-008 | AC-07 (AF-07) | Entrambe le opzioni SINGLE e INSTALLMENTS sono presenti nella risposta, con le relative rate | not-applicable | F-010 | supported |
| O-011 | SC-009 | AC-08 (AF-08) | Ciascuna opzione SINGLE conserva la propria scadenza (quella configurata) | not-applicable | F-011 | supported |
| O-012 | SC-010 | AC-10 (EF-01) | La chiamata termina con un errore di avviso/posizione inesistente e senza una risposta di ricerca riuscita; nessun elenco valido di opzioni | not-applicable | F-012 | supported |
| O-013 | SC-011 | EF-02 | Esito 500 Internal Server Error, codice ODP-103, PAA_SYSTEM_ERROR, descrizione "Errore generico" | not-applicable | F-013, F-014 | supported |
| O-014 | SC-012 | EF-03 | Errore `ODP_INVALID_CI_RESPONSE` restituito al Touchpoint | not-applicable | F-015 | supported |
| O-015 | SC-001, SC-002, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009 | Postcondizione (prima parte) | Il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati (per SC-002 solo "risposta di ricerca", vedi Q-004) | not-applicable | F-016 | supported |
| O-016 | SC-001, SC-002, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009 | Postcondizione (seconda parte) | La ricerca non ha avviato alcun pagamento: nessuna interfaccia di osservazione indicata | unknown | F-017 | unresolved |

## Data requirements
| Data id | Scenario id | Parameter and meaning | Constraints and relationships | Required entity state | Evidence ids |
| --- | --- | --- | --- | --- | --- |
| D-001 | SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010, SC-011, SC-012 | Codice fiscale dell'Ente Creditore titolare della Posizione Debitoria cercata | Deve corrispondere all'EC del NAV usato (D-002 o D-003); usato come ingresso della ricerca | Ente Creditore esistente nell'ambiente di prova | F-001 |
| D-002 | SC-001, SC-003 | Numero Avviso di una Posizione Debitoria con DOWNPAYMENT | Appartiene all'EC di D-001 | PD con DOWNPAYMENT (rata acconto e rata saldo); acconto non pagato e pagabile; saldo non pagabile | F-001, F-003, F-004 |
| D-002 | SC-002 | Numero Avviso di una Posizione Debitoria con pagatore diverso dal debitore | Appartiene all'EC di D-001; la PD deve poter offrire DOWNPAYMENT, altrimenti l'assenza non e verificabile | PD con DOWNPAYMENT e pagatore diverso dal debitore | F-005 |
| D-002 | SC-004 | Numero Avviso di una PD con acconto scaduto | Appartiene all'EC di D-001 | DOWNPAYMENT con acconto scaduto e non pagato | F-006 |
| D-002 | SC-005 | Numero Avviso di una PD con opzioni mutuamente esclusive | Appartiene all'EC di D-001 | Una delle alternative mutuamente esclusive e stata pagata | F-007 |
| D-002 | SC-006 | Numero Avviso di una PD con sola opzione SINGLE | Appartiene all'EC di D-001 | Una sola opzione SINGLE con una rata | F-008 |
| D-002 | SC-007 | Numero Avviso di una PD con solo INSTALLMENTS | Appartiene all'EC di D-001 | Piano INSTALLMENTS con le sue rate | F-009 |
| D-002 | SC-008 | Numero Avviso di una PD con SINGLE e INSTALLMENTS | Appartiene all'EC di D-001 | Un'opzione SINGLE e un piano INSTALLMENTS con le rispettive rate | F-010 |
| D-002 | SC-009 | Numero Avviso di una PD con piu SINGLE con scadenze differenti | Appartiene all'EC di D-001; le scadenze configurate sono il riferimento dell'oracolo O-011 | Piu opzioni SINGLE con scadenze differenti | F-011 |
| D-002 | SC-011 | Numero Avviso con cui l'EC restituisce un errore tecnico | Appartiene all'EC di D-001; come provocare l'errore e un dubbio implementativo | PD esistente per cui l'EC risponde con errore tecnico | F-013 |
| D-002 | SC-012 | Numero Avviso con cui l'EC restituisce una risposta non conforme | Appartiene all'EC di D-001; come provocare la risposta non conforme e un dubbio implementativo | PD esistente per cui la risposta EC e non conforme | F-015 |
| D-003 | SC-010 | Numero Avviso che non corrisponde ad alcuna Posizione Debitoria | Ruolo distinto da D-002 (PD inesistente); EC di D-001 | Nessuna PD per il NAV | F-012 |

L'identificativo PSP (header della richiesta) e un valore fisso che lo step puo cablare: nessun D (vedi Rilievo implementativo).

## Questions
| Question id | Scenario id | Missing detail or conflict | Human decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-002 | SC-001, SC-002..SC-012 | Ambito delle precondizioni 2 e 3 | "Sono specifiche dell'FP": solo SC-001; le AF non ereditano la configurazione DOWNPAYMENT | answered |
| Q-003 | SC-003 | Valore di pagabilita dell'acconto in AF-02 | "AF-02 coincide con la precondizione 3; in questi casi acconto non è stato ancora pagato": AF-02 raggruppato con SC-001; nessun gap residuo sul valore di pagabilita | answered |
| Q-004 | SC-002 | Conflitto: la risposta umana "solo la downpayment" (nessuna altra opzione oltre DOWNPAYMENT) contraddice AF-01 (altre opzioni, DOWNPAYMENT esclusa) e AC-04 (DOWNPAYMENT assente). Con la sola DOWNPAYMENT e pagatore diverso dal debitore l'esito dello UC non e definito (nessuna opzione? errore?) | Nessuna scelta: copertura di AF-01/AC-04 come da UC in bozza, senza asserzioni sulle altre opzioni. Richiesta revisione di UC e/o risposta e ripetizione del task sulla revisione | open |
| Q-005 | SC-011 | Esito atteso di EF-02 non presente nello UC | "500 Internal Server Error / ODP-103 / PAA_SYSTEM_ERROR / Errore generico" usato come valore atteso dichiarato dall'umano | answered |

## Readiness
Stato: `incomplete`. Copertura supportata: tutti i flussi dello UC (FP, AF-01..AF-08, EF-01..EF-03) e AC-01..AC-10 hanno evidenza e oracolo, con queste eccezioni: SC-002 (AF-01/AC-04) in conflitto aperto Q-004; la seconda parte della postcondizione ("senza che la ricerca abbia avviato un pagamento", F-017/O-016) non e osservabile con le informazioni ammesse, copertura parziale. Nessun blocco funzionale impedisce le altre verifiche. I requisiti dati D-001..D-003 sono consegnati a uc-test-data; nessuna fonte dati e stata fornita. Nessuna esecuzione ne controllo dell'ambiente e stato svolto.

Rilievo implementativo: SC-001, SC-002, SC-004..SC-009 (precondizioni e condizioni delle AF), come predisporre lo stato della PD (DOWNPAYMENT con acconto pagabile/scaduto, saldo non pagabile, alternativa pagata, sole SINGLE, solo INSTALLMENTS, SINGLE+INSTALLMENTS, piu SINGLE con scadenze differenti) su EC/GPD e come osservarlo; fonte nessuna; proposta: definire in fase implementativa le fixture o la preparazione.
Rilievo implementativo: tutti gli SC, operazioni `searchPaymentOptions` e `getPaymentOptions`, header `X-Id-Psp` (valore fisso cablabile) e `Request-Id`, instradamento EC/GPD al passo 2 e scambi interni dei passi 2-4: non nello step, la feature usa parole funzionali; fonte UC; proposta: realizzarli nello step Python/Behave.
Rilievo implementativo: SC-002, come il pagatore diverso dal debitore e comunicato o stabilito (il passo 1 elenca solo EC/NAV e header X-Id-Psp); fonte UC passo 1 e AF-01; proposta: stabilirlo in fase implementativa.
Rilievo implementativo: SC-010, SC-011, SC-012, come provocare PD inesistente, errore tecnico dell'EC e risposta EC non conforme; fonte nessuna; proposta: simulazione o dati dedicati nella fase implementativa.
Rilievo implementativo: SC-001..SC-009, osservabilita della postcondizione "senza avviare un pagamento"; fonte UC Postcondizioni; proposta: definire come verificare l'assenza di pagamento oppure confermare che lo UC non lo richieda come check.
Rilievo implementativo: SC-001, SC-004..SC-009, rappresentazione dei campi di stato (pagabile, non pagabile, scaduto), degli importi, delle rate e delle scadenze nella risposta; i valori attesi di scadenze e rate derivano dalla PD configurata (D-002); fonte UC AC-01..AC-09; proposta: mappare i campi in fase implementativa.
Rilievo implementativo: tutti gli SC, la suite `OdP` non compare tra le suite di integrazione del README (`wisp`, `fdr`, `ebollo`) e nel perimetro letto non ha configurazione o environment; fonte README sezione Integration; proposta: predisporre la suite in fase implementativa.
Rilievo implementativo: SC-003, AF-02 e una AF che coincide con la precondizione 3 (stessi passi ed esito, Q-003): classificazione impropria nello UC, coperta come variante del FP; fonte S-002 Q-003; proposta: il proprietario dello UC valuti di riformularla o rimuoverla.
Rilievo implementativo: SC-006, AF-05 parla di "una sola opzione SINGLE con una rata" mentre AC-05 di "sole opzioni SINGLE": scenario scritto con la cardinalita dell'AF; fonte UC AF-05, AC-05; proposta: il proprietario dello UC allinei i due testi.
Rilievo implementativo: SC-010, l'errore di avviso/posizione inesistente non ha codice o stato nello UC, quindi non e asserito; fonte UC EF-01; proposta: aggiungere codice/stato allo UC se devono essere verificati.
Rilievo implementativo: SC-012, il codice `ODP_INVALID_CI_RESPONSE` rimanda alla Design Review (non fornita), senza stato HTTP ne messaggio; fonte UC EF-03; proposta: fornire la Design Review o completare lo UC.
Rilievo implementativo: SC-011, l'esito di EF-02 proviene dalla sola risposta umana Q-005 e non e documentato nello UC; fonte S-002; proposta: riportarlo nello UC.
Proposta di scenario: Nessuna (nessuna documentazione ulteriore ammessa che suggerisca percorsi non coperti dallo UC).
