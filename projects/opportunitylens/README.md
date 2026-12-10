# OpportunityLens — Explainable Student Opportunity Intelligence

**Status:** working rules-based prototype; no live AI agent or external feed integration is claimed.

Students encounter opportunity listings with scattered requirements, deadlines and unclear eligibility. OpportunityLens compares a learner profile with structured opportunity records and explains each result.

## Features
- Loads clearly labelled synthetic CSV data.
- Normalises skill names and computes an explainable overlap score.
- Applies explicit education and deadline checks.
- Flags incomplete records for human review.
- Exports a ranked CSV report with reason codes.

## Run
From this directory:
```bash
python -m opportunitylens.cli --profile data/student_profile.json --opportunities data/opportunities.csv --output output/matches.csv
python -m unittest discover -s tests -v
```
Python 3.11+; standard library only.

## Responsible use
The score is not an admission probability or guarantee. Verify details on the official provider page. Included opportunities are fictional synthetic examples, not real vacancies, scholarships or events. Never make an application decision solely from this score.

## Proposed talk
**Building Explainable Opportunity-Matching Systems with Python: From Messy Listings to Transparent Recommendations**

A 20-minute demo can show validation, rules-based matching, reason codes, unit tests and limitations. This is a rules-based prototype, not a production autonomous agent.
