---
description: Generate scene-by-scene writing tasks ordered by act and story thread, with research phase, critical checkpoint, and polish pass.
handoffs:
  - label: Analyze Structure
    agent: speckit.analyze
    prompt: Run a pre-draft structural alignment check
    send: true
  - label: Generate Scene Outlines
    agent: speckit.outline
    prompt: Generate editable scene outlines for author review before drafting
    send: true
  - label: Start Drafting
    agent: speckit.implement
    prompt: Begin drafting scenes in phase order
    send: true
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before task generation)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_tasks` key
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

## Outline

1. **Setup**: Run `{SCRIPT}` from repo root and parse `FEATURE_DIR` and available documents list.

2. **Load story documents**: Read from `FEATURE_DIR`:
   - **Required**: `plan.md` (structure, act breakdown, scene outline), `spec.md` (character arcs with story thread priorities AS-1/AS-2/AS-3)
   - **Optional**: `characters.md` (index) and `characters/` profiles, `world-building.md`, `timeline.md`, `research.md`
   - Note which optional documents are missing — some tasks may be marked `[BLOCKED: needs <document>]`
   - Read `constitution.md` and extract `format` field (`spec`, `production`, or `shooting`). If absent or `[NEEDS CLARIFICATION]`, treat as `spec`.

3. **Execute task generation workflow**:
   - Extract the chosen act structure from `plan.md` (three-act / save-the-cat / tv-pilot / network-episode / cable-episode / stage-play)
   - Extract all story thread arcs from `spec.md` with their priorities (AS-1, AS-2, AS-3)
   - Map each scene beat from `spec.md` Key Scenes to a phase/act slot
   - For each phase: identify which scenes can be drafted in parallel (`[P]`) vs. sequentially (dependency on prior scene's outcome)
   - Identify the critical checkpoint location (after Phase 1 story bible is complete, before any drafting begins)
   - Generate format/polish pass tasks from constitution.md compliance requirements

4. **Generate Phase 1 story bible tasks from `research.md`** (do NOT use static placeholders from `tasks-template.md`):
   - If `research.md` exists in `FEATURE_DIR`:
     - Read all RES-items with `Status: OPEN`
     - Generate one task per item: `TXXX Research: [RES-item topic] → resolve RES-NNN in research.md`
     - Mark parallelizable research tasks with `[P]` where they cover independent domains
   - If `research.md` does not exist yet:
     - Generate: `T001 Research: Generate research.md from screenplay brief — identify domain, historical, and world knowledge gaps before drafting`
   - Always generate standard Phase 1 story bible tasks using actual character names from `spec.md`:
     - `T___ [P] Character: Write full character profile — [CHARACTER_NAME] (visual signature, arc, dialogue style, story function) (characters/[name].md, register in characters.md)`
     - `T___ World: Document world rules, locations, and visual identity — [WORLD/SETTING NAME] (world-building.md, locations.md)`
     - `T___ Timeline: Lock chronological event order including backstory (timeline.md)`

5. **Generate `tasks.md`**: Use `templates/tasks-template.md` as structure, fill with:
   - Correct story title and feature directory from `plan.md`
   - Actual scene names from spec.md mapped to their phases
   - Correct `[AS-n]` labels matching the story thread arcs (AS-1 = A-story, AS-2 = B-story, AS-3 = C-story)
   - Accurate `[P]` markers where scene drafts are genuinely parallelizable
   - **Output file paths MUST be relative to `FEATURE_DIR`** (e.g., `specs/002-story-name/`). **NEVER use a root-level `manuscript/` folder or any path outside `FEATURE_DIR`.** All draft files live at `FEATURE_DIR/draft/`. All supporting docs live at `FEATURE_DIR/`. Format: `draft/{SCENE_ID}_{SceneName}.fountain` — using the structure-aware prefix convention:
     - `F` = three-act feature (e.g., `draft/F1.101_Opening.fountain`)
     - `STC` = save-the-cat (e.g., `draft/STC03_Theme_Stated.fountain`)
     - `P` = tv-pilot (e.g., `draft/P1.101_ColdOpen.fountain`)
     - `NET` = network episode (e.g., `draft/NET1.101_Teaser.fountain`)
     - `CBL` = cable/streaming episode (e.g., `draft/CBL1.101_Open.fountain`)
     - `STG` = stage play (e.g., `draft/STG1.101_Opening.fountain`)
   - Phase checkpoints drawn from story bible compliance requirements

5b. **Generate production export tasks** (only when `format` is `production` or `shooting`):
   - Add a **Phase 1 production setup block** (before the critical checkpoint) with these tasks:
     - `T___ [P] Production: Configure page format, title page, and revision color scheme → update constitution.md`
     - `T___ [P] Production: Register all location names and set dressing notes for the production breakdown → update locations.md`
     - If `format` is `shooting`: add `T___ [P] Production: Add scene numbers and lock scene order for shooting schedule → plan.md`
   - For **every fountain draft task** in every phase, insert a paired export task immediately after it:
     - Format: `T___ Export: Generate production PDF — [SCENE_ID] → export/[SCENE_ID]_[SceneName].pdf (run speckit.export)`
     - The export task is sequential (no `[P]` marker) and depends on the fountain draft task completing first
   - Add a **production polish task** in the Polish Pass phase:
     - `T___ Export: Review all production PDFs for format compliance and revision marks — run speckit.export --all`
   - Update the task statistics header to include: `Export Tasks: NN`

6. **Task generation rules**:
   - Every scene beat from `spec.md` Key Scenes MUST have at least one draft task
   - Research tasks (Phase 1) are generated from `research.md` RES-items — never copied from `tasks-template.md` boilerplate
   - Research tasks precede all drafting tasks
   - No drafting task may be `[P]` with a scene that it causally depends on
   - Polish tasks are always sequential, never parallel
   - Export tasks are only generated when `format` is `production` or `shooting` — never when `format` is `spec`
   - Each export task is always paired with its fountain draft task and is never `[P]` (it depends on the draft being complete)
   - Total task count, arc distribution, parallel opportunity count, and export task count (if applicable) are reported in the task file header

7. **Report**: Total tasks, tasks per story thread (AS-1/AS-2/AS-3), parallel vs. sequential ratio, number of story-specific research tasks generated, recommended MVP scope (minimum scenes to complete Act I / first act break), and recommended handoff.
