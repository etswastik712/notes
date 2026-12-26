---
title: GC28 Decadal Variability - NAO, PDO, AMV
aliases: [GC28, Decadal variability chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC28
part: E
by: [report, own-notes]
status: draft
prereq: ["[[GC25 Stochastic Climate and Local Air-Sea Coupling]]", "[[GC08 Stationary Waves, Storm Tracks and Annular Modes]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/report, src/own-notes, status/draft]
---
# GC28 · Decadal Variability: NAO, PDO, AMV

◀ [[GC27 The Indian Ocean]] · [[Global Circulation - Course Map|Course Map]] · [[GC29 Teleconnections]] ▶

> [!key] After this chapter you can
> - define the three names, and say why the IPCC has dropped the word "oscillation" for two of them,
> - show how a slow North Pacific arises from a fast ENSO,
> - test whether a cycle in a short record means anything,
> - judge how much a "warming pause" of 15 years tells about climate change.

## 1. Three patterns
**NAO, North Atlantic Oscillation.** See-saw of pressure between the Azores High and Icelandic Low. Positive: strong jet, shifted north; mild, wet winter in northern Europe, dry in the Mediterranean, cold in Labrador. A mode of the *atmosphere*: it arises from eddies and mean flow (GC07, GC08) and has a memory of about ten days. White from year to year, or nearly so.

**PDV, Pacific Decadal Variability** (PDO in the north, IPO for the whole basin). Positive: warm tropical and eastern Pacific, cool horseshoe in the central north. Similar to El Niño but broader in latitude. Effects: like those of ENSO, over decades: droughts in the western USA in the negative phase, weak Indian and African monsoons in the positive.

**AMV, Atlantic Multidecadal Variability.** Warm or cool North Atlantic, about ±0.5 °C in the subpolar gyre, period "nominally" 70 years. Positive: rain belt shifted north, wet Sahel, more hurricanes, wet India, dry north-east Brazil: exactly what the energy argument of GC12 expects from a warmer northern hemisphere.

> [!verify] Variability, not oscillation
> AR6 uses PDV and AMV since "none of these modes are actually oscillations with clear spectral peaks" in the instrumental record; reconstructions over 1200 years show broad power at multidecadal scales, no distinct peak.

## 2. How to make a decade out of two years
> [!derivation] The PDO as an integral
> **1.** El Niño winters deepen the Aleutian Low (GC29). Its winds cool the central North Pacific and warm its eastern rim: the PDO pattern.
> **2.** The mixed layer remembers a part $r$ of it into the next winter, helped by reemergence (GC17):
> $$P_n=r\,P_{n-1}+b\,E_n+\text{local weather}.\tag{GC28.1}$$
> **3.** With $r=0.6$: ENSO in my model has 10 % of its variance beyond ten years, $P$ has **51 %**. No decadal mechanism has been put in (figure b).

Newman et al. (as summarised in AR6) list the ingredients: random changes of the Aleutian Low, ENSO, reemergence, gyre adjustment by Rossby waves in the Kuroshio extension. The PDO is a *sum of processes*, not one mode.

**Clocks in the ocean.** Where could a preferred time scale come from? From Rossby waves crossing the basin: 2 years at 15°, 9 at 30°, 17 at 40° (figure c). A wind anomaly today arrives as a thermocline change in the west years later; forecasts of the Kuroshio extension use that.

![[fig_gc28_decadal.png|980]]
*Figure GC28.1. (a) Four random series of 120 years with a memory of 0.6 from year to year; shading: after a ten-year filter. (b) Model (GC28.1). (c) Crossing times. Script `fig_gc28.py`.*

## 3. A test everyone should do once
Look at figure (a). Each row has "regimes", "shifts", perhaps a "60-year cycle". All are dice.

> [!example] Worked example 1 · 3000 records of pure chance
> Length 120 years, as for the instrumental record.
> | Memory year to year | variance beyond 10 yr | median longest phase | strongest period ≥ 40 yr |
> |---|---|---|---|
> | 0 | 20 % | 18 yr | – |
> | 0.6 | 57 % | 21 yr | in **43 %** of records |
> | 0.8 | 76 % | 26 yr | in 70 % |
>
> If one tests the highest peak against *white* noise, it is "significant" at 95 % in 77 % (memory 0.6) and 98 % (0.8) of cases. Two swings in 120 years are no evidence for a cycle.

> [!pitfall] Smoothing makes waves
> A ten-year filter turns *any* noise into smooth waves of 15–30 years length. The eye believes them. Always show the unsmoothed data beneath.

This does not prove that AMV or PDV *are* noise. It says that the record cannot show the contrary; evidence has to come from mechanism.

## 4. AMV: four explanations
1. **Overturning.** Stronger AMOC → more heat → warm North Atlantic; in many models with a period of decades.
2. **Integrated weather.** NAO winters pump heat; the subpolar ocean integrates (GC25).
3. **Aerosols.** Sulphate pollution 1950–80 dimmed the sun over the North Atlantic; cleaner air since. *Medium confidence* that human and volcanic aerosols contributed, *low confidence* in how much (AR6).
4. **A residue of statistics.** AMV is what remains after subtracting the forced warming. Subtract it wrongly, and warming leaks into the "oscillation".

For the Pacific: *high confidence* that internal variability is the main driver.

**And the NAO itself?** It rose from the 1960s to the 1990s, by more than models give, then fell back. AR6 finds little evidence for human influence and a puzzle: models predict real NAO winters better than they predict themselves (signal-to-noise problem). The atmosphere might listen more to the ocean than models do.

## 5. Decades and global warming
> [!derivation] What does a slow decade mean?
> Global temperature = forced trend + red noise. With a trend of 0.2 K per decade and noise of 0.1 K with memory 0.6:
> - trends over **15 years** scatter by ±0.09 K per decade. A 15-year trend below 0.05 occurs with 6 % probability in any given window; since 1970 there have been many windows.
> - over **30 years** ±0.04.
>
> The slow-down after 1998 fits: strong El Niño at the start, a turn to negative PDV, strong trades that took heat into the subsurface. Heat uptake of the planet did not stop. Cai et al. (2019) add a cause: a warm Atlantic drove the Pacific trades.

> [!connection] Use, not only noise
> Slow variability gives predictability: the subpolar North Atlantic is predictable up to several years ahead, the Pacific less. And it matters for attribution: regional trends of 30 years (Sahel, Indian monsoon, western USA) mix aerosols, greenhouse gases, and these patterns. See the four answers to the drying of the Indian monsoon in GC13.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Cycle or chance?
> Makes 120-year 'climate records' from pure chance with a chosen memory, smooths them, and counts how often a multidecadal cycle seems to be there.
>
> **Try:** Press 'new record' ten times and note how often you would have announced a regime shift. Then set the memory to 0: the smoothed line still makes waves. With memory 0.8 the strongest period is 40 years or longer in about seven of ten records.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_dice.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_dice.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · A preferred period out of noise
Must a spectral peak have a periodic cause? No.

> [!derivation] Stochastic resonance of a basin
> **1.** Long Rossby waves driven by random wind: $\partial_t\eta-c_R\,\partial_x\eta=w(x,t)$, white in time.
> **2.** Solution at the western coast: the sum of all the pumping met by the wave on its way, $\eta(0,t)=\int w(x,\,t-x/c_R)\,dx/c_R$.
> **3.** If the wind pattern has a *shape* in $x$, e.g. a dipole of $\cos(2\pi x/\ell)$, then the wave collects at frequency $\omega=2\pi c_R/\ell$ in phase, at others out of phase.
> $$\text{preferred period}=\ell/c_R.\tag{GC28.D1}$$
> With $\ell=8000$ km at 35° ($c_R\approx2$ cm s⁻¹): 13 years.
> **4.** No clock in the wind, no feedback from the ocean. The *shape* of the wind and the *speed* of the waves select the period: a broad hump in the spectrum, no line.

A true coupled oscillation needs in addition that $\eta$ in the west changes SST, and SST the wind. In the North Pacific the second step is weak (compare the small response in [[GC30 Mesoscale Air-Sea Interaction|GC30]]). The hump is therefore low and predictability is limited to the running time of waves already under way, 3–5 years.

## Going deeper II · How to separate forced from internal
> [!derivation] Three methods, three errors
> 1. **Subtract a linear trend.** Assumes that forcing was linear. It was not: 1945–75 aerosols, eruptions 1963, 1982, 1991. The rest looks like a 60–70 year wave.
> 2. **Subtract the global mean** (used for the AMV of figure AIV.9). Better; but the North Atlantic reacts more strongly to aerosols than the globe.
> 3. **Subtract the mean of many model runs.** Best in principle: chance cancels, forced signal remains. Assumes that the models' response is right.
>
> The indices made in these ways agree on the early swings and diverge in recent decades, when the forcing is strongest.

> [!example] Worked example 2 · degrees of freedom
> Correlation of two red series, each with $r=0.6$, 120 years: effective number of independent values $n\dfrac{1-r^2}{1+r^2}=56$. After smoothing with 10 years: about 12, often fewer. Limits for "significant at 95 %": $2/\sqrt{56}=0.27$ and about 0.6.
> In the literature $r=0.5$ between smoothed series is regularly called "strong relationship". It is compatible with zero.

## Going deeper III · A century of the Atlantic, told twice
**Story A (overturning).** Strong overturning 1930–60 → warm Atlantic → rain in the Sahel; weak 1965–95 → cool → drought; strong since 1995 → hurricanes.
**Story B (aerosols).** Smoke of Europe and North America grew until 1975 → less sun → cool Atlantic, rain belt south → drought; clean-air laws after 1980 → recovery.

What speaks for A: subsurface temperatures and salinity vary *against* the surface, as for an ocean-driven signal; heat flux from sea to air in warm phases (test of [[GC25 Stochastic Climate and Local Air-Sea Coupling|GC25]]). For B: timing agrees; many models with only aerosol forcing reproduce half of the amplitude or more. AR6: aerosols contributed (*medium confidence*), their share is uncertain (*low confidence*).

> [!intuition] Why the question matters practically
> If A: a turn to cooling can come any decade, and with it drought in the Sahel. If B: no turn, unless we pollute again. For the coming 20 years in West Africa the two stories give *opposite* advice.

> [!pitfall] Names create things
> Give a curve a name and an index, and it soon "causes" droughts, fish catches and wars. PDO and AMV are *statistical summaries*. The question "did the PDO cause the drought?" should read: "which winds and sea temperatures caused it, and did they belong to this pattern?"

> [!connection] Decadal forecasts
> Since AR5 there are forecasts for 1–10 years, started from the observed ocean. Skill: global mean (mostly the forcing), subpolar North Atlantic (the memory), Sahel rain and summer hurricanes in part (through the Atlantic). Nearly none for the Pacific beyond two years, nor for rain in India.

## Going deeper IV · How a pattern is found: EOFs from scratch
"The AMV", "the PDO", "the NAO" come out of one method. Before trusting them one should have done it once with pencil and paper.

> [!derivation] The pattern that explains most
> **1.** Data: anomalies $x_i(t)$ at places $i=1\dots n$. We look for one fixed pattern $e_i$ with one time series $g(t)$ such that $g(t)\,e_i$ comes as near as possible to all data.
> **2.** For a given pattern of unit length, the best $g$ is the projection, $g=\sum_ie_ix_i$.
> **3.** The variance explained is $\overline{g^2}=\sum_{ij}e_iC_{ij}e_j$ with the covariance matrix $C_{ij}=\overline{x_ix_j}$.
> **4.** Maximise this with $\sum e_i^2=1$ (Lagrange multiplier $\lambda$):
> $$\boxed{\sum_jC_{ij}\,e_j=\lambda\,e_i}\tag{GC28.B1}$$
> The patterns are **eigenvectors of the covariance matrix**, and $\lambda$ is the variance each explains.
> **5.** $C$ is symmetric: so the patterns are orthogonal and the time series uncorrelated. *This is a property of the algebra, not of the climate.*

> [!example] Two places
> Two stations with the same variance 1 and correlation $r$. Eigenvectors: $(1,1)/\sqrt2$ with $\lambda=1+r$, and $(1,-1)/\sqrt2$ with $\lambda=1-r$. For $r=0.6$: "both together" explains 80 %, a "see-saw" 20 %.
> Has one discovered a see-saw? No. *Any* two correlated stations have one. The second EOF must be a dipole because it must be orthogonal to the first.

> [!pitfall] Three traps
> 1. **EOF 2 and higher are constrained by those before.** Physical modes need not be orthogonal. Many "dipoles" in the literature came from this.
> 2. **Similar eigenvalues mix.** The sampling error is $\delta\lambda\approx\lambda\sqrt{2/N}$ with $N$ independent times. If two eigenvalues are nearer than that, any rotation of the two patterns is as good. With 40 independent decades... one has not got them. For decadal patterns $N$ is about 10: $\delta\lambda/\lambda=45$ %.
> 3. **The domain decides.** The same data, with the region cut differently, give other patterns.

> [!connection] First, second, third
> For sea surface temperature since 1900 T&G describe an early analysis of 63 million ship observations. **First** pattern: warming nearly everywhere. **Second**: El Niño. **Third**: north and south of opposite sign, a contrast that changed by 0.4 °C between 1950 and 1980 and went along with the rain in the *Sahel*. The third is an ancestor of the AMV. Note how the story of the cause has changed since: the ocean circulation was the first suspect, today a large part is attributed to sulphate from the industry of the northern hemisphere (§4 and *Going deeper III*). *The pattern stayed; the explanation turned.*

## Going deeper V · What is measured, and with what?
Before one interprets a decade, one should ask whether the instrument was the same.

**Buckets.** Until about 1940 sea temperature was measured in a bucket on deck: canvas buckets cool by evaporation, by 0.3–0.7 °C. Later in the cooling water intake of the engine: too warm by 0.1–0.3. The uncorrected record shows a "jump" in the early 1940s, when the fleet changed in the war. The correction for the period before 1940 is as large as a third of all warming in the twentieth century. It *reduces* the total warming, by the way, since it makes the early sea warmer.

**Tide gauges.** A gauge measures the sea relative to its pier. Where ice melted 10,000 years ago the land is still rising: in Stockholm the sea falls by 4 mm a year. After correction for this rebound T&G quote 1.8 ± 0.1 and 2.4 ± 0.9 mm a year from two groups.

> [!derivation] How much is expansion?
> **1.** Heat $Q$ in water of expansion coefficient $\alpha$: $\Delta\eta=\dfrac{\alpha\,Q}{\rho c_p}$, independent of the depth over which it is distributed (if $\alpha$ were constant).
> **2.** 1 W m⁻² for one year with $\alpha=2\times10^{-4}$: **1.5 mm.**
> **3.** The model quoted gave 0.8 ± 0.2 mm a year from expansion: 0.5 W m⁻² over the ocean. That is a fine estimate of the imbalance of the Earth at that time, made long before Argo.
> **4.** The rest, 1 mm a year or more, is from glaciers and ice sheets: water that was on land.
>
> The two error bars above, 0.1 and 0.9, are for the same quantity from nearly the same gauges. *The error of an analysis is often a statement about the author's confidence.*

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Hasselmann Stochastic Climate Model]], [[Reduced Thermal Damping]], [[Reemergence of Winter Anomalies]], [[ENSO]] · **Leads to:** teleconnections (GC29), warming (GC31) · **Concepts:** [[North Atlantic Oscillation]], [[Pacific Decadal Variability]], [[Atlantic Multidecadal Variability]], [[Red-Noise Null Hypothesis]].

