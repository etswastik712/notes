---
title: GC20 Tropical Cyclones
aliases: [GC20, Tropical cyclones chapter, Hurricanes chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC20
part: C
by: [textbook, paper, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[GC17 The Ocean Mixed Layer]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/textbook, src/own-notes, status/draft]
---
# GC20 · Tropical Cyclones

◀ [[GC19 Gas Exchange and the Ocean Carbon Sink]] · [[Global Circulation - Course Map|Course Map]] · [[GC21 Wind-Driven Gyres - Sverdrup, Stommel, Munk]] ▶

> [!key] After this chapter you can
> - derive the wind of a cyclone from angular momentum and from its pressure field,
> - treat the storm as a **heat engine** between the sea and the tropopause and compute its maximum wind,
> - explain why this maximum depends on the ratio of two air–sea coefficients,
> - show how the storm cools its own fuel, and when it cannot.

No other weather system lives so completely from air–sea exchange. Everything of Part C comes together here: drag, evaporation, spray, mixed layer.

## 1. Anatomy
Air spirals inwards in the lowest kilometre, takes up vapour from the sea, rises in a ring of thunderstorms (the **eyewall**, 20–50 km from the centre), and flows out near the tropopause. In the **eye** air sinks, warms and dries: calm, sometimes blue sky. The centre is warmer than the surroundings, by up to 4 K near the surface and 10–16 K at 12–16 km height.

> [!intuition] Why warm means low pressure
> Warm air is thin air. A warm column weighs less, so the pressure at its foot is low. The winds are strongest near the *ground* and decrease upward, because by thermal wind (GC04) a warm core turns the cyclone gradually into an anticyclone aloft. In middle latitudes storms are cold inside and strengthen with height: a different machine, with a different fuel (GC06).

## 2. The wind
> [!derivation] Spin from the rotating Earth
> Air with zero relative wind at radius $r_0$ has the angular momentum $\tfrac12fr_0^2$. If it flows inwards without friction:
> $$v(r)=\frac f2\,\frac{r_0^2-r^2}r .\tag{GC20.1}$$
> From 500 to 200 km at 12° latitude: 16 m s⁻¹. To 40 km at 15°: 117 m s⁻¹. Real storms have less: friction takes most of the angular momentum. But the direction is clear, and also the condition: **without $f$ no storm.** Within 5° of the equator there are practically none.

> [!derivation] Balance of pressure
> $$\frac1\rho\frac{\partial p}{\partial r}=fv+\frac{v^2}r .\tag{GC20.2}$$
> At $v=50$ m s⁻¹, $r=40$ km, $f=4\times10^{-5}$: Coriolis 0.002, centrifugal 0.063 m s⁻². Near the eyewall rotation of the *storm* counts, not of the Earth. The pressure falls by 7 hPa in 10 km.
> A rule of thumb in Stull: $v_\text{max}\approx20\sqrt{\Delta p}$ with $\Delta p$ in kPa: 950 hPa in the eye gives 50 m s⁻¹.

![[fig_gc20_cyclones.png|950]]
*Figure GC20.1. (a) Air that starts at rest at 500 km and keeps its angular momentum, compared with a typical profile. (b) Wind limit according to (GC20.3), outflow at 200 K, air 1 K colder than the sea with 80 % humidity. (c) A storm grows over warm layers of different thickness; water below is colder by 0.08 K per metre. Script `fig_gc20.py`.*

## 3. The heat engine
> [!derivation] Potential intensity
> **1.** The cycle of the air: inflow at sea temperature $T_s$, taking up heat (mostly as vapour); ascent in the eyewall, nearly adiabatic; outflow at the cold tropopause, $T_o\approx200$ K, losing heat by radiation; sinking far away. Two isotherms, two adiabats: a [[Carnot Engine]].
> **2.** Heat uptake per area under the eyewall: $\rho C_KV(k^*-k)$, where $k=c_pT+L_vq$ is enthalpy, $k^*$ its value for saturated air at sea temperature.
> **3.** Work available: this times $(T_s-T_o)/T_s$.
> **4.** Work consumed: friction at the surface, $\rho C_DV^3$ (stress times wind).
> **5.** The heat of friction is returned to the *warm* end and used again: this changes the factor $1/T_s$ to $1/T_o$.
> **6.** Balance:
> $$\boxed{V_p^2=\frac{C_K}{C_D}\,\frac{T_s-T_o}{T_o}\,(k^*-k)}\tag{GC20.3}$$

> [!example] Worked example 1 · the North Atlantic in September
> $T_s=28$ °C, $T_o=200$ K, RH 80 %, air 1 K colder: $k^*-k=14$ kJ kg⁻¹, efficiency factor 0.51, $C_K/C_D=1$: $V_p=84$ m s⁻¹. The strongest storms come near it. Most stay far below.

**Reading the formula.**
- *Not* the warmth of the sea drives the storm but the **disequilibrium** between sea and air. A saturated atmosphere over a hot ocean has no hurricanes.
- Growth is a balance of $V$ (gain) against $V^3$ (loss). Hence a limit exists.
- Power: friction dissipates $\rho C_DV^3=330$ W m⁻² at 50 m s⁻¹; over 60 km radius $4\times10^{12}$ W, comparable to all the world's electric power (about $3.5\times10^{12}$ W on average).

> [!derivation] How low can the pressure go? (Stull's version)
> Entropy of the air rises from 98 to 361 J kg⁻¹ K⁻¹ by moistening at 28 °C, and is lost aloft at −50 °C on average. Work: $78.5\times263=20.6$ kJ kg⁻¹. If all of it balances the pressure drop: $\ln(p_\infty/p_\text{eye})=20600/(301\times287)$, so $p_\text{eye}\approx800$ hPa. Observed record: 870. The estimate starts with *dry* air, therefore it is too generous; it is an upper bound.

## 4. Two coefficients and a slippery sea
In (GC20.3) $C_K/C_D$ stands in front. In GC16 we saw $C_D$ increasing with wind and $C_K$ staying constant. If that went on, $C_K/C_D$ would be 0.3 at 50 m s⁻¹, and (GC20.3) would allow only about 46 m s⁻¹. Strong hurricanes should not exist.

> [!verify] What happens above 30 m s⁻¹
> Sroka and Emanuel (2021) review three decades of measurements:
> - $C_D$ **stops rising** near 25–40 m s⁻¹, at about $2.5$–$3\times10^{-3}$. Some data show a decrease beyond. Explanations: foam and spray cover the waves with a slippery layer.
> - $C_K\approx1.2\times10^{-3}$, without a clear trend up to 30 m s⁻¹.
> - Ratio in the laboratory between 0.5 and 2; most formulations near 1.
> - The profile method has possible errors of 50 % for $C_D$ and 200 % for $C_K$.
>
> For intensity forecasts this is a real handicap: $V_p$ goes with the square root of the ratio.

**Spray.** Droplets multiply the surface through which water evaporates. Large ones fall back before they have evaporated fully: they leave heat, and take little vapour. In simulations with spray and frictional heating winds are about 20 % stronger; but the source of droplets is still the most uncertain quantity.

> [!connection] Vapour is not the only thing the sea controls
> Compare with GC16: over the tropical ocean *in the mean*, evaporation adjusts to radiation. In a storm it is 5–10 times as large and nobody asks for radiation: the storm spends heat which the sun has stored in the mixed layer for weeks.

## 5. The storm against its own ocean
Section 4 of GC17: wind stirs cold water up. For a storm this matters strongly: the enthalpy difference is only 14 kJ kg⁻¹, and 1 K of cooling under the eyewall removes 4–5 of it.

> [!example] Worked example 2 · one kelvin
> $T_s=28$ °C: $V_p$ falls from 84 to 70 m s⁻¹ with 1 K of cooling, and to 43 with 2.5 K. At about 3.3 K the storm would gain nothing.

> [!derivation] Cooling by shear
> A storm of diameter 100 km moving at 5 m s⁻¹ works on each place for $T=2\times10^4$ s. Momentum given to the layer: $\tau T/\rho_w$. It mixes to the depth $h$ where the Richardson number $g\alpha\Delta T\,h/(\Delta u)^2$ is 0.65 again. For a wind of 50 m s⁻¹, water colder by 0.08 K per metre below the warm layer:
>
> | Warm layer | mixed to | cooling behind the storm |
> |---|---|---|
> | 20 m | 86 m | 2.0 K |
> | 50 m | 92 m | 0.8 K |
> | 100 m | 117 m | 0.1 K |

Half of this occurs *before* the eye has passed (my assumption in figure c). The result: on a 20 m warm layer the storm stops at 65 m s⁻¹, on 100 m it reaches 81. So the relevant fuel gauge is not the surface temperature but the **heat content above the 26 °C isotherm**. Warm ocean eddies and the Loop Current are places of explosive growth; so are barrier layers (GC17), where mixing brings up *warm* water. Slow storms (≤ 2 m s⁻¹) starve themselves, since in addition the wind's divergence lifts the thermocline.

> [!pitfall] The curves in figure (c) grow too quickly
> They reach their limit in two days. Real storms need several, because dry air from the surroundings dilutes the core and wind shear tilts it. Read them as the *fastest possible* development.

## 6. Birth and place
Stull lists seven conditions:
1. Sea of at least 26.5 °C, warm to about 50 m depth
2. distance from the equator, more than about 5°
3. conditional instability
4. humid air at 5 km
5. weak wind shear (less than 10 m s⁻¹ between 800 and 250 hPa)
6. pre-existing vorticity
7. a trigger: an African easterly wave, the monsoon trough, the ITCZ.

> [!verify] Is 26.5 °C a law of nature?
> Figure (b) shows no threshold: $V_p$ grows smoothly. The number marks where today's tropics convect: sea warmer than the *tropical mean*. In a warmer climate the boundary moves up along with the upper troposphere. "Area above 26.5 °C" is therefore a bad index of future storms.

Consequences: the strongest and most storms occur in the north-west Pacific (17–35 typhoons a year); almost none in the South Atlantic (only 2 recorded in the past century, according to Stull) because of shear and cooler water. In the northern Indian Ocean there are **two** seasons, before and after the monsoon: in between the monsoon's own shear (GC13) tears storms apart. MJO phases switch the activity on and off (GC14), and so does El Niño: more shear over the Atlantic (GC26, GC29).

**What warming does.** By (GC20.3): $k^*-k$ grows with Clausius–Clapeyron, but $T_o$ and air temperature rise too; $V_p$ in figure (b) increases by about 2.7 m s⁻¹ per kelvin (3 %) at fixed outflow temperature. Rain grows by 7 % per kelvin or more, since vapour converges from a wide area. The *number* of storms does not follow from (GC20.3) and is not well understood.

## 7. Storm surge
Low pressure lifts the sea by 1 cm per hPa: about 0.6 m at 950 hPa. Wind does more: on a shelf of depth $H$ and length $L$ the slope balances the stress:
$$\Delta\eta=\frac{\tau L}{\rho_w gH}.\tag{GC20.4}$$
$\tau=5$ N m⁻², $L=100$ km, $H=20$ m: 2.5 m. *Shallow* and long shelves are dangerous: the northern Bay of Bengal, the Gulf coast. Where the coast plunges into the deep the surge is small and the waves are high.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Feed a hurricane
> The storm draws heat from the sea and loses it to friction, while its wind stirs cold water up.
>
> **Try:** Start with a 50 m warm layer. Reduce it to 20 m: the storm stirs up cold water and stops at a lower wind. Then set the humidity to 95 %: the sea is as warm as before, but the storm loses a third of its wind, because the air has little room for more vapour.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_cyclone.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_cyclone.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Why the wind decreases as it does
> [!derivation] Friction empties the spin
> **1.** A ring of air at $r_0=400$ km, at rest on the Earth at 20° N ($f=5\times10^{-5}$), has $M=\tfrac12fr_0^2=4\times10^6$ m² s⁻¹. Without friction it would arrive with $v=M/r-\tfrac12fr$:
> | $r$ (km) | $v$ (m s⁻¹) |
> |---|---|
> | 200 | 15 |
> | 100 | 38 |
> | 50 | 79 |
> | 25 | 159 |
>
> **2.** Real storms: 20–25 at 200 km; 60 at 30–40 km. Outside *more*, inside *less* than the frictionless curve: outer air started further away, and friction takes angular momentum on the way in.
> **3.** Budget in the lowest kilometre: $h\,u\,\partial_rM=-C_D\,r\,v^2$. With $v\propto r^{-x}$, inflow $u$ and friction fit for $x\approx0.5$: the well-known empirical profile. $x=1$ would be frictionless, $x=-1$ rigid rotation (the eye).

**The warm core seen by thermal wind.** Wind decreases with height, so by thermal-wind balance the interior must be *warm*. Pressure of 950 instead of 1010 hPa at the ground, with an unchanged top at 100 hPa, demands a column warmer by
$$\delta T=\bar T\,\frac{\ln(1010/950)}{\ln(1010/100)}\approx 6.6\ \text{K}$$
on average, 10–15 K at 10 km. Satellites (microwave) measure this warmth and thereby the pressure below.

> [!example] Worked example 3 · two powers
> - *Friction:* $\rho C_DV^3$ with a mean of 35 m s⁻¹ over a disc of 100 km radius: 2.3 TW, about the electric power used by mankind.
> - *Condensation:* 1.5 cm of rain a day over 660 km radius: **600 TW**.
>
> The ratio, 0.4 %, is not a contradiction to the "engine with 30 % efficiency" of §3. The bulk of condensation merely lifts the air against its stratification and is lost by radiation (as in every tropical cloud); the wind lives on the *additional* heat gained from the sea within the eyewall.

## Going deeper II · Three limits of the potential-intensity theory
1. **It is a ceiling.** Few storms reach it: land, cold water, shear and dry air prevent it. Most reach half.
2. **Its coefficient ratio** $C_k/C_D$ is unknown in extreme winds: 0.5 to 1. $V$ varies with the root: ±20 %.
3. **It assumes balance.** Real storms can exceed it for hours: the wind in the boundary layer overshoots ("supergradient") as fast inflow is thrown outward.

> [!derivation] Rapid intensification
> Under favourable conditions: $\dfrac{dV}{dt}=\dfrac{C_k}{2h}\left(V_p^2-V^2\right)$ (a form used in the literature, not read). For small $V$ growth is constant: $C_kV_p^2/2h$; $V_p=80$, $C_k=1.2\times10^{-3}$, $h=3$ km: $1.3\times10^{-3}$ m s⁻², which would be 110 m s⁻¹ a day. Real maximum: 50 in a day; usual threshold 15 m s⁻¹ a day. The inner core must be moist and symmetric first: *that* takes days and cannot be forecast well.

## Going deeper III · Storms in a warmer world
| Property | Expectation | Confidence |
|---|---|---|
| rain near the centre | +7 % per K or more | high |
| wind of the strongest | +3–5 % at +2 K | medium–high |
| share of categories 4–5 | rises | high |
| total number | falls or unchanged | low–medium |
| surge | higher with sea level | very high |

(Summary from general knowledge; the AR6 chapter on extremes is not in the library.)

> [!intuition] Why fewer, if it is warmer?
> The *absolute* sea temperature does not create storms: tropical air aloft warms as well. Potential intensity depends on the *difference* between sea and upper air. The number of seeds depends on convective mass flux, and that decreases ([[GC31 The Circulation under Warming|GC31]]). What grows is the vapour supply for the few that succeed.

> [!connection] North Indian Ocean
> 5 % of the world's storms, 80 % of the deaths: shallow coast, funnel-shaped bay, dense population. In 1970 several hundred thousand died; in similar storms fifty years later, a few dozen to a few thousand. The difference is not meteorology but warning, shelters and roads.

## Going deeper IV · The cycle, with a balance sheet
§3 treats the storm as a Carnot engine. Stull's textbook gives an example with states one can check. Follow one kilogram of air.

| Point | pressure, temperature | vapour (g kg⁻¹) | entropy (J kg⁻¹ K⁻¹) |
|---|---|---|---|
| 1 outside, at the sea | 100 kPa, 28 °C | 0 | 98 |
| 2 under the eyewall | 90 kPa, 28 °C | 28 | 361 |
| 3 outflow | 25 kPa, −18 °C | 3.7 | 366 |
| 4 far away, high | 20 kPa, −83 °C | 0 | 98 |

> [!derivation] Reading the table
> **1.** 1 → 2: the air flows inward over the sea at *constant temperature*, although its pressure falls. Expansion would cool it by 9 K; the sea replaces the heat. Vapour is added. Entropy rises by 263 units. Heat taken up: $T\Delta s=301\times263=79$ kJ kg⁻¹.
> **2.** How is it divided? Expansion: $RT\ln(100/90)=9$ kJ. Evaporation: $L\times28$ g = 70 kJ. **Eight ninths come from evaporation.**
> **3.** 2 → 3: rises in the eyewall, saturated, entropy almost constant.
> **4.** 3 → 4: radiates to space, entropy falls back to 98, at a mean temperature of about −50 °C = 222 K: 59 kJ kg⁻¹ released.
> **5.** 4 → 1: sinks, dry.
> **6.** Work: $79-59=20.6$ kJ kg⁻¹; efficiency $1-\frac{222}{301}=26$ %.

> [!example] What does the storm do with 20 kJ per kilogram?
> If all of it became wind: $\sqrt{2\times20600}=200$ m s⁻¹. Nobody has seen that. Stull uses the work to estimate the lowest possible pressure: $P=101.3\,e^{-ME/RT}=80$ kPa. The record is 87. Two reasons: (i) the first point has *completely dry* air at the start; real surface air has 80 % relative humidity, so only a fifth of the evaporation is needed, and the entropy gain is a fifth to a third; (ii) most of the work is spent on friction at the sea *while* the air is flowing in. §3 does the budget with these two corrections, and gets about 70–80 m s⁻¹.
> **The lesson of the exaggerated example:** the energy lies in the *dryness* of the air that flows in, not in the warmth of the sea alone. Sea and air in equilibrium at 28 °C would give no storm at all.

> [!connection] A long tail in the ledger
> The descent 4 → 1 takes place far away and over weeks, cooled by radiation at 1–2 K a day. A storm that lives a week uses air that was dried before it was born. The cycle is closed by the *tropical circulation*, not by the storm.

## Going deeper V · Friction builds the storm
Friction brakes. In a tropical cyclone it is also what holds the engine together. Both are true, and the Ekman layer of GC04 shows how.

> [!derivation] Inflow from imbalance
> **1.** Above the boundary layer: gradient wind balance, $\dfrac{v^2}r+fv=\dfrac1\rho\dfrac{\partial p}{\partial r}$.
> **2.** Near the sea friction reduces $v$. The pressure gradient is the same, being transmitted from above. The left side is now too small: **net force inward.**
> **3.** The air spirals in, over the warm sea, taking up entropy on its way. Without friction it would circle at constant radius and see the same bit of sea for ever.
> **4.** Mass converges and rises where $v$ is largest: the eyewall.
> **5.** While it moves in, air above the boundary layer conserves $M=rv+\frac12fr^2$ and spins up.

> [!example] Depth and time
> In the core, inertia does the work of $f$: the relevant rate is $I=\sqrt{(f+2v/r)(f+\zeta)}$, about $10^{-3}$ s⁻¹ instead of $5\times10^{-5}$. With $\nu=10$ m² s⁻¹ the layer is $\sqrt{2\nu/I}\approx140$ m deep rather than 630 m outside. **The inflow gets shallower and faster towards the centre.** Dropsondes find the strongest wind at about 500 m, inside the boundary layer and *above* gradient balance: the incoming air overshoots.

The spin-down time of GC04, $2H/(f\delta)$, is about 7 days for a tropical depression at $f=5\times10^{-5}$, and hours for the core. A storm over land, cut off from its fuel, needs only a day to lose its hurricane winds. So the engine must earn back its whole kinetic energy *every day*. This is also why size matters: a wide storm decays more slowly.

## Reading the papers
**Sroka and Emanuel (2021), *Sea spray in tropical cyclones*.** Why does it matter how droplets behave? Because maximum wind goes with $\sqrt{C_k/C_D}$, and in a hurricane the "surface" is a layer of spray. The review compares many schemes and finds *no consensus*; different schemes give substantially different storms. Two points to look for: large droplets torn from the crests ("spume", "bag breakup") may damp turbulence, so that the drag coefficient stops growing or falls above 20–40 m s⁻¹; and according to one of the models reviewed spray carries about 10 % of the stress in moderate wind but nearly all of it above 60 m s⁻¹. In one coupled simulation, including spray and frictional heating raised the maximum wind by about 20 %.

**Vecchi and Soden (2007).** Warmer water alone does not make an Atlantic hurricane. In the model projections vertical wind shear *increases* over the Caribbean and the tropical Atlantic, by 0.5–1 m s⁻¹ per degree of global warming, owing to a weaker Walker circulation. Its effect is comparable in size with that of the other large-scale factors. A link between [[GC11 The Gill Response and the Walker Circulation|GC11]] and this chapter: *the Pacific co-determines the storms of the Atlantic*.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Carnot Engine]], [[Entrainment (Ocean Mixed Layer)]], [[Bulk Aerodynamic Formulas]], [[Barrier Layer]] · **Leads to:** ocean circulation (Part D), ENSO teleconnections (GC29), warming (GC31) · **Concepts:** [[Tropical Cyclone]], [[Potential Intensity]], [[Cyclone Cold Wake]], [[Storm Surge]].

## Summary
> [!summary] Cheat sheet
> - $V_p^2=\frac{C_K}{C_D}\frac{T_s-T_o}{T_o}(k^*-k)$: 84 m s⁻¹ at 28 °C.
> - $C_D$ levels off above 30 m s⁻¹; without it no strong hurricanes.
> - 1 K of cooling under the storm costs 14 m s⁻¹. Depth of the warm layer matters as much as its temperature.
> - Needs: warm deep layer, $f$, moist air, weak shear, a seed.

## Practice
1. Show from the energy balance without point 5 of §3 how large $V_p$ would be. By what factor does frictional heating increase it?
2. A storm with 950 hPa: estimate $v_\text{max}$ from (GC20.2), assuming that $v\propto r$ inside 30 km and $v\propto r^{-1/2}$ outside to 500 km.
3. The heat loss from the sea is 900 W m⁻² for 6 hours. How much does this cool a 50 m layer? Compare with the wake.
4. Why do cyclones die over land? Which of the terms in (GC20.3) changes first?
5. In a climate where the stratosphere cools and the tropopause rises, how does $V_p$ respond?

> [!example]- Solutions
> 1. Factor $1/T_s$ instead of $1/T_o$: ratio of speeds $\sqrt{T_s/T_o}=\sqrt{301/200}=1.23$, so 68 instead of 84 m s⁻¹.
> 2. $\Delta p=\rho v_m^2\left[\tfrac12+\int_{R}^{500}\frac{R}{r^2}dr\right]=\rho v_m^2[0.5+0.94]$. With 6300 Pa and $\rho=1.1$: 63 m s⁻¹ (somewhat more than the rule of thumb).
> 3. $900\times21600/(1025\times3990\times50)=0.095$ K, against 0.8 K from mixing.
> 4. Not (mainly) friction: evaporation. Land has little heat available; $k^*-k$ collapses since the ground cools within hours.
> 5. $T_o$ falls: $(T_s-T_o)/T_o$ rises. 5 K colder outflow: $\sqrt{(301-195)/195\big/(101/200)}=1.037$, +4 %.

