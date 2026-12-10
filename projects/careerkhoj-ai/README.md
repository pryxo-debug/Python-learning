# CareerKhoj AI

**Status: Functional local front-end MVP created; original handoff source archive was not recovered.**

CareerKhoj AI is a lightweight opportunity tracker with a transparent keyword-overlap score.

## Run
Open [index.html](index.html) in a modern browser. No dependencies required.

## Working in this prototype
- Enter skills and a preferred role.
- Add job listings with an original employer application URL.
- Search listings by title, company or skills.
- Calculate a basic skill-overlap percentage.
- Track Saved, Applied and Not interested states.
- Persist the profile and listings in browser localStorage.

## Important limitations
This is not the previously described React/Supabase production application. There are no live job feeds, resume PDF/DOCX parsing, AI model, account system, cloud storage or automatic applications. The included example listings are fictional sample records, not real vacancies. The score is a simple keyword calculation, not an AI recommendation.

## Privacy and next steps
Use sample information only. Before adding resume uploads, implement private storage, authentication, row-level security, deletion controls and security tests. Then add trusted job-source connectors and display source, publication date and application link for every listing.
