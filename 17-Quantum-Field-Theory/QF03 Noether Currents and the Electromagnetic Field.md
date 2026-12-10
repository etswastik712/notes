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

> [!intuition] Starting point
> - A transformation changes a candidate field history. A symmetry means its action changes at most by a boundary term.
> - Follow that change to discover which quantity can cross the boundary of a small region. A gauge change can instead describe exactly the same physical history with other potential values.

> [!key] After this chapter you can
> - Derive a conserved current and distinguish local conservation from constant total charge.
> - Vary the electromagnetic potential and count its physical polarisations.
> - Explain why a covariant derivative is needed for a local phase transformation.

> [!definition] Definition · Global symmetry and current
> A global transformation uses the same parameter at every event. A current is a density and its flux packaged into $j^\mu$. Its divergence measures local production.

> [!assumption] Assumption · Boundary data
> Vary smooth fields with a fixed boundary or compact support. When translating a local continuity law into conservation of a total charge, also account for the flux through the boundary.

## From symmetry to a conserved current

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

With $\delta\phi_a=\epsilon X_a$ and $\delta\mathcal L=\epsilon\partial_\mu K^\mu$, expand the change using the product rule:
$$
\frac{\delta\mathcal L}{\epsilon}
=\left(\frac{\partial\mathcal L}{\partial\phi_a}-\partial_\mu\Pi_a^\mu\right)X_a+
\partial_\mu(\Pi_a^\mu X_a).
$$
- The first term vanishes on a solution. Therefore $j^\mu=\Pi_a^\mu X_a-K^\mu$ is a [[Noether Current]] with $\partial_\mu j^\mu=0$.
- Integrate over a region $V$ to get

  $$
  \dot Q_V=-\oint_{\partial V}\mathbf j\cdot d\mathbf A.
  $$
- With periodic boundaries or sufficient decay, $Q$ is constant. A finite subregion can lose charge to its neighbours.

For a complex scalar $\mathcal L=\partial_\mu\phi^*\partial^\mu\phi-m^2|\phi|^2$ choose $\delta\phi=-i\epsilon\phi$, $\delta\phi^*=i\epsilon\phi^*$. Vary $\phi$ and $\phi^*$ independently, equivalent to varying the two real components. Then
$$
j^\mu=i\left(\phi^*\partial^\mu\phi-\phi\partial^\mu\phi^*\right).
$$
- An overall sign tracks the chosen phase generator. A real scalar has no such continuous phase rotation. A two-component real field with this Lagrangian has the same symmetry as the complex field.

> [!intuition] A conserved current is a delivery ledger
> - Charge in a region changes by its flow across the edge. The mathematics of inventory and flow is the same as the string energy balance.
> - The symmetry explains why there is a locally conserved quantity in the first place.

> [!example] Charge and energy of a rotating mode · 🔵 Extra beyond
> - In a periodic volume use $\phi=1.5e^{-2it}$ with $m=2$. Then $j^0=2m|\phi|^2=9$ and the energy density is $2m^2|\phi|^2=18$ in consistent scaled units.
> - Reverse the phase rotation and $j^0$ changes sign while energy stays $18$.

### An on-shell identity becomes an observable balance

“On shell” here means the classical field obeys its Euler–Lagrange equation. The variation formula can be tested on any candidate field before putting it on shell.

With $E_a=\partial\mathcal L/\partial\phi_a-\partial_\mu\Pi^\mu_a$, it reads $E_a X_a+\partial_\mu j^\mu=0$.

To see which part supplies the divergence, take a fixed-coordinate internal variation $\delta\phi_a=\epsilon X_a$ and write its symmetry variation as $\delta\mathcal L=\epsilon\partial_\mu K^\mu$. The product rule gives
$$
\begin{aligned}
\epsilon^{-1}\delta\mathcal L
&=\mathcal L_{,\phi_a}X_a+\Pi_a^\mu\partial_\mu X_a\\
&=(\mathcal L_{,\phi_a}-\partial_\mu\Pi_a^\mu)X_a+\partial_\mu(\Pi_a^\mu X_a),\\
j^\mu&=\Pi_a^\mu X_a-K^\mu,\qquad
\partial_\mu j^\mu=-E_aX_a .
\end{aligned}
$$
- The first equality uses the chain rule for a density depending on fields and first derivatives. Moving the symmetry divergence to the left defines the current.
- Only now set $E_a=0$ to obtain local conservation. If you add a symmetry-breaking source, the same calculation traces the lost charge to that term.

