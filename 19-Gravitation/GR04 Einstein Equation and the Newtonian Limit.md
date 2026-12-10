---
title: "GR04 Einstein Equation and the Newtonian Limit"
subject: gravitation
type: chapter
chapter: 4
part: "II · Field equation and solutions"
depth: "GR I · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR03 Geodesics Curvature and Geodesic Deviation]]","[[QF03 Noether Currents and the Electromagnetic Field]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR04 Einstein Equation and the Newtonian Limit

◀ [[GR03 Geodesics Curvature and Geodesic Deviation]] · [[Gravitation - Course Map]] · [[GR05 Schwarzschild Geometry and Classical Tests]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Stress–energy, Bianchi identity, Einstein–Hilbert variation and the Poisson limit.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A metric tells rulers and clocks how to measure intervals. The next question runs in the opposite direction: given matter and stress, which metric is consistent with them?
> - Curvature is built from derivatives of the metric. Its geometric identities restrict which combinations can equal a conserved source.

> [!key] After this chapter you can
> - Explain why local stress–energy conservation constrains the curvature combination $G_{\mu\nu}$ on the other side of the field equation.
> - Recover Newtonian motion and Poisson's equation in the appropriate limit.

> [!definition] Definition · Ricci curvature and stress–energy
> Ricci curvature traces the Riemann tensor over one pair of indices. Stress–energy records energy density, momentum density and their fluxes in the observer's frame.

> [!postulate] Postulate · Gravitational dynamics
> Choose the Einstein–Hilbert action with cosmological constant, minimally coupled to matter. The Bianchi identity constrains its equations, while the Newtonian limit fixes the coupling strength.

## Matter carries energy and also stress

<span class="scope-extra-book">extra · book</span> *Schutz ch. 8; Carroll §4; Avtar geom.riemann-curvature*

- Use $(-+++)$ and $x^0=ct$. A perfect fluid with rest-frame energy density $\epsilon$ and pressure $p$ has $T_{\mu\nu}=(\epsilon+p)u_\mu u_\nu/c^2+pg_{\mu\nu}$.
- In its orthonormal rest frame, $T_{\hat0\hat0}=\epsilon$ and $T_{\hat i\hat j}=p\delta_{ij}$. Off-diagonal time–space components describe energy or momentum flow in a moving frame.
- The covariant conservation law is $\nabla_\mu T^{\mu\nu}=0$. It gives local balance, and additional symmetry is needed for a useful conserved integrated energy in a general curved spacetime.

The contraction of the differential Bianchi identity gives $\nabla_\mu(R^{\mu\nu}-\tfrac12g^{\mu\nu}R)=0$. This singles out the Einstein tensor $G_{\mu\nu}$ as the curvature combination compatible with that local conservation law. With cosmological constant $\Lambda$,
$$
G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}.
$$
The trace gives $R=4\Lambda-(8\pi G/c^4)T$. A trace-free stress tensor can still produce a nonzero Ricci tensor.

> [!intuition] A trace is a limited measurement
> - It sums diagonal contributions. A tensor may carry directional differences which vanish on taking that sum. Radiation and vacuum tidal fields illustrate two different ways a vanishing trace can leave measurable effects.

### Where does the one-half in the Einstein tensor come from?

<span class="scope-extra-book">extra · book</span> *Contracting the curvature identities · Levi-Civita connection*

> [!theorem] Theorem · Contracted Bianchi identity
> For the Levi-Civita connection the Einstein tensor has identically zero covariant divergence, independently of the matter equations.

> [!intuition] A geometric consistency test, before solving anything
> - If the field equation were simply $R_{\mu\nu}=\kappa T_{\mu\nu}$, conserved matter would force $\nabla_\lambda R=0$.
> - Matter with varying trace would then be artificially excluded. The trace term removes this unintended restriction while retaining the directional information in Ricci curvature.

