---
description: Sensitivity and representation review — flags cultural misrepresentation, harmful tropes, and identity portrayal issues across drafted scenes. Also checks for broadcast and streaming platform content standard concerns. Read-only analysis with severity tiers (CRITICAL / WARNING / NOTE) and per-issue remediation guidance.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -RequireTasks -IncludeTasks
handoffs:
  - label: Revise Scene
    agent: speckit.revise
    prompt: Revise this scene to address the sensitivity issues identified in the report
    send: false
  - label: Update Story Bible
    agent: speckit.constitution
    prompt: Add representation guidelines to the story bible based on the sensitivity review findings
    send: false
  - label: Run Continuity Check
    agent: speckit.continuity
    prompt: Run a full continuity check after sensitivity revisions
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — full sensitivity review of all drafted scenes
- `[SCENE_ID]` — scope to a single scene (e.g. `F.021`)
- `[SCENE_ID]–[SCENE_ID]` — scope to a scene range
- `--category [name]` — scope to one check category: `representation`, `tropes`, `historical`, `language`, `trauma`, `broadcast`
- `--genre [genre]` — override genre detection for targeted rules (e.g. `--genre historical-drama`, `--genre sci-fi`)

---

## Purpose

`speckit.sensitivity` reviews drafted scenes for issues that could harm, misrepresent, or inadvertently stereotype real or fictional groups — and flags content that may conflict with broadcast, streaming, or platform standards.

**This command is**:
- A first-pass screening tool — not a substitute for human sensitivity readers
- Read-only — it never rewrites prose, only flags and advises
- Scope-aware — genre conventions are respected (an invented fantasy culture has different rules than a historical drama set in 1940s Berlin)

**Six check categories**:

| Category | What it covers |
|---|---|
| **Representation** | Identity portrayal: race, ethnicity, gender, sexuality, disability, religion, class |
| **Tropes** | Harmful or tired narrative tropes: Magical Negro, Bury Your Gays, Inspiration Porn, Exotic Other, Fridging, Bury Your Gays, Disposable Woman |
| **Historical** | Anachronisms: language, technology, attitudes, social structures, dates, terminology out of period |
| **Language** | Slurs, outdated clinical terms, dehumanizing descriptors, cultural terms used incorrectly |
| **Trauma** | Depictions of violence, assault, mental illness, addiction, grief — sensitivity to survivors |
| **Broadcast** | Content that may conflict with FCC standards (US broadcast), Ofcom guidelines (UK), BBFC ratings, or major streaming platform content policies (Netflix, Amazon, HBO/Max, Disney+) |

---

## Execution Steps

### Step 1 — Setup

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`. Determine scope from arguments.

Load:
- `constitution.md` — genre, tone, budget tier, target platform/network (if set)
- `spec.md` — stated audience, subject matter warnings
- Target `.fountain` files from `FEATURE_DIR/draft/`
- `characters.md` / `characters/` — identity details for portrayed groups

---

### Step 2 — Category Checks

Run all relevant categories (or the scoped category if `--category` flag is set).

**Representation check**:
- Are characters from marginalized groups portrayed with interiority and agency, or reduced to function?
- Are harmful stereotypes present in action lines or dialogue?
- Are disability, neurodiversity, or mental illness depicted with accuracy and without reducing the character to their condition?
- Are class dynamics handled with specificity rather than caricature?

**Tropes check**:
- Scan for: Magical Negro, Manic Pixie Dream Girl, Bury Your Gays, Inspiration Porn, Exotic Other, Fridging, Disposable Woman, Villain by Disability, Tokenism
- Flag if the trope appears unremediated (it may appear intentionally subverted — note that distinction)

**Historical check** (if genre is period-set):
- Anachronistic terminology in action lines or dialogue
- Social behaviors inconsistent with the period
- Technology, objects, or practices out of era

**Language check**:
- Slurs used without narrative purpose or with apparent authorial endorsement
- Outdated clinical terms (e.g., "retarded", "insane") in contexts that normalize them
- Cultural terms borrowed without adequate understanding (verify against research.md if present)

**Trauma check**:
- Sexual violence: is it handled with specificity and gravity, not used as backstory shorthand?
- On-screen violence: is it proportionate to the story's purpose?
- Self-harm and suicide: does the depiction follow safe messaging principles?
- Addiction: is it depicted with the complexity it deserves?

**Broadcast check**:
- Note content elements that typically require TV-MA / R / 18 ratings:
  - Explicit sexual content (graphic nudity, explicit sex scenes)
  - Extreme violence (graphic gore, torture)
  - Strong language density
- Flag any content that would likely be prohibited on specific platforms noted in `constitution.md`
  - US broadcast (FCC): no explicit nudity, language limits
  - Children's platforms (Disney+): strict violence and language limits
  - UK (Ofcom/BBFC): note relevant broadcast watershed rules if applicable
- **Note**: These are advisory flags only — the screenwriter decides whether the content is appropriate for their target platform.

---

### Step 3 — Output Report

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SENSITIVITY REVIEW — [TITLE]
  Scope: [all scenes / SCENE_ID / category]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

For each issue found, output:

```
[SEVERITY] [CATEGORY] — Scene [SCENE_ID]
Issue    : [Clear description of the problem]
Evidence : "[quoted action line or dialogue]"
Risk     : [Why this is a problem]
Guidance : [Specific remediation guidance]
```

**Severity tiers**:
- `CRITICAL` — actively harmful; likely to cause real-world harm or serious misrepresentation
- `WARNING` — potentially harmful; recommend revision
- `NOTE` — informational; may be intentional, flagged for author awareness

**Summary**:
```
CRITICAL: N | WARNING: N | NOTE: N
Recommendation: [REVISE / REVIEW WITH SENSITIVITY READER / PROCEED]
```

**Broadcast advisory** (if any broadcast flags):
```
BROADCAST ADVISORY
Target platform: [from constitution.md or 'not specified']
Content flags  : [list]
Likely rating  : [TV-MA / R / 15 / 18 / equivalent]
Notes          : [Platform-specific advisory]
```

---

### Step 4 — No auto-save

This command is read-only. It does not save any files automatically. The report is displayed only.

Offer the handoff options if any CRITICAL or WARNING items were found.
