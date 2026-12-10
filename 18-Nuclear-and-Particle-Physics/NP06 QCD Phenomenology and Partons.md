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

> [!intuition] Starting point
> - A lepton delivers a measured four-momentum to a nucleon.
> - The short-distance collision can be computed more simply on a quark, while a distribution records the fractions of the nucleon's longitudinal momentum carried by quarks and gluons.
> - Experiments infer distributions from many collisions at known resolution.

> [!key] After this chapter you can
> - Use colour and charges to estimate the hadronic annihilation ratio.
> - Extract a Bjorken variable from kinematic invariants and interpret scaling violations.

> [!definition] Definition · Parton distribution and Bjorken variable
> A PDF describes the longitudinal fraction carried by a specified parton at a specified factorisation scale. The lepton kinematics define $x_B=Q^2/(2P\cdot q)$ independently of a PDF fit.

> [!model] Model · Resolved, nearly collinear partons
> Use a hard scale large compared with hadronic scales, and treat masses and transverse momenta as small where the leading parton approximation is invoked.

## Annihilation counts available charges

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 8; Peskin–Schroeder ch. 17*

- Far from thresholds and the $Z$ pole, photon exchange dominates $e^+e^-\to f\bar f$. The cross section for each quark flavour scales as $N_c Q_f^2$ times the massless muon rate.
- Thus $R_{\rm had}=\sigma_{\rm had}/\sigma_{\mu\mu}=N_c\sum_{\rm open}Q_f^2[1+\alpha_s/\pi+\cdots]$ in high-energy inclusive perturbation theory.
- A threshold, resonance, electric–weak interference or heavy mass changes this simple expression. The leading radiative correction combines real gluon emission with virtual contributions.

> [!example] Cross a new flavour threshold · 🔵 Extra beyond
> With $u,d,s$ open,
>
> $$
> \begin{aligned}
> R_{\rm LO}&=3(4+1+1)/9\\
> &=2
> \end{aligned}.
> $$
>
> Adding $c$ gives $10/3$.
>
> The change is set by the square of charm charge, multiplied by the same number of colours.

### Separate the plateau estimate from threshold data

Well below the $Z$ and sufficiently far above masses, divide by the measured or calculated muon-pair process at the same $s$.

The common photon propagator and incoming electromagnetic coupling cancel in the leading ratio. For a quark flavour $f$ the photon amplitude picks up one factor $Q_f$ relative to a unit-charge final lepton.

Orthogonal final colours are summed as probabilities. With $\sigma_\mu$ the leading massless muon-pair cross section,
$$
\begin{aligned}
\sigma_{f,c}&=|Q_f|^2\sigma_\mu\quad\text{for one colour }c,\\
\sigma_{\rm had}^{(0)}&=\sum_{f\ \mathrm{open}}\sum_{c=1}^{N_c}\sigma_{f,c}
=\sigma_\mu\,N_c\sum_{f\ \mathrm{open}}Q_f^2,\\
R_0&=\sigma_{\rm had}^{(0)}/\sigma_\mu=N_c\sum_f Q_f^2 .
\end{aligned}
$$
Squaring a sum of colour amplitudes would count interference between distinguishable final states. This provides a clean leading test of the colour multiplier, while the first QCD correction is the same inclusive relative correction of order $\alpha_s/\pi$ for massless flavours.

> [!example] Put the ratios on the same scale · 🔵 Extra beyond
> - With $u,d,s,c,b$ treated as massless,
>
>   $$
>   \begin{aligned}
>   R_0&=3(4+1+1+4+1)/9\\
>   &=11/3
>   \end{aligned}.
>   $$
> - At illustrative $\alpha_s=0.18$, its leading radiative factor is $1.0573$, giving $R\simeq3.88$. A broad averaged high-energy bin can support this comparison.
> - A bin centred on a narrow quarkonium resonance or close to threshold is a different measurement.

## Deep inelastic scattering and scaling

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 8; Peskin–Schroeder ch. 17*

