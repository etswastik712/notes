---
title: "GR03 Geodesics Curvature and Geodesic Deviation"
subject: gravitation
type: chapter
chapter: 3
part: "I · Foundations"
depth: "GR I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR02 Spacetime Clocks Light Cones and Redshift]]","[[DM19 Metrics Connections and Curvature]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR03 Geodesics Curvature and Geodesic Deviation

◀ [[GR02 Spacetime Clocks Light Cones and Redshift]] · [[Gravitation - Course Map]] · [[GR04 Einstein Equation and the Newtonian Limit]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Metric geodesics, affine parameters, Killing constants, local inertial coordinates and tidal curvature.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive geodesics from the metric action.
> - Read curvature from relative acceleration of nearby geodesics.

## The metric governs free trajectories

<span class="scope-extra-book">extra · book</span> *Schutz chs. 6–7; Carroll `3, 5; Avtar geom.geodesics and geom.riemann-curvature*

For an affine parameter $\lambda$ take $L=\tfrac12g_{\mu\nu}\dot x^\mu\dot x^\nu$. Because $g$ is symmetric, $\partial L/\partial\dot x^\rho=g_{\rho\nu}\dot x^\nu$. Differentiate along the curve, subtract $\partial_\rho L$, symmetrise the product of velocities and multiply by $g^{\sigma\rho}$. This gives $\ddot x^\sigma+\Gamma^\sigma_{\mu\nu}\dot x^\mu\dot x^\nu=0$. Proper time is an affine parameter for a massive geodesic. Null curves use an affine parameter with arbitrary constant scale; impose $g_{\mu\nu}\dot x^\mu\dot x^\nu=0$ in addition. Under a nonlinear parameter change, the equation acquires a tangent term, leaving the underlying curve unchanged.

If a Killing vector $K$ obeys $\nabla_\mu K_\nu+\nabla_\nu K_\mu=0$, its contraction with the tangent $u$ is constant along a geodesic. Differentiate $K_\mu u^\mu$ along $u$. The term from $\nabla_u u$ vanishes and the other contracts the antisymmetric Killing derivative with a symmetric pair of tangents. In coordinates independent of time or angle, these constants are energy and an angular momentum component.

> [!example] An apparently accelerated straight line · 🔵 Extra beyond
> In the plane use $ds^2=dr^2+r^2d\phi^2$ and the straight curve $(x,y)=(t,1)$. Then $r=\sqrt{t^2+1}$, $\dot\phi=-1/(1+t^2)$ and $\ddot r=(1+t^2)^{-3/2}$. Thus $\ddot r-r\dot\phi^2=0$. At $t=0$, $\ddot r=1$ in these scaled coordinates despite zero physical acceleration.

## Relative acceleration measures curvature

<span class="scope-extra-book">extra · book</span> *Schutz chs. 6–7; Carroll `3, 5; Avtar geom.geodesics and geom.riemann-curvature*

Consider a family of geodesics and a separation vector $\xi$ connecting equal affine parameters. Its Lie bracket with the tangent is $[\xi,u]=0$ by construction. Torsion freedom gives $\nabla_u\xi=\nabla_\xi u$. Differentiate once more and commute the two covariant derivatives, using $\nabla_u u=0$. With the convention of [[DM19 Metrics Connections and Curvature]],
$$
\frac{D^2\xi^\mu}{D\tau^2}=-R^\mu{}_{\alpha\nu\beta}u^\alpha\xi^\nu u^\beta.
$$
In a freely falling orthonormal frame $u^{\hat0}=c$, so the relative spatial acceleration is $-c^2R^{\hat i}{}_{\hat0\hat j\hat0}\xi^{\hat j}$. In a Newtonian weak static field $R^i{}_{0j0}\simeq\partial_i\partial_j\Phi/c^2$, giving the [[Tidal Tensor]] of GR01. In vacuum the Ricci trace vanishes when $\Lambda=0$. The Weyl curvature can still stretch and compress.

> [!intuition] Compare a tiny path with a finite loop
> A freely falling coordinate frame removes the local connection at an event. Comparing nearby paths or transporting around a finite small loop retains curvature information. The experiment compares multiple points.

> [!example] Geodesics of the round sphere · 🔵 Extra beyond
> Nearby meridians with angular separation $\delta\phi$ have separation $\xi(s)=R\delta\phi\cos(s/R)$ when $s$ is distance from the equator toward a pole. Therefore $d^2\xi/ds^2=-\xi/R^2$. With $R=2\,\mathrm m$, the curvature scale is $0.25\,\mathrm{m^{-2}}$. This spatial example illustrates the comparison of geodesics. In spacetime replace the distance parameter by proper time for massive free fall.


![[fig_gr03_geodesics.png|650]]
*On a sphere, meridians are geodesics whose separation shrinks toward a pole.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Metric"] --> B
  B["Extremal worldline"] --> C
  C["Parallel transport"] --> D["Tidal curvature"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Free fall follows metric geodesics. Isometries give conserved contractions with the tangent. Relative acceleration of two free paths is curvature, even when the connection vanishes on the reference path.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Why must a null geodesic use an affine parameter rather than proper time?
2. If a connection is zero at one point, must its curvature vanish there?

> [!example]- Solutions
> 1. Proper time vanishes identically on a null curve and cannot label its successive points.
> 2. No. Curvature also contains derivatives of the connection.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] `6.3–6.7 and 7.1–7.4.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] `3, 5.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=24|Avtar, Geodesics (geom.geodesics), PDF p. 24]]. [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=49|Riemann curvature (geom.riemann-curvature), PDF p. 49]].

