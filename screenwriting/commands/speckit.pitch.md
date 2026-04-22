---
description: Generate a pitch document from the screenplay brief and synopsis — logline, premise, tone/comps, character overview, story overview, writer's statement, and submission tracker.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Generate Coverage
    agent: speckit.coverage
    prompt: Run self-coverage on this screenplay before submission
    send: true
  - label: Generate Synopsis
    agent: speckit.synopsis
    prompt: Generate a submission-ready synopsis for this screenplay
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[RECIPIENT]` — personalize for a specific company, producer, or competition (e.g., "A24", "Sundance Screenplay Lab")
- `--update-tracker` — update the submission tracker in `pitch-deck.md` with a new submission entry
- `--logline-only` — output only the polished logline, no full pitch document
- *(no argument)* — generate or update the full pitch document

## Pre-Execution Checks

**Check for extension hooks (before pitch generation)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, look for entries under `hooks.before_pitch`. Process as standard hook block. Skip silently if absent.

## Outline

**Goal**: Generate or update `pitch-deck.md` from `spec.md`, `synopsis.md`, and `constitution.md`. The pitch document is industry-facing — it must be clean, confident, and market-aware. It is NOT a synopsis; it is a sales document.

1. **Setup**: Parse `FEATURE_DIR`. Load:
   - `spec.md` — logline, premise, character arcs, genre conventions, comparables
   - `synopsis.md` — one-page synopsis (required) and full synopsis (if available)
   - `.specify/memory/constitution.md` — format, medium, budget tier, language, author name
   - `pitch-deck.md` (if it exists — preserve the submission tracker)

2. **Check prerequisites**:
   - If `spec.md` does not exist: stop. `→ Run /speckit.specify first.`
   - If `synopsis.md` does not exist: warn. `⚠️ synopsis.md missing. Run /speckit.synopsis for a stronger pitch. Proceeding with premise from spec.md.`
   - If `constitution.md` author name is `[PLACEHOLDER]`: prompt the user to enter author name.

3. **Generate or update `pitch-deck.md`**:

   **Logline** (from `spec.md` — review and sharpen):
   - Must be one sentence, active present tense
   - Formula: protagonist + external goal + obstacle + stakes
   - No character names — use role description (e.g., "a disgraced detective", "the last translator")
   - Maximum 40 words
   - If the logline from `spec.md` is weak (passive, vague, > 40 words), generate an improved version and offer it to the user

   **Premise** (2 short paragraphs):
   - First paragraph: world + protagonist + dramatic question
   - Second paragraph: stakes and why now
   - No subplot. No act structure. Present tense. 100–150 words total.

   **Tone & Comparables**:
   - Two or three comparable titles in a table: title, year, medium, relevance note
   - Rule: one film the reader has definitely heard of, one that is current (last 5 years), one non-obvious that signals sophistication
   - If user specified `[RECIPIENT]`, lean the comps toward that recipient's catalog or taste profile

   **Characters** (3–5 short paragraphs, one per major character):
   - Lead character first: one paragraph, visual/behavioral description, dramatic function, arc direction
   - Supporting characters: one short paragraph each
   - No character analysis — these are sales descriptions. Vivid, cinematic.
   - Draw from `characters/[name].md` visual signature, dominant trait, key contradiction

   **Story Overview**:
   - Feature: three short paragraphs following three-act shape. Present tense. Ending revealed.
   - TV pilot: cold open setup → act one + rising action → climax/resolution + series question launched. Present tense. Ending revealed.
   - 200–350 words total. Not a beat sheet — a vivid prose summary.

   **Season Arc** (TV only, 100–150 words):
   - What does Season 1 build toward?
   - What series question does the finale answer?
   - What remains open for Season 2?

   **Writer's Statement** (150–250 words):
   - Why this story, why now, why this writer
   - Thematic hook — what the story is really about (not the plot)
   - Voice — distinctive personal angle, not generic enthusiasm
   - If user has not provided source material for this section, generate a placeholder and flag it: `[NEEDS AUTHOR INPUT: writer's statement]`

   **About the Writer** (60–100 words):
   - From `constitution.md § VIII Author Information`
   - If not filled: flag `[NEEDS AUTHOR INPUT: bio]` and suggest running `/speckit.bio`

4. **Submission tracker** (preserve existing rows; only add new entry with `--update-tracker`):
   - Columns: recipient, format, date submitted, status, notes
   - If `--update-tracker` is used: prompt for recipient name, submission format (email / portal / contest), and date

5. **Personalization** (if `[RECIPIENT]` was specified):
   - Adjust comps to match recipient's known preferences or catalog
   - Add a brief personalization note at the top of the document: `<!-- Personalized for [RECIPIENT] -->`
   - Flag any generic placeholder sections that need personalization

6. **Report**: Output the path to `pitch-deck.md`, sections generated or updated, items flagged for author input, and recommended handoff.
