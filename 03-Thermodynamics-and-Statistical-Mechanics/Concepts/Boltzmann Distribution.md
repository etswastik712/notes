---
title: Boltzmann Distribution
aliases: ["Boltzmann factor", "Gibbs distribution", "canonical distribution"]
subject: thermo
type: concept
by: [book, own-notes, arun]
scope: [taught, extra-book, extra-beyond]
status: draft
tags: [subject/thermo, type/concept, src/book, src/own-notes, status/draft, extra/book, extra/beyond, taught, src/arun]
---
# Boltzmann Distribution

> [!syllabus] Taught in TD2213
> - **Arun** · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=11|arun, pp. 11–13]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=13|arun, pp. 13–15]]
> These pages establish the taught coverage. The other scope labels below apply to their corresponding examples and extensions.

> [!info] Source
> Kardar §4.6 (p.110); Pathria §3.1–3.2; [[SM03 The Canonical Ensemble]] §1; earlier sketch in [[TH06 From Kinetic Theory to Statistical Mechanics]] §6.

> [!result] Key facts
> - $p_\mu=e^{-\beta E_\mu}/Z$, $Z=\sum_\mu e^{-\beta E_\mu}$.
> - Derivation:
>
>   $$
>   p\propto\Omega_R(E-E_\mu)=e^{S_R(E-E_\mu)/k}\simeq e^{S_R/k}e^{-E_\mu/kT}.
>   $$
> - Levels with degeneracy $g$: $p(\text{level})=g\,e^{-\beta\epsilon}/Z$. It is also the maximum-entropy distribution at fixed $\langle E\rangle$.

> [!intuition] In one picture
> A state of energy $E$ is $e^{-E/k_BT}$ times as likely as one of zero energy, because the bath has that many fewer ways to arrange itself.

> [!example] Two faces of one factor
> $\tfrac12mv^2$ gives the Maxwell speed law; $mgz$ gives the barometric law; $\mp\mu_BB$ gives the paramagnet's $\tanh$ ([[Barometric Formula]], [[Curie Law]]).

Used in: [[SM03 The Canonical Ensemble]]. Related: [[Canonical Ensemble]] · [[Partition Function]] · [[Maxwell-Boltzmann Distribution]] · [[Shannon Entropy]].

## Continued in the vault (added 2026-11-04)
- Derivation from equal a priori probabilities by the method of the most probable distribution, with exact enumeration: [[Method of the Most Probable Distribution]], [[TH09 Microstates Macrostates and Multiplicity]] §6.

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```
