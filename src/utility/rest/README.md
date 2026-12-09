# Utility REST (`src/utility/rest`)

Questa cartella contiene un client HTTP riusabile e le factory per configurare autenticazione e token OAuth2 nei test.

## File Python e utilizzo

- `__init__.py`
  - Espone classi/config principali e `build_rest_client`.

- `rest_client.py`
  - Implementa `RestClient` e i modelli di configurazione:
    - `RestClientConfig`
    - `NoAuthConfig`, `BasicAuthConfig`, `ApiKeyAuthConfig`, `OAuth2ClientCredentialsConfig`
    - enum `AuthType`, `ApiKeyLocation`
  - Metodi disponibili: `request`, `get`, `post`, `put`, `patch`, `delete`.

- `rest_client_factory.py`
  - Costruisce il client da nodo config servizio (`config["service"]`).
  - Se auth OAuth2, crea automaticamente `OAuth2TokenProvider`.

- `rest_auth_factory.py`
  - Helper per costruire auth config:
    - espliciti: `build_no_auth`, `build_basic_auth`, `build_api_key_auth`, `build_oauth2_client_credentials`
    - da config: `build_basic_auth_from_config`, `build_api_key_auth_from_config`, `build_oauth2_client_credentials_from_config`

- `oauth2_token_provider.py`
  - Gestisce richiesta token OAuth2 client-credentials.
  - Include cache in memoria, controllo validita e refresh automatico.

## Pattern consigliato negli step Behave

```python
from src.utility.config import load_test_config
from src.utility.config.secrets import DictSecretResolver
from src.utility.rest.rest_auth_factory import build_api_key_auth_from_config
from src.utility.rest.rest_client_factory import build_rest_client

resolver = DictSecretResolver({"api_key": "my-key"})
config = load_test_config(resolver)
auth = build_api_key_auth_from_config(config["auth"]["api_key"])
client = build_rest_client(config["service"], auth)

response = client.get("/resource")
assert response.status_code == 200
```

## Note operative

- Il campo `service.url` e obbligatorio per creare il client.
- `service.timeout`, `service.verify_ssl`, `service.default_headers` sono opzionali.
- Per OAuth2 il token viene richiesto al primo uso e rinnovato quando in scadenza.

## Allegati Allure delle chiamate HTTP

- Ogni chiamata eseguita con `RestClient.request` (e quindi `get`/`post`/...) allega al report Allure, sotto lo step in corso, una richiesta (`<METODO> <url> - Request`) e una risposta (`... - Response (HTTP <status>)`).
- Funzione attiva di default per tutte le suite che usano `RestClient`; si disattiva impostando `ALLURE_ATTACH_HTTP` a `0`, `false`, `no` oppure `off`.
- Mascheramento con `***` (solo sulle copie mostrate nel report, la chiamata reale non cambia):
  - header, query param e campi con nomi sensibili (`Authorization`, `Ocp-Apim-Subscription-Key`, `*token*`, `*secret*`, `*password*`, `*api-key*`, `cookie`) e, in piu, il nome dell'API key configurata nel client, qualunque sia;
  - body JSON: ricorsivo per nome di chiave, qualunque tipo di valore (stringa, numero, oggetto, lista);
  - body urlencoded (`a=1&password=x`): per nome di campo;
  - URL: valori sensibili della query string e credenziali `utente:password@host`, anche nei nomi degli allegati;
  - altri body (XML, HTML, testo): redazione best-effort con pattern (elementi XML, coppie `chiave=valore`/`chiave: valore`, token `Bearer`/`Basic`), che non puo garantire la copertura di formati arbitrari.
- I body sono troncati a 8000 caratteri, dopo il mascheramento.
- Fuori da un test Allure (es. esecuzione senza formatter) l'allegato non produce alcun effetto.
