from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Optional, Union
import json
import os
import re
from urllib.parse import unquote_plus, urlsplit, urlunsplit

import truststore

truststore.inject_into_ssl()

import requests
from allure_commons._allure import attach
from allure_commons.types import AttachmentType
from requests import Response, Session
from requests.auth import HTTPBasicAuth

from src.utility.rest.oauth2_token_provider import OAuth2TokenProvider

# Allure attachments of the HTTP exchanges: enabled by default, set ALLURE_ATTACH_HTTP to
# 0/false/no/off to disable them for every suite using RestClient.
ALLURE_ATTACH_HTTP_ENV = "ALLURE_ATTACH_HTTP"
_DISABLED_VALUES = {"0", "false", "no", "off"}
_MAX_ATTACHED_BODY_CHARS = 8000
_MASK = "***"
_SENSITIVE_WORDS = r"(?:authorization|api[-_]?key|subscription[-_]?key|token|secret|passw(?:or)?d|pwd|cookie)"
_SENSITIVE_NAME = re.compile(_SENSITIVE_WORDS, re.I)
_NAME_TAIL = r"[\w.\-]*"
# Patterns are anchored on the sensitive word itself (no unbounded prefix quantifier) to stay linear
# on large bodies; the lazy XML value is bounded for the same reason.
_TEXT_BEARER = re.compile(r"\b(Bearer|Basic)\s+[A-Za-z0-9\-._~+/]+=*", re.I)
_TEXT_KEY_VALUE = re.compile(
    r"(?P<key>" + _SENSITIVE_WORDS + _NAME_TAIL + r"[\"']?\s*[:=]\s*)"
    r"(?P<value>\"(?:\\.|[^\"\\])*\"|'[^']*'|[^\s,;&}\]<]+)",
    re.I,
)
_TEXT_XML_ELEMENT = re.compile(
    r"(<(?P<tag>[\w.\-]{0,64}:?[\w.\-]{0,64}" + _SENSITIVE_WORDS + _NAME_TAIL + r")\b[^>]{0,500}>)"
    r"(?P<value>.{0,2000}?)(</(?P=tag)>)",
    re.I | re.S,
)
_FORM_BODY = re.compile(r"[^\s=&]+=[^\s&]*(?:&[^\s=&]+=[^\s&]*)*")


def is_allure_http_attachment_enabled() -> bool:
    """Return whether HTTP request/response attachments are enabled (default: enabled)."""
    return os.environ.get(ALLURE_ATTACH_HTTP_ENV, "1").strip().lower() not in _DISABLED_VALUES


def _is_sensitive(name: Any, extra_names: tuple = ()) -> bool:
    """Return True when a header/param/field name looks sensitive or is a configured secret name."""
    text = str(name)
    return bool(_SENSITIVE_NAME.search(text)) or text.lower() in extra_names


def _mask_mapping(values: Optional[Dict[str, Any]], extra_names: tuple = ()) -> Dict[str, Any]:
    """Return a copy of headers/params with the value of sensitive names replaced by a mask."""
    return {k: (_MASK if _is_sensitive(k, extra_names) else v) for k, v in (values or {}).items()}


def _redact_json(value: Any, extra_names: tuple = ()) -> Any:
    """Recursively mask the value (whatever its type) of every sensitive key in a JSON structure."""
    if isinstance(value, dict):
        return {k: (_MASK if _is_sensitive(k, extra_names) else _redact_json(v, extra_names))
                for k, v in value.items()}
    if isinstance(value, list):
        return [_redact_json(v, extra_names) for v in value]
    return value


def _redact_form(text: str, extra_names: tuple = ()) -> str:
    """Mask the values of sensitive fields of a urlencoded string, preserving the original encoding."""
    parts = []
    for part in text.split("&"):
        name, sep, value = part.partition("=")
        sensitive = _is_sensitive(unquote_plus(name), extra_names)
        parts.append(f"{name}{sep}{_MASK if sensitive else value}")
    return "&".join(parts)


