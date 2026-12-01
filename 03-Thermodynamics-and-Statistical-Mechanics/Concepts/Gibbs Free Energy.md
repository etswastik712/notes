---
title: Gibbs Free Energy
aliases: ["Gibbs energy", "G = E - TS - Jx"]
subject: thermo
type: concept
scope: [taught]
by: [lecture-notes, arijit, bhagwat]
status: draft
tags: [subject/thermo, type/concept, taught, src/lecture-notes, status/draft, quiz/thermo, quiz/th-tut1, quiz/th-tut2, src/arijit, src/bhagwat]
---
# Gibbs Free Energy

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=4|Kardar, p. 4]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=1|post midsem thermo, pp. 1–6]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=9|post midsem thermo, pp. 9–11]]
> - **Bhagwat** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar - bhagwat.pdf#page=1|Kardar - bhagwat, p. 1]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Bhagwat.pdf#page=1|Bhagwat, pp. 1–2]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=2|tutorials, p. 2]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[df0c4e121858c0be246b496dd8c39d2c_MIT8_333F13_Lec3.pdf#page=2|MIT L3 eqs. I.38–I.39]].

> [!definition] Definition
> $G=E-TS-J\!\cdot\!x$ (fluid $E-TS+PV$); $\mathrm dG=-S\,\mathrm dT-x\!\cdot\!\mathrm dJ$; $\delta G\le0$ at constant $T,J$. For a one-component fluid $G=\mu N$.

> [!intuition] In one picture
> The potential that is minimal when temperature and pressure are held fixed, as in most laboratories and in the atmosphere.

## Use
$(\partial G/\partial P)_T=V$, so ideal-gas $G=G_0(T)+Nk_BT\ln(P/P_0)$. Phase equilibrium: $G_l=G_g$, i.e. $\mu_l=\mu_g$, gives Clausius–Clapeyron.

> [!pitfall] Chemical work is treated separately
> Traditionally $\mu\,\mathrm dN$ is not subtracted in $G$; the grand potential ([[Grand Potential]]) does that.

Used in: [[TH05 Potentials Maxwell Relations Stability and the Third Law]]. Related: [[Chemical Potential]] · [[Gibbs-Duhem Relation]] · [[Maxwell Relations]] · [[Clausius-Clapeyron Relation]].

## Continued in the vault (added 2026-11-04)
- Gibbs energy of reactions, $\Delta G^\circ=-RT\ln K$, Gibbs–Helmholtz, van 't Hoff, $\Delta S_{\rm univ}=-\Delta G/T$: [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] ([[Equilibrium Constant]], [[Gibbs-Helmholtz Equation]], [[Van 't Hoff Equation]]).

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Standard Reduction Potential]] (Chemistry): $\Delta G^\circ=-nFE^\circ$ links a cell potential to the Gibbs free energy: the same quantity that decides spontaneity in thermodynamics is measured as a voltage.
