"""Los objetos y parámetros de la API, como tipos: `from platmia.types import Payment`."""
from typing import Union

from ._generated import types as _generated
from ._generated.types import *  # noqa: F401,F403
from ._generated.types import PaymentWebhookEvent, RefundWebhookEvent

#: El evento de un webhook: de un pago (`payment.<estado>`) o de un reembolso (`refund.<estado>`).
#: `data["object"]` dice cuál de los dos trae.
WebhookEvent = Union[PaymentWebhookEvent, RefundWebhookEvent]

__all__ = [*_generated.__all__, "WebhookEvent"]