def _redact_text(text: str) -> str:
    """Best-effort masking of secrets in free text (XML elements, key=value pairs, bearer tokens)."""
    text = _TEXT_BEARER.sub(lambda m: f"{m.group(1)} {_MASK}", text)
    text = _TEXT_XML_ELEMENT.sub(lambda m: f"{m.group(1)}{_MASK}{m.group(4)}", text)
    return _TEXT_KEY_VALUE.sub(lambda m: f"{m.group('key')}{_MASK}", text)


def _sanitize_url(url: str, extra_names: tuple = ()) -> str:
    """Mask credentials and sensitive query values embedded in a URL, for report-facing use only."""
    parts = urlsplit(url)
    netloc = parts.netloc
    if "@" in netloc:
        netloc = f"{_MASK}@{netloc.rsplit('@', 1)[1]}"
    query = _redact_form(parts.query, extra_names) if parts.query else parts.query
    return urlunsplit(parts._replace(netloc=netloc, query=query))


def _format_body(body: Any, extra_names: tuple = ()) -> str:
    """Render a request/response body as text with secrets masked and a bounded length.

    JSON is redacted by key (any value type, nested), urlencoded data by field name; any other text
    goes through a best-effort pattern redaction. Truncation happens after the redaction.
    """
    if body is None:
        return ""
    if isinstance(body, (bytes, bytearray)):
        body = body.decode("utf-8", errors="replace")
    if isinstance(body, str):
        try:
            body = json.loads(body)
        except ValueError:
            body = _redact_form(body, extra_names) if _FORM_BODY.fullmatch(body) else _redact_text(body)
    if not isinstance(body, str):
        try:
            body = json.dumps(_redact_json(body, extra_names), indent=2, ensure_ascii=False, default=str)
        except (TypeError, ValueError):
            body = _redact_text(str(body))
    if len(body) > _MAX_ATTACHED_BODY_CHARS:
        body = body[:_MAX_ATTACHED_BODY_CHARS] + f"\n... [truncated, {len(body)} chars total]"
    return body


def _attach_http_exchange(
    method: str, url: str, headers: Dict[str, Any], params: Dict[str, Any], request_body: Any, resp: Response,
    secret_names: tuple = (),
) -> None:
    """Attach request and response of one HTTP call to the running Allure step (no-op outside a test).

    Only report-facing copies are sanitized: ``secret_names`` (lowercase) are extra header/param/field
    names to mask, such as the configured API key name, on top of the name heuristic.
    """
    url = _sanitize_url(url, secret_names)
    request_text = (
        f"{method} {url}\nParams: {json.dumps(_mask_mapping(params, secret_names), default=str)}\n"
        f"Headers: {json.dumps(_mask_mapping(headers, secret_names), default=str)}\n\n"
        f"{_format_body(request_body, secret_names)}"
    )
    response_headers = _mask_mapping(dict(resp.headers), secret_names)
    response_text = (
        f"Status: {resp.status_code}\nHeaders: {json.dumps(response_headers, default=str)}\n\n"
        f"{_format_body(resp.text, secret_names)}"
    )
    attach(request_text, name=f"{method} {url} - Request", attachment_type=AttachmentType.TEXT)
    attach(response_text, name=f"{method} {url} - Response (HTTP {resp.status_code})",
           attachment_type=AttachmentType.TEXT)


# ============================================================================
# Enumerazioni di supporto
# ============================================================================


class AuthType(str, Enum):
    NONE = "none"
    BASIC = "basic"
    API_KEY = "api_key"
    OAUTH2_CLIENT_CREDENTIALS = "oauth2_client_credentials"


class ApiKeyLocation(str, Enum):
    HEADER = "header"
    QUERY = "query"


# ============================================================================
# Configurazioni di autenticazione
# ============================================================================
# Ogni dataclass descrive i parametri necessari per un tipo di autenticazione.
# Il tipo viene fissato alla costruzione del client, non per singola chiamata.


