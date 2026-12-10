---
title: Water Wave Dispersion
aliases: [gravity wave dispersion, deep-water and shallow-water waves, swell dispersion]
subject: waves
type: concept
status: draft
scope: [extra-beyond]
tags: [subject/waves, type/concept, extra/beyond, src/own-notes, status/draft]
---
# Water Wave Dispersion

> [!definition] Phase and group velocity
> - The phase speed follows one crest, $C=\omega/k$. The group speed follows the envelope of nearby wave numbers, $C_g=d\omega/dk$.
> - Here $k=2\pi/\lambda$, $\omega=2\pi/T$ and $h$ is the undisturbed water depth.

> [!model] Linear surface gravity waves
> - $\omega^2=gk\tanh kh$. Deep ($kh\gg1$): $C=\sqrt{g/k}=gT/2\pi$ (20 s: 31 m/s, $\lambda=625$ m). Shallow ($kh\ll1$): $C=\sqrt{gh}$ (4 km ocean: 198 m/s; tsunami).
> - Group velocity $C_g=nC$, $n=\tfrac12(1+2kh/\sinh2kh)$: $\tfrac12$ deep, $1$ shallow. Swell from a storm distance $D$ arrives with period $T(t)=4\pi D/gt$.

> [!intuition] In one picture
> Long surface waves outrun short ones in deep water, but in shallow water the depth alone sets the speed.

> [!pitfall] Pitfall
> The result below assumes a flat impermeable bed, negligible surface tension, small wave slope and incompressible, inviscid, irrotational flow.
>
> Energy and wave groups move at $C_g$, not at $C$: a 20 s swell crosses 8000 km in 6 days, not 3.

Used in: [[LS26 Sea Level and Ocean Waves]]. Related: [[Wave Energy and Power]] · [[Wave Shoaling and Refraction]].

<span class="scope-extra-beyond">extra · beyond</span> *Worked derivation for the wave model in [[LS26 Sea Level and Ocean Waves]].*

> [!derivation]+ Why a hyperbolic tangent knows the depth
> **1. Solve for motion below the surface.** Let $z=0$ be the mean surface, $z=-h$ the bed and $\mathbf v=\nabla\phi$. Incompressibility gives $\nabla^2\phi=0$. A travelling pattern $\phi=F(z)e^{i(kx-\omega t)}$ therefore satisfies $F''=k^2F$.
>
> No flow through the bottom sets $F'(-h)=0$. Solve the vertical equation in a basis centred at the bed. The two independent solutions are exponential combinations:
> $$
> \begin{aligned}
> F(z)&=A\cosh[k(z+h)]+B\sinh[k(z+h)],\\
> F'(z)&=kA\sinh[k(z+h)]+kB\cosh[k(z+h)],\\
> F'(-h)&=kB=0 \quad\Longrightarrow\quad B=0\quad(k>0),\\
> F'(0)/F(0)&=kA\sinh(kh)/(A\cosh(kh))=k\tanh(kh).
> \end{aligned}
> $$
> The impermeable bed has removed one independent solution. The remaining slope divided by the amplitude is the quantity the surface condition will measure.
>
> **2. Let the surface travel with the water.** If $\eta$ is its small height, $\partial_t\eta=\partial_z\phi$ at $z=0$.
>
> - The surface pressure stays atmospheric, so linearised Bernoulli gives $\partial_t\phi+g\eta=0$ there. Differentiate the latter in time and insert the kinematic condition to get $\partial_t^2\phi+g\partial_z\phi=0$.
>
> **3. Read off the frequency.** For the travelling mode this gives
>
> $$
> \begin{aligned}
> \omega^2&=gF'(0)/F(0)\\
> &=gk\tanh(kh)
> \end{aligned}.
> $$
>
> - In deep water the derivative-to-value ratio becomes $k$, independent of the bed. In shallow water $\tanh(kh)\simeq kh$ gives $\omega\simeq k\sqrt{gh}$ and both speeds agree.
> - These two limits explain why depth matters only when the motion samples the bed.

## Linked from
```dataview
LIST FROM [[]] AND -#type/moc SORT file.name ASC
```

## Across subjects
- [[Dispersion Relation]] and [[Phase and Group Velocity]] (Foundations): the general theory; here the dispersion relation is $\omega^2=gk\tanh kh$
- [[Fourier Transform and Wave Packets]] (Quantum Mechanics): a wave packet's group velocity $d\omega/dk$ and its dispersive spreading are the same mathematics
- [[Gaussian Wave Packet]] (Quantum Mechanics): a localised packet of water waves spreads by dispersion exactly as a free-particle packet does, with the deep-water $\omega\propto\sqrt k$ in place of $\omega\propto k^2$.
