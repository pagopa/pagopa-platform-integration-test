---
schema: uc-translation-report/v1
artifact: translation-report
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-004"
uc_id: "UC-PAYOPT-004"
uc_slug: "uc-payopt-004"
run_id: "20261217-01"
uc_input: "src/integration/OdP/UC-PAYOPT-004 - Gestire il pagamento del saldo residuo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
updated_at: "2026-12-17T09:41:58+01:00"
derived_from:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/01-context.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/02-test-data.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-004/UC-PAYOPT-004/20261217-01/03-feature-report.md"
    revision: 1
findings: 19
proposals: 0
---

# REPORT uc-payopt-004

## README
Questo file raccoglie, a valle della traduzione UC -> feature, i dubbi, le
criticita, gli open point e le friction emersi mentre si creava la feature
`uc-payopt-004`. Non e una specifica, non e un report del workflow `uc-workflow/v1`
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
come `report_traduzione_uc-payopt-004.md#FND-001`.

## uc-payopt-004
19 finding: 7 implementativi (FND-001..005, FND-008, FND-019), 1 dato (FND-009), 7 funzionali-aperti (FND-010..016), 4 friction (FND-006, FND-007, FND-017, FND-018). Toccano tutti gli scenari della feature `FEAT_004_OdP_Pagamento_saldo_residuo.feature` (`@odp_004_01`..`@odp_004_05`); in particolare i funzionali-aperti riguardano SC-001..SC-003 (FND-010, 011, 014, 015, 016) e SC-004/SC-005 (FND-011, 012, 013). Nessuno ha impedito di scrivere la feature, che resta una bozza per `__TODO_D001__` e per le lacune funzionali non bloccanti. Nessuna proposta di scenario: nessuna documentazione oltre allo UC.

### FND-001
- **Tipo**: implementativo
- **Riferimento**: Flusso principale passo 1; `@odp_004_01`, `@odp_004_02`, `@odp_004_03`
- **Dubbio o criticita**: lo UC cita l'operazione `searchPaymentOptions`; la feature usa «richiede a pagoPA le opzioni associate all'avviso» senza nome di operazione, parametri o endpoint. Anche l'attivazione (passo 6) non indica l'operazione.
- **Fonte**: UC, Flusso principale passi 1 e 6
- **Proposta**: la fase implementativa mappa gli step sulle chiamate corrispondenti e sui loro parametri.
- **Effetto sulla feature**: nessuno

### FND-002
- **Tipo**: implementativo
- **Riferimento**: Precondizione 4; Contesto, terzo Given («l'EC mantiene la responsabilità della pagabilità del saldo»), tutti gli scenari
- **Dubbio o criticita**: la precondizione non e uno stato osservabile ne preparabile di un'entita (e una responsabilita dell'EC). E stata mantenuta come Given per non eliminare una precondizione esplicita dello UC.
- **Fonte**: UC, Precondizioni
- **Proposta**: implementarla come step documentale senza azione; il titolare dello UC valuta se spostarla in una nota.
- **Effetto sulla feature**: nessuno

### FND-003
- **Tipo**: implementativo
- **Riferimento**: Precondizioni 1, 2 e 3; Contesto e Given di tutti gli scenari
- **Dubbio o criticita**: come predisporre o osservare una PD con DOWNPAYMENT, acconto pagato e rata saldo nello stato richiesto (incluso «importo maggiore di 1 cent» in SC-001) non e documentato. Il Contesto non nomina l'avviso, che e identificato nel primo When di ogni scenario (`"__TODO_D001__"`): l'implementazione deve legare lo stato predisposto al medesimo avviso.
- **Fonte**: nessuna
- **Proposta**: la fase implementativa definisce la predisposizione per avviso; i valori vengono dal report dati.
- **Effetto sulla feature**: nessuno

### FND-004
- **Tipo**: implementativo
- **Riferimento**: EF-01 ed EF-02; `@odp_004_04`, `@odp_004_05`
- **Dubbio o criticita**: come indurre un saldo non pagabile e un saldo scaduto, e come osservare «non riceve una risposta di attivazione riuscita», non e documentato.
- **Fonte**: nessuna
- **Proposta**: demandare alla fase implementativa; nessun intervento sullo UC.
- **Effetto sulla feature**: nessuno

### FND-005
- **Tipo**: implementativo
- **Riferimento**: AF-02; `@odp_004_03`, Given «l'opzione ha minAmount pari a 1 eurocent»
- **Dubbio o criticita**: `minAmount` e un nome di campo tecnico, mantenuto alla lettera nello step perche definisce la condizione dell'AF. Il significato e il campo di appartenenza non sono documentati.
- **Fonte**: UC, AF-02
- **Proposta**: la fase implementativa lo mappa sul campo corrispondente; il titolare dello UC chiarisce il significato (vedi FND-015).
- **Effetto sulla feature**: nessuno

