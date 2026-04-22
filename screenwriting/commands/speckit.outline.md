---
description: Generate or update editable scene outlines for author review before drafting — dramatic purpose, beat sequence, dialogue requirements, visual anchors, and story bible compliance.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
handoffs:
  - label: Start Drafting
    agent: speckit.implement
    prompt: Begin drafting the approved scene outlines
    send: true
  - label: Analyze Structure
    agent: speckit.analyze
    prompt: Run a structural alignment check on all outlines before drafting
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[SCENE_ID]` or `[SCENE_ID_RANGE]` — outline specific scene(s)
- `--act [I/IIA/IIB/III]` — outline all scenes in an act
- `--all` — outline all scenes in `plan.md`
- *(no argument)* — outline the next unoutlined scene in phase order

## Outline

**Pre-Execution Checks**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_outline` key.
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

**Goal**: Generate `outlines/<SCENE_ID>_<SceneName>-outline.md` files from `plan.md` for author review and approval before drafting begins. These files gate `speckit.implement` — a scene with `status: DRAFT` in its outline cannot be drafted until the author sets `status: APPROVED`.

**Purpose**: Scene outlines are the author's editorial checkpoint between planning and drafting. Review them, adjust beats, add requirements, then approve or skip.

1. **Setup**: Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`. Resolve target scene(s) from `$ARGUMENTS`. Create `outlines/` directory in `FEATURE_DIR` if it does not exist.
   - **Skip-protection**: never overwrite any outline file that already has `status: APPROVED` or `status: SKIP`. If a target scene's outline file has either status, skip it silently and report it as `already approved/skipped`.

2. **Load context**:
   - `plan.md` — scene outline table and act structure
   - `spec.md` — character arcs, key scenes, plot requirements
   - `.specify/memory/constitution.md` — format, act structure, craft rules, **Language** setting
   - `characters.md` and relevant character profiles
   - `locations.md` — canonical slug-line and location profile for the scene's setting
   - `themes.md` — motifs active in this act
   - **Large project optimization** (if `.specify/index/` exists): for each target scene, query the index before loading full files:
     ```
     python scripts/python/index.py query "[POV_CHARACTER] arc progression wound belief" --type character --top 3
     python scripts/python/index.py query "[SETTING_NAME] visual identity atmosphere slug" --type world --top 2
     python scripts/python/index.py query "[active_motif_name]" --type theme --top 2
     ```
     Use returned chunks to populate Character Beats, Visual Anchors, and Thematic Work when full files are too large to load.

3. **For each target scene**, generate `outlines/<SCENE_ID>_<SceneName>-outline.md` using `scene-outline-template.md` as the base.

   **Tutorial-video format** — if `FORMAT` is `tutorial-video`, generate a **segment outline** at `outlines/<SEGMENT_ID>_<SegmentTitle>-outline.md` using the following structure instead of the standard scene outline template:

   ```markdown
   ---
   segment_id: T.01
   segment_title: [Segment Title]
   segment_type: [screen-recording / on-camera / narration / mixed]
   estimated_runtime: [mm:ss]
   plan_ref: [row # from plan.md Segment Outline]
   reference_video_url: [URL of source/reference video for this segment — or N/A]
   reference_video_timestamp: [mm:ss into reference video where this segment content begins — or N/A]
   published_url: [Final published URL + timestamp anchor once live — e.g. https://youtu.be/XXXX?t=123]
   status: DRAFT
   ---

   ## Learning Objective Contribution
   [What part of the overall learning objective does this segment address?]

   ## Entry Condition
   [What must the viewer have done or understood before this segment makes sense?]

   ## Step Sequence
   | # | Action / Step | Visual Type | Key Narration Point |
   |---|---|---|---|
   | 1 | [NEEDS CLARIFICATION] | SCREEN / B-ROLL / OVERLAY | [NEEDS CLARIFICATION] |

   ## Callout / Overlay Plan
   | Cue | Target Element | Timing | Text |
   |---|---|---|---|
   | OVERLAY | [NEEDS CLARIFICATION] | [mm:ss] | [NEEDS CLARIFICATION] |

   ## Common Error (if applicable)
   [What mistake does a viewer typically make at this point? How is it resolved?]

   ## Segment Exit
   [What does the viewer have / know / can do by the end of this segment?]

   ## Story Bible Compliance
   - [ ] Narration style matches `constitution.md [NARRATION_STYLE]`
   - [ ] All steps trace back to `spec.md` prerequisites or learning objectives
   - [ ] No steps skipped that a [SKILL_LEVEL] viewer would need
   ```

   For tutorial segments, **skip** the following standard outline fields: Dramatic Purpose, Opening/Closing Beat, Character Beats, Visual Anchors (narrative), Thematic Work, B-story. These are not applicable to instructional content.

   **Outline language**: Draft all text written *into the outline file* (dramatic purpose, beat labels, dialogue requirement notes, visual anchor descriptions) in the language specified by the `language` field (BCP-47 code) in `constitution.md`. If not set, default to `en`. **All command output, status messages, and conversational responses remain in English.**

   Fill YAML frontmatter: scene_id, scene_name, slug_line (from `locations.md` canonical form), act, story_beat (from `plan.md`), story_thread (AS-1/2/3), characters_present, page_range (from `plan.md`), estimated_pages, status: DRAFT
   
   - **Dramatic Purpose**: One sentence. What story work does this scene do?
   
   - **Opening Beat**: What is happening when we cut in? Must be one concrete sentence — a character in motion, not in reflection. Must be specific to this scene, not generic. The scene must already be in progress; no setup or establishing action before the conflict.
   
   - **Beat Sequence** (minimum 3 beats; add an explicit pivot beat if the plan entry shows only entry + exit):
     - Extract from `plan.md` scene outline entry
     - Each beat: one sentence — what happens, who drives it, what changes
     - Beats must follow causal order — each beat produces the next
     - The first beat must enter the scene in motion (no pre-conflict setup)
     - The final beat must be off-balance — a turn, reversal, or new information; do not resolve the scene cleanly
     - If a `[NEEDS CLARIFICATION]` marker is present in the plan entry for any beat, propagate it into the outline as-is. Do not invent a resolution — the author must resolve it before approving.
     - If the plan entry is incomplete (missing key beats, no closing beat), generate what can be derived and mark gaps with `[NEEDS CLARIFICATION: <description>]`
   
   - **Character Beats**: For each major character in the scene — what do they want? what are they doing to get it? what are they hiding?
   
   - **Dialogue Requirements**: Key exchanges that must occur. Mark as MUST (required for story logic), SHOULD (important but cuttable), or MAY (optional texture). Do NOT write dialogue — state what must be communicated and how it must be deflected or unspoken.
   
   - **Visual Anchors**: 1–3 specific images or behaviors that should appear in this scene. Draw from `locations.md` visual identity and `themes.md` motif registry.
   
   - **Thematic Work**: Which motifs from `themes.md` are active here? Specify the delivery method (action / object / spatial relationship — never dialogue statement). If `themes.md` does not exist: leave as `[TBD — create themes.md to populate]`.
   
   - **Story Bible Compliance**: Auto-populate the checklist with items from `constitution.md` and `craft-rules.md` relevant to this scene's format and genre.

   - **Deviations from plan.md**: Default to `None`. Only populate if the outline generation process identified a discrepancy or impossible beat that requires `plan.md` to be updated first.

4. **After generating all outlines**, emit:
   ```
   ✅ [N] scene outlines generated with status: DRAFT
   
   Review each outline and set:
       status: APPROVED   — ready to draft
       status: SKIP       — you will write this scene yourself
   
   Then run /speckit.implement to begin drafting.
   ```

5. **Update `plan.md`**: For each scene outline generated, update the corresponding row in `## Scene Outline` from `[not outlined]` → `outline` status.

6. **Update search index** (large projects):
   - If `.specify/index/` exists, run: `python scripts/python/index.py update` from the project root.
   - This incrementally indexes all newly created outline files (`outlines/` glob, doc type `outline`).
   - Outline chunks allow later `speckit.implement` and `speckit.continuity` runs to query beat sequences by meaning.
   - If the command fails or the index does not exist, skip silently.

7. **Check for extension hooks** (after generation): look for `hooks.after_outline` in `.specify/extensions.yml`. Process as standard hook block. Skip silently if absent.

8. **Report**: Output the list of outline files created. Per-scene summary line: `[SCENE_ID] [SceneName] — [N] beats, thread: AS-[N], [page estimate] pages`. Flag any scenes where `[NEEDS CLARIFICATION]` markers were propagated. Report scenes skipped due to `APPROVED`/`SKIP` status. Include total act coverage and count of scenes still without outlines. Remind the author:
   - Review each outline file
   - Edit beats, visual anchors, and dialogue requirements as needed
   - Change `status: DRAFT` → `status: APPROVED` when satisfied, or `status: SKIP` to write the scene themselves
   - Run `/speckit.implement` once outlines are approved
