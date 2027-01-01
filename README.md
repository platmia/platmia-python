# Platmia para Python

El SDK oficial de la [API de Platmia](https://platmia.com/docs). Cobra en terminales de pago (POS) de Mercado Pago, Getnet y Bci Pagos con una sola integración: creas un pago, el terminal le cobra a tu cliente y recibes el resultado.

## Instalación

```bash
pip install platmia
```

Funciona con Python 3.9 o superior, no instala nada más e incluye sus tipos.

## Tu primer pago

Copia tu API Key desde el [panel de Platmia](https://admin.platmia.com/), en **Desarrolladores → API Keys**, y úsala sólo desde tu servidor.

```python
import os

from platmia import Platmia

platmia = Platmia(os.environ["PLATMIA_API_KEY"])

# Un terminal simulado: se comporta como uno real, responde solo y no mueve dinero
terminal = platmia.terminals.create({"type": "simulated", "description": "Terminal de pruebas"})

payment = platmia.payments.create_and_wait(
    {"terminal_id": terminal["id"], "amount": 15990, "description": "Pedido 1042"},
    idempotency_key="pedido-1042",
)

if payment["status"] == "payment_authorized":
    ...  # El cliente pagó: entrega el pedido
```

`create_and_wait` envía el pago al terminal y espera a que el cliente pague. Responde el pago cuando ya tiene un resultado:

| `status` | Qué pasó |
| --- | --- |
| `payment_authorized` | El cliente pagó. Es el único estado que confirma el pago. |
| `payment_rejected` | El pago no se concretó: la tarjeta fue rechazada, se canceló en el terminal o el terminal dejó de responder. |
| `canceled` | Cancelaste el pago desde la API. |
| `started` | El terminal no pudo recibir el pago: está apagado, sin conexión u ocupado. Revísalo y crea un pago nuevo. |

Con el terminal simulado, el monto decide el resultado: `4001` es un pago rechazado, `4002` un terminal que nunca responde y cualquier otro un pago aprobado. Más en [Pruebas](https://platmia.com/docs/pruebas).

Cada objeto es un diccionario con los mismos campos que responde la API, descritos en la [referencia](https://platmia.com/docs/api/pagos).

### Cuánto esperar

`create_and_wait` espera hasta 5 minutos. Si el resultado no llega, lanza `WaitTimeoutError` con el pago, que sigue vivo en el terminal: cancélalo o sigue esperando.

```python
from platmia import WaitTimeoutError

try:
    platmia.payments.create_and_wait(
        {"terminal_id": terminal["id"], "amount": 15990},
        idempotency_key="pedido-1042",
        wait_timeout=90,
    )
except WaitTimeoutError as error:
    platmia.payments.cancel(error.payment["id"])
    # o: platmia.payments.wait_for_result(error.payment["id"])
```

Si prefieres no esperar en la misma llamada, crea el pago con `payments.create` y entérate del resultado por [webhook](#webhooks).

## Idempotencia

Al crear un pago o un reembolso, pasa tu propia clave en `idempotency_key`, por ejemplo el número de tu pedido. Si repites la solicitud con la misma clave recibes lo ya creado: nunca se cobra ni se devuelve dos veces.

```python
platmia.refunds.create(
    {"payment_id": payment["id"], "amount": 5000, "reason": "Cambio de talla"},
    idempotency_key="devolucion-1042-1",
)
```

La clave lleva letras sin acento, números y signos. Cuando no pasas una, el SDK genera la suya para que sus propios reintentos sean seguros.

## Webhooks

Platmia avisa a la `notification_url` de un pago cada vez que el pago o uno de sus reembolsos cambia de estado. `construct_event` comprueba que la solicitud viene de Platmia y responde el evento. Necesita el cuerpo tal como llegó, sin interpretar, y el secreto de firma de tu cuenta: **Desarrolladores → Webhooks**, en el panel.

```python
import os

from flask import Flask, request
from platmia import SignatureVerificationError, webhooks

app = Flask(__name__)


@app.post("/webhooks/platmia")
def platmia_webhook():
    try:
        event = webhooks.construct_event(
            request.get_data(),
            request.headers.get("X-Platmia-Signature"),
            os.environ["PLATMIA_WEBHOOK_SECRET"],
        )
    except SignatureVerificationError:
        return "", 400

    # event["event"] es `payment.` o `refund.` y el estado; event["data"] es el pago o el reembolso
    if event["event"] == "payment.payment_authorized":
        ...  # Guarda el evento y procésalo después de responder
    return "", 200
```

## Listas

`list` responde una página; `iterate` recorre todos los objetos, del más nuevo al más antiguo, y pide cada página cuando la necesita.

```python
page = platmia.payments.list({"limit": 50})
print(len(page["data"]), page["has_more"])

for refund in platmia.refunds.iterate({"payment_id": payment["id"]}):
    print(refund["id"], refund["status"])
```

Con `expand` recibes completo un objeto relacionado, y con `exclude` dejas fuera los campos que no usas:

```python
with_terminal = platmia.payments.get(payment["id"], {"expand": ["terminal"]})
print(with_terminal["terminal"]["description"])
```

## Conciliación

Con [Conciliación](https://platmia.com/docs/conciliacion) activa en tu cuenta, `movements` responde cada movimiento de dinero con lo que tu proveedor informa de él (su comisión, su neto, cuándo se libera), y `fee_rates` guarda las tarifas que acordaste, contra las que se compara la comisión de cada cobro.

```python
# Lo que diciembre dejó, y cuánto de eso falta por liberar
summary = platmia.movements.summary({"from": "2026-12-01", "to": "2026-12-31"})
print(summary["data"][0]["net_amount"], summary["data"][0]["pending_release_amount"])

# Los días cuyo saldo en el proveedor no cuadra
close = platmia.movements.daily_close({"from": "2026-12-01", "to": "2026-12-31"})
print([day["date"] for day in close["data"] if day["balance_differs"]])

# Los cobros que tu proveedor liberó un día, sin importar cuándo se cobraron
released = platmia.movements.list({"type": "charge", "released_on": "2026-12-31"})
print(len(released["data"]), released["has_more"])

# Los cobros que no pagaron la comisión de tus tarifas
for movement in platmia.movements.iterate({"type": "charge", "fee_check": "differs"}):
    print(movement["id"], movement["fee_amount"], movement["fee_expected_amount"])
```

## Errores

Cuando la API responde con un error, el SDK lanza un `ResponseError` de la clase de su `type`. Trae el `code`, que es estable y puedes usar en tu código, y el `request_id`, que nos ayuda a encontrar tu solicitud si escribes a soporte.

```python
from platmia import ConnectionError, InvalidRequestError

try:
    platmia.payments.cancel(payment["id"])
except InvalidRequestError as error:
    if error.code != "invalid_state":
        raise
    # El pago ya terminó: no hay nada que cancelar
except ConnectionError:
    ...  # No hubo respuesta: consulta el pago antes de decidir
```

| Clase | Cuándo |
| --- | --- |
| `InvalidRequestError` | La solicitud no es válida, o el objeto no existe. `code` dice por qué y `messages` qué campo. |
| `AuthenticationError` | Falta la API Key o no es válida. |
| `IdempotencyError` | La clave de idempotencia ya se usó para otra solicitud. |
| `RateLimitError` | Demasiadas solicitudes. |
| `ApiError` | Algo falló del lado de Platmia. |
| `ConnectionError` | No fue posible comunicarse con la API, o no respondió a tiempo. |
| `WaitTimeoutError` | La espera de un pago terminó sin su resultado. Trae el pago, que sigue vivo. |
| `SignatureVerificationError` | Un webhook cuya firma falta, no coincide o es demasiado antigua. |

Todas extienden `PlatmiaError`. El significado de cada `code` está en [Errores](https://platmia.com/docs/errores) y en `ERROR_CODES`.

## Reintentos y tiempos de espera

El SDK reintenta por ti, hasta 2 veces y con una pausa creciente, lo que es seguro repetir: las consultas, las actualizaciones, y la creación de un pago o de un reembolso, que viajan con su clave de idempotencia. Cada solicitud espera hasta 30 segundos; un reembolso, hasta 70, porque en algunos terminales el cliente debe presentar su tarjeta. Si la API pide una pausa antes de reintentar, el SDK la respeta cuando es de hasta 8 segundos; con una mayor, recibes el error de inmediato. Los tiempos van en segundos.

```python
platmia = Platmia(os.environ["PLATMIA_API_KEY"], max_retries=3, timeout=20)

# O sólo para una solicitud
platmia.payments.get(payment["id"], max_retries=0, timeout=5)
```

## Tipos

```python
from platmia.types import Payment, Terminal


def deliver(payment: Payment) -> None: ...
```

Los tipos describen cada objeto, parámetro y estado de la API, con la misma documentación que la [referencia](https://platmia.com/docs/api/pagos). Tu editor y `mypy` o `pyright` los usan sin configurar nada.

## Código asíncrono

El cliente es síncrono. Desde `asyncio`, por ejemplo en FastAPI, llama cada operación con `asyncio.to_thread`:

```python
payment = await asyncio.to_thread(platmia.payments.get, payment_id)
```

## Documentación

- [Inicio rápido](https://platmia.com/docs/inicio-rapido)
- [Ciclo de vida de un pago](https://platmia.com/docs/ciclo-de-vida)
- [Proveedores](https://platmia.com/docs/proveedores): qué ofrece cada uno
- [Conciliación](https://platmia.com/docs/conciliacion): lo que tus proveedores te cobraron, te deben y te pagaron
- [Referencia de la API](https://platmia.com/docs/api/terminales)
