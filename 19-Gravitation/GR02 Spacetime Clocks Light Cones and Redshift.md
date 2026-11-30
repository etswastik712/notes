---
title: "GR02 Spacetime Clocks Light Cones and Redshift"
subject: gravitation
type: chapter
chapter: 2
part: "I · Foundations"
depth: "GR I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR01 Newtonian Gravity Tides and Free Fall]]","[[ED11 Relativistic Electrodynamics]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR02 Spacetime Clocks Light Cones and Redshift

◀ [[GR01 Newtonian Gravity Tides and Free Fall]] · [[Gravitation - Course Map]] · [[GR03 Geodesics Curvature and Geodesic Deviation]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Spacetime interval, light cones, proper time, inertial motion, accelerated frames and weak-field gravitational redshift.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Draw the light cone through an event and classify causal separations.
> - Calculate proper time along two different worldlines.
> - Extract a clock rate from a static metric and estimate the weak-field redshift.

## Events, intervals and cones

<span class="scope-extra-book">extra · book</span> *Schutz chs. 1–2; Carroll `1, 4; Avtar geom.metric-tensor*

GR uses signature $(-+++)$ in this vault and coordinates $x^0=ct$. The metric is Minkowski in inertial Cartesian coordinates:
$$
ds^2=-c^2dt^2+dx^2+dy^2+dz^2.
$$
A boost in the $x$ direction has $ct'=\gamma(ct-\beta x)$ and $x'=\gamma(x-\beta ct)$, with $\beta=v/c$ and $\gamma=(1-\beta^2)^{-1/2}$. Squaring and subtracting cancels the mixed terms, and $\gamma^2(1-\beta^2)=1$. Intervals survive the change of coordinates. Time and length individually depend on the observer's clock network.

If $ds^2<0$ the separation is timelike. A sufficiently slow physical traveller can connect the events. For $ds^2=0$ the separation is null and a light ray in flat vacuum can join them. For $ds^2>0$ it is spacelike. Boosts can reverse the time order of spacelike events because $c\Delta t / \Delta x$ lies within $(-1,1)$ along their separation. Timelike future and past remain consistent for properly time-oriented observers.

![[fig_gr02_cones.png|680]]
*The shaded future and past cones use light-seconds and seconds. The sloped worldline represents travel at $0.6c$. Its accumulated proper time is smaller than coordinate time.*

> [!intuition] Treat a clock as a measuring tape along a worldline
> An event is a point. A trajectory is a curve through those points. A moving clock measures the spacetime length along its own curve. Two clocks can leave and meet at the same events after accumulating different times.

## Proper time and trajectories

<span class="scope-extra-book">extra · book</span> *Schutz chs. 1–2; Carroll `1, 4; Avtar geom.metric-tensor*

For timelike motion $d\tau=\sqrt{-ds^2}/c=dt\sqrt{1-v(t)^2/c^2}$ in flat inertial coordinates. Integrate over the actual trajectory. Its four-velocity $U^\mu=dx^\mu/d\tau$ satisfies $U^\mu U_\mu=-c^2$, and $p^\mu=mU^\mu$ gives $p^\mu p_\mu=-m^2c^2$. In QFT and NPP the opposite metric sign gives $p^2=+m^2$ in natural units. Measurable masses and clock rates agree after translating conventions.

> [!example] Clock comparison with a turn · 🔵 Extra beyond
> An inertial observer sees a spacecraft travel away for $5\,\mathrm s$ at $0.6c$ and back for $5\,\mathrm s$ at the same speed. Each moving segment contributes $5\sqrt{1-0.6^2}=4\,\mathrm s$ of proper time. The spacecraft clock reads $8\,\mathrm s$ on reunion, versus $10\,\mathrm s$ on the inertial clock. The instantaneous turnaround idealises a short acceleration. The calculation integrates both worldlines between the same endpoints.

For null motion use an affine parameter instead of proper time. A nonzero tangent with zero norm is possible in an indefinite metric. A massive observer measures a photon's energy by $E_{\rm obs}=-p_\mu U^\mu$. With the opposite signature in NPP, use the corresponding sign reversal.

> [!pitfall] A pair of events has an invariant separation
> Proper time along a chosen timelike curve includes which path was taken. Equating it to the interval between only the endpoints assumes inertial travel in flat spacetime.

## Redshift and clocks at rest

<span class="scope-extra-book">extra · book</span> *Schutz chs. 1–2; Carroll `1, 4; Avtar geom.metric-tensor*

In a static spacetime write the time part as $ds^2=-N(\mathbf x)^2c^2dt^2+\cdots$ where $N>0$ is the lapse in these coordinates. A stationary clock satisfies $d\tau=Ndt$. Successive wave crests from a stationary emitter span the same coordinate time interval at a stationary receiver because the metric is time independent. Thus $\nu_{\rm rec}/\nu_{\rm em}=N_{\rm em}/N_{\rm rec}$. Equivalently the photon's Killing energy is conserved and locally measured energy is that conserved quantity divided by $N$.

For a weak static potential $\Phi$, $N=\sqrt{1+2\Phi/c^2}\simeq1+\Phi/c^2$. Define $\Delta\Phi=\Phi_{\rm rec}-\Phi_{\rm em}$. To leading order
$$
\frac{\nu_{\rm rec}-\nu_{\rm em}}{\nu_{\rm em}}\simeq-\frac{\Delta\Phi}{c^2}.
$$
A photon emitted lower and received higher is redshifted with respect to the receiver's local reference. Two stationary clocks with the same proper frequency tick at different rates relative to the common static time.

> [!intuition] Think of an accelerating lift
> During light's travel from floor to ceiling, an upward-accelerating receiver acquires a little upward velocity away from the emission point. The first-order Doppler factor is $1-ah/c^2$. This anticipates the static weak-field shift for height $h$ and upward support acceleration $a$.

> [!example] Ten metres of height · 🔵 Extra beyond
> With $g=9.81\,\mathrm{m\,s^{-2}}$ and $h=10\,\mathrm m$, $\Delta\Phi/c^2=1.09\times10^{-15}$. For clocks kept at these heights for $86400\,\mathrm s$, the upper clock accumulates about $94\,\mathrm{ps}$ more time. Uniform gravity, fixed height and no relative motion are the assumptions.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Light cones and two elapsed times
> Draw an outbound and inbound worldline and compare the elapsed proper time with the inertial observer's clock.
>
> ![[gr_clock.png|720]]
>
> **Try:** At speed 0.60c, the traveller accumulates 8 s while the inertial observer accumulates 10 s. Compare with speed zero.
>
> [▶ Open the tool in your browser](../Assets/interactive/gr_clock.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gr_clock.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Interval"] --> B["Light cones and causal order"]
  A --> C["Proper time"]
  C --> D["Four-velocity"]
  F["Static metric lapse"] --> C
  F --> E["Redshift"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The metric classifies tangent directions and measures elapsed proper time. A static lapse compares stationary clock rates, and $\nu_{\rm rec}/\nu_{\rm em}=N_{\rm em}/N_{\rm rec}$. The small-field approximation connects lapse to the Newtonian potential.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. In units where $c=1$, classify $(\Delta t,\Delta x)=(3,4)$ and $(5,3)$.
2. What sign does the stationary redshift have for a pulse moving downward near Earth?
3. Compare the proper time of a resting clock and one moving at $0.8c$ during $5\,\mathrm s$ of lab time.

> [!example]- Solutions
> 1. $ds^2=7$ is spacelike. $ds^2=-16$ is timelike.
> 2. $\Delta\Phi<0$ so the higher emitter's pulse is blueshifted at the lower receiver.
> 3. The resting clock reads $5\,\mathrm s$. The moving clock reads $3\,\mathrm s$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]], chs. 1–2, spacetime diagrams, interval and four-momentum.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]], `1, 4, proper time and equivalence-principle redshift.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/tensors.pdf#page=9|Avtar, The metric tensor (geom.metric-tensor), PDF p. 9]]. The GR metric has Lorentzian signature.

