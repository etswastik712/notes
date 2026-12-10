---
title: Microstate
aliases: ["microscopic state", "elementary state", "complete specification"]
subject: thermo
type: concept
scope: [extra-book, taught]
by: [book, own-notes, arijit, arun]
status: draft
tags: [subject/thermo, type/concept, extra/book, src/book, src/own-notes, status/draft, taught, src/arijit, src/arun]
---
# Microstate

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=24|post midsem thermo, pp. 24–28]]
> - **Arun** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=4|arun, pp. 4–7]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟡 **extra · book:** Koks §2.1 (p. 83); Reif §2.1; Blundell §4.3 (p. 35).
> 🟢 **taught (pointer only):** [[97dcd8dee3d3301cd7c27745b17b10b5_MIT8_333F13_Lec4.pdf#page=5|MIT L4 §I.J]] for $S=k_B\ln g$; [[TH09 Microstates Macrostates and Multiplicity]] §1.

> [!result] Key facts
> Examples: the ordered pair of two dice; which of 100 coins are heads ($2^{100}=1.27\times10^{30}$); the quanta on each Einstein oscillator ($\binom{q+N-1}{q}$ in all); a cell $h^{3N}$ of phase space.
>
> A microstate of an isolated system in equilibrium is equally likely as any other ([[Fundamental Postulate of Statistical Mechanics]]).

> [!intuition] In one picture
> A complete specification of the system at the finest level physics allows: one energy eigenstate, or one cell of phase space.

> [!pitfall] Every microstate is equally unlikely
> The specific sequence of 100 heads has probability $2^{-100}$, the same as any other specific sequence; the macrostate "100 heads" is rare because it contains one of them.

Used in: [[TH09 Microstates Macrostates and Multiplicity]].. Related: [[Macrostate]] · [[Multiplicity]] · [[Phase Space]] · [[Accessible States]] · [[Number Basis]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Counting Principles]] (Probability): multiplicities are obtained from the counting principles (product rule for independent parts, permutations and combinations for identical particles and occupation numbers).
- [[Multinomial Distribution]] (Probability): occupation numbers of microstates are multinomial; the constraint sum n_i = N is why the counts are negatively correlated.
