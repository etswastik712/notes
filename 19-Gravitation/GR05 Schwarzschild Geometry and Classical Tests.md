---
title: "GR05 Schwarzschild Geometry and Classical Tests"
subject: gravitation
type: chapter
chapter: 5
part: "II · Field equation and solutions"
depth: "GR I · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR04 Einstein Equation and the Newtonian Limit]]","[[CM04 Central Forces and Effective One-Dimensional Motion]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR05 Schwarzschild Geometry and Classical Tests

◀ [[GR04 Einstein Equation and the Newtonian Limit]] · [[Gravitation - Course Map]] · [[GR06 FLRW Geometry and Cosmological Expansion]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Schwarzschild spacetime, conserved orbital quantities, effective potentials, solar tests and horizons.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Compute the circular-orbit or null effective potential.
> - Explain which physical effects survive coordinates that cross the Schwarzschild horizon.

## The exterior metric

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7*

Use geometrised units $G=c=1$, so $M=GM_{\rm SI}/c^2$ has units of length. For the static, spherically symmetric vacuum exterior with $\Lambda=0$, the areal coordinate $r$ gives spheres of area $4\pi r^2$:
$$
ds^2=-f\,dt^2+f^{-1}dr^2+r^2d\Omega^2,\qquad f=1-\frac{2M}{r}.
$$
With the ansatz $g_{rr}=(1-2m(r)/r)^{-1}$, the time–time vacuum equation gives $m'(r)=0$. The radial equation then gives $(\ln(-g_{tt}))'=f'/f$, and normalising $t$ at infinity fixes $g_{tt}=-f$. Birkhoff's theorem states that a spherically symmetric vacuum region is locally Schwarzschild and fixes this exterior even when the spherical source changes in time.

## Turn orbits into a one-dimensional problem

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7*

Choose the equatorial plane by rotation. Killing constants are $E=f\dot t$, $\ell=r^2\dot\phi$. The norm of the tangent gives
$$
\dot r^2+V_{\rm eff}=E^2,\qquad V_{\rm eff}=f\left(\kappa+\frac{\ell^2}{r^2}\right),
$$
where $\kappa=1$ for proper-time timelike motion and $0$ for a null affine parameter. For null motion $V_{\rm eff}'=0$ at $r=3M$, a maximum. For timelike circular motion $V_{\rm eff}'=0$ gives $\ell^2=Mr^2/(r-3M)$. Substitution in $V_{\rm eff}''$ gives sign set by $r-6M$, so the innermost stable circular orbit is at $6M$.

Set $u=1/r$, differentiate the radial energy equation with respect to $\phi$, and obtain $u''+u=M/\ell^2+3Mu^2$ for massive motion. Insert the leading Kepler solution $u_0=(1+e\cos\phi)/p$, $p=\ell^2/M\simeq a(1-e^2)$. The resonant part of $3Mu_0^2$ is $6Me\cos\phi/p^2$. It shifts the radial frequency from $1$ to $1-3M/p$ at first order and yields periapsis advance $6\pi M/p$ per orbit. For light $u''+u=3Mu^2$. A straight-ray zeroth order $u_0=\sin\phi/b$ produces first-order deflection $4M/b$ after adjusting both asymptotes. Static clock redshift and additional light-travel time (Shapiro delay) test other aspects of the same metric.

> [!example] Solar-limb bending · 🔵 Extra beyond
> With rounded solar $M=1.477\,\mathrm{km}$ and radius $6.96\times10^5\,\mathrm{km}$, $4M/b\simeq8.49\times10^{-6}\,\mathrm{rad}$, about $1.75$ arcseconds in this weak-field limit.

> [!example] Orbital scales for a toy black hole · 🔵 Extra beyond
> For mass $10M_\odot$, $M\simeq14.77\,\mathrm{km}$. The horizon, photon sphere and timelike innermost stable circular orbit have areal radii $29.5$, $44.3$ and $88.6$ km. Each corresponds to a different geometric question.

## Crossing the horizon

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7*

Ingoing Eddington–Finkelstein time $v=t+r_*$, with $dr_*/dr=f^{-1}$, converts the radial metric to $-f\,dv^2+2\,dv\,dr$. Coefficients are regular at $r=2M$. Outgoing radial null curves obey $dr/dv=f/2$ and point to smaller $r$ once inside. The invariant $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=48M^2/r^6$ is finite at the horizon and diverges at $r=0$.

> [!intuition] Separate an awkward clock from the causal boundary
> The original static coordinate network encounters a breakdown at the horizon. The ingoing chart shows trajectories crossing it. Inside, even outward-pointed future light signals cannot escape to exterior infinity.


![[fig_gr05_orbit.png|650]]
*Timelike effective potentials are plotted for several angular momenta. The marginal circular orbit occurs at $6M$.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Spherical vacuum"] --> B
  B["Killing constants"] --> C
  C["Effective potential"] --> D["Tests and causal horizon"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The Schwarzschild solution gives one compactness scale. Curvature alters timelike and null orbits. A regular coordinate chart can cross the horizon, which is a causal boundary.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. The term $-2M/r$ is small when?
2. At what $r$ does the photon circular orbit occur?

> [!example]- Solutions
> 1. $r\gg 2M$ in geometrised units and away from large velocities for a Newtonian orbit approximation.
> 2. $3M$ in geometrised units. It is unstable.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] `10.4, 11.1–11.3.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §7, Schwarzschild solution and black holes.

