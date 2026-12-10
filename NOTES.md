City casing/aliases, range parsing, and case-sensitive duplicate identity broke fresher results.
Fixed shared normalization, minimum experience parsing, and company/title/city deduplication.
Added Python search and a thin Flask GET /jobs adapter with city/title filters and newest-first JSON.
Kept original public interfaces, supplied tests, and all 325 fictional records unchanged.
Fresher means a known minimum of 0 or 1 years; Fresher/Internship count as 0; titles do not override it.
First duplicate wins before filtering, so a later newer/eligible copy can be hidden.
Visible suite: 55 tests pass; hidden tests were not available or run.
Nothing was thrown away; no frontend, database, or extra API options were added.
Local setup uses Python 3.10+ with pip or uv; the Flask local server is for development.
Free Render deployment stopped at account login; no service was created or live URL verified (DEPLOYMENT.md).