> [!proof]+ Proof · Contracted Bianchi identity
>
> **1. Prove the cyclic identity in normal coordinates.**
>
> - The field equation needs a left side whose divergence vanishes whenever covariant energy and momentum are locally conserved.
> - Start with the curvature convention $[\nabla_\mu,\nabla_\nu]v^\rho=R^\rho{}_{\sigma\mu\nu}v^\sigma$. At any event choose normal coordinates where the connection coefficients vanish.
> - There $R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}$. In a first derivative of curvature the derivatives of the omitted $\Gamma\Gamma$ terms vanish at this event.
> - The cyclic sum of $\partial_\lambda R^\rho{}_{\sigma\mu\nu}$ and its two cyclic permutations is zero because mixed second derivatives of each connection component occur twice with opposite signs.
> - Since the corresponding sum of *covariant* derivatives is tensorial and equals this sum in normal coordinates, it vanishes in every chart.
> - This is the differential Bianchi identity.
>
> **2. Take the first trace.**
>
> Now contract $\rho$ with $\mu$, using $R_{\sigma\nu}=R^\mu{}_{\sigma\mu\nu}$ and antisymmetry of the last curvature pair. The three terms give
> $$
> \nabla_\lambda R_{\sigma\nu}+
> \nabla_\rho R^\rho{}_{\sigma\nu\lambda}
> -\nabla_\nu R_{\sigma\lambda}=0 .
> $$
>
> **3. Take the second trace and collect the factor of two.**
>
> - Contract with $g^{\sigma\nu}$. The first becomes $\nabla_\lambda R$ by metric compatibility. The second becomes $-\nabla_\rho R^\rho{}_\lambda$ by antisymmetry of the first lowered curvature pair.
> - The third is another $-\nabla_\nu R^\nu{}_\lambda$. Therefore
>
>   $$
>   2\nabla_\rho R^\rho{}_\lambda=\nabla_\lambda R.
>   $$
> - Subtracting $\tfrac12g_{\mu\nu}R$ from the Ricci tensor cancels exactly that gradient. A constant multiple of the metric can also be added because $\nabla g=0$, which allows $\Lambda g_{\mu\nu}$.

- The identity holds for every smooth metric.
- Choosing the Einstein–Hilbert action as the gravity theory is physical input, and the Newtonian limit determines its coupling to measured mass.
- The identity alone cannot exclude all higher-curvature theories. Their classification is outside GR I.

### Read stress–energy as a measurement procedure

- $T_{\hat0\hat0}$ is the energy density measured in an orthonormal frame at an event. $T_{\hat0\hat i}$ depends on energy flow and index placement.
- Spatial components express momentum fluxes, with pressure on the diagonal for an isotropic fluid. Boost a pressureless dust with rest density $\rho_0$ and four-velocity $u^\mu=\gamma(c,v,0,0)$.
- The upper-index tensor $T^{\mu\nu}=\rho_0u^\mu u^\nu$ gives $T^{00}=\gamma^2\rho_0c^2$, $T^{0x}=\gamma^2\rho_0cv$ and $T^{xx}=\gamma^2\rho_0v^2$.
- Both energy per particle and particle density change under a boost, hence $\gamma^2$.

> [!example] Boost a pressureless cloud · 🔵 Extra beyond
> - At $v=0.6c$, $\gamma=1.25$. Relative to the rest energy density, $T^{00}$ is $1.5625$ and $T^{xx}$ is $0.5625$.
> - A rest-frame zero pressure is compatible with a boosted momentum flux. The equation applies to the whole tensor, so using only the rest mass can miss relativistic sources.

> [!intuition] A coordinate-independent equation calls for tensor inputs
> - One observer sees a moving flux and another sees dust at rest. They describe the same stress–energy, with different components.
> - Relating only one entry to one metric component would depend on who did the bookkeeping.

## Vary the spacetime metric

<span class="scope-extra-book">extra · book</span> *Schutz ch. 8; Carroll §4; Avtar geom.riemann-curvature*

- Use $S_g=(c^3/16\pi G)\int d^4x\sqrt{-g}(R-2\Lambda)$.
- Define the matter variation at fixed matter fields by

  $$
  \delta S_m=-(1/2c)\int\sqrt{-g}\,T_{\mu\nu}\delta g^{\mu\nu}d^4x.
  $$
- Variation of the determinant gives

  $$
  \delta\sqrt{-g}=-\tfrac12\sqrt{-g}g_{\mu\nu}\delta g^{\mu\nu}.
  $$
- In $\delta R=R_{\mu\nu}\delta g^{\mu\nu}+g^{\mu\nu}\delta R_{\mu\nu}$ the second term is a total divergence by the connection variation identity.
- Take compactly supported metric variations to drop it. With a finite boundary and fixed induced metric, use the appropriate extrinsic-curvature boundary term.
- The remaining coefficient of $\delta g^{\mu\nu}$ yields the equation above.

### Work out the surface term in the metric variation

