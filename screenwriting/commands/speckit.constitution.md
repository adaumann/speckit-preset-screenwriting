---
description: Create or update the screenplay story bible — format, medium, act structure, style parameters, and craft rules propagated to all dependent documents.
handoffs:
  - label: Create Screenplay Brief
    agent: speckit.specify
    prompt: Create a screenplay brief for...
  - label: Build Structure Plan
    agent: speckit.plan
    prompt: Build the structure plan for this screenplay
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before story bible update)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_constitution` key
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

## Outline

**Goal**: Create or update `.specify/memory/constitution.md` (the Screenplay Story Bible) from user input or inference from existing project files.

### Execution steps

1. **Load existing constitution** (if present): Read `.specify/memory/constitution.md`. Identify all `[NEEDS CLARIFICATION]` and `[PLACEHOLDER]` tokens that still require resolution.

2. **Determine format and medium** — ask the user if not already set:

   > "What are you writing?
   > (a) **feature film** — 90–120 pages, three-act structure or Save the Cat
   > (b) **TV pilot** — 25–65 pages, series setup
   > (c) **limited series** — 4–8 episodes, arc closes in one season
   > (d) **television episode** — 25–65 pages, ongoing series
   > (e) **short film** — under 30 pages
   > (f) **stage play** — 90–130 pages, theatrical format
   > (g) **tutorial / educational video** — structured instructional content; A/V split narration + screen recording or on-camera presenter"

3. **Determine act structure** — ask if not already set:

   For **feature**: 
   > "(a) **three-act** — classic setup/confrontation/resolution
   > (b) **save-the-cat** — 15-beat STC structure
   > (c) **five-act** — Shakespearean or network TV drama structure"

   For **TV pilot/episode**: 
   > "(a) **tv-pilot** — cold open + acts + tag
   > (b) **network-episode** — 5-act with act outs (broadcast)
   > (c) **cable-episode** — 2-act, less rigid"

   For **stage play**: two-act default.

   For **tutorial / educational video**: set `ACT_STRUCTURE` to `tutorial-segments`. Do not ask for act structure — skip to Step 3 (medium derivation).

3. **Derive and write `[MEDIUM]`** — do not ask separately; infer from the format answer and write it to the frontmatter:
   - feature / short → `film`
   - pilot / limited-series / episode → `television`
   - web-series-episode → `digital`
   - social-short → `digital`
   - stage-play → `theater`
   - tutorial-video → `digital`

   **Derive and write `[ASPECT_RATIO]`** — infer from format; do not ask:
   - feature / pilot / episode / limited-series / web-series-episode / short → `16:9`
   - social-short → `9:16`
   - stage-play / audio-drama → `N/A`
   - tutorial-video → `16:9` (override to `9:16` for short-form platforms if user specifies)
   (User may override manually in § I after generation.)

4. **Fill the Story Bible fields** — work through each `[NEEDS CLARIFICATION]` token. Gather values from user input in `$ARGUMENTS`, inference from existing `spec.md`, or direct questions. Fields to resolve:

   > **Tutorial-video shortcut**: If `FORMAT` is `tutorial-video`, skip the following fields entirely — they are not applicable:
   > `[DRAMATIC_QUESTION]`, `[THEME]`, `[BUDGET_TIER]`, Series parameters (Network/Platform, Season arc, Series engine, Pilot dual function, Episode count), Per-Character Voice Reference.
   > Instead ask for: `[LEARNING_OBJECTIVE]`, `[SKILL_LEVEL]` (beginner / intermediate / advanced), `[NARRATION_STYLE]` (voiceover / on-camera / mixed), `[PLATFORM]` (YouTube / Vimeo / LMS / internal), `[RUNTIME_TARGET]`.

   - `[AUTHOR_NAME]` — the writing byline (used by `speckit.pitch` and `speckit.export`). Ask if not set.
   - `[AUTHOR_BIO_SHORT]` — "TODO(AUTHOR_BIO_SHORT): Provide short bio."
   - `[AUTHOR_BIO_LONG]` — "TODO(AUTHOR_BIO_LONG): Provide long bio."
   - `[COPYRIGHT]` — "TODO(COPYRIGHT): Provide copyright holder and year."
   - `[LANGUAGE]` — BCP-47 short code. Ask the user: *"Script language? Use 2-letter code: `en` (English), `de` (German), `fr` (French), `es` (Spanish), `it` (Italian), `nl` (Dutch), `pt` (Portuguese), `zh` (Chinese), `ja` (Japanese), `ko` (Korean). Default: `en`"*. Write the short code only — never the full language name.
   - `[DRAMATIC_QUESTION]` — "TODO(DRAMATIC_QUESTION): Define the central dramatic question."
   - `[THEME]` — "TODO(THEME): Define the central theme."
   - `[FORMAT]` — feature / pilot / limited-series / episode / web-series-episode / short / social-short / stage-play
   - `[MEDIUM]` — film / television / digital / theater / audio-drama
   - `[ASPECT_RATIO]` — derived automatically in Step 3; confirm with user if social-short or stage-play
   - `[ACT_STRUCTURE]` — from step 3 above
   - `[PAGE_COUNT_TARGET]` — infer from format (feature: 110, pilot: 55, episode: 44, stage-play: 110). Ask to confirm.
   - `[ACTION_LINE_STYLE]` — ask:
     > "(a) **lean** — maximum 2 lines per action block, punch cuts, kinetic
     > (b) **dense** — 3–4 lines, richer environment, character interiority through behavior
     > (c) **poetic** — lyrical, fragmented, literary screenplay tradition"
   - `[STYLE_MODE]` — ask immediately after action line style:
     > "Do you have a produced script or draft excerpt that defines your target style?
     > (a) **rule-based** — no reference script; action line style + craft rules govern all writing (default)
     > (b) **reference-script** — you have a script excerpt to paste as the style anchor"
     If the user chooses **(b)**: prompt them to paste 1–3 pages into `§ III-C Reference Script Sample` of `constitution.md`, then run style marker extraction and populate the Extracted Style Markers table in § III-C.
   - `[DIALOGUE_REGISTER]` — ask:
     > "(a) **naturalistic** — overlapping, incomplete, realistic speech patterns
     > (b) **heightened** — stylized, theatrically shaped, Sorkin/Mamet
     > (c) **genre-styled** — genre-specific conventions (procedural cadence, noir monologue, etc.)"
   - `[BUDGET_TIER]` — ask:
     > "(a) **micro** — one location, minimal cast, practical
     > (b) **low** — limited locations, small cast, festival circuit
     > (c) **mid** — standard studio/streaming indie
     > (d) **high** — VFX-heavy, large cast, period or sci-fi
     > (e) **tentpole** — franchise, extensive VFX, global cast"
   - `[GENRE]`, `[TONE]` — from `spec.md` or ask
   - `[DRAMATIC_QUESTION]` — one sentence, the story's structural spine
   - `[THEME]` — stated as a question, not an answer
   - **Series parameters** (if TV): ask for each field that is still `[NEEDS CLARIFICATION]`:
     - **Network/Platform target** — e.g., HBO, Netflix, ABC, BBC, FX, Apple TV+. Affects episode length, content rating, tone.
     - **Episode format** — e.g., `"60-minute drama, 5-act structure"` or `"30-minute comedy, 2-act, no laugh track"`. Write to `[EPISODE_FORMAT]`.
     - **Season arc** — the overarching question Season 1 answers. One sentence.
     - **Series engine** — what makes this a show and not a movie; the renewable engine of conflict that could run for multiple seasons.
     - **Pilot dual function** — two answers:
       - Standalone story the pilot tells (resolved within the episode)
       - Series question the pilot opens (unresolved, drives Season 1)
     - **Episode count (Season 1)** — the intended order count.

5. **Fill craft rule sections**: After all fields are resolved, ensure § IV Craft Rules in `constitution.md` is populated with the FR/SR/DR/STR rule sets (copy from `craft-rules-template.md` defaults if not already present). Add any story-specific overrides based on the genre, tone, and action line style choices.

6. **Propagation check**: After writing `constitution.md`, emit a summary of documents that reference it and may need updating:
   - `plan.md` — if act structure changed
   - `tasks.md` — if format or page count changed (page targets in all tasks need adjustment)
   - `craft-rules.md` — if action line style or dialogue register changed

7. **Report**: Output the path to `constitution.md`, all fields resolved in this session, and any items still left as `[NEEDS CLARIFICATION]`.
