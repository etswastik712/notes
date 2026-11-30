---
title: "QF07 Path Integrals and Semiclassical Physics"
subject: qft
type: chapter
chapter: 7
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF04 Quantising the Free Scalar Field]]","[[QF06 Perturbation Theory and QED Scattering]]","[[QM08 Quantum Tunnelling]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF07 Path Integrals and Semiclassical Physics

◀ [[QF06 Perturbation Theory and QED Scattering]] · [[Quantum Field Theory - Course Map]] · [[QF08 Loop Corrections and Renormalisation]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Time slicing, Gaussian sources, Wick rotation, transfer matrices and semiclassical tunnelling.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Derive the time-sliced action weighting.
> - Generate free correlators from a Gaussian and identify a semiclassical saddle.

## Insert positions, then momenta

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 9; Schwartz ch. 14; IISER Pune QFT II outline*

Split $e^{-iHT}$ into $N$ short intervals $\epsilon=T/N$ and insert position resolutions. For $H=p^2/(2m)+V(q)$, short-time factorisation followed by momentum insertion gives
$$
\langle q'|e^{-i\epsilon H}|q\rangle\simeq
\int\frac{dp}{2\pi}\exp i[p(q'-q)-\epsilon(p^2/2m+V(q))].
$$
Complete the square in $p$ to obtain a phase with $m(q'-q)^2/(2\epsilon)-\epsilon V(q)$. Multiply the slices, integrate the intermediate $q$ values, and take the limit to obtain the formal integral with weight $e^{iS}$. The prescription for convergence and endpoints is part of the definition.

> [!intuition] Near a stationary action, phases stay aligned
> Nearby histories of a stationary path have almost the same phase. Away from it a first-order change in the action makes phases wind and cancel rapidly as $\hbar$ becomes small. More than one saddle can contribute.

> [!example] Free classical saddle · 🔵 Extra beyond
> For unit mass, duration $2$ and displacement $4$, the path $q(t)=q_i+2t$ has action $m(\Delta q)^2/(2T)=4$ in consistent units. Writing $q=q_{\rm cl}+h$ with fixed endpoints kills the mixed term $m\dot q_{\rm cl}\int\dot h\,dt$.

### Keep the factor that turns a phase into a propagator

For the free particle the single short-time momentum integral is Gaussian after giving the time a small negative imaginary part. Completing the square gives
$$
K_0(q',q;\epsilon)=\left(\frac{m}{2\pi i\epsilon}\right)^{1/2}
\exp\left[i\,\frac{m(q'-q)^2}{2\epsilon}\right]
$$
in $\hbar=1$ units. For constant $V=0$ the formula is exact. In imaginary time the prefactor is positive and the exponent has a minus sign. Composing two such kernels is another Gaussian integral; their displacements add and their widths in imaginary time combine to the result for the sum of durations. This composition checks why the time-slice normalisation matters.

> [!derivation] Free particle as a limit of a discretised path
> The discrete stationary equation for intermediate positions is $q_{j+1}-2q_j+q_{j-1}=0$. With endpoints $q_i,q_f$ it picks a straight interpolation. Write $q_j=q_j^{\rm cl}+\eta_j$ with $\eta_0=\eta_N=0$. The mixed term is proportional to $\sum_j(\eta_{j+1}-\eta_j)$ because the classical increments are constant. The sum telescopes to zero. This isolates the classical factor from an endpoint-independent determinant, whose exact coefficient the Gaussian composition determines.

> [!example] A diffusion scale in imaginary time · 🔵 Extra beyond
> For $m=2$ and Euclidean duration $\tau=4$, the free kernel as a function of $q'-q$ has variance $\tau/m=2$. Its spatial integral equals one. This is a mathematical heat kernel. Its width in imaginary time does not describe the real-time probability distribution of a particle initially in an exact position eigenstate.

## Sources, Euclidean time and fermions

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 9; Schwartz ch. 14; IISER Pune QFT II outline*

In Euclidean signature a free scalar provides a Gaussian $Z[J]\propto\int\mathcal D\phi\exp[-\frac12\phi K\phi+J\phi]$ with $K=-\partial_E^2+m^2$. Shift $\phi\to\phi+K^{-1}J$ under the integral to obtain $Z[J]/Z[0]=\exp(\frac12 J K^{-1}J)$. Functional derivatives bring down fields. The connected generator is $\log Z$. Differentiating it twice at $J=0$ yields $K^{-1}$. Expanding an interaction under this Gaussian reproduces Wick pairings. A fermion path integral uses Grassmann variables and an inverse two-point kernel too, but the Gaussian determinant appears in the numerator for complex Grassmann pairs. Each closed fermion loop supplies a minus sign from anticommutation.

With $t=-i\tau$, $e^{-iHt}$ becomes $e^{-H\tau}$. Insert energy eigenstates in a vacuum correlator. The exponentials $e^{-(E_n-E_0)\tau}$ expose gaps. At inverse temperature $\beta$, tracing $e^{-\beta H}$ identifies Euclidean endpoints for bosonic configurations. A statistical transfer matrix similarly propagates along a discrete direction, and correlation lengths follow from ratios of its eigenvalues.

> [!example] Read a gap from imaginary-time data · 🔵 Extra beyond
> If a single-state correlator falls by a factor $e^{-3}$ as $\tau$ increases by $2$, the gap is $1.5$ in reciprocal time units. Excited-state contamination limits this inference at short separations.

### Differentiate the Gaussian four times

For a finite set of source components, $Z[J]/Z[0]=\exp(J_iG_{ij}J_j/2)$. At $J=0$ the first derivative is zero because the Gaussian is centred. The second is $G_{ij}$. The fourth is $G_{ij}G_{kl}+G_{ik}G_{jl}+G_{il}G_{jk}$ because every derivative must land on one of two source pairs in the expansion; the $2!$ from the exponential and the pair factors remove redundant orderings. This is Wick's theorem in source form. $\log Z$ is quadratic for a free theory, so its connected fourth derivative vanishes even when the full fourth moment is substantial.

> [!intuition] Correlations can come from separate pairs
> Observing $A$ correlated with $B$ and $C$ with $D$ can yield a nonzero four-point average. A connected four-point function asks what remains after those two-pair explanations are removed.

> [!derivation] Test the distinction on one mode
> For Euclidean $Z(J)/Z(0)=\exp(J^2/(2\omega^2))$ in a one-variable Gaussian, $Z^{(4)}(0)/Z(0)=3/\omega^4$, but $(\log Z)^{(4)}(0)=0$. With a quartic interaction, expanding $e^{-\lambda\phi^4/4!}$ introduces a source differential operator that changes $\log Z$ at fourth order. This is the beginning of the diagram rules for an interacting field.

> [!pitfall] Compare like boundary conditions
> Vacuum-to-vacuum propagation, thermal traces and transition kernels use different endpoint conditions. Thermal bosonic fields are periodic in Euclidean time, and fermionic fields in the thermal path integral are antiperiodic. A source calculation with the wrong periodicity changes the allowed modes and the measured spectrum.

## Topological sectors and tunnelling

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 9; Schwartz ch. 14; IISER Pune QFT II outline*

For degenerate minima $q_\pm$, the Euclidean first integral $\tfrac12m\dot q^2-V(q)=0$ along a finite-action interpolating solution follows from time translation and the endpoint values. Therefore $S_E=\int_{q_-}^{q_+}dq\,\sqrt{2mV(q)}$ for that saddle. Expand about it for the fluctuation determinant, with a collective coordinate for its centre (a zero mode). In a double well, the leading splitting carries $e^{-S_E/\hbar}$, with prefactors and multi-instantons needed to recover the full large-time correlator. A kink is a spatial static solution with different asymptotic vacua and a topological boundary charge. In the Abelian Higgs model a vortex winds the scalar phase around its core, and finite energy forces vanishing covariant gradient at large radius, quantising flux in units $2\pi/q$. These three examples use boundary conditions in different dimensions.


![[fig_qf07_saddle.png|650]]
*In the double-well model the Euclidean saddle interpolates between classical minima.*

> [!connection] Follow the determinants into later chapters
> [[QF13 Determinants Solitons and Instantons]] computes a scalar determinant ratio and sums the dilute tunnelling events. [[QF08 Loop Corrections and Renormalisation]] uses the Gaussian measure to organise divergences in interacting correlators. [[QF10 Yang–Mills Fields and Gauge Fixing]] introduces a different determinant from counting gauge copies.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Time slices"] --> B
  B["Oscillatory path sum"] --> C
  C["Gaussian shifted source"] --> D["Correlators and saddles"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Time slicing translates operator evolution into a sum weighted by the action. In Euclidean time the weight is real and spectral gaps become decay rates. Saddles organise the semiclassical approximation.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. For $Z[J]/Z[0]=\exp(J^2/(2a))$, evaluate the second derivative at zero.
2. If $S_E/\hbar$ rises from 5 to 7, what is the leading change in the tunnelling amplitude factor?

> [!example]- Solutions
> 1. $1/a$.
> 2. It is multiplied by $e^{-2}\simeq0.135$.

### Guided problem · Extract two energy scales from a Euclidean correlator

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

Consider $C(\tau)=2e^{-\tau}+e^{-3\tau}$ at positive Euclidean time in scaled units. Explain how to estimate the ground overlap and gap, then calculate the effective gap at $\tau=0$ and $\tau=2$. What mistake would follow from fitting the earliest data to a single exponential?

> [!derivation]- Worked solution
> 1. The spectral interpretation follows by inserting a complete set between operators in the vacuum expectation. Energies enter as gaps above the vacuum and coefficients are squared transition matrix elements for a Hermitian operator. At late time the excited term is suppressed relatively by $(1/2)e^{-2\tau}$, so $e^\tau C(\tau)\to2$.
> 2. The local sensitivity is $m_{\rm eff}=-d\ln C/d\tau=(2e^{-\tau}+3e^{-3\tau})/(2e^{-\tau}+e^{-3\tau})$. At zero it is $5/3$. At $\tau=2$ it is $(2+3e^{-4})/(2+e^{-4})\simeq1.018$.
> 3. A single early-time fit would tend to overestimate the lowest gap because it assigns the fast initial decay to one state. At very late times statistical noise can become large in a numerical calculation. Use a time window whose plateau is supported by the data and a separate check for excited-state contamination.
>
> **Final check.** The inferred gap must lie between one and three in this model because the derivative is a positive weighted average of the two exact gaps.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§9.1–9.5.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] ch. 14.
- [IISER Pune BS–MS curriculum, QFT II](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf). Course-depth reference.

