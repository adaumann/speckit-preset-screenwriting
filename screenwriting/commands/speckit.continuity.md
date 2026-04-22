---
description: Post-draft continuity audit — story bible compliance in scenes, character state tracking, timeline coherence, location consistency, and world rule violations across all drafted Fountain files.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
agent_scripts:
  sh: scripts/bash/update-agent-context.sh __AGENT__
  ps: scripts/powershell/update-agent-context.ps1 -AgentType __AGENT__
handoffs:
  - label: Revise Scene
    agent: speckit.revise
    prompt: Revise the scene to address the continuity violations found
    send: true
  - label: Update Glossary
    agent: speckit.glossary
    prompt: Update the glossary with any terms flagged in the continuity check
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[SCENE_ID]` or `[SCENE_ID_RANGE]` — check a specific scene or range
- `--all` — full script continuity pass (all drafted scenes in order)
- `--character [NAME]` — focus on a specific character's state and arc
- `--location [SLUG]` — focus on a specific location's state log
- *(no argument)* — check the most recently drafted scene

## Pre-Execution Checks

**Check for extension hooks (before analysis)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_continuity` key
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

**Search index** (large projects — optional):
- If `.specify/index/` exists, you MAY query it to locate all draft passages referencing a specific character, location, or world rule before performing the full scan. Especially useful for projects with many drafted scenes.
  > `python scripts/python/index.py query "[character name] [rule or fact]" --type draft --top 10`
  > `python scripts/python/index.py query "[world rule text]" --top 8`
- Use index results to prioritise which `.fountain` files to load in full. The index is an efficiency aid — it does not replace reading the actual draft files for any flagged passage.

## Operating Constraints

**STRICTLY READ-ONLY**: Do not modify any `.fountain` source files. Output findings as a continuity report. Auto-write exceptions are specified per dimension below. Offer additional fixes only when the user explicitly asks.

**Story Bible Authority**: The project constitution (`.specify/memory/constitution.md`) is non-negotiable. Story bible violations in scenes are automatically CRITICAL. If a principle itself needs to change, that requires a separate `speckit.constitution` update followed by the retroactive change protocol.

## Outline

**Goal**: Scan drafted `.fountain` files for continuity violations across story bible, character states, timeline, locations, and world rules. This is the post-draft equivalent of `speckit.analyze` (which is pre-draft only).

1. **Setup**: Run `{SCRIPT}` and parse `FEATURE_DIR`. Resolve target scene(s) from `$ARGUMENTS`. Load all supporting documents.

2. **Draft file inventory**:
   - Scan all `draft/*.fountain` files (or the scoped range from `$ARGUMENTS`)
   - For each file: confirm the Fountain header comment block is present and all required fields are populated (`scene_id`, `scene_name`, `act_phase`, `story_thread`, `story_beat`, `location`, `status`, `constitution_version`)
   - Flag as `MALFORMED` any draft missing the header or with empty required fields — these cannot be reliably analyzed
   - Cross-reference each draft's `scene_id` against `plan.md ## Scene Outline` — report any draft whose `scene_id` has no matching outline entry (`ORPHAN`)
   - Report any outline entry with `status: draft` that has no corresponding `.fountain` file (`MISSING DRAFT`)
   - Report any draft whose `constitution_version` does not match the current `constitution.md` version (`STALE CONSTITUTION`)
   - For every `STALE CONSTITUTION` draft: read the `## Change Log` in `constitution.md` and identify all change entries newer than the draft's `constitution_version`. Match the specific principles changed against the draft content to identify likely violations. Output as the `Constitution Change Impact` table in the report.
   - **Production export inventory** (skip if `format` is `spec` in `constitution.md`):
     - For each draft `.fountain` file, check whether a matching export PDF exists in `export/`:
       - `export/<SCENE_ID>_<SceneName>.pdf`
     - If an export PDF exists, compare its version or timestamp against the `.fountain` draft's `draft_version`. If the draft is newer: flag as `STALE EXPORT`.
     - If no export PDF exists for a drafted scene: flag as `MISSING EXPORT`.
     - Add a **Production Export Inventory** sub-table to the Draft File Inventory section:
       ```
       | Scene ID | Export PDF | Draft version | Export status |
       |---|---|---|---|
       | F1.101 | ✓ | v2 | STALE EXPORT |
       | F1.102 | ✗ | v1 | MISSING EXPORT |
       ```
     - `STALE EXPORT` and `MISSING EXPORT` are WARNING-level. Suggest running `speckit.export` to resync.

