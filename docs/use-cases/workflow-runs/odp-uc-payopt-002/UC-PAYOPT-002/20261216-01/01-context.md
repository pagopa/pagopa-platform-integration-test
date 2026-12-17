---
schema: uc-workflow/v1
artifact: context
producer_skill: uc-scenario-context
task_id: "odp-uc-payopt-002"
uc_id: "UC-PAYOPT-002"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
status: incomplete
updated_at: "2026-12-16T14:48:00+01:00"
inputs: []
---

# UC - Functional context

## Sources
| Source id | Locator | Section or page | Retrieved at | Environment and version | Admission | Human decision reference |
| --- | --- | --- | --- | --- | --- | --- |
| S-001 | src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md | Intero UC: Precondizioni, Flusso principale, AF, EF, Postcondizioni, AC | 2026-12-16T14:40:00+01:00 | Ambiente `unknown`; revisione UC `unknown` | provided | Richiesta di delega del 2026-12-16 (orchestratore) |
| S-002 | Risposte umane verbatim nella richiesta di delega del 2026-12-16 (non e un file) | EF-06 esito previsto: "non presente"; EF-07/08/09 status HTTP: nessuno fornito; documentazione aggiuntiva: "no" | 2026-12-16T14:40:00+01:00 | Non applicabile | provided | Richiesta di delega del 2026-12-16 (risposte riportate dall'orchestratore) |

## Functional evidence
| Evidence id | Scenario id | UC element | Question | Supported detail | Source id and passage | State |
| --- | --- | --- | --- | --- | --- | --- |
| F-001 | SC-001 | Flusso principale 1-8 | Qual e l'azione dell'attore e l'esito osservabile? | Il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto; pagoPA restituisce al Touchpoint l'opzione valorizzata con importi di acconto e saldo (passi 1, 7, 8). I passi 2-6 sono verifiche e calcoli interni del sistema, osservati tramite l'esito | S-001, Flusso principale 1-8 | supported |
| F-002 | SC-001, SC-002, SC-003 | Flusso principale 5-6 | Quali regole governano l'importo e il saldo? | Vale `minAmount <= amount <= maxAmount`; l'acconto e uguale all'importo scelto; il saldo e il totale dell'opzione meno l'acconto | S-001, Flusso principale 5-6 | supported |
| F-003 | SC-002 | AF-01 | Quale condizione e quale esito ha l'AF-01? | Al passo 5 con `minAmount` = 1 eurocent, `amount` = 1 e accettato; acconto 0,01 €, saldo totale meno 0,01 €; rientro al passo 7. Percorso e verifiche coincidono con il FP, cambiano solo i valori: variante dati dichiarata come AF | S-001, AF-01 | supported |
| F-004 | SC-003 | AF-02 | Quale condizione e quale esito ha l'AF-02? | Al passo 5 con `maxAmount` = totale opzione - 1 eurocent l'importo massimo e accettato; saldo di 0,01 €; rientro al passo 7. Stesso percorso del FP, cambiano i valori; AC-04 aggiunge la verifica esplicita del saldo di 1 eurocent | S-001, AF-02; AC-04 | supported |
| F-005 | SC-004 | EF-01 | Quale reazione per importo sotto il minimo? | Al passo 5 l'EC/GPD restituisce HTTP 422; pagoPA inoltra l'errore e la valorizzazione non si completa | S-001, EF-01 | supported |
| F-006 | SC-005 | EF-02 | Quale reazione per importo sopra il massimo? | Al passo 5 l'EC/GPD restituisce HTTP 422; pagoPA inoltra l'errore | S-001, EF-02 | supported |
| F-007 | SC-006 | EF-03 | Quale reazione per PD inesistente? | Al passo 4 l'EC/GPD restituisce HTTP 404; pagoPA inoltra l'errore | S-001, EF-03 | supported |
| F-008 | SC-007 | EF-04 | Quale reazione per pagatore diverso dal debitore? | Al passo 4 l'EC/GPD restituisce HTTP 403; pagoPA inoltra l'errore. Nega la precondizione 3, valida per FP/AF | S-001, EF-04; Precondizioni 3 | supported |
| F-009 | SC-008 | EF-05 | Quale reazione per NAV non associato all'acconto? | Al passo 4 l'EC/GPD restituisce HTTP 422; pagoPA inoltra l'errore | S-001, EF-05 | supported |
| F-010 | SC-009 | EF-06 | Quale esito per stato non valido e quali stati sono non validi? | Lo UC dice solo che l'EC/GPD blocca la valorizzazione e "restituisce l'esito previsto;" (frase troncata). Esito e stati non validi non sono definiti; l'umano risponde "non presente" | S-001, EF-06; S-002 | unresolved |
| F-011 | SC-010 | EF-07 | Quale reazione per richiesta concorrente? | Al passo 2 pagoPA restituisce `ODP_DOWNPAYMENT_IN_CORSO` e non esegue una seconda valorizzazione riuscita. Status HTTP non definito | S-001, EF-07; S-002 | supported |
| F-012 | SC-011 | EF-08 | Quale reazione per token scaduto? | Al passo 2 pagoPA restituisce `ODP_TOKEN_SCADUTO`. Status HTTP non definito | S-001, EF-08; S-002 | supported |
| F-013 | SC-012 | EF-09 | Quale reazione per token non autorizzato? | Al passo 2 pagoPA restituisce `ODP_TOKEN_NON_AUTORIZZATO`. Status HTTP non definito | S-001, EF-09; S-002 | supported |
| F-014 | SC-001, SC-002, SC-003 | Postcondizioni | Quale stato finale e atteso? | La parte dichiarata: la DOWNPAYMENT e valorizzata con importi di acconto e saldo residuo. Osservabile tramite la risposta dell'operazione (passo 7-8); lo stato persistito non e osservabile con un'interfaccia nominata dallo UC | S-001, Postcondizioni | supported |
| F-015 | SC-001, SC-002, SC-003 | Postcondizioni | Cosa segue il punto e virgola finale? | La postcondizione e troncata ("…saldo residuo; "): un eventuale seguito non e noto e non e coperto | S-001, Postcondizioni | unresolved |
| F-016 | SC-001..SC-012 | Precondizioni 1-4 | Quali stati iniziali sono dichiarati? | 1) PD e DOWNPAYMENT con acconto e saldo esistono; 2) opzione e rata acconto valorizzabili; 3) pagatore = debitore (specifica FP/AF: negata da EF-04); 4) il Touchpoint dispone dell'importo scelto. Ogni EF nega al piu la precondizione che costituisce la sua anomalia (EF-03: 1; EF-04: 3) | S-001, Precondizioni | supported |
| F-017 | SC-001..SC-012 | AC-01..AC-12 | A quali flussi si riferiscono gli AC? | AC-01/02 -> FP; AC-03 -> AF-01; AC-04 -> AF-02; AC-05 -> EF-01; AC-06 -> EF-02; AC-07 -> EF-05; AC-08 -> EF-04; AC-09 -> EF-03; AC-10 -> EF-07; AC-11 -> EF-08; AC-12 -> EF-09. Tutti i riferimenti si risolvono sugli id effettivi dello UC, nessun duplicato o riferimento inesistente | S-001, Acceptance Criteria | supported |

