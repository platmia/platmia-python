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

    #: URL de tu sistema donde recibes un webhook con cada cambio de estado del pago y de sus reembolsos.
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

    #: URL de tu sistema donde recibes un webhook con cada cambio de estado del pago y de sus reembolsos.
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

    #: URL de tu sistema donde recibes un webhook con cada cambio de estado del pago y de sus reembolsos.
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
    #: - `pending`: Todavía no se conoce su resultado, por ejemplo porque el terminal no ha respondido. Lo recibes por webhook, o consultando el reembolso.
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


class _MovementRequired(TypedDict):
    #: Identificador del movimiento. Comienza con `mov_`.
    id: str

    #: Tipo de objeto. Siempre `movement`.
    object: Literal["movement"]

    #: Cuenta a la que pertenece el movimiento.
    account_id: str

    #: Monto del movimiento, sin decimales y con signo: positivo cuando el dinero va hacia ti (un cobro, una bonificación) y negativo cuando sale (un reembolso, un abono a tu banco, un gasto). Así, los movimientos de un período suman su neto. En un cobro incluye la propina.
    amount: int

    #: Dónde pagó tu cliente, cuando el proveedor lo informa.
    #: - `in_person`: En un terminal de pago.
    #: - `online`: En tu sitio web o con un link de pago.
    #: - `marketplace`: En un marketplace, como Mercado Libre, que cobra su propia comisión.
    channel: Optional[Literal["in_person", "online", "marketplace"]]

    #: Moneda del movimiento, por ejemplo `clp`.
    currency: str

    #: Estado de la disputa de un cobro que tu cliente reclamó o desconoció. `null` cuando no hay disputa.
    #: - `mediation`: Tu cliente abrió un reclamo ante el proveedor.
    #: - `chargeback_open`: Tu cliente desconoció el cobro ante su banco, y el contracargo sigue abierto.
    #: - `chargeback_withheld`: El contracargo terminó y el proveedor retuvo el dinero.
    #: - `chargeback_returned`: El contracargo terminó y el proveedor te devolvió el dinero.
    dispute_status: Optional[Literal["mediation", "chargeback_open", "chargeback_withheld", "chargeback_returned"]]

    #: Comisión que el proveedor cobró por el cobro. En un reembolso, lo que el proveedor devolvió de esa comisión, en negativo. `null` mientras el proveedor no la informa.
    fee_amount: Optional[int]

    #: La comisión de un cobro, separada por tipo. Sólo trae los tipos que el cobro pagó.
    fee_details: Optional[MovementFeeDetails]

    #: Comisión que el cobro debió pagar según tus tarifas. Compárala con `fee_amount`. `null` cuando ninguna tarifa aplica al cobro.
    fee_expected_amount: Optional[int]

    #: Siempre `true`: los movimientos son de dinero real, y los pagos de un terminal simulado o en modo de prueba no aparecen entre ellos.
    livemode: bool

    #: Tu propia referencia del pago en el proveedor, cuando la informa. En un pago hecho con Platmia es el ID del pago.
    merchant_reference: Optional[str]

    #: Lo que recibes del movimiento, descontadas las comisiones, según el proveedor. `null` mientras no lo informa.
    net_amount: Optional[int]

    #: Cuándo se movió el dinero: la aprobación de un cobro, el momento de un reembolso o de un abono.
    occurred_at: str

    #: Pago de Platmia al que pertenece el movimiento. `null` cuando la venta no se hizo con Platmia.
    payment_id: Optional[str]

    #: Datos de la tarjeta con la que se pagó, con la misma forma para todos los proveedores. `null` mientras el cliente no ha pagado.
    payment_method: Optional[PaymentMethod]

    #: Proveedor que movió el dinero, por ejemplo `mercadopago`.
    provider: Optional[str]

    #: Número del pago en el proveedor. Un cobro y sus reembolsos llevan el mismo.
    provider_payment_id: Optional[str]

    #: Número del abono en el proveedor. Sólo en un movimiento de tipo `payout`.
    provider_payout_id: Optional[str]

    #: Número de la caja donde se cobró, en el proveedor. Sólo en cobros presenciales.
    provider_pos_id: Optional[str]

    #: Número del reembolso en el proveedor.
    provider_refund_id: Optional[str]

    #: Número de la sucursal donde se cobró, en el proveedor. Sólo en cobros presenciales.
    provider_store_id: Optional[str]

    #: Última vez que el proveedor cambió sus datos del pago.
    provider_updated_at: Optional[str]

    #: Reembolso de Platmia que originó el movimiento, cuando se pidió con Platmia.
    refund_id: Optional[str]

    #: Cuándo el proveedor libera el dinero del cobro para que puedas usarlo; cuando ya lo liberó, el momento en que lo hizo.
    release_date: Optional[str]

    #: Si el proveedor ya liberó el dinero del cobro.
    #: - `pending`: Todavía no: lo libera en `release_date`.
    #: - `released`: Ya está en tu saldo con el proveedor.
    release_status: Optional[Literal["pending", "released"]]

    #: Cómo llegó el movimiento a Platmia.
    #: - `platmia`: El pago se hizo con Platmia.
    #: - `provider_api`: Lo informó el proveedor: una venta o un movimiento de tu cuenta que no pasó por Platmia.
    source: Literal["platmia", "provider_api"]

    #: Qué dinero es.
    #: - `charge`: Un cobro a tu cliente.
    #: - `refund`: Un reembolso a tu cliente. Monto negativo.
    #: - `cashback`: Dinero que el proveedor te entrega sin una venta detrás, como una bonificación. Negativo cuando retira una parte.
    #: - `payout`: Un abono del proveedor a tu cuenta bancaria. Monto negativo: sale de tu saldo con el proveedor.
    #: - `expense`: Un pago que hiciste con tu saldo en el proveedor, o un envío que te cobró. Positivo cuando se te devuelve.
    #: - `dispute`: Lo que un reclamo de tu cliente te costó además del reembolso, como el envío de la devolución.
    type: Literal["charge", "refund", "cashback", "payout", "expense", "dispute"]

    #: Fecha de creación.
    created_at: str

    #: Fecha de la última modificación.
    updated_at: str


