---
title: GC04 Vorticity and Potential Vorticity
aliases: [GC04, PV chapter, Kelvin and Ertel theorems, Quasi-geostrophic potential vorticity]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC04
part: A
by: [lecture-notes, own-notes]
status: draft
prereq: ["[[CL12 Rotating Frames and the Coriolis Force]]", "[[CL13 Horizontal Motion - Geostrophic Balance and Friction]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/lecture-notes, src/own-notes, status/draft]
---
# GC04 · Vorticity and Potential Vorticity

◀ [[GC03 The Real Hadley Cell - Seasons, Eddies and the Edge]] · [[Global Circulation - Course Map|Course Map]] · [[GC05 Available Potential Energy and the Lorenz Cycle]] ▶

> [!key] After this chapter you can
> - say what vorticity is (and is not), and derive **Kelvin's circulation theorem** including the term that makes sea breezes,
> - derive **potential vorticity** for a shallow layer and for a stratified fluid, and use it to predict which way a column turns when it is stretched, squashed or moved north,
> - explain why one conserved scalar is enough to run the large-scale flow: **invertibility** and the quasi-geostrophic equation,
> - explain why stirring a rotating planet makes **jets**.

Geostrophic balance ([[CL13 Horizontal Motion - Geostrophic Balance and Friction|CL13]]) tells you the wind if you know the pressure. It does not tell you what happens *next*: pressure and wind are both unknown, and the balance contains no time. For fifty years this blocked weather prediction. The way out is to stop following velocity and follow **spin**, because spin is almost conserved.

## 1. Spin of a fluid
The **vorticity** is $\boldsymbol\omega=\nabla\times\mathbf u$. For large-scale flow the vertical component matters,
$$\zeta=\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y},$$
twice the local rotation rate of a fluid element. Seen from space the element also turns with the planet, so its **absolute vorticity** is $\zeta+f$.

> [!pitfall] Vorticity is not curvature
> A parcel can travel in a circle without spinning (like a cabin on a Ferris wheel), and a parcel in a straight sheared stream does spin. Ask whether a small paddle wheel *turns*, not whether its path bends (Pedlosky, §7.1).

**Sizes.** $f=1.0\times10^{-4}$ s⁻¹ at 45°. A weather system with 10 m s⁻¹ over 1000 km has $\zeta\sim10^{-5}$ s⁻¹, a tenth of $f$. The planet's spin is the big reservoir; the weather lives on small withdrawals from it.

## 2. Circulation: Kelvin's theorem
Draw a closed loop through the fluid and let it move with the fluid, like a necklace whose pearls are parcels. The **circulation** is $\Gamma=\oint\mathbf u\cdot\mathrm d\mathbf l=\iint\boldsymbol\omega\cdot\mathbf n\,\mathrm dA$ (Stokes).

> [!derivation] How circulation changes
> **1.** Differentiate following the necklace: $\dfrac{\mathrm d\Gamma_a}{\mathrm dt}=\oint\dfrac{\mathrm d\mathbf u_a}{\mathrm dt}\cdot\mathrm d\mathbf l+\oint\mathbf u_a\cdot\mathrm d\mathbf u_a$, since a line element between two pearls changes at the rate of their velocity difference. The last integrand is $\mathrm d(\tfrac12u_a^2)$, a perfect differential, so its loop integral is zero.
> **2.** Insert the momentum equation $\mathrm d\mathbf u_a/\mathrm dt=-\nabla p/\rho-\nabla\Phi$ (no friction). Gravity is a gradient: its loop integral is zero.
> **3.** What remains:
> $$\boxed{\frac{\mathrm d\Gamma_a}{\mathrm dt}=-\oint\frac{\mathrm dp}{\rho}}\tag{GC4.1}$$
> **4.** If density depends on pressure only (a **barotropic** fluid), $\mathrm dp/\rho$ is itself a perfect differential, and **absolute circulation is conserved**. That is Kelvin's theorem.
> **5.** Relative to the rotating Earth, $\Gamma_a=\Gamma+2\Omega A_n$, where $A_n$ is the loop's area projected on the equatorial plane.

