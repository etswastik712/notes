---
title: GC12 The Energetics of the ITCZ
aliases: [GC12, ITCZ energetics chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC12
part: B
by: [paper, own-notes]
status: draft
prereq: ["[[GC01 Energy In, Energy Moved, Energy Out]]", "[[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC12 · The Energetics of the ITCZ

◀ [[GC11 The Gill Response and the Walker Circulation]] · [[Global Circulation - Course Map|Course Map]] · [[GC13 Monsoons as Circulation Regimes]] ▶

> [!key] After this chapter you can
> - explain why the great rain belt lies **north** of the equator although the Sun, on average, does not,
> - derive its latitude from an energy budget (the **energy flux equator**),
> - show how ice, soot or a change of ocean currents *in high latitudes* moves tropical rain,
> - say what the theory cannot do, including a factor-of-four discrepancy that is worth knowing about.

The [[Intertropical Convergence Zone]] carries about a third of global precipitation (32 % by the estimate cited in Byrne et al. 2018). A shift by a few degrees decides between pasture and desert in the Sahel. The older question was: *where is the sea warmest?* The newer one is: *where does the atmosphere need to send its energy?*

## 1. The rain belt sits where the energy flux turns round
Start from the energy budget of a column (GC01). Averaged around a latitude circle and over the year,
$$\frac{\partial F}{\partial y}=S-L-O,\tag{GC12.1}$$
where $F$ (W m⁻¹) is the northward flux of [[Moist Static Energy]] in the atmosphere, $S$ the absorbed sunlight, $L$ the outgoing longwave radiation, and $O$ the uptake by the ocean.

> [!intuition] A watershed
> The upper branches of the Hadley cells carry energy *away* from the rising air on both sides. So the rain belt is a **watershed of energy**: north of it energy flows north, south of it south. On a watershed the flux is zero. Look for the zero of $F$ and you find the rain.

That holds because the [[Gross Moist Stability|gross moist stability]] is positive: the poleward upper branch exports more energy than the lower branch brings back (GC01). The latitude where $F=0$ with $\partial_yF>0$ is the **energy flux equator** (EFE).

> [!derivation] Where is the zero?
> **1.** Expand around the equator, $y=a\delta$ with $\delta$ in radians:
> $$F(\delta)=F_0+a\,\delta\,(S-L-O)_0+\tfrac12a^2\delta^2\,\partial_y(S-L-O)_0+\dots$$
> **2.** The net input is nearly symmetric about the equator, so its first derivative there is small: drop the quadratic term.
> **3.** Set $F=0$:
> $$\boxed{\delta\simeq-\frac{F_0}{a\,(S-L-O)_0}}\tag{GC12.2}$$

Two quantities decide:
- **Numerator** $F_0$: how much energy the atmosphere must carry across the equator. If the north has a surplus, $F_0<0$ (southward), and the rain goes north: *toward the hemisphere that has too much*.
- **Denominator**: how much energy enters the atmosphere at the equator. If a lot enters, a small shift is enough to produce the required flux.

> [!example] Worked example 1 · today
> Schneider et al. (2014) give $F_0=-0.3\pm0.2$ PW, and $S_0-L_0-O_0=323-251-54=18\pm3$ W m⁻². Divide $F_0$ by the length of the equator, $4.0\times10^7$ m: $-7.5\times10^6$ W m⁻¹. Then $\delta=7.5\times10^6/(6.37\times10^6\times18)=0.065$ rad $=3.7°$ N. They quote 4° N ± 3°. The rain maximum lies near 6° N, the centroid of the rain at 1.7° N.
> Notice the denominator: 18 is a small difference of large numbers. If $O_0$ falls by 6 W m⁻² (as when the eastern Pacific stops taking up heat), $\delta$ shrinks by a quarter.

![[fig_gc12_itcz.png|900]]
*Figure GC12.1. (a) Flux near the equator for three cross-equatorial fluxes; dots: energy flux equator. (b) If the net input at the equator is negative, two divergent zeros (filled) appear with a convergent one (open) between them: two rain belts. (c) A diffusive model atmosphere: the north beyond 40° is heated by 10 W m⁻², the south cooled as much. How much of this must cross the equator depends on how much each hemisphere can radiate away itself. Script `fig_gc12.py`.*

## 2. Why north?
Not because of the Sun: over the year both hemispheres receive the same. Not directly because of the land. The answer of the energy budget is the **ocean**.

- The overturning circulation of the Atlantic carries about 0.5 PW *northward* across the equator (GC24). It sinks in the north and returns at the south, because the open Drake Passage lets the Southern Ocean behave differently (GC23).
- The north is therefore warmer than the south, by 1.2–1.5 K.
- The atmosphere brings part of the energy back: $F_0<0$.
- By (GC12.2) the rain belt is north.

> [!connection] A chain across the whole planet
> A narrow gap between South America and Antarctica → overturning that sinks in the *north* Atlantic → northward ocean heat transport → warmer north → southward atmospheric energy flux → rain at 6° N. If the Atlantic overturning fails, the chain runs back.

## 3. Heating far away moves tropical rain
> [!derivation] How much crosses the equator?
> Let the atmosphere be diffusive and let every latitude radiate back an amount $B$ per degree of warming (figure, c). Heat the northern cap and cool the southern cap by the same amount $Q$.
> - If $B=0$, nothing can escape to space: **all** of $Q$ must cross the equator (0.91 PW here).
> - If $B>0$, part of it leaves on the way: with diffusivity 0.6 W m⁻² K⁻¹, 47 % crosses for $B=1$ and 28 % for $B=2$ W m⁻² K⁻¹.
> - With stronger mixing more of it survives the trip.
> With the denominator of today, each PW is worth 12.5° in (GC12.2). A 10 W m⁻² contrast thus gives shifts of 3–5°.

This is the result that surprised people when it was found in models: put ice on the northern *extratropics*, and the *tropical* rain moves south. No warm tropical water has to be specified. The tropics cannot refuse, because their cells are the only carriers of energy across the equator.

> [!pitfall] The feedbacks decide, not only the forcing
> Whether half or a fifth of a forcing reaches the equator depends on clouds, on sea ice and on the ocean. The ocean damps the shift too: when the rain belt moves off the equator, the winds that drive the shallow ocean overturning move with it, and this overturning *also* carries energy to the colder hemisphere. One estimate quoted in Byrne et al. is a threefold damping.

## 4. What the past says
- **Mid-20th century.** Northern extratropics cooled by 0.6 K relative to the southern (1950s–70s), partly from sulphate aerosol. The Sahel dried disastrously.
- **8000 years ago.** Perihelion fell in northern summer, contrast in summer sunshine between the northern and southern extratropics 9 % stronger than today. Rain reached further north, lakes stood in the Sahara; the humid period ended about 5000 years ago.
- **Last Ice Age.** Whenever the North Atlantic cooled abruptly, runoff off Venezuela fell and the Indian monsoon weakened, while the southern tropics became wetter.
- **El Niño** is the instructive exception. The north warms slightly more, yet the belt moves *south*, toward the equator. The reason is in the denominator: the ocean stops taking up heat at the equator, $(S-L-O)_0$ more than doubles in boreal winter, and $\delta$ shrinks.

## 5. Width, strength, and one belt or two
**Two belts.** If the net input at the equator becomes negative (cold tongue, strong upwelling) then $F$ falls through zero there, and by the cubic term rises again on both sides: two energy flux equators (panel b). Many climate models show a false second belt in the southeastern Pacific ("double ITCZ"), partly because they absorb too much sunlight over the Southern Ocean, where they have too few clouds.

**A warmer world** (32 CMIP5 models, end of the century, high emissions; Byrne et al.):

| Property | Median change per K | Agreement |
|---|---|---|
| Location | +0.03° | none (17 north, 15 south) |
| Width | −0.5 % | 22 of 32 narrower |
| Strength of ascent | −0.7 % | 24 of 32 weaker |

In the core, however, ascent *increases* and at its margins it decreases: the "deep-tropics squeeze". Models that narrow the belt more weaken it less.

> [!verify] Two checks that do not come out
> **(i) The slope.** (GC12.2) with 18 W m⁻² gives 12.5° of latitude per PW. Diagnosed from observations and models the ITCZ moves by about **3° per PW** (Byrne et al., citing Donohoe). These are not the same latitude: the first is the energy flux equator, the second the rain centroid. Over the seasons the two separate, because gross moist stability is not constant and eddies carry part of the flux. So use (GC12.2) for the *mean position and direction* of a shift, and do not trust it for its size.
> **(ii) Observed narrowing.** 1979–2017 the belt narrowed by about 20 %/K in the Atlantic and 29 %/K in the Pacific; models give 3 %/K narrowing in the Atlantic and a *widening* in the Pacific with the same method. Internal variability, or a deficiency of models: open.

> [!pitfall] A diagnosis is not a mechanism
> (GC12.1) is always true. It tells you where the belt must be *if you know the fluxes*, but the fluxes depend on the belt (clouds, evaporation). The energy flux equator also moves smoothly through the year, while over India the rain *jumps*. For that the angular momentum budget is needed: next chapter.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Move the rain belt with an energy budget
> The rain belt sits where the atmosphere's northward energy flux changes sign.
>
> **Try:** Defaults are today's values: the belt is a little above 3° N. Set the cross-equatorial flux to +0.2 PW (a cooled north): it jumps to the Southern Hemisphere. Reset, then lower the ocean uptake by 15 W/m² as in El Niño: the belt moves toward the equator although the flux is unchanged. Raise the uptake to 90 W/m²: two rain belts appear.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_itcz.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_itcz.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: A slower machine that carries more
> Choose the warming, the growth of vapour and of rain, and see what overturning, residence time and the pattern of evaporation minus rain must do.
>
> **Try:** At +3 K the mass overturned falls by 14 %. Set rain growth to 7 % per K: almost no slowing, but the air could not radiate the heat away. Now shift the rain belt by 2° north and look at 8°S to 5°N: the change by circulation is larger there than the thermodynamic one.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_warming.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_warming.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Who pays, air or sea?
In §3 an extra 1 PW of heating in the north had to be balanced by transport to the south. The *atmosphere* then shifts its rain belt. But the ocean can carry the heat instead.

> [!derivation] The wind ties both together
> **1.** Hadley cell and shallow ocean cells are driven by the same trades. Stress $\tau$ at latitude $\varphi$ gives mass transport $\tau/f$ in the *air* near the ground (towards the equator) and equally large, opposite in direction, $\tau/f$ in the *sea* (Ekman, poleward). Same number of kilograms per second.
> **2.** Heat carried = mass transport × energy difference between the two branches:
> $$\frac{F_\text{sea}}{F_\text{air}}=\frac{c_{p,w}\,\delta T_w}{\Delta h}.\tag{GC12.D1}$$
> **3.** Water at the surface and in the returning thermocline differs by about 10 K: $4\times10^4$ J kg⁻¹. Air at the ground and at 12 km differs in moist static energy ("gross moist stability") by about $10^4$ J kg⁻¹.
> **4.** Near the equator the sea therefore carries *more* heat than the air, by the same wind.

Consequence: when the cell across the equator strengthens to compensate for a warm north, the sea helps strongly, and the rain belt needs to shift less. Models with a motionless "slab" ocean exaggerate the shift by a factor of two or more (general knowledge of the literature; not checked here).

> [!example] Worked example 2 · sulphur over the north
> Aerosols of the 1970s reduced sunlight over the northern hemisphere by, say, 2 W m⁻² more than over the southern. $2\times2.55\times10^{14}$ m² = 0.5 PW of difference. Half has to cross the equator: 0.25 PW. A third is regained by radiation to space, the ocean takes half of the rest: about 0.08 PW for the air. With about 3° per PW: **0.25° southward**. Annual rain in the Sahel falls off by roughly 100 mm per degree of latitude; a quarter of a degree is 25 mm out of 500: 5 %. Observed drying was larger: soil, vegetation and sea patterns amplified it.

## Going deeper II · Why is the formula so successful, and where does it fail?
> [!derivation] Expansion near the equator
> The energy flux $F(\varphi)$ is zero at $\varphi_0$ (energy flux equator). Its slope is the net energy input, $\partial F/a\,\partial\varphi=\text{NEI}$. First order: $\varphi_0=-F_0/(a\,\text{NEI}_0)$. In numbers: NEI of 20 W m⁻² means $2\pi a^2\,\text{NEI}\times\pi/180=0.09$ PW per degree on the whole circle.
> - If NEI at the equator is *small*, small $F_0$ means a large shift. In the eastern Pacific with its cold tongue NEI is large (the sea takes up 100 W m⁻²): the belt sits firmly.
> - If NEI becomes *negative*, $F$ has three zeros: two rain belts with a dry equator. In spring in the eastern Pacific, that is indeed seen.

> [!pitfall] The rain does not know the formula
> The energy budget holds always, but the connection "zero of the flux = maximum of rain" assumes that energy is carried by *one deep overturning*. During the monsoon, eddies and stationary waves carry a part; in the Atlantic the rain belt can be several degrees from the energy equator. Use the formula for *shifts* on the scale of an entire hemisphere, not for the rain in one country.

> [!connection] Testing it with the past
> Four kinds of evidence point the same way: sediments off Venezuela (rain belt south when Greenland was cold), stalagmites in China and India (weak monsoon at the same times) and Brazil (wet), and the Sahara, green 6000 years ago when summer sunshine in the north was stronger. Each is local; together they show the whole belt moving.

## Going deeper III · A rain belt drinks from the equatorial side
The energy argument says where the belt sits. It does not say where its air comes from. For a belt off the equator the answer is lopsided, and the reason is rotation.

> [!derivation] Inflow to a line of heating at latitude $y_0$
> **1.** Zonally symmetric, steady, one vertical mode, friction and cooling at rate $r$ (as in GC11):
> $$-\beta y\,v=-ru,\qquad \beta y\,u=-\phi_y-rv,\qquad r\phi+c^2v_y=-Q.$$
> **2.** Outside the belt $Q=0$. Eliminate $u$ and $\phi$:
> $$c^2\,v_{yy}=\big(r^2+\beta^2y^2\big)\,v .$$
> **3.** *Read it as a wall:* inflow decays away from the belt at a rate that grows with $\beta y=f$. Rotation resists motion across latitudes. On the poleward side $f$ is large and the inflow dies out quickly; on the equatorial side $f$ falls to zero and air comes from far away, even from beyond the equator.
> **4.** Across the belt $v$ jumps by an amount fixed by the total heating. The pressure, and with it $v_y$, is the same on both sides. This fixes how the inflow is divided.

> [!example] The numbers
> With $c=50$ m s⁻¹, $L_{eq}=1480$ km = 13°. Solving step 2 numerically (weak friction):
> | Belt at | share from the equatorial side |
> |---|---|
> | 0° | 50 % |
> | 3° | 57 % |
> | 7° | 64 % |
> | 10° | 67 % |
>
> Two thirds of the air for a belt at 10°N comes from the south. **The cell on the far side, across the equator, is the strong one**: the winter cell of GC03, obtained here from linear theory without conserving angular momentum.

R. K. Smith's lectures show the same with Gill's analytic solution for a line of heating: ascent only in the heated strip, and most air drawn from the equatorial side.

> [!connection] What this does to the sea
> The cross-equatorial wind turns to the west south of the equator and to the east north of it. Where it is strong it cools the ocean south of the belt by evaporation and by upwelling. So the southern side stays colder, and the belt stays north: the feedback of §2 begins with this lopsided inflow.

## Going deeper IV · The rain belt as seen from a ship
Theory speaks of *the* ITCZ. Tomczak and Godfrey's description of the Pacific reminds us what is really there.
- The northern belt lies near 5°N on the annual mean, narrow, nearly straight, from the Philippines to Panama.
- The **South Pacific Convergence Zone** does *not* follow a latitude. It leaves New Guinea and runs south-east to about 30°S, 120°W. The energy argument in its zonal form cannot say anything about it, because it is not zonal.
- The **doldrums** of sailors' tales are not a region of permanent calm. Calms occur at most about 30 % of the time even at their centre. The mean wind is small since the direction varies.
- In the Atlantic and Pacific the belt never settles south of the equator, or only for a few weeks in March and April in the east. Then the sea is warmest and the trades weakest: the one moment when both hemispheres have an equal chance. Models with too warm a south-east Pacific choose the wrong side in these weeks. That is the double-ITCZ error of §5.

> [!pitfall] Zonal means of non-zonal things
> A zonal mean of 6°N may be the average of a belt at 8° in the Pacific, 5° in the Atlantic and a monsoon at 20° over India. A change of 1° in the mean can mean that *one* of them moved by 3° and the others not at all. Always ask for the map.

## Reading the papers
**Schneider, Bischoff and Haug (2014).** The central figure shows the atmospheric energy flux against latitude, a curve which crosses zero a little north of the equator. Everything follows from two numbers: its value at the equator, about −0.3 PW (southward), and its slope there. The flux is known to ±0.2 PW according to the estimate drawn, *and the authors add that the true uncertainty is poorly known*. So the most important number of the theory has an error almost as large as itself. The reason why the rain belt is in the north: the Atlantic carries heat northward across the equator. Migration in the past (Little Ice Age, cold phases of the last ice age) follows as a response to a cooler north. Exceptions like El Niño fit when the *second* number changes: more energy into the equatorial atmosphere pulls the belt to the equator.

**Byrne et al. (2018).** The question "does the rain belt shift?" has, for the coming century, the answer: no robust change. The authors therefore move the interest elsewhere: **width** and **strength**. Satellites: narrowing and stronger rain in the centre in both Atlantic and Pacific. Models: narrowing and *weaker mean ascent*. In models, changes in width and strength are strongly anticorrelated: those which narrow more weaken less. Theory for the position is mature, for width and strength in its beginnings. A good example of how a field finds that it has been studying the wrong quantity.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Moist Static Energy]], [[Gross Moist Stability]], [[Bjerknes Compensation]] · **Leads to:** [[GC13 Monsoons as Circulation Regimes]], overturning (GC24), ENSO (GC26) · **Concepts:** [[Energy Flux Equator]], [[Double ITCZ]] · **Course notes:** [[Intertropical Convergence Zone]], [[CL14 Observed Winds - Jets, Trades and the ITCZ]].

