# Story Timeline: [STORY_TITLE]

<!-- Feature: [FEATURE_DIR] | Generated: [GENERATION_DATE] -->
<!-- Chronological tracking for story time (fabula) and screen order (narrative order).
     Critical for non-linear scripts, time-jumps, flashbacks, and multi-timeline structures.
     Used by speckit.continuity to verify temporal coherence. -->

---

## Story Time Parameters

| Parameter | Value |
|---|---|
| Total story span | [e.g., "3 days" / "15 years" / "one afternoon"] |
| Narrative order | [linear / non-linear / parallel timelines / flashback-heavy] |
| Flashback structure | [none / bookend / woven / full non-linear] |
| Time of year | [NEEDS CLARIFICATION] |

---

## Fabula — Chronological Event Order

<!-- Events in the order they HAPPENED in the story world — regardless of screen order.
     Include backstory events that shape the narrative even if never shown. -->

| Event ID | Date / Time | Event | Characters | Shown on screen? |
|---|---|---|---|---|
| FAB-001 | [Date/time] | [NEEDS CLARIFICATION] | [Characters] | Yes / No (backstory) |
| FAB-002 | [Date/time] | [NEEDS CLARIFICATION] | [Characters] | Yes / No |

---

## Narrative Order — Scene Timeline

<!-- Events in the order they APPEAR on screen — the sequence the audience experiences.
     Match scene IDs to fabula events. Note time-of-day for continuity. -->

| Scene ID | Slug line | Fabula event | Story time position | Elapsed time |
|---|---|---|---|---|
| F1.101 | INT./EXT. LOCATION — TIME | FAB-NNN | Day 1, morning | 0h |
| F1.102 | INT./EXT. LOCATION — TIME | FAB-NNN | Day 1, noon | +4h |

---

## Flashback / Flash-Forward Map

<!-- Only complete if the script uses non-linear time. -->

| Scene ID | Type | Jumps to | Fabula time | Returns to | Purpose |
|---|---|---|---|---|---|
| [SCENE_ID] | [flashback / flash-forward / parallel] | [FAB-NNN] | [Date/time] | [SCENE_ID] | [NEEDS CLARIFICATION] |

---

## Continuity Flags

<!-- Time-of-day and elapsed-time inconsistencies found by speckit.continuity. -->

| Scene | Issue | Status |
|---|---|---|
| [SCENE_ID] | [e.g., "Scene set at night but follows a noon scene with no time passage"] | needs fix / fixed |
