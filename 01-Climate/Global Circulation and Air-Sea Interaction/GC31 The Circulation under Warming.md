---
title: GC31 The Circulation under Warming
aliases: [GC31, Circulation and climate change chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC31
part: F
by: [report, own-notes]
status: draft
prereq: ["[[GC12 The Energetics of the ITCZ]]", "[[GC24 The Overturning - Energetics and Stability]]", "[[GC29 Teleconnections]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/report, src/own-notes, status/draft]
---
# GC31 · The Circulation under Warming

◀ [[GC30 Mesoscale Air-Sea Interaction]] · [[Global Circulation - Course Map|Course Map]] · [[GC32 Observing and Modelling the Coupled System]] ▶

> [!key] After this chapter you can
> - derive from two numbers (7 % and 2 %) that overturning in the tropics has to slow down,
> - distinguish thermodynamic from dynamic changes and say which is safer,
> - give for each circulation of this sub-vault: expected change, reason, confidence,
> - explain why regional forecasts are less certain than global ones.

This chapter collects the threads. Everything that has been derived in GC01–GC30 is asked the same question: *what if the planet gets 3 K warmer?*

## 1. Seven and two per cent
> [!derivation] The slower machine (Held and Soden)
> **1.** Water vapour near the ground follows saturation: +7 % per K, since relative humidity hardly changes. Satellites confirm it over the tropical ocean.
> **2.** Global rain = global evaporation is limited by *energy*: each kg of condensed vapour has to get rid of 2.5 MJ by radiation from the air. Radiative cooling increases by about 2 % per K (median of 20 models: 1.7).
> **3.** Rain = mass flux of rising boundary-layer air × its vapour, $P=Mq$. So
> $$\boxed{\frac{\delta M}M=\frac{\delta P}P-\frac{\delta q}q\approx2-7=-5\ \%\ \text{per K}}\tag{GC31.1}$$
> **4.** Vapour stays longer: 8.5 days now, 9.9 at +3 K.

> [!derivation] The same from the view of the sinking air
> Sinking air is warmed by compression and cooled by radiation: $Q=\omega\,\partial_p\theta$. In a warmer world the tropical profile follows a moist adiabat and is more stable, by nearly 7 % per K; $Q$ grows by 2 %. Hence $\omega$ falls by 5 %. Two arguments, one conclusion.

> [!pitfall] Which circulation?
> What must slow down is the *total* convective mass flux. The **Walker circulation** takes most of it (AR6: weakening by the end of the century, *high confidence*). The Hadley circulation weakens less: in the model examined by Held and Soden, the east–west part of the variance falls 10 % per K, the zonal mean part 4 %. And observations since 1980 show a *strengthening* Walker circulation (GC11): the forced signal is small compared with Pacific decades (GC28), or the models' pattern of warming is wrong.

## 2. Wet gets wetter, over the ocean
> [!derivation] Transport by the same winds
> $E-P=\nabla\cdot(\mathbf u q)$. If winds stay and $q$ grows by 7 % per K, the pattern of $E-P$ is multiplied:
> $$\delta(E-P)\approx0.07\,\delta T\,(E-P).\tag{GC31.2}$$
> +3 K: 21 % (figure b). The dry subtropical oceans evaporate more net, the ITCZ and high latitudes get more rain. The sea keeps the record: **salty regions become saltier, fresh ones fresher** (GC18).
> *Not on land*: there $P>E$ in the mean (rivers), and (GC31.2) would make everything wetter; in fact relative humidity falls, soils dry, circulation shifts decide.

**Extremes.** The heaviest showers are not limited by global energy; locally all vapour can rain out: +7 % per K, sometimes more. So more heavy rain and *fewer or weaker* light rain days: the sum may only grow by 2 %.

![[fig_gc31_warming.png|980]]
*Figure GC31.1. (a) Equation (GC31.1). (b) Equation (GC31.2) for an idealised pattern. (c) Three possible observed series of a cell edge with an identical true trend. Script `fig_gc31.py`.*

## 3. Wider tropics
By Held and Hou (GC02) the width grows with tropopause height, by the baroclinic criterion (GC03) with static stability. Both increase. Expectation: poleward by a few tenths of a degree per K.

> [!verify] The history of a number
> First estimates: up to 3° per decade. The working groups summarised by Staten et al. (2020) found: metrics based on the upper troposphere do not measure the Hadley cell; old reanalyses had spurious trends. Corrected: **0.25–0.5° per decade**, consistent with models. Causes: in the south greenhouse gases and the ozone hole; in the north mostly natural, Pacific decades. Emergence from noise: south in the coming decades, north perhaps only at the end of the century.
> Figure (c): with a scatter of 0.8° from year to year, 20 years give the trend with an uncertainty of ±0.3° per decade, 40 years ±0.11.

## 4. Jets and storms: a tug of war
> [!derivation] Two gradients, opposite signs
> - *Near the ground* the Arctic warms most: pole–equator contrast **decreases** → weaker, more equatorward jet.
> - *At 10 km* the tropics warm most (moist adiabat): contrast **increases** → stronger, more poleward jet.
> - Stability increases: eddies grow more slowly (GC06: growth $\propto\partial_yT/N$).
>
> Example: lower contrast −10 %, upper +10 %, $N$ +5 %: growth −14 % below, +5 % above. The sum is small and uncertain; every model has a different balance.
> In the **south** both work together: hardly any surface amplification; jet poleward in all models. In the **north** they pull against each other: small shift, little agreement, stronger differences by season and basin.

**Less eddies needed.** Air transports more latent heat for the same motion: total energy transport can be the same with fewer or weaker storms; Held and Soden: sensible heat transport falls. But the single storm brings more rain.

> [!intuition] Why circulation is the weak point
> Shepherd (2014) puts it this way: what is robust in climate change is *thermodynamic*: temperature, vapour, sea level. What decides regional climate, *circulation*, is uncertain: signal small, noise large, models different, theory incomplete. Averaging models then may hide two opposite, both plausible futures. His advice elsewhere in the field: think in **storylines**, "if the jet moves this way, then...", instead of a mean of contradictions. (The last sentence: general knowledge.)

## 5. Monsoon and rain belt
Vapour +, circulation −: total monsoon rain up, wind weaker (GC13). The belt becomes narrower and stays near its place; it moves if one hemisphere warms more: greenhouse gases north, aerosols south, weakened Atlantic overturning south (GC12, GC24).

## 6. The ocean
| Part | Expected | Why |
|---|---|---|
| Stratification 0–200 m | +4.9 ± 1.5 % since 1970, further | warm on top |
| Mixed layers, nutrients, O₂ | thinner, less | GC17, GC22 |
| Subtropical gyres | poleward with the winds | GC21 |
| Circumpolar current | hardly by wind; more eddies | GC23 |
| AMOC | declines, *very likely* | heat, rain, meltwater; GC24 |
| Bottom water | less, warmer | freshening around Antarctica |
| Carbon sink | grows with CO₂, efficiency falls | GC19 |

**Heat.** 358 ± 37 ZJ from 1971 to 2018, 89 % in the ocean; imbalance 0.87 ± 0.12 W m⁻² in 2010–2018, against 0.47 for the whole period (von Schuckmann et al. 2020). To stop at today's temperature, CO₂ would have to fall from 410 to 353 ppm in their estimate. The reason lies in GC23: old water rises and wants to be warmed.

## 7. A scale of confidence
> [!key] Order of trust
> 1. **Thermodynamics:** warming, more vapour, more intense rain, ocean heat, sea level, stratification.
> 2. **Energy arguments:** slower convective overturning, $E-P$ pattern over the sea, rain belt to the warmer hemisphere.
> 3. **Large-scale dynamics:** wider tropics, poleward southern jet, weaker AMOC.
> 4. **Zonal structure:** Walker circulation in the coming decades, El Niño, northern jet, blocking.
> 5. **Single regions and decades.**
>
> The lower, the more important for people; that is the task for your generation of climate scientists.

> [!example] Worked example 1 · rain in one region
> A place receives 1000 mm. Warming of 2 K with the same circulation: +14 % in convergence areas, say +140 mm. If in addition the rain belt shifts by 1° where the rain gradient is 100 mm per degree: ±100 mm. The *sign* of the sum depends on circulation. Exactly this is the state of affairs for the Sahel, Iberia, parts of India.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: The ocean's thermostat
> Three boxes of the tropical Pacific: warm west, cool east and cold water below.
>
> **Try:** Set the coupling to 0.05: the contrast dies out. At 0.10 a contrast of 1 K keeps itself alive, at 0.25 one of 3 K. Now choose a warming of 4 K with a deep-water delay of 15 years: during the warming the contrast increases, and after it stops it falls back. Set the delay to 60 years: the effect lasts for most of a century. With delay 1 there is no thermostat at all.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_thermostat.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_thermostat.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: A slower machine that carries more
> Choose the warming, the growth of vapour and of rain, and see what overturning, residence time and the pattern of evaporation minus rain must do.
>
> **Try:** At +3 K the mass overturned falls by 14 %. Set rain growth to 7 % per K: almost no slowing, but the air could not radiate the heat away. Now shift the rain belt by 2° north and look at 8°S to 5°N: the change by circulation is larger there than the thermodynamic one.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_warming.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_warming.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Why two per cent?
> [!derivation] The energy budget of the air
> **1.** The air radiates more than it absorbs, sunlight included: net loss $R_a\approx105$ W m⁻². It is replaced by latent heat $LP$ (about 85) and sensible heat $H$ (about 20):
> $$LP+H=R_a .\tag{GC31.D1}$$
> **2.** Warm the whole column by 1 K at the same relative humidity. It radiates more *upward and downward*: net loss +2 to 3 W m⁻².
> **3.** Of which part is offset, as more vapour absorbs more sunlight: −1. Net about +1.5–2 W m⁻² per K, i.e. **2 %** of 85.
> **4.** Held and Soden count from the surface: +0.7 (radiation) + 0.3 (less snow and ice) W m⁻², a little from the falling Bowen ratio: also 1–2 %.
> **5.** CO₂ itself, before anything warms: it reduces radiative loss of the *air* by about 2–3 W m⁻² per doubling. So rain at first *decreases*: "fast response". Sum over a century: 1.5 instead of 2.5 % per K.

> [!example] Worked example 2 · geoengineering
> Suppose warming of 3 K from CO₂ is cancelled by reflecting sunlight. Temperature change zero, but fast response of CO₂ remains (−2 to −3 % rain) and less sunlight at the surface: rain −4 to −5 % in the global mean. *One cannot turn back both temperature and rain with one knob.*

## Going deeper II · The tropopause as an anchor
> [!derivation] Fixed temperature
> **1.** The air can only lose heat by radiation where there is water vapour. Vapour becomes negligible at about 200–220 K, *independently of the surface climate*, because saturation depends on temperature alone.
> **2.** So convection ends at the same **temperature**, not the same height: with 6.5 K per km the top rises by about 150 m per K.
> **3.** High clouds rise with it, and emit at unchanged temperature although the ground is warmer: *a positive feedback* (Hartmann's "fixed anvil temperature"), one of the best understood cloud feedbacks.
> **4.** Width: Held–Hou $\varphi_H\propto\sqrt{H}$: +1 % height gives +0.5 %: 0.15° per K. Static stability (+3–5 % per K) by the baroclinic criterion gives 0.3–0.5° per K. The sum of both explains models; the observed 0.25–0.5° *per decade* at 0.2 K per decade is much more: hence natural variability and ozone.

## Going deeper III · A regional case worked through: India
| Step | Effect on summer rain | Confidence |
|---|---|---|
| vapour +7 % per K | + | high |
| weaker overturning −5 % per K | − | high (tropics), medium here |
| faster-warming land | + (energy input) | medium |
| aerosols dim the north | −; ends when air is cleaned | medium |
| Indian Ocean warms fast | − (contrast) / + (moisture) | sign open |
| Pacific pattern | − if El Niño-like, + otherwise | low |

Net in models: some per cent per K in the sum, more in extremes: fewer rainy days, more days above 100 mm. Observed 1950–2000: *decrease* in central India; since then recovery. Four contributions of about equal size, changing in time: that is what "regional climate change" looks like from the inside.

> [!derivation] How to phrase it honestly
> Storyline instead of a mean (numbers invented for illustration):
> (A) *Pacific warms El Niño-like, aerosols fall slowly:* rain ±0, extremes +15 %, more drought years.
> (B) *Pacific La Niña-like, air clean by 2040:* rain +15 %, extremes +25 %, floods.
> Planning of dams and crops needs both; the mean (+7 %) describes a world that is unlikely to come.

> [!intuition] Signal emerges first where noise is small
> Temperature trend relative to the yearly scatter: tropics 0.2 K per decade against 0.3 K: visible after 20 years. Europe 0.35 against 0.8: 30 years. Rain nearly everywhere: 50–100 years. **The poor tropics were first to leave their old climate**, although the Arctic warms most.

> [!pitfall] Percentages per kelvin are for the globe, not for you
> "7 %" is for vapour at fixed relative humidity over the sea; "2 %" for global rain; "5 %" for mass flux in the tropics. None of the numbers holds for the rain in your city. Use them to check whether a *global model* is sensible.

## Going deeper IV · Forecasts from old textbooks, marked
The books added to the library were written between 1967 and 2018. They contain predictions and trends. Marking them is a good way to learn what kind of statement lasts.

| Statement (source) | What happened | Mark |
|---|---|---|
| The ocean's thermostat keeps the warm pool nearly constant and *increases* the east–west contrast (Sun–Liu, in Randall) | contrast did increase from 1980 to about 2015, against most models | open: right for decades, perhaps for that reason, perhaps by chance |
| Sea level rises 1.8 to 2.4 mm a year (T&G) | right for the twentieth century; now above 4 | right, not constant |
| Expansion alone 0.8 ± 0.2 mm a year (T&G) | about 1.4 now | right for then |
| Arctic ice −3 % a decade (Webb) | September ice has declined by 12–13 % a decade | right for the annual mean, misleading for summer |
| Antarctic ice +1 % a decade (Webb) | collapse to records after 2016 | trend did not last |
| The ocean will take up a decreasing *share* of CO₂ (Ocean Studies) | about constant share so far, uptake still growing | not yet; expected if emissions stop growing |

> [!key] What lasts?
> - **Budgets last.** Expansion from heat uptake, vapour with 7 % per degree: they are arithmetic plus a well-measured number.
> - **Mechanisms last, their size does not.** The thermostat is real; whether it dominates depends on how long the deep water stays cold.
> - **Trends of 30 years do not last**, where natural variability is large: Antarctic ice, Pacific winds, Atlantic storms.
> - *A trend with several published explanations is not better understood than one with none.*

## Going deeper V · The thermostat against the vapour budget
Two robust arguments give opposite answers for the Walker circulation.
1. **Slowdown** (§1 and GC11): vapour +7 % per degree, rain +2 %, so convective mass flux −5 %. It must hold for the whole tropics.
2. **Thermostat** (GC11.B1): cold upwelled water holds back the east; larger contrast, stronger trades.

> [!derivation] Both, with a delay
> **1.** Let the water of the undercurrent follow the surface with delay $\tau_c$ (transit from the subtropics, 10–20 years): $\dot T_c=(T_e-\Delta_0-T_c)/\tau_c$.
> **2.** Warming at constant rate, $T_e=\Gamma t$. After a few $\tau_c$: $T_c$ lags by $\Gamma\tau_c$. So $\Delta=\Delta_0+\Gamma\tau_c$.
> **3.** By (GC11.B1) the contrast $D_T=\Delta(\sqrt\beta-1)/\beta$ with $\beta\propto\Delta$. Differentiate: $\dfrac{dD_T}{d\Delta}=\dfrac1{2\sqrt\beta}=0.29$ for $\beta=3$.
> **4.** $\Gamma=0.3$ K per decade, $\tau_c=15$ years: lag 0.45 K, contrast **+0.13 K**. This remains as long as warming goes on, and vanishes $\tau_c$ after it stops.
> **5.** The slowdown works on the wind directly: −5 % per degree. After 1 K of warming, wind down 5 %, contrast down by about the same share, 0.15 K.
>
> **At 1 K of warming the two are equal in size and opposite in sign.** Later, the slowdown grows with *temperature*, the thermostat only with the *rate* of warming. So the sign can change in time: first stronger, later weaker.

This is an estimate with three boxes, not a forecast. But it shows why both sides of the debate can have correct physics, and why observations of the last 40 years do not yet decide. It also shows what to measure: the temperature of the water *that will upwell in ten years* is under the subtropics now, within reach of the floats.

## Reading the papers
**Held and Soden (2006).** The most cited argument of this chapter fits into one line of the paper: $P=Mq$. $q$ follows Clausius–Clapeyron, $P$ more slowly, so $M$ must fall "rapidly, albeit a bit less rapidly" than 7 %. Note three things often lost in quotations: (1) $M$ is the exchange of mass between boundary layer and free air *by precipitating convection*, not "the Hadley cell"; (2) the argument itself does not say *where* the exchange weakens; that it is mainly the Walker circulation is a result of other work ([[GC11 The Gill Response and the Walker Circulation|GC11]]); (3) the paper also deals with energy. Outside the tropics more latent heat goes poleward and storms carry *less* dry heat. Inside the tropics latent heat flows to the equator, so the Hadley cell must carry *more* dry static energy outward; it manages this although it is not stronger, because it becomes deeper and the lapse rate falls.

**Shepherd (2014), *Atmospheric circulation as a source of uncertainty*.** Four pages which ought to be read before any regional projection. "Pretty much everything we have any confidence in" is thermodynamic and tied to surface temperature; circulation is dynamics, and there models diverge, even over a century. Sources: chaotic variability on long time scales *and* errors of models. The consequence is a change of language: not "the most likely winter of 2080" but several physically consistent courses.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Clausius-Clapeyron Relation]], [[Walker Circulation]], [[Baroclinic Instability]], [[Salinity Pattern Amplification]] · **Leads to:** [[GC32 Observing and Modelling the Coupled System]] · **Concepts:** [[Weakening of the Tropical Overturning]], [[Wet-Get-Wetter Scaling]], [[Tropical Widening]], [[Jet Tug of War]].

## Summary
> [!summary] Cheat sheet
> - $\delta M/M=2-7=-5$ % per K. $\delta(E-P)=7$ % per K × pattern (ocean).
> - Tropics wider by 0.25–0.5° per decade, partly natural.
> - Jet: upper against lower gradient; south poleward, north unclear.
> - Thermodynamic sure, dynamic unsure.

## Practice
1. Suppose rain grew at 7 % per K. What would the circulation do, and which law would be broken?
2. Volcanic dust cools by 0.5 K *by reducing sunlight*. Why does rain fall more per K than in greenhouse warming?
3. How many years are needed to detect 0.3° per decade with a scatter of 0.8° at 2 σ?
4. Choose your home region: write one sentence each on thermodynamic change, circulation change, confidence.

> [!example]- Solutions
> 1. Mass flux constant. The latent heat (+7 %) could not be radiated away by the air (+2 %): energy balance of the atmosphere.
> 2. Sunlight acts directly on the surface, whose energy drives evaporation; CO₂ in addition reduces the radiative cooling of the air, which *dampens* rain. So 2 % per K holds for the sum in the greenhouse case, larger values for sunlight.
> 3. Uncertainty $=0.8\sqrt{12}/T^{1.5}$ per year; $2\times2.77/T^{1.5}=0.03$: $T=33$ years.
> 4. Open. Compare with the AR6 atlas.

### Longer problems
1. Vapour +7 %, rain +2 % per K; residence time today 9 days. After +4 K?
2. $P-E$ in a dry region is −1.0 mm a day, wet +5. At +3 K with 'wet gets wetter' at 7 % per K?
3. Two effects on the winter storm track: tropics aloft +5 K at 300 hPa, Arctic +8 K at the ground. Change of vertical shear between 30° and 70°?

> [!example]- Solutions to the longer problems
> **1.** $1.07^4/1.02^4=1.21$: 10.9 days. Water travels further before it falls.
>
> **2.** ×1.225: −1.22 and +6.1. Valid only over the ocean and only if circulation is unchanged.
>
> **3.** Aloft the contrast grows (~+3 K), below it falls (~−6 K): shear above increases, near the ground decreases. Which one determines storms? Models disagree; that is the 'tug of war'.

### Problems on the book sections
1. In the delay model warming stops after a century. How does the contrast develop?

> [!example]- Solutions
> **1.** The part from the lag, 0.13 K, disappears with $\tau_c=15$ years. The slowdown remains. The east then warms more than the west: an "El Niño-like" pattern *after* stabilisation.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–2 | Held & Soden 2006, *J. Climate* 19, 5686 (§§1–4; abstract for the $E-P$ pattern) |
| §3 | Staten et al. 2020, *BAMS* 101, E897 |
| Walker circulation; ocean table | IPCC AR6 WGI, Ch. 8, Ch. 9 (see GC11, GC24) |
| §4 thermodynamic vs dynamic | Shepherd 2014, *Nature Geosci.* 7, 703 (pp. 1–3) |
| Heat inventory | von Schuckmann et al. 2020, *ESSD* 12, 2013 (abstract) |
| Tug of war, extremes, land, storylines, scale of §7 | general knowledge and own summary |
| Figure, numbers | `scripts/fig_gc31.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Statements marked in the table | Randall 2004, pp. 425–427; Tomczak & Godfrey, ch. 20, pp. 350–355; Webb, §14.3, pp. 347–348; Segar, Kish & Mills 2018, §3.4.5; later developments are general knowledge |
| Delay model | own extension of the three-box model of GC11 |
