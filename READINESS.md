# Submission readiness

Answer-sheet link: https://github.com/abhijayanoop/job-feed-beep-hiring/tree/job-feed-backend

Use the `job-feed-backend` branch. There is **no verified live URL**: the free Render attempt stopped at unavailable account login before creating a service (see [DEPLOYMENT.md](DEPLOYMENT.md)). The runnable local backend is the submission. AI prompts are disclosed chronologically in [PROMPTS.md](PROMPTS.md), entries 1-20; the last entry approves the recommended rehearsal.

## Verified handoff

- Rehearsal started from integration `f861c4a4ea4294184ecb20d19364b1548bd3a0da`. Production source and tests were restored without a diff against that revision.
- After restoration, `uv run --with-requirements requirements.txt python -m pytest -q` returned **55 passed in 0.99s** on 10 December 2026.
- `git diff --exit-code 31aadb4 -- tests/test_feed.py data/jobs.json` returned no diff. All original public interfaces and `search(jobs, city=None, role_contains=None, fresher_only=True)` remain intact.
- NOTES.md has **10 lines**, covering defects, changes, discarded work (nothing), and limits. README clone commands explicitly select the submission branch. Its pip/uv and local Flask commands were exercised in ticket 03's clean public checkout; this rehearsal changes none of them.
- No frontend, database, authentication, scraping, pagination, extra HTTP options, paid hosting, or generalized experience parser was added. Visible test success does not establish hidden-test success.
- Final integration verification on 10 December 2026: `uv run --with-requirements requirements.txt python -m pytest -q -p no:cacheprovider` returned **55 passed in 1.40s**. Original tests/data were unchanged against `31aadb4`; the exact search signature, 10-line NOTES.md, required deliverables and `git diff --check` passed. Standards and specification reviews reported **0 findings / 0 actionable findings**. Integration `be266d3889e5dd7f9e6b8bc5ec0a0d72a0ee7967` was pushed and cloned anonymously with credential helpers disabled; the public checkout had the same SHA. This final evidence update changes documentation only. No verified deployment or applicant-led practice is claimed.

## User-approved agent rehearsal

The user approved the assistant's recommendation to demonstrate changing fresher eligibility from a minimum of zero or one year to zero years only, verify it, and restore it. The agent performed this rehearsal; the applicant has **not** independently made or explained the change, and no 15-minute applicant practice session is claimed.

The temporary test used six distinct jobs in this order: IDs `0` through `5` with experience `0 years`, `Fresher`, `Internship`, `1 year`, `3 years`, and `Not specified`. Each had a distinct Analyst title, city Pune and the same date, avoiding duplicates and keeping stable ordering visible. Public boundaries were `fresher_feed`, default `search`, and the real Flask `/jobs?city=Pune&q=analyst` response using a temporary JSON dataset; filtering was not mocked.

1. Before editing production code, expected IDs `['0', '1', '2']` failed at all three boundaries: actual IDs were `['0', '1', '2', '3']`. Command: `uv run --with-requirements requirements.txt python -m pytest -q tests/test_rehearsal_temporary.py`; result **3 failed in 1.23s**, each for the extra one-year record.
2. In the shared `is_fresher` predicate only, temporarily replaced `return y is not None and y <= 1` with `return y == 0`. The same command returned **3 passed in 0.28s**. Zero-year, Fresher and Internship records remained; one-year disappeared. HTTP still returned 200 and JSON. Explicit `search(..., fresher_only=False)` still returned all six jobs, including experienced and unknown experience.
3. Restored the production predicate and removed the rehearsal-only test. The full 55-test suite passed as recorded above. `git diff --exit-code f861c4a -- jobfeed/feed.py app.py tests` was empty. Ran the required `graphify update .` after restoration (105 nodes, 144 edges); its generated outputs were excluded from the submission.

The HTTP boundary was Flask's in-process test client, not a deployed service. Rehearsal introduced no retained behavior change or new dependency.

## Applicant walkthrough and remaining practice

Reserve a real **15-minute session with the applicant** before the live call; this remains pending. Use about 10 minutes to explain the path below and 5 minutes for the applicant to predict, make, verify and restore the small eligibility change themselves.

- Experience: `min_years` treats Fresher/Internship as zero, otherwise takes the smallest integer; unknown text yields None. Eligibility uses experience, including for a Senior title. Unsupported units are not generalized.
- Cities: trim and normalize case; aliases map Bangalore/Bengaluru, Gurgaon/Gurugram, Delhi/New Delhi and Navi Mumbai/Mumbai consistently for identity, output and filters.
- Duplicates: case-insensitive company/title/canonical-city identity; URLs and IDs are irrelevant. First record wins before eligibility filtering, so a newer or eligible later copy can be hidden.
- Search: default fresher feed; optional canonical city and title substring combine with AND; blank filters are absent. `fresher_only=False` bypasses eligibility. Copies preserve caller input and retained fields.
- Ordering: search sorts ISO `posted_on` newest first, stable for ties. Existing `fresher_feed` retains encounter order.
- HTTP: the route loads application-relative data, maps `q` to `role_contains`, delegates to search and returns a plain JSON array; unavailable data raises an observable error.

Ask the applicant to explain why the shared predicate reaches all three boundaries and why unrestricted Python search remains unchanged. Have them predict the six-fixture results before running checks. Do not retain zero-year-only behavior: the agreed submission accepts zero or one year.

## Submission checklist for the applicant

Stated deadline: **10 December 2026, 11:59 pm IST** (18:29 UTC).

- [ ] Open the answer-sheet link above and confirm the final `job-feed-backend` branch contains README, NOTES, PROMPTS, backend and tests.
- [ ] Paste that GitHub branch URL into the form's answer-sheet field. If a live URL is requested, state deployment was not completed; do not substitute localhost or invent a hosted address.
- [ ] Supply your joining date and commute answer yourself.
- [ ] Supply your 12-month goal and expected CTC yourself.
- [ ] Review the prompt disclosure and limitations, complete the pending live-call practice, and submit the form before the deadline.
- [ ] Confirm the form's submission acknowledgement yourself. No form submission has been performed by the agent.
