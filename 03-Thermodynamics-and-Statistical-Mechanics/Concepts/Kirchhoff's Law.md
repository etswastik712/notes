---
title: Kirchhoff's Law
aliases: ["Kirchhoff law of thermochemistry", "temperature dependence of reaction enthalpy"]
subject: thermo
type: concept
scope: [taught, extra-book]
by: [lecture-notes, book, arijit, arun]
status: draft
tags: [subject/thermo, type/concept, taught, extra/book, src/lecture-notes, src/book, status/draft, quiz/thermo, quiz/th-tut2, src/arijit, src/arun]
---
# Kirchhoff's Law

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=20|post midsem thermo, pp. 20–24]]
> - **Arun** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=1|arun, pp. 1–3]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=2|tutorials, p. 2]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[Thermodynamics_Tutorial_2_Questions.pdf#page=1|Tutorial 2]], Q1 (HCl) and Q4 (water-gas reaction at 298 and 378 K); [[TH07 Enthalpy Thermochemistry and Calorimetry]] §4.
> 🟡 **extra · book:** Schroeder §1.6 ($C_p$) and Problem 3.31 (the $C_p(T)$ formula for graphite).

> [!result] Key facts
> $\mathrm d\Delta_rH/\mathrm dT=\Delta_rC_p$; $\Delta_rH(T_2)=\Delta_rH(T_1)+\int_{T_1}^{T_2}\Delta_rC_p\,\mathrm dT$; constant $\Delta C_p$:
>
> $$
> \Delta_rH(T_2)=\Delta_rH(T_1)+\Delta_rC_p(T_2-T_1).
> $$
>
> Valid if no phase change occurs between $T_1$ and $T_2$.

> [!intuition] In one picture
> The enthalpy of reaction changes with temperature at the rate $\Delta C_p$: products and reactants warm up at different speeds.

> [!example] Numbers (recomputed)
> - HCl formation: $-120+25\times52\times10^{-3}=-118.70$ kJ mol$^{-1}$. Water-gas reaction: $\Delta_rC_p=29.14+28.82-8.53-33.58=+15.85$ J K$^{-1}$; $\Delta_rH(378)=131.29+0.01585\times80=132.56$ kJ mol$^{-1}$.
> - Graphite heated 298→500 K: $2632$ J (variable $C_p$) against $1723$ J (constant): constant $C_p$ is $35\%$ low over 200 K.

Used in: [[TH07 Enthalpy Thermochemistry and Calorimetry]]; [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] §4 (the effect on $T^*$ and $K$).. Related: [[Hess's Law]] · [[Heat Capacity]] · [[Reaction Enthalpy]] · [[Enthalpy]] · [[Gibbs-Helmholtz Equation]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
