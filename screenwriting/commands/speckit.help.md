---
description: Workflow advisor — scans all project files to detect the current state of the screenplay and gives prioritized, opinionated recommendations for what to do next and why. Distinct from speckit.status (which reports numbers); this command reasons about the project and acts as a senior script editor guiding the session.
handoffs:
  - label: Show Script Status
    agent: speckit.status
    prompt: Show the full project dashboard with scene table and page counts
    send: true
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- *(no argument)* — full guidance report for the current project state
- `--focus [phase]` — limit advice to one phase: `planning`, `drafting`, `revision`, `polish`, `submission`
- `--scene [SCENE_ID]` — focused guidance for one specific scene (e.g. `--scene F1.101`)
- A free-text question — answer it contextually using the project's actual state (e.g. `"Is my brief ready to plan?"`, `"I'm stuck after Act I"`)

---

## Purpose

`speckit.help` is the workflow navigator for the screenwriting preset. It reads every project file, maps the state to the workflow lifecycle, and answers the question: **"What should I do next — and why?"**

**How it differs from `speckit.status`**:
- `speckit.status` reports the numbers: page counts, task completion percentages, scene status table.
- `speckit.help` reasons about the project: what is blocking progress, what is the highest-value next action, what risks will compound if ignored.

Run `speckit.help` at the start of any working session, when you feel stuck, or when you're not sure which command to use next.

---

## Pre-Execution Checks

- Check if `.specify/extensions.yml` exists. Look for `hooks.before_help`. Process as standard hook block. Skip silently if absent.

---

## Step 1 — Detect Project State

Run `{SCRIPT}` from repo root and parse `FEATURE_DIR`.

Perform a **non-blocking inventory scan** — read each file if present, note its absence if not. Never abort because a file is missing; missing files are themselves state signals.

**Files to scan and what to extract**:

| File | Signals to extract |
|---|---|
| `.specify/memory/constitution.md` | Exists? Format set? Act structure set? Action line style? Dialogue register? Author bio filled? |
| `FEATURE_DIR/spec.md` | Exists? Contains `[NEEDS CLARIFICATION]`? Character arc count? Format/Medium set? Budget tier? |
| `FEATURE_DIR/plan.md` | Exists? Phase 0 docs generated? Story Bible Check results (any ❌ VIOLATION)? Scene outline count? |
| `FEATURE_DIR/tasks.md` | Exists? Total tasks, checked tasks, next unchecked task ID? `[NOTES]` or `[FEEDBACK]` tasks open? |
| `FEATURE_DIR/research.md` | Exists? Count of OPEN items by priority (HIGH/MEDIUM/LOW)? |
| `FEATURE_DIR/glossary.md` | Exists? Open Consistency Log violations? `[NEEDS CLARIFICATION]` count? |
| `FEATURE_DIR/characters.md` | Exists? Any `[NEEDS CLARIFICATION]` entries? |
| `FEATURE_DIR/characters/` | Profile file count vs. character count in characters.md? |
| `FEATURE_DIR/beat-sheet.md` | Exists? 15 Save-the-Cat beats or 8 Hauge points mapped to page targets? |
| `FEATURE_DIR/outlines/` | Exists? Count of scene outlines by status: DRAFT / APPROVED / SKIP? |
| `FEATURE_DIR/draft/*.fountain` | Count by status: draft / revised / polished? Oldest unrevised `draft_version`? Any `constitution_version` mismatches? |
| `FEATURE_DIR/checklists/` | Exists? Count of failing gates (incomplete items per scene)? |
| `FEATURE_DIR/feedback.md` | Exists? Items with severity: CRITICAL or MAJOR not yet marked resolved? |
| `FEATURE_DIR/continuity-report.md` | Exists? Open CRITICAL or WARNING violations? |
| `FEATURE_DIR/pov-structure.md` | Exists? Any multi-POV audit flags? |
| `FEATURE_DIR/subplots.md` | Exists? Any `SP-NNN` entries with missing A-story intersections or no draft coverage? |
| `FEATURE_DIR/series/series-bible.md` | Exists (if TV)? Current episode registered? Open continuity contradictions? |
| `FEATURE_DIR/synopsis.md` | Exists? One-page and full synopsis both present? |
| `FEATURE_DIR/pacing-arc.md` | Exists? (output from `speckit.pacing` as Mermaid tension chart) |
| `FEATURE_DIR/pitch-deck.md` | Exists? Tone, logline, and character roster populated? |

