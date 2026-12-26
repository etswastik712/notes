---
title: GC14 The Madden-Julian Oscillation
aliases: [GC14, MJO chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC14
part: B
by: [paper, report, web, own-notes]
status: draft
prereq: ["[[GC10 Equatorial Waves]]", "[[GC11 The Gill Response and the Walker Circulation]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC14 · The Madden–Julian Oscillation

◀ [[GC13 Monsoons as Circulation Regimes]] · [[Global Circulation - Course Map|Course Map]] · [[GC15 The Surface Layer - Log Law and Monin-Obukhov Theory]] ▶

> [!key] After this chapter you can
> - describe the largest weather system of the tropics and recognise it on a map,
> - explain why it **cannot** be one of the waves of GC10,
> - derive a slow eastward mode from a single idea, that **rain follows moisture and the wind moves moisture**,
> - compare four theories fairly, and say what remains unexplained,
> - name its effects on monsoons, cyclones, El Niño and mid-latitude weather.

In 1971 Roland Madden and Paul Julian, found an oscillation of 40–50 days in the winds and pressure of the tropical Pacific, where nobody expected one. (The paper is not in the library.) It turned out to be a cluster of thunderstorms the size of a continent, moving slowly from the Indian Ocean into the Pacific. After fifty years there is still no agreed theory.

## 1. What it looks like
| Property | Value |
|---|---|
| Period | 30–90 days (IPCC: 20–90) |
| Zonal scale | wavenumbers 1–3; rain area about 4500 × 1500 km |
| Speed | 5 m s⁻¹ eastward over the warm pool |
| Where | Indian Ocean to the date line; then the wind signal goes on faster, without rain |
| When | strongest in boreal winter; in summer it also moves *north* over Asia |
| Regularity | poor: 0–3 events in a winter, 30–160 days apart |

**Structure.** Around the rain the wind looks like the Gill response (GC11): easterlies ahead (east), westerlies behind, cyclone pair on the western flank; all reversed aloft. Ahead of the rain the lower troposphere is moist, behind it dry.

**Eight phases.** An index built from outgoing longwave radiation and the winds at 850 and 200 hPa (RMM) places the event on a clock: phases 2–3 Indian Ocean, 4–5 Maritime Continent, 6–7 western Pacific, 8–1 western hemisphere and Africa.

## 2. Why it is not an equatorial wave
> [!example] Worked example 1 · too slow by far
> A Kelvin wave has the right direction and structure, but at zonal number 1 and 15 m s⁻¹ its period is $4.0\times10^7/15=31$ days, and it is non-dispersive: at number 2 it would be 15 days, at number 3, 10 days. The oscillation has *all* of these scales at 30–90 days. To slow a Kelvin wave to 5 m s⁻¹ would need $c=5$ m s⁻¹, and the trapping width $\sqrt{c/\beta}$ would shrink to 470 km: too narrow.

In (GC10.5) nothing else is slow *and* eastward: the slow waves are the Rossby waves, which go west. So the memory that makes the period long must be in something missing from those equations. The candidate is **water vapour**.

> [!intuition] What carries the memory?
> In a dry atmosphere, disturb the temperature and gravity waves even it out in a day. Disturb the *moisture* and it stays: there is no "moisture wave" that evens it out. It is carried by wind and removed by rain. In the tropics temperature forgets and moisture remembers.

## 3. A moisture mode in five lines
> [!derivation] Slow, eastward, large
> **1. Rain follows moisture.** Rain rises steeply with column humidity: $P'=q'/\tau_c$, with $\tau_c\approx12$ h.
> **2. Wind follows rain, at once.** By the [[Weak Temperature Gradient]] the heating is balanced by ascent, and the horizontal wind is the Gill response. For wavelength $2\pi/k$ and weak damping, integrate the response over $x$: the zonal wind on the equator is a quarter wavelength out of phase with the rain and larger for longer waves, $u'\propto\dfrac{i}{k}P'$: easterly to the east, westerly to the west.
> **3. Wind moves moisture.** Easterlies to the east moisten: they bring more vapour from the equator's flanks, weaken the mixing by eddies with dry air, and converge near the ground. Collect it as $-A\,u'$, with $A>0$.
> **4. Vertical motion and rain.** Per unit of rain, ascent imports less moisture than falls out: a loss $-M P'$. But high cloud traps longwave radiation, which adds ascent, which adds moisture: a gain $rP'$, giving $M_\text{eff}=M(1+r)-r$.
> **5.** With $P'\propto e^{i(kx-\omega t)}$:
> $$\boxed{\omega_r=\frac{A}{\tau_c\,k},\qquad\omega_i=-\frac{M_\text{eff}(k)}{\tau_c}}\tag{GC14.1}$$

Three results fall out:
- **Eastward**, because moistening is ahead of the rain. The rain does not travel; it is *rebuilt* on its moist side and dies on its dry side.
- **Slow**, and slower for shorter waves: phase speed $A/(\tau_ck^2)$. With the values used by Adames and Kim ($A=2.5\times10^{-8}$ m⁻¹) zonal number 2 moves at 5.9 m s⁻¹ with a period of 39 days.
- **Large**, if cloud radiation prefers large scales. The veil of high cloud is much wider than the rain, so its effect fades for short waves: $r=r_0e^{-L_rk}$. Long waves grow, short ones decay.

> [!pitfall] A strange consequence
> $\omega\propto1/k$ means a group velocity $-A/(\tau_ck^2)$: **westward**, opposite to the crests. Individual rain areas go east while the envelope of events should go west. That is a sharp prediction. The review calls unambiguous observational evidence of it "still a challenge".

![[fig_gc14_mjo.png|900]]
*Figure GC14.1. (a) The oscillation (red) lies far below the Kelvin curve ($c=15$ m s⁻¹). (b) Speed of the moisture mode from (GC14.1), with the full damped Gill wind for two damping lengths. (c) Longitude–time diagram of the same model driven by random noise; red: 5 m s⁻¹. Eastward power at 30–90 days and zonal numbers 1–3 is 17 times the westward power. Script `fig_gc14.py`; $M=0.1$, $r_0=0.2$ as in the review, $L_r=1250$ km chosen by me so that growth ends at zonal number 3.*

> [!example] Worked example 2 · with damping
> With a damping length of 13 000 km: number 1 has a period of 41 days (11 m s⁻¹), number 2 53 days (4.4 m s⁻¹), number 3 69 days (2.3 m s⁻¹). The *period* hardly depends on scale compared with a wave, for which it falls as $1/k$: this is just what is observed. The growth is weak (e-folding in 25 days for number 1), so events need to be triggered, and stay irregular.

## 4. Four theories
Zhang et al. (2020) let the authors of four theories explain themselves side by side.

| Theory | What *is* the MJO? | Why eastward? |
|---|---|---|
| Moisture mode | a self-amplifying anomaly of vapour | wind moistens ahead |
| Skeleton | an envelope: moisture and storm activity chase each other like prey and predator | neutral waves go both ways; only the eastward one looks like the MJO |
| Gravity wave | a crowd of short-lived storms linked by gravity waves | eastward gravity waves are a little faster than westward ones ($\beta$) |
| Trio interaction | coupled Kelvin–Rossby wave + moisture + boundary layer | friction makes air converge near the ground ahead of the rain |

They contradict each other in substance. Is moisture essential (three) or not (gravity wave)? Is cloud radiation essential (moisture mode) or absent (skeleton, gravity wave)? Are storms smaller than the MJO just statistics, or the thing itself? Is rain *in phase* with moisture or a quarter cycle behind?

> [!connection] A predator and a prey
> The skeleton theory's equation $\partial_ta=\Gamma q\,a$ (storm activity $a$ grows where moisture $q$ is above normal, and consumes it) is half of the Lotka–Volterra system. Its small oscillations have $\omega\approx\sqrt{\Gamma R(1-\bar Q)}$, nearly independent of wavelength, like predators and prey that oscillate without travelling. See [[Lotka-Volterra Predator-Prey Model]].

> [!verify] How would one decide?
> By predictions that differ: the group velocity (westward / zero / almost zero); whether switching off cloud–radiation feedback in a model kills the oscillation; whether models with better boundary-layer convergence have better oscillations. None of the four includes the ocean, a mean wind that varies with longitude, or the islands of the Maritime Continent, where many events die.

## 5. The ocean under it
The rain cluster shades the sea; behind it, westerlies mix and cool it. Ahead there is sunshine and light wind, the sea warms, in a thin layer, by some tenths of a degree. Warm water ahead, cool behind: that too favours eastward motion. The review judges the oceanic feedback "subtle in observations, although its effects are evident in numerical simulation and prediction". So it modulates and is not the cause.

The effect on the ocean is not subtle. Bursts of westerly wind in the western Pacific drive [[Equatorial Kelvin Wave|Kelvin waves]] in the thermocline which reach South America two months later. In May 1982 one such event contributed to the rapid growth of a very large El Niño. The oscillation is often active 6–12 months before an El Niño and nearly absent at its peak. It does not cause El Niño, but acts as the random kick to a system that is ready (GC25, GC26).

## 6. Far-reaching effects
- **Monsoon:** active and break spells; the summer form moves north over India and is one reason for forecasts of breaks weeks ahead.
- **Tropical cyclones:** clusters form in the moist phase as it passes each basin; when the western Pacific is active, the Atlantic is quiet.
- **Middle latitudes:** the moving heat source sends out Rossby waves (GC29); days later the North Atlantic Oscillation and the rains of the North American west coast respond.
- **Stratosphere:** the QBO modulates the number and strength of events in return.
- **Forecasting:** it is the main source of predictability between the weather (two weeks) and the season.

Most global models still make it too weak or let it stand still. They tend to rain too easily: if clouds do not mix with their dry surroundings, rain does not wait for moisture, and the memory is lost. Making convection more sensitive to humidity improves the oscillation, and often spoils the mean climate.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: A slow wave made of moisture
> Rain follows moisture, wind follows rain, and wind moves moisture: these three rules make rain areas that creep eastward around the world in weeks.
>
> **Try:** Look at the slope of the bands and compare with the red 5 m/s line. Set the moistening to zero: the rain areas stay where they are. Set the cloud radiation feedback to zero: large areas no longer survive longer than small ones and everything dies quickly.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_mjo.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_mjo.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Deriving the moisture mode with care
§3 uses five lines. Let us take each assumption separately, since it is there that theories differ.

> [!derivation] Budget of column moisture
> **1.** Weak temperature gradient: convective heating $LP$ is balanced by ascent; the column temperature does not change. So ascent is *diagnosed* from rain and radiation: $\omega\propto LP-R$.
> **2.** Moisture $W$ (kg m⁻²): $\partial_tW=-\text{(advection)}-\text{(export by ascent)}+E-P$. Ascent *imports* moisture at low levels. For each unit of rain it brings back $\mu$ units ($\mu\approx0.9$–1.1).
> **3.** Rain follows moisture: $P=W'/\tau_c$, $\tau_c$ hours to a day.
> **4.** Clouds reduce infrared loss: per unit rain an additional $\rho$ units of heating ($\rho\approx0.1$–0.2), which cause more ascent.
> $$\partial_tW'=\big[\mu(1+\rho)-1\big]P'-\mathbf u'\cdot\nabla\bar W+E'.\tag{GC14.D1}$$
> **5.** The bracket is a small difference of large numbers. With $\mu=0.95$, $\rho=0.15$: $+0.09$. Rain *feeds itself*. With $\rho=0$ (no cloud effect): $-0.05$, it decays. Whether a model has an MJO depends on such hundredths.

> [!example] Worked example 3 · growth time
> Bracket 0.09, $\tau_c=0.5$ day: rate 0.18 per day; growth by $e$ in 5–6 days. The dry advection and the entrainment of dry air act against it. If $\mu$ were 10 % smaller there would be no MJO; conversely, if 10 % larger, permanent self-gathered cloud clusters. The real tropics seem to stay near the border.

**Motion east.** What is needed is that moisture grows *east* of the rain and shrinks west of it. Candidates in (GC14.D1): $u'\partial_x\bar W$ (background moisture falls eastward from the warm pool: easterlies in front bring moist air), $v'\partial_y\bar W$ (equatorward wind behind, in the Rossby gyres, brings dry air from the subtropics), $E'$ (sign depends on mean wind: with westerly mean wind, evaporation is strongest *behind* the rain and would hinder movement). Moisture budgets from reanalysis favour the meridional advection.

## Going deeper II · The wall in Indonesia
About half of the events weaken or die over the Maritime Continent.
1. **Islands take the sunshine:** land heats quickly, has its own afternoon rain, and steals moisture from the sea around.
2. **Mountains** of Sumatra, Borneo, New Guinea block the low flow.
3. **Less evaporation:** half the area is land, and the shallow seas are sheltered.
4. **Which survive?** Those whose rain *before* arrival falls more on the sea than on the land; in years with a warm western Pacific they come through more often.

Models exaggerate the barrier: a main cause for poor forecasts of week 3 and 4.

## Going deeper III · Following an event in the index
The index (RMM) consists of two numbers per day: how closely clouds and winds along the equator resemble two fixed patterns. Together they form an angle (where is the rain?) and an amplitude (how strong?).

> [!example] Worked example 4 · reading the clock
> 8 phases for 360°. Amplitude above 1: event. An angle rising by 8° a day takes 45 days for one circle. In phase 2–3 rain is over the Indian Ocean: active monsoon spell to be expected two weeks later in India (summer) and twin cyclones in the Indian Ocean (May, November). Phase 6–7: western Pacific; westerly wind bursts, possible trigger for El Niño ([[GC26 ENSO Dynamics|GC26]]). About 10 days after phase 3, the chance of a positive NAO in winter rises; after phase 6–7, that of a negative one (general knowledge).

> [!pitfall] The index is a projection
> Any strong Kelvin wave or cyclone moves the point as well. Whoever counts only days with amplitude above 1 also counts noise. A real event moves *anticlockwise* for at least 3–4 weeks.

## Going deeper IV · How theories died: a short history of slow waves
A phenomenon that has resisted since 1971 teaches more about method than a solved one. Randall's review of the older theories lists what each of them *predicted*, and what killed it.

| Idea | Prediction | Verdict of the data |
|---|---|---|
| Kelvin wave with convection feeding it (wave–CISK) | eastward at 15–30 m s⁻¹ | twice too fast or more; and the smallest scales should grow fastest |
| Wind-driven evaporation (WISHE) | evaporation largest *east* of the rain, mean wind easterly | evaporation largest *west*; mean wind in the Indian Ocean is westerly |
| Wave that circles the Earth and starts the next event | next event begins when the wave returns | wave fades after about half the globe |
| Heating low in the atmosphere slows the wave | heating peak near 700 hPa | observed peak is higher |
| Discharge and recharge of moisture | slow moistening before the rain | seen in soundings; survives, as part of the moisture mode |

> [!derivation] Why does wave–CISK choose the wrong scale?
> **1.** Suppose heating is proportional to low-level convergence, $Q=-\epsilon c^2\,\partial_xu$ with $\epsilon<1$. It takes away part of the cooling by ascent.
> **2.** The Kelvin wave then sees a reduced stability: $c'^2=(1-\epsilon)c^2$. Slower, still *without preference for any wavelength*.
> **3.** If $\epsilon>1$, $c'^2<0$: the wave grows, at the rate $k\,|c'|$. The shortest waves grow fastest. The theory predicts thunderstorms rather than something of 10,000 km.
> **4.** *What has to be changed?* Convection must not react instantly to convergence. If it reacts to **moisture**, which needs days to build up, high frequencies are filtered out. That leads to the five lines of §3.

> [!pitfall] WISHE: right equation, wrong ocean
> The theory is beautiful: easterly mean wind, an extra easterly ahead of the rain adds to it, more evaporation, more energy ahead, so the whole thing moves east. It would work on a planet with mean easterlies in the warm-pool region. Ours has weak westerlies there. A test one could have made with a wind chart. *Always check the mean state a theory needs.*

**Clouds within clouds.** Satellite images show large areas of cloud of some 2000–4000 km moving east at 5–10 m s⁻¹. Look closer: they consist of smaller clusters that live one or two days and move **west**. New clusters are born on the east side of the old ones. So the envelope goes east while everything in it goes west, like a wave of people standing up in a stadium. No cloud ever travels with the oscillation. A model with a grid box of 100 km sees neither, and must produce the envelope through its parameterisation. This is a reason why it is hard for models.

**The sea's share, weighed again.** In a slab of 20 m, a flux anomaly of 30 W m⁻² with a 45-day period changes the temperature by $\dfrac{30}{\rho c_pH\,\omega}=0.23$ K, with a lag of a quarter period: the sea is warmest about 11 days after the sunshine was strongest, that is when the next rain arrives. The phase is exactly right, the size modest. Several models with a slab ocean had a stronger oscillation than with fixed temperatures. Whether 0.2 K matters depends on how finely balanced the moisture mode is, and that is where models differ.

## Reading the papers
**Zhang, Adames, Khouider, Wang and Yang (2020), *Four theories of the MJO*.** The authors are the originators of the four theories; they compare their children in one article, by the same criteria. First they define what may be called a **theory** rather than a hypothesis: based on first principles, with quantitative and testable assumptions, able to *predict* the scale and eastward propagation.
| Theory | Distinguishing assumption | A consequence |
|---|---|---|
| skeleton | activity of small cloud systems is itself a variable | neutral, neither grows nor decays; selection must come from additions |
| moisture mode | the *only* prognostic equation is that for moisture; cloud radiation essential | energy (group velocity) goes *west* although the rain goes east |
| gravity wave | an envelope of many small waves; asymmetry between east and west through β | scale from the number of convective events |
| trio | boundary layer, moisture and waves together | structure decides the speed |

The second column shows how to decide between them: each has a consequence that the others lack. Whoever measures the group velocity of the MJO or switches off cloud radiation in a model tests one of them. The abstract admits that thinking about the MJO is "diverse" and needs to advance. Fifty years after its discovery, that is a sober statement.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Equatorial Kelvin Wave]], [[Matsuno-Gill Response]], [[Weak Temperature Gradient]], [[Gross Moist Stability]] · **Leads to:** ENSO (GC26), teleconnections (GC29) · **Concepts:** [[Madden-Julian Oscillation]], [[Moisture Mode]] · **Across subjects:** predator–prey oscillations, noise-driven systems.

