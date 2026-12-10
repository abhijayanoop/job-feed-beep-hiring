# 03: Publish a reproducible public submission

**What to build:** A public GitHub submission that an evaluator can clone, run, and assess, with concise notes and accurate disclosure of AI assistance.

**Blocked by:** 02 — Deliver searchable jobs through Python and HTTP.

**Status:** complete

**Spec coverage:** User stories 21–25; reproducibility, documentation, prompt disclosure, and source publication.

- [x] Complete the README with verified prerequisites, dependency installation, test and start commands, and an example GET /jobs request. Explain the backend-only scope and observable response behavior.
- [x] NOTES.md contains at most 10 lines and states what broke, what changed, and what was thrown away. If nothing was thrown away, say so. Disclose first-record-wins duplicate limits and any relevant environment or deployment limits honestly.
- [x] Maintain PROMPTS.md as a separate chronological record of actual user prompts, including the planning and ticketing conversation. Continue appending prompts throughout later work; do not fabricate prompts or silently summarize quoted entries.
- [x] Run the complete visible test suite and record its actual result. Compare supplied tests and fictional data with the baseline captured in ticket 01 and verify both remain unchanged.
- [x] Review the final change set for preserved function names, the exact search signature, scope compliance, and unnecessary dependencies or unrelated edits. Do not claim hidden-test success.
- [x] Initialize Git if still needed and publish the completed work to a public GitHub repository using available authorized account access. Keep local Markdown as the issue tracker.
- [x] Ensure the published commit includes the backend, new tests, minimal runtime configuration, documentation, notes, and prompt disclosure. Exclude local environments, caches, and credentials.
- [x] Verify the repository is publicly readable and that a clean checkout can follow the documented setup, test, and start instructions. Record the public repository URL and tested revision.
- [x] If account access prevents publication, record the actual blocker and leave this ticket incomplete; local-only work does not satisfy the required public submission.


## Verification evidence

- Based on integration `job-feed-backend` revision `fc8ca2279e1df59212a646dc1c3dcd616eaa3309`; merged its tip before completion.
- Public repository: https://github.com/abhijayanoop/job-feed-beep-hiring (`isPrivate: false` verified by GitHub). No publication account blocker occurred.
- Published ticket branch: `job-feed-ticket-03`. Anonymous clone with credential helper and askpass disabled succeeded into a fresh external directory.
- Clean-public-checkout tested revision: `fe23c8876e05a42170302e3e18793c2deb8ec676`. Final submission checkout is `job-feed-backend` after integration publication; ticket branch was used to validate publication before merging.
- With an external writable uv cache, documented `uv run --with-requirements requirements.txt python -m pytest -q` passed: **55 passed in 0.98s**.
- Also created `.venv` through Python's `venv`, installed via `.venv/Scripts/python -m pip install -r requirements.txt`, and ran `.venv/Scripts/python -m pytest -q`: **55 passed in 1.03s**.
- Started the documented Flask command from the public clone; actual GET `/jobs?city=Pune&q=analyst` returned **200**, `application/json`, and a plain JSON array. Stopped the server afterward.
- Original `tests/test_feed.py` SHA256 remains `CBA5063452C4F18CC9A7513E2F12DB0BD5FE5197AAE64F958384066D7DA7635A`; `data/jobs.json` remains `71A61C9E776056A6786F01A9645CAA516203F4CE47CA64A6E9A9A5F7B42E9837`. Diff against `31aadb4` is empty for both.
- NOTES.md has **10 lines**. PROMPTS.md retains entries 1-16 and appends the actual implementation request, supplied skill wrapper verbatim, and actual practice recommendation replies as entries 17-20.
- Reviewed tracked files and diff: backend, separate additional tests, requirements, submission docs and local Markdown tracker included; no credentials, cache, or environment files tracked. Existing function names and exact `search(jobs, city=None, role_contains=None, fresher_only=True)` are preserved.
- This ticket changes documentation only; no graph rebuild or additional tests were needed. No hidden tests were available/run. Render hosting login blocker is disclosed; details are owned by ticket 04.