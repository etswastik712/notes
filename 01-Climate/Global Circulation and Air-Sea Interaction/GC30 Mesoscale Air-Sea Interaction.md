---
title: GC30 Mesoscale Air-Sea Interaction
aliases: [GC30, Mesoscale coupling chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC30
part: E
by: [paper, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[GC22 The Thermocline and Mesoscale Eddies]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC30 · Mesoscale Air–Sea Interaction

◀ [[GC29 Teleconnections]] · [[Global Circulation - Course Map|Course Map]] · [[GC31 The Circulation under Warming]] ▶

> [!key] After this chapter you can
> - explain why wind is *stronger over warm* water at 100 km scale, while at 5000 km it is the reverse,
> - describe two mechanisms, vertical mixing and pressure, and their different fingerprints,
> - show that the Gulf Stream reaches up to the tropopause,
> - explain how wind kills eddies, and why the grid of a climate model matters.

## 1. A sign that changes
For decades satellites and ships gave: strong wind ↔ cold water. Clear: wind cools (GC25). With the radar satellite QuikSCAT (25 km resolution) from 1999 the opposite was seen at scales of 10–1000 km: **strong wind over warm water**, along the Gulf Stream, Kuroshio, Agulhas, Southern Ocean and the wavy edge of the Pacific cold tongue. Here the sea leads.

## 2. Two mechanisms
> [!derivation] Mixing of momentum
> **1.** Air at 10 m is slowed by the surface; at 500 m it is faster.
> **2.** Over warm water the boundary layer becomes unstable (GC15): turbulence brings fast air down. Wind at 10 m increases; over cold water the layer is stable and decouples.
> **3.** Therefore *wind anomaly follows SST*, about 0.3 m s⁻¹ per K. (The direct effect of stability on the drag coefficient is small in comparison.)
> **4.** Fingerprint: wind blowing *across* isotherms, from cold to warm, accelerates: divergence. Blowing *along* a front, it is faster on the warm side: curl.
> $$\nabla\cdot\boldsymbol\tau\propto\text{downwind SST gradient},\qquad\operatorname{curl}\boldsymbol\tau\propto\text{crosswind SST gradient}.\tag{GC30.1}$$

> [!derivation] Pressure
> **1.** Warm water makes the boundary layer warm and light: surface pressure falls by some tenths of hPa (GC11: hydrostatics).
> **2.** Friction balances the pressure gradient: air flows to the low. Convergence is proportional to the *Laplacian* of pressure, and so to $-\nabla^2T$.
> **3.** Fingerprint: convergence **on the warm side** of the front, regardless of wind direction.

Both act. Under strong cross-front winds air passes too fast for pressure to adjust; mixing dominates. In the long-term mean over the Gulf Stream, where winds change, pressure wins: Minobe et al. (2008) find that convergence resembles $\nabla^2p$ with correlation 0.70, and also the pattern of $-\nabla^2T$.

> [!example] Worked example 1 · what one kelvin does to the stress
> 0.3 m s⁻¹ more at 10 m s⁻¹: $2\rho_aC_DU\,\delta U=0.0086$ N m⁻²; at 5 m s⁻¹ half as much. This is one reason why the coupling is stronger in winter: Chelton and Xie quote a factor of 5 for Gulf Stream and Kuroshio, 2 for the Southern Ocean.

## 3. The Gulf Stream up to the tropopause
Minobe and co-authors made the decisive test: an atmospheric model over real SST, and over *smoothed* SST.
- Observed: a narrow rain band meanders with the warm flank of the Gulf Stream where SST exceeds 16 °C.
- Model with the front: the band is there. With smoothed SST: it disappears.
- Ascent peaks at 850–700 hPa but is visible to 300 hPa; divergence above, cold cloud tops.

Mean convergence means: more frequent and stronger fronts and lows there, not a permanent wall of cloud. Latent heat released high up can send planetary waves (GC29): a path from ocean currents to distant weather.

> [!intuition] Why the front, and not only the warmth
> Large-scale warm anomalies of the extratropical ocean act weakly: older models gave 20 m of height at 500 hPa per 1 K, smaller than natural differences from winter to winter (50 m). A sharp front replenishes the temperature contrast of the *air* above, each time after a storm has erased it; it anchors the storm track (GC08).

![[fig_gc30_mesoscale.png|980]]
*Figure GC30.1. An anticyclonic warm eddy (20 cm high, 1 K warm, 80 km) under 8 m s⁻¹ westerly wind. (a) Ekman upwelling because stress depends on wind minus current; (b) because the wind is stronger over warm water. (c) $-\nabla^2T$ of a front of 80 km width, seen by different grids. Script `fig_gc30.py`.*

## 4. What the eddy gets back
> [!derivation] The wind as a brake
> **1.** Stress depends on the *difference* $\mathbf U-\mathbf u$. On the side where the eddy runs with the wind the stress is smaller, against it larger.
> **2.** Sum over the eddy: the wind does **negative work** on it, $P=\oint\delta\boldsymbol\tau\cdot\mathbf u<0$: always, from whichever direction the wind blows.
> **3.** Its curl is opposite to the eddy's rotation: in the centre of an anticyclone upwelling, 13 cm a day in the example, which lifts the pushed-down thermocline and flattens the eddy.
> **4.** Time: kinetic energy alone would be gone after 140 days; including the potential energy stored in the thermocline 900 days. It is a notable loss, not a sudden death.

In coupled models this "eddy killing" reduces the kinetic energy of eddies noticeably and stabilises the Gulf Stream and its separation from the coast (Seo et al. 2023 review the evidence). A model that computes stress from wind alone has too lively eddies.

**The temperature effect** (b) is a pair: upwelling on one side, downwelling on the other: it *moves* the eddy more than it weakens it. In addition, a warm eddy loses heat to the air (GC25, strong damping at small scale): a drain of potential energy.

**Biology.** Upwelling in the centre of anticyclones brings nutrients: a gentle pump in the poor subtropics.

## 5. What a grid sees
Figure (c): the forcing $-\nabla^2T$ of an 80 km front is 84 % with a 25 km grid, **27 %** with 100 km, 6 % with 250 km. Usual climate models (100 km) see a quarter of it.

> [!verify] Does the extratropical ocean drive the atmosphere after all?
> Czaja et al. (2019): finer models respond more strongly, but still less than statistics of observations suggest (more than 60 m per 0.5 K in some estimates against 20 m per K in the old models). "The robustness of these results and their underlying mechanisms are however unclear." It matters: if the ocean's voice is too weak in models, forecasts of the NAO are too timid (GC28) and effects of a changed Gulf Stream under warming are underestimated.

> [!connection] Tropical instability waves
> At the northern edge of the Pacific cold tongue, waves of 1000 km length and a month's period carry 25 °C beside 22 °C water. The wind swings with them; the effect was first seen there. In models the coupling dampens the waves by about 10 %.

## 6. Marine heatwaves
Longest and largest scale of "the sea is unusual here": at least five days above the 90th percentile of the season (the common definition).

> [!derivation] Budget
> $$\frac{\partial T}{\partial t}=\underbrace{\frac{Q}{\rho c_pH}}_{\text{air}}\underbrace{-\mathbf u\cdot\nabla T}_{\text{currents}}+\text{mixing from below}\tag{GC30.2}$$
> Types: *weak wind, clear sky, thin layer* (open ocean, GC17: 1 K a month needs 80 W m⁻² at 50 m, 32 at 20 m); *current* (western Australia 2011, Tasman Sea 2015/16); *remote forcing* by El Niño.

Oliver et al. (2018): from 1925 to 2016 the number of days per year rose by 54 % worldwide (frequency +34 %, duration +17 %), mostly explained by the rise of the *mean*. For a fixed threshold the count must go up; whether one calls this "more extremes" or "a warmer sea" is a matter of baseline.

## Going deeper I · How quickly does the air notice?
> [!derivation] The scale on which wind can respond
> **1.** Mixed layer of the air: $h=600$ m, turbulence $w_*\approx0.5$ m s⁻¹: mixed through in $h/w_*=20$ minutes. With 8 m s⁻¹: 10 km. *Momentum mixing* responds nearly on the spot.
> **2.** Temperature adjusts as the air is heated: length $h\,U/(C_HU)=h/C_H=500$ km! The air above a 100 km eddy therefore remains different from the water; large fluxes persist.
> **3.** Pressure: 1 K over 600 m = 0.24 hPa. Friction time $h/C_DU\approx17$ h: the wind generated by pressure needs several hundred km of fetch in strong wind; in light wind it comes about directly over the front.
> **4.** Thus the rule: strong cross-front wind → mixing wins; light or variable wind, long mean → pressure wins. Both papers read for this chapter are right, for their averages.

> [!example] Worked example 2 · pressure alone
> 0.24 hPa over 100 km: $\dfrac{1}{\rho}\dfrac{\delta p}{L}=2\times10^{-4}$ m s⁻². With the friction rate $C_DU/h=1.6\times10^{-5}$ s⁻¹ and $f\approx10^{-4}$: wind about 2 m s⁻¹ per kelvin at most; observed only 0.3, as the air does not take up the full water anomaly (step 2: only a fifth).

## Going deeper II · Heat, clouds and rain of an eddy
1. **Heat flux:** 25–40 W m⁻² per K (GC25: undamped by the air). Warm eddies lose, cold ones gain: eddies are killed also thermally, time $\rho c_pH/\lambda=2.05\times10^8/30=80$ days for 50 m of mixed layer. As deeper water has more reserve, the real time is longer.
2. **Clouds:** more low clouds over warm eddies: *negative* feedback at this scale; over large warm regions fewer low clouds: *positive* feedback. Sign changes, like the wind.
3. **Rain:** a few per cent more over warm eddies in the Southern Ocean.

> [!derivation] A net effect of zero-mean anomalies?
> Eddies have as many warm as cold anomalies. In a linear world the mean effect would vanish. But evaporation is *convex* in temperature: $q_s(T+\delta)+q_s(T-\delta)>2q_s(T)$. With $\delta=1$ K: $\tfrac12q_s''\delta^2/q_s\approx0.2$ %. Tiny. More important: wind is stronger over the warm side: $\overline{U'q_s'}$: $0.3/8\times0.06\times$ half = 0.1 %. Eddies thus change the *mean evaporation* hardly; their effect on climate comes from the *stirring*, rain bands at fixed fronts, and damping.

## Going deeper III · What is new since 2010
- **Coupled models at 10 km ocean / 25 km air** run for decades. Storm track, rain at the Gulf Stream, blocking improve; the separation of the Gulf Stream too.
- **Current feedback** has turned out to be as important as temperature: Seo et al. (2023) report for the wind work on eddies a clear loss of energy and mesoscale circulation weakened by tens of per cent when it is included.
- **Submesoscale** (1–10 km): fronts with vertical velocities of 100 m a day; interaction with air practically unknown.
- **Satellites:** SWOT (2022) sees eddies down to 15–20 km; missions which measure wind and current with one instrument are being discussed.

> [!example] Worked example 3 · a marine heatwave with arithmetic
> North-east Pacific, winter 2013/14: persistent high pressure, wind 20 % weaker. Winter heat loss normally 120 W m⁻²; with weaker wind less by 25 W m⁻². Less mixing: layer 80 instead of 100 m. After 4 months: $25\times1.04\times10^7/(4.1\times10^6\times80)=0.8$ K from flux; weaker Ekman transport of cold water from the north: another 0.5–1 K. Together the observed +2 K at the end of winter. *No extraordinary event was necessary, just a winter without storms*, then stored under the summer layer and returned (GC17) in the second year. (Round numbers for illustration.)

> [!pitfall] Baseline
> Fixed baseline (1982–2011): in a warming sea in 2100 there will be "heatwave" nearly every day in the tropics: the word loses its meaning. Moving baseline: number remains about constant, although corals die. State which question you ask: *stress for organisms* (fixed, absolute threshold) or *variability* (moving).

## Going deeper IV · A warm ring spends its winter
What does an eddy do in the season in which air–sea exchange is strongest? Rings of the Gulf Stream, the Kuroshio and the East Australian Current carry warm water into colder surroundings. T&G note that eddies in the Tasman Sea have a *uniform* core several hundred metres deep. That is a trace of what happened to them.

> [!derivation] How deep does a ring convect?
> **1.** Outside: water of 15 °C. In the ring: 18 °C down to several hundred metres. In winter both lose heat to air of 12 °C, the ring more: about $\lambda\,\Delta T=40\times3=120$ W m⁻² extra (GC16), and because warm water makes the air unstable, rather more.
> **2.** Over the winter (120 days) at a total of 300 W m⁻²: $3.1\times10^9$ J m⁻².
> **3.** The ring's stratification below its mixed layer is weak. A column with a gradient of 1 K per 100 m is mixed to the depth $h$ with $\frac12\rho c_p\gamma h^2=Q$: $h=\sqrt{\dfrac{2\times3.1\times10^9}{4.1\times10^6\times0.01}}=390$ m.
> **4.** Outside, stratification is three times stronger and the loss is half: $h\approx160$ m.
> **5.** In spring a shallow warm layer closes both. **The ring now contains a lens of uniform water 300–400 m thick.** Its surface shows nothing; it can be found only by its sea level or by lowering a thermometer.

> [!key] Four consequences
> 1. A ring that has lost its surface signature is *still a ring*: satellite temperature loses it in summer, altimetry does not.
> 2. Its water has the properties of one particular winter: rings are bottles of mode water.
> 3. The heat was brought by a *current* in one season and is given to the air in another, 500 km further. A model without eddies puts the heat flux at the wrong place and time.
> 4. Fresh oxygen reaches 400 m in a region where otherwise only 150 m are ventilated.

> [!example] How many, and how much?
> The Kuroshio Extension (57 Sv) sheds 5–10 rings a year, the East Australian Current about 3. A ring of radius 100 km, 3 K warmer over 400 m: $\pi\,(10^5)^2\times400\times4.1\times10^6\times3=1.5\times10^{20}$ J. Ten a year: $5\times10^{13}$ W = 0.05 PW. Small beside the 0.5–1 PW of the whole current at that latitude. **Rings that pinch off are not the main heat transport by eddies**: most is carried by the meanders that do *not* close (GC22, *Going deeper III*).

> [!connection] The Agulhas as a permanent storm maker
> Where the Agulhas turns back, its water is warm under air from the Southern Ocean. 75 W m⁻² leave the sea all year round, several hundred in winter over the core. Lines of cumulus cloud follow the edge of the current in satellite images, and depressions deepen when crossing it. The front does not move away as a ring does. It fulfils the condition of §3: a *stationary* pattern in temperature gives a signal in the mean of the atmosphere above.

## Going deeper V · What one could learn from a tank
Three pure numbers tell whether a warm patch matters to the air above it:

| Number | meaning | for an eddy of 100 km |
|---|---|---|
| $L/(U\tau_h)$ with $\tau_h=h/(C_HU)$ | does the air have time to adjust? | 0.25: only partly |
| $fL/U$ | does rotation take part? | 1: both |
| $\alpha\,\Delta T\,gh/U^2$ | buoyancy against inertia | 0.2 for 1 K |

(Wind 10 m s⁻¹, boundary layer 500 m, $C_H=1.2\times10^{-3}$, $f=10^{-4}$.)

> [!derivation] Reading them
> **1.** Adjustment length $h/C_H=420$ km, independent of the wind. Air crossing an eddy takes up less than a quarter of the possible change. So the flux over eddies is nearly $\lambda\Delta T$ with *unadjusted* air: maximal damping (GC25: 25 instead of 4.5 W m⁻² K⁻¹).
> **2.** Pressure response needs a warm column: temperature anomaly of the air $0.2\,\Delta T$, over 500 m, for 1 K about 4 Pa: over 100 km, crossed in three hours, this changes the wind by some 0.3 m s⁻¹. *Downward mixing of momentum* needs no adjustment of temperature, only of stability, and acts within an hour. **So over small eddies and with strong wind mixing wins; over wide fronts and in weak wind the pressure mechanism does** (§2).
> **3.** Both numbers grow with $L$: this is why the sign of the correlation between wind and temperature (§1) changes at about 1000 km.

The same three numbers apply to a city, an island and a lake.

## Reading the papers
**Chelton and Xie (2010).** Read the first pages for the discovery: two satellites, one for wind, one for temperature through clouds, and everywhere in the world the same positive correlation at 10–1000 km. Then the test for weather and climate models: forecast models show the pattern but too weakly, and the coupled model shown was run with ocean grids of 1.125° and 0.1°, so that one can see what the fine ocean adds. The *curl* responds less strongly than the *divergence*, partly because surface currents alter the relationship between wind and stress.

**Minobe et al. (2008).** The Gulf Stream "affects the entire troposphere". Three kinds of evidence, one after the other: analyses, satellites, and a model in which the front is smoothed. The mechanism in the boundary layer: *pressure adjustment*. The rain band is narrow, the cloud tops reach the upper troposphere.

**Czaja et al. (2019).** Ten years later, the sober view. With grids of 10–100 km models react more strongly to the sea than before, "robustness and mechanisms" however unclear; still weaker than what observations suggest. Coarse models will miss important signals if ocean circulation changes.

**Oliver et al. (2018) and Holbrook et al. (2019).** Marine heatwaves in numbers: from 1925 to 2016 +34 % in frequency, +17 % in duration, together +54 % days per year; frequency increased over 82 % of the ocean between 1982–98 and 2000–16. *Main cause: the rise of the mean*, not of variability. The second paper asks for the drivers of single events and finds coherent links with climate modes in most regions; exception: western boundary currents. The longest events: the eastern tropical Pacific during El Niño.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Mesoscale Ocean Eddies]], [[Obukhov Length]], [[Wind Stress]], [[Ekman Pumping]] · **Leads to:** [[GC31 The Circulation under Warming]], [[GC32 Observing and Modelling the Coupled System]] · **Concepts:** [[Vertical Mixing Mechanism]], [[Pressure Adjustment Mechanism]], [[Eddy Killing]], [[Marine Heatwave]].