## Mapping
| Scenario id | UC step | Proposed action or check | Evidence ids | Reason for granularity |
| --- | --- | --- | --- | --- |
| SC-001 | Precondizioni 1-4; passi 1, 7, 8 | Given: PD e DOWNPAYMENT esistono; opzione e rata acconto valorizzabili; pagatore = debitore; il Touchpoint dispone dell'importo scelto. When: il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto. Then: pagoPA restituisce l'opzione valorizzata; acconto uguale all'importo scelto; saldo uguale al totale meno l'acconto; DOWNPAYMENT valorizzata con acconto e saldo residuo | F-001, F-002, F-014, F-016 | Un solo When: la richiesta e una sola operazione (passo 1); i passi 2-6 sono interni e osservati tramite l'esito. Gli AC compatibili sono Then/And dello stesso scenario |
| SC-002 | Precondizioni 1-4; passi 1, 5, 7, 8; AF-01 | Come SC-001 con importo minimo ammesso = 1 eurocent e importo scelto = 1 eurocent (valori fissati dall'AF-01). Stesse verifiche di SC-001 (variante dati del FP) | F-002, F-003, F-014, F-016 | Stessa struttura e stesse verifiche di SC-001: riga di Scenario Outline, non un percorso distinto |
| SC-003 | Precondizioni 1-4; passi 1, 5, 7, 8; AF-02 | Come SC-001 con importo massimo ammesso = totale opzione - 1 eurocent e importo scelto = importo massimo ammesso; verifica aggiuntiva: saldo restituito di 1 eurocent (AC-04) | F-002, F-004, F-014, F-016 | Insieme di verifiche aggiuntivo rispetto a SC-001/SC-002 (AC-04): scenario separato |
| SC-004 | Precondizioni 1-4; passo 5; EF-01 | Given con importo scelto inferiore al minimo ammesso; When come SC-001; Then: pagoPA inoltra l'errore HTTP 422 e la valorizzazione non si completa | F-005, F-016 | L'anomalia e introdotta al passo 5; il flusso termina li |
| SC-005 | Precondizioni 1-4; passo 5; EF-02 | Given con importo scelto superiore al massimo ammesso; When come SC-001; Then: pagoPA inoltra l'errore HTTP 422 | F-006, F-016 | Come SC-004; non estende a EF-02 la verifica "non si completa" dichiarata solo da EF-01 |
| SC-006 | Precondizione 4; passo 4; EF-03 | Given: la PD indicata non esiste e il Touchpoint dispone dell'importo scelto; When come SC-001; Then: pagoPA inoltra l'errore HTTP 404 | F-007, F-016 | EF-03 nega la precondizione 1; le precondizioni 2 e 3 presuppongono la PD e non si affermano |
| SC-007 | Precondizioni 1, 2, 4; passo 4; EF-04 | Given: PD e DOWNPAYMENT esistono, valorizzabili, pagatore diverso dal debitore, importo scelto; When come SC-001; Then: pagoPA inoltra l'errore HTTP 403 | F-008, F-016 | EF-04 nega la precondizione 3 (specifica FP/AF) |
| SC-008 | Precondizioni 1-4; passo 4; EF-05 | Given come SC-001 con NAV non associato alla rata acconto; When come SC-001; Then: pagoPA inoltra l'errore HTTP 422 | F-009, F-016 | L'anomalia (NAV) e introdotta al passo 4 |
| SC-009 | Passo 4; EF-06 | Nessuna azione o Then proposti: esito e stati non validi non definiti | F-010 | Copertura mancante: non si inventa l'esito |
| SC-010 | Precondizioni 1-4; passo 2; EF-07 | Given come SC-001; When: il Touchpoint richiede la valorizzazione mentre e in corso un'altra valorizzazione concorrente della stessa rata; Then: errore `ODP_DOWNPAYMENT_IN_CORSO` e nessuna seconda valorizzazione riuscita | F-011, F-016 | La concorrenza e parte del trigger, non uno stato iniziale; come provocarla e implementativo |
| SC-011 | Precondizioni 1-4; passo 2; EF-08 | Given come SC-001; When: richiesta con token scaduto; Then: `ODP_TOKEN_SCADUTO` | F-012, F-016 | Stessa struttura e verifiche di SC-012 (cambiano condizione del token e codice): righe dello stesso outline |
| SC-012 | Precondizioni 1-4; passo 2; EF-09 | Given come SC-001; When: richiesta con token privo di autorizzazione; Then: `ODP_TOKEN_NON_AUTORIZZATO` | F-013, F-016 | Come SC-011 |

## Oracles
| Oracle id | Scenario id | AC or postcondition | Property and expected value | Timing semantics | Evidence ids | State |
| --- | --- | --- | --- | --- | --- | --- |
| O-001 | SC-001, SC-002, SC-003 | AC-01 (FP; si applica alle varianti dati AF-01/AF-02) | L'importo acconto nella risposta e uguale all'importo richiesto | not-applicable | F-002, F-017 | supported |
| O-002 | SC-001, SC-002, SC-003 | AC-02 (FP; si applica alle varianti dati AF-01/AF-02) | Il saldo nella risposta e il totale dell'opzione meno l'acconto | not-applicable | F-002, F-017 | supported |
| O-003 | SC-002 | AC-03 (AF-01) | Con `minAmount` = 1, la richiesta `amount` = 1 viene accettata (pagoPA restituisce l'opzione valorizzata) | not-applicable | F-003, F-017 | supported |
| O-004 | SC-003 | AC-04 (AF-02) | Con `maxAmount` = totale - 1 eurocent la valorizzazione e accettata e il saldo restituito e di 1 eurocent | not-applicable | F-004, F-017 | supported |
| O-005 | SC-001, SC-002, SC-003 | Postcondizione (parte dichiarata) | La DOWNPAYMENT e valorizzata con importi di acconto e saldo residuo, osservata tramite la risposta; seguito della frase non noto | not-applicable | F-014, F-015 | supported |
| O-006 | SC-004 | AC-05 (EF-01) e EF-01 | HTTP 422 inoltrato al Touchpoint; la valorizzazione non si completa | not-applicable | F-005, F-017 | supported |
| O-007 | SC-005 | AC-06 (EF-02) | HTTP 422 inoltrato al Touchpoint | not-applicable | F-006, F-017 | supported |
| O-008 | SC-006 | AC-09 (EF-03) | HTTP 404 inoltrato al Touchpoint | not-applicable | F-007, F-017 | supported |
| O-009 | SC-007 | AC-08 (EF-04) | HTTP 403 inoltrato al Touchpoint | not-applicable | F-008, F-017 | supported |
| O-010 | SC-008 | AC-07 (EF-05) | HTTP 422 inoltrato al Touchpoint | not-applicable | F-009, F-017 | supported |
| O-011 | SC-009 | EF-06 (nessun AC) | Esito previsto per stato non valido: non definito | unknown | F-010 | unresolved |
| O-012 | SC-010 | AC-10 (EF-07) e EF-07 | Errore `ODP_DOWNPAYMENT_IN_CORSO` alla richiesta concorrente; nessuna seconda valorizzazione riuscita; status HTTP non verificato | not-applicable | F-011, F-017 | supported |
| O-013 | SC-011 | AC-11 (EF-08) | Errore `ODP_TOKEN_SCADUTO`; status HTTP non verificato | not-applicable | F-012, F-017 | supported |
| O-014 | SC-012 | AC-12 (EF-09) | Errore `ODP_TOKEN_NON_AUTORIZZATO`; status HTTP non verificato | not-applicable | F-013, F-017 | supported |

## Data requirements
| Data id | Scenario id | Parameter and meaning | Constraints and relationships | Required entity state | Evidence ids |
| --- | --- | --- | --- | --- | --- |
| D-001 | SC-001, SC-002, SC-003, SC-004, SC-005, SC-008, SC-010, SC-011, SC-012 | PD con DOWNPAYMENT: opzione con rata acconto e rata saldo (con relativi NAV), entita di riferimento delle richieste. Nessun letterale nello step | Pagatore uguale al debitore; totale dell'opzione = acconto + saldo; per SC-002 `minAmount` della rata acconto = 1 eurocent; per SC-003 `maxAmount` = totale opzione - 1 eurocent | PD e DOWNPAYMENT esistenti; opzione e rata acconto valorizzabili (non ancora valorizzate) | F-001, F-002, F-016 |
| D-002 | SC-001, SC-002, SC-004 | Importo minimo ammesso per la rata acconto (`minAmount`, in eurocent) | Intero positivo <= importo massimo; SC-002: valore fissato dall'AF-01 = 1; SC-004: l'importo scelto (D-004) deve essere strettamente inferiore | Proprieta della rata acconto di D-001 | F-002, F-003, F-005 |
| D-003 | SC-001, SC-002, SC-003, SC-005 | Importo massimo ammesso per la rata acconto (`maxAmount`, in eurocent) | Intero >= importo minimo; SC-003: = totale opzione - 1 eurocent (relazione fissata dall'AF-02); SC-005: l'importo scelto (D-004) deve essere strettamente superiore | Proprieta della rata acconto di D-001 | F-002, F-004, F-006 |
| D-004 | SC-001, SC-002, SC-004, SC-005 | Importo di acconto scelto dal Touchpoint (`amount`, in eurocent) | SC-001: D-002 <= valore <= D-003; SC-002: = 1 (AF-01); SC-004: < D-002; SC-005: > D-003. In SC-003 l'importo scelto e definito dalla sola relazione "pari all'importo massimo ammesso" | Nessuno (input del Touchpoint) | F-002, F-003, F-005, F-006 |
| D-005 | SC-007 | PD con DOWNPAYMENT di D-001 ma pagatore diverso dal debitore | Ruolo distinto da D-001 (che richiede pagatore = debitore): stessa PD non utilizzabile per entrambi | PD e DOWNPAYMENT esistenti e valorizzabili | F-008 |
| D-006 | SC-008 | NAV non associato alla rata acconto dell'opzione di D-001 | Il NAV deve differire da quello della rata acconto; il resto dello stato come D-001 | PD e DOWNPAYMENT di D-001 esistenti | F-009 |

## Questions
| Question id | Scenario id | Missing detail or conflict | Human decision and scope | State |
| --- | --- | --- | --- | --- |
| Q-001 | SC-009 | EF-06: esito previsto (frase troncata "restituisce l'esito previsto;") e stati non validi non definiti | Risposta umana verbatim: "non presente" (richiesta di delega del 2026-12-16). Nessun esito definito: EF-06 resta copertura mancante (`funzionale-aperto`), nessuno scenario | answered |
| Q-002 | SC-001, SC-002, SC-003 | La postcondizione e troncata ("…saldo residuo; "): c'e un seguito non riportato? | Non ancora posta all'umano: la parte dichiarata e coperta, il seguito non e noto. Non blocca le verifiche dichiarate | open |
| Q-003 | SC-010, SC-011, SC-012 | Status HTTP di EF-07/08/09 non definiti nello UC | Risposta umana verbatim: nessuno status fornito (richiesta di delega del 2026-12-16). Si verificano solo i codici `ODP_*` dello UC | answered |

## Readiness
Stato `incomplete`. Supportati dallo UC come unica fonte: SC-001..SC-008 e SC-010..SC-012 (azioni, esiti, AC, postcondizione dichiarata). Copertura mancante: SC-009 (EF-06, esito e stati non validi non definiti; Q-001 risposta "non presente"); il seguito della postcondizione troncata (Q-002, aperta, non bloccante per le verifiche dichiarate). La postcondizione e verificabile solo tramite la risposta dell'operazione: copertura parziale. Nessuna esecuzione ne verifica su ambiente eseguita.

Rilievo implementativo: Passo 1, endpoint `PATCH v2/debt-positions/{debt-position-id}/payment-options/{paymentoption-id}/installments/{notice-number}`, e passo 3, `setupDownPayment`: dettagli realizzativi; gli step usano le parole funzionali dello UC. Fonte: S-001. Proposta: usarli nella fase di implementazione.
Rilievo implementativo: Come preparare/osservare le precondizioni 1-4 (PD e DOWNPAYMENT esistenti e valorizzabili, pagatore = debitore, importo scelto). Fonte: nessuna. Proposta: preparazione nella fase di implementazione; nessun Given aggiunto per verificarle.
Rilievo implementativo: Come indurre le anomalie di SC-006 (PD inesistente), SC-007 (pagatore diverso dal debitore), SC-008 (NAV non associato), SC-010 (richiesta concorrente), SC-011/SC-012 (token scaduto / non autorizzato). Fonte: nessuna. Proposta: a carico dell'implementazione.
Rilievo implementativo: Come osservare "la valorizzazione non si completa" (EF-01), "non esegue una seconda valorizzazione riuscita" (EF-07) e lo stato persistito della DOWNPAYMENT (postcondizione). Fonte: S-001. Proposta: scegliere l'osservazione in implementazione.
Rilievo implementativo: Unita dell'importo: lo UC scrive `minAmount` = 1 eurocent e `amount` = 1, e AF-01 "0,01 €"; gli step usano "eurocent" (interpretazione coerente con AF-01/AF-02). Fonte: S-001. Proposta: confermare in implementazione l'unita del campo `amount`.
Rilievo implementativo: AF-01 e AF-02 cambiano solo i valori (stesso percorso e stessi passi del FP): sono varianti dati dichiarate come AF; la tracciabilita e conservata. Fonte: S-001. Proposta: valutare con chi mantiene lo UC se riclassificarle.
Rilievo implementativo: La precondizione 3 (pagatore = debitore) vale per FP/AF e EF-04 la nega come anomalia; gli scenari EF omettono solo la precondizione che costituiscono. Fonte: S-001. Proposta: eventualmente riformulare la precondizione nello UC.
Rilievo implementativo: Lo UC indica come attore principale pagoPA mentre il flusso e avviato dal Touchpoint; gli step usano il Touchpoint come attore delle azioni. Fonte: S-001. Proposta: nessuna azione.