> [!example] Worked example 1 · what the baroclinic term does: a sea breeze
> Take a vertical loop: over the sea from 1000 to 900 hPa, inland aloft, down over warm land, back along the ground. Only the two vertical legs cross pressure surfaces. With $1/\rho=RT/p$,
> $$\frac{\mathrm d\Gamma}{\mathrm dt}=R\ln\frac{1000}{900}\,(T_{\rm land}-T_{\rm sea})=287\times0.105\times10=302\ \mathrm{m^2\,s^{-2}} .$$
> For a loop 20 km wide and 1 km deep, 42 km round, the mean tangential acceleration is $7.2\times10^{-3}$ m s⁻²: 26 m s⁻¹ after an hour if nothing resisted. Friction holds real breezes to a few m s⁻¹. See [[Land-Sea Thermal Circulation]].

The sea breeze is the *exception*. For horizontal loops in the free atmosphere the term is small, and the absolute spin is almost untouchable.

## 3. Moving north: the β-effect
Take a flat patch of area $A$ that keeps its area (non-divergent flow). Conservation of $(\zeta+f)A$ gives
$$\zeta+f=\text{const following the patch}.\tag{GC4.2}$$
Move it poleward: $f$ grows, so $\zeta$ must fall. The patch, seen from the ground, begins to spin **anticyclonically**.

> [!example] Worked example 2
> A patch with no relative spin at 30° N moves to 45° N: $\zeta=7.29\times10^{-5}-1.03\times10^{-4}=-3.0\times10^{-5}$ s⁻¹, about $-0.3f$. That is a strong anticyclone, produced by nothing but a change of latitude.

> [!intuition] The latitude spring
> A parcel pushed north acquires clockwise spin, which bends its neighbours' paths: air on its east side flows south, air on its west side flows north. Those neighbours acquire spin in turn. The push therefore does not run away; it turns into an oscillation whose pattern travels **west**. That is a [[Rossby Wave]]. The restoring force is the *gradient* of planetary spin, $\beta=\mathrm df/\mathrm dy=2\Omega\cos\varphi/a$, $1.6\times10^{-11}$ m⁻¹ s⁻¹ at 45°.

## 4. Stretching: potential vorticity of a layer
Real air converges and diverges. Then the patch's area changes, and with it the depth of the column.

> [!derivation] Shallow-water potential vorticity
> **1.** A column of base $\delta A$ and depth $H$ of constant-density fluid. Its mass is fixed: $H\,\delta A=$ const.
> **2.** Its absolute circulation is fixed (Kelvin): $(f+\zeta)\,\delta A=$ const.
> **3.** Divide. $\delta A$ cancels:
> $$\boxed{Q=\frac{f+\zeta}{H}=\text{const following the column}}\tag{GC4.3}$$

This is the skater's pull-in of the arms: a column drawn tall and thin spins faster. Three quantities, one constraint:

| Change | keeps | result |
|---|---|---|
| $H$ increases (stretch) | latitude | $\zeta$ increases: cyclonic |
| $H$ decreases (squash) | latitude | $\zeta$ decreases: anticyclonic |
| moves poleward | $H$ | $\zeta$ decreases |
| moves poleward | $\zeta=0$ | $H$ must increase |

> [!example] Worked example 3 · wind across a mountain range
> A 10 km deep column at 40° N climbs a broad ridge 2 km high and is squashed to 8 km. $(f+\zeta)/8=f/10$ gives $\zeta=-0.2f=-1.9\times10^{-5}$ s⁻¹. It turns clockwise, i.e. towards the equator. Beyond the ridge it recovers its depth, but it is now farther south where $f$ is smaller, so $\zeta>0$: it curves back north, overshoots, and a train of waves stands downstream of the mountains. To pay for the squash by latitude alone it would have to go 1070 km (10°) south. This is the seed of the planet's **stationary waves**.

