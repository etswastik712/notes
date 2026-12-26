---
title: GC01 Energy In, Energy Moved, Energy Out
aliases: [GC01, Meridional heat transport chapter, Why the atmosphere and ocean must move]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC01
part: A
by: [book, paper, own-notes]
status: draft
prereq: ["[[CL10 Global Energy Balance and Meridional Structure]]", "[[CL22 The Ocean's Ledger I - Accounting for Energy]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/book, src/paper, src/own-notes, status/draft]
---
# GC01 · Energy In, Energy Moved, Energy Out

[[Global Circulation - Course Map|Course Map]] · next: [[GC02 The Hadley Cell - Held and Hou's Theory]] ▶

> [!key] After this chapter you can
> - close the global energy budget for the **surface**, the **atmosphere** and the **top of the atmosphere** separately, and say what heats the air,
> - turn a map of net radiation at the top of the atmosphere into a **heat transport in petawatts**, and explain why that transport peaks near **35°** whatever the winds are doing,
> - derive **moist static energy** from the first law and use it to explain why a huge Hadley mass flux carries surprisingly little energy,
> - state the three ways of looking at atmospheric heat transport (*dynamic, energetic, diffusive*) and what each one can and cannot tell you.

[[CL10 Global Energy Balance and Meridional Structure|CL10]] showed *that* the tropics have an energy surplus and the poles a deficit. This chapter asks the sharper question that the rest of the sub-vault lives on: **how much must be carried, by what, and does the answer depend on how the fluid moves?** The surprising answer to the last part is *mostly not*, and that makes energy the right place to begin.

## 1. Three budgets, not one
The planet has one budget with space, but the surface and the atmosphere each have their own, and neither is in *radiative* balance. IPCC AR6 (Fig. 7.2, p. 934) gives the early-21st-century global means, in W m⁻²:

| Flux | Value | 5–95 % range |
|---|---|---|
| incoming / reflected sunlight | 340 / 100 | 340–341 / 97–100 |
| infrared to space | 239 | 237–242 |
| sunlight absorbed by surface / by air | 160 / 80 | 155–165 / 75–89 |
| infrared up from / down to surface | 398 / 342 | 395–400 / 339–347 |
| latent / sensible heat to the air | 82 / 21 | 72–85 / 16–24 |

**Top of atmosphere.** $340-100-239=+1$. The rounded numbers leave 1; the assessed imbalance is **0.7** (0.5–0.9) W m⁻². We return to it in §2.

**Surface.** It absorbs 160 of sunlight and loses $398-342=56$ net in the infrared. That leaves $160-56=104$ W m⁻² which radiation does *not* remove. A surface that could only radiate would have to warm until it could; instead it evaporates water (82) and heats the air by contact (21), total 103.

**Atmosphere.** Now do the sum for the air itself:
$$
\underbrace{80}_{\text{sunlight}}+\underbrace{56}_{\text{net IR from surface}}-\underbrace{239}_{\text{IR to space}}=-103\ \mathrm{W\,m^{-2}} .
$$
Left to radiation alone the atmosphere **cools**, everywhere and always, at about 100 W m⁻². What stops it is the 103 W m⁻² of latent and sensible heat handed up by the surface.

> [!intuition] The atmosphere is a radiator with a pan of water under it
> - Air is good at losing infrared to space and poor at catching sunlight, so on its own it is a cooling body.
> - The surface is the opposite: it catches most of the sunlight and cannot lose it by infrared fast enough, because the air above radiates back.
> - Heat is therefore put in at the **bottom** and taken out from the **middle and top**. A fluid heated below and cooled above overturns. That is why there is weather at all.

Four-fifths of the hand-over ($82/103$) is **evaporation**. So the main fuel line of the atmosphere runs through the sea surface as water vapour, which is released as heat only when the vapour condenses, often thousands of kilometres away. Dividing 82 W m⁻² by the latent heat of vaporisation ($2.5\times10^6$ J kg⁻¹) gives $1.04$ m of water a year: the energy budget and the global rainfall are the same number in different units ([[Evaporation Minus Precipitation]]).

> [!pitfall] "The atmosphere is heated by the Sun"
> Directly, only by 80 W m⁻², a quarter of the incoming 340. Most of its heating arrives second-hand from the surface. This is why the *pattern of the lower boundary* (sea surface temperature, land, ice) shapes the winds, and it is the reason a book on the circulation has to be half about the sea.

## 2. The small number that is warming the planet
An imbalance of $0.7$ W m⁻² over the area of the Earth, $5.10\times10^{14}$ m², is $0.36$ PW, or $11$ ZJ each year (1 ZJ = $10^{21}$ J). Von Schuckmann et al. (2020) add up where such heat was *found* between 1971 and 2018: $358\pm37$ ZJ, equivalent to $0.47\pm0.1$ W m⁻², of which **89 %** went into the ocean, 6 % into land, 4 % into melting ice and 1 % into the air. For 2010–2018 they obtain $0.87\pm0.12$ W m⁻², so the imbalance has grown.

> [!derivation] Why the ocean takes nearly all of it
> **1.** Heat capacity of a column of air of mass $p_s/g\approx1.02\times10^4$ kg m⁻²: $c_pp_s/g=1.0\times10^7$ J m⁻² K⁻¹.
> **2.** The same capacity in sea water needs a depth $h$ with $\rho_wc_wh=1.0\times10^7$, i.e. $h=2.5$ m.
> **3.** So the top 2.5 m of ocean match the whole atmosphere. A mixed layer tens of metres deep, let alone the thermocline, holds far more heat per kelvin; and because air and surface water stay within a kelvin or two of each other, they warm *together*. Equal warming with unequal capacity means the heat divides in the ratio of the capacities.
> **4.** Land has a large mass but only conducts, so in decades only its top tens of metres take part ([[Thermal Diffusivity and Penetration Depth]]).

For the rest of this chapter the imbalance is ignored: 0.7 against latitudinal contrasts of about 100 W m⁻² is a correction of under one per cent. It matters again in Part F.

## 3. From a map of radiation to a transport
### 3.1 The bookkeeping
Let $N(\varphi)$ be the zonal-mean *net downward* radiation at the top of the atmosphere (absorbed sunlight minus emitted infrared), and $F(\varphi)$ the total northward energy transport by atmosphere and ocean across the latitude circle $\varphi$.

> [!derivation] Transport from net radiation
> **1. One latitude band.** Between $\varphi$ and $\varphi+\mathrm d\varphi$ the area is $2\pi a\cos\varphi\cdot a\,\mathrm d\varphi$. In a steady state nothing is stored, so what enters from space must leave sideways:
> $$F(\varphi+\mathrm d\varphi)-F(\varphi)=2\pi a^2\cos\varphi\,N(\varphi)\,\mathrm d\varphi .$$
> **2. Use $x=\sin\varphi$.** Then $\mathrm dx=\cos\varphi\,\mathrm d\varphi$ and equal steps in $x$ are equal areas (Archimedes' hat-box theorem). Hence
> $$\frac{\mathrm dF}{\mathrm dx}=2\pi a^2N(x).$$
> **3. Integrate from the south pole**, where the circle has shrunk to a point and nothing can cross, $F(-1)=0$:
> $$\boxed{F(x)=2\pi a^2\int_{-1}^{x}N(x')\,\mathrm dx'}\tag{GC1.1}$$
> **4. Consistency.** At the north pole $F(1)$ must vanish too, which requires $\int_{-1}^1N\,\mathrm dx=0$: the global mean must balance. Real data have a small residue, removed by subtracting the global mean before integrating (Armour et al. 2019 do exactly this, their footnote 2).

Armour et al. (2019, eq. 4) write the same formula for the atmosphere alone, with the net heating of the air column in place of $N$. Note what (GC1.1) does **not** contain: a wind, a current or a temperature.

> [!intuition] Counting people without watching the doors
> If you know how many people enter each room of a corridor from outside, and that no room is filling up, you know how many walk through every connecting door. You never have to look at how they walk.

### 3.2 Why the peak is near 35°
$N$ is positive at low and negative at high latitudes, and nearly symmetric about the equator. The simplest smooth function with those properties and zero mean is a second Legendre polynomial,
$$N(x)=-R\,P_2(x),\qquad P_2(x)=\tfrac12(3x^2-1),$$
which is $+R/2$ at the equator and $-R$ at the poles.

> [!derivation] The two-parameter-free latitude
> **1.** Insert in (GC1.1): $\int_{-1}^{x}\tfrac12(3x'^2-1)\mathrm dx'=\tfrac12\big[x'^3-x'\big]_{-1}^{x}=\tfrac12(x^3-x)$, because the bracket vanishes at $-1$. So
> $$F(x)=2\pi a^2R\;\frac{x-x^3}{2}.\tag{GC1.2}$$
> **2.** The extremum is where $\mathrm dF/\mathrm dx=0$, i.e. where $N=0$: $3x^2=1$, $x=1/\sqrt3$, $\varphi=35.3^\circ$.
> **3.** There $(x-x^3)/2=\dfrac{1}{3\sqrt3}=0.192$, and with $2\pi a^2=2.55\times10^{14}$ m²,
> $$F_{\max}=0.192\,(2\pi a^2)\,R\approx4.9\times10^{13}\ \mathrm{m^2}\times R .$$
> **4. Check.** $R$ in W m⁻² gives watts. $R=110$ W m⁻² (equator $+55$, pole $-110$) gives $5.4$ PW.

The **size** of the peak measures the strength of the contrast; its **place** does not depend on it. Observations agree on the place: Trenberth and Caron's (2001) total, as quoted by Stewart (2008, §5.7), peaks at **6 PW at 35°** in each hemisphere. In our formula 6 PW needs $R=122$ W m⁻².

![[fig_gc01_energy_transport.png|900]]
*Figure GC1.1. (a) Idealised absorbed sunlight and emitted infrared whose difference is $-110\,P_2$; orange surplus, blue deficit, horizontal axis linear in $\sin\varphi$ so that equal widths are equal areas. (b) The northward transport it demands, from (GC1.2). (c) The atmosphere's own budget from AR6 Fig. 7.2. Script `fig_gc01.py`; (a, b) are a model, not data.*

> [!intuition] Why the winds have so little say
> Stone's (1978) argument, as summarised by Armour et al.: absorbed sunlight is fixed by geometry and albedo, and if the emitted infrared were completely insensitive to surface temperature the total transport would be fixed too, *whatever the dynamics*. The real infrared does respond, so the dynamics do have a say, but only through how much they flatten the temperature and hence the emission.

> [!example] Worked example 1 · how much is "a lot"?
> At 35.3° the latitude circle is $2\pi a\cos\varphi=3.27\times10^7$ m long. Carrying 5.4 PW across it means $1.65\times10^8$ W through **each metre** of the circle: 165 MW, a medium power station per metre, right round the Earth. All of it is done by air and water moving in both directions with slightly different energies.

## 4. Who carries it?
Stewart (§5.7) lists three ways to separate ocean from atmosphere: integrate the **surface fluxes** as in (GC1.1); measure velocity and temperature **directly** across a section; or subtract a computed atmospheric transport from the total as a **residual**. His quoted result: at 35°, where the total is greatest, the ocean carries only **22 %** in the Northern Hemisphere and **8 %** in the Southern. With 6 PW that is about 1.3 PW and 0.5 PW.

- Poleward of the subtropics the **atmosphere** dominates: about **4 PW** at its peak near 40° in both hemispheres (Armour et al. 2019, from both reanalysis winds and radiation data).
- In the **deep tropics** the ocean takes over. Held (2000, §7) goes further: the tropical ocean circulation is itself wind-driven, a shallow "oceanic Hadley cell", and in the deep tropics most of the energy transport of the coupled system is the ocean's. §5 below shows why that is possible even though both fluids carry *about the same mass*.

**Compensation.** Suppose the ocean transport drops, say because an overturning circulation weakens. If absorbed sunlight and emitted infrared were unchanged, (GC1.1) says the *sum* is unchanged, so the atmosphere must carry more. This is **Bjerknes compensation** (Bjerknes 1964, cited by Armour et al.). It is exact only if the radiation at the top of the atmosphere does not respond; any change in cloud, ice or temperature loosens it. See [[Bjerknes Compensation]] and [[Earth's Energy Imbalance]].

> [!pitfall] "The Gulf Stream could fail without affecting anything, because the atmosphere compensates"
> Compensation is about the *zonally averaged total*. It says nothing about who is warm: shifting transport from sea to air changes where heat is released, moves the tropical rain belt ([[Intertropical Convergence Zone]]) and rearranges regional climate.

## 5. What a moving parcel really carries: moist static energy
To go from "how much" to "by what", we need the energy that a kilogram of air exports when it crosses a latitude. The answer is not its temperature.

> [!derivation] Moist static energy from the first law
> **1. Mechanical energy.** Dot the momentum equation with $\mathbf v$. The Coriolis force does no work, and gravity is $-\nabla\Phi$ with $\Phi=gz$:
> $$\rho\frac{\mathrm D}{\mathrm Dt}\Big(\tfrac12|\mathbf v|^2+\Phi\Big)=-\mathbf v\cdot\nabla p=-\nabla\cdot(p\mathbf v)+p\,\nabla\cdot\mathbf v .$$
> **2. Internal energy.** With heating $Q$ per unit volume, $\rho\,\mathrm De/\mathrm Dt=Q-p\,\nabla\cdot\mathbf v$.
> **3. Add them.** The $p\nabla\cdot\mathbf v$ terms cancel: the work done in expansion leaves the internal store and enters the mechanical one.
> $$\rho\frac{\mathrm D}{\mathrm Dt}\Big(\tfrac12|\mathbf v|^2+\Phi+e\Big)=-\nabla\cdot(p\mathbf v)+Q .$$
> **4. Flux form.** For any $X$, $\rho\,\mathrm DX/\mathrm Dt=\partial_t(\rho X)+\nabla\cdot(\rho\mathbf vX)$ by continuity. Move $\nabla\cdot(p\mathbf v)$ to the left and write $p\mathbf v=\rho\mathbf v(p/\rho)$. What is *stored* is $e$, but what is *carried* is $e+p/\rho=h$, the enthalpy, $c_pT$ for an ideal gas: a parcel crossing a boundary also pushes the air ahead of it.
> **5. Drop the kinetic energy.** A 30 m s⁻¹ wind has $\tfrac12v^2=450$ J kg⁻¹, the same as warming by 0.45 K. So in a steady state $\nabla\cdot(\rho\mathbf v s)=Q$ with the **dry static energy** $s=c_pT+gz$.
> **6. Moisture.** Part of $Q$ is condensation, $L(\text{condensation}-\text{evaporation})=-L\,\nabla\cdot(\rho\mathbf vq)$ in a steady state. Take it to the left:
> $$\boxed{\;\nabla\cdot(\rho\mathbf v\,m)=Q_{\text{rad}}+Q_{\text{surface}},\qquad m=c_pT+gz+Lq\;}\tag{GC1.3}$$
> Only radiation and the surface fluxes remain on the right. Condensation has disappeared: it converts one part of $m$ into another.

This follows Held (2000, §7, eqs. 45–51); the static-energy form $m=c_pT+L_vq+gz$ is also Armour's. See [[Moist Static Energy]].

> [!intuition] A bank account in three currencies
> $c_pT$ is cash, $gz$ is a deposit you get back on descending, $Lq$ is a cheque that clears when it rains. Rising, condensing and sinking move money between columns of the same statement. Only sunlight, infrared and the sea surface change the total.

### 5.1 Why the Hadley cell is an inefficient carrier
In an overturning cell the mass flux $V$ goes poleward aloft with energy $m_{\text{top}}$ and returns below with $m_{\text{bottom}}$. The masses cancel, so the net transport is
$$F=V\,(m_{\text{top}}-m_{\text{bottom}})\equiv V\,\Delta_M .\tag{GC1.4}$$
$\Delta_M$ is the **[[Gross Moist Stability|gross moist stability]]**. Temperature is *lower* aloft, height is greater, humidity is far lower. The dry part alone, $\Delta_D\approx45\ \mathrm K\times c_p$ (Held), would make the cell a formidable pump. But the low-level air is so moist that $Lq$ nearly cancels it.

> [!example] Worked example 2 · the same cell, dry and moist
> Take $V=80\times10^9$ kg s⁻¹ (an annual-mean Hadley cell, compare [[Mass Stream Function]]).
> - **Dry:** $80\times10^9\times1004\times45=3.6\times10^{15}$ W $=3.6$ PW, almost the whole mid-latitude transport.
> - **Moist:** if the moisture cancels all but 10 K of the 45, only $0.8$ PW.
> The 10 K is an illustrative value, not a measurement. The point is the lever arm: the *net* transport is a small difference of large opposing flows, dry static energy poleward and latent heat **equatorward**.

> [!pitfall] Latent heat moves the "wrong" way in the tropics
> The trade winds carry vapour *toward* the equator, so the Hadley cell's latent heat transport is equatorward. Outside the tropics eddies carry moist air poleward and the latent transport is poleward too. Never say "water vapour carries heat to the poles" without a latitude.

Now the ocean puzzle resolves. The surface stress on the sea is equal and opposite to that on the air, so the Ekman mass transports in the two fluids are equal and opposite (Held §7). Equal $V$; but the ocean's lever arm is $c_w\,\delta T$ between warm poleward surface water and cool water returning below, with nothing like the moist cancellation. In the deep tropics $\Delta_O>\Delta_M$, so the ocean carries more of the energy with the same mass. The full argument is in the air-sea part of this sub-vault.

## 6. Three ways of seeing the same transport
Armour et al. (2019) organise the subject usefully.

**Dynamic.** Split $v$ and $m$ into zonal and time means and deviations ($[\,]$ zonal mean, $^*$ departure from it; overbar time mean, $'$ departure from it):
$$[\overline{mv}]=\underbrace{[\bar m][\bar v]}_{\text{mean overturning}}+\underbrace{\overline{[m]'[v]'}}_{\text{transient overturning}}+\underbrace{[\bar m^*\bar v^*]}_{\text{stationary eddies}}+\underbrace{[\overline{m^{*\prime}v^{*\prime}}]}_{\text{transient eddies}} .$$
In the tropics the overturning dominates, in mid-latitudes the transient eddies (weather systems), helped in northern winter by stationary eddies; the Ferrel cell carries a modest amount *equatorward*. Each term changes abruptly with latitude, yet the **sum is smooth**, and this view gives no reason why.

**Energetic.** (GC1.1) gives the reason: the sum is the integral of a smooth radiation field. It must come out smooth, and the circulations share the job between them.

**Diffusive.** Armour et al. find that the climatological transport is reproduced well by down-gradient diffusion of near-surface moist static energy $h$,
$$F(x)=-\frac{2\pi p_s}{g}\,D_m\,(1-x^2)\frac{\mathrm dh}{\mathrm dx},\qquad D_m=0.96\times10^6\ \mathrm{m^2\,s^{-1}}\ \text{at all latitudes}.\tag{GC1.5}$$
Diffusing temperature alone needs $D_d=2.2\times10^6$ m² s⁻¹, more than twice as large, because it must stand in for the missing latent heat.

> [!derivation] Where (GC1.5) comes from
> **1.** Suppose eddies mix the column so that the northward flux of $h$ per unit mass is $-D_m\,\partial h/\partial y$ with $y=a\varphi$.
> **2.** Multiply by the mass per unit area, $p_s/g$, and the length of the latitude circle, $2\pi a\cos\varphi$: $F=-2\pi a\cos\varphi\,\dfrac{p_s}{g}\,D_m\,\dfrac1a\dfrac{\partial h}{\partial\varphi}$. The two $a$'s cancel.
> **3.** With $x=\sin\varphi$, $\partial_\varphi=\cos\varphi\,\partial_x$ and $\cos^2\varphi=1-x^2$. That is (GC1.5).

> [!example] Worked example 3 · is the diffusivity sensible?
> At 40° the circle is $3.07\times10^7$ m and $p_s/g=1.02\times10^4$ kg m⁻². To carry 4 PW with $D_m=0.96\times10^6$, the gradient of $h/c_p$ must be
> $$\frac{4\times10^{15}}{3.07\times10^7\times1.02\times10^4\times1004\times0.96\times10^6}=1.3\times10^{-5}\ \mathrm{K\,m^{-1}},$$
> i.e. 1.3 K per 100 km, or about 1.5 K per degree of latitude. That is steeper than the temperature gradient alone because humidity falls poleward as well. As a mixing length times a speed, $10^6$ m² s⁻¹ is 1000 km × 1 m s⁻¹ or 100 km × 10 m s⁻¹: the size of weather systems. Held (2000, §9) quotes $1$–$2\times10^6$ m² s⁻¹ for lower-tropospheric eddies.

> [!key] What each view is for
> - *Dynamic* tells you **which motions** do the work; it does not constrain the total.
> - *Energetic* constrains the **total**; it is silent about the motions.
> - *Diffusive* closes the loop, since it links the transport back to the **temperature pattern**, so it can predict. In particular a moist diffusive atmosphere that warms must carry more latent heat poleward and hence warms most near the poles (Armour et al.'s explanation of **[[Polar Amplification|polar amplification]]**).

## 7. A slow, inefficient engine
Heat enters the atmosphere mainly at the warm surface and leaves from colder levels. That is a [[Carnot Engine|heat engine]], and its output is wind.

> [!derivation] An upper bound on the work
> **1.** Let heat $q$ (W m⁻²) enter at temperature $T_{\text{in}}$ and leave at $T_{\text{out}}$. In a steady state energy in equals energy out: the wind is generated *and dissipated inside*, so its frictional heat is counted among the inputs and work does not leave the system.
> **2.** Entropy leaves at rate $q/T_{\text{out}}$, enters at $q/T_{\text{in}}$; the difference must be produced inside:
> $$q\Big(\frac1{T_{\text{out}}}-\frac1{T_{\text{in}}}\Big)=\dot S_{\text{friction}}+\dot S_{\text{other}}\ \ge\ \dot S_{\text{friction}}=\frac{W}{T_{\text{diss}}} .$$
> **3.** Hence $W\le q\,T_{\text{diss}}\,\dfrac{T_{\text{in}}-T_{\text{out}}}{T_{\text{in}}T_{\text{out}}}$.
> **4.** With $q=103$ W m⁻², $T_{\text{in}}\approx T_{\text{diss}}\approx288$ K and $T_{\text{out}}\approx255$ K: $W\le103\times33/255=13$ W m⁻².

The real figure is far below this bound (about 2 W m⁻², [[GC05 Available Potential Energy and the Lorenz Cycle]] §4), because $\dot S_{\text{other}}$ is large: water evaporating into dry air and mixing, and rain falling through air, produce entropy without making wind. The atmosphere spends most of its thermodynamic budget on **moisture**.

## Going deeper I · Why do the poles warm most?
The usual answer is melting ice. It is right, but it is not the whole answer: even a planet without ice would warm more at the poles. The reason lies in $m=c_pT+Lq$.

> [!derivation] Uniform warming cannot stay uniform
> **1.** At fixed relative humidity (80 %), one kelvin raises the moist static energy near the ground by
> $$\frac{\mathrm dm}{\mathrm dT}=c_p+L\,RH\,\frac{\mathrm dq_s}{\mathrm dT}.\tag{GC1.D1}$$
> | Temperature | $c_p$ part | vapour part | together (J kg⁻¹ K⁻¹) |
> |---|---|---|---|
> | 300 K | 1004 | 2660 | 3660 |
> | 280 K | 1004 | 850 | 1860 |
> | 250 K | 1004 | 105 | 1110 |
>
> **2.** Suppose every latitude warmed by 1 K. Moist static energy would rise 3.3 times as much in the tropics as at the pole. The *gradient of $m$* becomes steeper although the temperature gradient is unchanged.
> **3.** Storms transport along the gradient of $m$ (GC1.5). So they carry more energy to the pole. The pole warms further, the tropics less.
> **4.** This goes on until the additional transport fits the energy budget again. In the limit of very effective mixing $\delta m$ would be the same everywhere and the pole would warm **3.3 times** as much as the tropics.

The real ratio is between 2 and 4 in the north and much smaller in the south, where the Southern Ocean swallows the heat. Ice, clouds and stable stratification add to it. But the ordering of the argument matters: transport does not *cause* amplification by some accident; it is the thermodynamics of vapour which makes uniform warming impossible.

> [!pitfall] More transport of moisture, less transport of heat
> When the pole warms more, the temperature gradient falls, so dry transport falls. Latent transport rises. The sum changes little. "The atmosphere carries more energy to the Arctic" and "the storms carry less heat to the Arctic" may both be true.

## Going deeper II · How good is the compensation?
§4 warned that the air can partly replace the sea. Partly means how much?

> [!derivation] Two boxes
> **1.** A warm and a cold half of the hemisphere, equal areas, temperatures $T_1,T_2$. Each radiates $BT$ (plus a constant); the air moves $D(T_1-T_2)$ per square metre from one to the other; the sea moves $O$.
> **2.** Change the sea's share by $o$:
> $$BT_1'=-o-D(T_1'-T_2'),\qquad BT_2'=+o+D(T_1'-T_2').$$
> **3.** Subtract: $T_1'-T_2'=-\dfrac{2o}{B+2D}$. The air's change is $D(T_1'-T_2')$, so the fraction of $o$ which it cancels is
> $$\boxed{C=\frac{2D}{B+2D}=\frac1{1+B/2D}}\tag{GC1.D2}$$
> **4.** Numbers: 5 PW across $1.3\times10^{14}$ m² is 39 W m⁻² for a contrast of 25 K: $D=1.6$ W m⁻² K⁻¹. With $B=2$: $C=0.61$.

**Read the formula.** If radiation were blind to temperature ($B=0$), compensation would be perfect: the total transport would be prescribed from outside. If storms were weak, there would be none. On Earth it is about 60 %; the remaining 40 % must appear as a change in temperature. That is Bjerknes' idea of 1964 with a number on it.

> [!example] Worked example 4 · without any transport
> Polar night, 80° N. No sunshine; about 170 W m⁻² escape to space. Atmospheric transport brings about 100 W m⁻²; the rest comes from the sea through ice and from the cooling air itself. If transport stopped, the column (heat capacity $10^7$ J m⁻² K⁻¹) would cool by $170\times86400/10^7=1.5$ K *per day*. In a month the pole would be at −70 °C. The Arctic winter is mild, for a place where the Sun does not rise, because storms arrive every few days.

## Going deeper III · Why sharing heat is dangerous: the ice line
§3 found how much heat is moved. A much simpler question is what the moving does to the *stability* of the climate. Budyko's energy-balance model answers it with one unknown, the latitude where the ice begins. ([[CL04 Feedback and Multiple Steady States|CL04]] and [[CL10 Global Energy Balance and Meridional Structure|CL10]] meet the same model from the feedback side. Here the point is the transport.) I follow Lindzen's lecture notes.

> [!derivation] One equation for the edge of the ice
> **1.** Use $x=\sin\varphi$, because equal steps in $x$ are equal areas. Sunlight at latitude $x$ is $Q\,s(x)$ with $Q$ a quarter of the solar constant and $s(x)=1-0.241(3x^2-1)$.
> **2.** The Earth radiates $I=A+BT$. The absorbed fraction is $\beta=0.7$ where it is warm and $\alpha=0.4$ over ice. Ice begins where $T=T_s=-10$ °C, so there $I_s=A+BT_s$.
> **3.** Transport is taken as simply as possible: a latitude loses heat in proportion to how much warmer it is than the global mean, $C(T-\bar T)$. In terms of $I$ this is $\frac CB(I-\bar I)$. *Why it is allowed:* it moves heat from warm to cold and adds up to zero over the globe, which is all that a transport must do.
> **4.** The global mean needs no transport at all: $\bar I=Q\,m(x_s)$, with
> $$m(x_s)=\alpha+(\beta-\alpha)\,(1.241\,x_s-0.241\,x_s^3).$$
> **5.** At the edge itself take the mean of the two absorptions. The local balance is
> $$Q\,s(x_s)\,\tfrac{\alpha+\beta}2=I_s+\tfrac CB\,(I_s-\bar I).$$
> **6.** Insert step 4 and solve for $Q$:
> $$\boxed{Q(x_s)=\frac{(1+C/B)\,I_s}{\tfrac{\alpha+\beta}2\,s(x_s)+\tfrac CB\,m(x_s)}}\tag{GC1.B1}$$
> For each ice line, the sunshine that holds it there.

**Now read the denominator, term by term.** The first term falls when the ice retreats ($s$ is smaller near the pole): more sunshine is needed to push the ice further. That is a stable climate. The second term *rises* when the ice retreats, because a planet with less ice absorbs more, and transport shares the gain with everybody. That is the unstable part. Without transport ($C=0$) only the first term exists, and every ice line is stable. **With transport, there is always a range of ice lines near the equator that is unstable.**

> [!example] Worked example · how close is the cliff?
> Constants from the notes: $A=211.1$ W m⁻², $B=1.55$ W m⁻² K⁻¹, $Q=344$ W m⁻², present ice line $x_s=0.95$ (72°).
> - *No transport:* the ice would come down to **32°**. The tropics would be hot and everything beyond Cairo frozen. Transport is what keeps Europe free of ice.
> - *With transport* ($C/B=1.99$, chosen so that today's ice line comes out): the ice stays at 72°. But $Q(x_s)$ has a minimum of 334 W m⁻² at 43°. **A Sun weaker by 3 % leaves no solution except the white Earth**, at a mean of −47 °C.
> - The two effects belong together. The heat that protects the pole is taken from the tropics, and once the ice is far enough south there is no warm region left to pay.

![[fig_gc01b_ice_line.png|900]]
*Figure GC1.B. Equation (GC1.B1). Left: sunshine needed to hold the ice line at each latitude, for four strengths of transport; thick parts are stable. Right: how far the Sun may weaken before the ice runs away to the equator, against the strength of transport. Script `fig_gc_books.py`.*

> [!verify] A small mismatch in the source
> The notes give $C/B=2.45$. With the constants printed on the same pages, (GC1.B1) then needs $Q=334$, not 344, to hold the ice at $x_s=0.95$. To get 344 one needs $C/B=1.99$, which I use. The margin changes from about 1.5 to 3 %. This is a good measure of how much such a number should be trusted: Lindzen himself warns that the 2 % often quoted is not firm.

> [!pitfall] What this model cannot know
> It has no clouds, no seasons and a transport that never tires. Its value is the *structure* of (GC1.B1): the same transport that delays the first ice makes the final collapse possible. A more detailed model may move the cliff, but as long as heat is shared it does not remove the reason for one.

## Going deeper IV · What would count as an explanation?
In 1967 Lorenz opened his monograph on the general circulation with this question, before a single equation. It is worth asking at the start of 32 chapters.

A computer that solves all equations and produces trade winds has *reproduced* them. Does that explain them? Lorenz thinks both a quantitative and a qualitative explanation are needed. A rigorous derivation that nobody can follow in words gives no insight; a story in words, without numbers, cannot tell why Jupiter looks different. His warning example is the nineteenth century: many theories of the circulation contained **no numbers at all**. Taken literally, they would predict the same winds on every rotating planet.

His own last chapter gives an argument in words that anyone can check, step by step:
1. The Sun heats low latitudes more than high ones.
2. Without motion every latitude would be in its own thermal balance. The tropics would have to be warmer, to lose more heat.
3. But a temperature contrast means a pressure contrast at some height, and air at rest cannot resist it. **So there must be motion.**
4. The motion must carry heat poleward and weaken the contrast. It cannot remove it: friction uses up kinetic energy, which must be renewed from available potential energy, which is made only by heating what is *warm* and cooling what is *cold*. No contrast, no engine (GC05).
5. A temperature contrast that remains requires westerly wind aloft, by thermal wind balance.

He then stops and marks what words cannot settle: why storms, why three belts and not five, how strong. Those are quantitative, and take the next chapters.

> [!key] The test used in this sub-vault
> A mechanism is understood when you can (i) say it in a sentence, (ii) get the size right within a factor of two on paper, and (iii) say what would change if one number were different.

## Reading the papers
**Armour, Siler, Donohoe and Roe (2019), *Meridional atmospheric heat transport constrained by energetics*.** The three ways of §6 come from this paper. *Dynamic:* transport as flow times moist static energy. *Energetic:* transport as the integral of what radiation and surface leave over. *Diffusive:* transport down the gradient of moist static energy. The authors' point is that the three are not rivals. The first describes, the second constrains, the third predicts. Together the last two make a forecast possible: transport must satisfy the energetic demand, *and the pattern of warming must arrange itself so that diffusion delivers just this transport*. Read this way, polar amplification is what the pattern has to look like. While reading, look for the statement on Bjerknes compensation: with top-of-atmosphere radiation fixed, the air *must* replace any change of the ocean; imperfection arises only so far as radiation responds.

**von Schuckmann et al. (2020), *Heat stored in the Earth system*.** The accountant's paper. For 1971–2018 it finds 358 ± 37 ZJ, a mean of 0.47 ± 0.1 W m⁻².
| Where | Share 1971–2018 |
|---|---|
| ocean, 0–700 m | 52 % |
| ocean, 700–2000 m | 28 % |
| ocean, below 2000 m | 9 % |
| land | 6 % |
| melting ice | 4 % |
| air | 1 % |

For 2010–2018 the imbalance is 0.87 ± 0.12 W m⁻²: it grows. To close it, CO₂ would have to go from 410 to 353 ppm. *Question to ask while reading:* what is measured directly here (temperature profiles), and what is inferred (depths below 2000 m, times before Argo)?

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: How close is the white Earth?
> A planet that shares its heat.
>
> **Try:** Defaults are today's values: ice at 72°. Lower the Sun slowly: the ice creeps to 43°, and at 333 W/m² the last stable point is gone. Now set the transport to 0: the ice comes to 32° at today's Sun, but no cliff exists any more. Reset and make the ice darker (0.6): at today's Sun there is no ice at all, and the cliff moves to 288 W/m², a Sun weaker by 16 %. The brightness of the ice is the feedback.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_ice_line.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_ice_line.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[CL10 Global Energy Balance and Meridional Structure]], [[CL22 The Ocean's Ledger I - Accounting for Energy]], [[First Law of Thermodynamics]], [[Top-of-Atmosphere Radiation Budget]] · **Leads to:** [[GC02 The Hadley Cell - Held and Hou's Theory]] (what limits an overturning cell), and the ITCZ, storm-track and AMOC chapters planned in the [[Global Circulation - Course Map|map]] · **Concepts:** [[Moist Static Energy]], [[Gross Moist Stability]], [[Bjerknes Compensation]], [[Poleward Energy Transport]], [[Polar Amplification]] · **Across subjects:** [[Eddy Diffusivity]] is the same idea as Fick's law, [[THX1 Diffusion Random Walks and the Heat Equation|THX1]].

## Summary
> [!summary] Cheat sheet
> - AR6 means: TOA $340-100-239$; atmosphere $80+56-239=-103$, repaid by latent 82 + sensible 21. Imbalance 0.7 W m⁻² ≈ 0.36 PW ≈ 11 ZJ yr⁻¹, ~90 % into the ocean.
> - $F(x)=2\pi a^2\int_{-1}^xN\,\mathrm dx'$, $x=\sin\varphi$. With $N=-RP_2$: peak at $\sin\varphi=1/\sqrt3$, **35.3°**, $F_{\max}=0.192\cdot2\pi a^2R$.
> - Total ≈ 6 PW at 35°; atmosphere ≈ 4 PW at 40°; ocean 22 % (NH), 8 % (SH) at 35°, dominant only in the deep tropics.
> - Carried quantity: $m=c_pT+gz+Lq$. Overturning transport $=V\Delta_M$: big mass flux, small lever arm.
> - Diffusive view: $D_m\approx10^6$ m² s⁻¹.

## Practice
1. Show from (GC1.1) that the transport is extremal exactly where the net radiation changes sign. Does this need the $P_2$ shape?
2. A planet has $N=-RP_2$ with $R=60$ W m⁻² and the Earth's radius. Find the peak transport. What does its rotation rate have to do with the answer?
3. If the ocean stopped carrying its 22 % at 35° N and the atmosphere compensated fully, by what factor would the atmosphere's transport there rise?
4. Why is $gz$ included in $m$ while $\tfrac12v^2$ is not? Give numbers for a 10 km ascent and a 50 m s⁻¹ jet.
5. A Hadley cell with $V=1.6\times10^{11}$ kg s⁻¹ exports 1.6 PW. Find $\Delta_M/c_p$. What happens to $V$ if $\Delta_M$ is halved but the required export is unchanged?
6. Transient-eddy covariance: at two stations 180° apart the values on two days are A: $(u,v)=(0,-2),(2,-4)$; B: $(6,6),(4,8)$. Compute $[\overline{uv}]$ and split it into mean, stationary and transient parts. *(MIT 12.812, section 2, p. 7.)*

> [!example]- Solutions
> 1. $\mathrm dF/\mathrm dx=2\pi a^2N$, so $F'=0\Leftrightarrow N=0$, for any $N$. The $P_2$ shape only fixes *where* that is.
> 2. $0.192\times2.55\times10^{14}\times60=2.9$ PW. Nothing directly: rotation controls the *motions*, and enters only if it changes temperature and so the emitted infrared.
> 3. Atmosphere from 0.78 to 1.00 of the total: a factor 1.28.
> 4. $gz=9.8\times10^4$ J kg⁻¹ (equivalent to 98 K); $\tfrac12v^2=1250$ J kg⁻¹ (1.2 K). Potential energy exchanges with $c_pT$ on every ascent; kinetic energy is about 1 % of that.
> 5. $\Delta_M=1.6\times10^{15}/1.6\times10^{11}=10^4$ J kg⁻¹, i.e. 10 K. Halving $\Delta_M$ at fixed $F$ doubles $V$: a *less* stable moist atmosphere needs a *stronger* cell to export the same energy.
> 6. $[\overline{uv}]=(0-8+36+32)/4=15$. $[\bar u][\bar v]=3\times2=6$. Time means A $(1,-3)$, B $(5,7)$ give $\bar u^*=\mp2$, $\bar v^*=\mp5$: stationary part 10. Transient: $u'v'$ is $-1$ on both days at both stations: $-1$. Check $6+10-1=15$. ✓

### Longer problems
1. Mars has almost no ocean and an air column of only 170 kg m⁻² (surface pressure 6 hPa, $g=3.7$, $c_p=740$). How fast would a column cool without sunshine if it radiates 100 W m⁻²? What follows for transport?
2. In (GC1.D2), what is $C$ if storms were twice as effective ($D=3.2$)? And if the climate feedback were weaker ($B=1$, high sensitivity)?
3. The ocean gained 358 ZJ × 0.89 in 47 years. Distributed over the upper 2000 m (volume $6.5\times10^{17}$ m³), how much warmer is it? And if the same heat were in the air?

> [!example]- Solutions to the longer problems
> **1.** Heat capacity $170\times740=1.3\times10^5$ J m⁻² K⁻¹. Cooling $100\times86400/1.3\times10^5=69$ K per day (in fact limited by the ground). Air has lost its energy long before it could reach the pole (weeks): transport is negligible, every place lives on its own sunshine. At the winter pole it becomes so cold that CO₂ itself freezes.
>
> **2.** $C=1/(1+2/6.4)=0.76$; $C=1/(1+1/3.2)=0.76$. Both raise compensation. In a more sensitive climate regional temperature anomalies are damped less by radiation, so the air has to do more.
>
> **3.** $3.2\times10^{23}/(6.5\times10^{17}\times4.1\times10^6)=0.12$ K. In the air ($5\times10^{21}$ J K⁻¹): 64 K. The ocean hides the warming from us by its mass.

### Problems on the book sections
1. In (GC1.B1) set $C\to\infty$. What is the temperature distribution, and what happens to the ice line?
2. Today's planet turns white. How much stronger must the Sun be to begin melting at the equator ($x_s=0$)?

> [!example]- Solutions
> **1.** Temperature uniform. $Q\to I_s/m(x_s)$, and $m$ grows with $x_s$: every partial ice cover is unstable. The planet is either wholly white or wholly free of ice.
>
> **2.** $Q(0)=396$ W m⁻² against 344: +15 % in this model. Hysteresis: 3 % less makes the ice, 15 % more is needed to remove it.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §1, §2 budget values | IPCC AR6 WGI Ch. 7, §7.2.1 and Fig. 7.2 (pp. 933–934) |
| §2 heat inventory | von Schuckmann et al. 2020, *Earth Syst. Sci. Data* 12, 2013–2041, abstract |
| §3 formula; §6 three views; $D_m$, $D_d$ | Armour et al. 2019, *J. Climate* (EarthArXiv preprint), §2, eqs. 1–6 |
| §3.2 6 PW at 35°; §4 methods, 22 % and 8 % | Stewart 2008, §5.7, pp. 68–70 (quoting Trenberth & Caron 2001, not read) |
| §4, §5 energy equation, gross stability, oceanic cell; §6 diffusivity | Held 2000, WHOI GFD lectures, §7 (pp. 37–40), §9 (p. 44) |
| Practice 6 | MIT OCW 12.812 (P. Stone), section 2, pp. 5–8 |
| $P_2$ model, engine bound, all worked numbers | derived here; `scripts/fig_gc01.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Budyko model, constants, transport as a cause of instability | Lindzen, *Dynamics in Atmospheric Physics* (MIT 12.810 notes), ch. 2, pp. 8–17 (eqs. 2.5–2.27); evaluation, 32°, 3 % and the $C/B$ mismatch computed here, `scripts/gc_book_numbers.py` |
| What counts as an explanation; the argument in words | Lorenz 1967, *The Nature and Theory of the General Circulation*, pp. 1–5 and ch. IX, pp. 145–147 |

Files are in `earth-and-climate/climate/books/circulation-air-sea/`.
