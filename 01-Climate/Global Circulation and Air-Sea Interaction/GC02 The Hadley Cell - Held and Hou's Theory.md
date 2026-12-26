---
title: GC02 The Hadley Cell - Held and Hou's Theory
aliases: [GC02, Held-Hou chapter, Nearly inviscid Hadley cell, Axisymmetric Hadley theory]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC02
part: A
by: [paper, lecture-notes, own-notes]
status: draft
prereq: ["[[GC01 Energy In, Energy Moved, Energy Out]]", "[[CL11 Mean Meridional Circulation and Angular Momentum]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/lecture-notes, src/own-notes, status/draft]
---
# GC02 · The Hadley Cell: Held and Hou's Theory

◀ [[GC01 Energy In, Energy Moved, Energy Out]] · [[Global Circulation - Course Map|Course Map]] · [[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]] ▶

> [!key] After this chapter you can
> - prove **Hide's theorem** and use it to show that a planet heated unevenly *cannot* sit in radiative equilibrium near its equator, so a circulation must exist,
> - derive the **width** of the Hadley cell, $\varphi_H=\sqrt{\tfrac53R}$, by the equal-area argument, and evaluate it for the Earth,
> - derive its **strength**, and the latitude $\sqrt{3/7}\,\varphi_H$ where trade winds give way to westerlies,
> - say which predictions agree with observations (the width) and which fail badly (the strength, the jet), and why failure is informative.

[[CL11 Mean Meridional Circulation and Angular Momentum|CL11]] used angular momentum to show that one cell cannot reach the pole, because the wind would have to become absurd. That argument says the cell must *stop*. It does not say *where*. In 1980 Isaac Held and Arthur Hou found a way to answer that with nothing but conservation laws. This chapter follows their paper (§§2, 4) with every step written out.

## 1. The setting
Imagine an atmosphere with all weather removed: everything is the same at every longitude. It is heated by relaxing its potential temperature towards a prescribed **radiative-equilibrium** value $\Theta_E$ on a time $\tau$,
$$\frac{\mathrm D\Theta}{\mathrm Dt}=\frac{\Theta_E-\Theta}{\tau}+\text{(weak vertical diffusion)} ,$$
where the vertical average of the target falls from equator to pole as
$$\frac{\bar\Theta_E(\varphi)}{\Theta_0}=\frac{\bar\Theta_E(0)}{\Theta_0}-\Delta_H\sin^2\varphi .\tag{GC2.1}$$
$\Delta_H$ is the fractional equator-to-pole contrast that the Sun would impose if air did not move. Schneider (2006) uses 80 K out of 295 K, $\Delta_H=0.27$. The fluid lies between the ground, where friction acts on the wind, and a lid at height $H$.

> [!pitfall] $\Theta_E$ is not the observed temperature
> It is the temperature *without* any motion. The observed contrast is much smaller, precisely because of the motion we are trying to explain. Using the observed gradient as input is circular.

## 2. Why the air has to move at all
### 2.1 The easy solution
Is there a solution with no overturning? Set $v=w=0$. Then $\Theta=\Theta_E$ everywhere, and the zonal wind must balance the temperature gradient. This looks perfectly good, and for a fluid with *exactly* zero friction it is.

> [!derivation] The wind of radiative equilibrium
> **1. Gradient-wind balance.** The northward force balance on a zonal wind $u$ on the sphere is $fu+\dfrac{u^2\tan\varphi}{a}=-\dfrac1a\dfrac{\partial\Phi}{\partial\varphi}$: Coriolis and curvature against the pressure gradient.
> **2. Take the difference between lid and ground.** Friction holds $u(0)\approx0$. Hydrostatic balance for a Boussinesq fluid, $\partial_z\Phi=g\Theta/\Theta_0$, integrates to $\Phi(H)-\Phi(0)=gH\bar\Theta/\Theta_0$. So
> $$2\Omega\sin\varphi\,u+\frac{u^2\tan\varphi}{a}=-\frac{gH}{a\Theta_0}\frac{\partial\bar\Theta}{\partial\varphi}.\tag{GC2.2}$$
> **3. Insert (GC2.1):** $-\partial_\varphi\bar\Theta_E/\Theta_0=2\Delta_H\sin\varphi\cos\varphi$. Divide by $\sin\varphi$ and write $u=\Omega a\,\nu\cos\varphi$:
> $$2\nu+\nu^2=2R,\qquad R\equiv\frac{gH\Delta_H}{\Omega^2a^2}.$$
> **4. Solve:** $\nu=\sqrt{1+2R}-1$, so $u_E=\Omega a\cos\varphi\,(\sqrt{1+2R}-1)$ (Held & Hou eq. 5 at $z=H$).

$R$ is a **[[Thermal Rossby Number|thermal Rossby number]]**: the ratio of the wind that the heating asks for to the speed of the spinning ground. With $H=15$ km, $\Omega a=465$ m s⁻¹ and $\Delta_H=0.27$, $R=0.185$ and $u_E=79$ m s⁻¹ **at the equator**.

### 2.2 Why the easy solution is impossible
A westerly of 79 m s⁻¹ at the equator means air there has more angular momentum than the ground beneath it, and more than any other air on the planet. Where could it have come from?

> [!theorem] Hide's theorem
> In a steady, axisymmetric circulation with down-gradient (however weak) diffusion of angular momentum $M=\Omega a^2\cos^2\varphi+ua\cos\varphi$, $M$ has no maximum in the interior. Its largest value is attained at the ground in a region of easterlies, so $M\le\Omega a^2$ everywhere, and
> $$u\le u_M\equiv\Omega a\,\frac{\sin^2\varphi}{\cos\varphi}.\tag{GC2.3}$$

> [!derivation] Proof
> **1.** Suppose $M$ had an interior maximum. Draw a closed contour of constant $M=M_c$, slightly below the maximum, around it in the latitude–height plane.
> **2. Transport by the flow across the contour** is $\oint M_c\,\rho\mathbf v\cdot\mathbf n\,\mathrm dl=M_c\oint\rho\mathbf v\cdot\mathbf n\,\mathrm dl$. We could take $M_c$ out because it is constant there. The remaining integral is the net mass flux out of a closed region, zero in a steady state.
> **3. Diffusion** carries $M$ down the gradient, i.e. *outward* everywhere on the contour. This is not zero.
> **4.** So the region steadily loses angular momentum and nothing replaces it: not steady. Contradiction.
> **5.** The maximum therefore sits on a boundary. At the free-slip lid no stress acts, so it cannot be replenished there either. It must be at the ground, and there the surface must *supply* $M$, which friction does only where the wind is easterly, $u<0$. With $u<0$, $M<\Omega a^2\cos^2\varphi\le\Omega a^2$.
> **6.** Put $M\le\Omega a^2$ into the definition: $ua\cos\varphi\le\Omega a^2(1-\cos^2\varphi)$, which is (GC2.3). ∎

> [!intuition] You cannot be richer than the richest lender
> Angular momentum enters the air only by contact with the ground. The best lender is the equator, the point farthest from the axis, and it lends $\Omega a^2$ at most. Mixing averages fortunes; it never creates one bigger than the largest. So no air anywhere can hold more than $\Omega a^2$.

At the equator $u_M=0$, but $u_E=79$ m s⁻¹. **Radiative equilibrium is forbidden there**, no matter how small the viscosity is. The zero-viscosity solution is not the limit of the small-viscosity solutions. That is why Held and Hou speak of a *nearly* inviscid atmosphere.

How far does the prohibition extend? As long as $u_E>u_M$. For small angles $u_E\approx\Omega aR$ and $u_M\approx\Omega a\varphi^2$, so a circulation is **unavoidable** at least out to
$$\varphi_M=\sqrt R\approx25^\circ .$$

> [!key] The logic of the Hadley cell
> It is not merely that "warm air rises". An uneven Sun near the equator would demand upper winds that angular momentum forbids. The air must overturn to **flatten the temperature** until the winds it demands are allowed.

## 3. How wide is it?
### 3.1 Inside the cell
Since the air must move, take the opposite extreme to §2.1. In the upper branch friction is negligible, so air rising at the equator with $u=0$ keeps $M=\Omega a^2$ as it drifts poleward, and $u=u_M$ exactly. We know the wind; (GC2.2) then gives the *temperature*.

> [!derivation] Temperature in the cell
> **1.** Put $u=u_M$ into the left side of (GC2.2):
> $$2\Omega\sin\varphi\cdot\Omega a\frac{\sin^2\varphi}{\cos\varphi}+\frac{\tan\varphi}{a}\,\Omega^2a^2\frac{\sin^4\varphi}{\cos^2\varphi}
> =\Omega^2a\Big(\frac{2\sin^3\varphi}{\cos\varphi}+\frac{\sin^5\varphi}{\cos^3\varphi}\Big).$$
> **2.** Recognise a derivative. With $G=\sin^4\varphi/\cos^2\varphi$,
> $$G'=\frac{4\sin^3\varphi\cos\varphi}{\cos^2\varphi}+\frac{2\sin^5\varphi}{\cos^3\varphi}=2\Big(\frac{2\sin^3\varphi}{\cos\varphi}+\frac{\sin^5\varphi}{\cos^3\varphi}\Big).$$
> So the left side is $\tfrac12\Omega^2a\,G'$.
> **3.** Integrate $\tfrac12\Omega^2aG'=-\dfrac{gH}{a\Theta_0}\partial_\varphi\bar\Theta$ from the equator, where $G=0$:
> $$\boxed{\frac{\bar\Theta(0)-\bar\Theta(\varphi)}{\Theta_0}=\frac{\Omega^2a^2}{2gH}\,\frac{\sin^4\varphi}{\cos^2\varphi}}\tag{GC2.4}$$

This is Held and Hou's eq. (12). For small angles it grows as $\varphi^4$, while $\Theta_E$ falls as $\varphi^2$. Numbers for the Earth: at 10° the cell permits a drop of **0.2 K** where radiation wants 2.4 K; at 20°, 3.4 K against 9.4 K. **The tropics are flat in temperature because fast rotation makes even slight gradients demand large winds.**

### 3.2 The two conditions
Two unknowns remain: how warm the equator is, $\bar\Theta(0)$, and where the cell ends, $\varphi_H$. Beyond $\varphi_H$ nothing moves and $\bar\Theta=\bar\Theta_E$ (allowed, since there $u_E<u_M$). Two conditions fix them.

1. **Continuity.** Temperature cannot jump at $\varphi_H$: the pressure would jump and the wind would be infinite. So $\bar\Theta(\varphi_H)=\bar\Theta_E(\varphi_H)$.
2. **The cell pays for itself.** No heat leaves the cell at its edge, where $v=0$. In a steady state the total heating inside must vanish: $\int_0^{\varphi_H}(\bar\Theta_E-\bar\Theta)\cos\varphi\,\mathrm d\varphi=0$.

On a graph the second condition says that the area where the cell is *cooler* than equilibrium (heated) equals the area where it is *warmer* (cooled): an **equal-area rule**.

![[fig_gc02_held_hou.png|900]]
*Figure GC2.1. Exact spherical solution for $\Delta_H=80/295$, $H=15$ km. (a) The two shaded lobes have equal area (weighted by $\cos\varphi$). (b) The upper wind follows $u_M$ to the edge, 28.8°, then drops to the radiative-equilibrium wind. (c) The surface wind from §5, scaled by the strongest easterly. Script `fig_gc02.py`.*

> [!derivation] Solving for the width (small angles)
> Write $A=\dfrac{\Omega^2a^2}{2gH}$, so that $A=\dfrac{\Delta_H}{2R}$. Let $\delta=[\bar\Theta_E(0)-\bar\Theta(0)]/\Theta_0$. Then
> $$\frac{\bar\Theta_E-\bar\Theta}{\Theta_0}=\delta-\Delta_H\varphi^2+A\varphi^4 .$$
> **1. Continuity:** $\delta=\Delta_H\varphi_H^2-A\varphi_H^4$.
> **2. Equal area** (integrate from 0 to $\varphi_H$, divide by $\varphi_H$): $\delta=\tfrac13\Delta_H\varphi_H^2-\tfrac15A\varphi_H^4$.
> **3. Subtract:** $0=\tfrac23\Delta_H\varphi_H^2-\tfrac45A\varphi_H^4$, hence $\varphi_H^2=\dfrac{5\Delta_H}{6A}$. Insert $A=\Delta_H/2R$:
> $$\boxed{\varphi_H=\Big(\tfrac53R\Big)^{1/2}=\Big(\frac{5gH\Delta_H}{3\,\Omega^2a^2}\Big)^{1/2}}\tag{GC2.5}$$
> **4. Back-substitute:** $A\varphi_H^2=\tfrac56\Delta_H$, so $\delta=\Delta_H\varphi_H^2(1-\tfrac56)=\tfrac16\Delta_H\varphi_H^2=\tfrac5{18}R\,\Delta_H$ (Held & Hou eq. 15).

> [!example] Worked example 1 · the Earth
> $R=\dfrac{9.81\times15000\times0.271}{(464.6)^2}=0.185$.
> - Small-angle: $\varphi_H=\sqrt{0.308}=0.555$ rad $=31.8^\circ$.
> - Exact on the sphere (solving the two conditions numerically with (GC2.4)): **28.8°**. Schneider (2006, §2.1) quotes 29° for the same parameters.
> - Equator cooler than radiative equilibrium by $\delta\Theta_0=4.1$ K (small-angle), 3.4 K (exact).
> The observed cells end near 30°. A theory with no weather, no water and no adjustable constant gets the width right.

> [!pitfall] Two different $R$'s
> Held and Hou (1980) put $\Delta_H$ inside $R$. Held's lectures (2000, eq. 41) define $R=gH/\Omega^2a^2$ *without* it and write $\varphi_H=\sqrt{\tfrac53R\Delta_H}$. Same physics. Check the definition before inserting a number.

### 3.3 What the formula says
- **Faster rotation, narrower cell**: $\varphi_H\propto1/\Omega$. Physically, a fast planet reaches the forbidden wind sooner.
- **Stronger heating contrast or a deeper troposphere, wider cell**: $\propto\sqrt{H\Delta_H}$.
- **Static stability does not appear.** It will control the strength instead.

| rotation | small-angle | sphere |
|---|---|---|
| Ω/4 | 127° (meaningless) | 64.5° |
| Ω/2 | 63.6° | 47.2° |
| Ω | 31.8° | 28.8° |
| 2Ω | 15.9° | 15.5° |
| 4Ω | 8.0° | 7.9° |

The small-angle formula fails when it matters least; for slow rotators use the sphere.

> [!connection] Other worlds
> A slowly spinning planet should have Hadley cells reaching high latitudes. Kaspi and Showman's (2015) simulations over a wide range of planets, in our library, explore exactly this dependence once eddies are allowed.

## 4. How strong is it?
In the tropics temperature hardly varies horizontally, so a rising parcel can only stay at the local temperature if its adiabatic cooling is balanced by heating. That fixes $w$.

> [!derivation] Vertical velocity and mass flux
> **1.** Let $\Delta_V\Theta_0$ be the potential-temperature difference between lid and ground. At the equator $w\,\dfrac{\Delta_V\Theta_0}{H}=\dfrac{\bar\Theta_E(0)-\bar\Theta(0)}{\tau}$, so
> $$w=\frac{H}{\tau}\,\frac{\delta}{\Delta_V}=\frac{5}{18}\,\frac{H\,R\,\Delta_H}{\tau\,\Delta_V}.$$
> **2. Mass flux.** Let $V(\varphi)$ be the poleward mass flux in the upper branch per metre of latitude circle. The heat it exports, $V\Delta_V\Theta_0$, equals the net heating between the equator and $\varphi$ (small angles):
> $$V\,\Delta_V\Theta_0=\frac{\rho_0H}{\tau}\int_0^\varphi(\bar\Theta_E-\bar\Theta)\,a\,\mathrm d\varphi'.$$
> **3. The integral.** With $y=\varphi/\varphi_H$, §3.2 gives $(\bar\Theta_E-\bar\Theta)/\Theta_0=\Delta_H\varphi_H^2\big(\tfrac16-y^2+\tfrac56y^4\big)$. Integrating,
> $$\int_0^y\Big(\tfrac16-y'^2+\tfrac56y'^4\Big)\mathrm dy'=\tfrac16y-\tfrac13y^3+\tfrac16y^5=\tfrac16\,y(1-y^2)^2 .$$
> **4.** Therefore
> $$\boxed{V=\frac{\rho_0Ha}{6\,\tau}\,\frac{\Delta_H\varphi_H^3}{\Delta_V}\;y\,(1-y^2)^2}\tag{GC2.6}$$
> It vanishes at the equator (symmetry) and at the edge, as it must, and it peaks where $(1-y^2)(1-5y^2)=0$, i.e. $y=1/\sqrt5$, with value $0.286$.

Since $\varphi_H^3\propto R^{3/2}\propto\Delta_H^{3/2}$, the strength goes as $\Delta_H^{5/2}$: the response to heating is **nonlinear**. It is also inversely proportional to $\Delta_V$: the more heat each kilogram exports, the fewer kilograms are needed, the same lever-arm argument as in [[GC01 Energy In, Energy Moved, Energy Out#5.1 Why the Hadley cell is an inefficient carrier|GC01 §5.1]].

> [!example] Worked example 2 · it is far too weak
> Schneider's numbers: $\Delta_V=70/295$, $\tau=30$ days, $\rho_0=1$ kg m⁻³.
> - $w=\dfrac{15000}{2.59\times10^6}\times\dfrac{0.0139}{0.237}=0.34$ mm s⁻¹.
> - $V_{\max}=344$ kg m⁻¹ s⁻¹; times $2\pi a$, $\Psi_{\max}=1.4\times10^{10}$ kg s⁻¹.
> Schneider's exact evaluation gives $10\times10^9$ kg s⁻¹. **The Earth's annual-mean cell is about ten times stronger.** Reducing $\Delta_V$ to $1/8$ (a crude stand-in for moisture) and taking $\Delta_H=1/3$ raises our estimate to $44\times10^9$, still short.

## 5. The wind at the ground
The theory even predicts the trade winds, by a budget argument. Friction at the ground can only return what the upper flow removed.

> [!derivation] Surface winds from the angular-momentum budget
> **1.** The upper branch carries relative zonal momentum $Vu_M$ poleward per metre of latitude circle; the lower branch carries almost none because $u\approx0$ there. (Planetary angular momentum cancels between the branches: equal masses.)
> **2.** In a steady state the convergence of this flux must be handed to the ground by a linear drag $\rho_0Cu_s$:
> $$\rho_0Cu_s=-\frac1a\frac{\mathrm d}{\mathrm d\varphi}(Vu_M).$$
> **3.** Insert $V\propto y(1-y^2)^2$, $u_M\propto y^2$:
> $$\frac{\mathrm d}{\mathrm dy}\big[y^3(1-y^2)^2\big]=3y^2(1-y^2)^2-4y^4(1-y^2)=y^2(1-y^2)(3-7y^2).$$
> **4.** So
> $$\boxed{u_s\ \propto\ -\,y^2(1-y^2)(3-7y^2)}\tag{GC2.7}$$
> **Easterlies** for $y<\sqrt{3/7}=0.65$, **westerlies** from there to the edge of the cell (Held & Hou eq. 19).

> [!intuition] Borrowing in the tropics, paying back outside
> The upper wind strengthens poleward, so each metre northward the flow must pick up more momentum. It borrows it from the ground by rubbing backwards against it: trade winds. Near the edge the mass flux dies out, the momentum piles up, sinks, and is paid back as westerlies. Over the whole cell loans equal repayments: $\int_0^1u_s\,\mathrm dy=0$, because $y^3(1-y^2)^2$ vanishes at both ends.

With $\varphi_H\approx30^\circ$ the switch is at about 20°. On the Earth it is nearer 30°. The missing ingredient is momentum carried out of the subtropics by weather systems, the subject of the next chapters.

## 6. The verdict
| Prediction | Held–Hou | Earth |
|---|---|---|
| width | 29° | ≈ 30° ✓ |
| tropical temperature | very flat | very flat ✓ |
| trades, then westerlies | yes, switch at ≈ 20° | yes, switch at ≈ 30° |
| subtropical jet (zonal mean) | > 120 m s⁻¹ at the edge | < 40 m s⁻¹ (Held 2000) ✗ |
| overturning mass flux | $10\times10^9$ kg s⁻¹ | ~ ten times more ✗ |
| beyond the edge | no motion | storms, the Ferrel cell ✗ |

> [!key] How to read a theory that is half wrong
> The width depends on *constraints* (Hide's bound, energy closure), which survive a crude model. The strength depends on *processes* (friction, seasons, moisture, eddies), which do not. When the jet is a third of the predicted speed, something must be draining angular momentum from the upper branch on its way poleward. In an axisymmetric world nothing can. So the discrepancy is itself **evidence for eddies**.

> [!pitfall] "Held–Hou gets 30° right, so the Hadley cell conserves angular momentum"
> The real cell does not: the zonal wind in it is well below $u_M$ (which is 92 m s⁻¹ at 25°, Schneider §2.1). The agreement in width is partly fortunate; other theories, based on where the flow becomes unstable, also give about 30° with a different dependence on $\Omega$ and stability ([[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]]).

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Held–Hou: how wide is a Hadley cell?
> An atmosphere without weather.
>
> **Try:** Defaults: edge at 28.8° and a jet of about 123 m/s, as in GC02. Halve the rotation and the edge moves to 47.2°; double it and it shrinks to 15.5°. Now change the stability: the width does not move, only the mass flux.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_held_hou.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_held_hou.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · What does the cell really do for the climate?
> [!derivation] The cooling of the equator and the heat it exports
> **1.** Combine (GC2.4) and (GC2.5). At the equator the cell is colder than radiative equilibrium by
> $$\frac{\bar\Theta_E(0)-\bar\Theta(0)}{\Theta_0}=\frac5{18}\,R\,\Delta_H.\tag{GC2.D1}$$
> *Proof:* temperatures join at $\varphi_H$: $\bar\Theta(0)-\bar\Theta_E(0)=\Theta_0\Delta_H\left[\frac{\varphi_H^4}{2R}-\varphi_H^2\right]$; insert $\varphi_H^2=\frac53R$: $\frac{25}{18}R-\frac{30}{18}R=-\frac5{18}R$.
> **2.** With $y=\varphi/\varphi_H$ the difference at any latitude is $\frac5{18}R\Delta_H(1-6y^2+5y^4)$. It vanishes at $y^2=1$ (edge) and $y^2=\frac15$. So the cell *cools* the zone within 45 % of its width (0–13°) and *warms* the rest (13–30°).
> **3.** The flux is the integral: $F\propto y(1-y^2)^2$, largest at $y=1/\sqrt5$, value 0.286.
> **4.** Earth's numbers ($R=0.164$, $\Delta_H=\frac13$, $\tau=20$ days, column mass 8000 kg m⁻²): equatorial cooling **4.6 K**, maximum flux **0.8 PW** at 13°.

Compare with [[GC01 Energy In, Energy Moved, Energy Out|GC01]]: 5 PW must cross 35°. The axisymmetric cell carries less than one PW in the tropics and *nothing* across 30°. A world with Held and Hou's cell alone would have tropics 4.6 K cooler and unmitigated radiative equilibrium beyond. **The cell flattens the tropics; it does not solve the energy problem of the planet.** Eddies do.

> [!intuition] Why the flux goes with the cube of the width
> $F\sim(\text{temperature difference})\times(\text{width})/\tau$, and the difference itself grows as $\varphi_H^2$. A planet rotating at half the speed has a cell twice as wide and eight times the flux.

## Going deeper II · What if the contrast were too flat?
> [!derivation] When is there no cell at all?
> Near the equator let $\bar\Theta_E(0)-\bar\Theta_E(\varphi)=\Theta_0A\,|\varphi|^n$. The angular-momentum-conserving profile falls as $\varphi^4$. Overturning is needed only if $\bar\Theta_E$ falls *faster* than that near the equator.
> - $n<4$ (e.g. $\sin^2$): however small $A$, close enough to the equator $A\varphi^n>\varphi^4\Omega^2a^2/2gH$: **always a cell**.
> - $n>4$: the wind of radiative equilibrium never exceeds $u_M$ near the equator; it can rest.
> - $n=4$: threshold for $A$.
>
> Schneider's review (2006) states this in one sentence as Hide's theorem: a Hadley circulation must exist if radiative–convective equilibrium temperatures fall faster than *quartically*.

In July the maximum of heating lies off the equator, the gradient at the equator is *not zero*: $n=1$. The condition is violated maximally and the winter cell spans the equator ([[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge|GC03]]).

## Going deeper III · Moisture, the missing ingredient
> [!derivation] How rain strengthens the cell without widening it
> 1. *Width.* (GC2.5) contains $\Delta_H$ and $H$, not $\Delta_V$. Vapour changes the depth a little: small effect.
> 2. *Strength.* (GC2.6) has $V\propto1/\Delta_V$. $\Delta_V$ stands for the energy gained per kilogram from bottom to top. In a moist atmosphere the ascending air has already given up its vapour; the *net* gain is $\Delta_M\approx10$ kJ kg⁻¹ instead of 40–50: stronger by a factor 4–5 for the same transport.
> 3. *Shape.* Latent heating is concentrated where air rises. Rising air collects in a narrow band (rain belt 5–10° wide); sinking air, which must lose heat by radiation, needs a broad area.

So with moisture the mass flux of the theory comes close to that observed in the annual mean. The rest is due to eddies and seasons.

> [!example] Worked example 3 · one year in the life of a parcel
> Upper branch: from 5° to 30°, 2,800 km at 1–2 m s⁻¹ (annual mean): about 20 days. Sinking by radiation: from 12 to 2 km at 330 m a day (GC11): **30 days**. Return with the trades at 2–3 m s⁻¹ meridionally: 12 days. Ascent in a cloud: *one hour*. A round takes about two months, half of which is spent sinking in the subtropics. That is why most of the tropics is blue sky.

## Going deeper IV · Two hundred years of getting it nearly right
Held and Hou's theory looks like the start of the subject. It is the end of a long argument, and each mistake in it is one that a careful student can still make today. The account follows Lorenz (1967).

> [!example] Hadley's error is a factor of two
> **Hadley (1735)** explained the trades correctly in outline: air drawn to the equator comes from slower-moving latitudes and lags behind the ground. But he let air keep its *velocity*. What it keeps is its *angular momentum*.
> - Keep the velocity from 30° to the equator: the ground there moves faster by $\Omega a(1-\cos30°)=62$ m s⁻¹.
> - Keep the angular momentum: $\Omega a(1-\cos^230°)=116$ m s⁻¹.
>
> For small distances the first is $\frac12\Omega a\varphi^2$ and the second $\Omega a\varphi^2$: exactly half. Hadley missed the part that is gained because the air changes its distance from the axis and has to spin up, like a skater. This part is as large as the other. In the Coriolis force it is the reason for the "2" in $2\Omega$.

Before Hadley, **Halley (1686)** had proposed that the rising air follows the Sun westward and draws the wind after it. The direction is right and the cause is wrong, but the idea is not absurd: a flame moved around under a dish of water does drive a weak mean flow (Lorenz reports an experiment by Fultz). It matters on Venus rather than on Earth.

**Three attempts to add the middle latitudes.**
- *Dove (1837)*: beyond the tropics warm and cold currents flow *side by side* instead of one above the other. For dry air this does satisfy the balances of heat and momentum. A hundred years later it became the modern view under the name of eddies. At the time it was dropped, because it was not a "cell".
- *Maury (1855)*: the currents cross at the calm belts, passing through each other. No mechanism, but a very popular picture.
- *Ferrel (1856, 1859)*: found the missing physical principle. **Pressure adjusts to the wind**, not only the wind to pressure: high pressure at 30° and low pressure at the poles are consequences of the winds. He also saw that a fluid that conserves angular momentum everywhere would leave the poles empty, since no pressure force could balance such winds. Friction or something else has to limit it. James Thomson reached a similar picture in 1857.

**Oberbeck (1888)** then solved equations: he expanded in powers of the rotation rate and got a picture with trades and westerlies. Lorenz calls the resemblance to the atmosphere accidental. The expansion converges only for a planet that turns slowly, so it is a theory for a different planet.

> [!key] The test that sorted them
> How did anyone decide between theories without upper-air data? By **balance requirements**: whatever the wind pattern is, it must carry the angular momentum from the easterlies to the westerlies, and the heat from equator to pole, in the observed amounts. A single symmetric cell in each hemisphere fails for momentum poleward of 30°. No measurement of the cell itself was needed.

> [!derivation] Jeffreys' argument of 1926, and its hole
> **1.** Westerlies at the ground in middle latitudes lose momentum to friction. Over the year the loss must be replaced from above.
> **2.** In a symmetric circulation the vertical integral of the Coriolis force vanishes, since no net mass crosses a latitude. Only the advection of momentum by the cell remains.
> **3.** Jeffreys estimated this and found it far too small: so there must be exchange by eddies: cyclones are a necessary part of the circulation, not a disturbance of it.
> **4.** *The hole:* he used winds of the size observed near the ground. In a nearly inviscid symmetric cell the upper wind is as large as $u_M$, and the product of cell and wind is no longer small. This is why Hide, Schneider, and Held & Hou could return to symmetric theory in the 1970s with a fair question: what would the atmosphere do *without* eddies?
> **5.** The answer (§6): surface westerlies that exist, but are far too weak. **Jeffreys was right, for a reason that took fifty years to state properly.**

## Reading the papers
**Held and Hou (1980).** Read the introduction for the method: *suppress the eddies artificially, and look at what is left*. The importance of storms, they say, "can best be appreciated" in this way. So the model is a control experiment and not a portrait of the Earth. In the summary notice the order of assumptions: (1) conservation of angular momentum aloft, no wind at the ground, balanced flow → temperature; (2) linear relaxation and continuity at the edge → width and heat flux; (3) *additionally* unchanged stability and similar vertical profiles of wind and temperature → surface stress, with easterlies up to $\sqrt{3/7}\,\varphi_H$. Each further result needs more assumptions, and is less certain. A paper which sorts its results by certainty is worth imitating.

**Kaspi and Showman (2015).** The same physics, with other planets as laboratory. In a moist model without continents they vary rotation, radius, gravity, starlight, optical thickness and mass of the atmosphere, one at a time. What matters for this chapter: with slow rotation the Hadley cells are nearly global, the subtropical jets lie at high latitudes and the difference between equator and pole is small. Exactly what $\varphi_H\propto1/\Omega$ demands, up to the limit of the sphere. *Exercise while reading:* for each parameter write down beforehand what (GC2.5) predicts, and compare.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[CL11 Mean Meridional Circulation and Angular Momentum]], [[Absolute Angular Momentum of Air]], [[Thermal Wind]], [[GC01 Energy In, Energy Moved, Energy Out]] · **Leads to:** [[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]] · **Concepts:** [[Hide's Theorem]], [[Held-Hou Model]], [[Thermal Rossby Number]], [[Hadley Cell]], [[Subtropical Jet]] · **Across subjects:** the equal-area rule has the same logic as Maxwell's construction for the van der Waals gas: continuity plus one integral constraint.

## Summary
> [!summary] Cheat sheet
> - Hide: $M\le\Omega a^2$, so $u\le u_M=\Omega a\sin^2\varphi/\cos\varphi$: 14, 58, 92, 134 m s⁻¹ at 10°, 20°, 25°, 30°.
> - $R=gH\Delta_H/\Omega^2a^2\approx0.19$. Motion unavoidable to $\sqrt R=25°$; cell reaches $\sqrt{5R/3}$ (32° small-angle, 29° on the sphere).
> - Cell temperature falls as $\varphi^4$: 0.2 K by 10°.
> - Strength $\propto\Delta_H^{5/2}/(\tau\Delta_V)$, ten times too weak.
> - Surface: easterlies for $\varphi<0.65\,\varphi_H$, westerlies beyond.

## Practice
1. Show that $u_E>u_M$ for $\tan\varphi<\big[\sqrt{1+2R}-1\big]^{1/2}$, and evaluate it for $R=0.2$.
2. In the small-angle theory, how wide is the cell if the Sun imposes a *quartic* profile, $\Theta_E=\Theta_E(0)-\Theta_0\Delta_H\varphi^4$, with $\Delta_H<A$? Interpret.
3. Find the latitude at which the cell temperature crosses $\Theta_E$ (where heating turns to cooling).
4. The day was shorter in the past. By how much does $\varphi_H$ change if the day were 21 h, other things equal? (Small-angle.)
5. If $\Delta_H$ falls by 10 %, by how much do the width and the strength change?
6. Why does Hide's theorem not forbid the 40 m s⁻¹ equatorial westerlies of the stratosphere in one phase of the quasi-biennial oscillation?

> [!example]- Solutions
> 1. $\cos\varphi(\sqrt{1+2R}-1)>\sin^2\varphi/\cos\varphi$ gives $\tan^2\varphi<\sqrt{1+2R}-1$. For $R=0.2$: $\sqrt{1.4}-1=0.183$, $\varphi<23.2^\circ$. The small-angle estimate $\sqrt R$ gives 25.6°, a little too wide, because $\cos\varphi$ helps $u_M$ and hurts $u_E$.
> 2. Then $\Theta_E$ falls less steeply than the angular-momentum bound at every latitude: radiative equilibrium satisfies Hide's theorem and **no circulation is required**. A Hadley cell needs a heating profile steeper than $\varphi^4$ near the equator.
> 3. $\tfrac16-y^2+\tfrac56y^4=0$ factorises as $\tfrac16(1-y^2)(1-5y^2)$, so $y=1/\sqrt5$: $0.447\varphi_H$, the same place where the mass flux peaks (rising inside, sinking outside).
> 4. $\varphi_H\propto1/\Omega\propto$ day length: $21/24=0.875$; from 31.8° to 27.8°.
> 5. Width $\propto\Delta_H^{1/2}$: $-5\,\%$. Strength $\propto\Delta_H^{5/2}$: $0.9^{2.5}=0.77$, $-23\,\%$.
> 6. The theorem assumes axisymmetry and *down-gradient* transport of $M$. Waves (equatorial Kelvin and gravity waves) can transport momentum up the gradient (Held 2000, §8).

> [!verify] Two estimates, one paper
> Held and Hou (1980, p. 517) write that motion is unavoidable for $\varphi\lesssim27^\circ$ with "$R\approx0.2$". Their inputs, $\Delta_H\approx\tfrac13$ and $H=15$ km, give $R=0.227$ before rounding, and $\sqrt R=27.3^\circ$: they used the small-angle estimate. The exact criterion on the same page (Practice 1) gives $24.4^\circ$ for that $R$. Our 25° above is $\sqrt R$ for Schneider's smaller $\Delta_H=0.27$.

### Longer problems
1. Venus rotates once in 243 days. What width does (GC2.5) give, and what does this mean?
2. Let the equator–pole contrast fall by 10 %. How do width, equatorial cooling and maximum flux change?
3. Show that the cell in Held and Hou's theory needs no information from beyond $\varphi_H$.

> [!example]- Solutions to the longer problems
> **1.** $\varphi_H\propto1/\Omega$: 243 × 30°, i.e. far beyond 90°. Small-angle theory breaks down; meaning: the cell reaches to the pole. Observed: one cell per hemisphere to about 60° or beyond, weak temperature differences.
>
> **2.** Width $\propto\Delta_H^{1/2}$: −5 %. Cooling $\propto R\Delta_H\propto\Delta_H^2$: −19 %. Flux $\propto\Delta_H^2\cdot\Delta_H^{1/2}$: $0.9^{2.5}=0.77$: −23 %. The strength reacts much more than the width.
>
> **3.** Both conditions (continuity of temperature at $\varphi_H$, energy closed over the cell) involve only $\Theta_E$ within the cell. In reality this fails: storms from mid-latitudes reach into the tropics. That is the missing piece in GC03.

### Problems on the book sections
1. Air starts at rest at 10° and moves to the equator. Compute the lag behind the ground with Hadley's rule and with angular momentum.

> [!example]- Solutions
> **1.** $465(1-\cos10°)=7.1$ m s⁻¹ and $465(1-\cos^210°)=14.0$ m s⁻¹. Ratio 1.98. Observed trades are weaker than both: friction.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–5, main argument | Held & Hou 1980, *J. Atmos. Sci.* 37, 515–533: §2 (eqs. 1–8), §4a (eqs. 12–20), GFDL scan, OCR |
| §2.2 Hide's theorem; §3 and §4 numbers; §6 | Schneider 2006, *Annu. Rev. Earth Planet. Sci.* 34, 655–688, §2.1 |
| definition of $R$, jet comparison | Held 2000, WHOI GFD lectures, §6 (pp. 30–37), §8 |
| step-by-step algebra, $V\propto y(1-y^2)^2$ form, rotation table, exact spherical solution | derived here; `scripts/fig_gc02.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| History (Halley, Hadley, Dove, Maury, Ferrel, Thomson, Oberbeck), balance requirements | Lorenz 1967, pp. 1–5, 59–70, and p. 117 ff.; 62 and 116 m s⁻¹ computed here. The original works were not read |
| Jeffreys' argument and why it is inconclusive | Lindzen, MIT 12.810 notes, ch. 7, pp. 109–128; rephrased. Jeffreys 1926 not read |
