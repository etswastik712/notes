---
title: "QM15 Angular Momentum Addition and Identical Particles"
subject: qm
type: chapter
chapter: 15
part: "IV · QM II bridge"
depth: "QM II · final-year UG prerequisite"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QM09 The Stern-Gerlach Experiment and Spin]]","[[Angular Momentum Algebra]]"]
tags: [subject/qm, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QM15 Angular Momentum Addition and Identical Particles

◀ [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] · [[Quantum Mechanics - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QM II · final-year UG prerequisite

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Angular momentum addition, singlet and triplet states, exchange symmetry and occupancy.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Construct the two-spin singlet and triplet.
> - Apply exchange symmetry to spin and orbital factors together.

## Replace separate spin projections with total spin

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 4; Avtar group.angular-momentum and group.clebsch-gordan*

For two angular momenta $\mathbf J=\mathbf J_1+\mathbf J_2$, and $J^2=J_1^2+J_2^2+2\mathbf J_1\cdot\mathbf J_2$. Starting from the maximum $m=m_1+m_2=j_1+j_2$, apply $J_-=J_{1-}+J_{2-}$ to generate the largest multiplet. In the orthogonal complement repeat with the next highest weight. This yields each $j$ from $|j_1-j_2|$ to $j_1+j_2$ once for the product of two irreducibles.

> [!intuition] The same state space has two useful ways to label it
> Separate projections are natural when each spin is measured independently. The combined $j,m$ labels are natural when the Hamiltonian is rotation invariant and spin coupling controls the energy.

> [!example] Two spin halves · 🔵 Extra beyond
> From $|\uparrow\uparrow\rangle$, lowering gives $(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle)/\sqrt2$ at $m=0$ and $|\downarrow\downarrow\rangle$ at $m=-1$. These are the symmetric $j=1$ triplet. The orthogonal difference at $m=0$ is annihilated by raising and lowering, and is the antisymmetric $j=0$ singlet.

## Exchange acts on all labels

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 4; Avtar group.angular-momentum and group.clebsch-gordan*

Identical fermions have an antisymmetric full wavefunction under exchange, and identical bosons a symmetric one. For two independent orbitals, $(|a,b\rangle-|b,a\rangle)/\sqrt2$ is the fermion state when $a,b$ are orthonormal complete one-particle states. For $a=b$ the numerator vanishes. The Slater determinant extends the antisymmetrisation to larger sets.

A spatially symmetric pair of electrons can share a spatial orbital if its spin is a singlet. For two nucleons in an isospin description, spin, spatial and isospin factors enter the exchange sign together. Use [[NP02 Nuclear Binding and Nuclear Models]] to apply this idea to shell filling.

> [!example] Level splitting for a spin pair · 🔵 Extra beyond
> With $H=A\mathbf S_1\cdot\mathbf S_2/\hbar^2$ and $A=2\,\mathrm{meV}$, the triplet energy is $A/4=0.50\,\mathrm{meV}$. The singlet is at $-3A/4=-1.50\,\mathrm{meV}$. The gap is $2.0\,\mathrm{meV}$.


![[fig_qm15_spin.png|650]]
*The four uncoupled states are rearranged into a three-state triplet and one singlet.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Two spin spaces"] --> B
  B["Total J"] --> C
  C["Exchange parity"] --> D["Fermion occupancy"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Addition decomposes the tensor product into multiplets. Exchange acts on the entire state. Antisymmetric many-fermion states enforce the Pauli principle.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Give the allowed $j$ when $\ell=2$ and $s=1/2$.
2. Can a spin triplet of identical electrons share one spatial orbital?

> [!example]- Solutions
> 1. $j=5/2,3/2$ with six and four substates.
> 2. No. Its spin factor is symmetric and would require an antisymmetric spatial state, which vanishes for the same orbital.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]], §4.2, angular momentum and addition.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=26|Avtar handbook, Addition of angular momenta (group.clebsch-gordan), PDF p. 26]]

