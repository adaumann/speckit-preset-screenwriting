---
title: [STORY_TITLE]
author_name: [AUTHOR_NAME]
author_bio_short: "TODO(AUTHOR_BIO_SHORT): Provide short bio."
author_bio_long: "TODO(AUTHOR_BIO_LONG): Provide long bio."
language: "[LANGUAGE]"  # BCP-47 short code — en | de | fr | es | it | nl | pt | zh | ja | ko | …
copyright: "TODO(COPYRIGHT): Provide copyright holder and year."
dramatic_question: "TODO(DRAMATIC_QUESTION): Define the central dramatic question."
theme: "TODO(THEME): Define the central theme."
format: [FORMAT]
medium: [MEDIUM]
genre: [GENRE]
tone: [TONE]
act_structure: [ACT_STRUCTURE]
page_count_target: [PAGE_COUNT_TARGET]
aspect_ratio: [ASPECT_RATIO]
action_line_style: [ACTION_LINE_STYLE]
dialogue_register: [DIALOGUE_REGISTER]
budget_tier: [BUDGET_TIER]
style_mode: [STYLE_MODE]
constitution_version: 1
---

# [STORY_TITLE] Story Bible
<!-- Your screenplay's governing document. Overrides all writing prompts and templates. -->

---

## I. Format & Medium

**Format**: [FORMAT]
<!-- Set to ONE of:
     - feature            → standalone theatrical or streaming film (90–120 pages)
     - pilot              → TV series pilot (28–65 pages depending on network/streaming)
     - limited-series     → mini-series or event series with defined episode count
     - episode            → single episode of an ongoing series
     - web-series-episode → YouTube/streaming web series episode (horizontal 16:9, 5–30 min)
     - short              → short film (under 40 pages, horizontal 16:9)
     - social-short       → vertical-format short for YouTube Shorts / TikTok / Reels (9:16, under 3 min)
     - stage-play         → theatrical stage production -->

**Medium**: [MEDIUM]
<!-- Set to ONE of:
     - film           → theatrical or streaming feature
     - television     → broadcast, cable, or streaming series
     - digital        → web series, YouTube channel, or social-first content (Shorts, TikTok, Reels)
     - theater        → stage production
     - audio-drama    → radio play or podcast drama -->

**Aspect Ratio**: [ASPECT_RATIO]
<!-- Set to ONE of:
     - 16:9   → standard horizontal (film, TV, YouTube long-form, web series)
     - 9:16   → vertical (YouTube Shorts, TikTok, Instagram Reels)
     - 4:3    → classic TV / theatrical format
     - 2.39:1 → anamorphic widescreen (cinematic feature)
     Affects: action line framing rules, location staging notes, speckit.implement visual guidance. -->

**Act Structure**: [ACT_STRUCTURE]
<!-- Choose the structure that fits your format:
     Feature               → three-act | save-the-cat
     TV pilot              → tv-pilot
     Network TV ep.        → network-episode  (5-act, commercial breaks)
     Cable/streaming       → cable-episode    (2-act)
     Web series ep.        → web-series-2act  (2-act, no commercial breaks)
     Social short          → single-scene     (no act structure; hook → conflict → button)
     Stage play            → stage-play-2 | stage-play-3 -->

**Page Count Target**: [PAGE_COUNT_TARGET]
<!-- Reference targets:
     Feature                90–120 pages     ≈ 90–120 min
     Drama pilot            55–65 pages
     Comedy pilot           28–35 pages
     Network drama ep.      42–48 pages
     Network comedy ep.     22–25 pages
     Cable/streaming ep.    30–65 pages (format-dependent)
     Web series ep.         5–30 pages       ≈ 5–30 min
     Short film             1–40 pages
     Social short           0.5–3 pages      ≈ 15 sec – 3 min
     Stage play (2-act)     80–120 pages
     Stage play (3-act)     90–140 pages -->

---

## II. Genre & Tone

**Genre**: [GENRE]
<!-- Primary genre. Hybrids allowed: e.g., "Crime / Thriller", "Comedy-Drama", "Sci-Fi / Horror" -->

