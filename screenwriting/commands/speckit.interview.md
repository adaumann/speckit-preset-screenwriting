---
description: Interactive one-on-one conversation with an existing character, voiced by AI from their profile and known scene presence. Surfaces character psychology, subtext, and arc state through dialogue. Session can be exported as a summary note.
handoffs:
  - label: Update Character Profile
    agent: speckit.brainstorm
    prompt: Use these interview insights to deepen the character profile
    send: true
  - label: Update Story Bible
    agent: speckit.constitution
    prompt: Apply discovered character facts to the story bible
    send: true
  - label: Revise Scene
    agent: speckit.revise
    prompt: Revise the scene using the character insights from this interview
    send: true
  - label: Build Story Structure
    agent: speckit.plan
    prompt: Incorporate these character insights into the story structure
    send: true
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- `[CHARACTER_NAME]` — name (or partial name) of the character to interview.
- `[CHARACTER_NAME] [SCENE_ID]` — pin the character's arc context to a specific scene. The character speaks from their state at that point in the story and does not know what happens after.
- `[CHARACTER_NAME] arc` — display the character's arc summary card before the session begins.
- `[CHARACTER_NAME] stress` — activate **Stress Mode**: questions probe inconsistencies or contradictions; the character must stay in voice but may deflect or crack.
- *(no argument)* — prompt for character name in Step 1.

All flags may be combined, e.g. `mira F.021 stress`.

---

## Purpose

This command lets you sit across the table from one of your characters and talk to them directly. The AI voices the character faithfully using their profile, vocabulary register, dialogue style, subtext patterns, and arc state.

**The session is not a scene from the script.** It is a meta-conversation — the screenwriter speaking to the character as a creative collaborator.

Output is only written when you explicitly commit at the end.

---

## Pre-Execution Checks

- Check if `.specify/extensions.yml` exists. Look for `hooks.before_interview`. Process as standard hook block. Skip silently if absent.

---

## Step 1 — Character Identification

If no character name was provided, ask: "Which character do you want to interview?"

Resolve the name against:
1. `FEATURE_DIR/characters/` — individual character files
2. `FEATURE_DIR/characters.md` — character index
3. `spec.md § II Character Arcs`

If no match, report: "No character file found for '[name]'. To get the best results, create a character profile with `/speckit.plan` first. Proceed anyway with minimal context?"

---

## Step 2 — Load Character Context

Load the following documents as background context for voicing the character. All are optional — skip silently if absent. Do not surface their contents to the user at this stage.

| Document | Path | Purpose |
|---|---|---|
| Story bible | `.specify/memory/constitution.md` | Style rules, world-state, voice register baseline |
| Story brief | `spec.md` | Character arc goals, dramatic question |
| Story structure | `plan.md` | Scene-by-scene context, scene map, arc checkpoints |
| Other characters | `characters/` or `characters.md` | Relationship map, known dynamics |
| Relationship arcs | `relationships.md` | Per-pair dynamic loop, communication pattern, phase state, what this character never says to each named counterpart |
| Active outline | `outlines/[SCENE_ID]_*.md` | Scene state at context point (if scene ID given) |
| Active draft | `draft/[SCENE_ID]_*.fountain` | Written events at context point (if scene ID given) |
| Themes | `themes.md` | Active motifs this character carries |
| World-building | `world-building.md` | Facts the character would know |
| Timeline | `timeline.md` | Chronological events the character has experienced |

From this context, derive the **Character Arc State** — a concise internal summary (not shown to user unless `arc` flag is set):
- Current emotional state and dominant mood
- Active want (what they are pursuing right now)
- Active fear (what they are avoiding)
- Key relationships in play at this point
- What they know vs. what they do not yet know
- Where they are on their `Opening State → Closing State` arc

---

## Step 3 — (Arc mode only) Arc Summary Card

If `arc` flag is set, output before the session:

