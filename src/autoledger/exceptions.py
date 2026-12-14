class AutoLedgerError(Exception):
    """Base error for the client-safe workflow."""


class ValidationError(AutoLedgerError):
    """Raised when invoice data fails deterministic validation."""


class DuplicateInvoiceError(AutoLedgerError):
    """Raised when the vendor/invoice-number key already exists."""


class InvalidTransitionError(AutoLedgerError):
    """Raised when a workflow action violates the approval boundary."""