@dataclass
class NoAuthConfig:
    """
    Configurazione per richieste senza autenticazione.

    Esempio::

        from src.utility.rest.rest_auth_factory import build_no_auth
        auth = build_no_auth()
    """
    auth_type: AuthType = AuthType.NONE


@dataclass
class BasicAuthConfig:
    """
    Configurazione per autenticazione HTTP Basic.

    Esempio::

        from src.utility.rest.rest_auth_factory import build_basic_auth
        auth = build_basic_auth("user", "password")
    """
    username: str
    password: str
    auth_type: AuthType = AuthType.BASIC


@dataclass
class ApiKeyAuthConfig:
    """
    Configurazione per autenticazione tramite API Key.

    Esempio su header::

        from src.utility.rest.rest_auth_factory import build_api_key_auth
        auth = build_api_key_auth("x-api-key", "my-key")

    Esempio su query parameter::

        auth = build_api_key_auth("apikey", "my-key", location="query")
    """
    key_name: str
    key_value: str
    location: ApiKeyLocation = ApiKeyLocation.HEADER
    auth_type: AuthType = AuthType.API_KEY


@dataclass
class OAuth2ClientCredentialsConfig:
    """
    Configurazione per autenticazione OAuth2 client credentials.

    Il token viene gestito automaticamente dal RestClient tramite
    OAuth2TokenProvider: recupero, cache e rinnovo sono trasparenti.

    Esempio::

        from src.utility.rest.rest_auth_factory import build_oauth2_client_credentials
        auth = build_oauth2_client_credentials(
            token_url="https://auth.example.com/oauth/token",
            client_id="my-client",
            client_secret="my-secret",
            scope="read write",
        )
    """
    # Credenziali necessarie per richiedere un token al token endpoint.
    token_url: str
    client_id: str
    client_secret: str
    scope: Optional[str] = None
    audience: Optional[str] = None
    extra_token_data: Dict[str, Any] = field(default_factory=dict)
    auth_type: AuthType = AuthType.OAUTH2_CLIENT_CREDENTIALS


AuthConfig = Union[
    NoAuthConfig,
    BasicAuthConfig,
    ApiKeyAuthConfig,
    OAuth2ClientCredentialsConfig,
]


# ============================================================================
# Configurazione base del client
# ============================================================================


@dataclass
class RestClientConfig:
    """
    Configurazione infrastrutturale del client REST.

    Contiene solo parametri di connessione; l'autenticazione è separata.

    Esempio::

        config = RestClientConfig(
            base_url="https://api.example.com",
            timeout=30,
            verify_ssl=True,
            default_headers={"Content-Type": "application/json"},
        )
    """
    base_url: str
    timeout: int = 30
    verify_ssl: bool = True
    default_headers: Dict[str, str] = field(default_factory=dict)


class RestClientError(Exception):
    """Eccezione applicativa del client REST."""
    pass


# ============================================================================
# Client REST
# ============================================================================
# Il client viene istanziato con:
#   - RestClientConfig: base_url, timeout, ssl, header di default
#   - auth_config: tipo e parametri di autenticazione (fissi per l'istanza)
#   - token_provider: necessario solo per OAuth2, creato dalla factory
#
# Per OAuth2, ogni chiamata HTTP verifica la validità del token tramite
# il token_provider. Se il token è scaduto o prossimo alla scadenza,
# il provider ne richiede automaticamente uno nuovo.


