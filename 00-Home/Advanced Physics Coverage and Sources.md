---
title: Advanced Physics Coverage and Sources
type: meta
status: draft
tags: [meta, type/meta, status/draft]
---
# Advanced Physics Coverage and Sources

Go to [[Quantum Field Theory - Course Map]], [[Nuclear and Particle Physics - Course Map]] or [[Gravitation - Course Map]] for the learning sequence. Each chapter has a depth label, a self-study scope callout, a worked example set, practice solutions and section-level provenance. The outlines below establish course depth. The chapter sources establish what the notes actually teach.

## Where the source material lives

| Topic | Curated notes | Source library |
|---|---|---|
| QFT | `17-Quantum-Field-Theory/` | `physics/quantum-field-theory/` |
| Nuclear and particle physics | `18-Nuclear-and-Particle-Physics/` | `physics/particle-physics/` |
| Gravitation | `19-Gravitation/` | `physics/relativity/` |
| Mathematical methods | Foundational or owning math vault | `physics/mathematical-physics/books/avtar-mathematical-methods/` |

- **QFT.** The primary co-spines are [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder, An Introduction to Quantum Field Theory]] and [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz, Quantum Field Theory and the Standard Model]]. Physical PDF and printed numbering can differ. Section numbers below are printed section numbers. For the classical lead-in use [[Joel Franklin - Classical Field Theory (2017).pdf|Franklin, ch. 3]] and [Tong's QFT lectures](https://davidtong.org/teaching/quantum-field-theory/).
- **NPP.** Use Griffiths, *Introduction to Elementary Particles*, 2nd ed., for the sequence from kinematics through gauge theory. The [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|local reading PDF]] is a page-preserving conversion of the existing 469-page DjVu. The original includes a text layer. The reading PDF is an image-based copy for the Obsidian viewer. Use [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] for nuclei, decays and reactions, then [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin and Shaw]] for an integrated treatment. Povh et al. adds scattering and experimental context. Aitchison and Hey supports a second gauge-theory pass. The [PDG Review of Particle Physics](https://pdg.lbl.gov/) supplies measured parameters and reference conventions.
- **GR.** [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz, A First Course in General Relativity]] is the first-pass spine. [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll's notes]] support the field equation, perturbations and causal structure. Use Hartle for additional physical intuition and Poisson for graduate calculations involving hypersurfaces, junctions and horizons. [Tong's GR lectures](https://www.damtp.cam.ac.uk/user/tong/gr.html) provide another route through black holes and constant-curvature spacetimes.
- **Shared mathematics.** The [[physics/mathematical-physics/books/avtar-mathematical-methods/Avtar Mathematical Methods Index|Avtar Mathematical Methods Index]] opens the offline collection. The manifest records exact unit IDs and physical PDF pages. Use `var.several-independent-variables` and `var.noether-theorem` for field actions. Use `fourier.fourier-transform-rn` and the distribution chapters for modes and propagators. Consult `group.lie-groups-algebras`, `group.casimir-operators` and `group.clifford-algebras` for symmetry. Use `geom.metric-tensor`, `geom.covariant-derivative`, `geom.geodesics` and `geom.riemann-curvature` for GR.

## QFT coverage

| Peskin–Schroeder | Companion | Reading sequence |
|---|---|---|
| Chs. 1–2 | Franklin ch. 3, Schwartz chs. 2–3 | [[QF01 From Oscillators to Classical Fields]] → [[QF02 Relativistic Fields Modes and Propagators]] → [[QF03 Noether Currents and the Electromagnetic Field]] → [[QF04 Quantising the Free Scalar Field]] |
| Chs. 3–5 | Schwartz chs. 5–13 | [[QF05 Quantising Spinors and Photons]], [[QF06 Perturbation Theory and QED Scattering]] |
| Chs. 6–8 | Schwartz Part III | [[QF08 Loop Corrections and Renormalisation]], [[QF14 Radiative and Collider Calculations]] |
| Chs. 9–10 | Schwartz ch. 14 and Part III | [[QF07 Path Integrals and Semiclassical Physics]], [[QF08 Loop Corrections and Renormalisation]], [[QF13 Determinants Solitons and Instantons]] |
| Chs. 11–13 | Schwartz on RG, phase structure and EFT | [[QF09 Running Couplings and Effective Actions]], [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] |
| Chs. 14–17 | Schwartz gauge theory and QCD | [[QF10 Yang–Mills Fields and Gauge Fixing]], [[QF11 QCD and Colour Dynamics]], [[NP06 QCD Phenomenology and Partons]], [[QF14 Radiative and Collider Calculations]] |
| Ch. 18 | EFT matching and operator running | [[QF09 Running Couplings and Effective Actions]], [[NP06 QCD Phenomenology and Partons]] |
| Chs. 19–21 | Schwartz gauge breaking and anomaly chapters | [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]], [[QF14 Radiative and Collider Calculations]] |
| Projects | Jets, symmetry breaking and Higgs applications | QF09 effective potential, QF14 jet and Higgs calculations |

QFT I follows the classical-to-canonical route through tree-level QED. QFT II develops functional integrals, renormalisation, Yang–Mills theory and QCD, then connects to electroweak physics. QF08 subtracts two-loop chains and a diagram with overlapping divergences in Euclidean momentum subtraction. QF09 treats the scalar-QED Coleman–Weinberg potential and runs two weak-current operators with a physical one-loop mixing matrix. The spin and diagram sum supplying that matrix is an explicit input. QF11 derives the one-loop colour coefficient and the leading chiral pion mass relation. QF12 works the four-dimensional Abelian axial anomaly by spectral flow. The full timelike two-loop amplitude in Peskin–Schroeder's threshold scheme, chiral-loop matching and complete one-loop electroweak observables lie beyond these worked examples. Chapter 22 is frontier reading.

