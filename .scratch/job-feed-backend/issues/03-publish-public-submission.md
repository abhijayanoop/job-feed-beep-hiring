# 03: Publish a reproducible public submission

**What to build:** A public GitHub submission that an evaluator can clone, run, and assess, with concise notes and accurate disclosure of AI assistance.

**Blocked by:** 02 — Deliver searchable jobs through Python and HTTP.

**Status:** ready-for-agent

**Spec coverage:** User stories 21–25; reproducibility, documentation, prompt disclosure, and source publication.

- [ ] Complete the README with verified prerequisites, dependency installation, test and start commands, and an example GET /jobs request. Explain the backend-only scope and observable response behavior.
- [ ] NOTES.md contains at most 10 lines and states what broke, what changed, and what was thrown away. If nothing was thrown away, say so. Disclose first-record-wins duplicate limits and any relevant environment or deployment limits honestly.
- [ ] Maintain PROMPTS.md as a separate chronological record of actual user prompts, including the planning and ticketing conversation. Continue appending prompts throughout later work; do not fabricate prompts or silently summarize quoted entries.
- [ ] Run the complete visible test suite and record its actual result. Compare supplied tests and fictional data with the baseline captured in ticket 01 and verify both remain unchanged.
- [ ] Review the final change set for preserved function names, the exact search signature, scope compliance, and unnecessary dependencies or unrelated edits. Do not claim hidden-test success.
- [ ] Initialize Git if still needed and publish the completed work to a public GitHub repository using available authorized account access. Keep local Markdown as the issue tracker.
- [ ] Ensure the published commit includes the backend, new tests, minimal runtime configuration, documentation, notes, and prompt disclosure. Exclude local environments, caches, and credentials.
- [ ] Verify the repository is publicly readable and that a clean checkout can follow the documented setup, test, and start instructions. Record the public repository URL and tested revision.
- [ ] If account access prevents publication, record the actual blocker and leave this ticket incomplete; local-only work does not satisfy the required public submission.

