# OpportunityLens — Future Agent Architecture (Design Only)

## Current baseline
The current executable application is a deterministic Python rules engine. It reads local structured records, scores skill overlap, checks declared education/deadline fields, emits reasons and flags missing metadata. No LLM, autonomous browsing or external integration is implemented.

## Why an agent layer could help
Real opportunity information is distributed across official programme pages. A future assistant could help transform an official page into a structured candidate record, but it must not silently turn unverified text into a claim of eligibility.

## Proposed bounded workflow
1. **Source discovery (future):** accept a user-supplied official URL or a curated, permitted source catalogue.
2. **Retrieval (future):** fetch only public programme information with rate limits and source attribution.
3. **Extraction (future):** an LLM may propose structured fields such as provider, deadline, education and required skills.
4. **Validation (implemented baseline):** deterministic schema and date checks; reject malformed fields and mark unknown values as unknown.
5. **Matching (implemented baseline):** compare user-provided skills and education with declared requirements.
6. **Explanation (implemented baseline):** show matched skills, missing skills, data-quality flags and source URL.
7. **Human confirmation (required):** user verifies eligibility and deadline on the official page before acting.

## Tool boundaries
- The retrieval tool may read public pages but must not submit forms.
- The extraction model may suggest fields but cannot mark a field verified.
- The rules engine calculates deterministic checks only.
- The UI must show source, retrieval date, unknown fields and reasons.
- No agent may apply, pay, message a provider or upload personal documents.

## Evaluation plan
Build a labelled evaluation set from publicly available, permission-compatible programme pages. Measure field extraction precision/recall, deadline parsing accuracy, unsupported-claim rate, source coverage and human correction rate. Publish the annotation guide and disclose dataset limitations.

## Safety and privacy
Use synthetic examples in demos. Avoid collecting identity numbers, financial records or sensitive documents. Store the minimum data required. Keep user confirmation in the loop.

## Research question
Can a constrained tool-using assistant improve the completeness of opportunity records while preserving deterministic eligibility checks and traceable explanations?

**Status:** design proposal only. The current repository implements the local deterministic baseline, not the future agent workflow.
