# AI prompt log

User-supplied instructions and prompts from this conversation, in order. The quoted text is preserved verbatim; headings are editorial. Automatically supplied environment metadata, tool output, and assistant replies are excluded. Later user prompts will be appended as work continues.

## 1. Repository instructions

```text
# AGENTS.md instructions

<INSTRUCTIONS>
# Global Codex instructions (migrated from Claude Code)

## Coding guidelines
- Follow the `karpathy-guidelines` skill (think before coding, simplicity first, surgical changes, goal-driven execution).
- Ponytail (plugin) is active: smallest complete change; end replies with what was skipped and any risk.
- Prefer the Matt Pocock skills in ~/.agents/skills (tdd, diagnosing-bugs, grilling, code-review, to-spec, to-tickets, etc.) and superpowers skills (brainstorming, writing-plans, systematic-debugging) when a task fits.

## graphify
- When graphify-out/graph.json exists, run `graphify query "<question>"` before the first grep/search/source read for a codebase question. Use `graphify path "<A>" "<B>"` and `graphify explain "<concept>"` for relationships.
- If graphify-out/wiki/index.md exists, use it for broad navigation. Read GRAPH_REPORT.md only for broad architecture review.
- After modifying code, run `graphify update .`.
- Pass this rule to any subagent that explores code.
- Use `/graphify` to build the graph (graphify skill).

## MCP
- context7 is available: use it for current library/framework docs. Playwright MCP is available for browser work.
</INSTRUCTIONS>
```

## 2. Challenge and interview request

```text
$mattpocock-skills:grill-me This repository contains a few jobs data within the data folder, a job feed, and some tests. This is basically a hiring challenge for a company that I'm currently applying to, and the details of the hiring challenge are as follows:

I want you to go through the entire codebase. Based on the instructions that are given to me on how to complete this, I want you to create a structured plan on how to implement this. Before we go forward with this, I want you to kill me with questions on how I want to move forward with the completion of this hiring challenge. BEEP HIRING TASK · ENGINEERING (BACKEND / FRONTEND) · "Fix and extend the repo"

File: job-feed-starter.zip, a small Python job feed with 325 fictional job posts.

1. Unzip it, run the tests (pip install pytest, then pytest -q). Three tests fail. Fix the code so they pass WITHOUT changing the tests. Read ISSUE.md.
2. Then do ONE track:
   - Backend: add search(jobs, city=None, role_contains=None, fresher_only=True) to jobfeed/feed.py and serve it as GET /jobs?city=Pune&q=analyst (any framework). Deploy it if you can.
   - Frontend: build one mobile-first page that shows the fresher feed with a city filter and a search box, and deploy it (Vercel, Netlify, GitHub Pages...).
3. Write NOTES.md: what broke, what you changed, what you threw away (max 10 lines).
4. Push to a public GitHub repo. Keep the function names as they are: we run our own hidden tests on your code.

Submit the GitHub link as "link to your answer sheet" and the live URL (if any) under "Your answers".

HOW TO SUBMIT
Submit by Thursday 10 December 2026, 11:59 pm IST here: https://app.youform.com/forms/zp9defmm?track=en
The form asks for: your answers, a public link to your work, what broke and what you threw away, the prompts you used, your joining date, commute, 12-month goal and expected CTC.

RULES
- Any AI tool is allowed. Paste your prompts. If shortlisted, you will change your own work live on a short call.
- Honest limits score higher than polished claims. Say what you could not do.
- Expected time: 60 to 90 minutes. Do not spend days on it.
- The role is full-time, in person at our office in Baner, Pune.
- Pehla Kadam is a fictional company made up for this task. All data on this page is made up.
```

## 3. Supplied skill routing

```text
<skill>
<name>mattpocock-skills:grill-me</name>
<path>C:\Users\abhij\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\grill-me\SKILL.md</path>
---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Call the Skill tool with "grilling".

</skill>
```

## 4. First-round answers and track clarification

```text
yes to all. As per the challenge, I can either choose frontend or backend. Is that it?
```

## 5. Continue and preserve prompts

