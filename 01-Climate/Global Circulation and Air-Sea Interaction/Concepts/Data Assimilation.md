---
title: "Data Assimilation"
aliases: ["Variational assimilation", "Analysis (weather)", "Observation operator"]
subject: climate
subvault: global-circulation
type: concept
by: [book, own-notes]
status: draft
tags: [subject/climate, subvault/global-circulation, type/concept, src/book, src/own-notes, status/draft]
---
# Data Assimilation

> [!intuition] In one picture
> Do not ask the satellite for the temperature. Ask the model what the satellite should see, and correct until both agree.

> [!key] Definition
> Estimate of the state $A$ that minimises $J=\frac12\Big[\frac{(F-A)^2}{\sigma_f^2}+\frac{(Y-H(A))^2}{\sigma_y^2}\Big]$: a compromise between a forecast $F$ and observations $Y$.

**Linear case.** Weights in inverse proportion to the error variances; the result is better than either source.

**Pitfall.** Where nothing is measured the analysis is the old forecast. Trends may come from changes of the observing system.

Used in: [[GC32 Observing and Modelling the Coupled System]]. Related: [[Climate Predictability]] · [[Argo Programme]] · [[Bayes' Theorem]].

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
