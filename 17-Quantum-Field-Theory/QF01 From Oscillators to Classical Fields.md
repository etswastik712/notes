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

> [!intuition] Starting point
> - One bead has one measured height and one velocity. Track exactly which changes when another bead is added. The letter $u$ always means height, $x$ labels the original location, and $t$ is the time of the snapshot.
> - A partial derivative varies just one of those two coordinates.

> [!key] After this chapter you can
> - Recognise the configuration of a field as an entire spatial function.
> - Derive the wave equation twice and explain the status of its boundary conditions.
> - Read a density as a local balance of kinetic, gradient and potential energy.

> [!definition] Definition · Configuration and variation
> - A configuration lists all bead heights at one time. A history lists configurations through time. A variation is a comparison history $u+\varepsilon h$, where $h$ vanishes wherever the height is prescribed.

> [!postulate] Postulate · Stationary action
> The physical history has zero first variation for every admissible comparison. Stationary paths may be minima, maxima or saddles.

## A snapshot has one coordinate at every point

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

- A particle position $q(t)$ selects one configuration at a given time. A string displacement $u(x,t)$ selects a number at every $x$.
- The input $x$ labels a location in this model. The value $u$ is a displacement of the material originally at that location.
- In fundamental field theory a field occupies a similar mathematical role without requiring a material string. A temperature or pressure field illustrates the same distinction between a location and the value assigned there.

> [!intuition] Read the string like a row of oscillators
> - Freeze the string and sample its height every millimetre. Each sample has a velocity, a local inertia and a coupling to its neighbours.
> - Halve the spacing and take twice as many samples while keeping the mass per metre fixed. This is the move from [[CM06 Small Oscillations and Normal Modes]] to a field.

- The [[Classical Field Configuration]] at time $t$ is $u(\cdot,t)$. A history is a family of configurations.
- Classical initial data for a second-order equation are $u(\cdot,t_0)$ and $\dot u(\cdot,t_0)$, plus the spatial boundary conditions when there is an edge.
- Prescribing the field at the two temporal endpoints in a variational derivation restricts the comparison histories.
- To predict the future, use initial data and the resulting equation.

### Photograph versus two photographs

- For one bead, its configuration $u$ picks out a point on a line. Its initial state also requires $\dot u$. For three beads the configuration is $(u_1,u_2,u_3)$ and three velocities are still needed.
- For a string, the index becomes a position and the list becomes a function. The distinction between configuration and initial data survives this limit.

> [!intuition] An instant of motion can hide in a flat photograph
> - A plucked string passing through equilibrium looks flat in a snapshot. The same shape occurs for an undisturbed string.
> - A second snapshot a moment later tells you which one was moving. These are different initial states even when their instantaneous configurations agree.

- An action assigns a number to an entire history $u(x,t)$. When we change the history by $\epsilon h(x,t)$, $h$ is a variation in the candidate histories.
- There is a distinct physical operation after deriving the equation. Put in measured initial heights and velocities and evolve the field.
- This is why fixed comparisons at two times in the derivation can lead to equations used with data at a single time.

### What lets us write down an action in the first place?

<span class="scope-extra-book">extra · book</span> *Stationary action and the harmonic approximation*

> [!proposition] Proposition · Stationarity gives the bead equation
> For a particle of constant mass in a smooth potential, stationary action with fixed endpoints implies Newton's equation at each interior time.

> [!intuition] Which spring knows where zero height is?
> - Lift both ends of an isolated bond by the same height. Its extension stays unchanged. Its energy can depend on $u_{j+1}-u_j$, while a spring tying one bead to the table can depend on $u_j$ itself.
> - Squaring those two possible displacements produces, respectively, a gradient energy and an on-site energy. Only the latter makes a uniform translation oscillate.
> - This experiment explains why a spatial derivative appears in the string model and why the next chapter can also have a term proportional to the field squared.

