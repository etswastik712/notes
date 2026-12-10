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

> [!intuition] Starting point
> - An event is one place at one time. A coordinate time is a label assigned by a clock network, while proper time is what a carried clock reads between meetings.
> - We use signature $(-+++)$, so the squared interval along a massive clock is negative. The invariant elapsed time itself is positive.

> [!key] After this chapter you can
> - Draw the light cone through an event and classify causal separations.
> - Calculate proper time along two different worldlines.
> - Extract a clock rate from a static metric and estimate the weak-field redshift.

> [!definition] Definition · Event, interval and proper time
> - An event is a point in spacetime. The metric measures the squared interval between infinitesimally separated events.
> - Proper time is elapsed time read along a timelike clock's own trajectory.

> [!postulate] Postulate · Local inertial frames
> Identically calibrated inertial observers obtain the same local vacuum speed of light. Use identical length and time units and Einstein synchronisation to construct a standard boost.

## Events, intervals and cones

<span class="scope-extra-book">extra · book</span> *Schutz chs. 1–2; Carroll §1, 4; Avtar geom.metric-tensor*

GR uses signature $(-+++)$ in this vault and coordinates $x^0=ct$. The metric is Minkowski in inertial Cartesian coordinates:
$$
ds^2=-c^2dt^2+dx^2+dy^2+dz^2.
$$
- A boost in the $x$ direction has $ct'=\gamma(ct-\beta x)$ and $x'=\gamma(x-\beta ct)$, with $\beta=v/c$ and $\gamma=(1-\beta^2)^{-1/2}$.
- Squaring and subtracting cancels the mixed terms, and $\gamma^2(1-\beta^2)=1$. Intervals survive the change of coordinates.
- Time and length individually depend on the observer's clock network.

- If $ds^2<0$ the separation is timelike. A sufficiently slow physical traveller can connect the events. For $ds^2=0$ the separation is null and a light ray in flat vacuum can join them.
- For $ds^2>0$ it is spacelike. Boosts can reverse the time order of spacelike events because $c\Delta t / \Delta x$ lies within $(-1,1)$ along their separation.
- Timelike future and past remain consistent for properly time-oriented observers.

![[fig_gr02_cones.png|680]]
*The shaded future and past cones use light-seconds and seconds. The sloped worldline represents travel at $0.6c$. Its accumulated proper time is smaller than coordinate time.*

> [!intuition] Treat a clock as a measuring tape along a worldline
> - An event is a point. A trajectory is a curve through those points. A moving clock measures the spacetime length along its own curve.
> - Two clocks can leave and meet at the same events after accumulating different times.

### Build and read a spacetime diagram

> [!derivation]+ Construct the axes from the boost
> **1.** Use horizontal $x$ in light-seconds and vertical $t$ in seconds. A light ray has slope $\pm1$ in these units.
>
> **2.** The origin and a point $(t,x)$ determine the signed interval $-t^2+x^2$. Hyperbolae of constant negative interval lie in the time cones. Hyperbolae of constant positive interval lie outside. For $c=1$, substitute $t'=\gamma(t-\beta x)$ and $x'=\gamma(x-\beta t)$. Track the mixed term explicitly:
> $$
> \begin{aligned}
> -t'^2+x'^2
> &=\gamma^2[-t^2+2\beta tx-\beta^2x^2+x^2-2\beta tx+\beta^2t^2]\\
> &=\gamma^2(1-\beta^2)(-t^2+x^2)=-t^2+x^2 .
> \end{aligned}
> $$
> Thus the coordinates of an event can move along a constant-interval hyperbola under a boost.
>
> **3.** For a frame moving at $+\beta$, the new time axis is $x=\beta t$ because $x'=0$ there. Its simultaneity axis is $t=\beta x$ because $t'=0$ there.
>
> **4.** Both axes tilt toward the positive-going light ray.

> [!derivation] Derivation · Find a boost where two spacelike events are simultaneous
> **1.** If $\Delta x\ne0$, the boosted time difference is $\Delta t'=\gamma(\Delta t-\beta\Delta x/c)$.
>
> **2.** Set $\beta=c\Delta t/\Delta x$.
>
> - This is physically allowed exactly when $|c\Delta t|<|\Delta x|$.
> - Choosing a somewhat larger or smaller admissible $\beta$ changes the sign of $\Delta t'$ without enabling any causal influence between the events.
>
> **3.** For timelike separation the required speed would exceed $c$.