### Longer problems
1. Maximum wind for $T_s=302$ K, $T_o=200$ K, $C_k/C_D=0.8$, $k^*-k=12$ kJ kg⁻¹?
2. A storm moves at 2 m s⁻¹ or at 8 m s⁻¹ over the same sea. Which one cools the water beneath more, and why may the slow one still bring more disaster?
3. Surge: stress 3 N m⁻² over a shelf 150 km wide and 20 m deep. Height? And at 60 m depth?

> [!example]- Solutions to the longer problems
> **1.** $V^2=0.8\times\frac{102}{200}\times12000=4896$: 70 m s⁻¹.
>
> **2.** The slow one stirs for four times as long, deeper mixing, more upwelling: own weakening. But rain at one place lasts four times as long.
>
> **3.** $\tau L/\rho gh=3\times1.5\times10^5/(1025\times9.81\times20)=2.2$ m; 0.75 m. Bangladesh against the east coast of India further south.

### Problems on the book sections
1. Repeat Stull's cycle with an entropy gain of 80 J kg⁻¹ K⁻¹ (moist air at the start). Work and lowest pressure?

> [!example]- Solutions
> **1.** $78.5\times80=6.3$ kJ kg⁻¹; $101.3\,e^{-6280/86390}=94.2$ kPa. A realistic strong storm.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–2, 6, entropy cycle, surge by pressure | Stull 2017, *Practical Meteorology*, Ch. 16 (§§16.3–16.8) |
| §4, dependence on $C_K/C_D$ | Sroka & Emanuel 2021, *J. Phys. Oceanogr.* 51, 3053 (Sections 1–4, 8) |
| Derivation (GC20.3), dissipative heating, cooling model, threshold argument, change with warming, (GC20.4) | standard theory and own calculation; Emanuel 1986, Bister & Emanuel 1998 not read (cited in the review) |
| Figure, numbers | `scripts/fig_gc20.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Thermodynamic cycle, table of states, work and lowest pressure | Stull 2017, ch. 16, pp. 624–625 (eqs. 16.7–16.9, Table 16-5); division between expansion and evaporation, efficiency and the critique computed here |
| Frictional inflow | R. K. Smith 2014, §5.4, pp. 63–65; core depth estimated here with the inertial rate in place of $f$; dropsonde remark is general knowledge |

World electricity 3.5 TW: my rounding of about 30,000 TWh a year.
