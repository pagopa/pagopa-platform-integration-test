---
schema: uc-translation-report/v1
artifact: translation-report
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-001"
uc_id: "UC-PAYOPT-001"
uc_slug: "uc-payopt-001"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-001 - Ricercare e verificare le opzioni di pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 1
updated_at: "2026-12-16T12:45:38+01:00"
derived_from:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/01-context.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/02-test-data.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-001/UC-PAYOPT-001/20261216-01/03-feature-report.md"
    revision: 1
findings: 15
proposals: 0
---

# REPORT uc-payopt-001

## README
Questo file raccoglie, a valle della traduzione UC -> feature, i dubbi, le
criticita, gli open point e le friction emersi mentre si creava la feature
`uc-payopt-001`. Non e una specifica, non e un report del workflow `uc-workflow/v1`
e non e una fonte per nessuna skill: la feature e stata scritta senza attendere
le risposte qui elencate.

Ogni voce e un **FINDING**, identificato da `FND-XXX`: un dubbio o un'osservazione
che non ha impedito di scrivere la feature, per lo piu di natura implementativa
(API da chiamare, URL, configurazione, componenti UI, tecnologia, come indurre
un errore o preparare uno stato). Servono alla fase successiva, quella
dell'implementazione Python/Behave. Ogni finding riporta `Tipo`
(`implementativo`, `dato`, `funzionale-aperto`, `friction`), `Riferimento`,
`Dubbio o criticita`, `Fonte`, `Proposta` ed `Effetto sulla feature`.

Dopo il separatore `---` sono elencate le **proposte di scenari non coperti
dallo UC**, identificate da `SP-XXX`: scenari suggeriti dalla documentazione ma
assenti dallo UC. Non sono nella feature e non vanno implementate senza che lo
UC li copra.

Gli id `FND-XXX` e `SP-XXX` sono locali a questo file e non vanno confusi con gli
F/S (evidenza e fonti) dei report `01-context.md` e `02-test-data.md`. Fuori da questo file citarli
come `report_traduzione_uc-payopt-001.md#FND-001`.

## uc-payopt-001
15 finding: 7 implementativi (FND-001, FND-003, FND-004, FND-005, FND-010, FND-012, FND-014), 1 dato (FND-002), 1 funzionale-aperto (FND-006), 6 friction (FND-007, FND-008, FND-009, FND-011, FND-013, FND-015). Toccano tutte le 11 definizioni di `FEAT_001_OdP_Ricerca_opzioni_di_pagamento.feature`; il solo funzionale aperto (FND-006, Q-004) riguarda lo scenario 02 (AF-01/AC-04). Nessuna proposta di scenario: nessuna documentazione ulteriore ammessa suggerisce percorsi non coperti dallo UC.

### FND-001
- **Tipo**: implementativo
- **Riferimento**: Precondizioni 2-3 e condizioni delle AF-01, AF-03..AF-08; scenari 01..08 (Given sullo stato della Posizione Debitoria)
- **Dubbio o criticita**: come predisporre e osservare su EC/GPD gli stati richiesti: DOWNPAYMENT con acconto pagabile e saldo non pagabile, acconto scaduto, alternativa mutuamente esclusiva pagata, sola SINGLE, solo INSTALLMENTS, SINGLE+INSTALLMENTS, piu SINGLE con scadenze differenti
- **Fonte**: nessuna
- **Proposta**: definire in fase implementativa fixture o preparazione dei dati; l'alternativa pagata (scenario 04) richiede uno stato gia pagato
- **Effetto sulla feature**: nessuno (i Given restano come da UC)

### FND-002
- **Tipo**: dato
- **Riferimento**: D-001, D-002, D-003; scenari 01..11
- **Dubbio o criticita**: nessun valore fornito per codice fiscale dell'Ente Creditore e Numero Avviso; nessuna fonte dati; l'unica raccolta del repository (Checkout) non e applicabile all'ambito OdP e non e stata proposta
- **Fonte**: nessuna (`02-test-data.md`)
- **Proposta**: fornire una fonte dati o valori di prova per OdP (EC e NAV per ciascuno stato richiesto, NAV inesistente)
- **Effetto sulla feature**: placeholder `__TODO_D001__`, `__TODO_D002__`, `__TODO_D003__` con commento in ogni scenario