> [!example] An interval check in both frames · 🔵 Extra beyond
> - For $\Delta t=3$ s and $\Delta x=4$ light-seconds, choose $\beta=0.75$. Then $\Delta t'=0$ and $\Delta x'=\gamma(4-0.75\cdot3)\simeq2.646$ light-seconds.
> - Its square is $7$, equal to $4^2-3^2$. If you instead choose $\beta=0.9$, the transformed time difference is negative.

### Construct a boost with two light pulses and one clock

<span class="scope-extra-book">extra · book</span> *Deriving the standard inertial-coordinate transformation*

> [!proposition] Proposition · Lorentz boost from light-clock synchronisation
> For inertial frames with spatial homogeneity, isotropy, reciprocity and invariant light speed, a boost preserves the interval and fixes the rate of a moving clock.

> [!derivation]+ Derivation · Lorentz boost from light-clock synchronisation
>
> **1. Use both light rays to constrain the linear map.**
>
> Suppose two inertial observers choose parallel $x$ axes and set their origins and clocks to zero at their meeting. Use clocks synchronised with light in each frame.
>
> Homogeneity of space and time makes the transformation between inertial displacement coordinates linear. The moving origin follows $x=vt$, so $x'=A(v)(x-vt)$. Write the unknown time coordinate as $t'=B(v)t+D(v)x$.
>
> The physical input is that each observer measures the same vacuum light speed in both directions. Apply that statement first to $x=ct$, then to $x=-ct$:
> $$
> A(c-v)=c(B+Dc),\qquad A(-c-v)=-c(B-Dc).
> $$
>
> **2. Use reciprocity to fix the remaining scale.**
>
> - Taking the difference fixes $B=A$ and the sum gives $D=-Av/c^2$. By reciprocity the inverse transformation uses velocity $-v$, and spatial reflection gives the same scale $A(-v)=A(v)$.
> - Compose the two spatial transformations. The coefficient of $x$ is $A^2(1-v^2/c^2)$ and must equal one. Continuity at $v=0$ selects $A=\gamma=(1-v^2/c^2)^{-1/2}$, the positive root.
>
> **3. Prove interval invariance.**
>
> - Substitute these expressions in $-c^2t'^2+x'^2$. The two cross terms cancel and the common factor $\gamma^2(1-v^2/c^2)$ is one, leaving $-c^2t^2+x^2$.
> - Transverse coordinates remain fixed in the standard configuration. This is the invariant interval.
>
> **4. Identify what a carried clock measures.**
>
> - To connect it to a real clock, take two neighbouring events at the clock's rest position. In that frame the spatial difference is zero and the interval is $-c^2d\tau^2$.
> - Its invariance gives the proper-time rule used below, including the sign of the square root for a future-directed clock.

> [!example] The distant-clock term matters · 🔵 Extra beyond
> - Two flashes in the lab occur simultaneously $300$ m apart along $+x$.
> - A frame moving at $0.6c$ obtains
>
>   $$
>   \Delta t'=-1.25(0.6)(300\,\mathrm m)/c\simeq-0.75\,\mu\mathrm s.
>   $$
> - The negative sign specifies which flash that frame dates first. The flashes are spacelike, so exchanging their time order permits no exchange of a causal signal.

- Constancy of the local light speed and equivalence of inertial frames are postulates. The calculation derives their consequences for coordinates.
- Clock mechanisms and an experimental proof of local Lorentz symmetry are outside this construction.

## Proper time and trajectories

<span class="scope-extra-book">extra · book</span> *Schutz chs. 1–2; Carroll §1, 4; Avtar geom.metric-tensor*

- For timelike motion $d\tau=\sqrt{-ds^2}/c=dt\sqrt{1-v(t)^2/c^2}$ in flat inertial coordinates. Integrate over the actual trajectory.
- Its four-velocity $U^\mu=dx^\mu/d\tau$ satisfies $U^\mu U_\mu=-c^2$, and $p^\mu=mU^\mu$ gives $p^\mu p_\mu=-m^2c^2$.
- In QFT and NPP the opposite metric sign gives $p^2=+m^2$ in natural units. Measurable masses and clock rates agree after translating conventions.

> [!example] Clock comparison with a turn · 🔵 Extra beyond
> - An inertial observer sees a spacecraft travel away for $5\,\mathrm s$ at $0.6c$ and back for $5\,\mathrm s$ at the same speed.
> - Each moving segment contributes $5\sqrt{1-0.6^2}=4\,\mathrm s$ of proper time. The spacecraft clock reads $8\,\mathrm s$ on reunion, versus $10\,\mathrm s$ on the inertial clock.
> - The instantaneous turnaround idealises a short acceleration. The calculation integrates both worldlines between the same endpoints.

