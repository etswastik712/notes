---
title: "QF13 Determinants Solitons and Instantons"
subject: qft
type: chapter
chapter: 13
part: "III · QFT II applications"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF07 Path Integrals and Semiclassical Physics]]","[[QF12 Electroweak Theory Symmetry Breaking and Anomalies]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF13 Determinants Solitons and Instantons

◀ [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] · [[Quantum Field Theory - Course Map]] · [[QF14 Radiative and Collider Calculations]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Gaussian fluctuation determinants, Gel'fand–Yaglom, transfer matrices, kinks and dilute instanton sums.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A stationary path kills the linear term in an action expansion. The matrix of second derivatives governs Gaussian fluctuations about that path.
> - Multiplying its eigenvalues gives a determinant. A zero eigenvalue means the Gaussian integral along that direction needs a different treatment.

> [!key] After this chapter you can
> - Evaluate a constant-frequency determinant ratio with an initial-value problem.
> - Obtain a kink tension and trace how tunnelling lifts double-well degeneracy.

> [!definition] Definition · Fluctuation operator and zero mode
> The fluctuation operator is the second variation of the action around a stationary configuration. A zero mode is an admissible nonzero disturbance annihilated by that operator.

> [!assumption] Assumption · Semiclassical expansion
> Keep the Gaussian term for nonzero modes when the saddle controls the integral. Treat translations and other zero modes as separate collective coordinates.

## Fluctuation determinants as an ODE

<span class="scope-extra-book">extra · book</span> *IISER Pune QFT II; Schwartz ch. 14*

- Write $q=q_{\rm cl}+\eta$ with fixed endpoints. For Euclidean action the quadratic variation is $\tfrac12\int d\tau\,\eta(-m\partial_\tau^2+V''(q_{\rm cl}))\eta$.
- Expand in the operator's eigenbasis. Each Gaussian gives a factor proportional to $\lambda_n^{-1/2}$ and the product is a determinant to power $-1/2$.
- Ratios to a common reference cancel the overall normalisation.
- In one dimension with Dirichlet data, the Gel'fand–Yaglom result for operators $-\partial_\tau^2+U$ and $-\partial_\tau^2+U_0$ gives $\det L/\det L_0=y(T)/y_0(T)$, where $Ly=0$, $y(0)=0$ and $y'(0)=1$, and likewise for $y_0$.
- The theorem applies to regular potentials under the stated boundary conditions with nonzero reference determinant.
- A zero eigenvalue requires explicit treatment and a reduced determinant.

> [!intuition] Curvature around the path determines the spread
> A saddle with a shallow direction admits larger fluctuations. A quadratic eigenvalue of zero signals a family of saddles or another breakdown of the ordinary Gaussian estimate.

> [!example] Free and oscillator fluctuation ratios · 🔵 Extra beyond
> - For $U=\omega^2$, $y(T)=\sinh(\omega T)/\omega$. The free comparison $U_0=0$ gives $y_0(T)=T$. At $\omega T=2$, the ratio is $\sinh(2)/2\simeq1.8134$ and the normalised Gaussian amplitude factor is $0.743$.

- A transfer matrix for the zero-field one-dimensional Ising chain has $T_{ss'}=\exp(Kss')$, $s=\pm1$. The symmetric and antisymmetric eigenvalues are $2\cosh K$ and $2\sinh K$.
- Inserting spin switches between these sectors, so $\langle s_0s_r\rangle=(\tanh K)^r$ in the infinite chain. At $K=1$, $\xi=-1/\ln(\tanh1)\simeq3.67$ lattice spacings.
- This is the discrete analogue of extracting an excitation gap from Euclidean correlator decay.

### See the transfer matrix working as a calculation

In spin basis $s=\pm1$, each diagonal entry of $T$ is $e^K$ and each off-diagonal entry $e^{-K}$. Define $v_\pm=(1,\pm1)^T/\sqrt2$. Multiply each vector by the transfer matrix, component by component:
$$
T v_\pm=\frac1{\sqrt2}
\begin{pmatrix}e^K&e^{-K}\\ e^{-K}&e^K\end{pmatrix}\binom{1}{\pm1}
=\frac1{\sqrt2}\binom{e^K\pm e^{-K}}{e^{-K}\pm e^K}
=(e^K\pm e^{-K})v_\pm .
$$
- Thus $T^Nv_\pm=\lambda_\pm^Nv_\pm$ with $\lambda_\pm=e^K\pm e^{-K}$. A trace in this basis adds the two diagonal entries.
- For a periodic chain, summing products of adjacent Boltzmann factors gives

  $$
  \begin{aligned}
  Z_N&=\operatorname{tr}T^N\\
  &=\lambda_+^N+\lambda_-^N
  \end{aligned}.
  $$
- A spin insertion acts as $\operatorname{diag}(1,-1)$ in the original basis and exchanges the transfer eigenvectors.
- For a separation $r$, $N\gg r$ and positive $K$, the correlation thus tends to $(\lambda_-/\lambda_+)^r$. Entropy of domain walls keeps the one-dimensional short-range model from having a finite-temperature ordered phase.
- As $K\to\infty$, $\tanh K$ approaches one and the correlation length grows.

> [!intuition] Follow which eigenvector carries the long-distance signal
> - Each transfer step suppresses a subleading eigenvector relative to the largest one. An insertion can place the system in that subleading sector for part of the journey.
> - The length of that segment is what the correlator remembers.

> [!derivation] Derivation · Check the small-potential limit of a determinant ratio
> - With $U=\omega^2$ the ratio $\sinh(\omega T)/(\omega T)=1+(\omega T)^2/6+\cdots$. The leading determinant change is positive for a positive mass term.
> - Every Dirichlet eigenvalue $n^2\pi^2/T^2+\omega^2$ also increases, so the sign is consistent with the independent eigenvalue route.

### Prove the determinant rule on the same time lattice as the path integral

<span class="scope-extra-book">extra · book</span> *One-dimensional Gel'fand–Yaglom construction with fixed endpoints*

> [!theorem] Theorem · Dirichlet determinant ratio in one dimension
> For smooth potentials and a nonsingular reference Dirichlet operator, the regulated determinant ratio equals the ratio of the endpoint values of two specified initial-value solutions.

> [!intuition] Why a zero at the far end matters
> - We already imposed zero displacement at the near end. If a nontrivial zero-eigenvalue solution also vanishes at the far end, it satisfies both fluctuation boundary conditions.
> - That is precisely when the determinant must vanish. Along such a direction the Gaussian saddle integral needs a separate coordinate, as happens for translations of an instanton.

> [!proof]+ Proof · Dirichlet determinant ratio in one dimension
>
> **1. Represent the differential operator on a lattice.**
>
> - Break $[0,T]$ into $N+1$ equal spacings $a=T/(N+1)$. Fluctuations at the two ends vanish, leaving $N$ unknowns.
> - The centred representation of $a^2L$ for $L=-d^2/d\tau^2+U$ is tridiagonal, with diagonal entries $b_j=2+a^2U(ja)$ and off-diagonals $-1$.
> - Let $D_j$ be the determinant of the first $j$ rows and columns and use $D_0=1$. Directly $D_1=b_1$ and $D_2=b_1b_2-1$.
>
> **2. Obtain a recurrence for its determinant.**
>
> Expanding along the last row at a general $j$ gives
>
> $$
> D_j=b_jD_{j-1}-D_{j-2}.
> $$
>
> The second term comes from selecting both off-diagonal neighbours in the determinant.
>
> **3. Match the recurrence to an initial-value solution.**
>
> - Now start a *homogeneous* difference equation with $y_0=0$, $y_1=a$ and $y_{j+1}=b_j y_j-y_{j-1}$. This is the finite-difference form of $Ly=0$ with initial derivative one.
> - Its first two values after $y_0$ are $a$ and $ab_1$. Induction using the determinant recurrence proves $y_{j+1}=aD_j$.
> - Thus the full determinant can be read from the value of an initial-value solution at the *other* endpoint.
>
> **4. Take the ratio before taking the continuum limit.**
>
> - Divide by the same lattice determinant for a reference potential $U_0$. Both the factor $a$ and the $a^{-2N}$ used to undo the rescaling cancel.
> - For smooth potentials the difference solutions converge to the ODE solutions as $a\to0$. The ratio becomes $y(T)/y_0(T)$ provided the reference determinant is nonzero.

- This derivation establishes the ratio for these Dirichlet operators. Boundary conditions involving derivatives change the endpoint expression.
- General spectral regularisation for higher-dimensional operators is outside this argument.

## Static kinks and tunnelling trajectories

<span class="scope-extra-book">extra · book</span> *IISER Pune QFT II; Schwartz ch. 14*

- For $V(\phi)=\tfrac{\lambda}{4}(\phi^2-v^2)^2$ in one space dimension, finite energy permits different signs at spatial infinity.
- Multiply the static equation $\phi''=V'(\phi)$ by $\phi'$ to get $\phi'^2/2=V$. The kink satisfies $\phi'= \sqrt{\lambda/2}(v^2-\phi^2)$ between the minima.
- Separation yields $\phi(x)=v\tanh[v\sqrt{\lambda/2}(x-x_0)]$.
- Its energy is

  $$
  \int_{-v}^v d\phi\,\sqrt{2V}=(2\sqrt2/3)\sqrt\lambda\,v^3.
  $$
- Endpoints fix the topological charge $(\phi(+\infty)-\phi(-\infty))/(2v)$, unchanged by smooth finite-energy deformations with fixed vacuum endpoints.
- The centre $x_0$ is a collective coordinate. Quantising small vibrations about a kink uses its stability operator and treats this translation separately.

- For an instanton in Euclidean time the same shape interpolates between minima for a unit-mass double well. Different centres give one integration over time per event.
- In the dilute limit $n$ ordered centres contribute a volume $T^n/n!$ times $K^n e^{-nS_0/\hbar}$, with fluctuation factor $K$.
- Same-well histories take even $n$, giving a cosh; opposite-well histories take odd $n$, giving a sinh. Their even and odd combinations carry the two exponents of energies $E_0\mp\hbar K e^{-S_0/\hbar}$ at leading order.
- The kink energy here is classical. The instanton action appears in a quantum tunnelling amplitude.

> [!example] Compare two sectors · 🔵 Extra beyond
> In the scaled kink with $\lambda=2,v=1$, the inverse width is one and its energy is $4/3$ in consistent units. An antikink has equal energy and the opposite topological charge.


![[fig_qf13_kink.png|650]]
*Two topological sectors of the scaled double well can be joined by a kink or the reverse profile.*

### Relate the classical bound to the topology

> [!derivation] Derivation
> **1.** For the kink energy write $\frac12\phi'^2+V=\frac12[\phi'-\sqrt{2V}]^2+\phi'\sqrt{2V}$ between its vacuum values.
>
> **2.** The second term integrates to the fixed endpoint difference of an antiderivative.
>
> **3.** Therefore a monotonically increasing solution saturates the bound when $\phi'=\sqrt{2V}$.
>
> - Translation of the solution preserves the energy, giving a zero mode proportional to $\phi'$ in its fluctuation operator.
> - In Euclidean time integrating the instanton centre replaces the corresponding singular Gaussian factor.
>
> **4.** For two wells at large separation in time, the approximate addition of independent actions justifies the dilute exponentials. Close pairs change the prefactor and can require interactions between saddles.
>
> **5.** For an Abelian Higgs vortex in two spatial dimensions, write $\phi(r,\theta)\to(v/\sqrt2)e^{in\theta}$ at large $r$.
>
> - To have finite energy, angular covariant gradients must vanish asymptotically, hence
>
>   $$
>   \oint q\,\mathbf A\cdot d\mathbf l=2\pi n.
>   $$
> - Stokes's theorem gives flux $2\pi n/q$ in the present sign convention. Continuity forces the order parameter to vanish at a nonzero-winding core in a regular gauge.
> - Far from the core the magnetic field is screened on the vector mass scale.
>
> **6.** The scalar amplitude heals over a scale controlled by its radial mass.
>
> **7.** This example links a topological integer, a gauge field and a measurable flux.

> [!example] Two windings and one control calculation · 🔵 Extra beyond
> - For an illustrative natural-unit charge $q=0.5$, one winding has flux $4\pi$, while $n=-2$ has flux $-8\pi$. The sign is orientation.
> - Changing the scalar potential changes the core profile but leaves the asymptotic integrality statement intact as long as the same finite-energy conditions apply.

> [!connection] This calculation uses two chapters' inputs
> [[QF07 Path Integrals and Semiclassical Physics]] supplies the saddle expansion and source formalism. [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] supplies the gauge mass mechanism, reused here to understand the two characteristic lengths.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Stationary path"] -->
  B["Gaussian determinant"] -->
  C["Topological zero mode"] -->
  D["Splitting and spectrum"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> A saddle fixes the leading exponential, and its fluctuation operator fixes the prefactor. Fix the boundary problem for determinants, separate zero modes, and sum multiple tunnelling events if the time interval is large.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. A fluctuation determinant doubles with the saddle action fixed. By what factor does a bosonic Gaussian amplitude change?
2. Why must a kink and antikink appear alternately in double-well tunnelling?

> [!solution]- Solutions
> 1. $1/\sqrt2$.
> 2. Each moves the system to the other minimum; the next event must start there.

### Guided problem · Use the energy bound to classify a kink and an instanton

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Set $\lambda=2,v=1$ in the double-well example. Find the spatial derivative at the centre of the kink and check its energy by integrating its profile.
- Then estimate the effect on tunnelling of changing the action in units of $\hbar$ from 4 to 6.

> [!solution]- Worked solution
> 1. The kink shape is $\tanh(x-x_0)$, so its derivative at the centre is one. It solves $\phi'=1-\phi^2$. Along this solution the gradient energy and potential energy are equal, and their sum is $\operatorname{sech}^4(x-x_0)$.
> 2. Substitute $y=\tanh(x-x_0)$ so $dy=(1-y^2)dx$. The integral of $\operatorname{sech}^4$ becomes $\int_{-1}^{1}(1-y^2)dy=4/3$, agreeing with the endpoint bound. Translating $x_0$ leaves the energy unchanged.
> 3. For an imaginary-time trajectory, the leading amplitude instead contains $\exp(-S_0/\hbar)$. Increasing $S_0/\hbar$ by two reduces the leading amplitude factor by $e^{-2}\simeq0.135$, provided changes to determinant prefactors are treated separately. Approximations that compare amplitudes to probabilities must square only after choosing the physical process.
>
> **Final check.** The same shape formula can describe a static spatial profile or a Euclidean trajectory. Its role in the calculation follows from which coordinate it depends on and which boundary data are fixed.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. A dimensionless Dirichlet fluctuation matrix has diagonal $(2,3,2)$ and off-diagonals $-1$. Find its determinant by initial values.
2. Why does translating an isolated kink give a fluctuation zero mode?
3. A dilute gas has tunnelling weight $kT$ per event. How do paths returning to their original well differ from paths ending in the other well?

> [!derivation]- Reasoning and checks
> 1. Start $D_0=1,D_1=2$. The recurrence gives $D_2=3(2)-1=5$ and $D_3=2(5)-2=8$. A direct determinant expansion produces the same number.
> 2. Each translated profile $\phi(x-X)$ obeys the same stationary field equation. Differentiate that equation with respect to $X$. The resulting linearised operator annihilates $-\phi'(x-X)$. Boundary conditions must admit that shift for it to be an exact zero mode.
> 3. Starting in one well, each passage toggles the well. Ordered event times supply $T^n/n!$. Summing even powers gives $\cosh(kT)$ and odd powers gives $\sinh(kT)$, explaining the two exponentials and the associated level splitting.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] ch. 14, functional integral and Gaussian methods.
- [IISER Pune BS–MS curriculum, QFT II](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf), the topics of semiclassical physics and Abelian Higgs vortices.
- [Gerald Dunne, Functional Determinants in Quantum Field Theory](https://arxiv.org/abs/0711.1178), §2 for the one-dimensional Gel'fand–Yaglom ratio.