## Summary
> [!summary] Cheat sheet
> - 30–90 days, 5 m s⁻¹ east, wavenumbers 1–3, over the warm pool.
> - No dry wave is slow *and* eastward; moisture carries the memory.
> - Moisture mode: $\omega=A/(\tau_ck)$; crests east, envelope west.
> - Four theories, no verdict.
> - Links weather and climate: monsoon breaks, cyclones, El Niño triggers.

## Practice
1. From (GC14.1) find the wavenumber at which the undamped speed is 5 m s⁻¹.
2. What happens to the speed if in a warmer world $\tau_c$ is unchanged but moisture gradients ($A$) rise by 7 % per K?
3. For what $r$ does a long wave become unstable if $M=0.1$?
4. An MJO event passes 80° E today. When does its rain reach 160° E? When does the thermocline signal of its westerlies there reach South America (12 000 km)?
5. Why would models in which rain responds to instability but not to humidity have no moisture mode?

> [!example]- Solutions
> 1. $k^2=A/(5\tau_c)=2.5\times10^{-8}/(5\times43200)$, $k=3.4\times10^{-7}$ m⁻¹, $ka=2.2$.
> 2. $\omega$ and speed rise by 7 % per K at a given scale.
> 3. $M(1+r)-r<0\Rightarrow r>M/(1-M)=0.11$.
> 4. 80° = 8900 km at 5 m s⁻¹: 21 days. Then 12 000 km at 2.7 m s⁻¹: 51 days, in total about ten weeks.
> 5. Then $P'$ does not depend on $q'$; moistening ahead of the rain has no effect, and the only memory is that of the waves.

