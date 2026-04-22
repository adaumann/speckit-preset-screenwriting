---
description: Glossary management — add terms, resolve inconsistencies, update slug-line canonical forms, and audit all drafted scenes for terminology violations.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
handoffs:
  - label: Run Continuity Check
    agent: speckit.continuity
    prompt: Run a full continuity check to verify glossary rules are applied across all scenes
    send: true
  - label: Run Polish Pass
    agent: speckit.polish
    prompt: Run a polish pass to fix terminology inconsistencies flagged in the glossary
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — show glossary status (term count, open violations)
- `add [term]` — add a new term to the glossary
- `resolve [violation number]` — mark a consistency violation as fixed
- `audit` — scan all drafted `.fountain` files for terminology inconsistencies (read-only)
- `audit [SCENE_ID]` — audit a specific scene

---

## Purpose

`speckit.glossary` maintains `glossary.md` as the canonical reference for all invented terms, proper nouns, location names, and usage rules. Screenplay scripts require precise consistency: a location name in a slug line must always match its canonical form; character names must be spelled and capitalized consistently in cues and action lines.

---

## Execution Steps

### Status mode (no argument)

Load `glossary.md`. Report:
- Total terms registered (by section: I Invented Terms / II Characters & Organizations / III Locations / IV Usage Rules)
- Open violations in Consistency Log (Fixed: No count)
- `[NEEDS CLARIFICATION]` token count
- Any locations with no canonical slug-line form registered yet

---

### `add [term]` mode

1. Check if `glossary.md` exists in `FEATURE_DIR`. If not, create from `glossary-template.md`.
2. Ask (unless term context is clear from `$ARGUMENTS`):
   - "What type is this term?" (invented word / character name / location / organization / usage rule)
   - "What is the canonical spelling (exact, case-sensitive)?"
   - "What does it mean in the world of this script?"
   - For locations: "What is the canonical slug-line form?" (e.g., `INT. POLICE PRECINCT — NIGHT`)
   - "Which scene first uses this term?"
   - "Are there prohibited variant forms?"
3. Add the entry to the appropriate section of `glossary.md`.
4. Report: entry added, section, scene reference.

---

### `resolve [N]` mode

1. Find violation entry N in `glossary.md ## Consistency Log`.
2. Mark `Fixed: Yes`.
3. If the violation was found in a drafted `.fountain` file: note that `speckit.revise` or `speckit.polish` should be used to correct the file.

---

### `audit` mode (read-only)

1. Load `glossary.md`. Extract all canonical forms and prohibited variants.
2. Load target `.fountain` file(s) from `FEATURE_DIR/draft/`.
3. For each term in `glossary.md`:
   - Search all action lines and dialogue for variant spellings, prohibited forms, or missing slug-line canonical forms
   - For location slug lines: compare against canonical slug-line form in `glossary.md § III`
   - Flag every violation with scene ID, line context, and the canonical form that should be used
4. Output audit report. Do not modify any files.
5. For each violation found: offer to add it to `glossary.md ## Consistency Log` (with user confirmation).
