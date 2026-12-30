"""The client: one per API Key.

It sends every request of the SDK, so what is common to all of them lives here: authentication,
the Idempotency-Key, timeouts, retries and errors.
"""
from __future__ import annotations

import http.client
import json
import platform
import random
import time
import urllib.error
import urllib.request
import uuid
from typing import Any, Dict, List, Mapping, Optional, Tuple
from urllib.parse import urlencode

from ._errors import ConnectionError, PlatmiaError, ResponseError
from ._generated import Resources
from ._generated.errors import ERROR_CLASSES, ERROR_CODES, ERROR_STATUSES
from ._payments import Payments
from ._version import __version__
from ._webhooks import Webhooks

DEFAULT_BASE_URL = "https://api.platmia.com"
DEFAULT_TIMEOUT_SECONDS = 30.0
DEFAULT_MAX_RETRIES = 2
RETRY_BASE_DELAY_SECONDS = 0.5
RETRY_MAX_DELAY_SECONDS = 8.0
TOO_MANY_REQUESTS = 429
USER_AGENT = f"platmia-python/{__version__} python/{platform.python_version()}"

# Safe to send again as they are. A POST is only when it carries an Idempotency-Key
REPEATABLE_METHODS = ("GET", "PUT")

# What the standard library raises when a request got no answer
CONNECTION_FAILURES = (OSError, http.client.HTTPException)

# How much of an answer is read at a time
READ_SIZE = 65536

# (status, headers, text) of an answer
_Response = Tuple[int, Mapping[str, str], str]


def _get_backoff(attempt: int) -> float:
    # Half of the delay is random, so clients that failed together do not come back together
    delay = min(RETRY_BASE_DELAY_SECONDS * (2.0**attempt), RETRY_MAX_DELAY_SECONDS)
    return delay / 2 + random.random() * (delay / 2)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    # A redirect is not followed: it would carry the API Key to another address, turn a POST into a
    # GET, and answer that address as if it were the API
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def _get_retry_after(headers: Mapping[str, str]) -> Optional[float]:
    # How long the API asks to wait before the next attempt, when it says so
    try:
        seconds = float(headers.get("retry-after", ""))
    except ValueError:
        return None
    return seconds if seconds >= 0 else None


def _to_idempotency_key(given: Optional[str]) -> str:
    # The key of a request and of its retries. A blank one counts as none: the API would read it as
    # no key, and sending the request again would not be safe
    key = str(given or "").strip()
    if not key:
        return str(uuid.uuid4())
    if not (key.isascii() and key.isprintable()):
        raise PlatmiaError(
            "La clave de idempotencia sólo puede llevar letras sin acento, números y signos: viaja en un encabezado HTTP."
        )
    return key


def _read(response: Any, deadline: float) -> str:
    # `timeout` is the wait for each piece of an answer: one that arrives little by little is stopped here
    pieces: List[bytes] = []
    while True:
        piece = response.read1(READ_SIZE)
        if not piece:
            return b"".join(pieces).decode("utf-8", "replace")
        if time.monotonic() > deadline:
            raise TimeoutError("timed out")
        pieces.append(piece)


