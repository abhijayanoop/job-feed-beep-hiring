# 02: Deliver searchable jobs through Python and HTTP

**What to build:** A reusable job search and a locally runnable GET /jobs endpoint that return the same filtered, deduplicated, newest-first feed.

**Blocked by:** 01 — Restore correct fresher-feed behavior.

**Status:** complete

**Spec coverage:** User stories 10–22; search semantics, HTTP responses, reliable data loading, and local operation.

- [x] Add exactly search(jobs, city=None, role_contains=None, fresher_only=True) to the existing feed module, preserving all existing public interfaces.
- [x] Search returns a list, deduplicates before filtering using ticket 01's first-record-wins rule, and applies fresher eligibility by default. fresher_only=False disables only the experience restriction.
- [x] City filtering compares normalized canonical city names without regard to case. Test every supported alias and canonical spelling, including surrounding city-filter whitespace.
- [x] Role filtering matches a case-insensitive substring of title only. A company-only match is excluded. Trim surrounding filter whitespace and combine active city and role filters with AND.
- [x] None, empty strings, and whitespace-only filters impose no restriction. Empty input and no-match searches return an empty list.
- [x] Results are sorted by posted_on descending using the supplied ISO date representation. Equal-date results preserve encounter order. Existing fresher_feed ordering is unchanged.
- [x] Returned records have canonical city values and retain all other supplied fields and retained URLs. Search does not mutate caller-owned records or the dataset. Eligible Senior-titled posts remain searchable.
- [x] Add a thin HTTP adapter that delegates filtering to the real search function. Flask is the proposed minimal framework; do not add a database, service layer, or frontend.
- [x] GET /jobs maps city to the city filter and q to role_contains. Omitted filters return the fresher feed. No HTTP fresher_only switch or other extra filtering option is required.
- [x] Successful HTTP responses use status 200, a JSON content type, and a plain array without an envelope. No matches return an empty array.
- [x] The application finds the supplied dataset independently of the process working directory. Missing or unreadable data produces an observable error rather than a successful empty feed.
- [x] Add public-search tests for default eligibility, explicit eligibility opt-out, case and aliases, individual and combined filters, title-only matching, blank filters, empty input, no matches, sorting, equal-date order, conflicting duplicates, retained fields, and input immutability.
- [x] Use the framework's HTTP test client with controlled fixtures to verify unfiltered requests, the Pune analyst example, omitted and blank filters, no matches, response shape, content type, ordering, and status. Exercise real search behavior instead of mocking filtering or asserting helper call counts.
- [x] Include an actual-dataset smoke request, an alternate-working-directory startup check, and a check that unavailable data is not mistaken for an empty successful response. Avoid introducing new abstractions solely for tests.
- [x] Supply minimal dependency and start configuration plus reproducible local install, test, start, and example-request instructions. Verify the documented commands and run the full test suite.


## Verification evidence

- Worktree base confirmed as `job-feed-backend` commit `9139da22373f046a128d6b260af915cbfd7c0e44`.
- Used the agreed public `search` and HTTP test-client seams. Initial search test failed with missing `search`; initial adapter test failed with missing `app`. Filter tests failed before filter implementation, then passed.
- Complete visible suite: **55 passed in 2.11s**, including original regressions, controlled HTTP fixtures, real-data smoke request from an alternate working directory, and missing/unreadable data errors.
- Verified command: `$env:UV_CACHE_DIR='C:/Users/abhij/AppData/Local/Temp/job-feed-uv-cache'; uv run --with-requirements requirements.txt python -m pytest -q -p no:cacheprovider`.
- Started `uv run --with-requirements requirements.txt python -m flask --app app run`; an actual local GET `/jobs?city=Pune&q=analyst` returned **200**, `application/json`, and a plain array. Stopped the development server after the smoke check.
- Original `tests/test_feed.py` and `data/jobs.json` SHA256 values still match ticket 01's baseline; neither file changed.
- `graphify update .` succeeded (95 nodes, 130 edges); generated local graph artifacts were removed from this ticket's diff.
- Also verified dependency installation through a seeded `.venv` and `.venv/Scripts/python -m pip install -r requirements.txt`; the full suite passed there too: **55 passed in 1.02s**.
- No hidden tests were run. Deployment and final submission notes remain ticket 03 scope.