![[fig_gc04_vorticity.png|900]]
*Figure GC4.1. (a) Relative vorticity created by changing the depth of a column that starts at 10 km with none. (b) Relative vorticity created by moving a column from 45° at fixed depth. (c) Absolute vorticity before (dashed) and after (blue) mixing in two bands; black: the zonal wind the mixing creates, an eastward jet at the unmixed boundary (the rise at the outer edges is the start of the next jet, since the pattern repeats). Script `fig_gc04.py`.*

## 5. A stratified fluid: Ertel's theorem
The atmosphere is not one layer. But its air keeps its potential temperature, so surfaces of constant $\theta$ move with the air and act as the lids and floors of layers.

> [!derivation] Ertel's potential vorticity
> **1.** Let $\lambda$ be conserved by parcels and depend only on $p$ and $\rho$ (as $\theta$ does). Choose Kelvin's loop *inside* a surface of constant $\lambda$.
> **2.** The baroclinic term is $\iint\rho^{-2}(\nabla\rho\times\nabla p)\cdot\mathbf n\,\mathrm dA$ with $\mathbf n\parallel\nabla\lambda$. But $\nabla\lambda$ is a combination of $\nabla\rho$ and $\nabla p$, hence perpendicular to their cross product. **The term vanishes**, even though the fluid is baroclinic. That is the whole trick.
> **3.** So $\boldsymbol\omega_a\cdot\mathbf n\,\delta A$ is conserved for a small loop.
> **4.** Take a small pill-box between the surfaces $\lambda$ and $\lambda+\delta\lambda$. Its thickness is $\delta l=\delta\lambda/|\nabla\lambda|$ and its mass $\delta m=\rho\,\delta l\,\delta A$, so $\delta A=\dfrac{\delta m\,|\nabla\lambda|}{\rho\,\delta\lambda}$.
> **5.** Substitute; $\delta m$ and $\delta\lambda$ are constant:
> $$\boxed{q=\frac{\boldsymbol\omega_a\cdot\nabla\theta}{\rho}=\text{const}}\tag{GC4.4}$$
> **6.** For large-scale flow, with hydrostatic balance $\rho\,\mathrm dz=-\mathrm dp/g$ and vorticity measured along a $\theta$ surface,
> $$q\approx-g\,(f+\zeta_\theta)\,\frac{\partial\theta}{\partial p}.$$

It is (GC4.3) again: $-\partial p/\partial\theta$ is the "depth" of a layer in mass units. See [[Potential Vorticity]].

> [!example] Worked example 4 · a dye for stratospheric air
> In units $1\ \mathrm{PVU}=10^{-6}$ K m² kg⁻¹ s⁻¹, at 45° with $\zeta\ll f$:
> - troposphere, 50 K over 800 hPa: $9.8\times1.03\times10^{-4}\times50/8\times10^4=0.6$ PVU;
> - lower stratosphere, 100 K over 100 hPa: **10 PVU**.
> A sixteenfold jump. Because $q$ is conserved, a tongue of stratospheric air pulled down into the troposphere stays recognisable for days, and it brings its spin with it: arriving where $\partial\theta/\partial p$ is weak, it must develop large cyclonic $\zeta$.

> [!pitfall] "Potential vorticity is conserved, so it never changes"
> It is conserved by *adiabatic, frictionless* motion of parcels. Latent heating changes it strongly: it creates PV below the level of maximum heating and destroys it above. Friction changes it at the surface. Those two processes are how the circulation is ultimately driven and braked.

## 6. One field to rule them all
Now the reason for all this effort. For synoptic and larger scales the Rossby number is small and the flow is nearly geostrophic, with **one** scalar $\psi=p'/\rho_sf_0$ giving everything:
$$u=-\psi_y,\quad v=\psi_x,\quad \zeta=\nabla^2\psi,\quad \rho'=-\frac{f_0\rho_s}{g}\,\psi_z .$$

