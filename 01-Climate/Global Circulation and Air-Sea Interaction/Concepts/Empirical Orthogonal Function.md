---
title: "Empirical Orthogonal Function"
aliases: ["EOF", "EOF analysis"]
subject: climate
subvault: global-circulation
type: concept
by: [own-notes]
status: draft
tags: [subject/climate, subvault/global-circulation, type/concept, src/own-notes, status/draft]
---
# Empirical Orthogonal Function

> [!intuition] In one picture
> The one photograph that, made brighter and darker in time, comes closest to the whole film.

> [!key] Definition
> Eigenvector of the covariance matrix of a field, $\sum_jC_{ij}e_j=\lambda e_i$. $\lambda$ is the variance explained by the pattern.

**Traps.** Second and higher patterns are orthogonal by construction. Patterns with similar $\lambda$ mix: $\delta\lambda\approx\lambda\sqrt{2/N}$. The choice of region changes the result.

**Example.** Two stations with correlation $r$: "together" with $1+r$, "see-saw" with $1-r$. The see-saw is no discovery.

Used in: [[GC28 Decadal Variability - NAO, PDO, AMV]]. Related: [[Pacific Decadal Variability]] · [[Atlantic Multidecadal Variability]] · [[Annular Mode]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
