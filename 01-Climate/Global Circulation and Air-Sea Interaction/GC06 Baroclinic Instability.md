---
title: GC06 Baroclinic Instability
aliases: [GC06, Eady problem chapter, Why there are storms, Eady model]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC06
part: A
by: [lecture-notes, own-notes]
status: draft
prereq: ["[[GC04 Vorticity and Potential Vorticity]]", "[[GC05 Available Potential Energy and the Lorenz Cycle]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/lecture-notes, src/own-notes, status/draft]
---
# GC06 · Baroclinic Instability

◀ [[GC05 Available Potential Energy and the Lorenz Cycle]] · [[Global Circulation - Course Map|Course Map]] · [[GC07 Eddy Momentum Fluxes, Rossby Waves and Jets]] ▶

> [!key] After this chapter you can
> - show that parcels exchanged along a path **between the horizontal and the isentropes** release energy, and that half-way is best,
> - state and derive the **Charney–Stern–Pedlosky** condition,
> - solve the **Eady problem** completely and obtain the size (≈ 4000 km), growth time (≈ 1–2 days) and speed of mid-latitude storms from three numbers,
> - explain why storms lean **west with height**, and why the same theory gives 200 km eddies that take a month in the ocean.

[[GC05 Available Potential Energy and the Lorenz Cycle|GC05]] showed that the store $P_M$ is emptied by eddies. [[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge|GC03]] used the claim that the shear "becomes unstable". Now we prove it. This is the theory of ordinary mid-latitude weather.

## 1. Sliding along the slope
The equator–pole contrast makes isentropes slope upward toward the pole. Cold air lies beside warm air, held up by rotation through the [[Thermal Wind]]. The slope is

$$\tan\alpha=\Big(\frac{\partial z}{\partial y}\Big)_\theta=-\frac{\theta_y}{\theta_z}=\frac{f\Lambda}{N^2},\qquad \Lambda=\frac{\mathrm d\bar u}{\mathrm dz}.\tag{GC6.1}$$

For $\Lambda=30$ m s⁻¹ over 10 km, $N=1.2\times10^{-2}$ s⁻¹, $f=10^{-4}$ s⁻¹: $\tan\alpha=2.1\times10^{-3}$, 2 km in 1000 km.

> [!derivation] When does exchanging two parcels release energy?
> **1.** Move a parcel by $(\delta y,\delta z)$ keeping its $\theta$. The surroundings there have $\theta$ larger by $\theta_y\delta y+\theta_z\delta z$, so its buoyancy is
> $$b=-\frac g{\theta_0}(\theta_y\delta y+\theta_z\delta z)=N^2(\delta y\tan\alpha-\delta z).$$
> **2.** Vertical move ($\delta y=0$): $b=-N^2\delta z$, a restoring spring. The atmosphere is stable to *upright* convection.
> **3.** Slanted move with slope $\delta z/\delta y=\tan\phi$: $b=N^2\delta y(\tan\alpha-\tan\phi)$. If $0<\tan\phi<\tan\alpha$ the parcel rises **and** is warmer than its surroundings. It is pushed farther.
> **4.** Energy released per unit mass is the work of buoyancy, $\int b\,\mathrm d(\delta z)$ along the path:
> $$\Delta E=\tfrac12N^2\,\delta y^2\,\tan\phi\,(\tan\alpha-\tan\phi).\tag{GC6.2}$$
> **5.** As a function of $\tan\phi$ this is a parabola, zero at 0 and $\tan\alpha$, largest at $\tan\phi=\tfrac12\tan\alpha$. **The best path is half as steep as the isentropes.**

> [!intuition] Skiing between two hillsides
> The air is stable if you climb straight up and gains nothing if you walk on the level. But there is a gentle wedge of directions in which moving north means arriving, still *below* the isentrope you started on, in a place where everyone else is colder than you. In that wedge the stable atmosphere behaves as if it were top-heavy. Storms are **slantwise convection**.

> [!pitfall] Baroclinic instability does not need a statically unstable atmosphere
> It needs a *horizontal* gradient. Stable stratification only makes the wedge thinner.

## 2. Why rotation sets the size
Energy is available at every scale, so why are storms not the size of a village? Because air on a rotating planet does not move up and north as it pleases. On the synoptic scale vertical motion comes only from the small departures from geostrophy.

> [!derivation] The short-wave limit by scaling (Pedlosky §11.3)
> **1.** Vorticity equation at leading order: $\mathrm d\zeta/\mathrm dt\approx f\,\partial w/\partial z$, so $\dfrac{U^2}{L^2}\sim\dfrac{fw}{D}$ and $\dfrac wv\sim\dfrac{U}{fL}\,\dfrac DL$.
> **2.** The path must lie in the wedge: $\dfrac wv<\dfrac{f\Lambda}{N^2}\sim\dfrac{fU}{N^2D}$.
> **3.** Combine; $U$ cancels:
> $$L>\frac{ND}{f}=L_d .\tag{GC6.3}$$
> Smaller disturbances are forced to move too steeply, out of the wedge.

So the [[Rossby Radius of Deformation|deformation radius]] sets the scale of weather in air and in water.

## 3. What instability requires of the mean state
> [!derivation] Charney–Stern–Pedlosky condition
> **1.** Linearise conservation of quasi-geostrophic PV (GC4.5): $\partial_tq'+\bar u\,\partial_xq'+v'\,\partial_y\bar q=0$.
> **2.** Multiply by $q'$ and average along $x$: $\tfrac12\partial_t\overline{q'^2}=-\overline{v'q'}\,\partial_y\bar q$. **A growing wave carries PV down the mean gradient.** Where $\bar q_y>0$, $\overline{v'q'}<0$.
> **3.** Integrated over the whole fluid (with boundary temperature counted as PV, see below), $\int\overline{v'q'}=0$: internal waves cannot push the atmosphere as a whole. (In layers: the eddy mass fluxes in the two layers cancel, which is Newton's third law for the interface; Held §4.)
> **4.** So $\overline{v'q'}$ must take both signs, and hence **$\bar q_y$ must take both signs somewhere**.

The planetary part $\beta$ is always positive, so something must beat it. In the troposphere it is the temperature gradient: either in the lower layer, or at the ground. A poleward *fall* of surface temperature counts as a *negative* PV gradient there.

> [!derivation] Two layers: a critical shear
> **1.** With two layers of equal mean depth and wind difference $U=u_1-u_2$, the interface slope of thermal wind contributes $\pm U/L_d^2$ to the PV gradients: $\bar q_{1y}=\beta+U/L_d^2$, $\bar q_{2y}=\beta-U/L_d^2$ (here $L_d^2=g^*H_0/f^2$).
> **2.** The lower one changes sign when
> $$U>U_c=\beta L_d^2 .\tag{GC6.4}$$
> For $\beta=1.6\times10^{-11}$ and $L_d=700$ km, $U_c=8$ m s⁻¹; for 1000 km, 16 m s⁻¹.
> **3.** In terms of interface slope, $\partial_yH\sim H\beta/f\sim H/a$: the interface must rise from the ground at low latitudes to the tropopause at high latitudes. The observed isentropes have just about this slope (Held 2000, §4).

This is the criterion quoted in GC03 for the edge of the Hadley cell.

> [!pitfall] Is there really a threshold?
> Only in the two-layer model. In a continuous atmosphere the temperature gradient at the ground alone supplies the opposite sign, for any shear. Growth is then possible at all shears, though slow and shallow when the shear is small. Do not read a critical shear off nature.

## 4. The Eady problem, solved
Strip the problem to the bone (Eady 1949): constant $f$ ($\beta=0$), constant $N$ and shear $\Lambda$, flat rigid lids at $z=0$ (ground) and $z=H$ (tropopause). $\bar u=\Lambda z$.

> [!derivation] Step 1: equations
> Interior mean PV gradient: $\bar q_y=\beta-\bar u_{yy}-\partial_z(\tfrac{f^2}{N^2}\bar u_z)=0$. So a disturbance with $q'=0$ initially keeps $q'=0$:
> $$\nabla_h^2\psi+\frac{f^2}{N^2}\psi_{zz}=0 .$$
> All the action is at the lids, where $w=0$ and temperature ($\propto\psi_z$) is conserved: 
> $$(\partial_t+\Lambda z\,\partial_x)\,\psi_z-\Lambda\,\psi_x=0\quad\text{at }z=0,H .$$
> The last term is the mean temperature gradient, by thermal wind.

> [!derivation] Step 2: edge waves
> Try $\psi=\mathrm{Re}\,\phi(z)e^{ik(x-ct)}$. The interior equation gives $\phi''=(\mu/H)^2\phi$ with
> $$\mu=\frac{kNH}{f}=kL_d,$$
> so $\phi=A\cosh\dfrac{\mu z}H+B\sinh\dfrac{\mu z}H$: two waves, each trapped at one lid with decay depth $H/\mu$. Short waves ($\mu\gg1$) do not feel the other lid.

> [!derivation] Step 3: dispersion relation
> The lid condition is $(\Lambda z-c)\,\phi'-\Lambda\phi=0$.
> **At $z=0$:** $-c\,\mu B/H=\Lambda A$, so $B=-\dfrac{\Lambda H}{\mu c}A$.
> **At $z=H$:** $(\Lambda H-c)\,\mu(A\sinh\mu+B\cosh\mu)=\Lambda H(A\cosh\mu+B\sinh\mu)$.
> Insert $B$, write $\hat c=c/\Lambda H$, multiply by $\hat c/(A\sinh\mu)$, cancel the terms $\hat c\coth\mu$ on both sides and divide by $-\mu$:
> $$\hat c^2-\hat c+\frac{\coth\mu}{\mu}-\frac1{\mu^2}=0 .$$
> Hence
> $$\hat c=\frac12\pm\sqrt{\frac14-\frac{\coth\mu}{\mu}+\frac1{\mu^2}}
> =\frac12\pm\frac1\mu\sqrt{\Big(\frac\mu2-\tanh\frac\mu2\Big)\Big(\frac\mu2-\coth\frac\mu2\Big)},$$
> using $\coth\mu=\tfrac12(\tanh\tfrac\mu2+\coth\tfrac\mu2)$. The first bracket is always positive. The second is negative for $\mu<\mu_c$, with $\tfrac{\mu_c}2=\coth\tfrac{\mu_c}2$, i.e. $\mu_c=2.399$. Then $c$ is complex and one wave **grows**:
> $$\boxed{\sigma=kc_i=\frac{f\Lambda}{N}\sqrt{\Big(\frac\mu2-\tanh\frac\mu2\Big)\Big(\coth\frac\mu2-\frac\mu2\Big)},\qquad c_r=\tfrac12\Lambda H}\tag{GC6.5}$$

Maximising numerically: $\mu_m=1.606$ and
$$\boxed{\sigma_{\max}=0.310\,\frac{f\Lambda}{N},\qquad \lambda_{\max}=\frac{2\pi L_d}{1.606}=3.9\,L_d}\tag{GC6.6}$$

![[fig_gc06_eady.png|900]]
*Figure GC6.1. (a) Energy released by exchanging parcels, equation (GC6.2). (b) Eady growth rate against wavelength for three wind contrasts ($L_d=1200$ km): the preferred wavelength does not move, only the rate. (c) The fastest-growing wave: black contours, streamfunction (solid positive, dashed negative); colours, temperature. The pressure pattern leans west with height, the temperature pattern leans east. Script `fig_gc06.py`.*

> [!example] Worked example 1 · weather from three numbers
> $f=10^{-4}$ s⁻¹, $N=1.2\times10^{-2}$ s⁻¹, 30 m s⁻¹ over $H=10$ km:
> - $L_d=1200$ km, $\lambda_{\max}=$ **4700 km**. At 45° the circumference is 28 300 km: six waves. The observed heat flux by transient eddies peaks at zonal wavenumber 5 (MIT 12.812, section 6).
> - $\sigma=7.8\times10^{-6}$ s⁻¹: growth by $e$ in **1.5 days**, doubling in a day.
> - Speed $c_r=15$ m s⁻¹, the wind at mid-height: 1300 km a day.
> Winter contrast of 45 m s⁻¹ changes only the rate: 1.0 day.

> [!example] Worked example 2 · the same mathematics under water
> $N=5\times10^{-3}$ s⁻¹, $H=1$ km, 5 cm s⁻¹ of shear: $L_d=50$ km, wavelength **200 km**, growth time **37 days**. The ocean is full of storms: small, slow, and long invisible to ships that sampled every few hundred kilometres.

## 5. How the wave works
Why does it lean? Think of the solution as two edge waves.

- The **lower** wave: warm anomalies at the ground carry cyclonic circulation. On a poleward-cooling surface this makes the pattern travel *east* relative to the local wind, which is zero there.
- The **upper** wave at the tropopause travels *west* relative to the strong wind there.

Each can therefore be nearly at rest relative to the other, somewhere near $\tfrac12\Lambda H$. If the upper trough lies a quarter-wavelength **west** of the surface low, the wind of each wave advects temperature so as to *strengthen* the other. They lock phases and grow together.

> [!intuition] Two children on two swings
> Each pushes the other at the right moment. If they are in step nothing is gained; a quarter period apart, every push does work. The westward lean *is* that quarter period: in the fastest-growing Eady wave the pressure pattern shifts by exactly 90° between ground and tropopause in my numerical solution.

Short waves ($\mu>2.4$) are trapped so close to their own lid that they cannot reach each other: no growth.

**The heat flux.** In the growing wave $\overline{v'T'}$ is poleward and, in Eady's model, the same at all heights. That is $P_M\to P_E$. The rising motion is in the warm air: $P_E\to K_E$. The road of GC05 is contained in one mode.

> [!pitfall] Reading a weather map
> A surface low directly beneath an upper trough is *finished*: the vertical stack transports no heat and no longer grows. Forecasters look for a surface low **east** of the upper trough.

## 6. What stops it, and what it does to the climate
Growth at 1.5 days cannot last. The wave feeds on the gradient, reduces it, and breaks after a few e-foldings. The mean state is then rebuilt by the Sun within weeks. So the troposphere hovers in a state constantly restored and constantly eroded.

> [!connection] An adjusted state
> Compare [[Convective Adjustment]]. Upright convection is fast and holds the *lapse rate* near neutral. Do storms likewise hold the *isentropic slope* near a neutral value? The two-layer threshold and the observed slope suggest it. But Schneider's (2006) simulations and theory indicate a subtler result: eddies change the static stability as well as the gradient, so the two are adjusted together. The idea is useful, the exact form is debated.

**Sensitivity to warming.** From (GC6.6), $\sigma\propto\Lambda/N$. Warming weakens the low-level temperature gradient (polar amplification) but strengthens it near the tropopause (the tropical upper troposphere warms most), and raises $N$. The effects compete, which is why storm-track projections are less certain than temperature.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Eady: how big is a storm?
> Mid-latitude weather from four numbers.
>
> **Try:** Defaults: wavelength 4.7 thousand km, e-folding time about 1.5 days, as in GC06. Double the shear: the peak rises but does not move. Double the stability: storms become twice as large and half as fast. Then tick 'fastest wave' off and choose a short wave: the two halves no longer reach each other.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_eady.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_eady.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: The smallest general circulation
> Lorenz's three equations of 1984: a westerly wind and a chain of storms that live on it.
>
> **Try:** Constant forcing 6 (summer): press 'other start' several times. Mostly great swings, but about one start in eight (the 6th, for example) ends in small ripples, for ever. Raise the forcing to 8 (winter): always the same irregular weather. Then tick 'seasons': summers with quiet and with vigorous weather follow each other without any cause. Set the forcing to 0.9: no storms at all.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_lorenz84.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_lorenz84.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · From growth to transport
§6 says that storms carry heat until the gradient is reduced. How much do they carry?

> [!derivation] A flux law
> **1.** Eddies act as mixing with diffusivity $D\sim V\ell$. Scales from Eady: $\ell\sim L_d$, $V\sim U=\Lambda H$:
> $$D\sim\Lambda H\,L_d=\frac{\Lambda N H^2}f.$$
> **2.** Heat flux $\overline{v'\theta'}=-D\,\bar\theta_y$, and $\Lambda\propto|\bar\theta_y|$. So
> $$\overline{v'\theta'}\ \propto\ |\bar\theta_y|^{\,2}\ \text{(at least)}.\tag{GC6.D1}$$
> With β included the exponent rises further (3–5), because near the threshold small changes in shear switch eddies on or off.
> **3.** Numbers: $\Lambda H=30$ m s⁻¹, $L_d=1000$ km: $3\times10^7$ m² s⁻¹. Observed 1–2 × 10⁶: a *mixing efficiency* of about 5 %. Real eddies are neither perfectly correlated nor everywhere.

> [!intuition] A thermostat
> A flux which grows with the third or fourth power of the gradient keeps the gradient almost fixed. If the demand for transport rises by 10 %, the gradient needs to rise by only 2–3 %. That is why the jets of the ice age were *not* twice as strong, and why the poleward temperature contrast of the Earth is a rather stable number.

## Going deeper II · Why the slope is what it is
> [!derivation] Supercriticality
> **1.** Two-layer criterion (GC6.4): $U_c=\beta L_d^2$. Define $S_c=\dfrac U{U_c}=\dfrac{\Lambda H\,f^2}{\beta N^2H^2}=\dfrac{f\Lambda}{N^2}\cdot\dfrac f{\beta H}$.
> **2.** The first factor is the slope of the isentropes; $f/\beta\approx a\tan\varphi$ is about the Earth's radius. So
> $$S_c\approx\frac{\text{slope}}{H/a}.\tag{GC6.D2}$$
> **3.** $S_c=1$ means: an isentrope which touches the ground in the subtropics reaches the tropopause *at the pole*. Look at a cross-section of the atmosphere: that is what it looks like.

Schneider's (2006) summary points say: closures with diffusive fluxes imply that $S_c$ *cannot significantly exceed one*. If the forcing would make it larger, eddies raise the stability ($N^2$) until it returns to one. Two regimes: weak baroclinicity, in which convection and radiation set the stratification ($S_c<1$), and strong, in which *eddies* set it ($S_c\sim1$). And from this follows something unexpected: at $S_c\sim1$ eddies interact weakly among each other; there is no wide inverse cascade, and storms are therefore about as large as the most unstable wave. That is why Eady's linear theory works so far beyond its rights.

> [!verify] The ocean does not obey
> In the sea $S_c$ is well above one (slopes $10^{-3}$, $H/a$ for the thermocline $1.5\times10^{-4}$). Eddies there do interact and grow beyond $L_d$ (see [[GC22 The Thermocline and Mesoscale Eddies|GC22]]). Whether a constraint like Schneider's holds in the atmosphere under all conditions is debated.

## Going deeper III · Rain makes storms sharper
> [!derivation] Eady with a wet updraught
> In saturated rising air effective stability is $N_m^2=rN^2$ with $r=0.1$–0.4. In sinking air it stays $N^2$.
> - Growth rate $\propto f\Lambda/N$: larger by up to a factor of about two when $r\to0$, not infinite, since the sinking half remains dry.
> - The rising branch *narrows*: mass must balance, $w_\uparrow L_\uparrow=w_\downarrow L_\downarrow$, and $L\propto N$. With $r=0.1$ the wet strip is about a third as wide.
>
> Hence the picture on satellite images: thin bright bands of cloud (warm fronts, comma heads) and wide clear areas.

> [!example] Worked example 3 · what does a warmer world do?
> Per kelvin: shear in the mean roughly unchanged, $N$ +2 to 3 %, $r$ falls by about 3 %. Dry growth rate −2 to −3 %, moist contribution up by a similar amount: net change of the *typical* storm close to zero. Rain within it: +5–7 % by vapour. So: not stormier, but **wetter storms**. Regional changes come from shifts of the track.

> [!connection] The Indian winter
> "Western disturbances" bring snow to the Himalaya and rain to the Punjab. They are weak baroclinic waves on the subtropical jet (25–30° N): shear large, $f$ small, so $L_d$ is large (1,750 km), growth slow (2–3 days). They come from the Mediterranean, already grown.

## Going deeper IV · Weather in a dishpan
Can one see baroclinic instability without a planet? In Chicago after the Second World War Dave Fultz put an aluminium dishpan on a record-player-like turntable, heated the rim, cooled the centre, and sprinkled aluminium powder on the water. The story is told in Lorenz (1967).

**Slow rotation.** Water rises at the rim, flows inward at the surface, sinks in the centre, and returns below. The surface flow spirals: a ring of "westerlies". It is what Hadley described in 1735, and it exists.

**Fast rotation.** The ring breaks. A meandering jet appears with waves travelling round the centre, and beneath them fronts and small cyclones. Photographs of the surface look like weather maps at the tropopause. Measured from 108 photographs, the eddies carry angular momentum *into* the jet, as in GC07.

> [!derivation] One number decides
> **1.** Thermal wind for a layer of depth $h$, contrast $\Delta T$ over radius $a$, expansion coefficient $\varepsilon$: $U\sim g\varepsilon h\,\Delta T/(2\Omega a)$.
> **2.** Compare to the speed of the rim, $\Omega a$:
> $$\mathrm{Ro}_T=\frac{U}{\Omega a}=\frac{g\,\varepsilon\,h\,\Delta T}{2\,\Omega^2a^2}.\tag{GC6.B1}$$
> **3.** Its meaning: $\mathrm{Ro}_T\sim(L_d/a)^2$ up to a constant, the size of storms relative to the size of the vessel. Large: no storm fits in, symmetric flow. Small: many fit.
> **4.** Dish of 15 cm radius, 5 cm of water, 5 K contrast: at 0.2 rad s⁻¹ $\mathrm{Ro}_T=0.29$; at 1 rad s⁻¹ (ten turns a minute) 0.011.
> **5.** Atmosphere, 40 K over 10 km depth: $\mathrm{Ro}_T=0.03$. Observed limit in the dish: Hadley flow only above about 0.3. **The Earth is a factor of ten inside the regime of storms.**

> [!connection] What the table-top experiments settled
> - *Symmetric theories were not nonsense.* Hadley's flow is a correct solution. It is simply not the one that occurs at our value of $\mathrm{Ro}_T$.
> - *Friction need not match.* The Taylor number of the atmosphere, computed with molecular viscosity, is astronomically larger than in any dish. The experiments work nevertheless, because the relevant viscosity of air is the turbulent one, which gives about $10^7$, within reach.
> - *Moisture and the β-effect are not needed to get storms.* The dish has neither. They modify what is there.

**Regular, then irregular.** In an annulus (a ring-shaped vessel) Raymond Hide found something nobody had expected from the weather: perfectly regular chains of waves, four or five of them, drifting round for hours without changing. At other settings the waves pulsate with a fixed period, stronger and weaker, tilting to and fro. He called this **vacillation**: the energy sloshes between the mean flow and the waves, as in the life cycle of §6 but repeated exactly. Only at still faster rotation does the flow become irregular.

> [!key] Two answers to one question
> Near the boundary between, say, four and five waves *both* are stable. Which one you get depends on whether you arrived from slower or faster rotation. Same water, same heating, same rotation, two climates. Lorenz took this as the laboratory example of an **intransitive** system. Whether our climate has such a choice is a serious question (GC25).

> [!derivation] Why strong heating can restore the symmetric flow
> A puzzle: at fixed rotation, more heating brings back the Hadley regime. Should not more contrast mean more instability?
> 1. A stronger contrast drives a stronger mean cell.
> 2. The cell carries warm water over cold and makes the stratification $N^2$ larger.
> 3. Larger $N$ means a larger deformation radius $NH/f$, and the shortest unstable wave grows with it.
> 4. When it no longer fits into the vessel, the flow is stable.
>
> Lorenz made this quantitative in 1962 with a model of a few equations. The same effect appears in "Why the slope is what it is" above: storms, or the cell, build the stratification that restrains them.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Thermal Wind]], [[Potential Vorticity]], [[Available Potential Energy]] · **Leads to:** [[GC07 Eddy Momentum Fluxes, Rossby Waves and Jets]], ocean eddies (GC22, planned) · **Concepts:** [[Baroclinic Instability]], [[Eady Model]], [[Rossby Radius of Deformation]], [[Storm Tracks and Eddy Fluxes]].

