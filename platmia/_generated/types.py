# Generated from the description of the Platmia API. Do not edit: a change made here is lost
# the next time the file is written.
from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, TypedDict


class Terminal(TypedDict):
    """Un terminal de pago (POS) de tu cuenta: el equipo donde tu cliente paga. Lo registras una vez y desde entonces le envías pagos."""

    #: Identificador del terminal. Comienza con `ter_`.
    id: str

    #: Tipo de objeto. Siempre `terminal`.
    object: Literal["terminal"]

    #: Cuenta a la que pertenece el terminal.
    account_id: str

    #: Tienda Shopify a la que está asociado el terminal, cuando cobra órdenes de Shopify POS.
    app_shopify_id: Optional[str]

    #: Nombre con el que reconoces el terminal, por ejemplo `Caja 1`.
    description: Optional[str]

    #: Identificador del equipo en el proveedor. Mercado Pago: el ID del dispositivo. Getnet: el ID del terminal. Bci Pagos: el número de serie, que sólo se asigna al vincular el terminal.
    external_id: Optional[str]

    #: Sucursal de la tienda a la que está asociado el terminal.
    location_id: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado.
    metadata: Optional[Dict[str, Any]]

    #: Sistema de ventas cuyas órdenes cobra el terminal.
    sales_source: Optional[Literal["shopify", "vtex", "bsale"]]

    #: Configuración que pide cada proveedor.
    service_config: Optional[TerminalServiceConfig]

    #: Proveedor del terminal. `simulated` es un terminal de pruebas que no necesita un equipo.
    type: Literal["bcipagos", "getnet", "mercadopago", "simulated"]

    #: Nombre del proveedor, para mostrar.
    type_name: str

    #: Fecha de creación.
    created_at: str

    #: Fecha de la última modificación.
    updated_at: str


class _TerminalCreateRequired(TypedDict):
    #: Proveedor del terminal. `simulated` es un terminal de pruebas que no necesita un equipo.
    type: Literal["bcipagos", "getnet", "mercadopago", "simulated"]


class TerminalCreate(_TerminalCreateRequired, total=False):
    #: Nombre con el que reconoces el terminal, por ejemplo `Caja 1`.
    description: Optional[str]

    #: Identificador del equipo en el proveedor. Requerido en Mercado Pago y Getnet. No lo envíes para Bci Pagos: se asigna al vincular el terminal.
    external_id: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado. En Mercado Pago, `operating_mode` (`PDV` o `STANDALONE`) configura el modo de operación del equipo: usa `PDV` para cobrar desde la API.
    metadata: Optional[Dict[str, Any]]

    #: Configuración que pide cada proveedor.
    service_config: Optional[TerminalServiceConfig]

    #: Sistema de ventas cuyas órdenes cobra el terminal.
    sales_source: Optional[Literal["shopify", "vtex", "bsale"]]

    #: Tienda Shopify a la que está asociado el terminal, cuando cobra órdenes de Shopify POS.
    app_shopify_id: Optional[str]

    #: Sucursal de la tienda a la que está asociado el terminal.
    location_id: Optional[str]


class TerminalUpdate(TypedDict, total=False):
    """Sólo cambian los campos que envías. El proveedor (`type`) de un terminal no se puede cambiar."""

    #: Nombre con el que reconoces el terminal, por ejemplo `Caja 1`.
    description: Optional[str]

    #: Identificador del equipo en el proveedor. Requerido en Mercado Pago y Getnet. No lo envíes para Bci Pagos: se asigna al vincular el terminal.
    external_id: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado. En Mercado Pago, `operating_mode` (`PDV` o `STANDALONE`) configura el modo de operación del equipo: usa `PDV` para cobrar desde la API.
    metadata: Optional[Dict[str, Any]]

    #: Configuración que pide cada proveedor.
    service_config: Optional[TerminalServiceConfig]

    #: Sistema de ventas cuyas órdenes cobra el terminal.
    sales_source: Optional[Literal["shopify", "vtex", "bsale"]]

    #: Tienda Shopify a la que está asociado el terminal, cuando cobra órdenes de Shopify POS.
    app_shopify_id: Optional[str]

    #: Sucursal de la tienda a la que está asociado el terminal.
    location_id: Optional[str]


