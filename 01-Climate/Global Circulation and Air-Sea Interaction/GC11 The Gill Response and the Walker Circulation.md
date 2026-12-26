---
title: GC11 The Gill Response and the Walker Circulation
aliases: [GC11, Matsuno-Gill model chapter, Walker circulation chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC11
part: B
by: [paper, report, own-notes]
status: draft
prereq: ["[[GC10 Equatorial Waves]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC11 · The Gill Response and the Walker Circulation

◀ [[GC10 Equatorial Waves]] · [[Global Circulation - Course Map|Course Map]] · [[GC12 The Energetics of the ITCZ]] ▶

> [!key] After this chapter you can
> - explain why the tropical atmosphere cannot hold a temperature difference, so that **heating equals ascent**,
> - derive the wind field made by a patch of steady heating: **easterlies far to the east, a pair of cyclones to the west**,
> - build the [[Walker Circulation]] out of it, and close the loop with the ocean (**Bjerknes feedback**),
> - derive why warming should *weaken* it, and explain why the observations of recent decades have been a puzzle.

Clouds over Indonesia release more heat than any other place on Earth. What wind does this make, and how far away is it felt?

## 1. Heating in the tropics means rising
> [!derivation] Weak temperature gradients
> **1.** In mid-latitudes a horizontal temperature contrast can be held up by rotation. From thermal wind over one scale height, $\Delta T\sim fUL/R$.
> **2.** For $U=10$ m s⁻¹, $L=1000$ km: $f=10^{-4}$ gives 3.5 K, but at 10° ($f=2.5\times10^{-5}$) 0.9 K, and at the equator practically nothing.
> **3.** So above the boundary layer the tropical temperature is nearly the same at every longitude. Gravity waves (GC10) carry any excess away within days.
> **4.** Then in $\partial_tT+\mathbf u\cdot\nabla T+wS=Q$ only one term can balance the heating:
> $$\boxed{wS\simeq Q}\tag{GC11.1}$$

> [!intuition] A flat-water rule
> Pour water into one end of a bathtub. The surface does not form a heap there; the level rises everywhere, and the flow is decided by *where you pour*. In the tropics heating is the pouring.

Consequence: over the warm pool heating is balanced by ascent, and elsewhere the air must sink at the rate at which it can radiate its heat away.

## 2. The steady answer
Matsuno (1966, §8) and Gill (1980) used the layer equations (GC10.1) with heating and with simple damping of wind and temperature, both at rate $\varepsilon$. In units $L_e$, $T_e$, for low-level winds, long zonal scales and steady state:

$$\varepsilon u-yv=-\phi_x,\qquad yu=-\phi_y,\qquad\varepsilon\phi+u_x+v_y=-Q.\tag{GC11.2}$$

Heating $Q>0$ *lowers* the surface pressure and draws air in.

> [!derivation] Solution by ladder operators
> **1.** Use $q=\phi+u$, $r=\phi-u$. Adding and subtracting the first and third equations:
> $$\varepsilon q+q_x+(v_y-yv)=-Q,\qquad\varepsilon r-r_x+(v_y+yv)=-Q,\qquad(q_y+yq)+(r_y-yr)=0 .$$
> **2.** The operators $\partial_y\pm y$ are the lowering and raising operators of the harmonic oscillator. With $D_n=H_n(y)e^{-y^2/2}$: $(\partial_y+y)D_n=2nD_{n-1}$, $(\partial_y-y)D_n=-D_{n+1}$.
> **3.** Take heating centred on the equator, $Q=F(x)D_0$. Then only $q_0,q_2,r_0,v_1$ are needed.
> **4. Component $D_0$ of the first equation:**
> $$q_0'+\varepsilon q_0=-F\qquad\text{(Kelvin)}.$$
> A signal that starts at the heating and decays **eastward** over $1/\varepsilon$.
> **5. Remaining components:** $r_0=4q_2$, $v_1=q_2'+\varepsilon q_2$, and
> $$q_2'-3\varepsilon q_2=\tfrac12F\qquad\text{(Rossby, }n=1).$$
> It decays **westward** over $1/3\varepsilon$, three times shorter, since the Rossby wave travels three times slower and is damped for longer.
> **6.** Fields: $u=\tfrac12(q-r)$, $\phi=\tfrac12(q+r)$, ascent $w=\varepsilon\phi+Q$.

![[fig_gc11_gill.png|900]]
*Figure GC11.1. Response to heating (orange contours) at the equator, $\varepsilon=0.1$. (a) Low-level wind and pressure (all blue: lower than average). (b) Wind and pressure along the equator. (c) Vertical section for a warm region in the west (red) and a cooled one in the east (green), first vertical mode: a Walker cell. Script `fig_gc11.py`; the solution was put back into (GC11.2), and its decay rates are 0.100 eastward and 0.300 westward.*

**Read the figure.**
- **East of the heating:** easterlies toward it, no $v$, a long tongue of low pressure. This is the trade wind of the Pacific.
- **West of it:** westerlies near the equator, stronger (by a factor of 2.2 here) but less extended.
- **Two cyclones** on the western flank, at $|y|\approx1.2L_e$, *not* over the heating. Aloft everything is reversed: two anticyclones. The great one over Tibet in summer is of this kind.
- **Sinking everywhere else**, weak and wide.

> [!intuition] Kelvin's and Rossby's messengers
> The heating sends out two messengers with the news "air wanted here". One runs east at full speed, and tells the whole ocean before he tires. The other goes west at a third of the speed, and is exhausted after a third of the distance. Where the news arrives, air sets off toward the heating.

> [!example] Worked example 1 · how far?
> The reach is $c/\varepsilon$ east, $c/3\varepsilon$ west. With damping in 2.5 days and $c=50$ m s⁻¹: 10 800 km and 3600 km. With $c=20$ m s⁻¹: 4300 and 1400 km. The Pacific trades cover about 10 000 km. So Gill's fit needs either fast waves or weak damping.

> [!derivation] Heating off the equator
> For $Q=F(x)\,D_1$ (north warm, south cold): $q_1=0$, so there is **no Kelvin wave**, and nothing east of the heating. The local response is a cross-equatorial wind $v_0=F$ toward the warm hemisphere, and a Rossby part $q_3'-5\varepsilon q_3=\tfrac12F$ reaching west over $1/5\varepsilon$: a cyclone in the heated hemisphere, an anticyclone in the other. That is the **monsoon**: southerlies over the Indian Ocean, low over India, and the Mascarene high.

> [!pitfall] What is wrong with the model that works so well
> 1. The damping is unphysically strong for the free troposphere (2–5 days). It stands for several neglected processes: momentum mixing by clouds, advection, eddies.
> 2. The heating is *given*. But rain depends on the converging wind. The model describes a consistent pattern; it does not say why the rain falls there.
> 3. Low-level winds can also be explained from below: a boundary layer whose temperature follows the sea surface has pressure gradients of its own. Both pictures give similar equations, which is why both fit.

## 3. The Walker circulation
Over the equatorial Pacific the sea is warm in the west and cool in the east. Air rises over the warm pool, flows east at height, sinks over the cool water and returns as trade wind. The chief rising branch is over the Maritime Continent, with secondary ones over South America and Africa.

The strength of the sinking is not free. In clear air
$$w\,S=\text{radiative cooling}\approx1.5\ \text{K day}^{-1},\quad S\approx4\ \text{K km}^{-1}\ \Rightarrow\ w\approx0.4\ \text{km day}^{-1}.$$
From 12 km the air needs a month. So a strong Walker cell must have a *wide* sinking area, and a warm pool that covers half of the ocean could not have a strong one.

### 3.1 Why is the sea warm in the west? — Because of the wind
> [!derivation] Bjerknes feedback
> **1.** Easterlies push warm surface water west. It piles up: the thermocline is deep in the west, shallow in the east (GC24).
> **2.** The wind also drives water away from the equator on both sides (Ekman, opposite signs of $f$): upwelling. In the east it reaches cold water because the thermocline is shallow.
> **3.** Result: a cold tongue in the east. The temperature contrast grows.
> **4.** Larger contrast → stronger heating in the west → by Gill, stronger easterlies → step 1.

Neither atmosphere nor ocean "causes" the pattern. They hold each other. A loop that amplifies also amplifies the *opposite* deviation: weaker winds → warmer east → still weaker winds. That is **El Niño** (GC26).

> [!connection] Walker's seesaw
> Gilbert Walker, looking for predictors of the Indian monsoon in the years after the famine of 1899, found that surface pressure over the eastern Pacific and over the Indian Ocean region oscillate oppositely. In 1969 Jacob Bjerknes explained this by the circulation above, and named it after Walker.

## 4. A warmer world
### 4.1 The argument for weakening
> [!derivation] Rain grows slower than vapour (Held and Soden 2006)
> **1.** Rain is vapour carried up out of the boundary layer: $P=Mq$, $M$ the mass of air exchanged by clouds per unit time.
> **2.** $q$ follows Clausius–Clapeyron: +7 % per K.
> **3.** $P$ is limited by *energy*: the troposphere can condense only as much as it can radiate away. Models: +2 % per K.
> **4.** Hence
> $$\boxed{\frac{\delta M}M=\frac{\delta P}P-\frac{\delta q}q\approx2-7=-5\ \%\ \text{K}^{-1}}\tag{GC11.3}$$
> **5.** The same from the sinking side: the stratification on a moist adiabat grows like $q$, radiative cooling grows like $P$, so $w=Q/S$ decreases at the same rate.

Which circulation pays? In the model they examined, the *east–west* part of the convective pattern weakened as strongly as the scaling demands, while the *zonal mean* part, the Hadley cell, weakened less. So the Walker circulation should be the main victim.

> [!pitfall] Weakening of $M$ does not *prove* weakening of the Walker cell
> $M$ is the total upward flux, including clouds within regions of mean ascent. A mean circulation is a *difference* between places, and rain can be redistributed. The authors say this themselves.

### 4.2 The puzzle
> [!verify] Models weaken, observations strengthened
> - **Projection:** high confidence that the Pacific Walker circulation weakens by the end of the century (AR6 Ch. 8, §8.4.2.3).
> - **Observed 1980–2014:** a strengthening *outside the range* of variability in coupled models; its causes "are not well understood" (AR6 Ch. 3, §3.3.3.1).
> - **Candidates:** (i) internal variability; (ii) a transient effect: the Indian Ocean warms first, or upwelling keeps the eastern Pacific cool for decades (the "ocean thermostat"); (iii) a common error of models, whose cold tongue is too cold; (iv) aerosol.
> - Data sets for the longer past do not even agree on the sign.

It matters for more than the Pacific. A cool eastern Pacific supports low clouds that reflect sunlight. If the pattern reverses in future, global warming will be faster than extrapolated from recent decades. The question "will the Walker cell weaken, and when?" is also a question about **climate sensitivity**.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Heat the tropics: the Gill response
> A patch of steady heating draws in air: easterlies far to the east, a pair of cyclones to the west.
>
> **Try:** Defaults: heating on the equator with two cyclones on its western flank and easterlies reaching far east. Raise the hemispheric asymmetry to 1: one cyclone remains, and wind crosses the equator toward the heated side. Double the damping: the whole pattern shrinks, but the ratio of eastward to westward reach stays 3.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_gill.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_gill.html) · all tools and coverage: [[Interactive Tools]]

> [!interactive]+ Interactive: The ocean's thermostat
> Three boxes of the tropical Pacific: warm west, cool east and cold water below.
>
> **Try:** Set the coupling to 0.05: the contrast dies out. At 0.10 a contrast of 1 K keeps itself alive, at 0.25 one of 3 K. Now choose a warming of 4 K with a deep-water delay of 15 years: during the warming the contrast increases, and after it stops it falls back. Set the delay to 60 years: the effect lasts for most of a century. With delay 1 there is no thermostat at all.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_thermostat.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_thermostat.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · What does the wind at the ground feel?
Gill's model is driven by heating aloft. A second view starts at the sea surface (Lindzen and Nigam 1987, not read): warm water makes the air above warm and light, pressure sinks, wind converges.

> [!derivation] Pressure from surface temperature
> **1.** Hydrostatics over a boundary layer of depth $h$: a layer warmer by $\delta T$ is lighter by $\rho\,\delta T/T$. If pressure at its *top* is unchanged,
> $$\delta p_s=-\frac{\rho g h}{T}\,\delta T.\tag{GC11.D1}$$
> **2.** $h=2$ km, $\delta T=1$ K: $-0.77$ hPa.
> **3.** With friction $r$ on the equator: $ru=-\rho^{-1}\partial_xp$. For 0.77 hPa over 1000 km and $r=1$ day⁻¹: 5.8 m s⁻¹.

That is the size of the observed trades, so the surface temperature *alone* can explain much of the wind near the ground. The truth lies between: with a rigid top the convergence would be much too strong; mass has to go somewhere, the top of the layer is lifted, and pressure falls less. Deep heating decides where the rising goes on to 12 km.

| | Gill | Lindzen–Nigam |
|---|---|---|
| cause | latent heat aloft | SST gradient |
| best for | upper wind, remote effect | trades, narrow ITCZ, cold tongue |
| missing | why it rains there | free troposphere |

## Going deeper II · The Walker cell as a heat budget
> [!example] Worked example 2 · ascent over the warm pool
> Rain of 10 mm a day releases $\dfrac{10}{86400}\times2.5\times10^6=290$ W m⁻². In the tropics the temperature stays the same, so ascent must cancel it: $w\,\partial_z\theta$. With 4 K km⁻¹ and a 10 km layer (mean density 0.6 kg m⁻³): $w=1.2$ cm s⁻¹. That is a mean of a few narrow clouds with 1–5 m s⁻¹ and wide clear areas that sink slowly.
> **The sinking branch:** radiation cools by 1.3 K a day; with 4 K km⁻¹ this allows 330 m a day = 0.4 cm s⁻¹. So the sinking area must be *three times* the rising one. Where rain is concentrated, more area dries.

> [!derivation] How strong is the feedback with the sea?
> Closed loop: SST contrast $\Delta T$ → wind → upwelling and thermocline tilt → $\Delta T$. Let the wind respond by $u=a\,\Delta T$ ($a\approx1$ m s⁻¹ per K) and the contrast by $\Delta T=\Delta T_0+b\,u$ ($b\approx0.6$ K per m s⁻¹). Then
> $$\Delta T=\frac{\Delta T_0}{1-ab}.\tag{GC11.D2}$$
> With $ab=0.6$ the contrast is amplified 2.5 times. (Coefficients illustrative.) If the mean product were above 1, the Pacific could not have a steady symmetrical state at all: it would fall to one side. That the cold tongue is where it is, is itself a product of the instability which also makes El Niño ([[GC26 ENSO Dynamics|GC26]]).

> [!intuition] Three neighbours
> There is not one Walker cell but a chain round the equator: rising over Indonesia, the Amazon and Africa, sinking over the eastern Pacific, the Atlantic and (weakly) the western Indian Ocean. When the largest piece moves, the others must follow, since the mass going up has to come down somewhere: this is the reason an El Niño dries India and the Amazon at the same time.

## Going deeper III · A thermostat with cold water
Why is the warm pool not warmer? Two chapters of the literature try to answer with clouds and vapour (below). There is another answer that needs neither: **the ocean**. Sun and Liu wrote it in three boxes (as described by Randall), and it can be solved completely.

> [!derivation] Three boxes
> **1.** West $T_1$, east $T_2$, and water of fixed temperature $T_c$ in the undercurrent below. Without currents, sun and air would pull each surface box to the same temperature $T_e$ at rate $c$.
> **2.** Water flows undercurrent → east → west → down, at rate $q$:
> $$\dot T_1=c\,(T_e-T_1)+q\,(T_2-T_1),\qquad \dot T_2=c\,(T_e-T_2)+q\,(T_c-T_2).$$
> **3.** Who drives the flow? The trade wind; and it blows because the west is warmer than the east (§3). So $q=\alpha\,(T_1-T_2)$. *That is the Bjerknes feedback in one line.*
> **4.** Let $\Delta=T_e-T_c$ and $D=(T_1-T_2)/\Delta$. Only one number remains:
> $$\beta=\frac{\alpha\,\Delta}{c}=\frac{\text{how fast the ocean can cool}}{\text{how fast the sky can heat}}.$$

> [!derivation] Solution
> **1.** *No contrast*, $T_1=T_2=T_e$, always solves the equations. Disturb it by a small $D$: $\dot D=c\,(\beta-1)D$. **For $\beta>1$ it is unstable.** A slightly cooler east strengthens the wind, which brings up more cold water.
> **2.** The other steady state. Write $y=\beta D$. The two balances are $\dfrac{T_e-T_1}\Delta=\beta D^2$ and $\dfrac{T_e-T_2}\Delta=\dfrac{y}{1+y}$. Their difference is $D$:
> $$\frac{y}{1+y}-\frac{y^2}{\beta}=\frac y\beta\ \Rightarrow\ (1+y)^2=\beta .$$
> **3.** Hence
> $$\boxed{\frac{T_1-T_2}{\Delta}=\frac{\sqrt\beta-1}{\beta},\qquad T_1=T_e-\Delta\Big(1-\frac1{\sqrt\beta}\Big)^2,\qquad T_2=T_c+\frac{\Delta}{\sqrt\beta}}\tag{GC11.B1}$$

> [!example] The numbers of the Pacific
> $T_e=32$ °C, $T_c=20$ °C, so $\Delta=12$ K. With $\beta=3$: west 29.9, east 26.9 °C, contrast 2.9 K. The contrast is largest at $\beta=4$, exactly $\Delta/4=3$ K, and hardly changes between 2.5 and 7. **The model cannot give more than a quarter of the difference to the deep water**, however strongly wind and sea are coupled: too strong a flow cools the west as well.

> [!key] What does warming do? The thermostat
> Raise $T_e$ and hold $T_c$ (deep water was made elsewhere, years ago). Since $\beta$ grows with $\Delta$, differentiate (GC11.B1):
> $$\frac{dT_1}{dT_e}=\frac1{\sqrt\beta},\qquad\frac{dT_2}{dT_e}=\frac1{2\sqrt\beta}.$$
> For $\beta=3$ the west warms by 0.58 K and the east by 0.29 K per degree. The ocean *halves* the warming, and **the contrast grows**. This is the "ocean thermostat", the opposite of the weakening derived from the water vapour budget in §4. And the catch is as clear as the result: after some decades the undercurrent warms too. Raise $T_c$ along with $T_e$, and nothing is left. The dispute over the Pacific pattern (§4, GC31) is a dispute about *how long* $T_c$ stays behind.

![[fig_gc11b_thermostat.png|950]]
*Figure GC11.B. Left: temperatures of the west and east boxes from (GC11.B1), and points from integrating the equations. Middle: contrast. Right: warming of each box per degree of warming of $T_e$ when the deep water stays cold. Script `fig_gc_books.py`.*

> [!pitfall] One number for the whole sky
> The rate $c$ hides surface radiation, vapour and clouds. Randall notes that the original paper takes most of these feedbacks from published estimates. A positive feedback of vapour makes $c$ smaller and $\beta$ larger, so *more* feedback in the air makes the ocean's influence stronger.

## Going deeper IV · Clouds, vapour and a radiator: other answers
**Clouds (Ramanathan and Collins).** Over water above 27 °C, the greenhouse effect of vapour rises faster with temperature than the loss by radiation: a "super greenhouse effect" that should run away. They proposed that the anvils of deep clouds then shade the sea and stop it near 32 °C: a cloud thermostat. The objection: observed *local* relations between clouds and temperature mostly show where air rises. Warm a place and clouds move there; warm all places and they do not all get more clouds.

**The furnace and the radiator fin (Pierrehumbert).** Divide the tropics into a moist convecting part and a dry descending part.
1. In the moist part vapour closes the infrared window. It receives more energy than it can radiate, whatever its temperature: a *furnace*. Alone it would run away.
2. The excess is carried by the circulation to the dry part and radiated to space there: the *fin*.
3. Gravity waves keep the free troposphere equally warm in both (§1). Hence the temperature of the warm pool is decided by **how well the dry region can radiate**, by its humidity and its area.

The dry subtropics are the open window of the tropics. This turns the attention from the spectacular clouds to clear, uneventful air, and it is why models that differ in the humidity of the subtropics differ in climate sensitivity.

> [!example] How much of the tropics can be cloudy?
> **1.** Clear air cools by 1.2 K a day. Air at 3 K km⁻¹ stability must sink by $1.2/3=0.4$ km a day, 0.46 cm s⁻¹, to stay equally warm.
> **2.** In a convecting region heating exceeds cooling by, say, 4.5 K a day: ascent of 1.7 cm s⁻¹.
> **3.** Mass balance: $f_\text{up}\times1.7=(1-f_\text{up})\times0.46$, thus $f_\text{up}=0.21$. **Rain falls on a fifth of the tropics, because radiation cools slowly.** For comparison, 1 cm of rain a day heats the column by 2.4 K a day on average.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Equatorial Kelvin Wave]], [[Equatorial Rossby Wave]], [[Moist Static Energy]] · **Leads to:** [[GC12 The Energetics of the ITCZ]], [[GC13 Monsoons as Circulation Regimes]], ENSO (GC26), teleconnections (GC29) · **Concepts:** [[Matsuno-Gill Response]], [[Weak Temperature Gradient]], [[Walker Circulation]], [[Bjerknes Feedback]] · **Course notes:** [[CL15 Monsoons]].