## Summary
> [!summary] Cheat sheet
> - Isentropic slope $f\Lambda/N^2\sim2\times10^{-3}$; energy is released inside the wedge, best at half slope.
> - Instability needs PV gradients of both signs. Two-layer threshold $U_c=\beta L_d^2$; no threshold in a continuous atmosphere with a ground gradient.
> - Eady: $\sigma_{\max}=0.31f\Lambda/N$, $\lambda=3.9L_d$, cut-off $\lambda=2.6L_d$, $c_r=\tfrac12\Lambda H$.
> - Air: 4700 km, 1.5 days. Sea: 200 km, 5 weeks.
> - Growing waves lean west with height and carry heat poleward.

## Practice
1. Show from (GC6.2) that the maximum energy release is $\tfrac18N^2\delta y^2\tan^2\alpha$, and evaluate it for $\delta y=1000$ km with the numbers of §1. What speed does it correspond to?
2. Show that $\sigma_{\max}$ can be written $0.31f/\sqrt{\mathrm{Ri}}$ with $\mathrm{Ri}=N^2/\Lambda^2$, and find Ri for example 1.
3. Verify the limit $\mu\to0$ of (GC6.5). Do very long waves grow?
4. Why does Eady's model, with no PV gradient in the interior, not violate the condition of §3?
5. Mars has $f\approx10^{-4}$ s⁻¹ in mid-latitudes, similar $N$ and $H$ to the Earth, but half its radius. How many storms fit around a latitude circle at 45°?

