# AutoLedger AI

[![Tests](https://github.com/abdul-iqbal/autoledger-ai/actions/workflows/tests.yml/badge.svg)](https://github.com/abdul-iqbal/autoledger-ai/actions/workflows/tests.yml)

## AI-Powered Accounting Assistant

AutoLedger AI is a client-safe finance-operations engineering project exploring controlled invoice intake, validation, classification, human approval, and ERP posting.

The repository now includes a runnable Python vertical slice. It accepts structured synthetic invoice data, validates it, detects duplicates, proposes an account, requires a named human reviewer, and posts only approved invoices to a deterministic mock ERP adapter.

## Implemented Vertical Slice

- Deterministic invoice validation with decimal-safe amounts and currency checks
- Vendor/invoice-number duplicate detection
- Transparent rule-based account suggestion
- Explicit `received → needs_review → approved/rejected → posted` control boundary
- Human reviewer required before the ERP adapter can run
- Ordered audit events for every workflow decision
- Six unit tests covering validation, duplicates, approval, rejection, posting, and audit history
- GitHub Actions verification on Python 3.11–3.13

Run it locally:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python -m autoledger.demo
```

This is deliberately a narrow workflow sample—not a production accounting product. OCR, model-based extraction, persistent storage, provider integrations, and real ERP writes remain planned work.

---

## Vision

Traditional accounting processes are heavily dependent on manual data entry and repetitive administrative work.

AutoLedger AI is being designed to help businesses:

- Automate bookkeeping workflows
- Process invoices and receipts
- Extract financial data from documents
- Generate accounting entries
- Support voice-based accounting operations
- Integrate with ERP and accounting platforms
- Improve financial reporting efficiency

---

## Core Features

### AI Document Processing

- Invoice OCR
- Receipt OCR
- PDF Analysis
- Data Extraction
- Multi-format Document Support

### AI Accounting Assistant

- Transaction Categorization
- General Ledger Suggestions
- Journal Entry Recommendations
- Expense Classification
- Revenue Recognition Assistance

### Voice Accounting

- Voice Commands
- Voice Data Entry
- AI Accounting Assistant
- Voice-Based Reports
- Natural Language Queries

### Email Automation

- Read Accounting Emails
- Extract Attachments
- Process Vendor Invoices
- Classify Transactions
- Automated Workflow Routing

### ERP Integration

- ERPNext
- QuickBooks
- Xero
- Sage
- Custom ERP Systems

---

## System Architecture

AutoLedger AI is planned as a modular architecture consisting of:

- AI Processing Layer
- Accounting Rules Engine
- ERP Integration Layer
- Workflow Automation Layer
- Document Intelligence Engine
- Reporting & Analytics Layer

---

## Technologies

- Python
- FastAPI
- PostgreSQL
- React
- Next.js
- OpenAI
- OpenAI Codex
- OCR
- Speech-to-Text
- ERPNext
- Docker

---

## Current Status

Runnable workflow vertical slice plus product and architecture documentation. The screenshots remain design concepts rather than evidence of a deployed product.

---

## Roadmap

### Phase 1
- Accounting Data Model
- Invoice Processing
- OCR Engine
- Document Upload Portal

### Phase 2
- AI Categorization
- Journal Entry Engine
- ERP Integration

### Phase 3
- Voice Accounting Assistant
- AI Financial Insights
- Workflow Automation

### Phase 4
- Multi-Tenant SaaS Platform
- Enterprise Deployment
- Advanced Reporting

---

## Founder

Abdul Iqbal

Forward Deployed Engineer | Applied AI Engineer | AI Solutions Engineer | Founder, AI with Abdul

https://AIwithAbdul.com

## License and security

The runnable sample code is available under the [MIT License](LICENSE). Please report suspected vulnerabilities using the [security policy](SECURITY.md).
