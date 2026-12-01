---
title: Multiplicity
aliases: ["statistical weight", "number of microstates", "Omega", "thermodynamic probability"]
subject: thermo
type: concept
scope: [extra-book, taught]
by: [book, own-notes, arijit, arun]
status: draft
tags: [subject/thermo, type/concept, extra/book, src/book, src/own-notes, status/draft, taught, src/arijit, src/arun]
---
# Multiplicity

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=24|post midsem thermo, pp. 24–28]]
> - **Arun** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=4|arun, pp. 4–7]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=3|tutorials, p. 3]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=4|tutorials, pp. 4–7]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟡 **extra · book:** Schroeder Ch. 2 (§2.1–2.6); Koks §2.5 and §3.8.
> 🟢 **taught (pointer only):** [[TH09 Microstates Macrostates and Multiplicity]] §1.1 and §3; MIT L4 §I.J writes the same quantity as $g$.

> [!result] Key facts
> Two-state: $\binom Nk$; Einstein solid $\binom{q+N-1}q$; ideal gas $\propto V^NU^{3N/2}$; independent parts multiply, $\Omega=\Omega_A\Omega_B$, so $S=k_B\ln\Omega$ adds. $\Omega(50\text{ of }100)=1.0089\times10^{29}$.

> [!intuition] In one picture
> The number of microstates $\Omega$ compatible with a macrostate; entropy is its logarithm.

> [!example] Two solids (recomputed)
> $N_A=300$, $N_B=200$, $q=100$: peak at $q_A=60$ with $\ln\Omega_{\rm tot}=267.02$, $\ln\Omega_{\rm peak}=264.42$, $\sigma=5.36$.

Used in: [[TH09 Microstates Macrostates and Multiplicity]].. Related: [[Microstate]] · [[Macrostate]] · [[Einstein Solid]] · [[Statistical Entropy]] · [[Binomial Distribution]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Multinomial Coefficient]] (Probability): the number of ways to distribute $N$ distinguishable particles over levels with occupations $N_i$ is the multinomial coefficient $N!/\prod N_i!$, whose maximisation under constraints gives the Boltzmann distribution.
