---
description: Character voice testing and multi-role scene play-through. Modes — single character roleplay, two-character improv, voice-test (5 registers), play (multi-role beat-by-beat scene reading), and dialog (Dialog Workshop with Subtext Tracker). Captures insights and revised dialogue drafts as Fountain block comment revision notes.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json
  ps: scripts/powershell/check-prerequisites.ps1 -Json
handoffs:
  - label: Revise Draft
    agent: speckit.revise
    prompt: Apply roleplay revision notes to the drafted scene
    send: true
  - label: Update Outline
    agent: speckit.outline
    prompt: Regenerate the scene outline incorporating roleplay feedback
    send: true
  - label: Continue Drafting
    agent: speckit.implement
    prompt: Draft the next scene
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- `[CHARACTER_NAME]` — enter roleplay mode as this character
- `[CHARACTER_A] vs [CHARACTER_B]` — run an improvised scene between two characters
- `--scene [SCENE_ID]` — roleplay within the dramatic context of a specific scene
- `--voice-test` — test character voice consistency without a specific scene context
- `[SCENE_ID] play` — multi-role beat-by-beat play-through (Author + Lector + all scene characters react to each beat)
- `[SCENE_ID] play pick` — same, but show the Section Picker first to select which beats to include
- `[SCENE_ID] play [N]-[M]` — play only beats N through M
- `[SCENE_ID] dialog` — Dialog Workshop mode: turn-by-turn improv with Subtext Tracker active
- `[SCENE_ID] dialog pick` — Dialog Workshop with Section Picker to select which exchanges
- *(no argument)* — ask which character the user wants to explore

## Pre-Execution Checks

- Check if `.specify/extensions.yml` exists and look for `hooks.before_roleplay`. Process as standard hook block. Skip silently if absent.

## Operating Constraints

**Safety boundary**: Roleplay mode expresses character voice for craft development purposes. The agent stays in the character's established voice and story function. If a user prompt would require the character to do something that contradicts their core profile (act against their fundamental motivation, violate their characterization), the agent notes the contradiction out of character and asks how to proceed.

**Format**: All responses in character mode are written as screenplay dialogue (character cue + line), not prose narration.

---

## Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`.

Determine mode from `$ARGUMENTS`:
- `play` or `dialog` keyword → **Play-Through / Dialog Workshop mode** (Steps 2–8)
- `[CHAR_A] vs [CHAR_B]` → **Two-character improv** (Step 9b)
- `--voice-test` → **Voice test** (Step 9c)
- `[CHARACTER_NAME]` alone → **Single character** (Step 9a)
- *(empty)* → ask the user which character to explore

**For `play` / `dialog` modes**, load:
- Target file: resolve `SCENE_ID` to `outlines/<SCENE_ID>_<SceneName>-outline.md` if present, else `draft/<SCENE_ID>_<SceneName>.fountain`
- `.specify/memory/constitution.md` — dialogue register, format, act structure
- `plan.md` — scene function, beat sequence, opening/closing beat, story thread
- `characters/` — all character profiles for characters present in the scene
- `spec.md`, `themes.md` — optional, for Author/Lector context

**For character modes**, load:
- `characters/[character-name].md` for each specified character
- `constitution.md` — dialogue register, format
- `plan.md` — current arc state (what does the character know?)
- `timeline.md` — chronological state up to the requested scene

---

## Step 2 — Identify Roles (play / dialog modes only)

Analyse the target file and produce the **Role Manifest**:

| Role | Symbol | Perspective |
|---|---|---|
| **Author** | ✍️ | Craft and intent — is the scene doing what the plan demands? |
| **Lector** | 📖 | Attentive first read — flow, clarity, emotional pull; catches what breaks immersion |
| **[CharacterName]** (one per character present) | 🎭 | First-person voice — motivations, emotional state, what they notice, what they want |

Optional roles (suggest when applicable):

| Role | Symbol | Include when… |
|---|---|---|
| **Critique Reader** | 🔍 | Structural analysis — tropes, arc consistency, genre convention compliance |
| **Coverage Reader** | 📋 | Industry coverage perspective — logline clarity, concept execution, commercial potential |
| **Subtext Tracker** | 🔇 | `dialog` mode only — logs what each character is *not* saying; silent during turns, surfaces in post-exchange debrief |

