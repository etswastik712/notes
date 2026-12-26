---
title: GC17 The Ocean Mixed Layer
aliases: [GC17, Mixed layer chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC17
part: C
by: [paper, textbook, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC17 · The Ocean Mixed Layer

◀ [[GC16 Bulk Fluxes of Momentum, Heat and Water]] · [[Global Circulation - Course Map|Course Map]] · [[GC18 Freshwater, Salinity and Buoyancy]] ▶

> [!key] After this chapter you can
> - derive the depth of the [[Mixed Layer]] from an **energy budget**,
> - explain its yearly cycle: slow deepening in autumn, sudden shallowing in spring,
> - predict how much a calm day warms the surface and a storm cools it,
> - name three things that a slab ocean misses: entrainment, salt barriers, and waves.

[[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia|CL23]] showed *that* the ocean stirs itself and gave observed depths. Here we ask what sets the depth, so that it can change with the weather.

## 1. Mixing costs energy
> [!derivation] The price of one metre
> **1.** Layer of depth $h$ at $T$, water below at $T-\Delta T$. Mix a thin slice $dh$ from below into the layer. Heavy water is lifted by $h/2$ on average.
> **2.** Potential energy gained per area:
> $$dE=\tfrac12\rho_0\,g\alpha\,\Delta T\,h\,dh .$$
> **3.** Who pays? The wind delivers turbulent energy at a rate $m\rho_0u_{*w}^3$, of which the constant $m\approx1$ is a measured efficiency. Surface *heating* $Q$ costs too: heat arrives at the top and must be stirred down through $h$, at the rate $\tfrac12\rho_0g\alpha\dfrac{Q}{\rho_0c_p}h$. Surface *cooling* pays instead: dense water sinks by itself.
> **4.** Balance of power, $w_e=\dot h$:
> $$\boxed{\tfrac12\,g\alpha\,\Delta T\,h\,w_e=m\,u_{*w}^3-\tfrac12\,g\alpha\frac{Q}{\rho_0c_p}h}\tag{GC17.1}$$
> (for cooling, $Q<0$, only a fraction of about 0.2 of the released energy is available for deepening).

This is the energy-budget model of Kraus and Turner.

**Two regimes.**
- *Right side positive:* the layer **entrains** and deepens.
- *Right side negative:* the wind can no longer stir the heat down. The layer does not "unmix"; it **detaches**. A new, shallower layer forms at the depth where both terms are equal:
$$h_{MO}=\frac{2m\,u_{*w}^3}{g\alpha Q/\rho_0c_p}.\tag{GC17.2}$$

> [!intuition] A painter on a scaffold
> Deepening is work, metre for metre, and gets harder with depth and contrast. Shallowing is not work: the wind just stops reaching that far, and the lower part is left behind with the temperature it had. So deepening is slow and shallowing sudden.

> [!example] Worked example 1 · sun against wind
> $Q=150$ W m⁻² net heating, $\alpha=2.2\times10^{-4}$ K⁻¹, $m=1.25$. With $u_{*w}=0.6$ cm s⁻¹ (5 m s⁻¹ wind): $h_{MO}=7$ m. With 1 cm s⁻¹ (8 m s⁻¹): 32 m. With 1.5 cm s⁻¹ (12 m s⁻¹): 107 m. The *cube* of the wind: 20 % more wind, 70 % more depth. A trend in wind is a trend in mixed-layer depth.

![[fig_gc17_mixed_layer.png|950]]
*Figure GC17.1. A column model that obeys (GC17.1), with mid-latitude heating and wind. (a) Temperature and mixed-layer depth (black). (b) Surface temperature compared with a slab of fixed 50 m. (c) A sunny day for four winds. Script `fig_gc17.py`; the heat content of the column agrees with the heat put in to rounding error.*

## 2. The year
Follow figure (a):
- **Spring.** As soon as heating wins, the layer jumps from 170 m to 30 m within weeks. Below, winter water is left behind, sealed from the atmosphere.
- **Summer.** Shallow (23 m), so the surface warms fast.
- **Autumn.** Cooling and storms: the layer eats its way down, taking in cold water from below. The surface cools for two reasons.
- **Late winter.** Deepest. Only this deepest state communicates with the permanent thermocline (GC22): the ocean remembers winters, not summers.

> [!derivation] What a slab misses
> Heat budget of the layer:
> $$h\frac{\partial T}{\partial t}=\frac{Q}{\rho_0c_p}-w_e\,\Delta T\,H(w_e)-h\,\mathbf u\cdot\nabla T.\tag{GC17.3}$$
> The second term is entrainment: it only *cools*, and only when the layer deepens. The first is divided by $h$, which is small just when $Q$ is positive. Both make the summer peak higher, narrower and earlier (day 246 instead of 268).

> [!connection] Memory under the summer lid
> A cold winter leaves a cold anomaly in 150 m of water. In summer a thin warm layer covers it; the surface forgets. Next autumn the layer deepens and the anomaly *comes back*. This **reemergence** makes winter temperatures resemble the previous winter more than the summer between, and lengthens the ocean's memory (GC25).

## 3. The day
At 1.5 m s⁻¹ wind the surface warms by 1.9 K on a sunny day, in the upper half metre; at 3 m s⁻¹ 1.2 K; at 5 m s⁻¹ 0.6 K; at 8 m s⁻¹ hardly at all. Observations: 2–4 K are possible in light wind with strong sun (Cronin et al.). At night cooling destroys the warm layer by convection.

Why a climatologist should care: evaporation depends on the *surface*, and its dependence on temperature is not linear. Day-warming raises the monthly mean by some tenths of a degree, prepares the calm phase before an MJO event (GC14), and is missing in models whose top layer is 10 m thick.

## 4. The storm
> [!example] Worked example 2 · a cold wake
> A 30 m layer at 29 °C lies on a gradient of 0.1 K m⁻¹. One day of storm with a heat loss of 300 W m⁻²:
> - Surface loss alone: $-0.21$ K.
> - With $u_{*w}=2$ cm s⁻¹: depth 49 m, −0.5 K. With 4 cm s⁻¹: 76 m, **−1.5 K**.
>
> Most of the cooling is *mixing*, not loss to the air: heat is moved down, not out. After the storm the surface warms again within weeks, but the heat that was pushed down stays.

In reality a cyclone cools by 2–6 K, more than (GC17.1) gives. The reason is **shear**: the wind sets the layer moving as a slab, at the inertial period, and its base slides over the resting water below. When the velocity jump becomes too large, the interface becomes unstable. Condition: a bulk Richardson number
$$\mathrm{Ri}_b=\frac{g\alpha\,\Delta T\,h}{(\Delta u)^2}\gtrsim0.65 .$$
Below this value it mixes until it is restored. Storms whose wind turns in step with the inertial motion (right of the track in the Northern Hemisphere) mix the most.

## 5. Salt barriers
Density depends on salt too. After heavy rain or river discharge a thin fresh layer floats on salty water of the *same temperature*. The density step lies above the temperature step. Between them is the **barrier layer**.

> [!intuition] A lid with warm water below it
> Mixing now brings up water that is *as warm* as the surface: entrainment does not cool. And the wind acts on a thin layer, which heats quickly. The Bay of Bengal, where rain and the Ganges–Brahmaputra freshen the surface, stays above 28 °C through the monsoon and keeps feeding rain; the Arabian Sea, salty and wind-beaten, cools by several degrees (CL25, GC27).

## 6. Waves and Langmuir turbulence
On windy days foam gathers in long stripes along the wind. Under each stripe water sinks. Irving Langmuir noticed this crossing the Atlantic. The cause: the slow forward drift of waves (Stokes drift $u_s$) tilts vortex lines into the direction of the wind and makes rolls that reach through the whole layer.

> [!derivation] Which source of turbulence wins?
> Compare the three terms in the energy budget (Belcher et al. 2012):
> - wind : waves $=u_{*w}/u_s=\mathrm{La}^2$,
> - cooling : waves $=h/L_L$ with $L_L=u_{*w}^2u_s/B$, the counterpart of the Obukhov length.
>
> In the middle of the layer: $\varepsilon h/u_{*w}^3=2(1-e^{-\mathrm{La}/2})+0.22\,\mathrm{La}^{-2}+0.3\,\dfrac{h}{L_L}\mathrm{La}^{-2}$.
> For waves in equilibrium with the wind $\mathrm{La}=0.3$: wind 0.28, waves **2.4**. Waves are the larger source.

> [!verify] A widespread model error
> Climate models have mixed layers in the Southern Ocean that are too shallow, especially in summer, and temperatures there that are 3–4 K wrong in places. Belcher et al. argue that a large part of it is missing wave turbulence. They leave two doors open: clouds are wrong there as well, and breaking waves may prevent the shortest waves from contributing (then $\mathrm{La}\approx0.4$). It matters since the Southern Ocean takes up most of the anthropogenic heat (GC23).

A process in the opposite direction: **submesoscale eddies** (1–10 km) at fronts slide light water over heavy and *restratify* the layer within days. Including them improves layers that are too deep, and worsens those too shallow.

> [!pitfall] "The" mixed layer
> Definitions differ: temperature 0.2 K lower than at 10 m; density 0.03 kg m⁻³ higher; depth where turbulence *now* acts (mix*ing* layer). In a barrier layer they differ by tens of metres. Compare only like with like.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Stir the upper ocean
> Sunshine puts a warm lid on the sea; wind and night cooling stir it down.
>
> **Try:** Set the wind to 2 m/s: the surface swings by more than a degree each day in a layer that is only half a metre thick around noon. Set 8 m/s: the daily swing almost disappears. Then 16 m/s: the layer digs into the cold water and the surface cools day after day, although the sun shines.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_mixed_layer.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_mixed_layer.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · How deep will the layer be?
> [!derivation] Balance of stirring and sunshine
> **1.** Wind supplies turbulent energy at the surface: $m\rho u_*^3$ ($m\approx0.4$; $u_*$ in water).
> **2.** Heating $Q$ makes the surface buoyant. To mix it down over depth $h$ costs $\tfrac12\rho B h$, with $B=g\alpha Q/\rho c_p$.
> **3.** Equality gives the depth to which the wind can fight the Sun:
> $$\boxed{h=\frac{2m\,u_*^3}{B}}\tag{GC17.D1}$$
> the Monin–Obukhov length of the sea, up to a factor.

> [!example] Worked example 3 · shallow in the doldrums, deep in the trades
> | Wind | $Q$ (W m⁻²) | $h$ |
> |---|---|---|
> | 5 m s⁻¹ | 150 | 2 m |
> | 8 | 150 | 8 m |
> | 12 | 150 | 26 m |
> | 8 | 50 | 23 m |
>
> *Cube of the wind*: 5 → 12 m s⁻¹ makes the layer 14 times as deep. When the sun changes to net cooling, $B$ reverses its sign, no wind is needed, and the layer sinks by convection until it meets denser water. Hence the asymmetry of the year: rapid shoaling in spring (days), slow deepening in autumn (months).

**A second limit: rotation.** Even without heating the wind does not mix without end: the current it drives turns with the inertial period, and the shear stops growing. Limit $\sim0.4\,u_*/f$: 40 m for a storm ($u_*=0.01$ m s⁻¹) at 45°; with existing stratification $N=0.01$ s⁻¹ less, $1.7\,u_*/\sqrt{Nf}=17$ m of deepening within half a day.

## Going deeper II · Three recipes used in models
| Type | Idea | Weakness |
|---|---|---|
| bulk (Kraus–Turner) | one slab, energy budget | no structure within |
| shear criterion (Price–Weller–Pinkel) | mix until $Ri>0.25$ (gradient) and $0.65$ (bulk) | no slow mixing below |
| diffusive (KPP, TKE closures) | $\kappa(z)$ from surface fluxes | many constants |

> [!derivation] Why a quarter?
> Two layers of thickness $d$, velocity difference $\Delta u$, buoyancy difference $\Delta b$. Mixing them releases kinetic energy $\tfrac14\rho d(\Delta u)^2$ (per area) and costs potential energy $\tfrac12\rho d^2\Delta b$. Possible if
> $$Ri=\frac{\Delta b\,(2d)}{(\Delta u)^2}\lesssim1;$$
> for a continuous profile linear theory gives the sharper limit $Ri=N^2/(\partial_zu)^2<\tfrac14$. The equatorial undercurrent sits permanently near this limit: there the turbulence is alive every night, as cooling at the surface tips the balance.

## Going deeper III · The layer and life
> [!derivation] Sverdrup's critical depth
> Algae are stirred through the layer and get the *average* light: $\bar I=\dfrac{I_0}{kh}(1-e^{-kh})\approx\dfrac{I_0}{kh}$. They grow if $\bar I$ exceeds what breathing and losses need, $I_c$:
> $$h<h_c=\frac{I_0}{k\,I_c}.\tag{GC17.D2}$$
> With $k=0.1$ m⁻¹, $I_c=8$ W m⁻²: in winter at 50° N ($I_0=20$ W m⁻² of visible light) $h_c=25$ m, but the layer is 200 m deep: no growth. In April $I_0=86$: $h_c=108$ m, and the layer shoals: **the spring bloom**. In the tropics there is always enough light; there it is nutrients that are missing, and a *deeper* layer means *more* life: opposite signs in one formula.

> [!connection] What it means for warming
> Less mixing: in high latitudes an earlier bloom, in the tropics less production. Satellites show the expansion of poor blue waters; the period is short, and attribution uncertain.

> [!pitfall] Which definition of depth?
> "0.2 K colder than at 10 m", "0.03 kg m⁻³ denser", "maximum gradient": the results differ by a factor of two, especially where salt matters. State the criterion with each number. For the Bay of Bengal only density is meaningful.

## Going deeper IV · Words that must be kept apart
Three definitions from Tomczak and Godfrey save much confusion.
- **Isothermal layer**: same temperature as the surface.
- **Isopycnal layer** (they mean: of uniform density): same density as the surface. This is the one that is mixed.
- **Barrier layer** = isothermal depth − isopycnal depth, if positive.

If the difference is *negative*, density is uniform further down than temperature. How can that be? Cooler *and* fresher water below, so that both effects cancel: **density compensation**. It is found in the subtropics, where salty surface water sinks. Then a "temperature mixed layer" is shallower than the real one.

> [!key] Where barrier layers are permanent
> Three regions, with three different origins:
> - *Western Pacific warm pool*: heavy local rain.
> - *Western equatorial Atlantic*: outflow of the Amazon and salty water sliding beneath.
> - *Bay of Bengal*: rivers, spread by the currents over the whole bay. The mixed layer is rarely deeper than 50 m, and in the east the surface salinity is below 33 all year.

> [!derivation] What a barrier layer does to the heat budget
> **1.** Mixed layer of depth $h$, entrainment velocity $w_e$, temperature step $\Delta T$ at its base:
> $$\rho c_ph\,\dot T=Q-\rho c_pw_e\,\Delta T.$$
> **2.** Without barrier layer: $w_e=1$ m a day and $\Delta T=2$ K take 95 W m⁻² out of the surface layer. Entrainment is as large as evaporation.
> **3.** With barrier layer $\Delta T=0$: **the wind may mix as much as it likes, the base takes no heat.** Then surface fluxes must balance *by themselves*: $Q\approx0$. In the warm pool this is nearly the case: about 10–20 W m⁻² net where oceanographers had for years expected 60–80.
> **4.** Only when a storm has worked through the whole barrier layer does $\Delta T$ appear, suddenly.

## Going deeper V · The year's great asymmetry: fossil turbulence
Autumn mixing goes down *gradually*: each storm a little deeper. Spring goes up *at once*: within one or two weeks of sunshine and light wind a shallow warm layer forms, and what was mixed layer in March is now cut off below it.

In winter turbulence in the layer is strong. In spring it falls by a factor of 1000 or more below the new surface layer. Nothing mixes there any longer, but the water *keeps the uniform profile it was given*. Tomczak and Godfrey call it fossilized mixing, like the ripples of an ancient beach in sandstone. When a summer profile shows uniform water between 60 and 150 m, one sees **last winter's weather**. Mixed (past) and mixing (present) layers are different things.

> [!connection] Three consequences for climate
> 1. *Memory.* The heat anomaly of the winter is preserved below the summer layer and returns next winter (reemergence, GC25).
> 2. *A demon.* Only water left behind at the end of winter escapes into the thermocline for good (GC22).
> 3. *Life.* Nutrients are brought up by the deep winter mixing and light by the shallow spring layer. The bloom happens at the switch (*Going deeper III*).

> [!example] How fast can spring come?
> A stable layer of 20 m needs a net heating that beats the wind: $h\sim2m\,u_*^3/B$ (*Going deeper I*). With 150 W m⁻² net and 5 m s⁻¹ wind a few metres; with 12 m s⁻¹ about 25 m. So the date of spring at sea is decided by **the first calm sunny week**, and differs from year to year by a month. The biology of the whole season depends on this week.

**Rows of foam, with sizes.** Webb's textbook describes Langmuir cells as they look from a deck: pairs of counter-rotating rolls, several metres wide and deep, foam, weed and litter in the convergent lines. A drifting plankton cell that floats is collected there and shaded; one that sinks slowly may be held in the upwelling lanes. For a budget (§6) they are turbulence; for organisms, and for plastic, they are geography.

## Reading the papers
**Belcher et al. (2012), *A global perspective on Langmuir turbulence*.** The starting point is an error map: in climate models the mixed layer of the Southern Ocean is generally *too shallow*, especially in summer, with corresponding errors of 3–4 °C in surface temperature. The authors ask which process is missing. They compare three sources of turbulence: wind shear, cooling, and the action of waves on the current (Stokes drift $u_s$). Three sources give two independent ratios, hence a *map* with two axes on which every region of the ocean can be entered. The measure for waves is the turbulent Langmuir number, $La^2=u_*/u_s$. Result: wave forcing is important over wide areas, in the Southern Ocean in all seasons. Without it the available energy may be "grossly underestimated". Notice the logic: not "waves are interesting", but "here is an error, and here a candidate of the right size in the right place".

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Mixed Layer]], [[Friction Velocity]], [[Sea Surface Energy Budget]] · **Leads to:** [[GC18 Freshwater, Salinity and Buoyancy]], [[GC20 Tropical Cyclones]], stochastic climate (GC25), Indian Ocean (GC27) · **Concepts:** [[Entrainment (Ocean Mixed Layer)]], [[Barrier Layer]], [[Langmuir Turbulence]], [[Reemergence of Winter Anomalies]].

