---
description: Generate a professional writer bio from author information in the story bible (§ VIII Author Information). Two modes — short (50 words, query/pitch use) and long (150 words, press kit / website use). Writes bio to agent-file.md § VIII.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
handoffs:
  - label: Update Pitch Document
    agent: speckit.pitch
    prompt: Update the pitch document with the new writer bio
    send: true
  - label: Update Story Bible
    agent: speckit.constitution
    prompt: Update the author information section of the story bible
    send: false
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — generate both short and long bio versions
- `short` — generate only the 50-word bio
- `long` — generate only the 150-word bio
- `update` — regenerate both versions (overwrites existing bio in `agent-file.md`)
- `--person [name]` — specify a co-writer's name to generate a joint credit bio

---

## Purpose

`speckit.bio` generates polished writer bios from the author metadata stored in `constitution.md § VIII Author Information`. It produces two versions:

- **Short bio** (~50 words): Used on query letters, pitch documents, and contest submissions. Third-person, professional, focused on credits and professional context.
- **Long bio** (~150 words): Used on personal websites, press kits, and festival materials. Third-person, may include education, background, and influences.

---

## Execution Steps

### Step 1 — Load Author Information

Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`.

Load `constitution.md`. Read `§ VIII Author Information`:
- Author legal name
- Professional/pen name (if set)
- Location (city, country)
- Notable credits (produced screenplays, contest placements, writing programs)
- Representation (manager/agent, if applicable)
- Education (film school, writing programs)
- Website / contact
- Any personal detail the author wants included

If `§ VIII` is incomplete or contains placeholder text, ask the author to fill in missing fields before generating. List the specific missing fields.

---

### Step 2 — Generate Short Bio (~50 words)

Write a polished third-person bio for query/pitch use. Structure:
1. Name (pen name if set, otherwise legal name)
2. Most notable credit or professional context (writing program, contest, production)
3. The project this bio accompanies (title, format, genre)
4. Location (optional, omit if not provided)

**Tone**: professional, confident, precise. No puffery ("gifted writer", "passionate storyteller"). State facts.

Example structure:
> [NAME] is a [location]-based screenwriter. [His/Her/Their] work includes [credit]. [TITLE] is [his/her/their] [feature/pilot] in the [genre] genre. [He/She/They] can be reached at [contact].

---

### Step 3 — Generate Long Bio (~150 words)

Write a full bio for press kit / website use. Include:
1. Opening: Name, professional identity, notable credits
2. Background: Education, writing programs, relevant experience
3. Work: Description of current project and what drew the writer to it
4. Personal: Location, interests relevant to the work (optional)
5. Close: Contact / representation / website

---

### Step 4 — Output and Save

Display both versions.

Ask: "Save bios to `agent-file.md § VIII Writer Bio`? (y/n)"

If confirmed:
- Open `FEATURE_DIR/agent-file.md`
- Write both versions under `§ VIII Writer Bio`
- Also update `pitch-deck.md § About the Writer` with the short bio (if the file exists)

Report: files updated.