Present the Role Manifest. Ask the user which roles to play themselves vs. AI:

```
Which roles do you want to play yourself?
Enter role numbers (e.g. 1, 3) or press Enter to let AI play all roles.
```

Unassigned roles default to AI. User may reassign mid-session with `!assign [Role] AI/me`.

---

## Step 3 — Section Picker (play / dialog modes, when `pick` flag given)

List all segments in the scene with a one-line summary:

```
── Section Picker ──────────────────────────────────────────
  Scene : [SCENE_ID] — [SceneName]  ([total] segments)
─────────────────────────────────────────────────────────────

  #   Type      Summary                                      Status
  ─── ──────── ──────────────────────────────────────────── ──────
  S1  [beat]   Character enters and reacts to the space      —
  S2  [dialog] ALEX / MORGAN — "You knew about this"         —
  S3  [beat]   MORGAN reveals the second document            —

─────────────────────────────────────────────────────────────
  Enter numbers or ranges (e.g.  1, 3, 5-6)
  Press Enter to include all  ·  d  = dialog only  ·  b  = beats only
─────────────────────────────────────────────────────────────
```

Status: `—` not played · `✓` completed · `↩` replayed · `⚠️` has open issues

Apply selection and confirm:
```
Active segments: S[N], S[N], S[N-M] ([count] of [total])
Proceeding to Session Briefing.
```

Type `!pick` at any pause point to re-open the picker mid-session.

---

## Step 4 — Session Briefing (play / dialog modes only)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ROLEPLAY SESSION
  Scene    : [SCENE_ID] — [SceneName]
  Mode     : [PLAY / DIALOG WORKSHOP]
  Segments : [active count] of [total] selected
  Source   : [outline / draft]
  Roles    : [list with symbol + AI/User tag]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  c  continue · ?  question · e  end
  !assign [Role] AI/me  ·  !pick  ·  !skip
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

For **Dialog Workshop mode**, also show:

```
  DIALOG WORKSHOP
  Dialogue exchanges found : [count]
  Characters               : [list]
  Your character(s)        : [list or — if all AI]

Type your character's line to respond in-character.
AI plays all other character turns automatically.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Wait for `c` to begin.

---

## Step 5 — Play-Through Loop (play mode)

Repeat for each segment until exhausted or user types `e`:

**Present the segment** verbatim:

```
── Segment [N/Total] ────────────────────────────────────────

[beat text or dialogue block from outline or draft]

