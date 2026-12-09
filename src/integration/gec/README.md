# GEC integration suite

Suite Behave per parità AFM/GEC.

## Configurazione chiavi principali

Nei file [dev.yaml](./dev.yaml) e [uat.yaml](./uat.yaml):

- `gec.url`: host V1 (`/fees`, `/psps/{idPsp}/fees`, `/payment-methods/search`)
- `gec.url_v2`: host V2 (`/fees/multi`)
- `gec.extension`: query di default V2 (es. `?maxOccurrences=10`)
- `gec.marketplace_host`: host marketplace (`/payment-methods`)
- `gec.marketplace_key`: subscription key marketplace
- `gec.auth.*`: subscription key calcolatore/configurazione
- `gec.azure_connection_string`: connection string Azure Table (issuer range)
- `gec.timeout`: timeout delle richieste in secondi (5 in DEV/UAT)

In `config/.secrets.yaml`, sia `dev` sia `uat` richiedono i segreti reali:
`tas-gec-calculator-subscription-key`, `tas-gec-marketplace-subscription-key` e
`tas-gec-azure-storage-connection-string`.

In `global_configuration`:

- `id_psp_poste`
- `poste_channel_ids`
- `poste_pay_channel_ids`
- `all_ccp_new_filter_enabled`
- `amex_abi`
- `psp_blacklist`
- `issuer_range_table`
- `payment_method_paypal`
- `payment_method_cards`

## Setup/teardown

- Caricamento `data.json`: un POST `/configuration/bundles/add` con `ciBundleList` annidata, poi `/configuration/touchpoint/add` e `/configuration/paymenttypes/add`. Il caricamento avviene a ogni scenario (come il `Background` della suite originale), tramite lo step `Dato che i sistemi sono operativi`.
- Caricamento metodi test: POST marketplace `/payment-methods`; vengono tracciati gli ID restituiti dal payload caricato.
- Setup issuer: snapshot delle righe esistenti nelle sole partizioni `300000`, `309500` e `340000`, salvato prima della prima mutazione; se client o snapshot falliscono il setup termina in fail-fast.
- Setup issuer con mutazioni già iniziate: in caso di errore viene tentato subito un restore best-effort (rimozione fixture `ISSUER_ENTITIES` e ricreazione snapshot) e `before_all` fallisce riportando esito del restore.
- Teardown: POST `/configuration/bundles/delete` con bundle tracciati, DELETE marketplace solo per gli ID dei metodi caricati con successo e restore issuer quando una mutazione Azure è stata avviata e non ancora ripristinata.
- Dati non cancellati: touchpoint e payment types di `data.json` e tutti i metodi di pagamento diversi da quelli caricati dal test restano al loro posto, perché potrebbero essere condivisi con i dati dell'ambiente.
- Un teardown non riuscito produce solo un `WARNING` nel log e non fa fallire il run: controllare la riga di riepilogo (vedi sotto).

## Log di setup/teardown

I log del logger `gec` (livello INFO) riportano:

- ogni upload riuscito (bundle, touchpoint, payment types, bundle Poste, metodi di pagamento) con nome dello scenario, quantità e id;
- setup e restore della tabella issuer, con il numero di righe coinvolte;
- il teardown, con una riga finale di riepilogo, per esempio `GEC teardown summary: bundles deleted=22/22, payment methods deleted=0/0, issuer=restored`. Il riepilogo è a livello `WARNING` se qualcosa non è stato ripulito.

Il logging viene configurato in `before_all` con `context.config.setup_logging()` (il `before_all` della suite sostituisce quello di default di Behave). I log del client Azure sono tenuti a `WARNING`.

Per vedere i log durante un lancio locale (Behave li cattura e li mostra solo in caso di errore) usare `--no-logcapture`; con il formatter di default le righe di log possono essere parzialmente sovrascritte dalle righe degli step, per cui `-f plain` ne rende più leggibile l'output:

```bash
python -m behave src/integration/gec/feature --no-logcapture -f plain
```

Come per le altre suite di integrazione, senza `TARGET_ENV` viene usato `uat`: impostarla (`TARGET_ENV=dev`) per colpire un altro ambiente.

## Tracciabilità con la suite originale

La corrispondenza scenario per scenario con i test di `pagopa-afm-calculator/integration-test`, le differenze individuate e le domande aperte sono in [PORTING_MATRIX.md](./PORTING_MATRIX.md).
