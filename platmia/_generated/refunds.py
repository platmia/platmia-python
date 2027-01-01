# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Iterator, Optional

from .._resource import Resource
from . import types


class Refunds(Resource):
    """El dinero que devuelves a tus clientes, de un pago completo o de una parte."""

    def list(
        self,
        params: Optional[types.RefundListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.RefundList:
        """Listar reembolsos

        Los reembolsos de tu cuenta, del más nuevo al más antiguo. Con `payment_id`, los de un pago.
        """
        answer: types.RefundList = self._request(
            "GET",
            "/v1/refunds",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def iterate(
        self,
        params: Optional[types.RefundListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> Iterator[types.Refund]:
        """Listar reembolsos, uno por uno y del más nuevo al más antiguo: pide la página siguiente cuando la anterior se termina.

        Indica desde dónde con `starting_after`; `ending_before` es para `list`.
        """
        return self._paginate("/v1/refunds", params, timeout=timeout, max_retries=max_retries)

    def create(
        self,
        body: types.RefundCreate,
        *,
        idempotency_key: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Refund:
        """Crear un reembolso

        Devuelve a tu cliente un pago aprobado (`payment_authorized`), completo o una parte. Puedes hacer varios reembolsos de un pago, hasta completar su monto.

        - **Mercado Pago:** total o parcial, sin el terminal ni la tarjeta. La respuesta trae el reembolso en `succeeded`, o en `pending` cuando Mercado Pago todavía no lo confirma.

        - **Bci Pagos:** el día en que se aprobó el pago, el pago completo y sin la tarjeta. Desde el día siguiente, total o parcial y con la tarjeta del cliente: el terminal la pide y el reembolso se aprueba cuando el cliente la presenta. El terminal debe estar encendido y conectado. La solicitud espera su respuesta hasta 55 segundos; si todavía no llega, recibes el reembolso en `pending`.

        - **Getnet:** los reembolsos se gestionan directamente con Getnet.

        El resultado de un reembolso en `pending` lo recibes por [webhook](https://platmia.com/docs/webhooks), como `refund.succeeded` o `refund.failed`, o consultando el reembolso.

        Cuando el reembolso no se completa recibes un error, y el intento queda entre los reembolsos del pago con su estado y, si falló, su motivo. Consúltalo antes de reintentar, y reintenta con una `Idempotency-Key` nueva: con la misma clave recibes otra vez la respuesta del primer intento.

        El pago lleva la suma de sus reembolsos en `amount_refunded`, y pasa a `payment_refunded` cuando ya no queda nada por devolver.

        Envía siempre una [`Idempotency-Key`](https://platmia.com/docs/idempotencia): si la solicitud falla por la red, puedes repetirla sin riesgo de devolver el dinero dos veces.

        Pasa tu clave en `idempotency_key`. Sin ella, el SDK genera una, que sólo protege sus propios reintentos.

        Códigos de error: `invalid_idempotency_key`, `invalid_amount`, `invalid_state`, `invalid_app`, `refunds_not_supported`, `partial_refund_not_available_yet`, `amount_above_remaining`, `refund_in_progress`, `unable_to_refund_external_payment_order`, `not_found`.
        """
        answer: types.Refund = self._request(
            "POST",
            "/v1/refunds",
            body=body,
            idempotent=True,
            idempotency_key=idempotency_key,
            operation_timeout=70,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def get(
        self,
        id: str,
        params: Optional[types.RefundGetParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Refund:
        """Obtener un reembolso

        Devuelve un reembolso con su estado actual. Es la forma de conocer el resultado de uno que quedó en `pending` cuando no usas webhooks.
        """
        answer: types.Refund = self._request(
            "GET",
            self._path("/v1/refunds/{id}", id),
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer
