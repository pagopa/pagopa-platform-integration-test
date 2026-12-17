# E2E FdR ibrido (FDR3 → FDR1)

Suite in costruzione (Jira PQ-905, ambiente UAT) per verificare che un flusso di rendicontazione pubblicato con la modalità nuova (FDR3) sia recuperabile dall'EC con la modalità legacy (FDR1).

## Stato attuale

Sono presenti solo i componenti sotto elencati. Il resto è pianificato e **non esiste ancora**: decodifica XML completa, confronti, step e hook Behave, workflow attivo, voce NRT. Esiste solo il workflow manuale della publisher, con cron commentato (vedi tabella). I test unitari della cartella sono stati eseguiti in locale il 14/12/2026: 603 passed (`flow_rules.py` 110, `legacy_soap.py` 94, `legacy_probe.py` 75, publisher 188, riga di comando della publisher 136), con trasporto e configurazione finti. Lo stesso giorno il dry-run della publisher per il 13/12/2026 ha prodotto le sei righe attese. Nessuna chiamata UAT è stata ancora eseguita: né la probe né la publisher in modalità reale.

| Percorso | Contenuto |
|---|---|
| `features/FEAT_001_FdRHybrid_Pubblicazione_FDR3_recupero_FDR1.feature` | Scenario FDR3 → FDR1, sei righe di Esempi (R01..R06). Senza step collegati |
| `features/FEAT_002_FdRHybrid_Invio_FDR1_recupero_FDR3.feature` | Scenario inverso, fuori scope del lavoro in corso |
| `contracts/xsd-common/FlussoRiversamento_1_0_5.xsd` | XSD del flusso FDR1. Provenienza e hash in `contracts/PROVENANCE.md` |
| `utility/flow_rules.py` | Dataset deterministico delle sei righe e regole di identificazione (vedi sotto) |
| `utility/legacy_soap.py` | Buste SOAP `nodoChiediElencoFlussiRendicontazione` e `nodoChiediFlussoRendicontazione`, lettura strutturata delle risposte (fault compreso), guardie `[TEST NON VALIDO]` e offuscamento di password e chiavi. Invio tramite `send_raw_soap_request` di `src/utility/soap` |
| `utility/legacy_probe.py` | Probe di sola lettura da riga di comando per scoprire indirizzo, `Content-Type`, fault e formato dei flussi FDR1 (vedi «Probe») |
| `utility/fdr3_publisher.py` | Pubblicazione idempotente su FDR3, lato PSP, di un flusso del dataset, con lettura di ritorno e confronto (vedi «Publisher») |
| `utility/publish_daily_flows.py` | Riga di comando della publisher: un flusso per ogni riga del dataset del giorno D, dry-run senza rete (vedi «Publisher») |
| `.github/workflows/fdr-hybrid-publish-flows.yml` (radice del repository) | Workflow della publisher, **solo manuale**: `workflow_dispatch` con `flow_date`, `rows`, `dry_run`; ambiente `uat`; segreti da `NRT_SECRETS_BUNDLE`, rimossi a fine job. Il cron `17 18 * * *` è commentato fino all'attivazione (M12). Il pulsante «Run workflow» compare solo con il file su `main`; una run senza `dry_run` pubblica flussi in UAT in modo irreversibile. Non ancora eseguito in Actions; struttura YAML controllata il 17/12/2026, sintassi delle espressioni GitHub no |
| `uat.yaml` | Configurazione UAT versionata, come nelle altre suite: contiene solo segnaposto `$nome`, mai valori di segreti; timeout in secondi (PSP e SOAP 60). Unica eccezione al blocco su `PLACEHOLDER`: `global_configuration.channel_password` (vedi «Publisher»). Vedi «Segreti» |
| `tests/unit/e2e_fdr_hybrid/` (radice del repository) | Test unitari: `test_flow_rules.py` (110 casi), `test_legacy_soap.py` (94), `test_legacy_probe.py` (75), `test_fdr3_publisher.py` (188), `test_publish_daily_flows.py` (136); 603 passed il 14/12/2026. La cartella è ignorata da `.gitignore` (regola `/tests/unit/*`): i test restano locali |

