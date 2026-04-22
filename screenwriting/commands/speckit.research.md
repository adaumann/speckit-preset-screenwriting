---
description: Research tracking command for screenplay projects. Four modes — add (log a new research item), resolve (mark an item answered and capture the finding), check (scan drafted scenes for unsupported claims), and status (research dashboard showing open items ranked by story risk). Tracks authenticity flags for expert-visible errors.
handoffs:
  - label: Generate Writing Tasks
    agent: speckit.tasks
    prompt: Regenerate writing tasks to reflect the latest resolved research findings
    send: true
  - label: Run Continuity Check
    agent: speckit.continuity
    prompt: Verify research findings are correctly applied in drafted scenes
    send: true
  - label: Brainstorm Research Topic
    agent: speckit.brainstorm
    prompt: Brainstorm open research questions for this screenplay
    send: true
  - label: Continue Drafting
    agent: speckit.implement
    prompt: Continue drafting — research phase complete
    send: true
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — display the research status dashboard (same as `status`)
- `add [topic]` — open an interactive session to log a new research item (e.g. `add Soviet naval ranks`)
- `add [topic] --source "[source]"` — log a finding directly with a source (skips interactive prompts)
- `resolve [RES-ID]` — mark a research item resolved and capture findings (e.g. `resolve RES-003`)
- `resolve [RES-ID] --finding "[text]" --source "[source]"` — resolve inline
- `check` — scan all drafted scenes for factual claims not backed by any research item (read-only)
- `check [SCENE_ID]` — scope the check to a specific scene
- `status` — display the research dashboard
- `status --open` — show only OPEN items
- `status --resolved` — show only RESOLVED items

---

## Purpose

`speckit.research` keeps the factual grounding of a screenplay explicit, traceable, and integrated with the drafting workflow. It manages `research.md` as a living document that:

1. Records every domain knowledge gap before it becomes a factual error in the script
2. Captures source findings and maps them to specific scenes
3. Drives research task generation in `speckit.tasks` (tasks are generated from RES-items, not static placeholders)
4. Scans drafted `.fountain` files for unsupported factual claims
5. Flags authenticity risks — claims that a specialist reader or technical consultant would immediately catch if wrong

**Scope**:
- This command only reads/writes `research.md` and (in `check` mode) reads draft `.fountain` files
- It does not revise prose — use `speckit.revise` to fix scenes where findings require changes
- `check` is strictly read-only

---

## Pre-Execution Checks

**Extension hooks**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_research` key.
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

**Search index** (large projects — optional):
- For `add` mode: after logging a new research item, check whether `.specify/index/` exists. If so, run `python scripts/python/index.py update` to keep the index current.
- For `check` mode: if `.specify/index/` exists, query the index to surface draft passages that may contain unresearched claims before performing the full scan:
  ```
  python scripts/python/index.py query "[claim text]" --type draft --top 5
  ```
  Use results as supplementary input — do not replace the full scene scan.

---

## Execution Steps

### Step 1 — Setup and Mode Resolution

Run `{SCRIPT}` from repo root and parse `FEATURE_DIR`.

Locate `FEATURE_DIR/research.md`. If the file does not exist:
- For `add` mode: create it from `research-template.md`. Populate `## Research Scope` from `spec.md` and `constitution.md` if present (time period, locations, technical domains, cultural context). Emit: `✓ Created research.md from template. Proceeding to add first item.`
- For `resolve`, `check`, or `status` modes: abort with `✗ research.md not found. Run speckit.research add [topic] to create it.`

Parse `$ARGUMENTS` for mode and any inline flags. Resolve mode:
- `add …` → **Mode: Add**
- `resolve …` → **Mode: Resolve**
- `check …` → **Mode: Check**
- `status …` or *(empty)* → **Mode: Status**

---

### Mode: Add

**Purpose**: Log a new research item — a knowledge gap that needs answering before or during drafting.

#### Add Step 1 — Parse topic