## Summary
> [!summary] Cheat sheet
> - $wS\simeq Q$: heating is ascent.
> - Gill: Kelvin part decays east over $c/\varepsilon$, Rossby part west over $c/3\varepsilon$; cyclone pair to the west.
> - Off-equatorial heating: no Kelvin wave, cross-equatorial flow, one cyclone.
> - Walker cell + sloping thermocline = Bjerknes feedback.
> - $\delta M/M\approx-5$ % per K; observed strengthening 1980–2014 unexplained.

## Practice
1. Solve $q_0'+\varepsilon q_0=-F$ for a point source $F=A\,\delta(x)$ and find the wind on both sides at the equator, including the Rossby part.
2. Why is $\phi=u$ exactly, east of the heating?
3. During El Niño the heating moves to the date line. Sketch the wind anomalies over the western and eastern Pacific.
4. The troposphere cools at 1.5 K a day over 80 % of the tropics. What heating is needed over the other 20 %, and what mean ascent?
5. With 3 K of warming, by how much does the residence time of water vapour (now 9 days) change?

> [!example]- Solutions
> 1. $q_0=-Ae^{-\varepsilon x}$ for $x>0$, 0 for $x<0$. $q_2=-\tfrac A2e^{3\varepsilon x}$ for $x<0$, 0 for $x>0$. At $y=0$: $D_0=1$, $D_2=-2$, $u=\tfrac12(q_0-2q_2-4q_2)=\tfrac12q_0-3q_2$. East: $-\tfrac A2e^{-\varepsilon x}$. West: $+\tfrac{3A}2e^{3\varepsilon x}$. The westerlies are three times stronger next to a narrow source.
> 2. There $q_2=r=0$, so $\phi-u=0$: a pure Kelvin wave.
> 3. Westerly anomalies west of the date line, easterly anomalies to its east (Kelvin side), a pair of cyclones just west of the date line. Over Indonesia: anomalous sinking.
> 4. $1.5\times80/20=6$ K day⁻¹ net; $w=6/4=1.5$ km day⁻¹, four times faster than the sinking.
> 5. Residence time $=W/P$, +5 % per K: 15 %, 10.4 days.