> [!derivation] Derivation · Expose a global current with a space-dependent test parameter
> **1.** Replace the constant by $\epsilon(x)$ for the derivation of a strict internal symmetry.
>
> **2.** The terms proportional to $\epsilon(x)$ cancel from the density variation, since a constant transformation was a symmetry.
>
> **3.** The new term is $\Pi_a^\mu X_a\partial_\mu\epsilon$.
>
> - With compact support integrate by parts to obtain $-\int\epsilon\,\partial_\mu j^\mu$. On an equation-of-motion solution the action is stationary for this admissible variation, so
>
>   $$
>   \partial_\mu j^\mu=0.
>   $$
> - Using a variable test parameter helps *identify* the current.
>
> **4.** It does not turn the global transformation into a gauge invariance of the original Lagrangian.

> [!example] An external perturbation changes the ledger · 🔵 Extra beyond
> - Add $J\phi+J^*\phi^*$ with the complex $J$ held fixed. The field equations become $(\Box+m^2)\phi=J^*$ and its conjugate.
> - The old current then has divergence $i(\phi^*J^*-\phi J)$, which equals $2\operatorname{Im}(\phi J)$.
> - A source transforms covariantly only if it is assigned its own transformation law. Holding it fixed models a system exchanging charge with an external drive.

## Translation symmetry and stress

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

- For an infinitesimal translation take $\delta\phi_a=\epsilon^\nu\partial_\nu\phi_a$ at fixed argument.
- If the Lagrangian has no explicit $x$ dependence,

  $$
  \delta\mathcal L=\epsilon^\nu\partial_\nu\mathcal L.
  $$
- The four Noether currents form $T^\mu{}_\nu=\Pi^\mu_a\partial_\nu\phi_a-\delta^\mu{}_\nu\mathcal L$. For the real scalar, $T^{00}=\tfrac12(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2)$ and $T^{i0}=-\partial_i\phi\,\dot\phi$.
- $T^{i0}$ is energy flow along direction $i$. $T^{ij}$ describes momentum flux and stress.

- The canonical tensor can differ from a symmetric tensor by an improvement (a divergence whose double divergence vanishes).
- Boundary behaviour determines whether both give the same integrated charges. The metric variation in [[GR04 Einstein Equation and the Newtonian Limit]] supplies the stress tensor that enters gravitation.

### Identify the space components by what crosses a surface

- For a symmetric stress tensor $T^{\mu\nu}$, the row index $\mu$ is the flux direction and $\nu$ labels the transported component.
- The divergence $\partial_\mu T^{\mu\nu}=0$ implies that a spatial integral of $T^{0\nu}$ changes only by the corresponding surface flux.
- For $\nu=0$, the canonical scalar expression gives energy density and flux consistent with the earlier string example.
- For $\nu=i$, use the same equation for momentum transport, which makes diagonal spatial components pressures in a fluid rest frame.

> [!intuition] A surface can feel momentum coming across it
> - A stream of balls hitting a wall exerts pressure because each impact transfers momentum. A field can exert pressure for the same reason.
> - The stress tensor records momentum across each orientation and also records the rate of energy flow.

- The canonical tensor changes if the Lagrangian changes by a total divergence.
- One familiar gauge-invariant electromagnetic choice in mostly-minus signature is

  $$
  T^{\mu\nu}=-F^{\mu\alpha}F^\nu{}_\alpha+\eta^{\mu\nu}F^{\alpha\beta}F_{\alpha\beta}/4.
  $$
- With $F^{\alpha\beta}F_{\alpha\beta}=2(\mathbf B^2-\mathbf E^2)$, its $T^{00}$ is $(\mathbf E^2+\mathbf B^2)/2$, and $T^{i0}$ gives the Poynting flux.
- Its divergence is $-F^{\nu\alpha}j_\alpha$ by Maxwell's equation and the cyclic identity. The sign balances the energy–momentum given to matter.

> [!example] A wave transports both joules and momentum · 🔵 Extra beyond
> - For a rationalised plane wave with $E_x=B_y=2\cos(kz-\omega t)$ in natural units, $T^{00}=4\cos^2(kz-\omega t)$ and $T^{z0}=4\cos^2(kz-\omega t)$.
> - Both average to $2$ in the corresponding field units. Their equality expresses transport at $c=1$. Add a counterpropagating wave of the same amplitude.
> - The average energy density doubles while the time-averaged Poynting flux cancels.

## Maxwell's action and its constraint

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