> [!example]- Solutions
> 1. Insert $\tan\phi=\tfrac12\tan\alpha$. $\tan\alpha=2.08\times10^{-3}$: $\tfrac18\times1.44\times10^{-4}\times10^{12}\times4.34\times10^{-6}=78$ J kg⁻¹, i.e. $\sqrt{2\times78}=12.5$ m s⁻¹. Realistic storm winds.
> 2. $f\Lambda/N=f/\sqrt{\mathrm{Ri}}$; $\mathrm{Ri}=(1.2\times10^{-2}/3\times10^{-3})^2=16$. (Held 2000, §6 quotes the scaling $f\,\mathrm{Ri}^{-1/2}$.)
> 3. $\tfrac\mu2-\tanh\tfrac\mu2\to\mu^3/24$, $\coth\tfrac\mu2-\tfrac\mu2\to2/\mu$: $\sigma\to\dfrac{f\Lambda}N\dfrac{\mu}{\sqrt{12}}$. They grow, but in proportion to $k$, i.e. slowly.
> 4. The lids carry it: poleward cooling at the ground acts as a negative PV gradient, at the upper lid as a positive one.
> 5. Same $\lambda\approx4700$ km, circumference $\approx14\,000$ km: three.

### Longer problems
1. Compute growth time and wavelength of an Eady wave in the ocean: $N=5\times10^{-3}$ s⁻¹, $H=1000$ m, $f=10^{-4}$, $\Lambda=2\times10^{-4}$ s⁻¹.
2. How much must $\bar\theta_y$ rise so that a flux $\propto|\bar\theta_y|^4$ increases by 20 %?
3. On Mars $H/a=11/3390$. What isentropic slope would $S_c=1$ give? Compare to Earth.