class Movement(_MovementRequired, total=False):
    """Un movimiento de dinero de tu cuenta: un cobro, un reembolso, una bonificación, un abono a tu banco, un gasto o el costo de un reclamo. Reúne los pagos que haces con Platmia y lo que cada proveedor informa de tu cuenta, también de las ventas que no pasaron por Platmia."""

    #: El pago del movimiento. Sólo con `expand[]=payment`.
    payment: Payment

    #: El reembolso del movimiento. Sólo con `expand[]=refund`.
    refund: Refund


#: Lo que se movió en un rango de días, sumado por moneda y, con `group_by`, por grupo. Cuenta el dinero de las ventas (cobros, reembolsos, bonificaciones), no los abonos a tu banco ni tus gastos.
#:
#: - `object`: Siempre `movement_summary`.
#: - `from`: Primer día del rango.
#: - `to`: Último día del rango.
#: - `group_by`: Cómo se agrupó el resumen. `null` cuando es un total por moneda.
#: - `data`: Una fila por moneda y, con `group_by`, por grupo.
MovementSummary = TypedDict(
    "MovementSummary",
    {
        "object": Literal["movement_summary"],
        "from": str,
        "to": str,
        "group_by": Optional[str],
        "data": List["MovementSummaryData"],
    },
)


class MovementReleaseCalendar(TypedDict):
    """El dinero que tus proveedores todavía no liberan, por el día en que dicen que lo harán. No depende de un rango: es todo lo que está por llegar, sin importar cuándo se cobró."""

    #: Siempre `movement_release_calendar`.
    object: Literal["movement_release_calendar"]

    #: Una fila por día, proveedor y moneda, del día más próximo al más lejano.
    data: List[MovementReleaseCalendarData]


class MovementBalance(TypedDict):
    """Lo que tienes hoy con cada proveedor: el saldo que informa y el dinero que mantiene retenido fuera de ese saldo. No depende de un rango."""

    #: Siempre `movement_balance`.
    object: Literal["movement_balance"]

    #: Una fila por proveedor y moneda.
    data: List[MovementBalanceData]


#: El cierre de cada día de un rango: lo que cada proveedor dejó disponible en tu saldo, lo que salió de él y si el saldo que informa el proveedor es el que corresponde.
#:
#: - `object`: Siempre `movement_daily_close`.
#: - `from`: Primer día del rango.
#: - `to`: Último día del rango.
#: - `data`: Una fila por día, proveedor y moneda, del día más reciente al más antiguo.
MovementDailyClose = TypedDict(
    "MovementDailyClose",
    {
        "object": Literal["movement_daily_close"],
        "from": str,
        "to": str,
        "data": List["MovementDailyCloseData"],
    },
)


