---
title: "QF02 Relativistic Fields Modes and Propagators"
subject: qft
type: chapter
chapter: 2
part: "I · Classical field theory"
depth: "QFT I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF01 From Oscillators to Classical Fields]]","[[ED11 Relativistic Electrodynamics]]","[[Fourier and Laplace Transforms]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF02 Relativistic Fields Modes and Propagators

◀ [[QF01 From Oscillators to Classical Fields]] · [[Quantum Field Theory - Course Map]] · [[QF03 Noether Currents and the Electromagnetic Field]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Lorentz-invariant scalar action, Klein–Gordon modes, Cauchy data and causal Green functions.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A real scalar assigns one number to each event. Two observers can give that event different coordinates and still agree on the number.
> - We want an equation that predicts the same reading in both descriptions. In this chapter $c=1$ so the time axis is measured in length units.

> [!key] After this chapter you can
> - Build a Lorentz scalar from field gradients.
> - Derive the normal-mode dynamics and solve a forced oscillator with a retarded kernel.
> - Distinguish the group velocity of a packet from the phase velocity of a crest.

> [!definition] Definition · Real scalar and source
> - A scalar assigns one real number to an event independent of which inertial frame labels it.
> - A source $J$ prescribes an external drive.
> - A Green function is the response of a linear equation to a unit impulse.

> [!model] Model · Free relativistic field
> Choose a local action quadratic in the field and its first derivatives, invariant under Lorentz transformations when the source transforms with the field. A positive mass squared gives stable oscillations about zero.

## The relativistic scalar

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

The string singles out its rest frame. Build the simplest relativistic field by taking a scalar field, whose value at the same event is independent of the coordinates: $\phi'(x')=\phi(x)$.

For this vault's flat-spacetime QFT use $\eta=\operatorname{diag}(1,-1,-1,-1)$, $x^0=t$ and $\hbar=c=1$.

The quantity $\partial_\mu\phi\,\partial^\mu\phi=\dot\phi^2-|\nabla\phi|^2$ is invariant because a Lorentz transformation preserves $\eta$.

The integration measure $d^4x$ is invariant under proper Lorentz transformations. A simple action is
$$
S=\int d^4x\,\left(\tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2+J\phi\right).
$$
- $J$ is an external scalar source. Its profile plays the role of a driving force.
- The coupled action is covariant if $J$ transforms with the coordinates, even though a chosen source profile can break the symmetries of a specific system.

Vary $\phi$ using [[Field Euler–Lagrange Equation]]. The derivative term becomes $-\Box\phi\,\delta\phi$ plus the boundary term, and the other terms give $(-m^2\phi+J)\delta\phi$. This is the [[Klein–Gordon Equation]],
$$
(\Box+m^2)\phi=J,\qquad \Box=\partial_t^2-\nabla^2 .
$$
- The canonical energy density for $J=0$ is $\frac12(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2)$. In four spacetime dimensions the action has mass dimension zero, so $[\mathcal L]=4$, $[\phi]=1$, $[J]=3$.
- A pattern $\phi$ here is an observable classical field configuration.
- In [[QF04 Quantising the Free Scalar Field]] it gives rise to an operator, and a quantum state specifies probabilities for field measurements.

> [!intuition] A shift to a different observer changes space and time derivatives together
> Space and time derivatives appear with opposite signs because Minkowski spacetime uses an indefinite metric. Positivity of the free energy comes from the Legendre transform and has both derivative terms with plus signs.

### Build the invariant one algebraic step at a time

> [!proposition] Lorentz invariance of the wave operator
> A twice continuously differentiable scalar satisfies $\Box'\phi'(t',\mathbf x')=\Box\phi(t,\mathbf x)$ at corresponding events. Use $c=1$, signature $(+---)$ and an $x$ boost of speed $\beta$, with $\gamma=(1-\beta^2)^{-1/2}$.

