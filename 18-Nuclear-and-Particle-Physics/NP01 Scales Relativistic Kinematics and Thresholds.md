---
title: "NP01 Scales Relativistic Kinematics and Thresholds"
subject: nuclear-particle
type: chapter
chapter: 1
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG entry"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[ED11 Relativistic Electrodynamics]]","[[QM01 From Waves to Probabilities]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP01 Scales Relativistic Kinematics and Thresholds

[[Nuclear and Particle Physics - Course Map]] · [[NP02 Nuclear Binding and Nuclear Models]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG entry

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Energy–length scales, four-momentum, invariant mass, two-body decay and fixed-target thresholds.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Match a probe's momentum transfer to the scale it can resolve.
> - Use $s$ to calculate thresholds in any inertial frame.
> - Predict decay-product momenta and reconstruct a parent mass.

## Choose a description by the scale of the experiment

<span class="scope-extra-book">extra · book</span> *Griffiths `3.1–3.5; Krane ch. 2; Avtar group.lorentz-group*

A nucleus has a size of order a few femtometres. Slow enough probes see its total charge and mass. A larger momentum transfer can resolve a charge distribution or individual nucleons. At still shorter distances, nucleon scattering reveals quark and gluon structure. What looks pointlike depends on the experiment's spatial resolution. A rough spatial scale is $\hbar/q$ for spatial momentum transfer $q$. Each Fourier component responds to a different spatial scale, as in [[Fourier Transform]].

> [!intuition] Take a photograph with different resolutions
> A blurred portrait gives the location and outline of a head. A sharper image reveals features. Higher momentum transfer plays the role of shorter wavelength in the image. The probability of getting decisive data still depends on the interaction and detector.

Use $c=\hbar=1$ in relativistic calculations. Thus energy, mass and momentum share units. When restoring distances $\hbar c\simeq197.33\,\mathrm{MeV\,fm}$. For instance, $q=200\,\mathrm{MeV}$ corresponds to $\hbar c/q=0.987\,\mathrm{fm}$, and $q=2\,\mathrm{GeV}$ to $0.0987\,\mathrm{fm}$. Use the spatial momentum transfer in an appropriate frame for that heuristic. In relativistic analyses the invariant $Q^2=-q^\mu q_\mu$ often characterises a spacelike probe.

## Keep four-momentum through the whole calculation

<span class="scope-extra-book">extra · book</span> *Griffiths `3.1–3.5; Krane ch. 2; Avtar group.lorentz-group*

Use $p^\mu=(E,\mathbf p)$ and $\eta=(+---)$, so $p^2=m^2$ for one on-shell particle. The observer's three-momentum and energy change under boosts in [[ED11 Relativistic Electrodynamics]]. The [[Invariant Mass]] of a collection is $M_{\rm inv}^2=(\sum_i p_i)^2$. It is the squared total energy in the centre-of-momentum frame when that frame exists. For two photons, $p_i^2=0$ and $\mathbf p_1\cdot\mathbf p_2=E_1E_2\cos\theta$, giving
$$
M_{\gamma\gamma}^2=2E_1E_2(1-\cos\theta).
$$

> [!example] Reconstruct a two-photon parent · 🔵 Extra beyond
> Two $70\,\mathrm{MeV}$ photons at an opening angle of $150^\circ$ give $M_{\gamma\gamma}=135.23\,\mathrm{MeV}$. The value comes from both energies and their angle. A reconstructed peak in many events helps identify a parent while background can populate the same region.

For a two-body decay $M\to m_1+m_2$ in its rest frame, $p_2=P-p_1$ gives $m_2^2=M^2+m_1^2-2ME_1$. Then
$$
E_1=\frac{M^2+m_1^2-m_2^2}{2M},\qquad
|\mathbf p_1|=|\mathbf p_2|=
\frac{\sqrt{[M^2-(m_1+m_2)^2][M^2-(m_1-m_2)^2]}}{2M}.
$$
Real momenta and positive outgoing energies require $M\ge m_1+m_2$. The result determines whether phase space exists. Matrix elements and selection rules determine whether there is a nonzero rate.

## Why colliders use opposing beams

<span class="scope-extra-book">extra · book</span> *Griffiths `3.1–3.5; Krane ch. 2; Avtar group.lorentz-group*

For projectile $a$ and target $b$ at rest, $s=(p_a+p_b)^2=m_a^2+m_b^2+2m_bE_a$. At threshold the outgoing particles have no relative motion in their own centre-of-momentum frame, so $s_{\rm th}=(\sum_f m_f)^2$ for the stated final state. Any conserved charge can force additional products into that sum. Solving for the lab kinetic energy gives
$$
K_{a,\rm th}=\frac{(\sum_f m_f)^2-(m_a+m_b)^2}{2m_b}.
$$
Equal-mass beams with equal opposing momenta have $s=(2E_{\rm beam})^2$. A fixed target still requires the outgoing system to carry the lab momentum, leaving less energy for the creation of rest mass.

![[fig_np01_threshold.png|680]]
*For equal-mass beams, centre-of-momentum energy increases linearly with collider beam energy and only as the square root of the beam energy at high energy in a fixed-target experiment.*

> [!example] A fixed-target pion threshold · 🔵 Extra beyond
> For $p+p\to p+p+\pi^0$, take rounded masses $m_p=938.27$ and $m_{\pi}=134.98$ MeV. Then $K_{\rm lab}=2m_\pi+m_\pi^2/(2m_p)=279.67\,\mathrm{MeV}$. An equal-beam collider needs each beam proton to have $K=67.49\,\mathrm{MeV}$. Actual yield tends to vanish at exact threshold as available phase space closes.

> [!pitfall] State the energy before comparing experiments
> A lab beam energy can mean total or kinetic energy. An accelerator announcement frequently gives centre-of-momentum energy. $s$ is the square of this energy. Keep all three quantities labelled.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Fixed-target and collider thresholds
> Compare how much of the lab kinetic energy goes into the invariant mass of the final state.
>
> ![[np_threshold.png|720]]
>
> **Try:** For a rest-mass addition of 134.98 MeV, the fixed target needs about 279.67 MeV while equal opposing beams each need 67.49 MeV.
>
> [▶ Open the tool in your browser](../Assets/interactive/np_threshold.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/np_threshold.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Momentum transfer"] --> B["Resolution"]
  C["Four-momentum"] --> D["Invariant mass"]
  D --> E["Decay and thresholds"]
  E --> F["Cross sections and rates"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Resolution improves with momentum transfer. Add four-momenta before squaring. At threshold, the products' centre-of-momentum energy is their rest-mass sum. Phase space restricts rates but cannot fix them alone.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find the invariant mass of two head-on $30\,\mathrm{MeV}$ photons. Repeat for parallel photons.
2. For a parent of mass $10$ decaying to masses $3$ and $4$, find both rest-frame energies and the momentum.
3. Show the high-energy scaling of fixed-target $\sqrt{s}$.

> [!example]- Solutions
> 1. Head-on gives $60\,\mathrm{MeV}$. Parallel gives zero and has no massive centre-of-momentum frame.
> 2. $E_1=4.65$, $E_2=5.35$ and $|\mathbf p|=\sqrt{4.65^2-3^2}\simeq3.55$ in the same energy units.
> 3. For $E_a\gg (m_a^2+m_b^2)/(2m_b)$, $\sqrt{s}\simeq\sqrt{2m_bE_a}$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths, Introduction to Elementary Particles]], ch. 3, printed pp. 89–113.
- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]], ch. 2, nuclear units and scales.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=50|Avtar, The Lorentz group (group.lorentz-group), PDF p. 50]].

