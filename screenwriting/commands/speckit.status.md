---
description: Project dashboard — scan all drafted scenes, tasks, and checklists to produce a page-count table, status breakdown, and phase completion summary. Run at any time during the draft.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Continue Drafting
    agent: speckit.implement
    prompt: Continue drafting the next scene in phase order
    send: true
  - label: Run Continuity Check
    agent: speckit.continuity
    prompt: Run a full continuity check on all drafted scenes
    send: true
  - label: Run Polish Pass
    agent: speckit.polish
    prompt: Run a final line-edit polish pass on a scene
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `--brief` — one-line summary: total pages, task completion %, current phase
- `--act [I/IIA/IIB/III]` — status for one act only
- *(no argument)* — full project dashboard

## Purpose

`speckit.status` gives a live snapshot of the screenplay without modifying any files. Safe to run at any time. It reads headers from `.fountain` draft files and cross-references `tasks.md` and `checklists/` to surface:

- What has been drafted, what is still missing
- Where the screenplay sits in the workflow (story bible / outlining / drafting / revising / polishing)
- Page count actuals vs. estimates
- Outstanding quality gates

---

## Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`.

### Step 2 — Collect scene data from `FEATURE_DIR/draft/*.fountain`

- For each `.fountain` file, parse the header comment block
- Prefer the highest-numbered `_vN.fountain` version when multiple exist (same stem)
- Extract per scene: `scene_id`, `scene_name`, `act_phase`, `status`, `estimated_pages`, `actual_pages`, `drafted` date
- If `draft/` is empty or absent, skip scene table and note "No scenes drafted yet"

### Step 3 — Collect task data from `FEATURE_DIR/tasks.md`

- Count total tasks vs. completed (`- [x]`) tasks
- Identify the next unchecked task (scene ID + name)

### Step 4 — Collect checklist data from `FEATURE_DIR/checklists/` (if it exists)

- For each checklist file: count total items, completed items, pass/fail status

### Step 5 — Infer workflow stage

Derive the current stage from the collected data:

| Stage | Condition | Icon |
|---|---|---|
| Pre-draft planning | No scenes drafted yet | 📋 |
| Active drafting | At least one scene in `draft` or `in-draft`; not all drafted | ✍️ |
| Revision / checking | All scenes drafted; some still in `draft` or `revised` | 🔁 |
| Polishing | All scenes `checked` or `polished`; some not yet `polished` | ✨ |
| Ready to export | All scenes `polished` | 📦 |

**Status emoji legend** (used in scene table and summary):
- 🟡 `outline` / `in-draft`
- 🔵 `draft` / `revised`
- 🟢 `checked` / `polished`

### Step 6 — Build the status report

#### Screenplay Summary

```
| Metric                   | Value                     |
|---|---|
| Total scenes (plan)      | N                         |
| Scenes drafted           | N  (N%)                   |
| Scenes polished          | N  (N%)                   |
| Total pages (actual)     | ~N                        |
| Total pages (estimated)  | ~N                        |
| Estimated screen time    | ~N minutes                |
| Tasks complete           | N / N  (N%)               |
| Checklist gates PASS     | N / N                     |
| Next action              | [SCENE_ID] — [SceneName]  |
| Workflow stage           | [icon + stage name]       |
```

#### Scene Progress Table

| Scene ID | Scene Name | Act | Est. | Act. | Status | Draft |
|---|---|---|---|---|---|---|
| F1.101 | [Name] | Act I | N | N | 🔵 draft | v1 |

#### Act Summary

| Act | Scenes total | Scenes drafted | Pages est. | Pages act. |
|---|---|---|---|---|
| Act I | N | N | N | N |
| Act II-A | N | N | N | N |
| Act II-B | N | N | N | N |
| Act III | N | N | N | N |
| **Total** | **N** | **N** | **N** | **N** |

#### Task Completion

| Phase | Total | Done | Remaining |
|---|---|---|---|
| Phase 1 — Story Bible | N | N | N |
| Phase 2 — Act I | N | N | N |
| Phase 3 — Act II-A | N | N | N |
| Phase 4 — Act II-B | N | N | N |
| Phase 5 — Act III | N | N | N |
| Phase 6 — Revision | N | N | N |
| Phase 7 — Polish | N | N | N |

#### Quality Gates

| Scene | Checklist | Items | PASS | FAIL | Blocking |
|---|---|---|---|---|---|
| F1.101 | checklists/F1.101-checklist.md | N | N | N | Yes / No |

### Step 7 — Outstanding issues

Surface the following if present:

- **Stale drafts**: scenes with status `draft` that have the oldest `drafted` date (longest time without revision) — list scene ID + drafted date
- **Failing checklists**: checklist files with `Verdict: FAIL` — list scene name + count of failing items
- **Blocked parallel tasks**: tasks marked `[P]` that are unchecked and whose dependency chain may be blocking forward progress

Format:
```
⚠️ STALE DRAFTS:    F1.102 (drafted 2026-01-15 — N days), F2.203 (drafted 2026-02-01 — N days)
⚠️ FAILING GATES:   F1.101 (3 FAIL items), F2.201 (1 FAIL item) — run speckit.checklist to review
⚠️ BLOCKED TASKS:   [P] task T045 (F3.301 export) — dependency T044 not complete
```

If no issues: `✅ No outstanding issues.`

### Step 8 — Page count projection

If at least 3 scenes are drafted:
- Calculate average actual/estimated pages ratio across drafted scenes
- Apply to undrafted scenes to project final page count
- Format: `Projected final: ~N pages (based on N drafted scenes averaging N% of estimate)`

If fewer than 3 scenes drafted: skip projection.

### Step 9 — If `--brief` is in `$ARGUMENTS`

Collapse everything to two lines:

```
Script: N/N scenes drafted (N%) · ~N pages · ~N min · [icon] [Stage]
Next:   [SCENE_ID] — [SceneName]
```

### Step 10 — Report

Output the dashboard inline. Do not save to file unless user requests `--save`.
