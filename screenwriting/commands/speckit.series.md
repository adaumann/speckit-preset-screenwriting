---
description: Series bible management — init the TV series bible before Episode 1, audit cross-episode continuity across all drafted episodes/seasons, sync the series bible after an episode is completed, and display a series-wide status dashboard. Operates on series/series-bible.md as the single authority for cross-episode canon.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Plan Next Episode
    agent: speckit.plan
    prompt: Plan the next episode in this series
    send: true
  - label: Update Story Bible
    agent: speckit.constitution
    prompt: Update the story bible for the next episode incorporating series context
    send: true
  - label: Analyze Series Structure
    agent: speckit.analyze
    prompt: Analyze the series structure for alignment and consistency
    send: true
  - label: Run Episode Continuity
    agent: speckit.continuity
    prompt: Run a full continuity check on the current episode's drafts
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — display the series status dashboard (same as `status`)
- `init` — scaffold `series/series-bible.md` as a new series founding document
- `audit` — run a full cross-episode continuity check across all episodes (read-only)
- `audit [SxEy-SxEz]` — audit only a specific episode range (e.g. `audit S1E1-S1E6`)
- `update [EPISODE_ID]` — sync `series/series-bible.md` after an episode is completed (e.g. `update S1E3`)
- `add-episode [EPISODE_ID]` — register a new episode row in the Season Arc Map
- `update-episode [EPISODE_ID]` — update an episode's status in the Season Arc Map
- `status` — display the series-wide dashboard

---

## Purpose

`speckit.series` is the lifetime management command for a multi-episode TV series. It operates exclusively on `series/series-bible.md` as the series-level authority document.

**What each mode covers**:

| Mode | When to use | Writes files? |
|---|---|---|
| `init` | Before planning Episode 1 — found the series | Yes (creates `series/series-bible.md`) |
| `audit` | Before planning a new episode, or at any time | No — strictly read-only |
| `update [EPISODE_ID]` | After an episode's draft is finalized | Yes (series-bible.md + character Arc State tables) |
| `add-episode [EPISODE_ID]` | When adding a new episode to the Season Arc Map | Yes (series-bible.md only) |
| `update-episode [EPISODE_ID]` | To update episode status in the Season Arc Map | Yes (series-bible.md only) |
| `status` | Any time — live series-wide overview | No — strictly read-only |

**Scope boundaries**:
- `speckit.series` does **not** check prose quality, character voice, or scene-level continuity within a single episode — that is `speckit.continuity`.
- `speckit.series` does **not** check pre-draft spec/plan alignment within a single episode — that is `speckit.analyze`.
- `audit` and `status` are strictly read-only. No files are modified.
- `update` writes only to `series/series-bible.md` and to character `## Series Arc State` tables in `characters/[name].md` files of the target episode. Nothing else.

---

## Pre-Execution Checks

**Check for extension hooks**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_series` key.
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

---

## Step 1 — Setup and Mode Resolution

Run `{SCRIPT}` from repo root. Parse the workspace root path.

Resolve the **run mode** from `$ARGUMENTS`:
- `init` → go to **Mode: Init**
- `audit` or `audit [range]` → go to **Mode: Audit**
- `update [EPISODE_ID]` → go to **Mode: Update**
- `add-episode [EPISODE_ID]` → go to **Mode: Add Episode**
- `update-episode [EPISODE_ID]` → go to **Mode: Update Episode**
- `status` or *(empty)* → go to **Mode: Status**

In all modes except `init`: locate `series/series-bible.md`. If not found, abort with:
```
✗ series/series-bible.md not found.
  Run `speckit.series init` to create it, or run `speckit.plan` on the first
  non-standalone episode — it will create the skeleton automatically.
```

Locate all episode directories by scanning `specs/` for subdirectories. Build the **Episode Directory Map**: `{ episode_id → directory_path }`.

---

## Mode: Init

**Purpose**: Create `series/series-bible.md` as a creative founding document before any individual episode is planned.

### Init Step 1 — Pre-flight check

If `series/series-bible.md` already exists, abort with:
```
✗ series/series-bible.md already exists. To update series parameters, edit it directly.
  To sync after completing an episode, use: speckit.series update [EPISODE_ID]
