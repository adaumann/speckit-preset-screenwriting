# Writing Tasks: [STORY_TITLE]

<!-- Feature: [FEATURE_DIR] | Generated: [GENERATION_DATE] -->
<!-- Total tasks: NNN | Scenes: NN | Acts: NN -->
<!-- Parallel opportunities: NN | MVP scope: Act I complete + pilot climax -->

---

## Task Format

```
- [ ] TXXX [P] [AS-n] Action: Description (`draft/{ACT}{beat}_{SlugName}.fountain`)
```

- `[P]` — can be drafted in parallel with other `[P]` tasks in the same phase
- `[AS-n]` — story thread label (AS-1 = A-story, AS-2 = B-story, AS-3 = C-story)
- No `[P]` marker = sequential dependency on prior task
- Output paths use the structure-aware scene naming convention:
  `draft/{STRUCTURE_PREFIX}{act}.{beat}_{SlugName}.fountain`
  - STRUCTURE_PREFIX: `F` (three-act feature), `STC` (save-the-cat), `P` (tv-pilot),
    `NET` (network-episode), `CBL` (cable-episode), `STG` (stage-play)
  - Act digit: act/part number (1, 2, 3...)
  - Beat number: 3-digit sequential within each act (101, 102, 201...)
  - Slug name: PascalCase, 2–4 words derived from the slug line (e.g., `PolicePrecinct`, `AbandonedWarehouse`, `FinalConfrontation`)
  - Examples: `draft/F1.101_OrdinaryWorld.fountain`, `draft/STC.201_FunAndGames.fountain`, `draft/P1.101_ColdOpen.fountain`

---

## Phase 1: Development & Story Bible

<!-- Complete before any scene drafting. Output goes to specs/[FEATURE_DIR]/ -->

- [ ] T001 Research: Complete historical, technical, or world research needed for authenticity (`research.md`)
- [ ] T002 [P] Profile: Write full character profile — A-story protagonist (wound, arc, visual signature, key contradiction) (`characters/[name].md`, register in `characters.md`)
- [ ] T003 [P] Profile: Write full character profiles — all major supporting characters (`characters/[name].md` each, register in `characters.md`)
- [ ] T004 [P] World: Document world rules, primary locations with visual/atmospheric identity (`world-building.md`, `locations.md`)
- [ ] T005 Beat Sheet: Lock structural skeleton — all major beats with page targets (`beat-sheet.md`)
- [ ] T006 [P] B-Story: Document B/C-story beat sheets with A-story convergence points (`subplots.md`)
- [ ] T007 [P] Themes: Register primary motif and thematic question (`themes.md`)

## ⚠️ CRITICAL CHECKPOINT: Story Bible Complete

**Do not begin drafting until all Phase 1 tasks are complete.**

Verify before proceeding:
- [ ] `constitution.md` has no `[NEEDS CLARIFICATION]` markers
- [ ] All major characters have documented visual/behavioral signatures
- [ ] All Chekhov items in spec.md have an assigned pay-off scene
- [ ] `beat-sheet.md` or `episode-outline.md` locked and approved
- [ ] Budget-tier constraints reviewed — no impossible scenes in Act I

---

## Phase 2: Act I — Setup (≈25% of page target)

<!-- Establish world, protagonist, inciting incident, first act break.
     Scene IDs use the structure-aware prefix from plan.md: {PREFIX}{act}.{beat}_{SlugName} -->

- [ ] T008 [AS-1] Draft: Opening image — establish status quo and world-before (`draft/F1.101_OpeningImage.fountain`)
- [ ] T009 [AS-1] Draft: Introduce protagonist in action — want visible, wound hinted (`draft/F1.102_ProtagonistIntro.fountain`)
- [ ] T010 [AS-1] Draft: Inciting incident — disruption of the ordinary world (`draft/F1.103_IncitingIncident.fountain`)
- [ ] T011 [P] [AS-2] Draft: B-story introduced — first scene carrying the theme (`draft/F1.104_BStoryOpen.fountain`)
- [ ] T012 [AS-1] Draft: Debate — protagonist resists the call; cost of refusal visible (`draft/F1.105_Debate.fountain`)
- [ ] T013 [AS-1] Draft: Plot Point 1 — the threshold; life permanently changes (`draft/F1.106_PlotPoint1.fountain`)