If `$ARGUMENTS` contains a topic after `add`: use it as the item title. Otherwise prompt:
> `What topic needs research? (e.g. "FAA emergency procedures", "symptoms of arsenic poisoning", "18th-century printing presses")`

#### Add Step 2 — Context questions

Ask the following. Accept inline flags if provided (`--source`, `--finding`). Skip any question already answered by `$ARGUMENTS`:

1. **Why does this matter?**
   > `Which scene, beat, or character decision requires this knowledge? (e.g. "F1.103 — Mira must give correct orders in the control room")`

2. **Specific questions to answer** (ask for up to 3):
   > `What specific factual questions need answers? Enter each on a new line:`
   Accept free-form text. Each non-empty line becomes one bullet in the `Questions to answer` list.

3. **Authenticity risk** — is this an expert-visible error?
   > `Would a specialist reader (technical consultant, industry expert) catch it if this is wrong? (y/n)`
   If yes: add it to the `## Authenticity Flags` table in `research.md` with a risk description.

4. **Scene impact** (if a scene was named in question 1):
   > `How will the findings change the action lines, dialogue, or plot? (leave blank if unknown)`

5. **Existing source** (if `--source` was passed, skip this):
   > `Do you have a source already? If yes, paste or describe it. (leave blank to skip)`
   If a source is provided with a finding: jump to **Add Step 4** (resolve immediately).

#### Add Step 3 — Write the item

Auto-assign the next `RES-NNN` ID (highest existing ID + 1, starting at `RES-001` if none exist).

Append to `FEATURE_DIR/research.md ## Open Research Items`:

```markdown
### RES-[NNN] — [Topic Name]
**Why this matters**: [scene reference + explanation]
**Questions to answer**:
- [question 1]
- [question 2]
**Findings**: OPEN
**Sources**: —
**Scene impact**: [text or TBD]
```

If the item is an Authenticity Flag: also append a row to `## Authenticity Flags`:

```markdown
| [FLAG description] | [scene ID] | [Risk if wrong] |
```

Confirm:
```
✓ Added: RES-[NNN] — [Topic Name]   Status: OPEN
  Authenticity flag: [Yes / No]
  Next step: run `speckit.research resolve RES-[NNN]` when you have findings.
             Or: add it to tasks.md as a research task via `speckit.tasks`.
```

#### Add Step 4 — Immediate resolve (if source was provided)

If a source AND finding were provided during Add Step 2: call **Mode: Resolve** for this item inline. Do not prompt again.

---

### Mode: Resolve

**Purpose**: Mark a research item answered and record the finding.

#### Resolve Step 1 — Locate item

Parse `RES-ID` from `$ARGUMENTS`. Find the matching `### RES-[NNN]` block in `research.md`. If not found, abort:
```
✗ RES-[NNN] not found in research.md.
  Run `speckit.research status` to see all item IDs.
```

If the item already has `Findings:` set to a non-OPEN value, warn:
```
⚠️ RES-[NNN] is already resolved. Update the finding? (y/n)
```

#### Resolve Step 2 — Gather findings

If `--finding` and `--source` were passed in `$ARGUMENTS`: use them directly.

Otherwise prompt:

1. > `What did you find? (paste or summarise your research finding)`
2. > `Source? (book title + page, URL, expert name, etc.)`
3. > `Does this change anything in the current plan.md, spec.md, or drafted scenes?`
   - If yes: prompt for a brief note. Append it to the finding block as `**Plan impact**: [note]` — this is not automatically applied; it is a flag for the author to act on.

#### Resolve Step 3 — Update research.md

In the `### RES-[NNN]` block:
- Replace `**Findings**: OPEN` with `**Findings**: [finding text]`
- Replace `**Sources**: —` with `**Sources**: [source text]`
- Add or update `**Plan impact**: [note]` if applicable

Move the block summary to `## Resolved Research` table:

| RES-[NNN] | [Topic] | [one-sentence finding summary] | [source] |

If the item was in `## Authenticity Flags`: mark it resolved by appending ` ✓` to its Flag column value.

