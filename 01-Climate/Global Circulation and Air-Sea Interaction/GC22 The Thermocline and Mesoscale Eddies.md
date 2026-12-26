---
title: GC22 The Thermocline and Mesoscale Eddies
aliases: [GC22, Thermocline chapter, Mesoscale eddies chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC22
part: D
by: [textbook, own-notes]
status: draft
prereq: ["[[GC21 Wind-Driven Gyres - Sverdrup, Stommel, Munk]]", "[[GC06 Baroclinic Instability]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/textbook, src/own-notes, status/draft]
---
# GC22 · The Thermocline and Mesoscale Eddies

◀ [[GC21 Wind-Driven Gyres - Sverdrup, Stommel, Munk]] · [[Global Circulation - Course Map|Course Map]] · [[GC23 The Southern Ocean]] ▶

> [!key] After this chapter you can
> - explain why a warm layer of a few hundred metres floats on 3 km of cold water,
> - distinguish two theories: a thermocline made by **wind** and one made by **mixing**,
> - trace water from the surface into the interior: ventilation, subduction, shadow zones,
> - say what ocean eddies are, how large, how fast, and what they do.

## 1. A strange fact
The mean temperature of the ocean is 3.5 °C. At the equator, under the hottest sun, water at 1000 m has 4–5 °C. If the surface were simply conducting its warmth downwards, the whole column would be warm after a few thousand years. *Something keeps bringing cold water.* The [[Thermocline and Pycnocline|thermocline]] is the front in this battle. Two answers exist, and both are right, at different depths.

## 2. Answer one: mixing against upwelling
> [!derivation] The abyssal recipe (Munk)
> **1.** Cold water sinks at a few polar places and must rise elsewhere. In the interior, upward motion of cold water is balanced by downward mixing of heat:
> $$w\frac{\partial T}{\partial z}=\kappa\frac{\partial^2T}{\partial z^2}\quad\Rightarrow\quad T=T_0+\Delta T\,e^{wz/\kappa}.\tag{GC22.1}$$
> **2.** Scale height $\kappa/w$. The observed profile between 1 and 4 km has about 800 m to 1 km.
> **3.** If 25–30 Sv rise over $3.6\times10^{14}$ m²: $w\approx10^{-7}$ m s⁻¹ (3 m a year!) and
> $$\kappa=w\times1000\ \text{m}\approx10^{-4}\ \text{m}^2\text{s}^{-1}.$$

Munk's number is a thousand times the molecular diffusivity of heat. Measurements by tracer release in the open thermocline find ten times *less*, $10^{-5}$ ([[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia|CL23]]). With that, only 4 Sv can rise.

> [!verify] The missing mixing
> Two ways out, and the ocean uses both: mixing is strong *in places*, above rough mountains where tides break, so that the average in the deep Indian and Pacific is of order $10^{-4}$ (Talley 2013); and much of the water rises without mixing, along sloping density surfaces in the Southern Ocean (GC23).

## 3. Answer two: wind and winter
In the upper kilometre of the subtropics water is young: tracers show that it left the surface within decades. It cannot be made by slow diffusion.

> [!derivation] Ventilation
> **1.** In winter density surfaces reach the sea surface in the northern part of the gyre: the **outcrops**.
> **2.** Ekman convergence pushes water down (30 m a year, GC21) out of the mixed layer. Below the mixed layer it is out of touch with the air, and conserves density and potential vorticity $f/h$.
> **3.** The Sverdrup drift takes it equatorward, *along* its density surface, down under lighter water.
> **4.** So the vertical profile of the subtropics is the horizontal profile of the winter sea surface, laid flat. Go down 100 m, or go north 500 km in winter: the same water.

> [!derivation] How deep?
> Layer of depth $H$, density contrast expressed by reduced gravity $g'$. Geostrophy plus Sverdrup balance:
> $$\beta\cdot\frac{g'}{2f^2}\frac{\partial H^2}{\partial x}=w_E\quad\Rightarrow\quad\boxed{H^2=H_e^2+\frac{2f^2}{\beta g'}\int_x^{x_e}|w_E|\,dx'}\tag{GC22.2}$$
> The layer gets deeper *westward*, as the square root of distance. $w_E=30$ m a year, $L=5000$ km, $g'=0.01$, 30°: about 370 m from pumping alone, 600 m with a shallower second layer (figure a) and $H_e=300$ m.
> The scale $H\sim(f^2w_EL/\beta g')^{1/2}$ contains no diffusivity. The upper thermocline would exist in an ocean without any mixing.

> [!pitfall] It is not a "warm-water layer pushed down by the sun"
> The sun reaches a hundred metres. The warm water *bowl* of the subtropics, deepest in the west below Bermuda and south of Japan, is made by wind. The same wind makes the sea level 1 m higher there: 1 m above corresponds to several hundred metres below, since $g'/g\approx1/500$ (isostasy as with icebergs).

**Shadow zones.** Water keeps $f/h$. A layer that thickens to the east cannot be reached by streamlines from the outcrop: an unventilated corner forms in the south-east of the gyre. There water is old and has lost its oxygen: the **oxygen minimum zones** off Peru, California, Namibia, and with another mechanism the Arabian Sea.

![[fig_gc22_thermocline.png|950]]
*Figure GC22.1. (a) Depth of the thermocline (shading) and of the lighter upper layer (orange, every 50 m) in a two-layer theory. (b) Equation (GC22.1). (c) First deformation radius and speed of long Rossby waves for a schematic ocean; dashed: atmosphere. Script `fig_gc22.py`.*

## 4. Eddies: the weather of the sea
Satellites show the ocean covered with vortices of 50–200 km diameter that live for months. They hold most of the ocean's kinetic energy, much more than the mean currents.

> [!derivation] Size and speed
> The sloping thermocline stores available potential energy (GC05); [[Baroclinic Instability]] (GC06) releases it. Size: the deformation radius
> $$L_d=\frac{NH}{\pi f},$$
> 110 km at 10°, 32 km at 30°, 16 km at 45°, 7 km at 60° (schematic stratification of figure c), against 1000 km in the atmosphere. Same instability, with a thirty times smaller scale, because $N H$ is 30 times smaller.
> **Drift:** nearly all go west, at about $\beta L_d^2$: 2 cm s⁻¹ at 30°, 0.4 at 45°. They do not follow the wind.

> [!intuition] Where does the energy go?
> The wind pumps the thermocline up like a spring: potential energy, a thousand times the kinetic energy of the mean flow (ratio $(L/L_d)^2$). Eddies are the release of the spring. Without them the wind would make the slopes steeper and steeper. This idea is the key to the Southern Ocean.

**What they do.**
1. *Stir along density surfaces*, with $K\sim10^3$ m² s⁻¹, ten million times more than mixing across them. Hence water masses are recognised over thousands of kilometres.
2. *Flatten slopes.* The effect on the mean state is like an overturning: light water goes over dense. (In coarse climate models a parameterisation does this job: Gent–McWilliams.)
3. *Carry heat poleward*, mainly in the Southern Ocean and in western boundary extensions.
4. *Speak to the atmosphere*, each with its warm or cold imprint (GC30).

> [!connection] A gap in climate models
> To resolve eddies one needs a grid finer than $L_d/2$: 15 km at 30°, 3 km at 60°. Most models used for the IPCC have 25–100 km. All climate projections depend on a formula instead of weather in the sea.

## 5. Why stratification matters now
Heat enters at the top. From 1970 to 2018 the density contrast of the upper 200 m increased by 4.9 ± 1.5 % (AR6). Consequences by the logic of this Part: shallower mixed layers for the same wind (GC17), less carbon downward (GC19), less oxygen, fewer nutrients upward, faster Rossby waves and El Niño waves (GC26).

## Going deeper I · Two layers and an outcrop
> [!derivation] The ventilated thermocline, step by step
> **1.** Two moving layers above a resting abyss, thicknesses $h_1$, $h_2$; $H=h_1+h_2$; reduced gravities $g_1'$ (between 1 and 2) and $g_2'$ (between 2 and abyss).
> **2.** Total Sverdrup balance: $g_2'H^2+g_1'h_1^2=g_2'H_e^2+\dfrac{2f^2}{\beta}\displaystyle\int_x^{x_e}|w_E|dx'$. (With one layer: GC22.2.)
> **3.** North of the outcrop line $y_o$ layer 2 is at the surface and gets the pumping. South of it layer 2 lies *beneath* layer 1, out of reach: it conserves $f/h_2$ along its path. Its streamlines are lines of constant $H$ (its pressure).
> **4.** At the outcrop $h_1=0$, thus $h_2=H$ and $f/h_2=f_o/H$. This relation between potential vorticity and $H$ holds *along the streamline forever*:
> $$\frac f{h_2}=\frac{f_o}H\quad\Rightarrow\quad\boxed{h_2=\frac f{f_o}H,\qquad h_1=\left(1-\frac f{f_o}\right)H}\tag{GC22.D1}$$
> **5.** Insert in 2: one equation for $H(x,y)$. Everything is known.

Read (GC22.D1): moving equatorward the lower layer gets *thinner in proportion to $f$*, squeezed by the layer above it. At 17.5° N with an outcrop at 35°: $f/f_o=0.52$, about half the bowl consists of water that came from the surface further north.

> [!intuition] Vorticity as a stamp
> When water leaves the mixed layer in March it gets a stamp: density, salinity, potential vorticity. It keeps the stamp for years. An oceanographer measuring $f/h$ in a layer at 500 m can tell at what latitude and in what kind of winter it was last at the surface.

**Only winter counts.** Ventilation happens in a few weeks at the end of winter, when the mixed layer is deepest and begins to retreat ("Stommel's demon"): water pushed down in autumn is caught again by the deepening layer. Therefore the interior ocean knows only *late-winter* temperatures: 5–10 K colder than the annual mean of the surface.

## Going deeper II · The two kinds of mixing
> [!derivation] Along and across
> | | along density surfaces | across |
> |---|---|---|
> | Diffusivity | $10^3$ m² s⁻¹ | $10^{-5}$–$10^{-4}$ |
> | Work against gravity | none | yes |
> | Spread in 10 years, $\sqrt{2Kt}$ | 800 km | 80 m |
>
> Across: turbulence must lift dense water. Of the kinetic energy dissipated, $\epsilon$, about a fifth becomes potential energy (Osborn):
> $$\kappa=0.2\,\frac{\epsilon}{N^2}.\tag{GC22.D2}$$
> $\epsilon=5\times10^{-10}$ W kg⁻¹ in the abyss with $N^2=10^{-6}$ s⁻²: $\kappa=10^{-4}$. The same $\epsilon$ in the thermocline ($N^2=10^{-4}$): $10^{-6}$. *Where stratification is weak a little stirring suffices.*

**Who stirs?** Tides running over rough bottom generate internal waves, which break: strong mixing up to 1 km above the Mid-Atlantic Ridge, none over smooth plains. Factor between the two: a hundred. An average means little.

## Going deeper III · An eddy's life
> [!example] Worked example 2 · energy and heat
> - *Potential against kinetic energy* of the gyre: $(L/L_d)^2=(1000/40)^2\approx600$. The gyre is a huge storage battery.
> - *A ring of the Agulhas:* 300 km wide, water 5 K warmer over 500 m: $\pi(1.5\times10^5)^2\times500\times4.1\times10^6\times5=7\times10^{20}$ J. Five a year: $3.6\times10^{21}$ J a year = **0.11 PW** into the South Atlantic, and with it salt for the overturning.

> [!derivation] How heat flux by eddies is measured
> $\rho c_p\overline{v'T'}$ from moorings: long series are needed, since the *product* fluctuates strongly. In the interior of gyres the value is almost zero; around the circumpolar current it is 0.3–0.5 PW: the poleward heat transport that is missing there, because no mean flow can cross (GC23).

> [!connection] What the parameterisation really does
> Gent and McWilliams (1990, not read) wrote eddy transport as an additional velocity that flattens density surfaces: $v^*=-\partial_z(K\,s)$. It *releases potential energy without mixing anything*: earlier models used horizontal diffusion, which mixed warm with cold water across fronts and produced a false, much too large upwelling. One of the most important improvements ever made to climate models was made on paper.

## Going deeper IV · The demon at the bottom of the mixed layer
§3 says that the subtropical profile is the *winter* sea surface laid flat. Why winter? Water is pushed down all year. In summer the surface is 10 K warmer, and summer water should be found below as well. It is not. Tomczak and Godfrey show it for the Indian Ocean: the temperature–salinity curve along the sea surface agrees with the vertical profile at 20°S only if it is taken from August to October, the end of the southern winter. In the literature this selection is known as Stommel's demon.

> [!derivation] Who escapes?
> **1.** A parcel leaves the mixed layer at time $t_0$ when the layer becomes shallower. It lies at depth $h(t_0)$ and is pushed on downward at the speed $w$ (Ekman pumping, 20–80 m a year).
> **2.** Next autumn the mixed layer deepens again, by 100 m and more within months. It *overtakes* the parcel if at any later time $h(t)>h(t_0)+w\,(t-t_0)$. Then it is stirred in and loses its identity.
> **3.** It escapes only if it has sunk below the *deepest* reach of the following winter:
> $$h(t_0)+w\,(t_w-t_0)\ >\ h_\text{max}.\tag{GC22.B1}$$
> **4.** With $w=40$ m a year and a time of one year, the parcel must have left at a depth within 40 m of the maximum. Only in the few weeks when the layer begins to become shallower is this so.

> [!example] In numbers
> Mixed layer 150 m deep in early March and 25–30 m in summer, sea surface between 13 °C (early March) and 23 °C, annual mean 18 °C:
> | Pumping (m a year) | window of escape | mean temperature of escaped water |
> |---|---|---|
> | 20 | 19 days | 13.1 °C |
> | 40 | 25 days | 13.1 |
> | 80 | 37 days | 13.3 |
>
> **All the water that fills the thermocline was at the surface in the same three to five weeks.** The rest of the year the exchange is a deception. An "average surface temperature of 18 °C" is found nowhere below.

![[fig_gc22b_demon.png|950]]
*Figure GC22.B. Left: mixed-layer depth over two years (thick) and paths of parcels that leave it (thin): orange are caught again next winter, blue escape. Right: the length of the window against the pumping speed. Script `fig_gc_books.py`.*

> [!key] What follows
> - Tracers and carbon enter the interior with **winter** properties: temperature, saturation, partial pressure (GC19). An estimate with annual means is biased.
> - A change of the *winter* over a small outcrop region changes the thermocline of a whole gyre years later. Changes in summer leave no trace.
> - A model whose winter mixed layer is too shallow by 50 m fills the ocean with the wrong water, however good its interior is.

## Going deeper V · Reading the ocean's fingerprints
**Water masses.** Below the mixed layer there is no source of heat or salt. Water keeps both until it mixes. So temperature and salinity *together* tell where it was last at the surface. Plot one against the other: each water mass is a point or line, and mixing of two gives points on the straight line between them.

> [!derivation] Why a straight line?
> Mix fractions $m$ and $1-m$ of two waters: $T=mT_1+(1-m)T_2$, $S=mS_1+(1-m)S_2$. Eliminate $m$: linear in $T$ and $S$. Three waters give a triangle, and from *two* measured numbers one finds *all three* shares ($\sum m_i=1$ is the third equation). With oxygen and silicate one can separate more.
> The formula does not know depth or density. It holds even if the density of the mixture is *greater* than that of either component (cabbeling: lines of equal density are curved in this diagram, the mixing line is straight).

> [!example] A water mass that travels in a bag
> Water leaving the Mediterranean at Gibraltar is so salty that it sinks to 1000–1200 m. On a map of averages it forms a broad tongue of salt across the North Atlantic. A tongue suggests a slow spreading by mixing. Instead one finds **meddies**: rotating lenses, 50–100 km wide, full of nearly pure Mediterranean water, with currents of 0.2 m s⁻¹, travelling at about 0.05 m s⁻¹. One was met 2500 km from Gibraltar.
> - Travel time: $2.5\times10^6/0.05=1.6$ years.
> - Why does it not mix? Rotation traps the water: the swirl is four times faster than the travel (GC21, GC22 §4). Temperature and salinity differ from the surroundings, but the density hardly does, so nothing pulls it apart.
> - **The tongue on the map is the average over many bags**, not a description of any place at any time.

The same holds for much we call "transport by the mean flow". For Agulhas rings the bag brings 5–15 Sv into the Atlantic (GC27).

> [!connection] Two diffusivities, one picture
> Mixing *along* density surfaces is ten million times easier than across (*Going deeper II*). That is why water masses exist at all: each spreads as a thin sheet over thousands of kilometres before it loses 100 m of its layer's definition. The North Atlantic can be recognised in the deep Pacific.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Thermocline and Pycnocline]], [[Sverdrup Balance]], [[Baroclinic Instability]], [[Eddy Diffusivity]] · **Leads to:** [[GC23 The Southern Ocean]], [[GC24 The Overturning - Energetics and Stability]], mesoscale coupling (GC30) · **Concepts:** [[Ventilated Thermocline]], [[Abyssal Recipe]], [[Mesoscale Ocean Eddies]].

## Summary
> [!summary] Cheat sheet
> - Upper thermocline: wind, depth $\sim(f^2w_EL/\beta g')^{1/2}$, no mixing needed.
> - Lower: $w T_z=\kappa T_{zz}$; needs $\kappa\approx10^{-4}$ for 30 Sv.
> - Eddies: size $L_d$ (30 km at 30°), drift west at $\beta L_d^2$, flatten density slopes.

## Practice
1. How long does water ventilated at 35° N take to reach 20° N at 1 cm s⁻¹? What does this say about the warming of tropical thermocline water?
2. The wind over a gyre weakens by 20 %. How much shallower does the bowl become according to (GC22.2), without $H_e$? How long does it take?
3. Compute the power needed for mixing with $\kappa=10^{-4}$, $N^2=10^{-6}$ s⁻² over the deep ocean ($3.6\times10^{14}$ m² × 3 km).
4. Why are there hardly any mesoscale eddies visible at the equator?

> [!example]- Solutions
> 1. 1700 km / 0.01 m s⁻¹ = 5 years at least; with detours one to two decades. Subtropical anomalies can influence the equatorial Pacific a decade later.
> 2. $H\propto\sqrt{w_E}$: 11 %. Rossby waves need 10 years at 30°.
> 3. $\rho\kappa N^2V=1025\times10^{-4}\times10^{-6}\times1.1\times10^{18}=0.11$ TW go into raising potential energy. Only about 20 % of the turbulent energy does so, hence 0.5 TW needed (GC24).
> 4. $L_d\propto1/f$ becomes very large and slow vortices are replaced by waves (GC10).

### Longer problems
1. With (GC22.D1), $f_o$ at 40° N, $H=600$ m at 20° N: thickness of the two layers?
2. Turbulence $\epsilon=10^{-9}$ W kg⁻¹ over the ridge, $N^2=10^{-6}$. $\kappa$? What upwelling with a scale of 1 km?
3. An eddy moves westward at $\beta L_d^2$. Speed at 30° for $L_d=40$ km? Time to cross 6,000 km?

> [!example]- Solutions to the longer problems
> **1.** $f/f_o=0.342/0.643=0.532$: $h_2=319$, $h_1=281$ m.
>
> **2.** $0.2\times10^{-3}=2\times10^{-4}$ m² s⁻¹; $w=\kappa/d=2\times10^{-7}$ m s⁻¹ = 6 m a year. Averaged over the ocean ($3\times10^{14}$ m²) that would be 60 Sv, too much: strong mixing exists only in a fraction.
>
> **3.** $2\times10^{-11}\times1.6\times10^9=3.2$ cm s⁻¹; 6 years.

### Problems on the book sections
1. Water of 10 °C, 35.0 is a mixture of 12 °C, 35.4 and 4 °C, 34.2. True or false?

> [!example]- Solutions
> **1.** From temperature: $m=0.75$. Then $S=0.75\times35.4+0.25\times34.2=35.1$, not 35.0. A third water takes part, or the measured value has an error of 0.1.

## Provenance
| Part | Source (read for this note) |
|---|---|
| Mean temperature, tracer diffusivity | [[CL23 The Ocean's Ledger II - Heat Capacity and Climate Inertia]], [[CL25 The Ocean's Ledger IV - Salt, Density and Water Masses]] |
| Deep mixing in Indian and Pacific | Talley 2013, *Oceanography* 26(1), abstract and §1 |
| Stratification trend | IPCC AR6 WGI, Ch. 9, Executive Summary |
| Ventilated thermocline, recipe, eddies | standard theory; Luyten–Pedlosky–Stommel 1983, Munk 1966 not read |
| Figure, numbers | `scripts/fig_gc22.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Subduction of late-winter water, T–S evidence at 20°S | Tomczak & Godfrey, ch. 5, pp. 51–61; escape condition and its numbers worked here, `scripts/gc_book_numbers.py`; the name "Stommel's demon" is general knowledge |
| Water masses, mixing in the T–S diagram, meddies | Tomczak & Godfrey, ch. 5 and ch. 15, p. 259 and Fig. 15.5 (after Armi & Stommel 1983, not read); algebra and travel time worked here |
