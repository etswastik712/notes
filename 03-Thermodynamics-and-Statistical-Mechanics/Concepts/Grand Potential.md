---
title: Grand Potential
aliases: ["grand free energy"]
subject: thermo
type: concept
scope: [taught, extra-beyond]
by: [lecture-notes, arijit, bhagwat]
status: draft
tags: [subject/thermo, type/concept, taught, extra/beyond, src/lecture-notes, status/draft, src/arijit, src/bhagwat]
---
# Grand Potential

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=4|Kardar, p. 4]]
> - **Bhagwat** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar - bhagwat.pdf#page=1|Kardar - bhagwat, p. 1]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-beyond">extra · beyond</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[df0c4e121858c0be246b496dd8c39d2c_MIT8_333F13_Lec3.pdf#page=3|MIT L3 eqs. I.40–I.41]]. · 🔵 **extra · beyond:** the statistical form $-k_BT\ln Z_G$.

> [!definition] Definition
> $\tilde G=E-TS-\mu\!\cdot\!N$; $\mathrm d\tilde G=-S\mathrm dT-J\!\cdot\!\mathrm dx-N\!\cdot\!\mathrm d\mu$; minimal in chemical equilibrium at fixed $T,\mu,x$. For a uniform fluid $\tilde G=-PV$.

> [!intuition] In one picture
> The potential for systems that exchange particles with a reservoir at fixed chemical potential.

## Note
The lecture writes it with a tilde to distinguish it from the Gibbs free energy. It is the thermodynamic limit of the grand-canonical ensemble.

> [!pitfall] Different from $G$
> $G(T,J,N)$ keeps $N$ fixed; $\tilde G(T,x,\mu)$ fixes $\mu$ and lets $N$ fluctuate.

Used in: [[TH05 Potentials Maxwell Relations Stability and the Third Law]], [[TH06 From Kinetic Theory to Statistical Mechanics]]. Related: [[Chemical Potential]] · [[Legendre Transform]] · [[Partition Function]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Continued in Part II (added 2026-10-30)
- $\Phi=-k_BT\ln\mathcal Z=-PV$, number cumulants and equivalence with the canonical ensemble: [[SM05 The Grand Canonical Ensemble and Chemical Equilibrium]] ([[Grand Canonical Ensemble]]).
