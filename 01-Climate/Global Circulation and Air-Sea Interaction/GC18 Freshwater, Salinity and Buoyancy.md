---
title: GC18 Freshwater, Salinity and Buoyancy
aliases: [GC18, Freshwater chapter, Buoyancy flux chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC18
part: C
by: [lecture-notes, report, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[CL25 The Ocean's Ledger IV - Salt, Density and Water Masses]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/lecture-notes, src/own-notes, status/draft]
---
# GC18 · Freshwater, Salinity and Buoyancy

◀ [[GC17 The Ocean Mixed Layer]] · [[Global Circulation - Course Map|Course Map]] · [[GC19 Gas Exchange and the Ocean Carbon Sink]] ▶

> [!key] After this chapter you can
> - derive the vapour budget of a latitude belt and turn it into a **transport** in sverdrups and petawatts,
> - combine heat and freshwater into one **buoyancy flux** and say which of the two decides,
> - explain why a metre of rain matters ten times more in a cold sea than in a warm one,
> - use the ocean's salt as a **rain gauge** and judge "fresh gets fresher, salty gets saltier".

[[CL25 The Ocean's Ledger IV - Salt, Density and Water Masses|CL25]] keeps the salt ledger of the sea and explains the map of salinity. Here we stand on the other side of the surface: who carries the water, and what does it do to the ocean's weight?

## 1. The water budget of the air
> [!derivation] Divergence of vapour transport = evaporation − precipitation
> **1.** Vapour is conserved except for condensation. Integrated over the depth of the atmosphere, what enters through the surface ($E$) and leaves as rain ($P$) must be balanced by horizontal transport or by storage:
> $$\frac{\partial W}{\partial t}+\nabla\cdot\mathbf F=E-P,\qquad \mathbf F=\frac1g\int_0^{p_s}q\,\mathbf u\,dp .$$
> **2.** Storage is negligible: a column of air holds about 2 cm of water while 100 cm a year pass through it. The air's water is replaced in $2/100$ years, about a week. Averaged over more than a month the first term is small.
> **3.** Zonal mean:
> $$\boxed{\frac{1}{a\cos\phi}\frac{\partial}{\partial\phi}\left(F_\phi\cos\phi\right)=E-P}\tag{GC18.1}$$

This makes it possible to measure $E-P$ over the oceans *without a single rain gauge*, from balloon soundings of wind and humidity. According to the MIT notes this is probably the most accurate way.

**Who carries it?** Split the transport as in GC01 into mean cell, stationary and transient eddies:

| Latitude | mean cell | transient eddies | total (m s⁻¹ g kg⁻¹) |
|---|---|---|---|
| 10° N | −2.0 | 0.5 | −1.5 |
| 20° N | −1.1 | 0.8 | 0.0 |
| 30° N | 0.4 | 1.3 | 2.0 |
| 40° N | 0.4 | 1.5 | 2.0 |
| 60° N | 0.0 | 0.9 | 1.0 |

(The remainder is stationary eddies.) In the tropics the lower branch of the Hadley cell carries vapour *equatorward*: vapour lives near the ground and follows the ground-level wind. Poleward of 25° eddies carry it polewards, because poleward-moving air is warm and therefore moist.

> [!example] Worked example 1 · how many Amazons?
> At 30° N: $2.0\times10^{-3}\times\dfrac{7.5\times10^4}{9.81}\times2\pi a\cos30°=5.3\times10^8$ kg s⁻¹ $=0.53$ Sv of water, all as gas. The Amazon carries about 0.2 Sv. Multiplied with $L_v$ this is 1.3 PW of latent heat: a good part of the atmosphere's poleward energy transport (GC01).
> The *ocean* must return the same 0.53 Sv southward as liquid water.

> [!pitfall] A trap in the source table
> The lecture gives the *vertical average* of $[vq]$, "integrated from 1000 to 250 mb". With the full air column (1000 mb) the derived $E-P$ would be a third too large. With 750 mb I get −50, 33, 42, −5, −13, −22, −19 cm a year for the belts from the equator to 70° N, against −48, 32, 44, −2, −16, −25, −23 in the lecture's own table. Always check a conversion against a second column.

![[fig_gc18_freshwater.png|950]]
*Figure GC18.1. (a) Evaporation, precipitation (bars) and northward vapour transport (line), Northern Hemisphere, annual mean. Where the line rises, the surface loses water. (b) Heat loss that has the same effect on density as one metre per year of net evaporation. (c) Processes in the temperature–salinity plane; lines: density (kg m⁻³ above 1000). Script `fig_gc18.py`; the density formula reproduces the published check values.*

> [!verify] How good are these numbers?
> Three estimates of $E-P$ between 0 and 10° N: −64, −48 and −75 cm a year. The two large terms are known to 10–25 % and nearly cancel, so their difference is much less certain. The Assessment Report still has *low confidence* in directly observed trends of surface freshwater flux. The next sections show a way out.

## 2. From water to weight
Seawater density depends on temperature and salt:
$$d\rho=\rho\,(-\alpha\,dT+\beta\,dS).$$

> [!derivation] Buoyancy flux
> **1.** Heat loss $Q$ (positive out of the ocean) cools: $\rho c_p\,h\,\dot T=-Q$.
> **2.** Net evaporation $E-P$ (m s⁻¹) removes water, not salt: $h\dot S=S(E-P)$.
> **3.** Put both into $d\rho$ and multiply with $g/\rho$. The loss of buoyancy per area and time:
> $$\boxed{B=\frac{g\alpha}{\rho c_p}\,Q+g\beta\,S\,(E-P)}\tag{GC18.2}$$
> $B>0$: the surface becomes heavier; convection. $B<0$: a light lid forms.

**Which term wins?** Their ratio depends on $\alpha$, and $\alpha$ depends strongly on temperature while $\beta$ hardly does:

| Water | $\alpha$ (10⁻⁴ K⁻¹) | 1 g kg⁻¹ of salt equals | 1 m a year equals |
|---|---|---|---|
| 28 °C | 3.2 | 2.3 K | 10 W m⁻² |
| 10 °C | 1.7 | 4.6 K | 20 W m⁻² |
| 2 °C | 0.8 | 10 K | 44 W m⁻² |
| 0 °C | 0.5 | 15 K | 66 W m⁻² |

> [!intuition] Near freezing, temperature is a weak lever
> Cold water hardly contracts when cooled further. A polar ocean cannot sink by getting colder if its surface is even slightly fresher than the water below: 1 g kg⁻¹ of freshness withstands any cooling. This is why the Arctic keeps an ice cover above warm (but salty) Atlantic water, and why sea ice forms at all.

> [!example] Worked example 2 · four seas
> - *Subtropical gyre:* $Q\approx0$, $E-P=1$ m a year: $B=+0.8\times10^{-8}$ m² s⁻³. Salt alone makes it heavier: salty water subducts.
> - *Marginal sea such as the Red Sea:* 50 W m⁻² and 2 m a year: $3.6+1.6$. Both terms push the same way.
> - *Labrador Sea in winter:* 250 W m⁻² loss, 0.3 m a year net rain: $5.4-0.25$. Heat wins, for now. Add ten times the freshwater, as from melting ice, and half is gone.
> - *Bay of Bengal in the monsoon:* 20 W m⁻² gain, 3 m a year of rain: $-1.5-2.3$. The rain is the larger part of the lid.
>
> (Fluxes are illustrative round numbers.)

**Evaporation does both.** One kilogram of evaporated water takes $L_v$ of heat *and* leaves its salt. Ratio of the two effects: $\alpha L_v/(c_p\beta S)$ = 7.8 at 28 °C, 3.9 at 10 °C, 1.2 at 0 °C. So in the tropics evaporation makes water heavy because it *cools*, not because it salts.

**Freezing.** Sea ice keeps only a fraction of the salt. A metre of ice releases about 25 kg of salt per square metre. Mixed through 100 m this is +0.25 g kg⁻¹, in density equal to 2.5 K of cooling at 2 °C, for water that *cannot* be cooled further. This is how the densest water of the world is made on Antarctic shelves (GC23).

## 3. Salt as a rain gauge
The surface salinity feels the *integral* of $E-P$ over months to years: a natural averaging instrument.

> [!derivation] What limits the contrast?
> Two surface boxes of depth $h$ and area $A$: subtropics (net evaporation $e$) and tropics (net rain $e$). They exchange water at the rate $\psi$. Steady state:
> $$\psi\,(S_1-S_2)=S_0\,eA\quad\Rightarrow\quad\Delta S=\frac{S_0\,eA}\psi .\tag{GC18.3}$$
> Contrast grows with the water cycle and falls with the vigour of the circulation. With $eA=0.5$ Sv and $\Delta S=1.5$: $\psi=35\times0.5/1.5=12$ Sv.
> **Consequence.** If the water cycle strengthens by 7 % and the circulation does not change, contrasts grow by 7 %. If mixing changes too, salt alone cannot tell which it was.

> [!derivation] Why the pattern should amplify
> With warming, vapour near the ground increases by about 7 % per kelvin at fixed relative humidity (Clausius–Clapeyron). If winds do not change, transport $\mathbf F$ grows by 7 % per kelvin everywhere, and so does its divergence:
> $$\delta(P-E)\approx0.07\,\delta T\,(P-E).\tag{GC18.4}$$
> No statement about winds, only about the load they carry. Three kelvin: the belt 0–10° N goes from 64 to 77 cm a year.

**What is observed** (AR6, Chapters 8 and 9):
- It is *virtually certain* that contrasts of surface salinity have increased: by 0.14 (0.07 to 0.20) between 1950 and 2019.
- The Atlantic became saltier, the Pacific and the Southern Ocean fresher (*very likely*).
- Human influence has *extremely likely* contributed.
- The pattern amplifies less than (GC18.4) says: evaporation in the subtropics increases, the tropical circulation weakens, and winds shift.
- Warming itself helps the pattern to stand out: a more stratified upper ocean mixes less, so $\psi$ in (GC18.3) is smaller.

> [!pitfall] "Wet gets wetter, dry gets drier"
> Over the *ocean* a reasonable summary. Over *land* it is not: there $P-E$ is positive nearly everywhere in the long-term mean (rivers must be fed), so scaling would make every land wetter. Land warms faster than the sea, relative humidity falls, soils and plants limit evaporation. For land one must ask about season and soil, not multiply a map.

> [!connection] Feedback on the circulation
> Salt carried northwards helps the Atlantic to sink; the sinking brings more salt: the salt-advection feedback of GC24. Rain and river water make barrier layers (GC17) and keep the Bay of Bengal warm (GC27). Heat and salt react differently to the atmosphere: a warm anomaly is damped by the fluxes (GC16), a salt anomaly is not, since rain does not care how salty the sea is. **Salt anomalies live longer.** That asymmetry is behind the ocean's ability to have two states.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: What makes the sea sink?
> Heat loss and net evaporation both make surface water heavier.
>
> **Try:** Take a heat loss of 100 W/m² and a net rain of 2 m a year. At 20 °C the cooling wins easily. Now lower the water temperature to 0 °C: the same rain beats the same cooling and a fresh lid forms.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_buoyancy.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_buoyancy.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Where fresh water rules
Which weighs more, heat or salt? That depends on temperature.

> [!derivation] Contest of the coefficients
> $B=\dfrac{g\alpha}{\rho c_p}Q-g\beta S\,(E-P)$. The haline coefficient $\beta\approx7.7\times10^{-4}$ is nearly constant. The thermal one is not: $\alpha=3\times10^{-4}$ K⁻¹ at 28 °C, $1.7\times10^{-4}$ at 10 °C, only $0.3$–$0.5\times10^{-4}$ near 0 °C. So 1 mm of rain a day outweighs
> $$Q=\frac{c_p\,\beta S}{\alpha}\times\frac{1\ \text{kg m}^{-2}}{86400\ \text{s}}\approx\begin{cases}4\ \text{W m}^{-2}&\text{at 28 °C}\\25\ \text{W m}^{-2}&\text{at 0 °C}\end{cases}$$
> **In cold seas salt decides, in warm ones heat.** Exceptions in the tropics: the rainiest and river-fed areas.

This splits the world ocean in two: *alpha oceans* (warm above cold: subtropics) and *beta oceans* (fresh above salty, even if colder above: Arctic, subpolar Pacific, Southern Ocean near the ice). In the second kind, warm water can hide beneath cold: under Arctic ice there is Atlantic water of 2–3 °C, enough to melt all the ice, separated only by salt.

> [!example] Worked example 3 · a winter of ice
> 1 m of sea ice freezes; it keeps salinity 5 of the original 34. Rejected: $920\times29/1000=27$ kg of salt per m². Mixed over 50 m: $\Delta S=+0.53$, density $+0.43$ kg m⁻³. Cooling would have needed **10 K** for the same (impossible: it freezes at −1.9 °C). This is how the densest water of the world is made: on the Antarctic shelf in polynyas, where wind sweeps away new ice and 10 cm a day can form ([[GC23 The Southern Ocean|GC23]]).
> In summer the ice melts *elsewhere*: ice is a conveyor of fresh water from coast to open sea.

## Going deeper II · Inferring rain from the sea
> [!derivation] The inverse problem
> Salt budget of the mixed layer: $h\,\partial_tS+h\,\mathbf u\cdot\nabla S+w_e\,\Delta S=S(E-P)+\nabla\cdot(hK\nabla S)$. Suppose you know $S$ well (Argo, satellites) and want $E-P$. In the subtropical Atlantic: $E-P=1$ m a year, $S=37$: right side 37 per year × m. With $h=80$ m the salinity would rise by 0.46 a year. It does not: mixing and currents carry it off. The signal of a 7 % stronger water cycle is 0.03 a year; the other terms must be known to 5 %: impossible locally.
> Over *decades and basins* the transport terms cancel partly; therefore the pattern amplification of §3 is a robust measure, a single float is not.

> [!pitfall] Salinity responds to $E-P$ and to stratification
> A warmer, more stratified surface layer is thinner: the same $E-P$ then changes salinity more. A part of the observed amplification (estimates: up to half) comes from this and not from a stronger water cycle. That is the reason why "8 % per K" may not be read straight from the salinity (general knowledge; compare the verify box in §3).

> [!connection] A summary in one sentence
> Heat enters and leaves the ocean through the surface; *salt never does*. What we call a salt flux is a flux of fresh water. All salinity patterns are therefore patterns of water, and salt is the perfect accountant.

## Going deeper III · Three mountains and the salt of the Atlantic
Why is the Atlantic saltier than the Pacific? §3 used salinity as a rain gauge. Here one looks at the *traffic* of vapour, with geography as the traffic police.

**The trades cross Central America; the water does not.** The isthmus is a few hundred kilometres wide, and low. The trade wind brings vapour evaporated from the tropical Atlantic across it and rains it out on the Pacific side. A tongue of fresh water extends from Panama to the west. The land bridge is a *one-way valve*: vapour passes, sea water cannot flow back.

**The Rockies and Andes stop the way back.** In the westerlies vapour from the Pacific meets a high wall at the coast. It falls as rain and snow on the western slopes and runs back into the Pacific. What reaches the Atlantic is dry.

**And from Africa?** The trades of the South Atlantic lose their moisture in the Amazon and Orinoco basins, and the rivers bring it back to the Atlantic. No net loss there.

> [!derivation] How big is the leak?
> **1.** Suppose vapour export across the isthmus is $F$, and the Atlantic must get it back in some way. Return flow: water with salinity below the mean, through the only northern opening, Bering Strait.
> **2.** Tomczak and Godfrey give 1.5 Sv for the strait. (Later measurements gave rather less, near 1 Sv.) Its water has a salinity of about 32, against 34.9 for the Atlantic. Fresh water carried relative to the Atlantic:
> $$F_\text{Bering}=1.5\ \text{Sv}\times\frac{34.9-32}{34.9}=0.12\ \text{Sv}.$$
> They state 0.15 Sv (150,000 m³ s⁻¹).
> **3.** As latent heat this is $0.15\times10^6\times10^3\times2.5\times10^6=0.4$ PW, about a third of the heat the Atlantic carries north. The atmosphere brings it to the Pacific.
> **4.** What is missing must be carried in by the ocean from the south, or the Atlantic becomes saltier until it is. (That is the salt feedback in GC24.)

> [!pitfall] Salt and fresh water can flow the same way
> "Fresh water goes south, so salt goes north" is not a law. Let 1 Sv of water of salinity 32 flow through a strait. It transports salt *and* fresh water in the same direction. In steady state only the **salt** transport through a section around a closed basin must vanish; the volume transport equals evaporation − rain − runoff behind it. Fresh water transports depend on the reference salinity one chooses, salt transports do not. When two papers disagree on "freshwater transport", check the reference first.

## Going deeper IV · Two bays at the same latitude
The Arabian Sea and Bay of Bengal lie side by side, at the same latitude, under the same monsoon. One is among the saltiest open seas (above 36), the other among the freshest (below 33 in the east all year). Why?
- *Arabian Sea*: dry wind from Arabia, evaporation above 1.5 m a year, few rivers.
- *Bay of Bengal*: rain above 2 m a year, and Ganges, Brahmaputra, Irrawaddy. A halocline at 50–100 m keeps river water on top.

> [!example] How quickly does weather make salinity?
> Net evaporation of 1 m a year in a layer of 50 m: $35\times\frac1{50}=0.7$ a year. Yet the difference between the two bays is only 3–4. So water remains in each for about **five years** at most before currents exchange it. Salinity differences measure climate *times residence time*. In the Red Sea and the Persian Gulf, with narrow exits, the same evaporation of 2 m a year gives 40. In the Baltic the opposite: 7.

**The exchange has a season.** In winter the current around India turns: fresh water from the bay flows around Sri Lanka and north along India's west coast, *against the wind*. It is driven by the higher sea level of the light water. It arrives in the south-eastern Arabian Sea, forms a barrier layer there, and in spring this region becomes one of the warmest places of all oceans, just before the monsoon breaks near by (GC27). Rain in Bangladesh in August takes part in deciding the sea temperature off Kerala in April.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Seawater Salinity]], [[Water Mass and T-S Diagram]], [[Brine Rejection]] · **Leads to:** [[GC19 Gas Exchange and the Ocean Carbon Sink]], water masses and overturning (GC22–GC24), warming (GC31) · **Concepts:** [[Atmospheric Moisture Transport]], [[Surface Buoyancy Flux]], [[Salinity Pattern Amplification]].

## Summary
> [!summary] Cheat sheet
> - $\nabla\cdot\mathbf F=E-P$; 0.5 Sv northward at 30° N, 1.3 PW.
> - $B=\frac{g\alpha}{\rho c_p}Q+g\beta S(E-P)$; warm sea: heat; cold sea: salt.
> - One metre a year is worth 10 W m⁻² at 28 °C, 66 at 0 °C.
> - Salinity contrasts have increased by 0.14 since 1950; vapour +7 % per K.

## Practice
1. Use the table of §1 to compute the vapour transport at 10° N in Sv and PW. Compare with the Hadley cell's total energy transport, which goes the other way. How can both be right?
2. Residence time: 2.5 cm of water in the air, 100 cm of rain a year. How long does a molecule stay? How far does it travel at 5 m s⁻¹?
3. A 50 m thick layer at 0 °C is 0.3 g kg⁻¹ fresher than the water below. How warm may the lower water be before the column overturns when the surface is at 0 °C?
4. A melting ice sheet adds 0.1 Sv spread over $10^{13}$ m² of the northern Atlantic at 2 °C. Which heat loss would compensate it?

> [!example]- Solutions
> 1. $-1.5\times10^{-3}\times7645\times2\pi a\cos10°=-4.5\times10^8$ kg s⁻¹: 0.45 Sv and 1.1 PW *equatorward*. The upper branch carries more dry static energy poleward than the lower one brings as latent heat; the small difference is the net transport (GC12).
> 2. 9 days; 4,000 km. Rain is mostly not local.
> 3. $\beta\,\Delta S=7.9\times10^{-4}\times0.3=2.4\times10^{-4}$. From 0 °C upward $\int\alpha\,dT$ with $\alpha\approx(0.5+0.12T)\times10^{-4}$: $0.5T+0.06T^2=2.4$, $T\approx3.4$ °C (3.2 with the full equation of state).
> 4. $0.1\times10^6/10^{13}=10^{-8}$ m s⁻¹ = 0.32 m a year; at 44 W m⁻² per metre: 14 W m⁻². Small as a flux, but it acts every year in the same direction.

### Longer problems
1. Cyclone rain of 300 mm falls into a mixed layer of 40 m, $S=33$. New salinity and density change?
2. The Ganges and Brahmaputra bring 1,000 km³ in four months. How thick is this water on $10^6$ km²? By how much does a 20 m layer freshen?
3. Global rain is 1 m a year, the ocean 3,700 m deep on average. How long until as much water has been evaporated as the ocean contains? By how much would a 7 % stronger cycle change mean salinity?

> [!example]- Solutions to the longer problems
> **1.** $33\times40/40.3=32.75$: −0.25; density −0.19 kg m⁻³, like warming by 0.6 K.
>
> **2.** 1 m. $34\times20/21=32.4$: −1.6.
>
> **3.** About 3,000–3,700 years. *Not at all*: only contrasts change; the mean depends on the amount of water (ice).

### Problems on the book sections
1. A closed bay receives 0.02 Sv of river water. Its exit exchanges with an ocean of salinity 35, outflow at 32. Outflow and inflow?

> [!example]- Solutions
> **1.** Salt: $32\,V_o=35\,V_i$; volume: $V_o=V_i+0.02$. $V_i=0.213$, $V_o=0.233$ Sv. A small river makes an exchange ten times as large.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §1 budget, tables, uncertainties | MIT OCW 12.812, Section 4 (Stone); data there from Peixoto & Oort 1983 and Baumgartner & Reichel 1975 (originals not read) |
| §3 observations and confidence | IPCC AR6 WGI, Ch. 9 §9.2.2.2; Ch. 8 §8.2.2.1 |
| Density | UNESCO equation of state (EOS-80), coded in `scripts/gc_seawater.py` |
| §2, (GC18.3), sea-ice salt (900 kg m⁻³, 28 g kg⁻¹ rejected), Amazon 0.2 Sv | general knowledge and own calculation |
| Figure, numbers | `scripts/fig_gc18.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Vapour traffic across Central America and the western mountains; salinity zones | Segar, ch. 7, pp. 162–164; Tomczak & Godfrey, ch. 18, pp. 318–322 (land bridge, Bering Strait 1.5 Sv, 0.15 Sv); latent-heat equivalent computed here; later Bering estimate is general knowledge |
| Bay of Bengal and Arabian Sea, winter current of western India | Tomczak & Godfrey, ch. 11–12, pp. 186–190, 210–212; residence time estimated here |
