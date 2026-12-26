---
title: GC08 Stationary Waves, Storm Tracks and Annular Modes
aliases: [GC08, Why climate depends on longitude, Stationary waves chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC08
part: A
by: [paper, report, lecture-notes, own-notes]
status: draft
prereq: ["[[GC07 Eddy Momentum Fluxes, Rossby Waves and Jets]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/lecture-notes, src/own-notes, status/draft]
---
# GC08 · Stationary Waves, Storm Tracks and Annular Modes

◀ [[GC07 Eddy Momentum Fluxes, Rossby Waves and Jets]] · [[Global Circulation - Course Map|Course Map]] · [[GC09 The Stratosphere - Brewer-Dobson, QBO and Sudden Warmings]] ▶

> [!key] After this chapter you can
> - explain why places on the same latitude have different climates, by **Rossby waves that stand still**,
> - derive the response to a mountain, its **resonance**, and why a trough stands downstream of Tibet and the Rockies,
> - say why wave trains follow **great circles** and die where the wind vanishes,
> - explain why heating works differently in the tropics (air rises) and in mid-latitudes (air is replaced from the side),
> - describe **annular modes** and the NAO as a wandering jet, and why the wandering is slower than the storms that cause it,
> - state what is known and not known about **blocking**.

So far the Earth was the same at every longitude. London (51° N) and the Labrador coast (53° N) are not. The zonal mean would be nearly the same without mountains and continents: the two hemispheres, with very different surfaces, have similar mean winds. Longitude enters as a *deviation*, and the deviation has its own theory.

## 1. A wave that stands still
> [!derivation] Which wave can be stationary?
> **1.** From (GC7.3), $c=\bar u-\beta/K^2$ with $K^2=k^2+l^2$.
> **2.** Set $c=0$. The westward drift of the wave exactly cancels the wind that carries it:
> $$\boxed{K_s=\sqrt{\beta/\bar u}}\tag{GC8.1}$$
> **3.** This needs $\bar u>0$. **In easterlies there are no stationary Rossby waves.** The tropics are therefore cut off from waves that are fixed to the ground.
> **4.** Direction of energy. For $l=0$ the group velocity along $x$ is $\partial_k(\bar uk-\beta/k)=\bar u+\beta/k^2=2\bar u$ at $K_s$: energy runs **eastward at twice the wind speed**, although no crest moves. The wave train appears *downstream* of its source.

For $\bar u=15$ m s⁻¹, $2\pi/K_s=6100$ km on the $\beta$-plane.

> [!intuition] The standing wave behind a stone
> A stone in a brook makes a ripple pattern that stands still while water rushes through it. The stone picks, from all possible waves, the one that swims upstream exactly as fast as the water flows down.

> [!note] Which wind is $\bar u$?
> The wind grows with height, but the pattern stands as one piece: the *external mode*. Its low pressures are cold and its high pressures warm, so it strengthens upward and is largest near the tropopause. The formula works with the wind at an "equivalent barotropic level", for typical conditions a little above one scale height (Held, Ting and Wang 2002, §4a).

## 2. Air over a mountain
### 2.1 The resonance
> [!derivation] A channel with a ridge (after Charney and Eliassen)
> **1.** Layer depth $H$, ridge $h\ll H$. PV conservation (GC4.3) for small amplitudes: $\zeta'+\beta y+fh/H$ is carried by the wind.
> **2.** Steady state, mean wind $\bar u$, weak friction $r$ on the vorticity:
> $$\bar u\,\partial_x\Big(\nabla^2\psi+\frac{fh}H\Big)+\beta\,\partial_x\psi=-r\nabla^2\psi .$$
> **3.** For $\psi,h\propto e^{ikx}\sin ly$ divide by $ik\bar u$:
> $$\boxed{\psi=\frac{fh/H}{K^2-K_s^2-i\varepsilon},\qquad\varepsilon=\frac{rK^2}{k\bar u}}\tag{GC8.2}$$
> **4. Read the three cases.**
> - $K>K_s$ (short wave, strong wind): $\psi$ in phase with $h$: **ridge over the mountain**. Relative vorticity dominates.
> - $K<K_s$ (long wave, weak wind): $\psi$ opposite to $h$: **trough over the mountain**. $\beta$ dominates.
> - $K=K_s$: resonance, $\psi=i\,fh/(H\varepsilon)$: a quarter wavelength shift, ridge **upstream**, trough **downstream**, amplitude limited only by friction.

![[fig_gc08_stationary.png|900]]
*Figure GC8.1. (a) Height anomaly (red high, blue low) forced by one smooth mountain (circles: 500 and 1500 m; 2 km high) in a uniformly super-rotating atmosphere, 15 m s⁻¹ at the equator: linear barotropic equation on the sphere, damping 10 days. (b) The same mountain in winter-like winds (32 m s⁻¹ at 32° N, easterly between the dashed lines). (c) Equation (GC8.2) for a ridge of 500 m at 45°, $l=\pi/4000$ km, damping 5 days. (d) Autocorrelation of the toy jet of §5. Script `fig_gc08.py`; solution (a) agrees with an independent spherical-harmonic one to about 1 part in 10⁴.*

> [!example] Worked example 1 · planetary numbers
> At 45° with $l=\pi/4000$ km, waves 2, 3, 4 are resonant at $\bar u=20$, 15, 11 m s⁻¹. With $h=500$ m, $H=8$ km and 5 days of damping the amplitude at resonance is 314, 277, 211 m. Observed January waves are of this order. Real winds (10–25 m s⁻¹) sit **across** the resonances. So the response depends sensitively on the wind, but, because damping is strong, without the wild jumps that a weakly damped model would show.

> [!connection] Mountains brake the atmosphere
> When the ridge stands upstream and the trough downstream, pressure is higher on the *west* slope. The mountain is pushed east, the air west. This **form drag** is the mountain torque of GC07 §1, and in northern mid-latitudes supplies about half of what is needed.

### 2.2 On the sphere
Figure GC8.1a shows two facts that a channel hides.

**Great circles.** For uniform super-rotation the rays of stationary waves are exactly great circles (Hoskins and Karoly 1981, as reported by Held et al. 2002). The train splits downstream: one branch goes straight for the equator, the other first poleward and then over into the tropics. In my solution the waves gather again near the point *opposite* the mountain (30° S, 180° away), as great circles must. Uniform super-rotation has one total wavenumber for all directions, $n(n+1)=2(\Omega+\alpha)/\alpha$: here $n=7.5$, a wavelength of 5000 km.

**Absorption.** With realistic winds (b) the tropics have easterlies. The trains end at the zero-wind line, the [[Critical Latitude]] of a wave with $c=0$. In the calculation the disturbance in the southern subtropics is 0.4 % of that in northern mid-latitudes, against 70 % in case (a). On the way, SW–NE tilt gives a poleward momentum flux of up to 15 m² s⁻², at 23°.

> [!verify] Absorbed or reflected?
> Linear damped theory says absorbed. A non-linear theory without friction says **reflected**: a wave that has mixed all vorticity gradient near the critical latitude finds nothing more to mix. Held et al. argue for absorption in the real atmosphere: transient eddies and the Hadley cell keep rebuilding the gradient, and the observed stationary flux of momentum is poleward, which requires equatorward-going waves not to return. A note added in proof reports clear reflection in one model with a strong winter Hadley cell. Not closed.

## 3. Heating
### 3.1 Two ways to get rid of heat
Zonal departures obey roughly $\bar u\,\partial_xT'+v'\partial_y\bar T+w'\,s=Q'$. Which term balances the heating?

| | Tropics | Mid-latitudes |
|---|---|---|
| Balance of $Q'$ | $w's$: air **rises** and cools | advection: **other air comes in** |
| Why | small $f$: no temperature contrast can be held | winds strong, contrasts large |
| Heat source is | deep (cumulonimbus) | shallow (over warm currents) |
| Low-level pressure | low at/west of the source | low **downstream** (east) of it |

> [!derivation] Why the low lies east of mid-latitude heating
> If zonal advection balances: $\bar u\,\partial_xT'=Q'$. Air warms as long as it is over the source. The *maximum temperature* is at its downstream end. By hydrostatics warm shallow air means low surface pressure. Hence the Aleutian and Icelandic lows are found toward the eastern side of the warm-current regions, not over their hottest point.

### 3.2 What makes the observed waves?
Held et al. forced a stationary-wave model with observed January heating, orography and eddy fluxes, and removed them one by one. For the upper troposphere in northern winter:

- **Extratropical heating** forces the largest part of the eddy streamfunction outside the tropics; orography is second. The trough off Asia forced by Tibet is only **30 %** of the observed one. (In terms of $v'$, which emphasises small scales, mountains count for more.)
- **Tropical heating** alone is small, but its effect grows strongly when mountains and other heating are already present. The parts do *not* add.
- **Transient eddies** contribute only modestly to the upper-level waves, and hardly at all to the low-level lows.

> [!pitfall] "The Icelandic Low is a graveyard of cyclones, therefore cyclones make it"
> Storms do go there to die. But in this decomposition the climatological lows come from heating and orography. The authors remark how strongly this disagrees with a synoptician's intuition.

> [!pitfall] "x per cent due to mountains"
> Such numbers depend on the order of removal, on the surface wind chosen, and on the fact that the heating itself would change if the mountains went. Other studies of the same kind find mountains and heating comparable.

Heat transport shows how different the seasons are. The correlation of $v$ and $T$ in stationary eddies is about **0.47 in January** and **−0.18 in July** (MIT 12.812, section 6): the winter wave is an efficient carrier, the summer one, a set of monsoon highs and lows, carries nothing poleward.

## 4. Storm tracks
Storms grow where $f\Lambda/N$ is large (GC06). Stationary waves make this local: downstream of the troughs off Asia and North America, the temperature contrast between cold continent and warm current is sharpest. There the two northern storm tracks begin; they reach their greatest strength *farther downstream*, because growth takes a day or two while the storm is carried 1000 km a day.

> [!intuition] Surf on a beach
> The wind may be strongest far out, but the breakers are highest where the waves have had time to grow.

The ring of storms in the south is more continuous, because few mountains and coasts disturb it.

Storms feed back: they carry heat *down* the gradient and so weaken it. Surface heat flux from the ocean restores it within a day or so. This is one reason why the **Gulf Stream front** anchors a storm track: GC30 will show the evidence.

## 5. The jet wanders
### 5.1 Annular modes
Take maps of sea-level pressure, and ask which single pattern explains most of the month-to-month variance. In each hemisphere it is a seesaw between high and mid-latitudes, with low pressure over the pole when the belt around it is high. It describes a **shift of the eddy-driven jet**.

| Mode | Seesaw | Positive phase |
|---|---|---|
| Southern Annular Mode (SAM) | Antarctica ↔ ~40° S | jet farther south; Antarctica cold |
| Northern Annular Mode (NAM) | Arctic ↔ mid-latitudes | polar low deep |
| North Atlantic Oscillation (NAO) | Iceland ↔ Azores | jet and storm track farther north; mild wet northern Europe, dry Mediterranean |

NAO and NAM are so highly correlated that AR6 often treats them as one. Whether the NAM is a physical mode or a statistical blend of two regional ones is still debated.

### 5.2 Why is it slow?
Storms live for days. The jet position they push about remembers for weeks. A simple model shows how.

> [!derivation] Red noise with feedback
> **1.** Let $z$ be the displacement of the jet. By (GC7.1), eddy momentum flux $m(t)$ pushes it and friction restores it: $\dot z=m-z/\tau$, $\tau\approx6$ days.
> **2.** If $m$ is random, $z$ has autocorrelation $e^{-t/\tau}$: slower than the storms, as a heavy ball is slower than the kicks.
> **3.** But storms grow where the jet is. If the jet moves poleward the storm track moves along and its momentum convergence with it: $m=bz+\text{noise}$. Then
> $$\dot z=\text{noise}-\Big(\frac1\tau-b\Big)z,\qquad\boxed{\tau_{\text{eff}}=\frac{\tau}{1-b\tau}}\tag{GC8.3}$$
> **4.** With $b=0.07$ d⁻¹, $\tau_{\text{eff}}=10.3$ days, and the variance of *monthly* means is 2.5 times larger (simulation: 10.2 days).

> [!connection] A dangerous slowness
> The fluctuation–dissipation argument says: a system that returns slowly from random pushes also responds strongly to steady ones. A steady push $F$ displaces the jet by $F\tau_{\text{eff}}$. Models in which the jet wanders too slowly may therefore exaggerate its response to warming. The [[GC02 The Hadley Cell - Held and Hou's Theory|mean state]] bias and the forced response are linked. (General argument; not sourced here.)

### 5.3 Forced or free?
Mostly free: internal variability dominates the NAO on all time scales up to decades. Two forced signals stand out.
- **SAM** became more positive during the second half of the 20th century, mainly in summer; the increase slackened after about 2000 as the influence of ozone weakened (AR6 Annex IV).
- **Stratosphere.** Weak or broken polar vortices are followed by a negative NAM at the ground for weeks. This gives some predictability: GC09.

## 6. Blocking
Sometimes the flow stops altogether. A large anticyclone sits on the poleward side of the jet, storms are steered around it, and the weather is the same for a week or more: cold spells in winter, heatwaves in summer. Frequent places are the Euro-Atlantic sector and the North Pacific; in the south there is one region, in the Pacific.

What we can say from theory: a block is a patch of low PV carried far poleward and cut off (GC04). It holds itself against the mean wind because its own circulation drifts west by the Rossby effect; passing storms feed it with more low-PV air on its western side. There is **no accepted complete theory** of when a block begins.

Climate models are better at blocking when their resolution is finer, but Euro-Atlantic blocking remains underestimated even at very high resolution, and blocks end too early; AR6 found no improvement in persistence from CMIP5 to CMIP6. This limits what one can say about future heatwaves and cold spells.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: A mountain and the wind: resonance of the standing wave
> Air crossing a ridge bends north or south to keep its potential vorticity.
>
> **Try:** Defaults (zonal number 3, 15 m/s): near resonance, 277 m, the high a quarter wavelength upstream. Go to 40 m/s: smaller, and the high sits over the mountain. Go to 6 m/s: a low sits there instead. Then lengthen the damping time to 30 days and see how narrow the resonance becomes.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_mountain_wave.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_mountain_wave.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: Paths of Rossby waves
> Rays of stationary Rossby waves from a tropical source through a jet you can shape: which waves reach the pole, which are turned back.
>
> **Try:** With the default wind only the longest waves (1 and 2) pass 60°N. Lower the subtropical jet to 15 m/s: the refractive number rises and wave 3 also gets much further north. Move the source down to 5°N: the easterlies there let no stationary wave out.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_rays.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_rays.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Close to resonance
(GC8.2) has a pole at $K=K_s$. How close to it is the real atmosphere?

> [!derivation] Response and damping
> **1.** Amplitude $|\psi|=\dfrac{fh/H}{\sqrt{(K^2-K_s^2)^2+\varepsilon^2}}$. At resonance it is limited only by friction: $\psi_\text{max}=\dfrac{fh}{H\varepsilon}$, $\varepsilon=rK^2/k\bar u$.
> **2.** With $r=1/(5\ \text d)=2.3\times10^{-6}$ s⁻¹, $\bar u=15$, $k=3/(a\cos45°)=6.7\times10^{-7}$, $K^2=1.1\times10^{-12}$ (with $l\approx8\times10^{-7}$): $\varepsilon=2.5\times10^{-13}$. $K_s^2=1.07\times10^{-12}$.
> **3.** So wavenumber 3 is *near resonance*; $\varepsilon/K_s^2\approx0.23$: amplification about 4 compared with a wave far off.
> **4.** Phase: below resonance ($K<K_s$) ridge over the mountain; above it, trough. At resonance the trough lies a *quarter wavelength downstream*: exactly the pressure pattern which exerts the greatest drag on the mountain.

This makes stationary waves *sensitive*: a wind stronger by 10 % moves $K_s$ by 5 %. It also explains why models with slightly wrong jets have very wrong stationary waves.

> [!example] Worked example 2 · what do they transport?
> Stationary wave with rms values $v'=5$ m s⁻¹ and $T'=4$ K and correlation 0.5 at 50° N in winter: $\overline{v'T'}=10$ K m s⁻¹. Heat: $c_p\,\overline{v'T'}\,p_s/g\times2\pi a\cos\varphi=1004\times10\times10^4\times2.6\times10^7=2.6$ PW if it held in the entire column; about a half of it does: **1.3 PW**. In northern winter stationary waves contribute about as much as travelling storms; in the south almost nothing. The two hemispheres solve the same energy problem with different tools.

## Going deeper II · What the memory of the jet tells about its future
> [!derivation] Fluctuation and response
> **1.** (GC8.3) with an external push $f$: $\dot z=\text{noise}+f-z/\tau_\text{eff}$. In the mean $\bar z=f\,\tau_\text{eff}$.
> **2.** So the *forced* shift is proportional to the *memory of the free* fluctuation. One can estimate the first from the second.
> **3.** Many models have an annular mode with too long a memory: 20 instead of 10 days in the south. If this were all, their response to CO₂ and ozone would be too large by a factor two.

This is the fluctuation–dissipation theorem of statistical physics, applied to a jet. It is qualitatively confirmed across models (they do scatter along a line), quantitatively less certain, since more than one mode is involved.

## Going deeper III · Reading two papers
**Held, Ting and Wang (2002).** A review with a point of view. The mean flow and the stationary waves are treated separately because the *ground* breaks the symmetry only for the latter, and because their theory needs much less knowledge about storms. The main tool: a nonlinear steady model in which one source after the other is switched on (mountains, heating, fluxes by transients). Main messages: heating accounts for the larger part, but heating and mountains do *not add linearly*; the strong response to heating changes the wind that strikes the mountains. And their closing recommendation: use general circulation models *and* simple models together, neither alone.

**Cohen et al. (2020).** Does the warm Arctic make winters in the middle latitudes harsher? The title says it: "Divergent consensuses".
| For a strong link | Against |
|---|---|
| mostly studies of *observations* | mostly *model experiments* |
| less ice in the Barents–Kara Sea → blocking near the Urals → weaker polar vortex → cold spells | response weak, or even: export of extra heat, milder winters |

The authors propose coordinated experiments with prescribed ice loss as a way out, and allow for the possibility that the link is *intermittent*: sometimes there, often not.

> [!intuition] Why both camps can be honest
> Observations: correlation, 40 winters, direction of causality unclear (blocking brings warm air into the Arctic *and* cold to Asia). Models: causality clear, but they may react too weakly to the surface ([[GC30 Mesoscale Air-Sea Interaction|GC30]]). Neither can refute the other by itself. Use the test of [[GC25 Stochastic Climate and Local Air-Sea Coupling|GC25]]: heat flux from ice-free water into the air *before* the event speaks for the sea as cause; heat flux into the water speaks for the wind.

## Going deeper IV · Which waves do the work?
Maps of the upper troposphere show waves of all sizes. Split the transport by zonal wavenumber (how many waves fit round a latitude circle) and ask who carries what. Randall reproduces the answer of Wiin-Nielsen and colleagues for January 1962: nearly all eddy transport of heat and momentum comes from wavenumbers **below 10**, that is wavelengths above 2000–3000 km in middle latitudes, with a large part from the very longest.

> [!derivation] Why long waves are such good carriers
> **1.** The heat flux of a wave is $\overline{v'T'}=\frac12\,\hat v\,\hat T\cos(\text{phase shift})$.
> **2.** Air moving with speed $\hat v$ in a wave of wavenumber $k$, relative to which the mean wind blows at $U-c$, is displaced north and south by $\hat\eta=\hat v/\big(k(U-c)\big)$. The temperature it brings is $\hat T=\hat\eta\,|\partial_y\bar T|$.
> **3.** So for a given strength of wind the flux goes as
> $$\overline{v'T'}\propto\frac{\hat v^2}{k\,(U-c)}\,\Big|\frac{\partial\bar T}{\partial y}\Big| .$$
> Long waves (small $k$) and waves that travel nearly with the wind (small $U-c$) move air further before turning it back.
> **4.** Stationary waves have $c=0$ and a large $U-c$, but the smallest $k$ and in winter a large $\hat v$. That is why they matter in the northern winter and hardly anywhere else.

> [!pitfall] "Weather is a flea on the back of the circulation"
> This is Randall's phrase for synoptic waves, and it is too hard on them. One month of data cannot separate the ultra-long waves that stand still from those that move, and numbers 5–8, the storms, carry most of the *transient* part, which dominates in the southern hemisphere and in the annual mean (GC01). What is right: thunderstorms and fronts, with wavenumbers above 15, contribute almost nothing to the *poleward* transport. Their job is vertical.

## Going deeper V · How strong can a resonant wave become?
*Going deeper I* asked how close to resonance we are. The amplitude at resonance has a simple form that shows what limits it.

> [!derivation] At resonance friction is all that counts
> **1.** Shallow layer of depth $H$, mean wind $U$, Rayleigh friction $r$, mountain of height $\hat h_T$ and total wavenumber $K$. The stationary response is
> $$\hat h=\frac{\hat h_T}{\lambda^2\Big(K^2-K_s^2-i\,\dfrac{rK^2}{kU}\Big)},\qquad K_s^2=\frac\beta U,\quad \lambda^2=\frac{gH}{f^2}.\tag{GC8.B1}$$
> **2.** Far from resonance friction is irrelevant: $K>K_s$ (short waves) gives a *ridge* over the mountain, $K<K_s$ a *trough*. The sign flips.
> **3.** At $K=K_s$: $\hat h=i\,\hat h_T\,\dfrac{kU}{\lambda^2rK_s^2}=i\,\hat h_T\,\dfrac{kU^2}{\lambda^2r\beta}$. The $i$ means a quarter wavelength: the **trough lies downstream of the mountain**, where wind and pressure push hardest against the slope. That is the largest possible mountain torque.
> **4.** One Rossby wave needs the time $1/r\sim5$–10 days of damping to pass round the globe and meet itself. With realistic damping it has forgotten most of its phase. True resonance is therefore rare; a broad maximum remains.

With this one-layer model Charney and Eliassen reproduced in 1949 the troughs over East Asia and eastern North America at 45°N remarkably well. The success was partly luck: heating contributes as much in reality (§3), and a channel along one latitude keeps waves in that would in fact leave for the tropics (GC29). A model may be right for a mixture of right and wrong reasons, and only a test with one ingredient removed can show it.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Rossby Wave]], [[Critical Latitude]], [[Eddy-Driven Jet]] · **Leads to:** [[GC09 The Stratosphere - Brewer-Dobson, QBO and Sudden Warmings]], Gill response (GC11), decadal variability (GC28), teleconnections (GC29) · **Concepts:** [[Stationary Wave]], [[Annular Mode]], [[North Atlantic Oscillation]], [[Atmospheric Blocking]], [[Storm Tracks and Eddy Fluxes]] · **Across subjects:** resonance and phase of a damped driven oscillator ([[Waves - Course Map]]).

## Summary
> [!summary] Cheat sheet
> - Stationary: $K_s=\sqrt{\beta/\bar u}$; only in westerlies; energy goes downstream at $2\bar u$.
> - Mountain: $\psi=(fh/H)/(K^2-K_s^2-i\varepsilon)$. Ridge over it (short), trough over it (long), quarter-wave shift at resonance.
> - Great-circle paths; absorbed near $\bar u=0$.
> - Tropical heating → ascent; mid-latitude heating → advection, low downstream.
> - Northern winter waves: heating first, mountains second, strongly interacting.
> - Annular modes: jet shifts; eddy feedback stretches their memory, $\tau/(1-b\tau)$.

## Practice
1. Show that at resonance the phase lag of (GC8.2) is that of a damped oscillator driven at its natural frequency.
2. The wind over a ridge ($n=3$, §2 numbers) increases from 10 to 25 m s⁻¹. How do amplitude and position of the ridge change?
3. Why can El Niño, which sits in the easterlies, send stationary waves to North America at all?
4. Summer winds at 45° N are about half the winter ones. What happens to $K_s$ and to the balance of forcing?
5. With $\tau=6$ d, what $b$ gives an e-folding time of 20 days? What would happen at $b=1/\tau$?
6. In Figure GC8.1a, why does the pattern refocus 180° away?

> [!example]- Solutions
> 1. $x=F/(\omega_0^2-\omega^2-i\gamma\omega)$: same form with $K_s\to\omega$, $K\to\omega_0$; at resonance the response is $90°$ out of phase.
> 2. At 10 m s⁻¹ $K<K_s$: trough near the mountain, amplitude about 100 m. Maximum 285 m near 16 m s⁻¹ with the ridge upstream. At 25: 152 m, ridge 19° of phase upstream of the crest.
> 3. The heating's *outflow* at upper levels extends into the subtropics, where the wind is westerly and the absolute vorticity is large. The vorticity source lies there (Rossby wave source, Held et al. §6a), and the train starts from it.
> 4. $K_s$ grows by $\sqrt2$: shorter stationary waves. Orographic forcing, proportional to the low-level wind, weakens; land–sea heating reverses sign.
> 5. $b=1/6-1/20=0.117$ d⁻¹. At $b=1/\tau$ no restoring force remains: $z$ performs a random walk, and the jet has no preferred latitude.
> 6. All great circles through a point meet again at its antipode.

### Longer problems
1. What wind makes wavenumber 2 at 50° N stationary ($l=0$)?
2. An index has a memory of 10 days. By how much does its *seasonal mean* (90 days) fluctuate relative to the daily values, without any external cause?
3. With feedback $b=0.05$ per day and $\tau=10$ days, what is the memory? How does the forced response change if a model has $b=0.07$?

> [!example]- Solutions to the longer problems
> **1.** $k=2/(a\cos50°)=4.9\times10^{-7}$ m⁻¹; $\bar u=\beta/k^2=1.47\times10^{-11}/2.4\times10^{-13}=61$ m s⁻¹. Too much. With $l$ comparable to $k$: 30 m s⁻¹, plausible at the jet level.
>
> **2.** Variance of the mean ≈ $2\tau/T=20/90=0.22$; standard deviation 0.47 of the daily one. Half of a 'NAO winter' may be pure chance.
>
> **3.** $\tau_\text{eff}=10/(1-0.5)=20$ days. Model: $10/0.3=33$: response 1.7 times too large.

### Problems on the book sections
1. With $U=15$ m s⁻¹ at 45°, for which wavelength does resonance occur if the wave has no structure in latitude?

> [!example]- Solutions
> **1.** $K_s=\sqrt{1.62\times10^{-11}/15}=1.04\times10^{-6}$ m⁻¹: 6000 km, wavenumber 4 to 5 at 45° (circumference 28,300 km).

## Provenance
| Part | Source (read for this note) |
|---|---|
| opening argument, §1 note, §2.2, §3 | Held, Ting & Wang 2002, *J. Climate* 15, 2125–2144 (§§1–8) |
| §2.1 | standard (Charney & Eliassen 1949, original not read); derived here |
| mountain torque; $v$–$T$ correlations | MIT OCW 12.812, sections 3 and 6 |
| §5.1, 5.3 | IPCC AR6 WGI Annex IV, pp. 2156–2161 |
| §6 models, regions | IPCC AR6 WGI Ch. 3, §3.3.3.3 |
| §4, §5.2 values of $\tau$ and $b$, §6 mechanism, table in §3.1 (low-pressure row for the tropics) | general knowledge or illustrative, not sourced here |
| numbers, Figure | `scripts/fig_gc08.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Transport by wavenumber, January 1962 | Randall 2004, §8.3–8.4, p. 260 and Fig. 8.8 (after Wiin-Nielsen et al. 1963, not read); flux estimate derived here |
| Forced wave with friction, resonance | Randall 2004, §8.4, pp. 260–265 (eqs. 8.45–8.70); interpretation of phase and limits derived here; Charney & Eliassen 1949 not read |
