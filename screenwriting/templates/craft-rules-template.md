# Craft Rules: [STORY_TITLE]

<!-- Feature: [FEATURE_DIR] | Generated: [GENERATION_DATE] -->
<!-- Script-specific craft rules, overrides, and anti-patterns derived from constitution.md.
     Speckit commands use this file to enforce style consistency.
     Edit this file to add project-specific craft decisions. -->

---

## About This File

This file captures craft rules specific to this script. The authoritative format-and-style constraints live in `constitution.md` §§ III–IV. This file:

1. Extends those rules with scene-level craft decisions
2. Logs overrides approved for this script
3. Tracks anti-patterns identified during development

---

## Format Rules (FR)

*Full list in constitution.md § IV. Additions and overrides below.*

| ID | Rule | Enforcement |
|---|---|---|
| FR-001 | Slug lines: `INT./EXT. LOCATION — TIME`. All caps. No camera directions. **Stage-play exception**: use Fountain section headings (`# ACT ONE`, `## Scene N`) and a set description stage direction — no INT./EXT. format. | speckit.format |
| FR-002 | Action lines: 1–3 lines max per block. Never describe what cannot be seen. | speckit.checklist ACT |
| FR-003 | Character cues: character name centered, all caps. No titles or honorifics. | speckit.format |
| FR-004 | Dialogue block: character cue → optional parenthetical → dialogue. | speckit.checklist DLG |
| FR-005 | Parentheticals: only for delivery not implied by text. Max 1 per speech. | speckit.checklist DLG |
| FR-006 | Page count target: [TARGET_PAGES] ± 5 pages. | speckit.pacing |
| FR-007 | CONTINUED, MORE, and scene numbers: omitted in spec drafts. | speckit.format |
| FR-008 | Transitions: only SMASH CUT and TITLE CARD permissible without approval. | speckit.format |

**Project-specific FR additions:**

| ID | Rule | Rationale |
|---|---|---|
| FR-P01 | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] |

---

## Scene Rules (SR)

| ID | Rule | Enforcement |
|---|---|---|
| SR-001 | Every scene: one clear dramatic purpose. If two purposes, split the scene. | speckit.checklist SCN |
| SR-002 | Every scene: someone wants something. The want drives the action. | speckit.checklist SCN |
| SR-003 | First line of every scene: establish location, time, relevant characters. | speckit.checklist SCN |
| SR-004 | Last line of every scene: a turn or new information — move the story forward. | speckit.checklist SCN |
| SR-005 | Scene entry: arrive late (skip setup). Scene exit: leave early (cut before resolution if possible). | speckit.checklist SCN |
| SR-006 | Chekhov rule: every prop or detail introduced must pay off. | speckit.continuity |

**Project-specific SR additions:**

| ID | Rule | Rationale |
|---|---|---|
| SR-P01 | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] |

---

## Dialogue Rules (DR)

| ID | Rule | Enforcement |
|---|---|---|
| DR-001 | On-the-nose test: if a character says exactly what they mean, revise. | speckit.polish |
| DR-002 | Subtext default: characters speak in subtext except in confrontation scenes. | speckit.checklist DLG |
| DR-003 | "As you know, Bob" ban: no exposition through character statements they would already know. | speckit.checklist DLG |
| DR-004 | Monologue limit: speeches longer than 4 lines require dramatic justification. | speckit.checklist DLG |
| DR-005 | Voice distinction: each major character must have a distinct speech pattern. Checked in speckit.polish. | speckit.polish |
| DR-006 | Name in address: characters should not address each other by name more than once per scene. | speckit.checklist DLG |

**Project-specific DR additions:**

| ID | Rule | Rationale |
|---|---|---|
| DR-P01 | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] |

---

## Structure Rules (STR)

| ID | Rule | Enforcement |
|---|---|---|
| STR-001 | Act I must end with an irrevocable event — the protagonist cannot go back to their ordinary world. | speckit.analyze |
| STR-002 | Midpoint must shift the protagonist from reactive to active, or vice versa. | speckit.analyze |
| STR-003 | All is Lost must be the lowest point — worse than the beginning. | speckit.analyze |
| STR-004 | B-story must carry the theme. The A-story carries the plot; the B-story argues what the plot means. | speckit.analyze |
| STR-005 | Opening Image and Closing Image must contrast — they bookend the protagonist's transformation. | speckit.analyze |
| STR-006 | Every act turn must raise stakes, not just change location. | speckit.analyze |

**Project-specific STR additions:**

| ID | Rule | Rationale |
|---|---|---|
| STR-P01 | [NEEDS CLARIFICATION] | [NEEDS CLARIFICATION] |

---

## Character Depth & Behavior

### Micro-Obsessions (Visual)
Every major character MUST have one small, recurring physical behavior that escalates under pressure. Rules:
- The behavior must be **observable on screen** — it cannot be described as a feeling or thought
- It must recur in multiple scenes and **intensify** under emotional pressure
- A single instance does not satisfy this requirement
- Example: always checks the door handle twice; straightens objects on desks that aren't theirs; counts stairs