### FND-006
- **Tipo**: friction
- **Riferimento**: AF-01 e AF-02; `@odp_004_02`, `@odp_004_03`
- **Dubbio o criticita**: entrambe le AF cambiano solo valori rispetto al flusso principale (stessi passi, stesso esito positivo): classificazione come flusso alternativo errata, sono varianti dati. Mantenute come scenari distinti con tracciabilita AF-01/AF-02, e non come righe di un outline dell'FP, perche portano stati iniziali eterogenei (relazione con il totale dell'opzione, `minAmount` solo in AF-02) che una colonna di Examples nasconderebbe e perche la precondizione 3 (importo > 1 cent) e specifica dell'FP.
- **Fonte**: UC, AF-01, AF-02, Precondizione 3
- **Proposta**: il titolare dello UC li riclassifica come varianti dati dell'FP oppure conferma che sono percorsi distinti; con la riclassificazione la feature va rigenerata con un outline (colonne acconto, saldo, `minAmount`).
- **Effetto sulla feature**: nessuno (due scenari distinti invece di righe di outline)

### FND-007
- **Tipo**: friction
- **Riferimento**: Attore principale e Attori secondari; soggetti degli step
- **Dubbio o criticita**: l'attore principale e pagoPA, ma le azioni dei passi 1 e 6 sono del Touchpoint (attore secondario): i soggetti degli step seguono i passi del flusso. «PD», «DOWNPAYMENT», «EC», «GPD», «avviso» non sono definiti nello UC e restano non tradotti.
- **Fonte**: UC, intestazione e Flusso principale
- **Proposta**: il titolare dello UC verifica l'attore principale e fornisce un glossario.
- **Effetto sulla feature**: nessuno

### FND-008
- **Tipo**: implementativo
- **Riferimento**: Suite `OdP`, intero UC
- **Dubbio o criticita**: la suite `OdP` non compare nel README (Configurazione > Integration test, Suite disponibili > Integration): runner, configurazione, ambiente e subscription key non sono documentati per questa suite. `TARGET_ENV` ha default `uat` per le suite sotto `src/integration/` ma non e stato applicato come requisito.
- **Fonte**: README, sezioni consultate (non evidenza funzionale)
- **Proposta**: la fase implementativa chiarisce configurazione e ambiente della suite.
- **Effetto sulla feature**: nessuno

