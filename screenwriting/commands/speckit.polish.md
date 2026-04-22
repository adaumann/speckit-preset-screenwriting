---
description: Final line-pass on drafted scenes — action line compression, unfilmable removal, parenthetical audit, on-the-nose dialogue, voice consistency, and anti-pattern sweep.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Export Script
    agent: speckit.export
    prompt: Export the polished scenes to Fountain and PDF
    send: true
  - label: Run Format Check
    agent: speckit.format
    prompt: Run a final format compliance check after polishing
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[SCENE_ID]` — polish a specific scene (e.g., `F2.201`)
- `[SCENE_ID_RANGE]` — polish a range (e.g., `F2.201–F2.205`)
- `--all` — full script polish pass (all scenes in draft order)
- *(no argument)* — polish the most recently drafted scene

## Pre-Execution Checks

**Check for extension hooks (before polish)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, look for entries under `hooks.before_polish`. Process as standard hook block. Skip silently if absent.

## Outline

**Goal**: Run a final line-level polish pass on drafted Fountain scenes. Enforce craft rules from `constitution.md` and `craft-rules.md`. Output a polished `.fountain` file with changes tracked as Fountain comments.

**Scope**: This command addresses *line-level* craft — format compliance, action prose quality, dialogue subtext, and style consistency. It does NOT restructure scenes or rewrite plot. Use `speckit.revise` for structural or story-level rewrites.

1. **Setup**: Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`. Resolve target scene(s) from `$ARGUMENTS`.

2. **Load context**:
   - Read target `.fountain` file(s) from `FEATURE_DIR/draft/`
   - Read `.specify/memory/constitution.md` — action_line_style, dialogue_register, format
   - Read `.specify/memory/craft-rules.md` — full FR/SR/DR/STR rules, anti-patterns (AP-NNN), approved overrides
   - Read `characters/[name].md` for each character who appears in the scene — extract: speech patterns, prohibited phrases, lines they would never say, voice signature

3. **Polish Pass — Action Lines**:
   - **Action block compression**: Reduce all action blocks exceeding the limit for `action_line_style` (lean: 2 lines, dense: 3 lines). Cut every word that does not add visual or behavioral information. No "filler" action ("He takes a breath", "She looks at him").
   - **Unfilmable removal**: Find and remove all descriptions of internal states ("She feels a sudden dread"), unfilmable knowledge ("Little does he know"), and authorial intrusion. Replace with external behavior or cut.
   - **Verb upgrade**: Replace "is" + adjective constructions in action lines with active behavioral verbs where possible. "The room is messy" → "Takeout boxes crowd every surface."
   - **Present tense audit**: All action lines must be in active present tense. Flag and correct any past tense slippage.

4. **Polish Pass — Dialogue**:
   - **On-the-nose sweep**: Flag any speech where a character states exactly what they want, feel, or think. Suggest subtext-loaded alternatives. Do not rewrite without flagging.
   - **Parenthetical audit**: Remove parentheticals that describe what the dialogue itself already communicates. Remove any longer than 5 words. Maximum one per speech — remove extras.
   - **Voice consistency**: Check each character's dialogue against their `characters/[name].md` speech pattern and vocabulary profile. Flag speeches that sound like the wrong character.
   - **Name-in-address**: Flag any scene where characters address each other by name more than once. Suggest cuts.
   - **"As you know, Bob" sweep**: Flag any dialogue that has a character explaining facts to someone who already knows them.

5. **Polish Pass — Format**:
   - **Camera direction removal**: Remove all embedded camera directions in action lines (CLOSE ON, PAN TO, WIDE ON, etc.). Rewrite the image as action-line description.
   - **Transition audit**: Remove all transitions not approved in `constitution.md § IV FR-008`. Leave only approved transitions.
   - **Anti-pattern sweep**: Check against the AP-NNN anti-patterns registered in `craft-rules.md`. Flag each occurrence with the anti-pattern ID.

6. **Output the polished file**:
   - Save as `draft/<SCENE_ID>_<SceneName>_v{N}.fountain` (increment version)
   - Update the `status` field in the header block to `polished`
   - Update `draft_version` to the new number
   - Add a Fountain block comment at the top of the file listing all changes made:
     ```
     /*
     POLISH PASS — v{N}
     Date: [DATE]
     Action line changes: N
     Dialogue changes: N
     Format changes: N
     Items flagged for author review: N
     */
     ```

7. **Report**: Output the polished file path, change count by category, items flagged for author review (changes the agent suggests but did not apply), and any anti-patterns found and flagged.
