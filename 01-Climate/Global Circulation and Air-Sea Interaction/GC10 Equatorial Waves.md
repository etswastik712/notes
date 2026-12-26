---
title: GC10 Equatorial Waves
aliases: [GC10, Matsuno waves, Equatorial Kelvin and Rossby waves chapter]
subject: climate
subvault: global-circulation
type: chapter
chapter: GC10
part: B
by: [paper, own-notes]
status: draft
prereq: ["[[GC04 Vorticity and Potential Vorticity]]"]
tags: [subject/climate, subvault/global-circulation, type/chapter, src/paper, src/own-notes, status/draft]
---
# GC10 · Equatorial Waves

◀ [[GC09 The Stratosphere - Brewer-Dobson, QBO and Sudden Warmings]] · [[Global Circulation - Course Map|Course Map]] · [[GC11 The Gill Response and the Walker Circulation]] ▶

> [!key] After this chapter you can
> - explain why the equator **traps** waves, in air and in water, within a few degrees,
> - derive all of them from one equation, which turns out to be the **quantum harmonic oscillator**,
> - recognise the four families: Kelvin, Rossby, mixed Rossby–gravity, inertia–gravity,
> - say why signals travel **east quickly and west slowly**, and compute the crossing time of the Pacific that sets the rhythm of El Niño.

In middle latitudes there are two well-separated kinds of motion: slow balanced ones and fast gravity waves. The theory of parts of this course is built on ignoring the second. At the equator $f=0$. Does balance survive there? Matsuno asked exactly this in 1966, and found the answer by solving the problem completely.

## 1. One layer, one line where $f$ vanishes
Take a shallow layer of mean depth $H$ and gravity-wave speed $c=\sqrt{gH}$. Near the equator $f=\beta y$ with $\beta=2\Omega/a=2.29\times10^{-11}$ m⁻¹ s⁻¹. With $\phi=gh$:

$$u_t-\beta yv=-\phi_x,\qquad v_t+\beta yu=-\phi_y,\qquad\phi_t+c^2(u_x+v_y)=0.\tag{GC10.1}$$

> [!derivation] The natural units
> $\beta$ (m⁻¹ s⁻¹) and $c$ (m s⁻¹) combine to exactly one length and one time:
> $$\boxed{L_e=\sqrt{c/\beta},\qquad T_e=1/\sqrt{\beta c}}\tag{GC10.2}$$
> $L_e$ is the deformation radius $c/f$ evaluated *at its own distance*: setting $L=c/(\beta L)$ gives $L=L_e$. It is the **equatorial deformation radius**.

| Layer | $c$ | $L_e$ | $T_e$ |
|---|---|---|---|
| Troposphere, dry, deep | 50 m s⁻¹ | 1480 km (13°) | 0.34 d |
| Troposphere, with clouds | 15 m s⁻¹ | 810 km (7°) | 0.62 d |
| Ocean, upper layer | 2.7 m s⁻¹ | 340 km (3°) | 1.5 d |

> [!note] Why may a *layer* stand for an atmosphere?
> The equations of a stratified fluid separate into vertical patterns ("modes"), each obeying (GC10.1) with its own $c$ (Matsuno, §9). The first mode of the troposphere, with opposite winds below and aloft, is the one that heating by deep clouds excites. $c$ depends on the depth of the pattern and the stratification, $c\approx NH/\pi$. In regions of cloud, condensation offsets much of the cooling of rising air, the effective stability is smaller, and waves travel slower.

## 2. The wave that has no $v$
> [!derivation] Kelvin wave
> **1.** Set $v=0$. The first and third equations become $u_t=-\phi_x$, $\phi_t=-c^2u_x$: ordinary non-rotating waves, $\phi=\pm cu$, going east (+) or west (−) at speed $c$.
> **2.** The second equation is geostrophic balance: $\beta yu=-\phi_y=\mp cu_y$, with solution $u\propto e^{\mp y^2/2L_e^2}$.
> **3.** The westward one grows without limit away from the equator: reject it. Only one remains:
> $$\boxed{u=\frac\phi c=F(x-ct)\,e^{-y^2/2L_e^2}}\tag{GC10.3}$$
> It is **non-dispersive**, trapped, and goes **only east**.

