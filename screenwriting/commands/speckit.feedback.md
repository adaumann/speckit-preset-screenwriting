---
description: Ingest script notes from any source — table read, development exec, coverage, or sensitivity reader — categorize by issue type, map to scene IDs, generate prioritized revision tasks in tasks.md. Closes the notes round as a proper workflow step.
scripts:
  sh: scripts/bash/check-prerequisites.sh --json --include-tasks
  ps: scripts/powershell/check-prerequisites.ps1 -Json -IncludeTasks
handoffs:
  - label: Revise From Feedback
    agent: speckit.revise
    prompt: Revise the screenplay to address the prioritized feedback
    send: true
  - label: Analyze Structure After Feedback
    agent: speckit.analyze
    prompt: Run a structural analysis to verify the feedback is actionable
    send: true
  - label: Check Project Status
    agent: speckit.status
    prompt: Show current screenplay status and outstanding tasks
    send: true
---

## User Input

```text
$ARGUMENTS
```

Consider user input before proceeding. Accepted arguments:
- A file path or quoted block of raw notes text to ingest
- A source name (e.g. `"Sundance reader"`, `"table read 2026-04-10"`) for labeling the feedback log
- `--reader-type` value: `coverage`, `table-read`, `exec-notes`, `sensitivity`, `beta`
- `triage` — re-run triage only on an existing feedback log without regenerating tasks
- `tasks` — generate tasks from an already-triaged feedback log

## Pre-Execution Checks

- Check if `.specify/extensions.yml` exists and look for `hooks.before_feedback`. Process as standard hook block. Skip silently if absent.

## Purpose

`speckit.feedback` turns unstructured script notes into actionable revision tasks. It:

1. Creates a structured per-source feedback log from raw notes
2. Categorizes issues into five types (Structure / Character / Pacing / Dialogue / Format)
3. Maps issues to specific scene IDs
4. Assigns severity (CRITICAL / MAJOR / MINOR / NOTE)
5. Appends prioritized revision tasks to `tasks.md`

The feedback log becomes the audit trail for the notes round — you can see which issues were addressed and which were declined.

---

## Steps

1. **Setup**: Run `{SCRIPT}` from repo root. Parse `FEATURE_DIR`.

2. **Identify the notes source**:
   - If `$ARGUMENTS` contains a file path → read that file as raw notes
   - If `$ARGUMENTS` contains quoted text → use it directly
   - If a `feedback/` directory exists in `FEATURE_DIR` → list existing feedback log files and ask which to process (or process all unprocessed ones)
   - If nothing provided → ask: "Paste the script notes, or provide a file path."

3. **Create or locate the feedback log file**:
   - Target: `FEATURE_DIR/feedback/<source-slug>-<YYYY-MM-DD>.md` (slugify source name)
   - Use `feedback-template.md` structure
   - Fill Metadata table from `$ARGUMENTS` values and context
   - Paste raw notes verbatim into the **Raw Notes** section

4. **Triage** — parse the raw notes and populate the Categorized Issues tables:

   **Category classification rules**:
   | Keyword signals | Category |
   |---|---|
   | "act doesn't work", "beat feels off", "subplot disappears", "pacing in act", "missing scene", "dead scene", "inciting incident", "midpoint", "climax" | STR — Structure |
   | "motivation unclear", "character wouldn't do this", "arc inconsistent", "voice shifts", "relationship doesn't track" | CHR — Character |
   | "dragged here", "rushed", "overlong scene", "breathless", "dead zone", "rhythm off" | PAC — Pacing |
   | "on-the-nose", "exposition dump", "monologue", "all characters sound the same", "parenthetical for everything" | DLG — Dialogue |
   | "slug line wrong", "camera direction", "unfilmable", "wrong transition", "page count", "format" | FMT — Format |

   **Scene ID mapping**:
   - When the reader references a scene number, slug line, page range, or scene description, map it to the closest `scene_id` by cross-referencing `plan.md ## Scene Outline`
   - When no scene is referenced, mark as `[global]`

   **Severity assignment**:
   - CRITICAL: involves the central story thread, protagonist's core motivation, or a story-logic break that blocks submission
   - MAJOR: degrades reader/viewer experience noticeably, would likely appear in a coverage pass grade
   - MINOR: surface-level craft issue, addressable in polish
   - NOTE: personal preference, stylistic opinion, or "I wonder if…" suggestions

   **Positive notes**: extract any explicit praise or "keep this" comments into the POS table in the feedback log

5. **Resolve duplicates**:
   - If multiple sources flagged the same scene for the same category, merge into one issue with "N sources" noted in the Description
   - Increment severity if ≥2 sources independently raised the same issue

6. **Generate revision tasks** (unless `triage` mode):
   - Scan `tasks.md` for existing `## Notes Round` sections. Determine the next round number: if none exist use Round 1; if one or more exist, use the highest N + 1 **only if the current source's feedback file was not already processed** (check whether any `[<source-slug>·` task IDs already appear in tasks.md — if so, skip task generation and report `ℹ️ Tasks for this source already exist in tasks.md. Use the triage argument to re-triage only.`).
   - Add a section to `tasks.md` under `## Notes Round [N]` with a sub-header: `### [source-name] ([reader-type]) — [YYYY-MM-DD]`
   - One task per CRITICAL and MAJOR issue
   - Issue IDs are prefixed with the source slug to avoid collision when multiple feedback runs exist: `[<source-slug>·STR-001]` (e.g. `[sundance·STR-001]`). When step 5 merges an issue raised by 2+ sources, use the slug of the primary source (earliest date), and note the others: `(also: exec-2026-04-12)`
   - Task format (mirrors existing tasks.md convention):
     ```
     - [ ] [FEEDBACK] [sundance·STR-001] F2.201 — Restructure the midpoint: reader lost the stakes (2 sources)
     - [ ] [FEEDBACK] [sundance·CHR-003] F1.102 — Clarify ALEX's motivation for refusing the offer
     ```
   - MINOR issues: add as a single grouped task per category:
     ```
     - [ ] [FEEDBACK] [MINOR-DLG] Dialogue polish pass — 4 minor dialogue notes (see feedback/sundance-2026-04-10.md)
     ```
   - NOTE items: do NOT add to tasks.md; they are preserved in the feedback log only
   - Fill the **Revision Tasks Generated** table in the feedback log

7. **Cross-reference with story bible**:
   - For any CRITICAL structure note: check whether it conflicts with `constitution.md`
   - If it does: flag as `⚠️ STORY BIBLE CONFLICT — resolution requires /speckit.constitution update`
   - For character notes: verify the issue isn't actually consistent with the character profile before flagging

8. **Update feedback log status** to `tasks generated`

9. **Report**:
   ```
   ✅ Notes processed

   | Metric            | Value                                         |
   |---|---|
   | Source            | [name] ([type])                               |
   | Raw notes         | [N] paragraphs / [N] comments                 |
   | Issues found      | [N] (CRITICAL: N, MAJOR: N, MINOR: N, NOTE: N) |
   | Tasks added       | [N] tasks in tasks.md                         |
   | Feedback log      | FEATURE_DIR/feedback/<filename>.md            |
   | Scenes affected   | [list of scene IDs]                           |
   ```

   If CRITICAL issues found, display them prominently:
   ```
   🔴 CRITICAL issues requiring immediate attention:
   - [STR-001] F2.201 — [description]
   - [CHR-003] F1.102 — [description]
   ```