**Tone**: [TONE]
<!-- The cinematic register. Examples:
     gritty-realist | dark-comedy | heightened-thriller | prestige-drama |
     procedural | genre-elevated | satirical | naturalistic | poetic-realism |
     hard-boiled | bittersweet | absurdist -->

**Logline**: [LOGLINE]
<!-- One sentence. When [protagonist] [inciting event/want], [antagonist force/obstacle] means [stakes].
     Target: 25–35 words. Must name protagonist, goal, obstacle, and consequence. -->

**Central Dramatic Question**: [DRAMATIC_QUESTION]
<!-- The question the audience holds throughout. Answered in the final act.
     Example: "Will the detective expose the corruption before it destroys her?" -->

**Theme**: [THEME]
<!-- The argument or exploration. What does this story argue or ask?
     Example: "Loyalty without integrity is just complicity." -->

### Story-Specific Principles

<!-- 3–5 rules unique to this script's logic and world. These sit above craft rules —
     they define what this story is allowed to do and what it must never do.
     speckit.implement and speckit.continuity enforce these.
     Examples:
     - The protagonist never asks anyone directly for help
     - Every scene must shift the power balance before it ends
     - The antagonist is always one step ahead until the midpoint
     - Information the audience holds must always exceed what any single character knows -->

- [NEEDS CLARIFICATION]
- [NEEDS CLARIFICATION]
- [NEEDS CLARIFICATION]

---

## III. Style Guide

**Style Mode**: [STYLE_MODE]
<!-- Set to ONE of:
     - reference-script  → A produced script defines the style target (paste in § III-B below).
                          speckit.constitution extracts style markers from the sample.
                          The extracted markers govern speckit.implement and speckit.polish.
     - rule-based        → No reference script. The action line style + dialogue register
                          settings below, combined with the craft rules in § IV, fully
                          govern all writing. This is the default for original work with
                          no clear stylistic reference. -->

---

### III-A. Action Line Style

**Style**: [ACTION_LINE_STYLE]
<!-- Set to ONE of:
     - lean    → short sentences, generous white space, kinetic. Cormac McCarthy / "No Country for Old Men"
     - dense   → rhythmic, information-rich, precise. Aaron Sorkin / "The Social Network"
     - poetic  → image-driven, atmospheric, sensory. Terrence Malick / "The Revenant" -->

**Rules for this script**:
- Action lines: maximum 4 lines per block — break it or cut it
- Present tense, active voice — always, no exceptions
- No camera directions in spec scripts: no `CLOSE ON`, `PAN TO`, `WE SEE`, `WE HEAR`, `ANGLE ON`
- No unfilmables: never write what a character thinks, feels, or remembers unless shown on screen
- No adjective stacking: maximum 2 descriptors per noun
- Sentence fragments permitted and encouraged for pace and impact
- Enter scenes late; exit early — start at the last possible moment, leave before the dust settles

### Forbidden Patterns (Script-Specific Anti-Filter)

<!-- Enforced by speckit.implement, speckit.polish, and speckit.checklist.
     Universal violations (unfilmables, camera directions) are already in § IV.
     Add only patterns specific to this script's genre, tone, or the author's own habits.
     For social-short (9:16) format: also forbid framing references designed for 16:9 wide shots.
     Examples in the table below — replace with your own. -->

| Category | Forbidden pattern | Why |
|---|---|---|
| Unfilmable state | `She feels...` / `He thinks...` / `We sense...` | Cannot be filmed — interiority is invisible |
| Camera creep | `CLOSE ON` / `WE SEE` / `ANGLE ON` / `PAN TO` | Spec script violation — director's job |
| Emotion parenthetical | `(sadly)` / `(angrily)` / `(lovingly)` | Tells the actor — subtext does the work |
| On-the-nose motive | `I'm doing this because...` / `What I really want is...` | No subtext — rewrite as action or deflection |
| Passive action line | `The gun is picked up.` / `A decision is made.` | Present tense, active voice only |
| [STORY-SPECIFIC] | [NEEDS CLARIFICATION] | [reason] |
| [STORY-SPECIFIC] | [NEEDS CLARIFICATION] | [reason] |

### III-B. Dialogue Register

