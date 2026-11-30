---
title: "QF09 Running Couplings and Effective Actions"
subject: qft
type: chapter
chapter: 9
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF08 Loop Corrections and Renormalisation]]","[[QF07 Path Integrals and Semiclassical Physics]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF09 Running Couplings and Effective Actions

◀ [[QF08 Loop Corrections and Renormalisation]] · [[Quantum Field Theory - Course Map]] · [[QF10 Yang–Mills Fields and Gauge Fixing]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** RG equations, operator dimensions, critical exponents, Wilson coefficients, OPE and the effective action.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Solve a one-loop flow and interpret fixed points.
> - Match a heavy mediator to a local operator.
> - Distinguish the connected generator, 1PI effective action and Wilsonian action.

## Bare parameters give a scale equation

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11–13, 18; Schwartz on RG and EFT*

A physical quantity cannot depend on an arbitrary renormalisation scale $\mu$ once its parameters are converted consistently. For renormalised $n$-point functions this produces a Callan–Symanzik equation of the form $(\mu\partial_\mu+\beta_i\partial_{g_i}+n\gamma_\phi)G^{(n)}=0$, with additional mass-running terms if present and $\gamma_\phi$ defined by the field normalisation. The one-loop single-real-scalar result for $\lambda\phi^4/4!$ is $\beta_\lambda=3\lambda^2/(16\pi^2)$ in four dimensions, from the three bubble channels in [[QF08 Loop Corrections and Renormalisation]]. Integrating $d\lambda/\lambda^2=3d\ln\mu/(16\pi^2)$ gives
$$
\lambda(\mu)=\frac{\lambda(\mu_0)}{1-[3\lambda(\mu_0)/(16\pi^2)]\ln(\mu/\mu_0)} .
$$
Near the would-be pole the truncated perturbative expression loses reliability.

> [!example] Follow a weak coupling · 🔵 Extra beyond
> At $\lambda(\mu_0)=0.5$ and $\mu=2\mu_0$ the one-loop expression gives $\lambda\simeq0.5033$. A doubling of scale need not change a weakly coupled prediction much.

## Coarse-graining and critical behaviour

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11–13, 18; Schwartz on RG and EFT*

In a Wilsonian description integrate out short waves and express the remaining action in fields rescaled to a common cutoff. Near a fixed point, linearising this map gives scaling directions. An operator of dimension $\Delta$ at the fixed point has coupling exponent $y=d-\Delta$. A relevant perturbation grows on moving to larger length; an irrelevant one shrinks. A dimensionless coupling with $y=0$ needs higher-order analysis. An interacting fixed point can change $\Delta$ by an anomalous dimension.

In $d=4-\epsilon$, the scalar one-loop flow adds $-\epsilon\lambda$. Its nontrivial Wilson–Fisher root is $\lambda_*=16\pi^2\epsilon/3$. If a temperature-like scaling field has exponent $y_t$, rescale until $b^{y_t}|t|\sim1$. Since $\xi(t)=b\,\xi(b^{y_t}t)$, the correlation-length exponent is $\nu=1/y_t$. This accounts for universality across microscopic systems with the same long-distance fixed point. The nonlinear sigma model describes constrained angular degrees of freedom when a radial mode is heavy, and its coupling also admits an RG analysis.

> [!intuition] Lower resolution keeps the parameters you can still measure
> A microscope with a coarser setting cannot determine every microscopic detail. Some changes in the microscopic model survive coarse-graining and affect large structures. Others only affect small corrections.

## Matching, local operators and the 1PI action

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11–13, 18; Schwartz on RG and EFT*

With a heavy scalar $X$ linearly coupled to a slowly varying source $J$, the classical Lagrangian after integration by parts is $-\tfrac12X(\Box+M^2)X+gXJ$. Substitute its field equation $X=g(\Box+M^2)^{-1}J$ to get $g^2J(\Box+M^2)^{-1}J/2$. Expand the inverse in $\Box/M^2$. The first local term is $g^2J^2/(2M^2)$, followed by derivative corrections. Matching fixes coefficients at a scale of order $M$. Running them to the experiment scale resums logs and operators with the same allowed quantum numbers can mix.

> [!example] How big is the next correction? · 🔵 Extra beyond
> With $|p^2|=0.01M^2$, a single propagator expansion has a next term one percent of the leading term before any symmetry or coefficient suppression.

The operator product expansion writes a short-distance product as $\mathcal O_A(x)\mathcal O_B(0)\sim\sum_i C_i(x,\mu)\mathcal O_i(0,\mu)$. It separates scale-dependent coefficients from matrix elements, as in moments of deep inelastic scattering. The 1PI effective action is instead the Legendre transform of the connected generator, with mean field $\phi_{\rm cl}=\delta W/\delta J$ in a consistent source convention. Its derivatives generate 1PI vertices. For a constant background it gives an effective potential, and stationary points describe vacua. A Wilsonian action is defined using a momentum cutoff on the fields retained. These objects answer different questions and agree on observables when used consistently.


![[fig_qf09_flow.png|650]]
*Linearised RG flows near a fixed point show relevant and irrelevant deviations under coarse-graining.*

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
  A["Regulated theory"] --> B
  B["Change of scale"] --> C
  C["Running couplings"] --> D["Effective predictions"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Renormalisation-scale dependence compensates explicit logarithms. Integrating out heavy modes produces a hierarchy of local operators. Fixed points organise critical behaviour.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is the canonical mass dimension of $\phi^6$ in four free spacetime dimensions?
2. In the scalar example, what happens at $\lambda=0$?

> [!example]- Solutions
> 1. Six. Its coefficient has dimension $-2$.
> 2. The one-loop beta function vanishes; this is the Gaussian fixed point.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] `11.1–11.6, 12.1–12.5, 13.1–13.3, 18.1–18.5.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on RG and effective field theory.