## Idea di fondo

La propagazione FDR3 → FDR1 non ha un tempo massimo documentato, quindi il test non la attende. Un flusso per ogni riga degli Esempi viene pubblicato il giorno D; il test del giorno D+1 lo legge da FDR1 in sola lettura e lo confronta con ciò che ha pubblicato.

Perché questo funzioni, il test deve poter **ricostruire** il flusso pubblicato il giorno prima senza leggerlo da nessuna parte. Tutti i dati sono quindi funzione pura di data, PSP e riga.

## Dataset e identificativi (`utility/flow_rules.py`)

Il modulo usa solo la libreria standard e non ha effetti all'importazione: ambiente e orologio si leggono solo dentro le funzioni.

| Elemento | Regola |
|---|---|
| Giorno `D` | `oggi UTC − flow_age_days` (predefinito 1). L'override `FDRHYBRID_FLOW_DATE` (`AAAA-MM-GG`) ha la precedenza ed è pensato per le prove nello stesso giorno |
| ID del flusso `fdr` | `{D}{PSP}-H31R{NN}` con data e PSP senza separatore e `NN` = `01..06`. Al massimo 35 caratteri, pattern `[a-zA-Z0-9\-_]{1,35}` |
| `iuv` | 15 cifre: `int(sha256("{fdr}\|{index}\|iuv"), 16) % 10**15`, con zeri a sinistra |
| `iur` | primi 32 caratteri esadecimali minuscoli di `sha256("{fdr}\|{index}\|iur")` |
| `fdrDate` | `{D}T05:00:00Z` |
| `regulationDate` | `{D}` (solo data) |
| `payDate` | `{D−1}T12:00:00Z` |
| Importi | `Decimal`, serializzati a due decimali, mai con divisioni o `float`. La somma è esatta |

`index` parte da 1 ed è consecutivo. L'associazione riga → dataset avviene per contenuto (numero di pagamenti, importi, esiti, indici di trasferimento), non per posizione. Un contenuto assente dal dataset produce `GuardViolation` con il prefisso `[TEST NON VALIDO]`.

### Perché `iuv` e `iur` sono riproducibili

Dipendono solo da `fdr` e `index`, e `fdr` dipende solo da `D`, dal codice PSP e dalla riga. Il giorno D+1 il test ricostruisce `D = oggi UTC − 1`, rigenera gli stessi valori e confronta l'insieme delle coppie `(iuv, iur)` con quelle restituite da FDR1.

**La formula non va cambiata dopo la prima pubblicazione reale.** I flussi pubblicati in UAT non si modificano né si cancellano: con una formula diversa il test ricostruirebbe valori differenti da quelli già pubblicati e fallirebbe per tutti i flussi esistenti. I test unitari fissano alcuni valori noti (non ricalcolati nel test) proprio per far fallire ogni modifica involontaria.

Altre cose che rompono la corrispondenza:

- codice PSP diverso tra pubblicazione e test: l'ID cambia, il flusso risulta assente e il test termina con `[TEST NON VALIDO]`, non con un difetto della piattaforma;
- pubblicazione giornaliera non eseguita: stesso esito.

## Esecuzione

Al momento non c'è nulla da eseguire a livello di suite. I test unitari, dalla radice del repository e previa approvazione del piano di esecuzione, si lanciano così:

```powershell
.venv\Scripts\python.exe -B -m pytest tests\unit\e2e_fdr_hybrid -q -ra -p no:cacheprovider
```

Richiedono `pytest`, i pacchetti di `requirements.txt` e `behave` (1.2.6). I test della publisher importano `src.utility.rest`, che ha bisogno di `truststore`: un `.venv` creato prima che fosse aggiunto a `requirements.txt` va aggiornato. Non usano rete né segreti.

