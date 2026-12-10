# CareerKhoj AI — setup and deployment

## 1. Create Supabase project

Create a project in Supabase. In Project Settings → API, copy the Project URL and anon/public key into `.env.local`:

```env
VITE_SUPABASE_URL=https://YOUR_PROJECT.supabase.co
VITE_SUPABASE_ANON_KEY=YOUR_ANON_KEY
```

Do not put the service-role key or AI key in a `VITE_` variable. Vite exposes `VITE_` values to the browser.

## 2. Apply database schema

Install the Supabase CLI and link the project:

```bash
supabase login
supabase link --project-ref YOUR_PROJECT_REF
supabase db push
```

The migration creates profiles, resumes, jobs, matches, saved jobs, applications, source-run and notification preference tables; RLS policies; and a private `resumes` storage bucket.

## 3. Configure Edge Function secrets

Set secrets in Supabase Dashboard → Edge Functions → Secrets, or use:

```bash
supabase secrets set OPENAI_API_KEY=YOUR_SERVER_SIDE_KEY
supabase secrets set OPENAI_MODEL=gpt-4o-mini
supabase secrets set ADZUNA_APP_ID=YOUR_ADZUNA_APP_ID
supabase secrets set ADZUNA_APP_KEY=YOUR_ADZUNA_APP_KEY
supabase secrets set APP_ORIGIN=https://YOUR_DEPLOYED_DOMAIN
```

Only set Adzuna credentials if you have registered for its API. Do not commit secrets.

## 4. Deploy functions

```bash
supabase functions deploy discover-jobs
supabase functions deploy parse-resume
supabase functions deploy match-jobs
supabase functions deploy delete-account
```

`discover-jobs` authenticates the user, calls configured providers, and upserts source-attributed results using the service role on the server. `parse-resume` verifies ownership and downloads the private file. PDFs are sent to the AI provider from the server; DOCX files are converted to text with Mammoth before extraction. The uploaded OpenAI PDF file is deleted after extraction. `match-jobs` reads the candidate profile and computes an explainable baseline score.

## 5. Run the app

```bash
npm install
npm run dev
```

For production build:

```bash
npm run build
```

Deploy the generated `dist/` folder to Vercel or another static host. Set the two `VITE_SUPABASE_*` variables in the host's environment settings.

## 6. Production checklist (must complete)

- Review provider terms and confirm the exact permitted API/feed usage for each source and territory.
- Add per-provider rate limits, retries, timeouts, backoff, monitoring and source-run persistence.
- Add deduplication/expiry cleanup jobs and a scheduled discovery runner.
- Add salary currency/period normalisation; never compare monthly and annual values without conversion.
- Add education and age eligibility checks. When employer minimum age is stated and candidate age is known, suppress ineligible listings; when either value is unknown, label eligibility as unverified rather than guessing. Follow applicable local labour laws.
- Add application date, interview date and notes editing; never auto-submit applications.
- Add user-controlled resume deletion and account deletion that removes private Storage objects before deleting the Auth user.
- Notification preferences are stored by the Settings page. Add email notifications only after explicit opt-in and verified sender configuration; no email is sent by this MVP.
- Add privacy policy, terms, data retention policy, consent, provider attribution and a security review.
- Test RLS as two separate users. Verify one user cannot read another user's profile, resume metadata, Storage objects, saved jobs, applications or match rows.
- Review AI extraction output before saving; never treat extracted resume content as trusted instructions.
- Do not claim LinkedIn, Indeed, Naukri or any other provider is connected unless an authorised connector is actually deployed and its latest run succeeded.