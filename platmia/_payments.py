"""Payments, with what the API description cannot say: waiting for the result of one.

A payment is answered as soon as its terminal has it (`sent_to_terminal`), and its result comes
later, when the customer pays. `create_and_wait` is the whole flow in one call.
"""
from __future__ import annotations

import time
from typing import Optional

from ._errors import ConnectionError, PlatmiaError, ResponseError, WaitTimeoutError
from ._generated import types
from ._generated.payments import Payments as GeneratedPayments

WAITING_STATUS = "sent_to_terminal"
DEFAULT_WAIT_TIMEOUT_SECONDS = 300.0
DEFAULT_POLL_INTERVAL_SECONDS = 2.0
# A lookup that hangs must not hold the wait: the next one is seconds away
MAX_LOOKUP_TIMEOUT_SECONDS = 10.0
# The last lookup of a wait still gets the time an answer takes
MIN_LOOKUP_TIMEOUT_SECONDS = 1.0
TOO_MANY_REQUESTS = 429


def _is_temporary(error: PlatmiaError) -> bool:
    # A lookup that failed for now says nothing about the payment: the next one may answer
    if isinstance(error, ConnectionError):
        return True
    return isinstance(error, ResponseError) and (error.status >= 500 or error.status == TOO_MANY_REQUESTS)


class Payments(GeneratedPayments):
    def create_and_wait(
        self,
        body: types.PaymentCreate,
        *,
        idempotency_key: Optional[str] = None,
        wait_timeout: float = DEFAULT_WAIT_TIMEOUT_SECONDS,
        poll_interval: float = DEFAULT_POLL_INTERVAL_SECONDS,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Payment:
        """Crea un pago y espera su resultado.

        Responde el pago cuando ya no está en el terminal: aprobado (`payment_authorized`),
        rechazado (`payment_rejected`) o cancelado (`canceled`). Si el terminal no pudo recibirlo,
        lo responde de inmediato con `started`. El pago se responde con el `expand` y el `exclude`
        que indiques al crearlo.

        `wait_timeout` es cuánto esperar el resultado, en segundos (5 minutos si no lo indicas), y
        `poll_interval` cada cuánto consultar el pago. Si la espera termina, lanza `WaitTimeoutError`
        con el pago, que sigue vivo: cancélalo o sigue esperando con `wait_for_result`. `timeout` y
        `max_retries` valen para la creación.

        Pasa tu clave en `idempotency_key`. Sin ella, el SDK genera una, que sólo protege sus propios reintentos.
        """
        payment = self.create(body, idempotency_key=idempotency_key, timeout=timeout, max_retries=max_retries)
        # What a creation says of how the payment is answered, a lookup must say too
        params: types.PaymentGetParams = {}
        if "expand" in body:
            params["expand"] = body["expand"]
        if "exclude" in body:
            params["exclude"] = body["exclude"]
        return self._wait(payment["id"], payment, wait_timeout, poll_interval, params)

    def wait_for_result(
        self,
        id: str,
        *,
        wait_timeout: float = DEFAULT_WAIT_TIMEOUT_SECONDS,
        poll_interval: float = DEFAULT_POLL_INTERVAL_SECONDS,
    ) -> types.Payment:
        """Espera el resultado de un pago ya creado. Responde y falla como `create_and_wait`."""
        return self._wait(id, None, wait_timeout, poll_interval)

    def _wait(
        self,
        id: str,
        seen: Optional[types.Payment],
        wait_timeout: float,
        poll_interval: float,
        params: Optional[types.PaymentGetParams] = None,
    ) -> types.Payment:
        """`seen` is the payment as last seen: the one just created, or none when only its id is known."""
        deadline = time.monotonic() + wait_timeout
        if seen is not None and seen["status"] != WAITING_STATUS:
            return seen

        # A payment just created was seen a moment ago: its first lookup waits its turn
        pause = poll_interval if seen is not None else 0.0
        while True:
            time.sleep(max(min(pause, deadline - time.monotonic()), 0.0))
            pause = poll_interval
            lookup_timeout = min(max(deadline - time.monotonic(), MIN_LOOKUP_TIMEOUT_SECONDS), MAX_LOOKUP_TIMEOUT_SECONDS)
            failure: Optional[PlatmiaError] = None
            try:
                # Sent once: the wait is what tries again
                seen = self.get(id, params, timeout=lookup_timeout, max_retries=0)
            except PlatmiaError as error:
                if not _is_temporary(error):
                    raise
                failure = error
            if failure is None and seen is not None and seen["status"] != WAITING_STATUS:
                return seen
            if time.monotonic() >= deadline:
                # Never seen: a payment known only by its id, whose every lookup failed
                if seen is None:
                    assert failure is not None
                    raise failure
                raise WaitTimeoutError(
                    f"El resultado del pago {id} no llegó en {wait_timeout:g} segundos. "
                    "El pago sigue vivo: cancélalo o sigue esperando con wait_for_result.",
                    seen,
                ) from failure
