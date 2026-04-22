---
description: Draft scenes in screenplay format (Fountain) by executing writing tasks from tasks.md, enforcing story bible compliance and scene outline gates.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
agent_scripts:
  sh: scripts/bash/update-agent-context.sh __AGENT__
  ps: scripts/powershell/update-agent-context.ps1 -AgentType __AGENT__
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before drafting)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_implement` key
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

## Outline

1. **Setup**: Run `{SCRIPT}` from repo root and parse `FEATURE_DIR` and available documents list.

2. **Check checklist gates** (if `FEATURE_DIR/checklists/` exists):
   - Scan all checklist files in `checklists/`
   - For each checklist, count total items vs. completed items (`- [x]` or `- [X]`)
   - If ANY checklist has incomplete items, output a status table and **stop**:
     ```
     ⚠️ CHECKLIST GATE: Incomplete quality gates detected.

     | Checklist | Total | Complete | Incomplete |
     |---|---|---|---|
     | [name] | N | N | N |

     These checklists must be completed before drafting continues.
     To override: explicitly confirm "proceed despite incomplete checklists"
     ```
   - If the user explicitly confirms, proceed with a warning in the draft output

2b. **Check scene outline gate** (if `FEATURE_DIR/outlines/` exists):
   - After resolving the target scene ID (from `$ARGUMENTS` or the first unchecked task), look for a matching outline file at `outlines/<SCENE_ID>_<SceneName>-outline.md`
   - If a matching outline file exists:
     - Read its `status` field from the frontmatter
     - If `status: DRAFT` — stop and display:
       ```
       ⚠️ OUTLINE GATE: outlines/<SCENE_ID>-outline.md has status: DRAFT.

       Review the scene outline, edit beats and requirements as needed, then set:
           status: APPROVED

       To write this scene yourself instead, set:
           status: SKIP

       Then re-run /speckit.implement
       ```
     - If `status: SKIP` — do not generate any screenplay content for this scene. Instead:
       - Report: `⏭ SKIP: <SCENE_ID> <SceneName> — author will write this scene. No draft generated.`
       - Mark the corresponding task `[x]` in `tasks.md` with a note: `[author-written — no AI draft]`
       - Update the corresponding scene entry in `plan.md ## Scene Outline` status to `author-written`
       - Advance to the next unchecked task and repeat the outline gate check
     - If `status: APPROVED` — proceed to drafting using the outline file as the working brief

3. **Load context**:
   - Read `tasks.md` — identify the first group of unchecked tasks (respect `[P]` markers)
   - Read `plan.md` for the scene outline and beat sheet
   - Read `.specify/memory/constitution.md` for story bible. Extract:
     - **Format** (`format`) — feature / pilot / limited-series / episode / short / stage-play
     - **Act structure** (`act_structure`) — governs scene ID prefix and page targets
     - **Action line style** (`action_line_style`) — lean / dense / poetic
     - **Dialogue register** (`dialogue_register`) — naturalistic / heightened / genre-styled
     - **Budget tier** (`budget_tier`) — governs allowable scene complexity and VFX
     - **Language** — screenplay language (all action and dialogue in this language)
   - Read `.specify/memory/craft-rules.md` for script-specific craft rules (FR/SR/DR/STR rule sets)
   - Read `characters.md` (index) and the relevant character profile(s) at `characters/[name].md` (visual signature, dialogue style, story function)
   - Read the relevant slug-line range in `timeline.md` for the scenes being drafted
   - Read the `LOC-NNN` block(s) in `locations.md` matching the scene's setting. Load: canonical slug-line, visual identity, atmospheric variation for the time of day, character behavior tells, production notes
   - If user specified a scene ID or range in `$ARGUMENTS` (e.g., `F1.101` or `F2.201–F2.203`), use that range
   - If no argument given, use the first unchecked task that has a `draft/` output path

4. **Resolve the target scene outline**:
   - **Priority order for the working brief**:
     1. If `outlines/<SCENE_ID>_<SceneName>-outline.md` exists with `status: APPROVED` → use it as the sole working brief. Extract: slug line, dramatic purpose, beat sequence, character beats, dialogue requirements, visual anchors, thematic work.
     2. Otherwise → fall back to `plan.md ## Scene Outline` entry for this scene ID.
   - This resolved content is the **working brief** — follow it, do not improvise structure
   - If the working brief contains `[NEEDS CLARIFICATION]` markers, pause and resolve them with the user before drafting
   - If the outline file and `plan.md` conflict on structural beats, the **outline file wins**. Note the conflict in the draft's header block.

