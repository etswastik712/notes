---
title: Vault Audit
tags: [meta, type/meta]
---
# Vault Audit · 2026-11-30

The repository root is the Obsidian vault. `00-Home/` is its metadata and navigation layer. Start with [[Home]], read [[Conventions]] for editorial rules, [[Toolkit]] for generators, [[Sources]] for evidence, [[Roadmap]] for coverage, and the dated entries in [[PROGRESS]] for handoffs. [[Dashboard]] and [[Tag Index]] use Dataview, [[Glossary]] is generated from concepts, and [[Interactive Tools]] indexes the HTML tools.

## Where material lives

- **Curated notes** live in the numbered topic folders `01-Topic/`, `02-Topic/`, and so on. The number is an identifier. Course maps, chapter sequences and revision or problem notes sit at the top level. Use `Concepts/` for atomic notes, `Concepts/zettel/` for filed Kurooto notes, and `Interdisciplinary/` for chapters that substantially span subjects. `09-Foundations/` is the shared toolkit.
- **Source files** live under unnumbered `<subject>/<topic>/`, typically in `books/`, `lecture-notes-slides/`, nested `past-papers/`, or `ai-gen-notes/`. Classroom JSON and shared-drive inventories sit at the topic root where available. A folder or filename alone gives no authority to mark material taught. Preserve printed pages, PDF pages, tutorial identifiers and any source uncertainty in provenance.
- **Course activity and captured notes** live in directories such as `ph2113/`, `intro-to-proofs/` and `mt3184-differential-geometry-and-lie-groups/`, alongside `maps/`, `dailies/`, `digests/`, `master/`, `inbox/` and loose `zettel/`. These contain dated notes, course maps, profile/preferences and capture workflow material. Filed zettel keep their original slugs and IDs.
- **Assets** live in `Assets/`. The default attachment path is `Assets/figures/`. The root `attachments/` also exists. Keep editable sources beside the relevant generator or under the existing asset subdirectory.

| # | Curated topic | Main source location | Chapter notes |
|---|---|---|---:|
| 01 | Climate | `earth-and-climate/climate/` | 30 |
| 02 | Eco-Evo | `biology/eco-evo/` | 10 |
| 03 | Thermodynamics and Statistical Mechanics | `physics/thermodynamics-stat-mech/` | 19 |
| 04 | Evolution of Earth and Life | `earth-and-climate/evolution-of-earth-and-life/` | 0 |
| 05 | Landscapes and Geomorphology | `earth-and-climate/landscapes-geomorphology/` | 36 |
| 06 | Quantum Mechanics | `physics/quantum-mechanics/` | 15 |
| 07 | Waves | `physics/waves/` | 0 |
| 08 | Probability | `math/probability/` | 9 |
| 09 | Foundations | shared across source topics | 2 |
| 10 | Group Theory | `math/group-theory/` | 14 |
| 11 | Proofs, Analysis and Topology | `math/proofs-analysis-topology/` | 16 |
| 12 | Inorganic Chemistry | `chemistry/inorganic-chemistry/` | 11 |
| 13 | Neuroscience | `biology/neuroscience/` | 0 |
| 14 | Differential Geometry | `math/differential-geometry/` | 19 |
| 15 | Classical Mechanics | `physics/classical-mechanics/` | 12 |
| 16 | Electrodynamics | `physics/electromagnetism/` | 11 |
| 17 | Quantum Field Theory | `physics/quantum-field-theory/` | 14 |
| 18 | Nuclear and Particle Physics | `physics/particle-physics/` | 9 |
| 19 | Gravitation | `physics/relativity/` | 9 |

Counts use the `type: chapter` frontmatter and include interdisciplinary chapters. Source libraries also contain topics without numbered counterparts.

## Equation-by-equation review · 2026-12-10

The first pass left some derivations with explanations such as “expand and cancel” between two formulas. The revision replaces concrete instances with the actual expansion. In QF01 this includes both link forces on one bead and the signs of the two neighbouring Taylor series. In NP03 the beta-decay spectrum now has separate electron and neutrino radial integrals, with the Jacobian for each. In GR06 the flat FLRW calculation writes out the two curvature contractions before combining them to obtain the time component of the Einstein tensor.