### Longer problems
1. Rain over the warm pool falls by 5 mm a day over $10^{13}$ m². How many watts disappear? Compare with human energy use.
2. Reduce Gill's friction from 1/(2.5 d) to 1/(5 d). How far do the Kelvin and Rossby wings reach ($c=50$ m s⁻¹)?
3. In (GC11.D2) let $a$ fall by 10 % (weaker coupling in a warmer world), $ab=0.6$ before. By how much does the contrast change?

> [!example]- Solutions to the longer problems
> **1.** $5/86400\times2.5\times10^6=145$ W m⁻²; × $10^{13}$ = 1.4 PW: 75 times mankind's 19 TW.
>
> **2.** $c/\varepsilon$: 10,800 → 21,600 km east; a third in the west: 3,600 → 7,200 km. With weak friction the signal goes round the Earth.
>
> **3.** $1/(1-0.6)=2.5$; $1/(1-0.54)=2.17$: −13 %. A feedback amplifies changes of its own coefficients.

### Problems on the book sections
1. At which $\beta$ is the east cooler than the west by 2 K when $\Delta=12$ K?
2. The deep water warms by as much as $T_e$. What changes?

> [!example]- Solutions
> **1.** $(\sqrt\beta-1)/\beta=1/6$: with $s=\sqrt\beta$, $s^2-6s+6=0$, $s=1.27$ or 4.73: $\beta=1.6$ or 22. The second needs an extremely strong ocean and would cool both sides far below what is observed.
>
> **2.** $\Delta$ and $\beta$ stay. Both boxes warm by the full amount, contrast unchanged. The thermostat needs cold water that has not heard of the warming.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §2 | Matsuno 1966, §8 (pp. 37–39); Gill 1980 not in the library (no open copy found), solution derived here |
| Pattern in words | Cai et al. 2019, *Science*, Box 1 |
| §3 branches | IPCC AR6 WGI Ch. 3, §3.3.3.1 |
| Walker's history | Wikipedia, *Walker circulation* (version of 9 Dec 2026) |
| §4.1 | Held & Soden 2006, *J. Climate* 19, §3 (pp. 5689–5691) |
| §4.2 | IPCC AR6 WGI Ch. 3, §3.3.3.1.2–3, and Ch. 8, §8.4.2.3 |
| §1, §2 pitfall, §3 numbers for cooling and stability, §3.1, cloud remark in §4.2 | general knowledge, not sourced here |
| numbers, Figure | `scripts/fig_gc11.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Three-box model: equations, threshold $\beta=1$ | Randall 2004, §11.3, pp. 425–427 (after Sun & Liu 1996, not read); closed solution (GC11.B1), maximum and sensitivities derived here and checked by integration, `scripts/gc_book_numbers.py` |
| Cloud thermostat, furnace and radiator fin | Randall 2004, §§11.2–11.3, pp. 414–426; Ramanathan & Collins, Pierrehumbert not read |
| Cooling rate, subsidence, cloudy fraction | R. K. Smith 2003, ch. 2, pp. 41–51; recomputed here |