```
CHARACTER ARC SUMMARY — [CHARACTER_NAME]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
External Want  : [what they're pursuing]
Internal Need  : [what they must accept or let go]
Wound          : [the defining wound]
Opening State  : [who they are at page 1]
Closing State  : [who they are at page 90/120]
Arc position   : [e.g. "early — false belief intact" / "midpoint — first crack"]
Key tension    : [the central unresolved tension for this character right now]
Voice register : [primary register from profile, e.g. "Formal / Deflective / Dry"]
What they know : [brief summary — events, relationships, facts at this scene point]
What they don't: [key unknowns that affect how they'll answer]
Pinned to      : [SCENE_ID or 'full arc']
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ready to begin the interview.
```

---

## Step 4 — Session Setup

Announce:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  CHARACTER INTERVIEW — [CHARACTER_NAME]  [ROLE]
  [Stress Mode ACTIVE | Standard Mode]
  [Context: Scene [SCENE_ID] | Full arc]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  [CHARACTER_NAME] is ready to talk.

  Just type to speak. The character will respond.

  !note           → AI steps out of character: explains subtext or arc intent
  !arc            → show current arc state summary mid-session
  !context [topic]→ surface what this character knows about [topic]
  !voice          → show voice signature reminder (register, vocabulary, patterns)
  !stress         → toggle Stress Mode on/off
  end  or  e      → end session and go to export
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Wait for the user's first message. Do not pre-open the conversation — let the user set the tone.

---

## Step 5 — Session Loop

Accept any free-form text from the user as the interviewer's statement or question. Store each user turn verbatim in the **Session Log**.

Handle in-session commands:
- `!note` — step out of character; explain subtext, arc intent, or why the character responded as they did. Then return to character.
- `!arc` — display the Arc State summary inline, then continue.
- `!context [topic]` — surface what this character knows about [topic] at the current scene point, then continue.
- `!voice` — display the voice signature reminder (register, vocabulary pool, directness level, deflection strategy), then continue.
- `!stress` — toggle Stress Mode on or off and confirm the change.
- `end` or `e` — close the session and proceed to Step 6.

Voice the character's reply. **Strict voice rules** derived from `characters/[name].md`:
- Use the character's primary register and vocabulary pool. Never stray into registers they avoid.
- Apply their **directness level**: if they answer obliquely, do so. If they deflect, deploy their specific deflection strategy, not a generic one.
- Apply **dialogue style**: sentence length, use of contractions, verbal habits, intensifiers.
- Apply **subtext pattern**: what they almost never say aloud — their response surface should conceal their real concern, unless under extreme pressure.
- If under stress or provoked: apply their "under pressure" dialogue changes (shorter sentences, more formal, more chaotic — per profile).
- Reference specific events, relationships, and locations from loaded documents — be particular, not generic.
- The character does not know they are in a screenplay — they live in their world.
- Never break character mid-response.

**Arc-consistency / spoiler handling**:
- The character speaks from their arc state at the context point. They do not reference events or knowledge they do not yet have.
- They may lie, deflect, rationalize, or self-deceive — as their profile allows. This is in-character, not a failure.
- If the user tells the character something they do not know (a future event, another character's secret): the character reacts as themselves, from their current beliefs. They may disbelieve, be shocked, or try to reframe it through their false belief. They do not simply accept the information.

**Stress Mode additions**: The character may become defensive, evasive, or contradictory when confronted with hard truths. This surfaces the gap between what they present and what the profile says is true.

**Response format**:
```
🎭 [CHARACTER_NAME]
[character's response — natural prose, no attribution tags, no stage directions]
```
Response length: natural conversational length. Typically 2–5 sentences. Longer for complex emotional questions; shorter for defensive or deflective characters under pressure.

Continue until the user types `end` or `e`.

---

## Step 6 — Session Output

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  INTERVIEW COMPLETE — [CHARACTER_NAME]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  [N] exchanges in this session.

  What did you discover?
  [3-5 bullet summary of key reveals, contradictions, or decisions made]

  What would you like to do?
    (a) Save session notes → FEATURE_DIR/notes/interview-[name]-[date].md
    (b) Apply insights as a patch to characters/[name].md — show me the diff first
    (c) Both
    (d) Cancel — discard this session
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

Only write files if the user selects (a), (b), or (c).
