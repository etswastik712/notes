---
title: Home
tags: [meta, type/moc]
---
# Second Brain · Home

A connected, text-and-figure heavy knowledge base built on top of the course material in this repository. Every subject has a **course map**, sequential **chapters** (redundancy between lecturers removed), atomic **concept notes** that act as graph hubs, generated **figures**, **canvases**, **Excalidraw** sketches and LaTeX **PDF handouts**. Everything is classified by **tags, not folders**: what was *taught* (and is therefore in the syllabus) is kept visibly apart from *extra* material.

> [!key] Start here
> - Where things stand: [[PROGRESS]] · what comes next: [[Roadmap]] · live lists: [[Dashboard]] · all concepts: [[Glossary]]
> - How notes are written and labelled: [[Conventions]] · tools and scripts: [[Toolkit]] · sources: [[Sources]] · current structure and checks: [[Vault Audit]]
> - How the subjects relate: [[Subject Map]] ([[Subject Map.canvas|canvas]])
> - **See it, don't just read it:** [[Interactive Tools]], interactive visualisations (sliders, simulations, step-through explorers) for most chapters, one HTML file each, embedded as previews in the chapters
> - **First subject, mapped:** [[Climate - Course Map]] · **quiz material:** [[Climate Quiz Prep]]

## Scope labels (everywhere)
<span class="scope-taught">taught · in syllabus</span> shown or said in class · <span class="scope-extra-book">extra · book</span> in an assigned book but not shown in class · <span class="scope-extra-beyond">extra · beyond</span> added from outside the course. Tags: `#taught`, `#extra/book`, `#extra/beyond`; instructors `#src/argha`, `#src/suhas-pre`, `#src/suhas-post`.

