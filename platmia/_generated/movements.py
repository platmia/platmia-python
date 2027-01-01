# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Iterator, Optional

from .._resource import Resource
from . import types


class Movements(Resource):
    """Conciliación: cada movimiento de dinero de tu cuenta con lo que tus proveedores informan de él, y sus resúmenes. Se habilita por cuenta; sin ella, estas rutas responden 404."""

    def list(
        self,
        params: Optional[types.MovementListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.MovementList:
        """Listar movimientos

        Los movimientos de dinero de tu cuenta, del dinero más reciente al más antiguo: se ordenan por `occurred_at`, el momento en que el dinero se movió. Combina los filtros para llegar a lo que buscas, por ejemplo los cobros de un día cuya comisión no es la de tus tarifas, o los cobros que tu proveedor liberó un día.

        Códigos de error: `invalid_date_range`.
        """
        answer: types.MovementList = self._request(
            "GET",
            "/v1/movements",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def iterate(
        self,
        params: Optional[types.MovementListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> Iterator[types.Movement]:
        """Listar movimientos, uno por uno y del más nuevo al más antiguo: pide la página siguiente cuando la anterior se termina.

        Indica desde dónde con `starting_after`; `ending_before` es para `list`.
        """
        return self._paginate("/v1/movements", params, timeout=timeout, max_retries=max_retries)

    def summary(
        self,
        params: types.MovementSummaryParams,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.MovementSummary:
        """Resumen de movimientos

        Suma lo que se movió en un rango de días: cuánto cobraste, cuánto devolviste, cuánto te cobraron de comisión y de qué tipo, cuánto recibes y cuánto de eso falta por liberar. También cuenta los cobros que pagaron más o menos comisión que la de tus tarifas. Con `group_by` recibes una fila por día, por canal o por origen.

        Códigos de error: `invalid_date_range`, `invalid_group_by`.
        """
        answer: types.MovementSummary = self._request(
            "GET",
            "/v1/movements/summary",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def releases(
        self,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.MovementReleaseCalendar:
        """Calendario de liberaciones

        El dinero que tus proveedores todavía no liberan, por el día en que lo harán: lo que vas a recibir y cuándo. Un día que ya pasó viene marcado con `overdue`.
        """
        answer: types.MovementReleaseCalendar = self._request(
            "GET",
            "/v1/movements/releases",
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def balance(
        self,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.MovementBalance:
        """Saldo en tus proveedores

        Lo que tienes hoy con cada proveedor: el saldo que informa al cierre del último día y, aparte de ese saldo, el dinero que retiene por reclamos abiertos y el que ya apartó para abonos a tu banco que todavía no envía.
        """
        answer: types.MovementBalance = self._request(
            "GET",
            "/v1/movements/balance",
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def daily_close(
        self,
        params: types.MovementDailyCloseParams,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.MovementDailyClose:
        """Cierre diario

        El cierre de cada día de un rango, por proveedor: lo que el día dejó disponible en tu saldo, los abonos a tu banco, lo que pagaste con tu saldo y lo que el proveedor retuvo por reclamos. Cada día compara el saldo que informa el proveedor con el que corresponde, y marca con `balance_differs` los días para revisar.

        Códigos de error: `invalid_date_range`.
        """
        answer: types.MovementDailyClose = self._request(
            "GET",
            "/v1/movements/daily_close",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def get(
        self,
        id: str,
        params: Optional[types.MovementGetParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Movement:
        """Obtener un movimiento

        Devuelve un movimiento. Con `expand[]=payment` o `expand[]=refund` recibes también el pago o el reembolso de Platmia al que pertenece.
        """
        answer: types.Movement = self._request(
            "GET",
            self._path("/v1/movements/{id}", id),
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer
