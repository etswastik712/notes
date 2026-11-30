---
title: "NP08 The Standard Model in Measurements"
subject: nuclear-particle
type: chapter
chapter: 8
part: "II · Particle interactions"
depth: "Advanced NPP · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP06 QCD Phenomenology and Partons]]","[[NP07 Weak Interactions Mixing and Neutrinos]]","[[QF12 Electroweak Theory Symmetry Breaking and Anomalies]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP08 The Standard Model in Measurements

◀ [[NP07 Weak Interactions Mixing and Neutrinos]] · [[Nuclear and Particle Physics - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · Advanced NPP · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Standard Model fermions and gauge charges, Higgs production and decay, conservation laws and precision evidence.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Read the gauge charges of one generation and infer allowed vertices.
> - Connect electroweak parameters and Higgs properties to observable rates.

## Read the representation labels as a table of couplings

<span class="scope-extra-book">extra · book</span> *Griffiths chs. 9–11; Martin & Shaw; Peskin–Schroeder chs. 20–21*

Use $SU(3)_c\times SU(2)_L\times U(1)_Y$ and $Q=T_3+Y$. For one generation write $Q_L:(3,2,1/6)$, $u_R:(3,1,2/3)$, $d_R:(3,1,-1/3)$, $L_L:(1,2,-1/2)$ and $e_R:(1,1,-1)$. Here the first two entries give representation dimensions and the last gives hypercharge. The Higgs is $(1,2,1/2)$. Gauge interactions act on the indicated charges. Three generations repeat the representations, with different Yukawa parameters. The minimal renormalisable field content has no neutrino mass term giving the observed splittings, so oscillations motivate additional ingredients in the neutrino sector.

> [!example] Infer a selection rule · 🔵 Extra beyond
> An electron has no colour charge, so it has no direct electron–gluon vertex. An electron–positron collider still produces hadronic jets because $\gamma^*$ or $Z$ couples to quarks, and those quarks radiate gluons.

The gluon, photon, and $W/Z$ interactions play very different roles at low energy. The photon couples to electric charge, charged weak currents change members of weak doublets, and neutral currents see both $T_3$ and $Q$. The Higgs coupling to a Dirac fermion is proportional to its mass at tree level. Gauge boson masses and their Higgs couplings likewise derive from the scalar kinetic term. Gauge anomaly cancellation is a quantum consistency condition, checked in [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]].

## Connect couplings to reproducible observables

<span class="scope-extra-book">extra · book</span> *Griffiths chs. 9–11; Martin & Shaw; Peskin–Schroeder chs. 20–21*

If a state is narrow and isolated, a production rate times its branching fraction approximates the rate in a particular final channel after accounting for detector acceptance. In a proton collider the short process is convolved with parton densities as in [[NP06 QCD Phenomenology and Partons]]. The Higgs can be produced by gluon fusion through quark loops, vector-boson fusion, or associated production. A pair of photons can reconstruct a Higgs mass peak even though a neutral Higgs has no tree-level photon-pair coupling. The loop-induced channel and cleaner reconstruction make it informative despite its small branching fraction.

> [!intuition] Compare several channels for the same parent
> One reconstructed bump gives a mass scale. Several channels with correlated strengths and angular distributions can test spin, couplings and production mechanisms. Invisible products can contribute to missing transverse momentum or total widths.

> [!example] Yield in a narrow-resonance toy model · 🔵 Extra beyond
> With a cross section $10\,\mathrm{pb}$, branch $0.002$, efficiency $0.40$ and luminosity $100\,\mathrm{fb^{-1}}=10^5\,\mathrm{pb^{-1}}$, expected signal is $10\times0.002\times0.40\times10^5=800$ events before backgrounds.

Tree-level electroweak relations give useful first checks, and precision tests require radiative corrections. Low-energy muon decay fixes a combination related to $v$, the $Z$ line shape constrains its total and partial widths, and weak asymmetries probe chiral couplings. Compare scale and scheme whenever combining fitted parameters. QCD, electroweak loops and detector uncertainties affect different parts of the inference.


![[fig_np08_peak.png|650]]
*A narrow resonance adds a localised excess on top of a smooth continuum in a mass distribution.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Gauge representations"] --> B
  B["Allowed couplings"] --> C
  C["Production and decay"] --> D["Detector signatures"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The Standard Model predicts correlated signatures from gauge charges, symmetry breaking and flavour mixing. Measurements infer parameters from rates and distributions with backgrounds and uncertainties.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find the charge of the lower component of a lepton doublet with $Y=-1/2$.
2. Why can $e^+e^-\to Z\to\nu\bar\nu$ be inferred from the visible $Z$ line shape?

> [!example]- Solutions
> 1. $T_3=-1/2$ gives $Q=-1$.
> 2. The invisible channel contributes to total width even when its products leave the detector unseen.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] chs. 9–11.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on the Standard Model and measurements.
- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] chs. 20–21 and Higgs decay project.
- [Particle Data Group, Review of Particle Physics](https://pdg.lbl.gov/). Reference for measured parameters and reviews.

