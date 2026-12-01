---
title: Irreversibility
aliases: ["irreversible process", "entropy production"]
subject: thermo
type: concept
scope: [taught, extra-beyond]
by: [lecture-notes, arijit]
status: draft
tags: [subject/thermo, type/concept, taught, extra/beyond, src/lecture-notes, status/draft, src/arijit]
---
# Irreversibility

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=3|Kardar, pp. 3–4]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-beyond">extra · beyond</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[1a131e225246d9749a298f49675c5fe5_MIT8_333F13_Lec2.pdf#page=2|MIT L2 (reversible vs quasi-static)]]. · 🔵 **extra · beyond:** lost work (Gouy–Stodola).

> [!definition] Definition
> A **reversible** process can be run backward in time by reversing inputs and outputs; it is quasi-static and dissipation-free. Any process with friction, heat flow across a finite $\Delta T$, or free expansion is irreversible and generates entropy: $\Delta S_{\rm total}>0$.

> [!intuition] In one picture
> A process that cannot be undone without leaving a trace somewhere else.

## Lost work
$1000$ J flowing from $500$ to $300$ K could have yielded $400$ J reversibly; it yields $0$ and $T_C\,\Delta S_{\rm gen}=300\times1.333=400$ J: lost work equals sink temperature times entropy produced.

> [!pitfall] Reversible $\ne$ quasi-static
> Reversible implies quasi-static; the converse fails (friction).

Used in: [[TH04 The Second Law Carnot Engines and Entropy]]. Related: [[Entropy]] · [[Quasi-Static Process]] · [[Second Law of Thermodynamics]] · [[Joule Expansion]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Continued in Part II (added 2026-10-30)
- A quantitative resolution of the reversibility and recurrence paradoxes with an exactly solvable model: [[Loschmidt and Zermelo Paradoxes]], [[Kac Ring]], [[SM04 Kinetic Theory and the Boltzmann Equation]] §6–§7.
- The Past Hypothesis, Landauer erasure and Maxwell's demon: [[SM06 Entropy Information and the Arrow of Time]] §3, §7 ([[Past Hypothesis]], [[Maxwell's Demon]]).
