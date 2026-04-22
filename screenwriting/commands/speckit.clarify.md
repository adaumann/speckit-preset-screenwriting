---
description: Detect and resolve narrative ambiguity in the active screenplay brief — character motivation, timeline gaps, act structure clarity, world-building inconsistencies, and unresolved plot requirements.
handoffs:
  - label: Build Story Structure
    agent: speckit.plan
    prompt: Create a story structure plan for this screenplay brief.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

---

## Pre-Execution Checks

- Check if `.specify/extensions.yml` exists. Look for `hooks.before_clarify`. Process as standard hook block. Skip silently if absent.

---

## Outline

**Goal**: Detect and reduce ambiguity or missing decision points in the active screenplay brief (`spec.md`), then write the answers directly back into the file.

**Note**: This workflow should run BEFORE `/speckit.plan`. If the user explicitly skips it, warn that downstream rework risk increases — then proceed.

---

## Execution Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_SPEC` path and `SPECS_DIR`.

### Step 2 — Load Spec

Read the full screenplay brief (`spec.md`). Identify all `[NEEDS CLARIFICATION]` markers.

### Step 3 — Ambiguity Scan

Run a structured scan across these domains — look for gaps or contradictions, not just explicit markers:

| Domain | Questions to ask |
|---|---|
| **Character motivation** | Is each character's internal wound distinct from their external want? Does the need (thematic truth) conflict meaningfully with the want? Are opening and closing states defined for each arc? |
| **Dramatic question** | Is the central dramatic question stated once, clearly? Does every act beat meaningfully advance its answer? |
| **Act structure** | Is the act structure type set (three-act / Save the Cat / TV pilot / etc.)? Are the key structural beats (inciting incident, midpoint, all-is-lost, climax) assigned to specific page ranges? |
| **Format & medium** | Is the format confirmed (feature / pilot / limited series)? Is page count target set? |
| **Logline & premise** | Is the logline ≤25 words? Does it contain protagonist + want + obstacle + stakes? Is the premise paragraph clear about the central conflict? |
| **Plot requirements** | Are all required plot beats (PR-NNN) unambiguous? Could any be interpreted multiple ways? |
| **World-building** | Are world rules implied by the story that haven't been documented? Are there location or world-state details that could contradict each other? |
| **Series parameters** | If TV: is the series engine defined? Is season arc clear? Are episode count and format confirmed? |
| **Visual storytelling** | Are there story points that require visual expression that haven't been mapped to a scene type? |
| **Genre conventions** | Has the genre been locked? Are the expected genre conventions explicitly accepted or subverted? |

### Step 4 — Question Selection

Select ≤5 questions — the highest-value targeted clarifications. Prioritize:
- Questions that block planning (structural ambiguity)
- Logline / dramatic question gaps
- Character wound / need gaps (thematic engine)
- Format/medium not confirmed
- Plot requirements that are ambiguous

Do NOT ask about things resolvable from context. Do NOT ask generic questions.

### Step 5 — Ask Questions

Present each question with:
- The specific ambiguity it resolves
- Why it matters for planning or drafting
- 2–3 concrete options (where applicable) — not open-ended speculation

Wait for the user's answers before proceeding.

### Step 6 — Update spec.md

For each answered question:
- Replace the `[NEEDS CLARIFICATION]` marker with the confirmed value
- If the answer introduces a new requirement: add it to the appropriate section
- Do not restructure or rewrite sections the user didn't address

Report: "Updated [N] items in `spec.md`. Remaining `[NEEDS CLARIFICATION]` markers: [N]."

If 0 remain: "No clarification markers remain. Ready to run `/speckit.plan`."