> [!intuition] A coast without land
> A Kelvin wave runs along a coast, leaning on it, with the coast on its right in the Northern Hemisphere. At the equator, the northern half leans on the southern half, and each is the other's wall. That works only for eastward motion: then Coriolis pushes both halves *toward* the equator. For a westward current it would push them apart.

## 3. All the others
> [!derivation] Matsuno's equation
> **1.** Use units $L_e,T_e$; look for $e^{i(kx-\omega t)}$:
> $$-i\omega u-yv=-ik\phi,\quad-i\omega v+yu=-\phi_y,\quad-i\omega\phi+iku+v_y=0 .$$
> **2.** Solve the first and third for $u,\phi$ in terms of $v$ (allowed if $\omega\ne\pm k$) and insert into the second:
> $$\frac{\mathrm d^2v}{\mathrm dy^2}+\Big(\omega^2-k^2-\frac k\omega-y^2\Big)v=0 .\tag{GC10.4}$$
> **3.** This is Schrödinger's equation for the [[Harmonic Oscillator|quantum harmonic oscillator]]. Solutions that vanish far from the equator exist only if the bracketed constant is an odd integer:
> $$\boxed{\omega^2-k^2-\frac k\omega=2n+1,\qquad v=H_n(y)\,e^{-y^2/2},\quad n=0,1,2\dots}\tag{GC10.5}$$

The parabola of the quantum oscillator is here the *square of the Coriolis parameter*. The equator is a potential well, and the waves are its bound states.

> [!derivation] Reading the cubic
> Multiply by $\omega$: $\omega^3-(k^2+2n+1)\,\omega-k=0$, three roots.
> - **Two fast** ones: drop $k/\omega$: $\omega\approx\pm\sqrt{k^2+2n+1}$: **inertia–gravity waves**, east and west.
> - **One slow**: drop $\omega^2$: $\omega\approx-\dfrac{k}{k^2+2n+1}$: **equatorial Rossby waves**, westward. Long ones go at
> $$c_n=-\frac{c}{2n+1}:\quad-\tfrac c3,\ -\tfrac c5,\dots\tag{GC10.6}$$
> - **$n=0$ is special.** The cubic factorises: $(\omega+k)(\omega^2-k\omega-1)=0$. The root $\omega=-k$ is forbidden (step 2 divided by zero; the solution grows poleward). What remains is a single curve running from the gravity waves to the Rossby waves: the **mixed Rossby–gravity** (Yanai) wave.
> - **Kelvin** ($\omega=k$) obeys (GC10.5) formally with $n=-1$.

![[fig_gc10_equatorial.png|900]]
*Figure GC10.1. (a) Dispersion relation in units $1/L_e$, $1/T_e$. (b)–(d) Pressure (red high, blue low) and wind of the Kelvin wave ($k=0.7$), the Rossby wave $n=1$ ($|k|=0.7$) and the mixed Rossby–gravity wave ($|k|=1$). After Matsuno 1966, Figs. 3, 4, 7, 8; recomputed by `fig_gc10.py`, where every solution was put back into the three equations and the frequencies compared with those of a numerical matrix.*

**How to recognise them.**
- *Kelvin:* wind along the equator, in phase with pressure, no $v$.
- *Rossby $n=1$:* two highs or two lows side by side, astride the equator, with strong zonal wind between them.
- *Mixed:* flow *across* the equator; a high in one hemisphere faces a low in the other.

> [!pitfall] "At the equator nothing is balanced because $f=0$"
> The Rossby waves are nearly geostrophic even there. As $y\to0$ both $f$ and the pressure gradient vanish together, and the wind stays finite: $\beta u=-\phi_{yy}$. What fails is the clear **separation**: the mixed wave connects both families without a gap, so no filter can remove "the gravity waves" from tropical motion. This was Matsuno's practical message for weather prediction.

## 4. East fast, west slow
For long waves the only carriers of information are Kelvin (east, $c$) and Rossby (west, $c/3$ and slower).

