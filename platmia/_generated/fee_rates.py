# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Iterator, Optional

from .._resource import Resource
from . import types


class FeeRates(Resource):
    """Conciliación: las tarifas que acordaste con tus proveedores, contra las que se compara la comisión de cada cobro. Se habilita por cuenta; sin ella, estas rutas responden 404."""

    def list(
        self,
        params: Optional[types.FeeRateListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.FeeRateList:
        """Listar tarifas

        Las tarifas de tu cuenta, de la más nueva a la más antigua.
        """
        answer: types.FeeRateList = self._request(
            "GET",
            "/v1/fee_rates",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def iterate(
        self,
        params: Optional[types.FeeRateListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> Iterator[types.FeeRate]:
        """Listar tarifas, uno por uno y del más nuevo al más antiguo: pide la página siguiente cuando la anterior se termina.

        Indica desde dónde con `starting_after`; `ending_before` es para `list`.
        """
        return self._paginate("/v1/fee_rates", params, timeout=timeout, max_retries=max_retries)

    def create(
        self,
        body: types.FeeRateCreate,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.FeeRate:
        """Crear una tarifa

        Registra una tarifa que acordaste con un proveedor. Desde ese momento, cada cobro al que aplica lleva en `fee_expected_amount` la comisión que debió pagar, también los cobros anteriores desde `starts_on`.

        Una tarifa `processing` puede decir a qué cobros aplica con `channel` y `funding`; una `financing`, con `installments`. Lo que dejas vacío vale para cualquiera, y para un cobro rige la tarifa que más dice de él.

        Cuando tu proveedor cambia una tarifa, crea otra con su nuevo `starts_on`: la anterior sigue valiendo para los cobros de antes.

        Códigos de error: `fee_rate_already_exists`.
        """
        answer: types.FeeRate = self._request(
            "POST",
            "/v1/fee_rates",
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def proposal(
        self,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.FeeRateProposal:
        """Proponer tarifas

        Las tarifas que tus cobros de los últimos 30 días parecen pagar: para cada grupo de cobros que puede tener su tarifa, la que pagó la mayoría. Úsala como punto de partida y confírmala contra lo que acordaste con tu proveedor antes de crear cada tarifa.
        """
        answer: types.FeeRateProposal = self._request(
            "GET",
            "/v1/fee_rates/proposal",
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def get(
        self,
        id: str,
        params: Optional[types.FeeRateGetParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.FeeRate:
        """Obtener una tarifa

        Devuelve una tarifa.
        """
        answer: types.FeeRate = self._request(
            "GET",
            self._path("/v1/fee_rates/{id}", id),
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def update(
        self,
        id: str,
        body: types.FeeRateUpdate,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.FeeRate:
        """Actualizar una tarifa

        Corrige el porcentaje de una tarifa o el día desde el que aplica. La comisión esperada de tus cobros se vuelve a calcular. Para otros cobros (otro canal, otro tipo de tarjeta, otro número de cuotas), crea otra tarifa.

        Códigos de error: `fee_rate_already_exists`.
        """
        answer: types.FeeRate = self._request(
            "PUT",
            self._path("/v1/fee_rates/{id}", id),
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def delete(
        self,
        id: str,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.FeeRate:
        """Eliminar una tarifa

        Elimina una tarifa. Los cobros a los que aplicaba dejan de compararse con ella.
        """
        answer: types.FeeRate = self._request(
            "DELETE",
            self._path("/v1/fee_rates/{id}", id),
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer
