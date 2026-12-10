# E2E FdR ibrido (FDR3 → FDR1)

Suite in costruzione (Jira PQ-905, ambiente UAT) per verificare che un flusso di rendicontazione pubblicato con la modalità nuova (FDR3) sia recuperabile dall'EC con la modalità legacy (FDR1).

## Stato attuale

Sono presenti solo i componenti sotto elencati. Il resto è pianificato e **non esiste ancora**: publisher, lettura SOAP, probe, step e hook Behave, workflow, voce NRT. I test unitari di `flow_rules.py` sono stati eseguiti in locale il 10/12/2026 (110 passed). Nessuna chiamata UAT è stata ancora eseguita.

| Percorso | Contenuto |
|---|---|
| `features/FEAT_001_FdRHybrid_Pubblicazione_FDR3_recupero_FDR1.feature` | Scenario FDR3 → FDR1, sei righe di Esempi (R01..R06). Senza step collegati |
| `features/FEAT_002_FdRHybrid_Invio_FDR1_recupero_FDR3.feature` | Scenario inverso, fuori scope del lavoro in corso |
| `contracts/xsd-common/FlussoRiversamento_1_0_5.xsd` | XSD del flusso FDR1. Provenienza e hash in `contracts/PROVENANCE.md` |
| `utility/flow_rules.py` | Dataset deterministico delle sei righe e regole di identificazione (vedi sotto) |
| `tests/unit/e2e_fdr_hybrid/` (radice del repository) | Test unitari di `flow_rules.py`, 110 casi, eseguiti in locale con esito passed (10/12/2026). La cartella è ignorata da `.gitignore` (regola `/tests/unit/*`): i test restano locali finché non si aggiunge un'eccezione |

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

Al momento non c'è nulla da eseguire a livello di suite. I test unitari del dataset, dalla radice del repository e previa approvazione del piano di esecuzione, si lanciano così:

```powershell
python -m pytest tests\unit\e2e_fdr_hybrid -q
```

Richiedono `pytest` e `behave` (1.2.6) installati.