- Write $q=k-k'$ for the momentum transfer to a target with momentum $P$. Define $Q^2=-q^2>0$, $x_B=Q^2/(2P\cdot q)$ and $W^2=(P+q)^2=m_N^2+Q^2(1/x_B-1)$.
- In the parton model the struck constituent has momentum fraction $x$ and is approximately massless. Setting $(xP+q)^2\simeq0$ gives $x=x_B$ to leading order.
- For photon exchange, $F_2(x)=x\sum_fQ_f^2[q_f(x)+\bar q_f(x)]$ in the leading parton model. The spin-half constituent prediction is $F_2=2xF_1$ in this limit.

> [!intuition] Short exposure reveals a snapshot of a moving constituent
> The hard lepton impulse sets the resolution, while the target supplies a distribution of momenta. Changing the resolution changes which smaller splittings count as part of the target state.

> [!example] Compare an elastic peak and inelastic invariant mass · 🔵 Extra beyond
> With $Q^2=10\,\mathrm{GeV^2}$ and $x_B=0.25$, the hadronic final state has $W^2=m_N^2+30\,\mathrm{GeV^2}$ and $W\simeq5.56\,\mathrm{GeV}$. At $x_B=1$ this kinematic expression gives $W=m_N$, the elastic condition for a nucleon.

### Reconstruct the independent invariants from lab measurements

- For a target initially at rest with mass $M$, write incoming and outgoing lepton energies $E,E'$ and scattering angle $\theta$.
- For a highly relativistic lepton $k\cdot k'=EE'(1-\cos\theta)$, so $Q^2=4EE'\sin^2(\theta/2)$. The energy transfer is $\nu=E-E'$, and $P\cdot q=M\nu$.
- Hence $x_B=Q^2/(2M\nu)$. The same detector observables fix the final hadronic mass $W$. An inelastic independent-parton interpretation typically uses both $Q^2$ and $W$ large enough to avoid a low-energy resonance.

> [!example] Calculate the kinematic region before using PDFs · 🔵 Extra beyond
> - Use $E=20$ GeV, $E'=10$ GeV, $\theta=10^\circ$ and $M=0.938$ GeV. Then $Q^2\simeq6.08\,\mathrm{GeV^2}$ and $x_B\simeq0.324$.
> - Substitution gives $W^2\simeq13.56\,\mathrm{GeV^2}$, or $W\simeq3.68$ GeV. This is an illustration of DIS kinematics, with perturbative precision depending on the observable and choices of cuts.

- The momentum sum rule is $\sum_i\int_0^1dx\,x f_i(x,\mu)=1$. The valence distributions use unweighted differences $q-\bar q$ and integrate to the conserved number of those valence quarks.
- Gluons can carry a substantial share of momentum without carrying the valence flavour count. Comparing an evolving momentum sum with a conserved valence number tests which moment of the distribution is controlled by which symmetry.

## Factorisation, splittings and jets

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 8; Peskin–Schroeder ch. 17*

- For an inclusive hard collision at scale $Q$, convolve PDFs with short-distance partonic cross sections.
- With two incoming hadrons the schematic formula is $\sum_{ij}\int dx_1dx_2\,f_i(x_1,\mu_F)f_j(x_2,\mu_F)\hat\sigma_{ij}(x_1,x_2,Q,\mu_F,\mu_R)$.
- Factorisation reorganises long-distance sensitivity into process-independent PDFs for this class of observables.
- Their logarithmic change obeys DGLAP evolution with splitting kernels: $\partial f_i/\partial\ln\mu_F^2=(\alpha_s/2\pi)\sum_jP_{ij}\otimes f_j$ at leading order.
- Momentum is conserved by the complete evolution, including virtual and endpoint terms.

- Quark and gluon jets are objects reconstructed from many hadrons.
- An observable insensitive to a soft particle or collinear splitting can be calculated perturbatively and compared with data after detector and nonperturbative corrections.
- Drell–Yan lepton pairs probe a quark and antiquark hard subprocess, while three-jet events in annihilation support gluon radiation.
- Scaling violations and inclusive jet rates independently constrain $\alpha_s$.