### FND-003
- **Tipo**: implementativo
- **Riferimento**: Flusso principale passi 1-4; tutti gli scenari (step di ricerca)
- **Dubbio o criticita**: le operazioni `searchPaymentOptions` e `getPaymentOptions`, l'header `X-Id-Psp` (valore fisso, cablabile), `Request-Id`, l'instradamento EC/GPD al passo 2 e gli scambi interni dei passi 2-4 non sono nella feature, che usa parole funzionali; i passi 2-4 si osservano solo tramite l'esito
- **Fonte**: UC, Flusso principale passi 1-4
- **Proposta**: realizzarli nello step Python/Behave e nella configurazione della run
- **Effetto sulla feature**: nessuno

### FND-004
- **Tipo**: implementativo
- **Riferimento**: AF-01, passo 1; scenario 02
- **Dubbio o criticita**: come il pagatore diverso dal debitore e comunicato o stabilito: il passo 1 elenca solo identificativi EC/NAV e header `X-Id-Psp`
- **Fonte**: UC, passo 1 e AF-01
- **Proposta**: stabilirlo in fase implementativa; il Given resta "il pagatore e diverso dal debitore"
- **Effetto sulla feature**: nessuno

### FND-005
- **Tipo**: implementativo
- **Riferimento**: EF-01, EF-02, EF-03; scenari 09, 10, 11
- **Dubbio o criticita**: come provocare un NAV inesistente, un errore tecnico dell'EC e una risposta EC non conforme
- **Fonte**: nessuna
- **Proposta**: simulazione dell'EC o NAV dedicati in fase implementativa
- **Effetto sulla feature**: nessuno

### FND-006
- **Tipo**: funzionale-aperto
- **Riferimento**: AF-01, AC-04; scenario 02; Q-004 aperta nel registro
- **Dubbio o criticita**: la risposta umana "solo la downpayment" (nessuna altra opzione oltre DOWNPAYMENT) contraddice AF-01 (restituisce le altre opzioni escludendo DOWNPAYMENT) e AC-04 (DOWNPAYMENT assente). Con la sola DOWNPAYMENT e pagatore diverso dal debitore l'esito non e definito (nessuna opzione? errore?). Nessun lato scelto
- **Fonte**: UC AF-01 e AC-04; risposta umana Q-004
- **Proposta**: il proprietario dello UC e l'umano rivedano UC e/o risposta e si ripeta il task su una nuova `uc_revision`
- **Effetto sulla feature**: scenario 02 coperto come da UC (DOWNPAYMENT assente, risposta di ricerca disponibile), senza asserzioni sulle altre opzioni; copertura AF-01/AC-04 parziale

### FND-007
- **Tipo**: friction
- **Riferimento**: EF-02; scenario 10; Q-005
- **Dubbio o criticita**: l'esito atteso (500 Internal Server Error, ODP-103, PAA_SYSTEM_ERROR, "Errore generico") proviene dalla sola risposta umana, non dallo UC ne da documentazione
- **Fonte**: risposta umana Q-005
- **Proposta**: riportare l'esito nello UC o in una specifica
- **Effetto sulla feature**: Then con i valori dichiarati dall'umano

### FND-008
- **Tipo**: friction
- **Riferimento**: EF-01, AC-10; scenario 09
- **Dubbio o criticita**: l'errore di avviso/posizione inesistente non ha codice, stato o messaggio nello UC; AC-10 dice solo "un errore"
- **Fonte**: UC EF-01, AC-10
- **Proposta**: il proprietario dello UC aggiunga codice/stato se devono essere verificati
- **Effetto sulla feature**: verificata la sola natura dell'errore e l'assenza di risposta riuscita; nessun codice asserito