## Nuclear and particle physics coverage

| Source | Focus | Reading sequence |
|---|---|---|
| Griffiths chs. 1–3 | Classification, interactions and kinematics | [[NP01 Scales Relativistic Kinematics and Thresholds]], [[NP05 Hadrons Quarks and Discrete Symmetries]] |
| Griffiths chs. 4–5 | Flavour, spin, bound states, discrete symmetries | NP05, [[QM15 Angular Momentum Addition and Identical Particles]] |
| Griffiths chs. 6–7 | Phase space, diagram rules, QED | [[NP04 Scattering Form Factors and Detectors]], QF05–QF06 |
| Griffiths ch. 8 | Hadron production, QCD colour and partons | [[NP06 QCD Phenomenology and Partons]], QF11 |
| Griffiths chs. 9–11 | Weak, gauge theory and oscillations | [[NP07 Weak Interactions Mixing and Neutrinos]], [[NP08 The Standard Model in Measurements]], QF10–QF12 |
| Krane chs. 2–5 | Nuclear units, forces, masses and models | NP01, [[NP02 Nuclear Binding and Nuclear Models]] |
| Krane chs. 6–14 | Decays, radiation, detectors, reactions | [[NP03 Nuclear Decay and Reaction Rates]], NP04, [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]] |

NPP I follows the breadth of IISER Pune's Nuclear and Particle Physics course. Advanced NPP continues into partons, weak and flavour physics, Standard Model inference, reactions, spectroscopy and nuclear astrophysics. NP02 fits the inertia of a model rotational band and tests the residuals. NP04 includes both elastic electric and magnetic form factors and an illustrative axial-radius fit. NP08 works a two-channel counting likelihood. These exercises use constructed data to teach inference. A reanalysis of a measured spectrum or a published experiment with its full systematic covariance would require a separate dataset.

## Gravitation coverage

| Depth | Source | Reading sequence |
|---|---|---|
| GR I entry | Schutz chs. 1–2, §8.4, Carroll §§1, 4 | [[GR01 Newtonian Gravity Tides and Free Fall]], [[GR02 Spacetime Clocks Light Cones and Redshift]] |
| GR I geometry | Schutz chs. 6–7, Carroll §§2–3 | [[DM19 Metrics Connections and Curvature]], [[GR03 Geodesics Curvature and Geodesic Deviation]] |
| GR I field equation | Schutz ch. 8, Carroll §4 | [[GR04 Einstein Equation and the Newtonian Limit]] |
| GR I solutions | Schutz chs. 10–12, Carroll §§7–8 | [[GR05 Schwarzschild Geometry and Classical Tests]], [[GR06 FLRW Geometry and Cosmological Expansion]] |
| GR II | Schutz chs. 9–11, Carroll §§6–8, Tong §§4–6 | [[GR07 Linearised Gravity and Gravitational Waves]], [[GR08 Horizons Kerr Geometry and Compact Stars]], [[GR09 Rindler Horizons and Constant Curvature Spacetimes]] |

GR I follows the institute's Gravitation and Cosmology outline. GR II covers waves, horizons and constant-curvature spacetimes at introductory postgraduate depth. GR08 solves a uniform-density stellar interior analytically, integrates a compressible polytrope to its surface and checks convergence under step refinement. It derives the Schwarzschild scalar scattering barrier, the associated boundary conditions and the frequency-resolved flux in terms of transmission probabilities. This treatment takes the Hawking occupation as input. Numerical transmission curves and the quantum-field derivation of particle creation lie outside the example. GR08 also relates the regular Euclidean period to horizon temperature. GR09 compares the causal boundaries of de Sitter and anti-de Sitter spacetimes and calculates the radial light-travel time in global anti-de Sitter coordinates.

## Prerequisite ownership and course references

- **Foundations:** [[Natural and Geometrised Units]], [[Dimensional Analysis]] and [[Fourier and Laplace Transforms]]. **QM:** [[QM05 The Harmonic Oscillator]], [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] and [[QM15 Angular Momentum Addition and Identical Particles]].
- **Classical Mechanics:** [[CM01 Variational Calculus and Hamilton's Principle]], [[CM03 Symmetries, Noether's Theorem and Conservation Laws]], [[CM04 Central Forces and Effective One-Dimensional Motion]] and [[CM06 Small Oscillations and Normal Modes]]. **Electrodynamics:** [[ED08 Potentials and Gauge Transformations]] and [[ED11 Relativistic Electrodynamics]].
- **Mathematics:** [[GT11 Matrix Lie Groups and Colour Representations]] owns colour-generator calculations. [[DM08 Lie Groups]], [[DM11 The Lie Algebra of a Lie Group]] and [[DM19 Metrics Connections and Curvature]] own the geometric definitions.
- **Official cross-checks:** [IISER Pune BS–MS curriculum](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf), [Quantum Mechanics I](https://sites.iiserpune.ac.in/~santh/course/ph3124/ph3124.html), [Quantum Mechanics II](https://sites.iiserpune.ac.in/~santh/course/ph3214-qm2/ph3214.html), [PH4154 Nuclear and Particle Physics opening lecture](https://sites.iiserpune.ac.in/~sdube/ph4154/Lecture1.pdf) and [Gravitation and Cosmology](https://sites.iiserpune.ac.in/~suneeta/PHY455Grav.html).

## Resume notes

Use [[PROGRESS]] for release checks. The maps and the rows above are the route into every drafted chapter. Use the same numerical defaults in the chapter, figure and interactive tool. New extra-book material gets source chapters or PDF anchors, and original exercises or extensions get extra-beyond. Add worked treatments in the core chapters where appropriate and retain the course-depth boundary.