> [!proof]+ Change the differentiation variables before squaring
> **1. Use the inverse boost.** At fixed $x'$, changing $t'$ changes both original coordinates. Apply the chain rule to $\phi'(t',x')=\phi(t,x)$.
> $$
> \begin{aligned}
> t&=\gamma(t'+\beta x'),&x&=\gamma(x'+\beta t'),\\
> \partial_{t'}&=\frac{\partial t}{\partial t'}\partial_t+\frac{\partial x}{\partial t'}\partial_x
> =\gamma(\partial_t+\beta\partial_x),\\
> \partial_{x'}&=\frac{\partial t}{\partial x'}\partial_t+\frac{\partial x}{\partial x'}\partial_x
> =\gamma(\beta\partial_t+\partial_x).
> \end{aligned}
> $$
> **2. Apply each derivative twice.** The boost coefficients are constant. Smoothness lets us interchange the mixed derivatives.
> $$
> \begin{aligned}
> \partial_{t'}^2&=\gamma^2(\partial_t^2+2\beta\partial_t\partial_x+\beta^2\partial_x^2),\\
> \partial_{x'}^2&=\gamma^2(\beta^2\partial_t^2+2\beta\partial_t\partial_x+\partial_x^2),\\
> \partial_{t'}^2-\partial_{x'}^2&=\gamma^2(1-\beta^2)(\partial_t^2-\partial_x^2)
> =\partial_t^2-\partial_x^2 .
> \end{aligned}
> $$
> **3. Restore the transverse directions.** The boost leaves $y,z$ unchanged.
>
> - Subtract $\partial_y^2+\partial_z^2$ on both sides to obtain $\Box'=\Box$. Adding $m^2\phi$ preserves the transformation law because $m$ is a fixed scalar.
> - The uncancelled mixed term in the first line shows what would go wrong if a field equation contained $\partial_t^2$ alone.

> [!derivation] Derivation · Work out dimensions before naming the constants
> **1.** An inverse coordinate has dimension of energy when $\hbar=c=1$, so $[d^4x]=-4$. Unitless $S/\hbar$ fixes $[\mathcal L]=4$.
>
> **2.** The kinetic density gives $2+2[\phi]=4$.
>
> - The mass term then gives $[m]=1$ and the source term $[J]=3$. A coefficient multiplying $\phi^4$ has mass dimension zero in four dimensions.
> - In SI units a particle mass in the dispersion appears as $mc^2$, and $\omega^2=c^2k^2+(mc^2/\hbar)^2$ in frequency units.

> [!intuition] The gap is a uniform oscillator's frequency
> - Put the whole scalar field at the same displaced value. There are no gradients to pull neighbouring regions against each other.
> - For $m>0$ there is still restoring acceleration $-m^2\phi$. For $m=0$ a constant field can sit still at any value in this free model.

## Solve the field by solving its modes

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

> [!derivation] Derivation
> **1.** With spatial transform $\phi(t,\mathbf x)=\int d^3k\,(2\pi)^{-3}\tilde\phi_{\mathbf k}(t)e^{i\mathbf k\cdot\mathbf x}$, the Laplacian multiplies by $-|\mathbf k|^2$. Consequently
> $$
> \ddot{\tilde\phi}_{\mathbf k}+\omega_k^2\tilde\phi_{\mathbf k}=\tilde J_{\mathbf k},
> \qquad \omega_k=\sqrt{k^2+m^2}.
> $$
> Reality imposes $\tilde\phi_{-\mathbf k}=\tilde\phi_{\mathbf k}^*$. In a finite periodic box the independent real cosine and sine amplitudes make the oscillator count transparent.
>
> **2.** The free solution for each mode is its initial amplitude times $\cos\omega_k t$ plus its initial velocity times $\sin\omega_k t/\omega_k$. On the massless zero mode use the limit $\sin\omega t/\omega\to t$.
>
> **3.** A narrow packet moves approximately at $d\omega/dk=k/\omega$. A crest of a plane wave follows $\omega/k$.
>
> **4.** The phase speed can exceed one for $m\ne0$, while the group speed is less than one and the principal part $\Box$ sets the signal cone.

> [!example] A massive wave packet · 🔵 Extra beyond
> - With $m=2\,\mathrm{eV}$ and $k=1.5\,\mathrm{eV}$, $\omega=2.5\,\mathrm{eV}$. Group speed is $0.60c$ and phase speed is $1.67c$.
> - Here $k$ and $\omega$ stand for $\hbar k_{\rm SI}c$ and $\hbar\omega_{\rm SI}$ in energy units. A free massless mode with the same wave number has both speeds $c$.

![[fig_qf02_modes.png|680]]
*The gap at zero momentum is $m$. The slope is the group speed. The massless line has slope one throughout.*

### Derive the envelope speed from two waves

> [!derivation] Derivation
> **1.** In one dimension add two cosine waves with wavenumbers $k\pm\Delta k/2$ and frequencies $\omega\pm\Delta\omega/2$.
>
> **2.** The addition identity gives a rapid carrier $\cos(kx-\omega t)$ times a slow envelope $2\cos((\Delta k\,x-\Delta\omega\,t)/2)$.
>
> **3.** The carrier phase speed is $\omega/k$. The envelope speed is $\Delta\omega/\Delta k$ and tends to $\omega'(k)$.
>
> **4.** For a packet centred on $k_0$, expansion gives
>
> $$
> \omega(k)=\omega_0+v_g(k-k_0)+\omega''(k_0)(k-k_0)^2/2+\cdots.
> $$
>
> **5.** The first derivative translates the envelope.
>
> **6.** The quadratic term makes different constituents gradually slip and the packet spread.

> [!derivation] Derivation · Check how curvature in the dispersion controls spreading
> **1.** For $\omega=\sqrt{k^2+m^2}$, differentiation yields $v_g=k/\omega$ and $\omega''=m^2/\omega^3$.
>
> **2.** For a Gaussian momentum amplitude $\exp[-(k-k_0)^2/(2s_k^2)]$ in a narrow-band approximation, the integrand acquires a quadratic phase $-it\,\omega''(k-k_0)^2/2$. Completing the Gaussian integral gives an amplitude envelope whose width parameter grows by $\sqrt{1+(t\,\omega''s_k^2)^2}$.
>
> **3.** The linear phase centres it at $v_gt$.
>
> **4.** This approximation assumes the cubic and higher phases are small across its bandwidth.

> [!example] Separate translation and spreading · 🔵 Extra beyond
> - For $m=2, k_0=1.5$ use $\omega_0=2.5$, $v_g=0.6$ and $\omega''=0.256$ in consistent units. A band $s_k=0.25$ has a spreading parameter $t\omega''s_k^2=0.016t$.
> - After $t=10$ the centre has moved six length units and the width factor is only $1.013$. A plane wave extends everywhere and by itself provides no test of signal speed.

## Restoring locality after Fourier decomposition

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

The [[Retarded Green Function]] responds after an input. For one mode solve $(\partial_t^2+\omega_k^2)g(t)=\delta(t)$. Choose $g(t<0)=0$. A jump in $g$ would create $\delta'(t)$, so $g(0^+)=0$. Integrating the equation across zero then fixes $g'(0^+)=1$. Hence
$$
g_{\rm ret}(t;k)=\theta(t)\frac{\sin\omega_k t}{\omega_k},\qquad
\tilde\phi_{\mathbf k}=\tilde\phi_{\mathbf k}^{\rm hom}
+\int_{-\infty}^t dt'\,g_{\rm ret}(t-t';k)\tilde J_{\mathbf k}(t').
$$
- Fourier transform back in $\mathbf k$ to obtain $G_{\rm ret}(x-x')$. In $3+1$ dimensions the massless response to a point impulse is $\theta(t)\delta(t-r)/(4\pi r)$ for $r>0$.
- The massive retarded response has an interior tail as well and vanishes outside the future light cone.
- Hyperbolic PDE evolution expresses this as a domain of dependence: only initial data and sources in the past causal cone can affect the event.

> [!intuition] Tell the kernel to answer the question you asked
> - To compute a signal from a switch at a specified time, impose a retarded condition. The same differential operator also has an advanced inverse and a time-ordered Green function.
> - [[QF04 Quantising the Free Scalar Field]] uses the Feynman prescription for amplitudes. Boundary conditions are part of the choice of inverse.

> [!example] A mode kicked at time zero · 🔵 Extra beyond
> - In scaled time choose $\omega=2$, an impulse of strength $3$, and zero pre-existing motion. The kick changes $\dot q$ from $0$ to $3$ and leaves $q$ continuous.
> - The displacement is $q=\tfrac32\sin 2t$ for $t>0$. At $t=\pi/4$ it first reaches $1.5$, with zero instantaneous speed.

### A step drive and the initial-value meaning of the retarded inverse

- A sustained source differs from a sudden impulse. Set $J(t)=J_0\theta(t)$ for one mode with no prior motion.
- Convolution gives

  $$
  \int_0^t J_0\sin[\omega(t-t')]/\omega\,dt'=(J_0/\omega^2)(1-\cos\omega t).
  $$
- Thus the final equation is $\ddot q+\omega^2q=J_0$ for $t>0$. The applied force shifts the oscillator's equilibrium, and the initial state still determines the oscillation around it.

> [!example] Follow the response through switch-on · 🔵 Extra beyond
> - For $\omega=2$ and $J_0=3$,
>
>   $$
>   \begin{aligned}
>   q(0)&=\dot q(0)\\
>   &=0
>   \end{aligned}.
>   $$
> - At $t=\pi/4$ the displacement is $0.75$ and $\dot q=1.5$. At $t=\pi/2$ the velocity vanishes and the displacement is $1.50$, twice the new equilibrium.
> - Compare with the impulse in the previous example, which gives the same peak but reaches it sooner. In the massless zero-frequency limit the step response tends to $J_0t^2/2$ as an accelerated free coordinate should.

> [!pitfall] A delta source does not make the coordinate jump
> - Integrating its equation across the source changes its velocity. A jump in the coordinate would introduce a derivative of a delta in the second derivative.
> - The distribution counting is what distinguishes an impulse from a discontinuous initial condition.

### Recover the simple causal picture in one spatial dimension

> [!derivation] Derivation
> **1.** For $m=0$ and $J=0$, introduce $r=x-t$ and $s=x+t$.
>
> **2.** Then
>
> $$
> \partial_t^2-\partial_x^2=-4\partial_r\partial_s.
> $$
>
> The general twice-differentiable solution is $F(r)+G(s)$.
>
> **3.** For initial height $f$ and velocity $g$, solving $F(x)+G(x)=f(x)$ and $-F'(x)+G'(x)=g(x)$ yields
> $$
> \phi(t,x)=\tfrac12[f(x-t)+f(x+t)]+\tfrac12\int_{x-t}^{x+t}g(z)\,dz .
> $$
> Only data in the interval bounded by the two backward light rays can enter. Lower-order mass terms modify how data inside the domain combine.
>
> **4.** The same principal part fixes the limiting speeds.

> [!connection] The same transform and different eventual questions
> - The spatial transform is the one in [[Fourier and Laplace Transforms]]. The causal Green function answers how a field responds to a source.
> - Quantum time ordering in [[QF04 Quantising the Free Scalar Field]] instead prepares a useful correlator for perturbation theory.
> - Exam questions often change only the kernel while leaving the operator on the left side the same.

### Why can a Fourier integral over all space still give a causal answer?

<span class="scope-extra-beyond">extra · beyond</span> *Derivation of the causal support used above, in units with $c=1$*

> [!theorem] Theorem · Finite propagation for the free scalar
> Solutions with identical data in a ball and equal sources in its causal development agree throughout the shrinking ball. Set the propagation speed to one.

> [!intuition] Look at what an observer can change
> - A sinusoidal Fourier component fills an entire room. Preparing a pulse changes many such components with correlated phases.
> - A detector outside the causal cone receives their cancelling sum. The energy argument explains why giving the modes a mass can leave a signal behind the front while preserving the front speed.

> [!proof]+ Proof · Finite propagation for the free scalar
>
> **1. Resolve a point impulse into modes.**
>
> Pick the event where the detector switches on at $t=0$, $\mathbf x=0$. The Green function is the field of a unit impulse there.
>
> Integrating its wave equation across $t=0$ gives initial velocity $\delta^3(\mathbf x)$ and initial displacement zero. For each spatial momentum $k=|\mathbf k|$ the massless mode is consequently $\sin(kt)/k$ for $t>0$.
>
> All wavevectors occur because a point has no preferred spatial scale. To invert the transform choose the polar axis along $\mathbf x$.
>
> The angular integral is $2\pi\int_{-1}^1 e^{ikr u}du=4\pi\sin(kr)/(kr)$, where $r=|\mathbf x|$. Thus
> $$
> G_R(t,r)=\frac{\theta(t)}{2\pi^2r}\int_0^\infty \sin(kr)\sin(kt)\,dk .
> $$
>
> **2. Recover the moving front in position space.**
>
> - How can an integral of smooth waves give a sharp pulse? Insert a convergence factor $e^{-\varepsilon k}$. Twice the product of the sines is $\cos k(r-t)-\cos k(r+t)$.
> - Each cosine integrates to $\varepsilon/(\varepsilon^2+s^2)$ at argument $s$. As $\varepsilon$ shrinks this peak has area $\pi$ and width of order $\varepsilon$.
> - Against a smooth test function it tends to $\pi\delta(s)$. For $r,t>0$ only the peak at $t=r$ contributes. We recover $G_R=\delta(t-r)/(4\pi r)$.
> - A finite source emits a delayed, spread-out signal obtained by integrating these responses at their individual travel times.
>
> **3. Build a positive energy density.**
>
> - What can we prove when $m>0$ without evaluating a harder transform? For a source-free real Klein–Gordon field define $e=(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2)/2$ and $\mathbf j=-\dot\phi\nabla\phi$.
> - Differentiation and the field equation give $\partial_t e+\nabla\cdot\mathbf j=0$. Moreover $|\mathbf j|\le e$ by $2ab\le a^2+b^2$.
>
> **4. Bound what can enter through the moving surface.**
>
> - Integrate $e$ over a ball of shrinking radius $R-t$. Its energy changes at rate $-\oint(\mathbf j\cdot\mathbf n+e)dA\le0$.
> - If the ball is initially empty of field and velocity, its energy starts at zero and stays zero. Applying this to the *difference* between two solutions proves they agree inside the shrinking ball when their initial data agree there.
> - A disturbance outside cannot outrun the moving boundary. The proof also works for the massless field with the common initial field value fixed.

- **Scope.** This is a domain-of-dependence proof for smooth finite-energy data and the free equation. The impulse formula uses distributions.
- Rigorous existence theory for rough nonlinear initial data is outside this chapter.

## Nonlinearity changes the modal story

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

- Add $-\lambda\phi^4/4!$ to $\mathcal L$. Variation adds $+\lambda\phi^3/3!$ to the left side of the field equation.
- A single cosine cubed contains a third harmonic. More generally Fourier space turns products into convolutions.
- The independent-oscillator solution refers to the quadratic theory.
- An interaction couples modes and transfers energy and momentum among them, which later appears in quantum calculations as many-particle processes.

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

### Work through the first nonlinear correction

> [!derivation] Derivation
> **1.** For a spatially uniform $J=0$ mode with small coupling, start from $\phi=A\cos(mt)$ in $\lambda\phi^3/6$.
>
> **2.** The identity $\cos^3\vartheta=(3\cos\vartheta+\cos3\vartheta)/4$ gives a driving term $-(\lambda A^3/24)(3\cos mt+\cos3mt)$ for the correction.
>
> **3.** The third harmonic is off resonance.
>
> **4.** The fundamental piece is resonant because the unperturbed oscillator has exactly that frequency.
>
> **5.** To remove the secular term at this order, use $\phi\simeq A\cos(\Omega t)+\ldots$ and balance the fundamental coefficients.
>
> **6.** Then $m^2-\Omega^2+\lambda A^2/8=0$, so $\Omega\simeq m+\lambda A^2/(16m)$. A positive quartic stiffens the potential and raises the frequency.
>
> **7.** This perturbative check assumes $\lambda A^2\ll m^2$ and omits higher harmonics in the frequency estimate.

> [!example]- Compute a small frequency shift
> With $m=2$ and $\lambda A^2=0.16$ in consistent units, $\delta\Omega=0.005$, or $0.25\%$ of the original frequency. A timing measurement across many cycles can resolve this shift even when the waveform looks nearly sinusoidal.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Lorentz-invariant action"] --> B["Klein–Gordon equation"]
  B --> C["Fourier mode oscillators"]
  C --> D["Retarded response"]
  C --> E["Canonical quantisation"]
  B --> F["Causal initial-value problem"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - $\Box+m^2$ has a Lorentz-invariant mass scale. Fourier modes label oscillators of frequency $\sqrt{k^2+m^2}$. Pick boundary conditions when defining a Green function.
> - The retarded solution describes causal response.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. For $m=3$ and $k=4$, compute $\omega$ and the group speed.
2. Why must a real plane wave combine opposite spatial momenta in its spatial transform?
3. For $J=0$ show that the energy is conserved under periodic boundary conditions.

> [!solution]- Solutions
> 1. $\omega=5$ and $v_g=4/5$.
> 2. Complex conjugating the Fourier expansion relabels $\mathbf k\to-\mathbf k$. Equality of the two expansions fixes the conjugacy relation.
> 3. Multiply the field equation by $\dot\phi$. The energy density derivative is $\nabla\cdot(\dot\phi\,\nabla\phi)$. Fluxes through opposite faces cancel.

### Guided problem · An oscillator driven for just one interval

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A Fourier mode has $q(0)=\dot q(0)=0$, $\omega=2$, and a source $J=3$ only for $0<t<T$. Predict its motion after switch-off for $T=\pi/4$ and for $T=\pi$.
- Specify any discontinuities and account for the energy left behind.

> [!solution]- Worked solution
> 1. Represent the source by $3[\theta(t)-\theta(t-T)]$. Each step response follows from the retarded convolution. Thus $q=3[1-\cos(2t)]/4$ before switch-off, and $q=(3/4)[\cos(2(t-T))-\cos(2t)]$ thereafter.
> 2. At the first switch-off, $T=\pi/4$, the displacement is $0.75$ and the velocity is $1.5$. Continue from that snapshot: $q(t)=0.75\cos(2(t-T))+0.75\sin(2(t-T))$. It has amplitude $0.75\sqrt2$ and energy $(\dot q(T)^2+4q(T)^2)/2=2.25$. The solution and first derivative stay continuous because the source is bounded, while $\ddot q$ changes across switch-off.
> 3. For $T=\pi$ the period has completed. Both $q(T)$ and $\dot q(T)$ vanish and no excitation remains. The source did positive work during part of the motion and negative work during the rest. Directly, $\dot H=\dot q\,J$, so the integrated work before switch-off is $3[q(T)-q(0)]$. This agrees with both energies.
>
> **Final check.** This same calculation for each momentum mode gives an outgoing free field whose spectrum depends on the timing of the drive as well as its spatial shape.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For $\omega(k)=\sqrt{k^2+m^2}$ at $k=m>0$, find the phase and group speeds. Can a changing source signal at the faster speed?
2. Apply the retarded massless Green function to a source $J(t,\mathbf x)=s(t)\delta^3(\mathbf x)$. What is seen at radius $r>0$?
3. For two massive solutions with identical data inside radius $3$ at $t=0$ and identical sources in its causal development, where must they agree at $t=2$?

> [!derivation]- Reasoning and checks
> 1. $\omega/k=\sqrt2$ and $d\omega/dk=k/\omega=1/\sqrt2$ in $c=1$ units. The first tracks a crest in an extended mode. A new source can influence only its causal future, as the shrinking-ball energy bound demonstrated.
> 2. Time convolution sets the source time to $t-r$ and the spatial delta fixes the source location. The field is $s(t-r)/(4\pi r)$. Moving the detector to twice the radius halves the amplitude and adds a delay $r$.
> 3. Take their difference so the common source cancels. Its energy in the ball of radius $3-t$ starts at zero and cannot grow. They agree inside radius $1$ at $t=2$. Outside that guarantee they may still agree, depending on the unspecified data.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]], §§2.2–2.4. Klein–Gordon field and causal propagators.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]], ch. 3, classical field theory.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/fourier-analysis-and-integral-transforms/transforms.pdf#page=43|Avtar, Fourier transform in several dimensions (fourier.fourier-transform-rn), PDF p. 43]].
- [[physics/mathematical-physics/books/avtar-mathematical-methods/green-s-functions-and-integral-equations/green-ode.pdf#page=34|Avtar, Causal Green functions for initial-value problems (green.causal-green-functions), PDF p. 34]].

