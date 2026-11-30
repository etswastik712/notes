---
title: "QF10 Yang–Mills Fields and Gauge Fixing"
subject: qft
type: chapter
chapter: 10
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF03 Noether Currents and the Electromagnetic Field]]","[[GT11 Matrix Lie Groups and Colour Representations]]","[[QF07 Path Integrals and Semiclassical Physics]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF10 Yang–Mills Fields and Gauge Fixing

◀ [[QF09 Running Couplings and Effective Actions]] · [[Quantum Field Theory - Course Map]] · [[QF11 QCD and Colour Dynamics]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Non-Abelian connections, curvature, parallel transport, pure gauge, gauge fixing, Faddeev–Popov ghosts and BRST.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive the commutator term in a non-Abelian field strength.
> - Read the interactions and explain the role of ghosts.

## A local basis change requires a connection

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 15–16; Avtar group.lie-groups-algebras*

Take a matter field $\psi'=U(x)\psi$ in a representation of a Lie group. With $D_\mu=\partial_\mu-igA_\mu$, requiring $D'_\mu\psi'=UD_\mu\psi$ gives
$$
A'_\mu=UA_\mu U^{-1}-\frac{i}{g}(\partial_\mu U)U^{-1}.
$$
Compute $[D_\mu,D_\nu]=-igF_{\mu\nu}$. Applying it to a test field cancels derivatives on that field and leaves
$$
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu-ig[A_\mu,A_\nu],
\qquad F_{\mu\nu}'=UF_{\mu\nu}U^{-1}.
$$
The trace $\mathcal L=-\tfrac12\operatorname{tr}F_{\mu\nu}F^{\mu\nu}=-\tfrac14F^a_{\mu\nu}F^{a\mu\nu}$ is gauge invariant. Squaring the derivative and commutator terms produces quadratic, cubic and quartic gauge pieces with couplings fixed by one $g$. The Abelian derivative part survives if the commutator vanishes. For an open path, the ordered parallel transporter transforms with a group matrix at each endpoint; the trace on a closed path is the Wilson loop.

> [!intuition] Compare a vector only after transporting its basis
> Moving along a path can rotate internal coordinates. Difference of the endpoint components includes this change of coordinates unless a connection compensates it. Traversing a loop compares two possible ways to transport back to the same point.

> [!example] A nonzero constant-field commutator · 🔵 Extra beyond
> In SU(2), choose $A_x=aT^1,A_y=bT^2$. Then $F_{xy}=gabT^3$. With $a=2,b=3,g=0.5$ the coefficient is $3$ in consistent units, even though both derivatives vanish.

## Choose representatives without changing observables

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 15–16; Avtar group.lie-groups-algebras*

The naive path integral counts many potentials on the same gauge orbit. Insert a gauge condition $G[A]=0$ and the determinant of the infinitesimal change of $G[A^\theta]$ along that orbit. For covariant Lorenz gauge this operator is proportional to $\partial^\mu D_\mu$ in the adjoint representation. Exponentiating its determinant gives anticommuting scalar ghost fields $\bar c,c$. In Abelian theory $D_\mu$ is just $\partial_\mu$ on the gauge parameter, so the corresponding determinant is field independent. Non-Abelian ghosts couple to gauge fields and contribute inside loops. Physical external states obey the gauge constraints. BRST combines gauge variation with a ghost parameter into a nilpotent symmetry. Its perturbative identities constrain counterterms and pair unphysical components so amplitudes between physical states have the expected unitarity properties.

> [!example] Count the free spectrum before interactions · 🔵 Extra beyond
> SU(3) has eight gauge potentials with four spacetime components each. In the free massless limit the physical helicity count is $8\times2=16$ per nonzero momentum. The covariant gauge's intermediate components and ghosts are bookkeeping for amplitudes, not additional observable asymptotic particles.


![[fig_qf10_commutator.png|650]]
*Transport around a small loop detects the noncommuting connection even when its components are constant.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Local basis change"] --> B
  B["Gauge connection"] --> C
  C["Curvature and self-coupling"] --> D["Gauge-fixed quantum amplitudes"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Covariance fixes the connection rule. Its commutator creates gluon self-interactions. Gauge fixing and the ghost determinant handle redundant functional integration.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. If every $A_\mu$ is proportional to a single generator, what happens to $[A_\mu,A_\nu]$?
2. When is a Wilson line's trace gauge invariant without extra endpoint fields?

> [!example]- Solutions
> 1. It vanishes.
> 2. For a closed loop, so the two endpoint conjugations occur at the same point.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `15.1–15.4 and 16.1–16.6.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on gauge invariance, non-Abelian quantisation and ghosts.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=3|Avtar, Matrix Lie groups and Lie algebras (group.lie-groups-algebras), PDF p. 3]].