| Check | Result |
|---|---|
| Priority tracks | Each of the 14 QFT, 9 nuclear and particle physics, and 9 gravitation chapters received a locally written mathematical expansion. |
| Other subjects | Every existing teaching chapter was included in the layout pass. Definitions, examples, empirical observations, premises and proofs retain their distinct roles. The formal statement and its proof now occupy separate callouts wherever the former shared a theorem heading and a numbered “Proof” opening. |
| Preservation | Layout-only passes compared the text and equations before and after reflow. The vault regression check compared headings, fenced blocks and generated sections. Explicit mathematical rewrites were checked separately. |
| Interpretation | A freshly displayed equation can present an existing calculation. Counting displays verifies layout coverage. It does not measure how many arguments received an independent mathematical review. |

For examples outside the three tracks, see [[Cauchy-Schwarz Inequality]] for equality in a norm bound, [[GT02 Homomorphisms Normal Subgroups and Quotients]] for quotients and kernels, and [[Water Wave Dispersion]] for how the bed boundary condition selects a vertical wave profile. The stricter link check still reports ambiguous titles in the curated folders and legacy unresolved links in source captures. The strict audit found zero missing targets and 113 ambiguous occurrences in curated notes. Source captures have 197 missing and 55 ambiguous occurrences. Across 1,887 files the standard checker reported zero distinct problems.

Relative to the start of the revision, 932 new or changed display equations were typeset successfully with KaTeX. Seven independent symbolic checks covered the Lorentz cancellation, Gaussian fourth moments, weak mixing eigenvectors, two-channel likelihood maximum, exterior lapse integral, central stellar pressure slope and uniform-sphere rms radius. File checks covered six subject canvases, heading targets, frontmatter, fenced blocks and generated sections. Full visual inspection in the Obsidian desktop app and a line-by-line mathematical certification of every older proof remain outside these verification results.

## Book-format verification · 2026-12-09

The three advanced physics tracks were restructured first. Across their 32 chapters, the principal argument now sets up the objects, identifies the physical or mathematical inputs and works through named steps. The three course maps link directly to examples a third-year reader can follow in order. The other populated subjects use the same conventions at the level appropriate to their material. A field observation, survey assumption or measurement model can lead a worked example. For instance, the Deccan field guide distinguishes a recorded contact from the interpretation that it bounds a lava flow.

The numbered subject folders contain 236 chapters, 1,109 concept notes, 451 filed zettel, 39 practice or problem notes and 32 maps. Comparison with the pre-restructuring version checked existing Markdown headings, fenced diagrams and queries, and generated start/end blocks for loss. All six subject canvases passed file-card and edge-endpoint checks. The archive and course depth boundaries are indexed separately in [[Advanced Physics Coverage and Sources]].

The standard checker covered 1,887 files and reported zero distinct problems. The stricter filename-based checker found zero missing targets in the curated folders after two ocean optics links were pointed to their filed notes. It still counts 113 ambiguous link occurrences there, including duplicate concept names and filed copies of source zettel. It also counts 197 missing and 55 ambiguous link occurrences in source material. These totals count occurrences, so repeated links to the same title contribute multiple times. Verification here used file contents and canvas JSON. Obsidian desktop rendering was not inspected.

## Editorial and visual conventions in use