## Summary
> [!summary] Cheat sheet
> - > 1000 km: wind cools the sea. 10–1000 km: warm sea speeds up the wind, 0.3 m s⁻¹ per K.
> - Mixing: divergence along the wind; pressure: $-\nabla^2T$, warm side.
> - Gulf Stream: rain band and ascent up to 300 hPa; gone with smoothed SST.
> - Relative wind brakes eddies. A 100 km grid sees a quarter of the front.

## Practice
1. Wind blows from cold to warm water perpendicular to a front. Where is divergence according to mechanism 1, where convergence according to 2?
2. Show that the work of relative wind on a round eddy is negative for a linear drag law.
3. How deep a mixed layer turns a flux anomaly of 40 W m⁻² into a 2 K heatwave in two months?
4. Why does an eddy with 1 K anomaly lose heat faster than a basin-wide anomaly of 1 K?

> [!example]- Solutions
> 1. 1: divergence *at* the front (acceleration). 2: divergence on the cold side, convergence on the warm side.
> 2. $\delta\tau=-c\,\mathbf u$: work $-c|\mathbf u|^2<0$ at every point.
> 3. $H=40\times5.2\times10^6/(4.1\times10^6\times2)=25$ m.
> 4. The air crosses it in hours and does not adjust: damping 25–40 instead of about 5 W m⁻² K⁻¹.