class FeeRate(TypedDict):
    """Una tarifa que acordaste con un proveedor. Con tus tarifas, cada cobro lleva la comisión que debió pagar (`fee_expected_amount`) junto a la que pagó."""

    #: Identificador de la tarifa. Comienza con `frate_`.
    id: str

    #: Tipo de objeto. Siempre `fee_rate`.
    object: Literal["fee_rate"]

    #: Cuenta a la que pertenece la tarifa.
    account_id: str

    #: Sólo en una tarifa `processing`: dónde paga el cliente. `null` para cualquiera.
    #: - `in_person`: En un terminal de pago.
    #: - `online`: En tu sitio web o con un link de pago.
    channel: Optional[Literal["in_person", "online"]]

    #: Sólo en una tarifa `processing`: el tipo de tarjeta, como en el `funding` de un pago (`credit`, `debit`, `prepaid`). `null` para cualquiera.
    funding: Optional[str]

    #: Sólo en una tarifa `financing`: el número de cuotas. `null` para cualquiera.
    installments: Optional[int]

    #: Qué comisión es.
    #: - `processing`: La comisión por procesar el pago. Depende de dónde paga el cliente y con qué tarjeta.
    #: - `financing`: El costo de las cuotas sin interés que ofreces. Depende del número de cuotas.
    kind: Literal["processing", "financing"]

    #: Proveedor que cobra la comisión, por ejemplo `mercadopago`.
    provider: str

    #: Porcentaje del monto del cobro, con IVA incluido y hasta tres decimales: `2.37` es 2,37 %.
    rate: float

    #: Primer día en que aplica la tarifa, en la zona horaria de tu cuenta. Entre dos tarifas para los mismos cobros, rige la que empieza más tarde.
    starts_on: str

    #: Fecha de creación.
    created_at: str

    #: Fecha de la última modificación.
    updated_at: str


class _FeeRateCreateRequired(TypedDict):
    #: Proveedor que cobra la comisión, por ejemplo `mercadopago`.
    provider: str

    #: Qué comisión es.
    #: - `processing`: La comisión por procesar el pago. Depende de dónde paga el cliente y con qué tarjeta.
    #: - `financing`: El costo de las cuotas sin interés que ofreces. Depende del número de cuotas.
    kind: Literal["processing", "financing"]

    #: Porcentaje del monto del cobro, con IVA incluido y hasta tres decimales: `2.37` es 2,37 %.
    rate: float

    #: Primer día en que aplica la tarifa, en la zona horaria de tu cuenta. Entre dos tarifas para los mismos cobros, rige la que empieza más tarde.
    starts_on: str


class FeeRateCreate(_FeeRateCreateRequired, total=False):
    #: Sólo en una tarifa `processing`: dónde paga el cliente. `null` para cualquiera.
    #: - `in_person`: En un terminal de pago.
    #: - `online`: En tu sitio web o con un link de pago.
    channel: Optional[Literal["in_person", "online"]]

    #: Sólo en una tarifa `processing`: el tipo de tarjeta, como en el `funding` de un pago (`credit`, `debit`, `prepaid`). `null` para cualquiera.
    funding: Optional[str]

    #: Sólo en una tarifa `financing`: el número de cuotas. `null` para cualquiera.
    installments: Optional[int]


#: Las tarifas que tus cobros de los últimos 30 días parecen pagar, para que las confirmes contra lo que acordaste con cada proveedor.
#:
#: - `object`: Siempre `fee_rate_proposal`.
#: - `from`: Primer día de los cobros revisados.
#: - `to`: Último día de los cobros revisados.
#: - `data`: Una propuesta por cada grupo de cobros que puede tener su tarifa, del grupo con más cobros al que tiene menos.
FeeRateProposal = TypedDict(
    "FeeRateProposal",
    {
        "object": Literal["fee_rate_proposal"],
        "from": str,
        "to": str,
        "data": List["FeeRateProposalData"],
    },
)


class FeeRateUpdate(TypedDict, total=False):
    #: Porcentaje del monto del cobro, con IVA incluido y hasta tres decimales: `2.37` es 2,37 %.
    rate: float

    #: Primer día en que aplica la tarifa, en la zona horaria de tu cuenta. Entre dos tarifas para los mismos cobros, rige la que empieza más tarde.
    starts_on: str


class PaymentWebhookEvent(TypedDict):
    """Lo que recibe tu `notification_url` cuando un pago se crea y cada vez que cambia de estado."""

    #: Identificador del pago.
    id: str

    #: `payment.` seguido del estado del pago, por ejemplo `payment.payment_authorized`.
    event: str

    #: El pago en ese momento, con su terminal incluido.
    data: Payment


