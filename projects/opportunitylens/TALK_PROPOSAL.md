# AIManthan 2.0 — Speaker Proposal Draft

## Proposed title
Building Explainable Opportunity-Matching Systems with Python: From Messy Listings to Transparent Recommendations

## Format and duration
Live demo / technical talk — 20 minutes.

## Abstract
Students often discover scholarships, internships, learning programmes and community events through scattered listings. Comparing eligibility, skills and deadlines manually is time-consuming, while opaque AI recommendations can be difficult to trust. This session presents OpportunityLens, a small Python prototype that turns structured opportunity records into transparent, explainable matches. We will walk through input validation, skill normalisation, deadline and education checks, human-review flags, deterministic scoring and unit tests. The demonstration uses synthetic records and makes clear where human verification is essential. The focus is not on claiming a production AI agent, but on showing engineering practices that make future AI-assisted systems more reliable.

## Key takeaways
- Model a real-world discovery problem with clear data structures.
- Build deterministic matching logic with Python's standard library.
- Explain every score using matched and missing skills.
- Add data-quality checks and unit tests.
- Identify the boundary between rules-based automation and an AI agent.

## Audience
Students, Python developers, AI enthusiasts and early-career builders.

## Demo outline
1. Problem and system architecture — 2 min
2. Input data and validation — 3 min
3. Matching engine and explanation output — 6 min
4. Unit tests and edge cases — 4 min
5. Limitations, responsible use and future AI integration — 5 min

## Honest status
This is a rules-based prototype using fictional synthetic sample data. It does not currently scrape websites, call an LLM, autonomously apply to programmes or verify official eligibility. These are future research directions, not completed features.

## Speaker application reminder
Submitting a proposal does not guarantee selection. Do not claim previous speaking experience unless you have it. Link this repository and a short recorded demo only after they are ready.
