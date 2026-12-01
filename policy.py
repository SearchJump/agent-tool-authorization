"""Resource authorization after the application has verified the caller's identity."""

from dataclasses import dataclass


@dataclass(frozen=True)
class VerifiedCaller:
    subject: str
    tenant: str
    scopes: frozenset[str]


def may_read_record(caller: VerifiedCaller, action: str, owner_tenant: str) -> bool:
    """Take owner_tenant from the resource store, never from the tool request."""
    return bool(
        caller.subject
        and caller.tenant
        and caller.tenant == owner_tenant
        and action == "record.read"
        and "records.read" in caller.scopes
    )
