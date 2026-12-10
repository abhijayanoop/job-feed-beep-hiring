# 01: Restore correct fresher-feed behavior

**What to build:** A fresher feed that correctly interprets experience, canonicalizes cities, and removes duplicate posts while preserving the existing public interfaces and first-record-wins behavior.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

**Spec coverage:** User stories 1–9 and 21; baseline tooling and regression verification.

- [ ] Establish a working Python and pytest environment using permitted filesystem locations. If uv is used, keep its cache in a writable location. Record the actual setup commands and any unresolved environment failures.
- [ ] Before changing production code, run the three supplied tests and capture their actual failures. Preserve a baseline copy or hashes of the original tests and dataset for later comparison because Git was not initialized during investigation.
- [ ] All three supplied tests pass after the fixes, with their content unchanged. Add regression coverage separately using the existing pytest style.
- [ ] City normalization trims surrounding whitespace and ignores case. Cover Bangalore → Bengaluru, Gurgaon → Gurugram, Delhi → New Delhi, Navi Mumbai → Mumbai, canonical city spellings, and PUNE → Pune.
- [ ] Experience parsing returns the smallest parsed integer: 0-2 yrs → 0, 1-3 years → 1, 5+ years → 5, and 0 to 1 year → 0. Fresher and intern descriptions return zero regardless of case; descriptions without a supported value return None.
- [ ] A job is fresher-eligible when its known minimum experience is zero or one year. Unknown experience and minimums above one are excluded. A Senior title does not override eligible experience.
- [ ] Duplicate identity is company plus title plus canonical city, compared without regard to case. Alias-equivalent cities collapse together. Different record IDs, URLs, and tracking parameters do not create distinct identities; no URL parser is introduced for deduplication.
- [ ] Retain the first encountered duplicate, including its original URL, date, and experience. Regression fixtures include a later duplicate with a newer date and conflicting experience.
- [ ] Deduplication precedes fresher filtering: an ineligible first copy is not replaced by a later eligible copy. Preserve the existing fresher_feed encounter order and canonical city output.
- [ ] Preserve existing public function names and signatures, leave the supplied fictional dataset untouched, and avoid unrelated refactoring or new layers.
- [ ] Tests exercise public behavior using small explicit fixtures. Run the complete available suite and record the observed result before claiming the fixes pass.