- For null motion use an affine parameter instead of proper time. A nonzero tangent with zero norm is possible in an indefinite metric.
- A massive observer measures a photon's energy by $E_{\rm obs}=-p_\mu U^\mu$. With the opposite signature in NPP, use the corresponding sign reversal.

> [!pitfall] A pair of events has an invariant separation
> Proper time along a chosen timelike curve includes which path was taken. Equating it to the interval between only the endpoints assumes inertial travel in flat spacetime.

### Work out the clock arithmetic with a real comparison protocol

> [!derivation] Derivation
> **1.** The inertial clock's elapsed time and the travel clock's elapsed time are directly comparable at reunion.
>
> - During the outward leg the traveller uses a different line of simultaneity to assign a time to the distant Earth clock; after turnaround the line is different again.
> - To see the bookkeeping, let $c=1$ and set the turnaround at $(t,x)=(5,3)$. Outbound Earth simultaneity at $x=0$ solves $t-0.6x=5-0.6(3)$, giving $3.2$ s. Inbound it solves $t+0.6x=5+0.6(3)$, giving $6.8$ s.
>
> **2.** The leap is a change in distant time assignment.
>
> **3.** Both clocks evolve continuously.

> [!intuition] The reunion compares one pair of clocks in one place
> - Each inertial leg can report a slower moving clock using its own synchronised grid. After turnaround the traveller switches grids.
> - Compute proper time along both full paths or compare the clocks at one shared final event. Both routes remove the ambiguity of assigning a distant simultaneous reading.

> [!derivation] Derivation · Show the inertial path maximises elapsed proper time in this setting
> **1.** In flat spacetime at fixed endpoints, $\int_0^T\mathbf v(t)\,dt$ is fixed.
>
> **2.** The function $f(\mathbf v)=\sqrt{1-|\mathbf v|^2/c^2}$ is strictly concave on $|\mathbf v|<c$. Averaging gives
>
> $$
> \tau/T=\langle f(\mathbf v)\rangle\le f(\langle\mathbf v\rangle),
> $$
>
> with equality for constant $\mathbf v$.
>
> **3.** Thus the result compares any timelike paths with those endpoints in flat spacetime. Curved spacetimes require the geodesic analysis and can have several timelike geodesics between events.

### Measured energy is a projection

- For a photon moving along $+x$, write $p^\mu=(E/c,E/c,0,0)$ in inertial coordinates. An observer moving along $+x$ has $U^\mu=\gamma(c,v,0,0)$.
- Then

  $$
  \begin{aligned}
  -p_\mu U^\mu&=\gamma(1-\beta)E\\
  &=E\sqrt{(1-\beta)/(1+\beta)}
  \end{aligned}.
  $$
- For $\beta=0.6$ the observer measures half the frequency.
- This Doppler factor follows from the dot product and remains a sound calculation even when coordinates in a later GR problem are unfamiliar.

## Redshift and clocks at rest

<span class="scope-extra-book">extra · book</span> *Schutz chs. 1–2; Carroll §1, 4; Avtar geom.metric-tensor*

- In a static spacetime write the time part as $ds^2=-N(\mathbf x)^2c^2dt^2+\cdots$ where $N>0$ is the lapse in these coordinates.
- A stationary clock satisfies $d\tau=Ndt$.
- Successive wave crests from a stationary emitter span the same coordinate time interval at a stationary receiver because the metric is time independent.
- Thus

  $$
  \nu_{\rm rec}/\nu_{\rm em}=N_{\rm em}/N_{\rm rec}.
  $$
- Equivalently the photon's Killing energy is conserved and locally measured energy is that conserved quantity divided by $N$.

For a weak static potential $\Phi$, $N=\sqrt{1+2\Phi/c^2}\simeq1+\Phi/c^2$. Define $\Delta\Phi=\Phi_{\rm rec}-\Phi_{\rm em}$. To leading order
$$
\frac{\nu_{\rm rec}-\nu_{\rm em}}{\nu_{\rm em}}\simeq-\frac{\Delta\Phi}{c^2}.
$$
A photon emitted lower and received higher is redshifted with respect to the receiver's local reference. Two stationary clocks with the same proper frequency tick at different rates relative to the common static time.

> [!intuition] Think of an accelerating lift
> - During light's travel from floor to ceiling, an upward-accelerating receiver acquires a little upward velocity away from the emission point.
> - The first-order Doppler factor is $1-ah/c^2$. This anticipates the static weak-field shift for height $h$ and upward support acceleration $a$.

