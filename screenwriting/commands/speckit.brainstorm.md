---
description: Interactive brainstorming session for any screenplay topic — spec, plan, characters, themes, world-building, locations, research, series, or timeline. Loads existing topic files and prior brainstorm notes as context, asks probing questions in a loop, and produces a brainstorm notes file, a patch to the topic file, or nothing if cancelled.
handoffs:
  - label: Create Screenplay Brief
    agent: speckit.specify
    prompt: Use these brainstorm notes to create a screenplay brief
    send: true
  - label: Build Story Structure
    agent: speckit.plan
    prompt: Use these brainstorm notes to build the story structure plan
    send: true
  - label: Update Story Bible
    agent: speckit.constitution
    prompt: Apply these brainstorm findings to the story bible
    send: true
  - label: Clarify Screenplay Brief
    agent: speckit.clarify
    prompt: Clarify the screenplay brief using these brainstorm insights
    send: true
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty). Accepted arguments:
- A topic name (e.g. `locations`, `characters`, `themes`) — use as the initial topic and skip the topic prompt in Step 1.
- `character [name]` — pre-fill `CHARACTER_NAME` and skip that sub-prompt.
- `challenge` — activate **Challenge Mode**: questions stress-test the loaded file's decisions rather than fill gaps.
- A session length flag: `quick`, `standard`, or `deep` — skip the session length prompt.
- Any combination of the above (e.g. `locations challenge quick`).

---

## Purpose

This command runs a free-form, question-driven brainstorming loop before any formal document work begins. It can target any existing screenplay document to deepen or challenge its current state.

The session is fully opt-out: the user may cancel at any time with no side effects. Output is only written when the user explicitly commits at the end.

---

## Pre-Execution Checks

- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, look for entries under `hooks.before_brainstorm`. Process as standard hook block. Skip silently if absent.

---

## Step 1 — Topic Selection

If no topic was provided as an argument, display the topic menu:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BRAINSTORM — Topic Selection
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  What do you want to brainstorm?

   1  spec           — Story concept, logline, dramatic question
   2  plan           — Act structure, scene map, beat placement
   3  characters     — Cast of characters, arcs, dynamics
   4  character      — A single specific character (you name them)
   5  themes         — Central themes, motifs, visual symbols
   6  world-building — Setting rules, geography, culture, history
   7  locations      — Specific places, visual identity, atmosphere
   8  research       — Factual grounding, open research questions
   9  series         — Series arc, season structure, series engine
  10  timeline       — Chronology, flashbacks, non-linear structure
  11  b-story        — B-story / C-story arcs and convergence
  12  pitch          — Logline, comps, writer's statement angle

  (Enter number or topic name, or type your own)
```

---

## Step 2 — Load Topic Context

Based on the topic, load relevant existing documents:

| Topic | Files to load |
|---|---|
| spec | `spec.md` (if exists), `agent-file.md` |
| plan | `plan.md`, `spec.md` |
| characters / character | `characters.md`, `characters/[name].md` |
| themes | `themes.md`, `constitution.md § II` |
| world-building | `world-building.md` |
| locations | `locations.md` |
| research | `research.md` |
| series | `series/series-bible.md`, `spec.md § Series Parameters` |
| timeline | `timeline.md`, `plan.md` |
| b-story | `subplots.md`, `spec.md` |
| pitch | `pitch-deck.md`, `synopsis.md`, `spec.md` |

---

## Step 3 — Session Length

If not specified in arguments:

```
How deep do you want to go?
  quick    — 3 questions, 10 minutes, one clear output
  standard — 6–8 questions, decisions on 2–3 topics (default)
  deep     — open-ended, as many rounds as needed
```

---

## Step 4 — Brainstorm Loop

Ask targeted, story-specific questions. Each question must:
- Reference specific content from the loaded documents
- Not be answerable from the existing documents (fill gaps, don't recap)
- Push toward a concrete decision, not an open-ended discussion

After each answer: probe with 1 follow-up question if the answer reveals a new gap. Otherwise move to the next topic.

**Challenge Mode** (if `challenge` flag): instead of filling gaps, stress-test existing decisions:
- "Your logline says X — but what happens if Y instead? Is the story stronger?"
- "This location is used for scene Z — but it also appears in scene W, which undercuts its meaning. Is that intentional?"

---

## Step 5 — Session Output

At the end of the session:

```
SESSION SUMMARY
━━━━━━━━━━━━━━
Decisions made: [N]
Open questions remaining: [N]

What would you like to do?
  (a) Save brainstorm notes → FEATURE_DIR/notes/brainstorm-[topic]-[date].md
  (b) Apply decisions as a patch to [topic file] — show me the diff first
  (c) Both
  (d) Cancel — discard this session
```

Only write files if the user selects (a), (b), or (c).
