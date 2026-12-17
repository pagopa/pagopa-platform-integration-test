---
schema: uc-translation-report/v1
artifact: translation-report
producer_skill: uc-to-feature
task_id: "odp-uc-payopt-002"
uc_id: "UC-PAYOPT-002"
uc_slug: "uc-payopt-002"
run_id: "20261216-01"
uc_input: "src/integration/OdP/UC-PAYOPT-002 - Valorizzare l'opzione Acconto e Saldo.md"
uc_revision: "unknown"
environment: unknown
revision: 1
updated_at: "2026-12-16T15:30:00+01:00"
derived_from:
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/01-context.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/02-test-data.md"
    revision: 1
  - path: "docs/use-cases/workflow-runs/odp-uc-payopt-002/UC-PAYOPT-002/20261216-01/03-feature-report.md"
    revision: 1
findings: 13
proposals: 0
---

# REPORT uc-payopt-002

## README
Questo file raccoglie, a valle della traduzione UC -> feature, i dubbi, le
criticita, gli open point e le friction emersi mentre si creava la feature
`uc-payopt-002`. Non e una specifica, non e un report del workflow `uc-workflow/v1`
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
come `report_traduzione_uc-payopt-002.md#FND-001`.

## uc-payopt-002
13 finding: 6 implementativi (FND-001..FND-005, FND-013), 1 dato (FND-006), 2 funzionali-aperti (FND-007 EF-06, FND-008 postcondizione troncata) e 4 friction (FND-009..FND-012). Toccano gli scenari di `FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature`; FND-006 riguarda i token degli scenari `@odp_002_01..04`, FND-010 i tag di esecuzione di tutti gli scenari, FND-007 uno scenario assente (EF-06). Nessuna proposta di scenario: nessuna documentazione aggiuntiva e stata fornita.

### FND-001
- **Tipo**: implementativo
- **Riferimento**: Flusso principale passi 1 e 3; tutti gli scenari (When "il Touchpoint richiede a pagoPA la valorizzazione della rata acconto")
- **Dubbio o criticita**: lo UC cita l'endpoint `PATCH v2/debt-positions/{debt-position-id}/payment-options/{paymentoption-id}/installments/{notice-number}` e l'operazione `setupDownPayment` (flusso sincrono verso EC/GPD). Sono dettagli realizzativi.
- **Fonte**: UC-PAYOPT-002, passi 1 e 3
- **Proposta**: la fase di implementazione realizza il When con quell'endpoint; `setupDownPayment` riguarda l'interazione pagoPA-EC/GPD e non e osservabile dal Touchpoint
- **Effetto sulla feature**: nessuno (step scritti con parole funzionali)

### FND-002
- **Tipo**: implementativo
- **Riferimento**: Precondizioni 1-4; Given di tutti gli scenari
- **Dubbio o criticita**: come preparare o osservare PD e DOWNPAYMENT esistenti, opzione e rata acconto valorizzabili, pagatore = debitore, importo scelto disponibile al Touchpoint.
- **Fonte**: nessuna
- **Proposta**: predisposizione nella fase di implementazione; nessun Given aggiunto per verificarle e nessuna operazione di business anticipata
- **Effetto sulla feature**: nessuno

### FND-003
- **Tipo**: implementativo
- **Riferimento**: EF-03, EF-04, EF-05, EF-07, EF-08, EF-09; scenari `@odp_002_05`..`@odp_002_09`
- **Dubbio o criticita**: come indurre PD inesistente, pagatore diverso dal debitore, NAV non associato all'acconto, richiesta concorrente (stessa rata, due richieste), token scaduto e token privo di autorizzazione; come procurarsi i token senza esporre segreti.
- **Fonte**: nessuna
- **Proposta**: scegliere in implementazione generazione di identificativi, entita dedicate e gestione dei token tramite configurazione/segreti (README, sezione segreti)
- **Effetto sulla feature**: nessuno