```text
ok continue and keep track of my prompts as well in a seperate md file in the right order
```

## 6. Second-round answers

```text
yes to all
```

## 7. Setup skill invocation

```text
$mattpocock-skills:setup-matt-pocock-skills
```

## 8. Supplied setup skill

```text
<skill>
<name>mattpocock-skills:setup-matt-pocock-skills</name>
<path>C:\Users\abhij\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\setup-matt-pocock-skills\SKILL.md</path>
---
name: setup-matt-pocock-skills
description: "Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills."
disable-model-invocation: true
---

# Setup Matt Pocock's Skills

Scaffold the per-repo configuration that the engineering skills assume:

- **Issue tracker**: where issues live (GitHub by default; local markdown is also supported out of the box)
- **Triage labels**: the strings used for the five canonical triage roles
- **Domain docs**: where `GLOSSARY.md` and ADRs live, and the consumer rules for reading them

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`: is this a GitHub repo? Which one?
- `AGENTS.md` and `CLAUDE.md` at the repo root: does either exist? Is there already an `## Agent skills` section in either?
- `GLOSSARY.md` and `GLOSSARY-MAP.md` at the repo root, and the legacy `CONTEXT.md` / `CONTEXT-MAP.md`. If a legacy file exists, offer to `git mv` it to its `GLOSSARY` name and rewrite those names in `docs/agents/domain.md`.
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/`: does this skill's prior output already exist?
- `.scratch/`: a sign that a local-markdown issue tracker convention is already in use
- Is the `triage` skill installed? (a `triage` skill folder alongside this one, or `triage` in your available skills.) This decides whether Section B runs at all.
- [Bounded contexts](https://martinfowler.com/bliki/BoundedContext.html), in the DDD sense. Almost every repo has just one.

### 2. Present findings and ask

Summarise what's present and what's missing. Then take the sections in order. One section, one answer, then the next.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip the section entirely when exploration already settled it (Section B when `triage` isn't installed, Section C when there's only one bounded context).

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `to-tickets`, `triage`, and `to-spec` read from and write to it. They need to know whether to call `gh issue create`, write a markdown file under `.scratch/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

Default posture: these skills were designed for GitHub. If a `git remote` points at GitHub, propose that. If a `git remote` points at GitLab (`gitlab.com` or a self-hosted host), propose GitLab. Otherwise (or if the user prefers), offer:

- **GitHub**: issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab**: issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Local markdown**: issues live as files under `.scratch/<feature>/` in this repo (good for solo projects or repos without a remote)
- **Other** (Jira, Linear, etc.): ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose

Record the choice in `docs/agents/issue-tracker.md`. The GitHub and GitLab templates carry a "PRs as a request surface" flag, defaulted **off**. Leave it off: a user who wants external PRs in the triage queue can flip the flag in the file later.

A GitHub or GitLab tracker needs a reachable repo. When the user picks one and no `git remote` points at that host, get the repo URL from them and wire it up (`git init` if needed, `git remote add origin <url>`) before going further. Done when `gh repo view` / `glab repo view` prints the project from inside this directory; if it can't, stop and tell the user what's missing.

**Section B: Triage label vocabulary.** Skip this section entirely if the `triage` skill isn't installed (exploration told you), since an uninstalled skill needs no labels.

If it is installed, ask exactly one question:

> Do you want to keep the default triage labels? (recommended: **yes**)

The defaults are the five canonical roles, each label string equal to its name: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. On **yes**, write them as-is. Only if the user says no, usually because their tracker already uses other names (e.g. `bug:triage` for `needs-triage`), collect the overrides so `triage` applies existing labels instead of creating duplicates.

**Section C: Domain docs.** Default to **single-context** (one `GLOSSARY.md` + `docs/adr/` at the repo root). This fits almost every repo; write it without asking.

Offer **multi-context** (a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files) only when exploration found several bounded contexts. Then confirm which layout they want.

### 3. Confirm and edit

Show the user a draft of:

