---
title: GC25 Stochastic Climate and Local Air-Sea Coupling
aliases: [GC25, Stochastic climate chapter, Reduced thermal damping chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC25
part: E
by: [paper, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC25 · Stochastic Climate and Local Air–Sea Coupling

◀ [[GC24 The Overturning - Energetics and Stability]] · [[Global Circulation - Course Map|Course Map]] · [[GC26 ENSO Dynamics]] ▶

> [!key] After this chapter you can
> - explain climate variability *without* a cause: weather plus memory,
> - calculate why an air that adjusts to the sea lets anomalies live five times longer,
> - tell from two time series who drives whom, the sea or the air,
> - set up the null hypothesis that every claimed "climate cycle" has to beat.

Part E is about variability: why one year, one decade differs from another. Before looking for mechanisms we need to know what happens if there are none.

## 1. Weather plus memory
[[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia|CL23 §7]] shows Hasselmann's idea with three slabs. In short: the mixed layer adds up random heat fluxes; slow and large swings result from fast and small kicks.

> [!derivation] The red spectrum
> **1.** Heat budget of the mixed layer: $C\,\dfrac{dT}{dt}=F'(t)-\lambda T$, with $F'$ white: equal power at all frequencies, since weather forgets itself after some days.
> **2.** For one frequency, $T_\omega=\dfrac{F_\omega}{i\omega C+\lambda}$, thus power
> $$|T_\omega|^2=\frac{|F|^2}{\lambda^2+\omega^2C^2}.\tag{GC25.1}$$
> **3.** Fast ($\omega\gg\lambda/C$): power $\propto\omega^{-2}$: the sea integrates, a random walk. Slow: constant, the damping has time to act.
> **4.** Autocorrelation $e^{-\lambda t/C}$: one single number, the memory $\tau=C/\lambda$.

With 50 m of water and $\lambda=25$ W m⁻² K⁻¹ (GC16: a warmer sea loses that much more heat *if the air stays as it was*) the memory is 95 days. Observed anomalies of the North Atlantic and Pacific live longer. What is missing?

## 2. The air is not a wall
> [!derivation] Reduced thermal damping
> **1.** The air above a warm patch of a thousand kilometres does not remain cold. Two equations (a = air, o = ocean):
> $$C_a\dot T_a=\lambda_s(T_o-T_a)-\lambda_aT_a+F',\qquad C_o\dot T_o=\lambda_s(T_a-T_o)-\lambda_rT_o .\tag{GC25.2}$$
> $\lambda_s=23$: turbulent exchange; $\lambda_a=2.8$, $\lambda_r=2$ W m⁻² K⁻¹: loss to space.
> **2.** The air has 1/20 of the heat capacity of 50 m of water. Slowly varying: it is always in equilibrium, $T_a=\dfrac{\lambda_s}{\lambda_s+\lambda_a}T_o$: nine tenths of the sea's anomaly.
> **3.** Insert: the exchange $\lambda_s(T_o-T_a)$ shrinks to
> $$\boxed{\lambda_\text{eff}=\lambda_r+\frac{\lambda_s\lambda_a}{\lambda_s+\lambda_a}=4.5\ \text{W m}^{-2}\text{K}^{-1}}\tag{GC25.3}$$
> **4.** Memory: 50 m of water now **18 months** instead of 3.

> [!intuition] Two people under one blanket
> The heat loss of the sea is set by the difference to the air. If the air is warmed by the sea, the difference disappears, and so does the loss. Only what the air itself passes on to space or to other regions is really gone. Therefore *size* matters: a patch of 100 km is crossed by wind in three hours, the air has no time to adjust, and the damping is strong, 25 or more. A basin-wide anomaly is damped weakly.

Consequences (figure a, b):
- The sea's variance becomes 5.6 times as large, that of the air 1.2 times.
- **The surface flux at long periods becomes small.** Air and sea vary together, with little exchange.
- Hence a trap for models: an atmosphere run over *prescribed* sea temperature has the sea as an infinite heat reservoir. Its fluxes at low frequency are wrong, even in sign.

![[fig_gc25_stochastic.png|980]]
*Figure GC25.1. (a), (b) Power spectra of the model (GC25.2) for equal random forcing. (c) Correlation between SST and the heat loss of the sea for two worlds: weather drives, or ocean currents drive. Script `fig_gc25.py`.*

## 3. Who drives whom?
> [!derivation] A test from two time series
> $Q$: heat flux *out of* the sea.
> - **The air drives.** A cold storm takes heat: first $Q>0$, then the sea is cold. Correlation of SST with earlier flux negative; at zero lag about zero, since the *change* of temperature follows the flux; afterwards weakly positive (a warm sea is damped).
> - **The sea drives.** A current brings warm water: SST rises, *therefore* it loses heat. Correlation positive at all lags.
>
> Figure (c): −0.25, −0.09, +0.09 at −1, 0, +1 month for the first; +0.6 throughout for the second.

> [!connection] The dividing line is a length
> Satellite data give both: over the open ocean at scales beyond a thousand km, the air drives; in the Gulf Stream, Kuroshio, Southern Ocean and along the equatorial Pacific, and generally at eddy scale, the sea does. The review by Seo et al. (2023) uses this as its first distinction. In a review by Chelton and Xie the same transition is visible in *wind*: large scales, strong wind goes with cold water (it cools it); small scales, strong wind with warm water (GC30).

> [!pitfall] Rain over warm water
> If models with prescribed SST give more monsoon rain over a warm Bay of Bengal while observations show less rain over warmer water, the model is not necessarily bad. In nature clear skies *made* the water warm. Here cause and effect can only be separated with coupled models or lags.

## 4. Memory beyond the mixed layer
1. **Winter mixing brings back the past** (GC17: [[Reemergence of Winter Anomalies]]). Anomalies from one winter wait below the summer layer: memory from winter to winter is better than from spring to autumn.
2. **Currents** carry anomalies along: from the Gulf Stream to Norway in a few years.
3. **Rossby waves** integrate the wind along their path (GC21).

## 5. The null hypothesis
> [!key] Before you believe in a cycle
> Compare not with white noise but with red. A process of type (GC25.1) produces long phases above and below the mean, "regimes", apparent trends. GC28 counts how often.

> [!example] Worked example 1 · how large should the swings be?
> Net flux anomalies of 30 W m⁻² (standard deviation) with 5 days' memory. Kicks per month: 6, sum $30\times5\times86400\times\sqrt6=3.2\times10^7$ J m⁻². On 50 m of water ($2.05\times10^8$ J m⁻² K⁻¹): 0.16 K per month. After 18 months of random walk: $0.16\sqrt{18}\approx0.7$ K, minus damping: about 0.4–0.5. The model gives 0.38 K; that is indeed what one observes far from currents. *Nothing had to happen to cause it.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: The smallest general circulation
> Lorenz's three equations of 1984: a westerly wind and a chain of storms that live on it.
>
> **Try:** Constant forcing 6 (summer): press 'other start' several times. Mostly great swings, but about one start in eight (the 6th, for example) ends in small ripples, for ever. Raise the forcing to 8 (winter): always the same irregular weather. Then tick 'seasons': summers with quiet and with vigorous weather follow each other without any cause. Set the forcing to 0.9: no storms at all.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_lorenz84.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_lorenz84.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: Weather plus memory makes climate
> Random weather heats and cools a layer of sea.
>
> **Try:** Untick 'air adjusts to the sea': the memory falls from 17 to 3 months and the swings become small and quick. Tick it again and raise the depth to 200 m: slower, and smaller. Press 'new weather' a few times: every run seems to have its own story of warm and cold periods, and none has a cause.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_stochastic.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_stochastic.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · The full coupled solution
> [!derivation] From two equations to one memory
> **1.** Write (GC25.2) for frequency $\omega$:
> $$(i\omega C_a+\lambda_s+\lambda_a)T_a-\lambda_sT_o=F,\qquad(i\omega C_o+\lambda_s+\lambda_r)T_o-\lambda_sT_a=0 .$$
> **2.** Second into first: $T_a=\dfrac{F}{A-\lambda_s^2/O}$ with $A,O$ the two brackets.
> **3.** For periods longer than weeks $\omega C_a\ll\lambda_s$: $A\approx\lambda_s+\lambda_a$. Then
> $$T_o=\frac{\lambda_s}{\lambda_s+\lambda_a}\cdot\frac{F}{i\omega C_o+\lambda_\text{eff}} .$$
> *A Hasselmann ocean with reduced damping and slightly weakened forcing.*
> **4.** Surface flux into the sea $Q=i\omega C_oT_o+\lambda_rT_o$. At $\omega\to0$ only $\lambda_rT_o$ remains: the sea can only give off through the surface what it receives.

> [!derivation] And the model over prescribed SST?
> Observed $T_o(t)$ is given to an atmospheric model: $T_a=\dfrac{\lambda_sT_o+F'}{A}$ with *new* weather $F'$, independent of that which made $T_o$. The flux into the sea is now $\lambda_s(T_a-T_o)=-\dfrac{\lambda_s\lambda_a}{\lambda_s+\lambda_a}T_o+\dots$: **the sea always damps**, warm water loses heat. In reality for air-driven anomalies the correlation at zero lag is about nil. The model shows as "response to the ocean" what is only a reflection of the past weather. In many published experiments on the influence of SST on weather, this is the hidden trap.

## Going deeper II · What can be forecast?
> [!example] Worked example 2 · a forecast from memory alone
> Best forecast of a red process: $\hat T(t)=T(0)\,e^{-t/\tau}$; skill (correlation) $e^{-t/\tau}$.
> | Lead | $\tau=3$ months | $\tau=17$ months |
> |---|---|---|
> | 3 months | 0.38 | 0.84 |
> | 6 | 0.15 | 0.71 |
> | 12 | 0.02 | 0.50 |
>
> This "damped persistence" costs nothing. Each expensive forecasting system has to beat it. In many regions of the extratropics they barely do.

**The season makes it uneven.** Anomalies made in March in 100 m of water: in summer the shallow layer of 25 m loses half its anomaly over 6 months ($\tau=9$ months at this depth), while three quarters of the anomalous heat is stored below, protected. In December both are mixed again: $0.25\times0.5+0.75\times1=0.88$ of the start. *Autumn: seemingly forgotten; next winter: back.* Correlation March–September lower than March–March.

## Going deeper III · When noise is not just additive
> [!derivation] Wind that depends on the state
> Suppose the flux varies because the *wind* varies: $F'=-\lambda'(t)\,T+F_0'$. Then the noise is larger for large $|T|$. Such multiplicative noise produces
> - rare but great extremes (tails heavier than Gaussian),
> - skewness, if it depends on the sign,
> - an apparent change of the mean damping.
>
> Marine heatwaves ([[GC30 Mesoscale Air-Sea Interaction|GC30]]) and El Niño ([[GC26 ENSO Dynamics|GC26]]) are examples. One and the same red spectrum can hide very different extremes: check the *distribution*, not only the spectrum.

> [!pitfall] "Explained by internal variability"
> The null model does not say that nothing happens. It says that a *cause outside* the system is not needed. The individual winter has perfectly good reasons (that series of storms). In climate physics "chance" is short for "weather that we do not follow".

> [!connection] Einstein, 1905
> (GC25.1) is the equation of a dust particle in water: random kicks by molecules, damping by viscosity. Memory in the numerator, damping in the denominator, and a relation between the two (fluctuation–dissipation): if one knew the spontaneous fluctuations of climate well enough, one could read off its sensitivity to CO₂. Tried many times; the record is too short and disturbed.

## Going deeper IV · Does the climate exist?
We compute averages over 30 years and call them "the climate". This assumes that a system with given sunshine, given composition and given mountains has *one* set of statistics. Lorenz asked whether this is so. His terms, in Randall's account:
- **Transitive**: one set of statistics, whatever the starting point.
- **Intransitive**: several sets. The beginning decides for ever. (Example in the laboratory: annulus with four or five waves, GC06. In theory: the white Earth, GC01.)
- **Almost intransitive**: one set in the very long run, but the system stays in one part of it for so long that a finite record looks like *a climate*, and then changes *without any cause*.

The third is the uncomfortable one. A shift after 50 years in a record would be neither forced nor noise in the simple sense of this chapter.

> [!derivation] The smallest general circulation
> Lorenz (1984) reduced the circulation to three numbers. $X$: strength of the westerlies (equally, by thermal wind, the pole–equator contrast). $Y,Z$: cosine and sine phase of a chain of large waves.
> $$\dot X=-Y^2-Z^2-aX+aF,\quad \dot Y=XY-bXZ-Y+G,\quad \dot Z=bXY+XZ-Z.\tag{GC25.B1}$$
> *Term by term:*
> 1. $aF$: the Sun drives $X$ towards $F$. $-aX$: weak damping, $a=\frac14$, so memory of four time units.
> 2. $XY,\ XZ$: waves grow by taking energy from the flow, faster the stronger it is. $-Y^2-Z^2$: exactly what they gain the flow loses. Add up $X\dot X+Y\dot Y+Z\dot Z$: these terms cancel. **Baroclinic instability in two symbols.**
> 3. $\mp bXZ,\,bXY$ with $b=4$: the flow carries the waves around. Rotation of $(Y,Z)$ without change of amplitude.
> 4. $-Y,-Z$: friction on the waves. This defines the time unit.
> 5. $G=1$: contrast between land and sea, which prefers one phase.
>
> Without waves: $X=F$. This is stable only for $F<1$. For $F>1$ storms are unavoidable: the Hadley–Rossby transition of the dishpan (GC06).

> [!verify] A slip in the source, found by calculation
> Randall's text says that a time unit corresponds to 4 hours. Then a wave, rotating at the rate $bX\approx4$, would run past in 6 hours. I integrated the equations: one rotation takes 1.6 time units. With **one unit = 5 days** this is 8 days, a real travelling wave, and a damping time of 5 days makes sense. The 4 hours belong to the time *step*, 1/30 of a unit. (On an earlier page the value $r=24.74$ is printed for Lorenz's butterfly of 1963. This is the *critical* value $\sigma(\sigma+b+3)/(\sigma-b-1)$, below which steady convection is stable. The butterfly was computed with $r=28$.)

**Constant summer, $F=6$.** Start from different states. My runs end in one of *two* different climates, both periodic: a small ripple every week or so (standard deviation of $X$ 0.10), or great swings with a period of five weeks (0.70, with a weaker mean flow). Of 24 scattered starting points three ended in the quiet one. **Two climates with the same Sun**: intransitive.

**Constant winter, $F=8$.** All starting points lead to the same irregular behaviour (standard deviation about 0.57). Transitive.

**Now let the seasons change**, $F=7+2\cos\omega t$. In each winter the memory is wiped out by chaos. In spring the system passes, by chance, into one of the two summers and must stay until autumn. Sixty years in my integration:

`001111111111111111011100111111111111101111111111100111101111` (1 = active summer, 0 = quiet)

> [!key] Year-to-year changes without any cause
> No ocean, no volcano, no change in the Sun, and even the weather is fully determined. Yet nine summers of sixty are quiet, irregularly, three times in pairs. This is a mechanism of interannual variability **different from Hasselmann's**: there the ocean integrates noise; here the season *decides* between two regimes and the decision holds for months. Anyone who looked for the cause of the quiet summer in year 24 would find one, in one of a hundred indices, and be wrong.

![[fig_gc25b_lorenz84.png|950]]
*Figure GC25.B. Equation (GC25.B1). Left: two runs in constant summer with the same forcing and different starts. Middle: the same in constant winter. Right: strength of the fluctuations in 60 successive summers with a normal seasonal cycle. Script `fig_gc_books.py`.*

## Going deeper V · Forcing a chaotic system: how the dice are loaded
How does a chaotic system answer to a small steady push, such as more CO₂? The naive expectation: everything shifts by a bit. Palmer's answer, which Randall quotes, uses the butterfly.

> [!derivation] The push changes how often, not where
> **1.** Lorenz 1963: the trajectory circles one wing, then the other, half of the time each, by symmetry.
> **2.** Add a small constant force in a direction in the $x$–$y$ plane. The wings hardly move. But the *decision points*, where the trajectory passes near the saddle at the origin, are sensitive: a tiny push there decides on which wing it goes.
> **3.** Result: more time on one wing. The mean shifts strongly, though no state occurs that did not occur before.
> **4.** So the response to forcing appears *in the pattern of the natural variability*. Its size is the change of frequency times the distance between regimes.

This has practical consequences:
- **Forced change may look like natural variability.** That the warming pattern resembles a natural mode (NAO, PDV) does not mean that it is natural.
- **Mean and extremes change differently.** If a regime that brings blocked summers becomes 20 % more frequent, the mean hardly notices and the farmer does.
- **A model must have the regimes right** in place and in depth. A model with regimes that are too shallow (coarse resolution) distributes its response wrongly, even if its mean climate is perfect.

> [!pitfall] Regimes are easy to see and hard to prove
> A short red series (§5) shows clusters by chance. For the midlatitude jet, statistical evidence for real regimes has been debated for forty years. The model of three variables shows that regimes are *possible*, not that they are present.

> [!connection] Why climate can be predicted although weather cannot
> 1. *Slow memory*: ocean, soil, ice, stratosphere (§4).
> 2. *Forced response*: summer comes, whichever weather there is.
>
> In the language of this section: the boundary condition determines the attractor and how often each part is visited. The initial state determines the path on it. After two weeks the path is lost, and the attractor stays (GC32).

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Hasselmann Stochastic Climate Model]], [[Climate Response Time]], [[Mixed Layer]], [[Bulk Aerodynamic Formulas]] · **Leads to:** [[GC26 ENSO Dynamics]], [[GC28 Decadal Variability - NAO, PDO, AMV]], mesoscale coupling (GC30) · **Concepts:** [[Reduced Thermal Damping]], [[SST-Flux Correlation Test]] · **Across subjects:** Brownian motion, Langevin equation ([[THX1 Diffusion Random Walks and the Heat Equation|random walks]]).

