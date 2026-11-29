---
title: Thermodynamics and Statistical Mechanics - Course Map
aliases: [Thermodynamics and Statistical Mechanics, Thermodynamics, Statistical Mechanics, Statistical Physics, Thermodynamics - Course Map]
subject: thermo
type: moc
scope: [taught, extra-book]
by: [lecture-notes, book, own-notes]
status: draft
tags: [subject/thermo, type/moc, taught, extra/book, src/lecture-notes, src/book, src/own-notes, status/draft]
---
# Thermodynamics and Statistical Mechanics: Course Map

> [!info] Two parts, two kinds of provenance (2026-10-30)
> **Part I, thermodynamics (TH01–TH10, THX1):** built from the MIT 8.333 lectures, Zemansky and, since 2026-11-04, the **TD2213 tutorial sheets** (TH07–TH08), so it carries the green/yellow/blue scope labels below (<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-book">extra · book</span>).
> **Part II, statistical mechanics and statistical physics (SM01 onward):** the user's **own self-study**, written from the books in `physics/thermodynamics-stat-mech/books/` with **no course behind it**, so Part II chapters carry **no taught/extra labels**, only a Provenance table. Part II builds on Part I, including the taught examples on finite systems and canonical weights. **Written so far: SM01–SM08** (Part II-A is complete; Part II-B opened with SM08 on 2026-11-02; SM04, kinetic theory, added on request 2026-10-30 and SM01–SM03 deepened the same day; SM05–SM07 written 2026-11-02). See [[#Part II: statistical mechanics (self-study, from the books)]].

Ten chapters (TH07–TH09 added 2026-11-04, **TH10 added 2026-11-12** on open-system balances, mixing and reacting gases from the post-midsem class notes): temperature and the zeroth law; work, heat and the first law; the ideal gas and adiabats; the second law, Carnot engines and entropy; thermodynamic potentials, Maxwell relations, stability and the third law; an optional bridge from kinetic theory to statistical mechanics; then **TH07** enthalpy, Hess's and Kirchhoff's laws and calorimetry, **TH08** Gibbs energy, equilibrium constants, van 't Hoff, Clausius–Clapeyron and entropy generation (both written from the two tutorial sheets), and **TH09** microstates, macrostates and multiplicity from the postulate of equal a priori probabilities (requested elaboration, from Koks, Schroeder, Reif). TH01–TH05 pair the local lecture records with MIT 8.333 Lectures 1–4 and Zemansky. TH10 follows the local treatment of open-system balances, mixing, reacting gases and phase equilibrium.

> [!syllabus] TD2213 course coverage
> [[TD2213 Taught Coverage]] maps the OneNote exports and post-midsem notebook to page ranges, instructors and concept notes. Books and other non-taught sources carry **extra · book**. Original extensions carry **extra · beyond**.
>
> [[TH09 Microstates Macrostates and Multiplicity#TD2213 Tutorial 4: counting with and without an energy constraint|Tutorial 4]] covers unrestricted counting and fixed-energy shells.

> [!info] Shared drive: related books, past papers and old decks on the shared drive are listed in [[physics/thermodynamics-stat-mech/shared-drive-sources|shared-drive sources (3 files)]].


> [!example] Past paper (added 2026-11-21): [[TD2213 End-Semester 2026 January Semester - Solved]] — the previous run's end-sem (29 April 2026; Venkatnathan & Bhagwat), all 11 questions solved with the paper's data (`scripts/td2213_endsem2026_numbers.py`): entropy generation, propane vapour pressure via the acentric factor, Redlich–Kwong $C_v$, isentropic steam, Hess/Kirchhoff, partition functions, Sackur–Tetrode, microstates.


> [!example] Past paper (found on Drive 2026-11-21): [[TD2213 End-Semester 2021 - Solved]] (another past end-sem, from Drive).
>
> **Question Paper Archive (Drive, "Thermodynamics (sem 4)"; solved 2026-11-22)**, one note per year: [[TD2213 Past Papers 2022 - Solved|2022]] (end-sem) · [[TD2213 Past Papers 2023 - Solved|2023]] (2 quizzes, mid-sem, end-sem) · [[TD2213 Past Papers 2024 - Solved|2024]] (quiz, mid-sem, end-sem) · [[TD2213 Past Papers 2025 - Solved|2025]] (2 quizzes, mid-sem, end-sem). Recurring questions: dipole entropy, birthday problem, cysteine pairings, the lattice dimer, Jacobian identities. Files in `physics/thermodynamics-stat-mech/lecture-notes-slides/past-papers/qp-archive/`.

## The storyline
```mermaid
flowchart LR
  A["TH01<br/>temperature,<br/>zeroth law"] --> B["TH02<br/>work, heat,<br/>first law"]
  B --> C["TH03<br/>ideal gas,<br/>adiabats"]
  B --> D["TH04<br/>second law,<br/>Carnot, entropy"]
  C --> D
  D --> E["TH05<br/>potentials,<br/>Maxwell, stability,<br/>third law"]
  E --> F["TH06<br/>kinetic theory,<br/>statistical mechanics"]
  B --> G7["TH07<br/>enthalpy, Hess,<br/>Kirchhoff, calorimetry"]
  E --> G8["TH08<br/>Gibbs, K, van 't Hoff,<br/>Clausius-Clapeyron"]
  G7 --> G8
  D --> F9["TH09<br/>microstates,<br/>macrostates, counting"]
  F9 --> F
  B --> H10["TH10<br/>open-system balances,<br/>mixing and reacting gases"]
  G8 --> H10
```
Central thread: **temperature exists (0th) $\to$ energy is conserved (1st) $\to$ the entropy of an isolated system cannot decrease (2nd) $\to$ the right potential for each constraint and the stability of equilibrium $\to$ low-temperature entropy and its limits (3rd) $\to$ all of it from counting microstates.**

## Chapters
| # | Chapter | Main sources | Status |
|---|---|---|---|
| 01 | [[TH01 Temperature and the Zeroth Law]] | Arijit’s Kardar and August notes; MIT L1 §I.A–B and Zemansky Ch. 1–2 as companions | draft |
| 02 | [[TH02 Work Heat and the First Law]] | Arijit’s Kardar and August notes; Bhagwat’s generalised work; MIT L1 and Zemansky as companions | draft |
| 03 | [[TH03 The Ideal Gas and Adiabatic Processes]] | Arijit’s August notes and Kardar export; MIT L1–L2 and Zemansky Ch. 5 as companions | draft |
| 04 | [[TH04 The Second Law Carnot Engines and Entropy]] | Arijit’s Kardar export and Bhagwat’s entropy ledger; MIT L2 as a companion | draft |
| 05 | [[TH05 Potentials Maxwell Relations Stability and the Third Law]] | Arijit and Bhagwat’s Kardar-based notes and Arijit’s post-midsem notes; MIT L3–L4 as companions | draft |
| 06 | [[TH06 From Kinetic Theory to Statistical Mechanics]] | Arun’s canonical weights and partition function; supplementary kinetic theory and statistical mechanics from the AI notes and reference material | draft (supplementary with taught overlap) |
| 07 | [[TH07 Enthalpy Thermochemistry and Calorimetry]] | **TD2213 Tutorial 1 Q1, Tutorial 2 Q1, Q3–Q6**; Schroeder §1.6 and data table pp. 404–405 | draft |
| 08 | [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] | **TD2213 Tutorial 1 Q2–Q4, Tutorial 2 Q2**; Schroeder §5.1, §5.3, §5.6 | draft |
| 09 | [[TH09 Microstates Macrostates and Multiplicity]] | Koks Ch. 1–3, 5, 7.9; Schroeder Ch. 2–3; Reif Ch. 2–3; Blundell §4.3 (bridge to Part II); **TD2213 Tutorials 3–4** (probability, multiplicity and fixed-energy counting) | draft (mixed scope) |
| 10 | [[TH10 Open Systems Mixing and Reacting Gases]] | **post-midsem class notes** ([[Bhagwat.pdf]], [[post midsem thermo.pdf]], added 2026-11-12): the open-system energy and entropy balances, mixing of ideal gases, reacting systems and the pressure dependence of equilibrium | draft (taught and extra beyond) |

```dataview
TABLE chapter AS "#", scope AS "Scope", status AS "Status"
FROM #subject/thermo AND #type/chapter
SORT chapter ASC
```

## Part II: statistical mechanics (self-study, from the books)
**Decisions (user, 2026-10-30).** Build **all four** parts: the equilibrium core, interacting systems and phase transitions, non-equilibrium, and applications and extras. **Spine: Kardar**, *Statistical Physics of Particles* (graduate-leaning, continuing TH01–TH05 directly, in the same rigorous style). Where Kardar's particle volume stops (Ising, phase transitions, the renormalisation group are in his second volume, *Fields*, which is **not in the folder**) the chapters follow **Pathria and Beale**, with Huang, Schwabl, Landau–Lifshitz Vols. 5, 9, 10 and Tanaka as cross-checks, and Reif, Schroeder and Blundell for the plain-language intuition boxes. Existing notes are never removed; Part II only adds.

```mermaid
flowchart LR
  T["Part I<br/>TH01–TH06<br/>thermodynamics"] --> A["II-A<br/>SM01–SM07<br/>probability, ensembles,<br/>kinetic theory"]
  A --> B["II-B<br/>SM08–SM13<br/>quantum<br/>statistics"]
  A --> C["II-C<br/>SM14–SM22<br/>interactions,<br/>phase transitions"]
  A --> D["II-D<br/>SM04, SM23–SM26<br/>non-equilibrium"]
  B --> E["II-E<br/>SM27–SM31<br/>applications"]
  C --> E
  D --> E
```

**Source keys** (book pages are the *printed* pages): **K** = Kardar 2007 (PDF page = printed + 12) · **PB** = Pathria and Beale, 3rd ed. 2011 (PDF page = printed + 27; text layer absent, read by OCR) · **R** = Reif, *Fundamentals of Statistical and Thermal Physics* (djvu) · **RB** = Reif, Berkeley Physics Course Vol. 5 · **L5, L9, L10** = Landau and Lifshitz Vols. 5, 9, 10 · **Hu** = Huang · **Sw** = Schwabl · **Sc** = Schroeder · **Bl** = Blundell and Blundell · **Ta** = Tanaka · **Hi** = Hill · **Go** = Goodstein.

### II-A Foundations, ensembles and kinetic theory
| # | Chapter | Main sources | Status |
|---|---|---|---|
| SM01 | [[SM01 Probability Large Numbers and Information]] | K Ch. 2 pp. 35–56; PB §1.1; RB Ch. 1–2 | **draft (deepened)** |
| SM02 | [[SM02 Phase Space Liouville and the Microcanonical Ensemble]] | K §3.1–3.2, §4.1–4.5; PB Ch. 1–2; Sc Ch. 2 | **draft (deepened)** |
| SM03 | [[SM03 The Canonical Ensemble]] | K §4.6–4.8 pp. 110–118; PB Ch. 3 pp. 39–90; Sc Ch. 6 | **draft (deepened)** |
| SM04 | [[SM04 Kinetic Theory and the Boltzmann Equation]] (opens II-D as well) | K Ch. 3 pp. 57–97; Hu Ch. 3–5; R §12.2–12.3; Landau Vol. 10 (unread) | **draft** |
| SM05 | [[SM05 The Grand Canonical Ensemble and Chemical Equilibrium]] | K §4.9 pp. 118–120; PB Ch. 4, §6.6; Hu §7.3–7.8; Sc §5.6, §7.1 | **draft** |
| SM06 | [[SM06 Entropy Information and the Arrow of Time]] | K §2.7, §4.5; Blundell Ch. 14–15; own | **draft** |
| SM07 | [[SM07 Equipartition the Virial Theorem and Magnetic Systems]] | PB §3.7–3.10, Problem 3.43; K §4.7; Hu §6.4, §11.5; Sw §6.2 | **draft** |

### II-B Quantum statistical mechanics
| # | Chapter | Main sources | Status |
|---|---|---|---|
| SM08 | [[SM08 Quantum Ensembles and Identical Particles]] | K §6.4–6.5, §7.1–7.3; PB Ch. 5 pp. 115–138; Hu §8.2–8.6 | **draft** |
| SM09 | Molecular gases: rotation, vibration, nuclear spin | K §6.1; PB §6.5 | planned |
| SM10 | Phonons and the specific heat of solids (Einstein, Debye) | K §6.2; PB §7.4–7.5 | planned |
| SM11 | The photon gas and blackbody radiation | K §6.3; PB §7.3 | planned |
| SM12 | The ideal Fermi gas | K §7.4–7.5; PB Ch. 8 | planned |
| SM13 | The ideal Bose gas and Bose–Einstein condensation | K §7.6; PB §7.1–7.2, §13.6 | planned |

### II-C Interacting systems and phase transitions
| # | Chapter | Main sources | Status |
|---|---|---|---|
| SM14 | Cumulant and cluster expansions: the virial series | K §5.1–5.2; PB Ch. 10 | planned |
| SM15 | van der Waals, condensation and corresponding states | K §5.3–5.8; PB §12.1–12.2, §4.6–4.7 | planned |
| SM16 | The Ising model in one dimension and the lattice gas | PB §12.4, §13.1–13.2; Hu; Sw | planned |
| SM17 | Mean-field theory and variational methods | K §5.6; PB §12.5–12.7; Hu Ch. 17 | planned |
| SM18 | Landau theory and symmetry breaking | PB §12.8–12.9, §12.13; L5 Ch. 14 | planned |
| SM19 | Fluctuations, correlations, scaling and universality | PB §12.10–12.12; L5; Hu | planned |
| SM20 | The two-dimensional Ising model | PB §13.4; Hu Ch. 15; Sw | planned |
| SM21 | The renormalisation group | PB Ch. 14; Hu Ch. 18; Sw | planned |
| SM22 | Spin waves, Goldstone modes and low dimensions | PB §13.3, §13.5; Sw; Ta | planned |

### II-D Non-equilibrium (SM04 is the entry point)
| # | Chapter | Main sources | Status |
|---|---|---|---|
| SM23 | Transport beyond the single-time approximation: Drude and Wiedemann–Franz, phonon conduction, Vlasov and plasmas | R Ch. 13–14; L10; Hermann; PB §6.4 | planned |
| SM24 | Brownian motion, the Langevin and Fokker–Planck equations | PB §15.2–15.4; R Ch. 15; builds on [[THX1 Diffusion Random Walks and the Heat Equation]] | planned |
| SM25 | Linear response, fluctuation–dissipation, Onsager relations (Green–Kubo for SM04's $\eta,\kappa$) | PB §15.5–15.7; L9 | planned |
| SM26 | Master equations, detailed balance and Monte Carlo | PB Ch. 16; R | planned |

### II-E Applications and extras
| # | Chapter | Main sources | Status |
|---|---|---|---|
| SM27 | Stars: white dwarfs, neutron stars, the early universe | PB §8.5, Ch. 9; Hu | planned |
| SM28 | Superfluid helium | K §7.7; PB §7.6; Go | planned |
| SM29 | Coulomb systems: Debye–Hückel, plasmas, electrolytes | L5 §78; Hu; PB Ch. 10 | planned |
| SM30 | Polymers, rubber elasticity and adsorption | Hi; Go; derived | planned |
| SM31 | Fluctuation theorems and the thermodynamics of information | K, R, Bl; derived (source gap: Jarzynski, Crooks, Landauer are papers, not in the folder) | planned |

```dataview
TABLE chapter AS "#", part AS "Part", status AS "Status"
FROM #subject/thermo AND #type/chapter AND #src/book
SORT chapter ASC
```

> [!note] Order and numbering
> The numbering is the *teaching* order, not the order of the books: Kardar puts kinetic theory (Boltzmann equation) before ensembles; here ensembles come first (SM02–SM03) and the kinetic theory chapter SM04 follows, needing only Liouville's theorem from SM02 (user request 2026-10-30: "add a kinetic theory chapter separately and link properly"; the old plan had it as SM22–SM23, so everything after it moved up by one and the old SM23 was redefined as the transport chapter beyond the single-time approximation). The unwritten chapters appear as plain text until they exist, so that the graph has no empty nodes. The `.djvu` books (Reif's *Fundamentals*, Huang, Schwabl, Landau Vol. 9, Callen, Schroeder, Hill, Tolman, Goodstein, Pathria 1996) became readable on 2026-10-30 (`djvulibre` installed; `djvutxt book.djvu out.txt`): Huang djvu page = printed + 9, Reif = printed + 17; Kardar and Huang equations are garbled in the text layer, so cite sections and pages, not equation numbers. Landau–Lifshitz Vol. 10 and Chapman–Cowling remain unread.

## Sources and what they are
| ID | File | What it is | Role |
|---|---|---|---|
| L1 | [[0d0ec730e8e02ed0399d39ff05054a72_MIT8_333F13_Lec1.pdf]] | MIT 8.333 Lecture 1, Kardar §I.A–I.C (definitions, zeroth law, first law, response functions), 7 pp. | companion source for TH01–TH03 |
| L2 | [[1a131e225246d9749a298f49675c5fe5_MIT8_333F13_Lec2.pdf]] | Lecture 2, §I.D–I.F (second law, Carnot, entropy), 7 pp. | companion source for TH03–TH04 |
| L3 | [[df0c4e121858c0be246b496dd8c39d2c_MIT8_333F13_Lec3.pdf]] | Lecture 3, §I.G–I.H (potentials, Maxwell relations), 7 pp. | companion source for TH05 |
| L4 | [[97dcd8dee3d3301cd7c27745b17b10b5_MIT8_333F13_Lec4.pdf]] | Lecture 4, §I.I–I.J (stability, third law), 7 pp. | companion source for TH05 |
| Z | [[Heat and thermodynamics an intermediate textbook (Mark Waldo Zemansky Richard Dittman) (z-library.sk, 1lib.sk, z-lib.sk).pdf]] | Zemansky and Dittman, 508 pp., a scan (OCR'd PDF pp.14–150; book page = PDF − 20; chapters start at PDF 23, 49, 69, 92, 126) | extra/book |
| AI | `Thermodynamics_Ch1-5_Notes.pdf`, `Zemansky_Thermodynamics_Overview.pdf`, `Thermo_ConceptSummary_FormulaSheet.pdf`, `StatMech_Thermodynamics_Kardar_Ch1.pdf`, `KTG_Chapter.pdf`(+`.tex`), `Thermo_StatMech_Notes.pdf` | AI-written notes on Zemansky Ch. 1–5, on Kardar Ch. I and on kinetic theory and ensembles (83 pp.) | secondary; used for cross-checks and TH06 |
| K | [[Mehran Kardar - Statistical Physics of Particles (2007).pdf]] (+ [[Mehran Kardar - Statistical Physics of Particles, Solution Manual.pdf\|solution manual]]) | *Statistical Physics of Particles*, 332 pp., text layer; PDF page = printed + 12; Ch. 1 thermodynamics, 2 probability, 3 kinetic theory, 4 classical statistical mechanics, 5 interacting particles, 6 quantum statistical mechanics, 7 ideal quantum gases; solutions to selected problems on pp. 211–317 | **Part II spine** |
| PB | [[R. K. Pathria, Paul D. Beale - Statistical Mechanics (2011).pdf]] (and 2021, 1996 editions, instructor's manual, in the same folder) | Pathria and Beale 3rd ed., 733 pp., scan without text layer (OCR); PDF page = printed + 27; Ch. 1–5 ensembles, 6–8 quantum gases, 9 early universe, 10–11 interacting systems, 12–14 phase transitions and the RG, 15 fluctuations and non-equilibrium, 16 simulations | Part II: phase transitions, non-equilibrium, cross-checks |
| T-ANS | [[TD2213_Tutorial1_Questions_Answers.pdf]], [[TDD213_Tutorial_2_Answers.pdf]], [[TD2213-Tutorial-03_Revised_Questions.pdf]], [[TD2213_Tutorial_03_Revised_Solutions.pdf]] | the instructor's **answers** to Tutorials 1 and 2 (typed) and Tutorial 3 (questions; solutions typed Q1, Q3 and handwritten Q2, 14 pp.), added 2026-11-12; read in full | taught: TH07–TH09 (two arithmetic slips flagged in TH08, two statements in TH09) |
| NOTES | [[Bhagwat.pdf]], [[post midsem thermo.pdf]], [[Kardar - bhagwat.pdf]] | Bhagwat’s OneNote pages (5 pp.), Arijit’s post-midsem photograph set (28 pp.) and Bhagwat’s Kardar-based notes on generalised work, extensivity and Maxwell relations (4 pp.) | taught in TH05, TH07–TH10; see [[TD2213 Taught Coverage]] |
| MIT-RS | [[32303be6bc9b21df2280be1f41eb5c24_MIT12_086F14_twolevels.pdf]] | MIT 12.086 (Rothman) lecture notes: random walks to diffusion, the FHP lattice gas, isotropy, separation of scales | extra: [[THX1 Diffusion Random Walks and the Heat Equation]] (added 2026-11-12) |
| other books | `physics/thermodynamics-stat-mech/books/`: Reif (two books), Landau–Lifshitz Vols. 5, 9, 10, Huang, Schwabl, Tanaka, Hermann, Yoshioka, Schroeder (+ solutions), Blundell, Callen, Hill, Tolman, Goodstein, Koks, Fuchs, Zemansky 1996 | cross-checks, intuition, problems; the `.djvu` ones await `djvulibre` | Part II: secondary |

## Gaps (to ask the instructor / supply later)
- **Part II has no course behind it.** Which chapters are "needed" for any examination is unknown; the plan follows the books and the user's instruction to cover the equilibrium core, interacting systems and phase transitions, non-equilibrium and applications. Kardar's second volume (*Statistical Physics of Fields*) is not in the folder: SM15–SM21 follow Pathria, Huang, Schwabl and Landau–Lifshitz instead.
- **TD2213 scope.** [[TD2213 Taught Coverage]] records the taught evidence in the available local sources.
- **Added 2026-11-12:** the open-system balance, mixing and pressure dependence of equilibrium composition are taught according to the notebook exports. The instructor's answer sheets for Tutorials 1 and 2 contain two arithmetic slips (T1 Q2: $-3.1$ for $-2.82$ J K$^{-1}$mol$^{-1}$; T1 Q3: $88.2$ for $85.9$ °C), and Tutorial 3 Q2's sheet says "$W_{\rm MPD}\to W_{\rm total}$" where only the logarithms agree and "$N$ even" where "divisible by $M$" is meant (TH08 and TH09 flags).
- MIT Lectures **5 onward** (probability, central limit theorem, kinetic theory, Liouville, ensembles) are not present; TH06 stands in with the AI notes.
- The self-study plan and the status of its quantum chapters are in Part II-B above.
- The MIT notes cite **"test 1 review problems"** (proofs that $E=E(T)$ for the ideal gas, the Carnot construction for any $E(T)$, a test of the third law for glasses); not in the folder. TH05 supplies the first.

## Interdisciplinary chapter (host: Thermodynamics)
[[THX1 Diffusion Random Walks and the Heat Equation]] (in `Interdisciplinary/`): the random walk, Fick's and Fourier's laws, the heat kernel, skin depth, Einstein's relation, the Péclet number, genetic drift as a diffusion, and the free-particle propagator, with the same equation shown to govern hillslopes, alluvial rivers, geotherms and closure temperatures ([[LSX1 Clocks in Rocks]]). Concept notes: [[Diffusion Equation]] · [[Fick's and Fourier's Laws]] · [[Brownian Motion and the Einstein Relation]] (with [[Random Walk]], [[Wright-Fisher Drift as Diffusion]] and [[Péclet Number]] in their own subjects).

## Why this subject is tightly linked to the others
- **Climate:** the equation of state of air, $c_p$, the first law of a parcel, adiabats and the lapse rate (TH01–TH03; [[CL05 Thermodynamic State of the Atmosphere]], [[CL09 Radiative-Convective Equilibrium]]); entropy and the atmosphere as a heat engine (TH04); Clausius-Clapeyron and the saturation vapour pressure (TH05; [[Clausius-Clapeyron Relation]]); equipartition, vibrational modes and the Planck factor (TH06; [[CL07 Optical Properties of the Atmosphere]], [[Planck Law]], [[Blackbody Radiation]], [[Stefan-Boltzmann Law]], [[Wien Displacement Law]]).
- **Quantum mechanics:** the oscillator and two-level energies in the partition function ([[Quantum Mechanics - Course Map]]; [[QM05 The Harmonic Oscillator]]), the unique ground state of the third law.
- **Eco-evo and foundations:** stability and the unstable branch of a bistable curve ([[Bistability and Tipping Points]], [[Fixed Points and Linear Stability]], [[EE06 Eutrophication and Alternative Stable States]]); fluctuations scale as $1/\sqrt N$.
- **Probability:** Boltzmann factor, multinomial counting, Gaussian fluctuations ([[Probability - Course Map]]).
- Earlier concept notes in this folder ([[First Law of Thermodynamics]], [[Ideal Gas Law]], [[Adiabatic Process and Potential Temperature]]) are the climate-oriented versions; they use the **Zemansky sign convention** for work (see [[TH02 Work Heat and the First Law]] §2).

## Revision

**Revision map** · [[Thermodynamics - Revision Map.canvas|Open the TD2213 cascade canvas]]. Follow five taught routes through temperature and sound, engines, potentials and phase equilibrium, chemical thermodynamics, and microstate counting.

- [[TD2213 Taught Coverage]] provides a page and concept index by instructor.
- A printable [[th-formula-sheet.pdf|TD2213 formula sheet]], including Tutorial 4 and the fixed-energy counting checks.
- **Quiz 2026-11-13 (TD2213 Tutorials 1–2): [[Thermodynamics Quiz Prep]]**: every tutorial question mapped to its solution, formulas, traps, derivations and a 12-question self-test; everything related is tagged `#quiz/th-tut1`, `#quiz/th-tut2` (search `tag:#quiz/thermo`). Tutorials 3 and 4 are worked in TH09.
- Practice with solutions lives in the chapter notes.
- Part II-A (SM01–SM07) formula sheet: [[sm-formula-sheet.pdf]] (3 pages: formulas, key numbers, recalled inputs flagged). The numbers behind every chapter are in `scripts/sm*_numbers.py`.
- Self-test and traps for SM01–SM08: [[Statistical Mechanics Quiz Prep]] (ten core formulas, twelve cross-chapter traps, fifteen blank-page derivations, 24 questions with collapsed answers).

## Concept index
```dataview
LIST FROM #type/concept AND #subject/thermo SORT file.name ASC
```

See [[Subject Map]] for how this subject relates to the others and [[Roadmap]] for its place in the plan.

<!-- graph-spine:start (generated by scripts/graph_spine.py; do not edit between the markers) -->
## Atlas: every note in this subject
The graph view draws only real links, so this block links **every** note of the subject (the map is the hub of its cluster; [[Home]] is the hub of all maps).

> [!abstract]- Atlas (generated): 19 chapters · 188 concept notes · 9 other notes in the vault
> **Chapters (19):** [[SM01 Probability Large Numbers and Information]] · [[SM02 Phase Space Liouville and the Microcanonical Ensemble]] · [[SM03 The Canonical Ensemble]] · [[SM04 Kinetic Theory and the Boltzmann Equation]] · [[SM05 The Grand Canonical Ensemble and Chemical Equilibrium]] · [[SM06 Entropy Information and the Arrow of Time]] · [[SM07 Equipartition the Virial Theorem and Magnetic Systems]] · [[SM08 Quantum Ensembles and Identical Particles]] · [[TH01 Temperature and the Zeroth Law]] · [[TH02 Work Heat and the First Law]] · [[TH03 The Ideal Gas and Adiabatic Processes]] · [[TH04 The Second Law Carnot Engines and Entropy]] · [[TH05 Potentials Maxwell Relations Stability and the Third Law]] · [[TH06 From Kinetic Theory to Statistical Mechanics]] · [[TH07 Enthalpy Thermochemistry and Calorimetry]] · [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] · [[TH09 Microstates Macrostates and Multiplicity]] · [[TH10 Open Systems Mixing and Reacting Gases]] · [[THX1 Diffusion Random Walks and the Heat Equation]]
>
> **Concept notes (188):** [[Accessible States]] · [[Adiabatic Demagnetisation]] · [[Adiabatic Process and Potential Temperature]] · [[Arnold Cat Map]] · [[Barometric Formula]] · [[BBGKY Hierarchy]] · [[Blackbody Radiation]] · [[Bohr-van Leeuwen Theorem]] · [[Boltzmann Distribution]] · [[Boltzmann Entropy]] · [[Boltzmann Equation]] · [[Bose-Einstein Distribution]] · [[Brillouin Function]] · [[Brownian Motion and the Einstein Relation]] · [[Calorimetry]] · [[Canonical Ensemble]] · [[Carnot Engine]] · [[Carnot Theorem]] · [[Chapman-Enskog Expansion]] · [[Chemical Potential]] · [[Chernoff Bound]] · [[Clausius Theorem]] · [[Clausius-Clapeyron Relation]] · [[Collision Invariants]] · [[Cumulant]] · [[Curie Law]] · [[Cyclic Rule for Partial Derivatives]] · [[Dalton’s Law of Partial Pressures]] · [[Density of States]] · [[Diffusion Equation]] · [[Dulong-Petit Law]] · [[Edgeworth Expansion]] · [[Einstein Solid]] · [[Empirical Temperature]] · [[Entanglement Entropy]] · [[Enthalpy]] · [[Entropy of Mixing of Ideal Gases]] · [[Entropy of Radiation]] · [[Entropy Production]] · [[Entropy]] · [[Equation of State]] · [[Equilibrium Constant]] · [[Equipartition of Energy]] · [[Equivalence of Ensembles]] · [[Ergodic Hypothesis]] · [[Euler Equations]] · [[Euler Relation and Extensivity]] · [[Exact Differential]] · [[Exchange Correlation of the Ideal Gas]] · [[Exergy and Availability]] · [[Extent of Reaction]] · [[Fermi-Dirac Distribution]] · [[Fick's and Fourier's Laws]] · [[First Law of Thermodynamics]] · [[Fixed-Energy Occupancy Counting]] · [[Fluctuation-Response Relation]] · [[Fugacity]] · [[Fundamental Postulate of Statistical Mechanics]] · [[Fundamental Thermodynamic Relation]] · [[Generalised Equipartition Theorem]] · [[Generalised Force and Displacement]] · [[Gibbs Canonical Ensemble]] · [[Gibbs Energy of Ideal Gas Mixing]] · [[Gibbs Entropy]] · [[Gibbs Free Energy]] · [[Gibbs Paradox]] · [[Gibbs-Duhem Relation]] · [[Gibbs-Helmholtz Equation]] · [[Grand Canonical Ensemble]] · [[Grand Potential]] · [[H-Theorem]] · [[Heat and Work]] · [[Heat Capacity]] · [[Heat Engine]] · [[Helmholtz Free Energy]] · [[Hess's Law]] · [[Hydrodynamic Modes]] · [[Ideal Gas Law]] · [[Ideal Gas Temperature Scale]] · [[Ideal Quantum Gas]] · [[Identical Particles]] · [[Internal Energy]] · [[Irreversibility]] · [[Joule Expansion]] · [[Kac Ring]] · [[Kelvin and Clausius Statements]] · [[Kelvin-Helmholtz Time]] · [[Kinetic Theory of Gases]] · [[Kirchhoff's Law]] · [[Knudsen Number]] · [[Landauer Principle]] · [[Langevin Diamagnetism]] · [[Langevin Function]] · [[Langmuir Isotherm]] · [[Large Deviation Principle]] · [[Lattice and Hydration Enthalpy]] · [[Law of Mass Action]] · [[Legendre Transform]] · [[Liouville's Theorem]] · [[Liquid–Vapour Equilibrium]] · [[Loschmidt and Zermelo Paradoxes]] · [[Macrostate]] · [[Magnetic Work and Potentials]] · [[Maximum Entropy Principle]] · [[Maxwell Relations]] · [[Maxwell's Demon]] · [[Maxwell-Boltzmann Distribution]] · [[Mayer Relation]] · [[Mean Free Path]] · [[Method of the Most Probable Distribution]] · [[Microcanonical Ensemble]] · [[Microstate]] · [[Molecular Chaos]] · [[Multiplicity]] · [[Mutual Information]] · [[Navier-Stokes Equations]] · [[Negative Heat Capacity]] · [[Negative Temperature]] · [[Number Fluctuations]] · [[One-Particle Distribution Function]] · [[Open System Energy Balance]] · [[Open System Entropy Balance]] · [[Partial Molar Property]] · [[Partition Function of the Hydrogen Atom]] · [[Partition Function]] · [[Past Hypothesis]] · [[Pauli Exclusion Principle]] · [[Phase Space]] · [[Planck Law]] · [[Planck Mean Energy]] · [[Poincare Recurrence]] · [[Prandtl Number]] · [[Pressure Dependence of Chemical Equilibrium]] · [[Probability Rules for Microstate Counting]] · [[Quality of Heat]] · [[Quantum Boltzmann Equation]] · [[Quantum Ensembles]] · [[Quasi-Static Process]] · [[Ratio of Specific Heats]] · [[Reaction Enthalpy Profile]] · [[Reaction Enthalpy]] · [[Reaction Quotient]] · [[Refrigerator and Heat Pump]] · [[Relative Entropy]] · [[Relaxation Time Approximation]] · [[Residual Entropy of Ice]] · [[Response Functions]] · [[Reversible Adiabatic Process]] · [[Rigid Rotor]] · [[Ruchhardt Method]] · [[Sackur-Tetrode Equation]] · [[Saddle Point Method]] · [[Saha Equation]] · [[Scattering Cross Section]] · [[Schottky Anomaly]] · [[Second Law of Thermodynamics]] · [[Shannon Entropy]] · [[Slater Determinant]] · [[Speed of Sound]] · [[Spin-Statistics Theorem]] · [[Standard Enthalpy of Formation]] · [[State Function]] · [[Statistical Entropy]] · [[Statistical Temperature]] · [[Stefan-Boltzmann Law]] · [[Stirling's Approximation]] · [[Szilard Engine]] · [[Thermal Conductivity of a Gas]] · [[Thermal Contact and Walls]] · [[Thermal Wavelength]] · [[Thermodynamic Equilibrium]] · [[Thermodynamic Stability]] · [[Thermodynamic State Postulate]] · [[Thermodynamic System Boundaries]] · [[Thermodynamic Temperature]] · [[Third Law of Thermodynamics]] · [[Trouton's Rule]] · [[Two-State System]] · [[Typical Set]] · [[Van 't Hoff Equation]] · [[03-Thermodynamics-and-Statistical-Mechanics/Concepts/Virial Theorem|Virial Theorem]] · [[Viscosity of a Gas]] · [[Von Neumann Entropy]] · [[Wick's Theorem]] · [[Widom Insertion Method]] · [[Wien Displacement Law]] · [[Wigner-Kirkwood Expansion]] · [[Zeroth Law]]
>
> **Other notes in the vault (9):** [[Statistical Mechanics Quiz Prep]] · [[TD2213 End-Semester 2021 - Solved]] · [[TD2213 End-Semester 2026 January Semester - Solved]] · [[TD2213 Past Papers 2022 - Solved]] · [[TD2213 Past Papers 2023 - Solved]] · [[TD2213 Past Papers 2024 - Solved]] · [[TD2213 Past Papers 2025 - Solved]] · [[TD2213 Taught Coverage]] · [[Thermodynamics Quiz Prep]]
<!-- graph-spine:end -->
