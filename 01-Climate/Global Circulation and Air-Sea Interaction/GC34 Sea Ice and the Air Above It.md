---
title: GC34 Sea Ice and the Air Above It
aliases: [GC34, Sea ice chapter, Arctic amplification chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC34
part: G
by: [paper, own-notes]
status: draft
prereq: ["[[GC01 Energy In, Energy Moved, Energy Out]]", "[[GC23 The Southern Ocean]]", "[[CL21 Thermohaline Circulation Water Masses and Sea Ice]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC34 · Sea Ice and the Air Above It

◀ [[GC33 Low Clouds over Cool Water]] · [[Global Circulation - Course Map|Course Map]] · [[GC35 The Tropical Atlantic]] ▶

> [!key] After this chapter you can
> - say what a metre of ice does to the exchange between sea and air,
> - run the yearly cycle of ice thickness from one equation, and reproduce a published result,
> - explain why summer ice disappears *gradually* although its loss amplifies warming, and why winter ice might not,
> - explain why the Arctic warms most in *winter*, although the ice–albedo effect works in summer.

GC23 derived how ice grows (Stefan's law). CL21 told what its salt does to the deep sea. Here we look the other way, up: at the air which the ice cuts off from a warm ocean.

## 1. A lid with cracks
Below the ice the water is at −1.8 °C, all winter. Above, the air can be at −30 °C. Two bodies with 28 K of difference, a few steps apart.

| Surface | Heat flux upward (W m⁻²) |
|---|---|
| ice, 3 m | 19 |
| ice, 1 m | 56 |
| ice, 0.2 m | 280 |
| open water | several hundred |

The first three rows are $k\,\Delta T/h$ with $k=2$ W m⁻¹ K⁻¹ and the surface as cold as the air. They overestimate, since the surface of thin ice is warmer than the air, but the message holds: **a few per cent of open cracks transport as much heat as all the thick ice around them**. The mean thickness tells little. What counts is how much of the area is thin.

And a second message: ice is a *thermostat for itself*. Where it is thin, much heat escapes, and new ice grows quickly. Keep this in mind; it will decide the fate of the summer ice.

## 2. The whole year in one variable
Eisenman and Wettlaufer (2009) describe the central Arctic by a single number $E$, the energy per area relative to water at the freezing point:
$$E=\begin{cases}-L_i\,h & \text{ice of thickness }h\\[2pt] c_wH\,T & \text{open mixed layer, warmer than freezing by }T\end{cases}\tag{GC34.1}$$
*Why one number is enough:* you cannot have thick ice on warm water. Heat first melts, then warms. $E$ runs through zero.

> [!derivation] The balance
> $$\boxed{\frac{dE}{dt}=[1-\alpha(E)]\,F_S(t)-F_0(t)+\Delta F_0-F_T(t)\,T+F_B+v_0\,R(-E)}\tag{GC34.2}$$
> **Sunlight** $F_S$ is 310 W m⁻² in June and zero from November to February. The albedo $\alpha$ is 0.68 over ice, 0.2 over water, with a smooth change around half a metre.
> **Longwave loss** $F_0+F_TT$, linear in the surface temperature. It includes what the air sends back and what the winds bring from the south.
> **Extra heating** $\Delta F_0$: the knob for climate change.
> **From below** $F_B=2$ W m⁻². **Export:** the wind drives 10 % of the ice out each year through Fram Strait, $v_0=0.1$ yr⁻¹; $R(x)=x$ if positive, else 0.
>
> **The surface temperature** has three regimes:
> - *Melting ice:* $T=0$, all surplus goes into melting.
> - *Cold ice:* what is conducted up must be radiated away. $-k\,T/h=F_0+F_TT-(1-\alpha)F_S$, hence
> $$T=-\frac{F_0-(1-\alpha)F_S}{F_T+k/h}.\tag{GC34.3}$$
> - *Water:* $T=E/(c_wH)$.

Look at (GC34.3), then insert it in the loss: ice loses $F_0-(1-\alpha)F_S$ times $\dfrac{k/h}{F_T+k/h}$. For thick ice ($h\to\infty$) this factor goes to zero: the surface gets so cold that it hardly radiates, and growth stops. For thin ice it goes to one. The *crossover* is at $h=k/F_T=2/2.8=0.7$ m. Below that thickness the ice hardly hinders the loss.

> [!example] Checking the published result
> With the monthly values of their Table S1 I integrated (GC34.2) until each year repeated the last.
> - $\Delta F_0=0$: ice between 2.7 and 3.4 m all year.
> - $+15$ W m⁻²: 1.1 to 2.2 m (the paper states 0.9 to 2.2).
> - $+22$: ice-free for 168 days, 1.3 m in spring.
> - $+23$ and more: no ice at all, water between 3 and 11 °C.
>
> The small differences come from the rounded table and from interpolating between months. The order of events and the thresholds are the same.

![[fig_gc34.png|1000]]
*Figure GC34.1. Left: one year of ice thickness (below zero) and water temperature (above zero) for four strengths of heating. Middle: yearly maximum and minimum of $E$ against heating, started cold (blue) and warm (orange). Right: the same without the fast growth of thin ice. Script `gc_borderlands.py --fig`; equations and table of Eisenman and Wettlaufer 2009.*

## 3. Two transitions, only one cliff
The middle panel holds the chapter. Increase the heating slowly.

**First, summer ice goes, smoothly.** At +21 the minimum touches zero, then an ice-free season opens and lengthens. No jump. If you cool again, the ice returns on the same path.

**Then winter ice goes, all at once.** At +23 the blue branch ends. The only solution left is an ocean open all year. And the way back is different: the open ocean survives cooling down to +16. *Hysteresis.*

Everyone expected it the other way round. The summer ice was thought to be in danger of "tipping", because open water absorbs sunlight. Is the feedback weaker in summer? No. The paper points out that the first months to lose ice (around September) and the last (around March and April) receive *similar* sunlight. The albedo feedback is about equally strong in both transitions.

The difference is the **stabiliser**:

> [!derivation] Why summer ice does not tip
> **1.** Remove a little ice in summer. Open water absorbs more. In autumn the sea is warmer and freezes later.
> **2.** But by January there is thin ice where there used to be thick ice, and thin ice loses heat faster, (GC34.3). It catches up.
> **3.** A disturbance $\delta E$ in one year leaves $s\,\delta E$ in the next. In my runs $s=0.67$ today and about 0.5 to 0.65 with thinner ice: well below one. *Half of an anomaly is forgotten within one or two winters.*
> **4.** Take away the winter with ice, and the thin-ice brake is gone. Open water has only the weak brake $F_TT$. Now the albedo feedback wins.

The right panel is the proof by omission. Replace the growth law by a linear one (their equation 5). Now *no* seasonally ice-free state is stable, and the jump goes directly from ice all year to none, with an enormous range of double solutions, from +16 to +42. **The brake is not radiation or cloud. It is the conductivity of ice.**

The IPCC (2021) agrees with the first half, with high confidence: there is no tipping point for summer sea ice; its loss follows temperature with little delay and would be reversible within decades. Winter ice, in comprehensive models, declines faster per degree as it retreats, but reversibly, which is milder than the cliff of the simple model.

> [!pitfall] "No tipping point" is not good news
> It says that the ice will not *run away by itself*. It also says that nothing is stored for later: each tonne counts now. See §5.

## 4. Why most warming comes in the dark
The Arctic warms faster than the globe: about two to three times in most accounts, nearly four times over the four decades from 1980 in the data analysis of Rantanen and colleagues. (The ratio depends on the period and on where the Arctic begins.) The strongest warming is in winter, the weakest in summer. If the reason is "less ice, more sun absorbed", why is summer so calm?

> [!derivation] Summer income, winter expenses
> **1.** A square metre loses its ice cover one June earlier than usual. Extra absorption: $(0.68-0.2)\times310=150$ W m⁻², for 30 days: 390 MJ.
> **2.** Where does it go? Into melting: 390 MJ melt 1.3 m of ice. Or into the mixed layer: 390 MJ warm 40 m of water by 2.3 K. In *both* cases the air stays near zero. Melting ice pins it at 0 °C.
> **3.** In October the Sun is gone. The heat must leave before ice can form. Released over 60 days: **75 W m⁻²** into an atmosphere that receives no sun.
> **4.** So the summer's surplus appears as warm air in autumn and winter, and the later ice is thinner and leaks more until spring.

The sea works as an accountant: income booked in June, paid out in November. Taylor and colleagues call this one of five concepts behind the amplification. Here are all five, with the reason why each works better in the Arctic than elsewhere:

1. **Positive feedbacks are stronger there.** Albedo, vapour, clouds in winter.
2. **The heat stays near the ground.** Over ice the air is coldest at the bottom, stable, hardly mixed. Heating of 5 W m⁻² for a month, confined to 300 m, would be worth 33 K if nothing were lost; in the tropics the same heat is spread by convection over 15 km. (In reality the loss increases long before.) In the tropics warming is *top-heavy* and radiates well; in the Arctic it is *bottom-heavy*, invisible from space. The lapse-rate feedback changes its sign.
3. **Seasonal transfer** by the sea, as derived.
4. **More moisture from the south.** §6.
5. **Remote warming switches on local feedbacks.** In several experiments with models, half or more of Arctic warming originates outside the Arctic.

A sixth, small contribution: **cold surfaces radiate badly.** $4\sigma T^3$ is 6.1 W m⁻² K⁻¹ at 300 K and 3.8 at 255 K. The same surplus needs 1.6 times as much warming.

> [!connection] Amplification without any ice
> Models without sea ice also amplify, only less (Taylor et al., referring to Alexeev and to Hall). A moister atmosphere moves more energy poleward (GC31). So "ice–albedo feedback" is an incomplete answer in an exam. The complete one is: *a coupled process of sea, ice and air through the seasons.*

## 5. Three square metres
Notz and Stroeve plotted September ice area, averaged over 30 years, against the total of CO₂ ever emitted. A straight line:
$$\boxed{\Delta A_{ice}\approx-3.0\pm0.3\ \mathrm{m^2}\ \text{per tonne of CO}_2}\tag{GC34.4}$$

> [!derivation] Why a line?
> **1.** At the ice edge, in the yearly mean, gains equal losses. More greenhouse gas adds longwave income $\delta F$.
> **2.** The edge is always at the freezing point, so the loss there does *not* change. The surplus must be cancelled by *less sunlight*: the edge moves north until $(1-\alpha)\,\delta F_S=-\delta F$.
> **3.** Yearly sunshine at the top of the atmosphere falls toward the pole in almost the same way as the area inside a latitude circle. So area lost is proportional to $\delta F$.
> **4.** Forcing grows with the *logarithm* of the concentration, but the later tonnes stay in the air in a larger share, since the ocean takes up less. The two bends nearly cancel (GC19): $\delta F\propto$ total emissions.

> [!example] Using it
> - *A person* with 5 t a year: 15 m² of September ice, the floor of a room, every year.
> - *The world*, 40 Gt a year: 0.12 million km² a year, more than a million per decade.
> - *The rest:* about 3 million km² above the "practically ice-free" limit of 1 million: 1000 Gt from 2016 on. The IPCC later: likely ice-free in at least one September before 2050 in all scenarios.

Climate models of that generation showed only 1.75 m² per tonne on average. When a simple line from observations and a set of large models disagree by almost a factor of two, both deserve suspicion. The authors look for the reason in too little increase of longwave radiation in the models.

## 6. Two kinds of winter day
The Arctic winter has no typical day. Taylor et al. describe two states:

- **Clear.** The surface loses about 40 W m⁻² net. The coldest air lies at the ground, 10 to 15 K colder than a few hundred metres up.
- **Cloudy.** A thin cloud of liquid drops, still unfrozen at −20 °C. It radiates like the surface; the loss is near zero, the inversion is weak and sits above the cloud.

A place is in one state or the other, seldom between. A change from clear to cloudy raises the surface temperature by some ten degrees within hours.

What decides? The arrival of moist air from the south. It cools over the ice, a cloud forms, lives for some days, turns to snow, and the sky clears: *air-mass transformation*. So the mean temperature of the winter is $T=pT_{cloudy}+(1-p)T_{clear}$: **a few more storms that enter the Arctic change the mean, without any day being warmer than before in its class.**

Moist air works three times over (the "water-vapour triple effect"): it condenses and releases heat, the vapour itself is a greenhouse gas, and the cloud is another. That is why a gram of vapour brought north counts more than the same energy as warm dry air. It also explains a puzzle in the literature: the total energy transport into the Arctic hardly grows in models with much amplification, since more moist transport is offset by less dry transport. In joules they cancel, at the ground they do not.

## 7. The other pole
Around Antarctica the ice behaved differently: no significant trend from 1979 to 2020 in the yearly mean, a maximum in 2014, then a rapid fall to a minimum in 2017 (IPCC). Why?

| | Arctic | Antarctic |
|---|---|---|
| Geography | sea ringed by land | land ringed by sea |
| Ice in summer | much survived, until recently | little survives |
| What limits the edge | sunlight, coasts | wind and warm water |
| Trend | loss in all months | regional, tied to wind |

In the south the wind pushes the ice outward into water where it melts. A shift of the wind changes the area without any warming. And the deep water is *warmer* than the surface (GC23): everything that mixes it up melts ice, everything that adds fresh water on top protects it. The ice is a matter of ocean layers more than of sunshine, and trends there have been hard to simulate. The strong losses since 2016 may mark a new regime; that is under study and I have not read enough to say more.

## Going deeper I · Is it the ice or the weather?
September area jumps up and down by half a million km² from one year to the next. How long a record is needed to see the trend?

> [!derivation] Signal and noise
> Standard error of a trend from $n$ years with independent noise $\sigma$: $\;\sigma_b=\sigma\sqrt{12/n^3}$.
> Signal 0.12 million km² a year × (loss at 3 m² per tonne), $\sigma=0.5$. For $b=2\sigma_b$: $n^3=12\,(2\times0.5/0.12)^2=830$: $n=9.4$ years.

Nine years suffice to *detect*. But a decade without decline is also easily possible: for ten years the probability that the fitted trend is $\ge0$ is about 1.5 %, and there are many ten-year windows to choose from. After the record low of 2012 there was such a pause. It says nothing against (GC34.4). IPCC authors estimate that 30 to 50 % of the summer loss since 1979 may come from internal variability, adding that this may be too much, since the models vary too strongly and react too weakly.

## Going deeper II · How the ice moves
Ice drifts. A rule from the time of Nansen: about 2 % of the wind speed, turned to the right by 20 to 40°. Balance of forces, steady, thin ice: wind stress = water stress + Coriolis,
$$\rho_aC_aU^2=\rho_wC_wu^2\ \Rightarrow\ \frac uU=\sqrt{\frac{\rho_aC_a}{\rho_wC_w}}=\sqrt{\frac{1.3\times1.5\times10^{-3}}{1028\times5.5\times10^{-3}}}=0.019 .\tag{GC34.5}$$
Thick, closed ice resists with internal forces and moves more slowly. That explains an observation: Arctic ice drifts *faster* now, although winds have hardly changed (IPCC): it has become thin and loose. Faster drift means more export through Fram Strait and more cracks, so more open water in winter and more new ice. A second brake and a second accelerator, both at once.

## Going deeper III · Does it reach us?
Less temperature contrast means weaker westerlies at low level (thermal wind, GC02). Do jets then meander more, with more cold spells in Europe and America? The review of Cohen and colleagues (2020) has the honest title "Divergent consensuses": observational studies tend to say yes, model studies mostly no or weakly. Three reasons for caution, all from earlier chapters:

1. Contrast *decreases* near the ground and *increases* aloft: tug of war (GC31).
2. Winters are noisy; forty of them are a short record (GC28).
3. A wavy jet *brings* warm air north. Correlation between a warm Arctic and cold continents can run from the jet to the Arctic (GC25, the order of cause).

## Reading the papers
**Eisenman and Wettlaufer (2009).** Five pages, one equation, one surprising result. Two lessons in craft. *First:* they build a version of the model with one effect removed, and show that the conclusion flips; that is how one proves which mechanism is responsible. *Second:* they publish every parameter in one table. Seventeen years later this chapter could repeat their Figures 2 and 3 in a second of computing time.

**Taylor et al. (2022).** Thirty pages, for looking things up. The historical section is worth reading for itself: Arrhenius had the idea in 1896, the numbers came with Manabe and Wetherald in 1975, the season with Manabe and Stouffer in 1980, and most of it was right before there were observations.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: One year of sea ice
> The Arctic Ocean as a single number: thickness of ice or warmth of water.
>
> **Try:** Raise the heating step by step from 0, starting from ice: at 22 W/m² September is ice-free but winter ice returns; at 24 it is gone for good. Now tick 'start from open water' and go back: the ice does not return before 15.5. Finally switch off 'thin ice grows faster': there is no longer any heating at which ice disappears only in summer.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_sea_ice_year.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_sea_ice_year.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter
> [!abstract] Links
> **Builds on:** [[Sea Ice Growth (Stefan's Law)]], [[Ice Line Instability]] (where the ice *does* tip: a planet without seasons and thickness), [[Ice-Albedo Feedback]], [[GC01 Energy In, Energy Moved, Energy Out]] · **Leads to:** [[GC36 The Circulation in Past Climates]] (sea ice in abrupt changes) · **Concepts:** [[Polar Amplification]], [[Sea Ice Insulation Feedback]], [[Seasonally Ice-Free State]], [[Arctic Air-Mass Transformation]], [[Sea Ice]]

## Summary
- Ice insulates. Below about 0.7 m it hardly does, and new ice grows fast. This is the stabilising effect.
- One equation for the energy $E$, (GC34.2), gives the seasonal cycle and its fate under warming.
- Summer ice disappears gradually and reversibly; the loss of the last winter ice can be a jump with hysteresis in simple models.
- Amplification is largest in autumn and winter: heat absorbed in summer is released when the Sun is gone, into a shallow stable layer.
- Three square metres of September ice per tonne of CO₂.
- In the south, wind and ocean layers matter more than sunlight.

## Practice
1. At which thickness does the ice halve the heat loss in (GC34.3)?
2. A flight to another continent causes 2 t of CO₂. How much September ice?
3. An anomaly of 0.5 m of thickness in one year; $s=0.67$. What remains after three years?
4. Winter with 30 % cloudy days at −18 °C and 70 % clear at −32 °C. By how much does the mean rise if the share of cloudy days grows to 40 %?
5. Why does an ice-free *September* have little direct effect on the radiation budget, compared with an ice-free June?

> [!example]- Solutions
> 1. Factor $\frac{k/h}{F_T+k/h}=\frac12$: $h=k/F_T=0.7$ m.
> 2. 6 m².
> 3. $0.67^3=0.30$: 15 cm.
> 4. $0.1\times14=1.4$ K.
> 5. $F_S$: 59 W m⁻² in September, 310 in June. The factor is five.

### Longer problems
1. Thin-ice limit: let ice start from zero in October with net loss $F_0=85$ W m⁻² constant, no sun, $F_T=2.8$. Derive $h(t)$ and compute it after 180 days. Compare with Stefan's law for a fixed surface temperature.
2. From the model: an ocean ice-free all year needs how much cooling to freeze again if it became ice-free at +23 and refreezes at +16 W m⁻²? In CO₂, if $\Delta F_0=5.35\ln(C/C_0)$ and nothing else changed?

> [!example]- Solutions to the longer problems
> **1.** $L\dot h=F_0\dfrac{k/h}{F_T+k/h}=\dfrac{F_0k}{F_Th+k}$. Integrate: $\tfrac12F_Th^2+kh=F_0kt/L$. With $L=3\times10^8$: right side $85\times2\times1.555\times10^7/3\times10^8=8.8$. $1.4h^2+2h-8.8=0$: $h=1.9$ m. Stefan with a surface fixed at −30 °C (the value $-F_0/F_T$): $h=\sqrt{2\times2\times30\times1.555\times10^7/3\times10^8}=2.5$ m: too much, since a real surface over thin ice is not that cold.
>
> **2.** 7 W m⁻²: $C$ must fall by the factor $e^{7/5.35}=3.7$. (Local surface forcing and global CO₂ forcing are not the same thing; the exercise shows only what hysteresis means.)

## Provenance
| Part | Source (read for this note) |
|---|---|
| Model, table of parameters, two transitions, explanation | Eisenman & Wettlaufer 2009, *PNAS* 106, 28 (arXiv 0812.4777), text and supplement read; integrations own, `scripts/gc_borderlands.py` |
| Five concepts, season, two winter states, triple effect, history | Taylor et al. 2022, *Front. Earth Sci.* 9:758361, pp. 1–8 and 11–22 read; studies cited there not read |
| Almost four times the global rate | Rantanen et al. 2022, *Commun. Earth Environ.*; abstract and first pages of the 2021 **preprint** read |
| 3 m² per tonne and its explanation | Notz & Stroeve 2016, *Science* 354, 747 (author's version), pp. 1–4 |
| No tipping point, before 2050, internal variability, drift, Antarctic record | IPCC AR6 WGI ch. 9, §§9.3.1–9.3.2, report pp. 1248–1252 |
| Debate on mid-latitudes | Cohen et al. 2020 (as used in GC31) |
| Fluxes through ice, seasonal ledger, Planck numbers, trend detection, drift ratio | own estimates with standard constants |
| Drift rule and turning angle; comparison table of the poles | general knowledge, with the IPCC pages above |