> [!derivation] Quasi-geostrophic potential vorticity (after Pedlosky §9.3)
> **1.** Expand (GC4.4) for small $\mathrm{Ro}$, with $f=f_0+\beta y$ and $\beta y\ll f_0$. The largest term, $f_0\times$ the background stratification, depends on $z$ only.
> **2.** The next terms are of equal size and vary horizontally: relative vorticity $\zeta$; planetary vorticity $\beta y$; and the **stretching** due to anomalies of stratification, $\dfrac{\partial}{\partial z}\Big(\dfrac{f_0^2}{N^2}\psi_z\Big)$.
> **3.** Vertical motion is weak, so it is kept only where it carries the large background gradient. The density equation then eliminates $w$ altogether, and what is conserved along the *geostrophic* wind is
> $$\boxed{q=\beta y+\nabla^2\psi+\frac{\partial}{\partial z}\Big(\frac{f_0^2}{N^2}\frac{\partial\psi}{\partial z}\Big),\qquad \frac{\partial q}{\partial t}+u\,q_x+v\,q_y=0}\tag{GC4.5}$$

Read (GC4.5) as a two-step machine.
1. **Advect**: the wind moves $q$ about, like dye.
2. **Invert**: solve the elliptic equation (GC4.5) for $\psi$ from the new $q$ and boundary temperatures, and read off the new wind.

The time derivative that geostrophy lacked is back, and there is one equation for one unknown. This is how the first successful numerical forecasts worked, and it is why dynamicists speak of the atmosphere in terms of PV.

> [!intuition] Like electrostatics
> $\nabla^2\psi=\zeta$ is Poisson's equation. A blob of PV acts like a charge: it induces a wind *around* itself, even where there is no PV, and larger blobs reach farther. Blobs then carry each other about. Weather is a gas of such charges on a background gradient.

### 6.1 The natural size of weather
In (GC4.5) the vorticity term is $\sim\psi/L^2$ and the stretching term $\sim f_0^2\psi/N^2D^2$. They balance at
$$L_d=\frac{ND}{f_0},\tag{GC4.6}$$
the **[[Rossby Radius of Deformation|deformation radius]]**. Smaller features are mostly spin; larger ones are mostly temperature.

- Troposphere: $N=1.2\times10^{-2}$ s⁻¹, $D=10$ km → 1200 km.
- Ocean, Pedlosky's values $N=5\times10^{-3}$ s⁻¹, $D=1$ km → **50 km**.

> [!verify] The atmospheric value
> Pedlosky (p. 15) says "about 500 km" for the atmosphere. The value depends on which $N$, $D$ and factors of $\pi$ are used; 1200 km follows from the numbers stated here, and dividing by about 2–3 gives his. Treat the atmospheric $L_d$ as "500–1200 km".

The same equation with a twenty-fold smaller $L_d$ describes the ocean, whose "weather systems" are eddies tens of kilometres across. That is why ocean models need such fine grids.

## 7. Why stirring makes jets
Finish with the idea that carries us through the next chapters (Held 2000, §1).

Absolute vorticity increases from south to north. Stir a band of latitudes. Parcels keep their vorticity, so high values are brought south and low values north: the vorticity flux is **southward**. The polar cap north of any stirred latitude loses vorticity. By Stokes, the circulation around that latitude, i.e. $\bar u$ times its length, must *fall*.