### FND-009
- **Tipo**: friction
- **Riferimento**: EF-03; scenario 11
- **Dubbio o criticita**: il codice `ODP_INVALID_CI_RESPONSE` e citato "nella Design Review", documento non fornito; stato HTTP e messaggio non specificati
- **Fonte**: UC EF-03
- **Proposta**: fornire la Design Review o completare lo UC
- **Effetto sulla feature**: verificato solo il codice dello UC

### FND-010
- **Tipo**: implementativo
- **Riferimento**: Postcondizione ("senza che la ricerca abbia avviato un pagamento"); scenari 01..08
- **Dubbio o criticita**: lo UC non indica un'interfaccia con cui osservare che nessun pagamento sia stato avviato
- **Fonte**: UC, Postcondizioni
- **Proposta**: definire come verificare l'assenza di pagamento oppure chiarire che non e un check richiesto
- **Effetto sulla feature**: check non coperto; postcondizione parziale (prima parte verificata)

### FND-011
- **Tipo**: friction
- **Riferimento**: AF-02; scenario 01 (SC-003)
- **Dubbio o criticita**: AF-02 coincide con la precondizione 3 per decisione umana (Q-003): stessi passi ed esito del FP, quindi e una AF classificata impropriamente (variante del FP); il suo "proprio stato di pagabilita" non aggiunge un valore diverso
- **Fonte**: UC AF-02; risposta umana Q-003
- **Proposta**: il proprietario dello UC valuti di riformulare o rimuovere AF-02
- **Effetto sulla feature**: AF-02 e AC-03 coperti nello scenario 01

### FND-012
- **Tipo**: implementativo
- **Riferimento**: AC-01..AC-09; scenari 01, 03..08
- **Dubbio o criticita**: la rappresentazione nella risposta di stati (pagabile, non pagabile, scaduto), importi (AC-02: verificata la sola presenza), rate e scadenze non e specificata; i valori attesi di rate e scadenze derivano dalla PD configurata
- **Fonte**: UC AC-01..AC-09
- **Proposta**: mappare i campi della risposta e il confronto con la configurazione in fase implementativa
- **Effetto sulla feature**: nessuno

### FND-013
- **Tipo**: friction
- **Riferimento**: tutti gli scenari; tag di esecuzione
- **Dubbio o criticita**: il tag di esecuzione e obbligatorio e non va presunto eseguibile: gli scenari sono bozze con placeholder e senza binding, quindi tutti `@skip` in via provvisoria
- **Fonte**: profilo Gherkin, instructions Gherkin, README "Linee guida per i tag"
- **Proposta**: l'umano confermi o aggiorni il tag quando dati e step sono pronti
- **Effetto sulla feature**: `@skip` su tutte le 11 definizioni

### FND-014
- **Tipo**: implementativo
- **Riferimento**: tutta la feature; suite `OdP`
- **Dubbio o criticita**: la suite `OdP` non compare tra le suite di integrazione del README (`wisp`, `fdr`, `ebollo`) e nel perimetro letto non ha configurazione o environment; l'ambiente e `unknown`
- **Fonte**: README, sezioni "Integration test" e "Integration"
- **Proposta**: predisporre configurazione, ambiente (`TARGET_ENV`) ed environment Behave in fase implementativa
- **Effetto sulla feature**: nessuno

### FND-015
- **Tipo**: friction
- **Riferimento**: AF-05, AC-05; scenario 05
- **Dubbio o criticita**: AF-05 parla di "una sola opzione SINGLE con una rata", AC-05 di "sole opzioni SINGLE" (plurale)
- **Fonte**: UC AF-05, AC-05
- **Proposta**: il proprietario dello UC allinei i due testi
- **Effetto sulla feature**: scenario scritto con la cardinalita dell'AF (una opzione)

---

## PROPOSTE DI SCENARI NON COPERTI DALLO UC
Nessuno
