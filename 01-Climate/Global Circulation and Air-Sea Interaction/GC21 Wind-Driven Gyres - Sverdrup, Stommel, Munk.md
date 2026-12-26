---
title: GC21 Wind-Driven Gyres - Sverdrup, Stommel, Munk
aliases: [GC21, Gyre theory chapter, Sverdrup balance chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC21
part: D
by: [textbook, own-notes]
status: draft
prereq: ["[[CL19 Wind-Driven Ocean Circulation]]", "[[GC04 Vorticity and Potential Vorticity]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/textbook, src/own-notes, status/draft]
---
# GC21 · Wind-Driven Gyres: Sverdrup, Stommel, Munk

◀ [[GC20 Tropical Cyclones]] · [[Global Circulation - Course Map|Course Map]] · [[GC22 The Thermocline and Mesoscale Eddies]] ▶

> [!key] After this chapter you can
> - derive why water in the middle of an ocean drifts equatorward under a wind that blows *east–west*,
> - compute the transport of a gyre from the wind alone,
> - prove that the return current must be narrow and must be in the **west**,
> - say what Stommel's and Munk's friction do and do not explain.

[[CL19 Wind-Driven Ocean Circulation|CL19]] describes the gyres and gives the reason for the western boundary in words, "recalled, not read". This chapter supplies the derivation.

## 1. The puzzle
The Atlantic between 15 and 45° N: trades blow west in the south, westerlies east in the north. The wind field is nearly symmetric between Europe and America. The ocean is not: a broad, slow drift southward of 1 cm s⁻¹ nearly everywhere, and a jet of 100 km width and 1–2 m s⁻¹ along America. Why this asymmetry?

## 2. Sverdrup balance
> [!derivation] From wind to transport
> **1.** Steady, slow, large-scale motion; frictional stress acts only near the surface:
> $$-\rho fv=-\partial_xp+\partial_z\tau_x,\qquad\rho fu=-\partial_yp+\partial_z\tau_y .$$
> **2.** Integrate from the depth where currents vanish up to the surface. $M_x,M_y$: mass transports per metre; $P=\int p\,dz$:
> $$-fM_y=-\partial_xP+\tau_x,\qquad fM_x=-\partial_yP+\tau_y .$$
> **3.** Eliminate the pressure ($\partial_x$ of the second minus $\partial_y$ of the first). Transport has no divergence, $\partial_xM_x+\partial_yM_y=0$, but $f$ depends on $y$, so *one* term survives:
> $$\boxed{\beta M_y=\frac{\partial\tau_y}{\partial x}-\frac{\partial\tau_x}{\partial y}=\operatorname{curl}_z\tau}\tag{GC21.1}$$

Pressure has disappeared, and with it all knowledge of density. The north–south transport at a point follows from the wind at the same point.

> [!intuition] A figure skater under pressure
> Between trades and westerlies the Ekman transport converges and pushes water down, 30 m a year. The water columns below are squashed. A squashed column must spin less, relative to the stars. In the interior of the ocean it cannot do that by turning (currents are too slow: $\zeta\ll f$). So it moves to where the Earth itself spins it less: **towards the equator**. In formula: $\beta v=f\,\partial_zw$.
> The wind does not *push* the water southward. It squeezes it.

> [!example] Worked example 1 · the strength of a gyre
> $\tau_x$ goes from −0.1 to +0.1 N m⁻² over 3000 km like a cosine; maximum of the curl $-0.1\,\pi/3\times10^6=-1.05\times10^{-7}$ N m⁻³. $\beta=2\times10^{-11}$: $M_y/\rho=-5.1$ m² s⁻¹. Over 800 m depth: 0.6 cm s⁻¹ southward. Over a 6000 km wide ocean: **31 Sv**. This is the order of the Gulf Stream in the Florida Strait. Obtained without any measurement in the sea.

**One boundary condition too few.** Equation (GC21.1) has one derivative in $x$ after introducing the stream function ($M_y=\rho\,\partial_x\Psi$). So it satisfies $\Psi=0$ on *one* coast only. On the other coast the southward transport of the entire interior has to return, and there something neglected must act. Sverdrup chose the eastern coast as the quiet one. Why he was right is the subject of §3.

> [!verify] Is it true?
> Sverdrup tested the relation in the eastern tropical Pacific with data of 1928–39; it even explains the countercurrent that flows *against* the wind. Stewart quotes Wunsch (1996): information was insufficient for a real test, although nearly every theory uses the balance. Later measurements in the equatorial Pacific agree with it. Weak points: which depth counts as "motionless", and the bottom, whose mountains exert pressure as well.

## 3. Why the west?
> [!derivation] Stommel's argument
> Add the simplest friction, a bottom drag $-r\mathbf u$. The vorticity equation of the depth-integrated flow:
> $$r\nabla^2\Psi+\beta\frac{\partial\Psi}{\partial x}=\frac{\operatorname{curl}\tau}\rho .\tag{GC21.2}$$
> Near a coast $x$-derivatives dominate: $r\Psi_{xx}+\beta\Psi_x=0$. Solution: $\Psi\propto e^{-\beta x/r}$, which *decays towards positive $x$*. A boundary layer therefore can be attached only to a coast that lies on its western side; on the eastern side it would grow away from the coast without limit. Width:
> $$\delta_S=\frac r\beta .\tag{GC21.3}$$

> [!intuition] The same as a budget of spin
> The wind stirs the gyre clockwise everywhere, always the same sense. Friction must take out clockwise spin at the same rate.
> - *Interior:* water flowing south comes to smaller $f$ and needs less planetary spin. Wind input is balanced by this. No friction necessary.
> - *Return flow north:* comes to larger $f$ and thus *gains* clockwise relative spin, in addition to the wind. All of it has to be destroyed by friction in the narrow current.
> - A northward jet along a **western** wall is slowed at its left side by the wall; the wall gives it *anticlockwise* spin: right sign. Along an eastern wall friction would add clockwise spin: wrong sign, no balance possible.
>
> With $\beta=0$ there is no reason for a side, and the gyre is symmetric.

![[fig_gc21_gyres.png|980]]
*Figure GC21.1. The same wind over the same basin. (a) Constant $f$: symmetric gyre. (b) Stommel, (c) Munk; contours every 2.5 Sv in (b), (c). (d) Northward current at mid-latitude over 800 m depth. Script `fig_gc21.py`; Stommel's case agrees with the analytical solution to 0.4 %.*

> [!derivation] Munk's version
> Bottom drag on a deep warm layer is implausible. Munk replaced it by sideways friction with an eddy viscosity $A$:
> $$\beta\Psi_x-A\nabla^4\Psi=\frac{\operatorname{curl}\tau}\rho,\qquad\delta_M=\left(\frac A\beta\right)^{1/3}.\tag{GC21.4}$$
> Third power, because the balance near the coast is $\beta\Psi_x=A\Psi_{xxxx}$. $A=2\times10^4$ m² s⁻¹ gives 100 km. The solution $e^{-x/2\delta}\cos(\sqrt3x/2\delta)$ oscillates: next to the jet a weaker current runs *back*; it exists in reality too. In figure (c) the gyre has 33 Sv, 8 % more than the Sverdrup transport, since the jet carries the recirculation as well.

> [!pitfall] Friction sets the width, the wind sets the transport
> Take $r$ twice as large: the jet becomes twice as broad and half as fast, while the transport falls only from 25 to 21 Sv (a sixth; the drag now also acts on the interior). With vanishing friction it tends to Sverdrup's 31 Sv. The amount is prescribed by the wind over the *interior*. That is why models with a much too viscous ocean still have the right gyre transport and why such agreement proves little.

**What it leaves out: inertia.** A jet of 1–2 m s⁻¹ is too fast for linear theory. Conservation of potential vorticity gives an inertial width $\sqrt{U/\beta}$: 40 km for an inflow of 3 cm s⁻¹. In the real Gulf Stream inertia dominates until it leaves the coast at Cape Hatteras; dissipation occurs downstream in eddies. Separation from the coast is still difficult for climate models with coarse grids.

## 4. What it means for climate
- **Heat.** The jet carries 25 °C water north; the return flow in the interior is cooler. The gyres carry heat poleward; the overturning (GC24) more.
- **Air–sea fluxes.** The jet brings warm water below cold continental air: the greatest heat losses of the world ocean (GC16), storm growth (GC08).
- **Time scale.** How does the ocean learn that the wind has changed? By long Rossby waves travelling *westward* at $\beta L_d^2$: 2 cm s⁻¹ at 30°, ten years for a basin. They are also the deeper reason for the asymmetry: information about the wind, and the energy, go west and pile up there. This delay makes decadal climate variability possible (GC28).
- **Under warming** westerlies move poleward and the gyres with them; the western boundary currents' extensions warm faster than the global ocean.

> [!connection] The atmosphere has no Gulf Stream, or has it?
> Where mountains reach high enough, it has: the Somali jet of the Indian monsoon is a western boundary current in air, held by the highlands of East Africa (GC13). Same equation, same side.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Why is the Gulf Stream in the west?
> One wind, one rectangular ocean.
>
> **Try:** Set the variation of the Coriolis effect to 0: the gyre becomes symmetric. Raise it to 1 (Earth): the return flow squeezes against the western coast. Set it to −1: the strong current moves to the east. Then double the friction: the current becomes twice as broad and half as fast, but the transport falls by only a sixth.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_gyre.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_gyre.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · Stommel's gyre solved to the end
> [!derivation] Closed solution
> **1.** Basin $0<x<L$, $0<y<W$, wind $\tau_x=-\tau_0\cos(\pi y/W)$. Then $\operatorname{curl}\tau/\rho=-F\sin(\pi y/W)$ with $F=\pi\tau_0/\rho W$.
> **2.** Separate: $\Psi=X(x)\sin(\pi y/W)$. (GC21.2) becomes, with $a=\pi/W$,
> $$X''+\frac\beta rX'-a^2X=-\frac Fr .$$
> **3.** Particular solution $F/ra^2$. Homogeneous: $e^{\lambda x}$ with
> $$\lambda_{1,2}=-\frac\beta{2r}\pm\sqrt{\frac{\beta^2}{4r^2}+a^2}.$$
> **4.** For $\beta=2\times10^{-11}$, $r=10^{-6}$, $W=3000$ km: $1/|\lambda_2|=50$ km and $1/\lambda_1=18{,}300$ km. *Two very different lengths appear by themselves*: the boundary layer and the interior.
> **5.** $X(0)=X(L)=0$ gives
> $$X=\frac F{ra^2}\left[1-p\,e^{\lambda_1(x-L)}-q\,e^{\lambda_2x}\right],\quad p\approx1,\ q\approx1-e^{-\lambda_1L}.$$
> **6.** Interior limit: $1-e^{\lambda_1(x-L)}\approx\lambda_1(L-x)$ and $\lambda_1\approx ra^2/\beta$. Result $X\approx F(L-x)/\beta$: **Sverdrup's solution**, counted from the *eastern* coast. Friction has vanished from it.

If $\beta=0$: $\lambda_{1,2}=\pm a$, and the solution is symmetric about the middle. The tool above plots exactly this formula.

## Going deeper II · Where does the vorticity go?
> [!derivation] Global budget
> Integrate (GC21.2) over the basin. The $\beta$-term gives $\beta\int\!\!\int\Psi_x\,dx\,dy=0$, since $\Psi=0$ on both coasts. Remains
> $$\oint r\,\mathbf u\cdot d\mathbf l=\int\!\!\int\frac{\operatorname{curl}\tau}\rho\,dA .$$
> **Friction must remove in total what the wind puts in.** $\beta$ does not remove anything; it only *transports* vorticity westwards, to where the walls are. In Stommel's model almost all is dissipated in 1 % of the area.

In the real ocean, a third player: **bottom pressure on slopes**. Over a continental slope the pressure of the deep water exerts a torque. In modern models it, not friction, balances the northward flow of the Gulf Stream locally. Viscosity in Munk's theory is a stand-in for this (general knowledge).

> [!pitfall] The bottom matters less than one thinks, thanks to the density
> A column of uniform density would conserve $f/H$: passing from 4000 to 3000 m depth at 35° N it would have to go to 25° N. The gyres would then follow the contours of the sea floor. They do not, since the wind-driven flow is concentrated above the thermocline and hardly touches the bottom. In the weakly stratified Southern Ocean and Arctic, $f/H$ *does* steer the currents.

## Going deeper III · From transport to what one sees
> [!example] Worked example 2 · the hill in the sea
> Gulf Stream: 1 m s⁻¹ at the surface, 100 km wide, $f=0.9\times10^{-4}$. Geostrophy: height difference $\delta\eta=fUL/g=0.9$ m. The satellite sees this one-metre step *directly*; it was first noticed in navigation as a detour of ships (Franklin's map, 1770). Sea level at New York is about 60 cm lower than at Bermuda. If the current weakens, the coast rises: a sea-level rise without a drop of additional water.

| Current | Transport | Remark |
|---|---|---|
| Florida Strait | 32 Sv | Sverdrup 15–20 + overturning 13–17 |
| Gulf Stream off Hatteras | 90 → 150 | recirculation beside it |
| Kuroshio | 25–55 | variable path |
| Agulhas | 70–80 | strongest in the southern hemisphere |

(rounded textbook values, general knowledge.) The recirculation cells next to the jet are driven by eddies: they return potential vorticity to the jet. Linear theory has no such thing.

> [!example] Worked example 3 · energy
> Work of the wind on the gyre: $\tau\cdot u_s\approx0.05\times0.01$ W m⁻² × 1.8 × 10¹³ m² = 9 GW. Small against 1 TW for all oceans, most of which goes into the Southern Ocean: there strong wind and strong current *point the same way*. In gyres they do only at the edges.

## Going deeper IV · Sverdrup without vorticity: waves against pumping
§2 derives Sverdrup's balance from vorticity. Tomczak and Godfrey reach it by asking a different question: *why does the warm-water lens of the subtropics stay where it is?*

> [!derivation] A lens that wants to move west
> **1.** One warm layer of thickness $H$ on resting deep water, density difference $\Delta\rho$. A bulge in the layer is a high with anticyclonic flow.
> **2.** Geostrophic transport between two points with given pressure difference is proportional to $1/f$. On the equatorward side of the bulge more water flows west than flows east on its poleward side.
> **3.** So water piles up on the western side and is missing on the eastern. **The bulge moves west**, with
> $$c_R=\frac{\beta g'H}{f^2},\qquad g'=g\,\frac{\Delta\rho}{\rho_0}.$$
> **4.** Left alone every bulge would drift to the western wall within years, and the ocean would come to rest with a flat thermocline. *Why does it not?*
> **5.** Because the wind continually rebuilds the lens: Ekman convergence pushes the layer down at the rate $w_E$. In balance (downward pumping, $w_E<0$, gives a layer that deepens to the west):
> $$c_R\,\frac{\partial H}{\partial x}=w_E=\frac{1}{\rho_0}\,\mathrm{curl}\Big(\frac{\tau}{f}\Big).\tag{GC21.B1}$$
> **6.** This is Sverdrup's relation, with the depth of the thermocline in place of the transport. The gyre is a **standing battle**: the wind rebuilds on the whole width what the waves carry away to the west.

> [!example] How long would the ocean run on without wind?
> For $H=300$ m, $\Delta\rho/\rho=3\times10^{-3}$:
> | Latitude | speed of the bulge | 15,000 km take |
> |---|---|---|
> | 5° | 1.25 m s⁻¹ | 5 months |
> | 20° | 0.076 | 6 years |
> | 40° | 0.018 | 27 years |
>
> The equatorial ocean follows the wind within a season (El Niño, GC26). A subpolar gyre needs decades (GC28). The memory of the ocean is a function of latitude.

**The test.** (GC21.B1) can be integrated from the eastern coast westward with observed winds, and gives a map of the steric height that can be laid beside the one measured by ships. The two agree in the subtropics of all oceans, in shape and nearly in size. The wind-derived map is somewhat too strong, perhaps because of the drag coefficient used in that wind atlas. Two places fail instructively:
- The computed *Agulhas* flows on past Africa to South America, since linear theory knows no inertia. The real one turns back (GC27).
- The computed *Gulf Stream* leaves the coast near Labrador, where the wind curl changes sign. The real one leaves at Cape Hatteras, 1500 km too early. No simple theory explains this well, and coarse models get it wrong to this day.

Transports from the maps: Kuroshio 50 Sv, Gulf Stream and Brazil Current 30, East Australian Current 25, Agulhas 70. (50 Sv are more than 4000 km³ a day. All rivers together carry 1.2 Sv.) The measured Gulf Stream downstream is three to five times larger, because recirculations and the overturning are added.

> [!pitfall] Island rule by hand
> The pressure around a land mass must be single-valued: go around Australia and you must arrive at the value you started with. With the observed winds this is possible only if water flows from the Pacific to the Indian Ocean north of Australia. The winds of the *South Pacific* thus require the Indonesian throughflow (GC27). Without it the transport of the East Australian Current would double.

## Going deeper V · The other side: coastal upwelling
Gyres have a quiet eastern half. The strip of 100 km at the eastern coasts is not quiet. It covers about 1 % of the ocean and yields a large share of its fish.

**Why is the wind along the coast?** The trades cross the ocean, rain on the *eastern* coasts of the continents, and arrive dry on the western side of the next one. So there are deserts at the eastern shores of the oceans: Atacama, Namib, Baja California. The desert is hot, its pressure low, the sea cool, its pressure high. The wind blows between the two, along the coast towards the equator.

> [!derivation] From wind to cold water
> **1.** Wind stress $\tau$ along the coast. Ekman transport offshore: $M=\tau/(\rho f)$. At 15°S with 0.1 N m⁻²: 2.6 m² s⁻¹, for every metre of coast.
> **2.** At the coast no water can come from the land. It must come from below.
> **3.** *Over what width?* The thermocline feels the coast within a deformation radius, $L=c/f\approx66$ km at 15°. Upwelling velocity $M/L\approx4\times10^{-5}$ m s⁻¹, 3.4 m a day at full wind. (With wind that comes and goes, a few metres a week to 10 m a week.)
> **4.** Sea level at the coast falls. The pressure gradient drives a geostrophic current along the coast **with the wind**, as a narrow jet. It grows linearly: $v=\tau t/(\rho H)$ reaches 0.3 m s⁻¹ within two days for $H=50$ m. The drop in sea level: 6 cm over 50 km.
> **5.** Below, at 100–300 m, a current flows the *opposite* way, toward the pole: a pressure gradient along the coast, no longer balanced by wind there, drives it. It carries warm, salty, oxygen-poor water from the tropics.

**Where does the water come from?** From no deeper than 100–300 m, as sections off Peru show: offshore flow in the upper 30 m, onshore flow between 30 and 100 m, little below. So upwelled water is 14–17 °C, not 4. And "cold" must be separated: the coastal strip is 2–4 K colder than the sea outside. The much wider cool region off Peru, more than 1000 km, is made by the gyre bringing water from the south and by clouds.

> [!example] Two exceptions that prove the rule
> - **Ghana and Ivory Coast** have a coast that runs east–west and light winds that never favour upwelling. Every summer the water there turns cold by several degrees. The cause lies thousands of kilometres away: a change of the wind in the *western* equatorial Atlantic sends a Kelvin wave along the equator, about 200 km a day, which lifts the thermocline when it arrives and moves on along the coast.
> - **Western Australia** has a wind just like Peru and *no* upwelling: the pressure gradient made by warm water from Indonesia is stronger, and drives a warm current south against the wind (GC27).
>
> Rule: the current at an eastern coast is a competition of the wind along the coast with the *pressure gradient* along the coast. Usually the wind wins.

> [!connection] Why it matters for the rest
> Cold strips under warm subsiding air make the great decks of low cloud which reflect sunlight back to space (GC12). They bring carbon-rich water up (GC19). El Niño does not stop the *wind* off Peru, or only little. It lowers the thermocline: the upwelling continues, and brings up warm, poor water. The anchovy starve in an upwelling that is as strong as ever (GC26).

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Wind Stress]], [[Ekman Pumping]], [[Western Boundary Current]], [[Subtropical Gyre]] · **Leads to:** [[GC22 The Thermocline and Mesoscale Eddies]], [[GC23 The Southern Ocean]], decadal variability (GC28) · **Concepts:** [[Sverdrup Balance]], [[Western Intensification]] · **Across subjects:** boundary layers, elliptic equations.

## Summary
> [!summary] Cheat sheet
> - $\beta M_y=\operatorname{curl}\tau$: 0.1 N m⁻² over 3000 km and 6000 km width gives 31 Sv.
> - Eastern coast: quiet. Western coast: boundary layer of width $r/\beta$ or $(A/\beta)^{1/3}$.
> - Friction sets the width; wind sets the transport.
> - Adjustment by Rossby waves: a decade at 30°.

## Practice
1. In which direction do subpolar gyres turn, and on which side is their boundary current? Give an example.
2. A planet that rotates the other way: where is the boundary current?
3. Derive the largest possible Sverdrup transport for the North Pacific (width 10,000 km). Why does the Kuroshio carry more than the Gulf Stream at Florida, but not twice as much?
4. Show that at the latitude where $\operatorname{curl}\tau=0$ no water crosses in the interior. What does this mean for exchange between subtropical and subpolar waters?

> [!example]- Solutions
> 1. Curl positive: upwelling, northward interior flow, anticlockwise. Return southward, also in the west: Labrador Current, Oyashio.
> 2. $f\to-f$, $\beta\to-\beta$ with north kept: boundary layers now on the *eastern* side.
> 3. 51 Sv with the same curl. The wind curl over the Pacific is different, and the Florida Strait contains in addition the upper branch of the overturning (about 17 Sv), which does not belong to the gyre.
> 4. $M_y=0$ along this line: only Ekman flow, eddies and the boundary currents exchange water. The two gyres are nearly closed to one another; the overturning must pass along the boundary.

### Longer problems
1. Trades and westerlies ±0.1 N m⁻² over 30° of latitude (3,300 km); basin 9,000 km; $\beta=2\times10^{-11}$. Maximum Sverdrup transport?
2. How wide is Munk's boundary layer for $A=10^3$ and $10^4$ m² s⁻¹? What grid does a model require?
3. Why does the Gulf Stream leave the coast? State what Sverdrup theory gives.

> [!example]- Solutions to the longer problems
> **1.** curl $=\pi\times0.1/3.3\times10^6=9.5\times10^{-8}$; $/(\rho\beta)=4.6$ m² s⁻¹; × $9\times10^6$ = 42 Sv. Kuroshio: 40–50.
>
> **2.** $(A/\beta)^{1/3}$: 37 and 79 km. At least two or three points within: 15–30 km. A model with 100 km needs $A>10^5$: current too wide and slow.
>
> **3.** At latitude 35–40° the wind stress curl changes sign: Sverdrup transport zero, so the return current is no longer required to be there. Exact point: coast shape, deep current, inertia. Models with coarse grid separate too far north.

### Problems on the book sections
1. Wind of 0.07 N m⁻² along the coast at 30°. Offshore transport per metre and upwelling speed over a deformation radius ($c=2.5$ m s⁻¹)?
2. Why does the wind-built lens of the subtropics become deeper to the west and not to the east?

> [!example]- Solutions
> **1.** $0.07/(1025\times7.3\times10^{-5})=0.94$ m² s⁻¹; $L=34$ km; $2.7\times10^{-5}$ m s⁻¹ = 2.4 m a day.
>
> **2.** (GC21.B1): $w_E<0$ requires $\partial_xH<0$. In words: waves carry each day's pumping west, and it accumulates on the way.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §2 derivation, test, quotations | Stewart 2008, *Introduction to Physical Oceanography*, §11.1; vorticity argument §12.4 |
| §3 Stommel, Munk; §4 | standard theory; Stommel 1948 and Munk 1950 not read |
| Figure, numbers | `scripts/fig_gc21.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Westward drift of the lens, balance with pumping, comparison of maps, transports, ring around Australia | Tomczak & Godfrey, ch. 3–4, pp. 34–46, and ch. 8, 13, pp. 123–128, 223; table recomputed here |
| Coastal upwelling, undercurrent, Peru sections, deserts and wind | Tomczak & Godfrey, ch. 8, pp. 131–135; numbers for transport, width, jet computed here |
| Upwelling off Ghana and the Ivory Coast | Tomczak & Godfrey, ch. 14, pp. 249–250 |
