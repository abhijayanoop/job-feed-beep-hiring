# Job feed backend work log

This is the public engineering note for the Beep hiring challenge, completed with AI assistance on 10 December 2026. It records the observed failures, implementation changes, test experiments, and unsuccessful deployment attempt.

- [Source repository](https://github.com/abhijayanoop/job-feed-beep-hiring)
- [Implementation PR #1](https://github.com/abhijayanoop/job-feed-beep-hiring/pull/1), merged into main at `911fac3fa8e5627f86e321f3ed94e2ea46333551`.
- [Actual prompts, in chronological order](PROMPTS.md)
- [Short submission notes](NOTES.md)

The command results below are recorded run summaries from the implementation tickets, rather than a complete terminal transcript. No original screenshots were retained; the concrete experiments and their outcomes are included instead.

## 1. Reproduce the supplied failures

Baseline revision: `31aadb4`. The three original tests were run before changing production code.

The Windows Python launcher reported no installed Python runtimes. A uv-managed runtime worked, using an external writable cache:

```powershell
$env:UV_CACHE_DIR='C:/Users/abhij/AppData/Local/Temp/job-feed-uv-cache'
uv run --with pytest python -m pytest -q -p no:cacheprovider
```

Observed baseline: **3 failed**.

| Case | Observed defect | Required behavior |
| --- | --- | --- |
| City `Bangalore` | Returned `Bangalore` | Canonical `Bengaluru` |
| Experience `0-2 yrs` | Parsed as `2` | Minimum accepted years: `0` |
| Case-varied duplicate records | Two records survived | Keep the first matching company/title/canonical-city record |

The fixes were made in the existing shared functions in [jobfeed/feed.py](jobfeed/feed.py). The supplied tests were not edited. Separate regressions were added in [tests/test_feed_regressions.py](tests/test_feed_regressions.py).

After the feed fixes: **31 passed in 0.06s**.

[Ticket 01 evidence](.scratch/job-feed-backend/issues/01-restore-fresher-feed.md)

## 2. Implement search and the HTTP boundary

Added the requested Python interface:

```python
search(jobs, city=None, role_contains=None, fresher_only=True)
```

The pipeline keeps the first duplicate before filtering, canonicalizes cities, applies fresher eligibility by default, combines city and title filters with AND, and sorts results newest first while preserving encounter order for equal dates. Search returns copied records so caller-owned input is unchanged.

Duplicate identity uses case-insensitive company, title and normalized city. IDs and URLs are not identity fields; retained URLs are preserved. This deliberately means that an ineligible first duplicate can hide a later eligible copy.

[app.py](app.py) provides the thin Flask adapter:

```text
GET /jobs?city=Pune&q=analyst
  -> search(city=city, role_contains=q)
  -> plain JSON array
```

The adapter loads the dataset relative to the application file, independently of the shell working directory. Missing or unreadable data remains an error.

Tests were written before the corresponding search and adapter implementation. The initial tests failed because `search` and `app` did not yet exist; filter checks also failed before their implementation.

Observed checks:

- Complete suite after search/API work: **55 passed in 2.11s**.
- Actual local Flask request to `/jobs?city=Pune&q=analyst`: **HTTP 200**, `application/json`, plain array.
- Controlled HTTP fixtures exercised the real search function.
- Additional checks covered empty results, blank filters, every existing city alias, title-only matching, equal-date stability, conflicting duplicates, alternate working directories and unavailable data.

The local server was started with:

```powershell
uv run --with-requirements requirements.txt python -m flask --app app run
```

Tests: [search](tests/test_search.py) and [HTTP](tests/test_api.py). [Ticket 02 evidence](.scratch/job-feed-backend/issues/02-searchable-jobs-api.md).

## 3. Temporary eligibility experiment

The user approved an agent-guided rehearsal: temporarily restrict fresher eligibility to zero years, verify the result, then restore the agreed zero-or-one-year rule.

The temporary fixture contained six distinct Pune Analyst jobs with the same date:

| ID | Experience | Agreed rule | Temporary zero-only rule |
| --- | --- | --- | --- |
| 0 | `0 years` | Included | Included |
| 1 | `Fresher` | Included | Included |
| 2 | `Internship` | Included | Included |
| 3 | `1 year` | Included | Excluded |
| 4 | `3 years` | Excluded | Excluded |
| 5 | `Not specified` | Excluded | Excluded |

Three temporary checks covered `fresher_feed`, default `search`, and the real Flask route through its in-process HTTP test client.

**Before the temporary edit:** checks expecting IDs `['0', '1', '2']` failed because actual results were `['0', '1', '2', '3']`.

```text
3 failed in 1.23s
```

**Temporary shared-predicate edit:**

```diff
- return y is not None and y <= 1
+ return y == 0
```

**After the edit:** the same three checks passed.

```text
3 passed in 0.28s
```

The HTTP response remained 200 JSON. Explicit `search(..., fresher_only=False)` still returned all six records, including experienced and unknown-experience jobs.

**Restoration:** the original predicate was restored and the temporary test removed. The complete suite then returned **55 passed in 0.99s**. This comparison produced no differences:

```powershell
git diff --exit-code f861c4a -- jobfeed/feed.py app.py tests
```

The experiment left no production behavior change. It was performed by the agent; applicant-led coding and explanation practice remains pending. [Detailed rehearsal record](READINESS.md).

## 4. Preservation and final verification

The original files were preserved:

```text
tests/test_feed.py SHA256
CBA5063452C4F18CC9A7513E2F12DB0BD5FE5197AAE64F958384066D7DA7635A

data/jobs.json SHA256
71A61C9E776056A6786F01A9645CAA516203F4CE47CA64A6E9A9A5F7B42E9837
```

Both hashes matched after implementation. The original tests and all **325 fictional records** were unchanged.

Final test command:

```powershell
uv run --with-requirements requirements.txt python -m pytest -q -p no:cacheprovider
```

Recorded final result:

```text
55 passed in 1.40s
```

Additional verification confirmed:

- The exact public search signature and existing function names were preserved.
- `git diff --exit-code 31aadb4 -- tests/test_feed.py data/jobs.json` was empty.
- `git diff --check` passed.
- `NOTES.md` contained 10 lines.
- An anonymous public clone matched integration revision `be266d3889e5dd7f9e6b8bc5ec0a0d72a0ee7967`.
- The last integration commit, `3361dbef087193397d14925896c1403191fa9ad6`, updated documentation only.
- Separate standards and spec reviewers reported **0 actionable findings**.
- All five ticket worktrees were checked clean and merged before removal.

Visible tests do not establish hidden-test success. The test result predates the documentation-only merge and this note; no new runtime behavior is introduced here.

## 5. Free deployment attempt

The Render attempt ran from **16:18:53 to 16:20:25 UTC** on 10 December 2026: **1 minute 32 seconds**, below the 15-minute troubleshooting limit.

The browser opened Render Dashboard, was redirected to `/login-next`, and displayed a login form. Clicking GitHub sign-in led to an empty GitHub username/password form. No authenticated hosting session was available in that browser.

The attempt stopped at this account-access blocker. No credentials or payment details were entered, no service was created, and no revision was deployed. There is **no verified live URL**.

The working submission is the locally runnable backend and its public source. The README development command is not a public production deployment command. [Full deployment record and provider sources](DEPLOYMENT.md).

## 6. Scope and ownership

No existing feature or fictional record was discarded. No frontend, database, authentication, scraping, pagination, fuzzy search or paid hosting was added.

The applicant still needs to practice explaining and changing the code, supply their own joining date, commute, 12-month goal and expected CTC, and submit the application form. The agent has not submitted the form or claimed independent applicant readiness.

