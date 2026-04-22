---
description: Screenplay pacing analysis — emotional tension arc scoring, page count by act, scene length distribution, dialogue-to-action ratio, dead scenes, midpoint position, and act turn timing. Outputs a tension arc chart (Mermaid xychart) and a remediation task list.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
handoffs:
  - label: Revise Pacing Issues
    agent: speckit.revise
    prompt: Revise the scenes identified as pacing problems
    send: true
  - label: Run Polish Pass
    agent: speckit.polish
    prompt: Run a polish pass to tighten the identified slow scenes
    send: true
  - label: Fix Story Structure
    agent: speckit.plan
    prompt: The pacing audit exposed structural problems — revisit the plan
    send: false
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `--act [I/IIA/IIB/III]` — analyze pacing for a specific act only
- `--scene [SCENE_ID]` or `[SCENE_ID]–[SCENE_ID]` — analyze a single scene or range
- `--all` — full script pacing analysis
- `chart` — output only the tension arc chart (no remediation report)
- *(no argument)* — full script pacing analysis

## Purpose

`speckit.pacing` audits both the **physical arc** (page counts, act proportions, structural timing) and the **emotional arc** (tension level per scene) of drafted screenplay scenes. It is the post-draft complement to `speckit.analyze` (which checks structural coverage pre-draft).

**What it checks**:

| Check | What it catches |
|---|---|
| Act page proportions | Disproportionate acts vs. page targets in `plan.md` |
| Structural timing | Inciting incident, midpoint, act turns — are they landing at the right pages? |
| Tension score per scene | Scenes with no tension movement (plateau) |
| Act-boundary alignment | Tension must peak at Act II-B close and climax, not before |
| Sagging middle | Three or more consecutive scenes below baseline tension |
| Premature peak | Tension higher at Act I close than at midpoint |
| Scene-ending hooks | Does each scene end on tension ≥ its opening value? (off-balance ending rule) |
| Scene length distribution | Overlong and underweight scenes vs. dramatic function |
| Dead scenes | Scenes that advance nothing and can be cut |
| Dialogue-to-action ratio | Acts running too heavy in dialogue or too sparse |
| Consecutive same-type scenes | Interior/night/static runs creating pacing drag |

**Operating constraints**: STRICTLY READ-ONLY for source files. Only writes the chart output file. No prose modifications.

---

## Execution Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`.

Load:
- Required: `plan.md` (act structure, scene list, page targets), `tasks.md` (scene order and intent)
- Required: all `draft/*.fountain` files in scope — abort if no draft files exist
- **Large project optimization** (if `.specify/index/` exists and project has >40 drafted scenes): instead of loading all `.fountain` files simultaneously, query the index to retrieve tension-bearing passages per scene:
  ```
  python scripts/python/index.py query "conflict stakes tension threat revelation" --type draft --top 100
  ```
  Group returned chunks by `scene_id`, derive a tension score from each group, then fall back to full file loading for any scene where the index returns fewer than 2 chunks.
- Optional: `spec.md` (central dramatic question, emotional arc intent), `.specify/memory/constitution.md` (format, page_count_target, act_structure, dialogue_register)

### Step 2 — Score each scene (emotional tension)

For each drafted scene in scope, derive a **tension score (1–10)** by evaluating:

| Signal | Tension indicator |
|---|---|
| Conflict type | Physical > social > internal > expository (descending tension) |
| Stakes at scene end | New threat or revelation raised → +2; stakes resolved → −2 |
| Scene ending hook | Off-balance ending (unresolved want, turn, reversal) → +1; closed ending → −1 |
| Dialogue subtext | High-conflict subtext, characters wanting opposite things → +1; expository dialogue → −1 |
| Action line density | Short kinetic action blocks → +1; long reflective or static description → −1 |
| Character pressure | Character under maximum pressure for their arc state → +1 per escalation |

Floor: 1 (zero-tension transitional scene). Ceiling: 10 (climax / all-is-lost).

**Calibration against act structure** (from `plan.md`):

| Act position | Expected tension band |
|---|---|
| Act I (setup) | 3–5 rising to 6 at Act I close |
| Act II-A (rising stakes) | 5–7, midpoint at 7–8 |
| Act II-B (darkest / all-is-lost) | 7–9, closing at 9–10 |
| Act III (climax + resolution) | 10 at climax, falling to 3–4 at resolution |

Flag any scene whose score is outside its expected band by ≥2 points.

### Step 3 — Macro-pacing analysis (act-level page counts)

| Act | Target pages | Actual pages | Deviation | Status |
|---|---|---|---|---|
| Act I (setup) | [target from plan.md] | [actual] | [±N] | OK / SHORT / LONG |
| Act II-A | [target] | [actual] | [±N] | OK / SHORT / LONG |
| Act II-B | [target] | [actual] | [±N] | OK / SHORT / LONG |
| Act III | [target] | [actual] | [±N] | OK / SHORT / LONG |
| **Total** | [target] | [actual] | [±N] | **PASS / FAIL** |

For TV: use episode act structure from `constitution.md`. For stage plays: two acts + intermission.

**Key structural timing checks**:
- Inciting incident: should land by page ~10–12 (feature) or ~6 (30-min pilot). Compare actual position.
- End of Act I (point of no return): should be ~25% of total pages. Compare actual.
- Midpoint: should be ~50%. Compare actual.
- All Is Lost / Act II-B turn: should be ~75%. Compare actual.
- Climax onset: should be ~85–90%. Compare actual.