Il piano della publisher si vede senza rete né segreti con il dry-run (vedi «Publisher»).

## Publisher

La publisher pubblica su FDR3, lato PSP, un flusso per ogni riga del dataset del giorno D. Va lanciata una volta al giorno; il test del giorno D+1 legge poi quei flussi da FDR1.

```powershell
python src\e2e\fdr-hybrid\utility\publish_daily_flows.py --date 2026-12-13 --dry-run
```

| Argomento | Valori |
|---|---|
| `--date` | Giorno D, `AAAA-MM-GG`; predefinito oggi UTC. Non sono ammessi un giorno futuro né oggi prima delle 05:00:00Z (`fdrDate` è D alle 05:00:00Z), nemmeno in dry-run. I giorni passati sono ammessi. `FDRHYBRID_FLOW_DATE` qui non vale: è l'override lato test |
| `--rows` | Sottoinsieme di `R01..R06` separato da virgole, per esempio `R04`. Una riga sconosciuta o ripetuta è un errore d'uso. Predefinito: tutte |
| `--dry-run` | Stampa il piano senza chiamate (vedi sotto) |

Per ogni riga:

1. legge il flusso pubblicato (revisione 1). Se c'è ed è uguale al dataset la riga è `already-published`; se c'è ma è diverso la riga fallisce **senza scrivere nulla**;
2. se non è pubblicato, cerca una bozza lasciata da una run precedente e la cancella;
3. crea il flusso, aggiunge tutti i pagamenti con una sola richiesta, pubblica e rilegge il flusso per confrontarlo con il dataset (`published`).

Nessuna chiamata viene ripetuta. Una scrittura interrotta, per esempio da un timeout, chiude la riga come `failed` e la run successiva la riprende: cancella la bozza e ricrea il flusso, oppure trova il flusso pubblicato e lo confronta. Una riga fallita non ferma le altre.

Il confronto riguarda `fdr`, `revision` (1), `status` (`PUBLISHED`), `totPayments` e `sumPayments` dichiarati e calcolati, `fdrDate` come istante (confronto in UTC; una data senza fuso è sempre una differenza) e `regulationDate` come giorno. I pagamenti pubblicati non vengono ancora confrontati. Ogni differenza è una riga `[PUBLISHER] <campo> | flusso=<fdr> riga=<Rnn> | atteso=<valore> | trovato=<valore>`.

Gli importi viaggiano come numeri JSON con esattamente due decimali (`100.00`), come richiede l'XSD FDR1. Per questo creazione e aggiunta dei pagamenti inviano un corpo già serializzato, con lo stesso `RestClient` e gli stessi percorsi di `perform_fdr_action` della suite fdr3, che li scriverebbe come `100.0`. Letture, cancellazione della bozza e pubblicazione passano da `perform_fdr_action`.

**Dry-run.** Non carica segreti, non usa Key Vault e non fa chiamate. Legge `uat.yaml` senza risolvere i `$nome`, controlla solo `psp`, `organization`, `broker_psp` e `channel` di `global_configuration` e stampa per ogni riga il flusso e le operazioni previste (`planned_operations`).

**Esecuzione reale.** Prima di qualsiasi chiamata:

- si ferma se `DUMP_HTTP` è impostata, perché il client REST stamperebbe chiave e corpi;
- carica la configurazione con `load_configurations` (servono i segreti, vedi «Segreti») e controlla ogni valore usato: un valore vuoto, `PLACEHOLDER` o un `$nome` non risolto la ferma. Unica eccezione, decisa il 14/12/2026: `global_configuration.channel_password` viene inviato così com'è come `sender.password`, anche se vale `PLACEHOLDER`, come nel template della suite fdr3.