class RefundWebhookEvent(TypedDict):
    """Lo que recibe la `notification_url` de un pago cuando se crea un reembolso suyo y cada vez que ese reembolso cambia de estado."""

    #: Identificador del reembolso.
    id: str

    #: `refund.` seguido del estado del reembolso, por ejemplo `refund.succeeded`.
    event: str

    #: El reembolso en ese momento.
    data: Refund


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


#: - `limit`: Cuántos objetos trae la página.
#: - `starting_after`: Trae la página que sigue a este ID: usa el `next_cursor` de la respuesta anterior.
#: - `ending_before`: Trae la página anterior a este ID: usa el `previous_cursor` de la respuesta anterior.
#: - `from`: Sólo los movimientos desde este día, como `AAAA-MM-DD`, en la zona horaria de tu cuenta. Envíalo junto con `to`.
#: - `to`: Sólo los movimientos hasta este día, incluido. Envíalo junto con `from`.
#: - `released_on`: Sólo el dinero que tu proveedor liberó este día, como `AAAA-MM-DD`, en la zona horaria de tu cuenta, sin importar cuándo se cobró. Con `type=charge` son los cobros que cuenta el cierre diario de ese día.
#: - `type`: Sólo los movimientos de este tipo.
#: - `channel`: Sólo los movimientos de este canal.
#: - `source`: Sólo los movimientos de este origen.
#: - `fee_check`: Sólo los cobros según cómo resultó la comparación de su comisión con tus tarifas: `differs`, la comisión cobrada no es la esperada; `unchecked`, el proveedor informó la comisión y ninguna tarifa aplica al cobro.
#: - `expand`: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
#: - `exclude`: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
MovementListParams = TypedDict(
    "MovementListParams",
    {
        "limit": int,
        "starting_after": str,
        "ending_before": str,
        "from": str,
        "to": str,
        "released_on": str,
        "type": Literal["charge", "refund", "cashback", "payout", "expense", "dispute"],
        "channel": Literal["in_person", "online", "marketplace"],
        "source": Literal["platmia", "provider_api"],
        "fee_check": Literal["differs", "unchecked"],
        "expand": List[str],
        "exclude": List[str],
    },
    total=False,
)


#: - `from`: Primer día del rango, como `AAAA-MM-DD`, en la zona horaria de tu cuenta.
#: - `to`: Último día del rango, incluido. Un rango abarca hasta 366 días.
_MovementSummaryParamsRequired = TypedDict(
    "_MovementSummaryParamsRequired",
    {
        "from": str,
        "to": str,
    },
)


class MovementSummaryParams(_MovementSummaryParamsRequired, total=False):
    #: Agrupa el resumen por día, por canal o por origen de los movimientos. Sin él recibes un total por moneda.
    group_by: Literal["day", "channel", "source"]


#: - `from`: Primer día del rango, como `AAAA-MM-DD`, en la zona horaria de tu cuenta.
#: - `to`: Último día del rango, incluido. Un rango abarca hasta 366 días.
MovementDailyCloseParams = TypedDict(
    "MovementDailyCloseParams",
    {
        "from": str,
        "to": str,
    },
)


class MovementGetParams(TypedDict, total=False):
    #: Objetos relacionados que quieres recibir completos, por ejemplo `expand[]=terminal`.
    expand: List[str]

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class FeeRateListParams(TypedDict, total=False):
    #: Cuántos objetos trae la página.
    limit: int

    #: Trae la página que sigue a este ID: usa el `next_cursor` de la respuesta anterior.
    starting_after: str

    #: Trae la página anterior a este ID: usa el `previous_cursor` de la respuesta anterior.
    ending_before: str

    #: Campos que no quieres recibir, por ejemplo `exclude[]=payment_method`.
    exclude: List[str]


class FeeRateGetParams(TypedDict, total=False):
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


class MovementFeeDetails(TypedDict, total=False):
    """La comisión de un cobro, separada por tipo. Sólo trae los tipos que el cobro pagó."""

    #: Comisión por procesar el pago.
    processing: int

    #: Costo de las cuotas sin interés que ofreces a tus clientes.
    financing: int

    #: Comisión del marketplace donde se hizo la venta.
    marketplace: int

    #: Otros cargos del proveedor.
    other: int


