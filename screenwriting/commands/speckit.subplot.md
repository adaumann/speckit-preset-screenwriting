---
description: B-story and C-story management — add (register a new SP-NNN arc mid-draft), check (audit all subplot arcs for beat gaps, absence streaks, and unresolved dramatic questions), status (dashboard of arc health, draft coverage, and convergence load), and intersect (rebuild the Convergence Map from current plan.md and draft state). Works with subplots.md as the subplot authority; speckit.analyze and speckit.continuity both reference it.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
handoffs:
  - label: Fix Story Structure
    agent: speckit.plan
    prompt: Subplot gaps found — revisit the plan to add missing beats
    send: false
  - label: Run Analyze
    agent: speckit.analyze
    prompt: Run a full structural alignment check including subplot integrity
    send: true
  - label: Run Continuity
    agent: speckit.continuity
    prompt: Run a full continuity check including subplot arc tracking
    send: true
  - label: Revise Scene
    agent: speckit.revise
    prompt: Revise the scene to serve the subplot arc
    send: false
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — display the subplot status dashboard (same as `status`)
- `add [character name]` — register a new B-story or C-story arc interactively (e.g. `add Mira`)
- `add [character name] --thread [B-story/C-story]` — skip the thread prompt
- `check` — audit all subplot arcs for beat gaps, absence streaks, and unresolved dramatic questions (read-only)
- `check [SP-NNN]` — scope the audit to a single subplot (e.g. `check SP-002`)
- `intersect` — rebuild the Convergence Map from current `plan.md` scene list and subplot beat scene IDs
- `resolve [SP-NNN]` — mark a subplot's dramatic question as resolved and record the resolution scene
- `status` — subplot dashboard: arc count, beat coverage, absence flags, convergence load overview

---

## Purpose

`speckit.subplot` manages `subplots.md` as the active authority for all B-story and C-story arcs. It bridges the subplot template — seeded by `speckit.plan` — with the ongoing drafting workflow, where new arcs often emerge mid-draft and existing arcs drift from their planned scene assignments.

**What each mode covers**:

| Mode | When to use | Writes files? |
|---|---|---|
| `add` | Any time a new B or C arc is established mid-draft | Yes — `subplots.md` only |
| `check` | Before `speckit.analyze`; after completing an act | No — read-only |
| `intersect` | After adding scenes to `plan.md` or shifting beat positions | Yes — `subplots.md` Convergence Map only |
| `resolve` | When a subplot's dramatic question is answered in draft | Yes — `subplots.md` only |
| `status` | Any time — overview of subplot arc health | No — read-only |

**Integration with other commands**:
- `speckit.plan` seeds `subplots.md` from `spec.md` B/C-story arcs at plan time.
- `speckit.analyze` checks beat completeness and arc absence streaks using this file.
- `speckit.continuity` tracks arc silence across drafted scenes and updates the Arc Absence Log.
- `speckit.implement` does not read `subplots.md` directly — but scene outlines reference subplot beats; use `speckit.subplot check` to confirm beat assignments before drafting an act.

**Screenplay-specific rules**:
- The B-story **carries the theme**. It must intersect the A-story at least once per act.
- The C-story provides **relief, escalation, or ironic parallel** — not a full character arc in short formats.
- In TV episodes: B-story resolves by the tag; C-story resolves by or before Act V.
- In feature films: both B and C arcs must resolve within or immediately after the Act III climax.

---

## Pre-Execution Checks

**Check for extension hooks**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_subplot` key.
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

---

## Step 1 — Setup and Mode Resolution

Run `{SCRIPT}` from repo root and parse `FEATURE_DIR`.

Locate `FEATURE_DIR/subplots.md`. If the file does not exist:
- For `add` mode: create it from `subplots-template.md`. Populate the header from `spec.md` (`[STORY_TITLE]`, `[FEATURE_DIR]`, today's date). Seed the Subplot Index from any B-story/C-story arcs found in `spec.md`. Emit: `✓ Created subplots.md from template. Proceeding to add first subplot.`
- For `check`, `intersect`, `resolve`, or `status`: abort with `✗ subplots.md not found. Run speckit.subplot add [character] to create it, or run speckit.plan to generate it from the screenplay brief.`

Parse `$ARGUMENTS` for mode, optional SP-NNN or character name, and optional flags. Resolve mode:
- `add …` → **Mode: Add**
- `check …` → **Mode: Check**
- `intersect` → **Mode: Intersect**
- `resolve …` → **Mode: Resolve**
- `status` or *(empty)* → **Mode: Status**

---

## Mode: Add

**Purpose**: Register a new B-story or C-story subplot arc in `subplots.md`.

### Add Step 1 — Determine story thread

If `--thread` was provided, use it. Otherwise display:

```
What story thread is this subplot?

  B-story  — A major secondary arc: this thread carries the theme and has
               significant scene-time. Must intersect A-story every act.
               Minimum 5 beats (feature) or 4 beats (TV episode) required.

  C-story  — A minor supporting thread: provides relief, escalation, or
               ironic parallel. Resolves quickly. Minimum 3 beats required.

