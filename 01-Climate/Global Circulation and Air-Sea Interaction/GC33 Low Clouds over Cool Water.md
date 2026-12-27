---
title: GC33 Low Clouds over Cool Water
aliases: [GC33, Low clouds chapter, Stratocumulus chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC33
part: G
by: [paper, book, own-notes]
status: draft
prereq: ["[[GC11 The Gill Response and the Walker Circulation]]", "[[GC15 The Surface Layer - Log Law and Monin-Obukhov Theory]]", "[[GC31 The Circulation under Warming]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/book, src/own-notes, status/draft]
---
# GC33 · Low Clouds over Cool Water

◀ [[GC32 Observing and Modelling the Coupled System]] · [[Global Circulation - Course Map|Course Map]] · [[GC34 Sea Ice and the Air Above It]] ▶

> [!key] After this chapter you can
> - explain why the largest cloud decks lie over *cool* water under *sinking* air,
> - derive how fast air enters the moist layer from above, and what sets the height of the cloud,
> - predict from a small model what a warmer sea does to the deck,
> - compute how one uncertain number, the low-cloud feedback, spreads climate sensitivity from 2.5 to 3.5 K.

High rain clouds cool the Earth by reflection and warm it by their greenhouse effect; the two nearly cancel. A low cloud does only the first. Its top is almost as warm as the sea, so space hardly notices a change in outgoing heat, but the dark sea below is suddenly white. That is why this chapter exists: a kilometre of damp air decides a good part of the answer to the question "how warm will it get?"

## 1. Where they are, and what is odd about it
Randall's maps of low cloud show dark patches off California, Peru, Namibia and the Canaries: always west of a continent, in the subtropics, on the eastern side of the great highs. Two things are odd:

1. Air *sinks* there. Sinking air warms and dries. Why should it be cloudy?
2. The water is *cool*: upwelled, or carried from high latitudes (GC21). Cool water evaporates little.

The solution of both riddles is the same word: a **lid**. Sinking air arrives warm. It lies on air that has been cooled by the sea. Warm above cool is an [[Estimated Inversion Strength|inversion]], and what evaporates is trapped below it. Little moisture in a shallow box saturates; much moisture in a deep box need not.

Walk westward with the trades. The sea gets warmer, the lid weaker and higher, and the closed deck of *stratocumulus* breaks into the scattered puffs of *trade cumulus*; still further the lid is gone and deep storms rise. Along one trajectory of a week you pass all the cloud regimes of the tropics (Randall's Figure 6.8, after Schubert and colleagues).

## 2. How fast does the air sink?
> [!derivation] Sinking is set by cooling
> **1.** Above the lid there is no rain and little stirring. In a steady state only two things change the temperature of a layer: radiation cools it, and sinking brings potentially warmer air from above:
> $$w\,\frac{\partial\theta}{\partial z}=Q_{rad}<0 .\tag{GC33.1}$$
> **2.** The gradient is not free. Horizontal temperature differences cannot persist in the tropics (weak $f$, GC11), so the subtropical air above the lid has the *same* lapse rate as the rainy regions, a moist adiabat. That gives about 4 K per km.
> **3.** Clear air cools by 2 K a day (Randall). So $w=-2/4=-0.5$ km a day, or 6 mm s⁻¹.

*What this means:* the strength of the subsidence over Namibia is decided by infrared radiation and by thunderstorms thousands of kilometres away. The cloud deck is remote-controlled. If the storms of the warm pool make the upper air more stable, the same cooling is balanced by slower sinking.

## 3. Crossing the lid
Just above the lid the air has 1 g of vapour per kg. Just below it has 6 or 7. It is the *same* air, some hours later. Who gave it the water?

> [!derivation] The jump condition
> **1.** Take a thin slab around the lid and any quantity $A$ carried by the air. Air enters from above at the rate $E$ (kg m⁻² s⁻¹), bringing $A_+$, and leaves below with $A_B$.
> **2.** The slab is so thin that it stores nothing. The difference must be delivered by turbulence from below, $F_B$, or be made in the slab, for example by radiation:
> $$\boxed{-E\,(A_+-A_B)=F_B+\int S\,dz}\tag{GC33.2}$$
> **3.** For water nothing is made in the slab: $F_B=E\,(q_B-q_+)$. Turbulence carries water *up* to the lid, exactly enough to moisten what comes down.
> **4.** For heat there is a source: the top of a cloud radiates like a black body, while the dry air above sends little back. The loss, $\Delta F\approx60$ W m⁻², is concentrated in some tens of metres.

Randall attributes this argument to Lilly (1968). With $E/\rho=4$ mm s⁻¹ and a step of 6 g kg⁻¹ step 3 costs 66 W m⁻² of evaporation. **The sea evaporates in order to moisten the sky that sinks onto it.** Hardly any of it falls as rain here; it goes with the trades to the rain belt.

Now the source of the turbulence is also visible. On land the ground heats the air from below by day. Here the layer is *cooled from above*, day and night, strongest at night. Cold air drops from the cloud top, and what drops must be replaced: a boundary layer stirred upside down.

## 4. A model of the deck in three equations
Let the layer be well mixed, with height $h$, total water $q$ and temperature $\theta$ (liquid-water potential temperature, unchanged by condensation).

$$\frac{dh}{dt}=w_e-\mathcal D\,h,\tag{GC33.3}$$
$$h\frac{dq}{dt}=C_TV\,(q_s-q)+w_e\,(q_+-q),\qquad h\frac{d\theta}{dt}=C_TV\,(\theta_s-\theta)+w_e\,(\theta_+-\theta)-\frac{\Delta F}{\rho c_p}.\tag{GC33.4}$$

*Read them.* (GC33.3): stirring eats upward at the speed $w_e$, sinking pushes down with $\mathcal Dh$, where $\mathcal D$ is the divergence of the surface wind. The two balance at $h=w_e/\mathcal D$. (GC33.4): the sea supplies, the air from above dilutes, the cloud top cools.

What sets $w_e$? Stirring does work against the lid; the stronger the lid, the less gets through:
$$w_e=\frac{A\,\Delta F/\rho c_p+b\,(L/c_p)\,C_TV(q_s-q)}{\theta_+-\theta}.\tag{GC33.5}$$
The first term is stirring by cooling at the top, the second by condensation of what evaporates. The form is standard; the constants $A=0.5$ and $b=0.3$ are *my choice* to get realistic heights.

> [!example] The deck off California
> Sea 17 °C, lid at $\theta_+=300$ K with 3 g kg⁻¹ above, wind 7 m s⁻¹, $\mathcal D=4\times10^{-6}$ s⁻¹, $\Delta F=60$ W m⁻². Solving for the steady state:
> $w_e=3.8$ mm s⁻¹, top at 950 m, base at 420 m, evaporation 68 W m⁻², relative humidity at the surface 75 %. The step of temperature across the lid is 11 K. These are the values one meets there. The response time of $h$ is $1/\mathcal D=3$ days: the deck remembers the last three days of its journey.

The model has a weakness that must be said at once. It *assumes* that the layer is well mixed, hence overcast. It can tell how thick the cloud is, not whether it has holes.

**A sign for holes.** Mixing fails when the cloud top no longer rules. If evaporation is large, condensation heats the middle of the layer, and the upper part separates from the lower ("decoupling"). The cloud loses its water supply, and only single cumuli still pierce through. A useful measure is the ratio of evaporation to cooling at the top, $LE/\Delta F$: 1.1 here, large under warm trades.

![[fig_gc33.png|1000]]
*Figure GC33.1. Left: top and base of the deck when sea and sky warm together, for two assumptions about the stirring. Middle: change in the ratio of evaporation to cloud-top cooling for six disturbances; bars to the right mean "toward break-up", blue bars have the sign seen in observations. Right: equilibrium warming for doubled CO₂ against the tropical low-cloud feedback; the band is the 90 % range of Klein et al. Script `gc_borderlands.py --fig`.*

## 5. Six knobs
Klein and colleagues collected what the data and high-resolution models say about each large-scale factor. Compare with the ratio $LE/\Delta F$ of the model:

| Factor | Model: change of $LE/\Delta F$ | Observed cloud |
|---|---|---|
| sea 1 K warmer | +0.34 | less |
| lid 1 K stronger | −0.11 | more, the most certain link |
| 1 g kg⁻¹ more vapour above | −0.20 | more |
| 5 W m⁻² less cooling at the top | +0.06 | less |
| wind 1 m s⁻¹ stronger | +0.10 | *more* |
| 10 % less subsidence | 0, but cloud 100 m thicker | more |

Five of six agree. The wind does not. In nature, strong wind mixes mechanically and keeps the layer connected, which (GC33.5) leaves out. A model of three equations that fails on one knob teaches more than one with thirty that has been adjusted to fit them all.

**Why more vapour above helps**, although it also reduces cooling: the air that enters dilutes less. **Why the lid matters most:** it acts on everything at once, with less entrainment, a shallower and a moister layer. Klein et al. report that a straight line in inversion strength explains over 80 % of the *seasonal* variance of marine low cloud.

## 6. How to measure a lid
> [!derivation] From two temperatures to an inversion strength
> **1.** Simplest measure: *lower-tropospheric stability* $\mathrm{LTS}=\theta_{700}-\theta_0$. Over water of 17 °C under a tropical sky: 315.2 − 290 = 25 K. Over the warm pool: 14 K.
> **2.** But $\theta$ rises with height everywhere, also without a lid. That part has to be subtracted. Between the cloud base and 700 hPa the background gradient is the moist adiabat $\Gamma_m$:
> $$\mathrm{EIS}=\mathrm{LTS}-\Gamma_m\,(z_{700}-z_{LCL}).\tag{GC33.6}$$
> **3.** With $\Gamma_m=5$ K km⁻¹ and 2.6 km: $25-13=12$ K, near the 11 K jump of the model.
> **4.** Why bother? Because $\Gamma_m$ depends on temperature. In a warmer world LTS rises *without* any stronger lid. Someone who predicts clouds from LTS sees more of them in the future than someone who uses EIS.

## 7. Two opposing effects of warming
Let sea and sky warm. Two things happen:

**(i) The lid gets stronger.** The air above follows the moist adiabat of the warmest seas. When these warm by 1 K, my moist-adiabat calculation gives +1.33 K in $\theta$ at 700 hPa. If the cool water warmed by the same 1 K, stability would grow by 0.33 K. The part that is a real lid is about 0.2 K per K in climate models. *More cloud.*

**(ii) The sea evaporates more.** 7 % more vapour per degree at the surface, and also 7 % more *difference* to the dry air above. Entrainment dries more, evaporation drives more stirring, the layer deepens and decouples. *Less cloud.*

In the model with +1 K for the sea and +1.2 K above: $LE/\Delta F$ grows by 0.10. The second effect wins. But look at the left panel of the figure: if stirring came only from cooling at the top (orange), the layer would become *shallower* instead of deeper. The answer depends on a coefficient nobody can derive from first principles. **This is, in miniature, why climate models disagreed about low clouds for forty years.**

> [!derivation] Asking the clouds instead of the models
> **1.** Suppose cloud responds to its surroundings within days and does not care whether the surroundings change through weather or through climate. Then
> $$\frac{dC}{dT_g}=\sum_i\frac{\partial C}{\partial x_i}\,\frac{dx_i}{dT_g}.\tag{GC33.7}$$
> **2.** The first factors come from satellites: how much more sunlight is reflected in years with a stronger lid or a colder sea? The second factors come from climate models, which are good at large-scale temperature: local sea +0.7 K per K of global mean, EIS +0.14 K per K.
> **3.** Five independent studies give for tropical low-cloud regions $1.0\pm0.7$ W m⁻² K⁻¹ (90 %).
> **4.** Such regions cover a quarter of the planet: $\tfrac23$ of the tropical oceans sink, $\tfrac34$ of the tropics is ocean, the tropics are half the Earth. Contribution to the global mean: $0.25\pm0.18$.

*The leap of faith* is step 1. The authors discuss it openly. Does the cloud follow the sea or the sea the cloud? A mixed layer of 50 m needs about 300 days before a cloud anomaly has warmed it by the observed amount. Correlations within weeks therefore show the action of sea on cloud. Good reasoning, and the reason for the word "review" on the paper: no single regression would convince.

## 8. What the number is worth
$$\Delta T_{2\times}=\frac{F_{2\times}}{-\lambda},\qquad -\lambda=3.15-1.69+0.53-0.38-0.20-\lambda_{low}\tag{GC33.8}$$
with $F_{2\times}=3.43$ W m⁻² and the terms Planck, water vapour, lapse rate, surface albedo and height of high clouds (model means in Klein et al.).

> [!example] From a cloud to a temperature
> - Without low clouds: $3.43/1.41=2.4$ K.
> - With $+0.25$: $3.43/1.16=3.0$ K.
> - Range 0.07 to 0.43: $2.6$ to $3.5$ K.
>
> The upper half of the range is wider than the lower: 0.54 against 0.40 K. The same error in $\lambda$ costs more when $\lambda$ is small. This asymmetry of $1/\lambda$ is why it is always easier to exclude a low sensitivity than a high one.

The IPCC assessed in 2021 a contribution of $0.2\pm0.16$ W m⁻² K⁻¹ (one standard deviation) for marine low clouds within 30° of the equator, *positive with high confidence*, and notes that low cloud is no longer the largest source of uncertainty. A rare case of a big question that got smaller.

> [!connection] Where it warms matters as much as how much
> If the warm pool warms first and the cool east lags, the sky over the cool water warms (it follows the warm pool) while the sea does not. The lid becomes stronger, cloud increases, and the Earth reflects more. For the same global warming, the pattern of GC31's thermostat gives a *smaller* feedback. When the east catches up, the brake is released. Klein et al. estimate that the feedback would turn negative only if EIS rose by about 1 K per K of sea warming, five times the usual ratio: possible for a decade, "extremely unlikely" for a century.

## Going deeper I · The cloud talks back to the sea
The sea controls the cloud within days. The cloud controls the sea within months. Put both together.

> [!derivation] A feedback on the memory of the sea
> **1.** Mixed layer of heat capacity $c=\rho c_wH$, damping by evaporation and radiation $\lambda_a$. A warm anomaly $T'$ removes cloud, and the sea receives $\lambda_cT'$ more sunlight:
> $$c\,\frac{dT'}{dt}=-(\lambda_a-\lambda_c)\,T'+\text{weather}.\tag{GC33.9}$$
> **2.** The memory becomes $\tau=c/(\lambda_a-\lambda_c)$ instead of $c/\lambda_a$. In a red spectrum (GC25) the variance grows in the same ratio.
> **3.** $H=50$ m, $\lambda_a=15$, $\lambda_c=5$ W m⁻² K⁻¹: 160 days become 240, the variance grows by half.

So the cool eastern oceans should be places of long memory, and slow variations of the Pacific and the Atlantic should be amplified there. Klein et al. cite model studies showing this on time scales of years to decades. The feedback is not strong enough to run away, only to make lazy water lazier.

The same loop has a dark side: **a model bias**. If a climate model makes too little cloud off Namibia, too much sun reaches the water. The water warms. The lid weakens. Cloud decreases further. Foltz et al. name this chain as one common explanation for south-east Atlantic waters that are too warm in nearly all models, and immediately add two warnings: in many models evaporation overcompensates the extra sun, and even with the *right* sea temperature prescribed, models make too little cloud. The atmosphere is the main culprit, the ocean an accomplice (GC35).

## Going deeper II · The rain belt feels the parasol
Low cloud is more extensive south of the equator in the eastern Pacific and Atlantic than north of it. A parasol over the southern side cools the south. GC12 tells what follows: the atmosphere sends energy south, the rain belt moves north. And there is a loop: cool water south of the equator → lid → cloud → cooler water. Wang, Xie and Carton list this among the feedbacks that keep the rain belt off the equator, with evaporation and wind (GC35) and coastal upwelling.

> [!example] How strong is the parasol?
> A deck reflects about 40 % where open water reflects 7 %. With 350 W m⁻² of sunshine and 30 % more cover on one side: $0.3\times0.33\times350=35$ W m⁻² less sun, over an area of $5\times10^{12}$ m²: 0.17 PW. Half of it must be replaced across the equator: 0.09 PW, a quarter of a degree of rain-belt shift by the empirical 3° per PW. A single region in one ocean. (Own estimate; round numbers.)

## Going deeper III · Droplets, smoke and ships
The same water makes a whiter cloud if spread over more droplets.

> [!derivation] Brightness and droplet number
> **1.** A cloud of liquid water path $W$ and droplet radius $r$ has optical depth $\tau\propto W/r$: many small spheres have more surface.
> **2.** At fixed water, $r\propto N^{-1/3}$, so $\tau\propto N^{1/3}$.
> **3.** For a cloud that does not absorb, albedo is about $\alpha=\tau/(\tau+7.7)$. Differentiate:
> $$\frac{d\alpha}{d\ln N}=\frac{\alpha(1-\alpha)}3 .\tag{GC33.10}$$
> **4.** The maximum lies at $\alpha=0.5$, typical for thin stratocumulus: *a doubling of droplets adds 6 % of albedo*, some 20 W m⁻² by day under the deck.

That is why ships draw bright lines on satellite images of the north-east Pacific, and why clean marine air is the most sensitive place on Earth to pollution. Whether the cloud then holds *more* or *less* water is disputed: smaller droplets rain less, but they also evaporate faster at the top and draw in dry air. (This section is general knowledge with an own derivation.)

Smoke is different. Above the deck off Namibia lies smoke from African fires. It absorbs sunlight and warms the air *above* the lid: stronger lid, more cloud. If the smoke sinks into the deck it warms the cloud itself and thins it. Same substance, opposite signs, a few hundred metres apart.

## Going deeper IV · Can a deck disappear?
The cloud top must be able to cool. Its loss is the difference between what it emits and what the sky above sends back. More CO₂ and more vapour above increase what comes back.

In the model, $\Delta F$ from 60 to 55 W m⁻² raises $LE/\Delta F$ from 1.13 to 1.19 and thins the cloud by 50 m. Continue: warming of the sea raises evaporation, back-radiation lowers cooling, both push in the same direction, and the loss of cloud warms the sea further. In 2019 Schneider, Kaul and Pressel published high-resolution simulations in which decks break up *abruptly* at several times today's CO₂. I could not open the paper, so I give only its title in the library and this argument for why it is not absurd. Whether the real ocean, with moving weather and neighbouring regions, would do the same is open.

## Reading the papers
**Klein, Hall, Norris and Pincus (2017).** Read it as a lesson in honest uncertainty. Section 5 lists nine objections to the authors' own method, F1 to F4 "fundamental" and I1 to I5 "implementation". For each they say what evidence exists and how large the damage could be. Note Figure 3: five studies, ten data sets, one number. The scatter *between* studies is used as the error bar, because the errors stated *within* them were not comparable.

**A question to ask while reading:** the estimate uses $d\mathrm{SST}/dT_g=0.7$. Which part of the final uncertainty would remain if the satellites were perfect? (About ±0.5 of the ±0.7, by their own Figure 2, since climate models disagree on how the lid changes.)

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: The grey ceiling
> A low cloud deck over cool water, held down by sinking warm air and stirred by the cooling of its own top.
>
> **Try:** Warm only the sea by 2 K: the layer grows and evaporation takes over, toward break-up. Reset and warm only the sky: a lower, moister, safer deck. Now both, 1 K for the sea and 1.2 K for the sky: the two effects largely cancel, and what is left is the low-cloud feedback. Last, set 'stirring by moisture' to 0 and repeat the last step: the deck now gets slightly lower instead of higher.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_cloud_deck.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_cloud_deck.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter
> [!abstract] Links
> **Builds on:** [[GC11 The Gill Response and the Walker Circulation]] (uniform temperature aloft), [[GC15 The Surface Layer - Log Law and Monin-Obukhov Theory]], [[GC25 Stochastic Climate and Local Air-Sea Coupling]], [[Cloud Radiative Effect]] · **Leads to:** [[GC35 The Tropical Atlantic]] (model bias), [[GC31 The Circulation under Warming]] · **Concepts:** [[Stratocumulus]], [[Estimated Inversion Strength]], [[Cloud-Top Entrainment]], [[Cloud-Controlling Factors]], [[Pattern Effect]]

## Summary
- Low clouds need a lid: warm sinking air over a cool sea. The sinking is set by radiative cooling and by the lapse rate of distant storms, (GC33.1).
- Entrained air is moistened from below, (GC33.2). The deck is stirred from its top by radiative cooling.
- Height $h=w_e/\mathcal D$, adjustment in about three days.
- Warming strengthens the lid (more cloud) and increases evaporation (less cloud). Observations say that the second wins: local feedback $1.0\pm0.7$ W m⁻² K⁻¹.
- This lifts climate sensitivity from 2.4 to 3.0 K. Errors on the high side cost more than on the low side.
- The pattern of warming changes the feedback with time.

## Practice
1. Clear air cools by 1.5 K a day, the stratification is 5 K km⁻¹. Speed of sinking? How long from 5 km to 1 km?
2. Entrainment 5 mm s⁻¹, vapour 9 g kg⁻¹ below and 2 above the lid. Evaporation needed for a steady state?
3. A deck drifts at 7 m s⁻¹ and has $\mathcal D=4\times10^{-6}$ s⁻¹. How far behind its surroundings does it lag, in km?
4. Compute climate sensitivity for a low-cloud feedback of 0.6 W m⁻² K⁻¹.
5. A model uses LTS instead of EIS. Will its low-cloud feedback be too high or too low?

> [!example]- Solutions
> 1. 0.3 km a day (3.5 mm s⁻¹); 13 days. The air above the deck left the storms about two weeks ago.
> 2. $1.2\times0.005\times7\times10^{-3}\times2.5\times10^6=105$ W m⁻².
> 3. $7/4\times10^{-6}=1750$ km. The cloud at a place belongs to the sea of three days upstream. Klein et al. note that clouds correlate best with *upwind* conditions.
> 4. $3.43/(1.41-0.6)=4.2$ K.
> 5. LTS grows with the moist adiabat even without a stronger lid; the model gets too much cloud in a warm climate, a feedback too low (or even negative).

### Longer problems
1. Show from (GC33.3)–(GC33.5) that with $b=0$ the sensible heat flux at the surface is $(1-A)\Delta F$, whatever the lid.
2. Combine (GC33.9) with an observed value: sea anomalies off Peru last 9 months, elsewhere 5, for the same mixed layer of 50 m. What cloud feedback $\lambda_c$ follows?
3. The east lags: sea +0.3 K per K of global warming instead of 0.7, EIS +0.4 instead of 0.14. Sensitivities: $-\partial R/\partial\mathrm{SST}$ equivalent to 1.8 W m⁻² K⁻¹ of warming per K, and $-1.9$ per K of EIS. Compare the local feedbacks.

> [!example]- Solutions to the longer problems
> **1.** Steady heat balance: $C_TV(\theta_s-\theta)+w_e(\theta_+-\theta)-\Delta F/\rho c_p=0$. Insert $w_e(\theta_+-\theta)=A\Delta F/\rho c_p$: surface flux $=(1-A)\Delta F$. The lid drops out: a stronger lid lets through less air, but each kilogram brings more heat. The product stays.
>
> **2.** $c=1025\times3990\times50=2.05\times10^8$. $\lambda_a=c/\tau=2.05\times10^8/1.31\times10^7=15.6$; with cloud $8.7$. $\lambda_c=7$ W m⁻² K⁻¹.
>
> **3.** Usual: $1.8\times0.7-1.9\times0.14=1.0$. Lagging: $1.8\times0.3-1.9\times0.4=-0.2$. The cloud feedback changes sign while the pattern lasts. (The two sensitivities are chosen to reproduce the consensus value of 1.0; they are not from the paper.)

## Provenance
| Part | Source (read for this note) |
|---|---|
| Regimes, sinking, vapour step, jump condition | Randall 2004, ch. 6, PDF pp. 190–196 (eqs. 6.27–6.32); Lilly 1968 and Schubert et al. 1995 not read |
| Controlling factors, feedback estimate, sensitivity, 300 days, pattern | Klein et al. 2017, *Surv. Geophys.* 38, 1307–1329, pp. 1307–1323 read in full; studies cited there not read |
| IPCC assessment | AR6 WGI ch. 7, §7.4.2.4, report pp. 973–974 |
| Warm bias off Africa | Foltz et al. 2019, *Front. Mar. Sci.* 6:206, p. 15 |
| Parasol and the rain belt | Wang, Xie & Carton 2004, pp. 3–4 |
| Bulk model: constants $A$, $b$, all results; moist adiabat | own, `scripts/gc_borderlands.py` |
| EIS formula, decoupling, droplets, smoke, ship tracks | general knowledge; derivations own |
| Schneider et al. 2019 (break-up) | **not read**; only its existence and subject are used |
