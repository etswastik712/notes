---
title: GC24 The Overturning - Energetics and Stability
aliases: [GC24, Overturning chapter, AMOC stability chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC24
part: D
by: [paper, own-notes]
status: draft
prereq: ["[[GC23 The Southern Ocean]]", "[[CL26 The Ocean's Ledger V - Mass, the Overturning and the Switch]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC24 · The Overturning: Energetics and Stability

◀ [[GC23 The Southern Ocean]] · [[Global Circulation - Course Map|Course Map]] · [[GC25 Stochastic Climate and Local Air-Sea Coupling]] ▶

> [!key] After this chapter you can
> - say why cooling *cannot* drive a steady overturning, and what does,
> - draw the paths of the water with transports, and correct the "conveyor belt",
> - combine wind, mixing and sinking in one equation for the depth of the thermocline,
> - judge claims about a coming collapse: what is known, what is assumed.

[[CL26 The Ocean's Ledger V - Mass, the Overturning and the Switch|CL26]] introduces the overturning (AMOC), its measurement and Stommel's two-box switch. Here we ask for the engine, and for the reliability of the warnings.

## 1. Three questions that are often confused
Kuhlbrodt et al. (2007) separate them:
1. *What supplies the energy?* (drivers)
2. *What decides where and how much sinks?* (cooling, fresh water, gyres, ice)
3. *Is the state stable?*

"Thermohaline circulation" names a cause, "meridional overturning" only a geometry. If the cause is debated, use the second.

> [!derivation] Sandström's argument: cooling is no engine
> **1.** A heat engine must take up heat at *high* pressure (deep) and give it off at *low* pressure (shallow): then the expansion happens against more pressure than the compression, and net work results.
> **2.** The atmosphere is heated at the ground and cooled aloft: a good engine.
> **3.** The ocean is heated *and* cooled at the surface, at the same pressure. Net work zero.
> **4.** So: cold water would fill the deep once, and then stop. A steady overturning needs something that brings warmth down, against buoyancy: **mechanical stirring** by wind and tides, or wind that lifts the deep water directly.

> [!example] Worked example 1 · the bill
> To raise 30 Sv through a density difference of 1 kg m⁻³ over 1500 m: $30\times10^6\times9.81\times1\times1500=0.44$ TW. The review, by two methods: **0.4 TW**. Supply: about 2 TW from wind and tides are available for turbulence at depth; most is lost to friction, 0.4 TW (an uncertain estimate) remain for mixing. It is just enough, or just not. Therefore the discussion is not settled by energetics alone.
> Compare: the heat transported is 1 PW, two thousand times more than the power that keeps it going. A small motor steers a large flow of heat.

## 2. One equation for wind, mixing and sinking
> [!derivation] A model with one unknown (after Gnanadesikan)
> Warm water above, cold below, boundary (pycnocline) at depth $D$. Volume of the warm layer is constant if:
> $$\underbrace{\frac{\tau L_x}{\rho f}-\frac{K L_x}{L_y}D}_{\text{Southern Ocean: wind − eddies}}+\underbrace{\frac{\kappa A}{D}}_{\text{mixing in the interior}}=\underbrace{c\,\frac{g'D^2}{f}}_{\text{sinking in the north}}\tag{GC24.1}$$
> *North:* the deeper the warm layer, the larger the pressure difference from south to north, and the more flows. *Mixing:* $w=\kappa/D$ (GC22). *South:* (GC23.1) with slope $D/L_y$.

| Case | $D$ | north | south | mixing |
|---|---|---|---|---|
| reference ($\kappa=10^{-5}$, $\tau=0.1$) | 770 m | 10.9 Sv | 7.5 | 3.4 |
| southern wind × 1.5 | 965 | 17.1 | 14.4 | 2.7 |
| wind × 1.5, eddies × 1.5 | 834 | 12.8 | 9.6 | 3.1 |
| mixing × 2 | 832 | 12.7 | 6.5 | 6.2 |
| $\kappa=10^{-4}$, no southern wind | 1124 | 23.1 | 0 | 23.1 |

(Constants chosen for round numbers, not fitted to observations.)

**Readings.**
- With weak mixing as measured, *two thirds* of the water comes back via the Southern Ocean.
- With $\kappa=10^{-4}$ no Southern Ocean is needed. Two different worlds with the same strength of flow: from the strength one cannot infer the driver.
- Eddies remove most of the sensitivity to wind.
- The north enters through $c$: fresh water that hinders sinking makes $D$ deeper, until either sinking resumes or the switch of §4 is thrown.

![[fig_gc24_overturning.png|950]]
*Figure GC24.1. (a) Solutions of (GC24.1). (b) Stommel's model with slowly added (blue) and removed (orange) freshwater; dots: equilibria. (c) Test of early-warning signals, see §5. Script `fig_gc24.py`.*

## 3. Where the water really goes
Popular drawings show one belt: down in the north Atlantic, up in the Pacific. Talley (2013) corrects this with transports across 32° S:

1. **18 Sv** of North Atlantic Deep Water (NADW) leave the Atlantic southward. Of these 13 rise in the Southern Ocean *close to Antarctica* and become **bottom water**, 5 go into the Indian Ocean.
2. **29 Sv** of Antarctic Bottom Water sink. Most spread into the Indian and Pacific Oceans.
3. There 30 Sv rise *by mixing* and return as Indian and Pacific Deep Water, old and poor in oxygen.
4. This lighter deep water rises in the Southern Ocean *north* of the NADW, and part of it is blown north and feeds the thermocline, and finally the North Atlantic.

> [!intuition] A figure of eight, not a belt
> A parcel that sinks off Greenland typically makes a detour through the abyss of the Pacific before it sees the surface of the subtropics again. Both answers of GC22 and GC23 are needed: **wind** brings the water up physically; **mixing** in the Indian and Pacific gives it back its warmth (0.6 PW), without which it could not return to the thermocline. The Southern Ocean surface contributes only 0.1 PW.

**Heat.** At 26° N: $17\ \text{Sv}\times\rho c_p\times14$ K $\approx1$ PW northward, *across the equator* too. The Atlantic is the only ocean that carries heat from the southern to the northern hemisphere. This keeps rain belts north of the equator (GC12) and Europe mild: "up to 6 °C warmer than similar maritime climates bordering the Pacific" (Weijer et al. 2019); part of this difference is due to the atmosphere (GC08).

**Observed.** RAPID array at 26° N, 2004–2017: $17.0\pm4.4$ Sv, seasonal range 4.3, a dip of 30 % in 2009/10; after 2008 about 2.7 Sv less than before. At 16° N, over the same years, an *increase*. The OSNAP array since 2014: overturning takes place mainly *east* of Greenland, and the Labrador Sea contributes seven times less. That contradicts many models.

## 4. The switch, once more
CL26 derives Stommel's model. In dimensional form with $q=k(\alpha\Delta T-\beta\Delta S)$, figure (b):
- Freshwater reduces the flow gradually, then abruptly, when it has fallen to *half*.
- The off-state persists until the forcing falls below the starting value: hysteresis.

**Which sign has the salt feedback in reality?** Measure of merit: the freshwater transport of the overturning at 34° S, $F_\text{ovS}$. If the AMOC *imports* salt (exports fresh water, $F_\text{ovS}<0$), a weaker AMOC would leave the Atlantic fresher: the feedback amplifies, a second state is possible. Observations give a negative value. Many climate models have the wrong sign, that is, an AMOC that is too stable.

Weijer et al. (2019) after review of theory and models: it cannot be excluded that today's AMOC is in or near the regime with two states; but there are "no credible indications" of *where* it stands relative to the thresholds.

## 5. Warnings of a collapse: read critically
> [!derivation] The idea of early-warning signals
> Near a tipping point the restoring force weakens: $\dot x=-\lambda x+\text{noise}$ with $\lambda\to0$. Then *variance* $\sigma^2/2\lambda$ and *memory* $e^{-\lambda\Delta t}$ increase. One can look for both in a time series without knowing the mechanism.

| Study | Claim | Hinges on |
|---|---|---|
| Caesar et al. 2018 | AMOC weaker by 3 ± 1 Sv since the mid-20th century | surface temperature pattern as a stand-in for the flow |
| Ditlevsen & Ditlevsen 2023 | tipping most likely around 2057 (95 %: 2034–2128 in the preprint) | the same stand-in; linear approach to threshold; equilibrium before 1920; continued emissions |
| van Westen et al. 2024 | first collapse in a complex climate model; $F_\text{ovS}$ as physical indicator: "on route to tipping" | freshwater added over 1750 years up to 0.5 Sv, preindustrial climate |
| IPCC AR6 2021 | very likely decline in this century; *medium confidence* no abrupt collapse before 2100 | models that lack Greenland melt and may be too stable |

> [!example] Worked example 2 · how good is a warning from 150 years?
> I simulated 400 records of 150 years for a system that tips 50 years *after* the record ends, and 400 for a system in which nothing happens. Test: has the year-to-year memory increased from the first third to the last? The mean increase is 0.07; chance alone produces changes of ±0.18. With 5 % false alarms the coming collapse is recognised in **12 %** of cases.
> (My numbers: relaxation time of a few years, linear approach. Stronger or longer signals do better, and variance may do better than memory, as the authors say. But the experiment shows the order of difficulty.)

> [!verify] My reading
> 1. A weakening this century is well supported by models and process understanding.
> 2. A date for collapse is not: it is the output of a calculation that *assumes* that a threshold is being approached.
> 3. Neither is reassurance: the models on which it rests share known biases.
> 4. Risk = probability × damage. A low, poorly known probability with large damage is reason to act, not to wait. For the damage: in van Westen's simulation several European cities cool by 5–15 °C, February in Bergen by 3.5 °C per decade; the tropical rain belt moves and in the Amazon wet and dry season change places.

> [!connection] To the Indian monsoon
> A weaker overturning leaves more heat in the south. By the energy argument of GC12 the rain belt moves southward: 0.3 PW less across the equator corresponds to a shift of about 1°. Climate records of the last ice age show weak monsoons whenever Greenland was cold.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: What pulls the overturning?
> Warm water sinks in the north.
>
> **Try:** Raise the wind over the Southern Ocean to 0.15: the sinking in the far north increases by more than half. Now raise the eddies by the same factor (1500): most of the increase disappears. Then switch the wind off and the eddies to 0, and find the mixing that keeps the same overturning going.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_pycnocline.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_pycnocline.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Stommel's box in five steps
CL26 uses the result; here is the derivation with the physical units kept.

> [!derivation] Two states
> **1.** Two boxes: tropics (warm, salty) and north (cold, fresh). Temperature difference $\Delta T$ fixed by the atmosphere; salinity difference $\Delta S$ free. Exchange flow
> $$q=k(\alpha\Delta T-\beta\Delta S).$$
> **2.** Fresh water $F$ (Sv) is carried through the air from the tropics to the north. Salt balance: $|q|\,\Delta S=S_0F$. The *absolute value*: it does not matter in which direction the loop turns, it always reduces the difference.
> **3.** Insert, for $q>0$: with $q_0=k\alpha\Delta T$ (flow without salt)
> $$q^2-q_0q+k\beta S_0F=0,\qquad q=\frac{q_0}2\left(1\pm\sqrt{1-\frac F{F_c}}\right),\quad \boxed{F_c=\frac{q_0^2}{4k\beta S_0}}\tag{GC24.D1}$$
> **4.** Upper sign stable, lower unstable. At $F_c$ they meet: $q=q_0/2$. **Collapse starts from half the salt-free strength, not from zero.**
> **5.** For $q<0$ (reverse, salt-driven) there is always one solution for $F>0$. So for $0<F<F_c$ three equilibria: two stable, one in between.

> [!derivation] Why the feedback is positive
> Disturb: $q$ a little weaker → less salt arrives → $\Delta S$ grows → $q$ weaker. Growth rate near the state: $\lambda\propto-(q-q_0/2)$: **the restoring force disappears linearly in $q$ at $q_0/2$**, i.e. as $\sqrt{F_c-F}$. That is the mathematical content of "critical slowing down" and the reason for the search in time series.

The model has neither wind nor eddies nor ice. The pycnocline model of §2 has no salt. Reality has all. If in (GC24.1) the constant $c$ is made dependent on salinity, wind-driven upwelling in the south supplies a *minimum* flow which cannot be switched off: with wind the switch becomes harder to throw. That is one reason for differences between models.

## Going deeper II · What supports the stable side, what the unstable
| Evidence | Points to |
|---|---|
| Greenland ice: 25 abrupt warmings by 10 °C within decades in the last ice age | several states exist, *in glacial climate* |
| Holocene: 8,000 years without a large jump | today's state is robust to natural disturbances |
| 8,200 years ago: outburst of a glacial lake, 150 years of cooling | recovery: no permanent switch |
| Freshwater transport at 34° S negative | salt feedback amplifies |
| Climate models without collapse to 2100 | stable, or biased |

> [!example] Worked example 3 · units of salt
> $F_{\text{ovS}}=-0.1$ Sv means: the overturning exports 0.1 Sv of fresh water from the Atlantic, equal to importing $0.1\times10^6\times35=3.5\times10^6$ kg of salt a second. If the overturning stopped, this would stop, and the Atlantic would freshen by the amount that evaporation does *not* cover. The volume of the Atlantic north of 34° S above 1000 m is about $7\times10^{16}$ m³: change of salinity in 100 years $=3.5\times10^6\times3.16\times10^9/(7\times10^{19})=0.16$. In density this equals 0.7 K of warming at 10 °C. A feedback that needs a *century* to act.

## Going deeper III · What happens to the heat?
> [!derivation] Who would feel it
> Loss of 1 PW in the northern hemisphere: 3.9 W m⁻² on average. With 1–2 W m⁻² per K of feedback: 2–4 K, *if* nothing replaced it. But (a) the atmosphere carries more (Bjerknes compensation, about half to two thirds), (b) the south warms, (c) global mean temperature changes little. What remains is a *pattern*: strong cooling round the northern North Atlantic, especially where sea ice expands; weak elsewhere.
> And superposed on global warming: Europe in the case of a decline by a third simply warms less. In case of a collapse at +3 K, north-western Europe would be colder than today, India drier, the southern tropics wetter.

> [!pitfall] "The Gulf Stream stops"
> It does not. As a wind-driven boundary current it exists as long as the Earth rotates and the wind blows (GC21). What can stop is the 17 Sv that turn north-east and sink.

> [!connection] Decision under uncertainty
> Suppose the probability of collapse this century is unknown between 1 and 30 %. Insurance mathematics asks for the *expected damage*, and a wide uncertainty makes this larger, not smaller, because damage is convex. The demand "first tell us the date" confuses prediction with prudence.

## Going deeper IV · Why does it sink there and not here?
Three explanations meet in the northern Atlantic. Each is insufficient alone.

**1. Salt from geography.** Vapour crosses Central America and leaves the Atlantic salty (GC18). *Counter-question:* the subtropical Pacific at the surface reaches 35.5 as well. Yes, but its northern part is fresh: 32–33, so that even at the freezing point the water is lighter than the water at 200 m below. **It cannot sink, however cold.**

> [!example] The limit
> At what salinity can water at −1.8 °C sink through water of 3 °C and 34.0 (as at 300 m in the subarctic Pacific)? Cooling by 5 K near freezing gains only 0.28 kg m⁻³, since the thermal expansion of cold water is so small. That corresponds to $0.28/0.8=0.35$ in salinity. Surface water fresher than about 33.65 remains on top. The subarctic Pacific has 32.5–33.

**2. Fresh water that leaves by the back door.** The Arctic gets rivers (0.2 Sv) and the inflow through Bering Strait. This light water stays at the top, in part as ice, and leaves along Greenland, pressed against the coast by rotation. It does *not* spread over the convection regions, at least usually. When it does, convection stops for years, as in the Labrador Sea around 1970.

**3. A cycle that starts itself.** The Greenland Sea sinks not as a broad pool but in plumes a few kilometres wide and in events of less than a week. T&G describe how:
1. Cold air freezes the surface. Salt remains in the water.
2. The surface water becomes just dense enough and sinks.
3. Warmer water rises to replace it, and *melts the ice*.
4. Now the water is ice-free and gives off heat at 500 W m⁻², cools, and if the wind is cold enough begins at step 1.

Each cycle passes a parcel of deep water. The ice is not an obstacle to convection but the *trigger*, by its salt. A winter without ice there may be a winter without deep water, though the sea is as cold as ever.

> [!key] Convection is not the pump
> Convecting plumes mix vertically, and carry almost no net mass downward. The sinking of the overturning happens elsewhere, at the steep boundaries and over the sills. What convection does is remove heat, and so set the *density* of what flows over the sills. The rate is set by the pressure gradient (§2). The habit of drawing an arrow downward in the Labrador Sea mixes up the two.

## Going deeper V · Why is Europe warm? An answer with three causes
Oslo and Kodiak in Alaska lie at a similar latitude on the eastern side of an ocean; Norway's sea in winter is some 4–5 K warmer. T&G's answer goes round half the world:
1. The Americas are joined by a low but *complete* bridge. Water cannot cross and vapour can.
2. The Atlantic becomes salty, sinks in the north, and draws surface water after it.
3. This water has crossed the equator. The Atlantic carries heat *northward in both hemispheres*, 1 PW or more at 25°N: the southern Atlantic is the only ocean where heat flows towards the equator.

*What the textbook does not say:* two other causes are as large or larger. (i) At 50–60° the wind comes from the *south-west* over Europe and from the north-west over eastern America, because of a stationary wave to which the Rockies contribute (GC08). (ii) Any sea stores summer heat and gives it off in winter; Vancouver is mild as well, without overturning. The contrast between Labrador and Scotland is mostly made by those two. The contrast between *Norway and Alaska* is the part due to overturning.

> [!pitfall] "The Gulf Stream keeps Europe warm"
> The Gulf Stream is mainly a wind-driven boundary current and will flow as long as there are trades and westerlies. What can weaken is the overturning, which adds perhaps 15 Sv to it. Newspapers confuse the two in every winter.

## Reading the papers
**Kuhlbrodt et al. (2007).** The best place to learn the difference between what *drives* (supplies energy) and what *shapes* (heat and fresh water). Two candidates for the first: mixing in the interior and wind in the Southern Ocean. The energy budget: about 2 TW would be available for mixing in the deep, but most of it is lost to viscosity; only some 0.4 TW, "an uncertain estimate", lift water. Conclusion of the authors: both mechanisms contribute; their shares are open.

**Weijer et al. (2019).** Stability as dynamical systems theory. The chain of reasoning: multiple equilibria appear in *the full range* of models; the salt feedback is understood and appears in all of them; no opposing feedback strong enough to switch it off is known. Hence it "cannot be ruled out" that the present climate has several equilibria or is near to it. Weigh that phrase: not "it is so". Many models have a known bias (South Atlantic too fresh above, too salty below), which makes them look *too stable*; if corrected, most of the CMIP5 models fall in the observed range.

**Four papers on "is it weakening?"**
| Paper | Data | Claim | Weak spot |
|---|---|---|---|
| Frajka-Williams et al. (2019) | direct moorings since 2004 | 4 to 35 Sv within one year; dip of 30 % in 2009/10 | record too short for a trend |
| Caesar et al. (2018) | sea surface temperature since 1870 | −3 ± 1 Sv since 1950 | conversion 3.8 Sv per K comes from models |
| Ditlevsen and Ditlevsen (2023) | the same region, statistics | collapse about 2057 | extrapolates a model equation; assumes the index represents the flow |
| van Westen et al. (2024) | long model run | tipping exists in a full model; sign of $F_\text{ovS}$ as warning | fresh water beyond realistic amounts |

Read them in this order. From top to bottom the claims become stronger and the distance from direct measurement larger. That is no reproach; it is what one has to know before quoting.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Atlantic Meridional Overturning Circulation]], [[Stommel Two-Box Model]], [[Residual Overturning]], [[Abyssal Recipe]] · **Leads to:** decadal variability (GC28), warming (GC31) · **Concepts:** [[Sandstrom Theorem]], [[Salt-Advection Feedback]], [[Critical Slowing Down]].

## Summary
> [!summary] Cheat sheet
> - Surface cooling alone does no steady work; 0.4 TW of stirring, or wind in the Southern Ocean, keep the overturning going.
> - 18 Sv NADW and 29 Sv bottom water are interlocked; 30 Sv rise by mixing in the Indo-Pacific.
> - 17.0 ± 4.4 Sv at 26° N; 1 PW.
> - Decline this century very likely; date of collapse unknown.

## Practice
1. In (GC24.1) set $\kappa=0$ and $K=0$. How does the northern sinking depend on $\tau$? On $c$? Interpret.
2. Greenland loses 280 Gt of ice a year. Convert to Sv and compare with the thresholds 0.1–0.5 Sv of the models.
3. How many years of measurements with a standard deviation of 4.4 Sv (daily to monthly values, say 12 independent values a year) are needed to detect a trend of −0.5 Sv per decade?
4. Why does an increase of variance alone not prove an approach to a threshold?

> [!example]- Solutions
> 1. North = $\tau L_x/\rho f$: determined by the wind alone. $c$ changes only $D$: with hindered sinking the warm layer deepens until the same amount sinks.
> 2. $2.8\times10^{14}/3.16\times10^7=8.9\times10^6$ kg s⁻¹ = 0.009 Sv. Ten times less than 0.1 Sv; but accumulating, and concentrated in sensitive places.
> 3. Error of a trend from $n$ values over $T$ years: $\sigma\sqrt{12/n}/T$. $n=12T$: $4.4/T^{3/2}$ per year $<0.025$ (for 2 σ): $T\approx31$ years. RAPID has twenty.
> 4. The noise itself (weather forcing) may have become stronger, or the measurement method may have changed: early sea temperatures are sparser.

### Longer problems
1. In (GC24.D1): $q_0=30$ Sv, $F/F_c=0.75$. The stable and unstable flow?
2. How much heat does an overturning of 17 Sv carry with a contrast of 15 K? What changes with −30 %?
3. Greenland now loses 270 Gt a year. In Sv? In hosing experiments 0.1–0.5 Sv are used. How many times as much?

> [!example]- Solutions to the longer problems
> **1.** $15(1\pm0.5)$: 22.5 and 7.5 Sv. A disturbance that pushes it below 7.5 Sv tips it, although $F$ is subcritical.
>
> **2.** $17\times10^6\times4.1\times10^6\times15=1.05$ PW; −0.31 PW: on the $2\times10^{13}$ m² of the northern North Atlantic −16 W m⁻²; that is the 'cold blob', which counteracts global warming there.
>
> **3.** $2.7\times10^{11}$ m³/3.16×10⁷ s = 0.0085 Sv: 12–60 times. Note that Arctic rivers and rain contribute more, and that the *place* matters.

### Problems on the book sections
1. Water at the freezing point has salinity 34.9. By how much is it heavier than the same water at 3 °C, and which salinity change gives the same?

> [!example]- Solutions
> **1.** About 0.3 kg m⁻³; 0.37. In cold water salt decides.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §1 drivers, energy numbers | Kuhlbrodt et al. 2007, *Rev. Geophys.* 45, RG2001 (§§1–3) |
| §3 pathways, transports, heat | Talley 2013, *Oceanography* 26(1), 80 |
| §3 observations | Frajka-Williams et al. 2019, *Front. Mar. Sci.* 6:260 |
| §4 | Weijer et al. 2019, *JGR Oceans* 124, 5336 (abstract, §1) |
| §5 | Caesar et al. 2018, *Nature* 556 (abstract, introduction); Ditlevsen & Ditlevsen 2023 and van Westen et al. 2024 in their arXiv versions; IPCC AR6 WGI Ch. 9 summary |
| (GC24.1), early-warning theory, last-glacial monsoons, 280 Gt a year | general knowledge; Gnanadesikan 1999 not read (cited in Talley) |
| Figure, tests | `scripts/fig_gc24.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Atlantic salinity, land bridge, heat transport, competition of regions | Tomczak & Godfrey, ch. 18, pp. 313–327, and ch. 7, pp. 88–92 (runoff 0.2 Sv, Greenland Sea convection cycle); density limit computed here with the equation of state in `scripts/gc_seawater.py`; notes on sinking at boundaries, stationary waves and the 1970 event are general knowledge (see GC08 and *Reading the papers*) |

The published version of the Ditlevsen paper gives slightly different dates than the preprint used here; check before quoting.
