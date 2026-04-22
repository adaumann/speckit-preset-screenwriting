---
description: Revise drafted scenes based on notes, checklist failures, continuity violations, or coverage feedback — structural rewrite, scene restructuring, and targeted fixes. Produces a versioned draft file with a diff summary.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Run Checklist After Revision
    agent: speckit.checklist
    prompt: Run quality checks on the revised scene
    send: true
  - label: Polish After Revision
    agent: speckit.polish
    prompt: Run a polish pass on the revised scene
    send: true
  - label: Continue Drafting
    agent: speckit.implement
    prompt: Continue drafting the next scene in phase order
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[SCENE_ID]` — revise a specific scene
- `[SCENE_ID_RANGE]` — revise a range of scenes
- `--from-feedback` — pull revision targets from open issues in `feedback.md`
- `--from-continuity` — pull revision targets from open violations in `continuity-report.md`
- `--from-coverage` — pull revision targets from `coverage.md` top problems
- `--from-checklist [SCENE_ID]` — fix all FAIL items from a specific checklist file
- *(no argument)* — auto-detect the most recently modified checklist with `Verdict: FAIL`; if none found, use the most recently drafted scene

## Pre-Execution Checks

**Extension hooks (before revision)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, look for entries under `hooks.before_revise`. Process as standard hook block. Skip silently if absent.

## Operating Constraints

**SURGICAL SCOPE**: Only modify action lines and dialogue that directly cause a flagged failure. Do not improve, tighten, or vary surrounding content just because it could be better. Scope creep in revision corrupts the isolation of what changed and undermines the versioning model.

**STORY BIBLE AUTHORITY**: `.specify/memory/constitution.md` governs all craft decisions. If a revision cannot fix the failure without violating the story bible, STOP and report the conflict — do not silently violate the bible to pass a checklist item.

**SCENE OUTLINE AUTHORITY**: `plan.md` scene entry is authoritative. Revision must not alter the scene's structural function: opening beat intent, key beats in causal order, and closing beat must remain intact. Only the *execution* of those beats changes.

## Execution Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`. Resolve target scene(s) and revision source from `$ARGUMENTS`.

If no scene ID is given and no `--from-*` flag is present:
- Scan `checklists/` for the most recently modified file with `Verdict: FAIL` — use its linked scene as the target.
- If no failing checklist found: use the most recently modified `.fountain` file in `draft/`.
- Abort with a clear error if no draft `.fountain` file can be resolved.

### Step 2 — Load context

- Target `.fountain` file(s) from `FEATURE_DIR/draft/`
- `.specify/memory/constitution.md` — craft rules, format, act structure; note current `version` for `constitution_version` header field
- `.specify/memory/craft-rules.md` — FR/SR/DR/STR rules, anti-patterns, approved overrides
- `plan.md` — intended scene purpose, beat sequence, story thread, opening/closing beat
- Relevant character profiles (POV character + all characters with dialogue in scope)
- If `--from-feedback`: read open issues from `feedback.md`
- If `--from-continuity`: read open violations from `continuity-report.md`
- If `--from-coverage`: read top problems from `coverage.md`
- If `--from-checklist`: read FAIL items from `checklists/<SCENE_ID>-checklist.md`
- **Large project optimization** (if `.specify/index/` exists): query the index to find the 3 most semantically similar already-drafted scenes for cross-scene consistency:
  ```
  python scripts/python/index.py query "[SCENE_CONTEXT: key characters, setting, dramatic function]" --type draft --top 3
  ```
  Review returned scenes for: shared locations (sensory consistency), shared characters (voice consistency), shared world rules (factual consistency).

### Step 3 — Determine revision type and scope

- **Targeted fix** (single issue from feedback or checklist): identify the exact action line(s) or dialogue that cause the failure.
- **Scene restructuring** (reorder or cut beats): present the revised beat sequence to the user before rewriting. Confirm before applying.
- **Full scene rewrite** (major story logic change): if the rewrite would change the scene's story beat assignment in `plan.md`, pause and confirm with the user. A change to `plan.md` must be applied by the user manually.
- **Story bible conflict**: if a requested revision violates a rule in `constitution.md` or `craft-rules.md`:
  ```
  ⚠️ STORY BIBLE CONFLICT: This revision would violate [RULE_ID] in constitution.md.
  Rule: [description]
  To proceed: confirm "override [RULE_ID] for this scene" or update constitution.md first.
  ```

