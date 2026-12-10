---
title: "QF04 Quantising the Free Scalar Field"
subject: qft
type: chapter
chapter: 4
part: "II · QFT I"
depth: "QFT I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF02 Relativistic Fields Modes and Propagators]]","[[QM05 The Harmonic Oscillator]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF04 Quantising the Free Scalar Field

◀ [[QF03 Noether Currents and the Electromagnetic Field]] · [[Quantum Field Theory - Course Map]] · [[QF05 Quantising Spinors and Photons]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Canonical quantisation, normal mode expansion, Fock space, microcausality and time ordering.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Start with a single oscillator of frequency $E$ in units with $\hbar=1$. The operator $a^\dagger$ raises its energy by $E$, and $a$ lowers it.
> - On the string each independent mode was already an oscillator. Here its energy quantum is what is counted by a particle detector.
> - The classical field equation stays as an operator equation.

> [!key] After this chapter you can
> - Read a mode occupation as particle number.
> - Relate the equal-time commutator to Fourier orthogonality and distinguish causal response from time ordering.

> [!definition] Definition · Occupation number and vacuum
> An occupation number counts the quanta in one independent mode. The vacuum is annihilated by every mode annihilator. A commutator is $[A,B]=AB-BA$.

> [!postulate] Postulate · Canonical quantisation
> Promote the field and its conjugate momentum to operators. At equal time impose $[\phi(\mathbf x),\pi(\mathbf y)]=i\delta^3(\mathbf x-\mathbf y)$ in units with $\hbar=1$.

## Quantise the oscillator modes

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.3–2.4; Schwartz chs. 2, 6*

- Promote the classical canonical variables to operators with equal-time commutator $[\hat\phi(t,\mathbf x),\hat\pi(t,\mathbf y)]=i\delta^3(\mathbf x-\mathbf y)$ and vanishing field–field and momentum–momentum commutators.
- The finite-box analogue quantises one independent real oscillator at a time. For a single mode write $q=(a+a^\dagger)/\sqrt{2\omega}$ and $p=-i\sqrt{\omega/2}(a-a^\dagger)$.
- Then $[q,p]=i$ implies $[a,a^\dagger]=1$. Substituting into $(p^2+\omega^2q^2)/2$ yields $\omega(a^\dagger a+1/2)$.

In the continuum,
$$
\hat\phi(x)=\int\frac{d^3p}{(2\pi)^3\sqrt{2E_{\mathbf p}}}
  (a_{\mathbf p}e^{-ipx}+a^\dagger_{\mathbf p}e^{ipx}),
\quad E_{\mathbf p}=\sqrt{\mathbf p^2+m^2},
\quad[a_{\mathbf p},a^\dagger_{\mathbf q}]=(2\pi)^3\delta^3(\mathbf p-\mathbf q).
$$
- Hermiticity pairs creation and annihilation in a real field. Taking $\pi=\partial_t\phi$ and evaluating the mixed commutators yields half the Fourier delta from each term.
- From $[a^\dagger a,a^\dagger]=a^\dagger$, a creation operator raises the energy by $E_{\mathbf p}$ and, by translational symmetry, adds momentum $\mathbf p$.
- The vacuum obeys $a_{\mathbf p}|0\rangle=0$. Repeated creators generate the symmetric [[Fock Space]]. In infinite volume momentum eigenstates have distributional normalisation.
- A smeared creation operator builds a normalisable wave packet.

> [!intuition] Distinguish the instrument from the state
> - A field operator asks a question about a spacetime point after suitable smearing. Occupation numbers describe the state being interrogated.
> - A single mode can be occupied by zero, one, or many identical quanta.

> [!example] Energy in two modes · 🔵 Extra beyond
> - Populate a mode of energy $2$ three times and a mode of energy $5$ once. Its excitation energy is $11$ and its free scalar particle count is $4$.
> - The zero-point reference cancels when comparing with the same vacuum. This subtraction is separate from the gravitating vacuum energy question in [[GR04 Einstein Equation and the Newtonian Limit]].

### Start with a box and count the modes before passing to an integral

Take a cubic box of side $L$ with periodic boundaries and volume $V=L^3$. **Count one cell in momentum space.** Periodicity of a plane wave fixes one integer per direction. In units $\hbar=1$,
$$
\begin{aligned}
e^{ip_i(x_i+L)}&=e^{ip_ix_i}
\ \Longrightarrow\ p_iL=2\pi n_i,\qquad \Delta p_i=2\pi/L,\\
\Delta^3p&=(2\pi/L)^3=(2\pi)^3/V,\\
\frac1V\sum_{\mathbf p}F(\mathbf p)
&=\frac1{(2\pi)^3}\sum_{\mathbf p}\Delta^3p\,F(\mathbf p)
\ \longrightarrow\ \int\frac{d^3p}{(2\pi)^3}F(\mathbf p).
\end{aligned}
$$
- The last step is a Riemann sum for a smooth, integrable test function. The factor $V$ counts how many independent momenta fit into a fixed momentum interval.
- A real scalar has the Fourier coefficients of its *classical shape* related by

  $$
  \tilde\phi_{-\mathbf p}=\tilde\phi_{\mathbf p}^*.
  $$
- For each pair $\pm\mathbf p$ this leaves a real cosine coordinate and a real sine coordinate. Each has a conjugate velocity.
- Two real oscillators can equally be described with travelling-mode ladder operators for $+\mathbf p$ and $-\mathbf p$.
- Those operators are independent. Hermiticity already connects the coefficients of $e^{-ipx}$ and $e^{ipx}$ for each momentum in the field expansion.

> [!derivation] Derivation · Normalisation controls the delta function
> **1.** Replace $\int d^3p/(2\pi)^3$ by $V^{-1}\sum_{\mathbf p}$ and use $a^{\rm continuum}_{\mathbf p}\to\sqrt V\,a^{\rm box}_{\mathbf p}$. The field coefficients are $1/\sqrt{2VE_{\mathbf p}}$ and box oscillators obey $[a_{\mathbf p},a^\dagger_{\mathbf q}]=\delta_{\mathbf p\mathbf q}$.
>
> **2.** When you differentiate the field for $\pi$, contracting each $a$ against the corresponding $a^\dagger$ gives $i/(2V)$ times a momentum phase.
>
> **3.** The conjugate term has the same sign because both its time derivative and its commutator have reversed sign. Their sum is $(i/V)\sum_{\mathbf p}e^{i\mathbf p\cdot(\mathbf x-\mathbf y)}$, the periodic delta.
>
> **4.** Taking the large-box limit gives the stated continuum commutator.

> [!intuition] Mode counting is a spectral version of changing coordinates
> - The box makes a table of discrete modes. The continuum limit makes the table dense. What changes is the normalisation of each tabulated state, because nearby momentum bins become small.
> - Integrals and delta functions keep the total probabilities fixed.

### One number state is still spread over field values

- The number operator $N=a^\dagger a$ and the coordinate operator $q$ fail to commute. In a state $|n\rangle$, the cross terms $a^2$ and $(a^\dagger)^2$ move to orthogonal states, so $\langle q^2\rangle=(2n+1)/(2\omega)$.
- Meanwhile $\langle q\rangle=0$ for all number eigenstates. A Gaussian vacuum is spread over field amplitudes even though it has zero excitations.
- A coherent state $a|\alpha\rangle=\alpha|\alpha\rangle$ instead gives an oscillating mean $\langle q(t)\rangle=\sqrt{2/\omega}\operatorname{Re}(\alpha e^{-i\omega t})$.
- Its mean energy above the vacuum is $\omega|\alpha|^2$ and its occupancy has a Poisson distribution.

> [!example] Compare a one-quantum state and a classical-looking mode · 🔵 Extra beyond
> - For $\omega=2$ the state $|1\rangle$ and the coherent state with $\alpha=1$ both have mean excitation energy $2$.
> - The number state has $\langle q(t)\rangle=0$ and coordinate variance $3/4$. The coherent state has $\langle q(t)\rangle=\cos(2t)$, variance $1/4$, and fluctuating occupation.
> - Equal energy expectation is compatible with different means and fluctuations.

### Derive the invariant measure and test whether a field can send a signal

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.4 · units $\hbar=c=1$*

> [!theorem] Theorem · Spacelike commutativity of the free scalar field
> For a canonically quantised free real scalar field, its commutator vanishes at spacelike separation.

> [!intuition] Distinguish a correlation from an intervention
> - A weak source switched on at $y$ changes a later expectation value at $x$ to first order by a term proportional to the commutator.
> - This follows by expanding $U^\dagger\phi(x)U$ to first order in the source. A vacuum two-point function can be nonzero when that change is exactly zero.
> - The cancellation above tells you which quantity answers the signalling question.

> [!proof]+ Proof · Spacelike commutativity of the free scalar field
>
> **1. Derive the Lorentz-invariant integration measure.**
>
> - Why does an on-shell momentum integral contain an energy in the denominator? Start with four-momentum.
> - A proper, time-orientation-preserving Lorentz transformation preserves $d^4p$, $p^2$ and the sign of the energy of an on-shell massive particle.
> - The invariant instruction “integrate over the positive-energy mass shell” can therefore be written $d^4p\,\theta(p^0)\delta((p^0)^2-E_{\mathbf p}^2)$.
> - For a smooth function with simple roots, changing variables separately near each root gives $\delta(f(x))=\sum_i\delta(x-x_i)/|f'(x_i)|$.
> - The two roots here are $\pm E_{\mathbf p}$ and the slope magnitude at each is $2E_{\mathbf p}$. The step function keeps the positive root.
> - The remaining measure is $d^3p/(2E_{\mathbf p})$. Factors of $2\pi$ are the independent Fourier convention.
>
> **2. Expand the commutator in particle modes.**
>
> Now test locality instead of inferring it from a picture of a particle. Insert the mode expansions in the field commutator. Terms with two creators or two annihilators vanish.
>
> The two cross terms have opposite signs because $[a^\dagger,a]=-[a,a^\dagger]$. The momentum delta function removes one integral, giving the ordinary scalar multiple of the identity
> $$
> [\phi(x),\phi(y)]=\int\frac{d^3p}{(2\pi)^3\,2E_{\mathbf p}}
> \big(e^{-ip\cdot(x-y)}-e^{ip\cdot(x-y)}\big).
> $$
>
> **3. Choose a simultaneous frame and pair opposite momenta.**
>
> - For spacelike separation let $\Delta x$ point along one spatial axis.
> - A boost at speed $v=\Delta t/|\Delta\mathbf x|$ along that axis makes the events simultaneous, since $\Delta t'=\gamma(\Delta t-v|\Delta\mathbf x|)=0$.
> - In this frame $\mathbf p\mapsto-\mathbf p$ interchanges the two exponentials and preserves the measure. The integral is zero as a distribution away from the light cone.
> - Its Lorentz invariance proves the same result in the original frame.

> [!derivation] Derivation
> **1.** The commutation relations themselves are a quantisation postulate.
>
> **2.** This proof checks that the free scalar built with them respects relativistic locality. A construction of interacting four-dimensional quantum fields from axioms is outside scope.

## What does each two-point function compute?

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.3–2.4; Schwartz chs. 2, 6*

- Substitute the expansion into $\langle0|\phi(x)\phi(y)|0\rangle$. Only $a a^\dagger$ survives, giving $\int d^3p\ e^{-ip(x-y)}/[(2\pi)^3 2E_{\mathbf p}]$.
- Subtract the expression with $x,y$ exchanged to obtain the commutator.
- It vanishes at equal time for distinct points and, by Lorentz covariance, at every spacelike separation since one can boost such a pair to equal time.
- This is microcausality for the free scalar.

- Time ordering instead gives

  $$
  \langle0|T\phi(x)\phi(y)|0\rangle=\theta(x^0-y^0)W(x-y)+\theta(y^0-x^0)W(y-x).
  $$
- The equivalent momentum integral has numerator $i$ and denominator $p^2-m^2+i0$.
- The poles in $p^0$ are displaced below the real axis at $+E$ and above at $-E$, so closing the contour selects the appropriate frequency for either time ordering.
- A retarded kernel from [[QF02 Relativistic Fields Modes and Propagators]] has both poles below the real axis and computes the response to a source.
- A Feynman correlator can be nonzero at spacelike separation, while the commutator that controls causal response still vanishes there.

> [!example] Check a single mode at equal times · 🔵 Extra beyond
> - In the ground state $\langle q^2\rangle=1/(2\omega)$. For $\omega=2$, the variance is $0.25$ and the rms amplitude is $0.50$ in consistent oscillator units.
> - Vacuum need not mean zero variance.


![[fig_qf04_fock.png|650]]
*A ladder of equally spaced energies belongs to each mode. Occupation counts quanta of that mode.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Massive modes and causal response
> Move along the dispersion curve and compare the slope with phase velocity.
>
> ![[qf_modes.png|720]]
>
> **Try:** Start with m = 2 and momentum 1.5 to get group speed 0.60c and phase speed 1.67c. Reduce the mass to zero and both approach c.
>
> [▶ Open the tool in your browser](../Assets/interactive/qf_modes.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/qf_modes.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Get time ordering from the contour rather than memorising the prescription

- For one spatial momentum define $I(t)=\int dp^0\,i e^{-ip^0t}/[2\pi((p^0)^2-E^2+i0)]$. For $t>0$, the factor decays in the lower half plane, and the contour closes clockwise around the displaced $+E$ pole.
- The clockwise sign cancels the $i$ in the integrand after taking the residue. Thus $I(t)=e^{-iEt}/(2E)$. For $t<0$, close above instead and get $e^{iEt}/(2E)$ from the displaced $-E$ pole.
- These are the two time-ordered pieces.
- Multiplying the Fourier kernel by $p^2-m^2$ diagnoses the contact source in its differential equation, with an overall sign or $i$ determined by the stated kernel convention.

> [!pitfall] Two distinct statements about spacelike points
> - Microcausality demands zero commutator at spacelike separation. Correlation of vacuum fluctuations between spacelike points is compatible with that demand.
> - A measurement correlation and the controllable change produced by a source are different quantities.

> [!connection] Keep using the same oscillator toolbox
> - The one-mode results are the ones in [[QM05 The Harmonic Oscillator]] and [[QM06 The Oscillator Toolbox]]. [[QF06 Perturbation Theory and QED Scattering]] interprets the Feynman two-point function as a contraction.
> - [[QF07 Path Integrals and Semiclassical Physics]] derives the same free correlations from a Gaussian source integral.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Classical normal modes"] --> B
  B["Oscillator algebra"] --> C
  C["Fock states"] --> D["Time-ordered propagator"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - The free Hamiltonian is an oscillator sum. Creation operators change occupation and energy. Commutators enforce locality, while the Feynman propagator computes time-ordered correlators.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Compute $a|3\rangle$ in a unit-normalised one-mode Fock basis.
2. What is the retarded propagator's support?

> [!solution]- Solutions
> 1. $\sqrt3|2\rangle$.
> 2. Only on or inside the future light cone.

### Guided problem · Construct a normalisable one-particle state

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- In a box, take two distinct scalar oscillator modes with energies $2$ and $5$. Prepare a one-particle superposition with amplitudes $3/\sqrt{10}$ and $i/\sqrt{10}$.
- Calculate the energy probabilities, its variance and a field-matrix element. Then compare it with a state of uncertain particle number.

> [!solution]- Worked solution
> 1. The number operator gives one on both basis states. The norm is $9/10+1/10=1$. The energy is $2$ with probability $0.9$ and $5$ with probability $0.1$. Thus $\langle H\rangle=2.3$ and $\langle H^2\rangle=0.9(4)+0.1(25)=6.1$ after dropping the common vacuum energy. The variance is $6.1-2.3^2=0.81$.
> 2. Apply the field expansion and project onto the vacuum. Only the two annihilation terms survive, giving a coherent sum of the two phases $e^{-ipx}$ with the box factors $1/\sqrt{2VE_{\mathbf p}}$. The phase $i$ between the weights can affect this position-dependent amplitude despite dropping out of an energy eigenbasis measurement.
> 3. Within a sector of definite number, $\langle1|\phi|1\rangle=0$ because the field shifts the number by one. For $(|0\rangle+|1\rangle)/\sqrt2$ in a single mode, the vacuum–particle cross term survives and the mean field can oscillate. A nonzero mean field and a one-particle wave-packet amplitude are distinct quantities.
>
> **Final check.** The state has exact particle number but uncertain energy. Quantisation supplies both observables, and a state need not be an eigenstate of both.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. If $H=E(a^\dagger a+1/2)$, why does one extra quantum have energy $E$ even in a mode already occupied by three quanta?
2. Evaluate $\int dp^0\,\theta(p^0)\delta((p^0)^2-25)\,(p^0)^2$.
3. Why can a nonzero vacuum correlation between spacelike points fail to transmit a message, even if a detector is very sensitive?

> [!derivation]- Reasoning and checks
> 1. Use $[a^\dagger a,a^\dagger]=a^\dagger$ to get $Ha^\dagger|3\rangle=a^\dagger H|3\rangle+Ea^\dagger|3\rangle$. The normalisation factor $\sqrt4$ affects the state's norm, not the energy difference.
> 2. The roots are $\pm5$ and the absolute slope is $10$ at either root. The step selects $+5$. The integral is therefore $25/10=2.5$. This is the one-dimensional change of variable behind the mass-shell measure.
> 3. Expand a local unitary $U=1+i\epsilon A(x)+\cdots$. Its change to $B(y)$ is proportional to $[B(y),A(x)]$. Commuting spacelike observables give zero change independently of the initial value of $\langle A(x)B(y)\rangle$. Sensitivity affects the noise floor of a permitted response.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§2.3–2.4.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] §§2.2–2.3 and 6.2.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/fourier-analysis-and-integral-transforms/distributions.pdf#page=19|Avtar, Delta-function identities (fourier.delta-identities), PDF p. 19]].