class TerminalPairing(TypedDict):
    #: Código de 5 dígitos que muestra el terminal. Dura cerca de 5 minutos.
    code: str


class _PaymentRequired(TypedDict):
    #: Identificador del pago.
    id: str

    #: Tipo de objeto. Siempre `payment`.
    object: Literal["payment"]

    #: Cuenta a la que pertenece el pago.
    account_id: str

    #: Monto a cobrar, en pesos chilenos y sin decimales.
    amount: int

    #: Monto reembolsado hasta ahora.
    amount_refunded: int

    #: Veces que el pago se envió al terminal.
    attempts: int

    #: Fecha en que el pago fue aprobado.
    authorized_at: Optional[str]

    #: Fecha en que cancelaste el pago.
    canceled_at: Optional[str]

    #: Canal por el que paga tu cliente.
    #: - `in_person`: Tu cliente paga en persona, en un terminal.
    channel: Literal["in_person"]

    #: Moneda. Siempre `clp`.
    currency: Literal["clp"]

    #: Descripción del pago, para tu referencia.
    description: Optional[str]

    #: Identificador del pago en el proveedor del terminal.
    external_id: Optional[str]

    #: Por qué no se concretó un pago en `payment_rejected`. `null` en los demás.
    #: - `refused`: El proveedor o el terminal rechazó el pago: la tarjeta fue rechazada o el pago se canceló en el terminal. `failure_message` trae su motivo.
    #: - `unreachable`: El pago no llegó al terminal.
    #: - `no_response`: El terminal no respondió: nadie presentó la tarjeta o el equipo perdió la conexión.
    failure_code: Optional[Literal["refused", "unreachable", "no_response"]]

    #: Motivo del rechazo, en palabras del proveedor.
    failure_message: Optional[str]

    #: Valor del encabezado `Idempotency-Key` con el que se creó el pago.
    idempotency_key: Optional[str]

    #: `true` cuando el pago mueve dinero real. `false` en un terminal simulado o en modo de prueba.
    livemode: bool

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado.
    metadata: Optional[Dict[str, Any]]

    #: URL de tu sistema donde recibes un webhook con cada cambio de estado.
    notification_url: Optional[str]

    #: Datos de la tarjeta con la que se pagó, con la misma forma para todos los proveedores. `null` mientras el cliente no ha pagado.
    payment_method: Optional[PaymentMethod]

    #: Proveedor que procesa el pago. Es el `type` de su terminal.
    provider: Optional[str]

    #: Número de operación que el proveedor le dio al pago aprobado. Con él encuentras el pago en el proveedor. `null` mientras el pago no está aprobado y cuando el proveedor no lo informa.
    provider_payment_id: Optional[str]

    #: `true` cuando el pago tiene un reembolso, total o parcial.
    refunded: bool

    #: Fecha del último reembolso.
    refunded_at: Optional[str]

    #: Fecha en que el pago fue rechazado. `null` en un pago que no está en `payment_rejected`.
    rejected_at: Optional[str]

    #: Fecha en que el terminal recibió el pago.
    sent_at: Optional[str]

    #: Estado del pago.
    #: - `started`: El pago fue creado. Si la respuesta de la creación trae este estado, el terminal no pudo recibirlo.
    #: - `sent_to_terminal`: El pago está en el terminal, esperando al cliente.
    #: - `payment_authorized`: El pago fue aprobado. Es el único estado que confirma que el cliente pagó.
    #: - `payment_rejected`: El pago no se concretó: la tarjeta fue rechazada, se canceló en el terminal o el terminal no respondió.
    #: - `payment_refunded`: El pago fue reembolsado por completo.
    #: - `canceled`: Cancelaste el pago desde la API antes de que el cliente pagara.
    status: Literal["started", "sent_to_terminal", "payment_authorized", "payment_rejected", "payment_refunded", "canceled"]

    #: Identificador de la orden en tu tienda. Para un terminal asociado a Shopify, es la orden que se marca como pagada cuando el pago se aprueba.
    store_external_id: Optional[str]

    #: Estado de un pago que es una parte de un pago dividido de Shopify POS. `null` en los demás pagos.
    store_payment_status: Optional[Literal["pending", "settling", "settled", "voided"]]

    #: Terminal al que se envió el pago.
    terminal_id: Optional[str]

    #: Propina que tu cliente agregó en el terminal, además de `amount`. `0` cuando no dejó propina.
    tip_amount: int

    #: Fecha de creación.
    created_at: str

    #: Fecha de la última modificación.
    updated_at: str