### FND-009
- **Tipo**: dato
- **Riferimento**: D-001 (identificativo dell'avviso con PD e stati richiesti); SC-001..SC-005, C-001..C-005; placeholder `__TODO_D001__` in tutti gli scenari
- **Dubbio o criticita**: nessuna fonte dati; nessun candidato pertinente in `docs/use-cases/test-data/` (solo il catalogo `checkout`, senza corrispondenze). Per ogni scenario serve un avviso con uno stato diverso (saldo pagabile > 1 cent; saldo di 1 eurocent; acconto di 0,01 € con `minAmount` di 1 eurocent; saldo non pagabile; saldo scaduto). Le proprieta che identificano un avviso non sono definite dallo UC.
- **Fonte**: nessuna (`02-test-data.md`)
- **Proposta**: il titolare dei dati fornisce un catalogo o i valori; se servono piu campi per identificare l'avviso, il contesto estende i requisiti.
- **Effetto sulla feature**: placeholder `__TODO_D001__` in tutti gli scenari, con commento dei dati irrisolti

### FND-010
- **Tipo**: funzionale-aperto
- **Riferimento**: AC-02, Flusso principale passo 9, postcondizione; Q-002; `@odp_004_01`
- **Dubbio o criticita**: i «dati dell'avviso» restituiti al Touchpoint non hanno proprieta, valori o fonte. La feature verifica «con i dati dell'avviso» come scritto dallo UC.
- **Fonte**: UC, AC-02
- **Proposta**: il titolare dello UC elenca le proprieta da verificare e dove sono definite.
- **Effetto sulla feature**: check non coperto (AC-02 parziale)

### FND-011
- **Tipo**: funzionale-aperto
- **Riferimento**: Postcondizioni, EF-02; Q-003, Q-005; `@odp_004_01..03`, `@odp_004_05`
- **Dubbio o criticita**: la postcondizione e il testo di EF-02 terminano con «;»: possibile testo mancante. La postcondizione e osservabile solo indirettamente tramite la risposta di attivazione.
- **Fonte**: UC, Postcondizioni ed EF-02
- **Proposta**: il titolare dello UC completa o conferma la chiusura dei due elementi.
- **Effetto sulla feature**: check non coperto (eventuali verifiche aggiuntive)

### FND-012
- **Tipo**: funzionale-aperto
- **Riferimento**: EF-01, AC-05; Q-004; `@odp_004_04`
- **Dubbio o criticita**: lo «stato bloccante» non e definito e l'esito per il Touchpoint e solo «non riuscita» (diversamente da EF-02, che indica `PAA_PAGAMENTO_SCADUTO`). AC-05 copre entrambi gli EF: la verifica comune e in entrambi gli scenari e il codice di errore solo in EF-02, senza estenderlo a EF-01.
- **Fonte**: UC, EF-01, EF-02, AC-05
- **Proposta**: il titolare dello UC definisce gli stati bloccanti e l'esito atteso di EF-01.
- **Effetto sulla feature**: check non coperto (esiti di EF-01 oltre l'assenza di una risposta riuscita)

### FND-013
- **Tipo**: funzionale-aperto
- **Riferimento**: EF-01, EF-02 (passo 8) vs Flusso principale passi 3-4; Q-006; `@odp_004_04`, `@odp_004_05`
- **Dubbio o criticita**: gli EF si verificano al passo 8, ma i passi 3-4 restituiscono il saldo pagabile: lo UC non dice come il saldo diventi non pagabile al passo 8 ne se la ricerca (passi 1-5) vada riprodotta negli EF. Gli scenari contengono la sola richiesta di attivazione, con il saldo non pagabile come stato iniziale.
- **Fonte**: UC, Flusso principale ed EF
- **Proposta**: il titolare dello UC chiarisce la sequenza degli EF; se la ricerca va riprodotta, gli scenari vanno rigenerati.
- **Effetto sulla feature**: scelta di struttura da riconfermare (ricerca non riprodotta negli EF)

### FND-014
- **Tipo**: funzionale-aperto
- **Riferimento**: Precondizione 3 vs AF-01 e AF-02; Q-007; `@odp_004_02`, `@odp_004_03`
- **Dubbio o criticita**: la precondizione 3 («importo maggiore di 1 cent») contrasta con AF-01 (saldo di 1 eurocent). La precondizione e letta come specifica dell'FP; nei Given di AF-01/AF-02 restano «valorizzata e pagabile».
- **Fonte**: UC, Precondizione 3, AF-01
- **Proposta**: il titolare dello UC conferma la lettura o riformula la precondizione.
- **Effetto sulla feature**: nessuno (lettura adottata, non confermata)

### FND-015
- **Tipo**: funzionale-aperto
- **Riferimento**: AF-02 vs AC-04; Q-008; `@odp_004_03`
- **Dubbio o criticita**: AF-02 cita `minAmount` = 1 eurocent e non la pagabilita; AC-04 non cita `minAmount` e condiziona l'esito positivo alla pagabilita. I valori (0,01 € e 1 eurocent) coincidono; il significato di `minAmount` non e documentato.
- **Fonte**: UC, AF-02, AC-04
- **Proposta**: il titolare dello UC allinea AF-02 e AC-04 e chiarisce `minAmount`.
- **Effetto sulla feature**: nessuno (Given con `minAmount` e pagabilita, come da entrambi)

### FND-016
- **Tipo**: funzionale-aperto
- **Riferimento**: Flusso principale passo 1; Q-009
- **Dubbio o criticita**: dopo `searchPaymentOptions` compare una parentesi aperta non chiusa: possibile testo mancante.
- **Fonte**: UC, Flusso principale passo 1
- **Proposta**: il titolare dello UC completa il passo.
- **Effetto sulla feature**: nessuno (step scritto con le parole dello UC)

### FND-017
- **Tipo**: friction
- **Riferimento**: Tag di esecuzione; tutti gli scenari
- **Dubbio o criticita**: lo stato di esecuzione non era indicato. Tutti gli scenari hanno `@skip`, scelta dell'analista per una bozza con placeholder e senza step implementati, invece di assumere `@runnable`. Nessuna domanda e stata posta.
- **Fonte**: profilo Gherkin, tag di esecuzione
- **Proposta**: il QA engineer o l'umano passa a `@runnable` quando dati e step sono pronti.
- **Effetto sulla feature**: tag `@skip` su tutti gli scenari

### FND-018
- **Tipo**: friction
- **Riferimento**: Verifica delle parole chiave italiane
- **Dubbio o criticita**: `behave --lang-help it` non e eseguibile nell'ambiente dell'analista (`behave` non installato, CommandNotFound). Le parole chiave (`Funzionalità`, `Contesto`, `Scenario`, `Dato che`, `Quando`, `Allora`, `E`) sono quelle degli esempi italiani di README e instructions, non verificate dal comando.
- **Fonte**: nessuna
- **Proposta**: controllare la feature con il parser Behave in fase implementativa.
- **Effetto sulla feature**: nessuno

### FND-019
- **Tipo**: implementativo
- **Riferimento**: Step di attivazione; `@odp_004_01..03` vs `@odp_004_04`, `@odp_004_05`
- **Dubbio o criticita**: la richiesta di attivazione ha due testi: «richiede a pagoPA l'attivazione della rata saldo» (negli scenari con ricerca precedente, stesso avviso gia identificato) e «... dell'avviso "__TODO_D001__"» (negli EF, senza ricerca). Sono due binding distinti per la stessa azione funzionale.
- **Fonte**: UC, Flusso principale passo 6
- **Proposta**: implementare i due testi sulla stessa logica di attivazione; la sequenza dello scenario conserva l'avviso tra ricerca e attivazione.
- **Effetto sulla feature**: nessuno

---

## PROPOSTE DI SCENARI NON COPERTI DALLO UC
Nessuno. Nessuna documentazione oltre allo UC e nessuna fonte dati: non risulta alcun percorso documentato non coperto dallo UC.