3. **Load context**:
   - Read target `.fountain` file(s) from `FEATURE_DIR/draft/` in scene order
   - Read `.specify/memory/constitution.md` — all craft rules and world parameters
   - Read `plan.md` — scene outline (dramatic purpose, story beat, story thread per scene)
   - Read `characters.md` and `characters/[name].md` profiles for all characters present in target scenes
   - Read `locations.md` — canonical slug-line forms, state logs
   - Read `glossary.md` — canonical spelling and usage rules
   - Read `world-building.md` — world rules (WR-NNN)
   - Read `timeline.md` — chronological event order and narrative order
   - Read `subplots.md` and `relationships.md` (if they exist)
   - Read `themes.md` — motif registry and thematic arc

4. **Run continuity checks**:

   **A. Story Bible Compliance** (severity: CRITICAL if violated)
   - Does every scene's action line style match the `action_line_style` from `constitution.md`?
   - Does every scene's dialogue register match `dialogue_register` from `constitution.md`?
   - Do all slug lines in target scenes use `INT./EXT. LOCATION — TIME OF DAY` format, all caps, no camera directions?
   - Are character cues all caps with no titles or honorifics?
   - Are there any camera directions (CLOSE ON, PAN TO, TRACK, WE SEE) embedded in action lines?
   - Are there craft rule violations from `craft-rules.md` not caught by `speckit.checklist`?
   - Are there Anti-pattern (AP-NNN) occurrences from `craft-rules.md`?
   - Are there prohibited Anti-AI flat phrases from `constitution.md` in action lines or dialogue?
   - Does every scene exit before full resolution (off-balance ending rule)?

   **B. Character State Tracking**
   - For each character in the target scenes: what is their state at the START of each scene (information held, emotional state, relationship state, physical condition)?
   - Does the character's state at the START of each scene match the state at the END of the preceding scene?
   - Flag any state jumps (character knows something they could not yet know, is somewhere they could not yet be, or has resolved a conflict that has not happened yet)
   - Compare character behavior in scenes against their profile's behavioral tells and dialogue style
   - **Voice Homogeneity test**: could a scene belonging to AS-1 be mistaken for AS-2 in terms of dialogue register, vocabulary, and rhythm? If yes → WARNING: voice differentiation insufficient.
   - Are AS-1/AS-2/AS-3 story threads still each advancing? If any thread has gone absent for more than one full act → CRITICAL.
   - If `subplots.md` is present: for each `SP-NNN` subplot, compare drafted scene list against the Subplot Beat Sheet. If a subplot's midpoint reversal or darkest moment beat has been reached in the main plot (per scene IDs) but has no drafted scene → CRITICAL. Update the Arc Absence Log rows in `subplots.md` for any act where the subplot is absent.

   **C. Timeline Coherence**
   - Cross-reference scene time-of-day and elapsed time against `timeline.md`
   - Flag any scene where time of day contradicts the preceding scene without a time-passage indicator
   - Flag any scene that assumes backstory events happened at a different time than `timeline.md` records

   **D. Location Consistency**
   - Check that all slug lines in the target scenes use the canonical slug-line form from `locations.md`
   - Check that the location's state at the start of each scene matches its state at the end of the preceding scene (from the state log in `locations.md`)
   - Flag any physical detail that contradicts the location's visual identity
   - For each `LOC-NNN` location: if a location appears in 2+ scenes and the primary sensory anchor is absent from all of them → WARNING.
   - Do location State Log entries in `locations.md` match the prose? If a State Log row says a location changed state at scene X, do all scenes set there after scene X reflect that change? Mismatch → CRITICAL.

   **E. Glossary & Spelling Consistency**
   - Check all proper nouns and invented terms in action lines and dialogue against `glossary.md`
   - Flag any deviation from canonical spelling, capitalization, or usage rules
   - Auto-append any detected mismatch to the **Consistency Log** in `glossary.md` (date, scene ID, error, correct form). This is the only auto-write this dimension performs.

   **F. World Rule Violations**
   - Check action and dialogue against all WR-NNN rules in `world-building.md`
   - Flag any event, statement, or action that violates a world rule

   **G. Chekhov Item Tracking**
   - For each Chekhov item introduced in the target scenes: is it registered in `spec.md` or `glossary.md`?
   - For each Chekhov item approaching its designated pay-off scene: verify it has been properly established

   **H. Relationship State Continuity** *(skip entirely if `relationships.md` is absent)*
   - For each `REL-NNN` block in `relationships.md`: compare the Phase Tracker rows against the drafted scenes that fall in each act. Does the screenplay reflect the power balance, trust level, and character beliefs declared for that phase? Contradiction → CRITICAL.
   - Does any drafted scene portray a character knowing something about their relationship that, per the Phase Tracker, they shouldn't know yet? (information leak across relationship phases) → CRITICAL.
   - Does any drafted scene between the two characters of a `REL-NNN` pair contradict the communication pattern declared in the Relationship Brief (register, deflection strategy, what they never say)? → WARNING.
   - If the relationship has a resolution beat mapped to a scene ID that has been drafted: does the screenplay honor the declared resolution type (resolved / fractured / transformed / ongoing)? Mismatch → CRITICAL.
   - Auto-update the `Scene evidence` column in the Phase Tracker table of `relationships.md` for any phase whose scene IDs have now been drafted. This is the only auto-write this dimension performs.

   **I. Thematic Motif Tracking**
   - Load `themes.md`. If not present, emit: `NOTE: themes.md not found — thematic drift analysis skipped.` and skip this dimension entirely.
   - Are motifs from `themes.md` appearing at the planned scenes?
   - For each `MO-NNN` motif in the Motif Registry: count actual occurrences across all drafted scenes in scope. If a motif has 0 occurrences in any full drafted act → CRITICAL. If a motif recurs identically with no transformation across 2+ consecutive appearances → WARNING ("motif repetition without escalation").
   - Are motifs being expressed through action/image, not on-the-nose dialogue?
   - For each `SY-NNN` symbol: verify the object's physical state and ownership are consistent across all draft files where it appears.
   - Flag any scene that states the theme in dialogue (thematic drift).
   - Auto-append any detected issues to the **Thematic Drift Log** table in `themes.md` (date, scene ID, issue, severity). This is the only auto-write this dimension performs.

   **J. Series Canon Compliance** *(skip entirely if `plan.md` Series Position is `standalone` or `series/series-bible.md` does not exist)*
   - Load `series/series-bible.md`. If not found and series position is not standalone → CRITICAL.
   - For each `SC-NNN` world rule: does any drafted scene explicitly contradict it? → CRITICAL.
   - For each `STC-NNN` continuity constraint whose `Must hold from` value ≤ this project's series position: does any drafted scene portray a character knowledge state, relationship status, or world fact that violates the constraint? → CRITICAL.
   - For each named entity in `## Named Entity Registry`: does any drafted scene portray that entity in a state that contradicts the registry's canonical value at the opening of this project? → CRITICAL.
   - Does any `OPEN` row in `## Known Contradictions` reference this project? → CRITICAL — cite the code; must be resolved before continuing to draft.
   - Auto-update the latest row in each character's `## X. Series Arc State` table in `characters/[name].md` to reflect the furthest drafted scene's closing state. This is the only auto-write this dimension performs.