### Longer problems
1. Coupling 0.3 m s⁻¹ per K; an eddy of +2 K, radius 60 km, mean wind 8 m s⁻¹. Maximum Ekman pumping ($f=10^{-4}$)?
2. Same eddy, current 0.5 m s⁻¹: stress anomaly by relative wind?
3. Mean SST rises by 1 K, daily standard deviation 0.8 K; heatwave threshold is the 90th percentile. New share of heatwave days?

> [!example]- Solutions to the longer problems
> **1.** $\Delta U=0.6$; $\delta\tau=2\rho_aC_DU\Delta U=2\times1.2\times1.2\times10^{-3}\times8\times0.6=0.014$ N m⁻²; curl $\sim0.014/6\times10^4=2.3\times10^{-7}$; $/\rho f$: $2.2\times10^{-6}$ m s⁻¹ = 19 cm a day.
>
> **2.** $2\times1.2\times1.2\times10^{-3}\times8\times0.5=0.012$ N m⁻²: as large as that from temperature.
>
> **3.** Threshold +1.28σ; shift by 1.25σ: remains 0.03σ: 49 %. A fivefold increase without any change of variability: Oliver et al.'s finding in one line.

### Problems on the book sections
1. A ring of 18 °C water with a gradient of 0.5 K per 100 m loses 250 W m⁻² for 100 days. Depth of convection?