### FND-004
- **Tipo**: implementativo
- **Riferimento**: EF-01 "la valorizzazione non si completa" (`@odp_002_03`), EF-07 "non esegue una seconda valorizzazione riuscita" (`@odp_002_08`), postcondizione "la DOWNPAYMENT risulta valorizzata" (`@odp_002_01`, `@odp_002_02`)
- **Dubbio o criticita**: lo UC non nomina un'interfaccia per osservare lo stato persistito della DOWNPAYMENT; la verifica passa dalla risposta o da un'osservazione ulteriore scelta in implementazione.
- **Fonte**: UC-PAYOPT-002, Postcondizioni, EF-01, EF-07
- **Proposta**: definire in implementazione come osservare l'assenza di valorizzazione o di una seconda valorizzazione; la postcondizione resta `partial` in Coverage
- **Effetto sulla feature**: nessuno; copertura parziale della postcondizione

### FND-005
- **Tipo**: implementativo
- **Riferimento**: AF-01 (`amount = 1`), AC-03, AC-04; scenari `@odp_002_01` e `@odp_002_02`
- **Dubbio o criticita**: lo UC scrive `minAmount = 1 eurocent` e `amount = 1`, e per AF-01 "0,01 €"; gli step usano "eurocent" come unita dell'importo scelto. Non e stabilito se il campo `amount` della richiesta sia in eurocent.
- **Fonte**: UC-PAYOPT-002, AF-01, AF-02, AC-03, AC-04
- **Proposta**: verificare l'unita in implementazione (coerente con l'interpretazione eurocent)
- **Effetto sulla feature**: nessuno (valore `1` con unita eurocent)

### FND-006
- **Tipo**: dato
- **Riferimento**: D-002, D-003, D-004 (token nei scenari `@odp_002_01`..`@odp_002_04`); D-001, D-005, D-006 (stati di entita senza token)
- **Dubbio o criticita**: nessuna fonte dati ("nessuna"). I token `__TODO_D002__` (importo minimo), `__TODO_D003__` (importo massimo; in AF-02 = totale - 1 eurocent) e `__TODO_D004__` (importo scelto: dentro i limiti, sotto il minimo o sopra il massimo) restano da sostituire; le entita D-001 (PD/DOWNPAYMENT valorizzabile, pagatore = debitore, anche con `minAmount` = 1 per AF-01 e `maxAmount` = totale - 1 per AF-02), D-005 (pagatore diverso dal debitore) e D-006 (NAV non associato) sono da reperire/predisporre. In AF-01 i valori `1` sono quelli dello UC, con idoneita e disponibilita non verificate. Il solo record del catalogo `docs/use-cases/test-data/` riguarda `checkout`: non applicabile, non letto.
- **Fonte**: nessuna
- **Proposta**: fornire una fonte dati o i valori per D-002/D-003/D-004 e le entita per D-001/D-005/D-006; poi sostituire i token e rimuovere i commenti di dato irrisolto
- **Effetto sulla feature**: placeholder `__TODO_D002__`, `__TODO_D003__`, `__TODO_D004__` con commento negli scenari 01-04; scenari in bozza

