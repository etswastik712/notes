---
title: GC27 The Indian Ocean
aliases: [GC27, Indian Ocean chapter, Arabian Sea and Bay of Bengal chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC27
part: E
by: [paper, own-notes]
status: draft
prereq: ["[[GC26 ENSO Dynamics]]", "[[GC13 Monsoons as Circulation Regimes]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC27 · The Indian Ocean: Dipole, Arabian Sea, Bay of Bengal

◀ [[GC26 ENSO Dynamics]] · [[Global Circulation - Course Map|Course Map]] · [[GC28 Decadal Variability - NAO, PDO, AMV]] ▶

> [!key] After this chapter you can
> - say what is different in an ocean closed to the north and with winds that reverse,
> - explain the Somali Current and the coldest tropical water in summer,
> - derive why the dipole exists only from June to November,
> - contrast the Arabian Sea and the Bay of Bengal: two basins at the same latitude, opposite in almost everything.

## 1. An ocean that breaks the rules
| Rule from the other oceans | Indian Ocean |
|---|---|
| steady easterly trades at the equator | winds reverse twice a year; *westerlies* on the equator in the transitions |
| cold water in the east, warm in the west | warm everywhere; thermocline deep in the east |
| heat exported towards both poles | no northern pole: land at 25° N. Heat must leave southward |
| western boundary current: permanent | reverses with the monsoon |
| upwelling on eastern coasts | on the *western* coast (Somalia, Oman) |

All follow from one map: Asia in the north (GC13).

**Inflow from the Pacific.** The Pacific's sea level is higher than the Indian Ocean's, and there is a gap: the *Indonesian Throughflow* carries water, heat and fresh water west. It increased in the two decades of strong Pacific trades: AR6 assigns this to multidecadal variability rather than a trend.

## 2. The Somali Current
> [!derivation] A Gulf Stream switched on each June
> **1.** The Findlater jet blows along Somalia and Oman to the north-east, 15 m s⁻¹ and more, held by the highlands of East Africa.
> **2.** *Along the coast*: Ekman transport to the right of the wind, i.e. offshore. Cold water rises.
> **3.** *Seaward*: to the left of the jet axis the wind decreases towards the coast: positive curl, upwelling in the open sea too; to the right, downwelling. The Arabian Sea is deepened in the centre.
> **4.** *The current*: northward, up to 3.5 m s⁻¹, typical transport 37 Sv in September. It appears within weeks, much faster than the Gulf Stream could: near the equator Rossby waves are fast (GC10, GC21), and the local wind does the rest.
> **5.** In winter the north-east monsoon reverses it.

> [!connection] Cold water for a warm monsoon?
> The upwelling cools the western Arabian Sea to below 25 °C in July, colder than in winter. The air crossing it is cooled and stabilised; less evaporation there. A weaker upwelling would give more moisture to India. The same wind that brings the monsoon limits it: a negative feedback.

## 3. The dipole
In a **positive Indian Ocean Dipole** the sea off Sumatra is cold, the west warm; rain moves from Indonesia to East Africa.

> [!derivation] Bjerknes feedback with an expiry date
> Needed for growth: easterlies on the equator *and* a shallow thermocline in the east, so that wind can bring up cold water off Java and Sumatra. Both exist only from late spring until autumn, when south-easterly winds blow along Sumatra. Then: cold east → less rain there → easterly anomalies → more upwelling → colder east. In November–December the monsoon wind reverses, upwelling stops, and the anomaly dies within weeks.
> As a model, $\dot D=R(\text{month})D+\text{noise}$, with $R>0$ only July to October: figure (a). The spread of $D$ peaks in autumn, though the noise is the same all year.

![[fig_gc27_indian.png|980]]
*Figure GC27.1. (a) Dipole model. (b) Average of strong El Niño events in a chain of models: Pacific (GC26), dipole, basin warming with a memory of five months. (c) Schematic density profiles. Script `fig_gc27.py`; idealised numbers.*

**With or without ENSO?** El Niño in its growing phase puts easterly anomalies on the equatorial Indian Ocean, and a positive dipole is more likely. But dipoles also occur alone. In my model with a weak link (correlation 0.28) half of all strong positive dipoles come without El Niño. AR6 agrees in substance: correlated with ENSO, yet able to develop by internal feedback.

## 4. The basin as a capacitor
> [!derivation] Why ENSO acts after its death
> El Niño's weakened Walker cell gives clear skies and weak winds over the Indian Ocean: less evaporation, more sun. Slab: $\dot B=aE-B/\tau$ with $\tau\approx5$ months. The basin *lags* the Pacific by about four months and is still warm the next summer, when El Niño is gone (figure b). Cai et al.: "like a battery charging a capacitor".
> The warm basin then acts by itself (Gill response, GC11): a Kelvin wave eastward, an anticyclone over the north-west Pacific. Results: heavy rain in the Yangtze valley and Japan, fewer typhoons early in the season, and easterlies that push the Pacific towards La Niña.

## 5. The Indian monsoon between two oceans
- **El Niño** weakens the summer monsoon on average: sinking over South Asia.
- **Positive dipole**: often compensates, by moisture from the warm west and a local overturning from the cold east to India. 1997: strongest El Niño of its time, strong dipole, normal rain. (Often told; the year's rain not checked by me.)
- The relation of ENSO and monsoon seems to have weakened after the 1970s. Proposed: Atlantic influence, different types of El Niño, or *chance*: correlations of 0.5–0.6 over 20-year windows fluctuate by themselves by ±0.16.

> [!example] Worked example 1 · chance in correlations
> For a true correlation −0.55 and a window of $n=21$ years, the standard error is $(1-r^2)/\sqrt{n-2}=0.16$. Values between −0.25 and −0.8 occur without any change in climate. A "breakdown" to −0.2 once in a century needs no explanation. Same caution as in GC25.

## 6. Two seas
| | Arabian Sea | Bay of Bengal |
|---|---|---|
| fresh water | evaporation wins; salinity 36–36.5 | rivers + rain; 32 and less in the north |
| summer | strong wind, upwelling, cools by several degrees | remains above 28 °C |
| surface layer | deep mixing | thin, held by salt; [[Barrier Layer]] |
| life | bloom in summer and winter | poor: nutrients stay below |
| cyclones | few, increasing in recent years | several a year; the deadliest of history |

> [!derivation] Why does the Bay not mix?
> Energy to mix a surface layer of thickness $h$ with an equal layer below: $\tfrac14g\,\Delta\rho\,h^2$. Bay: $\Delta\rho=2.3$ kg m⁻³ at 20 m (of which 2.1 due to *salt*); Arabian Sea 0.6 kg m⁻³ at 40 m. Both about 2200 J m⁻²: **a 20 m layer in the Bay resists as well as 40 m in the Arabian Sea.** At equal depth the Bay's is four times as strong. And its wind is weaker: energy input $\propto u_*^3$.
> Result: the sun's heat stays in a thin layer, the sea remains above 28 °C, convection returns again and again, it rains, rivers rise, the layer stays fresh. A loop by which the monsoon keeps its own hot water bottle.

**Oxygen.** Water below 150 m in the Arabian Sea is old: closed in the north, fed only from the south; above it sinks the rain of dead plankton from the upwelling. It is one of the world's three great oxygen minimum zones, with nitrate being consumed by bacteria and N₂O escaping. The Bay is nearly as poor in oxygen.

## 7. The fastest warming ocean
AR6: since the 1950s surface warming was fastest in the Indian Ocean and in the western boundary currents (*very high confidence*). Consequences to be thought through with the tools of this sub-vault:
1. Smaller land–sea contrast in temperature, but more moisture (GC13): rain up, circulation down.
2. A warm Indian Ocean *relative to the Pacific* strengthens Pacific trades: part of the observed cooling there (GC11).
3. Arabian Sea cyclones: higher potential intensity (GC20).
4. More marine heatwaves; corals.
5. Stronger stratification, less nutrients, less oxygen.

## Going deeper I · How the heat gets out
> [!derivation] Export against the wind
> **1.** The northern Indian Ocean gains heat in the annual mean: about 50 W m⁻² north of the equator over $1.6\times10^{13}$ m²: 0.8 PW at most (products differ by a factor of two).
> **2.** No current leaves to the north. Hence a net transport *south* across the equator, mainly in summer.
> **3.** Mechanism: in summer the wind is *easterly* south of the equator and *westerly* north of it (the flow turns). Ekman transport: south of the equator to the left of an easterly wind → southward; north of it to the right of a westerly wind → southward too. Both sides push warm surface water **south**. Below, cold water flows north in the Somali Current to upwell.
> **4.** 10 Sv × 10 K × $4.1\times10^6$ = 0.4 PW. In winter all reversed, but weaker.

The sea thus exports heat to the *winter* hemisphere just when the atmosphere's cross-equatorial cell does the same ([[GC12 The Energetics of the ITCZ|GC12]], [[GC13 Monsoons as Circulation Regimes|GC13]]): both are driven by one wind. Ocean transport dampens the monsoon by relieving the northern summer of part of its heat.

> [!pitfall] On the equator Ekman theory fails
> $\tau/\rho f$ diverges at $f=0$. The water crosses in a thin "roll" below the surface, southward transport at 50 m, while the wind drives the uppermost metres north. Whoever only looks at drifters sees the opposite of the heat transport.

## Going deeper II · Jets twice a year
Between the monsoons (April–May, October–November) the equator has *westerly* wind. It drives an eastward surface jet (Wyrtki jet) of 1 m s⁻¹ within weeks.

> [!example] Worked example 2 · acceleration without Coriolis
> On the equator: $\partial_tu=\tau/\rho H$. $\tau=0.05$ N m⁻², $H=70$ m: $7\times10^{-7}$ m s⁻², after 20 days 1.2 m s⁻¹. Then the pressure gradient, set up by Kelvin and reflected Rossby waves, stops it. Basin width 6000 km: Kelvin wave 26 days, return as Rossby 77 days: together about 100; the half-year forcing is close to *resonance* with the second mode of the basin (period $4L/c$ for the first mode = 103 days; for the slower second mode, 180).
> The jet piles warm water off Sumatra: deep thermocline in the east. In a positive dipole year the autumn jet *fails*: the thermocline there stays shallow, the cold anomaly remains.

## Going deeper III · Two seas under a cyclone
> [!derivation] Which sea feeds the storm better?
> A cyclone stirs to about 60 m. Before the monsoon:
> - **Bay:** 20 m at 29.5 °C above *equally warm or warmer* salty water (barrier layer to 50 m). After mixing: about 29.2. Cooling 0.3 K.
> - **Arabian Sea:** 40 m of 29.5, below falling to 26 at 60 m. After mixing: 28.9, cooling 0.6 K; in October with a layer of 25 m, 1 K. (Illustrative profiles.)
>
> The Bay thus gives more fuel in the seasons in which salt is stratified most (October–November). With [[GC20 Tropical Cyclones|GC20]]: 1 K in SST under the storm is 2.7 m s⁻¹ of potential wind.

**Oxygen as a budget.** At 300 m in the Arabian Sea: supply by currents from the south (200 µmol kg⁻¹ at entry), consumption about 7 per year: exhausted after 30 years. The age of the water there is just of this size. So it needs little: 20 % more consumption or 20 % slower supply widens the oxygen-free zone. In the Bay the same transit time, but clay from the rivers makes particles sink faster: less is respired at medium depth, a trace of oxygen is left. *Mud decides on nitrogen loss.* (Argument from the literature, general knowledge.)

> [!connection] What you could watch from home
> The satellite chlorophyll map of August shows the whole chapter: green off Somalia, Oman and Kerala (upwelling), blue in the Bay except at river mouths. The map of salinity from the same month: brown and blue exchanged.

> [!verify] Things still open
> 1. Why did the central Indian Ocean warm so strongly? Weak summer winds, greenhouse gases, throughflow, Atlantic: shares unknown.
> 2. Do positive dipoles become more frequent? Models say yes, with a mean state (shallow eastern thermocline) that is wrong in many of them.
> 3. How large is the monsoon's response to upwelling off Somalia? Sign clear, amount not.

## Going deeper IV · The current that flows against the wind
Along Peru, Namibia and California the wind blows toward the equator, the surface current goes with it, and cold water rises. Off Western Australia the wind is the same. The water is **warm**, the current runs **south**, against the wind, at up to 1.5 m s⁻¹ in May, and there is no upwelling fishery. The Leeuwin Current is a permanent exception with a clear reason.

> [!derivation] A competition of two forces
> **1.** Along an eastern coast (no flow through the coast) the balance along the shore is between wind stress, pressure gradient and friction.
> **2.** *Pressure gradient.* Warm, light water from the Pacific comes through Indonesia. So the sea off north-western Australia stands high; off the south-west it is cold and low. Difference along the coast: about **0.5 m** in steric height; along other eastern coasts not more than 0.1.
> **3.** Offshore, this gradient is balanced by Coriolis: a broad geostrophic flow *toward* the coast, onshore, over 2000 km.
> **4.** At the coast it cannot go on. The water turns and accelerates down the pressure gradient, to the south.
> **5.** Numbers over $L=2000$ km: $g\,\Delta\eta/L=2.5\times10^{-6}$ m s⁻². The opposing wind on a layer of 100 m: $\tau/(\rho H)=0.1/(10^5)=1\times10^{-6}$. **The pressure gradient wins by a factor of 2.5.** With Peru's 0.1 m it would lose by a factor of 2.
> **6.** The onshore flow of step 3 is also larger than the offshore Ekman transport: hence no upwelling.

> [!key] It feeds itself
> The current brings warm water south, where it loses much heat to the air. Cooling makes it dense, and lowers the sea level *there*. That keeps up the gradient which drives it. Its strength therefore follows the throughflow: strong in La Niña, when the western Pacific stands high, weak in El Niño. The marine heatwave of early 2011, which destroyed kelp forests along this coast, was an extreme Leeuwin Current after a La Niña.

The current of western India in winter (GC18) works in the same way.

## Going deeper V · Why the throughflow runs fastest against the wind
Water flows from the Pacific to the Indian Ocean through Indonesia. In northern winter the monsoon blows across the passages from the west, *against* it, and in summer from the east with it. Maximum flow is in August, minimum in February: just what one expects from the local wind? T&G show that the local wind is not the driver.
1. The driver is the pressure difference between the two oceans, about 0.2 m of sea level or more.
2. The western Pacific side varies little with season. The *Indian* side varies much.
3. In May and November the equatorial jets bring water to Sumatra and raise the sea level: throughflow reduced. In August the south-east monsoon draws water away from Java by Ekman transport: sea level low, throughflow strong.
4. So the season is decided on the *downstream* side.

*Its size* was, when T&G wrote, a matter of dispute: estimates between 2 and 20 Sv. Today about 15 Sv (GC24, *Reading*). *Its transformation:* tides in the narrow, deep basins mix so strongly that the salinity layers of the Pacific vanish. The temperature gradient survives, because the Sun keeps heating the top. The water that comes out is uniform in salt and stratified in temperature: a water mass made by *tides*, recognisable across the whole Indian Ocean as a fresh front at 10–15°S. South of it is ventilated subtropical water, north of it old water poor in oxygen, which gets renewed only through the western boundary current in the summer monsoon.

> [!connection] The strongest current of the southern hemisphere's west
> The Agulhas carries about 70 Sv near 31°S, and more downstream, gaining 6 Sv in each 100 km, up to 95–135 Sv near 35°S. It flows past the end of Africa, because it has inertia and because the wind curl reaches further south than the continent. Then it turns back on itself (**retroflection**) and flows east. Where it turns, rings of 300 km pinch off: 5–15 Sv of warm, salty Indian water enter the Atlantic. That is a second route for the return flow of the overturning (GC24), and it gets stronger if the westerlies move south. Because it is warm under cool dry air it gives off 75 W m⁻² all year round, and because swell from the Southern Ocean meets it head-on, it makes waves of 20 m.

## Reading the papers
**Vecchi and Harrison (2007).** How should one observe an ocean whose currents reverse twice a year? The authors build the observing system *in a model*: they let virtual floats (one per 3° × 3°), ship lines and moorings measure a simulated Indian Ocean, add realistic noise (0.1 °C in the mixed layer; 7 m of up and down of the layers beneath), and test whether the known truth can be reconstructed. Floats reporting every ten days suffice for changes from year to year; for the rapid equatorial waves moorings are needed. Surprising detail: reporting *more often* (5 days) *degrades* the result for interannual variability. (Think why: a float has a limited number of cycles; and drifting apart.) Today's IndOOS follows these results. It is a method worth knowing: test the instrument before building it.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Monsoon]], [[Bjerknes Feedback]], [[Upwelling]], [[Barrier Layer]] · **Leads to:** teleconnections (GC29), warming (GC31) · **Concepts:** [[Indian Ocean Dipole]], [[Indian Ocean Basin Mode]], [[Somali Current]], [[Indonesian Throughflow]].

## Summary
> [!summary] Cheat sheet
> - Closed in the north, reversed winds: upwelling in the west, warm in the east.
> - Dipole: Bjerknes feedback from June to November only.
> - Basin warming: response to El Niño, 1–2 seasons later, outlives it.
> - Bay: salt-stratified, hot, rainy. Arabian Sea: salty, wind-mixed, cooled.

## Practice
1. Estimate the offshore Ekman transport per 1000 km of coast at 10° N for $\tau=0.3$ N m⁻². Compare with Peru's (0.1 N m⁻², 10° S).
2. Why does the thermocline slope *down to the east* in the equatorial Indian Ocean?
3. How much does the northern Bay's surface salinity sink if 1 m of river water is spread over it and mixed over 20 m ($S=34$)?
4. A positive dipole develops in July. Give your forecast for November in Kenya, Java and south-eastern Australia.

> [!example]- Solutions
> 1. $\tau/(\rho f)=0.3/(1025\times2.53\times10^{-5})=11.6$ m² s⁻¹; ×10⁶ m = 11.6 Sv. Peru: 3.9 Sv.
> 2. Annual mean wind on the equator is westerly (strong jets in spring and autumn).
> 3. $34\times20/21=32.4$.
> 4. Kenya: heavy short rains, floods (2019). Java: drought, fires. South-eastern Australia: dry spring, preconditioned for fires.

### Longer problems
1. The jet of the Somali Current: 2 m s⁻¹, 100 km, 200 m. Transport? Which wind curl feeds it over a width of 5,000 km?
2. Dipole of ±1 K: What pressure difference by (GC11.D1) and which wind over 5,000 km ($r=1/$day)?
3. Trend of the Indian Ocean +0.15 K per decade against interannual noise of 0.2 K. After how long is it visible at two standard errors?

> [!example]- Solutions to the longer problems
> **1.** Triangle profile ½: 20 Sv. $20\times10^6/5\times10^6=4$ m² s⁻¹; × $\rho\beta$ (2.2×10⁻¹¹) = $9\times10^{-8}$ N m⁻³: typical of the summer monsoon.
>
> **2.** 2 K × 0.77 = 1.5 hPa; $150/1.15/5\times10^6=2.6\times10^{-5}$; × 86400 = 2.3 m s⁻¹ easterly anomaly: enough to stop the jets of autumn.
>
> **3.** $2\times0.2\sqrt{12/n^3}=0.015$ → $n^3=8533$ → 20 years.

### Problems on the book sections
1. In the Leeuwin balance, what wind stress would just stop the current?

> [!example]- Solutions
> **1.** $\tau=\rho Hg\Delta\eta/L=1025\times100\times2.45\times10^{-6}=0.25$ N m⁻²: a gale, blowing all year.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Dipole and basin mode: season, mechanisms, impacts | IPCC AR6 WGI, Annex IV.2.4 |
| Interaction with Pacific, capacitor, monsoon–ENSO relation, throughflow | Cai et al. 2019, *Science* 363 |
| Throughflow assessment, fastest warming | IPCC AR6 WGI, Ch. 9 |
| Somali Current, Arabian Sea warming | Wikipedia articles saved in the library |
| Barrier layer, salinity | [[GC17 The Ocean Mixed Layer]], [[GC18 Freshwater, Salinity and Buoyancy]] |
| Oxygen, cyclone counts, upwelling temperatures, table of §1 | general knowledge |
| Models, energies, figure | `scripts/fig_gc27.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Leeuwin Current | Tomczak & Godfrey, ch. 11, pp. 195–198; force estimate worked here; the 2011 heatwave is general knowledge |
| Throughflow, tidal mixing, hydrographic front, Agulhas | Tomczak & Godfrey, ch. 11, pp. 176–194, ch. 12, pp. 205–212, ch. 13, pp. 223–227 |