**Phase 2 Checkpoint**: Does the dramatic question feel urgent? Would an audience watch Act II?

---

## Phase 3: Act II-A — Rising Action (≈25%)

<!-- Protagonist enters new world, faces first tests, midpoint. -->

- [ ] T014 [AS-1] Draft: New world — protagonist's first action in the upside-down situation (`draft/F2.201_NewWorld.fountain`)
- [ ] T015 [P] [AS-2] Draft: B-story development — complicates or parallels A-story (`draft/F2.202_BStoryDev.fountain`)
- [ ] T016 [AS-1] Draft: Fun and games / promise of the premise — core genre experience delivered (`draft/F2.203_FunAndGames.fountain`)
- [ ] T017 [AS-1] Draft: Midpoint — false peak or dark mirror; stakes double (`draft/F2.204_Midpoint.fountain`)

**Phase 3 Checkpoint**: Is the protagonist's internal wound beginning to surface under pressure?

---

## Phase 4: Act II-B — Dark Night (≈25%)

<!-- Antagonist force escalates, internal flaw costs protagonist, all is lost. -->

- [ ] T018 [AS-1] Draft: Bad guys close in — antagonist force escalates (`draft/F2.301_BadGuysCloseIn.fountain`)
- [ ] T019 [P] [AS-2] Draft: B-story crisis — relationship or thematic crisis (`draft/F2.302_BStoryCrisis.fountain`)
- [ ] T020 [AS-1] Draft: Internal flaw costs protagonist — the wound creates the loss (`draft/F2.303_FlawCosts.fountain`)
- [ ] T021 [AS-1] Draft: All is lost — worst fear realized (`draft/F2.304_AllIsLost.fountain`)
- [ ] T022 [AS-1] Draft: Dark night of the soul — protagonist at rock bottom (`draft/F2.305_DarkNight.fountain`)
- [ ] T023 [AS-1] Draft: Plot Point 2 — catalyst for Act III; protagonist chooses to act (`draft/F2.306_PlotPoint2.fountain`)

**Phase 4 Checkpoint**: Is the all-is-lost moment the logical consequence of the flaw established in Act I?

---

## Phase 5: Act III — Resolution (≈25%)

<!-- Protagonist uses the need (not just the want); subplots resolved; closing image. -->

- [ ] T024 [AS-1] Draft: Finale gathering — protagonist with new understanding prepares final action (`draft/F3.401_FinaleGathering.fountain`)
- [ ] T025 [AS-1] Draft: Climax — protagonist confronts antagonist force; dramatic question answered (`draft/F3.402_Climax.fountain`)
- [ ] T026 [P] [AS-2] Draft: B/C-story resolution — subplots closed (`draft/F3.403_SubplotResolution.fountain`)
- [ ] T027 [AS-1] Draft: Resolution — new world established; transformation visible in behavior (`draft/F3.404_Resolution.fountain`)
- [ ] T028 [AS-1] Draft: Closing image — mirror of opening image; transformation confirmed (`draft/F3.405_ClosingImage.fountain`)

**Phase 5 Checkpoint**: Does the protagonist's final action require the internal change from Act I? Is the closing image the thematic answer to the opening image?

---

## Phase 6: Revision & Checking

- [ ] T029 Checklist: Run speckit.checklist on all scenes — flag failing gates (`checklists/`)
- [ ] T030 Continuity: Run speckit.continuity — check set/prop/costume continuity, character arc consistency, open threads
- [ ] T031 Format: Run speckit.format — validate slug lines, action line length, parentheticals, camera directions
- [ ] T032 Pacing: Run speckit.pacing — review tension arc; flag sagging midpoint or undersold climax
- [ ] T033 Revise: Run speckit.revise on any scene with failing checklist items (`draft/[SCENE_ID]_v2.fountain`)

---

## Phase 7: Polish & Export

- [ ] T034 Polish: Run speckit.polish on all revised scenes — action line compression, on-the-nose dialogue, format cleanup
- [ ] T035 Statistics: Run speckit.statistics — confirm page count, dialogue %, act-break positions
- [ ] T036 Synopsis: Run speckit.synopsis — generate one-page and full synopsis (`synopsis.md`)
- [ ] T037 Export: Run speckit.export --format fountain → assembled script in Fountain format
- [ ] T038 Export: Run speckit.export --format fdx → Final Draft XML for submission
