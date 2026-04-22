---
description: Version management for screenplay drafts — list versions, compare two versions side by side (dialogue and action lines), restore a previous version, and tag the current version as a milestone.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --paths-only
  ps: scripts/powershell/check-prerequisites.ps1 -Json -PathsOnly
handoffs:
  - label: Continue Drafting
    agent: speckit.implement
    prompt: Continue drafting from the restored version
    send: true
  - label: Polish Scene
    agent: speckit.polish
    prompt: Run a polish pass on the restored version
    send: true
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

Accepted arguments:
- *(no argument)* — show full version inventory for all scenes
- `[SCENE_ID]` — show version history for a specific scene (e.g. `F.021`)
- `[SCENE_ID] diff [v1] [v2]` — compare two versions of a scene (e.g. `F.021 diff v1 v2`)
- `[SCENE_ID] restore [vN]` — restore a specific version as the current working file
- `[SCENE_ID] tag [vN] [label]` — tag a version as a milestone (e.g. `F.021 tag v3 first-pass-complete`)
- `all diff` — summarize changes across all scenes from their first to current version

---

## Purpose

`speckit.versions` tracks the version history of screenplay `.fountain` files. Each time `speckit.polish`, `speckit.revise`, or `speckit.format` saves a new draft, the new version is appended as `_vN.fountain`. This command makes those versions navigable.

Version files follow the naming convention:
- `FEATURE_DIR/draft/[SCENE_ID]_[SceneName].fountain` — current working version
- `FEATURE_DIR/draft/[SCENE_ID]_[SceneName]_v1.fountain` — first saved version
- `FEATURE_DIR/draft/[SCENE_ID]_[SceneName]_v2.fountain` — second revision, etc.

---

## Execution Steps

### Status mode (no argument or `[SCENE_ID]`)

1. Scan `FEATURE_DIR/draft/` for all `.fountain` files.
2. For each scene, group files by scene ID, identify version series.
3. Output the version inventory table:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  VERSION INVENTORY — [TITLE]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Scene       | Versions | Current | Milestones       | Pages
────────────┼──────────┼─────────┼──────────────────┼──────
F.001       | v1→v3    | v3      | v2: polished     | 4.5
F.002       | v1→v2    | v2      | —                | 3.0
...
```

---

### `diff [v1] [v2]` mode

1. Load both version files.
2. Parse the Fountain content into sections: scene heading, action lines, dialogue blocks.
3. Output a structured diff:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  VERSION DIFF — [SCENE_ID] / v[N] vs v[N]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ACTION LINES — Changes:
  [+] Added line: "She crosses to the window."
  [-] Removed line: "She walks toward the far wall."

DIALOGUE — [CHARACTER_NAME]:
  v1: "I don't know what you're asking."
  v2: "I don't understand the question."

SCENE HEADING:
  No change.

Summary: [N] action line changes, [N] dialogue changes, [N] heading changes.
```

---

### `restore [vN]` mode

**Destructive action — requires confirmation.**

1. Confirm: "Restoring v[N] will overwrite the current `[SCENE_ID].fountain` file. Your current version will be saved as `_prev.fountain` first. Proceed? (y/n)"
2. If confirmed:
   - Copy current file to `[SCENE_ID]_prev.fountain`
   - Copy `[SCENE_ID]_v[N].fountain` to `[SCENE_ID].fountain`
3. Report: restored version, backup file created.

---

### `tag [vN] [label]` mode

1. Find the version file `[SCENE_ID]_v[N].fountain`.
2. Append to the Fountain comment header block:
   ```
   /* MILESTONE: [label] — [date] */
   ```
3. Report: milestone tag added.

---

### `all diff` mode

1. For each scene with more than one version:
   - Count action line changes from v1 to current
   - Count dialogue changes
2. Output a summary table:

```
Scene  | Action changes | Dialogue changes | Net page delta
────────┼───────────────┼─────────────────┼───────────────
F.001   | 12             | 4                | +0.5
F.002   | 3              | 7                | -0.3
```