> [!example] Ten metres of height · 🔵 Extra beyond
> - With $g=9.81\,\mathrm{m\,s^{-2}}$ and $h=10\,\mathrm m$, $\Delta\Phi/c^2=1.09\times10^{-15}$. For clocks kept at these heights for $86400\,\mathrm s$, the upper clock accumulates about $94\,\mathrm{ps}$ more time.
> - Uniform gravity, fixed height and no relative motion are the assumptions.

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

### Verify the redshift sign by a second route

<span class="scope-extra-book">extra · book</span> *Static clocks and energy measurements. The geodesic action is developed in [[GR03 Geodesics Curvature and Geodesic Deviation]].*

> [!definition] What the clock measures
> - The local photon energy measured by an observer of four-velocity $U$ is
>
>   $$
>   \begin{aligned}
>   E_{\rm obs}&=-p_\mu U^\mu\\
>   &=h\nu_{\rm obs}
>   \end{aligned}.
>   $$
> - It is a local projection. Comparing two observers requires finding something that stays constant along the ray connecting them.

> [!derivation]+ Use one conserved quantity and two local energy measurements
> **1. Derive the conserved momentum.** Use coordinates $(t,\mathbf x)$ in a static region, and an affine parameter $s$ chosen so $p^\mu=dx^\mu/ds$ is the photon four-momentum. A dot means $d/ds$. For the geodesic Lagrangian $L=g_{\mu\nu}\dot x^\mu\dot x^\nu/2$, symmetry of $g_{\mu\nu}$ gives
> $$
> \begin{aligned}
> \frac{\partial L}{\partial\dot t}
> &=\tfrac12g_{\mu\nu}(\delta^\mu_t\dot x^\nu+\dot x^\mu\delta^\nu_t)
> =g_{t\nu}\dot x^\nu=p_t,\\
> \frac{dp_t}{ds}&=\frac{\partial L}{\partial t}
> =\tfrac12(\partial_tg_{\mu\nu})\dot x^\mu\dot x^\nu=0 .
> \end{aligned}
> $$
> - Time independence makes this coordinate cyclic. Impose the null condition on the resulting trajectory after the variation.
> - Write $\mathcal E=-p_t>0$ for the conserved Killing energy of the future-directed ray.
>
> **2. Construct a clock at rest.** For a clock held at fixed spatial coordinates the time part of the static metric gives
> $$
> -c^2d\tau^2=-N^2c^2dt^2
> \ \Longrightarrow\ d\tau=Ndt
> \ \Longrightarrow\ U^t=\frac{dt}{d\tau}=\frac1N,\qquad U^i=0 .
> $$
> We used the future-directed root in a patch with $N>0$. This is a clock's proper time. The photon's null path supplies the connection between the clocks.
>
> **3. Project at each event, then divide.** A clock measures frequency by counting crests per unit proper time. Equivalently $h\nu=-p_\mu U^\mu$. Its spatial components vanish for a static clock, so
> $$
> \begin{aligned}
> h\nu_{\rm em}&=-p_t({\rm em})/N_{\rm em}=\mathcal E/N_{\rm em},\\
> h\nu_{\rm rec}&=-p_t({\rm rec})/N_{\rm rec}=\mathcal E/N_{\rm rec},\\
> \frac{\nu_{\rm rec}}{\nu_{\rm em}}
> &=\frac{\mathcal E/N_{\rm rec}}{\mathcal E/N_{\rm em}}
> =\frac{N_{\rm em}}{N_{\rm rec}} .
> \end{aligned}
> $$
> - Equal lapses give equal frequencies. A receiver at larger lapse measures fewer cycles per unit proper time. Rescaling the common time coordinate changes both lapses by the same factor and cancels in the ratio.

> [!example] Receive the same ray while moving · 🔵 Extra beyond
> - Let $N_{\rm em}/N_{\rm rec}=0.8$ and keep the emitter static. At reception, a second detector moves in the local direction of the ray at $v=0.6c$ relative to the static receiver.
> - In the receiver's local inertial frame the projection in [[#Measured energy is a projection]] supplies $\gamma(1-\beta)=0.5$.
> - The moving detector receives $0.8\times0.5=0.4$ times the emitter's frequency. The lapse compares two static clocks, while the extra factor compares two observers at the very same reception event.

An expanding universe generally lacks this static time symmetry. For the changing separation of successive wave crests on comoving worldlines, see [[GR06 FLRW Geometry and Cosmological Expansion]].

> [!example] A stronger field with exact lapse · 🔵 Extra beyond
> - In Schwarzschild coordinates a static source at $r=4M$ has $N=\sqrt{1-2M/r}=1/\sqrt2$. A stationary receiver far away measures $0.707$ times the source frequency.
> - The weak approximation $1-M/r=0.75$ shows a visible error at that compactness. An observer held at $4M$ needs non-gravitational support and is physically different from a falling observer passing the same radius.

