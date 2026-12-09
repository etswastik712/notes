---
title: "QF06 Perturbation Theory and QED Scattering"
subject: qft
type: chapter
chapter: 6
part: "II · QFT I"
depth: "QFT I · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF05 Quantising Spinors and Photons]]","[[NP01 Scales Relativistic Kinematics and Thresholds]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF06 Perturbation Theory and QED Scattering

◀ [[QF05 Quantising Spinors and Photons]] · [[Quantum Field Theory - Course Map]] · [[QF07 Path Integrals and Semiclassical Physics]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Dyson expansion, Wick contractions, LSZ, scattering, QED amplitudes, crossing and unitarity.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Get a probability by adding amplitudes for indistinguishable paths and taking the absolute square. A diagram is a term in that amplitude expansion.
> - Incoming flux counts opportunities for a transition. Phase space counts outgoing momentum states. Both are needed to convert the squared amplitude to a cross section.

> [!key] After this chapter you can
> - Turn an interaction into a tree-level amplitude and a cross section.
> - Describe what LSZ, crossing and the optical theorem each accomplish.

> [!definition] Definition · Amplitude and phase space
> - The amplitude is a complex transition matrix element. Phase space counts final momenta satisfying the mass-shell constraints and total four-momentum conservation.
> - Flux specifies how frequently the incident particles encounter each other.

> [!postulate] Postulate · Probability conservation
> For the full space of scattering channels, $S^\dagger S=1$. Squaring an amplitude restricted to one channel need not give unit probability.

## From interactions to diagrams

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 4–5 and §§7.2–7.3; Schwartz chs. 5–7 and 13*

- In the interaction picture the free Hamiltonian moves operators and $H_I$ changes states. Iterating $i\dot U_I=H_IU_I$ gives an ordered integral at each order.
- Extending the ordered simplex to the whole integration domain produces $S=T\exp[-i\int H_I(t)dt]$. Wick's theorem rewrites time-ordered free operators as normal-ordered products plus contractions.
- Each contraction is a two-point propagator.
- With $\mathcal L_{\rm int}=-\lambda\phi^4/4!$, the four external fields attach in $4!$ ways and the identical factor in the Lagrangian cancels.
- Thus the connected tree for $2\to2$ has $i\mathcal M=-i\lambda$.

> [!intuition] Diagrams record a calculation
> - Lines account for propagators or external states and vertices specify a coupling. Add indistinguishable paths coherently at amplitude level.
> - A virtual momentum is an integration or transfer variable and can be off the mass shell.

- LSZ states that the on-shell amplitude is recovered from the residues of the external one-particle poles of the time-ordered correlation function.
- In practice multiply by each inverse external propagator, take the on-shell limit and include the field-normalisation residues.
- A connected graph can still include external propagator factors until it is amputated. Interacting particles with no stable asymptotic state are inferred through their other observable decay or scattering channels.

### See a Wick contraction on a small example

For a free scalar Gaussian vacuum, the time-ordered product of four fields has six single contractions and three complete pairings. Its vacuum expectation is exactly $D_{12}D_{34}+D_{13}D_{24}+D_{14}D_{23}$ when $\langle\phi\rangle=0$, where $D_{ij}=\langle0|T\phi(x_i)\phi(x_j)|0\rangle$. At first order in $\lambda\phi^4$, the connected correction to a four-point correlator has every external field paired with one at a common integration point $z$. For the first external field there are four choices at the vertex, then three, then two, then one. With interaction density $-\lambda\phi^4/4!$, their common coefficient is
$$
\frac{-i\lambda}{4!}\;(4\cdot3\cdot2\cdot1)=-i\lambda .
$$
- The common product of propagators is $D(x_1-z)\cdots D(x_4-z)$, leaving $-i\lambda\int d^4z$ times that product.
- Fourier transform in the external coordinates. The $z$ integral now gives $(2\pi)^4\delta^4(\sum p_{\rm in}-\sum p_{\rm out})$, while the four external propagators remain explicit.
- Removing them gives the vertex rule.

> [!derivation] Derivation · Why LSZ removes poles rather than deleting arbitrary graphs
> **1.** Interacting two-point functions near an isolated stable pole have $D(p)\simeq iZ/(p^2-m_{\rm phys}^2+i0)$.
>
> - One factor of $\sqrt Z$ connects the chosen field operator to a normalised one-particle state. A fully connected correlator contains an external propagation pole for each scattered particle.
>
> **2.** Multiplying by the inverse denominator and taking the on-shell residue isolates that contribution.
>
> **3.** Dividing out the corresponding overlap and keeping the physical mass turns a property of interpolating operators into an amplitude between normalised asymptotic states.

> [!pitfall] An external leg and an internal line have different jobs
> - The external particles are prepared or observed on shell. An internal line is the inverse quadratic kernel and carries a momentum determined by conservation or a loop variable.
> - Applying an external on-shell condition to an internal propagator would erase essential momentum dependence.

### Derive the optical theorem from ordinary probability conservation

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder, unitarity of the scattering matrix*

> [!theorem] Theorem · Optical theorem
> Unitary scattering relates the imaginary part of the forward amplitude to the total transition probability summed over a complete set of final states.

> [!intuition] An order-by-order prediction before computing a loop
> - For a real contact coupling the leading elastic amplitude is real and proportional to $\lambda$. The probability on the right begins at $\lambda^2$.
> - Thus the first imaginary forward correction has to appear at order $\lambda^2$. A loop can supply it when two intermediate particles can both be real and conserve four-momentum.
> - Below their production threshold that particular contribution to the sum vanishes.

> [!proof]+ Proof · Optical theorem
>
> **1. Expand the unitarity condition.**
>
> A forward scattering amplitude is a complex number. How could it know about events that fly out in every direction? Use normalised wave packets initially so that probabilities and inner products are finite. Set $S=1+iT$, where the identity means letting the incident state pass through unchanged. Expand $S^\dagger S=1$ directly:
> $$
> (1-iT^\dagger)(1+iT)=1+i(T-T^\dagger)+T^\dagger T=1 .
> $$
>
> **2. Insert a complete set of detectable outcomes.**
>
> - Sandwich between the same incident state $|i\rangle$ and insert a complete set of final states in $T^\dagger T$.
> - The result is
>
>   $$
>   2\,\mathrm{Im}\langle i|T|i\rangle=\sum_f|\langle f|T|i\rangle|^2.
>   $$
> - The left side contains the amplitude that interferes with the unchanged beam. The right side counts probability redistributed into all possible scattering channels.
> - Choosing different bra and ket would give a different unitarity relation without this positive sum.
>
> **3. Convert the normalised-state identity into a rate.**
>
> - In relativistic plane-wave normalisation strip off the common overall momentum delta function.
> - Each final particle then carries the measure derived in [[QF04 Quantising the Free Scalar Field]], and their total momentum is fixed by a single delta function.
> - Calling the resulting measure $d\Phi_f$ (including identical-state counting), we have $2\,\mathrm{Im}\,\mathcal M_{ii}=\sum_f\int d\Phi_f\,|\mathcal M_{fi}|^2$.
> - To get the total cross section divide the right side by incident flux $4\sqrt{(p_1\cdot p_2)^2-m_1^2m_2^2}$. Thus a forward *amplitude* determines an integrated event rate.
> - Squaring the forward amplitude would measure something else.

> [!derivation] Derivation
> - Crossing, used elsewhere in the chapter, uses analytic continuation between physical regions. Unitarity alone gives the equality just proved.
> - A general proof of crossing from field-theoretic analyticity is outside the scattering calculation here.

## Compute an observable in QED

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 4–5 and §§7.2–7.3; Schwartz chs. 5–7 and 13*

> [!derivation] Derivation
> **1.** For $e^-e^+\to\mu^-\mu^+$ the $s$-channel tree is proportional to $(e^2/s)\bar v_e\gamma^\mu u_e\,\bar u_\mu\gamma_\mu v_\mu$. Summing spins turns each product into a trace.
>
> **2.** Use $\operatorname{tr}[\slashed a\gamma^\mu\slashed b\gamma^\nu]=4(a^\mu b^\nu+a^\nu b^\mu-\eta^{\mu\nu}a\cdot b)$ with neglect of both masses at high energy.
>
> Contraction and averaging over four initial spin configurations gives
>
> $$
> \overline{|\mathcal M|^2}=2e^4(u^2+t^2)/s^2=e^4(1+\cos^2\theta).
> $$
>
> **3.** The centre-of-momentum two-body formula is
> $$
> \frac{d\sigma}{d\Omega}=\frac{|\mathbf p_f|}{|\mathbf p_i|}\frac{\overline{|\mathcal M|^2}}{64\pi^2s}.
> $$
> Here $t=-s(1-\cos\theta)/2$, $u=-s(1+\cos\theta)/2$ in the massless limit.
>
> **4.** Integration gives $\sigma=4\pi\alpha^2/(3s)$. For another final-state mass or near threshold keep the mass in the traces and momentum ratio.

> [!example] Compare angular bins · 🔵 Extra beyond
> At $\cos\theta=1$ the differential rate per solid angle is twice its value at $\cos\theta=0$. If $s$ is quadrupled the high-energy tree cross section falls by a factor four at fixed $\alpha$.

> [!example] A contact theory · 🔵 Extra beyond
> For distinguishable equal-mass scalars with a constant tree amplitude $|\mathcal M|=0.4$ and $s=16\,\mathrm{GeV^2}$ above threshold,
>
> $$
> \sigma=0.16/(16\pi s)=1.99\times10^{-4}\,\mathrm{GeV^{-2}}.
> $$
>
> Identical final scalars under full solid angle give half this value when the stated amplitude already includes the required permutations.

- Crossing relates analytically continued amplitudes.
- Moving an outgoing particle to the incoming side reverses its momentum in the analytic variables and changes it to the corresponding antiparticle.
- Compton scattering needs the two fermion-line orderings; their Ward-identity cancellations occur only in the sum.
- The optical theorem follows from $S^\dagger S=I$ using $S=I+iT$: $2\,\mathrm{Im}\,T_{ii}=\sum_f|T_{fi}|^2$ with the appropriate integrals.
- Its forward imaginary part checks physical intermediate states.


![[fig_qf06_qed.png|650]]
*At high energy the unpolarised tree-level angular factor for pair annihilation is $1+\cos^2\theta$.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Fixed-target and collider thresholds
> Compare how much of the lab kinetic energy goes into the invariant mass of the final state.
>
> ![[np_threshold.png|720]]
>
> **Try:** For a rest-mass addition of 134.98 MeV, the fixed target needs about 279.67 MeV while equal opposing beams each need 67.49 MeV.
>
> [▶ Open the tool in your browser](../Assets/interactive/np_threshold.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/np_threshold.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Derive the two-body measure before inserting the QED amplitude

> [!derivation] Derivation
> **1.** Take relativistic state normalisation with $d^3p/[(2\pi)^3 2E]$.
>
> **2.** The two-particle final measure contains a total four-vector delta. In the centre-of-momentum frame the spatial part sets $\mathbf p_2=-\mathbf p_1$, leaving
> $$
> d\Phi_2=\frac{p^2\,dp\,d\Omega}{16\pi^2E_1E_2}
> \delta(\sqrt s-E_1-E_2).
> $$
> At its physical zero the derivative of $E_1+E_2$ with respect to $p$ is $p(1/E_1+1/E_2)=p\sqrt s/(E_1E_2)$.
>
> **3.** Divide by this derivative to obtain $d\Phi_2=p_\star d\Omega/(16\pi^2\sqrt s)$.
>
> **4.** The invariant flux for two incoming particles is $4\sqrt{(p_a\cdot p_b)^2-m_a^2m_b^2}$, equal to $4|\mathbf p_i|\sqrt s$ in their centre-of-momentum frame.
>
> **5.** Dividing gives the earlier cross-section expression. A decaying parent instead uses $1/(2M)$ in its rest frame.
>
> **6.** Thus constant isotropic $|\mathcal M|^2$ gives $\Gamma=p_\star|\mathcal M|^2/(8\pi M^2)$ for distinguishable products.

> [!intuition] Phase space is a density of admissible outcomes
> - A matrix element weights an outcome. Phase space tells how many outcomes satisfy conservation nearby.
> - The delta function removes disallowed regions and its Jacobian describes how densely the remaining energies populate the momentum coordinate.

> [!example] Reduce the final velocity at fixed amplitude · 🔵 Extra beyond
> - A parent of mass $10$ with constant unit amplitude squared in matching units has $p_\star=5$ for two massless distinguishable daughters.
> - Give both daughters mass $4$ and the momentum falls to $3$. The width becomes $3/5$ of its old value at the same amplitude.
> - If there are angular-momentum barriers the amplitude may also vanish near threshold, further suppressing the width.

### Audit the spin trace

- Spin sums in [[QF05 Quantising Spinors and Photons]] replace each external pair by $\slashed p$ in the massless limit.
- The decomposition $\slashed p=p_\alpha\gamma^\alpha$ makes the four-matrix trace reduce to products of dot products.
- With $t=-2p_{e^-}\cdot p_{\mu^-}$ and $u=-2p_{e^-}\cdot p_{\mu^+}$, opposite contractions occur twice, giving the combination $t^2+u^2$.
- Averaging is only over *initial* unknown spins. Final spins that a detector does not distinguish are summed. Integration over azimuth contributes $2\pi$ and $\int_{-1}^1(1+x^2)dx=8/3$.
- The $1/s$ scaling survives after spin sums and integration as expected when $s$ is the only dimensionful parameter.

> [!connection] From a cross section to observations
> [[NP04 Scattering Form Factors and Detectors]] applies acceptance, efficiency and luminosity. [[NP06 QCD Phenomenology and Partons]] uses the same annihilation calculation to count quark charges and colours. [[QF08 Loop Corrections and Renormalisation]] returns to the amplitude when a graph has an unconstrained loop momentum.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Interaction Hamiltonian"] --> B
  B["Wick contractions"] --> C
  C["Amputated amplitudes"] --> D["Flux and phase space"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Correlators generate amplitudes once external poles are isolated and their leg factors removed. Observable rates then require flux, phase space and spin sums.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. A tree diagram for pair annihilation has two QED vertices. How does $|\mathcal M|^2$ scale in $e$?
2. Why include a factorial for identical final particles when integrating all labelled momenta?

> [!solution]- Solutions
> 1. As $e^4$.
> 2. Their permutations describe the same event, which would otherwise be counted multiple times.

### Guided problem · Change spin weighting without losing track of acceptance

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Use the massless tree result for $e^+e^-\to\mu^+\mu^-$. A detector accepts $|\cos\theta|\le0.6$ and all azimuths.
- Find the accepted fraction. Compare it with the accepted fraction of an isotropic source. Explain why you cannot reuse the isotropic correction for this process.

> [!solution]- Worked solution
> 1. Set $x=\cos\theta$ and integrate with uniform $dx\,d\varphi$. The full rate is proportional to $\int_{-1}^1(1+x^2)dx=8/3$. The accepted rate is proportional to $2(a+a^3/3)$ with $a=0.6$. Their ratio is $(3a+a^3)/4=0.504$.
> 2. The isotropic accepted fraction is $a=0.6$. The vector-mediated differential rate favours the two polar regions, concentrating some yield outside the cut. Correcting a fiducial total by $0.6$ when it should be corrected by $0.504$ would give $0.84$ times the actual total in this model.
> 3. The calculation assumes full azimuth, a sharp symmetric angular cut, no radiative smearing and massless kinematics. Incorporating reconstruction efficiency means weighting the angular integral before taking the fraction. Changing the angle convention can also affect forward–backward asymmetries, though here the distribution is even.
>
> **Final check.** The expression tends to one when $a=1$ and to zero when $a=0$. It tests both the normalisation and geometric factor.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For a real $\lambda\phi^4$ vertex, how many distinct pairings group four labelled external momenta into two unordered pairs for a bubble?
2. If $|\mathcal M|^2$ is angle independent and the final momenta are distinguishable with $|\mathbf p_i|=|\mathbf p_f|$, find $\sigma$.
3. Why does the opening of a new real channel matter to a forward elastic loop?

> [!derivation]- Reasoning and checks
> 1. Fix leg 1. It can pair with 2, 3 or 4. The remaining pair is then forced. These are the $s,t,u$ channels. Counting all $4!$ permutations without identifying the same pairings overcounts the graphs.
> 2. The centre-of-momentum formula has constant $d\sigma/d\Omega=|\mathcal M|^2/(64\pi^2s)$. Integrating the sphere supplies $4\pi$, giving $|\mathcal M|^2/(16\pi s)$. It has mass dimension minus two for a dimensionless amplitude.
> 3. Unitarity adds the integral of the new channel's squared transition amplitude to $2\,\mathrm{Im}\,\mathcal M_{ii}$. Below threshold its energy delta function has no solution. Above threshold the available states can contribute even when the forward experiment measures the incident species.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] chs. 4–5 and §§7.2–7.3.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] chs. 5–7 and 13.

