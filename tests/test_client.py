"""What is the Python SDK's own. Behaviour every SDK shares is a conformance case, not a test here."""
from __future__ import annotations

import time
import unittest
import urllib.request
from typing import Any, Dict, List, Tuple
from unittest import mock

import platmia
from platmia import _client, _generated
from platmia._resource import Resource

PAYMENT = '{"object": "payment", "id": "ttrx_1", "status": "payment_authorized"}'


class Sent:
    """Takes the place of the network: keeps each request and answers a payment."""

    def __init__(self) -> None:
        self.requests: List[Tuple[urllib.request.Request, float]] = []

    def __call__(self, request: urllib.request.Request, timeout: float) -> Tuple[int, Dict[str, str], str]:
        self.requests.append((request, timeout))
        return 200, {}, PAYMENT


def make_client(**options: Any) -> Tuple[platmia.Platmia, Sent]:
    client = platmia.Platmia("sk_test_1", **options)
    sent = Sent()
    mock.patch.object(client, "_send", sent).start()
    return client, sent


class Answer:
    """An answer that arrives in pieces, as `read1` gives it."""

    def __init__(self, pieces: List[bytes]) -> None:
        self.pieces = pieces

    def read1(self, size: int) -> bytes:
        return self.pieces.pop(0) if self.pieces else b""


class ClientTest(unittest.TestCase):
    def tearDown(self) -> None:
        mock.patch.stopall()

    def test_an_api_key_is_required(self) -> None:
        for api_key in ("", None, 123):
            with self.assertRaisesRegex(platmia.PlatmiaError, "Falta la API Key"):
                platmia.Platmia(api_key)  # type: ignore[arg-type]

    def test_the_address_of_the_api_is_a_full_one(self) -> None:
        with self.assertRaisesRegex(platmia.PlatmiaError, "base_url"):
            platmia.Platmia("sk_test_1", base_url="api.platmia.com")
        platmia.Platmia("sk_test_1", base_url="http://localhost:3000/")

    def test_the_api_key_is_not_in_what_a_client_prints(self) -> None:
        client = platmia.Platmia("sk_test_secret")
        self.assertNotIn("sk_test_secret", repr(client))
        self.assertNotIn("sk_test_secret", str(client))

    def test_every_resource_of_the_description_is_on_the_client(self) -> None:
        client = platmia.Platmia("sk_test_1")
        names = [name for name, value in vars(_generated.Resources).items() if isinstance(value, property)]
        self.assertIn("payments", names)
        for name in names:
            self.assertIsInstance(getattr(client, name), Resource)
        # The payments of the client are the ones with the wait
        self.assertTrue(callable(client.payments.create_and_wait))

    def test_every_error_of_the_description_is_exported(self) -> None:
        from platmia._generated import errors

        self.assertTrue(errors.ERROR_CLASSES)
        for error_class in errors.ERROR_CLASSES.values():
            self.assertIs(getattr(platmia, error_class.__name__), error_class)
            self.assertTrue(issubclass(error_class, platmia.ResponseError))
        self.assertIs(platmia.ERROR_CODES, errors.ERROR_CODES)

    def test_a_request_says_which_sdk_sent_it_and_goes_to_the_base_url(self) -> None:
        client, sent = make_client(base_url="https://api.example.test/")
        client.payments.get("ttrx_1")
        request, _ = sent.requests[0]
        self.assertEqual(request.full_url, "https://api.example.test/v1/payments/ttrx_1")
        self.assertRegex(request.get_header("User-agent") or "", r"^platmia-python/\d+\.\d+\.\d+ python/\d+\.\d+")
        self.assertEqual(request.get_header("Authorization"), "Bearer sk_test_1")

    def test_an_empty_id_is_refused_before_any_request(self) -> None:
        client, sent = make_client()
        for id in ("", None):
            with self.assertRaisesRegex(platmia.PlatmiaError, "El id del objeto falta"):
                client.payments.get(id)  # type: ignore[arg-type]
        self.assertEqual(sent.requests, [])

    def test_a_request_waits_its_own_timeout(self) -> None:
        client, sent = make_client()
        client.payments.get("ttrx_1")
        client.refunds.create({"payment_id": "ttrx_1"})
        client.refunds.create({"payment_id": "ttrx_1"}, timeout=5)
        self.assertEqual([timeout for _, timeout in sent.requests], [30, 70, 5])

    def test_an_answer_that_arrives_little_by_little_does_not_outlast_the_timeout(self) -> None:
        with self.assertRaises(TimeoutError):
            _client._read(Answer([b"{", b"}"]), time.monotonic() - 1)
        self.assertEqual(_client._read(Answer([b"{", b"}"]), time.monotonic() + 60), "{}")

    def test_an_answer_that_is_not_utf_8_is_still_read(self) -> None:
        # What is read is then refused as "not JSON", an error of the SDK, and not as a failure to decode
        self.assertEqual(_client._read(Answer([b"\xff{}"]), time.monotonic() + 60), "\ufffd{}")

    def test_a_retry_after_that_is_no_time_to_wait_is_not_followed(self) -> None:
        for value in ("-1", "soon", "nan"):
            self.assertIsNone(_client._get_retry_after({"retry-after": value}))
        self.assertEqual(_client._get_retry_after({"retry-after": "3"}), 3.0)

    def test_a_boolean_parameter_goes_as_the_api_reads_it(self) -> None:
        client, sent = make_client()
        client.request("GET", "/v1/payments", query={"test": True, "limit": 2, "none": None})
        self.assertEqual(sent.requests[0][0].full_url, "https://api.platmia.com/v1/payments?test=true&limit=2")

    def test_a_webhook_is_checked_over_text_or_bytes_only(self) -> None:
        with self.assertRaisesRegex(platmia.PlatmiaError, "tal como llegó"):
            platmia.webhooks.construct_event({"id": "evt_1"}, "t=1,v1=a", "whsec_1")  # type: ignore[arg-type]
        with self.assertRaisesRegex(platmia.PlatmiaError, "secreto de firma"):
            platmia.webhooks.construct_event("{}", "t=1,v1=a", "")
        with self.assertRaises(platmia.SignatureVerificationError):
            platmia.webhooks.construct_event(b"{}", "t=1,v1=a", "whsec_1")


if __name__ == "__main__":
    unittest.main()
