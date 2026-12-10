# Hiring challenge: job feed backend

Status: ready-for-agent
Tracker: Local Markdown
Source: Hiring challenge, repository issue instructions, and the completed grilling conversation.

## Problem Statement

The applicant needs a small, correct backend submission for a hiring challenge: repair a fictional job feed, extend it with searchable HTTP access, and submit public source code that they can explain and modify live. City casing, experience ranges, and duplicate matching currently cause incorrect fresher results. The supplied dataset contains 325 fictional posts.

The challenge permits exactly one extension track. Backend was selected. Correctness, honest limitations, and live-call readiness take priority over extra features or presentation polish.

## Solution

Repair the existing feed functions without editing the supplied tests, add a reusable search function, and expose it through GET /jobs. Return a deduplicated fresher feed by default, support city and title filters, and sort search results newest first. Publish the work to a public GitHub repository with concise notes and a chronological AI prompt log. Attempt free deployment within a strict time limit; disclose it if deployment is unsuccessful.

## User Stories

1. As an applicant, I want the three supplied tests to pass unchanged, so that the original defects are demonstrably repaired.
2. As a fresher, I want experience ranges judged by their minimum accepted years, so that eligible jobs are included.
3. As a fresher, I want Fresher and Internship descriptions to count as zero years, so that these opportunities remain visible.
4. As a fresher, I want eligibility based on the experience field, so that inconsistent title wording does not silently remove opportunities.
5. As a reader, I want city names normalized regardless of case, so that equivalent locations behave consistently.
6. As a reader, I want supported city aliases to resolve to the same location, so that Bangalore and Bengaluru searches agree.
7. As a reader, I want repeated company, title, and city combinations collapsed, so that duplicate listings do not crowd the feed.
8. As a reader, I want tracking parameters excluded from duplicate identity, so that tracked links do not create extra listings.
9. As a maintainer, I want the first duplicate retained consistently, so that the existing winner rule remains predictable.
10. As a Python caller, I want the exact requested search signature, so that external callers and hidden tests can invoke it.
11. As a Python caller, I want fresher filtering enabled by default, so that an unfiltered search serves the intended audience.
12. As a Python caller, I want fresher filtering disabled explicitly when needed, so that experienced roles can also be searched.
13. As a reader, I want an optional city filter, so that I can find local opportunities.
14. As a reader, I want a case-insensitive title substring search, so that I can find roles without matching an exact title.
15. As a reader, I want city and title filters to combine, so that results satisfy both restrictions.
16. As a caller, I want blank optional filters to behave as absent filters, so that an empty search behaves sensibly.
17. As a caller, I want an empty result collection when nothing matches, so that no-match results remain normal responses.
18. As a reader, I want newest-first search results, so that recent opportunities appear first.
19. As an API consumer, I want GET /jobs to return a plain JSON array, so that the feed is easy to consume.
20. As an API consumer, I want city and q query parameters, so that the challenge's example request works.
21. As an evaluator, I want existing function names preserved, so that independent tests can exercise the public interfaces.
22. As an evaluator, I want reproducible install, test, and start instructions, so that I can run the submission locally.
23. As an evaluator, I want concise notes about defects, changes, and discarded work, so that I can assess the applicant's judgment.
24. As an evaluator, I want the actual AI prompts in chronological order, so that AI assistance is disclosed accurately.
25. As an applicant, I want a public repository link and a live URL if deployment succeeds, so that I can complete the submission.
26. As an applicant, I want time to explain the code and practice a modification, so that I can own the work during the live call.

## Implementation Decisions

- Preserve existing public function names and signatures. Add exactly search(jobs, city=None, role_contains=None, fresher_only=True) to the existing feed module.
- Correct the shared city normalizer rather than duplicating alias logic. Preserve the existing aliases: Bangalore to Bengaluru, Gurgaon to Gurugram, Delhi to New Delhi, and Navi Mumbai to Mumbai. Trim surrounding city whitespace and match aliases without regard to case.
- Experience parsing returns the smallest parsed integer, zero for descriptions containing fresher or intern, and None when no supported experience value is present. Fresher eligibility remains a known minimum of zero or one year; title seniority does not override it.
- Duplicate identity is company plus title plus normalized city, compared without regard to case. Record IDs, URLs, and tracking parameters are not part of identity. No URL parsing is needed for this rule.
- Retain the first encountered duplicate, even if a later copy has a newer date or different experience. Deduplicate before applying fresher and search filters. This knowingly permits the first copy to determine eligibility.
- City filtering compares canonical normalized cities. Role filtering is a case-insensitive substring match on title only, not company. Combine active filters with AND. Treat None, empty strings, and whitespace-only filters as absent; trim surrounding filter whitespace.
- Default search applies fresher eligibility. With fresher_only=False, return matching jobs regardless of experience eligibility, while retaining deduplication, city normalization, and ordering.
- Search returns a list of job records with canonical cities and existing fields retained. Avoid mutating caller-owned records or the supplied dataset. Preserve retained URLs and all other record values.
- Sort search results by posted_on descending, using the supplied ISO calendar dates. Preserve encounter order for equal dates. Keep the existing fresher_feed ordering contract; newest-first ordering belongs to search and its HTTP response.
- Add a thin HTTP adapter that delegates filtering to search. GET /jobs accepts city and q, with q mapped to role_contains. Successful responses use HTTP 200 and a plain JSON array, including [] for no matches. No HTTP fresher_only switch is required.
- Flask is the assistant's proposed framework choice, not a framework preference expressed by the user. Use the smallest suitable adapter and deployment setup; do not introduce a service layer or database.
- Load the supplied dataset reliably from the application location, without depending on the shell's working directory. Missing or unreadable data must remain an observable error rather than silently returning an empty feed.
- Keep the original tests unchanged. Put additional behavior checks in separate tests. Do not modify fictional records to make examples look more realistic.
- Deliver a README with working setup, test, start, and example-request instructions; NOTES.md of at most 10 lines covering what broke, what changed, and what was thrown away; and a separate PROMPTS.md preserving actual user prompts in order. Continue appending prompts during implementation. State honestly if nothing was thrown away.
- Initialize and publish a public GitHub repository as part of eventual implementation. Local Markdown remains the selected issue tracker independently of where the source is hosted.
- Attempt deployment only on a free option requiring no payment details. Stop deployment troubleshooting after 15 minutes and submit the working local backend with an honest limitation if hosting remains blocked.