## Summary
> [!summary] Cheat sheet
> - Power balance: $\tfrac12g\alpha\Delta T\,h\,w_e=mu_*^3-\tfrac12g\alpha Qh/\rho c_p$.
> - Shoaling depth $\propto u_*^3/Q$: 7 m at 5 m s⁻¹, 32 m at 8 m s⁻¹ for 150 W m⁻².
> - Deepening slow, detachment sudden; late winter sets the interior.
> - Storm cooling is mostly mixing. Barrier layers prevent it. Waves add turbulence.

## Practice
1. Derive the depth after time $t$ of a wind-mixed layer without heat flux in a constant gradient $N^2$. (Hint: $\Delta T\propto h/2$.)
2. By how much does $h_{MO}$ change if the wind increases by 10 %?
3. In the tropics $\alpha=3\times10^{-4}$, near the poles $0.5\times10^{-4}$ K⁻¹. What follows for the resistance to mixing?
4. Compare the energy the wind must supply to mix 50 m of rain-freshened water (0.5 g kg⁻¹ fresher, 10 m thick, on top) with that of a 2 K warm layer.
5. A climate model has a 10 m top layer. Which of §§2–6 can it represent?

> [!example]- Solutions
> 1. $g\alpha\Delta T=N^2h/2$. (GC17.1): $\tfrac14N^2h^2\dot h=mu_*^3$, so $h=(12\,mu_*^3t/N^2)^{1/3}$: deepening as $t^{1/3}$.
> 2. $u_*^3$: +33 % (more, since $C_D$ grows).
> 3. For the same $\Delta T$, six times less resistance at the pole: there salt controls stratification.
> 4. $\Delta\rho$ from salt: $0.76\times0.5=0.38$ kg m⁻³; from 2 K at 28 °C: $0.33\times2=0.65$. Energy scales with $\Delta\rho$: the rain layer costs about 60 % of the warm layer.
> 5. The seasonal cycle and storms roughly; not the day, the skin, thin rain layers; waves only by parameterisation.