class Payment(_PaymentRequired, total=False):
    """Un pago que tu cliente hace en un terminal. Nace en `started`, pasa a `sent_to_terminal` cuando el terminal lo recibe y termina según su resultado."""

    #: El terminal del pago. Sólo con `expand[]=terminal`.
    terminal: Terminal


class PaymentMethod(TypedDict):
    """Datos de la tarjeta con la que se pagó, con la misma forma para todos los proveedores. `null` mientras el cliente no ha pagado."""

    #: Marca de la tarjeta: `visa`, `mastercard`, `amex`, `diners`, `presto`, `mercadopago` o `unknown`. `null` cuando el proveedor no la informa.
    brand: Optional[str]

    #: Nombre de la marca, para mostrar.
    brand_name: Optional[str]

    #: Tipo de tarjeta: `credit`, `debit`, `prepaid`, `mercadopago` (saldo en cuenta) o `unknown`.
    funding: Optional[str]

    #: Últimos 4 dígitos de la tarjeta.
    last4: Optional[str]

    #: Primeros dígitos de la tarjeta.
    bin: Optional[str]

    #: Número de cuotas. `1` cuando el pago es sin cuotas.
    installments: int

    #: Código de autorización del pago. `null` cuando el proveedor no lo informa.
    auth_code: Optional[str]


class _PaymentCreateRequired(TypedDict):
    #: Terminal donde se cobrará.
    terminal_id: str

    #: Monto a cobrar, en pesos chilenos y sin decimales. En Getnet, el mínimo es $500.
    amount: int


class PaymentCreate(_PaymentCreateRequired, total=False):
    #: Descripción del pago, para tu referencia.
    description: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado.
    metadata: Optional[Dict[str, Any]]

    #: URL de tu sistema donde recibes un webhook con cada cambio de estado.
    notification_url: Optional[str]

    #: Identificador de la orden en tu tienda. Para un terminal asociado a Shopify, es la orden que se marca como pagada cuando el pago se aprueba.
    store_external_id: Optional[str]

    #: Objetos relacionados que quieres recibir completos en la respuesta.
    expand: List[str]

    #: Campos que no quieres recibir en la respuesta.
    exclude: List[str]


class PaymentUpdate(TypedDict, total=False):
    """Sólo cambian los campos que envías. El monto y el terminal de un pago no se pueden cambiar."""

    #: Descripción del pago, para tu referencia.
    description: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado.
    metadata: Optional[Dict[str, Any]]

    #: URL de tu sistema donde recibes un webhook con cada cambio de estado.
    notification_url: Optional[str]

    #: Identificador de la orden en tu tienda. Para un terminal asociado a Shopify, es la orden que se marca como pagada cuando el pago se aprueba.
    store_external_id: Optional[str]


class PaymentAction(TypedDict, total=False):
    #: Objetos relacionados que quieres recibir completos en la respuesta.
    expand: List[str]

    #: Campos que no quieres recibir en la respuesta.
    exclude: List[str]