![[fig_np06_r.png|650]]
*Toy massless leading-order $R$ plateaus increase when a new quark flavour is accessible. Real thresholds are smoother and contain resonances.*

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

> [!pitfall] A PDF is defined together with its scale and scheme
> - Replacing a fit at one scale by a different fit without evolving or matching it can double-count radiation. The hard coefficient and the distributions share the factorisation convention.
> - Their combined prediction has reduced dependence on the arbitrary scale at higher perturbative order.

> [!connection] Which QFT simplification was used?
> [[QF06 Perturbation Theory and QED Scattering]] gives the underlying annihilation rate. [[QF11 QCD and Colour Dynamics]] fixes the scale dependence of the coupling. [[QF14 Radiative and Collider Calculations]] shows how an endpoint subtraction turns a singular real splitting factor into a useful contribution to an inclusive calculation.

### Derive the convolution in parton evolution with a number-conservation test

<span class="scope-extra-book">extra · book</span> *Leading collinear evolution in a flavour non-singlet channel*

> [!proposition] Proposition · Valence number in leading parton evolution
> With the leading non-singlet splitting kernel and its virtual subtraction, changes in resolution preserve the integrated valence number while redistributing momentum.

> [!intuition] Which part needs data?
> - A splitting law says how an existing distribution changes when the probe resolves more radiation. It still needs the distribution at one starting scale.
> - A histogram of hadrons from a single collision cannot supply a proton PDF by identifying each hadron with a parent parton.

> [!derivation]+ Derivation · Valence number in leading parton evolution
>
> **1. Transform daughter and parent momentum fractions.**
>
> Suppose a parent quark carries fraction $y$ of the proton's longitudinal momentum. After it emits a gluon the daughter quark retains fraction $z$ of the parent's momentum. The fraction seen by the next probe is $x=yz$.
>
> If $q(y)dy$ counts parent quarks in a small interval and $P(z)dz$ is the real splitting weight, the gain at $x$ contains
> $$
> \int_0^1dy\,q(y)\int_0^1dz\,P(z)\delta(x-yz)
> =\int_x^1\frac{dy}{y}q(y)P(x/y).
> $$
>
> **2. Relate the convolution to a resolution change.**
>
> - The $1/y$ converts a daughter interval into a proton fraction interval. The lower bound arises because a parent with $y<x$ cannot supply a daughter at $x$.
> - A nearly collinear emission has measure $dk_\perp^2/k_\perp^2$. Extending the resolution from $Q^2$ to $Q^2+dQ^2$ adds a logarithmic slice $d\ln Q^2$.
> - This explains why the convolution gives a derivative with respect to $\ln Q^2$, multiplied by $\alpha_s/(2\pi)$ at leading order.
>
> **3. Include the virtual term and integrate the kernel.**
>
> - Real emissions alone overcount. Track a valence difference $q_v=q-\bar q$ so gluon production of pairs cannot change the total count.
> - One possible notation for the full lowest-order non-singlet kernel is $P(z)=C_F[(1+z^2)/(1-z)]_+$, with the plus applied to the *whole* fraction.
> - Its definition is
>
>   $$
>   \int P f=C_F\int (1+z^2)[f(z)-f(1)]/(1-z)\,dz.
>   $$
> - The subtraction is the unresolved and virtual contribution. Integrate the evolution equation over all $x$. Interchanging the integrals and putting $x=yz$ leaves $(\int q_v dy)(\int P dz)=0$.
> - Thus the number sum rule is preserved.
>
> **4. Test the momentum moment separately.**
>
> - Repeat with weight $x$. Now
>
>   $$
>   \begin{aligned}
>   \int zP(z)dz&=-C_F\int(1+z^2)dz\\
>   &=-4C_F/3
>   \end{aligned}.
>   $$
>
>   The quark can lose momentum as the resolution rises.
> - Gluons carry the complementary momentum in the full coupled system.

> [!derivation] Derivation
> The leading splitting numerator is the spin-summed QCD emission kernel used in [[QF14 Radiative and Collider Calculations]]. An all-orders factorisation proof and a global PDF fit are outside this derivation.

