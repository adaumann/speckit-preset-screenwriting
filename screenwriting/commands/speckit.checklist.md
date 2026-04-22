---
description: Run scene quality checks — FMT (format), SCN (scene function), ACT (action lines), DLG (dialogue), VIS (visual storytelling), STR (structure), PGN (pacing/page count).
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks
handoffs:
  - label: Revise Scene
    agent: speckit.revise
    prompt: Revise the scene to address the checklist failures
    send: true
  - label: Polish Scene
    agent: speckit.polish
    prompt: Run a polish pass on this scene
    send: true
---

## Checklist Purpose: "Unit Tests for Scenes"

**CRITICAL CONCEPT**: Scene checklists are **quality gates for screenwriting craft** — they validate whether a drafted scene fulfills its format and story obligations.

**NOT for verifying story events**:
- ❌ NOT "Does this scene match the outline?"
- ❌ NOT "Is the plot logical here?"

**FOR craft quality validation**:
- ✅ "Is the Fountain format compliant?" (FMT — hard-fail category)
- ✅ "Does the scene enter late and exit early?" (SCN craft)
- ✅ "Are action lines filmable, present-tense, and verb-driven?" (ACT)
- ✅ "Is subtext present — what is said vs. what is meant?" (DLG)
- ✅ "Does at least one visual carry more meaning than dialogue?" (VIS)
- ✅ "Is structure and pacing on target?" (STR/PGN — STR is a hard-fail category)

**Metaphor**: If your scene is a `.fountain` file, the checklist is its test suite — testing whether the scene works as cinema and fulfills its story bible contract.

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[SCENE_ID]` — run checklist on a specific scene (e.g., `F2.201`)
- `[SCENE_ID_RANGE]` — run on a range (e.g., `F2.201–F2.205`)
- `--act [I/IIA/IIB/III]` — run on all scenes in an act
- `--all` — run on all drafted scenes
- *(no argument)* — run on the most recently drafted scene

## Pre-Execution Checks

**Check for extension hooks (before checklist run)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, look for entries under `hooks.before_checklist`. Process as standard hook block. Skip silently if absent.

## Outline

**Goal**: Evaluate drafted Fountain scenes against the quality gates defined in `constitution.md` and `craft-rules.md`. Surface failures as a structured checklist in `checklists/<SCENE_ID>-checklist.md`. Block re-drafting until critical failures are resolved.

**STRICTLY READ-ONLY for source files**: Do not modify any `.fountain` files. Output the checklist file only.

1. **Setup**: Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`. Resolve target scene(s) from `$ARGUMENTS` or detect the most recently modified `.fountain` file in `draft/`.

2. **Ask ≤3 targeted clarifying questions** derived from the scene's specific content:
   - Only ask questions not answerable from the scene file, `constitution.md`, or character profiles
   - Focus on: intended emotional register for this scene, whether dry irony or deflection is appropriate for the POV-adjacent character, any genre-specific Anti-AI-flat dialogue patterns to flag
   - Skip entirely if the scene file and story bible provide sufficient context to proceed

3. **Load context**:
   - Read target `.fountain` file(s) from `FEATURE_DIR/draft/`
   - Read `.specify/memory/constitution.md` — extract: action_line_style, dialogue_register, page_count_target, act_structure, format
   - Read `.specify/memory/craft-rules.md` — extract FR/SR/DR/STR rules and any project-specific additions
   - Read `plan.md` — find the scene outline entry for this scene (dramatic purpose, story beat, page range, story thread)
   - Read `characters.md` and relevant `characters/[name].md` profiles (dialogue style, lines they would never say)