- The `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- The contents of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, and `docs/agents/triage-labels.md` (the last only when `triage` is installed)

Let them edit before writing.

### 4. Write

**Pick the file to edit:**

- If `CLAUDE.md` exists, edit it.
- Else if `AGENTS.md` exists, edit it.
- If neither exists, ask the user which one to create; don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa); always edit the one that's already there.

If an `## Agent skills` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.

### Triage labels

[one-line summary of the label vocabulary]. See `docs/agents/triage-labels.md`.

### Domain docs

[one-line summary of layout: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

On GitLab, end the `### Issue tracker` summary with: "Write merge request (MR) descriptions with the `pr` skill."

Include the `### Triage labels` sub-block, and write `docs/agents/triage-labels.md`, only when `triage` is installed and Section B ran. When it isn't, both are omitted.

When Section B ran on GitHub or GitLab, create each configured label the tracker lacks (`gh label create` / `glab label create`).

Then write the docs files using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [triage-labels.md](./triage-labels.md): label mapping (only if `triage` is installed)
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

### 5. Done

Tell the user the setup is complete. Mention they can edit `docs/agents/*.md` directly later; re-running this skill is only necessary if they want to switch issue trackers or restart from scratch.

</skill>
```

## 9. Issue tracker choice

```text
local markdown
```

## 10. Grilling completion question

```text
$mattpocock-skills:grill-me  so is the grilling session done or do you have anything more to add?
```

## 11. Supplied skill routing

```text
<skill>
<name>mattpocock-skills:grill-me</name>
<path>C:\Users\abhij\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\grill-me\SKILL.md</path>
---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Call the Skill tool with "grilling".

</skill>
```

## 12. Specification request

```text
$mattpocock-skills:to-spec create a spec based on everything that was agreed on the grilling session
```

## 13. Supplied specification skill

```text
<skill>
<name>mattpocock-skills:to-spec</name>
<path>C:\Users\abhij\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\to-spec\SKILL.md</path>
---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below, then publish it to the project issue tracker. Apply the `ready-for-agent` triage label - no need for additional triage.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>

</skill>
```

## 14. Ticket breakdown request

```text
$mattpocock-skills:to-tickets create tickets to split the spec into its indivitual features. cover everything mentioned for the spec work.
```

## 15. Supplied ticket skill

```text
<skill>
<name>mattpocock-skills:to-tickets</name>
<path>C:\Users\abhij\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\to-tickets\SKILL.md</path>
---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expandâ€“contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish the approved tickets. **How** depends on the tracker `/setup-matt-pocock-skills` configured; the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** â†’ write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers/titles it depends on. Use the per-ticket file template below: one ticket per file, never a single combined file.
- **A real issue tracker (GitHub, Linear, â€¦)** â†’ publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label unless instructed otherwise; the tickets are agent-grabbable by construction.

Work the **frontier**: any ticket whose blockers are all done. For a purely linear chain that means top to bottom.

Do NOT close or modify any parent issue.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

<issue-template>

## Parent (optional)

The parent issue's title followed by its reference on the tracker.

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>

In either form, avoid specific file paths or code snippets: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

</skill>
```

## 16. Ticket publication approval

```text
ya go ahead and write these tickets
```

## 17. Implementation request

```text
$mattpocock-skills:implement-spec Okay, go through the spec file that is given in the job-feed-backend folder within the .scratch folder. Based on the spec and the tickets that are mentioned in that folder, I want you to implement the entire spec out. Create a separate branch in order to complete this implementation step, and create background agents in order to finish each ticket.
```

## 18. Supplied implementation skill

```text
<skill>
<name>mattpocock-skills:implement-spec</name>
<path>C:\Users\abhij\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\implement-spec\SKILL.md</path>
---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - merges the integration branch tip into its own branch before reporting done

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**.

8. If a draft PR exists, rewrite its body (keeping the closing references), comment the code review's reports on it and mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch.

9. Clean up all **implementer subagent** worktrees.

</skill>
```

## 19. Practice recommendation question

Context: the assistant asked about rehearsing a temporary change to zero-year-only eligibility.

```text
what do you recommend we do
```

## 20. Practice recommendation approval

```text
ya go with that
```