> [!derivation]+ Derivation · Stationarity gives the bead equation
>
> **1. Relate the force to the local shape of the potential.**
>
> - Imagine measuring the force on one bead by slowly displacing it from its unloaded equilibrium. For a smooth potential the measured force is $F(u)=-V'(u)$.
> - Taylor's formula gives $V(u)=V(0)+V'(0)u+V''(0)u^2/2+\cdots$. Equilibrium sets the linear coefficient to zero.
> - Stability requires positive curvature for a mode with a nonzero restoring force. Calling that curvature $k$ gives Hooke's law $F=-ku$ to first order.
> - The discarded constant moves the zero of energy and has zero derivative. A force proportional to displacement therefore needs an equilibrium, a smooth energy and a small excursion.
> - An unrestrained translation can have $k=0$.
>
> **2. Choose a history and a comparison history.**
>
> Why then use $L=m\dot u^2/2-V(u)$? In ordinary conservative mechanics its stationary paths obey the measured law of motion. Fix the initial and final positions and perturb any trial path by $\varepsilon h$. Its first-order change in action is
> $$
> \left.\frac{dS}{d\varepsilon}\right|_0
> =\int_{t_i}^{t_f}(m\dot u\dot h-V'(u)h)\,dt
> =[m\dot u h]_{t_i}^{t_f}-\int_{t_i}^{t_f}(m\ddot u+V'(u))h\,dt .
> $$
>
> **3. Localise the variation to one time interval.**
>
> - The endpoints kill the first term. If the second integrand's coefficient were positive at some time it would be positive on a short interval there.
> - Pick a positive smooth bump $h$ supported on that interval. The integral would then have a definite sign. Stationarity for *all* such bumps implies $m\ddot u=-V'(u)$.
> - This little proof is what one repeats with a spacetime bump when the bead index becomes continuous.

- **Physical input and scope.** Local nearest-neighbour coupling and conservative dynamics are modelling assumptions.
- Stationary action is a dynamical principle in the relativistic theory. The calculation proves its equivalence to Newton's law for the bead model.
- Deriving the tension of a particular real string from electronic bonding is outside the scope of classical field theory.

## From a chain to an action density

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

> [!derivation] Derivation
> **1.** Take beads spaced by $a$ with mass $m_b=\rho a$ and neighbour spring constant $K=T/a$.
>
> **2.** Here $\rho$ is a mass per length and $T$ is a tension.
>
> **3.** Expand about a straight equilibrium and neglect longitudinal motion, dissipation and large slopes.
>
> **4.** The finite chain Lagrangian and interior equation are
> $$
> L=\sum_j\left[\frac{m_b}{2}\dot u_j^2-\frac{K}{2}(u_{j+1}-u_j)^2\right],
> \qquad m_b\ddot u_j=K(u_{j+1}-2u_j+u_{j-1}).
> $$
> The force from each spring pulls toward its neighbouring height.
>
> **5.** For smooth $u$, Taylor expansion gives $u(x+a)-2u(x)+u(x-a)=a^2u_{xx}+O(a^4)$.
>
> **6.** Thus $\rho u_{tt}=T u_{xx}$ as $a\to0$. Also,
> $$
> L=\sum_j a\left[\frac{\rho}{2}\dot u_j^2-\frac{T}{2}\left(\frac{u_{j+1}-u_j}{a}\right)^2\right]
> \longrightarrow \int_0^\ell \mathcal L\,dx,\qquad
> \mathcal L=\tfrac12\rho u_t^2-\tfrac12T u_x^2 .
> $$
> Both terms are in $\mathrm{J\,m^{-1}}$.
>
> **7.** Integration over distance gives joules, and $S=\int L\,dt$ has units $\mathrm{J\,s}$. Holding $m_b$ and $K$ fixed under refinement would change the physical system.

> [!intuition] Curvature gives the spring imbalance
> - Where neighbouring heights average above the middle height, the discrete second difference is positive. Tension then accelerates the middle point upward.
> - A straight tilted segment carries elastic energy but has zero curvature and no net transverse force in its interior.

- A plane wave $u_j\propto e^{i(kja-\omega t)}$ in the exact discrete equation yields $\omega^2=(4K/m_b)\sin^2(ka/2)$.
- This recovers $\omega\simeq \sqrt{T/\rho}\,|k|$ only for $|ka|\ll1$. Sampling gives one independent wavenumber band, $-\pi/a< k\le \pi/a$.
- The continuum string can describe many bead modes when their wavelengths are long compared with $a$.

![[fig_qf01_dispersion.png|680]]
*Near the origin a local continuum string and the discrete chain agree. Toward the edge of the independent band, the discrete phase and group speeds depart from the continuum prediction.*

> [!example] Two wavelengths on the same chain · 🔵 Extra beyond
> - Set $a=0.10\,\mathrm m$, $T=20\,\mathrm N$ and $\rho=0.050\,\mathrm{kg\,m^{-1}}$.
> - Then
>
>   $$
>   c_s=\sqrt{T/\rho}=20\,\mathrm{m\,s^{-1}}.
>   $$
> - At $\lambda=2.0\,\mathrm m$, $ka=\pi/10$ and the exact frequency is $9.96\,\mathrm{Hz}$ versus $10.0\,\mathrm{Hz}$ in the continuum.
> - At $\lambda=0.40\,\mathrm m$, $ka=\pi/2$ and the frequencies are $45.0$ and $50.0\,\mathrm{Hz}$. Use the ratio $2\sin(ka/2)/(ka)$ to see the error without units.

### Where the discrete stiffness comes from

> [!model] Energy stored by one taut segment
> - Take a uniform string of tension $T$ and mass per length $\rho$. The reference bead spacing is $a$, and $\Delta u=u_{j+1}-u_j$.
> - Assume $|\Delta u|/a\ll1$ so the leading change in length suffices.
>
> $$
> \begin{aligned}
> \ell_j&=\sqrt{a^2+(\Delta u)^2}=a\sqrt{1+(\Delta u/a)^2},\\
> \ell_j-a&=a\left[\tfrac12(\Delta u/a)^2+O((\Delta u/a)^4)\right],\\
> U_j&=T(\ell_j-a)\simeq\tfrac12(T/a)(\Delta u)^2 .
> \end{aligned}
> $$
> - The second line uses the Taylor expansion of the square root at 1. Comparison with a spring energy $\tfrac12 K(\Delta u)^2$ identifies $K=T/a$.
> - Refining the same string makes the shorter link stiffer while its mass $m_b=\rho a$ decreases.

> [!derivation]+ From the bead equation to the wave equation
> **1. Vary just one coordinate.** The two adjacent links are the only potential terms containing $u_j$. The two chain-rule signs are opposite because $u_j$ sits at opposite ends of the links.
> $$
> \begin{aligned}
> L&=\sum_j\left[\tfrac12m_b\dot u_j^2-\tfrac12K(u_{j+1}-u_j)^2\right],\\
> \frac{\partial L}{\partial u_j}
> &=-K(u_j-u_{j-1})(1)-K(u_{j+1}-u_j)(-1)\\
> &=K(u_{j+1}-2u_j+u_{j-1}).
> \end{aligned}
> $$
> **2. Balance force and inertia.** Apply the Euler–Lagrange equation to $u_j$. Dividing by $m_b=\rho a$ gives the second factor of $1/a$.
> $$
> \frac{d}{dt}\frac{\partial L}{\partial\dot u_j}
> =m_b\ddot u_j=\frac{\partial L}{\partial u_j}
> \quad\Longrightarrow\quad
> \ddot u_j=\frac{T}{\rho}\frac{u_{j+1}-2u_j+u_{j-1}}{a^2}.
> $$
> **3. Take the limit at fixed physical wavelength.** At $x=ja$, expand a smooth profile on both sides. Odd powers of $a$ have opposite signs.
> $$
> \begin{aligned}
> u(x\pm a)&=u\pm au_x+\tfrac{a^2}{2}u_{xx}\pm\tfrac{a^3}{6}u_{xxx}+\tfrac{a^4}{24}u_{xxxx}+O(a^5),\\
> \frac{u(x+a)-2u(x)+u(x-a)}{a^2}
> &=u_{xx}+\tfrac{a^2}{12}u_{xxxx}+O(a^4),\\
> a\to0:\qquad u_{tt}&=(T/\rho)u_{xx}.
> \end{aligned}
> $$
> - At a rounded crest $u_{xx}<0$, the acceleration points down. A straight tilted string has $u_{xx}=0$ even though each segment is under tension.
> - It is the change of slope across the bead that produces a transverse force.

> [!pitfall] Small slope and long wavelength answer different questions
> - Small slope justifies the geometric energy expansion. Long wavelength justifies replacing neighbouring differences by derivatives.
> - An extremely small amplitude wave can still vary so fast across one spacing that the continuum equation is inaccurate.

- Expanding the frequency ratio gives $2\sin(ka/2)/(ka)=1-(ka)^2/24+O((ka)^4)$. For about one-percent frequency accuracy this suggests $ka\lesssim0.49$, or $\lambda/a\gtrsim 13$.
- Phase error also accumulates over multiple periods, so a timing experiment may require a tighter tolerance than a frequency comparison.

## Vary the field and retain the boundary term

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

> [!derivation] Derivation
> **1.** The [[Field Euler–Lagrange Equation]] generalises the product-rule argument in [[CM01 Variational Calculus and Hamilton's Principle]].
>
> **2.** Compare $u$ with $u+\epsilon h$, where $h$ is a smooth test variation.
>
> **3.** Differentiate at $\epsilon=0$ and move derivatives off $h$:
> $$
> \begin{aligned}
> \delta S
> &=\int dt\,dx\,(\rho u_t h_t-Tu_x h_x)\\
> &=\int dt\,dx\,(-\rho u_{tt}+Tu_{xx})h
> +\left[\int dx\,\rho u_t h\right]_{t_i}^{t_f}
> -\int dt\, [T u_x h]_{0}^{\ell}.
> \end{aligned}
> $$
> The temporal term vanishes at fixed endpoint configurations.
>
> **4.** The last term vanishes when the spatial displacements are fixed, because $h=0$ there.
>
> **5.** For a free endpoint in this model $h$ is arbitrary and the boundary equation is $T u_x=0$.
>
> **6.** With compactly supported $h$ inside the domain, a nonzero continuous coefficient of $h$ would give a nonzero integral by choosing $h$ of the same sign nearby.
>
> **7.** The bulk coefficient therefore vanishes pointwise.
>
> **8.** For fields $\phi_a$ on a spacetime region $\Omega$ write
>
> $$
> S=\int_\Omega d^4x\,\mathcal L(\phi_a,\partial_\mu\phi_a,x).
> $$
>
> **9.** The product rule $\Pi_a^\mu\partial_\mu\delta\phi_a=\partial_\mu(\Pi_a^\mu\delta\phi_a)-(\partial_\mu\Pi_a^\mu)\delta\phi_a$ gives
> $$
> \delta S=\int_\Omega d^4x\left(\frac{\partial \mathcal L}{\partial\phi_a}
> -\partial_\mu\Pi_a^\mu\right)\delta\phi_a+\int_{\partial\Omega}\Pi_a^\mu\delta\phi_a\,d\Sigma_\mu,
> \qquad
> \Pi_a^\mu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)} .
> $$
> - Independent variations give $\partial_\mu\Pi_a^\mu=\partial \mathcal L/\partial\phi_a$ for each component. In this derivative $\phi_a$ and $\partial_\mu\phi_a$ are treated as separate arguments.
> - In the finished equation they are the field and its derivatives again.

> [!pitfall] Stationarity selects an equation
> - The kinetic-minus-potential action can be a saddle. Test both signs by varying the same string history first very rapidly in time and then very rapidly in space.
> - The two gradient terms enter its second variation with opposite signs. Adding a divergence keeps the interior equation and can change the boundary term.

### Change the end and keep the same PDE

- Dirichlet data specify the end value, as on an ideal pin. Its gradient may be nonzero and the support then supplies a force.
- A free endpoint gives Neumann data $u_x=0$ in this model. The absence of gradient fixes the transverse force while the endpoint may move.
- An end spring is a third possibility.

> [!derivation] Derivation · Attach a spring to one endpoint
> **1.** Pin the left end and add $-k_e u(\ell,t)^2/2$ to the Lagrangian. Its variation is $-k_eu(\ell,t)h(\ell,t)$. Combine with the bulk surface term $-Tu_x(\ell,t)h(\ell,t)$.
>
> **2.** Since $h$ is now arbitrary there, the right-end equation is $Tu_x+k_eu=0$.
>
> **3.** Both terms have the dimensions of force. $k_e=0$ gives the free endpoint.
>
> **4.** At large $k_e$, bounded force drives the end displacement toward zero.
>
> **5.** This is a Robin condition.

- Insert $u=A\sin(kx)\cos(\omega t)$ to find $Tk\cos(k\ell)+k_e\sin(k\ell)=0$. With a free right end the fundamental has $k\ell=\pi/2$.
- With both ends pinned it has $k\ell=\pi$. For $\ell=2$ m and $c_s=20$ m/s these are $2.5$ and $5.0$ Hz. This frequency difference diagnoses the boundary even when the material is identical.

> [!intuition] An echo carries boundary information
> - At a pin, the reflected disturbance has the opposite sign so the outgoing and incoming heights cancel. At an ideal free end, the slopes cancel and the displacements add.
> - Repeated reflections of the pulse select different standing waves.

### Derive what a boundary can tell a travelling pulse

<span class="scope-extra-beyond">extra · beyond</span> *Worked boundary-value problem connecting displacement, power and frequency*

> [!derivation] Derivation
> **1.** Two long strings meet at $x=0$. How much of a pulse gets through?
>
> **2.** Let both carry tension $T$ and have linear mass densities $\rho_1,\rho_2$.
>
> **3.** Write $c_i=\sqrt{T/\rho_i}$. A sinusoidal source of angular frequency $\omega$ on the left launches a wave of displacement amplitude $A$.
>
> **4.** Because the junction is fixed in location and its response is linear and time independent, all three waves have the same temporal dependence $e^{-i\omega t}$. Their wavenumbers can differ, $k_i=\omega/c_i$. Suppressing the time factor and taking real parts at the end, the two displacements are
> $$u_1=Ae^{ik_1x}+Be^{-ik_1x},\qquad u_2=Ce^{ik_2x}.$$
> - The right side has no incoming wave from infinity. A tied junction has a single height, so $A+B=C$. A massless junction cannot sustain a net transverse force, so $T u_{1x}(0)=T u_{2x}(0)$, or $Tk_1(A-B)=Tk_2 C$.
> - Define $Z_i=T/c_i=\sqrt{T\rho_i}$, with units $\mathrm{kg\,s^{-1}}$.
>
> **5.** For a travelling wave the transverse force amplitude divided by the velocity amplitude is $Tk_i/\omega=Z_i$.
>
> **6.** This mechanical impedance quantifies the force needed to move a travelling disturbance of a given velocity. Eliminating $C$ gives
> $$
> \frac BA=\frac{Z_1-Z_2}{Z_1+Z_2},\qquad
> \frac CA=\frac{2Z_1}{Z_1+Z_2}.
> $$
> Which fraction of the incident *energy* follows each route?
>
> **7.** The local work per time crossing a cut is $-T u_xu_t$, as derived from the energy equation below.
>
> **8.** For one right-going sinusoid its time average is $Z_i\omega^2|A|^2/2$. A left-going wave reverses its sign.
>
> **9.** The reflected power fraction is therefore $|B/A|^2$, and the transmitted fraction is $(Z_2/Z_1)|C/A|^2$.
>
> - Adding their numerators gives $(Z_1-Z_2)^2+4Z_1Z_2=(Z_1+Z_2)^2$. Their sum is exactly one as required for a junction with no loss or inertia.

> [!example] A larger displacement can carry less power
> - With $Z_2=Z_1/3$, the reflected displacement is $A/2$ and the transmitted displacement is $3A/2$. Their power fractions are $1/4$ and $3/4$.
> - The increased transmitted height is consistent with energy conservation because the lighter string needs less force.
> - With $Z_2\to\infty$ the reflected amplitude tends to $-A$, reproducing a pinned end. With $Z_2\to0$ it tends to $+A$, reproducing a free end.

## Hamiltonian and energy transport

<span class="scope-extra-book">extra · book</span> *Franklin §3.1–3.2; Avtar var.several-independent-variables*

> [!definition] Definition
> Define the momentum density $\pi=\partial\mathcal L/\partial u_t=\rho u_t$. A Legendre transform, as in [[CM09 Hamilton's Equations and Poisson Brackets]], gives
> $$
> \mathcal H=\pi u_t-\mathcal L=\frac{\pi^2}{2\rho}+\frac{T}{2}u_x^2.
> $$
> - An infinitesimal variation of $H=\int dx\,\mathcal H$ gives $\delta H/\delta\pi=\pi/\rho$, and integrating the $u_x\delta u_x$ term by parts gives $\delta H/\delta u=-Tu_{xx}$ for fixed endpoints.
> - The field Hamilton equations $\dot u=\delta H/\delta\pi,\ \dot\pi=-\delta H/\delta u$ therefore recover the wave equation.
> - Both equations put the whole configuration into the role of a single mechanical coordinate.

> [!intuition] Think in local energy accounts
> The field in a small interval trades energy with its neighbours. A passing pulse can carry energy away while the total on a closed or periodic string stays fixed.

- Use the wave equation to find

  $$
  \begin{aligned}
  \partial_t\mathcal H&=\rho u_tu_{tt}+Tu_xu_{xt}\\
  &=\partial_x(Tu_tu_x)
  \end{aligned}.
  $$
- The flux of energy to the right is $J=-Tu_tu_x$, in watts. The flux vanishes at a fixed boundary ($u_t=0$ there) and at a free boundary ($u_x=0$ there).
- On the full line a right-going wave $f(x-c_s t)$ has $J=T c_s(f')^2\ge0$.

> [!example] A standing mode and its energy · 🔵 Extra beyond
> - Keep the preceding string parameters and set $\ell=2.0\,\mathrm m$. Fixed ends require $k_n=n\pi/\ell$. The fundamental is $5.0\,\mathrm{Hz}$.
> - With maximum displacement $A=1.0\,\mathrm{cm}$ its energy at a turning point is
>
>   $$
>   \frac12 T A^2 k_1^2\int_0^\ell\cos^2(k_1 x)\,dx=2.47\,\mathrm{mJ}.
>   $$
> - One-quarter period later the displacement vanishes everywhere and the energy is all kinetic.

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

### Why a field Poisson bracket contains a delta function

<span class="scope-extra-book">extra · book</span> *Classical canonical fields, Peskin–Schroeder §2.2. Use the finite-dimensional bracket in [[CM09 Hamilton's Equations and Poisson Brackets]].*

The sampling identity used below is worked in [[physics/mathematical-physics/books/avtar-mathematical-methods/vector-calculus/integral-theorems.pdf#page=42|Avtar, The Dirac delta in calculations, PDF p. 42]].

> [!definition] Momentum in a cell
> - Take equal cells of length $a$ on a uniform string. The bead coordinate is $u_j=u(x_j)$ and the cell mass is $\rho a$.
> - Its momentum is
>
>   $$
>   \begin{aligned}
>   p_j&=\rho a\dot u_j\\
>   &=a\pi_j
>   \end{aligned}.
>   $$
> - Thus $\pi_j$ measures momentum per unit length. Use interior cells with fixed endpoints, or periodic cells.

> [!proposition] Equal-time bracket of displacement and momentum density
> For the canonical string with a constant positive mass density $\rho$, $\{u(x),\pi(y)\}=\delta(x-y)$ as a distribution in the interior. Test it on smooth weights, compactly supported away from fixed endpoints or periodic on the string.

> [!derivation]+ From one canonical pair per cell to the wave equation
> **1. Keep the cell width in the definition of momentum.** Let $f_j=f(x_j)$ and $g_j=g(x_j)$. The discrete Poisson bracket obeys $\{u_j,p_k\}=\delta_{jk}$. The density is momentum divided by the cell width, so
> $$
> p_k=\rho a\dot u_k=a\pi_k
> \quad\Longrightarrow\quad
> \{u_j,\pi_k\}=\{u_j,p_k/a\}=a^{-1}\delta_{jk}.
> $$
> Narrowing a cell at fixed velocity reduces its momentum but keeps its momentum density fixed.
>
> **2. Compare what two finite-resolution measurements register.** Weight the displacements and densities before taking the limit:
> $$
> \begin{aligned}
> F_a&=\sum_j a f_j u_j,\qquad G_a=\sum_k a g_k\pi_k,\\
> \{F_a,G_a\}&=\sum_{j,k}a^2 f_j g_k\{u_j,\pi_k\} &&\text{(bilinearity)}\\
> &=\sum_j a f_j\sum_k\delta_{jk}g_k &&\text{(insert the cell bracket)}\\
> &=\sum_j a f_j g_j \ \longrightarrow\ \int f(x)g(x)\,dx &&\text{(Riemann sum).}
> \end{aligned}
> $$
> Disjoint detector profiles give a zero bracket even when both detectors have nonzero readings.
>
> **3. Identify the continuum kernel by its action.** If $K(x,y)$ denotes the local bracket, the last integral must equal its double integral against arbitrary $f,g$:
> $$
> \int dx\, f(x)\!\left[\int dy\,K(x,y)g(y)-g(x)\right]=0
> \quad\Longrightarrow\quad
> \int dy\,K(x,y)g(y)=g(x).
> $$
> This sampling property defines $K(x,y)=\delta(x-y)$. Its units are inverse length, exactly the units of $\delta_{jk}/a$.
>
> **4. Evolve the displacement.** For $H=\int dy[\pi(y)^2/(2\rho)+T u_y(y)^2/2]$, the displacement commutes with the elastic part. Use the product rule on the kinetic part:
> $$
> \dot u(x)=\{u(x),H\}
> =\int dy\,\frac{2\pi(y)}{2\rho}\{u(x),\pi(y)\}
> =\frac1\rho\int dy\,\pi(y)\delta(x-y)=\pi(x)/\rho .
> $$
> **5. Evolve the momentum.** It commutes with the kinetic part. Antisymmetry puts a minus sign on the elastic term. Integration by parts moves the derivative of the delta onto the slope:
> $$
> \begin{aligned}
> \dot\pi(x)&=T\int dy\,u_y(y)\partial_y\{\pi(x),u(y)\}\\
> &=-T\int dy\,u_y(y)\partial_y\delta(x-y)\\
> &=-T[u_y(y)\delta(x-y)]_{\rm ends}+T\int dy\,u_{yy}(y)\delta(x-y)\\
> &=T u_{xx}(x).
> \end{aligned}
> $$
> - For interior $x$ the boundary distribution has no support at $x$. Differentiating step 4 in time now gives $\rho u_{tt}=T u_{xx}$.
> - The check is physical as well as algebraic: positive tension accelerates a crest back towards its equilibrium position.

> [!example] Translate a piece of string · 🔵 Extra beyond
> - Choose a smooth $g$ equal to one over a short interior interval and taper it to zero at the ends.
> - With $G=\int g(y)\pi(y)\,dy$, the infinitesimal canonical transformation gives
>
>   $$
>   \begin{aligned}
>   \delta u(x)&=\varepsilon\{u(x),G\}\\
>   &=\varepsilon g(x)
>   \end{aligned}.
>   $$
> - The same generator translates each point in the plateau by the same amount, however fine the original grid.

## Turn the field into a ladder of classical modes

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §2.3; Avtar Fourier series and Parseval*

With fixed ends choose $f_n=\sqrt{2/\ell}\sin(n\pi x/\ell)$ and $u=\sum_nq_n(t)f_n(x)$. Orthogonality gives $\int f_n f_m dx=\delta_{nm}$. To compute the potential term, integrate $\int f_n'f_m'dx$ by parts.

The endpoint term vanishes because $f_n$ vanishes there. Since $-f_m''=k_m^2 f_m$, the remaining integral is $k_m^2\delta_{nm}$. Thus
$$
L=\sum_n \frac{\rho}{2}(\dot q_n^2-\omega_n^2q_n^2),\qquad
H=\sum_n \frac{\rho}{2}(\dot q_n^2+\omega_n^2q_n^2),\qquad
\omega_n=c_s k_n.
$$
- The same modes diagonalise both quadratic forms. With $Q_n=\sqrt{\rho}\,q_n$, the oscillator mass in the algebra is one.
- The apparently complicated field may have completely independent mode energies.

> [!example] Project, evolve and measure · 🔵 Extra beyond
> - Release the two-metre string from rest with $u(x,0)=0.010\sin(\pi x/2)+0.005\sin(\pi x)$ in metres. Orthogonality picks just $n=1,2$.
> - Multiply the shapes by $\cos(10\pi t)$ and $\cos(20\pi t)$. The midpoint pickup records only $5$ Hz because it sits at a node of the second mode.
> - A pickup at $x=0.5$ m sees both, with amplitudes $7.07$ and $5.00$ mm. The second mode has doubled wavenumber and half the height, giving equal modal energies because each energy scales as $A_n^2 k_n^2$.

> [!connection] Follow the same algebra from mechanics to quantum mechanics
> [[CM06 Small Oscillations and Normal Modes]] diagonalises finitely many coupled coordinates. This sine expansion does the same for the string. [[QF02 Relativistic Fields Modes and Propagators]] replaces the discrete mode label by an unbounded one, and [[QF04 Quantising the Free Scalar Field]] then uses the [[QM05 The Harmonic Oscillator|QM oscillator algebra]] for each mode.

> [!pitfall] The units of a modal coordinate depend on the chosen basis
> - Here $f_n$ has units $\mathrm{m^{-1/2}}$ and $q_n$ has units $\mathrm{m^{3/2}}$. Thus $\rho\dot q_n^2$ has energy units.
> - Using dimensionless sines moves the norm into the oscillator's effective mass instead.

### Work through an energy check before moving on

> [!derivation] Derivation
> **1.** For a right-going sinusoid $u=A\cos(kx-\omega t)$, $u_t=\omega A\sin(kx-\omega t)$ and $u_x=-kA\sin(kx-\omega t)$.
>
> - Consequently $J=T\omega k A^2\sin^2(kx-\omega t)\ge0$. Its time average at a point is $T\omega k A^2/2$.
>
> **2.** The mean energy density is $\rho\omega^2A^2/2$ because $Tk^2=\rho\omega^2$. Their ratio is $\omega/k=c_s$. That checks the sign, units and transport interpretation simultaneously.

> [!example]- Derive the mode energies with dimensionless sines
> - For $u=A_n\sin(k_nx)\cos\omega_nt$, choose $t=0$ so $\dot u=0$.
> - Then
>
>   $$
>   H=(T/2)A_n^2k_n^2\int_0^\ell\cos^2k_nx\,dx=T A_n^2k_n^2\ell/4.
>   $$
> - For the two modes in the pickup example, both energies are $2.47$ mJ and their sum is $4.93$ mJ. The cross term integrates to zero even though the displacements add point by point.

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
> - $u(\cdot,t)$ is a configuration. Spatial derivatives couple neighbouring regions. Vary the action before discarding its boundary term.
> - A continuum approximation has a wavelength regime. The classical Hamiltonian gives the same dynamics and exposes energy transport.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Impose free endpoints. Find the allowed standing-wave shapes and interpret the $n=0$ solution.
2. Add a term $-\rho\Omega^2u^2/2$ to $\mathcal L$. Derive the new dispersion and identify the physical change.
3. Show that $\int_0^\ell\mathcal H\,dx$ can decrease while the wave equation holds in the interior.

> [!solution]- Solutions
> 1. The free-end condition $u_x=0$ selects $\cos(n\pi x/\ell)$. The uniform mode obeys $\ddot u=0$ and represents translation at constant velocity.
> 2. The bulk equation becomes $u_{tt}-c_s^2u_{xx}+\Omega^2 u=0$, hence $\omega^2=c_s^2 k^2+\Omega^2$. Even a uniform displacement feels the added on-site restoring force.
> 3. Integrating the continuity equation gives $\dot H=J(0)-J(\ell)$. A driven or absorbing boundary can carry nonzero flux. For an outgoing wave at the right boundary and no incoming flux at the left, $\dot H<0$.

### Guided problem · A pluck with no perfect sine shape

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Pin a string at both ends and pull its midpoint to height $A$, keeping each half straight before release. Set $u_t(x,0)=0$.
- Find the sine amplitudes of the whole triangular initial shape. Explain why one set of modes disappears, how quickly the amplitudes decay, and why a sharp corner can still have finite elastic energy.
- Calculate the total initial energy for the two-metre string and $A=1$ cm.

> [!solution]- Worked solution
> 1. Write $u(x,0)=2Ax/\ell$ for $0\le x\le\ell/2$ and $2A(1-x/\ell)$ for $\ell/2\le x\le\ell$. A sine mode has reflection parity $f_n(\ell-x)=(-1)^{n+1}f_n(x)$. The initial triangle is symmetric under that reflection. Even $n$ cancel between the two halves. For any odd $n$ the intervals add.
> 2. With dimensionless sines the coefficient is $a_n=(2/\ell)\int_0^\ell u(x,0)\sin(k_nx)dx$. For odd $n$ it equals $(8A/\ell^2)\int_0^{\ell/2}x\sin(k_nx)dx$. The primitive is $-x\cos(k_nx)/k_n+\sin(k_nx)/k_n^2$. At the upper endpoint the cosine vanishes, so $a_n=8A\sin(n\pi/2)/(n^2\pi^2)$. The same expression vanishes for even $n$.
> 3. Each mode evolves with $\cos(c_sk_n t)$ because its initial velocity vanishes. The first and third amplitudes at $A=1$ cm are about $8.11$ mm and $-0.901$ mm. The original midpoint height is recovered by adding all odd contributions there, not by treating the fundamental as the entire initial shape.
> 4. An energy contribution is $Ta_n^2k_n^2\ell/4$, which decreases like $1/n^2$ for odd $n$, so the sum converges. Compute the value directly at release: $u_x=\pm2A/\ell$ on each half, giving $H=(T/2)\int_0^\ell u_x^2dx=2T A^2/\ell=2.0$ mJ. The single corner at the midpoint does not change this integral. Its high-wavenumber components expose the eventual limits of a discrete physical string rather than an energetic divergence.
>
> **Final check.** Energy from the fundamental alone is about $1.62$ mJ. It is most of the total but less than $2.0$ mJ. The difference is carried by the remaining odd modes.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Can a string with twice the tension have exactly the old frequencies and yet transmit a different power for the same incident displacement?
2. At a junction let $Z_2=4Z_1$. Predict the sign of the reflected pulse and the energy delivered to the second string.
3. Suppose the junction has mass $m_e$. Which boundary equation changes and why would different frequencies then reflect differently?

> [!derivation]- Reasoning and checks
> 1. Double the mass per length as well. Then $c_s^2=T/\rho$ stays fixed and every $c_s k_n$ stays fixed. But $Z=T/c_s$ doubles. The power $Z\omega^2 A^2/2$ doubles because moving the string at the same velocity now requires twice the transverse force.
> 2. Continuity gives $B/A=-3/5$ and $C/A=2/5$. The reflected pulse flips sign. Its power fraction is $9/25$ and the transmitted fraction is $4(2/5)^2=16/25$. The total equals one.
> 3. The height remains continuous. Newton's law for the junction gives
>
> $$
> m_e u_{tt}=T_2u_{2x}-T_1u_{1x}.
> $$
>
> In a harmonic wave the acceleration term scales as $\omega^2$ and each slope as $\omega$. Their relative weights now depend on frequency.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Joel Franklin - Classical Field Theory (2017).pdf|Franklin, Classical Field Theory]], §§3.1–3.2, printed pp. 79–88. Field variation and the local action.
- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]], §§2.1–2.2. Motivation for classical fields and the canonical formalism.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/calculus-of-variations/variational-fundamentals.pdf#page=14|Avtar, Several independent variables (var.several-independent-variables), PDF p. 14]]. Divergence theorem and fixed-boundary variation. [[physics/mathematical-physics/books/avtar-mathematical-methods/calculus-of-variations/variational-fundamentals.pdf#page=16|Free endpoints (var.natural-boundary-conditions), PDF p. 16]].
- The chain units, numbers and exercises are original study checks.

