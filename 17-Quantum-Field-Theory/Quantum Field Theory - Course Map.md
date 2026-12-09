---
title: Quantum Field Theory - Course Map
subject: qft
type: moc
scope: [extra-book, extra-beyond]
status: draft
tags: [subject/qft, type/moc, extra/book, extra/beyond, status/draft]
---
# Quantum Field Theory · Course Map

Begin with a vibrating string. Learn how an action predicts the motion of a field, how a symmetry accounts for a conserved quantity, and how Fourier modes turn a free field into oscillators. Quantise those oscillators only after each classical step makes sense. The eventual target is to calculate scattering probabilities and understand why the strong interaction changes with scale.

**Depth.** *QFT I* starts at final-year undergraduate level and builds towards tree-level calculations. *QFT II* is postgraduate core. The [IISER Pune BS–MS curriculum](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf) informs the division. Use the [[Advanced Physics Coverage and Sources]] table for source coverage and planned derivations.

**Canvas.** [[Quantum Field Theory - Course Map.canvas|Follow the course on the canvas]].

## Worked reading route

1. Start with [[QF01 From Oscillators to Classical Fields#Where the discrete stiffness comes from|the bead spacing and the spring stiffness]]. Keep a fixed length of string as you refine the grid. Then use [[QF01 From Oscillators to Classical Fields#Why a field Poisson bracket contains a delta function|the bracket of two finite-resolution measurements]] to see which variables survive as conjugate fields.
2. Use [[QF03 Noether Currents and the Electromagnetic Field#An on-shell identity becomes an observable balance|the current associated with a symmetry]] to turn a variation of the action into a measurable flux. This is a stopping point for the classical foundation.
3. After the loop and Yang–Mills chapters, follow [[QF11 QCD and Colour Dynamics#Calculate the one-loop coefficient in a weak background field|the sign of the QCD beta function]]. Compare how a colour field and a charged matter field respond to the same background.

~~~mermaid
flowchart LR
  A["One oscillator"] --> B["Fields and actions"]
  B --> C["Symmetries and currents"]
  B --> D["Modes and quantisation"]
  C --> E["Gauge fields"]
  D --> F["Amplitudes and QED"]
  F --> G["Loops, renormalisation and running"]
  G --> H["Yang–Mills and QCD"]
  E --> H
  H --> I["Electroweak theory and the Standard Model"]
~~~

## Reading sequence

| Chapter | Depth | Main question |
|---|---|---|
| [[QF01 From Oscillators to Classical Fields]] | QFT I · entry | How does a chain become a local field theory? |
| [[QF02 Relativistic Fields Modes and Propagators]] | QFT I | How do modes and causal responses fit together? |
| [[QF03 Noether Currents and the Electromagnetic Field]] | QFT I | Which symmetries yield charges and which are gauge redundancies? |
| [[QF04 Quantising the Free Scalar Field]] | QFT I | How does a normal mode acquire particles? |
| [[QF05 Quantising Spinors and Photons]] | QFT I | Why do fermions and photons have different state counts? |
| [[QF06 Perturbation Theory and QED Scattering]] | QFT I | How does a correlator become an observable? |
| [[QF07 Path Integrals and Semiclassical Physics]] | QFT II | What is summed over, and what dominates the sum? |
| [[QF08 Loop Corrections and Renormalisation]] | QFT II | Which parameters change when we remove a regulator? |
| [[QF09 Running Couplings and Effective Actions]] | QFT II | What survives a change of resolution? |
| [[QF10 Yang–Mills Fields and Gauge Fixing]] | QFT II | Why do gauge bosons interact with each other? |
| [[QF11 QCD and Colour Dynamics]] | QFT II | Where can we calculate with quarks and gluons? |
| [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] | QFT II | What makes a chiral gauge theory consistent? |
| [[QF13 Determinants Solitons and Instantons]] | QFT II | What sets the prefactor of tunnelling and the kink energy? |
| [[QF14 Radiative and Collider Calculations]] | QFT II | How do loop effects, jets and partial widths become quantitative? |

## Prerequisites and sources

- Work through [[CM01 Variational Calculus and Hamilton's Principle]], [[CM03 Symmetries, Noether's Theorem and Conservation Laws]] and [[CM06 Small Oscillations and Normal Modes]] before the classical section. Review [[Fourier and Laplace Transforms]] when you change to mode coordinates.
- Use [[Natural and Geometrised Units]] to restore powers of $c$ and $\hbar$ when a result needs SI units.
- Review [[QM05 The Harmonic Oscillator]], [[QM03 States Operators and Measurement]], [[QM09 The Stern-Gerlach Experiment and Spin]] and [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] before quantising fields. [[ED08 Potentials and Gauge Transformations]] and [[ED11 Relativistic Electrodynamics]] supply the electromagnetic and relativistic foundation.
- Use [[GT11 Matrix Lie Groups and Colour Representations]] for generators, representations and colour algebra. Use [[DM08 Lie Groups]] and [[DM11 The Lie Algebra of a Lie Group]] for the underlying smooth geometry.
- Peskin–Schroeder and Schwartz are the two main texts. Franklin and [David Tong's QFT notes](https://www.damtp.cam.ac.uk/user/tong/qft.htm) are useful first reads for classical fields and canonical quantisation. Use the [[physics/mathematical-physics/books/avtar-mathematical-methods/Avtar Mathematical Methods Index|Avtar handbook]] for the mathematics, beginning with the first variation and the several-variable Euler–Lagrange equation.
- Study [[Nuclear and Particle Physics - Course Map]] in parallel. Its kinematics leads into [[QF06 Perturbation Theory and QED Scattering]], and its hadrons and jets supply tests for [[QF11 QCD and Colour Dynamics]]. The field action and stress tensor bridge to [[Gravitation - Course Map]].

<!-- graph-spine:start (generated by scripts/graph_spine.py; do not edit between the markers) -->
## Atlas: every note in this subject
The graph view draws only real links, so this block links **every** note of the subject (the map is the hub of its cluster; [[Home]] is the hub of all maps).

> [!abstract]- Atlas (generated): 14 chapters · 6 concept notes
> **Chapters (14):** [[QF01 From Oscillators to Classical Fields]] · [[QF02 Relativistic Fields Modes and Propagators]] · [[QF03 Noether Currents and the Electromagnetic Field]] · [[QF04 Quantising the Free Scalar Field]] · [[QF05 Quantising Spinors and Photons]] · [[QF06 Perturbation Theory and QED Scattering]] · [[QF07 Path Integrals and Semiclassical Physics]] · [[QF08 Loop Corrections and Renormalisation]] · [[QF09 Running Couplings and Effective Actions]] · [[QF10 Yang–Mills Fields and Gauge Fixing]] · [[QF11 QCD and Colour Dynamics]] · [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] · [[QF13 Determinants Solitons and Instantons]] · [[QF14 Radiative and Collider Calculations]]
>
> **Concept notes (6):** [[Classical Field Configuration]] · [[Field Euler–Lagrange Equation]] · [[Fock Space]] · [[Klein–Gordon Equation]] · [[Noether Current]] · [[Retarded Green Function]]
<!-- graph-spine:end -->