class MovementSummaryData(TypedDict):
    """Los totales de un grupo."""

    #: El grupo: un día (`2026-12-24`), un canal (`channel`) o un origen (`source`) de los movimientos. `null` sin `group_by`.
    key: Optional[str]

    #: Moneda de los montos.
    currency: str

    #: Número de cobros.
    charge_count: int

    #: Suma de los cobros.
    charge_amount: int

    #: Número de reembolsos.
    refund_count: int

    #: Suma de los reembolsos, en negativo.
    refund_amount: int

    #: Lo que los reembolsos devolvieron de las comisiones, en negativo.
    refund_fee_amount: int

    #: Número de bonificaciones recibidas.
    cashback_count: int

    #: Bonificaciones recibidas, menos lo que el proveedor retiró de ellas.
    cashback_amount: int

    #: Cobros con los datos del proveedor: comisión, neto y liberación.
    completed_count: int

    #: Suma de esos cobros.
    completed_amount: int

    #: Comisiones de los cobros.
    fee_amount: int

    #: De ellas, por procesar los pagos.
    processing_fee_amount: int

    #: De ellas, por cuotas sin interés.
    financing_fee_amount: int

    #: De ellas, comisiones de marketplaces.
    marketplace_fee_amount: int

    #: De ellas, otros cargos.
    other_fee_amount: int

    #: Cobros cuya comisión se comparó con tus tarifas.
    fee_checked_count: int

    #: Cobros que pagaron más comisión que la de tus tarifas.
    fee_overcharged_count: int

    #: Cuánto más pagaron.
    fee_overcharged_amount: int

    #: Cobros que pagaron menos comisión que la de tus tarifas.
    fee_undercharged_count: int

    #: Cuánto menos pagaron.
    fee_undercharged_amount: int

    #: Cobros presenciales o en línea con comisión informada y sin una tarifa que les aplique.
    fee_unchecked_count: int

    #: Neto de todos los movimientos: lo que el rango te deja después de comisiones y reembolsos.
    net_amount: int

    #: Parte de ese neto que el proveedor todavía no libera.
    pending_release_amount: int

    #: Cobros en disputa.
    disputed_count: int

    #: Suma de los cobros en disputa.
    disputed_amount: int


class MovementReleaseCalendarData(TypedDict):
    """Lo que un proveedor libera en un día."""

    #: Día de la liberación, en la zona horaria de tu cuenta.
    date: str

    #: Proveedor que libera el dinero.
    provider: str

    #: Moneda del monto.
    currency: str

    #: Número de cobros que se liberan ese día.
    charge_count: int

    #: Neto que se libera ese día.
    net_amount: int

    #: `true` cuando el día ya pasó y el proveedor no informa la liberación.
    overdue: bool


class MovementBalanceData(TypedDict):
    """Lo que tienes con un proveedor."""

    #: Proveedor que tiene el dinero.
    provider: str

    #: Moneda de los montos.
    currency: str

    #: Último día del que el proveedor informó su saldo, en la zona horaria de tu cuenta.
    date: str

    #: Saldo que el proveedor informa al cierre de ese día: lo que puedes usar o recibir en tu banco.
    balance_amount: int

    #: Dinero que el proveedor retiene por reclamos de tus clientes que siguen abiertos. Vuelve a tu saldo si el reclamo se resuelve a tu favor.
    dispute_held_amount: int

    #: Dinero que el proveedor ya apartó de tu saldo para abonos a tu banco que todavía no envía.
    payout_held_amount: int


class MovementDailyCloseData(TypedDict):
    """El cierre de un día con un proveedor."""

    #: El día, en la zona horaria de tu cuenta.
    date: str

    #: Proveedor del cierre.
    provider: str

    #: Moneda de los montos.
    currency: str

    #: Cobros que el proveedor liberó ese día.
    charge_count: int

    #: Neto de esos cobros.
    charge_net_amount: int

    #: Reembolsos que descontó ese día.
    refund_count: int

    #: Lo que esos reembolsos descontaron, en negativo.
    refund_net_amount: int

    #: Bonificaciones del día, menos lo que el proveedor retiró de ellas.
    cashback_net_amount: int

    #: Lo que el día dejó disponible: cobros liberados, menos reembolsos, más bonificaciones.
    net_amount: int

    #: Abonos a tu banco hechos ese día.
    payout_count: int

    #: Suma de esos abonos, en negativo.
    payout_amount: int

    #: Lo que pagaste con tu saldo ese día, menos lo que se te devolvió.
    expense_amount: int

    #: Lo que los reclamos de tus clientes costaron ese día, además de sus reembolsos.
    dispute_amount: int

    #: Saldo que el proveedor informa al terminar el día. `null` cuando no lo informa.
    balance_amount: Optional[int]

    #: Lo que el proveedor apartó ese día para un abono que todavía no envía (negativo), o devolvió al saldo al enviarlo (positivo).
    payout_reserve_amount: int

    #: Lo que el proveedor retuvo ese día por reclamos abiertos (negativo), o devolvió al cerrarlos (positivo).
    dispute_reserve_amount: int

    #: Saldo que corresponde: el del día anterior, más lo que el día dejó, menos lo que salió. `null` sin el saldo del día o del día anterior.
    expected_balance_amount: Optional[int]

    #: Cuánto se aleja el saldo informado del que corresponde.
    balance_difference_amount: Optional[int]

    #: `true` cuando esa diferencia es más que un redondeo: un día para revisar.
    balance_differs: bool


