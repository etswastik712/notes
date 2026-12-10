---
title: Wave Energy and Power
aliases: [wave energy density, wave power, energy flux of water waves]
subject: waves
type: concept
status: draft
scope: [extra-beyond]
tags: [subject/waves, type/concept, extra/beyond, src/own-notes, status/draft]
---
# Wave Energy and Power

> [!definition] Energy density and energy flux
> - $E$ measures wave energy per horizontal surface area. $P$ measures wave energy crossing a line per unit crest length per unit time.
> - The height $H$ is twice the amplitude $a$ of a sinusoid.

> [!result] Linear wave energy and transport
> $E=\rho gH^2/8$ ($\rho gH^2/16$ potential, equal kinetic); flux $P=EC_g$, deep water $P=\rho g^2H^2T/32\pi$: $H=2$ m, $T=10$ s: 39 kW per metre of crest; 8 m, 14 s: 879 kW/m. For a Rayleigh sea $H_{1/3}=2\sigma=1.416H_{rms}$ and the largest fraction $q$ of waves carries $q(1+\ln1/q)$ of the energy (10% $\to$ 33%).

> [!intuition] In one picture
> A water wave carries energy in the motion of its water; the energy per square metre goes as the square of the height, and the power as height squared times period.

> [!pitfall] Pitfall
> Power per metre of crest is not power per metre of coast unless the crest is parallel to the shore.

Used in: [[LS26 Sea Level and Ocean Waves]], [[LS27 Coasts Beaches Deltas and Rocky Shores]]. Related: [[Water Wave Dispersion]] · [[Wave Shoaling and Refraction]].

<span class="scope-extra-beyond">extra · beyond</span> *Worked derivation for the wave model in [[LS26 Sea Level and Ocean Waves]].*

> [!derivation]+ Why doubling wave height quadruples transported energy
> **1. Lift a column.** Raising the surface from zero to $\eta$ changes gravitational potential energy per horizontal area by $\int_0^\eta\rho g z\,dz=\rho g\eta^2/2$. Averaging $\eta=a\cos(kx-\omega t)$ over a period gives
>
> $$
> \langle E_{\rm pot}\rangle=\rho g a^2/4.
> $$
>
> **2. Account for moving water.** Each normal mode of the linear wave is a harmonic oscillator.
>
> - Its cycle-averaged kinetic and potential energies agree because its velocity is shifted by a quarter period and $\langle\sin^2\rangle=\langle\cos^2\rangle$.
> - The total is twice the potential contribution, or $\rho gH^2/8$.
>
> **3. Follow a wave packet.** In time $dt$ a packet moving normally past a line sweeps area $C_g\,dt$ per unit crest length.
>
> - Its energy per time is therefore $EC_g$. Units are joules per square metre times metres per second, or watts per metre.
> - For an oblique crossing use the normal component of the group velocity.

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Longshore Drift]] (Landscapes): the shore-parallel part of $P$ drives the sand
- [[Normal Distribution]] (Probability): a Rayleigh sea is the envelope of a Gaussian narrow-band process
