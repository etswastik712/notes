---
title: "QF11 QCD and Colour Dynamics"
subject: qft
type: chapter
chapter: 11
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GT11 Matrix Lie Groups and Colour Representations]]","[[QF10 Yang–Mills Fields and Gauge Fixing]]","[[QF09 Running Couplings and Effective Actions]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF11 QCD and Colour Dynamics

◀ [[QF10 Yang–Mills Fields and Gauge Fixing]] · [[Quantum Field Theory - Course Map]] · [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** QCD action, colour factors, asymptotic freedom, confinement, chiral symmetry and the partonic regime.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Compute the sign and size of short-distance colour interactions.
> - Explain running, confinement and residual nuclear forces as different parts of the same hierarchy.

## Colour algebra in the Lagrangian

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder `16.5–17.6 and 19.3; Schwartz on QCD*

The QCD Lagrangian is $-\frac14G^a_{\mu\nu}G^{a\mu\nu}+\sum_f\bar q_f(i\gamma^\mu D_\mu-m_f)q_f$ with gauge group $SU(3)_c$ and $D_\mu=\partial_\mu-ig_sG_\mu^aT^a$. Flavour labels quark types, while colour labels the three-dimensional representation for each one. Gluons are in the adjoint and their cubic and quartic interactions follow from the curvature. Meson colour indices contract to the singlet $\delta^i{}_j$, while ordinary baryons have an antisymmetric $\epsilon_{ijk}$. These singlet structures constrain the remaining spin, flavour and spatial factors by the Pauli principle.

At short distance a nonrelativistic one-gluon exchange gives $V_R(r)=\alpha_s(T_1\cdot T_2)_R/r$. Combining two generators and squaring yields $T_1\cdot T_2=(C_R-C_1-C_2)/2$. Thus a colour-singlet $q\bar q$ attracts with coefficient $-4/3$ and an octet has $+1/6$. This comparison is for a colour-channel calculation; isolated coloured constituents are absent from the physical asymptotic spectrum.

> [!example] A colour factor becomes a scale estimate · 🔵 Extra beyond
> For $\alpha_s=0.2$ and $r^{-1}=2\,\mathrm{GeV}$ the singlet exchange gives $V\simeq-0.533\,\mathrm{GeV}$ and the octet gives $+0.0667\,\mathrm{GeV}$. The calculation demonstrates the tree-level sign and normalisation. Real binding energies also depend on motion and nonperturbative contributions.

## Why the coupling changes with resolution

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder `16.5–17.6 and 19.3; Schwartz on QCD*

At one loop, $\mu\,dg_s/d\mu=-\beta_0g_s^3/(16\pi^2)$, with $\beta_0=(11/3)C_A-(4/3)T_Fn_f=11-2n_f/3$. The quark term screens colour, while the gauge and ghost sector in a covariant calculation produces the net antiscreening term. Integrating for $\alpha_s=g_s^2/(4\pi)$ gives
$$
\alpha_s(\mu)=\frac{4\pi}{\beta_0\ln(\mu^2/\Lambda^2)}
$$
for a fixed active-flavour count and at scales safely larger than $\Lambda$. Match effective theories across quark thresholds. The log running slows the variation at high $\mu$, enabling perturbative predictions for suitably inclusive observables.

> [!example] Two scales in a fixed-flavour model · 🔵 Extra beyond
> For $n_f=5$ and toy $\Lambda=0.20\,\mathrm{GeV}$, the one-loop expression gives $\alpha_s(10\,\mathrm{GeV})=0.2095$ and $\alpha_s(100\,\mathrm{GeV})=0.1319$. These values demonstrate the dependence within one effective flavour count.

## From partons to hadrons

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder `16.5–17.6 and 19.3; Schwartz on QCD*

Confinement concerns the physical colour-neutral spectrum. A growing coupling tells us where a perturbation series stops being reliable. Confinement itself requires nonperturbative evidence. In a pure-gauge theory an area-law expectation for a large rectangular Wilson loop implies a linear static potential. In QCD with dynamical quarks the string between test sources can break into colour-neutral hadrons. Low-energy light quark QCD also has approximate chiral symmetry; spontaneous breaking yields light pseudoscalar mesons, with nonzero quark masses lifting their masses. Lattice gauge theory handles the nonperturbative regime numerically. An effective nuclear force acts between colour-neutral nucleons, with pion exchange relevant at longer nuclear distances.

> [!intuition] A jet preserves a short-distance direction through long-distance hadronisation
> A hard process transfers a large momentum. Gluon radiation shares it among a cascade, then colour-neutral hadrons carry it into the detector. Infrared-safe jet observables limit sensitivity to unresolved radiation. [[NP06 QCD Phenomenology and Partons]] connects this picture to measurements.


![[fig_qf11_running.png|650]]
*The fixed-flavour one-loop formula decreases as the scale rises. The low-scale region signals loss of perturbative control.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: One-loop running of the strong coupling
> Change the active flavour count and compare the strong coupling at two scales in a fixed-flavour model.
>
> ![[qf_colour_running.png|720]]
>
> **Try:** With five flavours and illustrative Λ = 0.20 GeV, compare 10 GeV and 100 GeV. The coupling falls from about 0.2095 to 0.1319.
>
> [▶ Open the tool in your browser](../Assets/interactive/qf_colour_running.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/qf_colour_running.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["SU(3) gauge fields"] --> B
  B["Colour exchange and gluon interaction"] --> C
  C["Running and confinement"] --> D["Jets and hadrons"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The gluon carries adjoint colour. Quarks screen and gauge effects yield net antiscreening for the physical flavour count. Short-distance amplitudes and long-distance hadron physics require different tools.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is $\beta_0$ for SU(3) with three active flavours?
2. What colour factor is used for the short-distance octet quark–antiquark potential?

> [!example]- Solutions
> 1. $11-2=9$.
> 2. $T_1\cdot T_2=+1/6$, which gives repulsion in this channel.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `16.5–16.7, ch. 17 and §19.3.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on QCD, jets and factorisation.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=68|Avtar, Casimir operators (group.casimir-operators), PDF p. 68]].

