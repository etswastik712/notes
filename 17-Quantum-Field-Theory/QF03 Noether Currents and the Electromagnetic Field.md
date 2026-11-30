---
title: "QF03 Noether Currents and the Electromagnetic Field"
subject: qft
type: chapter
chapter: 3
part: "I · Classical field theory"
depth: "QFT I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF01 From Oscillators to Classical Fields]]","[[CM03 Symmetries, Noether's Theorem and Conservation Laws]]","[[ED08 Potentials and Gauge Transformations]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF03 Noether Currents and the Electromagnetic Field

◀ [[QF02 Relativistic Fields Modes and Propagators]] · [[Quantum Field Theory - Course Map]] · [[QF04 Quantising the Free Scalar Field]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Continuous global symmetries, the stress tensor, Maxwell action, Gauss constraint, gauge freedom and local phase coupling.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive a conserved current and distinguish local conservation from constant total charge.
> - Vary the electromagnetic potential and count its physical polarisations.
> - Explain why a covariant derivative is needed for a local phase transformation.

## From symmetry to a conserved current

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

With $\delta\phi_a=\epsilon X_a$ and $\delta\mathcal L=\epsilon\partial_\mu K^\mu$, expand the change using the product rule:
$$
\frac{\delta\mathcal L}{\epsilon}
=\left(\frac{\partial\mathcal L}{\partial\phi_a}-\partial_\mu\Pi_a^\mu\right)X_a+
\partial_\mu(\Pi_a^\mu X_a).
$$
The first term vanishes on a solution. Therefore $j^\mu=\Pi_a^\mu X_a-K^\mu$ is a [[Noether Current]] with $\partial_\mu j^\mu=0$. Integrate over a region $V$ to get $\dot Q_V=-\oint_{\partial V}\mathbf j\cdot d\mathbf A$. With periodic boundaries or sufficient decay, $Q$ is constant. A finite subregion can lose charge to its neighbours.

For a complex scalar $\mathcal L=\partial_\mu\phi^*\partial^\mu\phi-m^2|\phi|^2$ choose $\delta\phi=-i\epsilon\phi$, $\delta\phi^*=i\epsilon\phi^*$. Vary $\phi$ and $\phi^*$ independently, equivalent to varying the two real components. Then
$$
j^\mu=i\left(\phi^*\partial^\mu\phi-\phi\partial^\mu\phi^*\right).
$$
An overall sign tracks the chosen phase generator. A real scalar has no such continuous phase rotation. A two-component real field with this Lagrangian has the same symmetry as the complex field.

> [!intuition] A conserved current is a delivery ledger
> Charge in a region changes by its flow across the edge. The mathematics of inventory and flow is the same as the string energy balance. The symmetry explains why there is a locally conserved quantity in the first place.

> [!example] Charge and energy of a rotating mode · 🔵 Extra beyond
> In a periodic volume use $\phi=1.5e^{-2it}$ with $m=2$. Then $j^0=2m|\phi|^2=9$ and the energy density is $2m^2|\phi|^2=18$ in consistent scaled units. Reverse the phase rotation and $j^0$ changes sign while energy stays $18$.

## Translation symmetry and stress

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

For an infinitesimal translation take $\delta\phi_a=\epsilon^\nu\partial_\nu\phi_a$ at fixed argument. If the Lagrangian has no explicit $x$ dependence, $\delta\mathcal L=\epsilon^\nu\partial_\nu\mathcal L$. The four Noether currents form $T^\mu{}_\nu=\Pi^\mu_a\partial_\nu\phi_a-\delta^\mu{}_\nu\mathcal L$. For the real scalar, $T^{00}=\tfrac12(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2)$ and $T^{i0}=-\partial_i\phi\,\dot\phi$. $T^{i0}$ is energy flow along direction $i$. $T^{ij}$ describes momentum flux and stress.

The canonical tensor can differ from a symmetric tensor by an improvement (a divergence whose double divergence vanishes). Boundary behaviour determines whether both give the same integrated charges. The metric variation in [[GR04 Einstein Equation and the Newtonian Limit]] supplies the stress tensor that enters gravitation.

## Maxwell's action and its constraint

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

Set $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ and $\mathcal L=-F_{\mu\nu}F^{\mu\nu}/4-j^\mu A_\mu$ in rationalised natural units. The variation of the quadratic term is $-F^{\mu\nu}\partial_\mu\delta A_\nu$ by antisymmetry. Integrate by parts with fixed boundary variations. The coefficient of $\delta A_\nu$ is $\partial_\mu F^{\mu\nu}-j^\nu$, so $\partial_\mu F^{\mu\nu}=j^\nu$. The other Maxwell equations follow from $\partial_{[\rho}F_{\mu\nu]}=0$ because derivatives commute. Differentiating the sourced equation enforces $\partial_\nu j^\nu=0$.

For $A_\mu\mapsto A_\mu+\partial_\mu\chi$, $F_{\mu\nu}$ stays unchanged. The source term changes by a boundary term when $\partial_\mu j^\mu=0$. Gauss's law is the equation for $A_0$: $\mathcal L$ contains no $\partial_t A_0$ and the corresponding canonical momentum vanishes. The mechanical rule of solving all momenta for all velocities fails here. The Lorenz condition $\partial_\mu A^\mu=0$ gives $\Box A^\nu=j^\nu$ and leaves residual freedom $\Box\chi=0$.

> [!intuition] Many potential descriptions specify the same field
> A gauge transformation changes coordinates used for the description of a field. The electric and magnetic fields stay fixed. In free vacuum, a plane wave along $z$ can be represented with $A^0=A^z=0$, leaving the two transverse polarisations. It still carries energy.

![[fig_qf03_polarisation.png|680]]
*The electric and magnetic fields are transverse to the direction of energy transport. Changing the potentials by a smooth gauge transformation leaves the plotted fields unchanged.*

> [!example] Count components for a vacuum wave · 🔵 Extra beyond
> For $k^\mu=(5,0,0,5)$ the Lorenz condition on a polarisation vector is $\varepsilon^0=\varepsilon^3$. A gauge shift $\varepsilon^\mu\mapsto\varepsilon^\mu+\alpha k^\mu$ with $\alpha=-\varepsilon^0/5$ eliminates both. $\varepsilon^1$ and $\varepsilon^2$ remain independent.

## From a global phase to local gauge coupling

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

If $\phi'=e^{iq\chi(x)}\phi$, $\partial_\mu\phi'$ includes $iq(\partial_\mu\chi)\phi'$ in addition to the transformed derivative. Define $D_\mu=\partial_\mu-iq A_\mu$ and let $A_\mu'=A_\mu+\partial_\mu\chi$. The two extra terms cancel, leaving $D_\mu'\phi'=e^{iq\chi}D_\mu\phi$. The kinetic density $(D_\mu\phi)^*D^\mu\phi$ is locally invariant. Also $[D_\mu,D_\nu]\phi=-iqF_{\mu\nu}\phi$, which foreshadows curvature in [[QF10 Yang–Mills Fields and Gauge Fixing]] and [[DM19 Metrics Connections and Curvature]].

> [!pitfall] A local gauge parameter can vary throughout spacetime
> The ordinary current above came from a global symmetry with one constant parameter. Local redundancy yields differential identities and constraints. The Gauss constraint and boundary flux matter when interpreting the physical charge of a gauge theory.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Global phase"] --> B["Charge current"]
  C["Translations"] --> D["Stress tensor"]
  E["Potential"] --> F["Field tensor"]
  G["Local phase"] --> H["Covariant derivative"]
  H --> F
  F --> I["Gauss constraint and transverse waves"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> A continuous global symmetry gives a current conserved on solutions. Translation currents constitute the canonical stress tensor. Gauge freedom and the Gauss constraint remove unphysical components. A covariant derivative compensates a change of local phase.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Show directly that the complex scalar current is conserved in the free theory.
2. Show that $F_{\mu\nu}$ and the sourced Maxwell equations are unchanged under a gauge transformation.

> [!example]- Solutions
> 1. The derivative cross terms cancel. The divergence reduces to $i(\phi^*\Box\phi-\phi\Box\phi^*)=0$ by the two free equations.
> 2. The change is $\partial_\mu\partial_\nu\chi-\partial_\nu\partial_\mu\chi=0$. The field equations depend on $F$ and the unchanged conserved source.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Joel Franklin - Classical Field Theory (2017).pdf|Franklin]], `3.3–3.7, printed pp. 89–104. Noether currents, stress tensor and field sources.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]], ch. 3, classical fields and gauge invariance.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/calculus-of-variations/variational-mechanics.pdf#page=6|Avtar, Noether's theorem (var.noether-theorem), PDF p. 6]]. [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/forms.pdf#page=26|Maxwell and the Hodge star (geom.hodge-star-maxwell), PDF p. 26]].