## Summary
> [!summary] Cheat sheet
> - Rain belt = watershed of atmospheric energy; $\delta\simeq-F_0/[a(S-L-O)_0]$ = 4° N today.
> - It moves toward the hemisphere that gains energy, wherever the gain occurs.
> - North because the ocean carries 0.5 PW north.
> - El Niño: denominator, not numerator.
> - Future: no robust shift; narrower, and weaker on average.

## Practice
1. The Atlantic overturning stops and the ocean's cross-equatorial transport drops by 0.5 PW. Suppose the atmosphere takes over half of that. Where is the energy flux equator?
2. Why does a *symmetric* cooling of both polar regions not move the belt?
3. Derive the condition for two rain belts from the cubic expansion with $F_0=0$.
4. Volcanic aerosol in the stratosphere of the northern hemisphere: predict Sahel rainfall.
5. Why does CO₂, which is well mixed, still give a small tendency for a northward shift, and why may it be cancelled?

> [!example]- Solutions
> 1. The atmosphere would now carry $-0.3+0.25=-0.05$ PW: $\delta=0.6°$ N. The belt moves to the equator, about 3° south of today.
> 2. $F_0$ is unchanged by symmetry; both cells export more.
> 3. $F=a\delta N+\tfrac16a^3\delta^3N''$. Zeros: $\delta=0$ and $\delta^2=-6N/(a^2N'')$. With $N''>0$ (input grows away from the cold equator) real solutions need $N<0$; there $\partial F/\partial\delta<0$ at $\delta=0$ (convergent) and $>0$ at the other two.
> 4. The north loses energy, $F_0$ turns northward, the belt goes south: drought.
> 5. Land warms more than sea and the north has more land; the ocean takes up heat in the Southern Ocean and the overturning weakens, which cools the north. Net: 0.03° per K.