- Write explanatory English in the surrounding notes' register. Common conventions include British spellings, precise mathematical notation, intuition followed by derivation, dimensional and limiting checks, fully worked practice and a chapter summary. Preserve source terminology in citations. Chapter codes and previous/map/next navigation keep the learning sequence explicit.
- Follow the existing YAML subject, type, scope, by, status, prereq and tag fields where applicable. In course notes, use a syllabus callout and section chips for taught, assigned-book extras and beyond-course extras. Cite sources at the section and in the provenance table. Part II thermodynamics is independent statistical-mechanics study with book provenance and its own unscoped chapter convention.
- Use title wikilinks where unique, folder-qualified links for ambiguous basenames, display aliases after a pipe, and `#page=N` for a PDF's physical page. Concept links on first use, live backlink lists and cross-subject links with a substantive shared idea are distinct navigation aids.
- Mermaid is used for in-note flowcharts. Native JSON Canvas is used for the vault subject map, the Climate course map, the Climate and Thermodynamics revision maps, and the QFT, Nuclear and Particle Physics and Gravitation course maps. The revision map uses a central hub, labelled cascades, file cards and role colours specified in [[Conventions]]. Excalidraw is used for editable diagrams with SVG companions for embedding. Quantitative figures are typically produced by `scripts/fig_*.py` with `figlib.py`, and worked results often have a companion numerical script.
- Interactive pages build from `scripts/interactive/tools/*.js` to `Assets/interactive/` with preview images. Match defaults to the chapter's worked examples and state model assumptions. The embed script owns its marked callouts and the interactive index. LaTeX source and compiled handouts live under `Assets/latex/` and `Assets/pdf/`.
- The global graph depends on static wikilinks from Home through course maps and their generated Atlases. Dataview lists do not create graph edges. `graph_colors.py` controls subject colours and visibility. `graph_spine.py` owns the marked Atlas and chapter blocks. Update a generator when changing its generated content.

## Snapshot and maintenance findings

- The baseline strict link scan reported 27,621 resolved, 113 ambiguous and 2 missing curated link occurrences. The source/capture layer had 2,198 resolved, 55 ambiguous and 197 missing. The standard checker scanned 1,816 files and reported zero distinct problems under its own rules. Slug-shaped links to human-titled chapters, duplicate loose/filed zettel and the two `Virial Theorem` concepts illustrate why both scans matter.
- In the initial snapshot, all three Canvas files parsed and their file cards and edge endpoints resolved. The Subject Map canvas has 13 nodes, while the numbered tree has 16 subject directories. The interactive asset inventory has 122 HTML pages and 122 PNG previews. Each enabled plugin ID has a local manifest.
- The initial graph registries omitted Classical Mechanics and Electrodynamics. They now include both, plus QFT, Nuclear and Particle Physics and Gravitation. The Subject Map and per-track canvases are generated by `scripts/build_canvases.py`. [[Advanced Physics Coverage and Sources]] records the new physics crosswalk.
- Historical status totals, “stub” descriptions and plugin counts in metadata reflect different sessions. The current plugin directory contains 34 folders and the enabled manifest contains 32 entries, including CardNote, and `second-brain` is the active CSS snippet. The concept template is shorter than the concept anatomy documented in [[Conventions]], so use neighbouring concept notes for scope, intuition and backlink examples.
- The audit covered the filesystem inventory, chapter frontmatter counts, metadata, representative note families, Obsidian configuration, generator registries, and both link scanners. Rendering in Obsidian and a line-by-line scientific review across all topics remain unverified.

## Same-day verification

- Rechecked the day’s thermodynamics additions against the eight-source taught coverage ledger and the secondary chemical thermodynamics guide. The updated formula sheet includes Tutorial 4 and uses the same scope and stream-work notation as the course map.
- Rechecked the fourteen-cascade Climate revision map and the thirteen-page *Ocean’s Ledger* booklet. CL25 now includes the mixed-layer salt budget in equation form with the fixed-depth assumption. The canvas carries the relevant tutorial-app links, exam pointers and source labels. All 15 relative browser links resolve to local HTML files.
- The current inventory has four Canvas files, 124 interactive HTML files and 124 previews. The two new thermodynamics tool previews are static plots of their defaults. Both generated tools passed scripted checks of their defaults, slider endpoints and redraw after resizing. Obsidian rendering remains unverified, and a headless Firefox screenshot attempt exited before rendering.
- The standard link checker reported zero problems across 1,834 files. The strict scanner found the same pre-existing missing and ambiguous link counts as the baseline. All four Canvas files passed structural checks, and the Climate revision map retained fourteen populated cascades with no overlapping cards within a group.