## Summary
> [!summary] Cheat sheet
> - NAO: atmosphere, ten days' memory. PDV: ENSO + memory + gyre. AMV: overturning, weather, aerosols; shares unknown.
> - Red noise of 120 years mimics multidecadal cycles in about half of all cases.
> - 15-year trends uncertain by ±0.1 K per decade, 30-year by ±0.04.

## Practice
1. Show for (GC28.1) with white input that lag-1 correlation of $P$ equals $r$, and compute the time after which memory falls to 10 % for $r=0.6$.
2. You find a correlation of 0.6 between AMV and Sahel rain, 1900–2020, both smoothed with ten years. How many independent values do you have?
3. A positive AMV: which way does the ITCZ shift, and by how much if the northern hemisphere receives 0.1 PW more? (GC12)
4. Design an experiment with a climate model that distinguishes explanations 1 and 3 of the AMV.

> [!example]- Solutions
> 1. Multiply by $P_{n-1}$ and average. $0.6^n=0.1$: 4.5 years.
> 2. About 120/10 = 12 at most, rather 6–8 because of additional memory: 95 % limit then ±0.6–0.7. Not significant by itself.
> 3. Northward, 0.3°.
> 4. Control run without changing forcing (is there a mode, does AMOC lead?); runs with only aerosol forcing in several members: the common part is forced.

