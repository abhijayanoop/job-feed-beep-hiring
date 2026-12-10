# 01: Restore correct fresher-feed behavior

**What to build:** A fresher feed that correctly interprets experience, canonicalizes cities, and removes duplicate posts while preserving the existing public interfaces and first-record-wins behavior.

**Blocked by:** None (can start immediately).

**Status:** complete

**Spec coverage:** User stories 1â€“9 and 21; baseline tooling and regression verification.

- [x] Establish a working Python and pytest environment using permitted filesystem locations. If uv is used, keep its cache in a writable location. Record the actual setup commands and any unresolved environment failures.
- [x] Before changing production code, run the three supplied tests and capture their actual failures. Preserve a baseline copy or hashes of the original tests and dataset for later comparison because Git was not initialized during investigation.
- [x] All three supplied tests pass after the fixes, with their content unchanged. Add regression coverage separately using the existing pytest style.
- [x] City normalization trims surrounding whitespace and ignores case. Cover Bangalore â†’ Bengaluru, Gurgaon â†’ Gurugram, Delhi â†’ New Delhi, Navi Mumbai â†’ Mumbai, canonical city spellings, and PUNE â†’ Pune.
- [x] Experience parsing returns the smallest parsed integer: 0-2 yrs â†’ 0, 1-3 years â†’ 1, 5+ years â†’ 5, and 0 to 1 year â†’ 0. Fresher and intern descriptions return zero regardless of case; descriptions without a supported value return None.
- [x] A job is fresher-eligible when its known minimum experience is zero or one year. Unknown experience and minimums above one are excluded. A Senior title does not override eligible experience.
- [x] Duplicate identity is company plus title plus canonical city, compared without regard to case. Alias-equivalent cities collapse together. Different record IDs, URLs, and tracking parameters do not create distinct identities; no URL parser is introduced for deduplication.
- [x] Retain the first encountered duplicate, including its original URL, date, and experience. Regression fixtures include a later duplicate with a newer date and conflicting experience.
- [x] Deduplication precedes fresher filtering: an ineligible first copy is not replaced by a later eligible copy. Preserve the existing fresher_feed encounter order and canonical city output.
- [x] Preserve existing public function names and signatures, leave the supplied fictional dataset untouched, and avoid unrelated refactoring or new layers.
- [x] Tests exercise public behavior using small explicit fixtures. Run the complete available suite and record the observed result before claiming the fixes pass.


## Verification evidence

- Baseline revision: `31aadb4`; worktree confirmed based on `job-feed-backend` before changes.
- Python launcher check: `py -0p` reported no installed Pythons. uv 0.12.3 supplied a working managed runtime.
- Setup/test command (PowerShell): `$env:UV_CACHE_DIR='C:/Users/abhij/AppData/Local/Temp/job-feed-uv-cache'; uv run --with pytest python -m pytest -q -p no:cacheprovider`.
- Original baseline: **3 failed**. `Bangalore` returned `Bangalore`; `0-2 yrs` returned `2`; case-varied duplicates returned two records.
- Each original regression was rerun as its shared fix landed; final complete visible suite: **31 passed in 0.06s**.
- Original `tests/test_feed.py` SHA256: `CBA5063452C4F18CC9A7513E2F12DB0BD5FE5197AAE64F958384066D7DA7635A`.
- Original `data/jobs.json` SHA256: `71A61C9E776056A6786F01A9645CAA516203F4CE47CA64A6E9A9A5F7B42E9837`.
- Both hashes matched after implementation, and `git diff --exit-code job-feed-backend -- tests/test_feed.py data/jobs.json` was clean.
- `graphify update .` succeeded (68 nodes, 84 edges); generated local graph artifacts are excluded from this ticket commit. No hidden tests were run.