- Set $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ and $\mathcal L=-F_{\mu\nu}F^{\mu\nu}/4-j^\mu A_\mu$ in rationalised natural units.
- The variation of the quadratic term is $-F^{\mu\nu}\partial_\mu\delta A_\nu$ by antisymmetry. Integrate by parts with fixed boundary variations.
- The coefficient of $\delta A_\nu$ is $\partial_\mu F^{\mu\nu}-j^\nu$, so $\partial_\mu F^{\mu\nu}=j^\nu$. The other Maxwell equations follow from $\partial_{[\rho}F_{\mu\nu]}=0$ because derivatives commute.
- Differentiating the sourced equation enforces $\partial_\nu j^\nu=0$.

- For $A_\mu\mapsto A_\mu+\partial_\mu\chi$, $F_{\mu\nu}$ stays unchanged. The source term changes by a boundary term when $\partial_\mu j^\mu=0$.
- Gauss's law is the equation for $A_0$: $\mathcal L$ contains no $\partial_t A_0$ and the corresponding canonical momentum vanishes.
- The mechanical rule of solving all momenta for all velocities fails here. The Lorenz condition $\partial_\mu A^\mu=0$ gives $\Box A^\nu=j^\nu$ and leaves residual freedom $\Box\chi=0$.

> [!intuition] Many potential descriptions specify the same field
> - A gauge transformation changes coordinates used for the description of a field. The electric and magnetic fields stay fixed.
> - In free vacuum, a plane wave along $z$ can be represented with $A^0=A^z=0$, leaving the two transverse polarisations.
> - It still carries energy.

![[fig_qf03_polarisation.png|680]]
*The electric and magnetic fields are transverse to the direction of energy transport. Changing the potentials by a smooth gauge transformation leaves the plotted fields unchanged.*

> [!example] Count components for a vacuum wave · 🔵 Extra beyond
> - For $k^\mu=(5,0,0,5)$ the Lorenz condition on a polarisation vector is $\varepsilon^0=\varepsilon^3$. A gauge shift $\varepsilon^\mu\mapsto\varepsilon^\mu+\alpha k^\mu$ with $\alpha=-\varepsilon^0/5$ eliminates both.
> - $\varepsilon^1$ and $\varepsilon^2$ remain independent.

### Recover the four Maxwell equations and identify which ones contain dynamics

<span class="scope-extra-book">extra · book</span> *Maxwell theory in Heaviside–Lorentz units, $c=1$, signature $(+---)$*

> [!proposition] Proposition · Maxwell evolution preserves Gauss's constraint
> For smooth potentials and a conserved prescribed source, the field action gives the sourced Maxwell equations. Its constraint then holds on every evolved time slice if it holds initially.

> [!intuition] A longitudinal mode has a different job in a charged region
> - In a vacuum plane wave Gauss's law reads $\mathbf k\cdot\mathbf E=0$. With charge present the same component of $\mathbf E$ is fixed by the charge distribution.
> - A static Coulomb field can carry energy even though there is no third freely propagating photon polarisation.

> [!derivation]+ Derivation · Maxwell evolution preserves Gauss's constraint
>
> **1. Specify the potentials and the allowed variations.**
>
> - What does varying four potentials actually predict in a lab? Write $A^\mu=(V,\mathbf A)$ and $J^\mu=(\rho,\mathbf J)$.
> - Define $\mathbf E=-\nabla V-\partial_t\mathbf A$ and $\mathbf B=\nabla\times\mathbf A$. The Maxwell Lagrangian density with prescribed sources is $(E^2-B^2)/2-\rho V+\mathbf J\cdot\mathbf A$.
> - Each variation is easiest at fixed values of the other potential.
>
> **2. Vary the scalar potential.**
>
> - Vary $V$ by a smooth bump $h$. Then $\delta\mathbf E=-\nabla h$ and $\delta\mathbf B=0$. Moving the spatial derivative off $h$ leaves $(\nabla\cdot\mathbf E-\rho)h$ under the integral.
> - Arbitrary $h$ therefore gives Gauss's law. There is no $\dot V$ in the Lagrangian and hence no independent momentum conjugate to $V$.
>
> **3. Vary the vector potential.**
>
> - Vary $\mathbf A$ by $\mathbf a$. The integrand changes by $-\mathbf E\cdot\partial_t\mathbf a-\mathbf B\cdot(\nabla\times\mathbf a)+\mathbf J\cdot\mathbf a$.
> - Integrating by parts gives $(\partial_t\mathbf E-\nabla\times\mathbf B+\mathbf J)\cdot\mathbf a$. Vanishing for all $\mathbf a$ yields Ampère–Maxwell evolution.
>
> **4. Recover the geometric identities.**
>
> - Take a divergence and a curl of the *definitions* of $\mathbf B$ and $\mathbf E$. Commuting smooth partial derivatives gives $\nabla\cdot\mathbf B=0$ and $\nabla\times\mathbf E=-\partial_t\mathbf B$.
> - These two relations already hold for any smooth potentials in this patch. Their different origin explains how one variation can recover all the required physics.
>
> **5. Test propagation of the constraint.**
>
> - Check consistency over time.
> - Taking the divergence of Ampère–Maxwell gives
>
>   $$
>   \partial_t\nabla\cdot\mathbf E=-\nabla\cdot\mathbf J.
>   $$
> - A charge-conserving source satisfies $\dot\rho=-\nabla\cdot\mathbf J$, so $\partial_t(\nabla\cdot\mathbf E-\rho)=0$.
> - A constraint imposed on the initial slice survives evolution. If a proposed external source creates isolated charge, no choice of gauge repairs the inconsistency.

