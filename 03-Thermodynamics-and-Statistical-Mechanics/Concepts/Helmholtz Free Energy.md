---
title: Helmholtz Free Energy
aliases: ["Helmholtz energy", "F = E - TS"]
subject: thermo
type: concept
scope: [taught]
by: [lecture-notes, arijit, bhagwat]
status: draft
tags: [subject/thermo, type/concept, taught, src/lecture-notes, status/draft, src/arijit, src/bhagwat]
---
# Helmholtz Free Energy

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=4|Kardar, p. 4]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=1|post midsem thermo, pp. 1–6]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=9|post midsem thermo, pp. 9–11]]
> - **Bhagwat** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar - bhagwat.pdf#page=1|Kardar - bhagwat, p. 1]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Bhagwat.pdf#page=1|Bhagwat, pp. 1–2]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[df0c4e121858c0be246b496dd8c39d2c_MIT8_333F13_Lec3.pdf#page=2|MIT L3 eqs. I.34–I.37]].

> [!definition] Definition
> $F=E-TS$; $\mathrm dF=-S\,\mathrm dT+J\!\cdot\!\mathrm dx$; $\delta F\le0$ at constant $T$ with no work; $J_i=(\partial F/\partial x_i)_T$, $S=-(\partial F/\partial T)_x$, $E=-T^2\partial_T(F/T)$. Statistical: $F=-k_BT\ln Z$.

> [!intuition] In one picture
> The energy available for work at constant temperature after you pay the entropy toll $TS$.

## Use
Maxwell relation $-(\partial S/\partial x)_T=(\partial J/\partial T)_x$ comes from it. Fluid: $-(\partial F/\partial V)_T=P$ (checked for the ideal gas).

> [!pitfall] Constant volume, not constant pressure
> At fixed $T$ **and** $P$ the minimised potential is $G$, not $F$.

Used in: [[TH05 Potentials Maxwell Relations Stability and the Third Law]], [[TH06 From Kinetic Theory to Statistical Mechanics]]. Related: [[Legendre Transform]] · [[Partition Function]] · [[Gibbs Free Energy]] · [[Maxwell Relations]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Continued in Part II (added 2026-10-30)
- $F[q]-F=k_BT\,D(q\|p)\ge0$ (a minimum principle with relative entropy) and $F$ as the Legendre transform of $E-TS$ by the saddle point: [[SM03 The Canonical Ensemble]] §2.2, §3.1.
