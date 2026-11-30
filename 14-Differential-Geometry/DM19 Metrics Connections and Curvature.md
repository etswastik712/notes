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

A metric $g$ pairs two vectors at the same point. Its components transform with two inverse Jacobians, $g'_{\alpha\beta}=(\partial x^\mu/\partial x'^\alpha)(\partial x^\nu/\partial x'^\beta)g_{\mu\nu}$. Consequently $g_{\mu\nu}v^\mu w^\nu$ is a scalar. A Riemannian metric is positive definite. Lorentzian metrics use one opposite-sign direction and describe light cones. For a positive-definite metric the volume element is $\sqrt{\det g}\,d^nx$, and in Lorentzian coordinates it is $\sqrt{|\det g|}\,d^nx$.

> [!intuition] Components depend on the grid
> At large radius, a tiny change of polar angle covers a longer arc. The factor $r^2$ in $ds^2=dr^2+r^2d\theta^2$ corrects that variation. It does not bend the plane.

## The metric selects a torsion-free connection

<span class="scope-extra-book">extra · book</span> *Carroll `2–3; Avtar geom.metric-tensor, geom.covariant-derivative and geom.riemann-curvature*

Set $\nabla_\mu V^\rho=\partial_\mu V^\rho+\Gamma^\rho_{\mu\sigma}V^\sigma$. The covector sign is reversed to make $\nabla_\mu(A_\rho V^\rho)=\partial_\mu(A_\rho V^\rho)$. Impose $\nabla g=0$ and $\Gamma^\rho_{\mu\nu}=\Gamma^\rho_{\nu\mu}$. Sum the first two cyclic metric-derivative equations and subtract the third to obtain
$$
\Gamma^\rho_{\mu\nu}=\tfrac12g^{\rho\lambda}(\partial_\mu g_{\lambda\nu}+\partial_\nu g_{\lambda\mu}-\partial_\lambda g_{\mu\nu}).
$$
Define $[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma$ in a coordinate basis. Expand both derivatives to get $\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}$. Tensoriality follows from the cancellation of derivatives of $V$ in the commutator. $R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu}$ and $R=g^{\sigma\nu}R_{\sigma\nu}$.

> [!example] A cancellation in a flat chart · 🔵 Extra beyond
> In flat polar coordinates $\Gamma^r_{\theta\theta}=-r$ and $\Gamma^\theta_{r\theta}=1/r$. Then $R^r{}_{\theta r\theta}=(-1)-(-r)(1/r)=0$. The apparent bending of basis arrows is a coordinate effect.

> [!example] Sphere at the equator · 🔵 Extra beyond
> For $ds^2=R_0^2(d\theta^2+\sin^2\theta\,d\phi^2)$ one finds $R^\theta{}_{\phi\theta\phi}=\sin^2\theta$. Divide $R_{\theta\phi\theta\phi}$ by $\det g$ to get $1/R_0^2$. If $R_0=2\,\mathrm m$ the intrinsic Gaussian curvature is $0.25\,\mathrm{m^{-2}}$.


![[fig_dm19_curvature.png|650]]
*Christoffel symbols can be nonzero in flat polar coordinates. Intrinsic curvature distinguishes the plane from a sphere.*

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

> [!example]- Solutions
> 1. $\nabla_\lambda g_{\mu\nu}=0$.
> 2. It is $-r$ in this chart, though the curvature vanishes.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/tensors.pdf#page=14|Avtar handbook, Christoffel symbols and the covariant derivative (geom.covariant-derivative), PDF p. 14]]
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=49|Avtar handbook, Riemann curvature (geom.riemann-curvature), PDF p. 49]]
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]], `2–3. Lorentzian extension, conventions and examples.

