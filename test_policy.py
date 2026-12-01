import unittest
from dataclasses import replace

from policy import VerifiedCaller, may_read_record


class ReadPolicyTests(unittest.TestCase):
    def setUp(self):
        self.caller = VerifiedCaller("analyst", "north", frozenset({"records.read"}))

    def test_same_tenant_and_read_scope(self):
        self.assertTrue(may_read_record(self.caller, "record.read", "north"))

    def test_other_tenant(self):
        self.assertFalse(may_read_record(self.caller, "record.read", "south"))

    def test_missing_scope(self):
        caller = replace(self.caller, scopes=frozenset())
        self.assertFalse(may_read_record(caller, "record.read", "north"))

    def test_unrecognized_action(self):
        self.assertFalse(may_read_record(self.caller, "record.write", "north"))

    def test_missing_identity(self):
        for caller in [replace(self.caller, subject=""), replace(self.caller, tenant="")]:
            with self.subTest(caller=caller):
                self.assertFalse(may_read_record(caller, "record.read", "north"))

    def test_missing_resource_owner(self):
        self.assertFalse(may_read_record(self.caller, "record.read", ""))


if __name__ == "__main__":
    unittest.main()
