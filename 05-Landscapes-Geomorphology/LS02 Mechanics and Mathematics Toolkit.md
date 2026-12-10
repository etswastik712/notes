---
title: LS02 Mechanics and Mathematics Toolkit
aliases: [LS02, Mechanics and Mathematics Toolkit]
subject: landscapes
type: chapter
chapter: 2
part: I
scope: [taught, extra-book, extra-beyond]
by: [slides, ai-notes, book]
status: draft
tags: [subject/landscapes, type/chapter, taught, extra/book, extra/beyond, src/slides, src/ai-notes, src/book, status/draft]
---
# LS02 · Mechanics and Mathematics Toolkit

◀ [[LS01 Landscapes as Physical Systems]] · [[Landscapes and Geomorphology - Course Map|Course Map]] · next: [[LS03 Digital Elevation Models and Terrain Analysis]]

<span class="scope-taught">taught · in syllabus</span> <span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span>

> [!syllabus] Syllabus map: what is in the syllabus and what is extra in this chapter
> 🟢 **Taught**: slides 35–38, 45–50 of [[pre_ms_landscape_26.pdf|the EC2123 pre-midsem deck]] (Argha Banerjee, IISER Pune; 153 slides). Boxes marked 🟢 **In the slides** derive what the slides derive; boxes marked 🖼 **Reading the diagram** explain each slide figure panel by panel and sit directly under the slide image.
> 🔵 **Extra · beyond**: boxes marked 🔵 **Extra** complete derivations the slides only quote (from Anderson and Anderson, *Geomorphology: the Mechanics and Chemistry of Landscapes*, and Turcotte and Schubert, *Geodynamics*); 🛠 **Tool** boxes derive a mathematical tool from 12th-grade material; 🧮 **Worked example** boxes calibrate orders of magnitude.
> This chapter has 5 sections, 8 derivation boxes, 6 redrawn figures and 10 slide images.

> [!key] After this chapter you can
> - expand a function in a Taylor series and use order-of-magnitude reasoning,
> - write mass conservation $\partial_t\rho+\partial_xq=S$ and derive the diffusion equation,
> - balance forces on a slab and use stress, pressure and viscosity,
> - solve the Newtonian viscous flow down an incline.

> [!intuition] The one-sentence story
> Almost every landscape equation is one of four things: a Taylor expansion, mass conservation with a flux, a force balance with a stress, or a viscous flow; this chapter derives each once so the rest can use them.

```mermaid
flowchart LR
  A["orders of magnitude,<br/>dimensions"] --> B["Taylor series,<br/>Newton laws"]
  B --> C["mass conservation,<br/>flux, diffusion"]
  C --> D["force balance, stress"]
  D --> E["viscous flow"]
```
*Concept map: every box is a section of this chapter.*

*[Slides 35–50]*

This chapter reviews (slides 35–50) the physics used throughout: Newton's laws and stability, hydrostatics, stress, viscous flow and mass conservation. Wherever the argument needs mathematics beyond 12th grade, a blue box derives it first.


## Orders of magnitude and dimensional consistency

A **scaling argument** finds how a quantity depends on the parameters by balancing the dominant terms and discarding $\mathcal{O}\!\left(1\right)$ constants; it gives $\sim$, not $=$. Its logic is *dimensional homogeneity*: an equation is valid only if every term has the same units.


> [!example] 🧮 Worked example: Speed of a viscous film from dimensions alone
> - A viscous layer of thickness $H$ on a slope $\theta$ has parameters $\rho g\sin\theta [\mathrm{kg m^{-2}s^{-2}}]$, $H [\mathrm m]$, $\mu [\mathrm{kg m^{-1}s^{-1}}]$.
> - A speed $[\mathrm{m s^{-1}}]$ can be formed in only one way: $v\sim(\rho g\sin\theta)^aH^b\mu^c$.
> - Matching kg: $a+c=0$; s: $-2a-c=-1$ gives $a=1, c=-1$; m:
>
>   $$
>   -2a+b-c=1\Rightarrow b=2.
>   $$
> - So $v\sim\rho g\sin\theta H^2/\mu$, exactly the result of slide 48 obtained there by force balance. The exact solution (§2.6) differs only by the factor $1/2$.


<!-- ls-depth:LS02:1 -->
> [!intuition] Context: why this toolkit comes first
> - Almost every result in this course is a *scaling*: how a speed, a time or a height changes when a length or a viscosity is changed.
> - Dimensional analysis gives such scalings **before** any differential equation is solved, tells you which *dimensionless numbers* decide the regime (viscous or turbulent, elastic or viscous, advective or diffusive), and later becomes a check on every formula.
> - T&S use exactly this reasoning, e.g. to show that the only length that can appear in cooling of a half-space is $\sqrt{\kappa t}$ (T&S, Bookos copy, PDF p.323) and, in their Problem 6.22, to show that the Stokes drag on a sphere can only be $\propto\mu aU$.

> [!proof] Proof · 🟡 Extra · book / 🔵 beyond: the Buckingham Π theorem, with a proof idea and the Stokes drag example
> **Statement.** If a physical law relates $n$ variables $q_1,\dots,q_n$ that involve $k$ independent base dimensions (M, L, T, ...), it can be rewritten as a relation among $n-k$ **dimensionless** combinations $\Pi_1,\dots,\Pi_{n-k}$.
> **Why.** A dimension of the variable $q_j$ is a vector $\mathbf d_j\in\mathbb Z^k$ (exponents of M, L, T).
>
> A product $\prod q_j^{a_j}$ is dimensionless iff $\sum_ja_j\mathbf d_j=0$: the exponent vectors $\mathbf a$ form the null space of the $k\times n$ matrix $[\mathbf d_1\cdots\mathbf d_n]$, whose dimension is $n-\operatorname{rank}\ge n-k$.
>
> Changing the units rescales each variable independently; a law must be invariant, so it can depend on the variables only through these invariants.
> - **Example (Stokes drag).** A sphere of radius $a$ moves slowly at speed $U$ through a fluid of viscosity $\mu$; at very low Reynolds number inertia (density $\rho$) drops out.
> - Variables: $F\,[\mathrm{M\,L\,T^{-2}}]$, $\mu\,[\mathrm{M\,L^{-1}T^{-1}}]$, $a\,[\mathrm L]$, $U\,[\mathrm{L\,T^{-1}}]$: $n=4$, $k=3$, so exactly **one** $\Pi=F/(\mu aU)$ must be a constant: $F=C\mu aU$.
> - The full solution of the Stokes equations gives $C=6\pi$ ($18.8$); dimensions alone cannot give the number, only the *scaling*: double the radius and the drag doubles; double the viscosity and it doubles.
> - This is the settling law behind sediment transport ([[LS16 Fluvial Landscapes]], [[LS19 Glacial and Aeolian Landforms]]) and magma-ascent estimates.