### Human Paradox
Contradictions make characters believable. A ruthless executive who keeps a child's drawing in their wallet. A charming liar who can't look someone in the eye when paying a compliment. Assign at least one contradiction to each major character in their `characters/[name].md` profile — and it must be shown through **action or choice**, never stated in dialogue.

### Unreliable Self
Characters cannot accurately name their own worst motivations aloud in real time. They rationalize, deflect, or speak around the real reason. The audience sees the actual motive through behavior — what the character does, not what they say they're doing.

### Voice Homogeneity Warning ⚠️
Every major character must be visually and behaviorally distinct — not just in what they say, but in **how they occupy a scene**:
- What do they do with their hands when listening?
- Where do they position themselves in a room?
- How do they move when they want to leave but can't?

**Test**: If you swapped character names in a scene and the blocking, body language, and action beats still read identically — rewrite until they don't.

---

## Dialogue Craft

### Oblique Dialogue
Characters MUST NOT answer the real question first. They redirect, misinterpret, joke, or go practical. The honest answer arrives **last** — and often incompletely. Characters respond beside the question before they can bring themselves to reach it.

### Power Dynamics
Dialogue must reflect hierarchy and tension through **form**, not statement. Who controls the room is visible in:
- Sentence length (shorter = more control)
- Who gets interrupted vs. who interrupts
- Who moves vs. who stays still
- Who changes subject successfully

Do NOT have characters state power dynamics ("You think you're in charge here?").

### Physical Presence in Dialogue
Characters in conversation MUST exist in bodies. Each speaking character gets **at least one physical action per scene** — not tagged with emotion, just described. The audience infers.

Mundane actions carry more weight than deliberate gestures:
- Pouring a drink and not drinking it
- Folding a piece of paper until it tears
- Going completely still while speaking

### Misunderstanding Requirement
Every scene with dialogue SHOULD include at least one moment where a character **misreads** someone else, OR **fails to find the right word and settles for a worse one**. This is more humanizing than articulate confrontation.

### Incomplete Speech
- Use **em dash (—)** for mid-sentence redirect: character catches where the sentence is going and re-routes before completing it
- Use **ellipsis (…)** only for genuine trailing off — never for dramatic pause
- **Density cap**: no more than **3 em-dashes per page** of action and dialogue combined — overuse turns technique into tic

---

## Triple Purpose Scene Test

Every scene MUST simultaneously achieve all three:

1. **Situation has changed** — by the scene's end, a physical or relational state is different from what it was at the top
2. **Character is visible** — a new facet of character is revealed through action, behavior, or choice (not stated; not narrated)
3. **World is grounded** — a production-visible detail (location texture, prop, visual motif) is established, paid off, or deepened

A scene that achieves only two of three requires revision or cutting.

> **Off-balance exit**: scenes must not end on tidy resolution. End on unresolved tension, an action whose meaning is not yet clear, or a question that hangs in the air.

---

## Strategic Revelation

Prefer showing **consequence before cause** to create dramatic irony.

- Open on the aftermath; let the audience ask what happened before you show it
- Use scene order to create information asymmetry — the audience knows something a character doesn't, or vice versa
- Cold opens are a primary vehicle for this: the body is on the floor before we meet the killer socially
- `speckit.outline` can reorder drafted scenes to exploit consequence-before-cause structure

---

## Universal Action Line Filter ⚠️

The following are **prohibited in all action lines** — they either violate spec-script convention or mark prose as generic:

**Unfilmables** (cannot be filmed — cut without replacement):
> `She feels...` · `He thinks...` · `We sense...` · `Something shifts in her` · `He knows this is the end` · `She realizes...` · `A sense of dread fills the room`

**Camera-creep language** (director's job — remove from spec scripts):
> `CLOSE ON` · `WE SEE` · `WE HEAR` · `ANGLE ON` · `PAN TO` · `PUSH IN ON` · `PULL BACK TO REVEAL`

**Passive action lines** (rewrite as active present tense):
> `The gun is picked up.` · `A decision is made.` · `The door is opened.`

**Weak generic openers**:
> `In the heart of` · `A testament to` · `Somewhere in` · `The kind of [noun] that` · `It's the sort of place where`

**Adjective stacking** — maximum 2 descriptors per noun in any action line.

For **project-specific forbidden patterns**, see `constitution.md § III-A — Forbidden Patterns`.

---

## Approved Overrides

<!-- Rules from constitution.md that are intentionally broken in this script, with rationale. -->

| Rule ID | Override | Rationale | Approved by |
|---|---|---|---|
| [FR-NNN] | [What is permitted here that the rule prohibits] | [NEEDS CLARIFICATION] | [Author] |

---

## Anti-Patterns

<!-- Patterns identified during development that must not recur.
     Added by speckit.analyze, speckit.feedback, or author judgment. -->

| ID | Anti-pattern | Description | Found in |
|---|---|---|---|
| AP-001 | [Name] | [What it is and why it weakens the script] | [Scene IDs] |
