---
description: Screenplay format compliance audit — slug line syntax, action line length, camera direction detection, parenthetical policy, transitions, title page, and Fountain export readiness.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Polish After Format Fix
    agent: speckit.polish
    prompt: Run a polish pass on these scenes after fixing format issues
    send: true
  - label: Export Script
    agent: speckit.export
    prompt: Export the formatted script to Fountain and PDF
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[SCENE_ID]` or `[SCENE_ID_RANGE]` — audit a specific scene or range
- `--all` — audit all drafted scenes (full script format pass)
- `--title-page` — check or generate the title page block only
- *(no argument)* — audit the most recently modified scene

## Outline

**Goal**: Audit Fountain scene files for industry-standard screenplay format compliance. This is a structural formatting check — it does not evaluate prose quality or story content. Use `speckit.checklist` for content quality gates and `speckit.polish` for prose-level improvements.

> **Tutorial-video format**: If `FORMAT` is `tutorial-video` in `constitution.md`, the standard Fountain spec-script audit (slug lines, camera directions, transitions, character cues) does **not** apply. Instead, perform a tutorial script audit: check that each segment file has a `SEGMENT:` header, `NARRATION:` and `VISUAL:` blocks, any `OVERLAY:` callouts are present where specified in `plan.md`, and runtime estimates are noted. Then stop and report — do not continue with steps C, D, E, or F below.

**Scope**: Slug lines, action line length, camera directions, parenthetical syntax, transition policy, character cue format, title page block. All checks are read-only against source files.

1. **Setup**: Parse `FEATURE_DIR`. Resolve target scene(s) from `$ARGUMENTS`.

2. **Load format rules**:
   - Read `.specify/memory/constitution.md` — extract: action_line_style, approved transitions, format (feature/pilot/etc.), language
   - Read `.specify/memory/craft-rules.md` — extract FR-NNN format rules and approved overrides

3. **Run format audit** across six categories:

   **A. Slug Lines**
   - Every scene heading must match the pattern: `INT./EXT. LOCATION — TIME OF DAY` (or `INTERCUT` / `MONTAGE:` / `SERIES OF SHOTS:` where applicable)
   - Flag: missing INT./EXT. designation, lowercase location names, missing time of day, inconsistent location names (same location written differently — flag as glossary mismatch)
   - Cross-check: compare all location names against `locations.md` canonical slug-line forms. Flag any discrepancy.

   **B. Action Line Length**
   - Enforce line block limits per `action_line_style`:
     - `lean`: maximum 2-line blocks
     - `dense`: maximum 3-line blocks
     - `poetic`: no hard limit, but blocks > 5 lines flagged for author attention
   - Flag all blocks that exceed the limit with line reference

   **C. Camera Directions**
   - **Skip this check entirely when `FORMAT` is `tutorial-video`** — camera direction cues (CLOSE ON, ZOOM TO, OVERLAY, etc.) are required in tutorial scripts and must not be flagged.
   - For all other formats: detect and flag all embedded camera directions in action lines:
     - CLOSE ON / CLOSE-UP / CU / ECU
     - PAN TO / PAN / TILT
     - WIDE ON / WIDE SHOT / WS / ESTABLISHING
     - TRACKING SHOT / DOLLY / CRANE / AERIAL
     - SLOW MOTION / FAST MOTION
   - These belong in the director's shooting script, not the spec. Flag each with location and suggested rewrite as action description.

   **D. Parentheticals**
   - **Tutorial-video format**: parentheticals may be used as on-screen instruction cues (e.g., `(highlight button)`, `(zoom to terminal output)`, `(show error state)`). Do not flag these. Only flag parentheticals longer than 15 words.
   - **All other formats**:
   - Flag: parentheticals longer than 5 words
   - Flag: more than one parenthetical per speech
   - Flag: parentheticals used as blocking directions ("moving to the window", "picks up phone")
   - Flag: parentheticals that duplicate what the dialogue already communicates ("angrily" when dialogue is already angry)

   **E. Transitions**
   - Check all transition lines (lines in all caps followed by colon: e.g., `CUT TO:`, `DISSOLVE TO:`)
   - Compare against approved transitions in `constitution.md § IV FR-008`
   - Flag any transition not explicitly approved. Suggest removal or replacement with `SMASH CUT:` (the default approved transition).
   - Check: `FADE IN:` at script start and `FADE OUT.` at script end are present

   **F. Character Cue Format**
   - All character cues must be in ALL CAPS, centered (in Fountain: preceded by proper whitespace)
   - Flag: character names in mixed case in cues
   - Flag: honorifics in cues (DR., MR., MRS., OFFICER, etc.) — use bare name
   - Flag: extensions other than (V.O.) and (O.S.) without approval
   - Flag: `(CONT'D)` in cues — not needed in spec drafts

4. **Title page check** (`--title-page` flag or full `--all` audit):
   - Check for a Fountain title page block at the start of the assembled script (when using `--all`)
   - Required fields: Title, Written by, Contact (if included)
   - Flag if missing when `--all` is used and the script appears to be a complete draft

5. **Output the audit report**:
   - Save to `FEATURE_DIR/format-report.md`
   - Structure: Summary table (category → issue count), then detailed findings with line references
   - Each finding: category, line/scene reference, description, recommended fix

6. **Report**: Output format-report.md path, issue count by category, count of auto-fixable vs. requires-author-review items, and recommended handoff.