5. **Draft the scene in Fountain format**:

   **`--outline-only` mode**: If `$ARGUMENTS` contains `--outline-only`:
   - Run `speckit.outline` behaviour for the target scene(s) instead of drafting screenplay content
   - Generate `outlines/<SCENE_ID>_<SceneName>-outline.md` with `status: DRAFT`
   - Do **not** write any Fountain content or create any file in `draft/`
   - Report the outline file path(s) and remind the author to review, then either approve or set `status: SKIP` and re-run `/speckit.implement`
   - Stop after generating outlines

   **Screenplay language**: Draft all Fountain content in the language specified by the `language` field (BCP-47 code) in `constitution.md`. If not set, default to `en`. **All command output, status messages, and conversational responses remain in English.**

   **Tutorial-video format** — if `FORMAT` is `tutorial-video`, do NOT generate Fountain. Instead write a segment script file at `draft/<SEGMENT_ID>_<SegmentTitle>.md` using the following A/V split layout:

   ```markdown
   ---
   segment_id: T.01
   segment_title: [Segment Title]
   segment_type: [screen-recording / on-camera / narration / mixed]
   estimated_runtime: [mm:ss]
   status: draft
   ---

   ## SEGMENT: [Segment Title]

   | VISUAL | NARRATION / DIALOGUE |
   |---|---|
   | [describe what is on screen / B-roll / on-camera] | [spoken narration or dialogue] |
   | SCREEN: [exact UI action or terminal command shown] | [narration continues] |
   | OVERLAY: [on-screen text or callout] | [narration] |
   | ZOOM TO: [UI element or code region] | [narration] |
   ```

   Rules for tutorial A/V split drafts:
   - Each row is one beat (one visual cut or action + its narration).
   - `SCREEN:` prefix in VISUAL column = screen recording action (exact UI step or command).
   - `OVERLAY:` prefix = on-screen text, tooltip, or annotation the editor will add.
   - `ZOOM TO:` prefix = editor zoom / callout on a specific element.
   - `B-ROLL:` prefix = supporting visual footage.
   - Narration must be complete sentences written for spoken delivery; no bullet fragments.
   - Do NOT use Fountain slug lines, action blocks, or character cues in tutorial drafts.
   - Apply all craft rules for narration register from `constitution.md § NARRATION_STYLE`.

   After writing a tutorial segment file, skip the Fountain self-check and anti-pattern scan. Instead, verify:
   - Every step from the outline is covered by at least one VISUAL + NARRATION row.
   - All OVERLAY and ZOOM TO cues match the callout plan in `plan.md`.
   - Runtime estimate is plausible for the narration word count (~130 words/min).

   Then continue from step 6 (update tracking documents).

   **Stage-play format** — if `FORMAT` is `stage-play`:
   - Do NOT use `INT./EXT.` slug lines. Stage plays use Fountain section headings instead:
     - `# ACT ONE` / `# ACT TWO` for act openings (Fountain section heading syntax)
     - `## Scene 1` for scene headings within an act (Fountain sub-section syntax)
     - Alternatively, `.SCENE: [LOCATION]` with a leading period forces a non-slug scene heading in Fountain
   - Open each scene with a **set description**: a stage direction block describing the physical set, initial staging, lighting state, and time of day. This replaces the slug line.
   - Stage directions describe staging, blocking, physical relationships, movement, and set/prop state. References to staging intent (e.g., "crosses downstage", "moves into a pool of light") are permitted — unlike film action lines, stage directions are instructions for the stage manager and director.
   - Character cues: same as film — all caps, centered. No titles or honorifics. Use `(aside)` in place of `(V.O.)` when a character speaks directly to the audience without leaving the scene.
   - Parentheticals: same rules — only when delivery is non-obvious. Max one per speech.
   - No camera directions (`CLOSE ON`, `PAN TO`, `WE SEE`, etc.) — never applicable to stage plays.
   - `SR-006` (storyboardable by a director) is replaced for stage plays by: **the stage manager must be able to block the scene from stage directions alone**.
   - Output path and naming convention are unchanged: `draft/<SCENE_ID>_<SceneName>.fountain`

   **Output path**: `draft/<SCENE_ID>_<SceneName>.fountain`
   **Naming convention**: `{PREFIX}{act}.{beat_number}_{SceneName}.fountain`
   Create `draft/` directory in `FEATURE_DIR` if it does not exist.

   **Every draft file MUST begin with this header block** (Fountain comment syntax; machine-readable):
   ```
   /*
   scene_id: F1.101
   scene_name: Opening
   act_phase: Act I
   story_thread: AS-1
   story_beat: Opening Image
   location: INT. DINER - NIGHT
   estimated_pages: 2
   actual_pages:
   status: draft
   drafted:
   draft_version: 1
   constitution_version:
   */
   ```
   Fields are used by `speckit.continuity` and `speckit.checklist` for machine-readable scene identification. `actual_pages`, `status`, and `constitution_version` must be filled after writing.

   **Before drafting — pre-write verification**:
   - Confirm the active style mode from `constitution.md`: `author-sample` or `humanized-ai`
   - Confirm the dramatic purpose of this scene from the working brief — it must be a single, testable statement (e.g., "ALEX crosses the point of no return")
   - Lock the opening beat: the scene MUST open with it (or a refined version true to its intent) — do not improvise a new opening
   - Lock the closing beat: the scene MUST end with it — a turn, reversal, or new information; no tidy resolution
   - Confirm the primary character profiles are loaded: dialogue style, visual signature, and story function for all speaking characters
   - Confirm the canonical slug-line for this scene's location is loaded from `locations.md` (or note it as missing)

   **Screenplay format rules** (enforce from `constitution.md` and `craft-rules.md`):
   - Slug lines: `INT./EXT. LOCATION — TIME OF DAY`. All caps. No camera directions (CLOSE ON, PAN TO, etc.). **Stage-play exception**: see stage-play format block above — use Fountain section headings and set description stage direction instead of INT./EXT. format.
   - Action lines: per `action_line_style` setting. Never describe what cannot be seen or heard. No internal thought or unfilmable observation.
     - `lean`: 1–2 lines per block, short sentences, kinetic verbs
     - `dense`: up to 3 lines per block, environment and behavior, still filmic
     - `poetic`: fragmented, image-led, literary screenplay tradition
   - Character cues: character name centered, all caps. No titles or honorifics in cues.
   - Parentheticals: only when delivery is not implied by text and context. Maximum one per speech.
   - Transitions: only SMASH CUT: and TITLE: permitted without approval. No DISSOLVE TO, CUT TO, etc. unless the constitution approves them.
   - No CONTINUED, MORE, or scene numbers in spec drafts.

   **Anti-patterns to reject** (enforce from `craft-rules.md`):
   - On-the-nose dialogue (character states exactly what they mean)
   - Camera directions embedded in action lines
   - Characters addressing each other by name more than once per scene
   - Parenthetical as acting direction for every speech
   - Action blocks describing character thoughts or feelings rather than behaviors
   - Unfilmable exposition ("Little does she know...")

   **Style mode** (from `constitution.md`):
   - `author-sample`: match voice, rhythm, action-line density, and visual style from extracted sample markers in `constitution.md`
   - `humanized-ai`: apply FR/SR/DR/STR rule sets from `craft-rules.md`; scan for and reject any Anti-AI flat phrases listed in `constitution.md`; ensure subtext is present in every exchange

   **Scene construction** (enforce from SR rules):
   - Every scene has one clear dramatic purpose
   - Enter late — skip setup, start mid-action
   - Exit early — cut before resolution completes if possible
   - Final line of the scene: a turn, reversal, or new information
   - The scene must move the A, B, or C story forward by at least one beat

   **After writing the scene**:
   - Self-check: scan for Anti-AI flat phrases from `constitution.md`; scan for camera directions in action lines; scan for on-the-nose dialogue
   - Prepend a DRAFT NOTES block immediately after the header block recording any deviations from the working brief:
     ```
     /*
     DRAFT NOTES
     Deviations from outline: [list any beats added, cut, or restructured]
     Clarifications needed: [list any [NEEDS CLARIFICATION] items unresolved]
     Chekhov items introduced: [list any new props, details, or setups not in the outline]
     */
     ```
   - If the DRAFT NOTES block has no deviations or new items, write `None` for each field — do not omit the block

