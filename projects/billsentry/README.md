# BillSentry

**Status: Product specification recovered; implementation source not recovered.**

BillSentry is an invoice-intelligence and supplier-analytics application concept for small businesses. The previous plan described a React/TypeScript frontend, Node.js services, Firebase Auth/Firestore/Storage, and Gemini-assisted invoice extraction.

## Intended MVP
- Invoice upload and structured field extraction.
- Supplier and product records.
- Duplicate invoice checks.
- GST-oriented validation and exception flags.
- Spend and supplier analytics.
- CSV export and bilingual interface considerations.

## Engineering notes
The previous plan called for keeping model/API secrets on the server, using test invoices during development, and avoiding paid dependencies for the initial prototype.

## Limitations
No verified application source, Firebase project, Gemini integration, test suite, or deployed URL was recovered. The features above describe the intended product, not a working implementation.

## Next steps
1. Recover the original local project directory.
2. Reproduce the existing build before changing dependencies.
3. Add sample-only invoices and automated tests.
4. Implement server-side secrets and Firebase security rules.
5. Test extraction and duplicate detection against labelled examples.
6. Deploy after privacy and access-control review.