> [!key] 🟡 Extra · book: the dimensionless numbers used in this course
> | Number | Meaning | Value in the course | Decides |
> |---|---|---|---|
> | Reynolds $Re=\rho UL/\eta$ | inertia / viscous force | glacier $9\times10^{-15}$; mantle $3\times10^{-21}$; basalt lava $27$; wind over a dune $7\times10^{5}$; river $4\times10^{6}$ | laminar creeping flow ($Re\ll1$: ice, mantle, regolith) versus turbulence ($Re\gtrsim2000$ in channels: rivers, wind) |
> | Péclet $Pe=UL/D$ | advection / diffusion | hillslope: small, diffusion rules | whether material is carried by flow or spreads by diffusion ([[LS12 Hillslope Transport and the Diffusion Equation]]) |
> | Deborah $De=\tau_M/T$ | material relaxation time / loading time | see "Maxwell time" below | elastic or viscous behaviour |
> | Froude $Fr=U/\sqrt{gh}$ | flow speed / wave speed | rivers $\sim1$ | subcritical / supercritical flow |
> *(Reynolds numbers computed in `scripts/ls_depth_numbers.py` with $\eta_{ice}=10^{13}$, $\eta_{mantle}=10^{21}$ Pa s, $\eta_{lava}=100$ Pa s. A&A p. 265 (PDF) give the low-$Re$ drag coefficient $24/Re$ and p. 400 the open-channel turbulence threshold $Re\approx2000$.)*

> [!intuition] Why the Reynolds number is the "regime switch"
> - Both forces on a fluid blob scale with a length $L$: inertia as $\rho U^2L^2$ and viscous drag as $\eta UL$. Their ratio is $\rho UL/\eta=Re$.
> - If $Re\ll1$ viscosity wins, *everything is slow and reversible-looking* (a glacier or the mantle: fluid mechanics reduces to the Stokes equation $\eta\nabla^2\mathbf u=\nabla p-\rho\mathbf g$, which is **linear** and has no inertia).
> - If $Re\gg1$ inertia wins and the flow becomes turbulent, so that the effective mixing viscosity is orders of magnitude larger and one must use empirical friction laws (Manning, Chézy).


## Taylor series and Newton's laws (slides 35–36)

> [!figure]- 🖼 Slides 35–36: open to see the slides this section explains
> ![[pre_035.jpg|300]] ![[pre_036.jpg|300]]


> [!key] 🛠 Tool: The Taylor series, from the fundamental theorem of calculus
> Let $f$ be smooth. By the fundamental theorem, $f(t)=f(0)+\int_0^t f'(s) \mathrm{d} s$. Apply the same theorem to $f'$: $f'(s)=f'(0)+\int_0^sf”(r) \mathrm{d} r$. Then
>
>
> $$
> f(t)=f(0)+t f'(0)+\int_0^t\!\!\int_0^s f”(r) \mathrm{d} r \mathrm{d} s .
> $$
>
>
> Repeating with $f”$, $f”'$, \dots, and using $\int_0^t\!\int_0^s\mathrm{d} r \mathrm{d} s=t^2/2$, $\int_0^t\!\int_0^s\!\int_0^r\mathrm{d} q\mathrm{d} r\mathrm{d} s=t^3/6$, etc., gives
>
>
> $$
> f(t)=f(0)+t f'(0)+\tfrac12t^2f''(0)+\tfrac16t^3f'''(0)+\cdots=\sum_{k\ge0}\frac{t^k}{k!}f^{(k)}(0). \tag{2}
> $$
>
>
> - If $t$ is small the terms shrink rapidly and truncation after the first neglected term gives an error of the size of that term.
> - **Partial derivatives**: for $f(x,y)$, $\partial_xf$ is the derivative with $y$ held fixed.
> - Applying (2) first along $x$ and then along $y$, $f(x+\mathrm{d} x,y+\mathrm{d} y)\approx f+\partial_xf \mathrm{d} x+\partial_yf \mathrm{d} y$ (to first order).
> - This is the only multivariable calculus needed in this text.


> [!derivation] Derivation · 🟢 In the slides: Slide 35–36: a particle's whole trajectory from a force law
> Slide 35 writes $x(t)=x(0)+t\dot x(0)+\tfrac12t^2\ddot x(0)+\tfrac16t^3\dddot x(0)+\dots$, i.e. (2). To use it we must know all derivatives at $t=0$. Newton's second law supplies them:
>
>
> $$
> m\ddot x=\sum_if_i(x,\dot x,t)\quad\Longrightarrow\quad \ddot x(0)=\tfrac1m\sum_if_i\big(x(0),\dot x(0),0\big).
> $$
>
>
> - Differentiating the law once more gives $\dddot x(0)=\frac1m\frac{\mathrm{d}}{\mathrm{d} t}\sum f_i$ evaluated at $t=0$, again in terms of $x(0),\dot x(0)$; and so on.
> - Hence *the initial position, initial velocity and the force law determine the entire trajectory*. This is the “time-dependent motion” of slide 36: $\{x(0),\dot x(0),\ddot x(t)\}$ with $m\ddot x=\sum f_i$.
>
> *Time-independent case, a particle at rest.* If $\dot x(0)=0$ and $\sum_if_i=0$ at $x(0)$ then $\ddot x(0)=0$ and all higher derivatives vanish too (if the forces do not depend on time), so $x(t)=x(0)$ for all $t$. For a landscape one accepts $\sum f_i\approx0$ with error small compared with the individual forces, as the slide's “$\sum f_i\approx0$” indicates.


> [!derivation] Derivation · 🟢 In the slides: Slide 36: a steady state may or may not be stable
> - Let the net force depend on position only, $F(x)$, with $F(x_*)=0$ (equilibrium). For a small displacement $\delta=x-x_*$, expand by (2): $F\approx F'(x_*)\delta$.
> - Then $m\ddot\delta=F'(x_*)\delta$.
>
>
> - If $F'(x_*)=-k<0$ (restoring force), $\delta=\delta_0\cos(\sqrt{k/m} t)$: the displacement stays bounded — **stable**.
> - If $F'(x_*)=+k>0$, $\delta=\tfrac12\delta_0(\mathrm{e}^{\sqrt{k/m} t}+\mathrm{e}^{-\sqrt{k/m} t})$ grows exponentially — **unstable**: the equilibrium exists but is never observed for long because perturbations are always present.
> - If $F'(x_*)=0$, neutral (marginal).
>
>
> In terms of a potential energy $V$ with $F=-V'$: stable at a minimum of $V$, unstable at a maximum.


![[ls_fig02.png]]
*Figure LS02.1. Equilibria of a ball in a potential well (potential energy shown as height). Slide 36: “steady state may/may not be stable”.*


> [!intuition] Why unstable equilibria matter to geology
> An unstable equilibrium is a perfectly balanced state that any noise destroys.
>
> A pile of loose sand at a slope above the angle of repose, a heavy fluid resting on a light one (Rayleigh–Taylor, §2.5) and a mountain whose rock is loaded to its strength (Chapter 6) are all close to such edges; landslides, overturn and failure are the way the system leaves them.


## Mass conservation, flux and diffusion (slide 50)

> [!figure]- 🖼 Slide 50: open to see the slides this section explains
> ![[pre_050.jpg|300]]


