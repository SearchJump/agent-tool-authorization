"""Read-only service boundary behind a trusted authentication middleware."""

from dataclasses import dataclass
from typing import Protocol

from policy import VerifiedCaller, may_read_record


@dataclass(frozen=True)
class RecordRef:
    record_id: str
    tenant: str


class Records(Protocol):
    def lookup(self, record_id: str) -> RecordRef | None: ...
    def read_scoped(self, ref: RecordRef) -> str: ...


def read_record(caller: VerifiedCaller, record_id: str, records: Records) -> str:
    """The adapter receives caller from middleware, never from tool arguments.

    read_scoped must match both ID and tenant in the data query, including if
    the record was reassigned between the metadata lookup and the read.
    """
    ref = records.lookup(record_id)
    if ref is None or ref.record_id != record_id:
        raise PermissionError("Record unavailable")
    if not may_read_record(caller, "record.read", ref.tenant):
        raise PermissionError("Record unavailable")
    return records.read_scoped(ref)
