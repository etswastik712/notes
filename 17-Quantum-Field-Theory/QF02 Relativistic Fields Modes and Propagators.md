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

> [!key] After this chapter you can
> - Build a Lorentz scalar from field gradients.
> - Derive the normal-mode dynamics and solve a forced oscillator with a retarded kernel.
> - Distinguish the group velocity of a packet from the phase velocity of a crest.

## The relativistic scalar

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

The string singles out its rest frame. Build the simplest relativistic field by taking a scalar field, whose value at the same event is independent of the coordinates: $\phi'(x')=\phi(x)$. For this vault's flat-spacetime QFT use $\eta=\operatorname{diag}(1,-1,-1,-1)$, $x^0=t$ and $\hbar=c=1$. The quantity $\partial_\mu\phi\,\partial^\mu\phi=\dot\phi^2-|\nabla\phi|^2$ is invariant because a Lorentz transformation preserves $\eta$. The integration measure $d^4x$ is invariant under proper Lorentz transformations. A simple action is
$$
S=\int d^4x\,\left(\tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2+J\phi\right).
$$
$J$ is an external scalar source. Its profile plays the role of a driving force. The coupled action is covariant if $J$ transforms with the coordinates, even though a chosen source profile can break the symmetries of a specific system.

Vary $\phi$ using [[Field Euler–Lagrange Equation]]. The derivative term becomes $-\Box\phi\,\delta\phi$ plus the boundary term, and the other terms give $(-m^2\phi+J)\delta\phi$. This is the [[Klein–Gordon Equation]],
$$
(\Box+m^2)\phi=J,\qquad \Box=\partial_t^2-\nabla^2 .
$$
The canonical energy density for $J=0$ is $\frac12(\dot\phi^2+|\nabla\phi|^2+m^2\phi^2)$. In four spacetime dimensions the action has mass dimension zero, so $[\mathcal L]=4$, $[\phi]=1$, $[J]=3$. A pattern $\phi$ here is an observable classical field configuration. In [[QF04 Quantising the Free Scalar Field]] it gives rise to an operator, and a quantum state specifies probabilities for field measurements.

> [!intuition] A shift to a different observer changes space and time derivatives together
> Space and time derivatives appear with opposite signs because Minkowski spacetime uses an indefinite metric. Positivity of the free energy comes from the Legendre transform and has both derivative terms with plus signs.

## Solve the field by solving its modes

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

With spatial transform $\phi(t,\mathbf x)=\int d^3k\,(2\pi)^{-3}\tilde\phi_{\mathbf k}(t)e^{i\mathbf k\cdot\mathbf x}$, the Laplacian multiplies by $-|\mathbf k|^2$. Consequently
$$
\ddot{\tilde\phi}_{\mathbf k}+\omega_k^2\tilde\phi_{\mathbf k}=\tilde J_{\mathbf k},
\qquad \omega_k=\sqrt{k^2+m^2}.
$$
Reality imposes $\tilde\phi_{-\mathbf k}=\tilde\phi_{\mathbf k}^*$. In a finite periodic box the independent real cosine and sine amplitudes make the oscillator count transparent. The free solution for each mode is its initial amplitude times $\cos\omega_k t$ plus its initial velocity times $\sin\omega_k t/\omega_k$. On the massless zero mode use the limit $\sin\omega t/\omega\to t$.

A narrow packet moves approximately at $d\omega/dk=k/\omega$. A crest of a plane wave follows $\omega/k$. The phase speed can exceed one for $m\ne0$, while the group speed is less than one and the principal part $\Box$ sets the signal cone.

> [!example] A massive wave packet · 🔵 Extra beyond
> With $m=2\,\mathrm{eV}$ and $k=1.5\,\mathrm{eV}$, $\omega=2.5\,\mathrm{eV}$. Group speed is $0.60c$ and phase speed is $1.67c$. Here $k$ and $\omega$ stand for $\hbar k_{\rm SI}c$ and $\hbar\omega_{\rm SI}$ in energy units. A free massless mode with the same wave number has both speeds $c$.

