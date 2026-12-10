# 02: Deliver searchable jobs through Python and HTTP

**What to build:** A reusable job search and a locally runnable GET /jobs endpoint that return the same filtered, deduplicated, newest-first feed.

**Blocked by:** 01 — Restore correct fresher-feed behavior.

**Status:** ready-for-agent

**Spec coverage:** User stories 10–22; search semantics, HTTP responses, reliable data loading, and local operation.

- [ ] Add exactly search(jobs, city=None, role_contains=None, fresher_only=True) to the existing feed module, preserving all existing public interfaces.
- [ ] Search returns a list, deduplicates before filtering using ticket 01's first-record-wins rule, and applies fresher eligibility by default. fresher_only=False disables only the experience restriction.
- [ ] City filtering compares normalized canonical city names without regard to case. Test every supported alias and canonical spelling, including surrounding city-filter whitespace.
- [ ] Role filtering matches a case-insensitive substring of title only. A company-only match is excluded. Trim surrounding filter whitespace and combine active city and role filters with AND.
- [ ] None, empty strings, and whitespace-only filters impose no restriction. Empty input and no-match searches return an empty list.
- [ ] Results are sorted by posted_on descending using the supplied ISO date representation. Equal-date results preserve encounter order. Existing fresher_feed ordering is unchanged.
- [ ] Returned records have canonical city values and retain all other supplied fields and retained URLs. Search does not mutate caller-owned records or the dataset. Eligible Senior-titled posts remain searchable.
- [ ] Add a thin HTTP adapter that delegates filtering to the real search function. Flask is the proposed minimal framework; do not add a database, service layer, or frontend.
- [ ] GET /jobs maps city to the city filter and q to role_contains. Omitted filters return the fresher feed. No HTTP fresher_only switch or other extra filtering option is required.
- [ ] Successful HTTP responses use status 200, a JSON content type, and a plain array without an envelope. No matches return an empty array.
- [ ] The application finds the supplied dataset independently of the process working directory. Missing or unreadable data produces an observable error rather than a successful empty feed.
- [ ] Add public-search tests for default eligibility, explicit eligibility opt-out, case and aliases, individual and combined filters, title-only matching, blank filters, empty input, no matches, sorting, equal-date order, conflicting duplicates, retained fields, and input immutability.
- [ ] Use the framework's HTTP test client with controlled fixtures to verify unfiltered requests, the Pune analyst example, omitted and blank filters, no matches, response shape, content type, ordering, and status. Exercise real search behavior instead of mocking filtering or asserting helper call counts.
- [ ] Include an actual-dataset smoke request, an alternate-working-directory startup check, and a check that unavailable data is not mistaken for an empty successful response. Avoid introducing new abstractions solely for tests.
- [ ] Supply minimal dependency and start configuration plus reproducible local install, test, start, and example-request instructions. Verify the documented commands and run the full test suite.