![[ls_fig03.png]]
*Figure LS02.2. The control element of slide 50: quantity $n$ per unit length, flux $Q$ across any point, source $s$ per unit length.*


> [!derivation] Derivation · 🟢 In the slides: Slide 50: the one-dimensional continuity equation
> Let $n(x,t)$ be the amount of a conserved quantity (mass, ice, sediment, \dots) per unit length and $Q$ the amount crossing a point per unit time; for material moving with velocity $v_x$, $Q=n v_x$ (slide: $Q_x=n(x)v_x(x)$). For the element $[x,x+\mathrm{d} x]$:
>
>
> $$
> \underbrace{\partial_tn \mathrm{d} x}_{\text{rate of change of content}}=\underbrace{Q(x)}_{\text{in}}-\underbrace{Q(x+\mathrm{d} x)}_{\text{out}}+\underbrace{s(x) \mathrm{d} x}_{\text{source}} .
> $$
>
>
> Taylor:
>
> $$
> Q(x+\mathrm{d} x)=Q(x)+\partial_xQ \mathrm{d} x.
> $$
>
> Dividing by $\mathrm{d} x$:
>
>
> $$
> \boxed{\ \partial_tn=-\partial_xQ+s(x)\ } \tag{3}
> $$
>
>
> Nothing else is assumed except that the quantity is neither created nor destroyed except through $s$. In steady state, $\partial_xQ=s$: flux changes only where there is a source.
>
>
> - *Closure by gradients.* Many transport mechanisms move material *down a gradient*, from high to low $n$, at a rate proportional to the steepness of the gradient: $Q\propto-\partial_xn$ (the slide writes $Q_x\propto\partial_xn$, the minus sign is implied by direction).
> - Why down-gradient, and why proportional to it? Suppose each particle (or grain, or parcel of heat) jiggles back and forth at random, with no preferred direction.
> - Across any point, the number moving right comes from the left neighbourhood and the number moving left from the right one.
> - Each side sends its particles across at a rate proportional to how many it has.
> - The *net* flux is therefore proportional to the difference in content between the two sides, $n(x-\Delta)-n(x+\Delta)\approx-2\Delta\,\partial_xn$.
> - No force pushes anything "downhill"; the crowded side simply has more particles to lose.
> - For soil creep the random kicks are freeze–thaw, wetting–drying and burrowing, and the slope gives each kick a downhill bias, which leads to the same linear law ([[LS12 Hillslope Transport and the Diffusion Equation]]).
> - Writing $Q=-D \partial_xn$ with $D>0$,
>
>
> $$
> \boxed{\ \partial_tn=D\,\partial_x^2n+s(x)\ }\qquad\text{(diffusion equation).} \tag{4}
> $$
>
>
> The value of $D$ has units $\mathrm{m^2 s^{-1}}$. Slide 122 states that this same equation governs hillslope evolution (Chapter 12).


> [!intuition] What $\partial_x^2n$ means
> - By the Taylor series, $n(x+\mathrm{d} x)+n(x-\mathrm{d} x)-2n(x)\approx\partial_x^2n \mathrm{d} x^2$. So $\partial_x^2n>0$ means $n(x)$ is *below* the average of its neighbours: diffusion fills that local dip.
> - Diffusion therefore smooths: it removes curvature, flattens hills, warms the cold neighbour.


> [!key] 🛠 Tool: Three solutions of the diffusion equation used later
> **(a) Steady, uniform source.** $\partial_tn=0$: $Dn”=-s$, so $n=n_0-\tfrac{s}{2D}x^2$: a parabola (used for hillslopes, §12.4).
>
> - **(b) Similarity solution: spreading from a step or a fixed boundary value.** Suppose $n(x,0)=0$ for $x>0$ and $n(0,t)=n_s$, $n(\infty,t)=0$, with $s=0$.
> - The problem contains no length except through $\sqrt{Dt}$ (dimensions: $D t$ is a length squared), so $n=f(\eta)$ with $\eta=x/(2\sqrt{Dt})$.
> - Then $\partial_tn=f' \partial_t\eta=-\tfrac{\eta}{2t}f'$ and $\partial_x^2n=f”/(4Dt)$. Insert in (4): $f”=-2\eta f'$.
> - Write $g=f'$: $g'/g=-2\eta$, so $g=A\mathrm{e}^{-\eta^2}$ and $f=B+A\int_0^\eta\mathrm{e}^{-s^2}\mathrm{d} s$.
> - Define $\mathrm{erf}(\eta)=\frac2{\sqrt\pi}\int_0^\eta\mathrm{e}^{-s^2}\mathrm{d} s$. (Its limit $\mathrm{erf}(\infty)=1$ follows from $I^2=\iint\mathrm{e}^{-(x^2+y^2)}\mathrm{d} x\mathrm{d} y=\int_0^{2\pi}\!\!\int_0^\infty\mathrm{e}^{-r^2}r \mathrm{d} r\mathrm{d}\theta=\pi$, so $I=\int_0^\infty\mathrm{e}^{-s^2}\mathrm{d} s=\sqrt\pi/2$.) The boundary conditions $f(0)=n_s$, $f(\infty)=0$ fix $B=n_s$, $A=-n_s\frac{2}{\sqrt\pi}$:
>
>
> $$
> n(x,t)=n_s\,\mathrm{erfc}\!\left(\frac{x}{2\sqrt{Dt}}\right),\qquad\mathrm{erfc}=1-\mathrm{erf}. \tag{5}
> $$
>
>
> The profile spreads with the *diffusion length* $\ell\sim2\sqrt{Dt}$ (Fig. (erfc)): time to diffuse a distance $\ell$ is $t\sim\ell^2/4D$. A step initially at $x=0$ (high on the left, $n_0$; zero on the right) similarly gives $n=\frac{n_0}2\mathrm{erfc}(x/2\sqrt{Dt})$.
>
> - **(c) Periodic forcing.** If $n(0,t)=a\cos\omega t$, try $n=a \mathrm{e}^{-x/\delta}\cos(\omega t-x/\delta)$. Put $\psi=\omega t-x/\delta$.
> - Then $\partial_tn=-a\omega\mathrm{e}^{-x/\delta}\sin\psi$, and differentiating twice in $x$ gives $\partial_x^2n=-\tfrac{2a}{\delta^2}\mathrm{e}^{-x/\delta}\sin\psi$.
> - The equation $\partial_tn=D\partial_x^2n$ holds if and only if $\omega=2D/\delta^2$, i.e.
>
>
> $$
> \delta=\sqrt{2D/\omega}=\sqrt{DP/\pi}\quad(P=2\pi/\omega),\qquad n=a\,\mathrm{e}^{-x/\delta}\cos(\omega t-x/\delta). \tag{6}
> $$
>
>
> The wave is damped by $\mathrm{e}^{-1}$ per $\delta$ and lags in phase by one radian per $\delta$. (Derivation by trial: complex $n=\mathrm{Re}[a\mathrm{e}^{\mathrm{i}\omega t-\lambda x}]$ gives $\mathrm{i}\omega=D\lambda^2$, $\lambda=(1+\mathrm{i})/\delta$; the check above avoids complex numbers.)


