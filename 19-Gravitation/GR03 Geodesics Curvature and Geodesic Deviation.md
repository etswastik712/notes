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

> [!intuition] Starting point
> - An accelerometer reading zero defines free fall for a small test body. The geodesic equation predicts the coordinates of that path from a metric.
> - To detect curvature instead, release two neighbouring bodies and compare their separation using axes carried by one of them.

> [!key] After this chapter you can
> - Derive geodesics from the metric action.
> - Read curvature from relative acceleration of nearby geodesics.

> [!definition] Definition · Geodesic and affine parameter
> A geodesic has a tangent that is parallel transported along the curve when an affine parameter is used. Affine rescaling changes the tangent's magnitude by a constant and preserves its transport equation.

> [!postulate] Postulate · Ideal test-body free fall
> Neglect spin, self-gravity and nongravitational forces. A freely falling small test particle follows a timelike geodesic, and a light ray follows a null geodesic in geometric optics.

## The metric governs free trajectories

<span class="scope-extra-book">extra · book</span> *Schutz chs. 6–7; Carroll §3, 5; Avtar geom.geodesics and geom.riemann-curvature*

- For an affine parameter $\lambda$ take $L=\tfrac12g_{\mu\nu}\dot x^\mu\dot x^\nu$.
- Because $g$ is symmetric,

  $$
  \partial L/\partial\dot x^\rho=g_{\rho\nu}\dot x^\nu.
  $$
- Differentiate along the curve, subtract $\partial_\rho L$, symmetrise the product of velocities and multiply by $g^{\sigma\rho}$.
- This gives

  $$
  \ddot x^\sigma+\Gamma^\sigma_{\mu\nu}\dot x^\mu\dot x^\nu=0.
  $$
- Proper time is an affine parameter for a massive geodesic. Null curves use an affine parameter with arbitrary constant scale; impose $g_{\mu\nu}\dot x^\mu\dot x^\nu=0$ in addition.
- Under a nonlinear parameter change, the equation acquires a tangent term, leaving the underlying curve unchanged.

- If a Killing vector $K$ obeys $\nabla_\mu K_\nu+\nabla_\nu K_\mu=0$, its contraction with the tangent $u$ is constant along a geodesic.
- Differentiate $K_\mu u^\mu$ along $u$. The term from $\nabla_u u$ vanishes and the other contracts the antisymmetric Killing derivative with a symmetric pair of tangents.
- In coordinates independent of time or angle, these constants are energy and an angular momentum component.

> [!example] An apparently accelerated straight line · 🔵 Extra beyond
> - In the plane use $ds^2=dr^2+r^2d\phi^2$ and the straight curve $(x,y)=(t,1)$. Then $r=\sqrt{t^2+1}$, $\dot\phi=-1/(1+t^2)$ and $\ddot r=(1+t^2)^{-3/2}$.
> - Thus $\ddot r-r\dot\phi^2=0$. At $t=0$, $\ddot r=1$ in these scaled coordinates despite zero physical acceleration.

### Derive the equation in coordinates and then interpret it

> [!derivation]+ Derive the affine geodesic equation
> **1.** Differentiate $g_{\rho\nu}\dot x^\nu$ to obtain $g_{\rho\nu}\ddot x^\nu+(\partial_\mu g_{\rho\nu})\dot x^\mu\dot x^\nu$. Subtract $(\partial_\rho g_{\mu\nu})\dot x^\mu\dot x^\nu/2$.
>
> **2.** The summed indices $\mu,\nu$ are dummy indices. Swapping them in half of the first derivative term leaves the contraction unchanged:
> $$
> \begin{aligned}
> (\partial_\mu g_{\rho\nu})\dot x^\mu\dot x^\nu
> &=\tfrac12(\partial_\mu g_{\rho\nu}+\partial_\nu g_{\rho\mu})\dot x^\mu\dot x^\nu,\\
> 0&=g_{\rho\nu}\ddot x^\nu+
> \tfrac12(\partial_\mu g_{\rho\nu}+\partial_\nu g_{\rho\mu}-\partial_\rho g_{\mu\nu})\dot x^\mu\dot x^\nu,\\
> 0&=\ddot x^\lambda+\underbrace{\tfrac12 g^{\lambda\rho}
> (\partial_\mu g_{\rho\nu}+\partial_\nu g_{\rho\mu}-\partial_\rho g_{\mu\nu})}_{\Gamma^\lambda_{\mu\nu}}\dot x^\mu\dot x^\nu .
> \end{aligned}
> $$
> - The last line uses $g^{\lambda\rho}g_{\rho\nu}=\delta^\lambda_\nu$. It identifies the connection coefficient directly from the variational equation.
> - Equivalently, the tangent is parallel transported along itself. Coordinate second derivatives and connection terms change under a chart change together, leaving this statement about the curve intact.

