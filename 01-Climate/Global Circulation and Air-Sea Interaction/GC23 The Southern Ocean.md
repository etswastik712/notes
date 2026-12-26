---
title: GC23 The Southern Ocean
aliases: [GC23, Southern Ocean chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC23
part: D
by: [paper, own-notes]
status: draft
prereq: ["[[GC22 The Thermocline and Mesoscale Eddies]]", "[[GC07 Eddy Momentum Fluxes, Rossby Waves and Jets]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC23 · The Southern Ocean

◀ [[GC22 The Thermocline and Mesoscale Eddies]] · [[Global Circulation - Course Map|Course Map]] · [[GC24 The Overturning - Energetics and Stability]] ▶

> [!key] After this chapter you can
> - explain why an ocean *without walls* obeys different rules,
> - derive how wind pulls up water from 2–3 km depth,
> - construct the **residual** overturning as a contest of wind and eddies,
> - understand why a stronger wind hardly speeds up the largest current of the world.

Between 56 and 61° S a ship can sail round the world without seeing land. This one fact makes the Southern Ocean the place where the deep sea meets the air.

## 1. The Drake Passage rule
> [!derivation] No walls, no geostrophic flow
> At any depth, the zonally averaged geostrophic flow is
> $$\overline v=\frac1{\rho f}\,\overline{\partial_xp}=\frac{1}{\rho f}\frac{p(\text{end})-p(\text{start})}{L}=0,$$
> since on a closed circle the end *is* the start. In an ordinary ocean the pressure on the east coast and west coast can differ, and mean flow is possible. Here only below the top of submarine ridges (deeper than 1500–2500 m) do walls exist.

The wind, however, moves the surface water north: Ekman transport is not geostrophic and does not care. In the latitude of Drake Passage the wind weakens southward, therefore the transport *diverges*. What replaces the water? It cannot come from the north at shallow depth. **It must come from below the ridges.**

> [!example] Worked example 1 · how much?
> Ekman transport at the tip of South America, 56° S: $\dfrac{\tau}{\rho|f|}\,L_x$ with $\tau\approx0.1$ N m⁻² (my smooth wind profile), $f=1.21\times10^{-4}$, $L_x=2.2\times10^7$ m: **about 19 Sv** northward; at 61° S 4 Sv. The difference, 15 Sv, is drawn up from the deep. Toggweiler and Samuels (1995) give the same number for the Hellerman–Rosenstein wind.

> [!connection] A wind at 55° S pulls on the North Atlantic
> Toggweiler and Samuels multiplied the wind south of 30° S by 0.5, 1 and 1.5 in a global model. The sinking in the *North Atlantic* followed. Their point: the overturning is not only pushed by cooling in the north but pulled by wind in the south. Water sinks in the north because it must be replaced. (Their model had a grid of 4.5° and no eddies. That turns out to matter, §3.)

## 2. The current without a brake
The [[Antarctic Circumpolar Current]] carries around 130–170 Sv eastward, a hundred times all rivers together, down to the bottom.

> [!derivation] What balances the wind?
> With walls, the wind stress is balanced by pressure at the coasts. Here the wind pushes east all the way. Stress 0.1 N m⁻² on $2.2\times10^7$ m would accelerate the water without end; bottom friction is much too weak. The answer (Munk and Palmén, 1951): the momentum goes down through the water column and is taken up by **pressure on submarine mountains**. The pressure is higher on the western flank of a ridge than on its eastern flank. A difference of 300 Pa, equal to 3 cm of water, across four ridges of 2 km height is sufficient.
> How does momentum get down? By eddies, "interfacial form stress": where density surfaces undulate, high and low pressure push on them slantwise. It is the ocean's version of the Eliassen–Palm flux (GC07).

> [!derivation] Transport from the slope
> Thermal wind: density surfaces rise southward, from 2–2.5 km depth to the surface. Transport $\approx g'H^2/2f$: 160 Sv for $H=2$ km, 250 for 2.5 km ($g'\approx0.01$). *The strength of the current is the slope of the density surfaces.*

## 3. Wind against eddies
> [!derivation] Residual overturning
> **1.** The wind-driven cell carries water north at the surface and steepens the slopes: transport $\psi_W=\dfrac{\tau}{\rho|f|}$ per metre of latitude circle.
> **2.** Steep slopes are baroclinically unstable. Eddies flatten them. Their transport is directed *against* the wind cell: $\psi_E=-Ks$, with slope $s$ and eddy diffusivity $K$.
> **3.** Net:
> $$\boxed{\psi_\text{res}=\frac{\tau}{\rho|f|}-K\,s}\tag{GC23.1}$$
> **4.** At 50° S (figure a): wind 36 Sv; eddies, for $K=1000$ m² s⁻¹ and $s=10^{-3}$, −26 Sv; remainder **10 Sv**. A small difference of two large terms.
> **5.** Since along the density surface nothing can heat or cool the water, $\psi_\text{res}$ is not free: it must equal the transformation by air–sea buoyancy fluxes at the surface.

![[fig_gc23_southern_ocean.png|950]]
*Figure GC23.1. (a) Idealised wind stress and Ekman transport. (b) Net overturning if the wind changes, slopes held fixed. (c) Slope if the net overturning were zero. Script `fig_gc23.py`.*

**Two questions, two words.** The westerlies have become stronger over the last decades (ozone hole and greenhouse gases, GC08). What follows?
- **Eddy saturation:** does the *current* get stronger? Additional wind energy goes into more eddies, not into steeper slopes. If $K$ grows in proportion to $\tau$, $s$ and the transport remain the same.
- **Eddy compensation:** does the *overturning* get stronger? With $\tau\times1.5$: 10 → 28 Sv if eddies do not respond, 15 Sv if they grow like the wind. Compensation is only partial, because eddies respond to the slope over the whole depth and the Ekman transport is at the surface.

> [!verify] What the reports say
> AR6 (following the 2019 Ocean Report): *medium confidence* that the ACC's transport is only weakly sensitive to wind; additional energy cascades into the eddy field; *unlikely* that the current has moved south in the last 20 years; *low confidence* in a long-term increase of the upper overturning. New: buoyancy forcing (warming, fresh water) could strengthen the current even if wind does not (limited evidence).

> [!pitfall] A coarse model is confidently wrong here
> With constant $K$ a model overestimates the response to wind. This concerns carbon: outgassing by stronger upwelling (GC19) and the glacial explanations that use shifted westerlies.

## 4. What rises, what sinks
Water from 2–3 km depth rises along the slopes and comes to the surface around Antarctica. There it splits:
- **Northward branch (upper cell).** Rain, melting sea ice and warming make it light. It moves north with the wind and dives under subtropical water as *mode* and *intermediate water*, taking along heat and carbon, and nutrients for much of the low-latitude ocean.
- **Southward branch (lower cell).** Near Antarctica it gets colder and, where sea ice forms, saltier (GC18): **Antarctic Bottom Water**, 29 Sv in Talley's budget, the densest water, which fills the abyss.

> [!connection] The world's heat sink
> South of the ACC, water that comes up was last at the surface centuries ago: it knows nothing of global warming. It takes up heat without itself becoming warm, since it is steadily renewed, and carries it north. So the *surface* of the Southern Ocean warms slowly while its *uptake* is the largest of all oceans. Below 2000 m, warming is greater there than in the other basins (AR6, *high confidence*).

> [!intuition] Why is Antarctica so cold and the Arctic not?
> The rule of §1 also forbids warm surface water to flow to Antarctica. Toggweiler and Samuels recall experiments with the passage closed: the warm surface branch then reaches Antarctica, cools and sinks there. Ice on Antarctica may have to do with the opening of the passage 30–40 million years ago; the fall of CO₂ is the other candidate.

## 5. Open and important
1. Ice shelves are melted from below by Circumpolar Deep Water; wind decides how much gets onto the shelf.
2. Meltwater makes the surface lighter: less bottom water, more stratification, more warm water at depth: an amplifying loop missing in most models.
3. Observations in winter, below ice, are very few.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: What pulls the overturning?
> Warm water sinks in the north.
>
> **Try:** Raise the wind over the Southern Ocean to 0.15: the sinking in the far north increases by more than half. Now raise the eddies by the same factor (1500): most of the increase disappears. Then switch the wind off and the eddies to 0, and find the mixing that keeps the same overturning going.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_pycnocline.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_pycnocline.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · How momentum gets down 4 km
> [!derivation] Interfacial form stress
> **1.** Zonal mean momentum equation, integrated over a layer between two undulating density surfaces at $z=\eta_1$ and $\eta_2$ (no friction, steady, no net flow):
> $$0=\Big[\overline{p\,\partial_x\eta}\Big]_{\eta_2}^{\eta_1}+\text{(small eddy momentum flux)} .$$
> **2.** $\overline{p\,\partial_x\eta}$ is the force that the fluid above exerts on that below, just as the wind pushes a sail: on slopes that face the high pressure.
> **3.** If this holds for each layer, the stress is *the same at all depths*: it equals the wind stress at the top and the pressure on ridges at the bottom,
> $$\tau_\text{wind}=\overline{p\,\partial_x\eta}\Big|_{\text{every density surface}}=\overline{p\,\partial_xh}\Big|_\text{bottom}.\tag{GC23.D1}$$
> **4.** Geostrophy, $p_x=\rho fv$: $\overline{p\,\partial_x\eta}=-\rho f\,\overline{v\eta}$, which is the *eddy heat flux*. **The downward transport of momentum and the poleward transport of heat are one and the same process.** Without eddies carrying heat to Antarctica, wind could not be balanced.

> [!example] Worked example 2 · how strong must the eddies be?
> $\tau=0.15$ N m⁻², $f=1.2\times10^{-4}$: $\overline{v'\eta'}=1.2$ m² s⁻¹. With $v'=0.1$ m s⁻¹ and $\eta'=50$ m that needs a correlation of 0.24. Heat flux: $\rho c_p\,\overline{v'T'}$ with $T'=\eta'\,\partial_zT$ and $2\times10^{-3}$ K m⁻¹: $10^4$ W m⁻² per unit area of section; × 2 km × 2.2 × 10⁷ m = **0.43 PW**. This is what measurements give.

## Going deeper II · Surface buoyancy decides
(GC23.1) contains two unknowns, $\psi_\text{res}$ and $s$. The second equation comes from the surface.

> [!derivation] Closing the loop
> In the mixed layer the net transport crosses the buoyancy gradient and has to be made lighter or heavier: $\psi_\text{res}\,\partial_yb_s=\mathcal B$, with $\mathcal B$ the buoyancy flux (heat + fresh water).
> - North of the wind maximum: gain (rain, ice melt, warming) → water moves *north*: upper cell.
> - At the continent: loss (cooling, salt) → *south*: lower cell.
> Here 10 Sv over a density difference of 0.5 kg m⁻³ in 1000 km requires the equivalent of 9 W m⁻² of heating: small, of the order of the uncertainty in all flux products. The overturning of the Southern Ocean cannot therefore be computed from surface fluxes; tracers must help.

So wind *offers* a transport, eddies cancel most of it, buoyancy decides what is let through. If the wind doubled and the buoyancy flux stayed the same, $\psi_\text{res}$ would remain, and the slope would have to adjust. In that limit compensation is perfect.

## Going deeper III · The ice factories
> [!example] Worked example 3 · a polynya
> Cold wind from the continent (−25 °C, 15 m s⁻¹) keeps a coastal strip free of ice. Heat loss 400 W m⁻²: 11 cm of new ice a day, swept away. Salt released: 3 kg per m² and day; in 500 m of water after 100 days: $+0.6$ in salinity, +0.5 kg m⁻³: water of −1.9 °C and 34.8, which runs down the slope and entrains warmer water on the way.
> A few such places (Weddell, Ross, Adélie, Cape Darnley) of the size of Kerala each produce the bottom water of the world ocean.

> [!verify] What seems to be changing
> Freshening of the shelves by meltwater, less and warmer bottom water: observed since the 1990s in several places. In a model with resolved meltwater from Antarctica, bottom-water formation would decline markedly by 2050 (studies from 2023; not read, thus to be taken as a hint). Consequence: *deep oxygen, deep heat* rather than Europe's climate.

> [!intuition] Why nobody speaks about it
> The Atlantic overturning warms Europe and has a popular film. The lower cell moves more water, fills more of the ocean, and has a memory of centuries; it reaches people only through sea level and CO₂. In the ice ages about a third of the missing 90 ppm may be due to a more isolated deep Southern Ocean: strong stratification, ice cover, less upwelling.

## Going deeper IV · Walking south through the fronts
The circumpolar current is not one broad river. Sail south from Tasmania or Africa with a thermometer, and most of the change comes in a few steps. Tomczak and Godfrey name them:

| Crossing | what one notices | water beyond |
|---|---|---|
| Subtropical Front | salinity from above 35.0 to below 34.5 | end of the subtropics |
| Subantarctic Front | temperature near 7–9 °C | a deep uniform winter layer: Mode Water is made here |
| Polar Front | near 5–6 °C at the surface, 2 °C at 200 m | cold winter water, sea ice in winter |
| Divergence, about 65°S | wind changes from west to east | deep water at the surface |

Between them are zones hundreds of kilometres wide in which little changes. The transport is concentrated in the fronts: strong density gradient means strong thermal wind.

> [!connection] Why steps?
> This is the staircase of GC04. Eddies stir potential vorticity *between* the fronts until it is uniform, and the remaining contrast is compressed into the jets, which act as barriers to mixing. The difference from the atmosphere: deformation radius 10–20 km instead of 1000. So there is space for several jets, and they split and join along their way.

**The wind of the mean and the wind of storms.** The largest mean stress on Earth lies here. Note what is averaged: $\overline{\tau}\propto\overline{|\mathbf u|u}$, quadratic. A sequence of storms of 20 m s⁻¹ and lulls of 4 gives a mean speed of 12 but a stress as from 14.4. Almost a third of the stress is due to variability. Waves above 5 m (mean height of the highest third) are normal in all seasons. A change in *storminess* at the same mean wind drives the ocean differently, and monthly mean winds underestimate it systematically.

> [!derivation] Two numbers that ought to match
> **1.** Northward Ekman transport at 55°S, summed around the globe: about 15 Sv (T&G's estimate; other data sets give 25–30).
> **2.** Above the sill of Drake Passage no *geostrophic* mean flow can return it south (§1).
> **3.** So it must return below about 2500 m. The water found there, coming south and rising, is North Atlantic Deep Water; its formation is estimated at a similar size, about 15 Sv.
> **4.** They concluded: the wind over the Southern Ocean *pulls up* the deep water that sinks at Greenland.
>
> Agreement between two uncertain numbers is no proof, but the argument from §1 is. What is missing in it is §3: eddies carry water south above the sill too, and compensate for a part. Then 25–30 minus 10–15 gives the same balance again.

## Going deeper V · How ice grows, and why it stops
§*The ice factories* counts the salt. Here is the growth itself, which has a limit.

> [!derivation] Stefan's law
> **1.** Sea water freezes at −1.8 °C. Ice of thickness $h$ separates it from air colder by $\Delta T$. Heat conducted upward: $k\,\Delta T/h$, with $k\approx2.2$ W m⁻¹ K⁻¹.
> **2.** This heat is supplied by freezing at the bottom: $\rho_iL\,\dot h$.
> **3.** Equate and integrate:
> $$\boxed{h=\sqrt{\frac{2k\,\Delta T\,t}{\rho_iL}}}\tag{GC23.B1}$$

> [!example] A winter
> $\Delta T=20$ K: 17 cm after one day, 52 cm after ten, 0.9 m after a month, 2.0 m after five months. Snow on top insulates ten times better and cuts this by half or more.
> Heat to the air: 440 W m⁻² through 10 cm, 44 through 1 m, 22 through 2 m. **Open water between floes loses ten to twenty times as much as the ice beside it.** A few per cent of open leads give as much heat to the winter air as all the rest.

> [!pitfall] "Ice insulates, so it stops growing"
> Webb's textbook says that no more ice forms once floes cover the water. (GC23.B1) says it more exactly: growth slows, as the square root of time, and never quite stops in winter. The equilibrium is reached over several *years*, when growth in winter equals melting in summer, at about 3 m in the old Arctic. Where ice drifts away and leaves water open, growth is always fast: that is how coastal polynyas make tens of metres of ice a year and the saltiest water.

**Why are the two poles so different?** The Arctic is a sea enclosed by land. Ice cannot escape except by one narrow exit, through which about 10 % goes each year; the rest stays, becomes several years old and 3–5 m thick. The Antarctic is land surrounded by sea. Its ice drifts north into warmer water and melts. Nearly all of it is one year old and 1–2 m thick. Its area varies by a huge factor each year: 1–3 to about 20 million km², against 6.5 to 14 in the north (Webb's numbers, for the past decades).

> [!verify] A trend that turned
> The textbook (written about 2018) says that Antarctic sea ice is slowly *increasing*, by about 1 % a decade, and lists five explanations: winds, currents, La Niña, meltwater, more snow. This was right for 1979–2015. Then extent dropped sharply and has set record lows, most strikingly in 2023. All five explanations had been published in good journals for a trend that did not last. *Thirty-five years are short for the Southern Ocean* (GC28).

## Reading the papers
**Toggweiler and Samuels (1995).** A simple experiment with large consequences. In an ocean model the wind over the Southern Ocean is multiplied by 0.5, 1.0 and 1.5. The Ekman transport northward at the tip of South America is 11, 22 and 33 Sv. The outflow of deep water from the Atlantic, and the formation of deep water *in the far north*, follow. The reason is geometrical: within the band of Drake Passage there is no wall in the upper 2 km against which water could flow poleward in geostrophic balance; so what leaves at the surface can be replaced only from depths below the sills. At least 10 of the 22 Sv come from there. "Winds in the southern hemisphere influence deep water in the North Atlantic" was, in 1995, a provocation. What the coarse model could not contain: eddies. They weaken the response considerably (§3).

**Talley (2013).** Where does the water come up? The budget: 29 Sv of Antarctic bottom water are formed; of 18 Sv of North Atlantic deep water 13 go south and *all* of these feed the formation of bottom water. The heat budget is the surprise: cooling in the north (0.3 PW) and around Antarctica (0.4 PW) is balanced by only 0.1 PW at the surface of the Southern Ocean and by **0.6 PW of downward mixing in the Indian and Pacific Oceans**. So the ideal picture "wind lifts everything without mixing" cannot be complete. The large, quiet basins without a source of deep water of their own do an essential part of the work.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Antarctic Circumpolar Current]], [[Mesoscale Ocean Eddies]], [[Ekman Pumping]], [[Baroclinic Instability]] · **Leads to:** [[GC24 The Overturning - Energetics and Stability]], warming (GC31) · **Concepts:** [[Drake Passage Effect]], [[Residual Overturning]], [[Eddy Saturation and Compensation]].

## Summary
> [!summary] Cheat sheet
> - No walls: no mean geostrophic flow above the ridges; Ekman divergence draws up deep water, about 15 Sv.
> - ACC: wind balanced by pressure on ridges; transport = slope.
> - $\psi_\text{res}=\tau/\rho|f|-Ks$: 36 − 26 = 10 Sv.
> - Stronger wind: more eddies, hardly more current, somewhat more overturning.

## Practice
1. How large must $K$ be at 50° S to cancel the wind cell completely at $s=10^{-3}$?
2. The wind jet moves 3° south. What changes in the Ekman divergence within the latitude of Drake Passage?
3. If the ACC transports 150 Sv, how long does a parcel take for one circuit at 10 cm s⁻¹ (20,000 km)?
4. Why does the atmosphere, also without zonal walls, have a similar structure? Name the counterparts of Ekman flow, eddies and residual circulation.

> [!example]- Solutions
> 1. $\tau/(\rho|f|s)=0.16/(1025\times1.12\times10^{-4}\times10^{-3})=1400$ m² s⁻¹.
> 2. More stress at 56° S (steeper slope of the profile): more upwelling below ridge depth, more deep water at the surface, all else equal.
> 3. $2\times10^8$ s: 6.3 years.
> 4. Ferrel cell (Eulerian mean) against eddy transport; residual circulation = Brewer–Dobson and poleward surface branch (GC07, GC09). The momentum sink is the ground in both cases.

### Longer problems
1. Wind 0.2 N m⁻² at 55° S along a circle: Ekman transport?
2. Eddies with $K=1500$ m² s⁻¹ and slope $10^{-3}$: how much of it do they cancel?
3. Circumpolar transport from thermal wind: density contrast 0.8 kg m⁻³ over 1,500 km across, vertical scale 2 km.

> [!example]- Solutions to the longer problems
> **1.** Circle $2\pi a\cos55°=2.3\times10^7$ m; $f=1.19\times10^{-4}$: $0.2\times2.3\times10^7/(1025\times1.19\times10^{-4})=38$ Sv.
>
> **2.** $Ks\times2.3\times10^7=34$ Sv. Residual 4 Sv: a small difference of large numbers; 10 % error in $K$ changes it by almost all.
>
> **3.** Shear $\frac g{\rho f}\frac{\Delta\rho}{\Delta y}=\frac{9.81}{1025\times1.2\times10^{-4}}\cdot\frac{0.8}{1.5\times10^6}=4.3\times10^{-5}$ s⁻¹; × 2 km = 8.5 cm s⁻¹ at the surface; transport ≈ $\frac12\times0.085\times2000\times1.5\times10^6=128$ Sv. Plus bottom velocity: 137–173.

### Problems on the book sections
1. How thick is ice after 60 days at −25 °C, and what is the salt release if 20 % of the salt stays in the ice?
2. Wind of 10 m s⁻¹ blows steadily, or alternates 0 and 20. Mean stress ratio?

> [!example]- Solutions
> **1.** $\Delta T=23.2$ K: $h=\sqrt{2\times2.2\times23.2\times5.18\times10^6/2.76\times10^8}=1.38$ m. Salt: $0.8\times34\times0.92\times1.38=35$ kg m⁻².
>
> **2.** $\frac12\times400/100=2$.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §1 rule, ridge depth, 15 Sv, model experiment, closed passage | Toggweiler & Samuels 1995, *Deep-Sea Res. I* 42, 477 (pp. 477–481) |
| §4 water masses and transports | Talley 2013, *Oceanography* 26(1), 80 |
| §3 assessment, deep warming | IPCC AR6 WGI, Ch. 9, §§9.2.2.1, 9.2.3.2 |
| Residual theory, form stress, ACC transport range, §5, Antarctic glaciation | standard theory and general knowledge; Munk & Palmén 1951, Marshall & Radko 2003 not read |
| Figure, numbers | `scripts/fig_gc23.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Fronts, zones, wind and waves, Ekman transport and NADW | Tomczak & Godfrey, ch. 6, pp. 65–75; the storm average computed here; the alternative values 25–30 Sv and eddy compensation from §3 and general knowledge |
| Sea ice: types, thickness, areas, trend to 2017 | Webb, ch. 14, §§14.1 and 14.3, pp. 337–348; Stefan's law derived here with standard constants; development after 2015 is general knowledge |
