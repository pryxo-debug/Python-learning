# CareerKhoj AI

**Status: MVP handoff documentation recovered; source archive not currently available in the accessible Library.**

CareerKhoj AI is described as a job-discovery and resume-matching MVP. Intended stack: React, TypeScript, Vite and Supabase, with optional provider integrations.

## Intended capabilities
- Resume text extraction from PDF/DOCX.
- Candidate profile and preferences.
- Source-attributed job discovery and URL deduplication.
- Explainable matching and saved/applied tracking.
- Original employer application links; applications are submitted manually by the user.

## Architecture and setup
- [Architecture](ARCHITECTURE.md)
- [Setup and deployment](SETUP.md)

## Limitations
The handoff references a ZIP archive, but that archive was not present in recovered files. This repository contains documentation only, not application source. Credentials, provider integrations, security review and deployment remain unverified.

## Privacy
Resume files are sensitive. Keep storage private, enforce row-level security, keep service-role/provider keys server-side, and test cross-user access before production.
