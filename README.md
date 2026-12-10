# Job feed backend

A small Python backend over 325 fictional job posts. It keeps the first duplicate,
normalizes city aliases, and serves fresher-eligible jobs newest first.

Requires Python 3.10+ (or [uv](https://docs.astral.sh/uv/), which can supply Python).
From the repository root, install dependencies in a virtual environment:

```sh
python -m venv .venv
# Activate .venv using your shell, then:
python -m pip install -r requirements.txt
python -m pytest -q
python -m flask --app app run
```

Alternatively, these verified uv commands install dependencies into a managed
execution environment and run the tests or local server:

```sh
uv run --with-requirements requirements.txt python -m pytest -q
uv run --with-requirements requirements.txt python -m flask --app app run
```

Open <http://127.0.0.1:5000/jobs?city=Pune&q=analyst> or run:

```sh
curl "http://127.0.0.1:5000/jobs?city=Pune&q=analyst"
```

`GET /jobs` returns a plain JSON array with optional `city` and title-substring
`q` filters. Filters ignore case and surrounding whitespace; blank filters are
absent. No matches return `[]`. The local server is for development.

Python callers can use `search(jobs, city=None, role_contains=None,
fresher_only=True)` from `jobfeed.feed`; set `fresher_only=False` to include
experienced and unknown-experience jobs. City aliases include Bangalore,
Gurgaon, Delhi, and Navi Mumbai. Duplicate identity is company, title, and
canonical city; the first record wins before eligibility filtering. Search does
not change input records, and equal-date results retain their input order.

The application resolves its dataset relative to `app.py`, independently of the
working directory. Missing or unreadable data raises an error. Original tests
and fictional data remain unchanged. See `ISSUE.md` for the original challenge.