### Longer problems
1. How much heat must be lost to deepen a layer from 50 to 100 m if there is a gradient of 0.02 K m⁻¹ beneath?
2. A warm anomaly of 1 K in a layer of 30 m or of 100 m, damping 20 W m⁻² K⁻¹: lifetimes?
3. What stress is needed so that a mixed layer of 20 m is not covered by a warm film at noon (600 W m⁻² net, $m=0.4$)?

> [!example]- Solutions to the longer problems
> **1.** Non-penetrative convection: the final layer (100 m) has the temperature of the water at its base. Heat: $\rho c_p\times\frac12\times0.02\times(100^2-50^2)=4.1\times10^6\times75=3.1\times10^8$ J m⁻²: with 150 W m⁻² 24 days.
>
> **2.** $\rho c_ph/\lambda$: $6.2\times10^6$ s = 71 days; 237 days.
>
> **3.** $B=9.81\times3\times10^{-4}\times600/4.1\times10^6=4.3\times10^{-7}$; $u_*^3=Bh/2m=1.08\times10^{-5}$; $u_*=0.022$; $\tau=0.50$ N m⁻²: storm. So on every fair day a warm film forms ([[GC16 Bulk Fluxes of Momentum, Heat and Water|GC16]]).

### Problems on the book sections
1. Entrainment at 0.5 m a day with a step of 3 K. Heat loss of the mixed layer? With a barrier layer?

> [!example]- Solutions
> **1.** $4.09\times10^6\times3\times0.5/86400=71$ W m⁻². Zero.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §6 and model errors | Belcher et al. 2012, *Geophys. Res. Lett.* 39, L18605 (pp. 1–5) |
| §3 observed diurnal range, effect on mean fluxes | Cronin et al. 2019 |
| Seasonal description | Stewart 2008, §6.4; [[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia]] |
| Energy argument, (GC17.1)–(GC17.3), Ri criterion 0.65, barrier layers, reemergence, cyclone range | standard theory and general knowledge; Kraus & Turner 1967 and Price et al. 1986 not read |
| numbers, Figure | `scripts/fig_gc17.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Layer definitions, permanent barrier-layer regions, density compensation, fossilized mixing | Tomczak & Godfrey, ch. 5, pp. 51–61, and ch. 12, pp. 210–212; entrainment numbers computed here; the 10–20 against 60–80 W m⁻² in the warm pool is general knowledge |
| Langmuir cells as observed | Webb, *Introduction to Oceanography*, §9.7, p. 218 |