─────────────────────────────────────────────────────────────
```

**Generate AI role responses** (scene characters first, then Author, Lector, optional roles last):

```
[Symbol] [RoleName]
[2–5 sentence response from that role's perspective on this segment]
```

Role rules:
- **Character** roles speak in first person from inside the scene — motivations, what they noticed, what they want
- **Author** asks: does this beat do what the plan requires?
- **Lector** reacts as a careful reader: what worked, what tripped
- **Coverage Reader** evaluates commercial potential, clarity, concept execution
- If a role has nothing meaningful to add: `[Symbol] [RoleName] — (no note)`
- For user-assigned roles: prompt the user for their response and wait

**Pause point**:

```
────────────────────────────────────────────────────────────
  c  continue · ?  question · e  end · !assign · !pick · !skip
────────────────────────────────────────────────────────────
```

Accumulate all role responses and user answers in the **session log**.

---

## Step 6 — Dialog Workshop Loop (dialog mode)

### DW-1 — Build Exchange Index

Parse the target file. For every contiguous block where 2+ characters exchange lines, assign: `EX-1`, `EX-2`… Within each exchange, split by speaker turn: `EX-1.T1`, `EX-1.T2`…. Store non-dialogue beats as context dividers (displayed as summaries, not played).

### DW-2 — Pre-Exchange Briefing

```
── Exchange [EX-N] · [N] turns ───────────────────────────────
[Context divider summary if present]
Characters: [list with AI/User assignment]
──────────────────────────────────────────────────────────────
```

Wait for `c` to begin the exchange.

### DW-3 — Turn-by-Turn Improvisation

**AI-assigned character turn**: generate one dialogue line strictly from the character's voice signature (arc state, vocabulary register, speech pattern). Write as raw dialogue only — no action beats, no attribution tags.

```
🎭 [CharacterName]
"[line]"
```

**User-assigned character turn**:
```
🎭 [CharacterName] (Your turn)
Type your line:
```

After every turn (AI or user), the **Subtext Tracker** logs silently:
- Stated want (surface)
- Hidden want (arc + context)
- Deflection status: `Deflect / Comply / Break`
- Concealment score: `HIGH / MED / LOW`

### DW-4 — Post-Exchange Debrief

```
🔇 Subtext Tracker — EX-[N] debrief

| Turn | Character | Stated | Hidden want | Deflection | Concealment |
|---|---|---|---|---|---|
| T1 | [name] | [surface] | [hidden] | [D/C/B] | [H/M/L] |

Subtext contract status: HELD / BROKEN / PARTIALLY MET
[One sentence: what was achieved or failed]
```

Pause prompt adds `!replay` (replay from top) and `!replay swap` (invert role assignments).

---

## Step 7 — Insight Capture

Throughout the session, flag issues and suggestions:

- `ISSUE HIGH` — structural beat fails its plan function; character violates their arc; subtext broken too early
- `ISSUE MED` — dialogue too on-the-nose; beat underplayed; voice drift
- `SUGGESTION LOW` — alternative approach worth exploring
- `CONFIRM` — beat works exactly as intended

Auto-generated from Dialog Workshop:
- Turn with `Deflection: Break` + `Concealment: LOW` → `ISSUE HIGH`: character states hidden want directly
- Exchange with `Subtext contract: BROKEN` → `ISSUE HIGH`: exchange fails its dramatic requirement
- User improvised line diverges from voice signature → `SUGGESTION MED`: instinct vs. character bible

---

## Step 8 — Write Back Revision Notes (end of session)

When the user types `e`, ask:

**For `dialog` mode only — revised dialogue output**:
```
Generate a revised dialogue draft from this session?

  1  Yes — assemble best turns into a clean dialogue block
  2  Yes — AI rewrite incorporating all subtext notes
  3  No — save insights only

Enter 1–3:
```

Option 1: assemble accepted turns from the final attempt of each exchange into a clean screenplay dialogue block.
Option 2: generate a complete AI-authored rewrite satisfying all subtext requirements identified in DW-1.

**Write session output** as a Fountain block comment appended to the target file (outline or draft):

```fountain
/*
ROLEPLAY SESSION — [YYYY-MM-DD]
Mode     : [PLAY / DIALOG WORKSHOP]
Segments : [count played] / [total]

Issues:
  ISSUE HIGH — [segment] — [description]
  ISSUE MED  — [segment] — [description]

Suggestions:
  SUGGESTION LOW — [segment] — [description]

Confirmations:
  CONFIRM — [segment] — [description]

[## Dialog Workshop Draft (if option 1 or 2 selected)
CHARACTER_A
Line.

CHARACTER_B
Response.
]
*/
```

---

## Step 9 — Character Voice Modes (non-play modes)

### 9a — Single Character Mode (`[CHARACTER_NAME]`)

Load voice signature, speech patterns, vocabulary register, sample dialogue, lines they would never say, behavioral tells. Determine arc state.

Enter roleplay — respond to user prompts as the character:

```
CHARACTER CUE
Dialogue line here. (Parenthetical only if needed.)
```

Stay in character unless user types `[OUT OF CHARACTER:]`. After each exchange, note: `[Subtext: ...]`

### 9b — Two-Character Improv (`[CHARACTER_A] vs [CHARACTER_B]`)

Load both profiles. If `--scene [SCENE_ID]`: read the scene outline for dramatic purpose and what each character wants. If no scene: ask for the situation.

Run alternating dialogue blocks until user says "scene" or the situation resolves.

### 9c — Voice Test Mode (`--voice-test`)

Present 5 sample lines in the character's voice covering: confrontation, deflection, humor, vulnerability, deception. For each, note the voice marker demonstrated. Ask: "Does this feel right? What would you change?"

### 9d — After Any Character Voice Session

- Offer to save flagged dialogue exchanges to `characters/[name].md § Dialogue Style` as additional samples
- Offer to create a new dialogue note in `agent-file.md`
- **Voice consistency check**: compare all generated lines to the "lines they would never say" list in the character profile. Flag any generated line that conflicts.

**Note**: Character voice modes do not produce draft `.fountain` content directly — they are voice development and testing tools. Use output to inform `speckit.implement` when drafting scenes.