> [!derivation] Wind change from mixing
> **1.** Zonal-mean momentum for non-divergent flow: $\partial_t\bar u=-\partial_y\overline{u'v'}$.
> **2.** For non-divergent flow $\overline{v'\zeta'}=-\partial_y\overline{u'v'}$ (write $\zeta'=v'_x-u'_y$, use $u'_x=-v'_y$, average over $x$). So
> $$\boxed{\frac{\partial\bar u}{\partial t}=\overline{v'\zeta'}}\tag{GC4.7}$$
> **3.** Where vorticity is mixed down its gradient, $\overline{v'\zeta'}<0$: **westward** acceleration.
> **4.** Mixing conserves total momentum, $\int\partial_t\bar u\,\mathrm dy=0$. So where there is *no* mixing, or where waves are generated, the flow must accelerate **eastward**.

Figure GC4.1(c) shows the end state of mixing on two sides of a barrier: flat steps of vorticity with a cliff between them, and an eastward jet on the cliff. Once formed the jet strengthens the gradient at its core, which resists mixing further. **Jets sharpen themselves.**

> [!connection] Same mathematics elsewhere
> The $\beta$-term makes the ocean's western boundary currents ([[CL19 Wind-Driven Ocean Circulation]]), and Jupiter's bands are commonly discussed in the same terms. Electrons in a magnetised plasma obey nearly the same equation as (GC4.5).

## Going deeper I · From potential vorticity to wind: inversion
"One field to rule them all" (§6) means: if you know $q$ everywhere (and the temperature at the ground), you know the wind. Let us do it once.

> [!derivation] The wind around a round anomaly
> **1.** Single layer: $\nabla^2\psi-\psi/L_d^2=q'$. Let $q'=q_0$ inside radius $r_0$, zero outside.
> **2.** For circular symmetry the solutions are modified Bessel functions: $I_0(r/L_d)$ (regular in the centre), $K_0(r/L_d)$ (decays outside).
> **3.** Matching at $r_0$ gives the azimuthal wind
> $$v(r)=q_0r_0\times\begin{cases}K_1(r_0/L_d)\,I_1(r/L_d)&r<r_0\\ I_1(r_0/L_d)\,K_1(r/L_d)&r>r_0\end{cases}\tag{GC4.D1}$$
> **4.** Example: $q_0=10^{-4}$ s⁻¹ (as large as $f$), $r_0=500$ km, $L_d=1000$ km:
> | $r$ (km) | $v$ (m s⁻¹) |
> |---|---|
> | 500 | 21 |
> | 1000 | 7.8 |
> | 2000 | 1.8 |
> | 4000 | 0.2 |

Two insights. (a) **Action at a distance:** the anomaly makes wind *outside itself*, just as a charge makes a field outside itself. (b) **The range is $L_d$:** beyond a deformation radius the influence decays exponentially. Without stratification ($L_d\to\infty$) it would fall off only as $1/r$.

> [!intuition] The electrostatic dictionary
> | Fluid | Electricity |
> |---|---|
> | PV anomaly | charge |
> | streamfunction | potential |
> | wind (turned by 90°) | field |
> | deformation radius | screening length |
>
> A depression in the weather map is a positive charge in the upper troposphere (stratospheric air drawn down) plus one at the ground (warm air). When they come close they amplify each other: cyclogenesis.

## Going deeper II · Rossby waves without a formula, then with one
Let a chain of air columns be displaced alternately north and south. Those displaced north have less relative vorticity (the planet's share has grown): anticyclonic. South: cyclonic. Between a northward and a southward displaced region the induced winds *add*: just west of each northern bulge the wind blows northward. So the pattern of displacement moves **west**. No pressure argument is needed.

> [!derivation] The same as an equation
> **1.** Linearise (GC4.5) with uniform $\bar u$: $(\partial_t+\bar u\,\partial_x)\left(\nabla^2\psi-\psi/L_d^2\right)+\beta\,\partial_x\psi=0$ (ignoring the small change of $\bar q_y$ by the mean flow's slope).
> **2.** $\psi=e^{i(kx+ly-\omega t)}$, $K^2=k^2+l^2$: $(\omega-k\bar u)\left(K^2+L_d^{-2}\right)+\beta k=0$:
> $$\boxed{c=\bar u-\frac{\beta}{K^2+1/L_d^2}}\tag{GC4.D2}$$
> **3.** With $\beta=1.6\times10^{-11}$:
> | Wavelength | without $L_d$ | with $L_d=1000$ km |
> |---|---|---|
> | 3,000 km | −3.6 m s⁻¹ | −3.0 |
> | 6,000 km | −14.6 | −7.6 |
> | 12,000 km | −58 | −12.6 |

Finite $L_d$ *brakes long waves*: with 12,000 km each column can satisfy its vorticity budget by changing its height instead of spinning. The greatest speed is $\beta L_d^2=16$ m s⁻¹ in the air. In the sea $L_d=40$ km gives 3 **centimetres** per second. That is why the weather comes and goes in days and the Pacific remembers for years.

## Going deeper III · The ground as a sheet of potential vorticity
> [!derivation] Bretherton's trick
> In (GC4.5) the vertical boundary condition contains temperature: $f_0\partial_z\psi=b'$ at $z=0$. A warm anomaly at the ground can be written as an infinitely thin layer of *positive* PV: $q_s=\dfrac{f_0}{N^2}b'\,\delta(z)$ with homogeneous condition underneath.
> - Warm ground air acts as a cyclone. Cold as an anticyclone.
> - The poleward decrease of temperature at the ground acts as a *negative* PV gradient, opposite to β above.
>
> That is exactly what [[GC06 Baroclinic Instability|GC06]] needs: gradients of opposite sign, waves travelling in opposite directions, which can hold each other in place and grow.

> [!example] Worked example 5 · thermal waves on the ground
> A wave of temperature on the poleward gradient travels *east* relative to the ground wind, with $c\sim\Lambda/(NK/f)$: for $\Lambda=3\times10^{-3}$ s⁻¹, $K=2\pi/4{,}000$ km and $N/f=120$: $NK/f=1.9\times10^{-4}$ m⁻¹ and $c=16$ m s⁻¹. The wave at the tropopause travels west relative to the jet by the same amount. Both therefore move with the wind of the *middle* troposphere: the rule of thumb of every forecaster (steering level at 600–700 hPa).

## Going deeper IV · How friction reaches the free air: Ekman pumping and spin-down
§4 showed what stretching does to spin. Friction uses exactly this lever. It acts only in the lowest kilometre, yet it can stop a vortex ten kilometres deep in about a week. How?

> [!derivation] The spiral
> **1.** Above the boundary layer the wind $u_g$ is geostrophic. Within it a force from turbulent friction is added, $\nu\,\partial_z^2\mathbf u$ with an eddy viscosity $\nu$. The pressure gradient is the same at all heights of this thin layer.
> **2.** Subtract the geostrophic balance: $f\,\mathbf k\times(\mathbf u-\mathbf u_g)=\nu\,\partial_z^2\mathbf u$. With $U=u+iv$ this is one equation, $\nu U''=if(U-U_g)$.
> **3.** Solution with $U=0$ at the ground and $U\to U_g$ above:
> $$u=u_g\,(1-e^{-z/\delta}\cos\tfrac z\delta),\qquad v=u_g\,e^{-z/\delta}\sin\tfrac z\delta,\qquad \delta=\sqrt{2\nu/f}.\tag{GC4.B1}$$
> **4.** $v>0$: the air flows **across the isobars, to low pressure**. Friction has slowed it, the Coriolis force is too weak to hold it, and the pressure gradient wins.
> **5.** Total cross-flow: $\int_0^\infty v\,dz=\tfrac12\delta\,u_g$.

The laminar numbers are absurd, and that is instructive: with the viscosity of air $\delta=0.55$ m at 45°. The observed layer is about 1 km deep. So the eddy viscosity must be of the order of 10 m² s⁻¹, a million times the molecular value. Turbulence, not molecules, brakes the wind (GC15).

> [!derivation] From cross-flow to spin-down
> **1.** In a cyclone the cross-flow converges. It can only leave upward. Take the divergence of step 5: the vertical velocity at the top of the layer is
> $$\boxed{w_E=\tfrac12\,\delta\,\zeta_g}\tag{GC4.B2}$$
> **2.** Above, the column of height $H$ is squeezed at rate $w_E/H$. By potential vorticity its spin drops: $\dfrac{d\zeta}{dt}=-f\,\dfrac{w_E}{H}$.
> **3.** Together $\dfrac{d\zeta}{dt}=-\dfrac{f\delta}{2H}\,\zeta$: decay with the time
> $$\tau_E=\frac{2H}{f\delta}.$$
> **4.** $\nu=10$ m² s⁻¹, $f=10^{-4}$ s⁻¹: $\delta=450$ m. $H=10$ km: $\tau_E=5$ days.
> **5.** Compare with pure diffusion through the depth: $H^2/\nu=10^7$ s, four months. **The secondary circulation does in days what diffusion does in months.**

> [!intuition] Tea leaves
> Stir tea and take out the spoon. The leaves gather in the *middle* of the bottom, although the spinning should throw them outward. Near the bottom the water turns more slowly, the pressure field above is unchanged, and it pushes the slow water inward. The leaves mark the inflow. A cyclone does the same with moist air (GC20), and that is why low pressure means cloud: the inflow has to rise.

> [!connection] Why the layer does not grow
> Over a flat plate a boundary layer becomes thicker downstream, because slowed air piles up. The Ekman layer keeps its thickness: the slowed air runs down the pressure gradient, gains energy and is removed. The ocean's surface has the same layer, upside down, driven by the wind: that is Ekman pumping of GC21.

## Going deeper V · What do eddies mix?
A tempting shortcut: "eddies mix things, so treat them as diffusion". Mix *what*? Randall's text answers by excluding candidates.

> [!derivation] Not wind, not angular momentum, but potential vorticity
> **1. Momentum per unit mass, $u$.** If eddies mixed $u$, they would weaken the jet. Observed eddies *strengthen* it (GC07): momentum flows from weak to strong wind. Wrong sign.
> **2. Angular momentum, $M$.** Complete mixing would give the same $M$ everywhere. Near the pole, where the distance to the axis goes to zero, the wind $u=M/(a\cos\varphi)-\Omega a\cos\varphi$ would become infinite. Impossible.
> **3. What is common to the failures?** Neither quantity is conserved by a moving parcel. Pressure forces between neighbouring parcels change both. Mixing is a sensible idea only for something a parcel *keeps* while it travels.
> **4. Potential vorticity** is kept, on surfaces of constant $\theta$ that the parcel also keeps. Observed maps show it nearly homogenised on such surfaces between the subtropics and the polar front, with sharp edges where mixing stops. That is the staircase of §7.
> **5.** Mixing PV down its gradient implies a momentum flux that is *up* the gradient of wind in the jet region. The paradox of step 1 is solved without extra assumptions.

> [!key] Two consequences for models
> - A scheme for unresolved eddies should reduce the variance of PV (enstrophy) but **not the energy**, because two-dimensional eddies pass energy to larger scales. The "anticipated potential vorticity method" is built to do this.
> - The lower boundary counts too: $\theta$ at the ground acts as a sheet of PV (*Going deeper III*). Diffusing the *thickness* between density surfaces, as Gent and McWilliams proposed for the ocean (GC22), is the same idea: it flattens the surfaces and uses up available potential energy.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Geostrophic Balance]], [[Thermal Wind]], [[Coriolis Parameter]] · **Leads to:** [[GC05 Available Potential Energy and the Lorenz Cycle]], then the instability, jet and gyre chapters · **Concepts:** [[Potential Vorticity]], [[Rossby Wave]], [[Rossby Radius of Deformation]], [[Kelvin's Circulation Theorem]].

## Summary
> [!summary] Cheat sheet
> - $\dot\Gamma_a=-\oint\mathrm dp/\rho$; zero for barotropic, frictionless fluid.
> - $(f+\zeta)/H$ and $\boldsymbol\omega_a\cdot\nabla\theta/\rho$ are conserved. North → anticyclonic; stretch → cyclonic.
> - Troposphere ~0.6 PVU, stratosphere ~10 PVU.
> - QG: advect $q$, invert for $\psi$. Natural scale $ND/f$: ~1000 km (air), ~50 km (sea).
> - $\partial_t\bar u=\overline{v'\zeta'}$: mixing gives westward, stirring regions gain eastward momentum.

## Practice
1. A column at the equator with $\zeta=0$ is carried to 20° N at constant depth. Find $\zeta$ and compare the result with [[Hide's Theorem|the angular-momentum-conserving wind]].
2. A 100 m deep shelf sea column at 60° N with $\zeta=0$ flows into 150 m deep water. Find $\zeta$. Which way does it turn?
3. Estimate the dp/ρ circulation change for a monsoon loop with 5 K contrast between 1000 and 300 hPa. How fast is it for a loop 6000 km long, and why does the real monsoon not follow it?
4. Show that $\overline{v'\zeta'}=-\partial_y\overline{u'v'}$ for non-divergent flow.
5. Why does a forecast need boundary *temperature* as well as interior PV?

> [!example]- Solutions
> 1. $\zeta=-f(20^\circ)=-4.99\times10^{-5}$ s⁻¹: $f+\zeta=0$, exactly the $\mathrm{Ro}=1$ state of [[Local Rossby Number]]. Conserving vorticity from the equator and conserving angular momentum are the same statement.
> 2. $(f+\zeta)/150=f/100$: $\zeta=0.5f=6.3\times10^{-5}$ s⁻¹; cyclonic, turning left.
> 3. $287\times\ln(3.33)\times5=1730$ m² s⁻²; divided by $1.2\times10^7$ m circumference: $1.4\times10^{-4}$ m s⁻², 12 m s⁻¹ per day. After a day the Coriolis force has turned the flow and a geostrophic balance limits the overturning.
> 4. $v'\zeta'=v'v'_x-v'u'_y=\tfrac12(v'^2)_x-(u'v')_y+u'v'_y$, and $u'v'_y=-u'u'_x=-\tfrac12(u'^2)_x$. The $x$-derivatives average to zero.
> 5. (GC4.5) is elliptic in three dimensions and needs conditions at top and bottom; $\psi_z$ there is the boundary temperature. Warm air at the ground acts like a cyclonic PV anomaly.

### Longer problems
1. A column of 10 km at 30° N ($\zeta=0$) is moved to 45° N without change of depth. What is its relative vorticity? What wind at the rim of a disc of 500 km radius?
2. In (GC4.D1), what is the wind at the edge if $r_0\ll L_d$?
3. What is the fastest possible westward speed of a planetary Rossby wave in the ocean at 10° and at 50° ($c_1=2.7$ m s⁻¹)?

> [!example]- Solutions to the longer problems
> **1.** $\zeta=f_{30}-f_{45}=(7.29-10.31)\times10^{-5}=-3.0\times10^{-5}$ s⁻¹. $v=\zeta r/2=-7.5$ m s⁻¹: anticyclonic, a high.
>
> **2.** $K_1(x)I_1(x)\to\frac12$: $v\to\frac12q_0r_0$, as for a rigid disc without screening. With $q_0=10^{-4}$ and 100 km: 5 m s⁻¹. Small anomalies do not notice the stratification.
>
> **3.** $\beta L_d^2=\beta c_1^2/f^2$. 10°: $2.25\times10^{-11}\times7.3/(2.53\times10^{-5})^2=0.26$ m s⁻¹. 50°: $1.47\times10^{-11}\times7.3/(1.117\times10^{-4})^2=0.0086$. Thirty times slower: the tropics react within months, the subpolar seas in decades.

### Problems on the book sections
1. The wind rises to twice its speed and the eddy viscosity to four times. What happens to the depth of the Ekman layer and the spin-down time?
2. Why does a cyclone at the equator not spin down in this way?

> [!example]- Solutions
> **1.** $\delta\propto\sqrt\nu$: twice as deep. $\tau_E=2H/(f\delta)$: half as long. Strong vortices decay faster in proportion.
>
> **2.** $f\to0$: no geostrophic balance, $\delta\to\infty$, and stretching of $f$ gives no change of $\zeta$. Friction acts directly.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–3 | Pedlosky, MIT 12.800 notes (2014), Ch. 7, §§7.1–7.5 |
| §4, §5 | Pedlosky, Ch. 8, §§8.1–8.3 |
| §6 | Pedlosky, Ch. 9, §§9.1–9.3 |
| §7 | Held 2000, WHOI GFD lectures, §§1–2 (pp. 5–12) |
| ~ Jupiter, plasma, history of forecasting, heating and PV | general knowledge, not sourced here |
| worked numbers, Figure | derived here; `scripts/fig_gc04.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Ekman layer, laminar depth, eddy viscosity, tea leaves, comparison with a plate | R. K. Smith 2014, *Lectures on Dynamical Meteorology*, §§5.3–5.4, pp. 60–65; spin-down derived here |
| Which quantity eddies mix; anticipated PV; Gent–McWilliams | Randall 2004, §10.7, pp. 373–376; Sadourny & Basdevant, Sun & Lindzen, Gent & McWilliams not read |