4. **Run quality checks** across seven categories. Before running, apply per-scene customization:
   - **Dialogue-heavy scenes** (≥60% of lines are dialogue): increase DLG section weight; treat DLG-001 and DLG-007 as hard-fail items for this scene
   - **Silent / montage / action sequences**: reduce DLG weight, increase VIS weight; skip DLG-002 and DLG-004 if no dialogue is present
   - **Act-break scenes** (identified in `plan.md` as act break, inciting incident, or climax): treat SCN-004 as hard-fail and apply STR-002 strictly
   - **Genre-specific register**: if `constitution.md` defines dry irony or a specific voice, flag DLG-001 misses that contradict that register
   
   For each item: PASS ✅ or FAIL ❌ with line reference where applicable.

   **FMT — Format Compliance**
   - FMT-001: All slug lines are `INT./EXT. LOCATION — TIME` format, all caps
   - FMT-002: No camera directions (CLOSE ON, PAN TO, TRACK, WIDE SHOT) embedded in action lines
   - FMT-003: Character cues are all caps, no titles or honorifics
   - FMT-004: Parentheticals are terse (≤ 4 words), not prose action directions
   - FMT-005: No CONTINUED, MORE, or scene numbers
   - FMT-006: No transitions other than those approved in `constitution.md`
   - FMT-007: No unfilmable descriptions ("we feel", "we sense", "invisible to the eye")
   - FMT-008: Draft header block present and complete

   **SCN — Scene Function**
   - SCN-001: Scene has one clear dramatic purpose (matches plan.md entry)
   - SCN-002: Scene opens in media res — arrives late (no setup action before the conflict)
   - SCN-003: Scene exits before full resolution (leaves open, cuts to next action)
   - SCN-004: Final beat is a turn, reversal, or new information
   - SCN-005: A, B, or C story thread is advanced by at least one beat
   - SCN-006: Chekhov items introduced are consistent with `glossary.md` and `locations.md`

   **ACT — Action Line Craft**
   - ACT-001: Action blocks do not exceed line limit for the project's `action_line_style` (lean: 2, dense: 3, poetic: varies)
   - ACT-002: No internal thought described as character behavior ("She thinks about...", "He wonders...")
   - ACT-003: Every action verb is a visual behavior (avoid "feels", "realizes", "decides" as sole action)
   - ACT-004: Exposition is earned — revealed through behavior, not stated in action narration
   - ACT-005: No stage directions (she crosses to him, he sits down) used for meaningful dramatic moments — write them as dramatic beats, not blocking notes
   - ACT-006: Action lines use active present tense

   **DLG — Dialogue Craft**
   - DLG-001: No on-the-nose dialogue — characters do not state exactly what they mean
   - DLG-002: Characters do not address each other by name more than once per scene
   - DLG-003: No "As you know, Bob" exposition (characters stating facts both characters already know)
   - DLG-004: No monologue longer than 4 lines without dramatic justification
   - DLG-005: Dialogue register matches the character's profile in `characters/[name].md`
   - DLG-006: No lines flagged as "lines they would never say" in character profiles
   - DLG-007: Subtext is present — what is said vs. what is meant are not identical

   **VIS — Visual Storytelling**
   - VIS-001: At least one visual behavior carries more meaning than the dialogue in this scene
   - VIS-002: Motifs registered in `themes.md` are expressed through action/image, not dialogue
   - VIS-003: The scene's emotional content can be understood on silent viewing (no purely information-delivery scenes)
   - VIS-004: Opening Image of the scene establishes tone and context before dialogue begins
   - VIS-005: Location atmosphere from `locations.md` is active in the scene (visual/behavioral detail)

   **STR — Structure**
   - STR-001: Scene serves its assigned story beat from `plan.md`
   - STR-002: Page range target from `plan.md` is within ±1 page
   - STR-003: Character arc progression matches the arc state in `characters-index.md` (no state jumps)
   - STR-004: Continuity with preceding scene (time of day, location state, character state) is maintained
   - STR-005: No structural beats from other scenes are duplicated here

   **PGN — Pacing & Page Count**
   - PGN-001: Scene page count is within the estimated range in `plan.md`
   - PGN-002: No dead scenes — every scene either advances plot, reveals character, or delivers theme (ideally all three)
   - PGN-003: Dialogue-to-action ratio is appropriate for the genre and scene type
   - PGN-004: No scene is doing work that could be cut without affecting any other scene

5. **Generate the checklist file and RTG rating**:
   - Output to `checklists/<SCENE_ID>-checklist.md`
   - Use `checklist-template.md` as the base structure
   - Mark each item PASS ✅ or FAIL ❌ with line references for failures
   - Calculate the weighted **RTG — Overall Rating** score:
     - Score each section from 1–10 based on items passed (all pass = 10, none = 1)
     - Apply section weights: FMT 10%, SCN 25%, ACT 15%, DLG 20%, VIS 15%, STR 10%, PGN 5%
     - Compute weighted total out of 10
     - Mark the gate: score ≥ 7 is PASS; any FMT failure, any STR failure, or SCN-004 failure is FAIL regardless of score
     - If the scene scores < 7 or hits a hard-fail gate: set Verdict to FAIL and list the top 3 revision priorities
   - Create `checklists/` directory in `FEATURE_DIR` if it does not exist

6. **Report**: Output checklist file path, weighted score, PASS/FAIL verdict, and the highest-risk items. If FAIL, explicitly state the scene must be revised before drafting continues — invoke `speckit.revise` with the scene ID and the failing item codes.

   **Production draft sync note** (append to report):
   - Check for `export/<SCENE_ID>*.pdf` or a locked draft PDF in `FEATURE_DIR`
   - If found: compare the `version` field in the `.fountain` draft header against the export filename or embedded version marker. If the export is older: `⚠️ Production PDF is stale (draft v[N], export v[M]) — re-export by running speckit.export for this scene.`
   - If not found: `ℹ️ No production PDF found for this scene — run speckit.export to generate one.`
   - If in sync: `✓ Production PDF in sync (v[N]).`