Confirm:
```
✓ Resolved: RES-[NNN] — [Topic Name]
  Finding logged. Source: [source summary]
  [Plan impact: (note) — review plan.md and consider running speckit.continuity if scenes are drafted]
  Remaining OPEN items: [N]
```

If the finding contradicts a scene that is already drafted, flag: `⚠️ Scene [SCENE_ID] may need revision — finding contradicts current draft.`

---

### Mode: Check

**Read-only. Does not modify any files.**

#### Check Step 1 — Load assets

Load `research.md`. Build two lists:
- **RESOLVED claims**: collect all findings from the `## Resolved Research` table. For each, extract: topic, scene reference, key factual assertions from the finding text.
- **OPEN items**: collect all `RES-NNN` blocks with `Findings: OPEN`. Note their scene references.

Determine scope:
- If `$ARGUMENTS` contains a scene ID: load only that `.fountain` file from `FEATURE_DIR/draft/`.
- Otherwise: scan all `.fountain` files in `FEATURE_DIR/draft/`.

If no draft files exist, abort: `✗ No draft .fountain files found. Run speckit.implement to generate drafts first.`

#### Check Step 2 — Scan for unsupported claims

For each scene in scope, identify **specific factual claims** — statements that assert:
- A historical fact (dates, names, events, institutions, technology)
- A technical or procedural detail (how something works — medical, legal, scientific, industrial)
- A cultural, geographic, or social detail that requires domain knowledge
- A visual production claim (specific equipment, vehicles, uniforms, locations) where accuracy is visible on screen

For each detected claim:

1. Check whether a RESOLVED RES-item covers it (topic match, scene reference match, or finding text directly addresses the claim). → **COVERED** (no flag)
2. Check whether an OPEN RES-item references the same scene or topic. → flag as **PENDING**
3. No RES-item covers it at all. → flag as **UNSUPPORTED**

#### Check Step 3 — Output report

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  RESEARCH CHECK REPORT
  Scope  : [scene ID or "all drafted scenes"]
  Scenes checked : [N]
  Date   : [YYYY-MM-DD]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### UNSUPPORTED Claims (no RES-item covers this)
| Scene | Claim | Risk | Suggested item |
|---|---|---|---|
| F1.103 | "She recited the correct emergency squawk codes" | HIGH — expert-visible | Add: RES-[next] — aviation emergency transponder codes |

### PENDING Claims (OPEN RES-item exists but not yet resolved)
| Scene | Claim | Linked item |
|---|---|---|
| F2.201 | "He administered atropine at 0.5mg/kg" | RES-004 — nerve agent antidote protocols |

### COVERED
[N] claims checked against resolved research — no issues found.

### Summary
UNSUPPORTED: [N]  PENDING: [N]  COVERED: [N]
Recommended action: [run speckit.research add for each UNSUPPORTED claim / resolve pending items before polishing]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

### Mode: Status

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  RESEARCH STATUS: [STORY_TITLE]
  OPEN: [N]  RESOLVED: [N]  Total: [N]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### Open Research Items  (sorted: Authenticity Flags first, then by scene order)
| ID       | Topic                          | Scene    | Authenticity flag |
|----------|--------------------------------|----------|-------------------|
| RES-003  | FAA emergency squawk codes     | F1.103   | ⚠️ HIGH           |
| RES-007  | Nerve agent antidote protocols | F2.201   | ⚠️ HIGH           |
| RES-011  | 1940s filing cabinet design    | F3.301   | —                 |

### Authenticity Flags (unresolved)
| Flag                              | Scene    | Risk if wrong |
|-----------------------------------|----------|---------------|
| FAA emergency squawk codes        | F1.103   | Technical consultants and aviation experts will catch immediately |

### Resolved Research Items
| ID       | Topic                          | Finding (summary)         | Source |
|----------|--------------------------------|---------------------------|--------|
| RES-001  | [topic]                        | [one sentence summary]    | [source] |

**Summary**: N HIGH open, N MEDIUM open, N LOW open. N resolved.

> Recommended: resolve all HIGH items before beginning Phase 2 (drafting).
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
