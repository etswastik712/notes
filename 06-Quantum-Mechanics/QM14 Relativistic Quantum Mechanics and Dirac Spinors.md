---
title: "QM14 Relativistic Quantum Mechanics and Dirac Spinors"
subject: qm
type: chapter
chapter: 14
part: "IV · QM II bridge"
depth: "QM II · final-year UG prerequisite"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QM03 States Operators and Measurement]]","[[QM09 The Stern-Gerlach Experiment and Spin]]","[[ED11 Relativistic Electrodynamics]]"]
tags: [subject/qm, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QM14 Relativistic Quantum Mechanics and Dirac Spinors

◀ [[QM13 The Probability Current and Ehrenfest Theorem]] · [[Quantum Mechanics - Course Map]] · [[QM15 Angular Momentum Addition and Identical Particles]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QM II · final-year UG prerequisite

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Klein–Gordon and Dirac equations, conserved currents, spinor components, helicity and chirality.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Factor the relativistic dispersion relation as a matrix equation.
> - Show why the Dirac current has positive time component.
> - Distinguish a spinor wavefunction from a quantum field.

## Linearise the mass shell

<span class="scope-extra-book">extra · book</span> *Griffiths particle physics §7.1–7.3; Schwartz chs. 10–11; Avtar group.clifford-algebras*

The relativistic condition is $E^2=\mathbf p^2+m^2$ in natural units. The scalar wave equation becomes second-order in time. Dirac sought a first-order equation $H=\boldsymbol\alpha\cdot\mathbf p+\beta m$. Squaring it forces $\{\alpha_i,\alpha_j\}=2\delta_{ij}$, $\{\alpha_i,\beta\}=0$, $\beta^2=I$. Four-dimensional matrices realise all these conditions. With $\gamma^0=\beta$ and $\gamma^i=\beta\alpha_i$, $\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}$ and
$$
(i\gamma^\mu\partial_\mu-m)\psi=0,\qquad \eta=(+---).
$$
Multiplying by $i\gamma^\nu\partial_\nu+m$ gives $(\Box+m^2)\psi=0$ componentwise, because commuting partial derivatives kill the antisymmetric gamma-matrix part. The first-order condition still relates components and limits independent solutions.

> [!intuition] The matrices keep the cross terms out
> With ordinary numbers, trying to square a sum of momentum components produces cross terms. Anticommuting matrices cancel them in pairs. The cost is an internal vector of amplitudes instead of a single scalar.

> [!example] Two scales on the same shell · 🔵 Extra beyond
> For $m=3$, $|\mathbf p|=4$, the frequency branches are $E=\pm5$. A positive-frequency wave packet has speed $4/5$. At rest $E=+3$ and there are two independent spin states.

## Current, chirality and the antiparticle bridge

<span class="scope-extra-book">extra · book</span> *Griffiths particle physics §7.1–7.3; Schwartz chs. 10–11; Avtar group.clifford-algebras*

The Dirac adjoint is $\bar\psi=\psi^\dagger\gamma^0$. Combine the equation with its adjoint, $(\partial_\mu\bar\psi)i\gamma^\mu=-m\bar\psi$, and the mass terms cancel in $\partial_\mu(\bar\psi\gamma^\mu\psi)=0$. Its time component is $j^0=\psi^\dagger\psi\ge0$. For a complex Klein–Gordon field the analogous current changes sign when the phase circulation reverses, so it has a charge interpretation after quantisation.

Define $\gamma^5=i\gamma^0\gamma^1\gamma^2\gamma^3$ and $P_{L,R}=(1\mp\gamma^5)/2$. Chirality labels these Lorentz representations. Helicity projects spin along momentum, so an observer overtaking a massive particle can change its helicity. For a free massless positive-energy particle the left chiral spinor has negative helicity, and the right chiral spinor positive helicity. A mass term couples the two chiralities. A massive charged Dirac field contains particle and antiparticle degrees of freedom. [[QF05 Quantising Spinors and Photons]] builds the Fock space and assigns positive excitation energy to both.

> [!example] Track the boost · 🔵 Extra beyond
> A massive particle travelling at $0.5c$ along its spin has positive helicity. An observer boosted at $0.8c$ in the same direction sees velocity $(0.5-0.8)/(1-0.4)c=-0.5c$ with the same spin axis for this collinear boost, so the helicity sign flips.


![[fig_qm14_branches.png|650]]
*Two Dirac frequency branches share the same relativistic mass shell.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Relativistic dispersion"] --> B
  B["Clifford algebra"] --> C
  C["First-order equation"] --> D["Spinor states and QFT"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The Dirac equation incorporates the relativistic mass shell and has a locally conserved current. Its negative-frequency branch leads to antiparticles when the field is quantised.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find the eigenvalues of $H=\beta m$ when $\beta^2=I$.
2. What does $m$ do in a two-component chiral basis?

> [!example]- Solutions
> 1. $\pm m$ in Dirac theory, each twice for a massive free spinor.
> 2. It couples left- and right-handed components.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]], `7.1–7.3, explicitly relativistic wave equations.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=74|Avtar handbook, Clifford algebras and spinors (group.clifford-algebras), PDF p. 74]]
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]], chs. 10–11, spinor representations and solutions.

