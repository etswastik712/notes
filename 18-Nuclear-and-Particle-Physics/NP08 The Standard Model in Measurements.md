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

◀ [[NP07 Weak Interactions Mixing and Neutrinos]] · [[Nuclear and Particle Physics - Course Map]] · [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]] ▶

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

### Read one generation entry by entry

The doublet $Q_L$ has components with $T_3=\pm1/2$, which give $Q_u=+2/3$ and $Q_d=-1/3$ from the common $Y=1/6$. In the right singlets $T_3=0$ and $Y$ is the electric charge. That keeps photon couplings to both chiralities of the same charged fermion equal. Weak charged generators $T^\pm$ connect doublet components. They do not connect right-handed singlets in the minimal electroweak interaction. The left lepton doublet gives $Q_\nu=0$ and $Q_e=-1$. The neutrino can still interact through $W$ and $Z$ because its weak isospin is nonzero.

> [!example] Use the charges to predict an interference difference · 🔵 Extra beyond
> In $e^+e^-\to\mu^+\mu^-$, photon exchange couples to both left and right muons with the same charge. A $Z$ contribution distinguishes them through $T_3-\sin^2\theta_WQ$. The observable can then depend on angle or beam polarisation. Ignoring the distinction would discard information even if a total cross section looked roughly correct.

> [!intuition] A representation table is a compact interaction guide
> One column says what an object can respond to under colour, another under weak isospin, and the third under hypercharge. Charges measured after electroweak breaking come from a specific combination of the last two. The table makes systematic predictions beyond naming the particles.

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

### Follow one measurement from energy to fitted width

Near an isolated narrow resonance of mass $M$ and total width $\Gamma$, the propagator factor is approximately $1/(s-M^2+i M\Gamma)$. Squaring gives a line shape proportional to $1/[(s-M^2)^2+M^2\Gamma^2]$. Near the peak write $s-M^2\simeq2M(\sqrt s-M)$, so the half-maximum occurs at $|\sqrt s-M|\simeq\Gamma/2$ before beam spread, radiation, interference and detector smearing. The channel normalisation contains partial widths for production and decay. In an idealised fit an unseen decay raises $\Gamma$ and changes a visible peak's height or shape even when that channel's coupling stays fixed.

> [!example] Test whether direct width extraction is plausible · 🔵 Extra beyond
> A toy intrinsic width of $50$ MeV is much narrower than a detector mass resolution of $1$ GeV. The observed peak would mainly reflect the resolution model. A finer scan or another width-sensitive observable is needed to separate them. By contrast, the total yield can be informative even when the intrinsic width is unresolved.

Counts in a bin constrain a signal only alongside a background model. For expected signal $s$ and background $b$, the model mean is $\mu=s+b$ and the Poisson likelihood for observed $n$ is $\mu^n e^{-\mu}/n!$. Several production and decay channels can be combined if their systematic uncertainties are carried as correlated quantities. Multiplying independent-looking likelihoods that share the same luminosity or modelling error would overstate how many independent checks were made.

> [!pitfall] A measured event yield is not a partial width by itself
> It mixes production, branching fraction, acceptance, detector efficiency and luminosity. Find independent channels or inputs before treating it as a coupling measurement.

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

### Guided problem · Look for a hidden channel through an observable ratio

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

A toy scalar has partial widths $\Gamma_A=1$, $\Gamma_B=3$ and no other modes. Its production and efficiencies stay fixed. Now add an invisible width $\Gamma_{\rm inv}=4$ without changing either visible partial width. Find the change in the two visible yields and the ratio $A/B$.

> [!derivation]- Worked solution
> 1. Initially $\Gamma_{\rm total}=4$ and the branches are $1/4$ and $3/4$. With the added channel, $\Gamma_{\rm total}=8$, the visible branches are $1/8$ and $3/8$ and the invisible branch is $1/2$.
> 2. With fixed production and efficiency each visible yield is halved. Their efficiency-corrected ratio stays $\Gamma_A/\Gamma_B=1/3$. A ratio among visible channels cannot identify the added width under these assumptions. An absolute normalisation or an independent width-sensitive observable can.
> 3. A coupling change could also affect production or both visible widths. Real inference uses independent channels to distinguish these possibilities. Line shapes must be modelled with interference and detector resolution when those are important.
>
> **Final check.** Branching fractions including unseen channels still sum to one. This is why invisible width can alter visible rates without changing how they divide among themselves.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] chs. 9–11.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on the Standard Model and measurements.
- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] chs. 20–21 and Higgs decay project.
- [Particle Data Group, Review of Particle Physics](https://pdg.lbl.gov/). Reference for measured parameters and reviews.

