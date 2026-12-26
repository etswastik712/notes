---
title: GC07 Eddy Momentum Fluxes, Rossby Waves and Jets
aliases: [GC07, Why the westerlies exist, Jets and eddy momentum fluxes]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC07
part: A
by: [lecture-notes, own-notes]
status: draft
prereq: ["[[GC04 Vorticity and Potential Vorticity]]", "[[GC06 Baroclinic Instability]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/lecture-notes, src/own-notes, status/draft]
---
# GC07 · Eddy Momentum Fluxes, Rossby Waves and Jets

◀ [[GC06 Baroclinic Instability]] · [[Global Circulation - Course Map|Course Map]] · [[GC08 Stationary Waves, Storm Tracks and Annular Modes]] ▶

> [!key] After this chapter you can
> - explain why there are westerlies at the *ground* in mid-latitudes, which no Hadley cell can produce,
> - derive $\overline{v'\zeta'}=-\partial_y\overline{u'v'}$ and use it to show that **stirring a rotating fluid makes an eastward jet at the spoon**,
> - show that Rossby waves carry momentum **opposite** to the way they travel, and read this from the tilt of troughs,
> - say what a critical latitude does, and why slow waves reach deeper into the tropics,
> - tell the subtropical jet from the eddy-driven jet, and explain the [[Ferrel Cell and Polar Cell|Ferrel cell]] as a by-product.

## 1. A budget that the ground must close
Near the ground, blow westerlies in mid-latitudes and easterlies in the tropics. Friction pulls on both. The ground takes eastward momentum *out* of the air under the westerlies and puts it *in* under the trades. Over a year neither changes. So the atmosphere must carry eastward angular momentum from the tropics to mid-latitudes, all the time.

> [!derivation] The surface wind measures a flux convergence
> **1.** Average the zonal momentum equation round a latitude circle. The pressure gradient $\partial_xp$ averages to zero over flat ground: going once round brings you back to the same pressure.
> **2.** Integrate over the whole column. The Coriolis term becomes $f\int\rho\bar v\,\mathrm dz$. In a steady state no net mass crosses a latitude circle, so this vanishes too.
> **3.** What remains, neglecting the curvature of the sphere and transport by the mean overturning (weak outside the deep tropics):
> $$\boxed{\bar\tau_s=-\frac{\partial}{\partial y}\int_0^\infty\rho\,\overline{u'v'}\,\mathrm dz}\tag{GC7.1}$$
> with $\bar\tau_s$ the eastward stress of the air on the ground.

**Westerlies at the ground stand where eddies converge momentum aloft.** They exist, in Held's words, *so as to remove* the momentum drawn into these latitudes.

> [!example] Worked example 1 · from a flux aloft to a breeze below
> Take $\overline{u'v'}=50$ m² s⁻² in a layer 300 hPa thick at 30°, falling to zero at about 52° (2500 km farther). These are round illustrative values.
> - Momentum per metre of latitude circle: $\dfrac{3\times10^4}{9.8}\times50=1.5\times10^5$ N m⁻¹.
> - Converging over 2500 km: $\tau_s=0.06$ N m⁻².
> - With $\tau=\rho C_DU^2$, $C_D=1.3\times10^{-3}$: $U=6$ m s⁻¹. A realistic mean westerly.
> - As a torque: $2\pi a^2\cos^2\varphi\times1.5\times10^5=2.9\times10^{19}$ kg m² s⁻² $=29$ "Hadleys" of $10^{18}$.

> [!note] What observations say
> The flux is poleward nearly everywhere, peaks near **200 hPa and 30°**, and is dominated by transient eddies in every season; stationary eddies matter in the northern winter. Mountains share the work of the ground: pressure on their two flanks supplies about half the torque in northern mid-latitudes, one eighth in southern (MIT 12.812, section 3).

But why should eddies carry momentum *into* the westerlies? Ordinary mixing would carry it out.

## 2. The spoon
Model the upper troposphere as a thin sheet of two-dimensional, non-divergent, frictionless fluid. Its absolute vorticity $f+\zeta$ is carried by the parcels (GC04).

> [!derivation] Taylor's identity
> With $\partial_xu'+\partial_yv'=0$:
> $$v'\zeta'=v'\partial_xv'-v'\partial_yu'=\tfrac12\partial_xv'^2-\partial_y(u'v')+u'\partial_yv'=\tfrac12\partial_x(v'^2-u'^2)-\partial_y(u'v') .$$
> Averaged along $x$, the first term disappears:
> $$\boxed{\overline{v'\zeta'}=-\frac{\partial}{\partial y}\overline{u'v'}}\qquad\text{and so}\qquad\frac{\partial\bar u}{\partial t}=\overline{v'\zeta'} .\tag{GC7.2}$$

The eddies' push on the mean wind *is* the northward flux of vorticity. This is the key that turns a hard question about momentum into an easy one about mixing.

> [!derivation] Stirring makes a jet
> **1.** Stir at middle latitudes, without applying any net push. The disturbance spreads.
> **2.** At a latitude *outside* the spoon, parcels come from north and south. Vorticity increases northward ($\beta>0$). Those coming south bring high values, those going north carry low ones. The flux of vorticity is **southward**: $\overline{v'\zeta'}<0$.
> **3.** By (GC7.2) $\bar u$ falls there: a westward push on both sides of the spoon.
> **4.** By (GC7.2) also $\int\overline{v'\zeta'}\,\mathrm dy=0$, since the flux $\overline{u'v'}$ vanishes far away. Total momentum is unchanged. So the only place left, **the spoon's latitude, is pushed eastward.**

> [!intuition] Where did the momentum come from?
> Nobody pushed. The planet's rotation supplied a pattern (more spin toward the pole), and mixing always flattens a pattern. Flattening the *vorticity* gradient outside costs those regions eastward wind, and momentum has to go somewhere. It gathers at the one latitude where vorticity is not being passively mixed but actively stirred.

> [!pitfall] "Negative viscosity"
> Eddies strengthening a jet once looked like friction running backwards. There is no mystery: they mix (potential) vorticity *down* its gradient, as mixing should. Momentum is not the thing being mixed.

> [!pitfall] It must be irreversible
> If a wave passes and the parcels return, the wind returns too. A *lasting* push needs vorticity to be torn off and mixed: wave breaking. And the mixed gradient must be restored, which in the real atmosphere is the work of radiation on *potential* vorticity.

## 3. The same result from waves
### 3.1 Rossby waves
From GC04, a plane wave $\psi=A\cos(kx+ly-\omega t)$ on a uniform wind obeys

$$c=\frac\omega k=\bar u-\frac{\beta}{k^2+l^2}.\tag{GC7.3}$$

Relative to the air it always goes west; long waves go fastest.

| Zonal number at 45° | wavelength | $c-\bar u$ for $l=0$ |
|---|---|---|
| 1 | 28 300 km | −325 m s⁻¹ |
| 3 | 9 400 km | −36 |
| 5 | 5 700 km | −13 |
| 8 | 3 500 km | −5 |

Wave 5 in a 20 m s⁻¹ wind moves east at 7 m s⁻¹, as weather does. (The value for wave 1 is formal: at that scale the $\beta$-plane and the neglect of divergence both fail.)

### 3.2 Momentum flows against the wave
> [!derivation] Two signs to compare
> **Momentum flux.** $u'=-\partial_y\psi=Al\sin(\cdot)$, $v'=\partial_x\psi=-Ak\sin(\cdot)$, so
> $$\overline{u'v'}=-\tfrac12A^2kl .$$
> **Direction of travel of the wave's activity** is the group velocity
> $$G_y=\frac{\partial\omega}{\partial l}=\frac{2\beta kl}{(k^2+l^2)^2}.$$
> Both contain $kl$, with opposite signs. Hence
> $$\boxed{\overline{u'v'}\ \text{and}\ G_y\ \text{have opposite signs}}\tag{GC7.4}$$
> **From a source** waves must travel outward: $G_y>0$ to the north, $G_y<0$ to the south. So momentum flows southward on the north side and northward on the south side: **toward the source from both sides.**

> [!intuition] A crowd leaving a theatre walking backwards
> Rossby waves carry *westward* momentum with them: a region the waves enter is slowed. Sending out westward momentum leaves the sender with eastward.

**See it on a map.** Lines of constant phase satisfy $kx+ly=$ const. South of the source $kl<0$: troughs lean from south-west to north-east. North of it they lean from south-east to north-west. Together they make the banana shape of Figure GC7.1a. Whenever a weather map shows troughs leaning SW–NE in the subtropics, momentum is being carried poleward.

> [!derivation] Pseudomomentum: how much wind a wave costs
> **1.** Linearise about $\bar u(y)$: $\partial_t\zeta'+\bar u\,\partial_x\zeta'+\gamma v'=S'-D'$ with $\gamma=\beta-\bar u_{yy}$.
> **2.** Multiply by $\zeta'/\gamma$ and average:
> $$\frac{\partial P}{\partial t}=-\overline{v'\zeta'}+\text{sources}-\text{sinks},\qquad P=\frac{\overline{\zeta'^2}}{2\gamma}.$$
> **3.** Without sources or sinks, add (GC7.2): $\partial_t(\bar u+P)=0$. **Where a wave arrives, the wind drops by exactly $P$; when it leaves undamaged, the wind recovers.** For plane waves $-\overline{u'v'}=G_yP$.

> [!example] Worked example 2 · size and speed
> Zonal wave 5 at 45° ($k=1.11\times10^{-6}$ m⁻¹) with $l=-k$ and an rms $v'$ of 10 m s⁻¹:
> $\overline{u'v'}=+100$ m² s⁻², $G_y=-6.5$ m s⁻¹. The wave crosses 3000 km toward the equator in 5 days while the troughs carry momentum the other way. Real spectra are a mixture of tilts, so the mean flux is smaller.

### 3.3 Where waves die
A wave keeps its phase speed. As it moves equatorward the wind weakens until $\bar u=c$, the [[Critical Latitude]]. From (GC7.3), $l^2=\beta/(\bar u-c)-k^2\to\infty$: the wave is squeezed into ever finer strips and slows to a halt, and even the least friction, or breaking, destroys it there. There it deposits its westward momentum.

![[fig_gc07_momentum.png|900]]
*Figure GC7.1. (a) Streamfunction of a wave (zonal number 5, $c=4$ m s⁻¹) stirred in the shaded band on a jet of 22 m s⁻¹, solved numerically with weak damping: troughs bend back on both sides. (b) Its momentum flux (solid) converges on the source; the push on the mean wind (dashed) is eastward at the source and westward near the critical latitudes, ±2500 km for the slow wave and ±1800 km for the fast one. (c) A fully nonlinear simulation of two-dimensional flow on a β-plane, at rest initially, stirred at random around $y=0$ with no net push: colours, vorticity at the end; black line, mean zonal wind over the second half (dotted line: zero). An eastward jet stands at the spoon, with westward flow on both flanks. Non-dimensional units. Script `fig_gc07.py`.*

Two tests of the theory are contained in the figure. The integral of the push over all latitudes vanishes to rounding error, although nothing in the code imposes it. And the **slow** wave deposits its momentum farther from the source than the fast one. Observed spectra show the same: slower eddies carry their flux deeper into the tropics (Held 2000, Fig. 4). Zonal numbers 4–7 dominate.

## 4. From the upper troposphere to the ground
The convergence is at 200 hPa; the friction is at 1000 hPa. What connects them?

### 4.1 The Ferrel cell
> [!derivation] The Coriolis force as conveyor
> **1. Aloft**, steady state without friction: $f\bar v=\partial_y\overline{u'v'}$. In mid-latitudes the flux converges, so $\bar v<0$: air drifts **equatorward** aloft.
> **2. At the ground** friction balances Coriolis: $f\bar v_{\text{BL}}\,(\text{mass})=\bar\tau_s>0$: **poleward**.
> **3.** Mass closes the loop: rising near 60°, sinking near 30°. This is the Ferrel cell. Heat agrees: eddies cool the subtropics and warm high latitudes, which requires sinking there and rising here.

With example 1: $\bar v=-50/(2.5\times10^6\times10^{-4})=-0.2$ m s⁻¹ aloft, and a mass transport near the ground of $\tau_s/f=600$ kg m⁻¹ s⁻¹, $1.7\times10^{10}$ kg s⁻¹ round the globe. A *weak* cell, but it transfers all the momentum. The two eddy fluxes, of momentum and heat, both drive it (MIT 12.812, section 7).

### 4.2 The transformed view
The Ferrel cell nearly cancels against the eddies' own mass transport. A change of variables removes this double counting, and will be needed for the stratosphere.

> [!derivation] Transformed Eulerian mean and Eliassen–Palm flux
> **1.** Quasi-geostrophic zonal means (constant density for simplicity, $s=\partial_z\theta_0$):
> $$\partial_t\bar u=f\bar v-\partial_y\overline{u'v'},\qquad\partial_t\bar\theta+\bar ws=\bar Q-\partial_y\overline{v'\theta'} .$$
> **2.** Eddy heat flux and mean ascent appear together. Absorb the first into the second:
> $$\bar w^*=\bar w+\partial_y\Big(\frac{\overline{v'\theta'}}s\Big),\qquad\bar v^*=\bar v-\partial_z\Big(\frac{\overline{v'\theta'}}s\Big).$$
> Mass is still conserved, since the added parts cancel in $\partial_y\bar v^*+\partial_z\bar w^*$.
> **3.** Substitute:
> $$\boxed{\partial_t\bar u=f\bar v^*+\nabla\!\cdot\mathbf F,\quad\partial_t\bar\theta+\bar w^*s=\bar Q,\quad\mathbf F=\Big(-\overline{u'v'},\ \frac{f\,\overline{v'\theta'}}s\Big)}\tag{GC7.5}$$
> **4.** And $\nabla\!\cdot\mathbf F=\overline{v'q'}$: the eddies enter **only** through their flux of potential vorticity. This is (GC7.2) for a stratified atmosphere.

Now the heat flux appears as an *upward arrow* in $\mathbf F$. A storm growing by the mechanism of GC06 sends wave activity up from the ground, i.e. it carries eastward momentum **down**. That is the missing link. The mechanism is the lean of the waves: a pressure pattern tilted with height exerts a horizontal push (form drag) on the sloping surfaces of constant $\theta$, as wind pushes on a hill.

> [!intuition] Two steps in the life of a storm
> **Growth:** wave activity goes *up*; the upper wind slows, the surface wind strengthens. **Decay:** at jet level it turns *equatorward* and breaks; the slowing is spread into the subtropics. Net result: westerlies at the ground in mid-latitudes, less shear, drag on the subtropical upper air. The Hadley cell feels exactly this drag at its edge (GC03).

> [!connection] When eddies do nothing
> If waves are steady and frictionless and $\bar Q=0$, then $\bar w^*=\bar v^*=0$ and $\nabla\cdot\mathbf F=0$: no effect at all on the mean flow, however large the fluxes. This **non-acceleration theorem** says that waves matter only where they are created, dissipated or break.

## 5. Two kinds of jet
| | Subtropical jet | Eddy-driven jet |
|---|---|---|
| Maintained by | angular momentum of the [[Hadley Cell]] | convergence of eddy momentum |
| Latitude | Hadley edge, ~30° | storm tracks, ~45–50° |
| Vertical | shallow, strong shear, little surface wind | deep, reaches the ground |

> [!pitfall] Eddies do not "maintain" the upper-level wind as such
> Upper wind = surface wind + thermal wind. The eddy momentum flux fixes the **first**; the temperature gradient fixes the second (Held 2000, §1). A strong jet at 200 hPa is not by itself evidence of eddy driving. Look at the surface.

In the Southern Hemisphere in winter the two stand apart; over the North Atlantic too. Over the western Pacific in winter they merge into one very strong jet.

**How many jets?** Eddies organise themselves into one band per hemisphere on Earth because they are large. In models of faster-rotating planets the eddies shrink, and two or more bands of surface westerlies appear (Held 2000, §1).

## 6. The future of the jets
From these pieces we can list what warming does. The temperature contrast grows aloft and shrinks near the ground, and the stratification increases. The first and third favour a poleward shift of the jets, the second opposes it. IPCC AR6 (Ch. 4, §4.5.1.6) finds accordingly a strengthening and poleward shift of the Southern Hemisphere jet under high emissions, opposed in summer by the recovery of the ozone hole; changes under low emissions are small and not robust. In the north the picture depends on season and basin. Different models give different answers, sometimes of opposite sign. The chapter on circulation change (GC31) returns to this.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Stir the atmosphere, get a jet
> A wave is stirred in the shaded band and travels away.
>
> **Try:** Defaults: troughs lean SW-NE south of the band and NW-SE north of it; the push is eastward in the band and westward near the critical latitudes, about 2500 km away. Raise the phase speed to 10 m/s: the wave dies closer to its source, about 1800 km. Move the spoon south: the pattern follows it. Raise the zonal number to 9: short waves fade quickly away from the band, and less momentum comes from far away.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_stirred_jet.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_stirred_jet.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · The conservation law behind the arrows
> [!derivation] Wave activity
> **1.** Linear PV equation on a zonal flow: $\partial_tq'+\bar u\,\partial_xq'+v'\bar q_y=0$ (no sources).
> **2.** Multiply by $q'/\bar q_y$ and average over $x$:
> $$\frac\partial{\partial t}\underbrace{\left(\frac{\overline{q'^2}}{2\bar q_y}\right)}_{A}+\overline{v'q'}=0 .$$
> **3.** $\overline{v'q'}=\nabla\cdot\mathbf F$ (Taylor's identity in two dimensions). So
> $$\boxed{\frac{\partial A}{\partial t}+\nabla\cdot\mathbf F=\text{sinks}}\tag{GC7.D1}$$
> **4.** And the mean flow: $\partial_t\bar u=f\bar v^*+\nabla\cdot\mathbf F$. Add: $\partial_t(\bar u+A)=f\bar v^*+\dots$

This is the bookkeeping of the entire subject. $A$ is minus the momentum which a wave carries. While a wave *passes*, it borrows wind and gives it back. Where it *breaks* (sink), the loan is not repaid: the westerlies there are weakened for good, and in the source region strengthened for good. **A steady wave without sinks changes nothing** (non-acceleration theorem): Charney and Drazin 1961, not read.

> [!example] Worked example 3 · a storm's gift to the jet
> A wave packet with $v'=20$ m s⁻¹, wavelength 4,000 km: $\zeta'=kv'=3.1\times10^{-5}$ s⁻¹; $\bar q_y\approx2\beta=3.2\times10^{-11}$. $A=\overline{\zeta'^2}/2\bar q_y=\dfrac{4.9\times10^{-10}}{6.4\times10^{-11}}=7.7$ m s⁻¹. If the packet breaks in the subtropics, the westerlies there fall by about 8 m s⁻¹ over the region where it breaks and at the height where it breaks. A single packet! Six per month maintain the jet against friction.

## Going deeper II · How many jets does a planet have?
> [!derivation] The Rhines scale
> **1.** Two-dimensional turbulence shifts energy to larger and larger eddies (inverse cascade).
> **2.** When an eddy is so large that its own turning time $1/(uK)$ equals the period of a Rossby wave $K/\beta$, waves carry off the energy before the cascade can go on: $uK=\beta/K$:
> $$K_\beta=\sqrt{\beta/u},\qquad L_\text{jet}\approx\frac\pi{K_\beta}=\pi\sqrt{\frac u\beta}.\tag{GC7.D2}$$
> **3.** Earth: $u=15$ m s⁻¹: 3,000 km between a jet and the next minimum. In one hemisphere (10,000 km) there is room for one to two eddy-driven jets. Observed: one.
> **4.** Jupiter: $\beta$ at 45° is $3.6\times10^{-12}$ m⁻¹ s⁻¹; with $u=30$ m s⁻¹: 9,100 km from a jet to the next minimum; from equator to pole 110,000 km: room for about 6 jets per hemisphere. The photograph shows a similar number of bands.

In simulations by Kaspi and Showman (2015) this can be watched: at slow rotation *one* cell reaches almost to the pole, the jet is far poleward, temperatures are nearly equal, and the equator even rotates faster than the ground (superrotation). At fast rotation, more and more narrow jets. In Earth's own case subtropical and eddy-driven jets nearly merge.

## Going deeper III · Which way does the jet shift, and why is it hard?
> [!derivation] Phase speed as a handle
> Waves can go only as far as the latitude where $\bar u=c$. If warming increases the upper wind by $\delta u$ and phase speeds by less, waves break further *equatorward* or *poleward*?
> 1. Faster waves (larger $c$) meet their critical latitude sooner on the equatorward flank → deposition of easterly momentum moves poleward → jet moves poleward.
> 2. Longer waves are reflected on the poleward side more often → more equatorward propagation → jet moves poleward.
> 3. A narrower gradient at the ground (Arctic) pulls it *equatorward*.
>
> The first two are effects of the warm tropical upper troposphere, the third of the melting Arctic. In the south 1 and 2 (plus ozone) win; in the north all three pull in different directions, and the winter jet over the Atlantic hardly moves in the ensemble mean. (Mechanisms summarised from general knowledge; compare §6.)

> [!pitfall] Ensemble mean near zero ≠ no change
> If half of the models shift by +2° and half by −2°, the mean is zero and *no* model shows zero. This is a frequent misreading of maps with hatched regions.

## Going deeper IV · A jet from mixing alone, in numbers
"Eddies mix potential vorticity, not momentum" (GC04) sounds abstract. Here it is with numbers: no wave theory, only a stirred band.

> [!derivation] Stir a band and look at the wind
> **1.** Start at rest on a β-plane: PV is $q=\beta y$. Stir a band $|y|<L$ until $q$ is uniform there. Outside nothing changes.
> **2.** In the band $q=0$, so the change of vorticity is $\zeta=-\beta y$. For a zonal flow $\zeta=-\partial_yu$, hence
> $$u(y)=\tfrac12\beta\,(y^2-L^2)\quad\text{for }|y|<L,\qquad u=0\text{ outside.}$$
> (The constant follows from continuity at $y=\pm L$.)
> **3.** The stirred band has *easterly* wind, strongest in the middle, $-\frac12\beta L^2$. At $L=1000$ km: $-8$ m s⁻¹ at 45°.
> **4.** Integrate: the momentum of the band has decreased by $\frac23\beta L^3$. Mixing alone cannot destroy momentum. *So where is it?* It left the band with the waves that came in or went out. A band that is stirred by waves arriving from elsewhere loses momentum **to the region the waves came from**.
> **5.** There, where waves are generated, westerly momentum accumulates: the eddy-driven jet.

Steps 4 and 5 are the reason why it is wrong to think of a local exchange. PV mixing here is linked with acceleration *there*. The spoon of §2 does this carrying.

> [!pitfall] Diffusion with a negative sign?
> In the 1950s the observed flux of momentum into the jet was described as "negative viscosity". It is a correct description of the sign and an empty one of the cause: a negative viscosity in the equations would make every small ripple explode. Lorenz (1967) already treats the term with care: it says that kinetic energy goes from eddies to the mean flow, $C_K>0$ in the cycle of GC05, and this must be paid for from available potential energy. No free lunch: the storms take it from the temperature contrast and pass a small part on to the jet.

> [!example] What would mixing of the other candidates give?
> Take the belt from 20° to 60° and mix completely.
> | Mixed quantity | Wind at 60° after mixing | Verdict |
> |---|---|---|
> | $u$ | same everywhere | no jet at all |
> | angular momentum | about 340 m s⁻¹ | absurd |
> | PV | moderate, sharp jet at the poleward edge | as observed |

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Rossby Wave]], [[Potential Vorticity]], [[GC06 Baroclinic Instability]] · **Leads to:** [[GC08 Stationary Waves, Storm Tracks and Annular Modes]], the stratosphere (GC09), wind stress on the ocean (GC21) · **Concepts:** [[Eddy Momentum Flux]], [[Eliassen-Palm Flux]], [[Eddy-Driven Jet]], [[Critical Latitude]], [[Jet Streams]].

## Summary
> [!summary] Cheat sheet
> - $\bar\tau_s=-\partial_y\int\rho\,\overline{u'v'}\,\mathrm dz$: surface westerlies lie under the convergence of eddy momentum.
> - $\overline{v'\zeta'}=-\partial_y\overline{u'v'}$: mixing vorticity down-gradient pushes westward outside the stirring, eastward within.
> - $\overline{u'v'}=-\tfrac12A^2kl$, $G_y=2\beta kl/(k^2+l^2)^2$: opposite signs.
> - Waves deposit their westward momentum where they break, near $\bar u=c$.
> - Ferrel cell: aloft $f\bar v=\partial_y\overline{u'v'}$, below $\tau_s$; $\nabla\cdot\mathbf F=\overline{v'q'}$.

## Practice
1. A planet rotates backwards. Do its stirred latitudes get eastward or westward jets?
2. Find the stationary wavelength for $\bar u=15$ m s⁻¹, $l=0$, and its zonal number at 45°.
3. A trough in the northern subtropics leans from south-east to north-west. Which way does it carry momentum? Where might its source be?
4. In (GC7.2), show that $\int\bar u\,\mathrm dy$ is conserved, and that the *kinetic energy* of the mean flow is not. Where does its energy come from?
5. The surface westerlies are suddenly doubled while the eddies stay the same. What happens during the next days?
6. Why can't the Hadley cell alone give *surface* westerlies in a steady state outside itself?

> [!example]- Solutions
> 1. $\beta$ is defined by the planetary vorticity gradient. Reversed rotation reverses it; the vorticity flux outside the spoon reverses, and the jet is **westward** relative to our east, i.e. again *in the direction of rotation*. Jets by stirring are prograde.
> 2. $2\pi\sqrt{15/1.6\times10^{-11}}=6100$ km; 4.7.
> 3. $kl>0$: $\overline{u'v'}<0$, momentum equatorward, wave activity poleward: the source lies equatorward (for example tropical heating, GC29).
> 4. $\frac{\mathrm d}{\mathrm dt}\int\bar u=-[\overline{u'v'}]=0$. $\frac{\mathrm d}{\mathrm dt}\int\tfrac12\bar u^2=\int\overline{u'v'}\,\bar u_y\,\mathrm dy$, positive when the flux is up the gradient: it comes from the eddies, $C(K_E,K_M)$ of GC05.
> 5. Drag exceeds the convergence, so the wind decays until (GC7.1) holds again, within the friction time of a few days to a week.
> 6. Outside the cell there is no mean transport. With no eddies (GC7.1) gives $\tau_s=0$: calm at the ground. (Hide's theorem gives a related limit.)

### Longer problems
1. The torque of the surface westerlies: stress 0.08 N m⁻² between 35° and 60° N. What flux $\overline{u'v'}$ through 35° supplies it if none leaves at 60°?
2. How many eddy-driven jets does (GC7.D2) predict for an Earth rotating four times as fast (eddies of 8 m s⁻¹)?
3. A Rossby wave train leaves the jet to the south and is completely reflected. Does the jet change?

> [!example]- Solutions to the longer problems
> **1.** Width 2,780 km × 0.08 = $2.2\times10^5$ N m⁻¹ (ignoring convergence of meridians). $\int\rho\overline{u'v'}dz$; over a layer of 4,000 kg m⁻²: 56 m² s⁻². Observed maxima at 200–300 hPa: 60–80.
>
> **2.** $\beta$ ×4: $L=\pi\sqrt{8/6.4\times10^{-11}}=1,100$ km; 10,000/2,200 = 4–5 jets per hemisphere.
>
> **3.** Momentum is carried away and brought back; with total reflection and no dissipation there is no net change (non-acceleration). Only absorbed or breaking waves count.

### Problems on the book sections
1. A band of half-width 700 km is stirred at 45°. Easterly wind in its middle?

> [!example]- Solutions
> **1.** $\frac12\beta L^2=\frac12\times1.62\times10^{-11}\times4.9\times10^{11}=4.0$ m s⁻¹.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–3, two-step picture, §5 pitfall, multiple jets | Held 2000, WHOI GFD lectures, §§1, 2 and 4 (pp. 1–14, 24–27) |
| observed flux and torques | MIT OCW 12.812, section 3 (pp. 8–10), reporting Peixoto & Oort and Newton (originals not read) |
| §4.1 | MIT OCW 12.812, section 7 (pp. 10–14) |
| §4.2 | standard; derived here |
| §5 table, regional remarks | general knowledge, not sourced here |
| §6 | IPCC AR6 WGI Ch. 4, §4.5.1.6.2 and following (PDF pp. 52–54) |
| numbers, Figure, tests | `scripts/fig_gc07.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Mixing of PV against momentum and angular momentum; "negative viscosity" | Randall 2004, §10.7, pp. 373–376; Lorenz 1967, ch. V, pp. 98–111; stirred-band calculation derived here |
