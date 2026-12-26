---
title: Wave Shoaling and Refraction
aliases: [Snell's law for water waves, shoaling coefficient, Green's law, wave breaking]
subject: waves
type: concept
status: draft
scope: [extra-beyond]
tags: [subject/waves, type/concept, extra/beyond, src/own-notes, status/draft]
---
# Wave Shoaling and Refraction

> [!definition] Shoaling and refraction
> - Shoaling is the change in wave height as depth changes. Refraction is the turning of propagation as wave speed varies horizontally.
> - The angle $\alpha$ is measured from the normal to parallel depth contours.

> [!result] Linear ray model and breaking estimate
> - Refraction: $\sin\alpha/C=$ const along a ray. Shoaling: $H/H_0=K_sK_r$, $K_s=\sqrt{C_{g0}/C_g}$, $K_r=\sqrt{b_0/b}$; shallow-water Green's law $H\propto h^{-1/4}$.
> - Breaking at $H\approx0.78h$.
> - Example: $T=12$ s, 2 m, $30^\circ$: $H$ dips to 1.8 m at 20-50 m depth then grows; breaks at $h_b=3.2$ m, $H_b=2.5$ m, $\alpha_b=8.5^\circ$.
> - Rays focus on headlands, defocus over canyons.

> [!intuition] In one picture
> A wave slows as the water shoals, its crests turn to face the shore, its height rises until it breaks.

> [!pitfall] Pitfall
> Shoaling coefficients below 1 occur at intermediate depths where $C_g$ exceeds its deep-water value.

Used in: [[LS26 Sea Level and Ocean Waves]]. Related: [[Water Wave Dispersion]] · [[Wave Energy and Power]].

<span class="scope-extra-beyond">extra · beyond</span> *Worked derivation for the wave model in [[LS26 Sea Level and Ocean Waves]].*

> [!derivation]+ Why a slower nearshore group can have a taller wave
> **1. Draw a ray tube.** Let two neighbouring rays bound a strip of width $b$, measured perpendicular to propagation.
>
> - With steady forcing and negligible dissipation, the energy crossing one strip end must leave through the other.
> - Hence $bEC_g=b_0E_0C_{g0}$.
>
> **2. Solve for height.** Linear wave energy is proportional to $H^2$, so
>
> $$
> H/H_0=\sqrt{b_0/b}\sqrt{C_{g0}/C_g}.
> $$
>
> - Ray convergence changes the first factor. A decreasing group speed changes the second because energy stays longer in the same strip.
>
> **3. Check the shallow-water limit.** For parallel rays with constant width and $C_g=\sqrt{gh}$, one obtains $H\propto h^{-1/4}$.
>
> - Reducing depth by a factor of sixteen doubles height within the model. Breaking and appreciable reflection invalidate the lossless ray-tube assumption before that trend can be continued to zero depth.

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[CL07 Optical Properties of the Atmosphere]] (Climate): the same Snell law for light
- [[Longshore Drift]] (Landscapes): the breaker angle $\alpha_b$ is the input to the drift
- [[Rossby Wave Source]] (Climate): stationary Rossby rays bend towards larger $K_s$ just as water waves bend towards slower phase speed: both follow Snell's law with a conserved wavenumber.
