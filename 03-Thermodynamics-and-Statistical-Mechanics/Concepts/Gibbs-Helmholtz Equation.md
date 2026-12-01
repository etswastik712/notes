---
title: Gibbs-Helmholtz Equation
aliases: ["Gibbs Helmholtz equation", "temperature dependence of G/T"]
subject: thermo
type: concept
scope: [taught, extra-book]
by: [lecture-notes, book, arijit, bhagwat]
status: draft
tags: [subject/thermo, type/concept, taught, extra/book, src/lecture-notes, src/book, status/draft, quiz/thermo, quiz/th-tut1, src/arijit, src/bhagwat]
---
# Gibbs-Helmholtz Equation

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=19|post midsem thermo, p. 19]]
> - **Bhagwat** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Bhagwat.pdf#page=5|Bhagwat, p. 5]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=1|tutorials, p. 1]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[TD2213_Tutorial1.pdf#page=1|Tutorial 1]], Q2 ($\Delta G^\circ/T$ at 500 °C from 25 °C with constant $\Delta H^\circ$); [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] §4.1.
> 🟡 **extra · book:** Schroeder §5.6 (Problem 5.85: van 't Hoff, a consequence).

> [!result] Key facts
> $[\partial(G/T)/\partial T]_P=-H/T^2$; for reactions $\Delta_rG/T$ at $T_2$ $=\Delta_rG/T$ at $T_1+\Delta_rH(1/T_2-1/T_1)$ (constant $\Delta H$). Derivation: $\partial_T(G/T)=-S/T-G/T^2=-H/T^2$ with $S=-\partial G/\partial T$.

> [!intuition] In one picture
> $G/T$ changes with temperature at a rate set only by the enthalpy: $-H/T^2$.

> [!example] Tutorial 1 Q2 (recomputed)
> $-50\,000/298.15+(-80\,000)(1/773.15-1/298.15)=-167.70+164.85=-2.85$ J K$^{-1}$mol$^{-1}$; $\Delta G^\circ(773\ \mathrm K)=-2.2$ kJ mol$^{-1}$, $K=1.41$ (against $5.7\times10^8$ at 25 °C).

Used in: [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]].. Related: [[Van 't Hoff Equation]] · [[Gibbs Free Energy]] · [[Equilibrium Constant]] · [[Kirchhoff's Law]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
