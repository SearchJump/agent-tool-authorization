import unittest
from unittest.mock import create_autospec

from policy import VerifiedCaller
from record_service import RecordRef, Records, read_record


class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.records = create_autospec(Records, instance=True)
        self.caller = VerifiedCaller("reviewer", "north", frozenset({"records.read"}))

    def test_authorized_read_is_bound_to_id_and_tenant(self):
        ref = RecordRef("example", "north")
        self.records.lookup.return_value = ref
        self.records.read_scoped.return_value = "synthetic result"
        self.assertEqual(read_record(self.caller, "example", self.records), "synthetic result")
        self.records.read_scoped.assert_called_once_with(ref)

    def test_denied_requests_never_fetch_record_contents(self):
        for ref in (None, RecordRef("example", "south"), RecordRef("different", "north")):
            with self.subTest(ref=ref):
                self.records.lookup.return_value = ref
                with self.assertRaises(PermissionError):
                    read_record(self.caller, "example", self.records)
                self.records.read_scoped.assert_not_called()