## Testing Decisions

- Test observable outputs and HTTP responses rather than helper call counts or implementation structure. Reuse the supplied pytest style and existing public-function boundaries.
- Keep the three supplied tests as the baseline regression suite. Demonstrate their actual initial failures before fixing the code once a working Python environment is available.
- Use search as the main boundary for new feed behavior. Cover default fresher results, fresher_only=False, combined filters, title-only matching, case variation, canonical cities and aliases, blank filters, empty input, no matches, newest-first order, and stable equal-date order.
- Add focused regression coverage for minimum experience values, unknown experience descriptions, all existing city aliases, case-insensitive duplicates, and alias-equivalent duplicate cities. Include conflicting duplicate dates and experience to pin first-record-wins and dedupe-before-filter behavior.
- Check that searching does not mutate input records and that a Senior title with eligible experience remains included. Retained URLs must remain unchanged.
- Use the framework's HTTP test client as the highest boundary for the adapter. Check GET /jobs, the Pune analyst example with controlled fixtures, omitted and blank filters, JSON content type, HTTP 200, plain-array response shape, and empty results. Exercise the real search implementation rather than mocking its filtering.
- Use small explicit fixtures for precise assertions, plus a smoke request against the supplied dataset. Verify that startup can find its data outside the project working directory. Run the complete test suite before claiming completion.
- Review the diff to verify original tests and supplied data are unchanged. Verify the notes line limit and prompt chronology. If deployment succeeds, make an actual request to the live endpoint and report only observed results.
- These test boundaries elaborate the agreed testing scope: existing public functions plus the new public HTTP boundary. No new abstraction is needed solely for testing.

## Out of Scope

- The frontend track, a mobile page, visual design, and building both tracks.
- Authentication, accounts, databases, job ingestion, scraping, pagination, fuzzy search, company search, analytics, or extra HTTP filtering options.
- Rewriting existing architecture, adding generalized parsers for unsupported experience units, or manually repairing fictional job data.
- Choosing the newest duplicate, reconciling conflicting duplicates, or inferring eligibility from titles.
- Paid hosting, payment-card setup, or exceeding the deployment troubleshooting limit.
- Inventing personal submission answers, submitting the application form on the applicant's behalf, or claiming hidden tests were run.
- Completing unrelated optional skills setup as a prerequisite to this challenge.

## Further Notes

- The original task requested a structured plan after grilling. This document is the synthesized specification, not an implementation plan or evidence that implementation is complete.
- Repository issue instructions additionally require newest-first JSON; the backend track incorporates that requirement. Listing both tracks in the issue instructions does not require implementing both.
- The accepted budget is roughly 90 minutes for the remaining work including discussion, with 15 minutes reserved for explanation and a practice modification. Deployment troubleshooting is capped separately at 15 minutes within that budget.
- The stated submission deadline is 10 December 2026 at 11:59 pm IST. Submit the public GitHub link as the answer-sheet link and the live URL if available. The applicant supplies joining date, commute, 12-month goal, and expected CTC.
- At investigation time, the three expected defects were identified by source inspection, not a successful baseline test run: pytest was unavailable and the checked Python launchers were unusable. uv exists, but its default cache was blocked by filesystem permissions. Resolve the environment using permitted paths before making test claims.
- There was no initialized Git repository at inspection time. Source publishing and hosting depend on usable account access; these have not yet been verified.
- Local Markdown was explicitly selected for tracking. The ready-for-agent status is required by the invoked to-spec workflow; the broader optional triage-label setup remains unconfirmed.
- Passing the visible tests cannot guarantee passing undisclosed hidden tests. Keep behavior close to existing contracts and disclose remaining limits honestly.
