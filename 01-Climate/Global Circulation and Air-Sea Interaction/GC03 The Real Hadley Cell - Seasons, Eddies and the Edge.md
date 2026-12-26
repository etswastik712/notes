---
title: GC03 The Real Hadley Cell - Seasons, Eddies and the Edge
aliases: [GC03, Lindzen-Hou chapter, Eddy-driven Hadley cell, Edge of the tropics, Tropical widening]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC03
part: A
by: [paper, lecture-notes, own-notes]
status: draft
prereq: ["[[GC02 The Hadley Cell - Held and Hou's Theory]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/lecture-notes, src/own-notes, status/draft]
---
# GC03 · The Real Hadley Cell: Seasons, Eddies and the Edge

◀ [[GC02 The Hadley Cell - Held and Hou's Theory]] · [[Global Circulation - Course Map|Course Map]] · [[GC04 Vorticity and Potential Vorticity]] ▶

> [!key] After this chapter you can
> - move the heating off the equator and derive why one **winter cell** crosses the equator and dwarfs the other,
> - write the upper-level momentum balance $(1-\mathrm{Ro})f\bar v=\mathcal S$ and use the **local Rossby number** to say whether a cell is driven by heating or by eddies,
> - derive the second theory of the cell's edge, **baroclinic instability**, and state how its predictions differ from Held and Hou's,
> - read the evidence on **tropical widening** critically: how fast, by which measure, and caused by what.

[[GC02 The Hadley Cell - Held and Hou's Theory|GC02]] ended with a theory that gets the width of the cell right and its strength wrong by a factor of ten. Two things were left out: the Sun is overhead at the equator on only two days a year, and the atmosphere has storms. This chapter puts them in one at a time and asks which repairs the theory.

## 1. The Sun moves off the equator
### 1.1 Setting up
Let the radiative-equilibrium temperature peak at latitude $\varphi_0>0$ (northern summer):
$$\frac{\bar\Theta_E}{\Theta_0}=\text{const}-\Delta_H(\sin\varphi-\sin\varphi_0)^2 .$$
Air rises at some latitude $\varphi_1$, *not assumed equal to $\varphi_0$*, and spreads both ways. The cell to its north (summer cell) ends at $\varphi_s$, the cell to its south (**winter cell**) at $\varphi_w<0$, in the other hemisphere.

> [!derivation] Wind and temperature when the air rises off the equator
> **1. Angular momentum.** Air leaves the ground at $\varphi_1$ with $u\approx0$, so it carries $M=\Omega a^2\cos^2\varphi_1$. Setting $\Omega a^2\cos^2\varphi+ua\cos\varphi$ equal to this,
> $$u=\Omega a\,\frac{\sin^2\varphi-\sin^2\varphi_1}{\cos\varphi}.\tag{GC3.1}$$
> It is **easterly** everywhere between $-\varphi_1$ and $\varphi_1$, strongest at the equator: $u(0)=-\Omega a\sin^2\varphi_1$.
> **2. Temperature.** Put $u$ in the gradient-wind relation (GC2.2), at small angles: $fu+\dfrac{u^2\tan\varphi}{a}\approx2\Omega^2a\,\varphi\,(\varphi^2-\varphi_1^2)$, since the curvature term is of higher order. This is $\dfrac{\Omega^2a}{2}\dfrac{\mathrm d}{\mathrm d\varphi}(\varphi^2-\varphi_1^2)^2$. Integrate from $\varphi_1$:
> $$\boxed{\frac{\bar\Theta(\varphi_1)-\bar\Theta(\varphi)}{\Theta_0}=\frac{\Omega^2a^2}{2gH}\,(\varphi^2-\varphi_1^2)^2}\tag{GC3.2}$$
> **3. Check.** $\varphi_1=0$ returns $\varphi^4$, the result of GC02.

Look at the shape: (GC3.2) is **symmetric about the equator** although the heating is not. It has two equal maxima, at $\pm\varphi_1$, and a shallow dip between them.

> [!intuition] The tropics cannot remember where the Sun is
> Angular momentum depends on the distance to the axis, which is the same at 10° N and 10° S. A flow that conserves it must set up the same wind, hence the same temperature, on both sides. So even with the Sun well north, the free troposphere of the tropics stays nearly symmetric. Schneider, Bischoff and Haug (2014) note that asymmetric variations of zonal-mean mid-tropospheric temperature between 20° N and 20° S do not exceed about 3 K, even in the monsoon season.

### 1.2 Four conditions for four unknowns
The unknowns are $\bar\Theta(\varphi_1),\varphi_1,\varphi_s,\varphi_w$. The logic of GC02 applies to each cell separately: temperature is continuous at each outer edge (two conditions), and each cell's heating integrates to zero because no heat crosses $\varphi_1$, where the upper-branch flow diverges and $\bar v=0$ (two more).

There is no neat formula, but four equations in four unknowns are easy to solve by computer. With Schneider's (2006, Fig. 2) parameters ($\Delta_H=60$ K$/295$ K, $\Delta_V=30$ K$/295$ K, $H=12$ km, $\tau=30$ days), solved on the sphere:

| heating max $\varphi_0$ | air rises at $\varphi_1$ | summer edge / winter edge | winter / summer cell ($10^9$ kg s⁻¹) |
|---|---|---|---|
| 0° | 0° | 23.1° / −23.1° | 7.4 / 7.4 |
| 2° | 9.7° | 23.3° / −27.9° | 27 / 2.6 |
| 4° | 15.8° | 25.5° / −32.9° | 64 / 1.3 |
| 6° | 20.0° | 27.7° / −37.0° | 113 / 0.8 |

![[fig_gc03_seasons_eddies.png|900]]
*Figure GC3.1. (a) Heating maximum at 6° N: the equilibrium temperature (orange) is lopsided, the cell's (blue) is symmetric about the equator, and the area it must cover to balance the winter side is huge. (b) Mass flux aloft (small-angle solution, so slightly larger than the table) for heating maxima at 0°, 2° and 6°. (c) Section 3: the overturning needed to balance a fixed eddy stress. Script `fig_gc03.py`; the table comes from `gc03_sphere.py`.*

> [!key] What the numbers say
> - The air rises **much farther** from the equator than the heating maximum: 20° for 6°.
> - The winter cell wins overwhelmingly: a 6° shift strengthens it fifteenfold and nearly kills the summer cell.
> - Two degrees are enough to break the symmetry. The equinoctial cell is a special case that the real atmosphere rarely sees.

> [!intuition] Why such a violent response?
> Try to put the rising branch at the heating maximum, just north of the equator. The summer cell would be squeezed between $\varphi_1$ and its edge, while the winter cell would have to span the equator, where temperature must be almost flat. The flat tropical temperature then lies far above the cold equilibrium on the winter side, so there is much cooling to pay for. Payment means a large ascent, and to collect enough heating the winter cell must extend its territory into the summer hemisphere, pushing $\varphi_1$ poleward.

> [!example] Worked example 1 · equatorial easterlies
> From (GC3.1), air rising at 10° arrives above the equator with $u=-464.6\times\sin^210^\circ=-14$ m s⁻¹; from 15°, $-31$ m s⁻¹; from 20°, $-54$ m s⁻¹. The upper-level easterlies over the Indian Ocean in the summer monsoon have this origin ([[Monsoon]]). Real winds are weaker than the 20° figure because momentum is not perfectly conserved.

### 1.3 Does the season repair the strength?
A tempting idea (Lindzen and Hou 1988): the *annual mean* is the average of strong solstice cells, not the response to the average Sun. Because the response is so nonlinear, the average of $\varphi_0=+6^\circ$ and $-6^\circ$ is much stronger than the equinox cell, and would explain the missing factor of ten.

> [!verify] A factor to be careful with
> Schneider (2006, p. 663) writes that averaging the circulations for $\pm6^\circ$ gives one stronger "by a factor of 15" than the equinoctial one. His own Fig. 2b peaks near $50\times10^9$ against about $7\times10^9$ kg s⁻¹, a factor of **7**. My spherical solution gives 51.4 against 7.4 (factor 6.9), and 15.2 for the *single-season winter cell* relative to equinox. So 15 appears to be the winter-cell ratio, and the annual-mean amplification is about 7. The argument is unchanged.

Observations do not support the idea. Dima and Wallace (2003), as reported by Schneider, find that a large part of the Earth's Hadley circulation is an equinoctial component of nearly constant strength, with a reversing solstitial component tied to the monsoons; there is no dramatic amplification. Even in axisymmetric models with realistic small diffusion, a shift to 6° only triples the winter cell (from 42 to $123\times10^9$ kg s⁻¹ in Schneider's Fig. 3), and the average is slightly *weaker* than the equinox cell. **Something other than the season is at work.**

## 2. How close is the real cell to conserving angular momentum?
We need a number for that question.

> [!derivation] The local Rossby number
> **1.** The meridional gradient of angular momentum is proportional to absolute vorticity. With $\zeta=-\dfrac{1}{a\cos\varphi}\dfrac{\partial(u\cos\varphi)}{\partial\varphi}$,
> $$\frac{\partial M}{\partial\varphi}=-2\Omega a^2\sin\varphi\cos\varphi+a\frac{\partial(u\cos\varphi)}{\partial\varphi}=-a^2\cos\varphi\,(f+\zeta).$$
> **2.** Constant $M$ therefore means $f+\zeta=0$: the flow's own spin cancels the planet's.
> **3.** Define
> $$\mathrm{Ro}\equiv-\frac{\zeta}{f},\qquad f+\zeta=f(1-\mathrm{Ro}).\tag{GC3.3}$$
> $\mathrm{Ro}\to1$ is the angular-momentum-conserving limit; $\mathrm{Ro}\to0$ means the relative wind hardly matters.

See [[Local Rossby Number]]. In Schneider's axisymmetric simulations the upper branch of the cross-equatorial winter cell reaches $\mathrm{Ro}\gtrsim0.9$. Once three-dimensional weather is allowed, the values where streamlines are horizontal fall to about 0.5 in the winter cell, 0.3 in the equinox and summer cells, and about 0.1 near the poleward edges (his §2.3). **Most of the real cell is nowhere near the Held–Hou limit.**

## 3. Eddies as the engine
### 3.1 The momentum balance aloft
> [!derivation] $(1-\mathrm{Ro})f\bar v=\mathcal S$
> **1.** Zonal- and time-mean zonal momentum in the upper troposphere, far from surface friction (Cartesian form for brevity):
> $$\bar v\,\partial_y\bar u+\bar\omega\,\partial_p\bar u-f\bar v=-\partial_y\overline{u'v'}-\partial_p\overline{u'\omega'} .$$
> **2.** Vertical advection $\bar\omega\partial_p\bar u$ is small in the tropics, and exactly zero where the mass flux peaks, because there $\bar\omega=0$. The vertical eddy flux is neglected as well.
> **3.** With $\bar\zeta=-\partial_y\bar u$ collect the $\bar v$ terms: $-(f+\bar\zeta)\bar v=-\partial_y\overline{u'v'}$.
> **4.** Define the eddy momentum flux divergence $\mathcal S=\partial_y\overline{u'v'}$ and use (GC3.3):
> $$\boxed{(f+\bar\zeta)\,\bar v=(1-\mathrm{Ro})\,f\,\bar v=\mathcal S}\tag{GC3.4}$$

This one line contains both theories.

- **$\mathrm{Ro}\to1$:** the left side vanishes for any $\bar v$. Momentum places *no* constraint on the strength; the energy budget sets it, as in Held and Hou.
- **$\mathrm{Ro}\to0$:** $\bar v=\mathcal S/f$. The *eddies* set the strength. The heating can influence the cell only indirectly, by changing the eddies.

> [!intuition] A treadmill
> Air drifting poleward is speeded up eastward by the Coriolis force. In Held–Hou it simply speeds up. In the real atmosphere storms keep stealing eastward momentum and carrying it to mid-latitudes. The upper-level air then runs on a treadmill: it must *keep drifting poleward* just to replace what is stolen. The harder the storms pull, the faster it walks.

> [!example] Worked example 2 · is the eddy stress big enough?
> Let the eddy momentum flux $\overline{u'v'}$ rise from 0 at the equator to 40 m² s⁻² at 15° beyond it (round numbers chosen for illustration): $\mathcal S=40/(1.67\times10^6\ \mathrm m)=2.4\times10^{-5}$ m s⁻². At 15°, $f=3.8\times10^{-5}$ s⁻¹.
> - $\mathrm{Ro}=0$: $\bar v=0.64$ m s⁻¹. Over a 200 hPa deep outflow right round the 15° circle, $\Psi=50\times10^9$ kg s⁻¹.
> - $\mathrm{Ro}=0.3$: 0.91 m s⁻¹ and $72\times10^9$ kg s⁻¹.
> A modest eddy stress gives the observed order of magnitude, where Held–Hou gave 10.

In simulations over a wide range of heating, Walker and Schneider (2006; summarised in Schneider §2.3) find just this: $\bar v\sim\mathcal S/f$, a strength that no longer follows the $\Delta_H^{5/2}$ law except in weakly heated cases, and a width that decreases with rotation *more slowly* than $1/\Omega$.

> [!pitfall] "The Hadley cell is thermally direct, therefore thermally driven"
> *Thermally direct* only means warm air rises and cold air sinks. The energy budget must be satisfied in either regime; the question is which budget is the **bottleneck**. Near $\mathrm{Ro}=0$ the heating adjusts to the circulation that the eddies require.

### 3.2 The seasonal switch
The two limits can both occur in one year. The equinox and summer cells sit under upper-level westerlies, into which mid-latitude waves propagate, so they are eddy-influenced. In the strong cross-equatorial winter cell the tropical winds aloft become easterly; mid-latitude Rossby waves cannot enter easterlies ([[Critical Latitude]]), the cell is shielded, and $\mathrm{Ro}$ rises towards 1. It then responds directly to heating. This switch is the basis of the modern view of monsoon onset, taken up in the monsoon chapter of Part B.

## 4. Where does the cell end? The second theory
Held and Hou's cell stops because it has balanced its heat budget. The older alternative is that it stops because it **falls apart**: the shear grows poleward until storms can feed on it.

> [!derivation] The baroclinic edge (Held 2000, §6)
> **1.** The two-layer model of the mid-latitude atmosphere becomes baroclinically unstable when the shear between the layers exceeds (criterion quoted here, derived in [[GC06 Baroclinic Instability]] §3)
> $$u_1-u_2=\frac{\beta\,g^*H_0}{f^2},$$
> with $g^*H_0$ a measure of static stability, here $gH\Delta_V$.
> **2.** With $\beta=2\Omega\cos\varphi/a$ and $f=2\Omega\sin\varphi$,
> $$\frac{u_c}{\Omega a}=\frac{gH\Delta_V}{2\,\Omega^2a^2}\,\frac{\cos\varphi}{\sin^2\varphi}.$$
> The factor $\tfrac12$ depends on how layer depths are defined; Held drops it, and so do we: $u_c/\Omega a\approx R_V\cos\varphi/\sin^2\varphi$ with $R_V=gH\Delta_V/\Omega^2a^2$.
> **3.** The cell's own wind is $u_M/\Omega a=\sin^2\varphi/\cos\varphi$. The critical shear falls poleward and the actual wind rises. They meet where, at small angles, $\varphi^2=R_V/\varphi^2$:
> $$\boxed{\varphi_{BC}\approx R_V^{1/4}=\Big(\frac{gH\Delta_V}{\Omega^2a^2}\Big)^{1/4}}\tag{GC3.5}$$

> [!example] Worked example 3 · it also gives about 30°
> With $H=15$ km: $\Delta_V=30$ K$/295$ K gives $R_V=0.069$ and $\varphi_{BC}=29^\circ$; $\Delta_V=70$ K$/295$ K gives 36°. Keeping the factor ½ would multiply these by $2^{-1/4}=0.84$.

So two quite different mechanisms both predict 30°. The Earth alone cannot tell them apart; their **sensitivities** can.

| Change | Held–Hou edge | Baroclinic edge |
|---|---|---|
| rotation $\Omega$ | $\propto\Omega^{-1}$ | $\propto\Omega^{-1/2}$ |
| heating contrast $\Delta_H$ | $\propto\Delta_H^{1/2}$ | none |
| static stability $\Delta_V$ | none | $\propto\Delta_V^{1/4}$ |

Schneider's simulations side *qualitatively* with the second for Earth-like heating: the width hardly depends on $\Delta_H$, increases with static stability, and varies with $\Omega$ more weakly than $1/\Omega$. But he stresses that neither scale works quantitatively, since both assume an angular-momentum-conserving upper branch.

> [!connection] Why this table matters for climate change
> Warming makes the tropical troposphere *more stable*, because a warmer moist adiabat is less steep ([[Lapse Rate]]). On the Held–Hou view nothing much should follow. On the baroclinic view $\Delta_V$ up by 10 % moves the edge poleward by 2.4 %, about 0.7° of latitude. The cell is predicted to **widen**.

## 5. Is the tropical belt widening?
In the mid-2000s several studies reported that it was, by anywhere from **0.25° to 3° of latitude per decade**, while climate models gave 0.1°–0.3° for 1979–2005. Two working groups spent four years on the discrepancy; Staten et al. (2020) report what they found.

**What is "the edge"?** The standard definition is where the 500 hPa [[Mass Stream Function]] crosses zero. Three surface markers track it closely: the subtropical pressure maximum, the change from surface easterlies to westerlies, and the change from net evaporation to net precipitation. Upper-level markers (the tropopause break, the subtropical jet, outgoing infrared) agree poorly with it.

> [!intuition] Why the ground knows better than the jet
> Upper-level winds follow temperature through the thermal wind. The surface wind follows the momentum put into the column above, and so does the overturning, by (GC3.4). Markers at the ground and the mass flux therefore measure the same thing; the jet measures something else.

**How fast?** Many large values came from upper-level markers, or from reanalyses with spurious trends. With those problems accounted for the observed range shrinks to **0.25°–0.5° per decade**, inside what models simulate.

**Why?** In the Southern Hemisphere greenhouse gases and the loss of stratospheric ozone very likely contributed. In the Northern Hemisphere most of the recent widening is consistent with **natural variability**, in particular a phase change of the Pacific Decadal Oscillation. Forced widening is expected to be 2–3 times larger in the south; in the annual mean it may emerge from natural variability there within decades, and in the north not before the end of the century.

> [!pitfall] A trend is not an attribution
> Widening is observed, and models forced by greenhouse gases widen. It does not follow that the observed widening *so far* was caused by greenhouse gases. The size of natural swings must be compared first.

## 6. Putting the picture together
1. Uneven heating near the equator **forces** overturning (Hide).
2. Angular momentum makes the upper wind grow poleward and the tropics flat in temperature.
3. Somewhere in the subtropics the shear becomes unstable. Storms grow, export heat *and momentum* poleward.
4. The momentum export drags on the cell's upper branch, sets much of its strength at equinox and in the summer hemisphere, and builds the surface westerlies farther out.
5. Around solstice the cross-equatorial cell shields itself from the storms and becomes heat-driven.

Step 3 is where we go next: what storms are, why they grow, and why they carry momentum *up* its gradient into the jet.

> [!interactive] Tool
> [[Interactive Tools]] → *Held–Hou: how wide is a Hadley cell?* gives the symmetric limit. Compare its dependence on $\Omega$ and $\Delta_V$ with the right-hand column of the table in §4.

## Going deeper I · Where does the momentum of the upper branch go?
> [!derivation] Eddy stress in numbers
> **1.** Conservation would give the wind $u_M(25°)=\Omega a\sin^2\varphi/\cos\varphi=465\times0.179/0.906=92$ m s⁻¹. Observed zonal mean in winter: about 40.
> **2.** Air needs 20 days to go there. In this time eddies must extract $\approx50$ m s⁻¹: $3\times10^{-5}$ m s⁻².
> **3.** Convergence of $\overline{u'v'}$: from 0 at 10° to 40 m² s⁻² at 30°, i.e. over 2,200 km: $1.8\times10^{-5}$ m s⁻². The order of magnitude agrees.
> **4.** Consequence for the overturning: $f\bar v(1-\mathrm{Ro})=\mathcal S$. With $\mathcal S=1.8\times10^{-5}$, $f=5\times10^{-5}$, $\mathrm{Ro}=0.4$: $\bar v=0.6$ m s⁻¹. Eddies *pull* the air poleward at this speed. If they vanished, the cell would run slower, faster in the upper wind, and closer to Held and Hou.

> [!intuition] Two ways to get up a hill
> Angular momentum is like height. In Held and Hou's cell the parcel stays at one height and gains westerly wind. With eddies, somebody takes loads off it as it goes. The more they take, the more parcels can pass: a strong circulation with a moderate jet.

## Going deeper II · Two edges, two predictions
> [!derivation] Sensitivity of the edge to warming
> Take logarithmic derivatives of the two theories.
> - Held–Hou: $\varphi_H\propto(H\Delta_H)^{1/2}$ → $\dfrac{\delta\varphi}\varphi=\tfrac12\left(\dfrac{\delta H}H+\dfrac{\delta\Delta_H}{\Delta_H}\right)$.
> - Baroclinic edge: $\varphi_{BC}\propto(H\Delta_V)^{1/4}$ → $\dfrac{\delta\varphi}\varphi=\tfrac14\left(\dfrac{\delta H}H+\dfrac{\delta\Delta_V}{\Delta_V}\right)$.
>
> For 1 K of warming: $H$ +1 % (150 m of 15 km); $\Delta_H$ roughly 0 to −1 % in the upper troposphere; $\Delta_V$ +4 % (moist adiabat).
> | | Held–Hou | Baroclinic |
> |---|---|---|
> | $\delta\varphi/\varphi$ | 0 to +0.5 % | +1.25 % |
> | at 30° | 0–0.15° | **0.4°** |

Both predict widening, at a few tenths of a degree per kelvin. Since the Earth warms by about 0.2 K a decade, greenhouse gases alone should give *less than 0.1° per decade*. Trends of 1° per decade in early papers could therefore not have been a response to warming. Theory could have raised the alarm before the data were re-examined.

> [!example] Worked example 4 · can one see it?
> The edge wanders from year to year by about 1° (one standard deviation). The error of a trend over $n$ years of independent noise is $\sigma\sqrt{12/n^3}$. For 40 years: $1\times\sqrt{12/64000}=0.0137$° a year = 0.14° per decade. A signal of 0.1° a decade is *not yet detectable* at two standard errors; 0.25° is just detectable. In 60 years the error falls to 0.07.

## Going deeper III · Reading Staten et al. (2020)
This review by two working groups is a model of how a scientific disagreement is settled.

1. **The puzzle.** Observed widening between 0.25° and 3° per decade; models at the lower end.
2. **The work.** Not new theory, but a comparison of *definitions* and of *data*. Some measures (such as those from tropopause height or outgoing radiation) turned out to follow the Hadley cell badly. Some reanalyses had false trends.
3. **The result.** 0.25°–0.5° per decade, within the range of models.
4. **The cause.** In the north mostly compatible with natural variability; in the south greenhouse gases and the ozone hole probably had an important part.
5. **What stays open.** Different causes widen the belt in different *regions*; zonal means say little on whether a particular dry country gets drier.

> [!pitfall] The metric is part of the result
> "The tropics have widened by $x$" is an incomplete sentence. One must say: by the zero of the streamfunction at 500 hPa, by the change of sign in surface wind, by $P=E$, ... These latitudes differ by several degrees and need not move together.

## Going deeper IV · What the cell carries, and the direction nobody expects
The textbook sentence is "the Hadley cell carries heat poleward". For half of the energy it is wrong.

> [!derivation] Two cargoes on one conveyor belt
> **1.** Zonal mean, vertical mean. Water vapour: transport out of a latitude ring = evaporation − rain. Dry static energy $s=c_pT+gz$: transport out = radiation + surface heating + $L\times$ rain.
> **2.** The mean cell moves mass $\Psi$ equatorward near the ground and the same mass poleward aloft. Vapour sits almost entirely in the lower branch. Hence vapour, and its latent heat $Lq$, goes **toward the equator**.
> **3.** $s$ increases with height. The poleward branch is the one with the larger $s$. Hence dry static energy goes **toward the poles**.
> **4.** Sum: moist static energy $h=s+Lq$. The two nearly cancel. With $q=15$ g kg⁻¹ below, $L\Delta q=37$ kJ kg⁻¹ against $\Delta s\approx45$ kJ kg⁻¹ between the branches: a sixth remains.
> **5.** So a cell of $10^{11}$ kg s⁻¹ carries 4.5 PW of dry static energy poleward, 3.7 PW of latent energy equatorward, and only 0.8 PW net.

Masuda's figures, reproduced by Randall, show this for the real atmosphere in all seasons: in the tropics the mean circulation dominates both transports, and the latent one points away from the poles. In middle latitudes the transient eddies carry both kinds in the *same* direction, poleward, because in a storm warm air is also moist air. That is why eddies are the more efficient carriers: they need no large mass flux to leave a small remainder.

> [!example] How far does water travel?
> Global evaporation about 3 kg m⁻² per day, vapour in a column about 25 kg m⁻². Mean stay: **about 8 days**. In 8 days a trade wind of 6 m s⁻¹ covers 4000 km. Rain in the ITCZ was sea water in the subtropics a week ago. And because storage is so short, the balance in step 1 holds for any average over a month or longer: whoever has rain exceeding evaporation *imports*, always.

> [!connection] Why this small remainder matters so much
> The remainder divided by the mass flux is the *gross moist stability*. It decides how strongly the cell must turn to export a given surplus of energy (GC12), how the rain belt shifts (GC12), and how slowly the Madden–Julian oscillation moves (GC14). Small differences of large numbers are where models disagree.

## Going deeper V · The same season, a different answer: thresholds
In §1 the solstice cell came out much stronger than the equinox cell, although the mean of two solstices is an equinox. There is a general lesson: **a circulation that depends nonlinearly on its forcing does not see the average forcing.**

> [!derivation] The mean of the response is not the response to the mean
> **1.** Say the strength of a cell varies with the distance of the heating from the equator as $\Psi(y_0)$, with curvature $\Psi''>0$.
> **2.** The heating moves as $y_0=Y\sin\omega t$. Expand and average over the year:
> $$\overline{\Psi(y_0)}=\Psi(0)+\tfrac14Y^2\,\Psi''(0)+\dots$$
> **3.** The extra term depends only on the *size of the seasonal cycle*. A planet with larger tilt has a stronger annual-mean Hadley cell at the same annual-mean sunshine.

This is also a warning about working with "annual-mean theory" in GC02: it describes an equinox that exists for two weeks twice a year. For the same reason a model with fixed October conditions cannot be tested against the annual mean of observations.

## Reading the papers
**Schneider (2006), *The general circulation of the atmosphere*.** The review treats the Earth as one point in a *continuum* of possible circulations. Its summary point 2 is the backbone of this chapter: eddy fluxes lower the local Rossby number in the upper branch and influence extent and strength, *in particular in the summer cell*. The author openly states what is lacking: a theory must determine eddy fluxes and mean state together, and "we do not have such a theory". When you read a formula for the width of the tropics, remember this sentence.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[GC02 The Hadley Cell - Held and Hou's Theory]], [[Hide's Theorem]], [[Mass Stream Function]] · **Leads to:** the baroclinic-instability, eddy-momentum and monsoon chapters of the [[Global Circulation - Course Map|map]] · **Concepts:** [[Local Rossby Number]], [[Lindzen-Hou Model]], [[Baroclinic Instability]], [[Critical Latitude]], [[Tropical Widening]], [[Cross-Equatorial Flow]] · **In the climate course:** [[CL15 Monsoons]].

## Summary
> [!summary] Cheat sheet
> - Off-equatorial rising: $u=\Omega a(\sin^2\varphi-\sin^2\varphi_1)/\cos\varphi$; temperature $\propto(\varphi^2-\varphi_1^2)^2$, symmetric about the equator.
> - Heating maximum at 6° → ascent at 20°, winter cell ×15, summer cell ×0.1 (ideal theory). Reality is much gentler.
> - $(1-\mathrm{Ro})f\bar v=\mathcal S$. Ro → 1: heat-driven. Ro → 0: eddy-driven, $\bar v=\mathcal S/f$. Earth: ≈ 0.3–0.5.
> - Edges: $\sqrt{5R/3}$ or $R_V^{1/4}$, both ≈ 30°, with different sensitivities.
> - Widening: 0.25–0.5° per decade observed; much of it natural in the north.

## Practice
1. Show that in the off-equatorial theory the equator is a local *minimum* of cell temperature, and find the depth of the dip for $\varphi_1=20^\circ$, $H=12$ km.
2. Use (GC3.3) to show that solid-body rotation of the atmosphere relative to the ground, $u=u_0\cos\varphi$, has $\mathrm{Ro}=-u_0/\Omega a$. What sign, and why?
3. If $\mathcal S$ rises by 10 % at fixed $\mathrm{Ro}=0.3$, by how much does the cell strengthen? And if instead Ro rises to 0.4 at fixed $\mathcal S$?
4. A planet rotates at half the Earth's rate. Predict its cell edge from both theories, starting from 30°.
5. An author reports 2° per decade of widening from the latitude of the tropopause break. Give two reasons for caution.

> [!example]- Solutions
> 1. $(\varphi^2-\varphi_1^2)^2$ has derivative $4\varphi(\varphi^2-\varphi_1^2)$, zero at $0,\pm\varphi_1$; at 0 the drop has a local maximum, so temperature a minimum. Depth: $\Theta_0\frac{\Omega^2a^2}{2gH}\varphi_1^4=295\times\frac{2.158\times10^5}{2\times9.81\times12000}\times0.0148=4.0$ K.
> 2. $\zeta=-\frac{u_0}{a\cos\varphi}\frac{\mathrm d\cos^2\varphi}{\mathrm d\varphi}=\frac{2u_0\sin\varphi}{a}$; divided by $f=2\Omega\sin\varphi$: $\zeta/f=u_0/\Omega a$, so $\mathrm{Ro}=-u_0/\Omega a$. Negative for a westerly super-rotation: it *adds* to the planet's spin.
> 3. 10 %. Second case: $0.7/0.6=1.17$, i.e. 17 %.
> 4. Held–Hou: 60° (small-angle; less on the sphere). Baroclinic: $30^\circ\times\sqrt2=42^\circ$.
> 5. It is an upper-level marker that correlates poorly with the mass-flux edge; and tropopause trends are sensitive to spurious changes in reanalysis input. The assessed range is 0.25–0.5° per decade.

### Longer problems
1. The rain belt is at 6° N in July over the ocean. Which wind does air conserving angular momentum have on the equator?
2. How many years of data are required to detect 0.25° per decade at two standard errors if $\sigma=1$°?
3. Why can the summer cell be weak although the Sun is strongest there?

> [!example]- Solutions to the longer problems
> **1.** (GC3.1): $u=465\times(0-\sin^26°)=-5.1$ m s⁻¹: easterly. With 20° (monsoon): −54 m s⁻¹. The observed tropical easterly jet over India (−30 to −40) lies between.
>
> **2.** $2\sqrt{12/n^3}=0.025$ → $n^3=12\times6400=76800$ → $n=43$ years. With serial correlation longer. The satellite era has just reached that length.
>
> **3.** The rising branch lies within the summer hemisphere near the *edge* of the summer cell; the air has only a short way to its poleward edge, $\Theta_E$ is flat there, so little drives it. In the cross-equatorial winter cell the gradient is large.

### Problems on the book sections
1. A cell of $10^{11}$ kg s⁻¹ exports 0.8 PW. Vapour near the ground rises by 1 g kg⁻¹ with everything else fixed. New export?

> [!example]- Solutions
> **1.** $L\Delta q=2.5$ kJ kg⁻¹ more flows in: 0.25 PW less, 0.55 PW. A change of 7 % in vapour changes the net export by 30 %.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §1.2 parameters, §1.3, §2, §3, §4 comparison | Schneider 2006, *Annu. Rev. Earth Planet. Sci.* 34, §§2.2–2.3 (pp. 663–671), Figs. 2–5 |
| Lindzen & Hou 1988; Dima & Wallace 2003; Walker & Schneider 2005, 2006 | as reported by Schneider 2006; not read |
| §1.1 near-symmetry of tropical temperature (3 K) | Schneider, Bischoff & Haug 2014, *Nature* 513, 45–53, p. 48 |
| §4 baroclinic edge | Held 2000, WHOI GFD lectures, §6 (pp. 36–37) |
| §5 | Staten et al. 2020, *Bull. Amer. Meteor. Soc.* 101, E897–E904 |
| §3.2 shielding by easterlies | qualitative; to be sourced in the wave and monsoon chapters |
| solutions on the sphere, small-angle formulas, worked numbers | derived here; `scripts/gc03_sphere.py`, `scripts/fig_gc03.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Reading the papers* | abstracts, conclusions and the passages quoted were opened in the saved copies; the papers were not read line by line |
| *Longer problems* | own problems with round, illustrative numbers |
| Transports of dry static and latent energy; 3 kg m⁻² per day, 8 days | Randall 2004, §5.1, pp. 141–144 (after Masuda 1988 and Trenberth & Caron 2001, not read); numerical example computed here |
| Threshold argument | derived here |
