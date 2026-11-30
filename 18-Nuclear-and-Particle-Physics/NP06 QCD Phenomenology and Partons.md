---
title: "NP06 QCD Phenomenology and Partons"
subject: nuclear-particle
type: chapter
chapter: 6
part: "II · Particle interactions"
depth: "Advanced NPP · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP04 Scattering Form Factors and Detectors]]","[[NP05 Hadrons Quarks and Discrete Symmetries]]","[[QF11 QCD and Colour Dynamics]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP06 QCD Phenomenology and Partons

◀ [[NP05 Hadrons Quarks and Discrete Symmetries]] · [[Nuclear and Particle Physics - Course Map]] · [[NP07 Weak Interactions Mixing and Neutrinos]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · Advanced NPP · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Hadronic annihilation ratio, deep inelastic scattering, PDFs, factorisation, jet production and QCD measurements.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Use colour and charges to estimate the hadronic annihilation ratio.
> - Extract a Bjorken variable from kinematic invariants and interpret scaling violations.

## Annihilation counts available charges

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 8; Peskin–Schroeder ch. 17*

Far from thresholds and the $Z$ pole, photon exchange dominates $e^+e^-\to f\bar f$. The cross section for each quark flavour scales as $N_c Q_f^2$ times the massless muon rate. Thus $R_{\rm had}=\sigma_{\rm had}/\sigma_{\mu\mu}=N_c\sum_{\rm open}Q_f^2[1+\alpha_s/\pi+\cdots]$ in high-energy inclusive perturbation theory. A threshold, resonance, electric–weak interference or heavy mass changes this simple expression. The leading radiative correction combines real gluon emission with virtual contributions.

> [!example] Cross a new flavour threshold · 🔵 Extra beyond
> With $u,d,s$ open, $R_{\rm LO}=3(4+1+1)/9=2$. Adding $c$ gives $10/3$. The change is set by the square of charm charge, multiplied by the same number of colours.

## Deep inelastic scattering and scaling

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 8; Peskin–Schroeder ch. 17*

Write $q=k-k'$ for the momentum transfer to a target with momentum $P$. Define $Q^2=-q^2>0$, $x_B=Q^2/(2P\cdot q)$ and $W^2=(P+q)^2=m_N^2+Q^2(1/x_B-1)$. In the parton model the struck constituent has momentum fraction $x$ and is approximately massless. Setting $(xP+q)^2\simeq0$ gives $x=x_B$ to leading order. For photon exchange, $F_2(x)=x\sum_fQ_f^2[q_f(x)+\bar q_f(x)]$ in the leading parton model. The spin-half constituent prediction is $F_2=2xF_1$ in this limit.

> [!intuition] Short exposure reveals a snapshot of a moving constituent
> The hard lepton impulse sets the resolution, while the target supplies a distribution of momenta. Changing the resolution changes which smaller splittings count as part of the target state.

> [!example] Compare an elastic peak and inelastic invariant mass · 🔵 Extra beyond
> With $Q^2=10\,\mathrm{GeV^2}$ and $x_B=0.25$, the hadronic final state has $W^2=m_N^2+30\,\mathrm{GeV^2}$ and $W\simeq5.56\,\mathrm{GeV}$. At $x_B=1$ this kinematic expression gives $W=m_N$, the elastic condition for a nucleon.

## Factorisation, splittings and jets

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 8; Peskin–Schroeder ch. 17*

For an inclusive hard collision at scale $Q$, convolve PDFs with short-distance partonic cross sections. With two incoming hadrons the schematic formula is $\sum_{ij}\int dx_1dx_2\,f_i(x_1,\mu_F)f_j(x_2,\mu_F)\hat\sigma_{ij}(x_1,x_2,Q,\mu_F,\mu_R)$. Factorisation reorganises long-distance sensitivity into process-independent PDFs for this class of observables. Their logarithmic change obeys DGLAP evolution with splitting kernels: $\partial f_i/\partial\ln\mu_F^2=(\alpha_s/2\pi)\sum_jP_{ij}\otimes f_j$ at leading order. Momentum is conserved by the complete evolution, including virtual and endpoint terms.

Quark and gluon jets are objects reconstructed from many hadrons. An observable insensitive to a soft particle or collinear splitting can be calculated perturbatively and compared with data after detector and nonperturbative corrections. Drell–Yan lepton pairs probe a quark and antiquark hard subprocess, while three-jet events in annihilation support gluon radiation. Scaling violations and inclusive jet rates independently constrain $\alpha_s$.


![[fig_np06_r.png|650]]
*Toy massless leading-order $R$ plateaus increase when a new quark flavour is accessible. Real thresholds are smoother and contain resonances.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Leptonic probes"] --> B
  B["Parton model and hard scattering"] --> C
  C["Factorisation and running"] --> D["Jets and data"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Annihilation charges reveal the number of colours. Deep inelastic structure functions probe parton momentum fractions. QCD evolution changes the parton distribution with resolution.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is the valence number sum rule for proton $u$ quarks?
2. Why use infrared-safe jet definitions?

> [!example]- Solutions
> 1. $\int_0^1(u-\bar u)dx=2$.
> 2. Unresolved soft emission or collinear splitting should leave the observable continuously unchanged.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] ch. 8.
- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `17.2–17.6.

