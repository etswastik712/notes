---
title: Drainage Density and Horton's Laws
aliases: [drainage density, Horton's law of stream numbers, Strahler order, bifurcation ratio]
subject: landscapes
type: concept
scope: [extra-book]
by: [book, own-notes]
status: draft
tags: [subject/landscapes, type/concept, extra/book, src/book, src/own-notes, status/draft]
---
# Drainage Density and Horton's Laws

<span class="scope-extra-book">extra · book</span>

> [!syllabus] In the syllabus vs extra
> 🟡 **Extra · book:** A&A = Anderson and Anderson, *Geomorphology* (PDF page = printed page + 18). Ch. 11, printed pp.350–351 ([[LS25 Water in the Landscape]] §1).

> [!definition] Definition and key results
> - Strahler order $j$; $N_j=N_1R_b^{-(j-1)}$ with bifurcation ratio $R_b\approx3$–$4$ (random-topology networks give $3.99$).
> - Drainage density $D_d=\sum L_i/A$ (1/length). For parallel channels $w=1/D_d$ apart: hillslope (divide-to-channel) length $=1/2D_d$, mean distance to the nearest channel $=1/4D_d$.
> - High $D_d$ means short hillslopes and flashy rivers.

> [!intuition] In one picture
> Little streams join to make big ones in a branching tree whose number of branches falls by a fixed factor with each order; how closely the channels are spaced sets the length of the hillslopes.

> [!pitfall] Pitfall
> $R_b$ is nearly universal because random branching gives it, not because rivers are 'tuned'; drainage density, not $R_b$, distinguishes landscapes.

Used in: [[LS25 Water in the Landscape]], [[LS16 Fluvial Landscapes]] (Hack's law). Related: [[Channel Head]] · [[Overland Flow and Runoff Mechanisms]] · [[Water Balance]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Random Walk]] and [[Counting Principles]] (Probability): random binary trees and Catalan counting give the bifurcation ratio
- [[Central Limit Theorem]] (Probability): many independent branchings give a regular statistical law
- [[Catalan Numbers]] (Analysis): the number of full binary tree shapes with $m$ internal nodes is $C_m$, from the recursion $C_{n+1}=\sum C_kC_{n-k}$; this is the counting behind the random-topology model of stream networks, where Horton's bifurcation ratio comes out near 4.
