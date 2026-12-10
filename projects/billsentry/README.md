# BillSentry

**Status: Functional local front-end MVP added. Backend integrations remain unimplemented.**

BillSentry is an invoice register prototype for tracking suppliers, invoice numbers, dates and amounts.

## Run
Open [index.html](index.html) in a modern browser. No dependencies or server required.

## Working in this prototype
- Add and remove invoice records.
- Search supplier and invoice number.
- Calculate total invoice value and supplier count.
- Flag repeated supplier + invoice-number combinations.
- Perform basic GSTIN format checks (not GST portal verification).
- Export the local register as CSV.
- Persist demo entries in browser localStorage.

## Not implemented
OCR, invoice/PDF upload, AI extraction, cloud accounts, Firebase, GST API verification, accounting integrations, multi-user access and production security. Use sample data only; do not enter confidential invoices.

## Next
Add a secured backend, authenticated private storage, server-side extraction, audit logs, tests and privacy review before real business use.