## Summary
> [!summary] Cheat sheet
> - White weather + slab = red climate; memory $C/\lambda$.
> - Air adjusts: damping 25 → 4.5 W m⁻² K⁻¹, memory 3 → 18 months.
> - SST and heat loss: positive correlation = ocean drives; sign change at zero lag = air drives.
> - Large scale: air; mesoscale and strong currents: ocean.

## Practice
1. Mixed-layer depth 100 m in winter, 20 m in summer: compute the memory from (GC25.3) for both. What does this mean for forecasts started in spring?
2. Derive the step $T_a=\lambda_sT_o/(\lambda_s+\lambda_a)$ and show the limits $\lambda_a\to0$ and $\lambda_a\to\infty$.
3. In a 60 km eddy with 1 K anomaly and 50 m depth: how long does it last with $\lambda=30$? Compare to the eddy's life of a few months.
4. Why does the prescribed-SST atmosphere have too little low-frequency variability in air temperature?

> [!example]- Solutions
> 1. 35 and 7 months, if it stayed at that depth. A spring anomaly is soon confined to a thin layer and lost, or hidden below it until next winter.
> 2. $\lambda_a\to0$: air equal to the sea, damping only $\lambda_r$. $\lambda_a\to\infty$: air fixed, $\lambda_\text{eff}=\lambda_r+\lambda_s$.
> 3. $2.05\times10^8/30=6.8\times10^6$ s, 80 days: similar to its life. The eddy must bring up heat from below to keep its surface signal.
> 4. Because the sea does not respond to it: the slow part of the air's variance is created together with the sea (figure a, orange).