Enter B-story or C-story:
```

### Add Step 2 — Gather arc fields

Ask in sequence (accept inline `--` flags):

1. **Character name(s)** — exact spelling matching `characters.md` entries
2. **Dramatic question** — one sentence: what this subplot arc asks and must answer
3. **Function** — select one:
   - `carries-theme` — B-story default; argues the A-story's theme from a second angle
   - `complicates` — creates direct obstacles for the A-story protagonist
   - `mirrors` — dramatizes the same theme from a different character's angle
   - `contrasts` — argues against the theme, providing a counter-voice
   - `relief` — C-story default; breaks tension, provides tonal variation
   - `escalation` — C-story that raises stakes or foreshadows A-story crisis
   - `ironic-parallel` — C-story that comments on A-story events through juxtaposition
4. **Thematic link** — which theme or motif from `themes.md` this arc carries (enter `none` if none)
5. **Resolution type** — `resolved` / `tragic` / `open`

### Add Step 3 — Assign beat positions

Load `plan.md` scene list. For each required beat, ask the author to select the scene ID where that beat falls, or enter `TBD`:

| Beat | B-story required | C-story required |
|---|---|---|
| Inciting incident | ✓ | ✓ |
| First complication | ✓ | optional |
| Midpoint / escalation | ✓ | ✓ |
| Crisis | ✓ | optional |
| Resolution | ✓ | ✓ |

Also assign at least one A-story intersection scene per act (required for B-story; recommended for C-story).

### Add Step 4 — Write to subplots.md

- Assign the next available `SP-NNN` ID (scan existing blocks for the highest N).
- Insert a new subplot block after the last existing `SP-NNN` block, using the template structure.
- Add a row to the Subplot Index table.
- Add a row to the Resolution Checklist.
- **Do not rebuild the Convergence Map automatically** — prompt: `Run speckit.subplot intersect to update the Convergence Map with the new subplot.`

### Add Step 5 — Report

```
✓ SP-NNN registered: [Character Name] — [Dramatic Question]

| Field           | Value                     |
|---|---|
| ID              | SP-NNN                    |
| Thread          | B-story / C-story         |
| Function        | [function]                |
| Beats mapped    | N / 5 (or 3)              |
| TBD beats       | [list or "none"]          |
| A-story crosses | [scene IDs or "TBD"]      |
```

---

## Mode: Check

**Purpose**: Audit all subplot arcs (or a single arc) for structural problems.

Load `plan.md` scene list and `subplots.md`. For each `SP-NNN` block in scope:

### Check A — Beat completeness

| Severity | Condition |
|---|---|
| CRITICAL | A required beat (inciting incident, midpoint, or resolution) has no scene ID assigned |
| WARNING | An optional beat (first complication, crisis) has no scene ID for a B-story arc |
| INFO | A beat scene ID is listed as `TBD` |

### Check B — Arc absence streaks

Cross-reference the Beat Sheet against `plan.md` act structure:
- Count consecutive acts with no subplot beat assigned
- One consecutive act absent → INFO
- Two consecutive acts absent → WARNING
- Three or more → CRITICAL (B-story only; C-story: two or more → CRITICAL)

### Check C — A-story intersection coverage

For B-story arcs: verify at least one intersection scene per act is declared.
- Missing intersection in one act → WARNING
- Missing intersection in two or more acts → CRITICAL

For C-story arcs: verify at least one intersection scene total.
- No intersections declared → WARNING

### Check D — Dramatic question resolution

- Is the subplot's Resolution beat assigned to a scene ID at or before the A-story climax? If not → WARNING.
- Is the Resolution row in the Checklist marked resolved? If post-draft and no → CRITICAL.

### Check E — Convergence load

Load the Convergence Map. Flag any scene with 3+ arcs active simultaneously → WARNING (high-load scene; review scene outline).

### Check Report

```
📋 Subplot Audit — [STORY_TITLE]

Total arcs: N  |  B-story: N  |  C-story: N

| SP-NNN | Thread | Severity | Issue |
|---|---|---|---|
| SP-001 | B-story | CRITICAL | Resolution beat has no scene ID |
| SP-002 | C-story | WARNING  | No A-story intersections declared |

Scenes with high convergence load (3+ arcs):
  - [SCENE_ID]: [list of arcs]
```

---

## Mode: Intersect

**Purpose**: Rebuild the Convergence Map section of `subplots.md` from the current scene list and beat assignments.

1. Load `plan.md ## Scene Outline`. Extract all scene IDs.
2. For each scene ID, scan all SP-NNN beat sheets and A-story intersection tables for that scene ID.
3. Build a Convergence Map table:

| Scene | Threads present | Convergence type |
|---|---|---|
| [SCENE_ID] | A + B | parallel action / direct collision / ironic contrast |

4. Replace the existing `### Convergence Map` section in `subplots.md` with the rebuilt table.
5. Report: `✓ Convergence Map rebuilt. [N] scenes with multiple active arcs.`

---

## Mode: Resolve

**Purpose**: Mark a subplot's dramatic question as answered and record which scene resolves it.

1. Load the specified `SP-NNN` block from `subplots.md`.
2. Ask: `Which scene ID contains the resolution beat for SP-NNN?`
3. Update the Resolution beat row in the Beat Sheet with the confirmed scene ID.
4. Mark the Resolution Checklist row: `resolved: yes`.
5. Set `Status` in the Subplot Index to `resolved`.
6. Report: `✓ SP-NNN resolved at [SCENE_ID].`

---

## Mode: Status

**Purpose**: Display a live dashboard of subplot arc health.

Load `subplots.md` and `plan.md`. Output:

```
📊 Subplot Dashboard — [STORY_TITLE]
Format: [feature / TV episode / etc.] | Act structure: [structure type]

| ID | Name | Thread | Status | Beat coverage | A-story crosses | Flags |
|---|---|---|---|---|---|---|
| SP-001 | [NAME] | B-story | active | 4/5 beats | Act I ✓ / Act II ✓ / Act III — | WARNING: missing Act III cross |
| SP-002 | [NAME] | C-story | resolved | 3/3 beats | 1 crossing | PASS |

High-load scenes (3+ arcs): [list or "none"]
Unresolved arcs: [N]
TBD beats remaining: [N]
```

If `subplots.md` does not exist: prompt the user to run `speckit.subplot add` or `speckit.plan`.