<!-- ACTIVE when STYLE_MODE: rule-based | Informs extraction when STYLE_MODE: reference-script -->

**Register**: [DIALOGUE_REGISTER]
<!-- Set to ONE of:
     - naturalistic  → characters speak like real people: interruptions, fragments, deflections
     - heightened    → stylized, rhythmic, more articulate than life. Sorkin, Mamet, Tarantino
     - genre-styled  → fits genre conventions: hard-boiled noir, Restoration wit, sitcom rhythm -->

**Subtext rule**: Every scene must have at least one exchange where the real subject is not the stated subject.

**On-the-nose rule**: If a character states their motivation, fear, or theme directly — rewrite the line.

### Per-Character Voice Reference

<!-- Extracted from character profiles. Populated by speckit.constitution on first run.
     speckit.implement and speckit.roleplay use this table to enforce voice consistency.
     Override manually if the inference is wrong. -->

| Character | Vocabulary register | Sentence rhythm | Default deflection | Signature tic or pattern |
|---|---|---|---|---|
| [CHARACTER_NAME] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] |
| [CHARACTER_NAME] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] |
<!-- Add one row per named speaking character. -->

### III-C. Reference Script Sample

<!-- ACTIVE when STYLE_MODE: reference-script | Ignored otherwise -->

[REFERENCE_SCRIPT_SAMPLE]
<!-- Paste 1–3 pages from a produced script or your own draft that represents
     the exact action-line and dialogue style you are targeting.
     Minimum: one action sequence AND one dialogue exchange.
     Annotate inline what you want to replicate and what to avoid. -->

#### Extracted Style Markers
<!-- Populated automatically by speckit.constitution from the reference script above.
     Override manually if the inference is wrong.
     When STYLE_MODE: rule-based, leave this table blank — it is not used. -->

| Marker | Extracted Value |
|---|---|
| Action line rhythm | [NEEDS CLARIFICATION] |
| Average lines per action block | [NEEDS CLARIFICATION] |
| Sentence fragment frequency | [NEEDS CLARIFICATION] |
| Vocabulary register | [NEEDS CLARIFICATION] |
| Dialogue style | [NEEDS CLARIFICATION] |
| Subtext density | [NEEDS CLARIFICATION] |
| Tonal anchor | [NEEDS CLARIFICATION] |
| Anti-patterns identified in sample | [NEEDS CLARIFICATION] |

---

## IV. Craft Rules

<!-- These rules govern all scene writing in this script.
     speckit.implement, speckit.checklist, speckit.format, and speckit.polish enforce them. -->

### Format Rules (FR)

| # | Rule |
|---|---|
| FR-001 | Slug lines: INT./EXT. [LOCATION] — [TIME OF DAY]. Uppercase only. No punctuation after the location name. **Stage-play exception**: use Fountain section headings (`# ACT ONE`, `## Scene N`) and open each scene with a set description stage direction — do NOT use INT./EXT. format. |
| FR-002 | Character cue: uppercase, centered, no punctuation. Add (V.O.) or (O.S.) as needed. Stage plays use `(aside)` instead of `(V.O.)` for direct audience address. |
| FR-003 | Parentheticals: only when the reading of a line is non-obvious from context. Never describe emotion ("sadly", "angrily"). |
| FR-004 | Transitions (CUT TO:, SMASH CUT TO:, DISSOLVE TO:): use sparingly and only when the transition is part of the storytelling. |
| FR-005 | CONT'D: used only when a character continues after an action line interruption within the same scene. |
| FR-006 | V.O. = voiceover (pre-recorded or narrative, not in the same space). O.S. = off-screen (same space, different room or unseen position). |
| FR-007 | Scene numbers: omitted in spec scripts. Present in production/shooting scripts only. |
| FR-008 | Title page: Title centered in all caps. "Written by [Author]" below. Contact info bottom-left corner. |

### Scene Rules (SR)

