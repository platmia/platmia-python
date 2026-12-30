# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import TYPE_CHECKING

from .terminals import Terminals
from .payments import Payments
from .refunds import Refunds

if TYPE_CHECKING:
    from .._client import Platmia


class Resources:
    """Los recursos de la API, con el nombre que tienen en el cliente."""

    def __init__(self, client: "Platmia") -> None:
        self._terminals = Terminals(client)
        self._payments = Payments(client)
        self._refunds = Refunds(client)

    @property
    def terminals(self) -> Terminals:
        """Los equipos donde tus clientes pagan."""
        return self._terminals

    @property
    def payments(self) -> Payments:
        """Los pagos que envías a un terminal."""
        return self._payments

    @property
    def refunds(self) -> Refunds:
        """El dinero que devuelves a tus clientes, de un pago completo o de una parte."""
        return self._refunds
