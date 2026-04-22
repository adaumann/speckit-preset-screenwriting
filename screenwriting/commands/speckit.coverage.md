---
description: Generate self-coverage in industry format — logline, premise, structure, character, dialogue, and a Recommend/Consider/Pass verdict with rationale.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Revise Based on Coverage
    agent: speckit.revise
    prompt: Revise the screenplay to address the coverage findings
    send: true
  - label: Generate Pitch Document
    agent: speckit.pitch
    prompt: Generate a pitch document after addressing coverage notes
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `--brutal` — no softening; maximum critical honesty
- `--market [feature|tv|stage]` — evaluate against market expectations for the specified medium
- `--brief` — logline + verdict only (one page)
- *(no argument)* — full coverage report

## Outline

**Goal**: Generate self-coverage that reads as if written by an industry script reader. Coverage is an honest, critical evaluation of the screenplay's commercial and artistic strengths and weaknesses. Its purpose is to identify problems before submission — not to reassure the writer.

**Authority**: Coverage evaluates the script against industry-standard expectations for the genre and format declared in `constitution.md`. It is not adjusted for the writer's comfort unless `--brutal` is absent, in which case findings are still honest but constructively framed.

1. **Setup**: Parse `FEATURE_DIR`. Load:
   - All `.fountain` files from `FEATURE_DIR/draft/` (in scene order from `tasks.md`)
   - `spec.md` — logline, premise, character arcs, genre conventions
   - `synopsis.md` (if available) — cross-reference with what the script actually delivers
   - `.specify/memory/constitution.md` — format, genre, tone, page_count_target, act_structure
   - `plan.md` — intended structure (evaluate whether it was executed)
   - `characters.md` and relevant character profiles

2. **Check prerequisites**:
   - If no `.fountain` files in `draft/`: stop. `→ Draft the screenplay first using /speckit.implement.`
   - Note which phases are complete and which are missing (incomplete draft coverage is noted in the report)

3. **Generate coverage report** — save to `FEATURE_DIR/coverage.md`:

   **Header block**:
   | Field | Value |
   |---|---|
   | Title | [STORY_TITLE] |
   | Format | [feature / pilot / limited-series / episode] |
   | Genre | [genre] |
   | Page count | [actual total] |
   | Draft | [draft_version from most recent files] |
   | Coverage date | [today] |
   | Reader | speckit.coverage |

   **Logline** (written by the coverage agent, not copied from spec.md):
   - Generate a clean logline for the script as-written (not as intended)
   - Compare to the logline in `spec.md`. If they diverge, note the gap.

   **Premise** (one paragraph, 75–100 words):
   - Describe what the script is actually about — the story as delivered, not as intended

   **Evaluation — Structure** (grade: Excellent / Good / Fair / Poor):
   - Does the act structure match `constitution.md` and execute correctly?
   - Is the inciting incident placed and powerful?
   - Does the midpoint genuinely shift protagonist from reactive to active?
   - Is All Is Lost the lowest point of the story?
   - Does the climax answer the dramatic question?
   - Are act turns genuine reversals or just scene changes?
   - Page count: is it within range? If not, by how much?
   - Cite specific scenes and page references for all observations.

   **Evaluation — Character** (grade: Excellent / Good / Fair / Poor):
   - Is the protagonist's want and need clearly established and distinct?
   - Does the protagonist make active choices or react to events?
   - Does the B-story character carry the theme?
   - Are antagonist's motivations coherent and sympathetic?
   - Do characters behave consistently with their established profiles?
   - Are there distinct voices — or does everyone sound the same?
   - Does the protagonist change? Is it earned?

   **Evaluation — Dialogue** (grade: Excellent / Good / Fair / Poor):
   - Is dialogue predominantly subtext or on-the-nose?
   - Can the theme be heard in the dialogue without being stated?
   - Are there "As you know, Bob" exposition dumps?
   - Are monologues earned?
   - Cite the two or three worst dialogue moments by scene reference.
   - Cite the two or three strongest dialogue moments.

   **Evaluation — Format** (grade: Pass / Needs Work / Fail):
   - Are slug lines consistent and correct?
   - Are action lines appropriately lean?
   - Any camera directions embedded in action blocks?
   - Any obvious spec format violations?

   **Evaluation — Commercial Viability** (grade: Strong / Moderate / Weak):
   - Does this script fit the market for its format and genre?
   - Are the comparables in `spec.md` accurate?
   - What is the budget implication vs. budget tier in `constitution.md`?
   - Is there a clear pitch hook — one sentence that would sell this in a room?

   **Verdict**:
   - `RECOMMEND` — send this out. Strong on all fronts.
   - `CONSIDER` — real strengths and fixable problems. Worth developing further.
   - `PASS` — fundamental issues (structure, character motivation, premise) that require major rewrite.

   **Top Three Strengths** (required regardless of verdict):
   - Cite scene reference and what works

   **Top Three Problems** (required regardless of verdict):
   - Prioritized by severity (story > character > dialogue > format)
   - Each problem: description + scene reference + suggested direction for fix

   **Recommended Next Step**:
   - One clear recommendation: revise and resubmit / develop further / submit as-is

4. **Report**: Output coverage.md path, verdict, and recommended handoff.
