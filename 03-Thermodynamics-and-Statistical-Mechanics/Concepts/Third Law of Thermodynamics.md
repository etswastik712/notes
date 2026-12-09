---
title: Third Law of Thermodynamics
aliases: ["third law", "Nernst heat theorem"]
subject: thermo
type: concept
scope: [taught]
by: [lecture-notes, arijit]
status: draft
tags: [subject/thermo, type/concept, taught, src/lecture-notes, status/draft, src/arijit]
---
# Third Law of Thermodynamics

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=4|Kardar, p. 4]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[97dcd8dee3d3301cd7c27745b17b10b5_MIT8_333F13_Lec4.pdf#page=4|MIT L4 §I.J]].

> [!definition] Definition
> - $\lim_{T\to0}S(X,T)=0$. Consequences: $\partial S/\partial X\to0$; $C_X\to0$; thermal expansivities $\to0$; $T=0$ unattainable in a finite number of steps.
> - Microscopically $S=k_B\ln g$, $g=1$.

> [!intuition] In one picture
> At absolute zero the system is in its single lowest state, so there is no disorder left to count.

## Notes
- Verified for metastable allotropes (sulphur): $S_A(0)=S_B(0)$. With $C=aT^n$, finite $S$ requires $n>0$ (Debye: $S=C/3$).
- Two-level system: $S\to0$ at $T\to0$, $\to\ln2$ at high $T$. Fails for glasses and for classical degenerate ground states.

> [!pitfall] A limit, not an attainable state
> It does not say a system *reaches* $T=0$; it constrains the approach.

Used in: [[TH05 Potentials Maxwell Relations Stability and the Third Law]]. Related: [[Entropy]] · [[Statistical Entropy]] · [[Heat Capacity]] · [[Schottky Anomaly]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Einstein Heat Capacity]] (Quantum Mechanics): the gapped oscillator spectrum makes $C_V\to0$ exponentially as $T\to0$, which is how quantum mechanics delivers the third law for solids.

## Continued in Part II (added 2026-10-30)
- Residual entropy of ice $R\ln\tfrac32$ and demagnetisation limits: [[Residual Entropy of Ice]], [[SM07 Equipartition the Virial Theorem and Magnetic Systems]] §5.2.
