---
title: GC36 The Circulation in Past Climates
aliases: [GC36, Past circulations chapter, Abrupt climate change chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC36
part: G
by: [paper, own-notes]
status: draft
prereq: ["[[GC12 The Energetics of the ITCZ]]", "[[GC24 The Overturning - Energetics and Stability]]", "[[CL17 Orbital Forcing and Glacial Cycles]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC36 · The Circulation in Past Climates

◀ [[GC35 The Tropical Atlantic]] · [[Global Circulation - Course Map|Course Map]]

> [!key] After this chapter you can
> - use the past as an experiment: name the forcing, the response, and the theory that is tested,
> - explain a green Sahara by the Sun, and why the Sun alone is not enough,
> - explain why the north jumped in temperature during the ice age while the south climbed and sank slowly,
> - derive why trade winds must become *unequal* when the rain belt moves,
> - weigh the evidence for and against "the ocean circulation did it".

Every theory in this sub-vault was made to explain one climate, today's. Nobody can switch off the Atlantic overturning or move the perihelion to see what happens. But both have happened. Mud, ice and stalagmites have kept the minutes.

## 1. How a wind leaves a trace
Nobody can dig up a wind. What is measured is always something else, and an argument links it to the wind.

| Record | What is measured | Read as |
|---|---|---|
| ice in Greenland | ¹⁸O; gases in bubbles | temperature; methane from tropical wetlands |
| mud off Venezuela (Cariaco) | titanium, colour | river water, so rain: position of the rain belt |
| stalagmites in China, India, Brazil | ¹⁸O, dated by uranium | strength of the monsoon |
| mud off Africa | dust, grain size, plankton of cold water | trade wind and upwelling |
| mud in the Atlantic | ²³¹Pa/²³⁰Th; stones from icebergs | speed of deep water; iceberg fleets |

Each arrow in the last column can fail. Grain size also depends on dryness of the source; plankton also on nutrients; ¹⁸O in rain also on its origin. McGee and colleagues discuss for each trade-wind record why it could be misleading. The strength lies in *agreement of records with different weaknesses*.

## 2. The Sun of 6000 years ago
[[CL17 Orbital Forcing and Glacial Cycles|CL17]] derives the orbit. We need one consequence. Today the Earth is closest to the Sun in January. Six thousand years ago it was closest in September, and the axis was tilted a little more. The yearly sum hardly changes, but the seasons do. From the exact formula, 6000 years ago compared with today:

- June solstice at 20–30° N: +3.5 to 4 %, about +17 W m⁻²; at 65° N +6 %.
- December solstice at 20° S to 20° N: −3 to −5 %.

*A gift to northern summers, taken from southern ones.* Now use GC13: a monsoon is driven by the energy received by the land in summer. Northern monsoons should have been stronger and reached farther inland, southern ones weaker. That is found in Africa, India and China on the one side, in South America on the other (IPCC, high confidence).

## 3. Green Sahara
Between about 11,000 and 5,000 years ago the largest desert on Earth had lakes, grass, hippos and people with cattle. Rain was larger by about a factor of ten in places.

**Is 17 W m⁻² enough?** Climate models with the correct orbit bring *some* more rain, but not nearly enough and not far enough north. That has been so in every model generation up to the last (IPCC, high confidence). They reach a green Sahara only if somebody plants it: if vegetation, soil moisture and dust are prescribed. What is missing is a loop.

> [!derivation] Plants that make their own rain
> **1.** A desert is bright. It reflects sunlight, and its clear dry air radiates freely. In spite of the heat, the column above it *loses* energy; the air must sink (Charney's argument).
> **2.** Grass is darker and evaporates. The column gains energy, air rises, more rain, more grass. Less dust acts in the same direction.
> **3.** Let $V$ be the cover, between 0 and 1. Rain is a part due to the Sun plus a part due to plants. Plants need a minimum:
> $$P=P_0+gV,\qquad \tau\dot V=\frac1{1+e^{-(P-P_c)/w}}-V .\tag{GC36.1}$$
> **4.** *Steep* threshold and *strong* loop, $g>4w$: two stable states for the same Sun, a desert and a savanna. In between an unstable one.

With $g=0.55$, $w=0.06$, $P_c=0.75$: when the Sun improves slowly, the change to green comes at $P_0=0.57$; when it declines, green lasts to $0.39$. The forcing glides; the landscape *jumps*. (Figure, middle.)

The records show both: transitions faster than the change in sunlight, *and* a drying that began in the north thousands of years before it reached the south. The second point corrects the simple model. Each place may have its own threshold; a patchwork of different plants and soils tips piece by piece, not as a whole.

> [!pitfall] No recipe for the future
> The green Sahara was made by a stronger *summer Sun in one hemisphere*. CO₂ acts in all seasons and in both. Some models become greener in the Sahel under strong warming, others drier. The IPCC gives low confidence to an abrupt greening.

![[fig_gc36.png|1000]]
*Figure GC36.1. Left: sunshine at the solstices 6000 years ago minus today. Middle: plant cover against rain without plants, for a slow increase and decrease. Right: a model of abrupt changes, north and south. Script `gc_borderlands.py --fig`.*

## 4. Twenty-five jumps
In the last ice age the climate around the North Atlantic was *restless*. Greenland's ice shows 25 sudden warmings between 115,000 and 11,600 years ago. A **Dansgaard–Oeschger event** goes like this (Menviel et al.):

- Greenland warms by 5 to 16 °C *within some decades*.
- Slow cooling over 500 to 2000 years.
- A quick fall back to the cold state (*stadial*).

In six especially long and cold stadials, fleets of icebergs crossed the Atlantic and dropped stones on its floor: **Heinrich events**. The last relapse of this kind was the Younger Dryas, some 12,900 to 11,700 years ago.

What happened elsewhere *at the same time*? The list is the actual puzzle:

- Subtropical Atlantic cold; rivers of Venezuela low; north-east Brazil wet.
- Monsoon in India and China weak.
- Methane down: northern tropical wetlands dry.
- Trades *stronger* in the northern Atlantic, *weaker* in the southern.
- Antarctica: *warmer*, slowly, by 1 to 3 °C.

Such jumps occurred mostly when the ice sheets were of *middle* size, with sea level 45 to 80 m lower than now. In full ice age and in warm periods the system was quiet.

## 5. Following the energy
Can one cause explain the list? Try: *the overturning weakens, the North Atlantic gets less heat.*

**Rain belt.** GC12: a cooled north draws energy across the equator through the atmosphere, and the belt moves south. Venezuela dries, Brazil gets wet. ✓. How far? McGee and colleagues find in two models 1.2° and 1.8° for the zonal mean, and infer from observations changes of not more than 1–2°. Single regions move by 5° or more. Why so little?

> [!derivation] The sea resists the shift
> **1.** When the belt moves south, the northern Hadley cell gets stronger, the southern one weaker.
> **2.** The trades follow, §6. They drive the shallow overturning of the subtropical ocean: warm water to the poles at the surface, cooler water back at 300–400 m.
> **3.** Stronger in the north than in the south: warm surface water crosses the equator *northward*. The ocean itself carries heat into the cooled hemisphere.
> **4.** In model experiments this makes up for 30 to 40 % of the heat that the weakened overturning no longer delivers. Less remains for the atmosphere, and the belt moves less.

Without this effect (a motionless slab ocean) models give far larger shifts. *Wind and rain belt are tied to a brake which works through water.*

**Monsoons.** The cold north makes its land cooler and the trades that blow into Africa and Asia colder and drier: weak monsoon ✓, methane down ✓.

## 6. Why must the trades become unequal?
Trades could also just shift with the belt. But the records show strengthening in the north and weakening in the south. McGee et al. give the reason: angular momentum.

> [!derivation] Rings of air, pushed south
> **1.** A ring of air near the surface at latitude $\varphi$, with small wind, has $M\approx\Omega a^2\cos^2\varphi$.
> **2.** The belt and both cells move south by $\delta$. The northern ring at 10° N goes to 8.5° N, *away* from the axis. If it keeps $M$, it gets the wind
> $$\Delta u=\frac{\Omega a\,(\cos^2\varphi-\cos^2\varphi')}{\cos\varphi'} .\tag{GC36.2}$$
> **3.** For 1.5° this is −4 m s⁻¹, *easterly*: trades stronger. The southern ring goes from 10° S to 11.5° S, toward the axis: +4.5 m s⁻¹, westerly: trades weaker.
> **4.** Friction does not allow the full value; the sign remains. And friction turns the changed wind across the isobars: in the north more flow to the belt. So the *cell* gets stronger in the cold hemisphere.

That is the whole of GC03 in a new role: the winter cell is the strong one. A cooled hemisphere has, in a sense, *more winter*.

> [!example] The coast as a wind gauge
> Stronger northern trades drive water offshore from Mauritania and Venezuela: cold upwelling, more plankton, more dust in Heinrich stadials. Off Namibia the opposite: less cold-water plankton, finer dust. The two sides of the equator answer with opposite signs, as (GC36.2) demands. A general cooling of the Earth would have given the *same* sign on both. *This is how one distinguishes a shift from a strengthening.*

## 7. Why the south climbs and the north jumps
In the ice cores, Greenland's curve looks like a row of saw teeth; Antarctica's like a row of hills. And the hills rise as long as Greenland is cold.

> [!derivation] The thermal seesaw
> **1.** The Atlantic carries heat from south to north, even across the equator. When it stops, the north lacks heat and the south keeps it.
> **2.** The north has only a thin surface sea to cool: it follows at once. The south has a huge store, the Southern Ocean. With the northern signal $N$ (+1 strong, −1 weak):
> $$\boxed{\tau\,\frac{dS}{dt}=-N(t)-S}\tag{GC36.3}$$
> **3.** After a jump of $N$ the south does not jump. It *starts to move* with rate $\mp1/\tau$ and approaches its new value in the time $\tau$ of about a thousand years.
> **4.** Consequence: the *slope* in the south mirrors the *state* in the north. Long stadial, large warming in Antarctica; short stadial, small one.

This simple equation (due to Stocker and Johnsen, whose paper I have not read) explains why Heinrich stadials, the longest ones, come with 2–3 °C in Antarctica and the shorter ones with about 1 °C. Menviel et al. warn: models with a stopped overturning warm Antarctica by only about 0.5 °C. Something else must help, perhaps stronger westerlies and deep mixing in the Southern Ocean. That mixing would also release CO₂; it did rise, by up to 20 ppm, in Heinrich stadials.

## 8. What makes the jumps?
**The classic answer.** Fresh water from melting ice covers the northern Atlantic, deep water stops forming (GC24's fold). Later the salt returns and the overturning starts again.

**The objection.** Seager and Battisti (2007) test this answer point by point, and theirs is one of the most instructive texts on this list:

1. *Too weak.* When the overturning is stopped in models, Greenland cools by 3 °C or less. The ice says 9 °C and more.
2. *Too much water needed.* One model needed 20 Sv for five years. Floods from ice-dammed lakes brought fractions of 1 Sv.
3. *Wrong direction.* The most sudden events were the *warmings*. Models could stop the overturning quickly but let it return only over centuries.
4. *Wrong season.* Beetles in English peat show winters colder by 20–30 °C, summers only by 4–6 °C. Such winters need sea ice down to southern Britain. In summer it had to melt *and* the water had to warm by 10 °C: 50 m in four months takes 150–200 W m⁻², more than twice today's value.
5. *Too local.* Asia's monsoon changed as much as between ice age and today. Models gave a modest change.

> [!example] Check of point 4
> $1025\times3990\times50\times10/(120\times86{,}400)=197$ W m⁻². The authors write 150. Four months are 10.4 million seconds; 150 W m⁻² fits a warming of 7.6 K, not quite 10. The argument is not affected: both values lie far above the present 60–75.

Their own proposal: the *atmosphere* has two regimes. Today the Atlantic jet runs from south-west to north-east and brings mild air to Norway. Over the Pacific it runs straight east. If the Atlantic jet switched to the Pacific style, less heat and less salt water would go north, ice would advance, the overturning would weaken *as a consequence*. The switch might come from the tropics. They call the idea as "sketchy" as the one it is to replace. That is a fair description of the state of knowledge: *no Earth system model has yet reproduced all the observed features* (Menviel et al., 2020).

**The amplifier everyone agrees on is sea ice.** GC34: ice cuts off the sea in winter, when the difference is greatest. A small push that moves the ice edge changes *winter* by tens of degrees and summer hardly. Points 1 and 4 are thus both answers to the same question.

## 9. A clock with two hands
Why again and again, without any external beat? Every cold phase must prepare its own end.

> [!derivation] Relaxation oscillation
> **1.** *Fast hand:* the overturning $q$ has two states for the same conditions (salt feedback, GC24): $\tau_f\dot q=q-q^3-S+F$, $\tau_f\approx60$ years.
> **2.** *Slow hand:* a store $S$ which grows as long as the overturning is strong and shrinks as long as it is weak: $\tau_s\dot S=0.9\,\mathrm{sign}(q)-S$, $\tau_s\approx1500$ years. Candidates: ice sheets that melt when the north is warm and add fresh water; salt that collects in the subtropics when the rain belt lies south; heat that gathers below the sea ice.
> **3.** With $q$ strong, $S$ rises until the strong state ends at the fold, $S-F=2/(3\sqrt3)=0.38$. Fall. Now $S$ sinks until the weak state ends at $-0.38$. Jump up.

Result with $F=0.12$: warm phases of 2200 years, cold ones of 1650, sudden changes, a slow decline during each warm phase before the drop. Exactly the tooth shape of Greenland. Coupled to (GC36.3) it gives Antarctica's hills (Figure, right).

And now the best part. Vary $F$, the general conditions. For $|F|\le0.5$ the clock runs. For larger $|F|$ it stops, in the strong state on one side, in the weak on the other. **An oscillation that exists only for middle conditions**: just like the ice age, which was restless only with ice sheets of middle size. Weijer and colleagues describe the same with CO₂ in place of $F$: in a narrow window of about 210–230 ppm both states of the overturning are possible, and since a weak overturning lets CO₂ rise, the system could drive itself across the window and back.

> [!pitfall] What a toy proves
> It proves that no periodic external push is *needed*. It does not prove that this is what happened. Three very different slow stores give the same curve. To choose among them one needs records that show which moved *first*, and at present the dating is not accurate enough by some decades.

## Going deeper I · A cold and steep world
At the Last Glacial Maximum, 21,000 years ago, ice 3 km high lay on Canada. What does theory expect for the circulation?

- **Steeper contrast, stronger thermal wind** (GC02) and more available energy (GC05). But storms need more than contrast: cold air holds less moisture, and stability over the ice is large.
- **A mountain range of ice.** Stationary waves change (GC08). Northerlies on the eastern flank bring cold air to the Labrador Sea.
- **A weaker water cycle**, 2–3 % less per degree of cooling (GC31), hence the dry and dusty glacial world.
- **Atlantic rivers.** Storms and "atmospheric rivers" reached western North America farther south (IPCC): Nevada had lakes where there is salt today.
- **Overturning** shallower, bottom water from the south reaching further north; about its strength the evidence disagrees (Weijer et al.).

## Going deeper II · Warm worlds that are too even
At the other end: in the Eocene, 50 million years ago, crocodiles lived near the Arctic Circle and continental interiors were free of frost in winter. The tropics were warmer than now by much less than the poles. The equator-to-pole contrast was perhaps half of today's.

> [!derivation] Why this is a scandal for the theory
> **1.** Transport by storms behaves like diffusion with a strength that grows with the contrast: $F\propto(\Delta T)^{n}$, $n\approx2$ to 4 (GC06).
> **2.** Half the contrast gives a quarter of the dry transport or less. But poles without frost need *more* heat, not less.
> **3.** Moisture helps: at constant relative humidity vapour contrast grows with temperature (GC31, GC34). It softens the contradiction but does not remove it with today's numbers.
> **4.** What is left: the *local* radiation at the pole must be different. Without ice, with much more CO₂, thick winter cloud. Transport is not the key; the lid is.

Seager and Battisti call these equable climates an "enormous challenge" to understanding of the general circulation. If a chapter in this vault could be wrong, one should look for the error here.

## Going deeper III · Almost intransitive, once more
GC25 met Lorenz's idea of a system which has one climate in the very long run, but stays so long in one regime that a finite record suggests two. Seager and Battisti note that he wrote it in 1968, *before* the Greenland cores, and that these curves look as if drawn to illustrate it: histograms of ¹⁸O with two peaks in Greenland, a single one in Antarctica.

*What does this mean for today?* In 150 years of thermometers there is no jump of this kind. Neither El Niño indices nor the Atlantic jet show two peaks. One may conclude that the present climate is far from such a border. Or that 150 years is a short time in a system that stayed 1500 years in one state. Both sentences are correct.

## Reading the papers
**Seager and Battisti (2007).** A model of scientific criticism: they first strengthen the theory they attack by adding the best evidence for it (protactinium shows that the overturning *did* weaken), and only then say what it does not explain. Section 0.6 on seasons rests on beetles; do not skip it.

**McGee et al. (2018).** Learn how a hypothesis is made testable. "The belt moved" can be saved from any single contradictory record. "Trades got stronger here *and* weaker there" can fail.

**Menviel et al. (2020)** for the current state, **Weijer et al. (2019), section 4** for the connection with stability theory.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Jumps in the north, hills in the south
> A fast ocean circulation with two states and a slow store that undermines each of them.
>
> **Try:** Defaults: saw teeth in the north, hills in the south; the south rises as long as the north is cold. Move the background to 0.6: the clock stops in the warm state, at −0.6 in the cold one. Oscillation exists only between. Set the slow time to 400 years and the seesaw to 3000: the south hardly notices anything.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_abrupt.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_abrupt.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter
> [!abstract] Links
> **Builds on:** [[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]], [[GC12 The Energetics of the ITCZ]], [[GC24 The Overturning - Energetics and Stability]], [[GC34 Sea Ice and the Air Above It]], [[GC35 The Tropical Atlantic]], [[CL17 Orbital Forcing and Glacial Cycles]] · **Concepts:** [[Dansgaard-Oeschger Events]], [[Heinrich Stadial]], [[Thermal Bipolar Seesaw]], [[Green Sahara]], [[Relaxation Oscillation]], [[Climate Proxy]], [[Almost Intransitive System]]

## Summary
- The past offers experiments with the orbit, with ice sheets and with the overturning. Evidence is indirect; it is strong where independent records agree.
- 6000 years ago northern summers received about 4–6 % more sunlight: strong northern monsoons. The green Sahara also needed plants, water and less dust as amplifiers.
- Abrupt glacial changes: decades up, centuries down in the north; slow hills in the south, (GC36.3).
- The rain belt moved south by only 1–2° in the zonal mean, since ocean and wind resist. Trades became stronger in the cooled hemisphere and weaker in the other, (GC36.2).
- The overturning took part. Whether it was the cause is open; sea ice is the undisputed amplifier.
- Oscillations without external rhythm are possible if a fast two-state part drives a slow store, only under intermediate conditions.

## Practice
1. In which month was the Earth closest to the Sun about 11,000 years ago, and what did this mean for the Indian monsoon?
2. From (GC36.3) with $\tau=1100$ years: fraction of the final southern warming after a stadial of 500 and of 1800 years?
3. Estimate the shift of the rain belt when the Atlantic delivers 0.6 PW less across the equator, the ocean's shallow cells replace 35 %, radiation a third of the rest, and the belt moves 3° per PW.
4. Dust off West Africa was coarser in Heinrich stadials. Name two readings.
5. Why does a *longer* cold phase in Greenland go with a *warmer* Antarctica, although both are on the same planet?

> [!example]- Solutions
> 1. Half a precession cycle before today: June–July. Strongest northern summer Sun, strong monsoon.
> 2. $1-e^{-500/1100}=0.37$; $1-e^{-1800/1100}=0.81$ (starting from the old equilibrium).
> 3. $0.6\times0.65\times0.67=0.26$ PW: 0.8°.
> 4. Stronger wind; or a drier, nearer source. The colder water at the same site supports the wind.
> 5. The south integrates: it keeps warming for as long as the heat is not carried north.

### Longer problems
1. Show that (GC36.1) has two stable states only if $g>4w$.
2. Find the period of the oscillator of §9 for $F=0$ from the times on the slow branches, with $\tau_f\to0$.
3. The Younger Dryas in Britain: winter −25 °C, summer −5 °C relative to today. What is the change of the yearly mean and of the yearly range? What would an isotope record of a site where it snows only in summer show?

> [!example]- Solutions to the longer problems
> **1.** Steady: $V=\sigma\big((P_0+gV-P_c)/w\big)$ with the logistic function $\sigma$. Three solutions need a slope of the right side larger than 1 somewhere. The maximum of $\sigma'$ is $\tfrac14$: $g/(4w)>1$. Here $0.55/0.24=2.3$.
>
> **2.** Strong phase: $S$ from $-0.385$ to $+0.385$ with target 0.9: $t=\tau_s\ln\frac{0.9+0.385}{0.9-0.385}=0.914\,\tau_s=1370$ years. The full period is twice that, 2740 years. The integration gives 3790: near the fold $q$ hesitates, a delay of about 500 years at each jump. "Slow near a fold" is the same critical slowing down that is used as a warning signal in GC24.
>
> **3.** Mean about −15 °C, range +20 °C. The summer-snow site would show only the −5 °C. Seasonality can deceive any thermometer that works for a part of the year.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Abrupt changes: extent, seasons, critique, jet regimes, equable climates | Seager & Battisti 2007, chapter in *The Global Circulation of the Atmosphere* (authors' version of 2005), manuscript pp. v–xxxiii |
| D–O and Heinrich events, magnitudes, seesaw warning, oscillator | Menviel et al. 2020, *Nat. Rev. Earth Environ.* 1, 677 (accepted manuscript), pp. 1–8 |
| Trades, angular momentum, 1.2° and 1.8°, 30–40 % | McGee et al. 2018, *Quat. Sci. Rev.* 180, 214 (accepted manuscript), pp. 2–16 and 31–36 |
| States of the overturning, 210–230 ppm | Weijer et al. 2019, *JGR Oceans*, §4.1, pp. 5356–5357 |
| Rain belt in Holocene and ice age, Cariaco | Schneider, Bischoff & Haug 2014, *Nature* 513, pp. 50–51 |
| Green Sahara, monsoons of the past, atmospheric rivers | IPCC AR6 WGI ch. 8, report pp. 1096–1098, 1104 and 1150–1151 |
| Insolation, plant model, ring winds, seesaw, oscillator | own, `scripts/gc_borderlands.py`; orbital elements for 6000 years ago are the standard modelling values, from memory |
| Charney's argument, hippos and herders, LGM ice height, crocodile latitude, contrast in the Eocene | general knowledge (crocodiles also in Seager & Battisti) |
| Stocker & Johnsen 2003, Lorenz 1968, Atkinson et al. 1987 | known only through the texts above or from general knowledge, **not read** |
