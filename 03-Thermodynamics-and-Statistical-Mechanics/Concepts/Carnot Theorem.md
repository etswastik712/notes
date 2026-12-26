---
title: Carnot Theorem
aliases: ["Carnot's theorem"]
subject: thermo
type: concept
scope: [taught]
by: [lecture-notes, arijit, bhagwat]
status: draft
tags: [subject/thermo, type/concept, taught, src/lecture-notes, status/draft, src/arijit, src/bhagwat]
---
# Carnot Theorem

> [!syllabus] Taught in TD2213
> - **Arijit** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Kardar.pdf#page=2|Kardar, pp. 2–3]]
> - **Bhagwat** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/Bhagwat.pdf#page=1|Bhagwat, p. 1]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

<span class="scope-taught">taught · in syllabus</span>

> [!syllabus] In the syllabus vs extra
> 🟢 **taught:** [[1a131e225246d9749a298f49675c5fe5_MIT8_333F13_Lec2.pdf#page=3|MIT L2 eq. I.20]].

> [!theorem] Theorem · Carnot Theorem
> No engine between two reservoirs is more efficient than a Carnot engine between them; all reversible engines between the same reservoirs have the same efficiency $\eta(T_H,T_C)$.

> [!intuition] In one picture
> Run the rival engine to drive the Carnot engine backwards: if the rival were better, heat would flow cold-to-hot by itself.

## Proof sketch
Use the other engine to run the Carnot engine as a refrigerator; the net transfer $Q_H-Q_H'=Q_C-Q_C'$ from hot to cold cannot be negative (Clausius), so $Q_H\ge Q_H'$ and $W/Q_H\le W/Q_H'$.

> [!pitfall] Efficiency, not work
> The theorem compares efficiencies at the same $T$'s; irreversible engines still obey the first law.

Used in: [[TH04 The Second Law Carnot Engines and Entropy]]. Related: [[Kelvin and Clausius Statements]] · [[Carnot Engine]] · [[Thermodynamic Temperature]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Potential Intensity]] (Climate): the upper limit on hurricane wind is the Carnot efficiency between sea surface and outflow temperature applied to the heat taken from the sea.
