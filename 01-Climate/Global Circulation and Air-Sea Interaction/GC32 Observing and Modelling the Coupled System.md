---
title: GC32 Observing and Modelling the Coupled System
aliases: [GC32, Observing system chapter, Coupled models chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC32
part: F
by: [paper, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[GC31 The Circulation under Warming]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC32 · Observing and Modelling the Coupled System

◀ [[GC31 The Circulation under Warming]] · [[Global Circulation - Course Map|Course Map]] · [[GC33 Low Clouds over Cool Water]] ▶

> [!key] After this chapter you can
> - say which instrument measures which quantity, and with what error,
> - estimate how many floats an ocean full of eddies needs,
> - explain what a reanalysis is, and why its trends deserve mistrust,
> - describe a climate model honestly: equations, parameterisations, tuning, bias,
> - state how far ahead weather, monsoon spells, El Niño and climate can be known, and why.

Every number of the thirty-one chapters before came from an instrument or a model. This last chapter asks how.

## 1. Who measures what
| Quantity | Instrument | Remark |
|---|---|---|
| T and S, 0–2000 m | Argo floats | every 10 days, 3° spacing |
| Sea level → surface currents | altimeters | since 1992 |
| SST | infrared, microwave | clouds; coarse |
| Wind stress | scatterometer | measures roughness, relative to the current |
| Rain, vapour | microwave, radar | since the 1980s, 1998 |
| Overturning | cable + moorings (RAPID, OSNAP) | since 2004, 2014 |
| Fluxes | reference buoys, ships | a few dozen points |
| Radiation balance | CERES | changes precise, absolute value not |

**Argo.** Before 1999 the winter of the southern ocean was practically unknown. In twenty years, floats have delivered more than two million profiles of the upper 2000 m, accurate to 0.002 °C, 2.4 dbar and 0.01 in salinity (Wong et al. 2020): more than all ships in history. Extensions: *Deep* (to 6000 m) and *Biogeochemical* (O₂, nitrate, pH, chlorophyll, light).

## 2. How many floats?
> [!derivation] Sampling
> An eddy makes the local temperature deviate by about 0.7 K, though nothing has happened to climate. $N$ independent profiles reduce this error to $\sigma/\sqrt N$. Test with an artificial ocean of 6000 × 6000 km (figure a):
> | Profiles | one per | error | as flux over 1 year (0–700 m) |
> |---|---|---|---|
> | 60 | 770 km | 0.09 K | 8 W m⁻² |
> | 600 | 240 km | 0.03 K | 2.7 |
> | 2000 | 130 km | 0.02 K | 1.6 |
>
> The warming sought: about 0.07 K in ten years for 0–700 m. A single snapshot of 600 profiles suffices for a decade's trend, not for a single year. Argo repeats every ten days and eddies change: errors fall further.

**Accuracy decides, not precision.** An error of 0.002 K *common* to all sensors would equal half a year of warming of the upper 2000 m (0.0043 K a year). Hence the great effort on calibration against ships.

## 3. The unclosed budget
> [!derivation] Why fluxes cannot give the heat uptake
> Earth's imbalance: 0.87 W m⁻². The surface balance is the sum of +168, −66 to −86, and smaller terms (GC01, GC16). Best buoys: random daily error 15, target for bias 5 W m⁻² (Cronin et al. 2019), today met only at reference stations. **5 W m⁻² is six times the signal.** Global warming can therefore not be measured by adding fluxes, but by the *change of heat content* (Argo) and by satellites for its variation.
> Needed according to the review: 500–1000 platforms, one to three in each 10° box; satellites that measure air temperature and humidity near the surface at the same time as SST and wind (concept FluxSat).

![[fig_gc32_observing.png|980]]
*Figure GC32.1. (a) Error of the mean temperature of an artificial eddying ocean. (b) Size of terms and errors (values from GC16, Cronin et al., von Schuckmann et al.; the last bar illustrative). (c) Schematic skill curves: weather from error growth, MJO and SST from their memory, El Niño from the model of GC26. Script `fig_gc32.py`.*

## 4. Reanalysis
A weather model is run over the past and corrected every few hours by all observations of the time. Result: complete, physically consistent fields; most maps in this field come from them.

> [!pitfall] Three warnings
> 1. **Trends:** satellites came in 1979, microwave sensors in 1998, Argo in 2004. Each step can look like a climate shift. Example: a widening of the tropics of up to 3° per decade that did not exist (GC31).
> 2. **Fluxes** (rain, evaporation, heat) are *not* observed but model products.
> 3. **Budgets do not close:** each correction adds or removes heat and water.
>
> Rule: at least two reanalyses *and* one data set that is not one.

## 5. What is in a climate model
1. **Solved:** momentum, mass, heat, vapour, salt on a grid (100 km typical; ocean 25–100 km).
2. **Parameterised:** everything smaller: convection, cloud, boundary layer (GC15), bulk fluxes (GC16), mixing (GC17), ocean eddies (GC22), gas exchange (GC19).
3. **Coupled:** every hour or so fluxes are exchanged; no fresh correction of the sea temperature.
4. **Tuned:** a few uncertain parameters are chosen so that the radiation balance is right.

> [!derivation] Why resolution is so expensive
> Cells ten times smaller: 10 × 10 more columns and a time step ten times shorter: **1000 times** the cost. Ocean eddies at 60° (7 km) are just now reachable for century-long runs; clouds (100 m) are not.

**Stubborn biases**, all with causes in this sub-vault:
- *Double ITCZ*: too much rain south of the equator (GC12: energy balance, low clouds).
- *Cold tongue too far west and too cold*: affects ENSO diversity and feedback (GC26).
- *Tropical Atlantic reversed*: east too warm; disturbs links between basins (Cai et al. 2019).
- *Warm water off Peru, Namibia*: too little stratocumulus, too weak coastal wind.
- *Southern Ocean too warm*: supercooled cloud water.
- *Gulf Stream separates too far north*; AMOC too stable? (GC24)

> [!intuition] How to trust a wrong model
> No model is right in every respect; the question is whether it is right *for your question*. Three checks: Is there a theory that gives the same sign (Parts A–D)? Do models with different errors agree? Is there an observable today that ties the spread together (emergent constraint)? "All 40 models agree" alone is weak: they share grid size and ideas.

## 6. How far can one see?
> [!derivation] Two kinds of predictability
> **First kind** (initial state): small errors double in about two days; weather is lost after two weeks. What lasts longer has *memory*: MJO 3–4 weeks (GC14), the stratosphere weeks (GC09), El Niño 6–12 months (GC26), large SST anomalies a year (GC25), subpolar Atlantic several years (GC28).
> **Second kind** (boundary conditions): not *which* weather, but its statistics. Summer is warmer than winter although nobody can forecast 15 July. In the same way more CO₂ shifts the statistics.
> The sea connects both: slow enough to remember, large enough to be heard.

For forecasts use **ensembles**: 50 runs with slightly different beginnings; their spread is the message.

## 7. What you can do yourself
All freely available (addresses to be looked up; general knowledge): ERA5 (reanalysis), Argo (via the global data centres), CERES, GPCP (rain), OISST, RAPID time series, CMIP6 output.

> [!example] Five projects with the tools of this sub-vault
> 1. Plot the zonal-mean streamfunction from ERA5; compare its edge with Held–Hou (GC02) for each month.
> 2. Lag correlation SST–heat flux in the Gulf Stream and in the open Atlantic (GC25).
> 3. Fit the recharge oscillator to Niño-3.4 and warm-water volume: period, damping, noise (GC26).
> 4. T–S diagram and barrier layer from two Argo floats: Bay of Bengal, Arabian Sea, May (GC17, GC27).
> 5. Compute the red-noise test of GC28 for the AMV index.

## Going deeper I · Combining a model with a measurement
> [!derivation] The Kalman step in one dimension
> **1.** The model says $x_b=20.0$ °C with error $\sigma_b=1.0$; a buoy says $y=21.0$ with $\sigma_o=0.5$.
> **2.** Seek the weighted mean $x_a=x_b+K(y-x_b)$ with the smallest expected error. Error variance: $(1-K)^2\sigma_b^2+K^2\sigma_o^2$. Derivative zero:
> $$\boxed{K=\frac{\sigma_b^2}{\sigma_b^2+\sigma_o^2}}=0.80,\qquad x_a=20.8\pm0.45 .\tag{GC32.D1}$$
> **3.** The result is better than *both* sources. This is all of data assimilation; the rest is dimensions: $x$ has $10^9$ components, and $\sigma_b^2$ becomes a matrix that says how an error in the wind here is related to an error in temperature there.
> **4.** Because of this matrix, a satellite's radiance improves the *wind*, and a surface pressure the temperature aloft.

**Weakness:** the formula assumes errors without *bias*. If the model is always 1 K too cold, each correction pulls it up and it sinks back: a permanent artificial source of heat. It appears in reanalysis as non-closure: 5–10 W m⁻² in the global mean, ten times the imbalance of the Earth.

## Going deeper II · The time step, and what costs what
> [!derivation] Courant's condition
> Information must not cross more than one cell per step: $\Delta t<\Delta x/c$. With sound waves filtered, fastest is $c\approx300$ m s⁻¹: 100 km → 5 minutes; 1 km → 3 seconds. A century at 100 km: $10^7$ steps × $6\times10^6$ cells; at 1 km: $10^9\times6\times10^{10}$: **a million times more**. With computing power doubling every two years: 40 years of waiting. That is why parameterisations will accompany us, and why machine learning is tried to replace them (or, for weather, the whole model).

| Grid | Resolved | Still guessed |
|---|---|---|
| 100 km | jets, planetary waves, large lows | convection, ocean eddies, cyclones |
| 25 km | fronts, cyclones (too weak) | convection |
| 3–5 km | cloud clusters, MJO partly | single clouds, turbulence |
| 100 m | cumulus | droplets, leaves |

> [!derivation] Error growth with scales
> Doubling time is not constant: *small* scales double their errors in minutes to hours, large ones in days. An error in clouds spreads upwards in scale until it reaches the lows. So halving the initial error at large scale buys two days, but finer observations in the small scales buy less and less: Lorenz (1969) concluded a *finite* horizon, 2–3 weeks, even with arbitrarily good observations.

## Going deeper III · Emergent constraints, and how they fail
> [!derivation] Principle
> In an ensemble of models, a quantity observable *today* ($X$: seasonal cycle, response to El Niño) correlates with a *future* one ($Y$: snow feedback, carbon loss). Measure $X$ → narrow down $Y$.
> Conditions: (1) a mechanism, not just $r$; (2) works in another generation of models; (3) error of the observation included.
> *Success:* snow–albedo feedback from the seasonal cycle. *Failures:* several constraints on climate sensitivity found in CMIP5 vanished in CMIP6: with 30 models and 1000 possible $X$, some correlations come by chance (GC29, example 1).

> [!example] Worked example 2 · agreement of models
> 30 models, 27 with a wetter region. Independent like coins? Then chance $<10^{-5}$. But many share code, grid, schemes: effective number perhaps 8–10; 9 of 10: chance 1 %. And *common* errors (cold tongue!) do not show in any count. Agreement is evidence for robustness within the family, not for truth.

## Going deeper IV · A checklist for reading a paper in this field
1. Which *observations*, over which years; was there a change of instruments?
2. Anomaly relative to what? Was a trend removed, and how?
3. How many *independent* data? (GC28)
4. Smoothed? Show me the raw data.
5. Is there a *carrier* and the correct lag? (GC25, GC29)
6. Prescribed or coupled SST? (GC25)
7. Is the *budget* closed: energy, water, momentum? (GC01, GC07, GC18)
8. Mean of models or range?
9. Which outcome would have refuted the authors?
10. What does the *simplest* theory of these chapters give for the order of magnitude?

> [!intuition] The end is the beginning
> GC01 started with one watt per square metre that does not balance. To see it, one needs 4,000 robots, a dozen satellites, reanalyses, and a theory that says where to look. Thirty-two chapters later the number has a history: Sun in the tropics, cells, storms, wind on water, sinking off Greenland and Antarctica, a slow Pacific. You can now ask of each headline on climate: *which of these does it speak about, how large is it, and how does one know?*

## Going deeper V · Why two weeks? The arithmetic of lost forecasts
§6 states: small errors double in about two days, and weather is lost after two weeks. Better observations should help. They help surprisingly little, and Lorenz showed why. (After Randall's account.)

> [!derivation] Each finer scale adds less
> **1.** An error in scale $L$ grows within one turnover time of eddies of this size, $\tau(L)\sim L/U(L)$, and then contaminates scale $2L$.
> **2.** A perfect observation of everything larger than $L$ leaves an error at $L$. It needs $\tau(L)+\tau(2L)+\tau(4L)+\dots$ to reach the largest scales. This sum is the **predictability time**.
> **3.** If velocity falls with scale as $U\propto L^{1/3}$ (energy spectrum $k^{-5/3}$, as observed below some hundred km), then $\tau\propto L^{2/3}$: each halving gives a *shorter* contribution, by the factor 0.63. The series converges:
> $$T_\text{max}=\frac{\tau_0}{1-2^{-2/3}}=2.7\,\tau_0.\tag{GC32.B1}$$
> **4.** With $\tau_0=3.4$ days for the largest eddies (5000 km): 9 days. Observing down to 40 km instead of nothing smaller than 5000 gives 8.8 of these 9. **A thousand times more data then gives a few hours.**
> **5.** If instead $U\propto L$ (spectrum $k^{-3}$, as observed between 500 and 5000 km), $\tau$ is constant and each halving gives the same gain, a full $\tau_0$. In that range better resolution pays. This is what the last 40 years of forecasts have used up: *about one day of skill per decade*.

> [!key] The limit is not in the computer
> It is a property of the atmosphere: how energy is distributed among scales. A slower and larger planet with fewer small eddies would be more predictable. The *tropics* saturate faster relative to their (small) variance in short range, and yet offer the longest memory at seasonal range, because the sea decides.
> A definition worth remembering: **a flow is turbulent if its predictability time is shorter than the time you are interested in.** Whether the atmosphere is turbulent is thus a question to the user: for tomorrow no, for next month yes.

> [!example] What a forecast map still knows
> Stull reproduces an estimate of the European centre: clouds are forecast usefully for 2–12 hours, fronts 12–36 hours, long waves for many days. So on a map for day 5 one should read the ridges and troughs and *ignore the fronts*, although the computer draws them just as sharply as on day 1. A map does not show its own uncertainty. That is why one runs an ensemble.

**How it began.** Lewis Fry Richardson computed the first forecast by hand, published in 1922. For six hours he needed six weeks, and the pressure change was wrong by a factor of about ten or more. Not since the method was wrong, but since the initial winds and pressures were *not in balance*: the computed atmosphere rang like a bell with gravity waves (GC10). When his data are smoothed the same equations give a sensible forecast. The modern successor of that smoothing is called initialisation; it is built into data assimilation.

## Going deeper VI · Assimilation as a least-squares problem
*Going deeper I* derived the weights of two pieces of information. In practice the instrument often does not measure what the model computes. A satellite measures radiance, not temperature. The remedy is to turn the question round.

> [!derivation] Ask the model what the satellite would see
> **1.** Define a cost for each candidate state $A$: distance from the first guess $F$ and from the observation $Y$, each in units of its error:
> $$J(A)=\frac12\left[\frac{(F-A)^2}{\sigma_f^2}+\frac{(Y-H(A))^2}{\sigma_y^2}\right].\tag{GC32.B2}$$
> $H$ is the **observation operator**: from the model's state it computes what the instrument should read.
> **2.** If $H(A)=A$, set $J'=0$: $A=\dfrac{F\sigma_o^2+O\sigma_f^2}{\sigma_f^2+\sigma_o^2}$. The Kalman weight of (GC32.D1). ✓
> **3.** If $H$ is Planck's law, look for the minimum numerically. **The radiance is never converted into a temperature.** That conversion would need assumptions; computing the radiance from a given profile needs none.
> **4.** Add the time: let $A$ be the state at the *beginning* of a window of 12 hours and let $H$ include the model run. Then an observation at hour 9 corrects hour 0 along the physics of the model. This is four-dimensional variational assimilation, used at large centres.

> [!example] A buoy against a forecast (Stull)
> First guess 8 m s⁻¹ with an error of 2; a drifting buoy reports 10 with an error of 6. Analysis $8\times\frac{36}{40}+10\times\frac4{40}=8.2$ m s⁻¹, error 1.9. The poor instrument moves the analysis by 0.2. But it is not useless: 1.9 is less than 2, and ten thousand of them are a good instrument.

> [!pitfall] An analysis is not an observation
> Where there are no data the analysis *is* the old forecast. Stull's example is the north-eastern Pacific, a hole in the net of balloons just upstream of Vancouver. In a reanalysis of the Southern Ocean before 1979, before satellites, the same holds for a quarter of the globe. The product has a value at every grid point and does not say which ones are measured. **When a trend in a reanalysis starts in 1979, suspect the observing system first.**

## Reading the papers
**Maher et al. (2019), *Model hierarchies*.** It begins with Box: "All models are wrong but some are useful." Three principles by which to order models: *dynamics* (which equations?), *processes* (which physics switched on?), *scale* (which domain and grid?). The simple models of these chapters all have a place there: Held–Hou, Matsuno–Gill, Holton–Mass for the stratosphere, dry core with relaxation, aquaplanet. Read it with a pencil: for each chapter note where on the three axes its model lies, and what lies *one step above*.

**Collins et al. (2018).** Three frontline problems: response of storms, blocks and jets; links between ocean basins and to higher latitudes; theory for the nonlinear interaction of dynamics and physics. And three tools: high-resolution coupled models, *pacemaker experiments* (one ocean follows observations, the rest is free: the clean test for "who drives whom"), hierarchies.

**Wong et al. (2020), *Argo 1999–2019*.** Two million profiles. Accuracy after correction: 0.002 °C, 2.4 dbar, 0.01 in salinity. Instruments age: within two years fewer than 10 % of the floats need a salinity correction; after 280 cycles 40 % need more than 0.01. The gain in salinity over a decade, which one would like to measure, is of the same size (GC18). Behind each climate curve there are people who compare sensors.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** every chapter, esp. [[GC01 Energy In, Energy Moved, Energy Out]], [[Bulk Aerodynamic Formulas]] · **Concepts:** [[Argo Programme]], [[Reanalysis Data]], [[Parameterisation]], [[Climate Predictability]] · **Across subjects:** sampling theory, chaos, numerical methods, Bayesian estimation.

## Summary
> [!summary] Cheat sheet
> - Error $\sigma/\sqrt N$; eddies 0.7 K; decade's trend visible with hundreds of profiles.
> - Imbalance 0.87 W m⁻²; flux bias 5: heat content is the better thermometer.
> - Reanalysis: consistent, but trends suspicious.
> - Grid × 1/10 = cost × 1000.
> - Weather 2 weeks, MJO 4 weeks, ENSO a year; climate: boundary conditions.

## Practice
1. How long does an altimeter with 3 cm single error need to find a sea-level trend of 3.5 mm a year, if errors were independent every ten days? Why is reality harder?
2. A model has rain right in the mean over India, but too much drizzle and too few heavy days. Which quantities for climate change will it get wrong?
3. In 2002 a reanalysis shows a jump in evaporation over the Southern Ocean. List your steps.
4. Take one statement of these notes that seemed surprising to you. Which observation would refute it?

> [!example]- Solutions
> 1. Trend error $=\sigma\sqrt{12/n}/T$ with $n=36T$: $30\ \text{mm}\times0.577/T^{1.5}<1.75$ mm a year → $T\approx4.6$ years. In reality drift of instruments and El Niño, that is *correlated* errors.
> 2. Extremes, runoff, soil moisture; perhaps also the vertical heating profile and thus the circulation.
> 3. Observing-system changes in that year? Independent flux products, buoys, water balance; other reanalyses; physical plausibility (wind? SST?).
> 4. Open: this is the attitude to take along.

### Longer problems
1. Two independent observations, 20.0 ± 0.5 and 20.6 ± 0.3. Best estimate?
2. A model needs one day of computing for a year at 100 km. For 25 km?
3. Of 40 models 10 are selected because they reproduce the trend of the last 30 years. Why may this be a mistake?

> [!example]- Solutions to the longer problems
> **1.** Weights 4 : 11.1 → 20.44 ± 0.26.
>
> **2.** Factor 4³ = 64: two months per year. A century: 17 years. In practice one uses more processors, not more time.
>
> **3.** The trend contains chance (one realisation). Good agreement may be luck; one selects on noise and becomes too confident. Better: criteria for processes, and large ensembles to know the share of chance.

### Problems on the book sections
1. With (GC32.B1), how much is gained by going from a grid of 100 km to 10 km when $\tau(5000\text{ km})=3.4$ days?
2. A satellite and a balloon measure the same temperature with errors of 1.0 and 0.5 K, the first guess has 0.7 K. Error of the analysis?

> [!example]- Solutions
> **1.** Turnover at 100 km: $3.4\times(0.02)^{2/3}=0.25$ d. The sum of all smaller scales below it is at most $2.7\times0.25\times0.63=0.43$ d. Ten hours, for a thousand times the cost.
>
> **2.** $1/\sigma^2=1+4+2.04=7.04$: 0.38 K.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Argo numbers and extensions | Wong et al. 2020, *Front. Mar. Sci.* 7, 700 (abstract, introduction, data section in part) |
| Flux accuracy and targets | Cronin et al. 2019, *Front. Mar. Sci.* 6, 430 (abstract, introduction) |
| FluxSat | Gentemann et al. 2020, *Remote Sens.* 12, 1796 (abstract, introduction) |
| Imbalance | von Schuckmann et al. 2020, *ESSD* 12, 2013 |
| Bias in the tropical Atlantic, ENSO bias | Cai et al. 2019; Timmermann et al. 2018 |
| Spurious widening | Staten et al. 2020 |
| Model description, other biases, reanalysis history, predictability limits, data sets | general knowledge |
| Figure, sampling test | `scripts/fig_gc32.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Sources of forecast error, diminishing returns, definition of turbulence, tropical predictability | Randall 2004, §§10.8–10.9, pp. 379–394 (Lorenz 1969, Shukla 1985 not read); sum (GC32.B1) and numbers computed here, `scripts/gc_book_numbers.py` |
| Richardson, skill by scale, cost function, observation errors, data void | Stull 2017, ch. 20, pp. 757–770 (eqs. 20.14–20.22, Table 20-2); balance as the cause of Richardson's error and four-dimensional assimilation are general knowledge |