---

## Step 2 — Determine Workflow Phase

From the inventory, classify the project into one of these phases. Use the **lowest satisfied gate**:

| Phase | Key signals |
|---|---|
| **0 — No project yet** | `constitution.md` missing OR `spec.md` missing |
| **1 — Planning** | `spec.md` exists; `plan.md` missing OR has `[NEEDS CLARIFICATION]` → `tasks.md` missing |
| **2 — Pre-draft** | `tasks.md` exists; fewer than 3 scenes drafted in `draft/*.fountain` |
| **3 — Active drafting** | At least one unchecked draft task; not all scenes drafted |
| **4 — Revision / checking** | All scenes drafted; some still `status: draft` (no checklist PASS yet) |
| **5 — Polishing** | All scenes `status: revised`; some not yet `polished` |
| **6 — Script complete / pitch prep** | All scenes `polished`; `synopsis.md` or `pitch-deck.md` missing or incomplete |
| **7 — Ready for submission** | All scenes `polished`; synopsis, pitch, and export files present; no open CRITICAL feedback |

---

## Step 3 — Build the Guidance Report

Emit the report in this structure:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SPECKIT HELP — [STORY_TITLE or "New Screenplay"]
  Phase: [phase name]   |   [Date]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Section A — Script Snapshot

A brief prose paragraph summarising where the script stands. Include:
- Current progress (e.g., "15 of 45 scenes drafted; Act I complete")
- Key blockage indicator (e.g., "5 open HIGH-priority research items")
- Any critical structural flags (e.g., "Midpoint is currently 12 pages past target")

### Section B — Blockers (URGENT)

List only true blockers — things that will cause incorrect or format-illegal work if not resolved first.

```
🔴 URGENT: [one-line description]
   Why it matters : [1–2 sentences explaining the risk]
   Fix with       : /speckit.[command] [arguments]
```

**Common screenwriting blockers:**
- `constitution.md` missing format/medium → blocks everything
- `spec.md` missing logline or medium → `speckit.clarify`
- `plan.md` Story Bible Check has ❌ VIOLATION → blocks drafting
- `outlines/` has `status: DRAFT` for current scene → `speckit.outline APPROVED`
- `tasks.md` has `[FEEDBACK]` CRITICAL items open → structural debt
- `constitution_version` mismatch in polished scene → story bible changed; needs resync

### Section C — Primary Recommendation (NEXT)

The single highest-value action to take right now:

```
✅ NEXT: [one-line description]
   Why now         : [reasoning — what is gained, what is avoided]
   Command         : /speckit.[command] [arguments]
   Expected output : [what file or state change this produces]
   Watch for       : [one specific craft detail to monitor]
```

### Section D — Coming Up (SOON)

2–3 actions that follow logically after the primary recommendation.

```
🔵 SOON: [one-line description]
   Command : /speckit.[command]
   Why     : [reasoning]
```

### Section E — Optional Improvements

Things that would strengthen the script but aren't on the critical path:
- `speckit.pacing` audit to check the emotional tension arc (Mermaid chart)
- `speckit.roleplay` to test a specific scene's subtext
- `speckit.bio` to draft writer bios in `constitution.md`
- `speckit.sensitivity` review for broadcast standards or representation audit

### Section F — Phase-Relevant Command Cheatsheet

Show 4–8 commands relevant only to the current phase.

---

## Handling a Free-Text Question

If `$ARGUMENTS` contains a question:
1. Perform the full inventory scan (Step 1).
2. Answer the question directly first (2–4 sentences), grounded in the project's actual state.
3. Follow with Section B (Blockers) and Section C (Primary Recommendation).

---

## Handling `--scene [SCENE_ID]`

Scope the report to a single scene:
1. Find the `.fountain` draft, `scene-outline`, and any failed `checklist` items for the ID.
2. Find any open feedback or tasks referencing this scene.
3. Report: current status, open blockers for this scene, and the single next command to run (e.g., `/speckit.checklist` or `/speckit.revise`).