| # | Rule |
|---|---|
| SR-001 | Enter late, exit early: start the scene at the last possible moment. |
| SR-002 | Every scene has a dramatic purpose: something must change, be revealed, or be decided. |
| SR-003 | No scene exists solely to convey exposition — information must be delivered through conflict or action. |
| SR-004 | Chekhov's Gun: every prop or visual detail introduced must pay off in a later scene. |
| SR-005 | Visual storytelling first: if the story point can be shown without dialogue, show it without dialogue. |
| SR-006 | The scene must be storyboardable: a director must be able to visualize it from the action lines alone. **Stage-play exception**: the stage manager must be able to block the scene from stage directions alone. |

### Dialogue Rules (DR)

| # | Rule |
|---|---|
| DR-001 | No character accurately names their own motivation, fear, theme, or arc. |
| DR-002 | Subtext required: at least one deflection, misdirection, or unanswered question per scene. |
| DR-003 | Each major character has a distinct speech pattern: word choice, sentence rhythm, default deflection. |
| DR-004 | Monologues longer than 5 lines require structural justification. |
| DR-005 | Interruptions written with — (em dash). Trailing off written with ... (ellipsis). Not interchangeable. |
| DR-006 | No "As you know, Bob" exposition dialogue. Characters do not explain things they both already know. |

### Structure Rules (STR)

| # | Rule |
|---|---|
| STR-001 | Act breaks land on a reversal, revelation, or decision that changes the protagonist's situation irreversibly. |
| STR-002 | Midpoint raises the central question to maximum urgency or inverts the protagonist's situation. |
| STR-003 | [TV only] Cold open/teaser hooks the audience before the title card. Self-contained or foreshadowing. |
| STR-004 | [TV only] Act-out scenes end on a cliff-hanger, revelation, or emotional peak — never on resolution. |
| STR-005 | Protagonist makes the final decision and action. No deus ex machina. |
| STR-006 | Closing image answers the opening image — same staging, changed meaning. |

---

## V. Story-Specific Overrides

<!-- Document deliberate departures from the rules above. Every override requires a justification. -->

| Rule # | Override | Justification |
|---|---|---|
| | | |

---

## VI. World Parameters

### Setting

**Primary locations**:
<!-- 3–5 key locations with their visual/atmospheric identity.
     These anchor production design and ground the audience. -->

| # | Location | Visual Identity | Atmospheric Tone | INT./EXT. |
|---|---|---|---|---|
| 1 | [LOCATION_NAME] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [INT./EXT./BOTH] |
| 2 | [LOCATION_NAME] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [INT./EXT./BOTH] |
| 3 | [LOCATION_NAME] | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] | [INT./EXT./BOTH] |

**Time period**: [NEEDS CLARIFICATION]

**World rules**: [NEEDS CLARIFICATION]
<!-- Rules of the world that affect what can happen on screen:
     technology limits, social/political constraints, genre physics, etc.
     Number each as WR-001, WR-002... for cross-referencing. -->

### Production Parameters

**Budget tier**: [BUDGET_TIER]
<!-- low (< $5M) | mid ($5M–$50M) | high ($50M+) | stage-production
     Affects: location count, VFX, crowd scenes, period detail, stunt complexity. -->

**Location count target**: [NEEDS CLARIFICATION]
<!-- Spec scripts: keep to 5–8 distinct locations unless the genre demands more.
     More locations = harder to produce = harder to sell. -->

**VFX dependency**: [none / minimal / moderate / heavy]

---

## VII. Series Parameters (TV only)

<!-- Complete this section for pilots, limited series, and episodes only.
     Skip entirely for features and stage plays. -->

**Network/Platform target**: [NEEDS CLARIFICATION]
<!-- e.g., HBO, Netflix, ABC, BBC, FX, Apple TV+. Affects: episode length, content rating, tone. -->

**Episode format**: [NEEDS CLARIFICATION]
<!-- e.g., "60-minute drama, 5-act structure" or "30-minute comedy, 2-act, no laugh track" -->

**Season arc**: [NEEDS CLARIFICATION]
<!-- The overarching story that spans the full season. What question does Season 1 answer? -->

**Series engine**: [NEEDS CLARIFICATION]
<!-- What makes this a show and not a movie? The renewable engine of conflict. -->

**Pilot dual function**:
- Standalone story the pilot tells: [NEEDS CLARIFICATION]
- Series question the pilot opens: [NEEDS CLARIFICATION]