```

### Init Step 2 — Gather series parameters

Ask the following questions. For each, accept a value from `$ARGUMENTS` if present; otherwise ask interactively:

1. **Series title** — the published series name
2. **Format** — episode length and type (e.g. "60-min drama", "30-min comedy", "limited series 6 eps")
3. **Platform target** — intended network/streamer (e.g. "Netflix", "HBO", "broadcast network")
4. **Total episode / season count** — or "open series" if undetermined
5. **Series logline** — one sentence; hook + stakes
6. **Series premise** — the repeating dramatic engine (what generates a new story every episode)
7. **Overarching dramatic question** — the series-level spine not answered until the finale
8. **Overarching theme** — stated as a question
9. **Series tone** — and comparable titles
10. **Series POV strategy** — how POV is handled across episodes
11. **Series ending contract** — what the finale MUST deliver (not what happens — what it must feel like or resolve)

### Init Step 3 — Scaffold the series bible

Generate `series/series-bible.md` from `series-bible-template.md`. Populate all gathered answers into their corresponding fields. Leave per-episode fields (Season Arc Map rows beyond Episode 1, Character State Registry, Unresolved Series Threads) as template placeholders — they will be populated by `speckit.plan` and `speckit.series update`.

Create the `series/` directory if it does not exist.

If `constitution.md` and `spec.md` exist, pre-fill: series title, logline, premise, tone, and comparables from them where available.

Register the first episode in the Season Arc Map if `spec.md` exists.

Confirm:
```
✓ Created: series/series-bible.md
  Series     : [SERIES_TITLE]
  Format     : [FORMAT]
  Episodes   : [count or open]
  Next step  : Run `speckit.specify` to create the story brief for Episode 1.
```

**Handoff — init mode only**: Display the full Episode 1 sequence:
```
Next steps for Episode 1 (in order):

  Step 1: speckit.constitution
    Set the story bible — style mode, format, act structure, tone.
    series/series-bible.md is now present: genre, audience, POV strategy, and tense
    will be pre-filled from it. You will only be asked to confirm or override.
    speckit.plan reads constitution.md as a required input; run this before plan.

  Step 2: speckit.specify
    Create the story brief for Episode 1.
    Series title and position will be pre-filled from series/series-bible.md.
    The story brief is shaped by the craft rules established in Step 1.

  Step 3: speckit.plan
    Build the structure plan (beat sheet, scene outline, supporting docs).
    Verifies series/series-bible.md and adds Episode 1 to the Season Arc Map.
```

---

## Mode: Audit

**Purpose**: Cross-episode continuity check across all episodes (or a scoped range).

**This mode is strictly read-only. No files are modified.**

### Audit Step 1 — Scope resolution

If `$ARGUMENTS` contains a range (e.g. `audit S1E1-S1E6`): restrict analysis to that range. Confirm scope:
```
Auditing series: [SERIES_TITLE]
Scope          : [EPISODE_RANGE] ([count] episodes)
```

If no range: audit all episodes present in the Episode Directory Map.

### Audit Step 2 — Load all episode assets

For each episode in scope, load the following if they exist (skip silently if absent, note in report):

- `spec.md` — story brief, series position, character arcs
- `plan.md` — structure, open threads
- `.specify/memory/constitution.md` — story bible, Series Context section
- `characters/` — all character profiles; specifically `## Series Arc State` tables
- `tasks.md` — for thread pay-off verification

Flag any episode in scope that is missing `spec.md` as `INCOMPLETE` — analysis for that episode will be partial.

### Audit Step 3 — Run cross-episode checks

**A. Character State Chain Validation**

For every character appearing in two or more episodes in scope:

