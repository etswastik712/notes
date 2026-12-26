---
title: GC05 Available Potential Energy and the Lorenz Cycle
aliases: [GC05, Lorenz energy cycle chapter, Energy cycle of the atmosphere]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC05
part: A
by: [lecture-notes, own-notes]
status: draft
prereq: ["[[GC01 Energy In, Energy Moved, Energy Out]]", "[[GC04 Vorticity and Potential Vorticity]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/lecture-notes, src/own-notes, status/draft]
---
# GC05 · Available Potential Energy and the Lorenz Cycle

◀ [[GC04 Vorticity and Potential Vorticity]] · [[Global Circulation - Course Map|Course Map]] · [[GC06 Baroclinic Instability]] ▶

> [!key] After this chapter you can
> - explain why almost none of the atmosphere's potential energy can ever become wind, and compute the part that can,
> - derive Lorenz's formula for **available potential energy** and check its size against observations,
> - follow the energy through the four boxes $P_M\to P_E\to K_E\to K_M$ and say which physical process each arrow is,
> - state how efficient the atmosphere is as an engine, and how quickly the wind would stop without the Sun.

[[GC01 Energy In, Energy Moved, Energy Out|GC01]] followed the energy that the circulation *carries*: petawatts. This chapter follows the energy the circulation *is*. It is a hundred times smaller, and it decides whether there is any wind at all.

## 1. Most of the energy is locked
### 1.1 Potential and internal energy go together
> [!derivation] Total potential energy of a column
> **1.** Internal energy per unit area: $I=\int\rho c_vT\,\mathrm dz=\dfrac{c_v}{g}\int_0^{p_s}T\,\mathrm dp$, using $\rho\,\mathrm dz=-\mathrm dp/g$.
> **2.** Potential energy: $\Phi=\int\rho gz\,\mathrm dz=\int_0^{p_s}z\,\mathrm dp$. Integrate by parts; the boundary terms vanish ($z=0$ at the ground, $p\to0$ aloft faster than $z$ grows): $\Phi=\int_0^\infty p\,\mathrm dz=\int\rho RT\,\mathrm dz=\dfrac Rg\int_0^{p_s}T\,\mathrm dp$.
> **3.** Hence $\Phi/I=R/c_v=0.40$, always. Heating a column also lifts it, in fixed proportion.
> **4.** The sum is the enthalpy:
> $$I+\Phi=\frac{c_p}{g}\int_0^{p_s}T\,\mathrm dp .\tag{GC5.1}$$

For a mean temperature of 250 K this is $2.6\times10^9$ J m⁻². If it all became wind the air would move at $\sqrt{2c_pT}=700$ m s⁻¹. It does not, because to release it all the atmosphere would have to cool to absolute zero and lie flat on the ground.

### 1.2 The part that can be released
Potential energy is released when heavy fluid sinks and light fluid rises. An atmosphere whose potential-temperature surfaces are *horizontal* and increase upward cannot do this anywhere: every adiabatic move lifts heavy air or pushes down light air. So define, with Lorenz (1955):

> [!definition] Available potential energy
> The total potential energy of the atmosphere **minus** that of the reference state obtained by rearranging the air *adiabatically* until every isentropic surface is horizontal and stably stacked.

> [!example] Worked example 1 · a tank with a partition
> Cold fluid ($\rho_2$) fills the left half and warm fluid ($\rho_1<\rho_2$) the right half of a tank of depth $H$ and length $L$. Remove the partition; the cold fluid ends up underneath.
> - Before: $E=\tfrac14gH^2L(\rho_1+\rho_2)$.
> - After: the cold layer has its centre at $H/4$, the warm one at $3H/4$: $E=\tfrac18gH^2L(\rho_2+3\rho_1)$.
> - Released: $\tfrac18gH^2L(\rho_2-\rho_1)$, a fraction $\dfrac{\Delta\rho}{4\rho}$ of the original.
> With $\Delta\rho/\rho=30/270$ only **2.8 %** is available. It is still a lot: shared among all the fluid, $V^2=gH\Delta\rho/4\rho$, i.e. 52 m s⁻¹ for $H=10$ km.

![[fig_gc05_lorenz.png|900]]
*Figure GC5.1. (a) The tank of example 1. (b) Observed annual cycle for the Northern Hemisphere (Oort and Peixoto 1983, as reproduced in MIT 12.812): stores in $10^5$ J m⁻², flows in W m⁻², arrow width ∝ flow; the starred value was assumed by the authors. (c) Stores in winter and summer. Script `fig_gc05.py`.*

> [!intuition] A lake and a waterfall
> A mountain lake holds enormous potential energy measured from the centre of the Earth. A mill-owner cares only about the drop from lake to valley. Available potential energy is measured from the *valley*, the lowest state the fluid can reach by itself.

## 2. Lorenz's formula
> [!derivation] From a slope of isentropes to a variance of temperature
> **1. Exact form.** Write (GC5.1) with $T=\theta(p/p_0)^\kappa$ and integrate by parts over $\theta$: the total potential energy per unit area is $\dfrac{c_p}{g(1+\kappa)p_0^\kappa}\int_0^\infty p^{1+\kappa}\,\mathrm d\theta$, with $p(\theta)$ the pressure of an isentrope.
> **2. Reference state.** Rearranging conserves the mass above each isentrope, which in hydrostatic balance is $p(\theta)/g$. So the reference pressure of an isentrope is its horizontal mean $\tilde p(\theta)$. Subtract:
> $$P=\frac{c_p}{g(1+\kappa)p_0^\kappa}\int_0^\infty\big\langle p^{1+\kappa}-\tilde p^{\,1+\kappa}\big\rangle\,\mathrm d\theta .$$
> **3. Expand** $p=\tilde p+p'$. The linear term averages to zero, by definition of $\tilde p$. The quadratic one survives:
> $$P\simeq\frac{c_p\kappa}{2gp_0^\kappa}\int_0^\infty\tilde p^{\,\kappa-1}\langle p'^2\rangle\,\mathrm d\theta .$$
> It is positive whatever the sign of $p'$: *any* tilt stores energy.
> **4. Change to pressure coordinates.** Where an isentrope is displaced by $p'$, the temperature at fixed pressure differs by $\theta'=-p'\,\partial\theta/\partial\tilde p$. Express the stratification by the lapse rate, $\dfrac{\partial\theta}{\partial p}=-\dfrac{\kappa\theta}{p}\,\dfrac{\Gamma_d-\Gamma}{\Gamma_d}$, and use $\theta'/\theta=T'/T$. All powers of $p$ cancel:
> $$\boxed{P=\frac12\int_0^{p_s}\frac{\langle T'^2\rangle}{\tilde T\,(\Gamma_d-\tilde\Gamma)}\,\mathrm dp}\tag{GC5.2}$$

Read it: the store grows with the **square of the temperature contrast** and shrinks with **static stability**. A strongly stratified atmosphere has nearly flat isentropes for a given contrast, hence little to release.

> [!intuition] Weak stability, big store?
> It seems odd that a *less* stable atmosphere stores more. Tilt a stack of loosely packed cards and the surfaces swing far; tilt a stack of rigid plates and they hardly move. For the same contrast $T'$, weak stability means steep isentropes, and steep isentropes have far to fall.

Now split $T'$ into the departure of the zonal mean from the global mean, $[T]-\tilde T$, and the departure from the zonal mean, $T^*$. Because their cross-term averages to zero, $P=P_M+P_E$: energy of the **equator–pole contrast** plus energy of the **waves along latitude circles**. Kinetic energy splits likewise, $K_M+K_E$.

> [!verify] How much of the total is available?
> The lecture notes estimate $P/\text{TPE}\sim\tfrac12(\Delta T/T)^2/(1-\Gamma/\Gamma_d)$ with $\Delta T\approx30$ K and conclude **1–2 %**. But $T'$ in (GC5.2) is a *root-mean-square* departure, not the full contrast. The observed store reproduced in the same notes, $P_M+P_E=48\times10^5$ J m⁻², is only **0.2 %** of $2.6\times10^9$ (1 part in 540) and corresponds to an rms $T'$ of about 10 K. Use 0.2 % for the real atmosphere.

## 3. The four boxes
Take the equations of motion and thermodynamics, form equations for each store, and integrate over the whole mass so that every pure divergence disappears. What remains are conversions:

$$
\begin{aligned}
\dot P_M&=G_M-C(P_M,P_E)-C(P_M,K_M), & \dot P_E&=G_E+C(P_M,P_E)-C(P_E,K_E),\\
\dot K_E&=C(P_E,K_E)-C(K_E,K_M)-D_E, & \dot K_M&=C(P_M,K_M)+C(K_E,K_M)-D_M .
\end{aligned}
$$

Each arrow is one covariance, and hence one physical statement.

| Term | contains | means |
|---|---|---|
| $G_M$ | $[Q][T]$ | heat where it is warm, cool where it is cold |
| $C(P_M,P_E)$ | $-[v^*T^*]\,\partial_y[T]$ | eddies carry heat down the gradient |
| $C(P_E,K_E)$ | $-[\omega^*\alpha^*]$ | in the waves, warm air rises and cold air sinks |
| $C(K_E,K_M)$ | $[u^*v^*]\,\partial_y[u]$ | eddies carry momentum *up* the gradient |
| $C(P_M,K_M)$ | $-[\omega][\alpha]$ | overturning cells: direct (+) or indirect (−) |

> [!derivation] One conversion in full: why $C(P_E,K_E)$ is "warm air rising"
> **1.** The rate of work by pressure forces on the horizontal wind is $-\mathbf v\cdot\nabla_p\Phi$ per unit mass.
> **2.** With continuity $\nabla_p\cdot\mathbf v=-\partial_p\omega$: $-\mathbf v\cdot\nabla\Phi=-\nabla\cdot(\mathbf v\Phi)+\Phi\nabla\cdot\mathbf v=-\nabla\cdot(\mathbf v\Phi)-\partial_p(\omega\Phi)+\omega\,\partial_p\Phi$.
> **3.** The two divergences integrate to zero over the closed atmosphere. Hydrostatic balance gives $\partial_p\Phi=-\alpha$ ($\alpha=1/\rho$). So the kinetic energy gain is $-\int\omega\alpha\,\mathrm dp/g$.
> **4.** Rising ($\omega<0$) of light air (large $\alpha$) makes it positive. Splitting into zonal mean and departure separates the overturning cells from the waves.

> [!example] Worked example 2 · reading the observed cycle
> In W m⁻² (Figure GC5.1b), with the budget of each box:
> - $P_M$: in 1.26 (heating) + 0.16 (from $K_M$); out 1.22 (to eddies) + 0.20 (to the other hemisphere). Balance 0.00.
> - $P_E$: in 0.7 + 1.22, out 2.0. Balance −0.08: rounding, and the 0.7 is the authors' *assumption*.
> - $K_E$: in 2.0, out 0.29 + 1.7.
> - $K_M$: in 0.29, out 0.16 + 0.13.

> [!verify] Units
> My copy of the figures prints no units. The usual ones for this diagram are $10^5$ J m⁻² and W m⁻². They pass a check: the total kinetic energy $11.6\times10^5$ J m⁻² over $1.02\times10^4$ kg m⁻² of air means a typical wind of $\sqrt{2K/m}=15$ m s⁻¹.

### 3.1 What the diagram says
1. **The Sun charges $P_M$**, by heating the warm tropics and cooling the cold poles.
2. **Storms discharge it.** The main road is $P_M\to P_E\to K_E$ and then friction. The mean overturning is a side track.
3. **Storms feed the jet**, 0.29, not the other way round. The mean westerlies outside the tropics receive their kinetic energy *from* the eddies.
4. **The mean cells run backwards on average**: 0.16 from $K_M$ to $P_M$. The Hadley cell converts $P_M$ to $K_M$, but the [[Ferrel Cell and Polar Cell|Ferrel cell]], where warm air sinks and cold air rises, does the opposite and wins in the annual mean of the hemisphere.

> [!pitfall] "The Ferrel cell is driven by the temperature gradient, like the Hadley cell"
> It is a **consumer** of energy, a refrigerator run by the storms. Without eddies it would vanish.

### 3.2 Winter and summer
In winter $P_M$ is 56 against 23 in summer, and the drain by eddies is 2.31 against 0.29 W m⁻², an eightfold change for a store that is two and a half times bigger. If eddies mixed heat with a fixed diffusivity, the drain would scale like the store (both $\propto\Delta T^2$). It rises much faster, so **the mixing itself becomes stronger when the contrast is larger**. The next chapter shows why. In winter the strong cross-equatorial Hadley cell also makes the mean overturning a source of $K_M$ ($+0.21$), and the largest input to $P_M$ is the import of 1.76 from the summer hemisphere.

## 4. How good an engine is it?
Generation is about $1.26+0.7\approx2$ W m⁻², dissipation 1.8. Absorbed sunlight is 239 W m⁻². So the atmosphere turns **under 1 %** of the energy it processes into wind. In [[GC01 Energy In, Energy Moved, Energy Out#7. A slow, inefficient engine|GC01 §7]] the entropy bound was 13 W m⁻², so the engine reaches about a sixth of what thermodynamics would allow; the rest of the entropy is produced by mixing, evaporation and falling rain.

> [!example] Worked example 3 · switch off the Sun
> - Kinetic energy over dissipation: $11.6\times10^5/1.83=6.3\times10^5$ s $=$ **7 days**. The wind is one week old.
> - Available potential energy over generation: $47.7\times10^5/1.96=$ **28 days**.
> The circulation has a memory of weeks. Anything in the climate that remembers longer (El Niño, decades of drought) must store its memory elsewhere: in the **ocean**, soil or ice.

> [!connection] Dissipation of 2 W m⁻² and the ocean
> A few per cent of this kinetic energy is not lost in the air but passed to the sea through wind stress. That trickle drives the gyres and helps to run the overturning. Part D takes up its budget.

## 5. What is missing from Lorenz's picture
- **Moisture.** Latent heat is counted inside $Q$. Much of $G_E$ is condensation in the warm, rising air of storms. A *moist* available energy, in which the reference state may release latent heat, is larger.
- **Rotation.** The tank of example 1 would release everything. On a rotating planet the slumping flow is turned and comes into [[Geostrophic Balance]] after moving about one [[Rossby Radius of Deformation|deformation radius]]; the rest remains stored in balanced, tilted isentropes. That is why $P$ is four times $K$. To release more, the flow must break its symmetry: storms.
- **Path.** The boxes say that $P_M$ goes to eddies, not *why* or *how fast*.

## Going deeper I · Where does the generation come from?
> [!derivation] Heating the warm, cooling the cold
> **1.** From (GC5.2), generation of available energy by heating $Q$ (W kg⁻¹) is
> $$G=\int\frac{\langle T'Q'\rangle}{\tilde T}\,\frac{\Gamma_d}{\Gamma_d-\tilde\Gamma}\,\frac{\mathrm dp}g .\tag{GC5.D1}$$
> **2.** So it is not heating that matters but its *correlation with temperature*. Heating everywhere equally: zero. Heating the cold: *destroys* available energy.
> **3.** The factor $\Gamma_d/(\Gamma_d-\tilde\Gamma)\approx3$ measures how much easier displacement is in weak stratification.
> **4.** Estimate: tropical half warmer by 15 K than mean, heated by +25 W m⁻² net; polar half the opposite: $\dfrac{15\times25}{255}\times3=4.4$ W m⁻². Observed 2 W m⁻²: much of the heating takes place at levels and longitudes that are less favourable.

The two contributions of condensation have opposite signs: in lows, rain falls into *warm* rising air → generates eddy energy. Sensible heating of cold air over the Gulf Stream → *destroys* eddy energy, but renews the contrast.

> [!example] Worked example 4 · how much wind power is there?
> Dissipation 2 W m⁻² over the globe is $1.0\times10^{15}$ W = 1,000 TW. Mankind uses about 19 TW. But: half dissipates above 1 km; two thirds over the sea; near the ground wind turbines take from the *same* flux. If one extracted 10 W m⁻² in a windy region, the wind there would have to be replenished by momentum from above, whose flux is about 1–2 W m⁻². So wide wind farms cannot yield more than about 1 W per square metre of land. An application of the Lorenz cycle on which investors have stumbled.

## Going deeper II · How does the energy change with the contrast?
> [!derivation] Scaling
> **1.** $P_M\propto(\Delta T)^2/S$ with $S$ the stratification.
> **2.** Eddies draw on it over the scale $L_d$: per unit mass the available part of a region of width $L_d$ is $\tfrac12N^2(\text{slope}\times L_d)^2$. With slope $=f\Lambda/N^2$ and $L_d=NH/f$: $=\tfrac12\Lambda^2H^2=\tfrac12U^2$.
> $$K_E\sim P_E\sim\tfrac12U^2 .\tag{GC5.D2}$$
> *Eddy winds are about as strong as the jet's shear*, 15–20 m s⁻¹: well confirmed by observation.
> **3.** Over the width $a$ of the hemisphere: $P_M/K_E\sim(a/L_d)^2$: about 10–40 in the air. In the sea with $L=1000$, $L_d=40$ km: **600** ([[GC22 The Thermocline and Mesoscale Eddies|GC22]]).

> [!connection] In a warmer world
> $\Delta T$ at the ground falls (polar amplification), aloft it rises (tropical upper troposphere). $S$ rises. Together: mean available energy of the *dry* atmosphere falls in northern summer, rises in the southern hemisphere. Observations agree: weaker summer storms in the north, stronger in the south. For *moist* available energy (which counts vapour) the change is positive: fewer ordinary lows, but more energy for those that rain.

## Going deeper III · Time scales
| Reservoir | Energy (10⁵ J m⁻²) | Flow (W m⁻²) | Turnover |
|---|---|---|---|
| $P_M$ | 33 | 1.3–1.5 | 25–30 days |
| $P_E$ | 5–15 | 1.5–2 | 4–8 days |
| $K_E$ | 7 | 2 | 4 days |
| $K_M$ | 7 | 0.3 | 25 days |

(typical textbook ranges, general knowledge; compare §3.) If the Sun went out, weather would last for a few weeks, storms for a few days. Turn it round: the memory of the *atmosphere* is a few weeks. Everything longer (a season, an El Niño, the AMV) must come from somewhere else: sea, soil, ice, stratosphere. That is the reason for half of this course.

> [!pitfall] Do the boxes mean anything?
> The split into mean and eddy depends on the definition of "mean" (zonal, temporal, along a contour). With a mean along the meandering jet a part of $K_E$ would be mean flow. The *total* and its dissipation are physical; the boxes are bookkeeping, helpful when one says which books.

## Going deeper IV · Lorenz's energy, worked out for a planet you can solve
The definition of available potential energy is an integral over a rearranged atmosphere that never exists. One case can be done by hand. It is in Randall's notes, and I have checked the result numerically.

> [!derivation] Laying columns flat
> **1.** Take an atmosphere whose potential temperature depends on latitude only, $\theta=\theta_0(1-\Delta_H\mu^2)$ with $\mu=\sin\varphi$: warm vertical columns near the equator, cold ones near the pole. Stratification zero, contrast $\Delta_H$.
> **2.** The state of least enthalpy has flat $\theta$ surfaces, cold below. No air changes its $\theta$, so the *amount of mass* at each $\theta$ is the same in both states.
> **3.** In the given state the mass between $\mu$ and $\mu+d\mu$ is proportional to $d\mu$ (equal areas in $\sin\varphi$). In the reference state the mass is proportional to $dp$. So **$p/p_s$ plays the role of $\mu$**: the pole becomes the ground, the equator the top:
> $$\theta_\text{ref}=\theta_0\,\big[1-\Delta_H(p/p_s)^2\big].$$
> **4.** Enthalpy per unit area is $\frac1g\int c_p\theta\,(p/p_0)^\kappa dp$. In the given state $\mu^2$ averages to $\frac13$ and $\int_0^1p_*^\kappa dp_*=\frac1{1+\kappa}$. In the reference state one needs $\int_0^1p_*^{2+\kappa}dp_*=\frac1{3+\kappa}$.
> **5.** The difference:
> $$\boxed{A=\frac{p_s}g\,c_p\theta_0\,\Delta_H\;\frac{2\kappa}{3\,(1+\kappa)(3+\kappa)}}\tag{GC5.B1}$$

With $\Delta_H=\frac13$, $\theta_0=300$ K: $A=4.6\times10^7$ J m⁻², which is **2.2 %** of the total enthalpy. Even in this extreme planet, without any stratification to resist, 98 % is locked.

> [!key] Why is the real value ten times smaller still?
> The observed $A$ is about $5\times10^6$ J m⁻². Two reasons. The real contrast is weaker than the radiative one used here. And the real atmosphere is *already* mostly stratified: much of the "laying flat" has been done. This model has $A\propto\Delta_H$, while Lorenz's approximate formula has $A\propto\Delta_H^2/\text{stability}$. Both are right: when the contrast itself creates the stability (surfaces tilt less because more air has slid), one power of $\Delta_H$ cancels.

## Going deeper V · Generating it: the efficiency factor
> [!derivation] Where does a joule of heat count?
> **1.** Heat a parcel at pressure $p$ that would lie at $P(\theta)$ in the reference state. The total enthalpy rises by the full joule.
> **2.** The reference enthalpy rises too, but the reference parcel sits at $P$, so its share is $(P/p)^\kappa$: the ratio of the temperatures of the same air at the two pressures.
> **3.** Available energy gained per joule:
> $$N=1-\Big(\frac{P}{p}\Big)^{\kappa}.\tag{GC5.B2}$$
> **4.** Warm air has $P<p$ (its place in the reference state is higher): $N>0$. Cold air: $N<0$, so *cooling* it generates energy.

This has the form of a Carnot efficiency, $1-T_\text{ref}/T$, for each parcel separately. For warm air at 900 hPa that would lie at 700 hPa in the reference state $N=0.07$: seven per cent of the heat counts. For cold polar air at 900 hPa with reference 1000 hPa $N=-0.03$. Most heating hits air that is where it belongs, and is worth nothing.

**The measurements have a history.** Lorenz's book collects estimates of the total dissipation, all from the 1950s and 60s: Oort 2.3 W m⁻², Kung 7.1, Holopainen 10.4. A factor of four between careful people. The generation from the approximate formula was about 4, the exact one by Dutton and Johnson 5.6 W m⁻². Against 240 W m⁻² of absorbed sunlight that is an efficiency of 1–2 %, and the uncertainty then was not in the first digit but in the second. Section 4 gives today's numbers. The size has survived; the spread has shrunk.

> [!pitfall] "Maximum efficiency"
> Generation needs heating correlated with temperature. If motion is weak, the contrast is large but radiation nearly balances locally: no net heating. If motion is violent, there is net heating but no contrast. Both extremes generate nothing, so the maximum lies in between. Lorenz asked whether the atmosphere sits at this maximum. It remains an attractive idea without a proof.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[GC01 Energy In, Energy Moved, Energy Out]], [[Adiabatic Process and Potential Temperature|potential temperature]], [[Hydrostatic Balance]] · **Leads to:** [[GC06 Baroclinic Instability]] · **Concepts:** [[Available Potential Energy]], [[Lorenz Energy Cycle]], [[Ferrel Cell and Polar Cell]], [[Storm Tracks and Eddy Fluxes]] · **Across subjects:** a free energy: like [[Helmholtz Free Energy]], it measures not what a system has but what it can give.

## Summary
> [!summary] Cheat sheet
> - TPE $=\frac{c_p}{g}\int T\,\mathrm dp\approx2.6\times10^9$ J m⁻²; internal : potential = 5 : 2.
> - $P=\frac12\int\langle T'^2\rangle/[\tilde T(\Gamma_d-\tilde\Gamma)]\,\mathrm dp\approx5\times10^6$ J m⁻², 0.2 % of it.
> - Main road $P_M\to P_E\to K_E\to$ friction, ~2 W m⁻²; $K_E\to K_M$ feeds the jets; Ferrel cell runs backwards.
> - Efficiency < 1 %. Memory: wind 1 week, $P$ 1 month.

## Practice
1. Show that for the tank the *rms* density departure gives the same available energy as a formula of type (GC5.2).
2. Global warming reduces the near-surface equator–pole contrast by 5 % and raises $\Gamma_d-\Gamma$ by 5 %. By what factor does $P$ change?
3. From $K_E\to K_M=0.29$ and $K_M=3.8$, how long would it take the eddies to rebuild the mean flow from rest if nothing else acted?
4. In which box does a sea breeze belong? A trade wind? A stationary wave behind Tibet?
5. Eddies are suppressed in a model. Predict what happens to $P_M$, to the Hadley cell and to the Ferrel cell.

> [!example]- Solutions
> 1. Departures are $\pm\Delta\rho/2$ in each half; released energy per volume $\tfrac18gH\Delta\rho$. A quadratic form needs a background stratification, which the unstratified tank lacks: here the energy is *linear* in $\Delta\rho$. (GC5.2) assumes small tilts of an already layered fluid, so the tank lies outside its validity. The lesson: check the assumption before the formula.
> 2. $0.95^2/1.05=0.86$: 14 % less.
> 3. $3.8\times10^5/0.29=1.3\times10^6$ s, 15 days.
> 4. Departure from the zonal mean: $K_E$, $P_E$. The zonal-mean trades: $K_M$; their variations along the latitude circle: $K_E$. The stationary wave: $K_E$ (Lorenz's eddies include stationary ones).
> 5. $P_M$ rises until the axisymmetric circulation or radiation balances heating; the Hadley cell weakens at equinox (GC03 §3) and conserves angular momentum better; the Ferrel cell disappears.

### Longer problems
1. Is available energy created if one heats a column (a) at the equator by day, (b) in the polar night by release of heat from leads in the ice?
2. Estimate the wind if all of $P_M=33\times10^5$ J m⁻² became kinetic energy.
3. Why does turning off friction not lead to a perpetual storm?

> [!example]- Solutions to the longer problems
> **1.** (a) yes, if warmer than the mean at the same pressure. (b) no: heating of cold air destroys available energy, although energy is added.
>
> **2.** Mass $10^4$ kg m⁻²: $v=\sqrt{2\times3.3\times10^6/10^4}=26$ m s⁻¹. Of the same order as actual jets: the atmosphere keeps about as much in reserve as in motion.
>
> **3.** Without friction kinetic energy would not be lost, but generation by heating continues: energy would increase until stronger winds transport so much heat that $\langle T'Q'\rangle$ tends to zero. The limit is then set by heat transport, not friction.

### Problems on the book sections
1. Compute $N$ for air at 850 hPa which would lie at 600 hPa in the reference state.

> [!example]- Solutions
> **1.** $1-(600/850)^{0.286}=0.095$. Of 100 W of latent heat released there 9.5 W become available energy.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–3 theory | P. Stone, MIT OCW 12.812, section 8 (pp. 1–14) |
| §3 observations | same, pp. 14–19 and Figs. 1–2, reproducing Oort & Peixoto 1983 (original not read) |
| §4 sunlight | IPCC AR6 WGI Fig. 7.2 |
| §5 moisture and rotation remarks | general knowledge, not sourced here |
| tank, checks, time scales, 0.2 % comparison | derived here; `scripts/fig_gc04.py`, `scripts/fig_gc05.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Available potential energy of $\theta_0(1-\Delta_H\mu^2)$ | Randall 2004, §7.3.2, pp. 213–216 (eqs. 7.34–7.46); checked by numerical integration, `scripts/gc_book_numbers.py` |
| Efficiency factor, estimates of dissipation and generation, maximum at intermediate contrast | Lorenz 1967, ch. V, pp. 98–111; the studies named there not read; examples of $N$ computed here |
