---
title: Ratio of Specific Heats
aliases: ["gamma", "adiabatic index", "heat capacity ratio"]
subject: thermo
type: concept
scope: [taught, extra-beyond]
by: [lecture-notes, arijit]
status: draft
tags: [subject/thermo, type/concept, taught, extra/beyond, src/lecture-notes, status/draft, src/arijit]
---
# Ratio of Specific Heats

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=1|Kardar, pp. 1–2]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/notes.pdf#page=3|notes, pp. 3–5]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-beyond">extra · beyond</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** adiabat exponent in [[1a131e225246d9749a298f49675c5fe5_MIT8_333F13_Lec2.pdf#page=2|MIT L2 eq. I.19]]. · 🔵 **extra · beyond:** the degrees-of-freedom values.

> [!definition] Definition
> $\gamma=C_P/C_V=1+2/f$ for an ideal gas with $f$ active quadratic degrees of freedom: $5/3$ (monatomic), $7/5$ (diatomic, air), $4/3$ (non-linear polyatomic).

> [!intuition] In one picture
> Bigger molecules have more ways to store energy, so heating them at constant volume wastes more, and $\gamma$ falls.

## Uses
Adiabat $PV^\gamma=$ const; sound speed $\sqrt{\gamma RT/M}$; $T^\gamma P^{1-\gamma}$ const; Rüchhardt period. Also $\gamma=\kappa_T/\kappa_S$.

> [!pitfall] Frozen modes
> $\gamma=1.40$ for air because N$_2$ and O$_2$ vibrations are frozen ($\hbar\omega\gg k_BT$); CO$_2$ at 288 K is partly excited and has $\gamma\approx1.30$ (recalled).

Used in: [[TH03 The Ideal Gas and Adiabatic Processes]]. Related: [[Heat Capacity]] · [[Equipartition of Energy]] · [[Reversible Adiabatic Process]] · [[Speed of Sound]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Continued in Part II (added 2026-10-30)
- $\gamma=\tfrac53$ appears as the adiabatic exponent of the Euler equations ($D_t(Tn^{-2/3})=0$): [[SM04 Kinetic Theory and the Boltzmann Equation]] §9.
- $\gamma=1+2/f$ and its temperature dependence ($1.400$ at 300 K to $1.304$ at 2000 K for N$_2$): [[SM07 Equipartition the Virial Theorem and Magnetic Systems]] §2.
