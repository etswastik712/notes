---
title: "QF05 Quantising Spinors and Photons"
subject: qft
type: chapter
chapter: 5
part: "II · QFT I"
depth: "QFT I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QM14 Relativistic Quantum Mechanics and Dirac Spinors]]","[[QF03 Noether Currents and the Electromagnetic Field]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF05 Quantising Spinors and Photons

◀ [[QF04 Quantising the Free Scalar Field]] · [[Quantum Field Theory - Course Map]] · [[QF06 Perturbation Theory and QED Scattering]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Dirac, Weyl and Majorana fields, fermionic quantisation and the free photon.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Read positive-energy particle and antiparticle operators in a spinor expansion.
> - Count physical photon helicities and apply the fermionic occupancy rule.

## Spinors and antiparticle operators

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 3; Schwartz chs. 8, 10–12*

Use [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]]. For each momentum there are two independent positive-energy spinors $u_s$ and two independent negative-frequency spinors $v_s$, satisfying $(\slashed p-m)u_s=0$ and $(\slashed p+m)v_s=0$ for $p^0=E_{\mathbf p}>0$. Their complete spin sums are $\sum_s u_s\bar u_s=\slashed p+m$ and $\sum_s v_s\bar v_s=\slashed p-m$ in the usual relativistic normalisation. Write the quantum field with $b_s u_s e^{-ipx}$ and $d_s^\dagger v_s e^{ipx}$. $b$ annihilates a particle and $d^\dagger$ creates an antiparticle. The Hermitian adjoint appears in the charge density.

Impose $\{\psi_\alpha(t,\mathbf x),\psi_\beta^\dagger(t,\mathbf y)\}=\delta_{\alpha\beta}\delta^3(\mathbf x-\mathbf y)$. In a box this implies $\{d,d^\dagger\}=1$ and $\{b,b^\dagger\}=1$ per mode. The pre-reordering Hamiltonian contains $E(b^\dagger b-dd^\dagger)$. Since $dd^\dagger=1-d^\dagger d$, subtracting the constant leaves $E(b^\dagger b+d^\dagger d)$. The charge operator instead has opposite signs for the two populations. A complete local relativistic theory uses spin–statistics; the single-mode reordering is one way to see the consequence in this example. Lorentz covariance and positive energy must hold alongside locality.

> [!intuition] Follow the changes to a shared account
> Both excitations add energy. They have opposite effects on a conserved signed charge. A single operator field includes both possibilities, which explains why one-particle wave mechanics alone misses pair production.

> [!example] Exercise the one-mode algebra · 🔵 Extra beyond
> For $E=2$ and unit particle charge, one particle and one antiparticle contribute energy $4$ and net charge zero. $(b^\dagger)^2|0\rangle=0$ because the anticommutator $\{b^\dagger,b^\dagger\}$ vanishes.

A Weyl spinor has two complex components of one chirality. A massive Dirac field combines chiralities coupled by the mass. A Majorana condition identifies the field with its charge conjugate and removes independent particle and antiparticle operators. Electric charge forbids such a condition for an electron. A neutral massive fermion can have a Majorana mass if its symmetries allow it.

## Photons and the gauge constraint

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 3; Schwartz chs. 8, 10–12*

In radiation gauge for a free field in vacuum, $\mathbf k\cdot\boldsymbol\varepsilon_\lambda=0$, with two helicities $\lambda=\pm1$. Each transverse mode is a bosonic oscillator. In a covariant calculation, a gauge choice yields additional potential components in intermediate expressions. Gauge invariance of an on-shell amplitude enforces the Ward identity: replacing an external photon's polarisation by its momentum gives zero when the full set of contributions at that order is included. For a conserved current the longitudinal term in a covariant photon propagator drops out upon contraction.

> [!example] Choose one representative · 🔵 Extra beyond
> When $k=(10,0,0,10)$ a representative of each linear transverse polarisation is $\epsilon_x=(0,1,0,0)$ or $\epsilon_y=(0,0,1,0)$. Adding $0.2\,k$ changes the time and longitudinal components but $\epsilon\cdot k$ stays zero, since $k^2=0$.


![[fig_qf05_occupation.png|650]]
*A single bosonic mode allows repeated occupancy. A single fermionic one-particle state allows occupancy zero or one.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Lorentz representations"] --> B
  B["Spinor and vector fields"] --> C
  C["Quantisation rules"] --> D["Particles and helicities"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Anticommutators give positive fermion excitation energies and Pauli occupancy. Gauge constraints leave two photon helicities. Weyl describes chirality, and Majorana describes a self-conjugacy condition.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. When can a spin-half field have a Majorana mass?
2. How many physical photon polarisations for a fixed nonzero momentum?

> [!example]- Solutions
> 1. When its gauge representation and other exact charges permit a self-conjugate field and the invariant mass term.
> 2. Two.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `3.2–3.6.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] `8.2–8.5, 10.6, 11 and 12.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=74|Avtar, Clifford algebras and spinors (group.clifford-algebras), PDF p. 74]].

