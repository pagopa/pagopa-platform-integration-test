---
schema: uc-translation-report/v1
artifact: translation-report
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-003"
uc_id: "UC-PAYOPT-003"
uc_slug: "uc-payopt-003"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-003 - Attivare il pagamento.md"
uc_revision: "unknown"
environment: unknown
revision: 1
updated_at: "2026-12-17T09:26:02+01:00"
derived_from:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/01-context.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/02-test-data.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-003/UC-PAYOPT-003/20261217-01/03-feature-report.md"
    revision: 1
findings: 15
proposals: 0
---

# REPORT uc-payopt-003

## README
Questo file raccoglie, a valle della traduzione UC -> feature, i dubbi, le
criticita, gli open point e le friction emersi mentre si creava la feature
`uc-payopt-003`. Non e una specifica, non e un report del workflow `uc-workflow/v1`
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
come `report_traduzione_uc-payopt-003.md#FND-001`.

## uc-payopt-003
Quindici finding: 6 `implementativo` (FND-001..FND-006), 4 `funzionale-aperto` (FND-007..FND-010), 1 `dato` (FND-011) e 4 `friction` (FND-012..FND-015). Toccano tutti e sei gli scenari di `src/integration/OdP/features/FEAT_003_OdP_Attivazione_pagamento.feature` (`odp_003_01`..`odp_003_06`): i placeholder dati sono in tutti; le lacune funzionali coprono dati dell'avviso e postcondizione (scenari 01-03), il tipo di rata e gli esiti generici (scenari 04-06). Nessuna documentazione funzionale e nessuna fonte dati sono state fornite. La feature e una bozza.

### FND-001
- **Tipo**: implementativo
- **Riferimento**: UC-PAYOPT-003, flusso principale passo 1; scenario `odp_003_01` (e AF-01/AF-02 negli scenari 02 e 03)
- **Dubbio o criticita**: lo UC cita «la primitiva di attivazione prevista dal flusso di pagamento pagoPA» senza nominarla e senza indicare i parametri di input.
- **Fonte**: nessuna
- **Proposta**: chi implementa individua la primitiva e i suoi parametri; chi mantiene lo UC puo indicarla o rimandare alla documentazione.
- **Effetto sulla feature**: nessuno (lo step e scritto con parole funzionali e senza il riferimento alla primitiva)

### FND-002
- **Tipo**: implementativo
- **Riferimento**: Precondizioni 1, 2 e 3; Contesto e Given «la valorizzazione della rata acconto è stata completata» (scenari 01, 04, 05, 06)
- **Dubbio o criticita**: come individuare la rata, verificarne l'appartenenza a un'opzione di pagamento e stabilire che la valorizzazione dell'acconto sia completata prima dell'attivazione.
- **Fonte**: nessuna
- **Proposta**: preparazione o osservazione dello stato a cura dell'implementazione, senza anticipare operazioni di business non previste dallo UC.
- **Effetto sulla feature**: nessuno

