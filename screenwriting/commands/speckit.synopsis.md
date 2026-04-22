---
description: Generate a submission-ready synopsis from the screenplay — one-page and full act-by-act for features; pilot synopsis and season arc overview for TV.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Generate Pitch Document
    agent: speckit.pitch
    prompt: Generate the pitch document using this synopsis
    send: true
  - label: Generate Coverage
    agent: speckit.coverage
    prompt: Generate self-coverage using this synopsis and the drafted screenplay
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `--one-page` — generate or regenerate the one-page synopsis only
- `--full` — generate or regenerate the full synopsis only
- `--tv` — generate the TV pilot synopsis + season arc overview (auto-detected from constitution.md if not specified)
- *(no argument)* — generate both one-page and full synopsis (feature) or pilot + season arc (TV)

## Outline

**Goal**: Generate or update `synopsis.md` from `plan.md`, `spec.md`, and the drafted `.fountain` files (if available). The synopsis is a sales document — present tense, third person, ending revealed. Not a beat sheet.

**Synopsis rules**:
- Present tense, active voice
- Third person for all characters
- **Ending is always revealed** — omitting it is amateurish in a professional submission context
- No subplot unless it is essential to understanding the A-story
- Prose paragraphs only — no bullet points, tables, or beat labels
- Emotional journey visible: the reader must feel the arc, not just follow the plot

1. **Setup**: Parse `FEATURE_DIR`. Detect format from `constitution.md` (feature / pilot / TV / stage play).

2. **Load context**:
   - `spec.md` — logline, premise, character arcs, opening/closing image
   - `plan.md` — structure map, scene outline, beat sheet
   - `.fountain` files from `draft/` (if available) — cross-reference to ensure synopsis matches what was actually written
   - `.specify/memory/constitution.md` — format, act structure, page_count_target

3. **Generate the one-page synopsis** (250–350 words):

   **Feature (three paragraphs)**:
   - Paragraph 1 (Act I): World, protagonist, inciting incident. End with the point-of-no-return decision.
   - Paragraph 2 (Act II): The confrontation — key reversals, midpoint shift, B-story intersection, All Is Lost.
   - Paragraph 3 (Act III): Climax, resolution, ending — fully revealed.

   **TV pilot (three paragraphs)**:
   - Paragraph 1: Cold open + setup + inciting incident
   - Paragraph 2: Rising action + complications + act two midpoint
   - Paragraph 3: Climax + resolution + series question launched (the hook that makes the reader want to see episode 2)

   **Stage play**:
   - Paragraph 1 (Act I): Setup through end of Act I curtain
   - Paragraph 2 (Act II): Rising action through climax
   - Paragraph 3: Resolution and final image

4. **Generate the full synopsis** (600–1,000 words):

   **Feature** (4 paragraphs):
   - Act I with inciting incident and act turn
   - Act II-A with midpoint
   - Act II-B with All Is Lost and dark night of the soul
   - Act III with climax, resolution, closing image
   - Include B-story arc milestones
   - Include key character arc beats

   **TV pilot** (4 paragraphs, same structure plus):
   - Note which relationships, conflicts, and questions are LEFT OPEN for the series (series question)
   - Note the season arc direction launched by the pilot

5. **Season arc overview** (TV only, 100–200 words):
   - What does Season 1 build toward?
   - What question does the season finale answer?
   - What series question remains open for Season 2 or beyond?
   - Draw from `series/series-bible.md` if it exists, or from `spec.md` Series Parameters

6. **Save to `synopsis.md`** using `synopsis-template.md` as the structure. Preserve any existing content in the Query Notes section.

7. **Report**: Output synopsis.md path, word counts for each section, and recommended handoff.