> [!example]- Solutions
> **1.** $Q=2.16\times10^9$ J m⁻²; $h=\sqrt{2\times2.16\times10^9/(4.1\times10^6\times0.005)}=459$ m.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Sign change, mechanisms, (GC30.1), seasonality, instability waves | Chelton & Xie 2010, *Oceanography* 23(4), 52 (pp. 52–64) |
| §3 | Minobe et al. 2008, *Nature* 452, 206 (author manuscript) |
| Response per kelvin, resolution | Czaja et al. 2019, *Curr. Clim. Change Rep.* 5 (abstract, introduction) |
| Current and thermal feedback | Seo et al. 2023, *J. Climate* 36, 1981 (introduction; parts of §§2, 4) |
| §6 | Holbrook et al. 2019, *Nat. Commun.* 10, 2624 (eq. 1, introduction); Oliver et al. 2018, *Nat. Commun.* 9, 1324 (abstract) |
| Percentile definition; 0.3 m s⁻¹ per K; eddy biology | general knowledge |
| Figure, numbers | `scripts/fig_gc30.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Rings: numbers per year, uniform core, Kuroshio Extension and East Australian Current transports; Agulhas heat loss | Tomczak & Godfrey, ch. 8, pp. 123–130, and ch. 11, pp. 188–192; convection depth, ring heat, and all estimates worked here with round values |
