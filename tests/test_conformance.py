"""Runs the cases every SDK must pass (`sdks/conformance`) with this SDK.

The cases are data in neutral terms: this file only translates them into calls of the Python SDK,
whose names and units (snake_case, seconds) are already the ones of a case.
"""
from __future__ import annotations

import collections.abc
import json
import pathlib
import subprocess
import unittest
import urllib.request
from typing import Any, Dict, List

import platmia

SDKS_PATH = pathlib.Path(__file__).resolve().parents[2]
SERVER_PATH = SDKS_PATH / "conformance" / "server.js"
SAMPLES: Dict[str, Dict[str, str]] = json.loads((SDKS_PATH / "samples.json").read_text("utf-8"))["operations"]

ERROR_KINDS = {
    "connection": platmia.ConnectionError,
    "signature": platmia.SignatureVerificationError,
    "wait_timeout": platmia.WaitTimeoutError,
    "response": platmia.ResponseError,
    # The SDK refused the call itself: its plain error, not one about an answer or the lack of one
    "usage": platmia.PlatmiaError,
}


def to_pascal_case(name: str) -> str:
    return "".join(word.capitalize() for word in name.split("_"))


def ask(url: str, body: Any = None) -> Any:
    data = None if body is None else json.dumps(body).encode("utf-8")
    with urllib.request.urlopen(urllib.request.Request(url, data=data)) as response:
        return json.loads(response.read())


def make_call(client: platmia.Platmia, call: Dict[str, Any]) -> Any:
    method = getattr(getattr(client, call["resource"]), call["method"])
    result = method(*call["args"], **call["options"])
    # A list read object by object comes as an iterator: a case expects all of them
    return list(result) if isinstance(result, collections.abc.Iterator) else result


class ConformanceTest(unittest.TestCase):
    server: "subprocess.Popen[str]"
    url: str
    cases: List[Dict[str, Any]]
    client: platmia.Platmia

    @classmethod
    def setUpClass(cls) -> None:
        cls.server = subprocess.Popen(["node", str(SERVER_PATH)], stdout=subprocess.PIPE, text=True)
        assert cls.server.stdout is not None
        cls.url = json.loads(cls.server.stdout.readline())["url"]
        answer = ask(f"{cls.url}/__cases")
        cls.cases = answer["cases"]
        cls.client = platmia.Platmia(answer["api_key"], base_url=cls.url)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.terminate()
        cls.server.wait()
        assert cls.server.stdout is not None
        cls.server.stdout.close()

    def assert_error(self, error: BaseException, expected: Dict[str, Any]) -> None:
        self.assertIsInstance(error, ERROR_KINDS[expected["kind"]], repr(error))
        if expected["kind"] == "usage":
            self.assertIs(type(error), platmia.PlatmiaError, repr(error))
        if isinstance(error, platmia.WaitTimeoutError):
            self.assertEqual(error.payment["status"], expected["payment_status"])
        if isinstance(error, platmia.ResponseError):
            if expected.get("type"):
                self.assertIsInstance(error, getattr(platmia, to_pascal_case(expected["type"])))
            self.assertEqual(
                {
                    "status": error.status,
                    "type": error.type,
                    "code": error.code,
                    "messages": error.messages,
                    "request_id": error.request_id,
                },
                {name: expected.get(name) for name in ("status", "type", "code", "messages", "request_id")},
            )

    def test_cases(self) -> None:
        self.assertTrue(self.cases)
        for case in self.cases:
            with self.subTest(case["name"]):
                ask(f"{self.url}/__start", {"id": case["id"]})

                expect = case["expect"]
                if "error" in expect:
                    with self.assertRaises(platmia.PlatmiaError) as raised:
                        make_call(self.client, case["call"])
                    self.assert_error(raised.exception, expect["error"])
                else:
                    self.assertEqual(make_call(self.client, case["call"]), expect["result"])

                verdict = ask(f"{self.url}/__verify", {})
                self.assertTrue(verdict["ok"], "\n".join(verdict["failures"]))

                if "sample" in case:
                    # The code of the docs sample, with `platmia` as the client it names
                    ask(f"{self.url}/__start", {"id": case["id"]})
                    exec(SAMPLES[case["sample"]]["python"], {"platmia": self.client})
                    verdict = ask(f"{self.url}/__verify", {})
                    self.assertTrue(verdict["ok"], "\n".join(["the docs sample:", *verdict["failures"]]))


if __name__ == "__main__":
    unittest.main()