class _RefundRequired(TypedDict):
    #: Identificador del reembolso. Comienza con `ref_`.
    id: str

    #: Tipo de objeto. Siempre `refund`.
    object: Literal["refund"]

    #: Cuenta a la que pertenece el reembolso.
    account_id: str

    #: Monto del reembolso, en pesos chilenos y sin decimales.
    amount: int

    #: Moneda. Siempre `clp`.
    currency: Literal["clp"]

    #: Por qué falló un reembolso en `failed`. `null` en los demás.
    #: - `refused`: El proveedor o el terminal rechazó el reembolso. `failure_message` trae su motivo.
    #: - `unreachable`: No fue posible comunicarse con el proveedor o con el terminal.
    #: - `no_response`: El terminal no respondió: nadie presentó la tarjeta o el equipo perdió la conexión.
    failure_code: Optional[Literal["refused", "unreachable", "no_response"]]

    #: Motivo del rechazo, en palabras del proveedor.
    failure_message: Optional[str]

    #: Valor del encabezado `Idempotency-Key` con el que se creó el reembolso.
    idempotency_key: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado.
    metadata: Optional[Dict[str, Any]]

    #: Cómo vuelve el dinero en un terminal Bci Pagos. `null` en los demás proveedores.
    #: - `void`: Anulación: el día del pago, por el pago completo y sin la tarjeta.
    #: - `return`: Devolución: desde el día siguiente, con la tarjeta del cliente en el terminal.
    method: Optional[Literal["void", "return"]]

    #: Pago que se reembolsa.
    payment_id: str

    #: Identificador del reembolso en el proveedor del terminal, cuando lo informa.
    provider_refund_id: Optional[str]

    #: Motivo del reembolso, para tu referencia.
    reason: Optional[str]

    #: Desde dónde se pidió el reembolso.
    #: - `api`: Tu integración, con una API Key.
    #: - `admin`: Una persona, en el panel de Platmia.
    #: - `store`: Un reembolso hecho en tu tienda, por ejemplo en Shopify POS.
    #: - `provider`: Directamente en el proveedor del terminal, por ejemplo en tu cuenta de Mercado Pago.
    source: Optional[Literal["api", "admin", "store", "provider"]]

    #: Estado del reembolso.
    #: - `pending`: Todavía no se conoce su resultado, por ejemplo porque el terminal no ha respondido. Consulta el reembolso para conocerlo.
    #: - `succeeded`: El dinero volvió a tu cliente. Es el único estado que suma en el `amount_refunded` del pago.
    #: - `failed`: El reembolso no se hizo. `failure_code` dice por qué.
    status: Literal["pending", "succeeded", "failed"]

    #: Identificador del reembolso en tu tienda, cuando se pidió desde ella.
    store_refund_id: Optional[str]

    #: Fecha de creación.
    created_at: str

    #: Fecha de la última modificación.
    updated_at: str


class Refund(_RefundRequired, total=False):
    """Un reembolso de un pago: dinero que vuelve a tu cliente, todo el pago o una parte. Un pago puede tener varios, y la suma de los que terminan en `succeeded` es su `amount_refunded`."""

    #: El pago del reembolso. Sólo con `expand[]=payment`.
    payment: Payment


class _RefundCreateRequired(TypedDict):
    #: Pago a reembolsar. Debe estar aprobado (`payment_authorized`).
    payment_id: str


class RefundCreate(_RefundCreateRequired, total=False):
    #: Monto a reembolsar: un número entero mayor que cero, hasta lo que queda del pago. Si no lo envías, se reembolsa todo lo que queda.
    amount: int

    #: Motivo del reembolso, para tu referencia.
    reason: Optional[str]

    #: Datos propios que quieras guardar junto al objeto, como pares clave-valor (máximo 50 claves). Lo que envías se combina con lo ya guardado.
    metadata: Optional[Dict[str, Any]]

    #: Objetos relacionados que quieres recibir completos en la respuesta.
    expand: List[str]

    #: Campos que no quieres recibir en la respuesta.
    exclude: List[str]


class WebhookEvent(TypedDict):
    """Lo que recibe tu `notification_url` cada vez que un pago cambia de estado."""

    #: Identificador del pago.
    id: str

    #: `payment.` seguido del estado del pago, por ejemplo `payment.payment_authorized`.
    event: str

    #: El pago en ese momento, con su terminal incluido.
    data: Payment