> [!example]- Solutions to the longer problems
> **1.** $L_d=50$ km, $\lambda=3.9L_d=195$ km. $\sigma=0.31\times10^{-4}\times2\times10^{-4}/5\times10^{-3}=1.24\times10^{-6}$ s⁻¹: 9 days. Smaller and slower than in the air, same mathematics.
>
> **2.** $1.2^{1/4}=1.047$: 4.7 %. With molecular diffusion it would be 20 %.
>
> **3.** $3.2\times10^{-3}$ against $1.6\times10^{-3}$: twice as steep. Storms on Mars are regular, few, nearly periodic waves: a hint that it is near the threshold.

### Problems on the book sections
1. Which rotation rate brings a dish with 15 cm radius, 5 cm depth and 5 K contrast to the Earth's value $\mathrm{Ro}_T=0.03$?
2. Titan turns once in 16 days, radius 2600 km. With $\Delta T/T=0.03$ and $H=20$ km, $g=1.35$ m s⁻², which regime?

> [!example]- Solutions
> **1.** $\Omega^2=g\varepsilon h\Delta T/(2a^2\mathrm{Ro}_T)=9.81\times2.1\times10^{-4}\times0.05\times5/(2\times0.0225\times0.03)=0.38$: 0.62 rad s⁻¹, six turns a minute.
>
> **2.** $\Omega=4.5\times10^{-6}$, $\Omega a=11.8$ m s⁻¹, $\mathrm{Ro}_T=1.35\times0.03\times2\times10^4/(2\times140)=2.9$: far inside the symmetric regime.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §1, §2 | Pedlosky, MIT 12.800 notes (2014), Ch. 11, §11.3 (pp. 18–24) |
| §3 | Held 2000, WHOI GFD lectures, §4 (pp. 18–27) |
| §4 Eady's solution | standard problem (Eady 1949, original not read); full derivation and numerical check done here |
| wavenumber 5 | MIT OCW 12.812, section 6, p. 12 (Solomon) |
| §6 adjustment | Schneider 2006, §3.2 is the place to look; only its statement on p. 670 was read |
| §6 sensitivity to warming | qualitative; to be sourced in the chapter on warming |
| Mars values | rounded, general knowledge |
| numbers, Figure | `scripts/fig_gc06.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Dishpan and annulus: regimes, thermal Rossby and Taylor numbers, vacillation, hysteresis, stabilisation by heating | Lorenz 1967, ch. VI, pp. 114–126; Fultz, Hide, Starr & Long not read; the numbers for the 15 cm dish computed here |
