import json
from dataclasses import asdict

from .workflow import InvoiceWorkflow


def main() -> None:
    workflow = InvoiceWorkflow()
    invoice = workflow.ingest({
        "invoice_number": "inv-1001",
        "vendor_name": "Example Cloud Co.",
        "amount": "149.00",
        "currency": "USD",
        "description": "Monthly software and hosting subscription",
    })
    workflow.approve(invoice, reviewer="A. Reviewer")
    workflow.post_to_erp(invoice)
    print(json.dumps(asdict(invoice), default=str, indent=2))


if __name__ == "__main__":
    main()