> [!example] Worked example 1 · crossing the Pacific (15 000 km)
> - **Ocean**, $c=2.7$ m s⁻¹: Kelvin **64 days**; Rossby $n=1$ at 0.9 m s⁻¹ **193 days**. A disturbance sent west, reflected at Asia and returned as a Kelvin wave needs 6–9 months. This is the memory of the El Niño cycle (GC26).
> - **Atmosphere**, $c=15$ m s⁻¹: 12 days. For the ocean, the atmosphere is always in equilibrium.

> [!derivation] Reflection at the coasts
> At a *western* coast (Asia), arriving Rossby waves must turn into something with eastward group velocity: the **Kelvin wave**. At an *eastern* coast (America), an arriving Kelvin wave turns into **Rossby waves** $n=1,3,\dots$ and into coastal Kelvin waves running poleward along America. Mass that arrives must leave: if a boundary closes the equatorial guide, the depth of the thermocline there must adjust until incoming and outgoing transports cancel.

> [!connection] El Niño in one sentence of waves
> A burst of westerly wind in the western Pacific pushes the thermocline down and sends that signal east as a Kelvin wave; two months later the water off Peru is warmer.

## 5. Do they exist?
In the atmosphere the waves show themselves in cloud. If satellite cloud data along the equator are decomposed into zonal wavenumber and frequency, the variance collects along exactly these curves, with $c$ between about 12 and 25 m s⁻¹. (General knowledge; the original papers are not in the library.) Examples with $c=15$ m s⁻¹:
- Kelvin wave, zonal number 5: period 6.2 days.
- Mixed wave, zonal number 4: period 5.0 days, moving west at 23 m s⁻¹. "Easterly waves" of the western Pacific and their typhoons are partly of this kind.

One large signal does **not** lie on any curve: the Madden–Julian Oscillation, 30–60 days, eastward at 5 m s⁻¹. It is not a Matsuno wave, and needs its own chapter (GC14).

