---
title: GC13 Monsoons as Circulation Regimes
aliases: [GC13, Monsoon regimes chapter, Global monsoon chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC13
part: B
by: [paper, own-notes]
status: draft
prereq: ["[[CL15 Monsoons]]", "[[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC13 · Monsoons as Circulation Regimes

◀ [[GC12 The Energetics of the ITCZ]] · [[Global Circulation - Course Map|Course Map]] · [[GC14 The Madden-Julian Oscillation]] ▶

> [!key] After this chapter you can
> - give two observations that the "giant sea breeze" cannot explain,
> - find the latitude of monsoon rain from the **moist static energy** near the ground,
> - derive the **threshold** above which air must overturn, and the tropical easterly jet,
> - explain the *sudden* onset as a jump between two regimes of the Hadley cell,
> - decide which monsoons fit this picture and which do not.

[[CL15 Monsoons]] explained the monsoon as a land–sea circulation with rotation, friction and moisture. Everything there about forces and winds remains true. This chapter asks the question that comes before: *what decides whether, when and how far such a circulation reaches?*

## 1. Two awkward facts
> [!key] The sea breeze fails twice
> 1. Over India the contrast between land and sea temperature is greatest *before* the onset, in May. When it rains, the land is cooler.
> 2. In years of *poor* monsoon the land is *hotter* than usual.

If heat over land drove the monsoon, hot years should be wet years. And a planet with no land at all, covered with a shallow layer of water, develops a monsoon in models (Bordoni and Schneider 2008): the rain belt jumps off the equator in early summer and the winds reverse, above and below.

The modern view: monsoon rain is the tropical convergence zone, pulled off the equator. Land is needed for only one property: it has **little heat capacity**.

> [!example] Worked example 1 · how fast can a surface follow the Sun?
> For $C\,\dot T=S(t)-BT$, the delay is $\arctan(\omega C/B)$. With $B=20$ W m⁻² K⁻¹ (radiation plus evaporation) and the atmosphere's own heat capacity: 0.5 m of water: 7 days, full amplitude. 10 m: 28 days. 50 m: 66 days, amplitude 42 %. Rain over continents lags the Sun by about a month, the oceanic rain belts by about three.

## 2. Where does it rain? Near the maximum of moist static energy
> [!derivation] Rain just equatorward of the maximum
> **1.** Frequent deep clouds tie the temperature aloft to the air that feeds them: the column is close to the moist adiabat of the sub-cloud air. So the upper troposphere is warm where the *near-surface moist static energy* $h_b=c_pT+Lq+gz$ is high (convective quasi-equilibrium).
> **2.** The edge between two cells is a vertical streamline: air there rises straight up and keeps its angular momentum, so the wind does not change with height: no shear.
> **3.** No shear means, by thermal wind, no horizontal temperature gradient, hence $\partial_yh_b=0$.
> **4.** The boundary of the cell is at the **maximum of $h_b$**. Ascent happens within the cell, on its equatorward side:
> $$\boxed{\text{rain lies just equatorward of the maximum of }h_b}\tag{GC13.1}$$

> [!example] Worked example 2 · why a hot desert is not a monsoon
> | Air | $T$, humidity | $h_b$ (kJ kg⁻¹) |
> |---|---|---|
> | inland, May | 42 °C, 12 % | 332 |
> | equatorial ocean | 28 °C, 80 % | 350 |
> | India, July | 29 °C, 85 % | 357 |
> | 20° S, July | 22 °C, 75 % | 327 |
>
> The hot dry air has *less* energy than equatorial sea air. Thirteen degrees of extra heat are worth 13 kJ kg⁻¹; fifteen grams of extra vapour 38. What makes July the monsoon is moisture. (Typical values chosen by me.)

This explains the second awkward fact: good monsoon years have *more vapour and lower temperature* near the maximum of $h_b$. And it explains what the Tibetan Plateau does best: by blocking the cold, dry air of the north it protects the energy-rich air over India (Boos and Kuang 2010, as cited by Geen et al.; original not read).

## 3. When must air overturn at all?
A warm patch away from the equator does not necessarily produce a cell. It can be balanced by a wind.

> [!derivation] The threshold
> **1.** Suppose *no* overturning. Then each column is in radiative–convective equilibrium with sub-cloud $\theta_e(\varphi)$, and the upper wind follows from gradient wind balance. Written with angular momentum $M=(\Omega a\cos\varphi+u)\,a\cos\varphi$:
> $$c_p(T_s-T_t)\frac{\partial\ln\theta_e}{\partial\varphi}=-\frac{\tan\varphi}{a^2\cos^2\varphi}\left(M^2-\Omega^2a^4\cos^4\varphi\right).\tag{GC13.2}$$
> **2.** Equatorward of a warm maximum, $\theta_e$ increases poleward: the upper wind is easterly, and $M$ is smaller than the planetary value. Poleward of it: westerly, $M$ larger.
> **3.** So $M$ is pushed down on the near side and up on the far side. If the patch is strong enough, $M$ *increases poleward* somewhere, and has an interior maximum.
> **4.** [[Hide's Theorem]] forbids this. Therefore no such equilibrium exists: **the air must overturn**.

Unlike on the equator, where any gradient suffices (GC02), a subtropical patch has a threshold. For $T_s-T_t=100$ K and a bump 15° in half-width:

| Centre of the warm patch | Critical excess of $\theta_e$ |
|---|---|
| 16° | 1.5 K |
| 20° | 3.4 K |
| 25° | 6.0 K |
| 30° | 9.0 K |

The threshold grows quickly with latitude, since the planet's own gradient of angular momentum is larger there. Rotation is what keeps the monsoon out of high latitudes. In models with an ocean-covered Earth the rain belt does not go beyond about 25–30° even if the Sun stands still at the solstice.

> [!intuition] A dam
> Rotation is a dam between the warm patch and the equator. Below the dam's height the water stands behind it (wind in balance, no overturning). As soon as it is higher, it does not trickle but breaks through.

## 4. Two regimes and a jump
> [!derivation] Why easterlies aloft open the door
> From GC03: $f(1-\mathrm{Ro})\,\bar v=$ (eddy momentum flux divergence).
> - **Equinox regime.** Rain near the equator, $\mathrm{Ro}\lesssim0.5$: the strength of the cell is dictated by the eddies of middle latitudes. It *cannot* respond strongly to heating.
> - **Monsoon regime.** Rain at latitude $\varphi_0$, wind aloft from conservation of angular momentum:
> $$\boxed{u(\varphi)=\Omega a\,\frac{\cos^2\varphi_0-\cos^2\varphi}{\cos\varphi}}\tag{GC13.3}$$
> It is **easterly** everywhere between $-\varphi_0$ and $\varphi_0$. For $\varphi_0=10°$: −14 m s⁻¹ at the equator; 20°: −54 m s⁻¹.
> - Eddies are Rossby waves with $c\gtrsim0$ and cannot propagate into easterlies (GC07). So as soon as easterlies are established, the cell is *shielded* from the eddies. Then $\mathrm{Ro}\to1$, the momentum equation reads $0\approx0$, and it is energy alone that decides: the cell responds freely.

Add the feedback near the ground: the growing cross-equatorial cell brings *cool, dry* air from the winter hemisphere up to the rain belt. That steepens the gradient of $h_b$, which strengthens the cell, which strengthens the easterlies, which shield it more. Each step favours the next one: **the monsoon jumps**. This needs a surface that can warm in weeks, and that is all land is needed for.

![[fig_gc13_monsoon.png|950]]
*Figure GC13.1. (a) Angular momentum in the no-overturning state for a warm patch at 20°: at the critical strength (3.4 K) a level step appears, beyond it a forbidden maximum. (b) Angular-momentum-conserving wind aloft (GC13.3). (c) Delay for three heat capacities. (d) Moist static energy (grey) as a function of temperature and vapour; black: saturation. Script `fig_gc13.py`.*

On an ocean-covered Earth in models the unstable latitude is about **7°**: a belt that crosses it goes on quickly. Geen et al. use this to separate the words: **ITCZ** for rain belts within about 10° of the equator, controlled by eddies; **monsoon** for rain beyond, belonging to a cross-equatorial cell controlled by energy.

> [!verify] The easterly jet in numbers
> With rain at 20° N, (GC13.3) gives −54 m s⁻¹ at the equator and −41 at 10° N. The observed Tropical Easterly Jet blows at 40–50 m s⁻¹ near 10° N (CL15). The agreement is good, though in the real atmosphere the jet is limited to Asian and African longitudes and stationary waves take part.

## 5. The real monsoons
| Region | Fits the picture? |
|---|---|
| South Asia | best: jump, easterlies, $M$-conserving, rain just south of the maximum of $h_b$ |
| West and southern Africa | well; dry shallow circulation from the desert interferes |
| Australia | rain near 10–15° S, still eddy-influenced |
| North America | small, tied to mountains |
| South America | "zonal": shaped by the Andes, no wind reversal in the ordinary sense |
| East Asia | no: a front |

> [!connection] East Asia is a different animal
> The Meiyu–Baiu rain (mid-June to mid-July along the Yangtze and over Japan) lies *poleward* of the energy-rich air, on its northern edge. The column there *loses* energy by radiation; ascent has to be paid for by warm advection from the south-west, steered by Tibet and the westerly jet. It moves in two jumps, when the jet moves from the south of Tibet to the north, and again when it leaves Tibet.

**One global monsoon?** From one year to the next the regions vary almost independently. On long time scales they move together: with precession and with abrupt North Atlantic coolings, northern monsoons all weaken while southern ones strengthen, as GC12 demands.

## 6. A warmer world
Three tendencies compete:
1. **More vapour** (+7 % per K): more rain for the same wind.
2. **Weaker overturning** (GC11): less wind for the same rain.
3. **Land versus ocean.** CO₂ itself, at fixed sea temperature, warms land and raises $h_b$ there: stronger monsoon. A warmer ocean does the opposite: air over land has too little water to keep up. In the models examined by Shaw and Voigt (2015, reported by Geen et al.) these two nearly cancel over Asia.

So the robust part is the first (more intense rain), while the circulation change is a small difference between large effects. Aerosol, which darkens the north in particular, adds to the uncertainty.

> [!pitfall] Averaging hides the monsoon
> The theory is zonally averaged; a monsoon is a local, stationary-wave system. Rain over India and dry descent over the eastern Sahara and the Mediterranean are *one* pattern: the heating sends out Rossby waves westward (GC11), and air sinks where they meet the westerlies (Rodwell and Hoskins, as cited by Geen et al.). No zonal mean shows that.

## Going deeper I · The budget of a monsoon day
> [!example] Worked example 3 · where does 25 mm come from?
> A day over the Western Ghats: 25 mm of rain = 720 W m⁻² of latent heat. The Sun supplies perhaps 180 W m⁻² at the cloudy ground. Local evaporation at best 4 mm. So **21 mm must be imported**. A column holds about 60 mm of vapour: a third of its stock has to be renewed every day. With wind of 12 m s⁻¹ in the lowest 2 km (18 g kg⁻¹, density 1.1): $12\times0.018\times2200=475$ kg m⁻¹ s⁻¹ cross each metre of coast. To rain out 21 mm a day over a strip of 200 km takes 49 kg m⁻¹ s⁻¹, *one tenth* of the flow. The rest goes on to the east.

So the monsoon rain is not limited by supply but by the ability to lift the air. Mountains, depressions, and the convergence zone do that.

> [!derivation] Energy, not water, sets the limit
> Moist static energy budget of a column: export by the overturning = net input,
> $$M\,\Delta h=S-L_\text{top}-F_\text{ground}.\tag{GC13.D1}$$
> Land stores almost nothing ($F_\text{ground}\approx0$), so all the radiation gained (80–100 W m⁻² in June over South Asia) must be *exported*, and the overturning is as strong as that requires. Over the sea at the same latitude the water takes up that surplus. This is the exact form of the "land–sea contrast": **not the temperature but the place where energy goes** makes the land the centre of ascent.
> - Clouds shield sunlight but also hold back infrared: net effect small.
> - Bright, dry desert loses radiation at the top: net input *negative* over the Sahara. There air must sink, although the ground is 45 °C.

## Going deeper II · What stops the rain from going further north?
Land is warm up to 35° N, yet the rain stops at 25–28°.

> [!derivation] Ventilation
> Wind from the dry north-west brings air with low moist static energy over northern India. Import per second: $\mathbf u\cdot\nabla h$. With 5 m s⁻¹ and 10 kJ kg⁻¹ over 1000 km, a 3 km column ($3300$ kg m⁻²) loses 165 W m⁻²: more than radiation supplies. Rain is impossible there. The Himalaya and Tibet stand like a wall against this dry air. In model experiments, a narrow mountain range is enough for a strong monsoon; the *heated plateau* is less important than school books say (Boos and Kuang 2010, not read).

> [!intuition] Onset as a race
> In May, the land is ready: high moist static energy near the ground. But at 3–5 km dry air from the desert lies on top like a lid. Moist air from the Bay slips below, clouds die in the dry layer and moisten it. From south-east to north-west the lid is dissolved. That is why the monsoon marches *against* the mean wind of the upper layers, from Kerala and Bengal towards Rajasthan, in six weeks; and why it retreats faster (dry air wins quickly).

## Going deeper III · Rain within the season
Total June–September rain varies by only ±10 % from year to year; within a season weeks of flood alternate with weeks of drought.

| Phase | Where it rains | Carrier |
|---|---|---|
| active | central India, Ghats | trough at 22° N, depressions |
| break | foothills of the Himalaya, south-east | trough moved north |

The change comes from the ocean: rain bands start near the equator and move north in 30–50 days ([[GC14 The Madden-Julian Oscillation|GC14]]); the sea warms ahead of them in the sunny phase and cools under them ([[GC17 The Ocean Mixed Layer|GC17]]). A season with more or longer breaks is a drought year. ENSO loads the dice for that, no more.

> [!pitfall] Mean rain does not feed anyone
> For a farmer, three weeks of break in July after sowing matter more than the sum. Forecasts of 2–4 weeks are at the limit of what is possible, just where the ocean's memory helps.

## Going deeper IV · Breaks: a rain belt that walks to the mountains
GC13's *Going deeper III* counted active and break periods. Here is the picture behind them, from the observations collected by Sikka, Gadgil and Webster and shown in Randall's notes.

**What one sees.** A band of cloud forms near the equator in the Indian Ocean and moves north at about 1–2° a day. It reaches the foothills of the Himalaya after some **15 days**, and rains itself out. A new one forms in the south. So central India has a wet spell every 10–20 days, and the pressure in northern and southern India oscillates with the same period: 18 days at 26°N, 13 days at 10°N in one season examined. (Bands that stop halfway count in the south and not in the north.)

Now and then the trough stays at the foothills for weeks. Then it pours on the mountains, rivers flood, and the plains dry out: an **extended break**. These come at intervals of 40–50 days and have been linked to the Madden–Julian oscillation (GC14).

> [!derivation] Why north, and not back and forth?
> **1.** *Vertical shear.* In the monsoon the wind is westerly below and strongly easterly above. Convection perturbs this, tilting spin about a horizontal axis into the vertical, and makes cyclonic vorticity just **north** of the rain.
> **2.** Under cyclonic vorticity friction makes the air converge (GC4.B2: $w_E=\frac12\delta\zeta$). Moist air rises north of the present rain.
> **3.** *The ground.* Behind the band soil is wet and shaded and cool; ahead it is dry and hot. The highest moist static energy lies ahead.
> **4.** Both say the same: the next rain falls to the north. At the mountains, there is no further north.

> [!example] The speed
> 25° of latitude in 15 days: 2800 km in $1.3\times10^6$ s = 2.1 m s⁻¹. That is far slower than the wind (10–15 m s⁻¹) and than any gravity wave. The speed is set by the time to moisten the next column: about 2 days for a band 400 km wide. A *moisture* speed, as in GC14.

## Going deeper V · Dry land in the monsoon region, and a Hadley cell with borders
Two observations from the same source correct common pictures.

**The rain is not where the heat is.** In June–August the largest totals, above 20 mm a day, fall in two small regions, off the Western Ghats and at the coast of Myanmar, that is, on the windward sides of mountains. Much of what we call the monsoon region gets less than 2 mm a day: Pakistan and Arabia take part in the *winds* of the monsoon and not in its rain. Ascent at 500 hPa peaks over south-western India and the Bay of Bengal, again near the sea.

**The summer Hadley cell is mostly the monsoon.** Take the Indo-Asian sector out of the zonal mean in July, and little of the overturning is left. That makes the monsoon a *zonally confined Hadley cell*: a cross-equatorial lower branch (the Somali jet, 15 m s⁻¹), ascent in the north, return flow at 200 hPa, descent over the southern Indian Ocean. The return flow goes to the *west* as well as south: easterlies up to Africa, with westerlies of 30 m s⁻¹ beginning at 35°N beyond the high over Tibet. In GC03 and GC12 "the cell" is a mean over all longitudes. Over India it is a real thing one could fly through.

> [!key] What makes a monsoon forecast possible at all
> Charney and Shukla argued in 1981 that a season's rain is in large part decided by the **boundary conditions**, sea temperature above all, rather than by the particular sequence of weather. The first test came soon. **1987**, an El Niño summer: one of the driest monsoons over India. **1988**, La Niña: one of the wettest. A pair is not a proof, and since then years have failed (1997: strong El Niño, normal rain; the Indian Ocean was involved, GC27). But the logic is right, and it separates two kinds of variance: the part forced by the sea, which can be forecast, and the part made by breaks, which cannot be forecast beyond weeks. In the interior of India the second is no smaller than the first.

## Reading the papers
**Geen, Bordoni, Battisti and Hui (2020).** The paper opens with a warning: "climate dynamics is seldom intuitive". The old picture of the monsoon as a giant sea breeze is intuitive and in the main misleading. Its arguments:
1. **Models without any land** (aquaplanets), with a shallow layer of water at the surface, already have a sudden seasonal jump of the rain belt off the equator, reversal of winds and off-equatorial rain. Contrast of land and sea is therefore not necessary; *low heat capacity* is.
2. **Three regimes** from the momentum budget: rest (radiative–convective equilibrium), angular-momentum conserving ($\mathrm{Ro}\to1$), eddy-driven ($\mathrm{Ro}\ll1$). The monsoon is a change from the third to the second.
3. **A limit of about 7°** latitude: in experiments with various water depths and lengths of year the belt moved fastest there. Within 7°: "ITCZ". Beyond: "monsoon". The latitude hardly depends on heat capacity or length of the year, but grows if the planet turns more slowly. The mechanism is not fully understood.
4. **What does not fit:** mountains, land surface, stationary waves. The authors speak of a "zoo of additional complications". For the monsoon of Asia, with Tibet to the north, the aquaplanet is a first approximation only.

*Question to ask while reading:* what observation would refute the regime picture? (One answer: onset without a jump in $\mathrm{Ro}$.)

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[CL15 Monsoons]], [[Hide's Theorem]], [[Local Rossby Number]], [[Moist Static Energy]] · **Leads to:** [[GC14 The Madden-Julian Oscillation]] (active and break spells), Indian Ocean (GC27) · **Concepts:** [[Convective Quasi-Equilibrium]], [[Monsoon Onset]], [[Tropical Easterly Jet]] · **Across subjects:** [[Bistability and Tipping Points]].

## Summary
> [!summary] Cheat sheet
> - Monsoon = tropical rain belt displaced beyond ~10°, not a sea breeze; land matters through low heat capacity.
> - Rain just equatorward of the maximum of $h_b$; vapour counts more than heat.
> - Off the equator, overturning needs a threshold: 3.4 K at 20°, 9 K at 30°.
> - Onset: easterlies shield the cell from eddies → Ro → 1 → energy control. Jump near 7°.
> - East Asia is frontal.

## Practice
1. Show from (GC13.3) that the wind vanishes at $-\varphi_0$ and is westerly beyond it.
2. Irrigation cools northern India by 2 K and adds 2 g kg⁻¹ of vapour in spring. How does $h_b$ change, and what follows for the onset?
3. How does the critical $\theta_e$ excess change if the planet rotates half as fast? (Use GC13.2.)
4. An aquaplanet with a 50 m ocean has no monsoon jump; with 0.5 m it has. Why?
5. Why are a strong Tropical Easterly Jet and a good monsoon correlated? Give both causal directions.

> [!example]- Solutions
> 1. $\cos^2$ is even: zero at $\pm\varphi_0$; for $|\varphi|>\varphi_0$, $\cos^2\varphi<\cos^2\varphi_0$, positive.
> 2. $-2.0+5.0=+3$ kJ kg⁻¹: higher energy over the north, which would favour rain further north. But cooling the land also reduces the pressure contrast that brings moisture; models disagree.
> 3. The right side scales as $\Omega^2$ (at given $M/\Omega a^2$): a quarter.
> 4. With 50 m the maximum of $h_b$ moves slowly and little; it never gets beyond the latitude at which easterlies can shield the cell.
> 5. Rain → heating → angular-momentum-conserving outflow → jet. And: stronger easterlies → better shielding from eddies, higher Ro → stronger cell → rain.

### Longer problems
1. A column over India has moist static energy 340 kJ kg⁻¹ near the ground. What must happen aloft for deep convection? Saturated value at 500 hPa and −5 °C?
2. How long does it take to moisten a dry column (deficit 25 mm) if convergence brings 6 mm a day beyond rain? Compare with the advance of onset.
3. An aquaplanet with a water depth of 0.5 m and one with 50 m. Seasonal amplitude of surface temperature if the forcing is ±100 W m⁻² and damping 15 W m⁻² K⁻¹?

> [!example]- Solutions to the longer problems
> **1.** $m^*=1.004\times268+9.81\times5.85+2.5\times10^3\times0.0052=269+57+13=339$ kJ kg⁻¹. Just possible. If the upper air warms by 1 K (El Niño) $m^*$ rises by about 1.9 kJ kg⁻¹: rain is suppressed.
>
> **2.** 4 days per location. Onset advances from Kerala to Rajasthan (2,000 km) in 40 days: 50 km a day. So it is not moistening of one column alone that limits the advance but continued dry advection from the north-west.
>
> **3.** $\omega C=2\times10^{-7}\times4.1\times10^6\,h=0.82\,h$. $h=0.5$: $100/15=6.7$ K; $h=50$: $100/\sqrt{15^2+41^2}=2.3$ K, delayed by 70 days. Only the first has a monsoon.

### Problems on the book sections
1. A trough needs 15 days for 25°. How long is a wet spell at a place if the rain band is 5° wide?

> [!example]- Solutions
> **1.** 3 days in each 10–20 day cycle; central India gets its rain on a fifth of the days.

## Provenance
| Part | Source (read for this note) |
|---|---|
| All sections, unless noted | Geen, Bordoni, Battisti & Hui 2020, "The dynamics of the global monsoon", *Rev. Geophys.* (accepted manuscript): §§1, 2.1, 2.2, 3.1, 3.2, 4.1.1 |
| Results of Bordoni & Schneider, Privé & Plumb, Faulk, Nie, Shaw & Voigt, Rodwell & Hoskins, Boos & Kuang | through that review; originals not read |
| Threshold table, delays, easterlies, $h_b$ table | computed: `scripts/fig_gc13.py` |
| §6, points 1–2 | GC11, GC12 |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Breaks, trough migration, periods, rain maxima, localized Hadley cell, 1987/88 | Randall 2004, §8.7, pp. 283–291 (after Webster 1987, Sikka & Gadgil 1980, Charney & Shukla 1981, not read); mechanism of northward motion and speed estimate: standard theory, worked here; 1997 is general knowledge |

*Correction to a printed equation:* in the manuscript text the exponents of (GC13.2) are lost in extraction; I derived the equation from gradient wind balance and used that form.
