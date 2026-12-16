"""Tests du prototype AUTH D3-D8 : unitaires + chaque sonde comme sous-test."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE), str(HERE / "sondes"), str(HERE.parents[1] / "src")]

from auth_proto import canonical  # noqa: E402
from auth_proto.errors import Deny  # noqa: E402
from auth_proto.options import RECOMMENDED, AuthOptions  # noqa: E402
from auth_proto.paths import lexical_check  # noqa: E402
from auth_proto.tickets import SingleUseTicketStore  # noqa: E402
import sonde_auth_d3_d8 as sondes  # noqa: E402


class OptionsTests(unittest.TestCase):
    def test_recommended_values(self):
        self.assertEqual(
            (RECOMMENDED.d3_approval, RECOMMENDED.d4_permissions, RECOMMENDED.d5_authorization,
             RECOMMENDED.d6_file_scope, RECOMMENDED.d7_path_check, RECOMMENDED.d8_working),
            ("ONE_SHOT", "POLICY_PLUS_MANIFEST", "SINGLE_USE_TICKET", "LOCAL_READ_ONLY", "OPENED_HANDLE",
             "OWNER_PRIVATE"))

    def test_invalid_option_rejected(self):
        for kwargs in ({"d3_approval": "ALWAYS"}, {"d6_file_scope": "ALL"}, {"d3_approval_ttl_s": 0},
                       {"d3_approval_ttl_s": True}, {"d7_allow_reparse_points": 1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                AuthOptions(**kwargs)

    def test_permission_universe(self):
        self.assertEqual(RECOMMENDED.granted_permission_universe(), {"filesystem.read"})
        self.assertIn("filesystem.write", AuthOptions(d6_file_scope="LOCAL_READ_WRITE").granted_permission_universe())


class CanonicalTests(unittest.TestCase):
    def test_types_and_order(self):
        self.assertEqual(canonical.digest({"a": 1, "b": "x"}), canonical.digest({"b": "x", "a": 1}))
        self.assertNotEqual(canonical.digest([1]), canonical.digest([True]))
        self.assertNotEqual(canonical.digest({"a": "bc"}), canonical.digest({"ab": "c"}))
        deep = [1]
        for _ in range(40):
            deep = [deep]
        for bad in (1.0, float("nan"), {1: "x"}, b"x", (1,), "\ud800", deep):
            with self.subTest(bad=repr(bad)[:30]), self.assertRaises(canonical.CanonicalError):
                canonical.digest(bad)

    def test_frozen_copy_detached(self):
        data = {"a": [1]}
        copy = canonical.frozen_copy(data)
        data["a"].append(2)
        self.assertEqual(copy, {"a": [1]})


class LexicalTests(unittest.TestCase):
    def test_allowed(self):
        for path in ("C:\\Users\\demo\\Documents", "/tmp/console", "/tmp/nullable", "D:\\com10", "/tmp/a.con"):
            with self.subTest(path=path):
                lexical_check(path, "LOCAL_READ_ONLY")


class TicketTests(unittest.TestCase):
    def test_store(self):
        now = [0.0]
        store = SingleUseTicketStore(lambda: now[0])
        ticket = store.issue("d", 10)
        self.assertNotIn(ticket, repr(store._records))  # secret non stocké en clair
        store.consume(ticket, "d")
        with self.assertRaises(Deny) as ctx:
            store.consume(ticket, "d")
        self.assertEqual(ctx.exception.code, "DENY_TICKET_REUSED")
        other = store.issue("d", 10)
        with self.assertRaises(Deny) as ctx:
            store.consume(other, "autre")
        self.assertEqual(ctx.exception.code, "DENY_TICKET_SCOPE_MISMATCH")
        with self.assertRaises(Deny) as ctx:
            store.consume(other, "d")  # brûlé par l'essai précédent
        self.assertEqual(ctx.exception.code, "DENY_TICKET_REUSED")


class ProbeTests(unittest.TestCase):
    def test_probes_proto(self):
        for row in sondes.run("proto"):
            with self.subTest(sonde=row["id"]):
                self.assertEqual(row["observe"], row["attendu"], row["titre"])


if __name__ == "__main__":
    unittest.main()