### Longer problems
1. MJO speed 5 m s⁻¹, period 45 days. Wavelength and wavenumber?
2. Heat flux from sea to air is 25 W m⁻² larger in and behind the rain. How much does a layer of 20 m cool in 15 days, together with −60 W m⁻² of sunshine?
3. Bracket in (GC14.D1) with $\mu=0.92$: which cloud feedback $\rho$ is needed for neutrality? What does this say about models?

> [!example]- Solutions to the longer problems
> **1.** $5\times45\times86400=19{,}400$ km: wavenumber 2.
>
> **2.** $85\times1.3\times10^6/(8.2\times10^7)=1.3$ K; observed 0.5–1.
>
> **3.** $1/0.92-1=0.087$. A model whose clouds trap 9 % of the condensation heat is neutral, one with 5 % has no MJO. Differences of this size are common among models.

### Problems on the book sections
1. Slab of 20 m, flux anomaly 30 W m⁻². Compare the temperature amplitude for periods of 45 days and 5 days.

> [!example]- Solutions
> **1.** 0.23 K and 0.025 K: amplitude ∝ period. The sea hears only slow disturbances.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–4, ocean judgement, models | Zhang, Adames, Khouider, Wang & Yang 2020, *Rev. Geophys.* 58, e2019RG000685 (§§1–5 read; §§6–8 in part: essences, summaries, comparison) |
| Index, season, scales | IPCC AR6 WGI Annex IV, §AIV.2.8 |
| Phases, cyclones, El Niño 1982, west coast | Wikipedia, *Madden–Julian oscillation* (version of 10 Dec 2026) |
| (GC14.1) with the damped Gill wind, simulation | derived and computed: `scripts/fig_gc14.py` |
| First sentence of §5 (warming ahead, cooling behind), dilution argument at the end of §6 | general knowledge, consistent with the review |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Older theories and the evidence against them, cloud clusters, coupling experiments | Randall 2004, §8.9, pp. 300–305 (Chang, Lau & Peng, Emanuel, Neelin, Hsu, Hartmann & Gross, Nakazawa, Flatau, Wang & Xie not read); scale-selection argument and 0.23 K computed here |
