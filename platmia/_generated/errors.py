# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Dict, Type

from .._errors import ResponseError


class AuthenticationError(ResponseError):
    """Un error de tipo `authentication_error`."""


class InvalidRequestError(ResponseError):
    """Un error de tipo `invalid_request_error`."""


class RequestError(ResponseError):
    """Un error de tipo `request_error`."""


class IdempotencyError(ResponseError):
    """Un error de tipo `idempotency_error`."""


class RateLimitError(ResponseError):
    """Un error de tipo `rate_limit_error`."""


class ApiError(ResponseError):
    """Un error de tipo `api_error`."""


# The class of an error, by the `type` the API answers
ERROR_CLASSES: Dict[str, Type[ResponseError]] = {
    "authentication_error": AuthenticationError,
    "invalid_request_error": InvalidRequestError,
    "request_error": RequestError,
    "idempotency_error": IdempotencyError,
    "rate_limit_error": RateLimitError,
    "api_error": ApiError,
}

# What each documented HTTP status means
ERROR_STATUSES: Dict[int, str] = {
    400: "La solicitud no es válida. `code` dice por qué; cuando el problema es un campo, `messages` dice cuál.",
    401: "Falta la API Key o no es válida.",
    404: "El objeto no existe o no pertenece a tu cuenta.",
    409: "La `Idempotency-Key` ya se usó para otra solicitud: un pago con otro monto u otro terminal, o un reembolso de otro pago o por otro monto.",
    429: "Demasiadas solicitudes. Espera un momento y reintenta.",
    500: "Algo falló de nuestro lado. Puedes reintentar; al crear un pago o un reembolso, hazlo con la misma `Idempotency-Key`.",
}

# What each `code` means
ERROR_CODES: Dict[str, str] = {
    "unauthorized": "Falta la API Key o no es válida.",
    "not_found": "El objeto no existe o no pertenece a tu cuenta.",
    "amount_above_remaining": "El monto supera lo que queda por reembolsar del pago.",
    "fee_rate_already_exists": "Ya tienes una tarifa para los mismos cobros que empieza ese día. Cámbiala, o crea la nueva con otro `starts_on`.",
    "invalid_amount": "El monto no es válido: el terminal no lo acepta o, en un reembolso, no es un número entero mayor que cero.",
    "invalid_app": "La integración con el proveedor del terminal no está configurada o está deshabilitada en tu cuenta. Revísala en Integraciones, en el panel de Platmia.",
    "invalid_app_credentials": "El proveedor del terminal rechazó las credenciales de la integración. Revísalas y compruébalas en Integraciones, en el panel de Platmia.",
    "invalid_date_range": "El día o el rango de días no es válido: envía cada día como `AAAA-MM-DD`, y `from` junto con `to`, anterior o igual a él. Un rango abarca hasta 366 días.",
    "invalid_group_by": "El valor de `group_by` no es uno de los que acepta el resumen.",
    "invalid_idempotency_key": "La `Idempotency-Key` supera los 100 caracteres.",
    "invalid_state": "El pago no está en un estado que permita esta acción. Por ejemplo: cancelar un pago que ya terminó, o reembolsar uno que no fue aprobado o que ya se devolvió por completo.",
    "invalid_terminal_type": "El proveedor del terminal no permite esta acción. Por ejemplo: cancelar un pago en Getnet o Bci Pagos, o vincular un terminal que no es de Bci Pagos.",
    "partial_refund_not_available_yet": "En Bci Pagos, el día del pago sólo se reembolsa el pago completo. Un reembolso parcial se puede hacer desde el día siguiente.",
    "payment_in_progress": "Otra solicitud con la misma `Idempotency-Key` sigue enviando el pago al terminal. Repítela en unos segundos, con la misma clave: recibes ese pago.",
    "refund_in_progress": "Ya hay un reembolso de este pago en curso. Espera a que termine y consulta los reembolsos del pago antes de pedir otro.",
    "refunds_not_supported": "Este pago no se puede reembolsar desde la API. En Getnet, los reembolsos se gestionan directamente con el proveedor.",
    "terminal_pairing_required": "El número de serie de un terminal Bci Pagos sólo se asigna al vincularlo con el código que muestra el equipo.",
    "unable_to_cancel_external_payment_order": "El proveedor no pudo cancelar el pago. Consúltalo: puede que el cliente ya haya pagado.",
    "unable_to_pair_terminal": "Bci Pagos rechazó el código de vinculación. Genera uno nuevo en el terminal e intenta otra vez.",
    "unable_to_refund_external_payment_order": "El reembolso no se completó. El intento queda entre los reembolsos del pago con su estado y, si falló, su motivo. Consúltalo antes de reintentar.",
}

# What the package exports of this file
__all__ = ["ERROR_CODES", "AuthenticationError", "InvalidRequestError", "RequestError", "IdempotencyError", "RateLimitError", "ApiError"]
