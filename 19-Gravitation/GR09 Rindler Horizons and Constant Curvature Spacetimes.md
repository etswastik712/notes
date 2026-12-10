---
title: "GR09 Rindler Horizons and Constant Curvature Spacetimes"
subject: gravitation
type: chapter
chapter: 9
part: "III · GR II"
depth: "GR II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR02 Spacetime Clocks Light Cones and Redshift]]","[[GR04 Einstein Equation and the Newtonian Limit]]","[[GR08 Horizons Kerr Geometry and Compact Stars]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR09 Rindler Horizons and Constant Curvature Spacetimes

◀ [[GR08 Horizons Kerr Geometry and Compact Stars]] · [[Gravitation - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Uniform acceleration, Rindler horizons, global versus patch descriptions, de Sitter and anti-de Sitter.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Ask which events can send light to one observer for the entire future of that observer. Restricted access can occur even in flat spacetime for an accelerating observer.
> - Use radial null trajectories to decide which edges of a coordinate chart are physical causal limits.

> [!key] After this chapter you can
> - Derive the Rindler metric directly from flat spacetime.
> - Use the sign of $\Lambda$ to compare de Sitter and anti-de Sitter geometry.

> [!definition] Definition · Causal patch and conformal boundary
> A causal patch is the region accessible to a specified observer. A conformal diagram rescales the metric by a positive factor in the interior so null directions can be followed to an ideal boundary.

> [!assumption] Assumption · Observer and global geometry
> Specify the observer's worldline as well as the spacetime. Use the universal covering spacetime when studying global anti-de Sitter time.

## A horizon from an accelerated observer

<span class="scope-extra-book">extra · book</span> *Carroll §7–8; Tong §4 and 6; IISER Pune Advanced Gravitation outline*

- Set $c=1$ and in the Minkowski right wedge write $T=\rho\sinh\eta$, $X=\rho\cosh\eta$ with $\rho>0$. Differentiate and subtract to get $-dT^2+dX^2=-\rho^2d\eta^2+d\rho^2$.
- Constant $\rho$ observers have proper time $\tau=\rho\eta$ and worldlines $X^2-T^2=\rho^2$. Differentiating twice with respect to $\tau$ gives proper acceleration with norm $1/\rho$.
- The null lines $X=\pm T$ bound the chart. A worldline kept accelerated forever cannot receive all signals that inertial observers can exchange.
- A flat-spacetime Riemann measurement stays zero throughout the region.

> [!intuition] Who has access to the signal?
> - An observer who keeps accelerating away approaches a null path but remains timelike. Some light signals can never catch that observer.
> - Changing the observer or ending the acceleration changes this causal access.

> [!example] Compare two stationary clocks · 🔵 Extra beyond
> At $\rho_2=2\rho_1$, equal increments in $\eta$ contain twice as much proper time on the upper trajectory, and its proper acceleration is half as large. Near a nonextremal stationary horizon a suitable local radial-time metric approaches this form to leading order.

### Derive the near-horizon metric rather than assuming it

> [!derivation]+ Measure distance before expanding the lapse
> **1.** For a static nonextremal horizon with $f(r_h)=0$ and $f'(r_h)>0$ on the exterior side, put $\delta=r-r_h$ and approximate $f\simeq f'(r_h)\delta$.
>
> **2.** On a static slice $dt=d\Omega=0$, so the radial length element is $ds=dr/\sqrt{f(r)}$. Integrate outward from $r_h$, putting $u=r-r_h$ inside the integral:
> $$
> \begin{aligned}
> \rho(\delta)&=\int_0^\delta\frac{du}{\sqrt{f(r_h+u)}}
> \simeq \frac{1}{\sqrt{f'(r_h)}}\int_0^\delta u^{-1/2}\,du\\
> &=2\sqrt{\delta/f'(r_h)},\qquad
> \delta\simeq \tfrac14 f'(r_h)\rho^2 .
> \end{aligned}
> $$
> A simple zero is crucial. A double zero would instead give a logarithmically divergent distance integral.
>
> **3.** Hence $f\simeq[f'(r_h)\rho/2]^2$ and $f^{-1}dr^2=d\rho^2$ to leading order.
>
> **4.** The $t,r$ metric becomes $-\kappa^2\rho^2dt^2+d\rho^2$, where $\kappa=f'(r_h)/2$ in geometrised units for the static time normalisation.
>
> **5.** This is the Rindler form with $\eta=\kappa t$.
>
> **6.** The angular sector still contains the geometry of the source.
>
> **7.** If the horizon is extremal the linear term vanishes and this particular derivation fails.

> [!example] Compare acceleration and surface gravity · 🔵 Extra beyond
> - For Schwarzschild, $f'=2M/r^2$ gives $\kappa=1/(4M)$. A static observer close to the horizon has large local acceleration, proportional to $1/\rho$.
> - Multiplying by its lapse $N\simeq\kappa\rho$ gives a finite limit $\kappa$. Surface gravity uses this redshifted quantity, rather than a local acceleration measured by an observer sitting on the horizon.

## Vacuum curvature set by the cosmological constant

<span class="scope-extra-book">extra · book</span> *Carroll §7–8; Tong §4 and 6; IISER Pune Advanced Gravitation outline*

- With $T_{\mu\nu}=0$ in four dimensions, trace-reverse the Einstein equation to obtain $R_{\mu\nu}=\Lambda g_{\mu\nu}$.
- Maximal symmetry further fixes $R_{\mu\nu\rho\sigma}=K(g_{\mu\rho}g_{\nu\sigma}-g_{\mu\sigma}g_{\nu\rho})$ with $K=\Lambda/3$.
- For $\Lambda=+3/L^2$, de Sitter has a static patch with $f=1-r^2/L^2$ and a cosmological horizon at $r=L$. Its flat expanding slicing has $a\propto e^{t/L}$ in $c=1$ units.
- An observer has access to a bounded region even though a global chart covers more.

- For $\Lambda=-3/L^2$ the anti-de Sitter static factor is $f=1+r^2/L^2$. Radial light travel from $r=0$ to the conformal boundary takes coordinate time $\int_0^\infty dr/(1+r^2/L^2)=\pi L/2$.
- The boundary is timelike, and a well-posed global wave evolution needs suitable boundary conditions. In the universal cover the periodic time of the simple embedding is unwrapped.
- De Sitter and anti-de Sitter diagram boundaries have different causal characters.

> [!example] Sign and scale · 🔵 Extra beyond
> For $L=10$ in length units, $R=+0.12$ in inverse-length squared for de Sitter and $-0.12$ for anti-de Sitter. The radial AdS light time from the centre to conformal infinity is $5\pi$ in the corresponding time units.


![[fig_gr09_rindler.png|650]]
*Uniformly accelerated worldlines approach null asymptotes within one Rindler wedge.*

### Read the difference between the two vacuum boundaries

- In four dimensions the constant-curvature identity gives $R_{\mu\nu}=3K g_{\mu\nu}$ and $R=12K$. A second invariant is $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=24K^2$, the same for both signs at the same radius $L$.
- Measuring only that squared invariant would not recover the sign of $\Lambda$. The Ricci scalar and causal diagrams distinguish them.

- For AdS write $r=L\tan\chi$, $t=L\tau$. The metric factors into $L^2\sec^2\chi$ times $-d\tau^2+d\chi^2+\sin^2\chi\,d\Omega^2$, with $0\le\chi<\pi/2$.
- Once the divergent positive scale is dropped for diagramming, $\chi=\pi/2$ has a timelike induced boundary and light reaches it at a finite conformal time.
- Boundary conditions can therefore affect later evolution in the interior.
- In the de Sitter static patch, $f=1-r^2/L^2$ and the radial null integral $\int dr/f$ diverges toward $r=L$ in that patch's time coordinates.
- A regular patch extension, rather than a timelike outer boundary condition, is needed to cover beyond the cosmological horizon.

> [!pitfall] A Rindler horizon is not a curvature singularity
> - The Rindler transformation starts from exact Minkowski spacetime, where every Riemann component vanishes. Its boundary comes from the set accessible to the uniformly accelerated observer.
> - In de Sitter the curvature is constant and finite, while the horizon again partitions causal access for a family of observers.

> [!connection] Tie the geometry back to observations
> [[GR06 FLRW Geometry and Cosmological Expansion]] uses the expanding de Sitter slicing. [[GR08 Horizons Kerr Geometry and Compact Stars]] uses horizons from global causal structure and the surface-gravity scale for thermodynamics.

## Draw global de Sitter with the same conformal trick

<span class="scope-extra-book">extra · book</span> *Tong §4, constant-curvature spacetimes and conformal diagrams*

A global slicing of de Sitter with positive $\Lambda=3/L^2$ uses $ds^2=-dt^2+L^2\cosh^2(t/L)d\Omega_3^2$, where the spatial slices are unit three-spheres times their scale. Define $\eta$ by $d\eta=dt/[L\cosh(t/L)]$.

Integrating with $\eta(0)=0$ gives $\eta=\arctan[\sinh(t/L)]$, so $-\pi/2<\eta<\pi/2$ and $\cosh(t/L)=\sec\eta$. The metric becomes
$$
ds^2=L^2\sec^2\eta\,[-d\eta^2+d\chi^2+\sin^2\chi\,d\Omega_2^2],\qquad 0\le\chi\le\pi .
$$
- Dropping the positive prefactor for causal diagramming makes $\eta=\pm\pi/2$ finite horizontal boundaries. They are spacelike because their remaining tangent metric is positive.
- The AdS boundary above is instead at constant spatial coordinate $\chi=\pi/2$ and is timelike. This comparison uses global spacetime for de Sitter and the universal cover for anti-de Sitter.

> [!example] Check which part of a spatial slice can signal an observer · 🔵 Extra beyond
> - Put a comoving observer at $\chi=0$, and send an inward photon from $\chi=\chi_e$ at $\eta=0$. Its radial conformal slope is $d\chi/d\eta=-1$, so arrival would be at $\eta=\chi_e$.
> - If $\chi_e=1$ rad the signal arrives. If $\chi_e=2$ radians, the required $\eta$ exceeds future conformal infinity at $\pi/2$.
> - The observer cannot receive the event although the global spacetime includes it.

> [!pitfall] A finite coordinate interval says little without the conformal factor
> - De Sitter proper time $t$ runs to infinity as $\eta$ approaches $\pi/2$. The finite height of the diagram is a useful representation of causal directions.
> - It does not imply finite lifetime for a comoving clock.

### Why does anti-de Sitter space need boundary data?

<span class="scope-extra-book">extra · book</span> *Radial light signals in global AdS and the static de Sitter patch, $c=1$*

> [!proposition] Proposition · Causal character of the global AdS boundary
> An outgoing radial null ray approaches the conformal boundary in finite global time despite infinite spatial proper distance. Field evolution requires a boundary prescription.

> [!intuition] A finite edge on a diagram does not specify a boundary condition
> - Compactifying coordinates squeezes long distances onto a page. To decide whether signals can enter, follow the limiting null rays and determine the causal character of the edge.
> - A boundary law for waves is additional physics or mathematics.

> [!derivation]+ Derivation · Causal character of the global AdS boundary
>
> **1. Integrate a radial light trajectory.**
>
> In global AdS the static radial metric is $ds^2=-(1+r^2/L^2)dt^2+dr^2/(1+r^2/L^2)$ at fixed angles. Here $L$ is the curvature radius, and $t$ is the proper time of a static clock at the origin. Set $ds^2=0$ to follow an outgoing light pulse. Direct integration gives
> $$
> t(r)-t(0)=\int_0^r\frac{dr'}{1+r'^2/L^2}
> =L\arctan(r/L).
> $$
> It takes a finite *coordinate* time $\pi L/2$ to approach arbitrarily large radius.
>
> **2. Compute the proper spatial distance independently.**
>
> On a spatial slice, by contrast, proper radial distance is $\int_0^r dr'/\sqrt{1+r'^2/L^2}=L\,\mathrm{arsinh}(r/L)$, which diverges. Those two integrals measure different things.
>
> **3. Expose the boundary with a conformal coordinate.**
>
> Put $r=L\tan\chi$, $t=L\eta$ in the full metric. Then
> $$
> ds^2=L^2\sec^2\chi\,
> [-d\eta^2+d\chi^2+\sin^2\chi\,d\Omega^2],\quad 0\le\chi<\pi/2 .
> $$
> - Removing the positive conformal factor preserves null directions. The surface at $\chi=\pi/2$ has a timelike direction along $\eta$.
> - A reflected pulse can return to the origin after global time $\pi L$.
> - Initial data in the interior alone cannot specify what comes back: a boundary condition such as reflection must also be chosen for wave evolution.
> - The conformal boundary is an ideal limit. A reflecting condition specifies the behaviour of fields there.
>
> **4. Contrast with the static de Sitter horizon.**
>
> - For comparison use the de Sitter static factor $1-r^2/L^2$. The analogous radial integral is $L\,\mathrm{artanh}(r/L)$ for $r<L$.
> - It diverges as the detector's static chart approaches its horizon. In a regular global chart the light ray continues.
> - A static observer at the origin has access to only part of the manifold. Reversing the sign of curvature has changed the causal question asked by the static chart.

The discussion uses the universal cover of AdS, with unrestricted time. Boundary quantum theories and the AdS/CFT correspondence are outside this classical comparison.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Observer trajectory"] -->
  B["Causal patch"] -->
  C["Constant curvature"] -->
  D["Boundary and horizons"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - A uniformly accelerated observer has a horizon even in flat spacetime. A cosmological constant sets the curvature scale of maximally symmetric spacetime.
> - Different coordinate patches expose different parts of their causal diagrams.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Compute $R$ for vacuum $\Lambda=-3/L^2$ in four dimensions.
2. Does a finite-radius zero of the de Sitter static lapse make the curvature diverge?

> [!solution]- Solutions
> 1. $R=4\Lambda=-12/L^2$.
> 2. No. The coordinate boundary is a horizon and the curvature scalars stay constant.

### Guided problem · Use a chart transformation to diagnose a horizon

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A worldline in Minkowski spacetime has $X^2-T^2=4$ in units with $c=1$ and stays in the right wedge. Compute its constant proper acceleration and how much proper time elapses when $\eta$ grows from 0 to 3.
- Locate the null asymptote and compare with a curvature invariant.

> [!solution]- Worked solution
> 1. Write $\rho=2$. The transformation gives four-velocity $(\cosh\eta,\sinh\eta)$ after using $d\tau=\rho\,d\eta$. Differentiate once more to get acceleration $(\sinh\eta,\cosh\eta)/\rho$. Its squared norm is $1/\rho^2$ for the mostly-plus metric.
> 2. The proper acceleration therefore has magnitude $1/2$ in inverse-length units. The elapsed proper time is $\rho\Delta\eta=6$. The future trace approaches $X=T$ as $\eta$ grows, while staying timelike.
> 3. In this example curvature is identically zero since the metric came from an ordinary coordinate transformation of flat spacetime. The asymptote describes the accelerated observer's signal access. In Schwarzschild the local Rindler form similarly organises a nonextremal horizon, while additional metric components give nonzero spacetime curvature.
>
> **Final check.** A nonzero accelerometer reading and a horizon do not by themselves identify a gravitational curvature tensor.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. A radial light ray starts at the origin of global AdS. What fraction of the origin-to-boundary coordinate travel time passes before it reaches $r=L$?
2. At fixed Rindler radius $\rho$, what happens to proper acceleration and proper time per boost-time interval if $\rho$ doubles?
3. For four-dimensional vacuum with $\Lambda=-3/L^2$, find $R$ and say whether that scalar alone establishes global AdS.

> [!derivation]- Reasoning and checks
> 1. $L\arctan(1)=\pi L/4$ at that radius, compared with $\pi L/2$ to the conformal boundary. The fraction is one-half despite the unbounded remaining radial coordinate distance.
> 2. For the chart $T=\rho\sinh\eta,\ X=\rho\cosh\eta$, the interval gives $d\tau=\rho\,d\eta$ and the norm of the four-acceleration is $1/\rho$ in $c=1$ units. Proper time per interval doubles and acceleration halves.
> 3. Tracing $R_{\mu\nu}=\Lambda g_{\mu\nu}$ gives $R=-12/L^2$. This is necessary but not sufficient: the Weyl tensor can be nonzero in another Einstein space with the same trace. Constant sectional curvature and a global choice of spacetime are additional information.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §7–8, horizon charts and cosmological solutions.
- [David Tong, General Relativity](https://www.davidtong.org/teaching/general-relativity/), §§4 and 6.
- [IISER Pune curriculum, Advanced Gravitation](https://www.iiserpune.ac.in/storage/media-library/aab570cf-7a9a-4a57-baf3-8924276b9544.pdf), course depth.

