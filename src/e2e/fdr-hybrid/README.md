# E2E FdR ibrido (FDR3 → FDR1)

Suite in costruzione (Jira PQ-905, ambiente UAT) per verificare che un flusso di rendicontazione pubblicato con la modalità nuova (FDR3) sia recuperabile dall'EC con la modalità legacy (FDR1).

## Stato attuale

Sono presenti solo i componenti sotto elencati. Il resto è pianificato e **non esiste ancora**: publisher, decodifica XML completa, confronti, step e hook Behave, workflow, voce NRT. I test unitari della cartella sono stati eseguiti in locale l'11/12/2026: 279 passed (`flow_rules.py` 110, `legacy_soap.py` 94, `legacy_probe.py` 75), con trasporto e configurazione finti. Nessuna chiamata UAT è stata ancora eseguita, nemmeno la probe.

| Percorso | Contenuto |
|---|---|
| `features/FEAT_001_FdRHybrid_Pubblicazione_FDR3_recupero_FDR1.feature` | Scenario FDR3 → FDR1, sei righe di Esempi (R01..R06). Senza step collegati |
| `features/FEAT_002_FdRHybrid_Invio_FDR1_recupero_FDR3.feature` | Scenario inverso, fuori scope del lavoro in corso |
| `contracts/xsd-common/FlussoRiversamento_1_0_5.xsd` | XSD del flusso FDR1. Provenienza e hash in `contracts/PROVENANCE.md` |
| `utility/flow_rules.py` | Dataset deterministico delle sei righe e regole di identificazione (vedi sotto) |
| `utility/legacy_soap.py` | Buste SOAP `nodoChiediElencoFlussiRendicontazione` e `nodoChiediFlussoRendicontazione`, lettura strutturata delle risposte (fault compreso), guardie `[TEST NON VALIDO]` e offuscamento di password e chiavi. Invio tramite `send_raw_soap_request` di `src/utility/soap` |
| `utility/legacy_probe.py` | Probe di sola lettura da riga di comando per scoprire indirizzo, `Content-Type`, fault e formato dei flussi FDR1 (vedi «Probe») |
| `uat.yaml` | Configurazione UAT versionata, come nelle altre suite: contiene solo segnaposto `$nome`, mai valori di segreti; timeout in secondi (PSP e SOAP 60). Vedi «Segreti» |
| `tests/unit/e2e_fdr_hybrid/` (radice del repository) | Test unitari: `test_flow_rules.py` (110 casi), `test_legacy_soap.py` (94), `test_legacy_probe.py` (75); 279 passed l'11/12/2026. La cartella è ignorata da `.gitignore` (regola `/tests/unit/*`): i test restano locali |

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

Richiedono `pytest`, i pacchetti di `requirements.txt` e `behave` (1.2.6). Non usano rete né segreti.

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
| `tas-fdr3-psp-subscription-key` | chiave lato PSP per FDR3 (stessa della suite fdr3) |
| `tas-nuova-connettivita-subscription-key` | chiave del gateway lato EC per le letture FDR1 (precedente WISP) |
| `tas-station-password` | password della stazione EC `15376371009_09` (precedente WISP) |

- **In locale**: Key Vault UAT, impostando `AZURE_KEY_VAULT_URL` dopo `az login`, oppure `config/.secrets.yaml` (ignorato da Git) con una sezione `uat:` le cui chiavi sono uguali ai segnaposto senza `$`. Il template `config/.secrets_template.yaml` usa ancora i nomi vecchi.
- **In NRT**: bundle `NRT_SECRETS_BUNDLE` sincronizzato ogni notte da Key Vault. La sync legge tutti gli `<env>.yaml` del repository, anche quelli di suite non registrate: un segnaposto assente da Key Vault la fa fallire per tutte le suite. Un nome nuovo va quindi creato in Key Vault UAT **prima** di arrivare su `main`. La suite non è ancora registrata in `.github/nrt-suites.json`.
- **Coppia stazione/password da confermare**: quella attuale è il candidato ripreso da WISP e potrebbe essere diversa per le primitive di rendicontazione.