5b. **Generate production export draft** (only when `format` is `production` or `shooting` in `constitution.md`):
   - Source: the `.fountain` file just written in step 5
   - Run `speckit.export` behaviour for this scene to generate a formatted production PDF at `export/<SCENE_ID>_<SceneName>.pdf`
   - Create `export/` directory in `FEATURE_DIR` if it does not exist
   - Record the export version in a sidecar entry or the draft header's `constitution_version` field
   - If `format` is `shooting`: apply scene numbers to the export (do not add them to the source `.fountain` file)
   - Skip silently if `format` is `spec`

6. **Update tracking documents**:
   - Mark the task `[x]` in `tasks.md`
   - Update `actual_pages` and `constitution_version` in the draft file header after writing
   - Update the corresponding scene entry in `plan.md ## Scene Outline` from `outline` → `draft`
   - Update `characters.md` Character State Registry if any character state changes in this scene
   - Note any new Chekhov items recorded in DRAFT NOTES — add them to `glossary.md` as new entries with status `introduced`
   - If the scene changes the physical state of any location (damage, new furniture, change of ownership, destruction), add a row to that location's **State Log** in `locations.md`
   - Update `agent-file.md` Last Command Run and Command History

7. **Report**: Output the path to the created `.fountain` file, actual page estimate, page target vs. actual, any craft rule violations caught and corrected, and any `[NEEDS CLARIFICATION]` items remaining.
