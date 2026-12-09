---
title: Microcanonical Ensemble
aliases: ["isolated system ensemble", "constant-E ensemble"]
subject: thermo
type: concept
by: [book, own-notes, arun]
scope: [taught, extra-book, extra-beyond]
status: draft
tags: [subject/thermo, type/concept, src/book, src/own-notes, status/draft, extra/book, extra/beyond, taught, src/arun]
---
# Microcanonical Ensemble

> [!syllabus] Taught in TD2213
> - **Arun** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=11|arun, pp. 11–13]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

> [!info] Source
> Kardar §4.2 (p.98); Pathria §2.3; [[SM02 Phase Space Liouville and the Microcanonical Ensemble]] §4.

> [!result] Key facts
> - $\rho=\delta(E-\mathcal H)/\Omega$, $S=k_B\ln\Omega(E,V,N)$; $\tfrac1T=\partial_ES$, $\tfrac PT=\partial_VS$, $\tfrac\mu T=-\partial_NS$.
> - Equilibrium between two systems maximises $\Omega_A\Omega_B$: equal $T$, $P/T$, $\mu/T$; the energy peak has width $\sigma^2=k_BT^2C_AC_B/(C_A+C_B)$.
> - The shell width changes $S$ only by $O(\ln N)$.

> [!intuition] In one picture
> An isolated box with fixed $E$, $V$, $N$: every microstate on the energy shell is equally likely, and the entropy is the log of their number.

> [!example] Exact examples
> Two-level: $S=Nk[-x\ln x-(1-x)\ln(1-x)]$ ([[Negative Temperature]]); ideal gas: $\ln\Sigma=S_{ST}/k-\ln(\pi\sqrt6N)$ ([[Sackur-Tetrode Equation]]); Einstein solids ([[Einstein Solid]]).

*Weakness:* no real system is isolated; [[Canonical Ensemble]] and [[Equivalence of Ensembles]] repair this.

Used in: [[SM02 Phase Space Liouville and the Microcanonical Ensemble]]. Related: [[Statistical Entropy]] · [[Density of States]] · [[Canonical Ensemble]] · [[Gibbs Paradox]].

## Continued in the vault (added 2026-11-04)
- Elementary introduction (accessible states, equal a priori probabilities): [[TH09 Microstates Macrostates and Multiplicity]] §1–§2 ([[Accessible States]]).

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
