---
title: GC29 Teleconnections
aliases: [GC29, Teleconnections chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC29
part: E
by: [report, own-notes]
status: draft
prereq: ["[[GC08 Stationary Waves, Storm Tracks and Annular Modes]]", "[[GC26 ENSO Dynamics]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/report, src/own-notes, status/draft]
---
# GC29 · Teleconnections

◀ [[GC28 Decadal Variability - NAO, PDO, AMV]] · [[Global Circulation - Course Map|Course Map]] · [[GC30 Mesoscale Air-Sea Interaction]] ▶

> [!key] After this chapter you can
> - follow a disturbance from the date line to Canada: path, speed, sign,
> - name the three routes: tropical waves, Rossby wave trains, stratosphere,
> - say how many events are needed before a teleconnection may be believed,
> - sort the debate on whether a warm Arctic makes cold winters.

## 1. What carries the message?
A teleconnection is a statistical relation between distant places. It is physics only when a carrier is known. Air does not travel from Peru to Alberta; **waves** do.

1. **Along the equator:** Kelvin and Rossby waves of the Gill response (GC10, GC11). Within a week or two the *whole* tropical upper air is warmer after an El Niño: gravity waves level out temperature where $f$ is small. Consequence: far from the Pacific, convection is suppressed because the air above has become warm (Atlantic, India).
2. **Into middle latitudes:** stationary Rossby waves (this chapter).
3. **Via the stratosphere:** weaker or stronger polar vortex, weeks later NAO (GC09).
4. **Through the sea:** Kelvin waves along the American coast, Indonesian Throughflow; months to years.

## 2. From heating to a wave train
> [!derivation] A source where nothing rains
> **1.** El Niño's rain at the date line heats the air; at 12 km it flows apart, poleward too.
> **2.** The outflow enters the subtropics, where absolute vorticity has strong gradients. Divergent wind across that gradient, plus stretching, creates vorticity: the *Rossby wave source*. It lies at 20–30°, **not** at the heating. That is why even a heating exactly on the equator, in easterlies where no stationary Rossby wave can live, reaches the middle latitudes.
> **3.** There the wind is westerly; stationary waves with total wavenumber
> $$K_s=\left(\frac{\beta_*}{\bar u}\right)^{1/2}\tag{GC29.1}$$
> (GC08) propagate. With my winter wind $K_s=7.2,\ 6.9,\ 4.3,\ 3.2$ at 20, 30, 40, 50° N.

> [!derivation] The path is a light ray
> $K_s$ acts as an index of refraction. A wave with zonal wavenumber $k$ has $l^2=K_s^2-k^2$; group velocity points along $(k,l)$ with speed $2\bar u\,k/K_s$.
> - $k<K_s$: runs poleward, bending towards larger $K_s$.
> - Where $K_s=k$: turns back. $k=4$ at 41° N, $k=3$ at 43°, $k=2$ at 71°.
> - Runs into the tropics and is absorbed near $\bar u=0$.
>
> Long waves reach high latitudes, short ones stay in the subtropics. All rays follow approximately great circles. Time from the source to 50° N: **3–5 days** ($k=1,2$); the full pattern stands within two weeks.

![[fig_gc29_teleconnections.png|980]]
*Figure GC29.1. (a) Steady linear response on a sphere with winter-like zonal wind, 12 days friction, vorticity source at 20° N, 170° W (star). (b) Events needed for an 80 % chance of finding a signal at the 95 % level; the red dots are illustrative values. Script `fig_gc29.py`.*

The model knows nothing about mountains, storms or land, and yet: High at 20° N, **deep low at 35° N** (the deepened Aleutian Low), high over western Canada, low over the south-eastern USA. These are the four centres of the Pacific–North American pattern (PNA).

**Weather follows:** mild air flows to Alaska and western Canada; the jet over the Pacific extends to California; storms take the southern route: rain in the southern USA. In the southern hemisphere an analogous train (PSA) reaches the Antarctic Peninsula.

> [!pitfall] What linear rays leave out
> 1. If I move the source by 40° in longitude, the pattern moves along with it. In reality the PNA remains almost in place, whether the warming is central or eastern: it is a pattern to which the *jet exit* responds easily, taking energy from the mean flow. Heating only pushes it to one sign.
> 2. Storm tracks shift with the wave, and their momentum flux feeds back (GC07); about as large as the direct effect.
> 3. Response is asymmetric: La Niña's pattern lies further west and is not a mirror image.

## 3. ENSO's fingerprint on the world
| Region | El Niño | Carrier |
|---|---|---|
| Indonesia, eastern Australia | dry | Walker cell |
| India (summer) | dry on average | sinking; warm upper air |
| Peru, Ecuador coast | floods | warm sea locally |
| eastern Africa (Oct–Dec) | wet | via Indian Ocean dipole |
| southern Africa, Amazon | dry | sinking, Rossby response |
| south-western and south-eastern USA | wet winter | PNA, jet |
| Atlantic hurricanes | fewer | wind shear (GC20) |

(after the IPCC Annex.) La Niña approximately the reverse. "Tends to" belongs before each word.

## 4. How sure can one be?
> [!derivation] Signal and spread
> Mean effect $s$ in units of the spread of single winters. To detect it with 80 % probability at the 95 % level one needs about
> $$n\approx(2.8/s)^2\ \text{events}.\tag{GC29.2}$$
> $s=1.2$: 6. $s=0.6$: 22. $s=0.3$: **88**. A century contains about 25 El Niños.

Strong tropical relations are therefore well known; European ones cannot be established from observations alone. Relations "changed since 1980" are mostly within chance: compare GC27, example 1. And a single winter: with $s=0.5$ the "right" sign appears in 69 % of cases. A teleconnection *shifts the dice*; it does not determine the throw.

> [!example] Worked example 1 · a trap for data miners
> Correlate Indian rainfall with sea temperature in 1000 independent regions of the ocean. At the 5 % level 50 regions are "significant" without any relation. Remedy: demand a mechanism and a carrier, test in independent data, use field significance.

## 5. Does the warm Arctic make cold winters?
The Arctic warms several times faster than the globe. Two theoretical expectations contradict each other:
- *Weaker temperature contrast* → weaker jet → larger meanders, more cold outbreaks.
- *Cold air itself is less cold* → milder winters.

Cohen et al. (2020) weighed the literature. The most robust path in their view: less ice in the **Barents and Kara Seas** → stronger ridge over the Urals → more wave flux up → weak polar vortex → cold weeks in Eurasia and North America. But: *observational* studies mostly support an influence, *most model experiments do not*. The authors call it "divergent consensuses". Possible reasons: models with a too weakly resolved stratosphere and too shallow Arctic warming; or observed coincidence with natural variability; Eurasian cooling from the 1990s to 2013 has since turned.

> [!verify] My reading
> The *direction of causality* is the problem: a Ural ridge also brings warmth to the Barents Sea and melts ice. Correlation in the same month cannot separate the two. Same logic as SST and flux in GC25: look at lags and at the sign of the surface heat flux.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Paths of Rossby waves
> Rays of stationary Rossby waves from a tropical source through a jet you can shape: which waves reach the pole, which are turned back.
>
> **Try:** With the default wind only the longest waves (1 and 2) pass 60°N. Lower the subtropical jet to 15 m/s: the refractive number rises and wave 3 also gets much further north. Move the source down to 5°N: the easterlies there let no stationary wave out.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_rays.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_rays.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · The ray equation derived
> [!derivation] From the vorticity equation to refraction
> **1.** Barotropic vorticity equation on a Mercator map (angles preserved), stationary waves on $\bar u(y)$:
> $$\bar u_M\,\partial_x\nabla^2\psi+\beta_M\,\partial_x\psi=0\ \Rightarrow\ \nabla^2\psi+K_s^2\psi=0,\quad K_s^2=\beta_M/\bar u_M .$$
> **2.** This is the equation of light in a medium of index of refraction $K_s(y)$. For slow change: $\psi\sim A(y)\,e^{i(kx+\int l\,dy)}$, $l^2=K_s^2-k^2$.
> **3.** $k$ is conserved, as the medium does not depend on $x$. Direction of the ray: $\tan\alpha=l/k$, so $\cos\alpha=k/K_s$: **Snell's law** $K_s\cos\alpha=\text{const}$. Rays bend *towards larger* $K_s$.
> **4.** Speed along the ray: $c_g=2\bar u\cos\alpha$: twice the wind for a ray due east, zero for one due north.
> **5.** Amplitude from conservation of wave activity: $A\propto l^{-1/2}$ (in Mercator units): *increases* towards the turning latitude, where $l\to0$. So the largest response is where the ray turns: 40–60° N, not at the source.

> [!intuition] A jet is a light guide
> $\beta_*=\beta-\bar u_{yy}$ is large on the axis of a sharp jet (curvature), so $K_s$ has a *maximum* there. Rays that leave the jet are bent back: total reflection. The Asian subtropical jet conducts waves of wavenumber 5–8 from the Mediterranean to Japan. A convection anomaly over India in summer thus appears as a chain of heat and rain over Central Asia, Korea and Alaska.

## Going deeper II · What the heating must overcome
> [!example] Worked example 2 · size of the source
> Outflow of an El Niño rain anomaly: 5 mm a day over $20°\times60°$ = 145 W m⁻². Upper divergence $\approx1.4\times10^{-6}$ s⁻¹ over 300 hPa. Vorticity source $fD$ at 15°: $3.8\times10^{-5}\times1.4\times10^{-6}=5\times10^{-11}$ s⁻². In my model $2.5\times10^{-11}$ gives −37 m in the Aleutian Low; twice the source gives −74 m. Observed in strong El Niño winters: −50 to −100 m (general knowledge). The agreement is partly luck: the result depends on the assumed friction (12 days), and storm tracks and jet exit, which contribute in reality, are missing.

**Second consequence.** Response is linear in the source, thus a 2 K event gives twice as much as 1 K, *once the convection threshold is passed*. La Niña moves the rain west by only 20–30° and removes little from the dry centre: weaker source, shifted pattern.

## Going deeper III · Two teleconnections you should know from the inside
> [!derivation] Monsoon and desert
> Heating by monsoon rain at 25° N excites a Rossby wave to the *west* (Gill, [[GC11 The Gill Response and the Walker Circulation|GC11]]): over the eastern Mediterranean and Sahara. The westerlies there blow across tilted density surfaces: air slides *down* them. Their descent, up to 1 cm s⁻¹, is more than radiation alone would permit (0.4 cm s⁻¹, [[GC11 The Gill Response and the Walker Circulation|GC11]]); the additional warming by compression is balanced by cool air blowing in from the north. Result: when it starts to rain in India in June, the sky over Crete and Egypt becomes cloudless for three months. *A desert is not only the lack of rain; it is partly made by rain elsewhere.*

> [!derivation] MJO to the North Atlantic
> Rain in the Indian Ocean (phase 3) and dry western Pacific → wave train across the Pacific → changed breaking of waves in the Atlantic → positive NAO about 10 days later. Time: two days for the source to form, 3–5 days to the North Pacific, 3–4 to the Atlantic. This link gives forecasts for Europe of 2–4 weeks, longer than chaos would allow, *in those weeks in which the MJO is active*. Forecasting centres speak of "windows of opportunity".

> [!pitfall] The missing lag
> Many papers correlate *simultaneous* seasonal means and speak of influence. For waves needing 10 days, cause and effect fall into the same season, and the direction cannot be read off. Work with daily or weekly data and lags, or with experiments in models where only one region is changed.

> [!verify] Non-stationary or merely noisy?
> For ENSO–India, ENSO–Europe and Atlantic–India, changes between epochs have been reported. In a red-noise world with constant relation, 20-year windows vary by ±0.16 (GC27). Before inventing a mechanism compute this. According to Cai et al. (2019) both are possible for ENSO–monsoon: Atlantic influence *or* noise.

## Going deeper IV · Two centres that cannot both win
Teleconnections are mostly drawn as wave trains from a source. There is another, simpler one within the tropics: **competition**. T&G describe the convection of the warm belt as a contest.

> [!derivation] Why rain here means drought there
> **1.** Radiation cools the tropical atmosphere at a rate that is nearly fixed, about 1.2 K a day. So the *total* condensation in the tropics is nearly fixed (GC31).
> **2.** The free troposphere is equally warm everywhere (GC11). Where the boundary layer has the highest moist static energy, deep convection sets in, and it warms the whole troposphere.
> **3.** For all other places the threshold is now higher. Their boundary layer is no longer warm enough: rain stops there, although *nothing changed locally*.
> **4.** Hence: what counts is the sea temperature **relative to the tropical mean**. +1 °C in the central Pacific means *less* rain over Indonesia, the Amazon and often India, at unchanged local sea temperature.

It is a market with a fixed budget. The world's largest three bidders are Indonesia, the Congo and the Amazon, with the warm pool in the first place.

**When is the contest closest?** T&G point to the calendar. In October the convection moves from Asia across Indonesia to Australia, over land and shallow seas *all the way*: a smooth path. In April and May it has to go back, but then the seas north of Australia have cooled and Asia is not yet hot. The centre must jump. In these weeks several places are about equally favourable: the Indian Ocean, Indonesia, the western Pacific. **A small push decides**, and the decision has consequences for months.

> [!key] Three facts that follow from one asymmetry
> - Interannual changes in the tropical Pacific often begin or end in April–May.
> - Forecasts of El Niño that start before spring lose most of their skill in crossing it (the "spring barrier", GC26).
> - A strong Asian monsoon is often followed by a strong *Australian* one half a year later (October: the path is smooth, the strength is carried over). The opposite direction works badly (April: the memory is lost).

> [!connection] The same loss of memory as in Lorenz's three equations
> In GC25 chaos in winter wiped out the memory of the previous summer. Here the weak and undecided spring does it. A system with an annual cycle forgets at its own preferred date.

## Going deeper V · Teleconnections under water
The atmosphere passes on El Niño within two weeks. The ocean has its own, slower wires.

- **Kelvin waves along coasts.** When the equatorial Kelvin wave reaches South America, it splits and runs along the coast to both poles as a coastal Kelvin wave, trapped within a deformation radius. Off California and Chile the thermocline sinks and sea level rises 10–20 cm within months. *Warm winters off California have two causes: a wave through the air (the Aleutian Low) and one through the water. They arrive at nearly the same time.*
- **Atlantic to Africa.** A change of wind off Brazil cools the coast of Ghana some weeks later: the wave travels 200 km a day (2.3 m s⁻¹), 5000 km in 25 days (GC21).
- **Rossby waves.** From the coast of America they leave to the west, and at 40° arrive off Japan after decades (GC21, table). The Kuroshio today knows something about the winds of the 2010s.
- **Throughflow.** El Niño lowers the sea in the western Pacific; less water passes Indonesia; the Leeuwin Current weakens; the coast of Western Australia cools (GC27).

| Path | Messenger | Time |
|---|---|---|
| tropics → middle latitudes | Rossby waves in air | 1–2 weeks |
| within the tropics | gravity waves in air, competition | days to a month |
| equator → coasts of America | Kelvin waves in the sea | 2–4 months |
| Pacific → Indian Ocean | throughflow, monsoon winds | 3–12 months |
| coast to coast, middle latitudes | Rossby waves in the sea | years to decades |

> [!pitfall] A lag does not reveal the path
> A correlation at six months' lag between Pacific and Indian Ocean fits the throughflow, the monsoon wind, and simple persistence of El Niño with an immediate effect. Only a *map of the intermediate stations* decides.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Rossby Wave]], [[Walker Circulation]], [[ENSO]] · **Leads to:** [[GC30 Mesoscale Air-Sea Interaction]], forecasting (GC32) · **Concepts:** [[Rossby Wave Source]], [[Pacific-North American Pattern]], [[Tropical Tropospheric Warming]], [[Signal-to-Noise of Teleconnections]] · **Across subjects:** ray optics, refraction, hypothesis tests.

## Summary
> [!summary] Cheat sheet
> - Source in the subtropics; $K_s$ refracts; $k=1,2$ reach polar latitudes in 3–5 days.
> - PNA: high–low–high–low from Hawaii to Florida.
> - Events needed $\approx(2.8/s)^2$.
> - Arctic → mid-latitudes: plausible, unproven.

## Practice
1. Compute the group speed for $k=2$ at 40° N with $\bar u=25$ m s⁻¹, $K_s=4.3$.
2. Why do teleconnections to the northern hemisphere peak in winter, although El Niño already exists in autumn?
3. A colleague finds $r=-0.4$ between Eurasian snow in October and the NAO in winter from 21 years. Significant?
4. By which route could a warm Indian Ocean influence Europe?

> [!example]- Solutions
> 1. $2\times25\times2/4.3=23$ m s⁻¹ (angular wavenumbers; same factor on the sphere): 2000 km a day.
> 2. The jet is strongest and furthest south, close to the source; the vorticity gradient is large; in summer the easterlies extend to 25° N and block.
> 3. Standard error $1/\sqrt{19}=0.23$: 1.7 σ; not at 95 %, all the less if several predictors were tried.
> 4. Rossby source over South Asia → wave guide of the subtropical jet to the east → North Pacific/Atlantic; or via tropical Atlantic convection; or stratosphere.

### Longer problems
1. At which latitude does a stationary wave of $k=4$ turn if $K_s$ (as zonal wavenumber) falls from 7 at 25° to 3 at 60° linearly?
2. Group velocity along the ray is $2\bar u\cos\alpha$. Time for 8,000 km with $\bar u=20$ m s⁻¹, mean $\alpha=40°$?
3. ENSO–monsoon correlation −0.6 in 1950–80 and −0.3 in 1980–2010. Is the difference significant? (Fisher: $z=\operatorname{artanh}r$, standard error $1/\sqrt{n-3}$)

> [!example]- Solutions to the longer problems
> **1.** $7-4(\varphi-25)/35=4$ → 51°.
>
> **2.** 30.6 m s⁻¹: 2.6 × 10⁵ s = 3 days.
>
> **3.** $z=-0.693,-0.310$; difference 0.383; error $\sqrt{2/27}=0.27$: 1.4 standard errors. Not significant.

### Problems on the book sections
1. The tropical mean warms by 1 K and a region by 0.7 K. Does its deep convection increase?

> [!example]- Solutions
> **1.** Probably not: relative to the mean it has cooled by 0.3 K, the threshold rises with the mean.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Effects of ENSO, PNA/PSA, table | IPCC AR6 WGI, Annex IV.2.3.2 |
| Pathways to the Atlantic | Cai et al. 2019 |
| §5 | Cohen et al. 2020, *Nature Clim. Change* 10, 20 (accepted manuscript; abstract, introduction, conclusions) |
| Rossby-wave theory | [[GC08 Stationary Waves, Storm Tracks and Annular Modes]]; Hoskins & Karoly 1981, Sardeshmukh & Hoskins 1988 not read |
| Model, statistics, figure | `scripts/fig_gc29.py` |
| Remarks on jet exit and storm feedback | general knowledge |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Competition of convection centres, October against April–May, Asian → Australian monsoon | Tomczak & Godfrey, ch. 18, pp. 322–327, and ch. 19, pp. 331–340; the mechanism (fixed cooling, uniform troposphere) from GC11 and R. K. Smith 2003, ch. 2 |
| Oceanic paths | Tomczak & Godfrey, ch. 14, pp. 249–250; ch. 11, p. 197; ch. 19; coastal sea-level amplitude is general knowledge |