**Episode count (Season 1)**: [NEEDS CLARIFICATION]

### Series Canon Constraints

<!-- World rules and facts already established in prior episodes/seasons that cannot be
     contradicted by this script. Populated from the series bible (series/series-bible.md).
     speckit.continuity enforces these at draft time. Number each as SC-NNN. -->

| Canon ID | Rule | Source episode |
|---|---|---|
| SC-001 | [Propagated from series-bible.md] | [Season N, Ep N] |
<!-- Add rows for all SC-NNN entries relevant to this episode's time period and cast. -->

### Open Series Continuity Constraints

<!-- Character facts, relationship states, and knowledge disclosures established in prior
     episodes that MUST be honored at the opening of this script.
     speckit.analyze cross-references character arc tables against these. Number each as STC-NNN. -->

| Constraint ID | Rule | Established at | Characters affected |
|---|---|---|---|
| STC-001 | [Propagated from series-bible.md] | [Season N, Ep N] | [Names] |
<!-- Add rows for all STC-NNN entries that apply at the opening of this script. -->

### Series Variance Log
<!-- Document any intentional departures from series-level style parameters for this script.
     A departure requires explicit justification — it does not change the series default.
     Leave empty if no variances apply.
     Parameters most likely to vary: Action Line Style, Dialogue Register, Act Structure. -->