### Longer problems
1. A 100-year record. How many independent phases of a '60–80 year oscillation' does it contain? What can be said about its period?
2. Trend of the winter NAO 1965–1995: +1.5 standard deviations. White noise: how unusual?
3. Which test separates PDO-by-ENSO from PDO-by-noise?

> [!example]- Solutions to the longer problems
> **1.** One and a half. Nothing: not even existence. Reconstructions from trees and ice cores are needed, with their own noise.
>
> **2.** Standard error of slope × 30: $\sqrt{12/30^3}\times30=0.63$. 2.4 standard errors: 2 %. But chosen after seeing it: among 100 possible windows and 5 indices not rare at all.
>
> **3.** Pacemaker experiment: prescribe the tropical Pacific, leave the north free; compare to a run with tropical variability suppressed. The explained variance is the answer.

### Problems on the book sections
1. Three stations, all correlations 0.5, variance 1. Eigenvalues?
2. Sea level rises 3.7 mm a year, of which 1.4 is expansion. What heating of the ocean?

> [!example]- Solutions
> **1.** $1+2r=2$ and twice $1-r=0.5$. The first pattern explains 67 %; the other two are *degenerate*: any "dipole" is as good as another.
>
> **2.** $1.4/1.54=0.9$ W m⁻² of ocean surface.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Definitions, patterns, effects, remarks on oscillation | IPCC AR6 WGI, Annex IV.2.1, 2.6, 2.7 |
| Attribution statements | IPCC AR6 WGI, Ch. 3, §§3.7.1, 3.7.6, 3.7.7 (executive summary and section summaries) |
| Atlantic influence on the hiatus, decadal predictability | Cai et al. 2019 |
| Newman et al. 2016 | not read; as cited in Annex IV |
| Aerosol history, 1998 slow-down, NAO memory | general knowledge |
| All statistics, figure | `scripts/fig_gc28.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| EOFs in general; three leading patterns of sea surface temperature; Sahel; buckets; tide gauges; thermal expansion | Tomczak & Godfrey, ch. 20, pp. 350–355 (studies cited there not read); eigenvalue derivation and the example worked here; sampling rule (North et al.), sizes of bucket corrections and later attribution are general knowledge |
