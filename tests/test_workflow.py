import unittest

from autoledger import InvoiceStatus, InvoiceWorkflow
from autoledger.exceptions import DuplicateInvoiceError, InvalidTransitionError, ValidationError


class InvoiceWorkflowTest(unittest.TestCase):
    def setUp(self) -> None:
        self.workflow = InvoiceWorkflow()
        self.payload = {
            "invoice_number": "inv-1001",
            "vendor_name": "Example Cloud Co.",
            "amount": "149.00",
            "currency": "USD",
            "description": "Monthly software subscription",
        }

    def test_ingest_validates_and_routes_to_human_review(self) -> None:
        invoice = self.workflow.ingest(self.payload)
        self.assertEqual(InvoiceStatus.NEEDS_REVIEW, invoice.status)
        self.assertEqual("Software subscriptions", invoice.suggested_account)
        self.assertEqual("invoice_ingested", invoice.audit_events[0].event)

    def test_invalid_amount_is_rejected(self) -> None:
        for amount in ("0", "NaN", "Infinity"):
            with self.subTest(amount=amount), self.assertRaises(ValidationError):
                self.workflow.ingest({**self.payload, "amount": amount})

    def test_duplicate_vendor_invoice_pair_is_rejected(self) -> None:
        self.workflow.ingest(self.payload)
        with self.assertRaises(DuplicateInvoiceError):
            self.workflow.ingest({**self.payload, "vendor_name": " example cloud co. "})

    def test_erp_post_requires_human_approval(self) -> None:
        invoice = self.workflow.ingest(self.payload)
        with self.assertRaises(InvalidTransitionError):
            self.workflow.post_to_erp(invoice)

    def test_approved_invoice_can_be_posted_with_audit_trail(self) -> None:
        invoice = self.workflow.ingest(self.payload)
        self.workflow.approve(invoice, reviewer="A. Reviewer")
        self.workflow.post_to_erp(invoice)
        self.assertEqual(InvoiceStatus.POSTED, invoice.status)
        self.assertEqual("DEMO-INV-1001", invoice.erp_reference)
        self.assertEqual(["invoice_ingested", "invoice_approved", "invoice_posted"], [event.event for event in invoice.audit_events])

    def test_rejected_invoice_cannot_be_posted(self) -> None:
        invoice = self.workflow.ingest(self.payload)
        self.workflow.reject(invoice, reviewer="A. Reviewer", reason="Amount does not match purchase order")
        with self.assertRaises(InvalidTransitionError):
            self.workflow.post_to_erp(invoice)


if __name__ == "__main__":
    unittest.main()