1. Read each episode's `## Series Arc State` row for that character.
2. Walking chronologically: the closing state after Episode N must match the opening state implied by Episode N+1's character profile and spec arcs.
3. Any mismatch → **CRITICAL**: `CHN-NNN: [CharacterName] state mismatch between [EpN] close and [EpN+1] open — [field]: expected "[value]", found "[value]"`.
4. Any character whose `## Series Arc State` table is missing a row for an episode where they appear as a major arc → **WARNING**: `CHN-NNN: [CharacterName] Series Arc State not logged for [EPISODE_ID]`.

**B. World Canon Consistency**

For every `WR-NNN` row in `## World Rules / Canon`:

1. For each episode in scope that has drafts: check whether any drafted scene contradicts the rule.
   - If no drafts: check whether `spec.md` or `plan.md` implies a violation.
2. Any contradiction → **CRITICAL**: `WRC-NNN: WR-[ID] violated in [EPISODE_ID], [scene_id] — [detail]`.
3. Any `WR-NNN` row with no `Established in` value → **WARNING**: `WRC-NNN: WR-[ID] has no source — cannot verify establishment`.

**C. Continuity Constraint Chain**

For every `STC-NNN` row in `## Series Continuity Constraints` whose `Must hold from` value falls within the audit scope:

1. For each episode in scope at or after `Must hold from`: check drafted scenes, spec arcs, and plan decisions for violations.
2. Any violation → **CRITICAL**: `STC-NNN: constraint violated in [EPISODE_ID] — [detail]`.

**D. Unresolved Series Threads**

For every `ST-NNN` row in `## Unresolved Series Threads` with `Status: OPEN`:

1. Check whether the `Planned pay-off` episode is within scope AND has drafts.
2. If the pay-off episode is drafted but contains no scene delivering the thread's resolution → **WARNING**: `STR-NNN: ST-[ID] pay-off planned for [EPISODE_ID] but not found in any drafted scene — verify or update Planned pay-off`.
3. If `Planned pay-off` is empty → **WARNING**: `STR-NNN: ST-[ID] has no planned pay-off assigned`.

**E. Known Contradictions**

For every `SX-NNN` row in `## Known Contradictions` with `Status: OPEN` whose `Episodes affected` includes any episode in scope:
→ **CRITICAL**: `SXC-NNN: Known contradiction SX-[ID] is OPEN — [conflict description] — resolve before drafting affected episodes`.

**F. Series Arc Pacing**

Load `## Per-Episode Arc Contribution`. For each episode row:

1. If both `Partial question answered` and `New question opened` are empty for any episode with `Status: in-progress` or later → **WARNING**: `ARC-NNN: [EPISODE_ID] has no declared arc contribution — update series-bible.md`.
2. If any episode except the planned finale has `New question opened` empty → **WARNING**: `ARC-NNN: [EPISODE_ID] closes questions but opens none — risk of series arc deflating prematurely`.
3. If the `## Series Ending Contract` field is empty or unpopulated → **WARNING**: `ARC-NNN: Series ending contract not written — viewer promise is undefined`.

**G. Named Entity Registry Staleness**

For every row in `## Named Entity Registry`:

1. Determine the most recently drafted episode for that entity's active range.
2. If `Last updated in` is earlier than the most recently drafted episode where that entity appears → **WARNING**: `NER-NNN: [EntityName] last updated in [EpN] but appears in later drafted episodes — verify canonical status is current`.

### Audit Step 4 — Output report

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SERIES AUDIT REPORT
  Series  : [SERIES_TITLE]
  Scope   : [EPISODE_RANGE] ([count] episodes audited)
  Date    : [YYYY-MM-DD]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### Episode Coverage
| Episode  | Dir              | spec.md | drafts    | constitution | Series Arc State tables |
|----------|------------------|---------|-----------|--------------|-------------------------|
| S1E1     | specs/s1e1-…/    | ✓       | N scenes  | ✓            | 2 characters logged     |
…

### CRITICAL Issues
- [Code]: [description] — [suggested action]
…

### WARNINGS
- [Code]: [description] — [suggested action]
…

### PASS
- [dimension]: no issues

### Summary
CRITICAL: N | WARNINGS: N | PASS: N | Existing drafts (not analyzed): N | Episodes audited: N
Recommended action: [proceed to plan next episode / resolve SX-NNN contradictions / update series-bible.md]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Mode: Update

