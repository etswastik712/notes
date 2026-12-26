---
title: GC26 ENSO Dynamics
aliases: [GC26, ENSO dynamics chapter, Recharge oscillator chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC26
part: E
by: [paper, own-notes]
status: draft
prereq: ["[[GC10 Equatorial Waves]]", "[[GC11 The Gill Response and the Walker Circulation]]", "[[CL20 ENSO and the Walker Circulation]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC26 · ENSO Dynamics

◀ [[GC25 Stochastic Climate and Local Air-Sea Coupling]] · [[Global Circulation - Course Map|Course Map]] · [[GC27 The Indian Ocean]] ▶

> [!key] After this chapter you can
> - derive the period of El Niño from two equations,
> - read the cycle as filling and emptying of the equatorial warm water,
> - explain why events peak at Christmas and why forecasts fail in spring,
> - describe the diversity of events, and what is expected under warming.

[[CL20 ENSO and the Walker Circulation|CL20]] describes the phenomenon, [[CL29 The Ocean's Ledger VI - Slow Swings and the Ocean's Memory for Carbon|CL29]] tells why the east warms and why it comes back. Here we make it into a calculation.

## 1. Three ways to warm the east
SST in the eastern Pacific changes if warm water is moved or if less cold water comes up. A budget of the mixed layer names the feedbacks:

1. **Thermocline feedback.** Weaker trades → thermocline deeper in the east → water coming up is warmer.
2. **Zonal advective feedback.** Weaker trades → currents carry the edge of the warm pool east. Dominant in the *central* Pacific, where the temperature gradient is large.
3. **Ekman feedback.** Weaker trades → less upwelling.
4. **Damping.** A warmer sea loses more heat and gets more cloud; mean currents carry the anomaly away.

The sum, a growth rate, is called the Bjerknes index $R$. If $R>0$, disturbances grow by themselves.

## 2. The recharge oscillator
> [!derivation] Two equations
> $T$: temperature anomaly in the east. $h$: anomaly of thermocline depth *averaged over the whole equator*, i.e. the amount of warm water.
> $$\boxed{\frac{dT}{dt}=RT+Fh,\qquad\frac{dh}{dt}=-\epsilon h-\alpha T}\tag{GC26.1}$$
> **First equation.** A deep thermocline makes upwelling water warm ($F$).
> **Second equation: why does warmth in the east *empty* the equator?** El Niño brings westerly wind anomalies in the central Pacific, strongest at the equator and weaker to both sides. Its curl, by Sverdrup balance (GC21.1), drives warm water *poleward* on both sides. Slowly, as Rossby waves need time to carry the message. During La Niña the opposite happens: strong trades fill the equator.
> **Period.** Try $e^{\sigma t}$: $\sigma=\frac{R-\epsilon}{2}\pm\sqrt{\left(\frac{R+\epsilon}2\right)^2-F\alpha}$. If $F\alpha$ is large, an oscillation:
> $$\text{period}\approx\frac{2\pi}{\sqrt{F\alpha-(R+\epsilon)^2/4}} .$$
> $F=0.15$ (K per 10 m per month), $\alpha=0.13$: **3.8 years**. The growth $(R-\epsilon)/2$ hardly affects the period.

> [!intuition] A cistern that empties itself
> The trades fill warm water into the equatorial Pacific for years. When it is full, any push will do: the thermocline in the east is deep, warming finds no resistance. El Niño runs and *by running* drains the tank. At its peak $h$ passes through zero; the discharge continues, overshoots, and leaves an empty tank: La Niña. $h$ runs ahead of $T$ by a quarter period. **Warm water is therefore the best early sign**: in the review literature, it leads the temperature by 6 to 9 months.

![[fig_gc26_enso.png|980]]
*Figure GC26.1. Model (GC26.1) with a seasonal growth rate, random wind events (stronger when it is already warm) and round-number coefficients. (b) Dots: months; line: without noise. (c) Skill of the best linear forecast from $T$ and $h$. Script `fig_gc26.py`.*

**Delay or recharge?** The delayed oscillator of CL29 follows single waves to the western boundary and back; the recharge oscillator looks only at the sum. They are two descriptions of one process: equatorial waves adjust the basin within a year.

## 3. Is it unstable, or kept going by noise?
In (GC26.1) with $R<\epsilon$ every swing dies out. Then random **westerly wind events** (weeks of west wind over the warm pool, partly from the MJO, GC14) keep it alive. Timmermann et al. (2018) locate the real Pacific near the threshold: "not far away from criticality", so that it is easily excited, in changing ways. That explains irregularity: 2–7 years, no two events alike.

> [!derivation] Why El Niño is stronger than La Niña
> Observed temperatures are skewed: warm extremes are greater. In the model this appears if the noise grows with warmth: during El Niño the warm pool's edge moves east, and with it the region where wind bursts occur. (Multiplicative noise; model skewness 0.3.) Another nonlinearity: convection responds only above about 27.5 °C (GC11); cooling an already dry place removes no rain.
> Counterpart: La Niña lasts longer, often two or three years. After a strong El Niño the tank is empty and a cold winter follows (68 % in the model), but recharging proceeds slowly.

## 4. Why Christmas?
> [!derivation] Seasonal gate
> The growth rate $R$ depends on the season. In late summer and autumn the east is coldest, the thermocline near the surface, the ITCZ close enough to respond: coupling strong. In spring the sea is warm everywhere, the trades weak: coupling weak. An anomaly therefore grows from June to November, *peaks when the growth ends* (December), and decays by spring. In addition the westerly anomalies move south of the equator in winter and lose their hold on the equatorial thermocline.
> Model: variance largest in December, least in May.

**The spring predictability barrier.** Look at figure (c). A forecast started in February has to pass the season of small signals (May), when noise decides; correlation falls to 0.65. Started in July, when growth is on its way: 0.8 after six months. In reality: heat content was favourable in early 2012, 2014 and 2017, and no big event followed.

> [!pitfall] The barrier is not a failure of computers
> It is a property of signal-to-noise. In my idealised model all equations are known and the forecaster is perfect; the barrier is still there. But it is not absolute: warm-water volume does tell something across the spring.

## 5. Two flavours
| | Eastern Pacific (EP) | Central Pacific (CP) |
|---|---|---|
| example | 1997/98 | 2004/05 |
| leading feedback | thermocline | zonal advection |
| wind anomaly | across the basin | local, west |
| heat discharge | strong → La Niña likely | weak |
| tendency | about 4 years | about 2 years |

The two are ends of a continuum; 1991/92 and 2015/16 were mixed. For a country this matters: rain anomalies follow the position of the warmth. For India a central Pacific warming is more harmful than one off Peru, since the sinking branch then lies over South Asia (general knowledge).

## 6. The world answers back
Cai et al. (2019) collect evidence that ENSO is not only a Pacific affair:
- El Niño warms the Indian Ocean basin (GC27), which then *ends* El Niño faster through easterlies over the western Pacific.
- The North Tropical Atlantic warms in the following spring and sends the Pacific towards La Niña.
- An Atlantic Niño in summer tends to be followed by a Pacific La Niña half a year later.
- Experiments with the Atlantic temperatures prescribed: about a quarter of Indo-Pacific variance.

So the other basins act as a delayed *negative* feedback; without them ENSO would be stronger and slower.

## 7. Under global warming
> [!verify] What is robust?
> - **Amplitude of temperature:** AR6, Chapter 8: it "will not substantially change during the 21st century" (*high confidence*).
> - **Rain:** ENSO-related variability of rainfall increases significantly in the second half of the century, whatever temperature does. Reason: more water vapour for the same ascent, and a dry eastern Pacific that is nearer to the convection threshold.
> - **The mean state:** models warm the east faster ("El Niño-like"); observations for forty years show the opposite (GC11). As long as this is not understood, all projections of ENSO come with a question mark.

> [!example] Worked example 1 · how much heat is moved?
> $h$ falls by 15 m over a belt of 5° S–5° N ($1.1\times10^6$ m) and 15,000 km, with 10 K between warm and cold water: $1025\times4000\times10\times15\times1.65\times10^{13}\approx1\times10^{22}$ J, **10 ZJ**. This is roughly the heat all oceans gain in one year from global warming. Part of it goes to the air: years after El Niño are record years.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: The recharge oscillator of El Niño
> Two equations: temperature in the east, and the store of warm water along the equator.
>
> **Try:** Set wind bursts and seasonal gate to 0: every swing dies out and the plot on the right becomes a spiral with a period of 3.8 years. Raise the growth to 0.05: the swings grow without limit, a real ocean would need a brake. Return to −0.06 and give wind bursts of 0.2: irregular events, most of them peaking around the turn of the year when the seasonal gate is on.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_recharge.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_recharge.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · How the discharge really works
> [!derivation] Sverdrup transport off the equator
> **1.** El Niño's westerly wind anomaly: 0.03 N m⁻² on the equator, zero at 5° (about 500 km), 6000 km long.
> **2.** Curl north of the equator: $-\partial_y\tau_x=+0.03/5\times10^5=6\times10^{-8}$ N m⁻³. (GC21.1): $M_y/\rho=\text{curl}/\rho\beta=2.6$ m² s⁻¹, *northward*. Over 6000 km: **15 Sv**. In the south the mirror image.
> **3.** Together 30 Sv leave the belt 5° S–5° N ($1.65\times10^{13}$ m²): the warm layer thins by **5 m a month**. After four months 20 m, which corresponds to observation.
> **4.** But in the *east* the thermocline is deeper at the same time: the tilt adjusts within two months (Kelvin wave: 64 days for 15,000 km), the mean only within a year (Rossby waves: 190 days, several passages). **Fast tilt, slow volume**: this difference in speed is the whole secret of the oscillation. If both were equally fast, $T$ and $h$ would be in phase and there would be no cycle.

## Going deeper II · The delayed oscillator compared
> [!derivation] One equation with memory
> Follow only the waves: $\dot T=aT(t)-bT(t-\delta)-cT^3$. $a$: Bjerknes growth. $b$: the Rossby wave which returns as a cooling Kelvin wave after the delay $\delta$. The cubic term limits.
> - Oscillation needs $b$ and $\delta$ large enough. With $a=0.18$, $b=0.20$ per month: $\delta=3$ months: no oscillation; 6 months: period **38 months**; 8 months: 33.
> - So the period is *four to six times the delay*, not twice. During growth the delayed signal must first catch up with the larger present one.
>
> Difficulty: observations show that reflections at the western boundary are weak, and that events often end without a clear returning wave. The recharge form needs only the sum. Both models have the same linear solutions near the threshold.

## Going deeper III · Forecasting in practice
1. **Persistence** of the anomaly. Good from summer to winter, useless across spring.
2. **Statistics** with warm-water volume, wind, neighbouring oceans.
3. **Coupled models**, 20–50 runs each. Between them and good statistics little difference on average; models win for strong events.

> [!example] Worked example 2 · reading a plume
> July: Niño-3.4 = +0.7 K; 50 runs give for December a mean of +1.4 with a spread of 0.6. Assuming a normal distribution: probability above +0.5: 93 %; above +2.0 ("very strong"): 16 %. A newspaper headline "super El Niño expected" would then be wrong in five of six cases; "El Niño almost certain" right.

**What threatens India?** Of the strongest El Niños some brought drought (1972, 1982, 1987, 2009, 2015), some not (1997). The probability of a deficient monsoon rises from about 15 to 40–50 % (from memory of the literature; check before quoting). That is a large change in the odds and still not a forecast for one year.

> [!derivation] Why rain variability increases when SST variability does not
> Rain in the central Pacific $P\approx aq\,\max(0,T-T_c)$, with a threshold $T_c$ which rises with the tropical mean.
> **1.** Same anomaly, +7 % per K in $q$: +20 % rain at 3 K.
> **2.** If the *east warms more* than the tropical mean, $T-T_c$ rises: the threshold is crossed more often. A dry region 1.5 K below threshold needs an El Niño of 1.5 K; if the gap shrinks to 1.0 K, for a Gaussian spread of 0.8 K the frequency rises from 3 % to 11 %: *more than threefold*.
> This is why "extreme El Niños" (by rain) may become more frequent even with unchanged temperature variability, and why the result depends on the disputed pattern of mean warming.

> [!intuition] The world's largest natural experiment
> Every few years nature shifts 300 W m⁻² of heating by a quarter of the Earth's circumference. All of GC10–GC12, GC27 and GC29 is tested by it. If a theory of the tropics cannot explain the winter of 1997/98, it cannot be trusted with 2097.

## Going deeper IV · The hidden river under the equator
Below the westward surface current of the equatorial Pacific a current of 1 m s⁻¹ and more flows **east**, 200 m thick, 200–400 km wide, 14,000 km long. It was found by accident in 1952 when Townsend Cromwell fished for tuna with long lines, and the gear drifted the wrong way. (Buchanan had found its Atlantic counterpart in the 1880s, and it was forgotten.) It is the supply line of the cold tongue, and any theory of El Niño must contain it.

> [!derivation] Why east, against the wind?
> **1.** The trades push surface water west. It piles up: sea level at the Philippines is about **0.5 m** higher than at Central America.
> **2.** Beneath the wind-driven layer there is no stress, but the pressure gradient is still there: $g\,\partial_x\eta=9.8\times0.5/1.5\times10^7=3.3\times10^{-7}$ m s⁻².
> **3.** Anywhere else the water would turn aside until Coriolis balances the gradient. *At the equator $f=0$*: water simply runs downhill, to the east.
> **4.** Without friction it would reach 1.7 m s⁻¹ in 60 days. Observed: up to 1.5 m s⁻¹. Friction and mixing limit it.
> **5.** *Why is it on the equator, and stays there?* If the eastward current wanders to the north, $f>0$ deflects it to the right, south, back. To the south likewise. **The equator is a rail** for eastward currents. A westward current would be unstable by the same argument.

> [!derivation] Sea level is a map of the thermocline
> **1.** The deep water is at rest: no pressure gradient below the thermocline.
> **2.** Pressure at a depth below it: $\rho_s g(\eta+h)+\rho_dg(D-h)$. Constant in $x$:
> $$\frac{d\eta}{dx}=\frac{\Delta\rho}{\rho}\,\frac{dh}{dx}.\tag{GC26.B1}$$
> **3.** With $\Delta\rho/\rho=0.004$ half a metre of sea level corresponds to **120 m** of thermocline: 160–200 m deep in the west, 40–60 m in the east.
> **4.** Satellites measure $\eta$ within centimetres. One centimetre is 2.5 m of thermocline. This is why altimetry sees El Niño come (*Going deeper III*).

The core follows the thermocline up: 200 m deep in the west, 40 m or less at the Galápagos. Strong shear above and below the core mixes: the isotherms spread apart around it. The water comes mainly from the *southern* subtropics; tracers of bomb tests show a boundary at the equator. Water that left the surface of the subtropics ten years ago is upwelled off Galápagos today. A change of subtropical temperature may reach the cold tongue by this tunnel. That is one of the proposed sources of decadal changes in El Niño.

## Going deeper V · An El Niño, month by month
Rasmusson and Carpenter averaged the events between 1949 and 1976. Their calendar became the standard, and T&G follow it:

| Phase | Months | What happens |
|---|---|---|
| Antecedent | Aug–Oct, year before | trades *stronger* than normal, west especially high and warm |
| Onset | Nov–Jan | westerly wind bursts near New Guinea; rain moves toward the date line |
| Peak (coast) | Mar–May | Peru warm: the Kelvin wave has arrived |
| Transition | Aug–Oct | warming spreads to the centre; rain in the central Pacific |
| Mature | Dec–Feb | the largest anomalies in the central Pacific; the world notices |

> [!example] Checking the timing
> A mean layer of 150 m and $\Delta\rho/\rho=0.004$: $c=\sqrt{0.004\times9.8\times150}=2.4$ m s⁻¹; 15,000 km take **72 days**. Observed waves are 10–20 % faster, as the undercurrent carries them along. Westerly bursts in December → Peru warm in late February. ✓
> The Rossby wave goes back at a third of the speed near the equator, 215 days, and slower further away: 0.3 m s⁻¹ at 6°. Its reflection at the western boundary comes back as a Kelvin wave of opposite sign after most of a year: the end is already on the way (*Going deeper II*).

> [!verify] The calendar was a sample
> The composite describes events of 1949–76, which began at the coast. After 1977 most began in the *centre* and spread east, or reached the coast last. 1982/83 followed none of the rules, and was recognised only in autumn. "The typical El Niño" depends on the decades from which it is taken. Section 5's two flavours are part of the reason.

> [!connection] The fish were there first
> The oldest long series are not temperatures. Counts of guano birds and landings of anchovy off Peru document each event, and the anchovy collapse of 1972/73, El Niño *plus* overfishing, started the international programme that led to the moored array. Climate science owes the observing system in the Pacific to fish meal.

## Reading the papers
**Timmermann et al. (2018), *El Niño–Southern Oscillation complexity*.** The recharge oscillator of this chapter has *one* mode. The authors propose two:
| | quasi-quadrennial | quasi-biennial |
|---|---|---|
| Period | about 4 years | about 2 |
| Pattern | eastern Pacific | central Pacific |
| Favoured by | deep mean thermocline, weak trades | shallow thermocline, strong trades |
| Feedback | thermocline | (zonal) advection of warm water |

To these come triggers: westerly wind bursts, influences from the North and South Pacific, instability waves, other oceans, and the seasonal cycle, which locks events: start in spring, peak in winter, rapid end. The variety of El Niños then is the interplay of two slightly damped oscillators with irregular kicks. Asymmetry (El Niño stronger than La Niña) arises since kicks depend on the state: westerly bursts are more frequent when it is already warm.

**Cai et al. (2019), *Pantropical climate interactions*.** For decades the arrow went from the Pacific to the other oceans. This review collects the arrows *back*: the Indian Ocean's warming can speed up the end of El Niño and the change to La Niña; a warm north tropical Atlantic in spring can trigger a central Pacific event; decades with a warm Atlantic strengthen the Pacific trades. And the caveat: climate models have such large errors in the tropical Atlantic that they severely suppress these links. So projections of ENSO may lack an ingredient.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Bjerknes Feedback]], [[Delayed Oscillator]], [[Walker Circulation]], [[Sverdrup Balance]] · **Leads to:** [[GC27 The Indian Ocean]], [[GC28 Decadal Variability - NAO, PDO, AMV]], teleconnections (GC29) · **Concepts:** [[Recharge Oscillator]], [[Spring Predictability Barrier]], [[ENSO Diversity]], [[Westerly Wind Events]] · **Across subjects:** predator–prey equations, stochastic oscillators.

## Summary
> [!summary] Cheat sheet
> - $\dot T=RT+Fh$, $\dot h=-\epsilon h-\alpha T$; period $2\pi/\sqrt{F\alpha}$, about 4 years.
> - Warm-water volume leads by 6–9 months.
> - Seasonal growth: peak in December; noise in spring limits forecasts.
> - Warming: temperature amplitude uncertain, rain amplitude up.

## Practice
1. Solve (GC26.1) for $R=\epsilon=0$ with $T(0)=0$, $h(0)=h_0$. How large is the greatest warming? What does it depend on?
2. What happens to the period if the Pacific were half as wide? Argue with the travel time of waves.
3. In April you see a large $h$ and no anomaly of $T$. Which forecast do you make, with what caution?
4. Explain why the Atlantic has only a weak "Niño".

> [!example]- Solutions
> 1. $T=h_0\sqrt{F/\alpha}\,\sin(\sqrt{F\alpha}\,t)$: maximum $1.07\,h_0$ (10 m of extra depth give 1.1 K). The stock of warm water determines the strength.
> 2. Faster discharge ($\alpha$ larger): shorter period; and less room for wind anomalies, weaker coupling, more damping.
> 3. Increased odds of El Niño by winter, perhaps 60–70 % instead of 30; a cool spring wind can prevent it (2012, 2014, 2017).
> 4. Narrow basin, short fetch, faster adjustment; strong damping; growth season only in early summer.

### Longer problems
1. Warm-water volume +15 m averaged over the belt 5° S–5° N ($1.65\times10^{13}$ m²), 8 K warmer than the water beneath. Stored heat?
2. How much does El Niño warm the global mean? The ocean releases an extra 0.6 PW for 9 months; feedback 1.5 W m⁻² K⁻¹.
3. Damped oscillator: growth −1/(24 months), period 45 months. By which factor is the amplitude smaller after one cycle? What is the consequence for prediction?

> [!example]- Solutions to the longer problems
> **1.** $15\times1.65\times10^{13}\times4.1\times10^6\times8=8\times10^{21}$ J: 8 ZJ, about as much as the Earth gains in 7 months of imbalance at 0.87 W m⁻².
>
> **2.** $0.6\times10^{15}/5.1\times10^{14}=1.2$ W m⁻²; equilibrium 0.8 K, but the upper sea outside also takes up heat, and the time is short: observed 0.1–0.2 K.
>
> **3.** $e^{-45/24}=0.15$. After one cycle only 15 % remain: predictability is limited to about half a cycle, 1–2 years at best in exceptional cases (after strong events).

### Problems on the book sections
1. Sea level in the west falls by 25 cm during El Niño. How does the thermocline move there?
2. Why is there no undercurrent at 10° latitude although the pressure gradient is the same?

> [!example]- Solutions
> **1.** $0.25/0.004=62$ m upward.
>
> **2.** $f\ne0$: the gradient is balanced by a geostrophic flow *toward* the equator, $v=g\eta_x/f=3.3\times10^{-7}/2.5\times10^{-5}=1.3$ cm s⁻¹. That flow feeds the undercurrent.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Feedbacks, eq. (GC26.1), noise, seasonality, predictability, two types | Timmermann et al. 2018, *Nature* 559, 535 (accepted manuscript, §§1–7) |
| §6 interbasin links, lead of warm-water volume | Cai et al. 2019, *Science* 363, eaav4236 |
| §7 rain and amplitude | IPCC AR6 WGI, Ch. 8, §8.4.2.9.1 |
| Coefficients, skill, all model percentages, figure | `scripts/fig_gc26.py` (round numbers, not fitted) |
| Convection threshold, India and CP events | general knowledge |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Undercurrent: discovery, speed, depth, source, sea level difference | Tomczak & Godfrey, ch. 8, pp. 107–123; acceleration estimate computed here |
| Slope of sea level and thermocline | Randall 2004, §11.5, pp. 432–437 (eqs. 11.3–11.17), shortened here |
| Phases, waves, anchovy | Tomczak & Godfrey, ch. 19, pp. 331–340 (after Rasmusson & Carpenter 1982, not read); change after 1977 is general knowledge |
