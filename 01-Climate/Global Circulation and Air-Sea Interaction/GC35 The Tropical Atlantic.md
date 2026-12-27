---
title: GC35 The Tropical Atlantic
aliases: [GC35, Tropical Atlantic chapter, Atlantic Niño chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC35
part: G
by: [paper, book, own-notes]
status: draft
prereq: ["[[GC10 Equatorial Waves]]", "[[GC12 The Energetics of the ITCZ]]", "[[GC26 ENSO Dynamics]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/book, src/own-notes, status/draft]
---
# GC35 · The Tropical Atlantic

◀ [[GC34 Sea Ice and the Air Above It]] · [[Global Circulation - Course Map|Course Map]] · [[GC36 The Circulation in Past Climates]] ▶

> [!key] After this chapter you can
> - say what the Atlantic has in common with the Pacific, and what its narrowness and its continents change,
> - explain why an Atlantic Niño is weak, short, and comes in *summer*,
> - derive how wind, evaporation and sea temperature carry a disturbance from the subtropics to the equator without any current,
> - explain drought in north-east Brazil and rain on the Guinea coast by a rain belt that moves a few degrees.

The Atlantic is the small sister of the Pacific: trades, a cold tongue in the east, a rain belt north of the equator. But three things are different. It is less than half as wide. Continents with monsoons stand on both sides. And the overturning circulation runs through it from south to north. This chapter uses the Atlantic as a *test* of the theories of Part E. A theory of El Niño that is right must also explain why there is no big El Niño here.

## 1. The same machine, smaller
Trades push the water west. The thermocline tilts, shallow in the east. The Equatorial Undercurrent returns below: over 1.2 m s⁻¹ in the core at 100 m depth, up to 15 Sv, swinging by 90 km to either side every two to three weeks (Tomczak and Godfrey). It was discovered by Buchanan on the *Challenger* expedition in the 1870s, described in 1886, *forgotten*, and only looked for again after the Pacific one was found in 1952.

What differs:

- **Cross-equatorial transport.** In the west the North Brazil Current carries warm water over the equator. Of 16 Sv arriving in the South Equatorial Current in late winter, 12 cross and only 4 turn south. This is the upper branch of the overturning (GC24). It makes the *north* Atlantic warm, and with it helps to hold the rain belt north (GC12).
- **An oblique rain belt**, from Brazil to Sierra Leone, following the coast.
- **Little exchange in the east.** The Gulf of Guinea is a dead end. North and south of it small cyclonic gyres lift the thermocline, the *Guinea Dome* and the *Angola Dome*, places where the deep is close to the surface.
- **Rivers.** The Amazon, Congo and Orinoco bring about a quarter of the world's river water into this small ocean (Foltz et al.).

## 2. A year on the equator
In the Pacific the seasons of the cold tongue come from wind stirring the surface; the thermocline takes no part in the *yearly* cycle. In the Atlantic it does: in the Gulf of Guinea it rises by up to 40 m from March to July–August. The basin is so narrow that it can follow the wind within a season.

> [!derivation] Why narrow means quick
> **1.** The thermocline tilts by waves: Kelvin waves east at $c$, Rossby waves west at $c/3$ (GC10). A round trip takes $t_a=4W/c$.
> **2.** With $c=2.5$ m s⁻¹: Atlantic, $W=6500$ km: 120 days. Pacific, 15,000 km: 280 days.
> **3.** The Atlantic can come to balance with a wind that changes over half a year; the Pacific is always late.

And the wind changes abruptly. In May or June the West African monsoon sets in, southerly winds cross the equator, the sea cools by several degrees within *three* months and then needs nine to warm again. This saw-tooth is a mark of the continent: the monsoon starts like a switch (GC13). It works both ways: the cold tongue increases the contrast between Africa and the sea, which helps the monsoon to move inland.

## 3. The Atlantic Niño
Every few years the cold tongue does not come. Trades are weak, warm water spreads east and then south along the African coast, rain follows. The same Bjerknes loop as in the Pacific. Yet it is *weaker, more frequent and shorter*. The index is the mean temperature anomaly between 3° S and 3° N, 20° W and 0° ("ATL3"), and it peaks in June to August.

> [!derivation] One pair of equations, two oceans
> Take GC26's recharge oscillator, with a growth rate that depends on the season:
> $$\frac{dT}{dt}=R(t)\,T+Fh+\text{noise},\qquad\frac{dh}{dt}=-\epsilon h-\alpha T,\qquad R(t)=R_0+R_1\cos 2\pi(t-t_0).\tag{GC35.1}$$
> **Why $R$ has a season.** The loop needs all links at once: upwelling, a shallow thermocline, *and* convection near enough to react. Only in early summer are all present in the Atlantic.
> **Why $R_0$ is lower.** The wind anomaly has a short path over the water, so that the same temperature anomaly gives less tilt. Land convection on both sides does not follow the sea. Damping by evaporation is the same as elsewhere.
> **Why it is short.** The adjustment by waves takes four months, not nine: the counter-stroke comes soon.

> [!example] With numbers
> $R_0=-1.6$, $R_1=1.6$ per year: growth is just possible for a moment in June, and damped for the rest of the year. Driven by noise, the model gives summer anomalies 1.6 times as large as winter ones, with the maximum in *July* (Figure, right). Without the season in $R$ the curve is flat. *Nothing in the noise knew about summer.*

In winter ENSO, in summer the Atlantic Niño: the season of a mode is the season in which its loop closes.

> [!pitfall] Is it the ocean at all?
> Some authors found that a large part of the variance also appears in models whose ocean is only a motionless slab, that is, by heat fluxes and noise (GC25). Others answer that models with a wrong mean state exaggerate exactly this part. The IPCC annex summarises: the thermodynamic part is not negligible, *dynamics is the dominant driver*. Some events also start in the north: warm water is carried from there to the equator below the surface.

## 4. The other mode: north against south
Now look not along the equator but across it. In some springs the northern tropical Atlantic is warm and the southern cool, in others the reverse. Winds blow from the cool to the warm side. This is the *Atlantic Meridional Mode*, strongest in boreal spring, with slower variations, up to decades. No thermocline is needed. What holds it together?

> [!derivation] Wind, evaporation, sea temperature (WES)
> **1.** Warm water in the north, cool in the south: low pressure in the north, air flows across the equator from south to north.
> **2.** Coriolis: north of the equator northward-moving air is turned to the *right*, eastward; south of it to the *left*, westward.
> **3.** The mean wind is an easterly trade on both sides. In the north the anomaly *weakens* the trades: less evaporation, warmer. In the south it *strengthens* them: more evaporation, cooler.
> **4.** The original difference has grown. A positive feedback without ocean dynamics. It works for a difference *between* the hemispheres, not for a warming of both.

![[fig_gc35.png|1000]]
*Figure GC35.1. Left: speed at which the wind–evaporation mechanism carries a temperature anomaly toward the equator. Middle: path of anomalies that start in winter at 12°, 18° and 24° N. Right: seasonal strength of temperature variations in the recharge model with and without a season in the coupling. Script `gc_borderlands.py --fig`.*

> [!example] Does it grow or only last?
> Mean evaporation 120 W m⁻² at 7 m s⁻¹: each 1 m s⁻¹ less saves 17 W m⁻², and warms a 50 m layer by 2.6 K per year. Damping, 15 W m⁻² per K, removes 2.3 K per year for each kelvin. So growth needs a wind anomaly of more than **0.9 m s⁻¹ per kelvin**.
> With 0.7: decay in two years. With 0.9: neutral. With 1.1: doubling in about a year.
> Observed values lie near this limit. That is why the literature oscillates between "a mode of its own" and "noise with long memory". Near neutrality the distinction loses its sense: a weakly damped mode, kicked by the weather, has a red spectrum with decades in it (GC28).

## 5. A message that travels without a messenger
The most beautiful property of this feedback: anomalies *move*, against the trade wind's own direction of transport, although nothing is transported.

> [!derivation] Travelling toward the equator
> **1.** A warm patch at latitude $y>0$. Air over the sea with friction $\varepsilon$ and pressure low where it is warm, $p=-P\,T$:
> $$\varepsilon u=\beta y\,v,\qquad\varepsilon v=-\beta y\,u+P\,\partial_yT.$$
> **2.** Eliminate $v$:
> $$u=\frac{\beta y\,P}{\varepsilon^2+\beta^2y^2}\,\partial_yT .$$
> *In words:* on the equatorward side of a warm patch, $\partial_yT>0$, so $u>0$, a westerly anomaly: weaker trades, warming. On the poleward side stronger trades, cooling.
> **3.** Insert in $\partial_tT=G\,u-bT$ with $G=Q/(\rho c_wH\,|U|)$:
> $$\boxed{\partial_tT+c_{W}(y)\,\partial_yT=-bT,\qquad c_{W}=-\frac{G\,\beta y\,P}{\varepsilon^2+\beta^2y^2}}\tag{GC35.2}$$
> An equation of pure travel. The patch grows on its equatorward side, dies on the other: it *moves to the equator*. In the southern hemisphere $y<0$ changes the sign, again to the equator.

With $P=50$ m² s⁻² K⁻¹, $1/\varepsilon=1.5$ days, 120 W m⁻² and 50 m: 3° per month at 15°, 7° at 4°. An anomaly made at 18° N by a stormy or a quiet winter arrives after four months.

**This explains a date.** The North Atlantic Oscillation (GC28) is strong in winter. A positive phase strengthens the subtropical high and the northern trades, which cool the tropical North Atlantic. The meridional mode peaks in *spring*, March to May. Between cause and effect lies the travel time. And March to May is, unhappily, the rainy season of north-east Brazil.

*Limits:* (GC35.2) is local; the real pressure spreads by waves and reaches further (GC11). My mechanism carries and steepens the difference at the equator but cannot increase its amplitude; the growth in §4 needs the non-local wind. The speed is proportional to $P$, which I have estimated from a warm layer 3 km deep, $P=gH_a/2T_0$; the true value may be half as large.

## 6. Three countries under one belt
**North-east Brazil** has a single short rainy season, when the belt reaches its southernmost point in March and April. A shift of one or two degrees north means drought. That happens when the north is warm: positive meridional mode. From 2011 to 2016 the region had its worst drought in decades; in 2009, with the reverse pattern, floods.

**The Guinea coast** gets *more* rain in an Atlantic Niño, since the belt is held at the warm water, while the monsoon starts late in the **Sahel** further north. The Sahel dried out from the 1960s to the 1980s and recovered partly. Its decades follow the difference between the northern and southern oceans (GC12, GC28).

**The Amazon** had two "droughts of the century" in 2005 and 2010, both with a very warm tropical North Atlantic, and record floods in 2009 and 2012.

> [!connection] One number for all
> All these cases are the same event seen from different places: *the belt goes where the sea is warmer*. Rain anomalies in Fortaleza and Accra in the same year are not two facts but one.

**Hurricanes** too. Warm water in the north, belt further north, and weaker wind shear come together in the positive phase. The number of storms varied strongly over decades: many in the 1940s and 50s, few from the 1960s to the early 90s, many since the mid-90s. The seasons 2005, 2010 and 2017 had 28, 19 and 17 storms. (Aerosols and the overturning compete for the explanation: GC28.)

## 7. Conversation between the oceans
**Pacific to Atlantic.** El Niño warms the whole tropical troposphere, weakens the northern trades and warms the *north* tropical Atlantic in the following spring. This is reliable. Its effect on the *equatorial* Atlantic is not: easterly winds there favour cooling, the warm troposphere favours warming, and the two cancel in varying proportion. Cai and colleagues call the relation "not robust".

**Atlantic to Pacific.** An Atlantic Niño in summer lifts air over the Atlantic, and it sinks over the central Pacific. Easterlies there excite an upwelling Kelvin wave, and about six months later La Niña is favoured. Statistically clear since the 1970s. In experiments in which only the Atlantic is prescribed from observations, about a quarter of Indo-Pacific temperature variance follows.

**The slow version.** Since the late 1990s the North Atlantic has been warm. Models driven by that alone produce stronger Pacific trades and a La Niña-like state, as was observed in the 2000s: the "hiatus" in global warming.

> [!pitfall] Whose influence?
> Statistical lead does not prove cause. ENSO itself can prepare the Atlantic and then be followed by its own opposite phase (GC26). That is why "pacemaker" experiments are so valuable: one ocean is held to its observed course, everything else is free. Their weakness is also clear: they borrow the model, and models are at their worst in just this ocean.

## 8. The ocean that models get wrong
In nearly all climate models the south-east tropical Atlantic is several degrees too warm, and on the equator the temperature gradient has often the wrong sign: warm in the east. Foltz et al. see "little progress over the past two decades". How can such an error persist? Because it is made of loops:

1. Spring trades on the equator are too weak (rain over the continents misplaced) → thermocline too deep in the east → the cold tongue fails → trades stay weak. *Bjerknes, as a producer of errors.*
2. Too little low cloud off Namibia → warm water → still less cloud (GC33).
3. The warm Angola Current goes too far south: the front to the cold Benguela water lies about 10° of latitude too far south. Coastal winds and upwelling a few tens of kilometres wide do not fit into the grid.
4. Warm south → rain belt too far south → wrong winds. *WES, as a producer of errors.*

**A feedback amplifies whatever it is given, a signal or a mistake.** That is why a region of strong coupling is at the same time interesting, hard to simulate, and important for others.

## Going deeper I · A coast that gets its own Niño
Off Angola and Namibia, near 17° S, warm water from the tropics meets the cold upwelling of the Benguela. Every ten years or so the warm water advances far south: a *Benguela Niño*, with rain in the desert and dead fish on the beaches. The mechanism is an old acquaintance: weak trades in the *western* equatorial Atlantic → Kelvin wave along the equator → reaches Africa → splits and runs along the coast to north and south as a coastal Kelvin wave (GC10) → depresses the thermocline → upwelling brings up warm water.

> [!example] A timetable
> Equator 5000 km at 2.5 m s⁻¹: 23 days. Coast from 0° to 17° S, 2000 km, at 1–2 m s⁻¹: 12 to 23 days. A signal of five to seven weeks. With wind measured by satellite over the western Atlantic there is time for a warning. Whether this and the Atlantic Niño are one mode or two is still debated (Foltz et al.).

## Going deeper II · Fresh water as a blanket
The plume of the Amazon spreads over more than a million square kilometres, some 10 to 20 m thick, and lies above warm salty water: a barrier layer (GC17, GC18). Stirring by a hurricane brings up water that is *not cold*. The storm's cold wake is weaker, and the brake on its strength is missing (GC20).

> [!example] How strong is the lid?
> Salinity 32 over 36: $\Delta\rho/\rho=\beta\Delta S=7.6\times10^{-4}\times4=3\times10^{-3}$. To get the same from temperature you need $3\times10^{-3}/3\times10^{-4}=10$ K. To lift the salty water into the light layer 15 m thick costs $\tfrac12\Delta\rho\,g\,h_1h_2$ per area; for $h_2=30$ m: $\tfrac12\times3.1\times9.8\times15\times30=6.8$ kJ m⁻², as much work as a wind of 20 m s⁻¹ gives to the mixed layer in several hours.

## Going deeper III · Why the belt is north, told for the third time
GC12 gave the energetic answer, GC33 added cloud. Here is the coupled answer, as told by Wang, Xie and Carton and going back to Xie and Philander.

Imagine perfect symmetry about the equator with upwelling *on* it. The cold strip on the equator pushes the rain off. Two belts, north and south, would be symmetric but are unstable: suppose the north gets slightly warmer. Southerly winds cross the equator. By step 3 of §4 evaporation makes the north warmer, the south cooler. The southerlies also cause upwelling *south* of the equator and cloud over the cool water. Three loops, all in one direction. The symmetric state tips over.

To which side? A small asymmetry decides: the coasts of America and Africa lean so that southerly trades blow *along* the coasts of Peru and Namibia and cause upwelling there; the overturning warms the north. The western Pacific has no cold strip, the thermocline is deep, the loops are open: the belt there *is* nearly symmetric. This contrast is a test that the theory passes.

## Reading the papers
**Foltz and some seventy co-authors (2019)**, a community plan for observations. Read the "societal drivers" first: the argument for a buoy begins with a harvest. Then compare the two panels of Figure 2, 1998–2007 and 2008–2017, and see how much one programme, Argo, has changed.

**Wang, Xie and Carton (2004)**, the opening chapter of a monograph. Its "comparative view" of the three oceans is the best short lesson in thinking by comparison: same equations, different width, different neighbours.

## Map of this chapter
> [!abstract] Links
> **Builds on:** [[GC26 ENSO Dynamics]], [[Wind-Evaporation-SST Feedback]], [[GC12 The Energetics of the ITCZ]], [[Equatorial Undercurrent]] · **Leads to:** [[GC36 The Circulation in Past Climates]] (the same feedback carried ice-age coolings to the tropics) · **Concepts:** [[Atlantic Niño]], [[Atlantic Meridional Mode]], [[Benguela Niño]], [[Pantropical Interaction]], [[Coupled Model Bias]]

## Summary
- Same mechanisms as in the Pacific in a basin less than half as wide: adjustment in four months instead of nine.
- Atlantic Niños are weak, short, and tied to June–August, since only then does the Bjerknes loop close.
- The meridional mode lives on wind and evaporation. It is near neutral; growth needs about 0.9 m s⁻¹ of wind per kelvin.
- Anomalies travel to the equator at a few degrees per month, (GC35.2): winter storms in the north become spring rain anomalies in Brazil.
- El Niño reliably warms the northern tropical Atlantic; an Atlantic Niño favours La Niña half a year later.
- Models have large errors here because the feedbacks amplify errors too.

## Practice
1. Compute the wave round trip for the Indian Ocean ($W=6000$ km, $c=2.5$ m s⁻¹). Which season-related resonance would you expect?
2. In the WES derivation, replace the mean easterlies by mean westerlies. What happens?
3. A warm anomaly at 10° N decays with $b=2.3$ per year while moving with 4° per month. What fraction arrives at the equator?
4. Why does an Atlantic Niño bring more rain to Accra but less to Niamey?
5. A model has its rain belt 3° too far south in the Atlantic. Name two loops that maintain the error.

> [!example]- Solutions
> 1. 111 days for $4W/c$; twice a year the winds change over the equator, and Wang et al. mention a resonance of the Indian Ocean with the half-yearly wind for the second mode.
> 2. Westerly anomalies then strengthen the wind: the sign of $G$ changes, the feedback is negative, and anomalies travel to the pole. The mechanism belongs to the trade-wind zone.
> 3. 2.5 months: $e^{-2.3\times0.21}=0.62$.
> 4. The rain stays with the warm water near the coast; the monsoon enters later and less far.
> 5. WES (warm south, southward wind) and cloud or Bjerknes loops, see §8.

### Longer problems
1. Derive the steady tilt of the thermocline under a wind stress $\tau$ and show that for the same stress the *difference in depth* between east and west is proportional to $W$. Consequence for the strength of the Bjerknes feedback?
2. Two boxes, north and south, with $\dot T_N=G\mu(T_N-T_S)-bT_N$ and the mirror equation for $T_S$. Find the growth rates of sum and difference.
3. How long a series is needed to distinguish 12-year variability with a memory of 2 years from red noise?

> [!example]- Solutions to the longer problems
> **1.** $\rho g'h\,\partial_xh=\tau$: $\Delta h\approx\tau W/(\rho g'h)$. At 0.05 N m⁻², $g'=0.05$, $h=100$ m: 63 m in the Atlantic, 146 m in the Pacific. The same change of wind moves the eastern thermocline less than half as much: $F$-type coupling is weaker.
>
> **2.** Sum: $\dot\Sigma=-b\Sigma$: damped, the feedback does not see it. Difference: $\dot\Delta=(2G\mu-b)\Delta$. Here $\mu$ is wind per kelvin of *difference*; the "0.9 m s⁻¹ per kelvin" of §4 refers to one side, that is $2\mu$.
>
> **3.** Take GC28: red noise with a memory of two years has much power at 12 years. A spectral peak with 95 % significance needs about ten independent cycles, more than 100 years. That is why the "decadal dipole" was discussed so long.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Undercurrent, North Brazil Current, domes, front | Tomczak & Godfrey 2001, ch. 14, printed pp. 234–238 |
| Mean state, seasons, Atlantic Niño, dipole, rain belt | Wang, Xie & Carton 2004, pp. 3–7 |
| Definitions, thermodynamics against dynamics | IPCC AR6 WGI, Annex IV, §AIV.2.5, report p. 2168 |
| Societal events, modes, Benguela, biases, plume, observing system | Foltz et al. 2019, *Front. Mar. Sci.* 6:206, pp. 2–9 and 15–16 |
| Links between oceans | Cai et al. 2019, *Science* 363, eaav4236, pp. 2–5 |
| Growth condition, (GC35.2), seasonal oscillator, wave times, plume energy | own derivations and `scripts/gc_borderlands.py`; round constants, not fitted |
| Xie & Philander 1994, Chang et al. 1997, Zebiak 1993 | known only through the texts above, **not read** |
| Benguela Niño frequency and timetable; hurricane mechanisms; sign of the equatorial model bias | general knowledge |
