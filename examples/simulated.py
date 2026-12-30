"""The whole flow against the real API, with a simulated terminal: no device, no money.

    PLATMIA_API_KEY=… python examples/simulated.py

It creates a simulated terminal, charges it three times (approved, rejected, never answered and
then canceled), refunds part of the approved payment and deletes the terminal.
`PLATMIA_BASE_URL` points it at another API, for example a local one.
"""
import os

from platmia import Platmia, WaitTimeoutError

platmia = Platmia(os.environ["PLATMIA_API_KEY"], base_url=os.environ.get("PLATMIA_BASE_URL"))

# The amount decides what a simulated terminal answers
REJECTED_AMOUNT = 4001
UNANSWERED_AMOUNT = 4002

terminal = platmia.terminals.create({"type": "simulated", "description": "SDK de Python: ejemplo"})
print("Terminal", terminal["id"])

try:
    approved = platmia.payments.create_and_wait(
        {"terminal_id": terminal["id"], "amount": 15990, "description": "Pago aprobado"}
    )
    print("Aprobado:", approved["id"], approved["status"], approved["payment_method"])

    rejected = platmia.payments.create_and_wait(
        {"terminal_id": terminal["id"], "amount": REJECTED_AMOUNT, "description": "Pago rechazado"}
    )
    print("Rechazado:", rejected["id"], rejected["status"])

    try:
        platmia.payments.create_and_wait(
            {"terminal_id": terminal["id"], "amount": UNANSWERED_AMOUNT, "description": "Sin respuesta"},
            wait_timeout=8,
        )
    except WaitTimeoutError as error:
        canceled = platmia.payments.cancel(error.payment["id"])
        print("Sin respuesta, cancelado:", canceled["id"], canceled["status"])

    refund = platmia.refunds.create({"payment_id": approved["id"], "amount": 5000, "reason": "Ejemplo"})
    refunded = platmia.payments.get(approved["id"])
    print("Reembolso:", refund["id"], refund["status"], "reembolsado:", refunded["amount_refunded"])
finally:
    platmia.terminals.delete(terminal["id"])
    print("Terminal eliminado")
