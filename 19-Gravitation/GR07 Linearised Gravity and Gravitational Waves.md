---
title: "GR07 Linearised Gravity and Gravitational Waves"
subject: gravitation
type: chapter
chapter: 7
part: "III · GR II"
depth: "GR II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR04 Einstein Equation and the Newtonian Limit]]","[[GR03 Geodesics Curvature and Geodesic Deviation]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR07 Linearised Gravity and Gravitational Waves

◀ [[GR06 FLRW Geometry and Cosmological Expansion]] · [[Gravitation - Course Map]] · [[GR08 Horizons Kerr Geometry and Compact Stars]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Linearisation, coordinate gauge, transverse-traceless waves, strain, quadrupole radiation and energy flux.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive the wave equation for a weak metric perturbation.
> - Compute how a plus polarisation deforms free test masses.

## Expand about flat spacetime

<span class="scope-extra-book">extra · book</span> *Schutz ch. 9; Carroll §6*

Set $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$, $|h|\ll1$, and $\eta=(-+++)$. To first order the connection is made of derivatives of $h$, and its quadratic terms in the Ricci tensor drop. Define $\bar h_{\mu\nu}=h_{\mu\nu}-\eta_{\mu\nu}h/2$. An infinitesimal coordinate change generates $h_{\mu\nu}\mapsto h_{\mu\nu}-\partial_\mu\xi_\nu-\partial_\nu\xi_\mu$. Choose $\partial_\mu\bar h^{\mu\nu}=0$ by solving a wave equation for $\xi$. Direct insertion into the linearised Ricci tensor then gives $G^{(1)}_{\mu\nu}=-\tfrac12\Box\bar h_{\mu\nu}$. The field equation is
$$
\Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}/c^4,\qquad
\Box=-c^{-2}\partial_t^2+\nabla^2.
$$
In vacuum its plane waves travel at $c$. Further gauge choice for a free plane wave puts it in transverse-traceless (TT) form with two physical polarisations. For propagation in $z$ the spatial transverse block is $\left(\begin{smallmatrix}h_+&h_\times\\h_\times&-h_+\end{smallmatrix}\right)$.

## Detect strain through relative motion

<span class="scope-extra-book">extra · book</span> *Schutz ch. 9; Carroll §6*

For a short baseline in direction $\mathbf n$, $L^2\simeq(\delta_{ij}+h_{ij}^{\rm TT})L_0^2n^i n^j$, and $\Delta L/L_0\simeq h_{ij}^{\rm TT}n^i n^j/2$. Geodesic deviation gives the same strain response for free mirrors. In an interferometer the light travel time along two arms changes differently. The simplified expression assumes arm length short compared with the wavelength and a suitable wave orientation.

> [!intuition] A ring becomes an ellipse whose axes swap
> The plus mode stretches one transverse direction while squeezing its perpendicular partner. Half a cycle later those roles reverse. The cross mode rotates this pattern by $45^\circ$.

> [!example] Arm-length response · 🔵 Extra beyond
> For $h_+=10^{-21}$ and orthogonal arms of length $4\,\mathrm{km}$ aligned with the axes, one arm length grows by $2\times10^{-18}\,\mathrm m$ and the other falls by the same amount at maximum. The differential change is $4\times10^{-18}\,\mathrm m$.

## Source motion and energy

<span class="scope-extra-book">extra · book</span> *Schutz ch. 9; Carroll §6*

For a slow compact source in the far zone, $\bar h$ is set by the retarded integral of $T_{\mu\nu}$. Stress conservation converts the integral over spatial stresses to one half the second time derivative of the mass quadrupole. After transverse-traceless projection,
$$
h_{ij}^{\rm TT}\simeq\frac{2G}{c^4r}\ddot I_{ij}^{\rm TT}(t-r/c),\qquad
P_{\rm GW}\simeq\frac{G}{5c^5}\langle\dddot I_{ij}\dddot I_{ij}\rangle
$$
for trace-free $I_{ij}$. The local energy density of the gravitational field is coordinate dependent. The averaged far-zone flux from rapidly varying small waves and the associated radiated power are meaningful under the conditions used to derive them.

> [!example] A binary frequency check · 🔵 Extra beyond
> In a circular orbit the quadrupole has the same shape after half a revolution, so $f_{\rm GW}=2f_{\rm orb}$ at leading order. A $20\,\mathrm{ms}$ orbital period gives $f_{\rm orb}=50\,\mathrm{Hz}$ and $f_{\rm GW}=100\,\mathrm{Hz}$.


![[fig_gr07_strain.png|650]]
*A plus-polarised wave produces opposite fractional displacements along the two transverse axes.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Metric perturbation"] --> B
  B["Gauge and wave equation"] --> C
  C["Physical polarisations"] --> D["Strain and radiation"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Two physical tensor polarisations shear separated test masses. Conserved total mass and momentum remove leading monopole and dipole radiation. The quadrupole provides the leading slow-source signal.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Why does zero coordinate displacement in TT gauge allow a nonzero strain?
2. What does a time-independent quadrupole radiate at leading order?

> [!example]- Solutions
> 1. The spatial metric changes the proper length between the coordinate positions.
> 2. Nothing, since its time derivatives vanish.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] `9.1–9.5.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §6, weak fields and gravitational radiation.

