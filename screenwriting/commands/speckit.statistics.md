---
description: Script statistics — page count breakdown by act/scene/character; dialogue line counts; estimated screen time; action line voice signals (passive constructions, adverbs, filter language, weak verbs); dialogue/action balance with genre target bands; and export-ready metadata. Read-only.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Polish Script
    agent: speckit.polish
    prompt: Run the final line-edit pass to reduce adverb density, fix passive constructions, and tighten action lines
    send: false
  - label: Revise Scene
    agent: speckit.revise
    prompt: Revise this scene based on the statistics report findings
    send: false
  - label: Run Pacing Audit
    agent: speckit.pacing
    prompt: Run a pacing audit to check the tension arc and structural timing
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- *(no argument)* — full statistics report across all drafted scenes
- `[SCENE_ID]` — scope to a single scene (e.g. `F2.201`)
- `[SCENE_ID]–[SCENE_ID]` — scope to a scene range (e.g. `F1.101–F1.103`)
- `--act [I/IIA/IIB/III]` — scope to one act
- `--character [NAME]` — dialogue statistics for a specific character only
- `voice` — output only the action line voice signals report (Section B)
- `dialogue` — output only the dialogue balance report (Section C)
- `--export` — format statistics as metadata for `agent-file.md`

---

## Purpose

`speckit.statistics` produces a quantitative script health report. It answers: *how is this screenplay actually constructed?* — not whether the narrative arc is sound (that is `speckit.pacing`) or whether it complies with the story bible (that is `speckit.continuity`), but whether the draft reads well according to measurable craft signals.

**What it measures**:
- Section A: Production metrics (page counts, scene breakdown, character utilization, screen time)
- Section B: Action line voice signals (passive constructions, adverbs, filter language, weak verbs)
- Section C: Dialogue/action balance with genre target bands

**What it is NOT**:
- It does not fix anything — use `speckit.polish` or `speckit.revise`
- It does not check scene structure — use `speckit.checklist`
- It does not check tension arc — use `speckit.pacing`
- It does not check story bible compliance — use `speckit.continuity`

**Operating constraint**: STRICTLY READ-ONLY. No files are modified.

---

## Metrics Reference

### Section A — Production Metrics

Collected per scene from `.fountain` files:
- Total pages (`actual_pages` from header if present; else estimate: 1 page ≈ 55 Fountain lines)
- Slug line count (= scene count within file)
- Dialogue blocks, action blocks, parentheticals
- Speaking characters (from character cues)

### Section B — Action Line Voice Signals

> **Language gate**: Filter word detection is calibrated for English. If `constitution.md` language is not `en`, omit filter word counts and display: `ℹ️ Filter word detection is English-only — omitted. Other voice signal metrics are still reported.`

| Signal | Definition | Target |
|---|---|---|
| Passive constructions % | Passive verb forms (`was found`, `had been placed`, `is seen`) as % of action line sentences | ≤10%; flag if >20% |
| Adverb density | Adverbs ending in `-ly` per 1,000 action line words | ≤5 per 1k; flag if >10 |
| Camera-filter language | Instances of `we see`, `we hear`, `we watch`, `appears to`, `seems to` per scene | Flag if >2 per scene |
| Weak/static verbs % | `is`, `are`, `has`, `begins to`, `starts to` as % of action line verbs | ≤15%; flag if >25% |

**Action line voice verdict**: LEAN / MODERATE / SLUGGISH based on combined signals.

### Section C — Dialogue/Action Balance

Classify every block as **Dialogue** (character cue + lines + parentheticals) or **Action** (action lines, slug lines, transitions).

Report: Dialogue % / Action % by word count and by block count per act.

**Genre dialogue target bands** (from `constitution.md` genre field if present, else defaults):

| Genre | Dialogue target |
|---|---|
| Drama / prestige | 45–65% |
| Thriller / action | 25–45% |
| Comedy / sitcom | 55–70% |
| Horror | 30–50% |
| Sci-fi / fantasy | 30–55% |
| Pilot / TV | 45–65% |

Flag: any scene with >500 consecutive action line words and zero dialogue, where `tasks.md` marks the scene as a confrontation or negotiation. Flag: any scene with >500 consecutive dialogue words and zero action lines, where `tasks.md` marks the scene as a physical sequence.

---

## Execution Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`.

Load:
- Required: `.fountain` files in `FEATURE_DIR/draft/` matching the scope from `$ARGUMENTS`. Abort if none exist.
- Optional: `constitution.md` — read `genre`, `format`, `page_count_target`, `act_structure`, and any Author Rule Overrides table. Overrides suppress corresponding flags.
- Optional: `tasks.md` — used to cross-reference scene intent for dialogue/action mismatch detection.

**Author Rule Overrides**: before flagging any signal, check `constitution.md` for documented intentional choices:
- If an override documents intentional passive construction (e.g. bureaucratic tone for a specific character or environment), suppress that signal and note: `Passive constructions: suppressed by Author Rule Override [reason]`.
- If high adverb use is documented as deliberate for a specific scene type, suppress adverb density flags for those scenes.