**Purpose**: Sync `series/series-bible.md` after an episode's draft is finalized. Captures closing states, new canon, new threads.

**Writes to**: `series/series-bible.md` and `characters/[name].md ## Series Arc State` tables in the target episode only.

### Update Step 1 — Identify target episode

Parse `EPISODE_ID` from `$ARGUMENTS`. Locate the episode directory from the Episode Directory Map. If not found, abort with:
```
✗ No directory found for [EPISODE_ID] in specs/.
```

Load the episode's `spec.md`, `plan.md`, `characters/` profiles, and `## Unresolved Series Threads` from `series/series-bible.md`.

Confirm:
```
Syncing series bible after [EPISODE_ID]: [EPISODE_TITLE]
Directory: [path]
```

### Update Step 2 — Character State Registry sync

For each character with a `## Series Arc State` table in `characters/[name].md`:

1. Read the `After [EPISODE_ID]` row. If it does not exist or contains `[NEEDS CLARIFICATION]` values, prompt:
   > "[CharacterName] — [EPISODE_ID] closing state is incomplete. Please provide:
   > - Relationship status:
   > - Physical state:
   > - Knowledge state:
   > - Arc position:
   > - Emotional state:
   > - Notes:"
   Write values back to the `After [EPISODE_ID]` row in `characters/[name].md`.

2. Copy the completed row into the corresponding character block in `series/series-bible.md ## Character State Registry`. Create the character block if it does not exist.

### Update Step 3 — Capture new world canon

Prompt:
> "What world rules or series facts were definitively established in [EPISODE_ID] that all future episodes must honor?
> Enter each as a rule statement, one per line. Press Enter twice to finish.
> (Leave blank to skip)"

For each rule: add a new `WR-NNN` row to `## World Rules / Canon` (auto-increment from highest existing WR number + 1). Set `Established in` to `[EPISODE_ID]`.

### Update Step 4 — Capture new continuity constraints

Prompt:
> "What character knowledge disclosures, relationship changes, or world-state facts were established in [EPISODE_ID]
> that future episodes must not contradict?
> One per line. Press Enter twice to finish.
> (Leave blank to skip)"

For each constraint: add a new `STC-NNN` row (auto-increment from highest existing STC + 1). Set `Established at` to `[EPISODE_ID]` and `Must hold from` to next episode onward.

### Update Step 5 — New series threads

Load `plan.md ## Open Narrative Threads` from the target episode. For each thread:

1. Check whether it already exists in `## Unresolved Series Threads`.
2. If new: prompt — "Is '[thread description]' a series-level thread that future episodes must pay off? (y/n)".
   - If yes: add as a new `ST-NNN` row (auto-increment). Set `Introduced in` to `[EPISODE_ID]`. Set `Planned pay-off` to the stated episode, or `[TBD]` if unknown.
3. If already listed: verify `Status` is still `OPEN`; if resolved in this episode, ask to confirm and mark `RESOLVED`.

### Update Step 6 — Close resolved threads

List all `OPEN` `ST-NNN` rows whose `Planned pay-off` is `[EPISODE_ID]`. For each, ask:
> "Thread ST-[ID]: '[description]' was planned to pay off in [EPISODE_ID]. Was it resolved? (y / n / partial)"

- `y` → set Status to `RESOLVED`
- `partial` → keep `OPEN`, update Notes
- `n` → keep `OPEN`, prompt to update `Planned pay-off` to a later episode

### Update Step 7 — Update Season Arc Map

Update the target episode's row in `## Season Arc Map`:
- Set `Status` to `drafted` (unless the author specifies `released`)
- Prompt for `A-story beat` and `B-story beat` if empty
- Prompt for `Key character state changes` if empty

### Update Step 8 — Update Per-Episode Arc Contribution

If `## Per-Episode Arc Contribution` is missing the `[EPISODE_ID]` row or has it empty, prompt:
> "[EPISODE_ID] arc contribution:
> - Partial question answered:
> - New question opened:"

Fill the values.

