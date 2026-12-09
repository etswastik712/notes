---
title: Entropy Production
aliases: ["entropy generation", "irreversible entropy", "S_gen"]
subject: thermo
type: concept
scope: [taught, extra-book]
by: [lecture-notes, book, arijit, bhagwat]
status: draft
tags: [subject/thermo, type/concept, taught, extra/book, src/lecture-notes, src/book, status/draft, quiz/thermo, quiz/th-tut1, src/arijit, src/bhagwat]
---
# Entropy Production

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=3|Kardar, pp. 3–4]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=1|post midsem thermo, pp. 1–6]]
> - **Bhagwat** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Bhagwat.pdf#page=1|Bhagwat, p. 1]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Bhagwat.pdf#page=1|Bhagwat, pp. 1–2]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=1|tutorials, p. 1]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[TD2213_Tutorial1.pdf#page=1|Tutorial 1]], Q4 (prove that entropy generation is positive when body A loses heat to body B); [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] §2 and §6; microscopic version in [[TH09 Microstates Macrostates and Multiplicity]] §4.3.
> 🟡 **extra · book:** Koks §3.8, §3.13 (relation of entropy increase to interaction direction); Schroeder §3.2.

> [!result] Key facts
> - Heat $\delta Q$ from $T_A$ to $T_B$: $\delta S_{\rm gen}=\delta Q(1/T_B-1/T_A)>0$ for $T_A>T_B$. Finite bodies: $S_{\rm gen}=C_A\ln(T_f/T_A)+C_B\ln(T_f/T_B)\ge0$ (Jensen).
> - Constant $T,P$ process: $S_{\rm gen}=-\Delta G/T$. Lost work $=T_0S_{\rm gen}$.

> [!intuition] In one picture
> The entropy created inside an isolated pair by an irreversible process: never negative, zero only for reversible processes.

> [!example] Numbers (recomputed)
> - 1000 J from 500 K to 300 K: $1.333$ J K$^{-1}$ (lost work $400$ J). Two $1000$ J K$^{-1}$ bodies, 500 K and 300 K: $64.5$ J K$^{-1}$.
> - Water-gas reaction at 1000 K: $10.55$ J K$^{-1}$ per mole.

Used in: [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]]; [[TH09 Microstates Macrostates and Multiplicity]]; [[SM06 Entropy Information and the Arrow of Time]].. Related: [[Second Law of Thermodynamics]] · [[Irreversibility]] · [[Entropy]] · [[Exergy and Availability]] · [[Clausius Theorem]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
