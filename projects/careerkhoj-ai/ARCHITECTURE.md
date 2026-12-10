# CareerKhoj AI — architecture

```mermaid
flowchart TD
  C[Candidate browser] --> UI[React + TypeScript]
  UI --> AUTH[Supabase Auth]
  UI --> DB[(PostgreSQL + RLS)]
  UI --> STORE[Private resume Storage]
  UI --> EDGE[Supabase Edge Functions]
  EDGE --> PARSE[Resume parser]
  PARSE --> AI[AI API — server-side secret]
  EDGE --> DISC[Discovery connectors]
  DISC --> A[Arbeitnow feed]
  DISC --> R[Remotive feed]
  DISC --> Z[Adzuna API — optional]
  EDGE --> MATCH[Explainable matching]
  MATCH --> DB
  DISC --> DB
  UI --> OUT[Original job application URL]
```

## Data model

- `profiles`: candidate-owned personal, education, skill, role and work preferences.
- `resumes`: private storage object metadata and AI extraction JSON.
- `jobs`: source-attributed canonical listings, deduplicated by `(source, external_id)`.
- `job_matches`: per-user match score, reasons and missing skills.
- `saved_jobs`: candidate's saved opportunities.
- `applications`: manually maintained application stage, applied date, interview time and notes.
- `source_runs`: source health, run status, found/inserted counts and errors.
- `notification_preferences`: future opt-in notification controls.

## Trust boundaries

1. Browser uses only Supabase anon key and user session.
2. Supabase RLS protects candidate-owned rows and resume objects.
3. Service-role key exists only in Edge Function environment; it is used only after validating the caller's JWT.
4. AI and job provider keys are server-side secrets.
5. Job source HTML is stripped for display; source URLs remain original links.
6. Application submission always happens on the employer's website after the candidate's own action.