Stampa su stdout una riga JSON per ogni riga del dataset (`row`, `fdr`, `flow_date`, `action`, `tot_payments`, `sum_payments`, `operations` con stato HTTP o tipo di eccezione, `outcome`, `message`) e su stderr gli errori d'uso o di configurazione, sempre in JSON. Non stampa mai corpi, chiavi o password.

Codici di uscita: `0` righe tutte pubblicate o già pubblicate (in dry-run: piano costruito); `1` almeno una riga fallita; `2` errore d'uso o di configurazione, senza alcuna chiamata.

**La pubblicazione reale non si annulla**: in UAT i flussi pubblicati non si modificano né si cancellano. Se FDR3 restituisse date o importi in una forma diversa da quella attesa, la riga fallirebbe dopo una pubblicazione già avvenuta. Per la prima esecuzione reale conviene quindi una sola riga (`--rows R04`).

## Probe

La probe legge da FDR1 in sola lettura, senza pubblicare nulla. Fa al massimo una richiesta di elenco per la coppia PSP/EC della configurazione e poi la richiesta di al più due flussi già presenti, con data anteriore a oggi UTC. Non ripete le chiamate: una password che non corrisponde alla stazione può bloccarla.

```powershell
python src\e2e\fdr-hybrid\utility\legacy_probe.py --url-candidate wsdl --content-type xml --max-flows 2
```

| Argomento | Valori |
|---|---|
| `--url-candidate` | `wsdl` (`…/nodo-auth/node-for-pa/v1`) oppure `wisp` (`…/nodo-auth/nodo-per-pa/v1`) |
| `--content-type` | `xml` (`application/xml`) oppure `text` (`text/xml; charset=utf-8`) |
| `--max-flows` | da 0 a 2, predefinito 2 |

Stampa una riga JSON per chiamata, con soli dati diagnostici: host e percorso, stato HTTP, esito del parsing, fault, numero e ID dei flussi, date grezze, firma di compressione, radice e versione del XML, validità rispetto all'XSD. Non stampa mai corpi, password o chiavi.

Codici di uscita: `0` probe completata (un fault applicativo è un risultato); `1` errore di trasporto o risposta illeggibile; `2` errore d'uso o di configurazione, senza alcuna chiamata.

Prima dell'uso servono i segreti (vedi «Segreti») e la conferma della coppia stazione/password, perché quella di `uat.yaml` è solo un candidato.

## Segreti

La suite gestisce configurazione e segreti come fdr3, wisp e gec: `uat.yaml` è versionato e i segnaposto `$nome` sono risolti da `load_configurations`.

| Segnaposto | Uso |
|---|---|
| `tas-fdr3-psp-subscription-key` | chiave lato PSP per FDR3 (stessa della suite fdr3), usata dalla publisher |
| `tas-nuova-connettivita-subscription-key` | chiave del gateway lato EC per le letture FDR1 (precedente WISP) |
| `tas-station-password` | password della stazione EC `15376371009_09` (precedente WISP) |

- **In locale**: Key Vault UAT, impostando `AZURE_KEY_VAULT_URL` dopo `az login`, oppure `config/.secrets.yaml` (ignorato da Git) con una sezione `uat:` le cui chiavi sono uguali ai segnaposto senza `$`. Il template `config/.secrets_template.yaml` usa ancora i nomi vecchi.
- **In NRT**: bundle `NRT_SECRETS_BUNDLE` sincronizzato ogni notte da Key Vault. La sync legge tutti gli `<env>.yaml` del repository, anche quelli di suite non registrate: un segnaposto assente da Key Vault la fa fallire per tutte le suite. Un nome nuovo va quindi creato in Key Vault UAT **prima** di arrivare su `main`. La suite non è ancora registrata in `.github/nrt-suites.json`.
- **Coppia stazione/password da confermare**: quella attuale è il candidato ripreso da WISP e potrebbe essere diversa per le primitive di rendicontazione.