![[ls_fig04.png]]
*Figure LS02.3. Diffusion from a boundary held at $n_s$, eq. (5). Quadrupling the time only doubles the penetration depth (curves at $Dt=1,4,16$).*


## Force balance and stress (slides 37–38, 45–46)


### Hydrostatic equilibrium


![[ls_fig05.png]]
*Figure LS02.4. Slide 37: a fluid element of face area $\mathrm{d} a$ and height $\mathrm{d} z$ at rest. Pressure forces on the faces (purple) balance the weight (blue).*


> [!derivation] Derivation · 🟢 In the slides: Slide 38: hydrostatic equilibrium
> **1.** For an element of area $\mathrm{d} a$ and height $\mathrm{d} z$, the upward force from below is $P(z)\mathrm{d} a$, the downward force from above is $P(z+\mathrm{d} z)\mathrm{d} a$, and the weight is $\rho g \mathrm{d} a \mathrm{d} z$ (mass $\rho \mathrm{d} a \mathrm{d} z$). Zero net force:
>
>
> $$
> P(z) \mathrm{d} a-P(z+\mathrm{d} z) \mathrm{d} a-\rho g \mathrm{d} a \mathrm{d} z=0.
> $$
>
> **2.** With $P(z+\mathrm{d} z)=P(z)+\partial_zP \mathrm{d} z$ and dividing by $\mathrm{d} a \mathrm{d} z$:
>
>
> $$
> \boxed{\ \partial_zP+\rho g=0\ } \tag{7}
> $$
>
> **3.** Solve with the boundary condition $P(z=0)=0$ at the top surface $z=0$ ($z$ upward here means depth $d=-z$ increases downward, so $P(d)=\int_0^d\rho g \mathrm{d} d'$).
>
> **4.** For uniform $\rho$: $P=\rho g d$. Examples: $4$ km of ocean:
>
> $$
> \begin{aligned}
> P&=1000\cdot9.8\cdot4000\\
> &=39 \mathrm{MPa}
> \end{aligned};
> $$
>
> $35$ km of crust ($\rho=2800$): $P\approx0.96 \mathrm{GPa}$; the $100$ MPa at $3$ km depth quoted on slide 53 is $2800\cdot9.8\cdot3000\approx82 \mathrm{MPa}\approx10^8$ Pa.


> [!example] ❓ Question on the slides: Slide 38: show that this gives a buoyant force equal to the weight of the displaced liquid
> - Immerse a body occupying volume $V$ with its boundary $\partial V$ in a fluid at rest with pressure $P(z)$.
> - The force on the body from the fluid is $\vect F_P=-\oint_{\partial V}P \hat{\vect n} \mathrm{d} A$, where the pressure pushes *into* the surface.
> - The $z$-component is $F_{P,z}=-\oint P n_z \mathrm{d} A$.
> - Choose a thin vertical column of horizontal cross-section $\mathrm{d} a$ that cuts the body at a top point $z_t$ and a bottom point $z_b$ (for a body convex in $z$).
> - On its top face $n_z \mathrm{d} A=+\mathrm{d} a$ (upward normal) and on its bottom face $n_z \mathrm{d} A=-\mathrm{d} a$.
> - The column contributes
>
>
> $$
> -P(z_t) \mathrm{d} a+P(z_b) \mathrm{d} a=\mathrm{d} a [P(z_b)-P(z_t)]=\mathrm{d} a\int_{z_b}^{z_t}(-\partial_zP) \mathrm{d} z=\mathrm{d} a\int_{z_b}^{z_t}\rho_fg \mathrm{d} z,
> $$
>
>
> - using (7).
> - Summing over columns, $F_{P,z}=\rho_fgV$ (for uniform fluid density $\rho_f$): **the upward force equals the weight of the displaced fluid**.
> - This is Archimedes' principle.
> - The key point: the pressure field that balances the fluid's own weight is *independent of what occupies the region*; replacing the displaced fluid by the body leaves the pressure forces unchanged.
> - Isostasy (Chapter 7) is exactly this with mantle as fluid.


> [!derivation] Derivation · 🔵 Extra (not derived in the slides): Stability of a stratified fluid (energy argument) and Rayleigh–Taylor growth rate
> **Energy argument.** Take two small equal volumes $V$ of density $\rho_1$ at height $z_1$ and $\rho_2$ at $z_2>z_1$. Interchanging them changes the potential energy by
>
>
> $$
> \Delta E=Vg(\rho_1z_2+\rho_2z_1)-Vg(\rho_1z_1+\rho_2z_2)=Vg(\rho_1-\rho_2)(z_2-z_1).
> $$
>
>
> If the heavier fluid is below ($\rho_1>\rho_2$) then $\Delta E>0$: any overturn raises the energy, so hydrostatic equilibrium is **stable**.
>
> If the heavier fluid is on top, $\Delta E<0$: overturn releases energy and the equilibrium is **unstable** (slide 39: unstable density stratification is “in equilibrium, but unstable to perturbation”).
>
> - **Growth rate (inviscid, small amplitude).** Let fluid 1 (density $\rho_1$) occupy $z>0$ above fluid 2 ($\rho_2$) at $z<0$; interface
>
>   $$
>   \begin{aligned}
>   z&=\eta\\
>   &=\eta_0\mathrm{e}^{\sigma t}\cos kx
>   \end{aligned}.
>   $$
> - Describe each fluid by a velocity potential $\varphi$ ($\vect v=\nabla\varphi$, $\nabla^2\varphi=0$, decaying away from the interface): $\varphi_1=B_1\mathrm{e}^{-kz}\cos kx \mathrm{e}^{\sigma t}$,
>
>   $$
>   \varphi_2=B_2\mathrm{e}^{kz}\cos kx \mathrm{e}^{\sigma t}.
>   $$
> - *Kinematic condition* (interface moves with the fluid): $\partial_t\eta=\partial_z\varphi$ at $z=0$, so
>
>   $$
>   \begin{aligned}
>   \sigma\eta_0&=-kB_1\\
>   &=kB_2
>   \end{aligned}.
>   $$
> - *Dynamic condition*: pressure is continuous; from the linearised Bernoulli law $P=-\rho(\partial_t\varphi+g\eta)$ at $z=0$,
>
>   $$
>   \rho_1(\sigma B_1+g\eta_0)=\rho_2(\sigma B_2+g\eta_0).
>   $$
> - Substituting $B_1=-\sigma\eta_0/k$, $B_2=\sigma\eta_0/k$:
>
>
> $$
> \sigma^2=A g k,\qquad A=\frac{\rho_1-\rho_2}{\rho_1+\rho_2}  (\text{Atwood number}).
> $$
>
>
> - If $\rho_1>\rho_2$ (heavy over light) $\sigma$ is real and positive: exponential growth with rate $\sqrt{Agk}$, fastest at the *shortest* wavelengths (viscosity and surface tension cut this off in reality).
> - If $\rho_1<\rho_2$, $\sigma$ is imaginary: interfacial gravity waves. For a salt layer under sediment or a dense lithospheric root above mantle the same physics governs sinking (salt domes, slide 13).


![[pre_038.jpg|460]] ![[pre_039.jpg|460]]


> [!example] 🖼 Reading the diagram: Slides 38–39: Rayleigh–Taylor images
> - Slide 38 shows a still from a laboratory video of green fluid structures growing from a boundary layer while the growth “decelerates due to the effect of the stable stratification”: the ambient is stable, so as the plumes rise they do work against buoyancy and slow down.
> - Slide 39 (left) shows four snapshots of a numerical Rayleigh–Taylor simulation (yellow = heavy fluid below? blue = fluid above): a sinusoidal perturbation of the interface grows into a downgoing finger of one fluid and rising bubbles of the other, whose heads roll up into mushroom shapes (secondary Kelvin–Helmholtz instability) until the region mixes.
> - Slide 39 (right) is a glass of water with a layer of dyed fluid: the coloured layer breaks into finger-like drips.
> - In all cases the initial exponential growth $\mathrm{e}^{\sigma t}$ is followed by nonlinear, mixing behaviour.


### Stress in a solid at rest (slides 45–46)

> [!figure]- 🖼 Slides 45–46: open to see the slides this section explains
> ![[pre_045.jpg|300]] ![[pre_046.jpg|300]]


> [!key] 🛠 Tool: Stress and traction; equilibrium of a 2-D element
> - Inside a material, the force per unit area exerted across an imaginary surface is the *traction*. Cutting a small square element with edges $\mathrm{d} x,\mathrm{d} y$ (unit depth $\mathrm{d} z$) produces four faces.
> - Let $\sigma_{xx}$ denote the traction component normal to a face perpendicular to $x$ (compressive positive) and $\sigma_{xy}$ the component along $x$ acting on a face perpendicular to $y$ (and $\sigma_{yx}$ the component along $y$ on a face perpendicular to $x$).
> - These four numbers $\sigma_{xx},\sigma_{xy},\sigma_{yx},\sigma_{yy}$ (the *stress tensor*) determine the traction on any face.


![[ls_fig06.png]]
*Figure LS02.5. Slides 45–46: forces on a solid element at rest with compressive-positive stress. Normal stresses (blue) push into the element; shear tractions (red) act along faces; weight (green) acts along $-y$.*


> [!derivation] Derivation · 🟢 In the slides: Slides 45–46: Stokes' (equilibrium) equations for a solid at rest
> - *Along $x$* (panel a).
> - The left face at $x$ is pushed in $+x$ by $\sigma_{xx}(x) \mathrm{d} y \mathrm{d} z$, the right face in $-x$ by $\sigma_{xx}(x+\mathrm{d} x) \mathrm{d} y \mathrm{d} z$; the bottom face is dragged in $+x$ by $\sigma_{xy}(y)\mathrm{d} x \mathrm{d} z$ and the top face in $-x$ by $\sigma_{xy}(y+\mathrm{d} y)\mathrm{d} x \mathrm{d} z$.
> - Sum $=0$ (the slide's equation):
>
>
> $$
> \sigma_{xy}(y)\mathrm{d} x\mathrm{d} z-\sigma_{xy}(y+\mathrm{d} y)\mathrm{d} x\mathrm{d} z+\sigma_{xx}(x)\mathrm{d} y\mathrm{d} z-\sigma_{xx}(x+\mathrm{d} x)\mathrm{d} y\mathrm{d} z=0 .
> $$
>
>
> Divide by $\mathrm{d} x \mathrm{d} y \mathrm{d} z$ and use Taylor ($f(y+\mathrm{d} y)-f(y)=\partial_yf \mathrm{d} y$):
>
>
> $$
> -\partial_y\sigma_{xy}-\partial_x\sigma_{xx}=0 . \tag{8}
> $$
>
>
> *Along $y$* (panel b), including the weight $-\rho g \mathrm{d} x\mathrm{d} y\mathrm{d} z$:
>
>
> $$
> -\partial_x\sigma_{xy}-\partial_y\sigma_{yy}-\rho g=0 . \tag{9}
> $$
>
>
> These are the slide's two equations. Check: for a fluid at rest,
>
> $$
> \begin{aligned}
> \sigma_{xx}&=\sigma_{yy}\\
> &=P
> \end{aligned},
> $$
>
> $\sigma_{xy}=0$, and (9) becomes (7) (with $y$ vertical) — hydrostatics is the special case.


> [!example] ❓ Question on the slides: Slide 46: solid at rest with zero net *torque*?
> - Take moments about the centre of the element.
> - The vertical shear tractions on the two $x$-faces (each of size $\sigma_{yx}\mathrm{d} y\mathrm{d} z$, lever arm $\mathrm{d} x/2$, both turning the element the same way) give a moment $\sigma_{yx} \mathrm{d} x \mathrm{d} y \mathrm{d} z$ in one sense; the horizontal shear tractions on the two $y$-faces give $\sigma_{xy} \mathrm{d} x \mathrm{d} y \mathrm{d} z$ in the opposite sense.
> - The normal tractions and the weight act through (or symmetrically about) the centre and give no moment to leading order; the rotational inertia of the element is of size $\mathrm{d} V (\mathrm{d} x^2+\mathrm{d} y^2)$, negligible compared with $\mathrm{d} V$ as the element shrinks.
> - Hence $\sigma_{xy}=\sigma_{yx}$: **the stress tensor is symmetric**, which is why the slide can use a single shear stress $\sigma_{xy}$ throughout.


> [!derivation] Derivation · 🔵 Extra (not derived in the slides): The “one missing equation”: statical indeterminacy and the Airy stress function
> **1.** The slide notes: “one missing equation! Add a compatibility condition”.
>
> - Count: three unknown fields $\sigma_{xx},\sigma_{xy},\sigma_{yy}$ but only two equations ((8)–(9)). Force balance alone cannot determine stress: many stress fields balance the same loads.
> - Extra information about *how the material deforms* must be added.
> - A neat way to see the structure: define a scalar $\Phi(x,y)$ (Airy stress function) with $\sigma_{xx}=\partial_y^2\Phi$,
>
>   $$
>   \sigma_{xy}=-\partial_x\partial_y\Phi,
>   $$
>
>   $\sigma_{yy}=\partial_x^2\Phi-\rho gy$.
> - Direct substitution shows both (8) and (9) are satisfied identically ($\partial_x\partial_y^2\Phi-\partial_x\partial_y^2\Phi=0$ and $\rho g-\rho g=0$).
> - Equilibrium therefore fixes nothing about $\Phi$.
>
> **2.** The missing condition is that the strains derived from the stresses (through Hooke's law for an elastic solid) come from a single-valued displacement field — the *compatibility condition*, which for plane strain reads $\nabla^4\Phi=\partial_x^4\Phi+2\partial_x^2\partial_y^2\Phi+\partial_y^4\Phi=0$ (T&S Ch. 3, 8).
>
> **3.** For a viscous fluid the missing information is Newton's law of viscosity (next section) with velocity as extra unknown.


<!-- ls-depth:LS02:2 -->
> [!derivation] Derivation · 🟡 Extra · book: Mohr's circle and Coulomb failure in full (used in [[LS06 Maximum Topography]], [[LS09 Faults and Earthquakes]], [[LS13 Landslides]])
> **Normal and shear stress on an inclined plane.** Let $\sigma_1\ge\sigma_3$ be the principal stresses (compression positive) in a plane and consider a plane whose *normal* makes angle $\theta$ with the $\sigma_1$ axis.
>
> Balance forces on a small wedge (area of the plane $A$; the faces perpendicular to the axes have areas $A\cos\theta$ and $A\sin\theta$):
> $$\sigma_n=\sigma_1\cos^2\theta+\sigma_3\sin^2\theta=\tfrac12(\sigma_1+\sigma_3)+\tfrac12(\sigma_1-\sigma_3)\cos2\theta,\qquad\tau=\tfrac12(\sigma_1-\sigma_3)\sin2\theta.$$
> Eliminating $\theta$:
>
> $$
> (\sigma_n-\tfrac12(\sigma_1+\sigma_3))^2+\tau^2=\big(\tfrac12(\sigma_1-\sigma_3)\big)^2:
> $$
>
> all possible $(\sigma_n,\tau)$ lie on a **circle** (Mohr) of centre $\tfrac12(\sigma_1+\sigma_3)$ and radius $\tfrac12(\sigma_1-\sigma_3)$, with the plane at angle $\theta$ represented by the point at angle $2\theta$.
> **Coulomb criterion.** A plane slips when $\tau=c+\mu_s\sigma_n'$ with $\sigma_n'=\sigma_n-p$ the **effective** normal stress (pore-fluid pressure $p$ carries part of the load), cohesion $c$ and friction coefficient $\mu_s=\tan\varphi$.
>
> As $\sigma_1-\sigma_3$ grows the circle expands until it touches this straight line.
>
> The radius to the contact point is perpendicular to the line, so $2\theta=90^\circ+\varphi$: **the failure plane makes angle $45^\circ-\varphi/2$ with $\sigma_1$** (for $\mu_s=0.6$: $\varphi=31.0^\circ$, plane at $29.5^\circ\approx30^\circ$ to $\sigma_1$, the observed dip of thrust and normal faults). With $c=0$ the tangency condition gives
> $$\frac{\sigma_1'}{\sigma_3'}=\frac{1+\sin\varphi}{1-\sin\varphi}=\big(\sqrt{1+\mu_s^2}+\mu_s\big)^2=3.12\quad(\mu_s=0.6).$$
> **Numbers at 5 km depth** (`scripts/ls_depth_numbers.py`): $\sigma_v=\rho gz=132$ MPa; hydrostatic pore pressure $p=49$ MPa, so $\sigma_v'=83$ MPa.
>
> *Thrust* faulting needs the horizontal effective stress $3.12\times83=260$ MPa, i.e. $\sigma_H-\sigma_v=177$ MPa of horizontal squeezing; *normal* faulting needs only $\sigma_h'=83/3.12=27$ MPa, i.e. $\sigma_v-\sigma_h=57$ MPa of horizontal pulling.
>
> **Squeezing the crust needs about three times the force of pulling it apart**, which is why compressional mountain belts need strong boundary forces and why rifts open "easily" ([[LS06 Maximum Topography]] uses this for the upper bound on relief; [[LS09 Faults and Earthquakes]] for Anderson's three fault types).
> *Intuition:* friction grows with the clamping stress; in thrust faulting gravity *adds* to the clamp (the vertical stress is the smallest, $\sigma_3$), in normal faulting gravity does the pushing ($\sigma_v=\sigma_1$) and the horizontal clamp is the small one.


## Viscous flow (slides 47–49)

> [!figure]- 🖼 Slides 47–49: open to see the slides this section explains
> ![[pre_047.jpg|300]] ![[pre_048.jpg|300]] ![[pre_049.jpg|300]]


> [!definition] Definition: Newtonian viscosity
> - Shear a fluid layer between a fixed plate and a plate moving at speed $V$, gap $H$. The velocity varies linearly, $v_x=Vy/H$.
> - A fluid is *Newtonian* if the shear stress needed is proportional to the velocity gradient: $\tau=\mu \mathrm{d} v_x/\mathrm{d} y$, the constant $\mu$ being the *dynamic viscosity* (Pa s).
> - Other viscosities ($\eta$ in some books) are the same $\mu$. In the slides' sign convention (compression positive), $\sigma_{xy}=-\mu \partial_yv_x$.


| Material | $\mu$ (Pa s) | Material | $\mu$ (Pa s) |
|---|---|---|---|
| water | $10^{-3}$ | pitch (slide 59) | $\sim10^{8}$ |
| honey | $\sim10$ | glacier ice (effective, §14.4) | $\sim10^{13}$–$10^{14}$ |
| basalt lava | $10^{2}$–$10^{5}$ | Earth's upper mantle | $\sim10^{20}$–$10^{21}$ |
| mud/debris flow | $10^{1}$–$10^{3}$ | lower mantle | $\sim10^{21}$–$10^{23}$ |

*Viscosities spanning 26 orders of magnitude. The mantle is a fluid on geological time scales (Chapter 7).*


![[ls_fig07.png]]
*Figure LS02.6. Slides 47–49: steady flow of a viscous layer on an infinite slab inclined at $\theta$. Velocity is zero at the bed (no slip), maximal at the free surface, where the shear traction vanishes.*


> [!derivation] Derivation · 🟢 In the slides: Slides 47–49: exact solution for steady Newtonian flow down a slope
> - Axes: $x$ down-slope, $y$ normal to the bed; the layer has thickness $H$ and nothing varies with $x$ (“infinite slab”).
> - Gravity has components $+g\sin\theta$ along $x$ and $-g\cos\theta$ along $y$. Equilibrium of an element (with weight components, (8)–(9) and $\partial_x=0$):
>
>
> $$
> \begin{aligned}
> -\partial_y\sigma_{xy}+\rho g\sin\theta&=0,\\
> -\partial_y\sigma_{yy}-\rho g\cos\theta&=0.
> \end{aligned} \tag{10}
> $$
>
>
> (The slide divides by $\rho$.) Constitutive law with $v_y=0$: $\sigma_{xy}=-\mu \partial_yv_x$. Substituting into (10):
>
>
> $$
> \mu \partial_y^2v_x+\rho g\sin\theta=0\quad\Longrightarrow\quad v_x=-\frac{\rho g\sin\theta}{2\mu}y^2+c_1y+c_0 .
> $$
>
>
> *Boundary conditions*: no slip at the bed,
>
> $$
> v_x(0)=0\Rightarrow c_0=0;
> $$
>
> at the free surface the shear traction of the air is zero,
>
> $$
> \sigma_{xy}(H)=0\Rightarrow\partial_yv_x(H)=0\Rightarrow c_1=\rho g\sin\theta H/\mu.
> $$
>
> Hence
>
>
> $$
> \boxed{\,v_x(y)=\frac{\rho g\sin\theta}{\mu}\Big(Hy-\frac{y^2}{2}\Big)\,}\qquad U_s=v_x(H)=\frac{\rho g\sin\theta\,H^2}{2\mu},\quad q=\int_0^Hv_x\,\mathrm{d} y=\frac{\rho g\sin\theta\,H^3}{3\mu}. \tag{11}
> $$
>
>
> The shear stress $-\sigma_{xy}=\rho g\sin\theta (H-y)$ increases linearly to the bed value $\tau_b=\rho g H\sin\theta$ — simply the down-slope weight of the overlying column per unit area, as it must be.
>
> The normal stress from (10) with $\sigma_{yy}(H)=0$ is $\sigma_{yy}=\rho g\cos\theta (H-y)$ (the lithostatic pressure with $g\to g\cos\theta$).
>
>
> *Slide 48's scaling argument.* The viscous shear stress is $\sim\mu v/H$ and its gradient (force per volume) $\sim(\mu v/H)/H$; setting this equal to the gravitational driving $\rho g\sin\theta$ gives $v\sim\rho g\sin\theta H^2/\mu$, agreeing with (11) up to the factor $\tfrac12$. *Sign remark*: the slide prints $-\mu\partial_y^2v_x+g\sin\theta=0$ and $v_x\propto(y^2/2-Hy)$, which describes flow *up* the slope for the axes drawn; the sign in front of $\mu\partial_y^2v_x$ must be $+$ once $\sigma_{xy}=-\mu\partial_yv_x$, as above; slide 144 gives the correct positive form.


> [!example] 🧮 Worked example: A Newtonian “glacier”
> Ice with $\mu=10^{13}$ Pa s, $H=100$ m, $\theta=3^\circ$ ($\sin\theta=0.0523$), $\rho=917$: $U_s=917\cdot9.8\cdot0.0523\cdot10^4/(2\cdot10^{13})=2.3\times10^{-7} \mathrm{m s^{-1}}\approx7 \mathrm{m yr^{-1}}$: the right order of magnitude for a temperate glacier.
>
> Chapter 14 shows the real, nonlinear rheology changes the $H$-dependence.


> [!intuition] Why inertia can be dropped
> - The ratio of inertial to viscous forces is the Reynolds number $\mathrm{Re}=\rho UL/\mu$. For the slab above $\mathrm{Re}\sim917\cdot10^{-7}\cdot100/10^{13}\sim10^{-15}$; for mantle flow $\mathrm{Re}\sim10^{-20}$.
> - Acceleration terms $\rho \mathrm{d}\vect v/\mathrm{d} t$ are then utterly negligible, which is why the force balance of slides 45–49 has no acceleration: the flow is always in instantaneous equilibrium with its driving forces (Stokes flow).

<!-- ls-depth:LS02:3 -->
> [!derivation] Derivation · 🟡 Extra · book: the same rock is elastic fast and viscous slow (Maxwell model, Deborah number)
> **Model.** Put a spring (shear modulus $G$) in series with a dashpot (viscosity $\eta$). Strains add, stress is the same: $\dot\varepsilon=\dot\sigma/G+\sigma/\eta$ (shear).
>
> T&S introduce this "Maxwell viscoelastic" rheology in their rheology chapter (T&S, Bookos copy, PDF p.624: the response to a suddenly imposed strain $\varepsilon_0$).
> **Relaxation.** At fixed strain ($\dot\varepsilon=0$):
>
> $$
> \dot\sigma=-(G/\eta)\sigma,
> $$
>
> so $\sigma=\sigma_0e^{-t/\tau_M}$ with the **Maxwell time** $\tau_M=\eta/G$. **Loading at time scale $T$:** if $T\ll\tau_M$ the spring responds and the material is *elastic*; if $T\gg\tau_M$ the dashpot flows and it is *viscous*. The ratio $De=\tau_M/T$ is the Deborah number ("the mountains flowed before the Lord").
> | Material | $\eta$ (Pa s), $G$ (Pa) | $\tau_M$ | Consequence |
> |---|---|---|---|
> | mantle | $10^{21}$, $7\times10^{10}$ | **453 yr** | elastic for seismic waves ($De\sim7\times10^{9}$), viscous for ice-age rebound ($De=0.04$) and orogeny ($4\times10^{-5}$): [[LS07 Isostasy]], [[LS15 Glacial Deposits Rebound and Sea Level]] |
> | asthenosphere | $10^{19}$, $7\times10^{10}$ | 4.5 yr | the layer that relaxes after an earthquake within years |
> | lower crust | $10^{20}$, $4\times10^{10}$ | 79 yr | decade-scale post-seismic flow |
> | glacier ice | $10^{13}$, $3.5\times10^{9}$ | **48 min** | elastic only for sound waves and tidal flexing; viscous for glacier flow ([[LS14 Glaciers Mass Balance and Ice Flow]]) |
> **Consequence for landscapes.** The *crust and lithosphere* behave elastically on the time scale of the earthquake cycle and of flexure ([[LS10 Folds Flexure and Mountain Building]]), but the *mantle beneath* is a viscous fluid for isostatic adjustment: **one Earth, two behaviours, switched by the loading time**, exactly the timescale logic of [[LS01 Landscapes as Physical Systems]].

![[fig_ls02_maxwell.png]]
*Figure LS02.7. Each bar is the range of loading times over which the material flows viscously; it is elastic to the left of its dot. Vertical dashed lines are typical loading times.*


## Further slides explained one by one
<span class="scope-taught">taught</span> *the slides of this chapter's range that carry no derivation of their own; each image is followed by what it shows*

![[pre_037.jpg|520]]

> [!example] 🖼 Reading the diagram: Slide 37: Hydrostatic force balance (steady case)
> A small rectangular element of fluid (orange) between heights $z$ and $z+dz$ with the pressure $P(z)$ pushing up on its bottom face, $P(z+dz)$ pushing down on its top face and gravity $g$ acting down.
>
> With zero net force (fluid at rest) $P(z)-P(z+dz)-\rho g\,dz=0$, i.e. $dP/dz=-\rho g$, the hydrostatic equation derived in this chapter and used throughout (isostasy, lithostatic pressure).


<!-- ls-depth:LS02:4 -->
> [!question] Check yourself (answers below)
> 1. A pendulum's period $T$ could depend on its length $\ell$, mass $m$ and $g$. Use Buckingham Π to find $T\propto\sqrt{\ell/g}$ and show $m$ drops out.
> 2. Why can the Stokes drag not contain the fluid density at low $Re$? What changes at high $Re$?
> 3. The mantle has $\tau_M\approx450$ yr. Why does the lithosphere still behave elastically during a 10-kyr ice age?
> 4. Using the Coulomb numbers above, by what factor does raising the pore pressure ratio ($p/\sigma_v$ from 0.37 to 0.9) reduce the stress needed for thrust failure?
> 5. Compute $Re$ for a 50 m-thick basalt flow moving at 0.5 m/s with $\eta=10^3$ Pa s, $\rho=2700$.
> *Answers.* (1) $[T]=\mathrm T$, $\ell$: L, $g$: $\mathrm{L\,T^{-2}}$, $m$: M; M appears in only one variable, so it cannot enter any dimensionless group: $T\sqrt{g/\ell}=\text{const}$. (2) Low $Re$: inertia negligible, only $\mu,a,U$ remain; at high $Re$ the pressure drag $\propto\rho U^2a^2$ takes over ($C_d\approx0.4$, A&A PDF p. 332). (3) The *lithosphere* is cold and stiff, its effective viscosity is $\gtrsim10^{23}$ Pa s, so its Maxwell time is $\gg10^4$ yr; only the hot mantle below flows. (4) Effective vertical stress $\sigma_v'=(1-0.9)\sigma_v=13$ MPa instead of $83$: the horizontal stress needed falls from $260$ to $41$ MPa, a factor $\sim6$: high pore pressure makes faults slip (and triggers landslides). (5) $Re=2700\times0.5\times50/10^3=68$: laminar, but not "creeping" ($Re>1$).

> [!connection] Where this toolkit turns up in other subjects
> - **Buckingham Π, scaling and the diffusion length $\sqrt{Dt}$:** [[Thermodynamics and Statistical Mechanics - Course Map]] (heat conduction), [[Waves - Course Map]]; the same dimension-counting argument gives the Bohr radius and the oscillator length in [[Quantum Mechanics - Course Map]] (e.g. [[QM05 The Harmonic Oscillator]]).
> - **Mohr's circle** is the geometry of diagonalising a symmetric $2\times2$ matrix by a rotation: the same eigenvalue problem as the principal axes of an inertia tensor and, for Hermitian operators, the eigenvalues of [[QM03 States Operators and Measurement]]; a rotation of the axes by $\theta$ moves the point on the circle by $2\theta$ because the traceless part of a symmetric $2\times2$ tensor picks up the phase $e^{\pm2i\theta}$ (it is a *rank-2* object, one of the representations of the rotation group in [[GT10 Symmetry Representations and Characters]]).
> - **Maxwell time / Deborah number** reappear in [[Climate - Course Map]] as the relaxation time of ocean heat uptake and in [[LS15 Glacial Deposits Rebound and Sea Level]] as the rebound time.


<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Mohr's circle and Coulomb failure: why faults dip at about 60°
> Principal stresses σ₁ > σ₃ define a circle of all possible (normal stress, shear stress) pairs on planes through a point.
>
> ![[ls_mohr.png|720]]
>
> **Try:** C = 0.3, f = 0.6 and σ₃ = 1: increase σ₁ until the circle touches the line; the failure plane is 29.5° from σ₁ (φ = 31°). Increase the pore pressure and the circle slides left into failure without changing σ₁ − σ₃: the mechanism of injection-induced earthquakes. C = 0: σ₁/σ₃ at failure = 3.1.
>
> [▶ Open the tool in your browser](../Assets/interactive/ls_mohr.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/ls_mohr.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: Will the slope fail? The infinite-slope factor of safety
> A slab of soil of thickness h on a slope θ is held by friction (angle φ), cohesion C and the effective normal stress, and driven by the downslope weight component: FS = [C + (ρ g h cos²θ − P_w) tan φ] / (ρ g h sin θ cos θ), failure when FS ≤ 1.
>
> ![[ls_slope_stability.png|720]]
>
> **Try:** ρ = 2000, φ = 30°, C = 0, water table at the surface (wetness 1): θ_c = 16.1° versus 30° when dry (the monsoon-landslide mechanism). With ρ = 1800, φ = 30°, C = 5 kPa, dry: z_c = 3.4 m at 35°, 1.8 m at 40°, 1.3 m at 45°.
>
> [▶ Open the tool in your browser](../Assets/interactive/ls_slope_stability.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/ls_slope_stability.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter
> [!connection] How LS02 connects
> **Previous:** [[LS01 Landscapes as Physical Systems]] · **Next:** [[LS03 Digital Elevation Models and Terrain Analysis]].
> **Other subjects:** [[Climate - Course Map]] (weathering and the carbon cycle, glaciation, orographic rainfall), [[Thermodynamics and Statistical Mechanics - Course Map]] (heat conduction and diffusion), [[Evolution of Earth and Life - Course Map]] (plate tectonics and landscapes through geological time), [[Waves - Course Map]] (diffusion and wave equations).

> [!connection] Fourier and Laplace view
> The Maxwell model solved by Laplace transform (stress relaxation and creep): [[Fourier and Laplace Transforms]] §7.5b.

## Provenance
> [!provenance]- Source map for this chapter
> | Topic | Source | Scope |
> |---|---|---|
> | slide content, figures read panel by panel | [[pre_ms_landscape_26.pdf]] slides 35–38, 45–50 (images embedded from the PDF, auto-cropped, `scripts/render_slides.py`) | taught |
> | derivations, worked examples, tool boxes, TikZ figures | the AI-written derivation-level notes [[Landscapes_and_Their_Evolution_notes.pdf]] (EC2123 notes; LaTeX source in `landscape-notes-tex-source.tar.gz`), converted with `scripts/tex2vault_ls.py`; cross-checked against Anderson and Anderson and Turcotte and Schubert as cited there | secondary + extra/book |
>
> **Notes.** (1) The text of this chapter is the AI-written reference notes' text, converted to the vault's callout style and equation numbering (chapter-local, so some cross-references read as "(label)"). (2) The slide images were checked against the notes' slide numbers for a sample of slides (e.g. 1–12, 109–120 match). Figure descriptions are the notes', and should be compared with the images beside them. (3) The `[!verify]` items of the notes' last front-matter section ("Two places where the slides need care") are in [[Landscapes Notation and Glossary]].

<!-- ls-depth:LS02:5 -->
> [!provenance]- Depth-layer sources (added 2026-10-28)
> | Topic | Source | Priority |
> |---|---|---|
> | Stokes drag by dimensions; Reynolds number and drag coefficient; channel turbulence threshold | T&S (Bookos copy) PDF p.489 (Problem 6.22; $Re$ formula 6.227); A&A PDF pp.265, 332, 400 (found by text search; the surrounding page was read only where quoted) | b · primary books |
> | Fourier's law, scaling for half-space cooling | T&S PDF pp.253 and 323 (found by search) | b · primary book |
> | Maxwell viscoelastic rheology | T&S PDF p.624 (found by search; exercise text) | b · primary book |
> | Buckingham Π proof idea, Mohr circle derivation, Coulomb numbers, Deborah table, Reynolds table | my own derivations; `scripts/ls_depth_numbers.py` (`LS02`), `scripts/fig_ls_depth.py` | extra · beyond |
> | Viscosity and modulus values ($\eta_{mantle}=10^{21}$, $\eta_{ice}=10^{13}$, $G$) | standard order-of-magnitude values, not read from a page; `[verify]` against T&S Table 6.? | not checked |