In the stratosphere Kelvin and mixed waves carry the momentum of the QBO (GC09). In the ocean, sea-level satellites watch Kelvin waves cross the Pacific.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Waves trapped at the equator
> The four families of Matsuno's waves, moving.
>
> **Try:** Start with the ocean and the Kelvin wave: 2.7 m/s eastward, 64 days across the Pacific. Switch to the Rossby wave n = 1 with a long wavelength: westward at just under a third of that speed. Then choose the mixed wave and shorten it: it slowly turns from a gravity wave into a Rossby wave.
>
> [▶ Open the tool in your browser](../../Assets/interactive/gc_equatorial_waves.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gc_equatorial_waves.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Going deeper I · The shape of an equatorial Rossby wave
§3 gives the frequencies. What does the wave *look like*, and why does it look like two whirls astride the equator?

> [!derivation] From $v$ to the full wave
> **1.** Units of (GC10.2). Waves $e^{i(kx-\omega t)}$. Use $q=\phi+u$ and $r=\phi-u$. Adding and subtracting the first and third equations:
> $$i(k-\omega)\,q+\left(\frac{d}{dy}-y\right)v=0,\qquad -i(k+\omega)\,r+\left(\frac{d}{dy}+y\right)v=0 .$$
> **2.** For $v$ of mode $n$ the solution is $v_n=D_n(y)=H_n(y)e^{-y^2/2}$. The two brackets are the *ladder operators* of the quantum oscillator: one turns $D_n$ into $-D_{n+1}$, the other into $2nD_{n-1}$.
> **3.** Hence
> $$q=\frac{D_{n+1}}{i(k-\omega)},\qquad r=\frac{2n\,D_{n-1}}{i(k+\omega)} .$$
> **4.** For $n=1$: $v\propto ye^{-y^2/2}$, zero *on* the equator and opposite on both sides; $u,\phi$ are combinations of $D_0$ and $D_2$: symmetric. Pressure has its extremes at about $1.5L_e$ north *and* south; between them, on the equator, the wind blows along the equator, strongest there.

So a low on each side, with common westerly wind in the middle: exactly the pair of cyclones seen west of El Niño's rain or of the MJO, and the birthplace of twin cyclones.

> [!example] Worked example 2 · periods to look for
> With $c=20$ m s⁻¹ ($L_e=940$ km, $T_e=0.54$ d):
> | Wave | wavenumber 1 | wavenumber 4 |
> |---|---|---|
> | Rossby $n=1$ | 70 days | 19 days |
> | mixed Rossby–gravity (west) | 3.7 | 4.6 |
> | inertia–gravity $n=1$ | about 2.0 | 1.8–2.0 |
>
> Between the slowest gravity wave and the fastest Rossby wave of $n=1$ (2.0 to 11.6 days) there is a **gap**: only Kelvin and mixed waves have periods there. The gap is why spectra of tropical clouds show separate ridges instead of a smear.

## Going deeper II · Why clouds slow a wave
> [!derivation] Effective stability
> **1.** In a dry wave rising air cools by $w\,\partial_z\theta$: this cooling makes the pressure that pushes back, and $c=NH/\pi$.
> **2.** In cloudy regions condensation heats in proportion to ascent. Let it replace a fraction $\alpha$ of the cooling. The net cooling is $(1-\alpha)w\,\partial_z\theta$, as if the stability were $N^2(1-\alpha)$.
> **3.** So
> $$c_\text{moist}=c_\text{dry}\sqrt{1-\alpha}.\tag{GC10.D1}$$
> To go from 50 to 15 m s⁻¹, $\alpha=1-(15/50)^2=0.91$.

Nine tenths of the cooling is compensated. This is a robust statement about the tropics: rising air is nearly neutral, everything depends on the small remainder. When $\alpha\to1$ the wave stands still; what then sets it in motion again is moisture itself. That is the entry to the Madden–Julian oscillation ([[GC14 The Madden-Julian Oscillation|GC14]]).

> [!pitfall] Phase speed is not group speed
> Long Rossby waves carry energy *west* at $c/(2n+1)$. Short ones ($k L_e>1$) have crests going west but energy going **east**. At a western coast incoming long waves must therefore leave as short, slow, eastward ones, which are easily destroyed by friction. This is, once more, the western boundary current ([[GC21 Wind-Driven Gyres - Sverdrup, Stommel, Munk|GC21]]): energy arrives quickly and leaves slowly, so it piles up.

> [!example] Worked example 3 · what one sees from an island
> A tide gauge at the Galápagos (90° W) records +10 cm two months after a burst of westerly wind near 160° E. Distance 12,000 km / 60 days = 2.3 m s⁻¹: a first-mode Kelvin wave. By isostasy with $g'/g\approx1/300$, 10 cm of sea level means about 30 m deeper thermocline. An observer with a ruler can see an El Niño coming.

## Going deeper III · Three things you can check in a tide-gauge record
Theory gave a set of possible waves. An ocean with one thermocline and $c=2.8$ m s⁻¹ makes sharp predictions, and R. K. Smith's lectures collect how they were confirmed.

> [!derivation] Prediction 1 · preferred periods in sea level
> **1.** Dispersion relation: $\dfrac{\omega^2}{c^2}-k^2-\dfrac{\beta k}\omega=\dfrac{(2n+1)\beta}{c}$.
> **2.** Inertia–gravity waves have *zero east–west group velocity* near $k=0$. Energy put in there does not leave. So the spectrum should have peaks at
> $$\omega_n=\sqrt{(2n+1)\,\beta c}.$$
> **3.** $c=2.8$ m s⁻¹: periods 5.2, 4.1, 3.4, 3.0 days for $n=1$ to 4.
> Observed at islands of the equatorial Pacific: peaks near **5½, 4 and 3 days**. Tide gauges had recorded the internal waves of the thermocline for decades before anybody knew what these wiggles were.

> [!derivation] Prediction 2 · a gap without waves
> **1.** For given $\omega$ the dispersion relation is a quadratic equation in $k$. Real solutions need $\dfrac{\beta^2}{4\omega^2}+\dfrac{\omega^2}{c^2}\ge\dfrac{(2n+1)\beta}{c}$.
> **2.** In units $\omega_*=\omega/\sqrt{\beta c}$: $\omega_*^2+\dfrac1{4\omega_*^2}\ge2n+1$. The limits are
> $$\boxed{\omega_*=\sqrt{\tfrac{n+1}2}\pm\sqrt{\tfrac n2}}\tag{GC10.B1}$$
> **3.** For $n=1$: 0.293 and 1.707. Rossby waves lie below the first, gravity waves above the second, nothing in between.
> **4.** Shortest Rossby period: 31 days in the ocean with $c=2.8$ m s⁻¹, 73 days for a slow second mode with $c=0.5$, 12 days in the air with $c=20$.

*What follows:* an ocean near the equator that is shaken by weather every ten days cannot answer with Rossby waves. The first Rossby response appears with forcing slower than a month. That is one reason why the ocean hears the Madden–Julian oscillation (GC14) and not ordinary storms.

## Going deeper IV · Trapped rays, slow energy, tilted phases
> [!derivation] Why do the waves not leave the equator?
> **1.** Treat a short wave as a ray. Its north–south wavenumber is $l^2=\dfrac{\omega^2}{c^2}-k^2-\dfrac{\beta k}{\omega}-\dfrac{\beta^2y^2}{c^2}$.
> **2.** Away from the equator the last term grows and $l^2$ falls. At $l=0$ the ray turns:
> $$y_c=\sqrt{2n+1}\;L_{eq},\qquad L_{eq}=\sqrt{c/\beta}.$$
> **3.** Between $\pm y_c$ the ray swings to and fro in a *sine curve* across the equator, like light in a glass fibre. In the ocean $L_{eq}=350$ km: for $n=1$ it turns at 600 km, 5½° from the equator.

**Energy goes east only slowly.** Long Rossby waves carry energy *west*, at $c/3=0.93$ m s⁻¹ for $n=1$. Short ones carry it *east*, but at most at $c/24$, one eighth of that, a mere 0.12 m s⁻¹: 4 years for the Pacific. *Consequence:* what a long wave brings to the western boundary returns east only as a Kelvin wave, or gets stuck in short waves and is dissipated there. This is the open-ocean version of the reason for western boundary currents (GC21).

> [!derivation] Reading the direction of energy from a balloon sounding
> **1.** A Kelvin wave with vertical wavenumber $m$ has $c=N/|m|$, thus $\omega=Nk/|m|$.
> **2.** Vertical phase speed $\omega/m$ and vertical group velocity $\partial\omega/\partial m=-\omega/m$ have **opposite signs**. Energy up means phase down.
> **3.** Fixed station: the warm phase appears first at the top and descends with time. In a section along the equator, phase lines tilt *eastward with height*.
> **4.** Observed: period 12–20 days, 30 m s⁻¹, vertical wavelength about 10 km. Check with $\lambda_z=2\pi c/N=2\pi\times30/0.02=9.4$ km. Phases come down: *the source is below*, in the clouds.

For the mixed Rossby–gravity wave: period 4–5 days, westward at about 20 m s⁻¹, zonal wavelength 10,000 km, vertical 6 km. It transports heat poleward, though this has nothing to do with a temperature gradient: it is the mark of upward travelling energy. The Kelvin wave has no $v$ and transports none. These two were found in stratospheric soundings of the 1960s, shortly after Matsuno had predicted them.

## Map of this chapter
> [!abstract] Connections
> **Builds on:** [[Rossby Wave]], [[Rossby Radius of Deformation]] · **Leads to:** [[GC11 The Gill Response and the Walker Circulation]], MJO (GC14), ENSO (GC26) · **Concepts:** [[Equatorial Kelvin Wave]], [[Equatorial Rossby Wave]], [[Mixed Rossby-Gravity Wave]] · **Across subjects:** [[Harmonic Oscillator|quantum harmonic oscillator]], wave guides, Hermite functions.

## Summary
> [!summary] Cheat sheet
> - $L_e=\sqrt{c/\beta}$: 7–13° in the air, 3° in the sea.
> - $\omega^2-k^2-k/\omega=2n+1$; $v=H_ne^{-y^2/2}$.
> - Kelvin: east, $c$, no dispersion. Long Rossby: west, $c/(2n+1)$. Mixed: $n=0$, joins both families.
> - Pacific: 2 months east, 6 months west.

## Practice
1. Show from (GC10.4) that waves of index $n$ are confined to $|y|<\sqrt{2n+1}\,L_e$.
2. How large is the gap in frequency between the slowest gravity wave and the fastest Rossby wave for $n=1$? In days for $c=2.7$ m s⁻¹?
3. Find the group velocity of a short Rossby wave. Which way does its energy go?
4. For which $k$ is the mixed wave's group velocity westward?
5. What is the uncertainty principle's analogue of $L_e$?

> [!example]- Solutions
> 1. The solution oscillates where $2n+1-y^2>0$ and decays beyond.
> 2. The slowest gravity wave has $\omega\approx1.71$; the Rossby maximum is 0.293 at $|k|=1.7$. Periods: $2\pi T_e/\omega$: 5.4 days and 32 days. Nothing with $n=1$ lies between.
> 3. $\omega\approx-1/k$ for large $|k|$, $\partial\omega/\partial k=1/k^2>0$: energy eastward (slowly), crests westward.
> 4. None: $\partial_k\big(\tfrac k2+\sqrt{\tfrac{k^2}4+1}\big)=\tfrac12+\tfrac{k/4}{\sqrt{k^2/4+1}}>0$ always. Energy goes east even when crests go west.
> 5. The ground state of the oscillator minimises $\Delta y\,\Delta l$; $L_e$ is the width at which the "kinetic" term $c^2/L^2$ equals the "potential" term $\beta^2L^2$.

### Longer problems
1. A Kelvin wave in the air ($c=20$ m s⁻¹) has zonal wavenumber 5. What is its period? And the ocean's first mode with wavelength 10,000 km?
2. Why is there no equatorial wave trapped at the equator on a planet that does not rotate? What happens to $L_e$ if rotation doubles?
3. A gravity wave of $n=1$ and a Rossby wave of $n=1$ start in the west at the same time, $k^*\to0$. Which direction does energy go?

> [!example]- Solutions to the longer problems
> **1.** $40000/5=8000$ km; $8\times10^6/20=4\times10^5$ s = 4.6 days. Ocean: $10^7/2.7=3.7\times10^6$ s = 43 days.
>
> **2.** $\beta=0$: $L_e=\infty$. Doubling: $\beta$ ×2, $L_e$ smaller by $\sqrt2$, $T_e$ shorter by $\sqrt2$, Kelvin speed unchanged.
>
> **3.** Rossby long wave: west with $c/3$. Inertia–gravity at $k\to0$: group speed $\partial\omega/\partial k=k/\omega+\dots\approx c/6$ eastward (from $\omega^3-(k^2+3)\omega-k=0$: $\omega'=\frac{1}{3\omega^2-3}=\frac16$ at $\omega^2=3$). Even at rest in phase the energy drifts.

### Problems on the book sections
1. How does the gap in (GC10.B1) change for large $n$?
2. Period of the slowest gravity wave of $n=2$ for $c=2.8$ m s⁻¹?

> [!example]- Solutions
> **1.** Its width $2\sqrt{n/2}$ grows. The lower limit $\sqrt{(n+1)/2}-\sqrt{n/2}\approx\frac1{2\sqrt{2n}}$ goes to zero: Rossby waves of high order become ever slower.
>
> **2.** $\omega_*=\sqrt{1.5}+1=2.22$; $T=2\pi\times1.45/2.22=4.1$ days. The same as at $k=0$, $\sqrt5=2.24$, to 1 %.

## Provenance
| Part | Source (read for this note) |
|---|---|
| §§1–3, §4 (wave types) | Matsuno 1966, *J. Meteor. Soc. Japan* 44, 25–43 (§§1–7, 9, 10) |
| Kelvin wave derivation, reflections, crossing times | standard; derived/computed here |
| §1 values of $c$, §5 | general knowledge, not sourced here |
| numbers, Figure | `scripts/fig_gc10.py` |
| *Going deeper* | own derivations of standard theory; numbers from `scripts/gc_deeper_numbers.py` or by hand; statements about the literature without a named, read source are general knowledge |
| *Longer problems* | own problems with round, illustrative numbers |
| Sea-level periods, shortest Rossby period, turning latitude, energy speeds, vertical tilt, observed Kelvin and mixed waves | R. K. Smith 2003, *Lectures on Tropical Meteorology*, ch. 5, pp. 77–93; periods and speeds recomputed here, `scripts/gc_book_numbers.py` |

Sign convention: Matsuno writes $e^{i\omega t+ikx}$; I use $e^{i(kx-\omega t)}$, so his $\omega$ is minus mine.
