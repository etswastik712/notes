---
title: GC15 The Surface Layer - Log Law and Monin-Obukhov Theory
aliases: [GC15, Surface layer chapter, Monin-Obukhov chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC15
part: C
by: [paper, textbook, own-notes]
status: draft
prereq: ["[[CL13 Horizontal Motion - Geostrophic Balance and Friction]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC15 · The Surface Layer: Log Law and Monin–Obukhov Theory

◀ [[GC14 The Madden-Julian Oscillation]] · [[Global Circulation - Course Map|Course Map]] · [[GC16 Bulk Fluxes of Momentum, Heat and Water]] ▶

> [!key] After this chapter you can
> - say why the wind increases with the **logarithm** of height, and derive it from dimensions alone,
> - define friction velocity, roughness length and Obukhov length, and estimate them,
> - correct a wind profile for heating or cooling from below,
> - explain how the sea makes its own roughness, and why it is still a hundred times smoother than a meadow.

Everything the atmosphere and ocean give each other passes through a few tens of metres of air and a few millimetres of water. Part C is about this bottleneck. No instrument covers the oceans with direct measurements of fluxes. What we have are winds, temperatures and humidities, and a theory that turns them into fluxes. This chapter is the theory.

## 1. Turbulence does the carrying
Split the wind into mean and fluctuation, $u=\bar u+u'$, $w=w'$. Air that moves up ($w'>0$) comes from below, where the wind is slower: $u'<0$. On average $\overline{u'w'}<0$: momentum goes *down*. The stress is
$$\tau=-\rho\,\overline{u'w'}\equiv\rho u_*^2,$$
which defines the **friction velocity** $u_*$, a wind speed made from a stress. Typical: 0.3 m s⁻¹, for winds of 8–10 m s⁻¹ over the sea.

> [!example] Worked example 1 · why molecules are irrelevant
> At 10 m height with $u_*=0.5$ m s⁻¹ the shear is 0.125 s⁻¹. The molecular stress is $\rho\nu\times0.125=2.3\times10^{-6}$ N m⁻², the turbulent one 0.3 N m⁻²: a hundred thousand times more. Molecules matter only in the last millimetre.

> [!derivation] The constant-flux layer
> The momentum equation says $\partial_z\tau=\rho\times$ (acceleration, pressure gradient, Coriolis) $\sim\rho fU=1.2\times10^{-4}\times10=1.2\times10^{-3}$ N m⁻³. A stress of 0.1 N m⁻² changes by 10 % over 10 m, and vanishes over about 100 m or more. In the lowest tenth of the boundary layer we may treat $\tau$ as constant. That is the **surface layer**. Its luck: a flux measured at 10 m *is* the flux at the surface.

## 2. The logarithm from dimensions
> [!derivation] Log law
> **1.** Neutral air, far above the roughness elements, far below the top. What can the shear $\partial_z\bar u$ depend on? On $u_*$ (how much momentum is transported) and on $z$ (the size of the eddies that fit between here and the ground). On nothing else.
> **2.** The only combination with the dimension 1/time is $u_*/z$:
> $$\frac{\partial\bar u}{\partial z}=\frac{u_*}{\kappa z},\qquad\kappa=0.4\ \text{(measured)}.$$
> **3.** Integrate from the height $z_0$ at which the wind extrapolates to zero:
> $$\boxed{\bar u(z)=\frac{u_*}{\kappa}\ln\frac z{z_0}}\tag{GC15.1}$$

> [!intuition] Every doubling of the height gives the same gain
> Eddies at 10 m are ten times bigger than at 1 m and mix ten times better, so they need ten times less shear to carry the same momentum. From 1 to 10 m the wind gains as much as from 10 to 100 m: $2.3\,u_*/\kappa$, about 1.7 m s⁻¹ for $u_*=0.3$.

The **roughness length** $z_0$ is not the height of the obstacles but about a tenth of it or less: 1 m for villages, 3 cm for prairie. With (GC15.1) stress follows from one wind reading:
$$\tau=\rho C_DU_{10}^2,\qquad C_{D}=\left[\frac{\kappa}{\ln(10\,\text{m}/z_0)}\right]^2 .\tag{GC15.2}$$
Villages: 0.030. Prairie: 0.0047. Sea: 0.001–0.002.

## 3. Heat from below, heat from above
When the ground is warmer than the air, buoyancy adds eddies; when it is colder, buoyancy destroys them. The energy equation of turbulence (stationary, simplified) says so:
$$\underbrace{-\overline{u'w'}\,\partial_z\bar u}_{\text{shear production}}+\underbrace{\frac g{\theta_v}\overline{w'\theta_v'}}_{\text{buoyancy}}=\varepsilon.$$

> [!derivation] The Obukhov length
> **1.** Shear production near the ground is $u_*^3/\kappa z$: large at the bottom, falling with height.
> **2.** The buoyancy term is constant with height.
> **3.** They are equal in size at the height
> $$\boxed{L=-\frac{u_*^3}{\kappa\,\dfrac g{\theta_v}\,\overline{w'\theta_v'}}}\tag{GC15.3}$$
> $L<0$: heated from below (unstable). $L>0$: cooled (stable). $|L|\to\infty$: neutral.
> **4.** Below $|L|$ the wind rules, above it buoyancy.

| Situation | $u_*$ | heat flux | $L$ |
|---|---|---|---|
| Land, sunny day | 0.3 m s⁻¹ | 300 W m⁻² | −8 m |
| Land, clear night | 0.15 | −30 | +10 m |
| Trade wind over the sea | 0.25 | 20 (with vapour) | −70 m |
| Cold outbreak over warm sea | 0.75 | 600 | −63 m |

Over the sea, water vapour counts too: moist air is lighter, and in the trades evaporation delivers as much buoyancy as the temperature difference (about 10 W m⁻² each).

> [!derivation] Monin–Obukhov similarity
> With one more quantity there is one more dimensionless number, $\zeta=z/L$, so
> $$\frac{\kappa z}{u_*}\frac{\partial\bar u}{\partial z}=\phi_m(\zeta),\tag{GC15.4}$$
> one function for all winds, heights and places. Dimensions cannot say *which* function. Measurements over fields, ice and sea give, approximately,
> $$\phi_m=(1-16\zeta)^{-1/4}\ (\zeta<0),\qquad\phi_m=1+5\zeta\ (\zeta>0),$$
> and for heat $\phi_h=\phi_m^2$ in the unstable case. Integrated:
> $$\boxed{\bar u=\frac{u_*}\kappa\left[\ln\frac z{z_0}-\psi_m\!\left(\frac zL\right)\right],\qquad\psi_m=\int_0^\zeta\frac{1-\phi_m}{\zeta'}\,d\zeta'}\tag{GC15.5}$$
> Stable: $\psi_m=-5z/L$, a **log-linear** profile.

![[fig_gc15_surface_layer.png|900]]
*Figure GC15.1. (a) Wind profiles for the same $u_*=0.3$ m s⁻¹. (b) Ratio of the gradient to the neutral one: heated air needs less shear, cooled air much more. (c) Roughness length of the sea. Script `fig_gc15.py`; the $\psi$ functions agree with direct integration of (GC15.5) to five digits.*

> [!pitfall] The same 10 m wind, two different stresses
> At given $U_{10}$ over the sea, $C_D$ is 1.6 (×10⁻³) for $z/L=-0.5$, 1.4 in neutral air and 0.9 for $z/L=+0.5$. Wind that blows from warm to cold water *lets go* of the sea: stress falls, and the wind above speeds up. This is one way in which ocean fronts write themselves into the wind (GC30).

**When it fails.** The theory needs flat, uniform ground, steady conditions and constant flux. It fails in very stable nights (turbulence comes in bursts), at the edge of forests, and immediately above waves.

## 4. The sea as a surface
Fields have a fixed roughness. The sea is roughened by the wind that blows over it.

> [!derivation] Charnock's relation
> The roughness is made by short waves, steepened by the stress and pulled flat by gravity. From $u_*$ and $g$ only one length can be made:
> $$z_0=\alpha\frac{u_*^2}g,\qquad\alpha\approx0.011\text{–}0.018 .\tag{GC15.6}$$
> In light wind the surface is smooth and viscosity decides: $z_0=0.11\,\nu/u_*$. Algorithms simply add the two. The sum has a **minimum near 3 m s⁻¹**, about 0.03 mm.

> [!example] Worked example 2 · how rough is a stormy sea?
> $U_{10}=20$ m s⁻¹, $u_*=0.91$: $z_0=0.018\times0.83/9.81=1.5$ mm. Waves of 8 m height have the roughness of a mown lawn. Long waves run nearly as fast as the wind and offer it no resistance; ripples centimetres long carry the stress.

> [!verify] Wind or waves?
> Young, short, slow waves are rougher than old ones. Should $\alpha$ depend on **wave age** $c_p/U_{10}$? Physically yes. In the data that Edson (2009) reviews a formula using only wind works just as well, because on the open sea wave age and wind go together: strong winds always find young seas, since storms move on before the waves mature. In light wind there is a surprise: old swell from distant storms can push the *air*, drag drops below the formula, and occasionally momentum goes upward.

> [!connection] Up into the boundary layer, down into the sea
> On the water side there is a surface layer too, with the *same stress*: $\rho_wu_{*w}^2=\rho_au_*^2$, so $u_{*w}=u_*/29$: 1 cm s⁻¹. The same log law applies some metres below, but waves disturb it (GC17). Above the surface layer rotation enters and the wind turns: [[Ekman Spiral]].

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: How much does the sea give the air?
> Set wind, temperatures and humidity and read stress, evaporation and heat loss.
>
> **Try:** Defaults are the trade winds: about 130 W/m² of evaporation. Try a winter storm over the Gulf Stream (wind 15, sea 20, air 3 °C, humidity 60 %): more than 1100 W/m². Then fog (wind 7, sea 12, air 15 °C, 95 %): the flux turns round and vapour condenses on the sea.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_bulk_flux.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_bulk_flux.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Turbulence as an energy budget
Why does precisely the combination $u_*^3/(\kappa B)$ decide about the state of the layer? Because it is where two sources of turbulence are equal.

> [!derivation] Turbulent kinetic energy
> **1.** The energy of the fluctuations $e=\tfrac12\overline{u'^2+v'^2+w'^2}$ changes by
> $$\frac{\partial e}{\partial t}=\underbrace{-\overline{u'w'}\,\frac{\partial\bar u}{\partial z}}_{\text{shear: always a source}}+\underbrace{\frac g{\theta}\,\overline{w'\theta_v'}}_{\text{buoyancy: source or sink}}-\underbrace{\epsilon}_{\text{friction: sink}}+\text{transport}.\tag{GC15.D1}$$
> **2.** Near the ground $-\overline{u'w'}=u_*^2$ and $\partial_z\bar u=u_*/\kappa z$, thus shear production $u_*^3/\kappa z$: it falls with height as $1/z$.
> **3.** Buoyancy production $B=\frac g\theta\overline{w'\theta'_v}$ is the same at all heights.
> **4.** Equal at the height $z=u_*^3/(\kappa B)=|L|$. **Below $|L|$ the wind stirs, above it the heat.**

> [!example] Worked example 3 · same flux, different wind
> Tropical sea: sensible heat 10, latent 100 W m⁻². The *vapour* counts because moist air is lighter: $B=4.7\times10^{-4}$ m² s⁻³, of which about two fifths comes from vapour, although no temperature difference is needed for it.
> | $u_*$ | wind at 10 m | $L$ |
> |---|---|---|
> | 0.1 | 3 m s⁻¹ | −5 m |
> | 0.2 | 6 | −42 m |
> | 0.3 | 8–9 | −143 m |
>
> The third power makes the difference: at 3 m s⁻¹ convection already dominates at mast height; at 9 m s⁻¹ the surface layer is practically neutral. Over the whole mixed layer ($h=600$ m) convection has the velocity scale $w_*=(Bh)^{1/3}=0.66$ m s⁻¹: gusts at this strength keep evaporation alive even in calm.

## Going deeper II · Where is the end of the wind profile?
> [!derivation] Drag coefficient for any surface
> From the log law at 10 m: $C_D=\left[\kappa/\ln(10/z_0)\right]^2$.
> | Surface | $z_0$ | $C_D$ | $u_*$ at 8 m s⁻¹ |
> |---|---|---|---|
> | calm sea | 0.1 mm | 0.0012 | 0.28 |
> | storm sea | 1 mm | 0.0019 | 0.35 |
> | meadow | 3 cm | 0.0047 | 0.55 |
> | forest, town | 1 m | 0.030 | 1.4 |
>
> $z_0$ varies by $10^4$, $C_D$ by 25. The logarithm is forgiving: an error of a factor of two in the roughness of the sea changes $C_D$ by 13 %.

**Transfer of heat is not transfer of momentum.** On rough surfaces, momentum is passed on by *pressure* on the obstacles (waves, trees). For heat and vapour there is no equivalent; they have to get through the molecular skin at every obstacle. So the roughness length for heat is much smaller than for momentum, and in wind over 10 m s⁻¹ the drag coefficient increases, while the exchange coefficient for heat does not. That limits hurricanes ([[GC20 Tropical Cyclones|GC20]]).

> [!pitfall] Three misuses of the log law
> 1. Over waves younger than the wind (fetch limited, near coasts) the sea is rougher than Charnock says.
> 2. *Swell* faster than the wind pushes the air: the stress may even reverse and $C_D$ loses its meaning.
> 3. In stable air above cold water, turbulence becomes intermittent; similarity theory works only up to $z/L\approx1$.

> [!intuition] Day and night, land and sea
> Over land at noon $L=-10$ m, at night $+20$ m: twice a day the character of the air changes. Over the ocean, whose temperature barely varies, $L$ is of the order −50 to −150 m throughout. The sea's boundary layer is thus a *steady* one, of 500–700 m depth, with small cumulus above: the largest and least varied type of weather on Earth.

## Going deeper III · Above the surface layer: a day over land, and none over the sea
The log law covers the lowest tenth. What does the rest of the boundary layer do? Over land it lives through a daily cycle that the sea hardly knows. Stull's textbook describes it in detail; here are the parts that can be derived.

> [!derivation] How deep does the mixed layer grow by the afternoon?
> **1.** At sunrise the potential temperature increases with height, $\theta=\theta_0+\gamma z$.
> **2.** The Sun heats the ground, and thermals mix the lowest layer to one $\theta$. To reach the height $h$ the layer must be as warm as the air at $h$: $\theta_m=\theta_0+\gamma h$.
> **3.** The heat needed is the triangle between the old profile and the new, $\frac12\gamma h^2$. It must equal the heat supplied, $\int F\,dt$ with $F=H/(\rho c_p)$:
> $$\boxed{h=\sqrt{\frac{2}{\gamma}\int F\,dt}}\tag{GC15.B1}$$
> **4.** *Overshooting.* Thermals shoot through the top and pull warm air down. This entrainment flux is about 20 % of the surface flux ("Ball ratio", $A=0.2$). The layer gets more heat, and grows by the factor $\sqrt{1+2A}=1.18$.

> [!example] A summer day
> 300 W m⁻² for 6 hours, $\gamma=5$ K km⁻¹: 1.5 km by encroachment, 1.7 km with entrainment. The layer has warmed by 7 K. So (GC15.B1) alone gives 85 % of the answer; Stull says about 90 % of typical growth on sunny days with light wind.
> *Growth as a square root:* fast in the morning, when the inversion of the night is shallow, slow in the afternoon. And a strong inversion on top (a subsiding high) keeps the lid low: smog.

**After sunset** the ground cools and turbulence dies from the bottom up. A cold layer some 100–300 m deep forms, coldest below. Above it stays yesterday's mixed layer, without turbulence, still at uniform $\theta$: the **residual layer**. It is cut off from the ground until the next morning. Stull's formula for the depth of the cold layer gives $H_e=0.15\,M^{3/4}t^{1/2}$: after 12 hours 175 m in a wind of 10 m s⁻¹, 104 m in 5 m s⁻¹. The same loss of heat gives −6 K in the first and −10 K at the surface in the second. **Still nights are cold nights**, not since more heat is lost, but since it is taken from less air.

> [!derivation] The jet of the night
> **1.** By day, friction holds the wind in the mixed layer below geostrophic: $\mathbf u=\mathbf u_g+\mathbf u_a$ with a deficit $\mathbf u_a$.
> **2.** At sunset turbulence in the residual layer stops, and so does friction. What is left is $\partial_t\mathbf u_a=-f\,\mathbf k\times\mathbf u_a$.
> **3.** The deficit does not disappear. It **rotates**, clockwise in the northern hemisphere, with the period $2\pi/f$: 17 h at 45°, 24 h at 30°, 46 h at 15°.
> **4.** After half a period the deficit has become an excess: $\mathbf u=\mathbf u_g-\mathbf u_a$. If the day's wind was 7 of 10 m s⁻¹, the jet reaches 13.
> **5.** At 45° half a period is 8.5 hours: the maximum comes before dawn, at a few hundred metres, while the wind at the ground is calm.

> [!connection] Why this matters for climate
> At about 30° the free rotation period is one day, *the same as the forcing*: resonance. The low-level jets of the Great Plains, of Argentina and northern India blow at such latitudes, strongest at night, and carry moisture to nocturnal storms. Wind turbines 120 m high are built into this jet, and a forecast based on a 10 m wind misses it entirely.

**Why the sea has no day.** The daily heat input is the same, but 10 m of water warm by 0.2 K where the ground warms by 20. The air above the sea does not notice sunset. Its boundary layer is about 500–800 m deep, slightly unstable, day and night, and topped by clouds that are *thickest before sunrise*, because the cloud top cools to space all night while the Sun burns holes into it by day. The atmosphere's boundary layer over 70 % of the Earth is in a steady state that the textbook day never reaches.

> [!pitfall] Where "down the gradient" fails
> The log law assumes that flux follows gradient, $\overline{w'\theta'}=-K\,\partial_z\theta$. In the mixed layer by day $\partial_z\theta\approx0$ and yet the flux is large and upward; in its upper half $\theta$ even *increases* slightly with height while heat still goes up. The needed $K$ would be infinite and then negative. Thermals are as big as the layer: they bring their temperature from the ground and do not care for the local gradient. Models add a "non-local" term for this reason. In the ocean's mixed layer the same holds upside down (GC17).

> [!key] Rules for a parameterisation
> Stull lists what any formula for the unresolved must obey: physical sense, correct dimensions, correct tensor character and symmetry, no dependence on the choice of axes or on uniform motion, and the same budgets as the full equations. The Monin–Obukhov theory above passes. "Eddies mix momentum down the gradient" (GC04) passes all of them and is still wrong. Necessary, not sufficient.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Planetary Boundary Layer and Friction]], [[Wind Stress]] · **Leads to:** [[GC16 Bulk Fluxes of Momentum, Heat and Water]], [[GC17 The Ocean Mixed Layer]] · **Concepts:** [[Friction Velocity]], [[Logarithmic Wind Profile]], [[Obukhov Length]], [[Charnock Relation]] · **Across subjects:** dimensional analysis, similarity theory.

## Summary
> [!summary] Cheat sheet
> - $\tau=\rho u_*^2$, constant in the lowest tenth of the boundary layer.
> - $\bar u=(u_*/\kappa)[\ln(z/z_0)-\psi(z/L)]$.
> - $|L|$: height where buoyancy equals shear; −8 m on a sunny day on land, −70 m in the trades.
> - Sea: $z_0=\alpha u_*^2/g+0.11\nu/u_*$; 0.03 to 3 mm.

## Practice
1. Winds of 6 and 7 m s⁻¹ are measured at 4 and 16 m over a field in neutral air. Find $u_*$, $z_0$ and $\tau$.
2. A wind turbine hub is at 100 m. By what factor does the power density differ between hub and 10 m for $z_0=3$ cm? For the sea with $z_0=0.2$ mm?
3. With $u_*=0.3$ m s⁻¹ a heat flux of 300 W m⁻² gives $L=-8$ m. What happens to $L$ when the wind doubles? When is a surface layer "nearly neutral"?
4. Show from (GC15.4) and the stable $\phi_m$ that shear approaches a constant, $5u_*/\kappa L$, far above $L$. Interpret.

> [!example]- Solutions
> 1. $\Delta u=(u_*/\kappa)\ln4$: $u_*=0.4/1.386=0.29$ m s⁻¹. $\ln(4/z_0)=6\times0.4/0.29=8.3$: $z_0=1.0$ mm. $\tau=0.10$ N m⁻².
> 2. $(\ln(100/z_0)/\ln(10/z_0))^3$: land $(8.11/5.81)^3=2.7$; sea $(13.1/10.8)^3=1.8$.
> 3. $L\propto u_*^3$: −64 m. When $|L|$ is much larger than the height of measurement, i.e. strong wind.
> 4. $\partial_z\bar u=(u_*/\kappa z)(1+5z/L)\to5u_*/\kappa L$. Eddies no longer grow with height, their size is limited by stratification to about $L$.

### Longer problems
1. Wind at 2 m is 3.0 m s⁻¹, at 10 m 4.0 m s⁻¹ (neutral). Find $u_*$, $z_0$, stress.
2. At which height does turbulence change its character for $u_*=0.25$ m s⁻¹ and $H=300$ W m⁻² (dry land, noon)?
3. Why is a wind forecast for 100 m (wind turbines) harder at night?

> [!example]- Solutions to the longer problems
> **1.** $u_*=0.4\times1.0/\ln5=0.249$ m s⁻¹; $z_0=10\,e^{-0.4\times4/0.249}=0.016$ m: grass. $\tau=1.2\times0.062=0.074$ N m⁻².
>
> **2.** $B=\frac{9.81}{300}\cdot\frac{300}{1.2\times1004}=8.1\times10^{-3}$; $|L|=0.0156/(0.4\times8.1\times10^{-3})=4.8$ m. Above it: thermals.
>
> **3.** Stable: the profile depends on $z/L$ with $L\sim20$ m, 100 m lies outside the surface layer; turbulence intermittent, low-level jets. By day the mixed layer has nearly uniform wind.

### Problems on the book sections
1. Inversion of 8 K km⁻¹ under a subsiding high, 200 W m⁻² for 7 hours. Depth of the mixed layer without entrainment?
2. At which latitude does the nocturnal jet peak 12 hours after sunset?

> [!example]- Solutions
> **1.** $\int F\,dt=200\times25200/1205=4183$ K m; $h=\sqrt{2\times4183/0.008}=1020$ m.
>
> **2.** $\pi/f=12$ h: $f=7.27\times10^{-5}$, $\sin\varphi=0.5$: 30°.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–3 | Stull 2017, *Practical Meteorology*, Ch. 18, §18.4–18.5 (drag, log profile, Obukhov length; his stable coefficient is 6, not 5) |
| §4, similarity over the sea | Edson 2009, ECMWF workshop review, §§1–3; Cronin et al. 2019, *Front. Mar. Sci.* 6:430 |
| Dimensional derivation, $\phi$ exponents, Charnock range | standard; Charnock 1955 and Monin–Obukhov 1954 not read |
| numbers, Figure | `scripts/gc_airsea.py`, `scripts/fig_gc15.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Daily cycle, encroachment, entrainment ratio, stable layer, nocturnal jet, failure of K-theory, rules for parameterisations | Stull 2017, *Practical Meteorology*, ch. 18, pp. 695–701 and 715–716 (eqs. 18.3–18.9, 18.41–18.43); derivations of (GC15.B1), the factor 1.18 and the inertial rotation worked here; statements on marine stratus and regional jets are general knowledge |