class FeeRateProposalData(TypedDict):
    """La tarifa que pagó la mayoría de los cobros de un grupo."""

    #: Qué comisión es.
    #: - `processing`: La comisión por procesar el pago. Depende de dónde paga el cliente y con qué tarjeta.
    #: - `financing`: El costo de las cuotas sin interés que ofreces. Depende del número de cuotas.
    kind: Literal["processing", "financing"]

    #: Proveedor que cobra la comisión, por ejemplo `mercadopago`.
    provider: str

    #: Sólo en una tarifa `processing`: dónde paga el cliente. `null` para cualquiera.
    #: - `in_person`: En un terminal de pago.
    #: - `online`: En tu sitio web o con un link de pago.
    channel: Optional[Literal["in_person", "online"]]

    #: Sólo en una tarifa `processing`: el tipo de tarjeta, como en el `funding` de un pago (`credit`, `debit`, `prepaid`). `null` para cualquiera.
    funding: Optional[str]

    #: Sólo en una tarifa `financing`: el número de cuotas. `null` para cualquiera.
    installments: Optional[int]

    #: Porcentaje del monto del cobro, con IVA incluido y hasta tres decimales: `2.37` es 2,37 %.
    rate: float

    #: Cobros del grupo que pagaron esa tarifa.
    charge_count: int

    #: Cobros del grupo.
    total_count: int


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


class MovementList(TypedDict):
    """Una página de una lista de `Movement`."""

    #: Siempre `list`.
    object: Literal["list"]

    #: `true` cuando quedan más resultados después de esta página.
    has_more: bool

    #: Valor para `ending_before` que trae la página anterior. `None` en la primera página.
    previous_cursor: Optional[str]

    #: Valor para `starting_after` que trae la página siguiente. `None` en la última.
    next_cursor: Optional[str]

    #: Los objetos de esta página, del más nuevo al más antiguo.
    data: List[Movement]


class FeeRateList(TypedDict):
    """Una página de una lista de `FeeRate`."""

    #: Siempre `list`.
    object: Literal["list"]

    #: `true` cuando quedan más resultados después de esta página.
    has_more: bool

    #: Valor para `ending_before` que trae la página anterior. `None` en la primera página.
    previous_cursor: Optional[str]

    #: Valor para `starting_after` que trae la página siguiente. `None` en la última.
    next_cursor: Optional[str]

    #: Los objetos de esta página, del más nuevo al más antiguo.
    data: List[FeeRate]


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
    "Movement",
    "MovementSummary",
    "MovementReleaseCalendar",
    "MovementBalance",
    "MovementDailyClose",
    "FeeRate",
    "FeeRateCreate",
    "FeeRateProposal",
    "FeeRateUpdate",
    "PaymentWebhookEvent",
    "RefundWebhookEvent",
    "TerminalListParams",
    "TerminalGetParams",
    "PaymentListParams",
    "PaymentGetParams",
    "RefundListParams",
    "RefundGetParams",
    "MovementListParams",
    "MovementSummaryParams",
    "MovementDailyCloseParams",
    "MovementGetParams",
    "FeeRateListParams",
    "FeeRateGetParams",
    "TerminalServiceConfig",
    "MovementFeeDetails",
    "MovementSummaryData",
    "MovementReleaseCalendarData",
    "MovementBalanceData",
    "MovementDailyCloseData",
    "FeeRateProposalData",
    "TerminalList",
    "PaymentList",
    "RefundList",
    "MovementList",
    "FeeRateList",
]
