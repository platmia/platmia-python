"""The errors the SDK raises.

The ones the API answers (`ResponseError` and its classes, one per `type`, in
`_generated/errors.py`) carry what the API said; the rest are the SDK's own.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional

if TYPE_CHECKING:
    from ._generated import types


class PlatmiaError(Exception):
    """Todo error del SDK."""


class ResponseError(PlatmiaError):
    """La API respondió con un error. Cada `type` tiene su clase: `InvalidRequestError`, `AuthenticationError`, …"""

    def __init__(
        self,
        message: str,
        *,
        status: int,
        type: Optional[str],
        code: Optional[str],
        messages: List[str],
        request_id: Optional[str],
        body: Any,
    ) -> None:
        super().__init__(message)
        #: Código HTTP de la respuesta.
        self.status = status
        #: Clase del error, como `invalid_request_error`.
        self.type = type
        #: Motivo específico, cuando existe. Es estable: úsalo en tu código.
        self.code = code
        #: Para un campo inválido: el campo y el motivo, como `amount_is_invalid`.
        self.messages = messages
        #: Identificador de la solicitud: inclúyelo cuando escribas a soporte.
        self.request_id = request_id
        #: El cuerpo de la respuesta, tal como llegó.
        self.body = body


class ConnectionError(PlatmiaError):
    """No fue posible comunicarse con la API, o no respondió a tiempo.

    No se sabe si la solicitud llegó: al crear un pago o un reembolso, repítela con la misma `idempotency_key`.
    """


class SignatureVerificationError(PlatmiaError):
    """Un webhook cuya firma falta, no coincide o es demasiado antigua."""


class WaitTimeoutError(PlatmiaError):
    """La espera del resultado de un pago terminó sin él. El pago sigue vivo."""

    def __init__(self, message: str, payment: "types.Payment") -> None:
        super().__init__(message)
        #: El pago, como estaba la última vez que la API lo respondió.
        self.payment = payment