**Scope.** This argument assumes potentials exist on the region being used and boundary variations vanish. The global patching of potentials in magnetic monopole backgrounds is outside this derivation.

## From a global phase to local gauge coupling

<span class="scope-extra-book">extra · book</span> *Franklin §3.3–3.7; Schwartz ch. 3; Avtar var.noether-theorem and geom.hodge-star-maxwell*

- If $\phi'=e^{iq\chi(x)}\phi$, $\partial_\mu\phi'$ includes $iq(\partial_\mu\chi)\phi'$ in addition to the transformed derivative.
- Define $D_\mu=\partial_\mu-iq A_\mu$ and let $A_\mu'=A_\mu+\partial_\mu\chi$. The two extra terms cancel, leaving $D_\mu'\phi'=e^{iq\chi}D_\mu\phi$.
- The kinetic density $(D_\mu\phi)^*D^\mu\phi$ is locally invariant.
- Also $[D_\mu,D_\nu]\phi=-iqF_{\mu\nu}\phi$, which foreshadows curvature in [[QF10 Yang–Mills Fields and Gauge Fixing]] and [[DM19 Metrics Connections and Curvature]].

> [!pitfall] A local gauge parameter can vary throughout spacetime
> - The ordinary current above came from a global symmetry with one constant parameter. Local redundancy yields differential identities and constraints.
> - The Gauss constraint and boundary flux matter when interpreting the physical charge of a gauge theory.

## Check what gauge invariance tells you before counting anything

<span class="scope-extra-book">extra · book</span> *Franklin §§3.6–3.7; Schwartz §§8.3–8.4*

> [!derivation] Derivation
> **1.** The electromagnetic action with no external current is unchanged for every smooth compactly supported $\chi(x)$ under $\delta A_\nu=\partial_\nu\chi$.
>
> **2.** Integrating its general variation by parts gives
> $$
> 0=\delta S=\int E_A^\nu\partial_\nu\chi\,d^4x=-\int\chi\,\partial_\nu E_A^\nu\,d^4x .
> $$
> Because $\chi$ is arbitrary, $\partial_\nu E_A^\nu\equiv0$ even off shell. Directly, $E_A^\nu=\partial_\mu F^{\mu\nu}$ and two commuting derivatives annihilate the antisymmetric $F$.
>
> **3.** This is an example of the differential identities associated with a local symmetry.
>
> **4.** When there are charged dynamical fields, their own Euler–Lagrange expressions enter the identity.
>
> **5.** For a prescribed current, gauge invariance constrains it to be conserved.

> [!intuition] Different potentials can label the same point in the physical state space
> - The global charge rotation of a free complex scalar connects configurations with the same energy. Adding a gradient to $A_\mu$ describes the same electric and magnetic fields with new potential values.
> - Count what can be measured after imposing the gauge constraint.

### Count physical waves from initial data

- In vacuum $\nabla\cdot\mathbf E=0$ and $\nabla\cdot\mathbf B=0$. For a Fourier mode with nonzero $\mathbf k$, these constrain both fields to its perpendicular plane.
- The curl equations link $\mathbf B$ to $\mathbf k\times\mathbf E/\omega$, so two independent electric polarisation amplitudes suffice.
- In the potential treatment the Lorenz constraint and residual plane-wave gauge transformation remove the same two components.
- The Gauss equation is an initial constraint and conserved source evolution preserves it. Taking the divergence of the Ampère law gives $\partial_t(\nabla\cdot\mathbf E-\rho)=0$ when the charge satisfies continuity.