### Longer problems
1. Which layer thickness corresponds to a memory of 5 months with $\lambda=15$ W m⁻² K⁻¹?
2. White flux noise of 30 W m⁻² (daily, correlation 2 days): standard deviation of SST for $H=50$ m, $\lambda=15$?
3. An index has a lag-one correlation of 0.7 from year to year. Probability that the next year has the same sign as the present one?

> [!example]- Solutions to the longer problems
> **1.** $1.3\times10^7\times15/4.1\times10^6=48$ m.
>
> **2.** $D=\sigma^2\tau_w/C^2$ with $\tau_w=2$ d: variance $=\sigma^2\tau_w/(C\lambda)=900\times1.73\times10^5/(2.05\times10^8\times15)=0.051$: 0.22 K. Larger effective noise is needed for the observed 0.5 K: seasons, Ekman advection.
>
> **3.** For Gaussian variables: $\frac12+\frac1\pi\arcsin0.7=0.75$. 'Three years in a row warm' is no pattern.

### Problems on the book sections
1. Show that the nonlinear terms in (GC25.B1) conserve $X^2+Y^2+Z^2$.
2. For which $F$ does the state without waves ($G=0$) lose its stability?

> [!example]- Solutions
> **1.** $X(-Y^2-Z^2)+Y(XY-bXZ)+Z(bXY+XZ)=0$.
>
> **2.** Linearise in $Y,Z$: growth rate $X-1=F-1$. Beyond $F=1$. In winter ($F=8$) far above.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Two regimes of coupling | Seo et al. 2023, *J. Climate* 36, 1981 (introduction); Chelton & Xie 2010, *Oceanography* 23(4) |
| Small response of the atmosphere to SST | Czaja et al. 2019, *Curr. Clim. Change Rep.*, abstract and introduction |
| Two-component model | standard theory; Barsugli & Battisti 1998, Hasselmann 1976, Frankignoul 1985 not read |
| Numbers, figure | `scripts/fig_gc25.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Transitivity, regimes, Lorenz 1984 model, Palmer's argument, sources of predictability | Randall 2004, §§10.10–10.12, pp. 394–405; Lorenz 1968, 1984, 1990 and Palmer 1999 not read; all integrations made here, `scripts/gc_book_numbers.py` and `scripts/fig_gc_books.py` |
| The two slips in the text (time unit, $r$) | Randall 2004, PDF pp. 386 and 411; checked by integration and with the formula for the critical $r$ |