![[fig_qf02_modes.png|680]]
*The gap at zero momentum is $m$. The slope is the group speed. The massless line has slope one throughout.*

## Restoring locality after Fourier decomposition

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

The [[Retarded Green Function]] responds after an input. For one mode solve $(\partial_t^2+\omega_k^2)g(t)=\delta(t)$. Choose $g(t<0)=0$. A jump in $g$ would create $\delta'(t)$, so $g(0^+)=0$. Integrating the equation across zero then fixes $g'(0^+)=1$. Hence
$$
g_{\rm ret}(t;k)=\theta(t)\frac{\sin\omega_k t}{\omega_k},\qquad
\tilde\phi_{\mathbf k}=\tilde\phi_{\mathbf k}^{\rm hom}
+\int_{-\infty}^t dt'\,g_{\rm ret}(t-t';k)\tilde J_{\mathbf k}(t').
$$
Fourier transform back in $\mathbf k$ to obtain $G_{\rm ret}(x-x')$. In $3+1$ dimensions the massless response to a point impulse is $\theta(t)\delta(t-r)/(4\pi r)$ for $r>0$. The massive retarded response has an interior tail as well and vanishes outside the future light cone. Hyperbolic PDE evolution expresses this as a domain of dependence: only initial data and sources in the past causal cone can affect the event.

> [!intuition] Tell the kernel to answer the question you asked
> To compute a signal from a switch at a specified time, impose a retarded condition. The same differential operator also has an advanced inverse and a time-ordered Green function. [[QF04 Quantising the Free Scalar Field]] uses the Feynman prescription for amplitudes. Boundary conditions are part of the choice of inverse.

> [!example] A mode kicked at time zero · 🔵 Extra beyond
> In scaled time choose $\omega=2$, an impulse of strength $3$, and zero pre-existing motion. The kick changes $\dot q$ from $0$ to $3$ and leaves $q$ continuous. The displacement is $q=\tfrac32\sin 2t$ for $t>0$. At $t=\pi/4$ it first reaches $1.5$, with zero instantaneous speed.

## Nonlinearity changes the modal story

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.2–2.4; Schwartz ch. 3; Avtar Fourier transforms and Green functions*

Add $-\lambda\phi^4/4!$ to $\mathcal L$. Variation adds $+\lambda\phi^3/3!$ to the left side of the field equation. A single cosine cubed contains a third harmonic. More generally Fourier space turns products into convolutions. The independent-oscillator solution refers to the quadratic theory. An interaction couples modes and transfers energy and momentum among them, which later appears in quantum calculations as many-particle processes.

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
> $\Box+m^2$ has a Lorentz-invariant mass scale. Fourier modes label oscillators of frequency $\sqrt{k^2+m^2}$. Pick boundary conditions when defining a Green function. The retarded solution describes causal response.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. For $m=3$ and $k=4$, compute $\omega$ and the group speed.
2. Why must a real plane wave combine opposite spatial momenta in its spatial transform?
3. For $J=0$ show that the energy is conserved under periodic boundary conditions.

> [!example]- Solutions
> 1. $\omega=5$ and $v_g=4/5$.
> 2. Complex conjugating the Fourier expansion relabels $\mathbf k\to-\mathbf k$. Equality of the two expansions fixes the conjugacy relation.
> 3. Multiply the field equation by $\dot\phi$. The energy density derivative is $\nabla\cdot(\dot\phi\,\nabla\phi)$. Fluxes through opposite faces cancel.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]], `2.2–2.4. Klein–Gordon field and causal propagators.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]], ch. 3, classical field theory.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/fourier-analysis-and-integral-transforms/transforms.pdf#page=43|Avtar, Fourier transform in several dimensions (fourier.fourier-transform-rn), PDF p. 43]].
- [[physics/mathematical-physics/books/avtar-mathematical-methods/green-s-functions-and-integral-equations/green-ode.pdf#page=3|Avtar, Green functions for ODE, PDF p. 3]].