### FND-007
- **Tipo**: funzionale-aperto
- **Riferimento**: EF-06 (SC-009); nessuno scenario
- **Dubbio o criticita**: "Stato non valido: al passo 4 EC/GPD blocca la valorizzazione e restituisce l'esito previsto;" — la frase e troncata, l'esito e gli stati non validi (PD, opzione, rata) non sono definiti. Risposta umana verbatim: "non presente". Nessun AC.
- **Fonte**: UC-PAYOPT-002, EF-06; richiesta di delega del 2026-12-16
- **Proposta**: chi mantiene lo UC completa EF-06 (esito, eventuale status/codice e stati non validi) e aggiunge un AC; poi si ripete il task
- **Effetto sulla feature**: check non coperto: nessuno scenario per EF-06 (non si inventa l'esito)

### FND-008
- **Tipo**: funzionale-aperto
- **Riferimento**: Postcondizioni; `@odp_002_01`, `@odp_002_02`
- **Dubbio o criticita**: la postcondizione e troncata ("…importi di acconto e saldo residuo; "): un eventuale seguito non e noto (Q-002 aperta, non posta all'umano perche non bloccante). La parte dichiarata e verificata solo tramite la risposta.
- **Fonte**: UC-PAYOPT-002, Postcondizioni
- **Proposta**: completare o chiudere la frase nello UC
- **Effetto sulla feature**: check non coperto per l'eventuale seguito; postcondizione `partial`

### FND-009
- **Tipo**: friction
- **Riferimento**: AF-01, AF-02, AC-03, AC-04; `@odp_002_01` (riga 2) e `@odp_002_02`
- **Dubbio o criticita**: AF-01 e AF-02 cambiano solo i valori (stesso percorso e passi del FP): sono varianti dati dichiarate come AF. AF-01 e una riga dell'outline del FP (stesse verifiche); AF-02 e uno scenario separato perche AC-04 aggiunge la verifica esplicita del saldo di 1 eurocent. AC-04 "saldo 1 eurocent" e coerente con AF-02 (saldo 0,01 €). AC-01/AC-02, scritti per il FP, sono applicati alle due varianti.
- **Fonte**: UC-PAYOPT-002, AF-01, AF-02, AC-01..AC-04
- **Proposta**: valutare con chi mantiene lo UC se riclassificare AF-01/AF-02 come varianti dati; la tracciabilita e in Coverage
- **Effetto sulla feature**: nessuno

### FND-010
- **Tipo**: friction
- **Riferimento**: tag di esecuzione di tutti gli scenari; progressivo `002` del file
- **Dubbio o criticita**: lo stato di esecuzione non e stabilito; tutti gli scenari sono `@skip` in via provvisoria perche contengono token irrisolti e non hanno step implementati (nessuno stato eseguibile presunto). Il progressivo 002 e quello indicato dalla richiesta (`FEAT_001` esiste); non e verificata l'allocazione per UC-PAYOPT-003/004.
- **Fonte**: instructions Gherkin, sezione Tags e ADR-46
- **Proposta**: confermare `@skip` ora e passare a `@runnable` (o `@broken`) quando dati e step esistono; confermare il progressivo con il registro delle feature
- **Effetto sulla feature**: tag `@skip` su ogni scenario

### FND-011
- **Tipo**: friction
- **Riferimento**: Precondizione 3 vs EF-04; scenari `@odp_002_06` e gli altri
- **Dubbio o criticita**: la precondizione 3 ("il pagatore coincide con il debitore") e scritta come generale ma EF-04 la nega come anomalia. Interpretata come specifica del FP/AF: ogni EF omette solo la precondizione che costituisce la propria anomalia (EF-03: 1; EF-04: 3). Nessun Background per questo motivo.
- **Fonte**: UC-PAYOPT-002, Precondizioni 3, EF-04
- **Proposta**: riformulare la precondizione nello UC come propria del flusso principale
- **Effetto sulla feature**: nessuno

### FND-012
- **Tipo**: friction
- **Riferimento**: Intestazione dello UC (Attore principale: pagoPA); When di tutti gli scenari
- **Dubbio o criticita**: l'attore principale e pagoPA ma il flusso e avviato dal Touchpoint (passo 1); gli step usano il Touchpoint come soggetto delle azioni e pagoPA come soggetto delle risposte. Gli status HTTP di EF-07/08/09 non sono definiti: verificati solo i codici `ODP_*` (risposta umana, Q-003).
- **Fonte**: UC-PAYOPT-002, intestazione, passo 1, EF-07..EF-09
- **Proposta**: nessuna azione, o allineare l'intestazione dello UC
- **Effetto sulla feature**: nessuno

### FND-013
- **Tipo**: implementativo
- **Riferimento**: Contesto operativo; file `FEAT_002_OdP_Valorizzazione_acconto_e_saldo.feature`
- **Dubbio o criticita**: la tabella delle suite integration del README elenca `wisp`, `fdr` ed `ebollo`, non `OdP`: la configurazione, la selezione ambiente e il runner della suite `OdP` non sono documentati. Il comando `behave --lang-help it` non e disponibile nell'ambiente dell'analista (`behave` non nel PATH): le keyword italiane sono state prese dalle instructions.
- **Fonte**: README, sezioni Integration test e Suite disponibili; nessuna per il comando
- **Proposta**: documentare la suite `OdP` e verificare le keyword/parsing con `behave` fuori dall'analista
- **Effetto sulla feature**: nessuno

---

## PROPOSTE DI SCENARI NON COPERTI DALLO UC
Nessuno. Nessuna documentazione aggiuntiva e stata fornita e nessun percorso non coperto dallo UC e emerso.