### Step 2 — Compute metrics per scene

For each scene in scope, compute all metrics in Sections A, B, and C.

### Step 3 — Aggregate across scope

- Average and range for each metric across all scenes in scope
- Highest/lowest performing scenes per metric
- Scene with most passive constructions
- Scene with highest adverb density
- Scene with highest camera-filter language count

### Step 4 — Assign verdicts

For each scene:
- **Action line voice verdict**: LEAN / MODERATE / SLUGGISH
- **Dialogue balance verdict**: BALANCED / DIALOGUE-HEAVY / ACTION-HEAVY

### Step 5 — Export mode (`--export` flag)

Format the page count statistics and character dialogue statistics as a metadata block for `agent-file.md`. Output as a markdown table ready to paste into `agent-file.md ## Progress Summary`.

### Step 6 — Report

```
📊 Script Statistics — [STORY_TITLE]
Scope: [scene range or "All scenes"]  |  Scenes analyzed: N
Genre: [genre]  |  Format: [format]

═══════════════════════════════════════════════
 SECTION A — PRODUCTION METRICS
═══════════════════════════════════════════════

Page Count Summary
  Total pages drafted   : N
  Target page count     : N (from constitution.md)
  Deviation             : ±N pages
  Estimated screen time : ~N minutes (1 page ≈ 1 minute)

Page Count by Act
  Act I     : N pages  (N%  target ~25%)  [OK / ⚠️ SHORT / ⚠️ LONG]
  Act II-A  : N pages  (N%  target ~25%)  [OK / ⚠️ SHORT / ⚠️ LONG]
  Act II-B  : N pages  (N%  target ~25%)  [OK / ⚠️ SHORT / ⚠️ LONG]
  Act III   : N pages  (N%  target ~25%)  [OK / ⚠️ SHORT / ⚠️ LONG]

Scene Statistics
  Scene ID  | Name      | Act    | Pages | Dialogue | Action | Characters
  --------- | --------- | ------ | ----- | -------- | ------ | ----------
  F1.101    | [Name]    | Act I  | N     | N        | N      | N

  Longest scene : [SCENE_ID] — N pages
  Shortest scene: [SCENE_ID] — N pages
  Average length: N pages

Character Dialogue Statistics  (sorted by line count)
  Character   | Lines | Scenes | % of dialogue
  ----------- | ----- | ------ | -------------
  [CHARACTER] | N     | N      | N%

  Leading by lines: [CHARACTER]
  Most scenes:      [CHARACTER]

═══════════════════════════════════════════════
 SECTION B — ACTION LINE VOICE SIGNALS
═══════════════════════════════════════════════

Scene       | Passive% | Adverbs/1k | Filter/scene | Weak V% | Verdict
----------- | -------- | ---------- | ------------ | ------- | -------
F1.101      |  8%      |  4.2       |  0           |  11%    | LEAN
F2.201      |  23%     |  12.1      |  3           |  28%    | SLUGGISH ❌

Most passive:        [SCENE_ID] at N%
Highest adverbs:     [SCENE_ID] at N per 1k
Most filter language:[SCENE_ID] at N instances

═══════════════════════════════════════════════
 SECTION C — DIALOGUE/ACTION BALANCE
═══════════════════════════════════════════════

Act      | Dialogue% | Action% | Ratio  | Verdict
-------- | --------- | ------- | ------ | -------
Act I    |  N%       |  N%     | N:N    | BALANCED
Act II-A |  N%       |  N%     | N:N    | DIALOGUE-HEAVY ⚠️

Genre target band ([genre]): N%–N% dialogue
Scope average dialogue:      N%

═══════════════════════════════════════════════
 FLAGS
═══════════════════════════════════════════════

CRITICAL
  ❌ [Scene ID] — [signal]: [one-line description]

WARNING
  ⚠️ [Scene ID] — [signal]: [one-line description]

INFO
  ℹ️ [Scene ID] — [note]

═══════════════════════════════════════════════
 RECOMMENDED NEXT STEPS
═══════════════════════════════════════════════
  1. [Highest-priority action — e.g. "F2.201: run speckit.polish — passive constructions and adverb density both flagged"]
  2. [Second priority]
  3. [Third priority]
```

If no issues found:
```
✅ Statistics report: all scenes within target bands.
No voice signal or dialogue balance flags.
```

---

## Relationship with `speckit.polish`

`speckit.statistics` and `speckit.polish` share some surface signals (adverb density, passive constructions, weak verbs). The distinction:

- `speckit.statistics` **measures and reports** — tells you *how much* and *where*
- `speckit.polish` **finds and fixes** — operates on the same signals but rewrites action lines

Run `speckit.statistics` first to understand the scope, then hand off to `speckit.polish` for the targeted scene. If a scene's voice verdict is LEAN across all signals, it can skip the polish pass.
