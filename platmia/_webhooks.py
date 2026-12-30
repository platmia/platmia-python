"""Webhooks: checks that a request to a `notification_url` was signed by Platmia.

The header is `X-Platmia-Signature: t=<unix seconds>,v1=<hex HMAC-SHA256 of "<t>.<body>">`,
computed with the account's signing secret (`whsec_…`) over the body as it was sent.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import List, Optional, Tuple, Union

from ._errors import PlatmiaError, SignatureVerificationError
from ._generated import types

# A signed request older than this is refused: it may be an old one sent again by someone else
DEFAULT_TOLERANCE_SECONDS = 300


def _parse_header(header: Optional[str]) -> Tuple[Optional[str], List[str]]:
    pairs = [part.strip().split("=", 1) for part in str(header or "").split(",")]
    timestamps = [pair[1] for pair in pairs if len(pair) == 2 and pair[0] == "t"]
    signatures = [pair[1] for pair in pairs if len(pair) == 2 and pair[0] == "v1"]
    return (timestamps[0] if timestamps else None), signatures


class Webhooks:
    """Los webhooks que Platmia envía a tu `notification_url`."""

    def construct_event(
        self,
        payload: Union[str, bytes],
        header: Optional[str],
        secret: str,
        *,
        tolerance: float = DEFAULT_TOLERANCE_SECONDS,
    ) -> types.WebhookEvent:
        """Comprueba la firma de un webhook y responde su evento.

        `payload` es el cuerpo de la solicitud tal como llegó: su texto o sus bytes, sin interpretar.
        `header` es el encabezado `X-Platmia-Signature`. `secret` es el secreto de firma de tu cuenta
        (`whsec_…`): Desarrolladores → Webhooks, en el panel de Platmia. `tolerance` es la antigüedad
        máxima de la firma, en segundos.

        Lanza `SignatureVerificationError` cuando la firma falta, no coincide o es demasiado antigua.
        """
        if not isinstance(payload, (str, bytes)):
            raise PlatmiaError(
                "El cuerpo del webhook debe ser el texto o los bytes de la solicitud tal como llegó, sin interpretar: "
                "la firma se calcula sobre ellos."
            )
        if not isinstance(secret, str) or not secret:
            raise PlatmiaError("Falta el secreto de firma de tu cuenta (whsec_…).")
        body = payload.encode("utf-8") if isinstance(payload, str) else payload

        timestamp, signatures = _parse_header(header)
        if not timestamp or not signatures or not timestamp.isdigit():
            raise SignatureVerificationError("El encabezado X-Platmia-Signature falta o no tiene la forma t=…,v1=….")
        expected = hmac.new(secret.encode("utf-8"), timestamp.encode("utf-8") + b"." + body, hashlib.sha256).hexdigest()
        if not any(hmac.compare_digest(signature.encode("utf-8"), expected.encode("utf-8")) for signature in signatures):
            raise SignatureVerificationError(
                "La firma del webhook no coincide: revisa el secreto de firma y que el cuerpo sea el original."
            )
        if abs(time.time() - int(timestamp)) > tolerance:
            raise SignatureVerificationError(f"El webhook fue firmado hace más de {tolerance} segundos.")

        event: types.WebhookEvent = json.loads(body.decode("utf-8"))
        return event
