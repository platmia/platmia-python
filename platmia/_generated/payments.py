# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Iterator, Optional

from .._resource import Resource
from . import types


class Payments(Resource):
    """Los pagos que envías a un terminal."""

    def list(
        self,
        params: Optional[types.PaymentListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.PaymentList:
        """Listar pagos

        Los pagos de tu cuenta, del más nuevo al más antiguo.
        """
        answer: types.PaymentList = self._request(
            "GET",
            "/v1/payments",
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def iterate(
        self,
        params: Optional[types.PaymentListParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> Iterator[types.Payment]:
        """Listar pagos, uno por uno y del más nuevo al más antiguo: pide la página siguiente cuando la anterior se termina.

        Indica desde dónde con `starting_after`; `ending_before` es para `list`.
        """
        return self._paginate("/v1/payments", params, timeout=timeout, max_retries=max_retries)

    def create(
        self,
        body: types.PaymentCreate,
        *,
        idempotency_key: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Payment:
        """Crear un pago

        Crea un pago y lo envía al terminal, que le cobra a tu cliente. La respuesta llega de inmediato, sin esperar a que el cliente pague: el resultado lo recibes por [webhook](https://platmia.com/docs/webhooks) en tu `notification_url`, o consultando el pago.

        Revisa el `status` de la respuesta. Con `sent_to_terminal`, el pago está en el terminal. Con `started`, el terminal no pudo recibirlo (por ejemplo, está apagado, sin conexión u ocupado): revisa el terminal y crea un pago nuevo, con otra `Idempotency-Key`.

        Envía siempre una [`Idempotency-Key`](https://platmia.com/docs/idempotencia): si la solicitud falla por la red, puedes repetirla sin riesgo de cobrar dos veces.

        Pasa tu clave en `idempotency_key`. Sin ella, el SDK genera una, que sólo protege sus propios reintentos.

        Códigos de error: `invalid_idempotency_key`, `payment_in_progress`, `not_found`.
        """
        answer: types.Payment = self._request(
            "POST",
            "/v1/payments",
            body=body,
            idempotent=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def get(
        self,
        id: str,
        params: Optional[types.PaymentGetParams] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Payment:
        """Obtener un pago

        Devuelve un pago con su estado actual. Es la forma de conocer el resultado cuando no usas webhooks.
        """
        answer: types.Payment = self._request(
            "GET",
            self._path("/v1/payments/{id}", id),
            query=params,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def update(
        self,
        id: str,
        body: types.PaymentUpdate,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Payment:
        """Actualizar un pago

        Cambia los datos de un pago. Sólo cambian los campos que envías; el monto y el terminal no se pueden cambiar.
        """
        answer: types.Payment = self._request(
            "PUT",
            self._path("/v1/payments/{id}", id),
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer

    def cancel(
        self,
        id: str,
        body: Optional[types.PaymentAction] = None,
        *,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
    ) -> types.Payment:
        """Cancelar un pago

        Retira del terminal un pago que el cliente todavía no hace, y lo deja en `canceled`. Disponible en Mercado Pago y en el terminal simulado. En Getnet y Bci Pagos el pago se cancela en el propio terminal, y termina en `payment_rejected`.

        Códigos de error: `invalid_state`, `invalid_terminal_type`, `invalid_app`, `unable_to_cancel_external_payment_order`.
        """
        answer: types.Payment = self._request(
            "POST",
            self._path("/v1/payments/{id}/cancel", id),
            body=body,
            timeout=timeout,
            max_retries=max_retries,
        )
        return answer
