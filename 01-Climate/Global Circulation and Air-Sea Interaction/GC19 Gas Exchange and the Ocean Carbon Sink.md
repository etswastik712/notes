---
title: GC19 Gas Exchange and the Ocean Carbon Sink
aliases: [GC19, Gas exchange chapter, Carbon sink chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC19
part: C
by: [paper, own-notes]
status: draft
prereq: ["[[GC16 Bulk Fluxes of Momentum, Heat and Water]]", "[[CL30 Tutorials III - Three Boxes of Carbon]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC19 · Gas Exchange and the Ocean Carbon Sink

◀ [[GC18 Freshwater, Salinity and Buoyancy]] · [[Global Circulation - Course Map|Course Map]] · [[GC20 Tropical Cyclones]] ▶

> [!key] After this chapter you can
> - write the flux of a gas between air and sea and explain its transfer velocity,
> - show why CO₂ needs a **year** to equilibrate where oxygen needs weeks,
> - explain where the ocean breathes in and out,
> - prove with a small model that the ocean's uptake is limited **not by the surface but by the circulation**.

[[CL29 The Ocean's Ledger VI - Slow Swings and the Ocean's Memory for Carbon|CL29]] and [[CL30 Tutorials III - Three Boxes of Carbon|CL30]] follow the carbon through boxes, with a given exchange. Here we look at the exchange itself, and at the wind and water that drive it.

## 1. The flux
$$\boxed{F=k\,K_0\,(p\mathrm{CO}_2^\text{air}-p\mathrm{CO}_2^\text{sea})}\tag{GC19.1}$$
$K_0$ is the solubility (how much dissolves per unit pressure), $k$ the **transfer velocity** or piston velocity: metres of water per day that exchange their gas with the air.

It has the form of the bulk formulas of GC16, with one difference. Heat and vapour meet their resistance in the *air*; a poorly soluble gas in the *water*, in a film some tens of micrometres thick. Diffusion there is slow, so bubbles, ripples and breaking waves matter much.

> [!derivation] Why the square of the wind, and why the average must be right
> Measurements are summarised by $k=0.25\,\langle U^2\rangle\,(\mathrm{Sc}/660)^{-1/2}$ in cm h⁻¹, where $\mathrm{Sc}=\nu/D$ compares viscosity with diffusivity of the gas (668 for CO₂ at 20 °C, about 2100 at 0 °C).
> Typical wind distributions have $\langle U^2\rangle\approx1.27\langle U\rangle^2$. Whoever inserts the mean wind loses a quarter of the flux.
> At a mean wind of 7 m s⁻¹ and 20 °C: $k=3.7$ m a day.

> [!intuition] Two effects of temperature that cancel
> Cold water dissolves twice as much CO₂ (larger $K_0$) but moves it more slowly (larger Sc). The product $kK_0$ hardly depends on temperature. So where the flux is large is decided by wind and by the pressure difference.

## 2. Why carbon is slow
> [!derivation] Equilibration time of a mixed layer
> **1.** A gas that only dissolves: $h\,\dot c=-k(c-c_\text{eq})$, time $h/k$. For $h=60$ m: **16 days**. This holds for oxygen.
> **2.** CO₂ reacts with water and carbonate. Of 2050 µmol kg⁻¹ dissolved inorganic carbon (DIC) only 14 are CO₂ gas; the rest is bicarbonate and carbonate, which cannot cross the surface.
> **3.** To raise $p\mathrm{CO}_2$ by 1 % one must raise DIC by $1/R$ %, with the [[Revelle Factor]] $R\approx10.7$. So the flux has to fill a reservoir that is larger by
> $$\frac{\partial\,\mathrm{DIC}}{\partial[\mathrm{CO_2}]}=\frac{\mathrm{DIC}}{R\,[\mathrm{CO_2}]}=\frac{2052}{10.7\times13.6}=14 .$$
> **4.**
> $$\boxed{\tau=\frac hk\cdot\frac{\mathrm{DIC}}{R\,[\mathrm{CO_2}]}\approx16\text{ d}\times14=230\text{ d}}\tag{GC19.2}$$

Water stays at the surface for a season or less in many regions, less than this time. So the CO₂ of surface water is *never* in equilibrium with the air, while its oxygen nearly is.

![[fig_gc19_carbon_uptake.png|950]]
*Figure GC19.1. (a) Transfer velocity. (b) Return to equilibrium of a 60 m layer. (c) Uptake of anthropogenic carbon in a model with full carbonate chemistry, a 75 m mixed layer and diffusion below. Script `fig_gc19.py`; the chemistry in `gc_seawater.py` reproduces the published check values of all five constants.*

## 3. Where the ocean breathes
Two natural engines, each larger than the human disturbance, almost cancel in the global sum:

- **Temperature.** At fixed DIC, $p\mathrm{CO}_2$ rises by 4 % per kelvin. Water flowing poleward cools and takes up CO₂: the Gulf Stream and Kuroshio extensions. Water that warms gives it off.
- **Upwelling and life.** Plankton takes carbon at the surface, and the sinking remains dissolve at depth. Where deep water comes up, it brings this carbon along: the equatorial Pacific, the polar Southern Ocean.

According to the Global Carbon Budget 2023: the largest uptake is in middle latitudes and the northern North Atlantic, with low temperature and strong wind; **outgassing** of natural CO₂ is mainly in the tropics.

> [!connection] A paradox of El Niño
> During El Niño less carbon-rich water comes up in the eastern Pacific (GC26): the *ocean* gives off less and the sink is stronger. Nevertheless CO₂ in the air rises *faster* in such years, because the *land* loses much more, by drought and fire. The sign of the total is not the sign of the ocean.

> [!example] Worked example 1 · a gust of numbers
> A pressure difference of 10 µatm at 7 m s⁻¹ mean wind: $F=0.45$ mol m⁻² a year. Over $3.6\times10^{14}$ m²: $1.6\times10^{14}$ mol, 2 GtC. The whole human uptake of the ocean corresponds to a mean difference of only 14 µatm, on top of regional differences of ±100. To measure it one must know the ocean's $p\mathrm{CO}_2$ to better than 1 %.

## 4. The bottleneck is below
In 2013–2022 the ocean took up $2.8\pm0.4$ GtC a year, 26 % of emissions (text and table of the Budget; its summary says 2.9). What sets this number?

> [!derivation] An experiment with a model
> Mixed layer (75 m) exchanging CO₂ by (GC19.1), real chemistry, below it diffusion with $K=1.3\times10^{-4}$ m² s⁻¹ (chosen once, so that today's uptake is right). The air follows 280 → 420 ppm.
>
> | Change | Uptake in 2022 |
> |---|---|
> | reference | 2.79 GtC a year |
> | gas exchange × 2 | 2.88 (**+3 %**) |
> | gas exchange ÷ 2 | 2.62 (−6 %) |
> | deep mixing × 2 | 3.77 (**+35 %**) |
> | deep mixing ÷ 2 | 2.07 (−26 %) |

**Why.** The surface layer follows the air closely: it lags by only 14 µatm of the 140 added. Faster exchange can at best remove these 14. But the layer is thin and soon full. New uptake is possible only as fast as *unsaturated water comes up from below* and full water goes down.

Think of a sponge that is wetted at the top: more water on it does not help; what counts is how quickly it seeps in.

This is also said in the Budget: the transport into the interior is "the controlling factor" of present uptake. It is why the Southern Ocean and the North Atlantic, where water sinks, count for more than their area.

> [!pitfall] Two different questions
> *Where and when* does a molecule cross the surface? Decided by wind and $p\mathrm{CO}_2$ differences (§3). *How much* does the ocean take up over decades? Decided by the circulation (§4). A stormier world would shift the map but hardly the sum.

## 5. What will change?
- **Chemistry.** $R$ increases as carbonate is used up. Today it is 9 in warm and 15 in cold water. Between 280 and 420 ppm, equilibrium DIC rises by 90 µmol kg⁻¹ in warm water but only 62 in cold. The pH falls by 0.15.
- **Warming.** Less soluble gas, more stratification, less exchange with the deep.
- **Winds.** Stronger westerlies over the Southern Ocean bring up more old carbon (GC23): outgassing of natural CO₂, but also more uptake of the anthropogenic kind.
- **Emissions.** As long as emissions grow exponentially, uptake remains a constant *fraction* (about a quarter). If emissions stop growing, the fraction taken up each year must change: the constancy is a property of the growth curve, not of the ocean.

> [!verify] Two methods that drift apart
> The Budget averages ocean models with estimates from $p\mathrm{CO}_2$ measurements. Since 2002 the measured trend has been twice the modelled one (0.48 against 0.24 GtC a year per decade); the difference reached 0.6 GtC a year in 2022. Reasons under discussion: too few winter measurements in the Southern Ocean (two products overestimate its trend by 50 % and 130 % in a test), and model errors in circulation. One more point: the [[Cool Skin]] of GC16. If fluxes are computed with the temperature and salinity of the skin, the estimate changes; one data product does this and is left out of the average.
> A direct count of carbon in the interior for 1994–2007 gives $2.2\pm0.4$, in agreement with the budget for the same years.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: What limits the ocean's appetite for carbon?
> CO₂ in the air rises from 280 to 420 ppm.
>
> **Try:** Double the gas exchange: the uptake in 2022 rises by only 3 %. Put it back and double the deep mixing: it rises by about a third. Then raise the water temperature and watch the Revelle factor fall.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_carbon_sink.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_carbon_sink.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Where does the factor ten come from?
The Revelle factor says: a 10 % rise of CO₂ pressure increases dissolved carbon by only 1 %. Here is why.

> [!derivation] Buffer in three lines
> **1.** Reactions: $\mathrm{CO_2+CO_3^{2-}+H_2O\rightleftharpoons2HCO_3^-}$. Equilibrium:
> $$p\,\propto\,\frac{[\mathrm{HCO_3^-}]^2}{[\mathrm{CO_3^{2-}}]}.\tag{GC19.D1}$$
> **2.** Carbon and charge are conserved. Total carbon $C\approx b+c$, alkalinity $A\approx b+2c$ ($b$ bicarbonate, $c$ carbonate; borate and the 0.5 % of CO₂ gas neglected). Hence $c=A-C$, $b=2C-A$.
> **3.** Add $dC$ at constant $A$: $dc=-dC$, $db=2\,dC$. So
> $$\frac{dp}p=\frac{2\,db}b-\frac{dc}c=\left(\frac4b+\frac1c\right)dC\quad\Rightarrow\quad R=\frac{dp/p}{dC/C}=C\left(\frac4b+\frac1c\right).$$
> **4.** With $C=2000$, $A=2250$ µmol kg⁻¹ (without borate): $b=1750$, $c=250$: $R=4.6+8=12.6$. With borate and gas 10.

> [!intuition] The antacid
> The sea does not dissolve CO₂, it *neutralises* it, using carbonate. The scarce ingredient is carbonate: $1/c$ is the large term. Every tonne taken up consumes some, so the next one is taken up less readily. In cold water carbonate is scarcer still, thus $R$ larger (16 at 0 °C against 9 at 28 °C for the same alkalinity and 420 ppm): paradoxically cold water absorbs much gas, but its share of the *additional* gas is smaller.

**Acidification** is the same process seen from the other side: from 280 to 420 ppm pH falls from 8.17 to 8.03; that is 40 % more hydrogen ions and about a quarter less carbonate, from which corals and plankton build. (Computed with the module `gc_seawater.py`; 18 °C, constant alkalinity.)

## Going deeper II · Three gases, three stories
| Gas | Equilibration, 40 m | Why |
|---|---|---|
| O₂ | 10–15 days | no chemistry |
| CO₂ | 6–9 months | exchange with 200 times as much bicarbonate |
| ¹⁴CO₂ | about 10 years | every carbon atom has to be exchanged |

> [!derivation] Isotopes need longer
> For CO₂ *amount*, equilibrium is reached when $p$ agrees: only $\delta C/C=\delta p/(R\,p)$ needs to be exchanged, a tenth. For the *isotope ratio* all carbon must be replaced. So time is longer by a factor $R\approx10$. Consequence: surface water south of 40° S never reaches the ¹⁴C value of the air: it *appears* 400 to 1000 years old while at the surface. Radiocarbon ages of shells need this "reservoir correction".

> [!example] Worked example 2 · could we do without wind?
> Let wind double the gas velocity everywhere for good. Uptake rises only 3 % (§4). Let mixing with the deep water double: +35 %. If in contrast the *biological pump* stopped, surface water would hold more carbon and CO₂ in the air would rise by 100–200 ppm within centuries (general knowledge): the largest lever is one that so far has changed little and is therefore easily forgotten.

## Going deeper III · Is the sink failing?
> [!derivation] What should be expected
> If emissions grow exponentially (rate $g$), every linear reservoir takes up a *constant* share: uptake/emission = const, for *any* number of reservoirs with fixed properties. Proof: the response of a linear system to $e^{gt}$ is again $e^{gt}$ times a constant. So an airborne fraction near 45 % for sixty years does **not** show that sinks are healthy; it shows that growth was exponential.
> - Emissions rising more slowly → share taken up *rises*, without any change in the ocean.
> - Emissions stop → sink continues for centuries, fading.
> - A falling sink with rising CO₂ (1990s in the Southern Ocean) → a real change: wind, circulation.

> [!pitfall] Sink ≠ flux today
> Net flux = *natural* (rivers and upwelling: outgassing of 0.6–0.7 GtC a year) + *anthropogenic*. The often quoted 2.8 GtC a year is only the second. Maps of measured pressure show the sum: the equatorial Pacific gives off CO₂ and is nevertheless a sink of *anthropogenic* carbon, because it gives off less than before 1750.

## Going deeper IV · A widespread half-truth: "the surface water is always in equilibrium"
One of the introductory textbooks used here says that in the uppermost metres gas exchange is so fast that oxygen *and* carbon dioxide are always at or near saturation. For oxygen this is nearly right. For carbon dioxide it contradicts §2, and it is a good exercise to see who is right.

> [!derivation] Three gases with the same piston velocity
> **1.** Exchange renews the *dissolved gas* in a layer of depth $h$ in the time $h/k$. With $k=20$ cm an hour (5 m a day) and $h=50$ m: 10 days. That holds for oxygen, nitrogen, argon.
> **2.** For CO₂ the gas is 1 % of the total dissolved carbon. If CO₂ is added, nearly all of it turns into bicarbonate, and the *pressure* rises ten times faster than the total amount (Revelle factor $R\approx10$).
> **3.** So the time to equilibrium is $\dfrac hk\times\dfrac{\text{DIC}}{[\text{CO}_2]}\times\dfrac1R\approx10\text{ d}\times\dfrac{200}{10}=200$ days: **over half a year**.
> **4.** Water stays at the surface for a shorter time in most upwelling and convection regions. It leaves *before* reaching equilibrium.

Observations agree: oxygen is within a few per cent of saturation nearly everywhere at the surface, while the partial pressure of CO₂ deviates by 20–30 % over large regions. Without this disequilibrium there would be no map of sources and sinks (§3).

> [!key] Oxygen as a clock
> Water leaves the surface with full oxygen. Below, life uses it up and nothing resupplies it. So the *deficit* (saturation at its temperature minus the measured value) tells how long ago the water saw the air, weighted with how much food fell on it.
> - North Atlantic deep water: rich. Young.
> - Deep North Pacific: depleted. Oldest, about a thousand years.
> - Northern Indian Ocean at 200–1000 m: below 0.2 ml l⁻¹, nearly nothing. Not the oldest water. But the basin is closed in the north, renewal comes only from the south and slowly, and much food sinks. *A deficit is age times consumption.*

The same water has gained as much carbon as it has lost oxygen (about 117 C for 170 O₂): this is the biological pump, seen in a bottle.

| Gas | in the air | at the ocean's surface | in the whole ocean |
|---|---|---|---|
| N₂ | 78 % | 48 % | 11 % |
| O₂ | 21 % | 36 % | 6 % |
| CO₂ (all forms) | 0.04 % | 15 % | **83 %** |

*Shares of the dissolved or free gas by volume, from Segar's book.* In the air CO₂ is a trace, in the sea it is the main gas, because it reacts. The sea holds about 50 times as much as the air.

> [!verify] "The ocean has taken up half of our emissions"
> The same book says so. It was a fair statement for emissions from *fossil fuels only, over the whole industrial period*. Of all emissions, with land use, the ocean's share has been about a quarter each year in recent decades (§1 and *Going deeper III*). Always ask: share of what, over which time?

## Going deeper V · Fertiliser from the desert
In the Southern Ocean, the equatorial Pacific and the subarctic Pacific nitrate remains unused at the surface all year. What is missing is iron: it is hardly soluble in water with oxygen, and arrives mainly with **desert dust**, about 3.5 % of whose mass is iron.

*How big could the effect be on CO₂?* In the ice ages the air was much dustier, CO₂ 90 ppm lower, and the hypothesis that dust did it is attractive. The review by de Leeuw and colleagues quotes model studies in which plausible changes in the supply of soluble iron change atmospheric CO₂ by only some 5 ppm in the present climate. Reasons: only a few per cent of the iron dissolves; iron from below, from sediments and hydrothermal vents, counts too; and what grows in the Southern Ocean is mostly respired before it sinks deep enough. For the ice ages a larger part, perhaps 10–20 ppm, remains possible.

> [!connection] A loop through the whole sub-vault
> Drier continents → more dust → iron in the Southern Ocean → more plankton → less CO₂ → colder → drier. Every link exists, each with a gain below one. The product of many small gains is very small. When somebody shows you a loop drawn with arrows, *ask for the numbers on them*.

## Reading the papers
**Friedlingstein et al. (2023), *Global Carbon Budget 2023*.** An annual audit by more than a hundred authors. For this chapter:
- Ocean sink 2013–2022: 2.9 ± 0.4 GtC a year, 26 % of total emissions; no growth after 2019, which the authors connect with a run of La Niña years.
- **Two methods disagree.** Estimates from measured CO₂ pressure show a growth of the sink in the last decade *2.5 times* as large as in ocean models. The difference comes from all latitudes, most from the Southern Ocean.
- The sum of all terms nevertheless closes nearly perfectly over sixty years; for single years and up to half a decade errors of about 1 GtC a year remain.

*How to read such a paper:* not from front to back. Take the table of the budget, choose one number, and follow it: which method, which data, which uncertainty, which change since last year's edition?

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Revelle Factor]], [[Ocean Carbon Sink and Airborne Fraction]], [[Three-Box Carbon Model]], [[Cool Skin]] · **Leads to:** [[GC20 Tropical Cyclones]]; Southern Ocean (GC23), overturning (GC24), warming (GC31) · **Concepts:** [[Gas Transfer Velocity]], [[Air-Sea CO2 Equilibration Time]] · **Across subjects:** acid–base equilibria, diffusion ([[THX1 Diffusion Random Walks and the Heat Equation]]).

## Summary
> [!summary] Cheat sheet
> - $F=kK_0\Delta p$; $k\approx0.25\langle U^2\rangle$ cm h⁻¹, about 4 m a day.
> - Equilibration: gas 16 days, CO₂ about 230 days (factor 14 from carbonate chemistry).
> - Uptake 2.8 ± 0.4 GtC a year; mean difference 14 µatm.
> - Doubling $k$: +3 %. Doubling deep mixing: +35 %.

## Practice
1. How long does a 200 m deep winter mixed layer at 10 m s⁻¹ mean wind and 2 °C need for CO₂ equilibration? ($k=4.6$ m d⁻¹; DIC 2180, [CO₂] 24.5, $R$ 15.4.)
2. Water at 20 °C and 400 µatm flows north and cools to 5 °C without exchange. Its $p\mathrm{CO}_2$? How much DIC must it take up to be in equilibrium at 400?
3. Why does radiocarbon (¹⁴CO₂) equilibrate even more slowly than CO₂?
4. In the model, let the air stop at 420 ppm. Does uptake stop? How fast does it fall?

> [!example]- Solutions
> 1. $200/4.6=44$ d; factor $2180/(15.4\times24.5)=5.8$: 250 days. Longer than winter: deep water sinks undersaturated.
> 2. $400e^{-0.042\times15}=213$ µatm (210 with the full chemistry). $\Delta\ln p=0.63$, $\Delta$DIC $=2050\times0.63/12\approx110$ µmol kg⁻¹.
> 3. Isotopes must be *exchanged* through the whole DIC pool: factor DIC/[CO₂] = 150 without division by $R$. About ten times longer: many years.
> 4. No: the deep is still unsaturated. For diffusion into a half-space with constant surface value uptake falls as $t^{-1/2}$: by half when the elapsed time since the "start" has quadrupled.

### Longer problems
1. Calculate the Revelle factor from the formula $R=C(4/b+1/c)$ for $A=2300$, $C=2190$ (0 °C). Compare with 16 from the full calculation.
2. Transfer 6 m a day for a slowly reacting gas, solubility such that 1 µatm corresponds to 0.035 mmol m⁻³. Flux for ΔpCO₂ = 8 µatm over the ocean ($3.6\times10^{14}$ m²) per year?
3. By how much does warming of 1 K raise pCO₂ (4 % per K)? Why does it reduce the uptake only a little?

> [!example]- Solutions to the longer problems
> **1.** $c=110$, $b=2080$: $R=2190(0.00192+0.00909)=24$. Neglecting borate and dissolved gas errs strongly where carbonate is scarce: the direction is right, the number is not.
>
> **2.** $6\times0.035\times8=1.68$ mmol m⁻² d⁻¹; × 365 × $3.6\times10^{14}$ × 12 g = 2.6 GtC. The measured sink needs a mean difference of less than 10 µatm.
>
> **3.** +17 µatm at 420: twice the mean difference! But only a tenth as much carbon needs to escape to restore balance ($R=10$): 0.4 % of DIC in the mixed layer, once.

### Problems on the book sections
1. Water with 5 ml l⁻¹ of oxygen at the start loses 0.1 ml l⁻¹ a year. When does it reach 0.2? And if consumption is halved?

> [!example]- Solutions
> **1.** 48 years; 96 years. A minimum of oxygen can lie in water that is only decades old where much food sinks.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Sink size, regions, El Niño, divergence of estimates, interior control | Friedlingstein et al. 2023, *Earth Syst. Sci. Data* 15, §§2.5, 3.6 |
| Box models, Revelle factor | [[CL29 The Ocean's Ledger VI - Slow Swings and the Ocean's Memory for Carbon]], [[CL30 Tutorials III - Three Boxes of Carbon]] |
| Transfer-velocity law, Schmidt numbers, chemistry constants | standard formulas (Wanninkhof; Weiss; Lueker; Dickson), originals not read; code checked against published test values |
| Land response in El Niño; §5 (warming, winds) | general knowledge |
| Model, Figure | `scripts/fig_gc19.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Statement on saturation, gas table, storage, uptake "one half" | Segar, Kish & Mills 2018, *Ocean Studies*, 4th ed., §3.4.5 (PDF pp. 232–236), after Segar, *Introduction to Ocean Sciences*; equilibrium times from §2 of this chapter |
| Oxygen minimum of the northern Indian Ocean | Tomczak & Godfrey, ch. 12, pp. 205–208; ages and C:O₂ ratio are general knowledge |
| Dust and iron | de Leeuw et al. 2014, pp. 202–207; glacial range is general knowledge |

$k=4.6$ m d⁻¹ in Practice 1 is the value of the formula of §1 at 2 °C.
