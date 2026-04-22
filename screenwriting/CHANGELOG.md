# Changelog

All notable changes to the `screenwriting` preset will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] — 2026-01-01

### Added

Initial release of the `screenwriting` preset for speckit `>=0.5.0`.

#### Templates (25)

- `constitution-template.md` — Story bible: format, medium, act structure, craft rules, author info
- `spec-template.md` — Screenplay brief: logline, premise, format table, character arcs, plot requirements
- `plan-template.md` — Structure plan: act map, beat sheet, scene outline, Phase 0 doc tracker
- `tasks-template.md` — Scene-by-scene task list with story thread labels (AS-1/AS-2/AS-3)
- `checklist-template.md` — Scene quality checklist: FMT/SCN/ACT/DLG/VIS/STR/PGN categories
- `characters-template.md` — Character profile: vital statistics, essence, dramatic function, voice, arc, scene log
- `beat-sheet-template.md` — Structural beat sheet for feature/TV (three-act / Save the Cat / TV pilot structures)
- `episode-outline-template.md` — TV episode outline with act breaks, cold open, tag
- `scene-card-template.md` — Scene-level card: goal, conflict, outcome, dramatic value, page target
- `scene-outline-template.md` — Expanded scene outline used as gate before `speckit.implement`
- `series-bible-template.md` — TV series bible: series engine, season arcs, episode register, world rules
- `pitch-deck-template.md` — Pitch document: logline, comps, characters, story overview, submission tracker
- `glossary-template.md` — Canonical terms, character names, location slug-line forms, usage rules
- `research-template.md` — Research item tracker with RES-NNN IDs, story risk, and scene assignments
- `subplots-template.md` — B-story / C-story beat sheets with convergence map
- `relationships-template.md` — Character relationship arc beat sheets with target page references
- `themes-template.md` — Motif registry with visual/image-based occurrence tracking
- `timeline-template.md` — Slug-line chronology in both fabula and narrative order
- `world-building-template.md` — World rules (WR-NNN), geography, culture, technology
- `locations-template.md` — INT./EXT. location cards with canonical slug-line forms, visual identity, production notes
- `feedback-template.md` — Feedback log: Structure/Character/Pacing/Dialogue/Format categories, severity tiers
- `synopsis-template.md` — One-page and full synopsis; TV: pilot synopsis + season arc overview
- `characters-index-template.md` — Master character roster with A/B/C-story column, episode count for TV
- `agent-file-template.md` — Writer's submission file: page count, scenes not chapters, writer bio
- `craft-rules-template.md` — Craft rule sets: FR (format), SR (structural), DR (dialogue), STR (story)

#### Commands (31)

**Development**
- `speckit.constitution` — Set format, medium, act structure, action line style, dialogue register
- `speckit.specify` — Create screenplay brief from concept
- `speckit.clarify` — Resolve ambiguity in the brief before planning
- `speckit.brainstorm` — Free-form brainstorm session for any topic

**Structure**
- `speckit.plan` — Build structure plan and generate all Phase 0 supporting documents
- `speckit.analyze` — Pre-draft structural analysis and story bible alignment check

**Drafting**
- `speckit.tasks` — Generate scene-by-scene task list
- `speckit.outline` — Generate and approve per-scene outlines (gates `speckit.implement`)
- `speckit.implement` — Draft scenes in Fountain format
- `speckit.research` — Research item tracking and draft-scan for unsupported claims

**Revision & Quality**
- `speckit.checklist` — Scene-level quality checklist (FMT/SCN/ACT/DLG/VIS/STR/PGN)
- `speckit.continuity` — Post-draft continuity and story bible compliance check
- `speckit.pacing` — Macro- and micro-pacing analysis
- `speckit.revise` — Targeted scene revision from feedback, continuity, coverage, or checklist
- `speckit.polish` — Final line-level polish pass (action compression, dialogue cleanup)
- `speckit.format` — Screenplay format audit (slug lines, action length, character cues)
- `speckit.sensitivity` — Sensitivity and representation review; broadcast standards advisory
- `speckit.feedback` — Structured feedback log management

**Character & World**
- `speckit.interview` — In-character dialogue session with a character
- `speckit.roleplay` — Dialogue voice-testing and two-character scene mode
- `speckit.series` — TV series bible management (init / update / status / add-episode)
- `speckit.glossary` — Canonical term and slug-line management and audit
- `speckit.versions` — Version history navigation for `.fountain` draft files

**Submission**
- `speckit.synopsis` — One-page and full synopsis generation
- `speckit.coverage` — Industry-format self-coverage report
- `speckit.pitch` — Pitch document generation with submission tracker
- `speckit.bio` — Writer bio generation (short and long)
- `speckit.export` — Assemble and export to Fountain / FDX / PDF

**Utilities**
- `speckit.status` — Project dashboard: scene table, page counts, task completion
- `speckit.statistics` — Page count, act breakdown, dialogue vs. action statistics
- `speckit.help` — Workflow navigator: phase detection, next-action guidance

#### Scripts

- `scripts/python/export.py` — Screenplay assembly and export: Fountain passthrough, FDX conversion, PDF via Afterwriting CLI

#### Sequence Diagrams

- `SEQ_01_DEVELOPMENT.puml` — Development phase: concept to locked brief
- `SEQ_02_STRUCTURE.puml` — Structure phase: plan and supporting documents
- `SEQ_03_DRAFT.puml` — Draft phase: tasks, outline gate, scene implementation
- `SEQ_04_REVISION.puml` — Revision phase: checklist, continuity, polish, format
- `SEQ_05_PITCH.puml` — Pitch phase: synopsis, coverage, pitch document
- `SEQ_06_PRODUCTION.puml` — Production phase: export to Fountain / FDX / PDF
