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

> [!intuition] Starting point
> - For a single coordinate the amplitude for a trip with an intermediate stop is the sum over all stop positions of the two segment amplitudes multiplied together.
> - Repeating this composition creates a path integral. An inserted source is a mathematical knob for extracting correlations by differentiation.

> [!key] After this chapter you can
> - Derive the time-sliced action weighting.
> - Generate free correlators from a Gaussian and identify a semiclassical saddle.

> [!definition] Definition · Kernel and source functional
> - A kernel is the amplitude to reach one specified final configuration from an initial one.
> - A source functional assigns a number to a whole externally chosen source profile. Differentiating it samples correlation functions.

> [!assumption] Assumption · Time slicing
> Use the composition law for quantum evolution and insert complete intermediate bases. For the Euclidean free Gaussian, use a regulator and a positive, invertible quadratic kernel.

## Insert positions, then momenta

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 9; Schwartz ch. 14; IISER Pune QFT II outline*

Split $e^{-iHT}$ into $N$ short intervals $\epsilon=T/N$ and insert position resolutions. For $H=p^2/(2m)+V(q)$, short-time factorisation followed by momentum insertion gives
$$
\langle q'|e^{-i\epsilon H}|q\rangle\simeq
\int\frac{dp}{2\pi}\exp i[p(q'-q)-\epsilon(p^2/2m+V(q))].
$$
- Complete the square in $p$ to obtain a phase with $m(q'-q)^2/(2\epsilon)-\epsilon V(q)$. Multiply the slices, integrate the intermediate $q$ values, and take the limit to obtain the formal integral with weight $e^{iS}$.
- The prescription for convergence and endpoints is part of the definition.

> [!intuition] Near a stationary action, phases stay aligned
> - Nearby histories of a stationary path have almost the same phase. Away from it a first-order change in the action makes phases wind and cancel rapidly as $\hbar$ becomes small.
> - More than one saddle can contribute.

> [!example] Free classical saddle · 🔵 Extra beyond
> For unit mass, duration $2$ and displacement $4$, the path $q(t)=q_i+2t$ has action $m(\Delta q)^2/(2T)=4$ in consistent units. Writing $q=q_{\rm cl}+h$ with fixed endpoints kills the mixed term $m\dot q_{\rm cl}\int\dot h\,dt$.

### Keep the factor that turns a phase into a propagator

For the free particle the single short-time momentum integral is Gaussian after giving the time a small negative imaginary part. Let $d=q'-q$. In units $\hbar=1$ the short-time integral is $\int dp\,(2\pi)^{-1}\exp[i(pd-\epsilon p^2/2m)]$. Find its centre by factoring the quadratic coefficient:
$$
\begin{aligned}
pd-\epsilon p^2/(2m)&=-\frac{\epsilon}{2m}\left[(p-md/\epsilon)^2-(md/\epsilon)^2\right],\\
&=-\frac{\epsilon}{2m}(p-md/\epsilon)^2+\frac{md^2}{2\epsilon}.
\end{aligned}
$$
For positive Euclidean duration $s$, $\int dp\,e^{-s p^2/(2m)}/(2\pi)=\sqrt{m/(2\pi s)}$. Continue $s$ to $i\epsilon+0^+$ to fix the square-root phase. The constant term in the completed square then gives
$$
K_0(q',q;\epsilon)=\left(\frac{m}{2\pi i\epsilon}\right)^{1/2}
\exp\left[i\,\frac{m(q'-q)^2}{2\epsilon}\right]
$$
- in $\hbar=1$ units. For constant $V=0$ the formula is exact. In imaginary time the prefactor is positive and the exponent has a minus sign.
- Composing two such kernels is another Gaussian integral; their displacements add and their widths in imaginary time combine to the result for the sum of durations.
- This composition checks why the time-slice normalisation matters.

> [!derivation] Derivation · Free particle as a limit of a discretised path
> **1.** The discrete stationary equation for intermediate positions is $q_{j+1}-2q_j+q_{j-1}=0$.
>
> **2.** With endpoints $q_i,q_f$ it picks a straight interpolation.
>
> **3.** Write $q_j=q_j^{\rm cl}+\eta_j$ with
>
> $$
> \begin{aligned}
> \eta_0&=\eta_N\\
> &=0
> \end{aligned}.
> $$
>
> The mixed term is proportional to $\sum_j(\eta_{j+1}-\eta_j)$ because the classical increments are constant.
>
> **4.** The sum telescopes to zero. This isolates the classical factor from an endpoint-independent determinant, whose exact coefficient the Gaussian composition determines.

> [!example] A diffusion scale in imaginary time · 🔵 Extra beyond
> - For $m=2$ and Euclidean duration $\tau=4$, the free kernel as a function of $q'-q$ has variance $\tau/m=2$. Its spatial integral equals one.
> - This is a mathematical heat kernel.
> - Its width in imaginary time does not describe the real-time probability distribution of a particle initially in an exact position eigenstate.

## Sources, Euclidean time and fermions

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 9; Schwartz ch. 14; IISER Pune QFT II outline*

- In Euclidean signature a free scalar provides a Gaussian $Z[J]\propto\int\mathcal D\phi\exp[-\frac12\phi K\phi+J\phi]$ with $K=-\partial_E^2+m^2$.
- Shift $\phi\to\phi+K^{-1}J$ under the integral to obtain $Z[J]/Z[0]=\exp(\frac12 J K^{-1}J)$. Functional derivatives bring down fields.
- The connected generator is $\log Z$. Differentiating it twice at $J=0$ yields $K^{-1}$. Expanding an interaction under this Gaussian reproduces Wick pairings.
- A fermion path integral uses Grassmann variables and an inverse two-point kernel too, but the Gaussian determinant appears in the numerator for complex Grassmann pairs.
- Each closed fermion loop supplies a minus sign from anticommutation.

- With $t=-i\tau$, $e^{-iHt}$ becomes $e^{-H\tau}$. Insert energy eigenstates in a vacuum correlator. The exponentials $e^{-(E_n-E_0)\tau}$ expose gaps.
- At inverse temperature $\beta$, tracing $e^{-\beta H}$ identifies Euclidean endpoints for bosonic configurations.
- A statistical transfer matrix similarly propagates along a discrete direction, and correlation lengths follow from ratios of its eigenvalues.

> [!example] Read a gap from imaginary-time data · 🔵 Extra beyond
> If a single-state correlator falls by a factor $e^{-3}$ as $\tau$ increases by $2$, the gap is $1.5$ in reciprocal time units. Excited-state contamination limits this inference at short separations.

### Differentiate the Gaussian four times

> [!proposition] The fourth moment of a centred Gaussian is the sum of three pairings
> Use a normalised Euclidean generating function $z(J)=Z[J]/Z[0]=\exp(J_aG_{ab}J_b/2)$ with a symmetric covariance $G$. A derivative with respect to $J_i$ inserts the field component $\phi_i$. Repeated source indices in products are summed.

> [!derivation]+ Follow which factor the next derivative hits
> **1. Differentiate the exponent.** Set $S=J_aG_{ab}J_b/2$ and $v_i=G_{ib}J_b$. Symmetry of $G$ makes the derivatives of its two source factors equal:
> $$
> \begin{aligned}
> \partial_i S&=\tfrac12(\delta_{ai}G_{ab}J_b+J_aG_{ab}\delta_{bi})
> =\tfrac12(G_{ib}J_b+G_{ia}J_a)=v_i,\\
> \partial_i z&=v_i z,\qquad \partial_j v_i=G_{ij}.
> \end{aligned}
> $$
> **2. Take the second derivative.** The product rule allows a derivative to hit either the linear source or the exponential.
> $$
> \partial_j\partial_i z=(\partial_jv_i)z+v_i(\partial_jz)
> =(G_{ij}+v_iv_j)z .
> $$
> At $J=0$, $v=0$ and $z=1$, so the first moment vanishes and the second is $G_{ij}$.
>
> **3. Keep the source until the fourth derivative.** Differentiating the previous line once more gives
> $$
> \partial_k\partial_j\partial_i z
> =(G_{ik}v_j+G_{jk}v_i+G_{ij}v_k+v_iv_jv_k)z .
> $$
> Apply $\partial_l$ and only then set $J=0$. Differentiating $z$ would leave at least one $v$, as would differentiating the cubic term. Only derivatives of the three linear terms survive:
> $$
> \langle\phi_i\phi_j\phi_k\phi_l\rangle
> =G_{ik}G_{jl}+G_{jk}G_{il}+G_{ij}G_{kl}.
> $$
> **4. Check connectedness.** $\log z=S$ is quadratic, so its third and fourth derivatives vanish. Taking $i=j=k=l$ gives $3G_{ii}^2$ for the full fourth moment at a fixed component. It is entirely accounted for by pairs.

> [!intuition] Correlations can come from separate pairs
> Observing $A$ correlated with $B$ and $C$ with $D$ can yield a nonzero four-point average. A connected four-point function asks what remains after those two-pair explanations are removed.

> [!derivation] Derivation · Test the distinction on one mode
> **1.** For Euclidean $Z(J)/Z(0)=\exp(J^2/(2\omega^2))$ in a one-variable Gaussian,
>
> $$
> Z^{(4)}(0)/Z(0)=3/\omega^4,
> $$
>
> but $(\log Z)^{(4)}(0)=0$.
>
> **2.** With a quartic interaction, expanding $e^{-\lambda\phi^4/4!}$ introduces a source differential operator that changes $\log Z$ at fourth order.
>
> **3.** This is the beginning of the diagram rules for an interacting field.

> [!pitfall] Compare like boundary conditions
> - Vacuum-to-vacuum propagation, thermal traces and transition kernels use different endpoint conditions. Thermal bosonic fields are periodic in Euclidean time, and fermionic fields in the thermal path integral are antiperiodic.
> - A source calculation with the wrong periodicity changes the allowed modes and the measured spectrum.

### Why does the fermion integral produce a determinant upstairs?

<span class="scope-extra-book">extra · book</span> *Gaussian integration for fermionic modes in Euclidean time*

> [!proposition] Proposition · A fermionic Gaussian gives a determinant
> For finitely many pairs of complex Grassmann variables with the stated integration order, a Gaussian integral equals the determinant of its kernel. For an invertible kernel the two-point function is its inverse.

> [!intuition] A zero mode is visible even before taking the continuum limit
> - If one diagonal entry is zero, the integrand has no term containing that pair. Its integral vanishes. An insertion containing the missing variables can give a nonzero numerator.
> - Expressions with $K^{-1}$ therefore require separate treatment of zero modes. Infinite-dimensional measure theory is outside scope here.
> - The finite-mode calculation gives the rule used with a regulator.

> [!derivation]+ Derivation · A fermionic Gaussian gives a determinant
>
> **1. Define integration for one pair.**
>
> A Grassmann variable $\eta$ is a formal integration variable with $\eta^2=0$. Two different ones anticommute. Every function of one such variable is just $a+b\eta$. Define $\int d\eta\,1=0$ and $\int d\eta\,\eta=1$. This is coefficient extraction.
>
> Translation by another Grassmann variable changes only the constant term, so the integral is translation invariant. Fix the order for one complex pair so that $\int d\bar\eta\,d\eta\,(-\bar\eta\eta)=1$. The exponential terminates:
> $$
> \int d\bar\eta\,d\eta\,e^{-\bar\eta k\eta}
> =\int d\bar\eta\,d\eta\,(1-k\bar\eta\eta)=k.
> $$
>
> **2. Track the signs for multiple pairs.**
>
> - Two diagonal modes with entries $a,b$ therefore give $ab$. Now let the quadratic form mix them through a matrix $K$.
> - To saturate the integral one must pick each $\bar\eta_i$ and each $\eta_j$ exactly once. There are two choices for two modes.
> - Pairing rows $1,2$ with columns $1,2$ yields $K_{11}K_{22}$. Pairing them with $2,1$ exchanges two Grassmann variables and yields $-K_{12}K_{21}$.
> - The result is $\det K$. With $n$ modes the same rule yields the sum over permutations with their signs, which is the definition of the determinant.
>
> **3. Differentiate to extract a correlation.**
>
> - Where does the inverse propagator's inverse enter? Differentiate $\log\det K$ with respect to $K_{ij}$ in two ways.
> - In the integral this inserts $-\bar\eta_i\eta_j=\eta_j\bar\eta_i$ in the normalised expectation. In the determinant use $\det(K+\delta K)=\det K\,\det(1+K^{-1}\delta K)$ and $\det(1+X)=1+\mathrm{tr}\,X+O(X^2)$.
> - This gives $\langle\eta_j\bar\eta_i\rangle=(K^{-1})_{ji}$ for invertible $K$. The normalisation and the two-point function thus have different dependence on $K$.

## Topological sectors and tunnelling

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 9; Schwartz ch. 14; IISER Pune QFT II outline*

- For degenerate minima $q_\pm$, the Euclidean first integral $\tfrac12m\dot q^2-V(q)=0$ along a finite-action interpolating solution follows from time translation and the endpoint values.
- Therefore $S_E=\int_{q_-}^{q_+}dq\,\sqrt{2mV(q)}$ for that saddle. Expand about it for the fluctuation determinant, with a collective coordinate for its centre (a zero mode).
- In a double well, the leading splitting carries $e^{-S_E/\hbar}$, with prefactors and multi-instantons needed to recover the full large-time correlator.
- A kink is a spatial static solution with different asymptotic vacua and a topological boundary charge.
- In the Abelian Higgs model a vortex winds the scalar phase around its core, and finite energy forces vanishing covariant gradient at large radius, quantising flux in units $2\pi/q$.
- These three examples use boundary conditions in different dimensions.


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
> - Time slicing translates operator evolution into a sum weighted by the action. In Euclidean time the weight is real and spectral gaps become decay rates.
> - Saddles organise the semiclassical approximation.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. For $Z[J]/Z[0]=\exp(J^2/(2a))$, evaluate the second derivative at zero.
2. If $S_E/\hbar$ rises from 5 to 7, what is the leading change in the tunnelling amplitude factor?

> [!solution]- Solutions
> 1. $1/a$.
> 2. It is multiplied by $e^{-2}\simeq0.135$.

### Guided problem · Extract two energy scales from a Euclidean correlator

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Consider $C(\tau)=2e^{-\tau}+e^{-3\tau}$ at positive Euclidean time in scaled units. Explain how to estimate the ground overlap and gap, then calculate the effective gap at $\tau=0$ and $\tau=2$.
- What mistake would follow from fitting the earliest data to a single exponential?

> [!solution]- Worked solution
> 1. The spectral interpretation follows by inserting a complete set between operators in the vacuum expectation. Energies enter as gaps above the vacuum and coefficients are squared transition matrix elements for a Hermitian operator. At late time the excited term is suppressed relatively by $(1/2)e^{-2\tau}$, so $e^\tau C(\tau)\to2$.
> 2. The local sensitivity is $m_{\rm eff}=-d\ln C/d\tau=(2e^{-\tau}+3e^{-3\tau})/(2e^{-\tau}+e^{-3\tau})$. At zero it is $5/3$. At $\tau=2$ it is $(2+3e^{-4})/(2+e^{-4})\simeq1.018$.
> 3. A single early-time fit would tend to overestimate the lowest gap because it assigns the fast initial decay to one state. At very late times statistical noise can become large in a numerical calculation. Use a time window whose plateau is supported by the data and a separate check for excited-state contamination.
>
> **Final check.** The inferred gap must lie between one and three in this model because the derivative is a positive weighted average of the two exact gaps.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For a single Euclidean bosonic coordinate with $K=k>0$, what are its variance and connected fourth cumulant?
2. For the Grassmann matrix with rows $(2,1)$ and $(1,3)$, find the normalising determinant and $\langle\eta_1\bar\eta_1\rangle$.
3. For $C(\tau)=a e^{-E_1\tau}+b e^{-E_2\tau}$ with positive weights and $E_2>E_1$, what does $-\partial_\tau\ln C$ measure?

> [!derivation]- Reasoning and checks
> 1. $\ln[Z(J)/Z(0)]=J^2/(2k)$. Two derivatives give $1/k$. Four give zero. The full fourth moment is $3/k^2$ because it includes products of pairs.
> 2. Direct saturation gives $2\cdot3-1=5$. The inverse has $(1,1)$ element $3/5$. Equivalently differentiate $\ln\det K$ with respect to $K_{11}$ to get $K_{22}/\det K$.
> 3. Differentiate and divide to get a weighted mean of $E_1,E_2$ with weights $ae^{-E_1\tau}$ and $be^{-E_2\tau}$. Their ratio decays exponentially, so the large-time limit is $E_1$ if the operator overlaps with that state.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§9.1–9.5.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] ch. 14.
- [IISER Pune BS–MS curriculum, QFT II](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf). Course-depth reference.