> [!intuition] A curved chart can make constant motion look accelerated
> - Walk in a straight line past a pole while you carry a compass and measure distance from the pole. Near closest approach, both the radial speed and direction change rapidly.
> - An accelerometer still reads zero. What bent was the coordinate description of your constant-velocity path.

### Why is a quadratic action allowed when a clock measures a square root?

<span class="scope-extra-book">extra · book</span> *Affine and non-affine parameters, in $c=1$ units*

> [!proposition] Proposition · Proper time is an affine parameter for a timelike geodesic
> Stationarity of proper time gives the metric geodesic equation, including a tangential term when the path is labelled non-affinely.

> [!intuition] A bad parameter can accelerate even a straight line
> - In flat space take a freely moving clock with $x^\mu(\tau)=u^\mu\tau$ in inertial coordinates. Give it the new label $\tau=\lambda^2$ on $\lambda>0$.
> - Then $x'^\mu=2\lambda u^\mu$, $x''^\mu=2u^\mu$, and $s'/s=1/\lambda$. Both sides of the non-affine equation agree.
> - An accelerometer carried by the clock still reads zero.

> [!derivation]+ Derivation · Proper time is an affine parameter for a timelike geodesic
>
> **1. Vary elapsed time at fixed endpoints.**
>
> A massive clock measures $\tau=\int s\,d\lambda$ with $s=\sqrt{-g_{\mu\nu}x'^\mu x'^\nu}$ and primes denoting any monotonic parameter.
>
> This integral has the same value after relabelling points on the path because $s\,d\lambda$ is unchanged. Vary the path with endpoints fixed.
>
> The derivative of $s$ with respect to $x'^\rho$ is $-g_{\rho\nu}x'^\nu/s$ and its derivative with respect to $x^\rho$ is $-(\partial_\rho g_{\mu\nu})x'^\mu x'^\nu/(2s)$. The Euler–Lagrange equation becomes
> $$
> \frac{d}{d\lambda}\!\left(\frac{g_{\rho\nu}x'^\nu}{s}\right)
> -\frac{\partial_\rho g_{\mu\nu}}{2s}x'^\mu x'^\nu=0 .
> $$
>
> **2. Track the term from varying the speed of parametrisation.**
>
> - Multiply by $s$, differentiate the quotient, collect metric derivatives into the Christoffel symbol and raise $\rho$.
> - This gives
>
>   $$
>   x''^\alpha+\Gamma^\alpha_{\mu\nu}x'^\mu x'^\nu=(s'/s)x'^\alpha.
>   $$
> - The extra term lies along the tangent. It changes how quickly the chosen labels tick along the path.
>
> **3. Identify the affine choice.**
>
> Set $\lambda=\tau$ so that $s=1$, or choose a constant multiple of $\tau$, and it disappears. In that parameter the quadratic action above produces exactly the same trajectory and fixes an affine parametrisation.

- For a null curve $s=0$, so dividing the proper-time variation by $s$ is invalid. Use the quadratic geodesic equation with initially null tangent.
- Metric compatibility gives $d(g(u,u))/d\lambda=2g(\nabla_u u,u)=0$, so the null constraint stays satisfied. Multiplying the affine parameter by a constant rescales photon momentum.
- An emitter's frequency measurement fixes that physical scale. Global questions about which geodesic maximises elapsed time past conjugate points are outside this local variational result.

### Extract a cyclic coordinate in a familiar geometry

> [!derivation] Derivation
> **1.** On a sphere of radius $R$, the angular Lagrangian is $\tfrac12R^2(\dot\theta^2+\sin^2\theta\dot\phi^2)$.
>
> **2.** Because $\phi$ is cyclic, $R^2\sin^2\theta\,\dot\phi$ is constant. Start on the equator with $\dot\theta=0$.
>
> **3.** The $\theta$ equation $\ddot\theta=\sin\theta\cos\theta\,\dot\phi^2$ then permits constant $\theta=\pi/2$.
>
> - Start on a different latitude with a nonzero $\dot\phi$ and the equation generally moves you off it. A line of constant latitude is a geodesic only in the equatorial case, while meridians with $\dot\phi=0$ are geodesics.
> - Rotating the sphere turns any great circle into the equator.

> [!example] Compare a pole-based chart and a geodesic · 🔵 Extra beyond
> - At $\theta=60^\circ$ with $\dot\phi=0.2$ per unit affine time and initial $\dot\theta=0$, $\ddot\theta=\sin60^\circ\cos60^\circ(0.2)^2\simeq0.0173$ in inverse-time squared.
> - The curve ceases to stay at that latitude. The numerical coordinate acceleration is exactly the term required by parallel transport of the tangent.

## Relative acceleration measures curvature

<span class="scope-extra-book">extra · book</span> *Schutz chs. 6–7; Carroll §3, 5; Avtar geom.geodesics and geom.riemann-curvature*

Consider a family of geodesics and a separation vector $\xi$ connecting equal affine parameters. Its Lie bracket with the tangent is $[\xi,u]=0$ by construction. Torsion freedom gives $\nabla_u\xi=\nabla_\xi u$.

Differentiate once more and commute the two covariant derivatives, using $\nabla_u u=0$. With the convention of [[DM19 Metrics Connections and Curvature]],
$$
\frac{D^2\xi^\mu}{D\tau^2}=-R^\mu{}_{\alpha\nu\beta}u^\alpha\xi^\nu u^\beta.
$$
- In a freely falling orthonormal frame $u^{\hat0}=c$, so the relative spatial acceleration is $-c^2R^{\hat i}{}_{\hat0\hat j\hat0}\xi^{\hat j}$.
- In a Newtonian weak static field $R^i{}_{0j0}\simeq\partial_i\partial_j\Phi/c^2$, giving the [[Tidal Tensor]] of GR01.
- In vacuum the Ricci trace vanishes when $\Lambda=0$. The Weyl curvature can still stretch and compress.

> [!intuition] Compare a tiny path with a finite loop
> - A freely falling coordinate frame removes the local connection at an event. Comparing nearby paths or transporting around a finite small loop retains curvature information.
> - The experiment compares multiple points.

> [!example] Geodesics of the round sphere · 🔵 Extra beyond
> - Nearby meridians with angular separation $\delta\phi$ have separation $\xi(s)=R\delta\phi\cos(s/R)$ when $s$ is distance from the equator toward a pole.
> - Therefore $d^2\xi/ds^2=-\xi/R^2$. With $R=2\,\mathrm m$, the curvature scale is $0.25\,\mathrm{m^{-2}}$. This spatial example illustrates the comparison of geodesics.
> - In spacetime replace the distance parameter by proper time for massive free fall.


![[fig_gr03_geodesics.png|650]]
*On a sphere, meridians are geodesics whose separation shrinks toward a pole.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Tides in a falling frame
> Compare radial stretching and transverse compression near a spherical Earth.
>
> ![[gr_free_fall.png|720]]
>
> **Try:** At a 10 m baseline and 2 s, the radial separation grows by about 62 μm. The transverse separation falls by about 31 μm in the same time.
>
> [▶ Open the tool in your browser](../Assets/interactive/gr_free_fall.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gr_free_fall.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Track the indices in the geodesic deviation equation

> [!derivation] Derivation
> **1.** Let coordinates on a narrow tube of geodesics be affine time $\tau$ and a family label $\sigma$, with $u=\partial_\tau$ and $\xi=\partial_\sigma$.
>
> **2.** The coordinate derivatives commute, so $[\xi,u]=0$.
>
> - Torsion freedom turns this into $\nabla_u\xi=\nabla_\xi u$. Acting with $\nabla_u$ and commuting the derivatives gives $(\nabla_u\nabla_\xi-\nabla_\xi\nabla_u)u=R(u,\xi)u$ because $\nabla_u u=0$.
> - In the index order used here, $R(u,\xi)u$ is $R^\mu{}_{\alpha\beta\nu}u^\alpha u^\beta\xi^\nu$, equivalent to the minus sign in the formula above after swapping the last pair.
> - Curvature conventions in the literature sometimes reverse both the Riemann definition and the printed sign of this equation.
>
> **3.** Choose a local orthonormal basis carried by the reference tangent.
>
> - In that basis the measured relative position components obey $\ddot\xi^{\hat i}=-c^2R^{\hat i}{}_{\hat0\hat j\hat0}\xi^{\hat j}$.
> - A particle on the reference path sees zero proper acceleration; a neighbouring free particle's separation has a different observable acceleration.
>
> **4.** The Riemann tensor provides the coefficient for that linearised relative acceleration. In the Newtonian static limit $R^i{}_{0j0}=\partial_j\Gamma^i_{00}+O(\Gamma^2)$, because time derivatives vanish in these coordinates.
>
> **5.** With $\Gamma^i_{00}=\partial_i\Phi/c^2$ this recovers the Hessian in [[GR01 Newtonian Gravity Tides and Free Fall]].

> [!pitfall] A coordinate singularity can imitate bad dynamics
> - The polar connection uses $1/r$ at the coordinate origin, where the angular chart breaks down. Its bad coefficient says little about curvature.
> - For a physical test, compute invariant contractions or use regular coordinates and compare nearby geodesics.

> [!connection] The geometry moves from free particles to a field equation
> [[DM19 Metrics Connections and Curvature]] provides the derivation of the connection. This chapter applies it to free observers. [[GR04 Einstein Equation and the Newtonian Limit]] relates parts of the curvature to matter and shows why vacuum can still have tidal structure.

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
> - Free fall follows metric geodesics. Isometries give conserved contractions with the tangent. Relative acceleration of two free paths is curvature, even when the connection vanishes on the reference path.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Why must a null geodesic use an affine parameter rather than proper time?
2. If a connection is zero at one point, must its curvature vanish there?

> [!solution]- Solutions
> 1. Proper time vanishes identically on a null curve and cannot label its successive points.
> 2. No. Curvature also contains derivatives of the connection.

### Guided problem · Parallel transport near an equator

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Two equatorial observers on a unit sphere travel along different meridians with equal initial tangents along those meridians.
- Predict their separation near the equator and check it against a constant-curvature Jacobi equation. Explain why the same argument fails for generic finite distances in a nonuniform geometry.

> [!solution]- Worked solution
> 1. With small angular difference $\delta\phi$, the separation at polar angle $\theta$ is $\sin\theta\,\delta\phi$ at leading order in $\delta\phi$. For distance $s$ north from the equator, $\theta=\pi/2-s$, so $\xi(s)=\delta\phi\cos s$.
> 2. The first derivative vanishes initially, but the second derivative is $-\xi$ because $K=1$. This matches the geodesic deviation equation with arc length and unit tangent. The inward second derivative comes entirely from intrinsic curvature, not a mutual attraction between travellers.
> 3. A Jacobi field tracks first-order changes of position in a continuous family. For finite separations, curvature can vary across the baseline and the shortest joining curve may change. The same cosine need not represent those nonlinear comparisons.
>
> **Final check.** In flat space two initially parallel straight lines have $K=0$ and constant separation for zero initial relative velocity.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Under $\lambda'=a\lambda+b$ with constant $a>0$, does the affine geodesic equation keep its form?
2. A metric is independent of angle $\phi$. Use its quadratic geodesic Lagrangian to identify a constant even if $g_{t\phi}\ne0$.
3. A freely falling frame measures one relative acceleration $a_{\rm rel}$ per separation $\xi$ along a principal tidal direction. Which curvature component follows?

> [!derivation]- Reasoning and checks
> 1. Each derivative introduces $1/a$, so both the second derivative and the quadratic connection term acquire $1/a^2$. A nonlinear relabelling introduces an extra tangential acceleration.
> 2. Euler–Lagrange gives
>
> $$
> d(\partial L/\partial\dot\phi)/d\lambda=0.
> $$
>
> Thus $p_\phi=g_{\phi\mu}\dot x^\mu$ is constant. When the cross term is present this includes $g_{\phi t}\dot t$, so $g_{\phi\phi}\dot\phi$ alone need not be constant.
> 3. In the parallel-transported orthonormal frame the deviation equation reads $a_{\rm rel}=-c^2R^{\hat i}{}_{\hat0\hat i\hat0}\xi$ without summing that principal direction. Divide by $-c^2\xi$. The result has dimensions of inverse length squared.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] §§6.3–6.7 and 7.1–7.4.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §3, 5.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=24|Avtar, Geodesics (geom.geodesics), PDF p. 24]]. [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=49|Riemann curvature (geom.riemann-curvature), PDF p. 49]].

