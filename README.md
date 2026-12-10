# Job feed backend

Backend-only submission for the hiring challenge: Python search and `GET /jobs`
over 325 fictional job posts. No frontend or database is included.

Public source: <https://github.com/abhijayanoop/job-feed-beep-hiring>.
The completed submission is on `job-feed-backend`; select that branch on GitHub.

Requires Git and Python 3.10+ with pip, or [uv](https://docs.astral.sh/uv/),
which can supply Python. Clone the submission branch:

```sh
git clone --branch job-feed-backend https://github.com/abhijayanoop/job-feed-beep-hiring.git
cd job-feed-beep-hiring
```

From the repository root, install dependencies in a virtual environment:

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell, or
`source .venv/bin/activate` in Bash on Linux/macOS. Then run:

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python -m flask --app app run
```

Alternatively, these uv commands install dependencies into a managed execution
environment and run the tests or local server:

```sh
uv run --with-requirements requirements.txt python -m pytest -q
uv run --with-requirements requirements.txt python -m flask --app app run
```

Open <http://127.0.0.1:5000/jobs?city=Pune&q=analyst> or run this in a second shell:

```sh
curl "http://127.0.0.1:5000/jobs?city=Pune&q=analyst"
```

`GET /jobs` returns HTTP 200 and a plain JSON array, newest `posted_on` first.
Optional `city` and title-substring `q` filters combine with AND, ignoring case
and surrounding whitespace; blank filters are absent. No matches return `[]`.
Without filters it returns the deduplicated fresher feed. The supplied fictional
records are unchanged, so an example query may return `[]`.

Python callers can use `search(jobs, city=None, role_contains=None,
fresher_only=True)` from `jobfeed.feed`; set `fresher_only=False` to include
experienced and unknown-experience jobs. Fresher eligibility is a known minimum
of zero or one year; Fresher/Internship descriptions count as zero. Titles do not
override experience. City aliases map Bangalore to Bengaluru, Gurgaon to Gurugram,
Delhi to New Delhi, and Navi Mumbai to Mumbai.

Duplicate identity is company, title, and canonical city, ignoring case; record
IDs and URLs do not distinguish duplicates. The first record wins before
eligibility filtering, even if a later duplicate is newer or eligible. Retained
URLs stay unchanged. Search does not mutate input records; equal-date results
retain their input order. Existing `fresher_feed` keeps encounter order.

The application resolves its dataset relative to `app.py`, independently of the
working directory. Missing or unreadable data raises an error. The Flask local
server is for development. A free Render deployment was attempted, but hosting
required an authenticated account session that was unavailable. No service was
created and there is no verified live URL. See [DEPLOYMENT.md](DEPLOYMENT.md).

The visible suite contains 55 tests; hidden tests have not been run. Original
`tests/test_feed.py` and `data/jobs.json` remain unchanged from baseline `31aadb4`.
See [NOTES.md](NOTES.md) for limits, [PROMPTS.md](PROMPTS.md) for the chronological
AI prompt disclosure, and [ISSUE.md](ISSUE.md) for the original challenge. Work is
tracked in local Markdown under `.scratch/job-feed-backend/issues/`.
