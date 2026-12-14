from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any

from .exceptions import DuplicateInvoiceError, InvalidTransitionError, ValidationError
from .models import AuditEvent, Invoice, InvoiceStatus


class InvoiceWorkflow:
    """In-memory vertical slice with an explicit human approval boundary.

    Storage and ERP calls are intentionally replaceable boundaries. This sample
    uses synthetic input and a deterministic mock ERP reference.
    """

    def __init__(self) -> None:
        self._invoices: dict[tuple[str, str], Invoice] = {}

    def ingest(self, payload: dict[str, Any], actor: str = "system") -> Invoice:
        invoice = self._validate(payload)
        key = invoice.deduplication_key
        if key in self._invoices:
            raise DuplicateInvoiceError("This vendor and invoice number already exist.")

        invoice.suggested_account = self._suggest_account(invoice.description)
        invoice.status = InvoiceStatus.NEEDS_REVIEW
        invoice.audit_events.append(AuditEvent(
            event="invoice_ingested",
            actor=actor,
            details={"suggested_account": invoice.suggested_account},
        ))
        self._invoices[key] = invoice
        return invoice

    def approve(self, invoice: Invoice, reviewer: str) -> Invoice:
        if invoice.status is not InvoiceStatus.NEEDS_REVIEW:
            raise InvalidTransitionError("Only invoices awaiting review can be approved.")
        if not reviewer.strip():
            raise ValidationError("A named human reviewer is required.")

        invoice.status = InvoiceStatus.APPROVED
        invoice.reviewer = reviewer.strip()
        invoice.audit_events.append(AuditEvent(
            event="invoice_approved",
            actor=invoice.reviewer,
            details={"account": invoice.suggested_account},
        ))
        return invoice

    def reject(self, invoice: Invoice, reviewer: str, reason: str) -> Invoice:
        if invoice.status is not InvoiceStatus.NEEDS_REVIEW:
            raise InvalidTransitionError("Only invoices awaiting review can be rejected.")
        if not reviewer.strip() or not reason.strip():
            raise ValidationError("Reviewer and rejection reason are required.")

        invoice.status = InvoiceStatus.REJECTED
        invoice.reviewer = reviewer.strip()
        invoice.audit_events.append(AuditEvent(
            event="invoice_rejected",
            actor=invoice.reviewer,
            details={"reason": reason.strip()},
        ))
        return invoice

    def post_to_erp(self, invoice: Invoice, actor: str = "erp-adapter") -> Invoice:
        if invoice.status is not InvoiceStatus.APPROVED:
            raise InvalidTransitionError("Human approval is required before ERP posting.")

        invoice.erp_reference = f"DEMO-{invoice.invoice_number.upper()}"
        invoice.status = InvoiceStatus.POSTED
        invoice.audit_events.append(AuditEvent(
            event="invoice_posted",
            actor=actor,
            details={"erp_reference": invoice.erp_reference},
        ))
        return invoice

    @staticmethod
    def _validate(payload: dict[str, Any]) -> Invoice:
        required = ["invoice_number", "vendor_name", "amount", "currency", "description"]
        missing = [field for field in required if not str(payload.get(field, "")).strip()]
        if missing:
            raise ValidationError(f"Missing required fields: {', '.join(missing)}")

        try:
            amount = Decimal(str(payload["amount"]))
        except (InvalidOperation, ValueError) as exc:
            raise ValidationError("Amount must be a valid decimal.") from exc
        if not amount.is_finite() or amount <= 0:
            raise ValidationError("Amount must be a finite decimal greater than zero.")

        currency = str(payload["currency"]).upper().strip()
        if len(currency) != 3 or not currency.isalpha():
            raise ValidationError("Currency must be a three-letter code.")

        return Invoice(
            invoice_number=str(payload["invoice_number"]).strip(),
            vendor_name=str(payload["vendor_name"]).strip(),
            amount=amount,
            currency=currency,
            description=str(payload["description"]).strip(),
        )

    @staticmethod
    def _suggest_account(description: str) -> str:
        normalized = description.casefold()
        rules = {
            "software": "Software subscriptions",
            "hosting": "Cloud and hosting",
            "travel": "Travel expense",
            "legal": "Professional services",
        }
        return next((account for token, account in rules.items() if token in normalized), "Needs classification")
