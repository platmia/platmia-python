"""El SDK oficial de la API de Platmia para Python.

    from platmia import Platmia

    platmia = Platmia(os.environ["PLATMIA_API_KEY"])
    payment = platmia.payments.create_and_wait({"terminal_id": "ter_…", "amount": 15990})
"""
from . import types
from ._client import Platmia
from ._errors import ConnectionError, PlatmiaError, ResponseError, SignatureVerificationError, WaitTimeoutError
from ._generated import errors as _generated_errors
from ._generated.errors import *  # noqa: F401,F403
from ._version import __version__
from ._webhooks import Webhooks

#: Para comprobar un webhook sin crear un cliente: `platmia.webhooks.construct_event(…)`.
webhooks = Webhooks()

# The errors of the API description are exported as they come: one it adds needs no change here
__all__ = [
    "ConnectionError",
    "Platmia",
    "PlatmiaError",
    "ResponseError",
    "SignatureVerificationError",
    "WaitTimeoutError",
    "Webhooks",
    "__version__",
    "types",
    "webhooks",
]
__all__ += _generated_errors.__all__
