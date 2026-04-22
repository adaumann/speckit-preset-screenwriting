---
description: Create a screenplay brief from a natural language story idea — logline, premise, character arcs, plot requirements, and format parameters.
handoffs:
  - label: Build Story Structure
    agent: speckit.plan
    prompt: Create a structure plan for this screenplay. The act structure I want to use is...
  - label: Clarify Story Elements
    agent: speckit.clarify
    prompt: Clarify the story elements in this brief
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before brief creation)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_specify` key
- Process as standard hook block (Optional/Mandatory). Skip silently if absent.

## Outline

The text the user typed after `/speckit.specify` is the story idea. Assume it is always available in this conversation. Do not ask the user to repeat it unless they provided nothing.

Given that story idea, do this:

1. **Generate a concise short name** (2–4 words) for the screenplay:
   - Use genre-term or noun-noun format when possible (e.g., "midnight-heist", "last-station", "glass-republic")
   - Preserve character names and genre terms
   - Keep it short enough to be a directory name

2. **Branch creation** (optional, via hook):
   If a `before_specify` hook ran and output JSON containing `BRANCH_NAME` and `FEATURE_NUM`, note these values.

3. **Create the spec directory**:
   - Read `.specify/init-options.json` if it exists and check the `numberingScheme` field
   - If `numberingScheme` is `"timestamp"` or `TIMESTAMP`: use `YYYYMMDD-HHMMSS` prefix
   - Otherwise: scan `specs/` directory for existing numbered directories (format `NNN-`) and use the next sequential number (zero-padded to 3+ digits).
   - Create directory: `specs/<prefix>-<short-name>/`
   - **Series naming**: if `series/series-bible.md` already exists and the script is non-standalone, incorporate the episode or season number: `specs/<prefix>-s01e02-<short-name>/` (e.g., `specs/002-s01e02-glass-republic/`).

4. **Copy the screenplay brief template**:
   - Locate `spec-template.md` using the preset template resolution order
   - Copy it to `specs/<prefix>-<short-name>/spec.md`

5. **Fill the screenplay brief** — work through each section systematically:

   - **Logline**: One sentence. Protagonist + goal + obstacle + stakes. Present tense. No character names — use role description.
     > Formula: *When [inciting event], [protagonist] must [external goal] before [deadline/stakes], but [obstacle/antagonist force].*
   
   - **Premise**: ~75 words. The dramatic question and central tension. End with: "The central question: [question]?"
   
   - **Format & Medium**: Fill the table — format, medium, genre, act structure, aspect ratio, target page count, estimated runtime, tone, rating (if known), series position, budget tier. Infer from the story idea if not explicitly stated.
     - Social-short: set aspect ratio to 9:16, act structure to single-scene, page count 0.5–3 pages
     - Web-series-episode: set medium to digital, act structure to web-series-2act, page count 5–30 pages
   
   - **Opening Image / Closing Image**: Identify the visual metaphor that opens and closes the script. They must contrast. The gap between them is the protagonist's arc.
   
   - **Character Arcs**: For each major character, fill:
     - Visual/behavioral signature (how they are introduced — what we SEE, not think)
     - Want (external goal visible in action)
     - Need (thematic truth they resist)
     - Key contradiction (what is interesting about them in scene)
     - Internal arc: from [false belief] → to [earned truth]
     - Story thread: A / B / C
     
     Mark AS-1 (A-story protagonist), AS-2 (B-story lead), AS-3 (C-story). Apply the Independent Arc Test: could this arc be understood in isolation?
   
   - **Key Scenes**: At least 3 scene beats using Given/When/Then format. Each labeled with story thread (AS-n) and act. These are narrative obligations.
   
   - **Plot Requirements**: Events that MUST happen for this to be this story. Use MUST language. Mark unknowns as `[NEEDS CLARIFICATION: reason]`.
   
   - **Key Entities**: Characters table, locations table (with INT./EXT. for each), Chekhov items table (props or actions introduced that must pay off).
   
   - **Key Relationship Arcs**: For each load-bearing relationship (RA-001, RA-002…), fill: role type (mentor / rival / ally / romantic / foil), how it opens, the stress point scene, how it closes, and what misbelief or arc it forces to the surface.

   - **Genre Conventions**: What this genre MUST deliver; what this script will subvert; comparable titles (one older, one recent, one non-obvious).

   - **Subplots (SP-NNN)**: Identify the B-story and C-story (if any). For each SP entry, fill: characters involved, dramatic purpose, thematic function, A-story convergence point, and resolution timing relative to the main climax.

   - **Research Domains**: List subject areas that appear in the script. Classify each as `accurate` (must be researched before writing), `fictionalized` (internal consistency only), or `accurate-with-exceptions`. Add a scope note for each.

   - **World & Setting**: Fill primary locations table (INT./EXT., visual identity, atmospheric tone). Fill the WR-NNN world rules table — category and the scene that establishes each rule.

   - **Audience Experience Goals**: 3–4 AEG-NNN entries using MUST language:
     - AEG-001: emotion the audience MUST feel at a specific story moment
     - AEG-002: revelation that MUST surprise but feel earned in retrospect
     - AEG-003: moment the audience MUST not be able to look away
     - AEG-004: any additional story-specific experience goal

   - **Scope (This script IS / IS NOT)**: State in bullets what the script promises to deliver and what it deliberately excludes. Name the sustained tone in one phrase. List any sequel or series threads intentionally left open (or set to "none" if standalone).

   - **Series Parameters** (TV only): series title (if known), position (pilot / S1E01 etc.), series engine, season arc, series-long question, pilot's dual job — standalone story it tells + series question it opens.

6. **Story bible check**: After filling `spec.md`, check whether `.specify/memory/constitution.md` exists. If not, emit:
   > `⚠️ No constitution.md found. Run /speckit.constitution before /speckit.plan to set format, act structure, and style parameters.`

7. **Report**: Output the path to the created `spec.md`, the short name used, and any items left as `[NEEDS CLARIFICATION]`.
