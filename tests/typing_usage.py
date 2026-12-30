"""How an integrator's code reads with the SDK's types. Not run: checked by mypy with the tests.

A line marked `type: ignore[…]` must be an error: mypy fails when the mark is not needed.
"""
from __future__ import annotations

import os
from typing import Iterator, List, Optional

import platmia
from platmia import InvalidRequestError, Platmia, ResponseError, WaitTimeoutError
from platmia.types import Payment, PaymentList, Refund, Terminal, WebhookEvent

client = Platmia(os.environ["PLATMIA_API_KEY"], timeout=20, max_retries=3)

terminal: Terminal = client.terminals.create({"type": "simulated", "description": "Caja 1"})
payment: Payment = client.payments.create_and_wait(
    {"terminal_id": terminal["id"], "amount": 15990},
    idempotency_key="pedido-1042",
    wait_timeout=90,
)
amount: int = payment["amount"]
authorized: bool = payment["status"] == "payment_authorized"
payment_method = payment["payment_method"]
last4: Optional[str] = payment_method["last4"] if payment_method else None

page: PaymentList = client.payments.list({"limit": 50, "expand": ["terminal"]})
payments: List[Payment] = page["data"]
refunds: Iterator[Refund] = client.refunds.iterate({"payment_id": payment["id"]})
refund: Refund = client.refunds.create({"payment_id": payment["id"], "amount": 5000}, idempotency_key="devolucion-1")
client.terminals.update(terminal["id"], {"description": "Caja 2"})

event: WebhookEvent = client.webhooks.construct_event(b"{}", "t=1,v1=a", "whsec_1", tolerance=60)
event_payment: Payment = platmia.webhooks.construct_event("{}", None, "whsec_1")["data"]

try:
    client.payments.cancel(payment["id"])
except InvalidRequestError as error:
    code: Optional[str] = error.code
    request_id: Optional[str] = error.request_id
except WaitTimeoutError as error:
    waiting: Payment = error.payment
except ResponseError as error:
    status: int = error.status

# What the types must refuse
client.payments.create({"amount": 15990})  # type: ignore[typeddict-item]
client.payments.create({"terminal_id": "ter_1", "amount": "15990"})  # type: ignore[typeddict-item]
client.payments.create({"terminal_id": "ter_1", "amount": 1, "tip": 1})  # type: ignore[typeddict-unknown-key]
client.terminals.create({"type": "printer"})  # type: ignore[typeddict-item]
client.payments.get(payment["id"], idempotency_key="x")  # type: ignore[call-arg]
payment["total"]  # type: ignore[typeddict-item]
