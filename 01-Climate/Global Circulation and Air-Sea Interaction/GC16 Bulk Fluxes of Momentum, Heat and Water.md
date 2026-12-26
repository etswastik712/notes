---
title: GC16 Bulk Fluxes of Momentum, Heat and Water
aliases: [GC16, Bulk fluxes chapter, Air-sea fluxes chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC16
part: C
by: [paper, own-notes]
status: draft
prereq: ["[[GC15 The Surface Layer - Log Law and Monin-Obukhov Theory]]", "[[CL22 The Ocean's Ledger I - Accounting for Energy]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC16 · Bulk Fluxes of Momentum, Heat and Water

◀ [[GC15 The Surface Layer - Log Law and Monin-Obukhov Theory]] · [[Global Circulation - Course Map|Course Map]] · [[GC17 The Ocean Mixed Layer]] ▶

> [!key] After this chapter you can
> - derive the bulk formulas and know what is hidden in their coefficients,
> - compute stress, latent and sensible heat for any weather,
> - say which measurement limits the accuracy, and why averages of wind give wrong fluxes,
> - explain why the global ocean heat budget **cannot** be closed from fluxes, and what is used instead.

## 1. From profiles to bulk formulas
Temperature and humidity have logarithmic profiles too, with their own roughness lengths. Eliminate the friction velocity between two profiles:

> [!derivation] Bulk formulas
> **1.** Let $\theta_*=-\overline{w'\theta'}/u_*$. As in GC15: $\bar\theta(z)-\theta_s=\dfrac{\theta_*}\kappa\left[\ln\dfrac z{z_{0t}}-\psi_h\right]$.
> **2.** Multiply with $u_*=\kappa U/[\ln(z/z_0)-\psi_m]$:
> $$\overline{w'\theta'}=C_HU(\theta_s-\bar\theta),\qquad C_H=\frac{\kappa}{\ln(z/z_0)-\psi_m}\cdot\frac{\kappa}{\ln(z/z_{0t})-\psi_h}.$$
> **3.** So, with $U$ the wind *relative to the water*:
> $$\boxed{\begin{aligned}\tau&=\rho\,C_D\,U^2\\Q_H&=\rho c_p\,C_H\,U\,(\theta_s-\theta_a)\\Q_E&=\rho L_v\,C_E\,U\,(q_\text{sat}(T_s)-q_a)\end{aligned}}\tag{GC16.1}$$

Two factors, one from the wind, one from the scalar: $C_E=\sqrt{C_D}\times(\dots)$. The computation needs iteration: the stability depends on the fluxes that we want to compute.

> [!intuition] Why the drag grows with the wind but evaporation hardly does
> Waves give the wind something to *push* against: pressure on their fronts transfers momentum. Nothing pushes heat or vapour. They must cross the last tenth of a millimetre by molecular diffusion, whether there are waves or not. So $C_D$ doubles from 5 to 20 m s⁻¹ while $C_E$ grows by about 10 %. In hurricanes this difference decides over life and death of the storm (GC20).

![[fig_gc16_bulk_fluxes.png|900]]
*Figure GC16.1. (a) Transfer coefficients at 10 m. (b) Heat loss in three kinds of weather. (c) Ratio of sensible to latent heat: over cold water the sensible part matters, over warm water it hardly does. Script `fig_gc16.py`, module `gc_airsea.py` (an algorithm of the COARE 3.0 type written for this chapter).*

## 2. Four kinds of weather
| Situation | Stress (N m⁻²) | Sensible (W m⁻²) | Latent (W m⁻²) |
|---|---|---|---|
| Trades: 7 m s⁻¹, 28/27 °C, 80 % | 0.07 | 9 | 129 |
| Arabian Sea in July: 13 m s⁻¹, 27.5/27 °C, 82 % | 0.31 | 7 | 182 |
| Cold outbreak: 15 m s⁻¹, 20/3 °C, 60 % | 0.56 | 430 | 707 |
| Fog: 7 m s⁻¹, 12/15 °C, 95 % | 0.05 | −23 | −27 |

- **Trades:** almost all heat leaves as vapour. Evaporation 4.6 mm a day.
- **Cold outbreak:** 1100 W m⁻², seven times the annual-mean sunlight absorbed there. Edson (2009) reports more than 1200 W m⁻² in measurements over the Gulf Stream, whose climatological winter loss approaches 400. A few storms a winter carry most of the heat.
- **Fog:** vapour condenses *on the sea*. The flux is small also because the air is stable.

> [!connection] Why the subtropics, not the equator, water the planet
> Evaporation needs wind and dry air. The doldrums have warm water (30 °C) but neither: 54 W m⁻² in calm air at 1.5 m s⁻¹. Without *gustiness*, the small wind that convection itself makes, the formula would give nearly nothing. The trades evaporate and carry vapour to the rain belt: the lower branch of the Hadley cell (GC01).

> [!derivation] How evaporation limits the sea temperature
> $q_\text{sat}$ rises 6–7 % per K. If relative humidity and wind remain fixed, warming sea and air together by 1 K raises $Q_E$ by 5.7 %: +7 W m⁻². If only the *sea* warms by 1 K, the loss rises by 51 W m⁻². So a local warm patch in the sea is erased quickly (a 50 m layer in $C/\lambda=2\times10^8/51$ s, 7 weeks), and a global warming is not. This difference returns in GC25.

## 3. How well do we know them?
Take the trades as a base (138 W m⁻²) and make small errors:

| Error | Change of heat loss |
|---|---|
| Sea surface temperature +0.1 K | +4.9 W m⁻² |
| Air temperature +0.1 K (at fixed vapour) | −1.5 |
| Specific humidity +0.1 g kg⁻¹ | −2.5 |
| Wind +0.1 m s⁻¹ | +1.7 |

The planet's energy imbalance is less than 1 W m⁻² (GC01). To see it in fluxes one would need the sea temperature to 0.02 K *without bias*, everywhere. Satellites give near-surface humidity to about 1 g kg⁻¹ (25 W m⁻²).

> [!verify] The ledger that does not close
> Averaged over the world ocean the heat flux must equal the ocean's warming, below 1 W m⁻². Most published products give values "up to an order of magnitude larger" (Cronin et al. 2019). Twelve products differ locally by up to 30 W m⁻² (standard deviation). Agreement between them is no proof either: they share formulas. That is why ocean warming is measured with thermometers (Argo), not as a balance of fluxes. A good moored buoy reaches 8 W m⁻².

> [!pitfall] Flux of the mean is not the mean of the flux
> Average the wind vector over a month, then compute the stress. Gusts and changing directions have disappeared. For a wind with mean 5 m s⁻¹ and fluctuations of 4 m s⁻¹ in each direction: latent heat 96 instead of 126 W m⁻², stress 0.032 instead of 0.069 N m⁻². Half of the momentum comes from *variability*. Fluxes must be calculated every few hours, then averaged.

## 4. Corrections that matter
> [!derivation] The cool skin
> The sea loses heat (latent, sensible, longwave) at its very surface. Through the last fraction of a millimetre it must be conducted: $Q=k\,\Delta T/\delta$, with $\delta\approx6\nu/u_{*w}$. For 7 m s⁻¹: $\delta=0.6$ mm, $Q=190$ W m⁻², $k=0.6$ W m⁻¹ K⁻¹:
> $$\Delta T=\frac{Q\delta}k\approx0.2\ \text{K}.\tag{GC16.2}$$
> The skin that evaporates and that satellites see is 0.2 K colder than the water a buoy measures. By the table: about 10 W m⁻².

- **Warm layer.** On calm sunny days the upper metre warms by 1–3 K (GC17). Using night temperatures only gives errors of 5–10 W m⁻² in the long-term mean.
- **Currents.** The formula contains the wind *relative to the water*. Wind 8 m s⁻¹ over a current of 1 m s⁻¹ in the same direction: stress 26 % smaller. Wind over an eddy always opposes it on balance and drains its energy (GC30).
- **Spray.** Above 15–20 m s⁻¹ droplets evaporate on their own account. The size of the effect is uncertain.

> [!derivation] A feedback with a name: wind–evaporation–SST
> Trades blow from the south-east south of the equator, from the north-east north of it. Let the sea be slightly warmer in the north. Air flows toward the warmth, northward across the equator. Coriolis turns it: to the left (west) in the south, where it *strengthens* the easterlies; to the right (east) in the north, where it *weakens* them. More evaporation cools the south, less warms the north: the contrast grows.
> This is one reason why rain belts stay on one side of the equator (GC12), and it lets anomalies wander westward and equatorward. (Defined in Cai et al. 2019, Box 1.)

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: How much does the sea give the air?
> Set wind, temperatures and humidity and read stress, evaporation and heat loss.
>
> **Try:** Defaults are the trade winds: about 130 W/m² of evaporation. Try a winter storm over the Gulf Stream (wind 15, sea 20, air 3 °C, humidity 60 %): more than 1100 W/m². Then fog (wind 7, sea 12, air 15 °C, 95 %): the flux turns round and vapour condenses on the sea.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_bulk_flux.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_bulk_flux.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Reading a flux: three climates
Same wind (8 m s⁻¹), humidity 80 %, air 1 K colder than the sea; only the temperature differs:

| SST | $q_s$ | Evaporation | Bowen ratio |
|---|---|---|---|
| 5 °C | 5.2 g kg⁻¹ | 36 W m⁻² | 0.32 |
| 15 °C | 10.2 | 69 | 0.17 |
| 27 °C | 21.6 | 143 | 0.08 |

> [!derivation] Why the Bowen ratio falls with temperature
> $$Bo=\frac{c_p\,\Delta T}{L\,\Delta q}\approx\frac{c_p}{L}\,\frac{\Delta T}{q_s(1-RH)+RH\,q_s'\Delta T} ,$$
> and $q_s$ doubles every 11 K. A cold sea loses heat by *warming* the air, a warm one by *moistening* it. Moist air travels further before giving off its heat (when it rains); dry warmth is lost to the nearest cold front. This is why tropical oceans influence remote regions and polar ones their neighbourhood.

## Going deeper II · Seven per cent, and yet only two
A great puzzle of climate change can be solved with the bulk formula.

> [!derivation] What must give way?
> **1.** Warm the sea and the air by 1 K at the same relative humidity: evaporation $\propto q_s(1-RH)+\dots$ rises by **6.0 %**.
> **2.** The energy budget of the surface permits only about 2 % per K ([[GC31 The Circulation under Warming|GC31]]).
> **3.** So something in $\rho L C_EU(q_s-q_a)$ must change. Solve for the necessary relative humidity at constant wind: from 80.0 to **80.9 %**. That is all.
> **4.** Alternatively: 4 % less wind, or an air–sea temperature difference smaller by a few tenths of a degree.

> [!intuition] A lever, not a pump
> Evaporation is not "driven" by the 7 %. It is the energy budget that determines how much can evaporate; humidity, wind and temperature difference adjust in tiny steps until the bulk formula agrees. If you prescribe SST in a model, you cut this lever and believe in the 6 %.

## Going deeper III · A budget for a real place
> [!example] Worked example 3 · Bay of Bengal, two weeks in June
> Before onset: sun 230, infrared −45, evaporation −90, sensible −3: **+92** W m⁻². Layer of 20 m, of which 10 % of the sunlight escapes below (−23): +69. Warming: $69/(4.1\times10^6\times20)=0.073$ K a day, *a degree in two weeks*.
> After onset: sun 120 (clouds), infrared −30, evaporation −160 (wind 11 m s⁻¹), sensible −10: **−80**. Layer 40 m: −0.04 K a day.
> The sea prepares the rain and pays for it. Evaporation contributes −70, clouds −110 to the change: *both* matter. (Numbers rounded, typical of buoy reports; not taken from one source.)

> [!derivation] Error of a mean
> Evaporation is a product. If wind and humidity difference are averaged *first*, one loses $\overline{U'\Delta q'}$. In trade winds small (2–3 %); in winter over the Gulf Stream, where cold dry air comes *with* strong wind, up to 30 %: monthly means of the variables must never be put into the bulk formula. Compute hourly, then average.

> [!connection] How would you measure it directly?
> By *eddy covariance*: measure $w'$ and $q'$ ten times a second and take $\overline{w'q'}$. On a ship, its motion (metres per second) must be removed to find $w'$ of a few decimetres per second. All coefficients in this chapter come from some thousands of such hours. In storms above 25 m s⁻¹ there are hardly any.

## Going deeper IV · The fourth flux: salt, dust and drops
Momentum, heat and water are not all that crosses the surface. The wind also throws the sea itself into the air. De Leeuw and colleagues review what is known.

**How a drop is made.** In their account whitecaps form in winds above about 9 m s⁻¹: waves break and carry air under water. The bubbles rise and burst. The film of the bubble tears into many very small drops; then the hole closes and a jet shoots up which breaks into one to six larger drops. In strong wind the crests are also torn off directly: spume, large drops which fall back within seconds. When the water evaporates a grain of salt remains.

> [!derivation] How much salt, and how long does it stay?
> **1.** A widely used formula for the mass flux:
> $$F=1.37\times10^{-13}\,U_{10}^{3.41}\ \ \text{kg m}^{-2}\,\text{s}^{-1}.$$
> **2.** The power 3.41 is close to 3: the *power* the wind delivers to waves goes as $u_*^3$.
> **3.** One must average the power and not the wind. For a typical distribution of winds (Rayleigh) with a mean of 7.5 m s⁻¹, $\overline{U^{3.41}}=2.3\,\bar U^{3.41}$. Then $F=3.1\times10^{-10}$, or **3.5 Gt a year** over the oceans.
> **4.** Compare: desert dust and all soot together are of similar size or smaller. Sea salt is the largest natural aerosol by mass besides dust.
> **5.** A grain of radius 10 µm falls at 1.5 cm s⁻¹: 50 m in one hour. One of 1 µm needs four days, and rain gets it earlier. **Most of the mass falls back at once; what matters for climate are the few per cent of small grains.**

> [!key] Sensitivity to wind
> +10 % wind gives +38 % spray. Evaporation would rise by 10 %, stress by about 25 %. Of all fluxes this is the one that reacts most strongly to storms, and the one with the least certain formula: models differ in the emitted mass by a factor of about five.

**What it does.**
- *Scatters sunlight.* The estimates quoted: around −4 W m⁻² over cloud-free oceans from satellite data for all marine aerosol, and only −0.8 W m⁻² for sea salt in all-sky conditions from a model. In between lies the question of what "clear" means and which particles count.
- *Makes cloud drops.* Marine air is clean, and in clean air clouds are sensitive: 30–45 % more droplets at the same amount of water make their radius 10–15 % smaller and the cloud brighter. (Check: at fixed water $r\propto N^{-1/3}$; $1.3^{-1/3}=0.92$ and $1.45^{-1/3}=0.88$. The first is a bit less than quoted.)
- *Feeds back on wind.* Over the Southern Ocean winds rose by some 0.45 m s⁻¹ per decade; a model study found cloud nuclei up by more than 20 % for this reason. A change in circulation then changes the clouds *without any change in human aerosol*.
- *Carries organics.* Where plankton blooms, the smallest spray particles are largely organic. Biology takes part in the optical properties of the air above.

> [!pitfall] Does it change the heat flux?
> Spray evaporates and could move heat past the normal route through the surface. In moderate wind it is irrelevant. In a hurricane, where air and water become a mixture, it could be important for the ratio $C_k/C_D$ (GC20), and nobody has measured it well: instruments drown.

## Going deeper V · What an error of 30 W m⁻² means
Tomczak and Godfrey state the uncertainty of the heat flux in units an oceanographer can feel. Solar radiation is known to 10–20 %, evaporation in many regions to 30 W m⁻².

> [!derivation] From flux error to temperature error
> $$\frac{dT}{dt}=\frac{\delta Q}{\rho c_pH}=\frac{30}{1025\times3990\times50}=1.5\times10^{-7}\ \text{K s}^{-1}\approx0.4\ \text{K per month}.$$
> The authors say about 0.5 °C a month for 50 m. After a year that is 5 K: a model driven by such fluxes alone, without anything to hold the temperature, is useless within a season.

*What holds it?* The bulk formula itself: with fluxes computed from the model's own temperature, a surface that is 1 K too warm loses 20–40 W m⁻² more. The error of 30 W m⁻² then causes about 1 K, not 5 K a year. This is why ocean models are forced with *air* temperature, humidity and wind, never with prescribed fluxes, and why it hides errors as well: the sea surface temperature looks fine while the heat flux is wrong (GC32).

## Reading the papers
**Cronin et al. (2019).** A plan for observations, and as such more interesting than it sounds, since it says what is *not* known. Target for daily net heat flux: random error 15 W m⁻², bias below 5 W m⁻²; for stress ±0.01 and 0.005 N m⁻². Today this is reached *only* at moorings of the reference network and on well-equipped research ships. For the global ocean, satellites are to be adapted, above all for measuring temperature and humidity of the air directly above the water, their weakest point. Compare 5 W m⁻² with the 0.9 W m⁻² of the Earth's imbalance: even the *goal* does not allow the warming to be read off surface fluxes. One must measure the heat in the sea.

**Gentemann et al. (2020), *FluxSat*.** The proposal of a satellite which measures wind, sea temperature, air temperature and humidity *at the same time and place*. At present they come from different satellites hours apart, and the error is largest precisely where the fluxes vary most, near fronts and storms. The lesson for this chapter: a product of four variables needs simultaneous factors.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Obukhov Length]], [[Bulk Aerodynamic Formulas]] (numbers of the climate course: slightly larger constants), [[Sea Surface Energy Budget]] · **Leads to:** [[GC17 The Ocean Mixed Layer]], [[GC18 Freshwater, Salinity and Buoyancy]], [[GC20 Tropical Cyclones]], stochastic climate (GC25) · **Concepts:** [[Bowen Ratio over the Sea]], [[Cool Skin]], [[Wind-Evaporation-SST Feedback]].

## Summary
> [!summary] Cheat sheet
> - $\tau=\rho C_DU^2$, $Q=\rho C\,U\,\Delta$; $C_D$ 1–2.4, $C_E\approx1.1$–1.3 (×10⁻³).
> - Trades 130 W m⁻² latent; cold outbreaks over 1000 in total.
> - Accuracy ±5 % for the mean coefficient, ±25 % for a single hour; global budget not closed.
> - Use relative wind, skin temperature, high-frequency data.

## Practice
1. Compute $Q_E$ and $Q_H$ for $U=8$ m s⁻¹, $T_s=20$, $T_a=18$ °C, RH 75 % with $C_E=C_H=1.2\times10^{-3}$ (p = 1013 hPa).
2. Why does the Bowen ratio rise so steeply toward cold water?
3. A dry, cold wind blows from a continent over a warm sea. How do fluxes change with distance from the coast?
4. The relative humidity over the sea stays near 80 % in all climates. Give a reason from the budget of vapour in the boundary layer.

> [!example]- Solutions
> 1. $q_s=0.98\times14.5=14.2$ g kg⁻¹ (salt), $q_a=0.75\times12.8=9.6$. $Q_E=1.2\times2.45\times10^6\times1.2\times10^{-3}\times8\times4.6\times10^{-3}=130$ W m⁻². $Q_H=1.2\times1004\times1.2\times10^{-3}\times8\times1.9=22$.
> 2. $q_\text{sat}$ grows exponentially with $T$, $c_p\Delta T$ does not: with the same $\Delta T$ and RH the denominator falls by a factor of six from 28 to 0 °C.
> 3. Air warms and moistens, so the differences decrease; the largest loss is within the first few hundred kilometres. The boundary layer deepens and brings down dry air, which keeps evaporation going.
> 4. Evaporation $\propto(1-\text{RH})$ must balance the drying by air mixed in from above. If RH rises, evaporation stops; if it falls, evaporation jumps. 80 % is where these meet.

### Longer problems
1. The sea is 29 °C, air 28 °C with 75 % humidity, wind 6 m s⁻¹. Latent heat ($C_E=1.2\times10^{-3}$, $q_s(29)=0.0247$ incl. salt, $q_\text{sat}(28)=0.0238$)?
2. An error of 0.3 K in air temperature and 0.5 g kg⁻¹ in humidity: which one harms more?
3. Relative wind: a current of 1 m s⁻¹ flows with a wind of 8 m s⁻¹. How much does the stress fall?

> [!example]- Solutions to the longer problems
> **1.** $\Delta q=0.0247-0.0178=0.0069$; $1.2\times2.5\times10^6\times1.2\times10^{-3}\times6\times0.0069=149$ W m⁻².
>
> **2.** $0.5\times10^{-3}\times2.5\times10^6=1250$ against $0.3\times1004=301$ J kg⁻¹: humidity four times. With 6 m s⁻¹: 11 and 2.6 W m⁻².
>
> **3.** $(7/8)^2=0.77$: −23 %. In the Agulhas or the equatorial current this is not a detail.

### Problems on the book sections
1. Wind blows half of the time at 5 and half at 15 m s⁻¹. Compare the spray flux to that of a steady 10.

> [!example]- Solutions
> **1.** $\frac12(5^{3.41}+15^{3.41})/10^{3.41}=\frac12(0.094+3.99)=2.04$: twice.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–2 formulas, measured extremes, waves | Edson 2009, §§2–4 |
| §3 uncertainties, §4 skin, diurnal, currents, coefficient accuracy | Cronin et al. 2019, sections on quantification, parameterisation and gridded products |
| Wind–evaporation–SST | Cai et al. 2019, *Science*, Box 1 |
| Skin formula with factor 6; spray; relative humidity argument | general knowledge, not sourced here |
| all tables, averaging error, Figure | `scripts/gc_airsea.py`, `scripts/fig_gc16.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Sea spray and marine aerosol: formation, flux formula, residence, radiative and cloud effects, Southern Ocean winds, organics | de Leeuw et al. 2014, ch. 4 in Liss & Johnson (eds.), *Ocean–Atmosphere Interactions of Gases and Particles*, pp. 175–177 and 202–207; global mass, settling times and the $N^{-1/3}$ check computed here; comparison with dust and soot is general knowledge |
| Uncertainty of heat fluxes | Tomczak & Godfrey, ch. 18, pp. 313–316 |

"Seven times the annual-mean sunlight": 1137 W m⁻² against about 160 at 35–40° N (my estimate).