5. **Output structured report**:
   - Save to `FEATURE_DIR/continuity-report.md` (append if file exists)

   ```
   ## Continuity Analysis Report

   ### Draft File Inventory
   | File | scene_id | Status | Issues |
   |---|---|---|---|
   | draft/F1.101_Opening.fountain | F1.101 | OK / MALFORMED / ORPHAN / STALE CONSTITUTION | [detail] |

   ### Constitution Change Impact
   <!-- Present only when one or more drafts are STALE CONSTITUTION. Omit if none. -->
   | Draft | Draft version | Changes since | Likely violations | Action |
   |---|---|---|---|---|
   | draft/F1.101_Opening.fountain | v1.0 | v1.1: Added prohibited phrase "hollow ache" | Check for "hollow ache" in action/dialogue | Revise or clear |

   ### CRITICAL Issues (story bible violations or blocking continuity errors)
   - [issue] — [scene ID + line context] — [remediation suggestion]

   ### WARNINGS (quality risks, addressable in revision)
   - [issue] — [scene ID + line context] — [suggestion]

   ### PASS (dimensions with no issues)
   - [dimension]: OK

   ### Summary
   CRITICAL: N | WARNINGS: N | PASS: N | Malformed: N | Orphan: N | Missing: N | Stale constitution: N | Stale export: N
   Recommended action: [continue drafting / revise flagged scenes (`speckit.revise <scene_id>`) / run retroactive change protocol / update series-bible.md]
   ```

6. **Agent context update**: Run the agent script to refresh the story context file with the current continuity state.

7. **Check for extension hooks (after analysis)**:
   - Look for `hooks.after_continuity` in `.specify/extensions.yml`. Process as standard hook block. Skip silently if absent.

8. **Optional remediation plan**: Only if the user explicitly requests it, list the specific file edits needed to resolve CRITICAL issues. User must approve before any editing commands are invoked.
