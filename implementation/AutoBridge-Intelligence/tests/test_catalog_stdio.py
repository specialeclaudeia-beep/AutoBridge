import io
import json
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.agents.catalog_agent import CatalogAgent
from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.transport.catalog_stdio import (
    PROTOCOL_ID,
    handle_catalog_message,
    serve_catalog_stdio,
)


class CatalogStdioProtocolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        base = Path(self.temp.name)
        self.index = CapabilityIndex(
            storage_path=base / "index" / "capability-index.json",
            inbox_directory=base / "inbox",
        )
        self.index.sync_builtin_manifests()
        self.agent = CatalogAgent(self.index)

    def tearDown(self):
        self.temp.cleanup()

    def make_request(self, action, data=None, request_id="test-001"):
        return {
            "protocol": PROTOCOL_ID,
            "request_id": request_id,
            "action": action,
            "input": data or {},
        }

    def test_search_request_returns_matching_capability(self):
        response = handle_catalog_message(
            self.agent,
            json.dumps(self.make_request("search_capabilities", {"query": "search files"})),
        )
        self.assertTrue(response["ok"])
        self.assertEqual(response["request_id"], "test-001")
        self.assertEqual(response["result"]["matches"][0]["component_id"], "aaap.files")
        self.assertIsNone(response["error"])

    def test_multiple_json_lines_are_served_in_order(self):
        requests = [
            self.make_request("index_status", request_id="one"),
            self.make_request("resolve_activation", {"activation_name": "files.search"}, "two"),
        ]
        input_bytes = "".join(json.dumps(item) + "\n" for item in requests).encode("utf-8")
        output = io.BytesIO()
        serve_catalog_stdio(self.agent, io.BytesIO(input_bytes), output)
        responses = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len(responses), 2)
        self.assertEqual([item["request_id"] for item in responses], ["one", "two"])
        self.assertTrue(all(item["ok"] for item in responses))

    def test_unknown_action_is_rejected(self):
        response = handle_catalog_message(
            self.agent,
            json.dumps(self.make_request("register_component", {"manifest": {}})),
        )
        self.assertFalse(response["ok"])
        self.assertEqual(response["error"]["code"], "UNSUPPORTED_ACTION")

    def test_unknown_input_fields_are_rejected(self):
        response = handle_catalog_message(
            self.agent,
            json.dumps(self.make_request("search_capabilities", {"query": "files", "execute": True})),
        )
        self.assertFalse(response["ok"])
        self.assertEqual(response["error"]["code"], "INVALID_INPUT")

    def test_wrong_protocol_is_rejected(self):
        request = self.make_request("index_status")
        request["protocol"] = "AB_CATALOG_STDIO_0.1"
        response = handle_catalog_message(self.agent, json.dumps(request))
        self.assertFalse(response["ok"])
        self.assertEqual(response["error"]["code"], "UNSUPPORTED_PROTOCOL")

    def test_malformed_line_does_not_stop_following_requests(self):
        good = json.dumps(self.make_request("index_status", request_id="after-error"))
        input_bytes = b"{not-json}\n" + good.encode("utf-8") + b"\n"
        output = io.BytesIO()
        serve_catalog_stdio(self.agent, io.BytesIO(input_bytes), output)
        responses = [json.loads(line) for line in output.getvalue().splitlines()]
        self.assertEqual(len(responses), 2)
        self.assertFalse(responses[0]["ok"])
        self.assertEqual(responses[0]["error"]["code"], "MALFORMED_JSON")
        self.assertTrue(responses[1]["ok"])
        self.assertEqual(responses[1]["request_id"], "after-error")

    def test_duplicate_json_keys_are_rejected(self):
        raw = '{"protocol":"AB_CATALOG_STDIO_1.0","request_id":"x","action":"index_status","input":{},"input":{}}'
        response = handle_catalog_message(self.agent, raw)
        self.assertFalse(response["ok"])
        self.assertEqual(response["error"]["code"], "INVALID_JSON")

    def test_catalogue_transport_does_not_change_index_revision(self):
        before = self.index.status_summary()["revision"]
        request = self.make_request("export_public_catalogue")
        response = handle_catalog_message(self.agent, json.dumps(request))
        after = self.index.status_summary()["revision"]
        self.assertTrue(response["ok"])
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