> [!derivation]+ Separate the bulk and boundary variations
> **1.** In the chosen curvature convention, the Palatini identity is
>
> $$
> \delta R_{\mu\nu}=\nabla_\rho\delta\Gamma^\rho_{\nu\mu}-\nabla_\nu\delta\Gamma^\rho_{\rho\mu}.
> $$
>
> **2.** The difference $\delta\Gamma$ is a tensor because the inhomogeneous transformation of each connection cancels in the difference. Metric compatibility lets the inverse metric move inside each derivative. Relabel the dummy derivative in the second term to put both under $\nabla_\rho$:
> $$
> \begin{aligned}
> g^{\mu\nu}\delta R_{\mu\nu}
> &=\nabla_\rho(g^{\mu\nu}\delta\Gamma^\rho_{\nu\mu})
> -\nabla_\nu(g^{\mu\nu}\delta\Gamma^\rho_{\rho\mu})\\
> &=\nabla_\rho\!\left(g^{\mu\nu}\delta\Gamma^\rho_{\nu\mu}
> -g^{\mu\rho}\delta\Gamma^\nu_{\nu\mu}\right)
> \equiv\nabla_\rho V^\rho .
> \end{aligned}
> $$
> The quantity in parentheses is a vector. In coordinates its divergence is $\nabla_\rho V^\rho=(\sqrt{-g})^{-1}\partial_\rho(\sqrt{-g}V^\rho)$, which explains the measure in the next step.
>
> **3.** Integrating against $\sqrt{-g}$ converts it into a surface integral.
>
> **4.** For compact support it vanishes. In the remaining terms, varying $\sqrt{-g}$ contributes $-\tfrac12g_{\mu\nu}(R-2\Lambda)$ and varying the inverse metric in $R$ contributes $R_{\mu\nu}$.
>
> **5.** Multiplying the full variational equation by $16\pi G/c^3$ fixes the coefficient of $T_{\mu\nu}$ to $8\pi G/c^4$ with the stated matter convention.

> [!pitfall] Fixing the metric at a boundary may leave its normal derivative free
> - The curvature density contains second derivatives of the metric, so the boundary term can include derivatives of $\delta g$.
> - Compact support avoids that problem for deriving the interior equation. A finite-domain variational formulation with fixed induced metric adds the appropriate extrinsic-curvature term.

## Recover Poisson's equation

<span class="scope-extra-book">extra · book</span> *Schutz ch. 8; Carroll §4; Avtar geom.riemann-curvature*

> [!derivation] Derivation
> **1.** Set $g_{00}\simeq-(1+2\Phi/c^2)$ and assume slow motion, weak static fields, negligible pressure and $\Lambda=0$ for the local calculation.
>
> **2.** Then $\Gamma^i_{00}\simeq\partial_i\Phi/c^2$ and the geodesic equation gives $\ddot x^i\simeq-\partial_i\Phi$.
>
> - Also $R_{00}\simeq\partial_i\Gamma^i_{00}=\nabla^2\Phi/c^2$. Trace reversal gives
>
>   $$
>   R_{00}=(8\pi G/c^4)(T_{00}-g_{00}T/2).
>   $$
>
> **3.** With $T_{00}\simeq\rho c^2$ and $T\simeq-\rho c^2$, $R_{00}\simeq4\pi G\rho/c^2$. Equating these fixes the normalisation and gives
>
> $$
> \nabla^2\Phi=4\pi G\rho.
> $$

> [!example] A laboratory weak-field check · 🔵 Extra beyond
> The change in $g_{00}$ for height $10\,\mathrm m$ near Earth is approximately $-2gh/c^2=-2.18\times10^{-15}$. The Newtonian acceleration is still measurable because the geodesic equation multiplies its gradient by $c^2$.

> [!example] Radiation has vanishing trace · 🔵 Extra beyond
> If $p=\epsilon/3$,
>
> $$
> \begin{aligned}
> T&=-\epsilon+3p\\
> &=0
> \end{aligned}.
> $$
>
> For $\Lambda=0$ this gives $R=0$.
>
> In the rest frame of the radiation fluid one has $R_{\hat0\hat0}=8\pi G\epsilon/c^4$, nonzero for $\epsilon>0$.


![[fig_gr04_weakfield.png|650]]
*The exterior weak-field lapse approaches one far away. Its departure from one is set by gravitational compactness.*

### Compare the scales that made the limit work

- Slow motion discards terms involving spatial coordinate velocities relative to $c$. A static weak field drops time derivatives of the metric and products of small connection coefficients.
- Nonrelativistic matter lets $T_{00}$ dominate $T_{ii}$, simplifying trace reversal. Each assumption can fail independently.
- The linear gravitational waves in [[GR07 Linearised Gravity and Gravitational Waves]] are weak but time dependent.
- The near horizon region in [[GR05 Schwarzschild Geometry and Classical Tests]] can be vacuum while the weak-field expansion fails.
- Dense matter in [[GR08 Horizons Kerr Geometry and Compact Stars]] can require relativistic pressure.