### Update Step 9 — Confirm and report

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SERIES BIBLE UPDATED — [EPISODE_ID]: [EPISODE_TITLE]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Character State Registry      : [N] characters updated
  New world canon (WR-NNN)      : [N] rules added
  New constraints (STC-NNN)     : [N] constraints added
  New series threads (ST-NNN)   : [N] threads added
  Resolved threads               : [N] marked RESOLVED
  Season Arc Map                 : [EPISODE_ID] status → [drafted/released]

  ⚠️  Review new WR / STC rows in series/series-bible.md before planning the next episode.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Handoff — update mode only**: Display the following next-steps in order. The audit step is mandatory before planning the next episode:

```
Recommended next steps for the next episode:

  Step 1 (mandatory): speckit.series audit
    Run a full cross-episode continuity audit before writing the next brief.
    This ensures character states, world canon, and unresolved threads from
    [EPISODE_ID] are correct before they become constraints on the next episode.
    Fix any CRITICAL issues in series/series-bible.md first.

  Step 2: speckit.constitution
    Set the story bible for the next episode, incorporating series context.
    Genre, format, POV strategy, and tense will be pre-filled from
    series/series-bible.md — confirm or override per episode as needed.
    speckit.plan reads constitution.md as a required input; run this before plan.

  Step 3: speckit.specify
    Create the story brief for the next episode.
    Series title, position, and opening character states will be
    pre-filled automatically from series/series-bible.md.
    The brief is shaped by the craft rules established in Step 2.

  Step 4: speckit.plan
    Build the structure plan. speckit.plan will verify the series bible
    and add the next episode to the Season Arc Map automatically.
```

---

## Mode: Add Episode

**Purpose**: Register a new episode row in the Season Arc Map without running a full sync.

- Add a new row to the `## Season Arc Map` table for `[EPISODE_ID]`
- Pre-fill episode number and position from `specs/<episode-dir>/spec.md` if it exists
- Prompt for: episode title, story arc summary, A-story beat, B-story beat, key character state changes
- Confirm: `✓ [EPISODE_ID] added to Season Arc Map`

---

## Mode: Update Episode

**Purpose**: Update a single episode's status in the Season Arc Map.

- Find the episode row in `## Season Arc Map`
- Update `Status` to: `drafted` / `revised` / `polished` / `released`
- Offer to sync character closing states from the episode's `characters.md` to the series bible Character State Registry (calls Update Step 2 only)
- Confirm: `✓ [EPISODE_ID] status updated to [STATUS]`

---

## Mode: Status

**Purpose**: Series-wide dashboard. Read-only.

Display:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SERIES STATUS: [SERIES_TITLE]
  Format: [FORMAT] | Platform: [PLATFORM] | [Total episodes planned / open series]
  Overarching question: [first 80 chars]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

### Episodes
| ID    | Title       | Status      | Scene count | Arc closed | Threads opened |
|-------|-------------|-------------|-------------|------------|----------------|
| S1E1  | [TITLE]     | polished    | 12          | [arc]      | 2 threads      |
| S1E2  | [TITLE]     | in-progress | 8           | —          | —              |
| S1E3  | [TITLE]     | planned     | —           | —          | —              |

### Open Series Threads
| ID     | Description                   | Introduced | Pay-off  |
|--------|-------------------------------|------------|----------|
| ST-001 | [description]                 | S1E1       | S1E6     |
…

### World Rules / Canon
Total WR-NNN rules registered: N
Last updated: [EPISODE_ID]

### Known Contradictions
Open SX-NNN items: N
[List open items if any]

### Character State Registry
[N] characters tracked | Last synced: [EPISODE_ID]
```

---

## Post-Execution Hooks

**Check for extension hooks (after series command)**:
- Look for `hooks.after_series` in `.specify/extensions.yml`. Process as standard hook block. Skip silently if absent.

**Search index update** (skip in `audit` and `status` modes):
```
python scripts/python/index.py update
```
Re-indexes `series/series-bible.md` so subsequent `speckit.continuity` and `speckit.analyze` queries reflect the latest series canon.

