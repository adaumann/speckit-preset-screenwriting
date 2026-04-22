---
description: Export the screenplay to Fountain (assembled), Final Draft XML (.fdx), or PDF. Assembles all drafted scenes into a single file in scene order, generates a title page, and validates Fountain syntax before export.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
handoffs:
  - label: Run Format Check
    agent: speckit.format
    prompt: Run a format check on the assembled Fountain file before export
    send: true
  - label: Generate Coverage
    agent: speckit.coverage
    prompt: Generate self-coverage for the assembled script
    send: true
  - label: Build Pitch Document
    agent: speckit.pitch
    prompt: Generate a pitch document to accompany the exported script
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- `--format fountain` — export assembled Fountain file only (default)
- `--format fdx` — export to Final Draft XML format
- `--format pdf` — export to PDF via Afterwriting CLI
- `--format all` — export all three formats
- `--scenes [LIST]` — export only specific scenes (e.g. `--scenes F.001,F.002,F.003`)
- `--acts [N]` — export only scenes from act N
- `--dry-run` — assemble and validate without writing output files
- `--no-title-page` — skip title page generation

---

## Purpose

`speckit.export` assembles individual scene `.fountain` files into a single complete screenplay, generates a title page, validates Fountain syntax, and produces the final output in the requested format.

**Output files**:
- `FEATURE_DIR/draft/assembled/[TITLE].fountain`
- `FEATURE_DIR/draft/assembled/[TITLE].fdx`
- `FEATURE_DIR/draft/assembled/[TITLE].pdf`

---

## Execution Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`, `FEATURE_SPEC`.

Load:
- `tasks.md` — scene order (canonical sequence for assembly)
- `spec.md` — title, format, author
- `constitution.md` — format parameters
- All `.fountain` files from `FEATURE_DIR/draft/`

---

### Step 2 — Validate Scene Coverage

Check which scenes in `tasks.md` have corresponding `.fountain` files:

```
SCENE COVERAGE
━━━━━━━━━━━━━━
Total scenes in tasks.md : [N]
Scenes with .fountain file: [N]
Missing scenes            : [list SCENE_IDs]
```

If any scenes are missing and `--scenes` or `--acts` scope flags are not set:
- Warn: "Assembly will include [N] of [N] scenes. Proceed? (y/n)"
- If no: abort and list the missing scene IDs

---

### Step 3 — Assemble Fountain File

Assembly order: use scene sequence from `tasks.md` (ordered by SCENE_ID prefix: F.001, F.002, ...).

For each scene:
1. Strip the Fountain header comment block (`/* ... */`)
2. Append scene content
3. Separate scenes with a single blank line

Generate title page at the top:
```
Title: [TITLE]
Credit: Written by
Author: [AUTHOR_NAME]
Source: [SOURCE, if adapted — omit if original]
Draft date: [DATE]
Contact: [CONTACT from constitution.md § VIII]
```

If `--no-title-page` flag: skip title page.

---

### Step 4 — Fountain Validation (dry-run or pre-export)

Check the assembled file for common Fountain errors:
- Scene headings not starting with INT. / EXT. / INT./EXT. / EST. / I/E (flag as WARNING)
- Character cues with no following dialogue or parenthetical (flag as WARNING)
- Transition lines not ending in TO: (flag as NOTE)
- Dual dialogue blocks not properly formatted (flag as WARNING)
- Page count estimate (1 page ≈ 55 lines of formatted Fountain)

Output validation report. If `--dry-run`: stop here.

---

### Step 5 — Run Export Script

Call the export script:

```
python scripts/python/export.py \
  --input [ASSEMBLED_FOUNTAIN_PATH] \
  --format [fountain|fdx|pdf|all] \
  --output FEATURE_DIR/draft/assembled/ \
  --title "[TITLE]"
```

The script handles:
- Fountain: write the assembled file as-is
- FDX: convert Fountain structure to Final Draft XML via fountain-to-fdx conversion
- PDF: call Afterwriting CLI (`afterwriting --source [file] --pdf [output]`)

---

### Step 6 — Report

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  EXPORT COMPLETE — [TITLE]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Scenes assembled  : [N]
Estimated pages   : [N]
Format(s) exported:
  ✓ Fountain → [path]
  ✓ FDX      → [path]
  ✓ PDF      → [path]

Validation warnings: [N]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