class TerminalListParams(TypedDict, total=False):
    #: Cuántos objetos trae la página.
    limit: int

    #: Trae la página que sigue a este ID: usa el `next_cursor` de la respuesta anterior.
    starting_after: str

    #: Trae la página anterior a este ID: usa el `previous_cursor` de la respuesta anterior.
    ending_before: str

    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class TerminalGetParams(TypedDict, total=False):
    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class PaymentListParams(TypedDict, total=False):
    #: Cuántos objetos trae la página.
    limit: int

    #: Trae la página que sigue a este ID: usa el `next_cursor` de la respuesta anterior.
    starting_after: str

    #: Trae la página anterior a este ID: usa el `previous_cursor` de la respuesta anterior.
    ending_before: str

    #: Sólo los pagos cuya descripción contiene este texto.
    description: str

    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class PaymentGetParams(TypedDict, total=False):
    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class RefundListParams(TypedDict, total=False):
    #: Cuántos objetos trae la página.
    limit: int

    #: Trae la página que sigue a este ID: usa el `next_cursor` de la respuesta anterior.
    starting_after: str

    #: Trae la página anterior a este ID: usa el `previous_cursor` de la respuesta anterior.
    ending_before: str

    #: Sólo los reembolsos de este pago.
    payment_id: str

    #: Sólo los reembolsos en este estado.
    status: Literal["pending", "succeeded", "failed"]

    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class RefundGetParams(TypedDict, total=False):
    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class TerminalServiceConfig(TypedDict, total=False):
    """Configuración que pide cada proveedor."""

    #: `true` cuando el equipo pertenece al ambiente de pruebas del proveedor (Getnet y Bci Pagos).
    test_mode: bool

    #: ID de sucursal. Requerido en Getnet.
    branch_id: str

    #: Número de serie del equipo. Requerido en Getnet.
    serial_number: str


class TerminalList(TypedDict):
    """Una página de una lista de `Terminal`."""

    #: Siempre `list`.
    object: Literal["list"]

    #: `true` cuando quedan más resultados después de esta página.
    has_more: bool

    #: Valor para `ending_before` que trae la página anterior. `None` en la primera página.
    previous_cursor: Optional[str]

    #: Valor para `starting_after` que trae la página siguiente. `None` en la última.
    next_cursor: Optional[str]

    #: Los objetos de esta página, del más nuevo al más antiguo.
    data: List[Terminal]


class PaymentList(TypedDict):
    """Una página de una lista de `Payment`."""

    #: Siempre `list`.
    object: Literal["list"]

    #: `true` cuando quedan más resultados después de esta página.
    has_more: bool

    #: Valor para `ending_before` que trae la página anterior. `None` en la primera página.
    previous_cursor: Optional[str]

    #: Valor para `starting_after` que trae la página siguiente. `None` en la última.
    next_cursor: Optional[str]

    #: Los objetos de esta página, del más nuevo al más antiguo.
    data: List[Payment]


class RefundList(TypedDict):
    """Una página de una lista de `Refund`."""

    #: Siempre `list`.
    object: Literal["list"]

    #: `true` cuando quedan más resultados después de esta página.
    has_more: bool

    #: Valor para `ending_before` que trae la página anterior. `None` en la primera página.
    previous_cursor: Optional[str]

    #: Valor para `starting_after` que trae la página siguiente. `None` en la última.
    next_cursor: Optional[str]

    #: Los objetos de esta página, del más nuevo al más antiguo.
    data: List[Refund]


# What `platmia.types` exports of this file
__all__ = [
    "Terminal",
    "TerminalCreate",
    "TerminalUpdate",
    "TerminalPairing",
    "Payment",
    "PaymentMethod",
    "PaymentCreate",
    "PaymentUpdate",
    "PaymentAction",
    "Refund",
    "RefundCreate",
    "WebhookEvent",
    "TerminalListParams",
    "TerminalGetParams",
    "PaymentListParams",
    "PaymentGetParams",
    "RefundListParams",
    "RefundGetParams",
    "TerminalServiceConfig",
    "TerminalList",
    "PaymentList",
    "RefundList",
]
