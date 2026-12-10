# 04: Attempt free deployment within the agreed limit

**What to build:** Either a verified live jobs endpoint on free hosting or an accurate account of why the optional deployment could not be completed within the agreed time.

**Blocked by:** 02 — Deliver searchable jobs through Python and HTTP.

**Status:** complete (documented unsuccessful optional deployment attempt)

**Spec coverage:** User story 25; optional live hosting and honest deployment limits.

- [x] Use a free hosting option requiring no payment details. Verify current hosting requirements during execution rather than assuming a historical free tier remains available.
- [x] Start and record a deployment troubleshooting timer; stop after at most 15 minutes. This limit sits within the overall agreed budget, not in addition to it.
- [x] Keep deployment configuration minimal and suitable for the selected host. Do not run a development debugger publicly, add paid infrastructure, or expand into the frontend track.
- [x] If the host requires a source repository, use the published result of ticket 03 before completing that provider-specific step. Ticket 03 is not a blanket blocker because deployment may be possible directly from the working project. **Not reached: authentication blocked service creation.**
- [x] On success, make actual public requests to the live unfiltered endpoint and a city/title-filtered endpoint. Verify HTTP status, JSON response shape, fresher behavior, and newest-first ordering; report observed results only. **Not applicable: no deployment succeeded.**
- [x] Record the live URL and tested revision on success. If the attempt fails or reaches its time limit, document the concrete blocker and state that no verified live URL is available.
- [x] Update the README and notes with the outcome while preserving the notes' maximum 10 lines. Append any new user prompts to the prompt log.
- [x] This ticket may be completed with a documented unsuccessful deployment attempt because backend hosting is optional. A working, reproducible local backend remains required; failure to implement that backend is not a deployment exception.


## Execution outcome

See DEPLOYMENT.md for the observed Render/GitHub sign-in blocker and official hosting sources. Timer: 2026-12-10 16:18:53-16:20:25 UTC (1m32s). No service was deployed and no verified live URL exists. Public endpoint checks and a tested deployed revision are not applicable because deployment did not reach service creation. No deployment configuration or payment details were added. Ticket03 incorporates the outcome into README and NOTES; no additional user prompts were received during this attempt.
