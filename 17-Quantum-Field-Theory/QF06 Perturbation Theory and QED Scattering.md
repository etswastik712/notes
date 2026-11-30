---
title: "QF06 Perturbation Theory and QED Scattering"
subject: qft
type: chapter
chapter: 6
part: "II · QFT I"
depth: "QFT I · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF05 Quantising Spinors and Photons]]","[[NP01 Scales Relativistic Kinematics and Thresholds]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF06 Perturbation Theory and QED Scattering

◀ [[QF05 Quantising Spinors and Photons]] · [[Quantum Field Theory - Course Map]] · [[QF07 Path Integrals and Semiclassical Physics]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Dyson expansion, Wick contractions, LSZ, scattering, QED amplitudes, crossing and unitarity.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Turn an interaction into a tree-level amplitude and a cross section.
> - Describe what LSZ, crossing and the optical theorem each accomplish.

## From interactions to diagrams

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 4–5 and `7.2–7.3; Schwartz chs. 5–7 and 13*

In the interaction picture the free Hamiltonian moves operators and $H_I$ changes states. Iterating $i\dot U_I=H_IU_I$ gives an ordered integral at each order. Extending the ordered simplex to the whole integration domain produces $S=T\exp[-i\int H_I(t)dt]$. Wick's theorem rewrites time-ordered free operators as normal-ordered products plus contractions. Each contraction is a two-point propagator. With $\mathcal L_{\rm int}=-\lambda\phi^4/4!$, the four external fields attach in $4!$ ways and the identical factor in the Lagrangian cancels. Thus the connected tree for $2\to2$ has $i\mathcal M=-i\lambda$.

> [!intuition] Diagrams record a calculation
> Lines account for propagators or external states and vertices specify a coupling. Add indistinguishable paths coherently at amplitude level. A virtual momentum is an integration or transfer variable and can be off the mass shell.

LSZ states that the on-shell amplitude is recovered from the residues of the external one-particle poles of the time-ordered correlation function. In practice multiply by each inverse external propagator, take the on-shell limit and include the field-normalisation residues. A connected graph can still include external propagator factors until it is amputated. Interacting particles with no stable asymptotic state are inferred through their other observable decay or scattering channels.

## Compute an observable in QED

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 4–5 and `7.2–7.3; Schwartz chs. 5–7 and 13*

For $e^-e^+\to\mu^-\mu^+$ the $s$-channel tree is proportional to $(e^2/s)\bar v_e\gamma^\mu u_e\,\bar u_\mu\gamma_\mu v_\mu$. Summing spins turns each product into a trace. Use $\operatorname{tr}[\slashed a\gamma^\mu\slashed b\gamma^\nu]=4(a^\mu b^\nu+a^\nu b^\mu-\eta^{\mu\nu}a\cdot b)$ with neglect of both masses at high energy. Contraction and averaging over four initial spin configurations gives $\overline{|\mathcal M|^2}=2e^4(u^2+t^2)/s^2=e^4(1+\cos^2\theta)$. The centre-of-momentum two-body formula is
$$
\frac{d\sigma}{d\Omega}=\frac{|\mathbf p_f|}{|\mathbf p_i|}\frac{\overline{|\mathcal M|^2}}{64\pi^2s}.
$$
Here $t=-s(1-\cos\theta)/2$, $u=-s(1+\cos\theta)/2$ in the massless limit. Integration gives $\sigma=4\pi\alpha^2/(3s)$. For another final-state mass or near threshold keep the mass in the traces and momentum ratio.

> [!example] Compare angular bins · 🔵 Extra beyond
> At $\cos\theta=1$ the differential rate per solid angle is twice its value at $\cos\theta=0$. If $s$ is quadrupled the high-energy tree cross section falls by a factor four at fixed $\alpha$.

> [!example] A contact theory · 🔵 Extra beyond
> For distinguishable equal-mass scalars with a constant tree amplitude $|\mathcal M|=0.4$ and $s=16\,\mathrm{GeV^2}$ above threshold, $\sigma=0.16/(16\pi s)=1.99\times10^{-4}\,\mathrm{GeV^{-2}}$. Identical final scalars under full solid angle give half this value when the stated amplitude already includes the required permutations.

Crossing relates analytically continued amplitudes. Moving an outgoing particle to the incoming side reverses its momentum in the analytic variables and changes it to the corresponding antiparticle. Compton scattering needs the two fermion-line orderings; their Ward-identity cancellations occur only in the sum. The optical theorem follows from $S^\dagger S=I$ using $S=I+iT$: $2\,\mathrm{Im}\,T_{ii}=\sum_f|T_{fi}|^2$ with the appropriate integrals. Its forward imaginary part checks physical intermediate states.


![[fig_qf06_qed.png|650]]
*At high energy the unpolarised tree-level angular factor for pair annihilation is $1+\cos^2\theta$.*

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
  A["Interaction Hamiltonian"] --> B
  B["Wick contractions"] --> C
  C["Amputated amplitudes"] --> D["Flux and phase space"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Correlators generate amplitudes once external poles are isolated and their leg factors removed. Observable rates then require flux, phase space and spin sums.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. A tree diagram for pair annihilation has two QED vertices. How does $|\mathcal M|^2$ scale in $e$?
2. Why include a factorial for identical final particles when integrating all labelled momenta?

> [!example]- Solutions
> 1. As $e^4$.
> 2. Their permutations describe the same event, which would otherwise be counted multiple times.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] chs. 4–5 and `7.2–7.3.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] chs. 5–7 and 13.