> [!pitfall] A gauge condition by itself does not impose the source equations
> - $\partial_\mu A^\mu=0$ is a convenient representative choice. The wave equation, constraints and boundary conditions still specify the field.
> - Residual transformations that solve $\Box\chi=0$ can act within the same gauge condition.

> [!connection] Which parts return later?
> [[ED04 Conservation Laws - Energy, Momentum, Angular Momentum]] uses the same electromagnetic fluxes. [[QF10 Yang–Mills Fields and Gauge Fixing]] replaces the scalar phase generator by matrices and retains both transport and constraint ideas. [[GR04 Einstein Equation and the Newtonian Limit]] uses a stress tensor from metric variation as its source.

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
> - A continuous global symmetry gives a current conserved on solutions. Translation currents constitute the canonical stress tensor.
> - Gauge freedom and the Gauss constraint remove unphysical components. A covariant derivative compensates a change of local phase.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Show directly that the complex scalar current is conserved in the free theory.
2. Show that $F_{\mu\nu}$ and the sourced Maxwell equations are unchanged under a gauge transformation.

> [!solution]- Solutions
> 1. The derivative cross terms cancel. The divergence reduces to $i(\phi^*\Box\phi-\phi\Box\phi^*)=0$ by the two free equations.
> 2. The change is $\partial_\mu\partial_\nu\chi-\partial_\nu\partial_\mu\chi=0$. The field equations depend on $F$ and the unchanged conserved source.

### Guided problem · Incident and reflected energy as a flux ledger

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Two vacuum electromagnetic waves of angular frequency $\omega$ go in opposite directions along $z$. The right-going wave has electric amplitude $E_+$ and the left-going wave $E_-$, both polarised along $x$.
- Derive the time-averaged energy flux and explain how the standing-wave limit can support stress without through-flow.

> [!solution]- Worked solution
> 1. Write $E_x=E_+\cos(kz-\omega t)+E_-\cos(kz+\omega t)$. For a right mover $B_y=E_x$ in natural units when considering that wave alone. For a left mover the magnetic sign flips since $\mathbf E\times\mathbf B$ points along its propagation. Thus $B_y=E_+\cos(kz-\omega t)-E_-\cos(kz+\omega t)$.
> 2. For $S_z=E_xB_y$, the cross terms cancel. Time averaging gives $\langle S_z\rangle=(E_+^2-E_-^2)/2$. For energy density $(E_x^2+B_y^2)/2$, cross terms again cancel, giving mean $(E_+^2+E_-^2)/2$. Sum energies and subtract directional fluxes.
> 3. For equal amplitudes the flux average is zero and the fields still carry mean energy density $E_+^2$. The $zz$ stress entry for transverse fields is the energy density in this configuration. A surface can therefore experience momentum transfer even when the average net energy flow through the whole standing pattern is zero.
>
> **Final check.** For $E_+=3,E_-=1$ the mean flux and energy density are $4$ and $5$ respectively in consistent units. Their ratio is below one, as expected for a mixture of opposite directions.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Can a continuous phase current have a negative local charge density for a free complex field? Use $\phi=Ae^{+iEt}$ with the convention of the text.
2. In vacuum choose $\mathbf A=\nabla f$ and $V=-\partial_t f$ for smooth $f$. Can the resulting fields give a detector a kick?
3. What if the external charge in a closed box increases at a rate $I$ while every component of current is set to zero?

> [!derivation]- Reasoning and checks
> 1. Substituting $\partial_t\phi=iE\phi$ gives
>
> $$
> j^0=i(2iE)|A|^2=-2E|A|^2.
> $$
>
> Reversing the frequency sign reverses the charge. $j^0$ measures signed phase charge, so it need not be a positive probability density.
> 2. The curl of a gradient vanishes and the two contributions to $\mathbf E$ cancel by commutation of derivatives. Both fields vanish, hence so does the Lorentz force. A large potential in one gauge can describe the same local measurement as the zero potential.
> 3. Integrate the proposed continuity law over the box. Its left side is $I$ and its outward current integral is zero. The time derivative of Gauss's law contradicts Ampère–Maxwell evolution. The external-source specification must supply an inward current or conserve total charge.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Joel Franklin - Classical Field Theory (2017).pdf|Franklin]], §§3.3–3.7, printed pp. 89–104. Noether currents, stress tensor and field sources.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]], ch. 3, classical fields and gauge invariance.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/calculus-of-variations/variational-mechanics.pdf#page=6|Avtar, Noether's theorem (var.noether-theorem), PDF p. 6]]. [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/forms.pdf#page=26|Maxwell and the Hodge star (geom.hodge-star-maxwell), PDF p. 26]].