For each failing item, identify the exact passage(s) responsible:
- Quote the specific line(s) or block(s) that cause the failure
- State which checklist item / continuity issue each passage violates and why
- If a passage cannot be found (item failed due to *absence* — e.g., no off-balance scene ending present), note what must be *added* and where

Present as:

```
## Revision Scope Confirmation

| Item | Failing passage / what's missing | Root cause |
|---|---|---|
| FMT-002 | INT. OFFICE - DAY (missing scene number) | Scene numbers required for production format |
| DLG-003 | "She said she felt like things were going well" | On-the-nose dialogue; character stating emotion directly |
| SCN-005 | Final action line [quoted] | Scene ends on resolved beat, not off-balance cut |
| ACT-001 | [End of scene] | No story thread (AS-1/2/3) is advanced |
```

**Stop and wait for user confirmation** before writing any revised content. Allow the user to:
- Approve the scope as-is
- Remove items ("skip FMT-002, I'll handle it manually")
- Add items ("also fix DLG-004")
- Provide a direction note for a specific item ("for SCN-005: end on the sound of footsteps cutting to black")

**Failure scope is fixed after this step.** Do not expand it during revision.

### Step 4 — Apply revisions

For each item in the confirmed scope, in the order they appear in the scene (top to bottom):
- Write the revised version of only the failing passage
- Apply all applicable story bible rules (format, slug-line, cue format, dialogue register, off-balance ending, Anti-AI Filter, story thread advancement, etc.)
- Preserve the scene outline's structural intent — if the failing passage is the closing beat, the revised version must still close off-balance; only the specific mechanism changes
- After each passage revision, note: which checklist item it addresses and how

### Step 5 — Assemble revised draft

- Replace only the revised passages in the original full scene
- **Do not alter** any content outside the confirmed revision scope
- Increment version in the Fountain header block (e.g., `draft_version: 1` → `draft_version: 2`)
- Update `status: revised` in the header block
- Update `constitution_version` to the current value from `constitution.md`
- Add `revised: [YYYY-MM-DD]` field to the Fountain header `/* … */` block

Save as `draft/<SCENE_ID>_<SceneName>_v{N+1}.fountain`.

Add a Fountain block comment immediately after the header:

```
/*
REVISION — v{N+1}
Date: [YYYY-MM-DD]
Source: [feedback / continuity / coverage / checklist / direct instruction]
Changes:
- [ITEM_ID]: [quoted original first 8 words] → [brief description of replacement]
- [ITEM_ID]: Added [what was missing] at [location in scene]
Unchanged from v{N}: everything else
*/
```

### Step 6 — Update tracking documents

- If `--from-feedback`: mark the resolved issue as `Status: resolved` in `feedback.md`
- If `--from-continuity`: mark the resolved violation in `continuity-report.md`
- If `--from-checklist`: update the checklist file to reflect PASS on fixed items

### Step 7 — Report

```
## Revision Report

| Item | Status | Change summary |
|---|---|---|
| FMT-002 | Fixed | Scene number added to slug-line |
| DLG-003 | Fixed | On-the-nose line → subtext; character now reacts physically |
| SCN-005 | Fixed | Closing beat rewritten to off-balance cut on [brief description] |
| ACT-001 | Fixed | Story thread AS-2 now advanced via [brief description] |

Revised draft: draft/[SCENE_ID]_[SceneName]_v{N+1}.fountain
Recommendation: Re-run speckit.checklist on the revised draft to confirm all items now pass.
```

If any item could **not** be fixed without violating the story bible or scene outline, report as BLOCKED:

```
| DLG-005 | BLOCKED | Fixing this would require the character to state their goal directly
                      (violates constitution.md — oblique dialogue rule).
                      Resolution: revise the plan.md beat for this scene to approach
                      the same dramatic function from a different angle. |
```

### Step 8 — Post-revision hooks and index

**Extension hooks (after revision)**:
- Look for `hooks.after_revise` in `.specify/extensions.yml`. Process as standard hook block. Skip silently if absent.

**Search index update** (large projects — optional):
- If `.specify/index/` exists, run: `python scripts/python/index.py update` from the project root.
- Only the revised draft file is re-indexed. Skip silently if the index does not exist or the command fails.
