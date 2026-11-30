---
title: "QF12 Electroweak Theory Symmetry Breaking and Anomalies"
subject: qft
type: chapter
chapter: 12
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF10 Yang–Mills Fields and Gauge Fixing]]","[[GT11 Matrix Lie Groups and Colour Representations]]","[[QM14 Relativistic Quantum Mechanics and Dirac Spinors]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF12 Electroweak Theory Symmetry Breaking and Anomalies

◀ [[QF11 QCD and Colour Dynamics]] · [[Quantum Field Theory - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Goldstone modes, Higgs mechanism, electroweak mixing and chiral anomalies.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive electroweak gauge-boson masses from the scalar kinetic term.
> - Check a gauge-anomaly cancellation for one fermion generation.

## Global breaking and the gauge case

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11, 19–21; Schwartz on electroweak interactions*

With a complex scalar potential $V=-\mu^2|\phi|^2+\lambda|\phi|^4$ ($\mu^2,\lambda>0$), minima form a circle. Their radius is $v/\sqrt2$, $v^2=\mu^2/\lambda$. Write $\phi=(v+h)e^{i\theta/v}/\sqrt2$. The radial mode $h$ has mass squared $2\lambda v^2$; the global phase mode has no potential, illustrating a Goldstone boson. In a gauged version the kinetic term contains $\tfrac12(v+h)^2(\partial_\mu\theta/v-qA_\mu)^2$. Choosing a representative with $\theta=0$ produces mass $qv$ in magnitude for $A_\mu$. The scalar angular degree of freedom supplies its longitudinal polarisation.

> [!intuition] Compare a valley of configurations with a family of descriptions
> A global symmetry connects physically different vacuum orientations and permits low-energy waves of that orientation. In the gauge theory an orientation change can be compensated by the connection. The physical spectrum now contains the massive-vector polarisation instead.

## Derive the electroweak masses

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11, 19–21; Schwartz on electroweak interactions*

Use one Higgs doublet with hypercharge $Y=1/2$ and $Q=T_3+Y$. For $H=(0,v/\sqrt2)^T$ the covariant derivative gives charged mass $m_W=gv/2$ and a neutral mass term $v^2(gW^3-g'B)^2/8$. Diagonalise with $\tan\theta_W=g'/g$:
$$
Z=\cos\theta_W W^3-\sin\theta_W B,\quad A=\sin\theta_W W^3+\cos\theta_W B,\quad
m_Z=\tfrac v2\sqrt{g^2+g'^2},\quad m_A=0 .
$$
The charge is $e=g\sin\theta_W=g'\cos\theta_W$. Yukawa terms connect left- and right-handed multiplets using $H$ or its conjugate and yield $m_f=y_f v/\sqrt2$ after symmetry breaking. Diagonalising up and down quark Yukawa matrices rotates their charged-current coupling into the CKM matrix.

> [!example] Check the scale at tree level · 🔵 Extra beyond
> For $v=246\,\mathrm{GeV}$, $g=0.65$ and $g'=0.36$, $m_W=80.0\,\mathrm{GeV}$, $m_Z=91.4\,\mathrm{GeV}$ and $\sin^2\theta_W=0.235$. These rounded toy inputs illustrate the relation. Radiative corrections and scheme definitions matter for precision fits.

In $R_\xi$ gauges choose a gauge-fixing function that cancels vector–Goldstone mixing at quadratic order. Individual graphs can depend on $\xi$ while physical on-shell observables do not. At energies large compared with the vector mass, a longitudinal-vector amplitude is related to the corresponding Goldstone amplitude up to normalisation and mass-suppressed corrections. This allows a controlled high-energy description of longitudinal scattering.

## Classical currents can acquire quantum anomalies

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11, 19–21; Schwartz on electroweak interactions*

An anomaly is a quantum violation of a classical current relation caused by the regularised measure or loop calculation. For a gauged symmetry the fermion content must cancel it. For $SU(2)^2U(1)_Y$, each left-handed doublet contributes its hypercharge times the same quadratic index. For one generation $3(1/6)+(-1/2)=0$, where three counts colour. Include right-handed multiplets as left-handed conjugates for the cubic Abelian test:
$$
6(1/6)^3+3(-2/3)^3+3(1/3)^3+2(-1/2)^3+1^3=0.
$$
There are also mixed colour, gravitational and global $SU(2)$ consistency checks. In contrast, a global axial-current anomaly can describe a real effect, for example the anomalous electromagnetic contribution to neutral pion decay.


![[fig_qf12_higgs.png|650]]
*The potential has a radial restoring curvature at the minimum. The angular coordinate follows the vacuum orbit.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Chiral gauge group"] --> B
  B["Scalar vacuum"] --> C
  C["Massive vectors and massless photon"] --> D["Quantum consistency"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The Higgs vacuum leaves the electromagnetic generator unbroken. Gauge bosons get mass from the scalar kinetic term. Anomaly cancellation constrains gauge representations at the quantum level.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Given $g'=0$, find $m_Z/m_W$.
2. Does a neutral-current anomaly in a gauged symmetry describe a small tolerated correction?

> [!example]- Solutions
> 1. They are equal at tree level in this limit.
> 2. A gauge anomaly would obstruct the consistency of the gauge theory. Global anomalies can describe measurable violations of classical global-current conservation.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `11.1, 19.2–19.5, 20.1–20.3 and 21.1–21.3.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on the Higgs mechanism and the Standard Model.