class RestClient:
    """
    Client HTTP con supporto a Basic Auth, API Key e OAuth2 client credentials.

    Non deve essere istanziato direttamente: usa build_rest_client()
    per ottenere un'istanza correttamente configurata.

    Esempio base (nessuna auth)::

        from src.utility.rest import build_rest_client
        from src.utility.rest.rest_auth_factory import build_no_auth

        client = build_rest_client(config["service"], build_no_auth())
        response = client.get("/health")
        print(response.status_code)

    Esempio con Basic Auth::

        from src.utility.rest.rest_auth_factory import build_basic_auth

        client = build_rest_client(config["service"], build_basic_auth("user", "pass"))
        response = client.post("/resource", json_body={"name": "test"})

    Esempio con OAuth2 (token gestito automaticamente)::

        from src.utility.rest.rest_auth_factory import build_oauth2_client_credentials_from_config

        auth = build_oauth2_client_credentials_from_config(config["auth"]["oauth2"])
        client = build_rest_client(config["service"], auth)

        # Il token viene richiesto al primo utilizzo e rinnovato automaticamente
        response = client.get("/protected-resource")
        response = client.get("/another-resource")  # usa il token in cache

    Esempio in environment.py di Behave::

        def before_all(context):
            config = load_test_config(resolver)
            auth = build_oauth2_client_credentials_from_config(config["auth"]["oauth2"])
            context.rest_client = build_rest_client(config["service"], auth)

        def before_scenario(context, scenario):
            context.response = None
    """

    def __init__(
        self,
        config: RestClientConfig,
        auth_config: Optional[AuthConfig] = None,
        token_provider: Optional[OAuth2TokenProvider] = None,
    ):
        self.config = config
        self.auth_config = auth_config or NoAuthConfig()
        self.session: Session = requests.Session()
        self.session.headers.update(config.default_headers or {})

        # Il token_provider è richiesto solo quando auth_type è OAUTH2_CLIENT_CREDENTIALS.
        # La factory lo crea e lo inietta; il client non lo costruisce da solo.
        self._token_provider = token_provider

    def _build_url(self, path: str) -> str:
        if path.startswith("http://") or path.startswith("https://"):
            return path
        return f"{self.config.base_url.rstrip('/')}/{path.lstrip('/')}"

    def _prepare_auth(
        self,
        headers: Dict[str, str],
        params: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Prepara i parametri di autenticazione per la singola request.

        - NONE: nessuna modifica
        - BASIC: aggiunge HTTPBasicAuth
        - API_KEY: aggiunge la chiave in header o query param
        - OAUTH2: ottiene il token valido dal provider (con rinnovo automatico)
        """
        request_kwargs: Dict[str, Any] = {}

        if self.auth_config.auth_type == AuthType.NONE:
            return request_kwargs

        if self.auth_config.auth_type == AuthType.BASIC:
            request_kwargs["auth"] = HTTPBasicAuth(
                self.auth_config.username,
                self.auth_config.password,
            )
            return request_kwargs

        if self.auth_config.auth_type == AuthType.API_KEY:
            if self.auth_config.location == ApiKeyLocation.HEADER:
                headers.setdefault(self.auth_config.key_name, self.auth_config.key_value)
            else:
                params.setdefault(self.auth_config.key_name, self.auth_config.key_value)
            return request_kwargs

        if self.auth_config.auth_type == AuthType.OAUTH2_CLIENT_CREDENTIALS:
            if self._token_provider is None:
                raise RestClientError(
                    "OAuth2 auth requires a token_provider. "
                    "Use build_rest_client() to instantiate the client correctly."
                )
            # get_token() gestisce internamente cache e rinnovo automatico.
            token = self._token_provider.get_token()
            headers["Authorization"] = f"Bearer {token}"
            return request_kwargs

        raise RestClientError(f"Unsupported auth type: {self.auth_config.auth_type}")

    def request(
        self,
        method: str,
        path: str,
        *,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Any] = None,
        form_data: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        timeout: Optional[int] = None,
    ) -> Response:
        """
        Esegue una richiesta HTTP con il metodo specificato.

        L'autenticazione viene applicata automaticamente a ogni chiamata.
        Per OAuth2, il token viene rinnovato se è scaduto o in scadenza.

        Args:
            method: verbo HTTP ("GET", "POST", "PUT", "PATCH", "DELETE").
            path: path relativo alla base_url, o URL assoluto.
            headers: header aggiuntivi per questa chiamata (si sommano ai default).
            params: query parameters.
            json_body: body serializzato come JSON.
            form_data: body come form data (application/x-www-form-urlencoded).
            data: body raw (stringa, bytes, ecc.).
            timeout: timeout in secondi (sovrascrive il default del client).

        Returns:
            requests.Response con il risultato della chiamata.

        Esempio::

            response = client.request(
                "POST",
                "/orders",
                json_body={"item": "book", "qty": 2},
                headers={"X-Request-Id": "abc-123"},
            )
            assert response.status_code == 201
            order_id = response.json()["id"]
        """
        final_headers: Dict[str, str] = dict(self.session.headers)  # type: ignore[arg-type]
        final_headers.update(headers or {})
        final_params: Dict[str, Any] = dict(params or {})

        # L'autenticazione viene applicata a ogni chiamata.
        # Per OAuth2 questo garantisce che il token sia sempre valido.
        auth_kwargs = self._prepare_auth(final_headers, final_params)

        # Build final URL once for logging and request
        final_url = self._build_url(path)

        # Optional debug dump controlled by environment variable
        if os.environ.get('DUMP_HTTP'):
            try:
                print('\n--- HTTP REQUEST DUMP ---')
                print('METHOD:', method.upper())
                print('URL:', final_url)
                print('HEADERS:', final_headers)
                print('PARAMS:', final_params)
                print('JSON BODY:', json_body)
                print('TIMEOUT:', timeout or self.config.timeout)
                print('VERIFY_SSL:', self.config.verify_ssl)
                print('AUTH_KWARGS_KEYS:', list(auth_kwargs.keys()))
                print('--- END REQUEST DUMP ---\n')
            except Exception:
                pass

        resp = self.session.request(
            method=method.upper(),
            url=final_url,
            headers=final_headers,
            params=final_params,
            json=json_body,
            data=form_data if form_data is not None else data,
            timeout=timeout or self.config.timeout,
            verify=self.config.verify_ssl,
            **auth_kwargs,
        )

        if os.environ.get('DUMP_HTTP'):
            try:
                print('\n--- HTTP RESPONSE DUMP ---')
                print('STATUS:', getattr(resp, 'status_code', None))
                # truncate body to avoid massive dumps
                body = None
                try:
                    body = resp.text
                except Exception:
                    body = '<non-text body>'
                if body and len(body) > 8000:
                    print('BODY (truncated 8k):', body[:8000] + '...')
                else:
                    print('BODY:', body)
                print('--- END RESPONSE DUMP ---\n')
            except Exception:
                pass

        if is_allure_http_attachment_enabled():
            request_body = json_body if json_body is not None else (form_data if form_data is not None else data)
            secret_names = (
                (self.auth_config.key_name.lower(),) if self.auth_config.auth_type == AuthType.API_KEY else ()
            )
            _attach_http_exchange(
                method.upper(), final_url, final_headers, final_params, request_body, resp, secret_names
            )

        return resp

    # -------------------------------------------------------------------------
    # Convenience methods
    # -------------------------------------------------------------------------

    def get(self, path: str, **kwargs: Any) -> Response:
        """
        Esegue una GET.

        Esempio::

            response = client.get("/users", params={"page": 1})
            users = response.json()
        """
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Response:
        """
        Esegue una POST.

        Esempio::

            response = client.post("/users", json_body={"name": "Mario"})
            assert response.status_code == 201
        """
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> Response:
        """
        Esegue una PUT.

        Esempio::

            response = client.put("/users/42", json_body={"name": "Luigi"})
            assert response.status_code == 200
        """
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> Response:
        """
        Esegue una PATCH.

        Esempio::

            response = client.patch("/users/42", json_body={"email": "new@example.com"})
            assert response.status_code == 200
        """
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> Response:
        """
        Esegue una DELETE.

        Esempio::

            response = client.delete("/users/42")
            assert response.status_code == 204
        """
        return self.request("DELETE", path, **kwargs)