### Step 4 — Micro-pacing analysis (scene-level)

- **Scene length distribution**: scenes under 1 page (flag if dramatic function requires more); scenes over 4 pages (flag unless midpoint, climax, or declared major scene); the 5 longest scenes and whether length is justified.

- **Dead scene detection**: Flag any scene where no story thread (AS-1/2/3) is advanced, no new information is revealed, no character arc progress occurs, and the scene could be cut without affecting any other scene.

- **Dialogue-to-action ratio**: For each act, calculate ratio of dialogue blocks to action blocks. Flag acts >70% dialogue (likely slow) or <30% dialogue (may lack character development for dramatic scenes).

- **Consecutive same-type scenes**: Flag runs of 3+ consecutive scenes that are all: interior / night / dialogue-heavy / static location.

- **Scene-ending hook check**: For each scene, compare opening tension score to closing tension score. If closing < opening → **closing hook failure**.

### Step 5 — Detect problems

Apply these rules to the scored and timed sequence:

**CRITICAL**:
- Three or more consecutive scenes scored ≤4 outside Act I setup or post-climax resolution → **sagging middle**
- Tension at Act I close lower than Act I scene 3 → **structure inversion**
- Climax scene scored below 8 → **undersold climax**
- Last scene before Act II midpoint scored higher than midpoint scene → **premature peak**
- Any act deviating >15% from its page target → **act proportion failure**
- Any key structural beat (inciting incident, midpoint, all-is-lost) deviating >5% from its expected page position → **structural timing failure**

**WARNING**:
- Two consecutive scenes with identical tension score → **false plateau**
- Any scene ending on lower tension than it opened → **closing hook failure**
- After a scene scored ≤3 (breather), next scene still ≤3 → **failed recovery**
- Any scene whose score is outside its expected act band by 2+ points → **act misalignment**
- Dead scene detected → **dead scene**
- Consecutive same-type run detected → **pacing drag**

**INFO**:
- One scene with score ≤3 at a structurally appropriate moment → breather (acceptable)
- Scene-ending hooks present but weak → note for polish pass

### Step 6 — Generate tension arc chart

Write to `FEATURE_DIR/pacing-arc.md`:

````markdown
# Tension Arc: [STORY_TITLE]

<!-- Generated by speckit.pacing — [DATE] -->

```xychart-beta
title "Tension Arc — [STORY_TITLE]"
x-axis ["S1", "S2", "S3", ...]
y-axis "Tension (1–10)" 1 --> 10
line [score1, score2, score3, ...]
```

| Scene ID | Scene Name | Score | Act | Flag |
|---|---|---|---|---|
| F1.101 | ... | N | Act I | ✓ / ⚠️ / ❌ |
````

If a scene range was scoped in `$ARGUMENTS`, output only that range. Add note: `Partial view — full arc requires all scenes.`

### Step 7 — Remediation table

For each CRITICAL and WARNING item, generate a concrete fix:

| Problem | Suggested fix |
|---|---|
| Sagging middle | Introduce a subplot complication or revelation in the flattest scene; consider speckit.revise |
| Premature peak | Move the high-tension scene later, or reduce its stakes to a WARNING level |
| Closing hook failure | Add an unanswered question, a new threat, or a visual turn in the scene's final beat |
| False plateau | Insert a micro-tension beat (discovery, ticking clock) between the two flat scenes |
| Act misalignment | Flag for `speckit.plan` review — the scene may be in the wrong act position |
| Undersold climax | Flag for `speckit.revise` — needs higher-stakes action lines and shorter sentence rhythm |
| Act proportion failure | Compress or expand the over/under act; identify scenes for cutting or expansion |
| Structural timing failure | Identify which beat is displaced and flag for `speckit.plan` restructuring |
| Dead scene | Cut or merge with adjacent scene; flag for author confirmation |
| Pacing drag | Break the consecutive run with an exterior, day, or action-driven scene |

### Step 8 — Report

```
📈 Pacing Audit — [STORY_TITLE]
Scenes analyzed: N  |  Act coverage: [Acts listed]
Chart: FEATURE_DIR/pacing-arc.md

Physical arc summary:
  Total pages (target / actual): N / N  [PASS / FAIL]
  Inciting incident position:    page N  (~N%)  [OK / ⚠️]
  Midpoint position:             page N  (~N%)  [OK / ⚠️]
  All Is Lost position:          page N  (~N%)  [OK / ⚠️]
  Climax onset position:         page N  (~N%)  [OK / ⚠️]

Emotional arc summary:
  Baseline (Act I avg):       N.N
  Peak (highest score):       N — [Scene ID]
  Valley (lowest score):      N — [Scene ID]
  Climax scene score:         N

Issues found: N CRITICAL · N WARNING · N INFO

CRITICAL
  ❌ [Scene range] — [problem name]: [one-line description]

WARNING
  ⚠️ [Scene ID] — [problem name]: [one-line description]

INFO
  ℹ️ [Scene ID] — [note]

Recommended next steps:
  1. [Highest priority remediation]
  2. [Second priority]
```

If no issues found:
```
✅ Pacing audit passed — physical and emotional arcs are structurally sound.
Chart saved to FEATURE_DIR/pacing-arc.md
```