| Parameter | Series default | This script's value | Justification |
|---|---|---|
| Action Line Style | [from series-bible.md] | [this script's value] | [reason] |
| Dialogue Register | [from series-bible.md] | [this script's value] | [reason] |

---

## VIII. Author Information

| Field | Value |
|---|---|
| Author Name | [AUTHOR_NAME] |
| Author Bio (Short) | [AUTHOR_BIO_SHORT] |
| Author Bio (Long) | [AUTHOR_BIO_LONG] |
| Language | [LANGUAGE] — BCP-47 short code: `en` \| `de` \| `fr` \| `es` \| `it` \| `nl` \| `pt` \| `zh` \| `ja` \| `ko` |
| Copyright | [COPYRIGHT] |

<!-- Language: BCP-47 code. Examples: en (English), de (German), fr (French), es (Spanish), zh (Chinese).
     Use the short 2-letter code only — NOT the full language name. The language field governs all drafted content.
     Copyright formats:
       © [YEAR] [AUTHOR_NAME]. All rights reserved.
       © [YEAR] [AUTHOR_NAME]. CC BY 4.0.
       © [YEAR] [AUTHOR_NAME]. CC BY-NC 4.0.
       Public domain — no rights reserved. -->

---

## IX. Content Policy

<!-- Establish the content level for this script.
     speckit.implement and speckit.sensitivity enforce these guidelines. -->

| Category | Policy |
|---|---|
| Violence | [none / suggestive / moderate / graphic] |
| Language | [clean / mild / moderate / strong] |
| Sexual content | [none / suggestive / moderate] |
| Trauma depiction | [avoid / handle-with-care / unflinching] |
| Rating target | [G / PG / PG-13 / R / NC-17 / TV-G / TV-PG / TV-14 / TV-MA / unrated] |

---

## Governance

This Story Bible overrides all writing prompts and templates.

### Amendment Process

Any change to §§ I–IV (format, tone, style, craft rules) requires:
1. An explicit entry in **§ V Story-Specific Overrides** naming the rule number, the override, and the justification
2. Re-running `/speckit.constitution` to propagate the change to `speckit.implement` and `speckit.checklist`
3. A note in the project `CHANGELOG.md` if the change affects scenes already drafted

Changes to §§ VI–IX (world, series, author, content) may be made directly without an override entry.

### Conflict Resolution

When a writing prompt conflicts with this document:
- This document wins
- The conflict must be flagged to the author before proceeding
- The author's explicit decision resolves the conflict and is logged in § V

### Retroactive Change Protocol

When the constitution is amended **after drafting has begun**, follow this protocol before continuing to draft:

**Step 1 — Record the change in `## Change Log` below.**
Document: version bump, date, what changed (exact rule or prohibition), and impact scope (which acts, scene IDs, or scene types are potentially affected).

**Step 2 — Bump the version number.**
Update the `Version` / `Last Amended` line at the bottom of this file and the `constitution_version` field in the YAML frontmatter above.

**Step 3 — Run `speckit.continuity`.**
It will flag all draft files whose `constitution_version` field is older than the current version (`STALE CONSTITUTION`). It will cross-reference the change log to produce a targeted `Constitution Change Impact` table showing which specific rules must be checked in each stale draft.

**Step 4 — Triage each stale draft.**
For every scene flagged `STALE CONSTITUTION`:
- Compare the change log entry's `Impact` column against that scene's content.
- If the scene is **not affected** by the specific change, update only the `constitution_version` field in the scene's Fountain `/* … */` header — no rewrite needed.
- If the scene **is affected**, add it to the revision queue with the specific violation(s) noted.

**Step 5 — Revise affected scenes** (run `speckit.revise` on each).
Revise only the passages that violate the new or amended rule. Update the `constitution_version` in the scene header after rewriting.

> ⚠️ Do not advance drafting of new scenes until all `STALE CONSTITUTION` scenes from the impact scope are resolved or triaged.

### Compliance Review
Each scene draft MUST be checked against:
- §IV Format Rules (FR-001–FR-008): slug lines, character cues, parentheticals, scene numbers
- §IV Scene Rules (SR-001–SR-006): visual storytelling, dramatic purpose, storyboardability
- §IV Dialogue Rules (DR-001–DR-006): subtext, no on-the-nose motivation, distinct voices
- §IV Structure Rules (STR-001–STR-006): act breaks, midpoint, pilot/TV-specific rules
- §III-A Forbidden Patterns table: script-specific anti-filter violations
- §V Story-Specific Overrides: any active rule departures logged here

### Versioning
- **MAJOR**: Structural changes (e.g., switching act structure, changing format type, adding/removing story threads)
- **MINOR**: New principles or style guidance added, new forbidden patterns
- **PATCH**: Typos, clarifications, minor refinements

**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]

---

## Tooling

<!-- Optional. Configure project-specific tooling settings here.
     These values are read by speckit commands that invoke scripts (e.g. index.py).
     Leave a field as [NOT CONFIGURED] to use the command's default.
     Remove this section entirely if you are not using any script integrations. -->

### Search Index (RAG)

<!-- Semantic / keyword search index for large projects (60+ scenes).
     Powered by scripts/python/index.py.

     Installation (one-time, optional — enables semantic search):
       pip install chromadb sentence-transformers

     If not installed, the script auto-falls-back to keyword (BM25) search.
     If rank-bm25 is also absent, it uses a zero-dependency built-in TF scorer.

     Backends in priority order:
       1. chromadb + sentence-transformers  → vector/semantic search (recommended for 100+ scenes)
       2. rank-bm25                         → keyword BM25 scoring   (pip install rank-bm25)
       3. built-in TF                       → zero-dependency fallback (no install needed)

     Commands:
       python scripts/python/index.py build           # full build (run once after plan)
       python scripts/python/index.py update          # incremental update (run after each draft/outline)
       python scripts/python/index.py query "..."     # search
       python scripts/python/index.py status          # staleness report
       python scripts/python/index.py purge           # wipe and rebuild
-->

| Setting | Value |
|---|---|
| **Search Index Enabled** | <!-- yes / no --> [NOT CONFIGURED] |
| **Backend Preference** | <!-- auto / chroma / keyword --> auto |
| **Index Path** | <!-- relative to project root --> `.specify/index/` |
| **Embedding Model** | <!-- change only if you have a preferred model --> `all-MiniLM-L6-v2` |
| **Chunk Size (tokens)** | <!-- 200–600 recommended --> 300 |
| **Top-K Default** | <!-- results returned per query --> 5 |

---

## Change Log

<!-- Record every amendment made after ratification.
     This table is the source speckit.continuity uses to produce the Constitution Change Impact report.
     Impact: list act/scene IDs or scene types potentially affected, or "all scenes" for global changes. -->

| Version | Date | Type | What Changed | Impact |
|---|---|---|---|---|
| [CONSTITUTION_VERSION] | [RATIFICATION_DATE] | — | Initial ratification | — |
