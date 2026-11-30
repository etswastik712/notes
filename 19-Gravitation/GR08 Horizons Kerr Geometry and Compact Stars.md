---
title: "GR08 Horizons Kerr Geometry and Compact Stars"
subject: gravitation
type: chapter
chapter: 8
part: "III · GR II"
depth: "GR II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR05 Schwarzschild Geometry and Classical Tests]]","[[GR04 Einstein Equation and the Newtonian Limit]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR08 Horizons Kerr Geometry and Compact Stars

◀ [[GR07 Linearised Gravity and Gravitational Waves]] · [[Gravitation - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Causal and Penrose diagrams, horizon geometry, Kerr and charged solutions, TOV structure and black-hole thermodynamics.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Distinguish causal horizons, ergoregions and stellar surfaces.
> - Compare mechanical equilibrium in stars with the thermodynamics of stationary horizons.

## Causal diagrams and rotating black holes

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7; Tong on black holes*

An event horizon bounds the region that cannot send signals to future null infinity in an asymptotically flat spacetime. A conformal diagram rescales the metric by a positive factor away from its boundary so that null directions are preserved while infinity is drawn at finite coordinate location. For maximally extended Schwarzschild, the diagram has two exterior regions, a future interior and a past interior. A black hole formed by collapse occupies a different global diagram: draw the matter surface and follow light rays to identify the future horizon. The static chart alone cannot settle that global question.

In geometrised units the Kerr spin parameter is $a=J/M$. Define $\Delta=r^2-2Mr+a^2$ in Boyer–Lindquist coordinates. For $|a|\le M$ its roots are $r_\pm=M\pm\sqrt{M^2-a^2}$, with $r_+$ the outer horizon. The outer static limit is $r_{\rm st}=M+\sqrt{M^2-a^2\cos^2\theta}$. The ergoregion between these surfaces allows negative energy relative to infinity for some trajectories. Frame dragging makes all future timelike observers co-rotate there. The Penrose process exploits energy and angular-momentum accounting in this region. Charged non-rotating Reissner–Nordström instead has $f=1-2M/r+Q^2/r^2$ with its own outer and inner roots. Neither inner horizon should be assumed stable under perturbations.

At extremality the two roots merge and surface gravity vanishes in these stationary families. The electrovacuum uniqueness results relate an isolated, stationary, asymptotically flat black hole to the exterior parameters of mass, angular momentum and charge under regularity assumptions. This is the content of the familiar no-hair statement in that setting. Weak cosmic censorship concerns whether collapse exposes singular behaviour to distant observers. Strong cosmic censorship concerns whether generic initial data allow a unique maximal evolution, particularly near inner Cauchy horizons. Both are conjectural in general across classes of solutions.

> [!example] A Kerr scale comparison · 🔵 Extra beyond
> At $a=0.8M$, $r_+=1.6M$. At the equator the outer static limit is $2M$, so the region has a coordinate width $0.4M$. At the poles the two surfaces meet. These are areal-radius coordinates only in the nonrotating limit.

## Pressure supports a compact star

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7; Tong on black holes*

For a static spherical perfect fluid use $G=c=1$, mass function $m(r)$, energy density $\epsilon$, and pressure $p$. The time equation gives $m'=4\pi r^2\epsilon$. The radial equation gives the derivative of the logarithmic lapse as $(m+4\pi r^3p)/[r(r-2m)]$. Conservation $\nabla_\mu T^{\mu r}=0$ gives $p'=-(\epsilon+p)$ times that derivative. Together,
$$
\frac{dp}{dr}=-(\epsilon+p)\frac{m+4\pi r^3p}{r(r-2m)} .
$$
This is the Tolman–Oppenheimer–Volkoff equation. Supply an equation of state, choose $m(0)=0$ and central pressure, and integrate until $p=0$ at the stellar surface. Outside that radius, join to the Schwarzschild metric. For $p\ll\epsilon$ and $2m/r\ll1$ the equation reduces to Newtonian pressure balance. [[NP02 Nuclear Binding and Nuclear Models]] explains why nuclear composition matters to the equation of state.

## Horizon thermodynamics

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7; Tong on black holes*

For Schwarzschild restore constants and write $A=16\pi G^2M^2/c^4$ with $M$ now the physical mass. Semiclassically $T_H=\hbar c^3/(8\pi Gk_BM)$ and $S_{\rm BH}=k_Bc^3 A/(4G\hbar)$. Differentiate these expressions to check $d(Mc^2)=T_H\,dS_{\rm BH}$ in the nonrotating, uncharged case. Rotation and charge add work terms to the first law. Astrophysical-mass holes have very low temperatures in this calculation. The quantum-field derivation lies beyond the introductory calculation here.

> [!intuition] Three boundaries answer different questions
> The stellar surface marks where material pressure reaches zero. The Kerr static limit marks where a fixed spatial position loses its timelike interpretation. The horizon marks what signals can reach the exterior.

> [!example] Mass rescaling · 🔵 Extra beyond
> Doubling the Schwarzschild mass doubles the horizon radius, multiplies its entropy by four, and halves its Hawking temperature. Check the first-law dimensions using energy, temperature and entropy in SI units.


![[fig_gr08_horizons.png|650]]
*For Kerr, the outer static limit and horizon meet at the poles and separate away from them.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Schwarzschild circular orbits
> Compare the effective potential for different specific angular momenta and locate its circular orbits.
>
> ![[gr_orbits.png|720]]
>
> **Try:** Toggle the exact marginal orbit and see the two extrema merge at r/M = 6. Turn the toggle off and reduce the slider below √12 to remove both orbits.
>
> [▶ Open the tool in your browser](../Assets/interactive/gr_orbits.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gr_orbits.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Compactness and vacuum geometry"] --> B
  B["Horizons and rotation"] --> C
  C["Interior stellar balance"] --> D["Black-hole thermodynamics"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> A horizon is a global causal boundary. Rotation creates a separate ergoregion. Static compact stars balance pressure against curvature. Horizon temperature and entropy introduce quantum and thermodynamic scales.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Can a timelike observer stay at fixed Boyer–Lindquist spatial coordinates within the Kerr ergoregion?
2. How does Schwarzschild temperature scale with mass?

> [!example]- Solutions
> 1. No. The stationary Killing vector is spacelike there.
> 2. As $M^{-1}$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] `10.3–10.7, 11.2–11.5.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §7, extended Schwarzschild and Kerr geometry.
- [David Tong, General Relativity, §6](https://www.damtp.cam.ac.uk/user/tong/gr.html), diagrams, charge and rotation.

