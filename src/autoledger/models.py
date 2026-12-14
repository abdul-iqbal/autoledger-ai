from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from enum import StrEnum
from typing import Any


class InvoiceStatus(StrEnum):
    RECEIVED = "received"
    NEEDS_REVIEW = "needs_review"
    APPROVED = "approved"
    POSTED = "posted"
    REJECTED = "rejected"


@dataclass(frozen=True)
class AuditEvent:
    event: str
    actor: str
    details: dict[str, Any]
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Invoice:
    invoice_number: str
    vendor_name: str
    amount: Decimal
    currency: str
    description: str
    status: InvoiceStatus = InvoiceStatus.RECEIVED
    suggested_account: str | None = None
    reviewer: str | None = None
    erp_reference: str | None = None
    audit_events: list[AuditEvent] = field(default_factory=list)

    @property
    def deduplication_key(self) -> tuple[str, str]:
        return (self.vendor_name.casefold().strip(), self.invoice_number.casefold().strip())
