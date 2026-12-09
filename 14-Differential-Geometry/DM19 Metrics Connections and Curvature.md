---
title: "DM19 Metrics Connections and Curvature"
subject: diff-geometry
type: chapter
chapter: 19
part: "IV · Geometry for physics"
depth: "Prerequisite · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[DM03 Tangent Vectors and the Differential]]","[[DM04 The Tangent Bundle and the Rank Theorem]]"]
tags: [subject/diff-geometry, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# DM19 Metrics Connections and Curvature

◀ [[DM18 Lie Algebra Actions, the Lie Correspondence and the Adjoint Representation]] · [[Differential Geometry - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · Prerequisite · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Metrics, tensor transformations, the Levi-Civita connection, curvature and sign conventions.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Compute the Levi-Civita connection in coordinates.
> - Distinguish a nonzero connection from curvature.

## The metric is a field of bilinear forms

<span class="scope-extra-book">extra · book</span> *Carroll `2–3; Avtar geom.metric-tensor, geom.covariant-derivative and geom.riemann-curvature*

- A metric $g$ pairs two vectors at the same point.
- Its components transform with two inverse Jacobians,

  $$
  g'_{\alpha\beta}=(\partial x^\mu/\partial x'^\alpha)(\partial x^\nu/\partial x'^\beta)g_{\mu\nu}.
  $$
- Consequently $g_{\mu\nu}v^\mu w^\nu$ is a scalar. A Riemannian metric is positive definite. Lorentzian metrics use one opposite-sign direction and describe light cones.
- For a positive-definite metric the volume element is $\sqrt{\det g}\,d^nx$, and in Lorentzian coordinates it is $\sqrt{|\det g|}\,d^nx$.

> [!intuition] Components depend on the grid
> At large radius, a tiny change of polar angle covers a longer arc. The factor $r^2$ in $ds^2=dr^2+r^2d\theta^2$ corrects that variation. It does not bend the plane.

### Apply the transformation law on an ordinary plane

- With $x=r\cos\theta$, $y=r\sin\theta$, differentiate to get $dx=\cos\theta\,dr-r\sin\theta\,d\theta$ and $dy=\sin\theta\,dr+r\cos\theta\,d\theta$.
- Squaring and adding cancels the cross terms, giving $dr^2+r^2d\theta^2$. The determinant in polar components is $r^2$, so the invariant volume form carries the factor $r$.
- This is the same Jacobian that computes an area by integrating over the polar grid. At $r=0$ this chart is singular even though the Cartesian tensor is smooth.

> [!example] Compare the components of the same tangent · 🔵 Extra beyond
> - At $r=2$ m, a displacement with $d\theta=0.1$ and $dr=0$ has length $0.2$ m to first order. It has components proportional to the coordinate vector $\partial_\theta$, whose norm is $r$.
> - In an orthonormal frame the angular component would already carry length. Mixing one representation's component with the other's norm miscounts the radial factor.

- The inverse metric raises a covector.
- In polar coordinates $g^{\theta\theta}=1/r^2$, so the same numerical components used for a vector or a covector need not denote dual objects.
- A tangent vector differentiates a function in its direction. A covector evaluates such a tangent. Their contraction is independent of coordinates before any metric is supplied.
- The metric adds the relation that lets you turn one into the other.

## The metric selects a torsion-free connection

<span class="scope-extra-book">extra · book</span> *Carroll `2–3; Avtar geom.metric-tensor, geom.covariant-derivative and geom.riemann-curvature*

Set $\nabla_\mu V^\rho=\partial_\mu V^\rho+\Gamma^\rho_{\mu\sigma}V^\sigma$. The covector sign is reversed to make $\nabla_\mu(A_\rho V^\rho)=\partial_\mu(A_\rho V^\rho)$. Impose $\nabla g=0$ and $\Gamma^\rho_{\mu\nu}=\Gamma^\rho_{\nu\mu}$. Sum the first two cyclic metric-derivative equations and subtract the third to obtain
$$
\Gamma^\rho_{\mu\nu}=\tfrac12g^{\rho\lambda}(\partial_\mu g_{\lambda\nu}+\partial_\nu g_{\lambda\mu}-\partial_\lambda g_{\mu\nu}).
$$
> [!definition] Definition
> - Define $[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma$ in a coordinate basis.
> - Expand both derivatives to get $\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}$.
> - Tensoriality follows from the cancellation of derivatives of $V$ in the commutator. $R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu}$ and $R=g^{\sigma\nu}R_{\sigma\nu}$.

> [!example] A cancellation in a flat chart · 🔵 Extra beyond
> - In flat polar coordinates $\Gamma^r_{\theta\theta}=-r$ and $\Gamma^\theta_{r\theta}=1/r$.
> - Then
>
>   $$
>   \begin{aligned}
>   R^r{}_{\theta r\theta}&=(-1)-(-r)(1/r)\\
>   &=0
>   \end{aligned}.
>   $$
> - The apparent bending of basis arrows is a coordinate effect.

> [!example] Sphere at the equator · 🔵 Extra beyond
> - For $ds^2=R_0^2(d\theta^2+\sin^2\theta\,d\phi^2)$ one finds $R^\theta{}_{\phi\theta\phi}=\sin^2\theta$. Divide $R_{\theta\phi\theta\phi}$ by $\det g$ to get $1/R_0^2$.
> - If $R_0=2\,\mathrm m$ the intrinsic Gaussian curvature is $0.25\,\mathrm{m^{-2}}$.


![[fig_dm19_curvature.png|650]]
*Christoffel symbols can be nonzero in flat polar coordinates. Intrinsic curvature distinguishes the plane from a sphere.*

### Derive the connection formula from three copies of compatibility

> [!derivation] Derivation
> **1.** Metric compatibility gives
>
> $$
> \partial_\mu g_{\nu\lambda}=\Gamma^\sigma_{\mu\nu}g_{\sigma\lambda}+\Gamma^\sigma_{\mu\lambda}g_{\nu\sigma}.
> $$
>
> - Write the corresponding equation with $\mu$ and $\nu$ interchanged, then the equation with $\lambda$ as the derivative index.
> - Add the first two and subtract the third. Lower-index symmetry of the torsion-free connection cancels four terms and leaves $2g_{\lambda\sigma}\Gamma^\sigma_{\mu\nu}$.
> - Raising $\lambda$ gives the stated formula.
>
> **2.** Each premise is doing work: different torsion or nonmetric transport would define a different connection.

### Read curvature without coordinate intuition alone

- For sphere metric $R_0^2\operatorname{diag}(1,\sin^2\theta)$ the varying entry gives $\Gamma^\theta_{\phi\phi}=-\sin\theta\cos\theta$ and $\Gamma^\phi_{\theta\phi}=\cot\theta$.
- In $R^\theta{}_{\phi\theta\phi}$ the derivative term is $\sin^2\theta-\cos^2\theta$. The connection product contributes $+\cos^2\theta$, giving $\sin^2\theta$.
- The constant $R_0$ cancels from connection coefficients but re-enters the invariant $K=R_{\theta\phi\theta\phi}/\det g=1/R_0^2$ through metric contractions.
- At a coordinate pole use a different chart rather than substituting the singular decomposition into the connection.

> [!intuition] An angular deficit measures path dependence
> - Transport a vector around a small closed loop. On the plane it returns with the same direction. On a curved sphere its orientation changes by an amount proportional to curvature times enclosed area for a small loop.
> - The result refers to the same tangent space at the start and end.

> [!pitfall] A connection coefficient is not a tensor component
> - It includes a coordinate grid change and can be set to zero at a point by an appropriate coordinate choice for the Levi-Civita connection.
> - Curvature combines derivatives and products so those artificial terms cancel. A single zero of $\Gamma$ cannot establish zero curvature.

> [!connection] Three applications use the same ingredients
> [[GR03 Geodesics Curvature and Geodesic Deviation]] measures curvature using relative motion. [[GR04 Einstein Equation and the Newtonian Limit]] contracts curvature and relates it to stress–energy. [[QF10 Yang–Mills Fields and Gauge Fixing]] compares transport in an internal vector space.

### Verify intrinsic curvature on a sphere without embedding it in space

<span class="scope-extra-book">extra · book</span> *Coordinate calculation using the curvature convention in GR03*

- On a sphere of radius $a$, measure distances along a meridian and then around a parallel. The resulting metric is $ds^2=a^2d\theta^2+a^2\sin^2\theta\,d\phi^2$.
- Its inverse has diagonal entries $1/a^2$ and $1/(a^2\sin^2\theta)$.
- Only $g_{\phi\phi}$ has a nonzero derivative,

  $$
  \partial_\theta g_{\phi\phi}=2a^2\sin\theta\cos\theta.
  $$
- The connection formula therefore gives $\Gamma^\theta_{\phi\phi}=-\sin\theta\cos\theta$ and $\Gamma^\phi_{\theta\phi}=\Gamma^\phi_{\phi\theta}=\cot\theta$.
- Polar coordinates in a *plane* also have nonzero connection coefficients, so this alone proves nothing about intrinsic curvature.

- Compute the component defined by

  $$
  [\nabla_\theta,\nabla_\phi]v^\theta=R^\theta{}_{\sigma\theta\phi}v^\sigma.
  $$
- For $\sigma=\phi$, the derivative terms reduce to $\partial_\theta\Gamma^\theta_{\phi\phi}=\sin^2\theta-\cos^2\theta$.
- The surviving product term is

  $$
  -\Gamma^\theta_{\phi\phi}\Gamma^\phi_{\theta\phi}=+\cos^2\theta.
  $$
- Thus $R^\theta{}_{\phi\theta\phi}=\sin^2\theta$. Lowering the first index gives $R_{\theta\phi\theta\phi}=a^2\sin^2\theta$.
- Sectional curvature divides this by the squared area of the coordinate parallelogram,

  $$
  g_{\theta\theta}g_{\phi\phi}-g_{\theta\phi}^2=a^4\sin^2\theta.
  $$
- The invariant result is $K=1/a^2$, constant even at a pole by continuity. In two dimensions tracing twice counts the single tangent plane twice, giving $R=2K$.

> [!intuition] A pair of meridians measures that same number
> - Launch two meridians at a small angular difference $\delta\phi$ from the north pole. At distance $s=a\theta$ their separation is $\xi(s)=a\sin(s/a)\delta\phi$ to first order.
> - Two derivatives give $\xi''=-\xi/a^2=-K\xi$. Watching two nearby straightest paths first spread and then meet measures the curvature computed from the metric.

- The sign follows the stated ordering of the curvature commutator. Global topology cannot in general be inferred from one local component.
- Such classification is outside this local geometry calculation.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Tangent spaces"] --> B
  B["Metric"] --> C
  C["Connection"] --> D["Curvature and parallel transport"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> A metric compares vectors at a point. A connection differentiates and transports between nearby points. The curvature tensor tests whether parallel transport depends on the path.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What tensor equation defines metric compatibility?
2. A flat plane uses a polar chart. Is $\Gamma^r_{\theta\theta}$ zero?

> [!solution]- Solutions
> 1. $\nabla_\lambda g_{\mu\nu}=0$.
> 2. It is $-r$ in this chart, though the curvature vanishes.

### Guided problem · Check a flat connection in a non-Cartesian chart

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

For $ds^2=dr^2+r^2d\theta^2$ on a punctured plane, find $\Gamma^\theta_{r\theta}$ and compute $R^r{}_{\theta r\theta}$. State which step fails if you try to use the same coordinate formula directly at the origin.

> [!solution]- Worked solution
> 1. The inverse metric entries are $1$ and $r^{-2}$. The only derivative of a metric entry is $\partial_r g_{\theta\theta}=2r$. Thus $\Gamma^\theta_{r\theta}=\tfrac12r^{-2}(2r)=1/r$ and $\Gamma^r_{\theta\theta}=-r$.
> 2. The relevant derivative term is $\partial_r\Gamma^r_{\theta\theta}=-1$. The product term contributes $-\Gamma^r_{\theta\theta}\Gamma^\theta_{r\theta}=+1$. Their sum is zero. A nonzero connection coefficient can therefore coexist with flat geometry.
> 3. At $r=0$ the chart Jacobian vanishes and the angular coordinate loses its meaning. One cannot invert its metric component matrix there. Returning to Cartesian coordinates establishes regularity of the underlying plane.
>
> **Final check.** The coordinate cancellation and the Cartesian calculation agree on the tensor even though the connection coefficients differ.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/tensors.pdf#page=14|Avtar handbook, Christoffel symbols and the covariant derivative (geom.covariant-derivative), PDF p. 14]]
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=49|Avtar handbook, Riemann curvature (geom.riemann-curvature), PDF p. 49]]
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]], `2–3. Lorentzian extension, conventions and examples.