## Subjects
| Subject | Map | Status | Phase |
|---|---|---|---|
| Climate (EC2113) | [[Climate - Course Map]] · [[Climate Quiz Prep]] | **all 15 chapters drafted** (≈95,000 words), 84 concept notes, 66 figures, quiz hub | 1 |
| Thermodynamics and Statistical Mechanics (parallel track) | [[Thermodynamics and Statistical Mechanics - Course Map]] | 5 supporting notes for climate | 1 |
| Ecology and Evolution (BI2113) | [[Ecology and Evolution - Course Map]] | next | 1 |
| Foundations (shared tools) | [[09-Foundations|Foundations - Course Map]] (stability and tipping points, fixed points, rotating frames, Fourier and Laplace transforms, Dirac algebra) | grows with every subject | 1 |
| Evolution of Earth and Life · Landscapes · Waves · Probability | [[Evolution of Earth and Life - Course Map]] · [[Landscapes and Geomorphology - Course Map]] · [[Waves - Course Map]] · [[Probability - Course Map]] | planned | 2 |
| Quantum Mechanics · Group Theory · Inorganic Chemistry · Proofs and Analysis | [[Quantum Mechanics - Course Map]] · [[Group Theory - Course Map]] · [[Inorganic Chemistry - Course Map]] · [[Proofs, Analysis and Topology - Course Map]] | planned | 3 |
| Differential Geometry (MT3184) | [[Differential Geometry - Course Map]] | **all 15 chapters drafted** (DM01–DM15 on Lee's *Introduction to Smooth Manifolds*; 98 concept notes, 43 zettel notes, 15 figures) with the prerequisites PA11–PA15 in the analysis vault | 3 |
| Classical Mechanics (PH2213) | [[Classical Mechanics - Course Map]] | **course map + CM01–CM11 written** (CM01–CM06 on 2026-11-04, CM07–CM11 on 2026-11-07); CMX2 written 2026-11-07; CMX1 planned | 3 |
| Electrodynamics (PH3114) | [[Electrodynamics - Course Map]] | **course map + ED01–ED11 written** (ED03–ED08 on 2026-11-04, ED01–ED02 and ED09–ED11 on 2026-11-07); Griffiths and Jackson equal priority; EDX1–EDX2 planned | 3 |
| Neuroscience | [[Neuroscience - Course Map]] | planned last | 4 |
| Quantum Field Theory | [[Quantum Field Theory - Course Map]] | Classical fields through QFT I–II, QCD and electroweak theory | 3 |
| Nuclear and Particle Physics | [[Nuclear and Particle Physics - Course Map]] | Nuclear models and measurements through the Standard Model | 3 |
| Gravitation | [[Gravitation - Course Map]] | Newtonian tides through GR I–II, compact objects and waves | 3 |

## The big picture
```mermaid
flowchart TB
  subgraph P1["Phase 1: in progress"]
    CL["Climate"] --- TH["Thermodynamics"]
    CL --- FD["Foundations<br/>stability, feedback,<br/>rotating frames"]
    EE["Ecology and Evolution"] --- FD
  end
  subgraph P2["Phase 2"]
    EA["Earth and life"] --- LS["Landscapes"]
    WV["Waves"] --- PR["Probability"]
  end
  subgraph P3["Phase 3"]
    QM["Quantum mechanics"] --- GT["Group theory"] --- IC["Inorganic chemistry"]
    AN["Proofs and analysis"]
  end
  NS["Neuroscience"]
  CL --- EA
  TH --- QM
  TH --- PR
  EE --- PR
  EE --- EA
  QM --- WV
  FD --- AN
  PR --- NS
```

## Quick views
```dataview
TABLE WITHOUT ID status AS "Status", length(rows) AS "Chapters"
FROM #type/chapter
GROUP BY status
```

**Recently modified**
```dataview
TABLE WITHOUT ID file.link AS "Note", file.mtime AS "Modified"
FROM #type/chapter OR #type/concept OR #type/moc
SORT file.mtime DESC
LIMIT 10
```

## Using the graph
**Home is the centre.** Its spokes are the 14 subject maps and every chapter (index below); each map's *Atlas* block links all of its notes, so every subject is a lobe around Home. The thin web between the lobes is the real cross-subject links (chapters, concept notes and their *Across subjects* sections). Colours are one per subject ([[Conventions]] §8). The graph shows the vault proper (the numbered folders): the other tool's source notes are hidden by default and come back with `.venv/bin/python scripts/graph_colors.py --apply --with-sources` (or delete the `-path:` terms for the source folders from the graph's filter box). The other `00-Home` notes (Glossary, PROGRESS, Roadmap and so on) are filtered out because they link to everything: open them through the **local graph**. Filter by tag, e.g. `tag:#extra/book` or `tag:#type/moc`.

<!-- graph-spine:start (generated by scripts/graph_spine.py; do not edit between the markers) -->
## Atlas: the other tool's loose notes
Source notes that belong to no single subject (the other tool's `maps/`, `inbox/` and uncategorised zettel).

> [!abstract]- Atlas (generated): 38 notes from the other tool (source layer)
> **Notes from the other tool (source layer) (38):** [[Advanced Physics Coverage and Sources]] · [[Avtar Mathematical Methods Index]] · [[HANDOFF_mt2113_week1]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o2/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o3/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o1/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o5/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o4/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o6/index|index]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/lectures/notes/o7/index|index]] · [[maps/index|index]] · [[Interactive Tools]] · [[probability]] · [[PROGRESS_NOTES]] · [[earth-and-climate/climate/lecture-notes-slides/joy_intro_climate_science/README|README]] · [[research]] · [[physics/quantum-mechanics/shared-drive-sources|shared-drive-sources]] · [[physics/thermodynamics-stat-mech/shared-drive-sources|shared-drive-sources]] · [[physics/waves/shared-drive-sources|shared-drive-sources]] · [[physics/electromagnetism/shared-drive-sources|shared-drive-sources]] · [[physics/quantum-field-theory/shared-drive-sources|shared-drive-sources]] · [[physics/mathematical-physics/shared-drive-sources|shared-drive-sources]] · [[physics/classical-mechanics/shared-drive-sources|shared-drive-sources]] · [[physics/particle-physics/shared-drive-sources|shared-drive-sources]] · [[physics/relativity/shared-drive-sources|shared-drive-sources]] · [[math/probability/shared-drive-sources|shared-drive-sources]] · [[math/proofs-analysis-topology/shared-drive-sources|shared-drive-sources]] · [[math/group-theory/shared-drive-sources|shared-drive-sources]] · [[math/differential-geometry/shared-drive-sources|shared-drive-sources]] · [[chemistry/inorganic-chemistry/shared-drive-sources|shared-drive-sources]] · [[biology/neuroscience/shared-drive-sources|shared-drive-sources]] · [[earth-and-climate/climate/shared-drive-sources|shared-drive-sources]] · [[earth-and-climate/landscapes-geomorphology/shared-drive-sources|shared-drive-sources]] · [[earth-and-climate/evolution-of-earth-and-life/shared-drive-sources|shared-drive-sources]] · [[Untitled]] · [[Vault Audit]] · [[zettel]]
<!-- graph-spine:end -->

<!-- graph-spine-chapters:start (generated by scripts/graph_spine.py; do not edit between the markers) -->
## All chapters (generated index: Home links every chapter)
The centre of the vault graph: **Home** links every subject map (the hubs) and every chapter below, so the graph radiates from here. Regenerate with `scripts/graph_spine.py --apply` after adding a chapter.

- **[[01-Climate/Climate - Course Map|Climate]]** (30): [[CL01 Earth as a System]] · [[CL02 Observing Global Temperature]] · [[CL03 Radiation and Planetary Energy Balance]] · [[CL04 Feedback and Multiple Steady States]] · [[CL05 Thermodynamic State of the Atmosphere]] · [[CL06 Hydrostatic Balance and Vertical Structure]] · [[CL07 Optical Properties of the Atmosphere]] · [[CL08 Greenhouse Models]] · [[CL09 Radiative-Convective Equilibrium]] · [[CL10 Global Energy Balance and Meridional Structure]] · [[CL11 Mean Meridional Circulation and Angular Momentum]] · [[CL12 Rotating Frames and the Coriolis Force]] · [[CL13 Horizontal Motion - Geostrophic Balance and Friction]] · [[CL14 Observed Winds - Jets, Trades and the ITCZ]] · [[CL15 Monsoons]] · [[CL16 Atmospheric Evolution Greenhouse Gases and the Carbon Cycle]] · [[CL17 Orbital Forcing and Glacial Cycles]] · [[CL18 The Ocean as the Climate System's Heat Reservoir]] · [[CL19 Wind-Driven Ocean Circulation]] · [[CL20 ENSO and the Walker Circulation]] · [[CL21 Thermohaline Circulation Water Masses and Sea Ice]] · [[CL22 The Ocean's Ledger I - Accounting for Energy]] · [[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia]] · [[CL24 The Ocean's Ledger III - Wind and the Momentum Ledger]] · [[CL25 The Ocean's Ledger IV - Salt, Density and Water Masses]] · [[CL26 The Ocean's Ledger V - Mass, the Overturning and the Switch]] · [[CL27 Tutorials I - Daisyworld with Land and Ocean]] · [[CL28 Tutorials II - Earth's Energy Budget from Space (CERES)]] · [[CL29 The Ocean's Ledger VI - Slow Swings and the Ocean's Memory for Carbon]] · [[CL30 Tutorials III - Three Boxes of Carbon]]
- **[[02-Eco-Evo/Ecology and Evolution - Course Map|Ecology and Evolution]]** (10): [[EE01 Introduction to Biology and Ecological Thinking]] · [[EE02 Structured Population Models]] · [[EE03 Population Dynamics and Chaos]] · [[EE04 Competition and Invasions]] · [[EE05 Predation]] · [[EE06 Eutrophication and Alternative Stable States]] · [[EE07 Conservation Biology]] · [[EE08 Evolution - An Introduction]] · [[EE09 Hardy-Weinberg Equilibrium]] · [[EE10 Natural Selection]]
- **[[03-Thermodynamics-and-Statistical-Mechanics/Thermodynamics and Statistical Mechanics - Course Map|Thermodynamics]]** (19): [[SM01 Probability Large Numbers and Information]] · [[SM02 Phase Space Liouville and the Microcanonical Ensemble]] · [[SM03 The Canonical Ensemble]] · [[SM04 Kinetic Theory and the Boltzmann Equation]] · [[SM05 The Grand Canonical Ensemble and Chemical Equilibrium]] · [[SM06 Entropy Information and the Arrow of Time]] · [[SM07 Equipartition the Virial Theorem and Magnetic Systems]] · [[SM08 Quantum Ensembles and Identical Particles]] · [[TH01 Temperature and the Zeroth Law]] · [[TH02 Work Heat and the First Law]] · [[TH03 The Ideal Gas and Adiabatic Processes]] · [[TH04 The Second Law Carnot Engines and Entropy]] · [[TH05 Potentials Maxwell Relations Stability and the Third Law]] · [[TH06 From Kinetic Theory to Statistical Mechanics]] · [[TH07 Enthalpy Thermochemistry and Calorimetry]] · [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] · [[TH09 Microstates Macrostates and Multiplicity]] · [[TH10 Open Systems Mixing and Reacting Gases]] · [[THX1 Diffusion Random Walks and the Heat Equation]]
- **[[04-Evolution-of-Earth-and-Life/Evolution of Earth and Life - Course Map|Evolution of Earth and Life]]**: no chapters yet
- **[[05-Landscapes-Geomorphology/Landscapes and Geomorphology - Course Map|Landscapes]]** (36): [[FR01 Braided Rivers in 3D (Olsen 2021)]] · [[FR02 Secondary Currents and River Channel Patterns (Njenga 2013)]] · [[FR03 Flow at a River Bend with CCHE2D (Das and Biswal 2023)]] · [[FR04 Building the Himalaya (Dal Zilio et al 2021)]] · [[FR05 Did Erosion Accelerate in the Late Cenozoic (Schildgen et al 2018)]] · [[LS01 Landscapes as Physical Systems]] · [[LS02 Mechanics and Mathematics Toolkit]] · [[LS03 Digital Elevation Models and Terrain Analysis]] · [[LS04 Map Projections and Reference Surfaces]] · [[LS05 Shape of Planets]] · [[LS06 Maximum Topography]] · [[LS07 Isostasy]] · [[LS08 Plate Tectonics Strain Stress and Convection]] · [[LS09 Faults and Earthquakes]] · [[LS10 Folds Flexure and Mountain Building]] · [[LS11 Weathering and Regolith]] · [[LS12 Hillslope Transport and the Diffusion Equation]] · [[LS13 Landslides]] · [[LS14 Glaciers Mass Balance and Ice Flow]] · [[LS15 Glacial Deposits Rebound and Sea Level]] · [[LS16 Fluvial Landscapes]] · [[LS17 Aeolian Landscapes]] · [[LS18 Deccan Traps Terrain]] · [[LS19 Glacial and Aeolian Landforms]] · [[LS20 GIS and TopoToolbox Practicals]] · [[LS21 River Hydraulics and Hydraulic Geometry]] · [[LS22 Floods Planform and River Profiles]] · [[LS23 Bedrock Channels and River Incision]] · [[LS24 Sediment Transport Mechanics]] · [[LS25 Water in the Landscape]] · [[LS26 Sea Level and Ocean Waves]] · [[LS27 Coasts Beaches Deltas and Rocky Shores]] · [[LS28 Deccan Field Guide Lava Architecture and Sahyadri Stratigraphy]] · [[LS29 The Fluvial Lectures Slide by Slide]] · [[LS99 Landscapes Practice Problems]] · [[LSX1 Clocks in Rocks]]
- **[[06-Quantum-Mechanics/Quantum Mechanics - Course Map|Quantum Mechanics]]** (15): [[QM01 From Waves to Probabilities]] · [[QM02 The Schrodinger Equation and Stationary States]] · [[QM03 States Operators and Measurement]] · [[QM04 The Particle in a Box]] · [[QM05 The Harmonic Oscillator]] · [[QM06 The Oscillator Toolbox]] · [[QM07 The Finite Square Well]] · [[QM08 Quantum Tunnelling]] · [[QM09 The Stern-Gerlach Experiment and Spin]] · [[QM10 The Finite Barrier and Tutorial V]] · [[QM11 Two-Dimensional Problems Angular Momentum and the Circular Well]] · [[QM12 The Hydrogen Atom]] · [[QM13 The Probability Current and Ehrenfest Theorem]] · [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] · [[QM15 Angular Momentum Addition and Identical Particles]]
- **[[07-Waves/Waves - Course Map|Waves]]**: no chapters yet
- **[[08-Probability/Probability - Course Map|Probability]]** (9): [[PR01 Counting and the Axioms of Probability]] · [[PR02 Conditional Probability Bayes Rule and Independence]] · [[PR03 Discrete Random Variables and Distributions]] · [[PR04 Joint Distributions Expectation and Variance]] · [[PR05 Continuous Random Variables]] · [[PR06 Moments Generating Functions and Limit Theorems]] · [[PR07 Sums of Independent Variables Covariance and Correlation]] · [[PR08 Order Statistics and the Multinomial Distribution]] · [[PR09 Change of Variables the Multivariate Normal and Products of Uniforms]]
- **[[09-Foundations/09-Foundations|Foundations]]** (2): [[Dirac Algebra]] · [[Fourier and Laplace Transforms]]
- **[[10-Group-Theory/Group Theory - Course Map|Group Theory]]** (14): [[GT-A1 Radical Residue and Hall Subgroups]] · [[GT-A2 Components and the Generalised Fitting Subgroup]] · [[GT-A3 Primitive Maximal Subgroups]] · [[GT01 Groups Subgroups and Cosets]] · [[GT02 Homomorphisms Normal Subgroups and Quotients]] · [[GT03 Cyclic and Abelian Groups and Direct Products]] · [[GT04 Commutators Simple Groups and Composition Series]] · [[GT05 Actions Conjugation and Sylow Theorems]] · [[GT06 Permutation Groups]] · [[GT07 p-Groups and Nilpotent Groups]] · [[GT08 Solvable Groups and Complements]] · [[GT09 Transfer and Normal p-Complements]] · [[GT10 Symmetry Representations and Characters]] · [[GT11 Matrix Lie Groups and Colour Representations]]
- **[[11-Proofs-Analysis-Topology/Proofs, Analysis and Topology - Course Map|Proofs, Analysis and Topology]]** (16): [[PA01 Logic and Methods of Proof]] · [[PA02 Sets Families and the ZFC Foundations]] · [[PA03 Relations Equivalence and Order]] · [[PA04 Functions and Cardinality]] · [[PA05 Induction and the Number Systems]] · [[PA06 The Real Numbers and Sequences]] · [[PA07 Metric and Topological Spaces]] · [[PA08 Mathematical Induction]] · [[PA09 Strong Induction and Recursion]] · [[PA10 Well-Ordering and Well-Ordered Pairs]] · [[PA11 Subspaces, Products and Quotients]] · [[PA12 Separation, Countability and Local Compactness]] · [[PA13 The Derivative and the Inverse Function Theorem]] · [[PA14 ODE Existence Uniqueness and Smooth Dependence]] · [[PA15 Covering Spaces and the Fundamental Group]] · [[PA16 Peano's Axioms and the Natural Numbers]]
- **[[12-Inorganic-Chemistry/Inorganic Chemistry - Course Map|Inorganic Chemistry]]** (11): [[CH01 VSEPR and Valence Bond Theory]] · [[CH02 Molecular Orbital Theory Diatomics]] · [[CH03 Molecular Orbital Theory Polyatomics]] · [[CH04 Acid-Base Concepts]] · [[CH05 Acid Strength Lewis Acidity and Reactions]] · [[CH06 Hard and Soft Acids and Bases]] · [[CH07 Main Group Cages and Clusters]] · [[CH08 Main Group Rings and Polymers]] · [[CH09 Redox]] · [[CH10 Crystal Field Theory]] · [[CH11 Ligand-Field Theory - Molecular Orbitals of Complexes]]
- **[[13-Neuroscience/Neuroscience - Course Map|Neuroscience]]**: no chapters yet
- **[[14-Differential-Geometry/Differential Geometry - Course Map|Differential Geometry]]** (19): [[DM01 Smooth Manifolds]] · [[DM02 Smooth Maps and Partitions of Unity]] · [[DM03 Tangent Vectors and the Differential]] · [[DM04 The Tangent Bundle and the Rank Theorem]] · [[DM05 Immersions, Embeddings, Submersions and Coverings]] · [[DM06 Submanifolds]] · [[DM07 Sard Whitney and Transversality]] · [[DM08 Lie Groups]] · [[DM09 Group Actions and Semidirect Products]] · [[DM10 Vector Fields and Lie Brackets]] · [[DM11 The Lie Algebra of a Lie Group]] · [[DM12 Integral Curves, Flows and Flowouts]] · [[DM13 Lie Derivatives and Commuting Vector Fields]] · [[DM14 One-Parameter Subgroups and the Exponential Map]] · [[DM15 Closed Subgroups and the Lie Correspondence]] · [[DM16 Distributions, Involutivity and the Frobenius Theorem]] · [[DM17 Foliations, Weakly Embedded Submanifolds and Lie Subgroups]] · [[DM18 Lie Algebra Actions, the Lie Correspondence and the Adjoint Representation]] · [[DM19 Metrics Connections and Curvature]]
- **[[15-Classical-Mechanics/Classical Mechanics - Course Map|Classical Mechanics]]** (12): [[CM01 Variational Calculus and Hamilton's Principle]] · [[CM02 Lagrange's Equations, Constraints and Generalised Coordinates]] · [[CM03 Symmetries, Noether's Theorem and Conservation Laws]] · [[CM04 Central Forces and Effective One-Dimensional Motion]] · [[CM05 Scattering]] · [[CM06 Small Oscillations and Normal Modes]] · [[CM07 Rigid Bodies]] · [[CM08 Non-Inertial Frames]] · [[CM09 Hamilton's Equations and Poisson Brackets]] · [[CM10 Liouville's Theorem and Canonical Transformations]] · [[CM11 Hamilton-Jacobi Theory and Action-Angle Variables]] · [[CMX2 The Electromagnetic Lagrangian and Gauge Symmetry]]
- **[[16-Electrodynamics/Electrodynamics - Course Map|Electrodynamics]]** (11): [[ED01 Electrostatics - Review]] · [[ED02 Magnetostatics - Review]] · [[ED03 Maxwell's Equations and Boundary Conditions]] · [[ED04 Conservation Laws - Energy, Momentum, Angular Momentum]] · [[ED05 Electromagnetic Waves in Vacuum]] · [[ED06 Waves in Matter, Reflection and Dispersion]] · [[ED07 Guided Waves]] · [[ED08 Potentials and Gauge Transformations]] · [[ED09 Retarded Potentials and Liénard-Wiechert Fields]] · [[ED10 Dipole Radiation]] · [[ED11 Relativistic Electrodynamics]]
- **[[17-Quantum-Field-Theory/Quantum Field Theory - Course Map|Quantum Field Theory]]** (14): [[QF01 From Oscillators to Classical Fields]] · [[QF02 Relativistic Fields Modes and Propagators]] · [[QF03 Noether Currents and the Electromagnetic Field]] · [[QF04 Quantising the Free Scalar Field]] · [[QF05 Quantising Spinors and Photons]] · [[QF06 Perturbation Theory and QED Scattering]] · [[QF07 Path Integrals and Semiclassical Physics]] · [[QF08 Loop Corrections and Renormalisation]] · [[QF09 Running Couplings and Effective Actions]] · [[QF10 Yang–Mills Fields and Gauge Fixing]] · [[QF11 QCD and Colour Dynamics]] · [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] · [[QF13 Determinants Solitons and Instantons]] · [[QF14 Radiative and Collider Calculations]]
- **[[18-Nuclear-and-Particle-Physics/Nuclear and Particle Physics - Course Map|Nuclear and Particle Physics]]** (9): [[NP01 Scales Relativistic Kinematics and Thresholds]] · [[NP02 Nuclear Binding and Nuclear Models]] · [[NP03 Nuclear Decay and Reaction Rates]] · [[NP04 Scattering Form Factors and Detectors]] · [[NP05 Hadrons Quarks and Discrete Symmetries]] · [[NP06 QCD Phenomenology and Partons]] · [[NP07 Weak Interactions Mixing and Neutrinos]] · [[NP08 The Standard Model in Measurements]] · [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]]
- **[[19-Gravitation/Gravitation - Course Map|Gravitation]]** (9): [[GR01 Newtonian Gravity Tides and Free Fall]] · [[GR02 Spacetime Clocks Light Cones and Redshift]] · [[GR03 Geodesics Curvature and Geodesic Deviation]] · [[GR04 Einstein Equation and the Newtonian Limit]] · [[GR05 Schwarzschild Geometry and Classical Tests]] · [[GR06 FLRW Geometry and Cosmological Expansion]] · [[GR07 Linearised Gravity and Gravitational Waves]] · [[GR08 Horizons Kerr Geometry and Compact Stars]] · [[GR09 Rindler Horizons and Constant Curvature Spacetimes]]

<!-- graph-spine-chapters:end -->