## Connect parton fractions to a measured hadron-collider final state

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §17.4*

For a leading-order lepton pair produced with negligible transverse momentum in a symmetric hadron collider, approximate incoming parton momenta by fractions $x_1,x_2$ of beam momenta. Their invariant is $\hat s=x_1x_2 s$.

A pair of mass $M$ then satisfies $x_1x_2=M^2/s$. Its rapidity $y=\tfrac12\ln[(E+p_z)/(E-p_z)]$ gives $x_1/x_2=e^{2y}$, because the plus and minus light-cone components are proportional to $x_1$ and $x_2$. Solve
$$
x_{1,2}=\frac{M}{\sqrt s}\,e^{\pm y}.
$$
- This formula selects which momentum fractions an observed bin tests. In an event with hard additional radiation, the pair no longer carries the entire partonic invariant.
- Then the relation changes and the prediction must include the additional phase space.

> [!example] The same mass can probe unequal momentum fractions · 🔵 Extra beyond
> - For $M=100$ GeV and $\sqrt s=10\,000$ GeV, at central rapidity the leading estimate is
>
>   $$
>   \begin{aligned}
>   x_1&=x_2\\
>   &=0.01
>   \end{aligned}.
>   $$
> - At $y=2$, it becomes about $0.0739$ and $0.00135$. The invariant $x_1x_2$ stays $10^{-4}$. Binning in rapidity therefore changes which parts of the PDFs matter without changing the pair mass.

> [!intuition] A forward pair inherits a mismatch between the beams' partons
> The beams carry equal hadron energies, but their participating constituents rarely carry equal fractions. Raising one fraction while lowering the other can shift the pair along the beam at fixed invariant mass.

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

> [!solution]- Solutions
> 1. $\int_0^1(u-\bar u)dx=2$.
> 2. Unresolved soft emission or collinear splitting should leave the observable continuously unchanged.

### Guided problem · Check an $x_B$ assignment against the final-state mass

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A table lists two events with $Q^2=4\,\mathrm{GeV^2}$. The first has $x_B=1$, the second $x_B=0.2$. With nucleon mass near $0.94$ GeV, find the permitted invariant masses and decide which event could be elastic.

> [!solution]- Worked solution
> 1. Use $W^2=M^2+Q^2(1/x_B-1)$. The first event gives $W=M$. It can correspond to elastic scattering on the stated target, subject to detector smearing and selection.
> 2. The second has $1/x_B-1=4$, so $W^2=0.94^2+16\simeq16.88\,\mathrm{GeV^2}$ and $W\simeq4.11$ GeV. Multiple hadrons can share the final energy. An elastic form-factor prediction alone is incomplete in this kinematic region.
> 3. Both points have the same nominal spacelike resolution $Q^2$. The difference comes from energy transfer and available hadronic invariant mass. Classify the regime using both variables instead of treating every high-$Q^2$ event as deep inelastic.
>
> **Final check.** The algebra recovers $W=M$ exactly on the $x_B=1$ curve for this definition of Bjorken $x$.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. At high enough energy for light $u,d,s$ quarks but below charm production, predict the leading hadron-to-muon ratio away from resonances.
2. A quark carrying $y=0.48$ emits a gluon and retains $z=0.75$ of its momentum. What part of the proton is seen by the daughter and the gluon?
3. Why does the valence sum rule survive gluon splitting $g\to q\bar q$ while the gluon momentum fraction changes?

> [!derivation]- Reasoning and checks
> 1. The charges squared sum to $4/9+1/9+1/9=2/3$. Multiply by three colours to obtain $R=2$. Mass thresholds, resonant production and radiative corrections affect a measurement.
> 2. Multiply fractions: $x_q=0.36$, $x_g=0.12$. They add to the parent's $0.48$. Merely adding or subtracting $y,z$ would mix two different reference momenta.
> 3. Each created pair adds one to $q$ and one to $\bar q$ and cancels in their difference. The pair shares positive momentum formerly carried by the parent gluon, so the individual species momentum fractions can evolve. Their sum over all species remains one.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] ch. 8.
- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§17.2–17.6.

