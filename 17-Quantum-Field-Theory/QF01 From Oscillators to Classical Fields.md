---
title: "QF01 From Oscillators to Classical Fields"
subject: qft
type: chapter
chapter: 1
part: "I · Classical field theory"
depth: "QFT I · final-year UG entry"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[CM01 Variational Calculus and Hamilton's Principle]]","[[CM06 Small Oscillations and Normal Modes]]","[[Fourier Series]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF01 From Oscillators to Classical Fields

[[Quantum Field Theory - Course Map]] · [[QF02 Relativistic Fields Modes and Propagators]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG entry

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Local actions, chain and continuum limits, boundary data, field Euler–Lagrange equations and the classical Hamiltonian.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Recognise the configuration of a field as an entire spatial function.
> - Derive the wave equation twice and explain the status of its boundary conditions.
> - Read a density as a local balance of kinetic, gradient and potential energy.

## A snapshot has one coordinate at every point

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

A particle position $q(t)$ selects one configuration at a given time. A string displacement $u(x,t)$ selects a number at every $x$. The input $x$ labels a location in this model. The value $u$ is a displacement of the material originally at that location. In fundamental field theory a field occupies a similar mathematical role without requiring a material string. A temperature or pressure field illustrates the same distinction between a location and the value assigned there.

> [!intuition] Read the string like a row of oscillators
> Freeze the string and sample its height every millimetre. Each sample has a velocity, a local inertia and a coupling to its neighbours. Halve the spacing and take twice as many samples while keeping the mass per metre fixed. This is the move from [[CM06 Small Oscillations and Normal Modes]] to a field.

The [[Classical Field Configuration]] at time $t$ is $u(\cdot,t)$. A history is a family of configurations. Classical initial data for a second-order equation are $u(\cdot,t_0)$ and $\dot u(\cdot,t_0)$, plus the spatial boundary conditions when there is an edge. Prescribing the field at the two temporal endpoints in a variational derivation restricts the comparison histories. To predict the future, use initial data and the resulting equation.

## From a chain to an action density

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

Take beads spaced by $a$ with mass $m_b=\rho a$ and neighbour spring constant $K=T/a$. Here $\rho$ is a mass per length and $T$ is a tension. Expand about a straight equilibrium and neglect longitudinal motion, dissipation and large slopes. The finite chain Lagrangian and interior equation are
$$
L=\sum_j\left[\frac{m_b}{2}\dot u_j^2-\frac{K}{2}(u_{j+1}-u_j)^2\right],
\qquad m_b\ddot u_j=K(u_{j+1}-2u_j+u_{j-1}).
$$
The force from each spring pulls toward its neighbouring height. For smooth $u$, Taylor expansion gives $u(x+a)-2u(x)+u(x-a)=a^2u_{xx}+O(a^4)$. Thus $\rho u_{tt}=T u_{xx}$ as $a\to0$. Also,
$$
L=\sum_j a\left[\frac{\rho}{2}\dot u_j^2-\frac{T}{2}\left(\frac{u_{j+1}-u_j}{a}\right)^2\right]
\longrightarrow \int_0^\ell \mathcal L\,dx,\qquad
\mathcal L=\tfrac12\rho u_t^2-\tfrac12T u_x^2 .
$$
Both terms are in $\mathrm{J\,m^{-1}}$. Integration over distance gives joules, and $S=\int L\,dt$ has units $\mathrm{J\,s}$. Holding $m_b$ and $K$ fixed under refinement would change the physical system.

> [!intuition] Curvature gives the spring imbalance
> Where neighbouring heights average above the middle height, the discrete second difference is positive. Tension then accelerates the middle point upward. A straight tilted segment carries elastic energy but has zero curvature and no net transverse force in its interior.

A plane wave $u_j\propto e^{i(kja-\omega t)}$ in the exact discrete equation yields $\omega^2=(4K/m_b)\sin^2(ka/2)$. This recovers $\omega\simeq \sqrt{T/\rho}\,|k|$ only for $|ka|\ll1$. Sampling gives one independent wavenumber band, $-\pi/a< k\le \pi/a$. The continuum string can describe many bead modes when their wavelengths are long compared with $a$.

![[fig_qf01_dispersion.png|680]]
*Near the origin a local continuum string and the discrete chain agree. Toward the edge of the independent band, the discrete phase and group speeds depart from the continuum prediction.*

> [!example] Two wavelengths on the same chain · 🔵 Extra beyond
> Set $a=0.10\,\mathrm m$, $T=20\,\mathrm N$ and $\rho=0.050\,\mathrm{kg\,m^{-1}}$. Then $c_s=\sqrt{T/\rho}=20\,\mathrm{m\,s^{-1}}$. At $\lambda=2.0\,\mathrm m$, $ka=\pi/10$ and the exact frequency is $9.96\,\mathrm{Hz}$ versus $10.0\,\mathrm{Hz}$ in the continuum. At $\lambda=0.40\,\mathrm m$, $ka=\pi/2$ and the frequencies are $45.0$ and $50.0\,\mathrm{Hz}$. Use the ratio $2\sin(ka/2)/(ka)$ to see the error without units.

## Vary the field and retain the boundary term

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

The [[Field Euler–Lagrange Equation]] generalises the product-rule argument in [[CM01 Variational Calculus and Hamilton's Principle]]. Compare $u$ with $u+\epsilon h$, where $h$ is a smooth test variation. Differentiate at $\epsilon=0$ and move derivatives off $h$:
$$
\begin{aligned}
\delta S
&=\int dt\,dx\,(\rho u_t h_t-Tu_x h_x)\\
&=\int dt\,dx\,(-\rho u_{tt}+Tu_{xx})h
+\left[\int dx\,\rho u_t h\right]_{t_i}^{t_f}
-\int dt\, [T u_x h]_{0}^{\ell}.
\end{aligned}
$$
The temporal term vanishes at fixed endpoint configurations. The last term vanishes when the spatial displacements are fixed, because $h=0$ there. For a free endpoint in this model $h$ is arbitrary and the boundary equation is $T u_x=0$. With compactly supported $h$ inside the domain, a nonzero continuous coefficient of $h$ would give a nonzero integral by choosing $h$ of the same sign nearby. The bulk coefficient therefore vanishes pointwise.

For fields $\phi_a$ on a spacetime region $\Omega$ write $S=\int_\Omega d^4x\,\mathcal L(\phi_a,\partial_\mu\phi_a,x)$. The product rule $\Pi_a^\mu\partial_\mu\delta\phi_a=\partial_\mu(\Pi_a^\mu\delta\phi_a)-(\partial_\mu\Pi_a^\mu)\delta\phi_a$ gives
$$
\delta S=\int_\Omega d^4x\left(\frac{\partial \mathcal L}{\partial\phi_a}
-\partial_\mu\Pi_a^\mu\right)\delta\phi_a+\int_{\partial\Omega}\Pi_a^\mu\delta\phi_a\,d\Sigma_\mu,
\qquad
\Pi_a^\mu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)} .
$$
Independent variations give $\partial_\mu\Pi_a^\mu=\partial \mathcal L/\partial\phi_a$ for each component. In this derivative $\phi_a$ and $\partial_\mu\phi_a$ are treated as separate arguments. In the finished equation they are the field and its derivatives again.

> [!pitfall] Stationarity selects an equation
> The kinetic-minus-potential action can be a saddle. Test both signs by varying the same string history first very rapidly in time and then very rapidly in space. The two gradient terms enter its second variation with opposite signs. Adding a divergence keeps the interior equation and can change the boundary term.

## Hamiltonian and energy transport

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

Define the momentum density $\pi=\partial\mathcal L/\partial u_t=\rho u_t$. A Legendre transform, as in [[CM09 Hamilton's Equations and Poisson Brackets]], gives
$$
\mathcal H=\pi u_t-\mathcal L=\frac{\pi^2}{2\rho}+\frac{T}{2}u_x^2.
$$
An infinitesimal variation of $H=\int dx\,\mathcal H$ gives $\delta H/\delta\pi=\pi/\rho$, and integrating the $u_x\delta u_x$ term by parts gives $\delta H/\delta u=-Tu_{xx}$ for fixed endpoints. The field Hamilton equations $\dot u=\delta H/\delta\pi,\ \dot\pi=-\delta H/\delta u$ therefore recover the wave equation. Both equations put the whole configuration into the role of a single mechanical coordinate.

> [!intuition] Think in local energy accounts
> The field in a small interval trades energy with its neighbours. A passing pulse can carry energy away while the total on a closed or periodic string stays fixed.

Use the wave equation to find $\partial_t\mathcal H=\rho u_tu_{tt}+Tu_xu_{xt}=\partial_x(Tu_tu_x)$. The flux of energy to the right is $J=-Tu_tu_x$, in watts. The flux vanishes at a fixed boundary ($u_t=0$ there) and at a free boundary ($u_x=0$ there). On the full line a right-going wave $f(x-c_s t)$ has $J=T c_s(f')^2\ge0$.

> [!example] A standing mode and its energy · 🔵 Extra beyond
> Keep the preceding string parameters and set $\ell=2.0\,\mathrm m$. Fixed ends require $k_n=n\pi/\ell$. The fundamental is $5.0\,\mathrm{Hz}$. With maximum displacement $A=1.0\,\mathrm{cm}$ its energy at a turning point is $\frac12 T A^2 k_1^2\int_0^\ell\cos^2(k_1 x)\,dx=2.47\,\mathrm{mJ}$. One-quarter period later the displacement vanishes everywhere and the energy is all kinetic.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Continuum and chain dispersion
> Compare an exact discrete chain with the continuum wave model at the same wavelength.
>
> ![[qf_chain.png|720]]
>
> **Try:** At the default ka = π/2, the chain gives about 45.0 Hz and the continuum gives 50.0 Hz. Move toward zero to see the relative difference shrink.
>
> [▶ Open the tool in your browser](../Assets/interactive/qf_chain.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/qf_chain.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Bead coordinates"] --> B["Local field"]
  B --> C["Action and its boundary"]
  C --> D["Bulk PDE"]
  C --> E["Hamiltonian"]
  D --> F["Waves and modes"]
  E --> G["Local energy balance"]
~~~

- **Builds on** [[CM01 Variational Calculus and Hamilton's Principle]], [[CM06 Small Oscillations and Normal Modes]], [[Fourier Series]].
- **Leads to** [[QF02 Relativistic Fields Modes and Propagators]] and [[QF03 Noether Currents and the Electromagnetic Field]].

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> $u(\cdot,t)$ is a configuration. Spatial derivatives couple neighbouring regions. Vary the action before discarding its boundary term. A continuum approximation has a wavelength regime. The classical Hamiltonian gives the same dynamics and exposes energy transport.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Impose free endpoints. Find the allowed standing-wave shapes and interpret the $n=0$ solution.
2. Add a term $-\rho\Omega^2u^2/2$ to $\mathcal L$. Derive the new dispersion and identify the physical change.
3. Show that $\int_0^\ell\mathcal H\,dx$ can decrease while the wave equation holds in the interior.

> [!example]- Solutions
> 1. The free-end condition $u_x=0$ selects $\cos(n\pi x/\ell)$. The uniform mode obeys $\ddot u=0$ and represents translation at constant velocity.
> 2. The bulk equation becomes $u_{tt}-c_s^2u_{xx}+\Omega^2 u=0$, hence $\omega^2=c_s^2 k^2+\Omega^2$. Even a uniform displacement feels the added on-site restoring force.
> 3. Integrating the continuity equation gives $\dot H=J(0)-J(\ell)$. A driven or absorbing boundary can carry nonzero flux. For an outgoing wave at the right boundary and no incoming flux at the left, $\dot H<0$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Joel Franklin - Classical Field Theory (2017).pdf|Franklin, Classical Field Theory]], `3.1–3.2, printed pp. 79–88. Field variation and the local action.
- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]], `2.1–2.2. Motivation for classical fields and the canonical formalism.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/calculus-of-variations/variational-fundamentals.pdf#page=14|Avtar, Several independent variables (var.several-independent-variables), PDF p. 14]]. Divergence theorem and fixed-boundary variation. [[physics/mathematical-physics/books/avtar-mathematical-methods/calculus-of-variations/variational-fundamentals.pdf#page=16|Free endpoints (var.natural-boundary-conditions), PDF p. 16]].
- The chain units, numbers and exercises are original study checks.