> [!example]- Use trace reversal as a sign check
> - For a rest fluid $T=-\epsilon+3p$, so
>
>   $$
>   R_{\hat0\hat0}=(4\pi G/c^4)(\epsilon+3p)-\Lambda.
>   $$
> - In a dust limit this is $4\pi G\rho/c^2$ when $\Lambda=0$. In an isotropic radiation bath $p=\epsilon/3$ it is $8\pi G\epsilon/c^4$.
> - The scalar $R$ of the latter vanishes for $\Lambda=0$ even though this Ricci component does not. These are checks of which contraction pressure enters.

> [!connection] Gravity and field theory share a source definition
> [[QF03 Noether Currents and the Electromagnetic Field]] describes stress as a current of translation invariance. Variation with respect to a metric identifies the symmetric tensor that sources curvature. [[GR06 FLRW Geometry and Cosmological Expansion]] uses the pressure contribution to the acceleration equation.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Matter action"] --> B
  B["Stress tensor"] --> C
  C["Einstein tensor"] --> D["Metric and Newtonian limit"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The metric responds to energy, momentum and stresses. The Bianchi identity enforces covariant conservation. The weak static low-speed limit recovers Newtonian gravity.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. When $T=0$ and $\Lambda=0$, which contraction of curvature must vanish?
2. What stress tensor is equivalent to a positive cosmological constant on the right-hand side?

> [!solution]- Solutions
> 1. The Ricci tensor $R_{\mu\nu}$.
> 2. $T_{\mu\nu}^{\Lambda}=-(\Lambda c^4/8\pi G)g_{\mu\nu}$.

### Guided problem · Check a fluid source against the acceleration equation

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Take two homogeneous models at the same $\epsilon$, one dust and one radiation, with $\Lambda=0$. Use the stress–energy tensors to compare $R_{\hat0\hat0}$, $R$ and the FLRW acceleration.
- Explain what each contraction can tell you.

> [!solution]- Worked solution
> 1. Dust has $p=0$, hence $T=-\epsilon$ and $R=8\pi G\epsilon/c^4$. Radiation has $p=\epsilon/3$, hence $T=0$ and $R=0$. A vanishing Ricci scalar says the trace vanishes, while a different contraction can still measure curvature.
> 2. Trace reversal gives $R_{\hat0\hat0}=4\pi G(\epsilon+3p)/c^4$. This is $4\pi G\epsilon/c^4$ for dust and twice that for radiation. Each spatial direction of an isotropic fluid supplies one pressure term to the trace. The pressure contribution matters even when observers share a rest frame.
> 3. The acceleration in FLRW is $-4\pi G(\epsilon+3p)/(3c^2)$ for $\Lambda=0$. Thus radiation gives twice the instantaneous deceleration at the same density. That comparison is instantaneous, since during expansion radiation and dust dilute at different rates.
>
> **Final check.** The result is consistent with [[GR06 FLRW Geometry and Cosmological Expansion]] and shows why $\nabla^2\Phi=4\pi G\rho$ requires nonrelativistic pressure.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Suppose the source is traceless in four dimensions with $\Lambda=0$. Must spacetime be flat?
2. If someone replaces $\Lambda$ by a function of position but keeps ordinary conserved matter alone on the right, where does consistency fail?
3. Why does matching to Newtonian gravity give $8\pi G/c^4$ for the coupling in the Einstein equation?

> [!derivation]- Reasoning and checks
> 1. Tracing $G_{\mu\nu}=\kappa T_{\mu\nu}$ gives $R=0$. It does not set each Ricci component to zero when $T_{\mu\nu}$ is nonzero, and even zero Ricci leaves possible Weyl curvature. A scalar trace is insufficient to test flatness.
> 2. Metric compatibility gives
>
> $$
> \nabla^\mu[\Lambda(x)g_{\mu\nu}]=\partial_\nu\Lambda.
> $$
>
> The Einstein tensor divergence and matter divergence both vanish, forcing $\partial_\nu\Lambda=0$. A varying source needs additional stress–energy and equations.
> 3. Trace reversal gives $T_{00}-g_{00}T/2\simeq\rho c^2/2$. To match $R_{00}=\nabla^2\Phi/c^2=4\pi G\rho/c^2$ requires $\kappa=8\pi G/c^4$ rather than $4\pi G/c^4$. The trace term halves the effective $00$ source for a fixed $\kappa$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] §§8.1–8.4.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §4, Einstein equation, Newtonian limit and Hilbert action.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/curves-surfaces.pdf#page=49|Avtar, Riemann curvature (geom.riemann-curvature), PDF p. 49]].