> [!pitfall] Separate the path, the signal and the clocks
> - A photon travels on a null curve and has zero proper time along that curve. The redshift compares local measurements of its frequency on two timelike paths.
> - Using “time elapsed for the photon” would mix these distinct roles.

> [!connection] Conventions carry through the next calculations
> [[ED11 Relativistic Electrodynamics]] uses four-vectors in a flat metric. [[NP01 Scales Relativistic Kinematics and Thresholds]] takes norms with the opposite sign to keep $p^2=m^2$. In this GR branch the metric signature keeps timelike squared lengths negative. [[GR03 Geodesics Curvature and Geodesic Deviation]] uses that metric to evolve free trajectories.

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
> - The metric classifies tangent directions and measures elapsed proper time. A static lapse compares stationary clock rates, and $\nu_{\rm rec}/\nu_{\rm em}=N_{\rm em}/N_{\rm rec}$.
> - The small-field approximation connects lapse to the Newtonian potential.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. In units where $c=1$, classify $(\Delta t,\Delta x)=(3,4)$ and $(5,3)$.
2. What sign does the stationary redshift have for a pulse moving downward near Earth?
3. Compare the proper time of a resting clock and one moving at $0.8c$ during $5\,\mathrm s$ of lab time.

> [!solution]- Solutions
> 1. $ds^2=7$ is spacelike. $ds^2=-16$ is timelike.
> 2. $\Delta\Phi<0$ so the higher emitter's pulse is blueshifted at the lower receiver.
> 3. The resting clock reads $5\,\mathrm s$. The moving clock reads $3\,\mathrm s$.

### Guided problem · Compare a received signal with two actual clock rates

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Two stationary observers sit at $r=4M$ and $r=9M$ outside a Schwarzschild black hole. First find their relative increments of proper time for a common increase in static time.
- Then find how often the outer observer receives pulses emitted once per inner observer's proper second. Repeat for pulses sent inward.

> [!solution]- Worked solution
> 1. The inner lapse is $\sqrt{1-2M/(4M)}=1/\sqrt2$. The outer lapse is $\sqrt{1-2M/(9M)}=\sqrt7/3\simeq0.882$. If $dt=1$ second in the static coordinates normalised at infinity, their clocks advance $0.707$ s and $0.882$ s.
> 2. An emitter sending pulses every proper second has coordinate separation $1/N_{\rm em}$. The static metric makes equal coordinate spacing persist at reception along the same family of paths. The outer receiver measures proper spacing $N_{\rm out}/N_{\rm in}\simeq1.247$ s when the inner one emits. Thus the detected frequency is $0.802$ Hz.
> 3. Inward transmission reverses the ratio. With the outer observer emitting once per proper second, the inner receiver sees $1.247$ Hz. Do not infer that the clocks disagree about which frequency was emitted. Each is reporting a local rest-frame measurement at a different event.
>
> **Final check.** The outward and inward frequency factors multiply to one for the same stationary pair. This check would not automatically apply to a time-dependent metric with receivers whose worldlines are changed during the exchange.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. A clock moves at $0.8c$ for $10$ s in an inertial lab. How much proper time does it accumulate?
2. For static lapses $N_e=0.8$, $N_r=1$, what frequency does a receiver measure from a source emitting locally at $500$ Hz?
3. Can the same two distinct events be simultaneous in some inertial frame if a light signal connects them?

> [!derivation]- Reasoning and checks
> 1. Substitute into $d\tau=dt\sqrt{1-v^2/c^2}$ to obtain $6$ s. Constant speed lets the factor come outside the integral. Synchronised lab clocks provide the $10$ s coordinate interval.
> 2. A local emission period corresponds to coordinate period $1/(500N_e)$. The receiver multiplies that interval by $N_r$. Inverting gives $\nu_r=(0.8/1)500=400$ Hz.
> 3. For a null separation $|\Delta x|=c|\Delta t|$. The required boost $v=c^2\Delta t/\Delta x$ has magnitude $c$. No inertial clock reaches that speed, so the two events cannot be simultaneous in an inertial frame.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]], chs. 1–2, spacetime diagrams, interval and four-momentum.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]], §1, 4, proper time and equivalence-principle redshift.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/tensors-forms-and-geometry/tensors.pdf#page=9|Avtar, The metric tensor (geom.metric-tensor), PDF p. 9]]. The GR metric has Lorentzian signature.

