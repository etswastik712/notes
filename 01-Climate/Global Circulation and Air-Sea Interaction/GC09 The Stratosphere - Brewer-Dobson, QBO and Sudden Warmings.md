---
title: GC09 The Stratosphere - Brewer-Dobson, QBO and Sudden Warmings
aliases: [GC09, Stratospheric circulation chapter, Downward control chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC09
part: A
by: [paper, report, own-notes]
status: draft
prereq: ["[[GC07 Eddy Momentum Fluxes, Rossby Waves and Jets]]", "[[GC08 Stationary Waves, Storm Tracks and Annular Modes]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC09 · The Stratosphere: Brewer–Dobson, QBO and Sudden Warmings

◀ [[GC08 Stationary Waves, Storm Tracks and Annular Modes]] · [[Global Circulation - Course Map|Course Map]] · [[GC10 Equatorial Waves]] ▶

> [!key] After this chapter you can
> - explain why only the longest waves reach the stratosphere, only in winter (**Charney–Drazin**),
> - derive **downward control**: a drag aloft pulls air poleward and pushes it down *below* itself, never above,
> - explain why ozone is most abundant where it is not made,
> - build an oscillation with a period of years from two steady waves (**QBO**),
> - describe how a **sudden warming** destroys the polar vortex, and what it does to weather below.

The troposphere is heated from below and stirs itself. The stratosphere is heated from within, by ozone; it is stably layered, and left alone it would sit in radiative equilibrium with hardly any meridional motion. It moves because it is **pushed from below by waves**. It is therefore the cleanest laboratory for the theory of GC07.

## 1. A refrigerator, not an engine
Look at the temperatures. The *tropical* tropopause is the coldest place in the lower atmosphere, though the Sun stands highest there. The *winter pole* at 30 km, in total darkness, is much warmer than radiation allows. Air must be rising (and cooling) in the tropics and sinking (and warming) near the pole.

> [!derivation] Temperature as a measure of ascent
> In the transformed equations (GC7.5) with radiation as relaxation toward $T_r$ in a time $\tau_r$, a steady state requires
> $$\bar w^*\,\frac{N^2H}{R}=-\frac{\bar T-T_r}{\tau_r}.\tag{GC9.1}$$
> Warmer than radiative: sinking. Colder: rising. With $N=0.02$ s⁻¹, $H=7$ km, $\tau_r=20$ days, sinking of 0.2 mm s⁻¹ holds the air 3.4 K above $T_r$.

> [!pitfall] Do not read this from right to left
> It is tempting to say "the pole cools, therefore air sinks". Warm air sinking and cold air rising is a **thermally indirect** circulation; it must be driven by a force. If you switch on extra cooling at the pole, the temperature falls; the long-term sinking does not change (Haynes et al. 1991, §1).

## 2. Why it needs a force
A ring of air that moves poleward keeps its angular momentum $m=a\cos\varphi(\Omega a\cos\varphi+\bar u)$ and spins up. Outside the tropics, surfaces of constant $m$ stand almost vertically. **To cross them, something must take angular momentum away.** That something is the westward force of waves that dissipate, $\nabla\cdot\mathbf F$, here called $\mathcal F$ (negative).

> [!derivation] Downward control
> **1.** Steady momentum equation (quasi-geostrophic): $-f\bar v^*=\mathcal F$, so $\bar v^*=-\mathcal F/f$: drag ($\mathcal F<0$) pushes air **poleward**.
> **2.** Mass, with $\rho_0=\rho_se^{-z/H}$: $\dfrac{1}{a\cos\varphi}\partial_\varphi(\rho_0\bar v^*\cos\varphi)+\partial_z(\rho_0\bar w^*)=0$.
> **3.** Integrate from $z$ to infinity. *At infinity nothing goes out*: $\rho_0\bar w^*\to0$. So
> $$\boxed{\rho_0\bar w^*(z)=-\frac{1}{a\cos\varphi}\frac{\partial}{\partial\varphi}\Big[\cos\varphi\int_z^\infty\frac{\rho_0\mathcal F}{f}\,\mathrm dz'\Big]}\tag{GC9.2}$$
> **4.** The vertical motion at a level is fixed by the forces **above** it. (The exact version integrates along surfaces of constant $m$: Haynes et al., eq. 2.6.)

> [!intuition] A pump at the top of a well
> The drag at 35 km sucks air poleward. That air can only leave downward, because above there is almost no mass to accept it. So the whole column below, tropics to pole, is set in motion: up in the tropics, across at the height of the drag, down near the pole. The pump stands on top.

> [!verify] Is the "nothing at the top" condition a trick?
> One could integrate from the ground up instead and claim "upward control". In a *perfectly* steady state both formulas agree. The authors settle the question with time-dependent solutions: switch on a force. Above it the circulation dies out within roughly a radiative time. Below, it burrows downward at a speed $H_R^2/(H\tau_r)$, where $H_R$ is a Rossby height. When it reaches the ground, a tiny change in surface wind takes up the stress. The boundary layer *adjusts*; the wave force *decides*. With $H_R=13$ km, $H=7$ km, $\tau_r=20$ d the speed is 1.2 km per day, one scale height in 6 days, as they state.

![[fig_gc09_stratosphere.png|900]]
*Figure GC9.1. (a) Strongest mean wind through which a stationary wave can propagate upward, at 60° (equation GC9.3; meridional half-wavelength 60° of latitude). (b) Mass circulation (lines) produced by a westward force (colours, up to 3 m s⁻¹ per day), from (GC9.2): poleward through the force, up on its equatorward and down on its poleward side, none above. Quasi-geostrophic, so not valid near the equator. (c) A QBO from two steady waves (§4), scaled to 28 months. Script `fig_gc09.py`.*

> [!example] Worked example 1 · three metres per second per day
> For the force in the figure: $\bar v^*$ up to 0.29 m s⁻¹; at 75° sinking of 0.21 mm s⁻¹ at 30 km and 0.07 mm s⁻¹ at 20 km. At 50 km, above the force, 0.0001. The sinking warms 30 km by 4 K. The real winter stratosphere has forces of this size over a much deeper layer, and warms accordingly more.

### 2.1 The Brewer–Dobson circulation and ozone
This slow overturning, up through the tropical tropopause, poleward, down in high latitudes, was inferred before anyone had wind measurements for it. Two tracers gave it away:
- **Water** (Brewer): the stratosphere is extraordinarily dry. All its air must have entered through the coldest gate, the tropical tropopause, where it was freeze-dried.
- **Ozone** (Dobson): it is made mainly in the tropical upper stratosphere, yet the column is thickest in high latitudes. It is carried there and piled up.

It also decides how long chlorofluorocarbons live, since they are destroyed only high up: air must be carried there first.

> [!connection] Ozone hole
> In the Southern Hemisphere fewer planetary waves are made (GC08: few mountains, weak land–sea contrast). Hence weaker drag, weaker sinking, a **colder and more stable** polar vortex: cold enough for the clouds on which chlorine is activated. The hole is over Antarctica because of the *shape of the Northern Hemisphere's continents*, so to speak.

**Trend.** Models predict that warming accelerates this circulation. An observed acceleration of about 2 % per decade over four decades is quoted in the Wikipedia article; I have not read the original study, and older balloon evidence was ambiguous. Treat it as probable, not settled.

## 3. Who is let in
> [!derivation] Charney–Drazin
> **1.** Stationary wave ($c=0$) on a uniform wind $\bar u$, density falling as $e^{-z/H}$. Linear conservation of PV:
> $$\bar u\,\partial_x\Big[\nabla_h^2\psi+\frac{f^2}{N^2}\frac1{\rho_0}\partial_z(\rho_0\partial_z\psi)\Big]+\beta\,\partial_x\psi=0 .$$
> **2.** Put $\psi=e^{z/2H}\Psi(z)e^{i(kx+ly)}$. The factor removes the first derivative:
> $$\Psi''+m^2\Psi=0,\qquad m^2=\frac{N^2}{f^2}\Big[\frac\beta{\bar u}-(k^2+l^2)\Big]-\frac1{4H^2}.$$
> **3.** The wave propagates upward if $m^2>0$:
> $$\boxed{0<\bar u<U_c=\frac{\beta}{k^2+l^2+f^2/4N^2H^2}}\tag{GC9.3}$$

- **Not in easterlies** ($\bar u<0$): the summer stratosphere is easterly, so it is quiet.
- **Not in strong westerlies**, and $U_c$ falls quickly with wavenumber: 22, 14, 9 m s⁻¹ for waves 1, 2, 3 at 60°. **Only waves 1 and 2** get far. Weather systems (waves 5–8) stay below. Maps of the stratosphere are therefore wonderfully smooth.
- **Growth.** Amplitude goes like $e^{z/2H}$: from 10 to 45 km twelvefold. Every wave that gets up must eventually break.

> [!pitfall] The limits are not sharp
> $U_c$ holds for constant $\bar u$. Real winds of 40–60 m s⁻¹ in the vortex exceed it, yet wave 1 is seen there: it tunnels, and it is guided by gradients. What survives is the *ordering*: long before short, winter not summer, moderate winds best.

## 4. A clock at the equator
Above the equator, between about 17 and 40 km, the wind is easterly for a year or so, then westerly, and so on, with a mean period of **28–29 months**. Each new wind appears at the top and works its way down by about 1 km a month, although the density increases downward by a factor of ten. The period has nothing to do with the seasons. Where does it come from?

> [!derivation] Lindzen and Holton's mechanism, in Plumb's simple form
> **1.** Convection sends up waves with eastward (+) and westward (−) momentum, in equal amounts, phase speeds $\pm c$. Together they carry no net momentum.
> **2.** A wave is damped while it climbs; it climbs slowly, and is damped quickly, when the wind is close to its own speed. Upward momentum flux:
> $$F_\pm(z)=\pm F_0\exp\Big(-\int_0^z\frac{\mathrm dz'}{d\,(1\mp u/c)^2}\Big).$$
> **3.** Where a wave is damped it hands its momentum to the wind:
> $$\frac{\partial u}{\partial t}=\nu\,\frac{\partial^2u}{\partial z^2}-\frac{\partial}{\partial z}(F_++F_-).\tag{GC9.4}$$
> **4.** Suppose the wind is slightly eastward somewhere. The + wave is absorbed *just below* the wind maximum and strengthens it there. **The eastward layer grows downward.** Above it, only the − wave arrives (the + wave has been used up): the wind up there turns westward.
> **5.** The eastward layer descends to the bottom, is squeezed ever thinner, and is finally destroyed by viscosity. Now the + wave passes again, and the westward layer from above comes down. Repeat.

The calm state $u=0$ is a perfectly good solution: but unstable, if viscosity is small. In my integrations it oscillates for non-dimensional $\nu\le0.2$ and stays calm for $\nu\ge0.3$ (in units $F_0d/c$; period 6.8 $cd/F_0$ at $\nu=0.05$).

> [!example] Worked example 2 · the length of the period
> With $c=30$ m s⁻¹, $d=6$ km and 28 months, the model needs $F_0=6.8\,cd/T=0.017$ m² s⁻² per unit density. **More wave flux, faster clock.** The clock is set by the *strength of the waves*, not by anything astronomical. (The model descends at more than 2 km a month near the bottom, twice as fast as observed. It neglects density and the slow rise of air in the Brewer–Dobson circulation, against which the real pattern has to fight its way down.)

> [!intuition] Two teams digging a tunnel from above
> Each wave builds a wall just below where it last built. The wall shields the space above from its own team, so the other team takes over up there.

Observed waves include Kelvin waves (GC10) and, with a large share, small gravity waves. The regular cycle was interrupted in 2016, when westerlies appeared unexpectedly within the descending easterlies: the first such break since records began in the 1950s.

## 5. Sudden warmings
In winter the pole is dark and cold, and a strong westerly vortex surrounds it. About every second or third northern winter it collapses within days: the polar stratosphere warms by up to 50 °C and the wind reverses.

> [!derivation] A chain that feeds itself
> **1.** A strong pulse of wave 1 or 2 enters from below, often from a blocking high (GC08).
> **2.** It grows as $e^{z/2H}$ and breaks at great height, and pushes westward: $\mathcal F<0$.
> **3.** By (GC9.2) air moves poleward and sinks over the pole: **adiabatic warming**. The heat is not carried in; it is compression.
> **4.** The wind falls. When it reaches zero there is a critical level: later waves cannot pass, and break just below. The reversal **moves down**, as in the QBO.
> **5.** Near the tropopause it stops. The lower stratosphere needs weeks to recover, for $\tau_r$ is long there.

In the south waves are weaker, and only one major event is known, in 2002.

**What the ground feels.** For weeks afterwards the northern annular mode tends to be negative: jet farther south, cold spells in northern Europe and Asia. This is a tendency, not a rule; some warmings have no visible consequence. Since stratospheric anomalies last much longer than weather, they are among the few sources of predictability at a range of several weeks.

> [!verify] Do warmings become more frequent with climate change?
> Some model studies say yes; it is not robust across ensembles. AR6 has *low confidence* in any observed trend. Models with a coarse stratosphere underestimate the number of events.

## 6. Back to the climate system
The stratosphere holds little mass but matters below:
- Its **water** adds to the greenhouse effect, and is set by the coldest point of the tropical tropopause, i.e. by the strength of the Brewer–Dobson ascent.
- **Volcanic aerosol** spreads along this circulation: tropical eruptions cover the globe for 1–2 years, high-latitude ones do not.
- **Ozone depletion** cooled the Antarctic vortex, strengthened it and shifted the southern jet poleward in summer (SAM, GC08); its recovery now works against the effect of greenhouse gases.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: QBO: a clock made of two waves
> Two steady waves rise from below, one carrying eastward and one westward momentum.
>
> **Try:** Defaults: a regular oscillation of about 28 months. Double the wave flux: the period halves. Raise the viscosity to 0.3: the clock stops and the air stays calm. Then make the eastward wave 1.5 times stronger: you might expect a lasting eastward wind, but the clock only runs faster (about 25 months) and the mean wind at 23 km stays near zero.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_qbo.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_qbo.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · The tape recorder
> [!derivation] Reading the ascent from water vapour
> **1.** Air enters the stratosphere through the cold tropical tropopause and is freeze-dried there: about 4 ppm, a bit less in February (colder), more in August.
> **2.** Above, vapour is nearly conserved. The annual cycle is carried upwards like the magnetisation on a tape.
> **3.** On a diagram of height against time the stripes are slanted. Slope = $\bar w^*$: 0.2–0.3 mm s⁻¹. From 17 to 32 km: $15000/2.5\times10^{-4}=6\times10^7$ s = **1.9 years**.
> **4.** Compare with (GC9.1) by temperature: two independent measurements of one number too small to be measured directly (a snail is four times faster).

> [!example] Worked example 3 · how long does volcanic ash stay?
> Mass above 100 hPa: a tenth of the atmosphere, $5\times10^{17}$ kg. Upward mass flux through this level: about $10^{10}$ kg s⁻¹. Mean residence: **1.6 years**. That is why Pinatubo (June 1991) cooled the world in 1992 and was forgotten in 1994; and why sulphur in the troposphere (one week) must be a hundred times as plentiful for the same effect. Whoever wants to cool the planet in this way must *repeat it every year*.

## Going deeper II · Reading Haynes et al. (1991)
> [!derivation] How strictly does control act downward?
> The famous formula (GC9.2) holds for a *steady* force. The paper asks what happens if it fluctuates. A force in a thin layer switched on suddenly first drives a circulation *both up and down* (like a stone thrown into water). As radiation relaxes the temperature, the upper part dies away and the lower part extends to the ground.
> For a global pattern with Rossby height 13 km and density scale height 7 km the authors find for the fluctuating part of the mass circulation:
> | Force varies | Share downward |
> |---|---|
> | very quickly | at least 84 % |
> | with period = 2 × the radiative relaxation time | 90 % |
> | five times slower | 95 % |

So the principle is excellent for seasonal means, even decent for shorter ones. Two other points from the abstract worth keeping: what counts is the force *above* the surface considered, not events at the surface such as folds of the tropopause; and the principle applies to the mesosphere too, where gravity waves lift air in *summer* and make the polar summer mesopause the coldest place on Earth.

> [!pitfall] What the principle does not say
> It takes the force as *given*. But the waves depend on the wind, and the wind on the circulation. "Control" is a statement about one step in the chain, not about the first cause. The authors stress this themselves.

## Going deeper III · Forecasts from above
> [!derivation] Why the stratosphere can help
> After a sudden warming the winds near 25 km need 40–60 days to recover, because radiation there is slow ($\tau_r\approx25$ days) and because wave propagation is blocked while the wind is easterly. During this time the lower stratosphere is anomalous. The eddies of the troposphere feel the change in the wind just above them: negative annular mode, jets equatorward, on average for 4–8 weeks.
> *Signal*: about half a standard deviation in the monthly mean. *Noise*: one. In a third of cases the ground does not notice.

| Source of memory | Time | Use |
|---|---|---|
| vortex after warming | 1–2 months | European winter |
| QBO | 1–2 years | weak shift of odds for NAO, MJO |
| ozone hole | seasonal, decades | southern summer jet |
| volcano | 1–2 years | global temperature, monsoon rain |

> [!example] Worked example 4 · energy of a warming
> Polar cap north of 60° N ($3.4\times10^{13}$ m²), layer 100 to 1 hPa (1000 kg m⁻²), +15 K: $3.4\times10^{16}\times1004\times15=5\times10^{20}$ J in a week: 0.85 PW. This is *descent*, not sunshine: air sinks by 1.5 km and warms by 9.8 K per km, in the same time losing some of it. In the tropics air rises and cools by 1–2 K: measured!

> [!connection] Ozone and climate: a neat success
> Ozone-depleting substances peak → treaty of 1987 → decline → ozone hole slowly closes → southern jet stops shifting since about 2000. The same gases are strong greenhouse gases: without the treaty the world would now be some tenths of a degree warmer. The best climate policy so far was not intended as one.

## Going deeper IV · What happens at a critical level
§4 says that a wave is absorbed where the wind reaches its own speed. This deserves a proof, because at that level the simple formulas give infinity.

> [!derivation] Step 1: the wave never arrives
> **1.** An internal gravity wave in wind $U(z)$ has vertical wavenumber $m=\dfrac{N}{|c-U|}$ (hydrostatic, long waves).
> **2.** Its vertical group velocity is $w_g=\dfrac{k\,(c-U)^2}{N}$.
> **3.** Near the critical level let $U$ change linearly, $c-U=-\Lambda z$ with $z$ the distance to it. Travel time $\int dz/w_g=\int\dfrac{N\,dz}{k\Lambda^2z^2}\to\infty$.
> The wave becomes slower and shorter and would need for ever. **Any damping, however small, has time to absorb it.**

> [!derivation] Step 2: how much gets through?
> **1.** Close to the critical level the wave equation reduces to
> $$\frac{d^2\tilde w}{dz^2}+\frac{\mathrm{Ri}}{z^2}\,\tilde w=0,\qquad \mathrm{Ri}=\frac{N^2}{\Lambda^2}.$$
> **2.** Try a power, $\tilde w=z^\nu$: $\nu(\nu-1)+\mathrm{Ri}=0$, so $\nu=\frac12\pm i\mu$ with $\mu=\sqrt{\mathrm{Ri}-\frac14}$.
> **3.** For $\mathrm{Ri}>\frac14$ the solution oscillates, ever faster, towards $z=0$.
> **4.** To continue it to the other side one must pass $z=0$. A little damping moves the singular point slightly off the real axis and decides on which side to pass. In passing, $z\to|z|e^{-i\pi}$, and $z^{i\mu}$ picks up the factor $e^{\pi\mu}$.
> **5.** The momentum flux on the far side is smaller by
> $$\boxed{e^{-2\pi\mu}}\qquad\text{and of opposite sign.}\tag{GC9.B1}$$

| Ri | $\mu$ | flux that passes |
|---|---|---|
| 0.5 | 0.5 | 4 % |
| 1 | 0.87 | 0.4 % |
| 5 | 2.2 | $10^{-6}$ |

Typical for the atmosphere is 1–10. **A critical level is a black wall**, and the momentum the wave carried stays there. Below $\mathrm{Ri}=\frac14$ the argument breaks down: there the shear flow itself is unstable, and waves may even be amplified.

> [!pitfall] Black, or a mirror?
> All of this is linear theory. Close to the wall $u'$ grows as $|z|^{-1/2}$, and the neglected terms become large. In purely nonlinear theory the wall can *reflect*. Which happens depends on whether damping or nonlinearity takes over first on the way in. For the slow waves that drive the oscillation at the equator, radiative damping is fast enough: absorption. For planetary waves in the winter stratosphere breaking is nonlinear, and the "surf zone" of §5 is the result.

## Going deeper V · Why at the equator, and why did models miss it?
Two details that §4 passed over.

**Why only near the equator?** (i) To travel upward as a gravity wave the period must be shorter than half a pendulum day, $2\pi/f$. In middle latitudes this is below a day, and most of the energy in the atmosphere has longer periods. At the equator $f\to0$: slow, energetic waves can rise. (ii) A force on the zonal wind away from the equator is mostly answered by a mean meridional motion, whose Coriolis force cancels it (§2). At the equator nothing cancels, and the wind accelerates.

**What distinguishes the two teams.** Kelvin waves move east. They can climb through easterlies and are stopped in westerlies, where they leave westerly momentum: at the *base* of the westerlies, which therefore descend. Mixed Rossby–gravity waves, together with westward gravity waves, do the same for easterlies. Kelvin and mixed waves were the original candidates. Since then gravity waves of smaller scale have been given the larger share.

**Plumb and McEwan's tank.** An annular tank of salt-stratified water with a flexible bottom that moves up and down as a standing wave, half eastward and half westward. After a while a mean current appears, reverses, and reverses again, with each new direction descending. There is no planet, no Sun, no season: *only a symmetric shaking*. It is among the most beautiful experiments in the subject, and the best argument for the theory.

**Models** did not produce the oscillation for decades. Randall reports the first successes in the 1990s, tied to *finer vertical resolution*. Now you can say why: (GC9.B1) is decided within a kilometre or less below the critical level. A grid with 2 km spacing in the stratosphere cannot see the waves slow down and shorten. They are damped too early by the grid, or not at all.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Eliassen-Palm Flux]], [[Critical Latitude]], [[Stationary Wave]] · **Leads to:** [[GC10 Equatorial Waves]], teleconnections (GC29) · **Concepts:** [[Brewer-Dobson Circulation]], [[Downward Control]], [[Quasi-Biennial Oscillation]], [[Sudden Stratospheric Warming]], [[Annular Mode]] · **Across subjects:** self-sustained oscillation (relaxation oscillators), instability of a symmetric state.

## Summary
> [!summary] Cheat sheet
> - The stratospheric circulation is wave-driven: $\bar v^*=-\mathcal F/f$.
> - $\rho_0\bar w^*$ depends on forces *above* only: downward control.
> - $0<\bar u<\beta/(K^2+f^2/4N^2H^2)$: waves 1–2, winter only.
> - QBO: two opposite waves, absorbed where $u\to\pm c$; shear zones descend; period ∝ 1/wave flux.
> - Sudden warming: drag → sinking → compression; critical level descends.

## Practice
1. Estimate the drag needed for $\bar v^*=0.1$ m s⁻¹ at 50°, in m s⁻¹ per day.
2. How long does air need to rise from 17 to 30 km at 0.3 mm s⁻¹?
3. For which wavenumbers at 60° is $\bar u=10$ m s⁻¹ transparent?
4. In the QBO model, make the eastward wave twice as strong. Predict the time-mean wind, then test it with the tool.
5. Why is there no QBO in mid-latitudes?
6. Doubling CO₂ cools the stratosphere. Does (GC9.1) then predict stronger sinking at the pole?

> [!example]- Solutions
> 1. $f=1.12\times10^{-4}$: $\mathcal F=-1.1\times10^{-5}$ m s⁻² $=-0.97$ m s⁻¹ per day.
> 2. $13\,000/3\times10^{-4}=4.3\times10^7$ s, 500 days.
> 3. $n=1,2$ ($U_c=22$, 14); $n=3$ has 9 m s⁻¹, just blocked.
> 4. Intuition says: a lasting eastward wind. The model says otherwise. The clock runs faster (22 instead of 29 months) and the mean wind at 23 km stays within 1–2 m s⁻¹ of zero. A stronger wave builds its own shield sooner, and so hands over sooner.
> 5. A zonal force there does not accelerate the wind for long; Coriolis turns it into a meridional flow, $\bar v^*=-\mathcal F/f$. Only at the equator, with $f\approx0$, does the wind itself take up the momentum.
> 6. No. $T_r$ falls and $\bar T$ falls with it; the *difference* is fixed by the sinking, which is fixed by $\mathcal F$. The circulation changes only if the waves change.

### Longer problems
1. The downward mass flux over the winter pole doubles for a month. What is the temperature change if $\tau_r=25$ days?
2. How strong must the wave force be to move the tropical air up by 0.25 mm s⁻¹?
3. Why is there no QBO at 50° latitude?

> [!example]- Solutions to the longer problems
> **1.** From (GC9.1) $\bar T-T_r$ is proportional to $\bar w^*$: doubling in equilibrium; after 30 days $1-e^{-30/25}=70$ % of it. If normally +10 K above radiative equilibrium: +7 K.
>
> **2.** Mass balance: upward flux within 20° (0.34 of the area of a hemisphere) at 80 hPa (density 0.13): $0.34\times2\pi a^2\times0.13\times2.5\times10^{-4}=2.8\times10^9$ kg s⁻¹ per hemisphere. It must cross 30°: $2\pi a\cos30°\,\bar v\,\Delta p/g$; with 80 hPa: $\bar v=0.1$ m s⁻¹; force $f\bar v=7\times10^{-6}$ m s⁻² = 0.6 m s⁻¹ a day. A tiny force, applied day after day.
>
> **3.** There a wave force is balanced mainly by the Coriolis force on a slight meridional flow ($f\bar v^*$), so that wind hardly accelerates. At the equator $f=0$: the whole force goes into the wind.

### Problems on the book sections
1. Which Richardson number lets half of the momentum flux through?

> [!example]- Solutions
> **1.** $e^{-2\pi\mu}=0.5$: $\mu=0.11$, $\mathrm{Ri}=0.25+0.012=0.262$. Practically only at the limit of instability.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §2 | Haynes, McIntyre, Marks, Shepherd & Shine 1991, *J. Atmos. Sci.* 48, abstract, §§1–2 (pp. 651–655), from a scan read by OCR |
| §2.1 trend; §4 observations; §5 numbers | Wikipedia: *Brewer–Dobson circulation*, *Quasi-biennial oscillation*, *Sudden stratospheric warming* (saved versions 2025–26) |
| §5 trend and models | IPCC AR6 WGI Ch. 3, §3.3.3.4 |
| §5 link to NAM | IPCC AR6 WGI Annex IV, p. 2156 |
| §3, §4 theory | standard; derived and integrated here (Charney & Drazin, Lindzen & Holton, Plumb: originals not read) |
| §1 temperatures, tracers, ozone hole, §6 | general knowledge, not sourced here |
| numbers, Figure | `scripts/fig_gc09.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Critical level: solution, transmission $e^{-2\pi\mu}$, nonlinear and damping limits | Lindzen, MIT 12.810 notes, ch. 10, pp. 217–228; travel-time argument derived here; Booker & Bretherton 1967, Benney & Bergeron 1969 not read |
| Why at the equator; laboratory analogue; models | Lindzen, ch. 10, pp. 228–230; Randall 2004, §9.7, pp. 346–349; Plumb & McEwan 1978 not read |