### Longer problems
1. $F_0=-0.3$ PW, slope 0.09 PW per degree. Where is the energy flux equator? What if NEI doubles during El Niño?
2. The Atlantic overturning weakens and carries 0.3 PW less across the equator. The air compensates 60 %. Shift?
3. Why does increasing CO₂, a nearly symmetric forcing, not shift the belt?

> [!example]- Solutions to the longer problems
> **1.** 3.3° N; with 0.18 PW per degree 1.7° N. The belt moves *towards* the equator, no matter from which side.
>
> **2.** 0.18 PW; with 0.09 PW per degree: 2° south. In models a complete stop shifts the belt by a few degrees at most.
>
> **3.** Only the difference of the hemispheres counts. More warming in the north (land, ice) pushes north, weaker overturning pushes south, aerosol removal north, clouds unclear: sums near zero with large spread.

### Problems on the book sections
1. Why is the share from the equatorial side exactly one half at $y_0=0$, and does it approach 1 far from the equator?

> [!example]- Solutions
> **1.** Symmetry. Far away $f$ hardly changes over the decay scale $c/f$: both sides equal again, one half. The share has a maximum near one $L_{eq}$ (67 %).

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–4 | Schneider, Bischoff & Haug 2014, *Nature* 513, 45–53 (pp. 45–50) |
| (GC12.2), rain centroid and maximum, seasonality, cubic term | Geen et al. 2020, *Rev. Geophys.* (accepted manuscript), §2.2 |
| §5, 3°/PW, ocean damping | Byrne et al. 2018, *Curr. Clim. Change Rep.* 4, 355–370 |
| Southern Ocean cloud bias as a cause of double ITCZ | Schneider et al. 2014 cite it; original not read |
| numbers, Figure, comparison 12.5 vs 3° per PW | `scripts/fig_gc12.py`; my own check |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Share of inflow | equations of GC11 solved numerically here; the qualitative result in R. K. Smith 2003, §6.1, pp. 95–98 (after Gill 1980) |
| Observed belts, calms | Tomczak & Godfrey, *Regional Oceanography*, ch. 8, pp. 107–110; remarks on March–April and on models are general knowledge |