def _to_text(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _to_query_string(query: Optional[Mapping[str, Any]]) -> str:
    # A list goes as `name[]=a&name[]=b`, and what has no value does not go
    pairs: List[Tuple[str, str]] = []
    for name, value in (query or {}).items():
        if value is None:
            continue
        if isinstance(value, (list, tuple)):
            pairs.extend((f"{name}[]", _to_text(item)) for item in value)
        else:
            pairs.append((name, _to_text(value)))
    return f"?{urlencode(pairs)}" if pairs else ""


def _parse_json(text: str) -> Tuple[bool, Any]:
    try:
        return True, json.loads(text)
    except ValueError:
        return False, None


def _to_response_error(status: int, headers: Mapping[str, str], text: str) -> ResponseError:
    is_json, body = _parse_json(text)
    error = body.get("error") if isinstance(body, dict) else None
    error = error if isinstance(error, dict) else {}
    listed = error.get("messages")
    messages = [str(message) for message in listed] if isinstance(listed, list) else []
    error_class = ERROR_CLASSES.get(error.get("type") or "", ResponseError)
    explanation = (
        ERROR_CODES.get(error.get("code") or "")
        or (f"La solicitud no es válida: {', '.join(messages)}." if messages else "")
        or ERROR_STATUSES.get(status)
        or "La API respondió con un error."
    )
    detail = " ".join(str(part) for part in (status, error.get("code") or error.get("type")) if part)
    return error_class(
        f"{explanation} ({detail})",
        status=status,
        type=error.get("type"),
        code=error.get("code"),
        messages=messages,
        request_id=headers.get("x-request-id"),
        body=body if is_json else text,
    )


class Platmia(Resources):
    """El cliente de la API de Platmia. Crea uno por API Key y úsalo para todas tus solicitudes.

    `timeout` es cuánto espera cada solicitud, en segundos. `max_retries` es cuántas veces se
    reintenta una solicitud que es seguro repetir.
    """

    _payments: Payments

    def __init__(
        self,
        api_key: str,
        *,
        base_url: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
        max_retries: int = DEFAULT_MAX_RETRIES,
    ) -> None:
        if not isinstance(api_key, str) or not api_key:
            raise PlatmiaError('Falta la API Key: Platmia(os.environ["PLATMIA_API_KEY"]).')
        self._api_key = api_key
        self._base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
        if not self._base_url.lower().startswith(("http://", "https://")):
            raise PlatmiaError("`base_url` debe ser una dirección completa, como https://api.platmia.com.")
        self._timeout = timeout
        self._max_retries = max_retries

        super().__init__(self)
        # A resource with something written by hand takes the place of the generated one
        self._payments = Payments(self)
        #: Los webhooks que Platmia envía a tu `notification_url`.
        self.webhooks = Webhooks()

    @property
    def payments(self) -> Payments:
        """Los pagos que envías a un terminal."""
        return self._payments

    def request(
        self,
        method: str,
        path: str,
        *,
        query: Optional[Mapping[str, Any]] = None,
        body: Any = None,
        idempotent: bool = False,
        idempotency_key: Optional[str] = None,
        operation_timeout: Optional[float] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> Any:
        """Sends one request and answers what the API answered.

        An operation of a resource describes it (`method`, `path`, `query`, `body`, `idempotent`,
        `operation_timeout`); `idempotency_key`, `timeout` and `max_retries` are the caller's options.
        """
        headers = {
            "Accept": "application/json",
            "Authorization": f"Bearer {self._api_key}",
            "User-Agent": USER_AGENT,
        }
        if body is not None:
            headers["Content-Type"] = "application/json"
        if idempotent:
            # One key for the request and its retries: that is what makes a retry safe
            headers["Idempotency-Key"] = _to_idempotency_key(idempotency_key)
        request = urllib.request.Request(
            f"{self._base_url}{path}{_to_query_string(query)}",
            data=None if body is None else json.dumps(body).encode("utf-8"),
            headers=headers,
            method=method,
        )
        seconds = next(value for value in (timeout, operation_timeout, self._timeout) if value is not None)
        retries = self._max_retries if max_retries is None else max_retries
        is_repeatable = method in REPEATABLE_METHODS or idempotent

        attempt = 0
        while True:
            can_retry = attempt < retries
            try:
                status, answered, text = self._send(request, seconds)
            except CONNECTION_FAILURES as error:
                if not (is_repeatable and can_retry):
                    raise ConnectionError(f"No fue posible comunicarse con la API de Platmia: {error}") from error
                pause = _get_backoff(attempt)
            else:
                if 200 <= status < 300:
                    is_json, answer = _parse_json(text)
                    if not is_json:
                        raise PlatmiaError(f"La API respondió {status} con un cuerpo que no es JSON.")
                    return answer
                # Too many requests: this one was not processed, so any request can be sent again
                is_retryable = status == TOO_MANY_REQUESTS or (status >= 500 and is_repeatable)
                asked = _get_retry_after(answered)
                # A pause longer than a call should hold its caller is theirs to take: the error is answered now
                if not (is_retryable and can_retry) or (asked is not None and asked > RETRY_MAX_DELAY_SECONDS):
                    raise _to_response_error(status, answered, text)
                pause = _get_backoff(attempt) if asked is None else asked

            time.sleep(pause)
            attempt += 1

    def _send(self, request: urllib.request.Request, timeout: float) -> _Response:
        deadline = time.monotonic() + timeout
        try:
            with _OPENER.open(request, timeout=timeout) as response:
                return response.status, _lower(response.headers), _read(response, deadline)
        except urllib.error.HTTPError as error:
            # An answer of the API that is an error: not a failure of the connection
            with error:
                return error.code, _lower(error.headers), _read(error, deadline)


def _lower(headers: Any) -> Dict[str, str]:
    return {name.lower(): value for name, value in headers.items()}