### FND-003
- **Tipo**: implementativo
- **Riferimento**: EF-01, EF-02, EF-03; scenari `odp_003_04`, `odp_003_05`, `odp_003_06`
- **Dubbio o criticita**: come ottenere una rata scaduta, in stato non pagabile («stato bloccante») o appartenente a un'opzione resa non pagabile dal pagamento di un'alternativa (con l'eventuale pagamento dell'alternativa come effetto sull'ambiente).
- **Fonte**: nessuna
- **Proposta**: definire in fase implementativa come reperire o indurre ciascuno stato, tenendo conto degli effetti collaterali sui dati di test.
- **Effetto sulla feature**: placeholder `__TODO_D004__`, `__TODO_D005__`, `__TODO_D006__` (vedi FND-011)

### FND-004
- **Tipo**: implementativo
- **Riferimento**: Flusso principale passi 2-5 e passo 6; AC-02; scenari `odp_003_01`, `odp_003_02`
- **Dubbio o criticita**: inoltro all'EC, individuazione e verifica della rata e blocco della posizione sono controlli interni, non osservabili dal Touchpoint: non sono step e il blocco della posizione non e verificato; la provenienza dei dati avviso «ricevuti dall'Ente Creditore» (passo 6) non e verificabile dal Touchpoint; resta da definire come osservare «senza una richiesta di valorizzazione acconto» (AC-02).
- **Fonte**: nessuna
- **Proposta**: valutare in fase implementativa un'osservazione indiretta (per esempio lato EC) solo se lo UC lo richiede; nessuna verifica inventata.
- **Effetto sulla feature**: check non coperto (blocco della posizione e provenienza dei dati dall'EC); per AC-02 lo step e scritto con la formulazione dello UC

### FND-005
- **Tipo**: implementativo
- **Riferimento**: Attori secondari «GPD (quando applicabile)»
- **Dubbio o criticita**: nessun passo, AF, EF o AC dello UC riguarda il GPD; non e chiaro quando sia applicabile ne se serva una preparazione dello scenario.
- **Fonte**: nessuna
- **Proposta**: chiarire in fase implementativa se il GPD richiede predisposizioni; un attore secondario non e di per se una precondizione.
- **Effetto sulla feature**: nessuno

### FND-006
- **Tipo**: implementativo
- **Riferimento**: Suite `OdP` (tipo integration); percorso `src/integration/OdP/features/`
- **Dubbio o criticita**: la suite `OdP` non compare nella tabella «Integration» del README ne risultano documentati configurazione, ambiente di esecuzione o runner dedicati; README consultato solo nelle sezioni «Integration test», «Suite disponibili», «Convenzioni Gherkin» e «Linee guida per i tag».
- **Fonte**: `README.md`
- **Proposta**: chi implementa verifichi configurazione e selezione dei tag per la suite; chi mantiene il README valuti di documentarla.
- **Effetto sulla feature**: nessuno

### FND-007
- **Tipo**: funzionale-aperto
- **Riferimento**: AC-01, AC-02, AC-03 e passo 6; scenari `odp_003_01`, `odp_003_02`, `odp_003_03`
- **Dubbio o criticita**: lo UC parla di «dati dell'avviso» senza indicare quali proprieta siano da verificare ne dove siano definite; la risposta umana (Q-001) e vuota.
- **Fonte**: S-002 del contesto (risposta umana vuota); `01-context.md#F-010`
- **Proposta**: indicare le proprieta attese (ed eventualmente il riferimento alla specifica) oppure confermare che basti la presenza.
- **Effetto sulla feature**: check non coperto (proprieta dei dati dell'avviso); si verifica solo `la risposta contiene i dati dell'avviso da pagare`

### FND-008
- **Tipo**: funzionale-aperto
- **Riferimento**: Postcondizioni; scenari `odp_003_01`, `odp_003_02`, `odp_003_03`; Q-004
- **Dubbio o criticita**: la postcondizione termina con «;» (testo forse troncato, altre postcondizioni mancanti) e i «dati necessari per procedere al pagamento» non sono definiti; l'osservazione e solo indiretta.
- **Fonte**: nessuna
- **Proposta**: chi mantiene lo UC completi o confermi la postcondizione e definisca i dati necessari.
- **Effetto sulla feature**: check non coperto oltre al testo dichiarato; lo step `il Touchpoint ha ricevuto i dati necessari per procedere al pagamento` e scritto come nello UC

### FND-009
- **Tipo**: funzionale-aperto
- **Riferimento**: EF-02, EF-03, AC-05, AC-06; scenari `odp_003_05`, `odp_003_06`; EF-01 / AC-04 per confronto
- **Dubbio o criticita**: EF-01 indica un codice (`PAA_PAGAMENTO_SCADUTO`), mentre EF-02 ed EF-03 hanno solo un esito generico («attivazione non completata», «nessuna conferma positiva»); la risposta umana (Q-002) e vuota. Cio che il Touchpoint riceve in alternativa non e definito.
- **Fonte**: S-002 del contesto (risposta umana vuota)
- **Proposta**: indicare l'esito atteso (codice o messaggio) per EF-02 ed EF-03 se si vuole verificarlo.
- **Effetto sulla feature**: check non coperto (codice o messaggio di errore); si verifica solo `il Touchpoint non riceve una risposta di attivazione riuscita`

### FND-010
- **Tipo**: funzionale-aperto
- **Riferimento**: EF-01, EF-02, EF-03, AC-04, AC-05, AC-06; scenari `odp_003_04`, `odp_003_05`, `odp_003_06`; Q-005
- **Dubbio o criticita**: le EF sono ancorate al passo 3 del flusso principale (rata acconto valorizzata), ma gli AC non indicano il tipo di rata; non e chiaro se valgano anche per rate SINGLE e INSTALLMENTS.
- **Fonte**: nessuna
- **Proposta**: confermare se le EF si applicano ai tre tipi di rata; in tal caso si potranno aggiungere casi con le stesse verifiche.
- **Effetto sulla feature**: gli scenari 04-06 usano la rata acconto e il Given sulla valorizzazione, per mappatura del flusso principale; copertura per SINGLE e INSTALLMENTS non coperta

### FND-011
- **Tipo**: dato
- **Riferimento**: Requisiti D-001..D-006; scenari `odp_003_01`..`odp_003_06`
- **Dubbio o criticita**: nessuna fonte dati; nessun record applicabile nel catalogo `docs/use-cases/test-data/` (solo Checkout). Le rate richieste (acconto pagabile e valorizzata, SINGLE, INSTALLMENTS, scaduta, in stato non pagabile, di un'opzione resa non pagabile) sono irrisolte; gli stati «bloccanti» di EF-02 non sono elencati nello UC.
- **Fonte**: nessuna (`02-test-data.md`)
- **Proposta**: fornire una fonte dati con le rate adatte e la loro disponibilita nell'ambiente, o un'approvazione di candidati.
- **Effetto sulla feature**: placeholder `__TODO_D001__`, `__TODO_D002__`, `__TODO_D003__`, `__TODO_D004__`, `__TODO_D005__`, `__TODO_D006__` (uno per scenario)

### FND-012
- **Tipo**: friction
- **Riferimento**: Precondizione 3; scenari 01-06
- **Dubbio o criticita**: la precondizione 3 e condizionata («per una rata acconto») e vale solo per il flusso principale, non per AF-01 (SINGLE, senza valorizzazione) ne AF-02 (INSTALLMENTS).
- **Fonte**: UC-PAYOPT-003, Precondizioni; AF-01; AF-02
- **Proposta**: chi mantiene lo UC valuti una formulazione riferita al solo flusso principale.
- **Effetto sulla feature**: il Given sulla valorizzazione e solo negli scenari 01, 04, 05, 06; assente negli scenari 02 e 03

### FND-013
- **Tipo**: friction
- **Riferimento**: Attore principale
- **Dubbio o criticita**: l'attore principale e `pagoPA`, ma il flusso e avviato e osservato dal Touchpoint, che figura come attore secondario.
- **Fonte**: UC-PAYOPT-003, Attori
- **Proposta**: chi mantiene lo UC valuti se l'attore principale sia il Touchpoint.
- **Effetto sulla feature**: nessuno (il Touchpoint e il soggetto di azione e verifiche)

### FND-014
- **Tipo**: friction
- **Riferimento**: Tag di esecuzione; tutti gli scenari; verifica delle parole chiave
- **Dubbio o criticita**: il profilo impone un tag tra `@runnable`, `@skip` e `@broken`; non essendo i dati risolti, l'analista ha scelto `@skip` per evitare un'esecuzione con placeholder. Inoltre il comando `behave --lang-help it` non e stato eseguibile (comando non riconosciuto), quindi le parole chiave italiane non sono verificate con lo strumento.
- **Fonte**: `.github/profiles/gherkin.profile.yaml`
- **Proposta**: sostituire `@skip` con `@runnable` dopo la risoluzione dei dati e l'implementazione; verificare le parole chiave con il comando o con il parser della suite.
- **Effetto sulla feature**: tutti gli scenari `@skip`

### FND-015
- **Tipo**: friction
- **Riferimento**: Identita della run (`uc_revision`) e conferme umane
- **Dubbio o criticita**: la revisione dello UC e `unknown` e le conferme umane (identita, percorsi, risposte del form) sono state riportate dall'orchestratore, senza riferimento umano diretto; la ripresa non potra verificare che lo UC sia invariato tramite una revisione.
- **Fonte**: `00-run.md` (Q-003)
- **Proposta**: assegnare una revisione allo UC e registrare conferma umana diretta alla ripresa.
- **Effetto sulla feature**: nessuno

---

## PROPOSTE DI SCENARI NON COPERTI DALLO UC
Nessuno
