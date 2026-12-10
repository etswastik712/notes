---
title: "GR05 Schwarzschild Geometry and Classical Tests"
subject: gravitation
type: chapter
chapter: 5
part: "II · Field equation and solutions"
depth: "GR I · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR04 Einstein Equation and the Newtonian Limit]]","[[CM04 Central Forces and Effective One-Dimensional Motion]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR05 Schwarzschild Geometry and Classical Tests

◀ [[GR04 Einstein Equation and the Newtonian Limit]] · [[Gravitation - Course Map]] · [[GR06 FLRW Geometry and Cosmological Expansion]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Schwarzschild spacetime, conserved orbital quantities, effective potentials, solar tests and horizons.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Outside a static, spherical body choose the radial coordinate so that each sphere has measured area $4\pi r^2$.
> - Its radial coordinate difference need not equal a ruler distance. Solve for clock rates and radial distances first.
> - Then read the motion of light and massive probes using that same metric.

> [!key] After this chapter you can
> - Compute the circular-orbit or null effective potential.
> - Explain which physical effects survive coordinates that cross the Schwarzschild horizon.

> [!definition] Definition · Areal radius and static time
> A sphere at areal radius $r$ has area $4\pi r^2$. Static time follows the time-translation symmetry and is normalised by distant clocks in an asymptotically flat exterior.

> [!assumption] Assumption · Exterior solution
> Take a static spherical vacuum region, vanishing cosmological constant and a weak-field exterior far from the source. These conditions fix integration constants in the radial solution.

## The exterior metric

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7*

Use geometrised units $G=c=1$, so $M=GM_{\rm SI}/c^2$ has units of length. For the static, spherically symmetric vacuum exterior with $\Lambda=0$, the areal coordinate $r$ gives spheres of area $4\pi r^2$:
$$
ds^2=-f\,dt^2+f^{-1}dr^2+r^2d\Omega^2,\qquad f=1-\frac{2M}{r}.
$$
- With the ansatz $g_{rr}=(1-2m(r)/r)^{-1}$, the time–time vacuum equation gives $m'(r)=0$. The radial equation then gives $(\ln(-g_{tt}))'=f'/f$, and normalising $t$ at infinity fixes $g_{tt}=-f$.
- Birkhoff's theorem states that a spherically symmetric vacuum region is locally Schwarzschild and fixes this exterior even when the spherical source changes in time.

### Where spherical symmetry simplifies the field equations

Write a static spherical metric with $ds^2=-e^{2\psi(r)}dt^2+dr^2/(1-2m(r)/r)+r^2d\Omega^2$. The coordinate $r$ measures sphere area, so it cannot be redefined arbitrarily without changing that part of the ansatz.

The Einstein equations reduce to $m'(r)=4\pi r^2\epsilon$ and $\psi'=(m+4\pi r^3p)/[r(r-2m)]$ for a static spherical perfect-fluid source. Outside the source both $\epsilon$ and $p$ vanish.

Thus $m=M$ and $\psi'=M/[r(r-2M)]=\tfrac12 f'/f$. On the static exterior $f(r)=1-2M/r>0$. Integrate from infinity, where the coordinate clock is chosen to tick at the proper rate:
$$
\begin{aligned}
f'&=2M/r^2,\qquad \frac{f'}{2f}=\frac{M}{r(r-2M)},\\
\psi(r)-\psi(\infty)&=\frac12\int_\infty^r\frac{f'(s)}{f(s)}\,ds
=\frac12\ln\frac{f(r)}{f(\infty)},\\
f(\infty)&=1,\quad\psi(\infty)=0
\quad\Longrightarrow\quad e^{2\psi(r)}=f(r).
\end{aligned}
$$
- The boundary condition fixes the multiplicative freedom in the time coordinate. With $r$ large, $g_{00}\approx-(1-2M/r)$ corresponds to $\Phi=-M/r$ in geometrised units.
- This recovers the earlier Newtonian check.

> [!intuition] Spherical exterior clocks carry one mass scale
> - Closing a spherical surface farther out encloses the same mass. In GR the mass function is likewise constant in the vacuum exterior.
> - The radial shape of clocks and distances still changes with $r$ even though there is no local material density there.

### Calculate the vacuum radial equations from the connection

<span class="scope-extra-book">extra · book</span> *Static spherical exterior in areal radius, signature $(-+++)$*

> [!proposition] Proposition · Static spherical vacuum exterior
> With zero cosmological constant, areal radius and time normalised at infinity, the static vacuum equations give the Schwarzschild metric.

> [!intuition] What is empty outside the star?
> - The three Ricci equations above vanish at every exterior event. Their solutions still contain a constant fixed by the mass inside.
> - A pair of falling bodies measures tidal curvature proportional to $M/r^3$ there. The curvature carrying that information in vacuum is the part of Riemann left after removing its Ricci traces.

> [!derivation]+ Derivation · Static spherical vacuum exterior
>
> **1. Compute the connection of a two-function metric.**
>
> - Write
>
>   $$
>   ds^2=-e^{2\psi}dt^2+e^{2\lambda}dr^2+r^2d\Omega^2.
>   $$
> - Using two functions here makes it clear that $g_{tt}g_{rr}=-1$ has to be earned. A prime denotes $d/dr$.
> - Applying the metric connection formula gives $\Gamma^t_{tr}=\psi'$, $\Gamma^r_{tt}=e^{2(\psi-\lambda)}\psi'$, $\Gamma^r_{rr}=\lambda'$, $\Gamma^r_{\theta\theta}=-r e^{-2\lambda}$ and $\Gamma^\theta_{r\theta}=\Gamma^\phi_{r\phi}=1/r$.
> - The remaining angular coefficients are those of the ordinary sphere, with
>
>   $$
>   \Gamma^r_{\phi\phi}=\sin^2\theta\,\Gamma^r_{\theta\theta}.
>   $$
> - These last terms are essential even when the matter is spherically symmetric.
>
> **2. Form the independent Ricci components.**
>
> Insert the connections in $R_{\mu\nu}=\partial_\rho\Gamma^\rho_{\mu\nu}-\partial_\nu\Gamma^\rho_{\mu\rho}+\Gamma^\rho_{\rho\sigma}\Gamma^\sigma_{\mu\nu}-\Gamma^\rho_{\nu\sigma}\Gamma^\sigma_{\mu\rho}$.
>
> For example the $tt$ component starts with $(e^{2(\psi-\lambda)}\psi')'$ and gains $e^{2(\psi-\lambda)}\psi'(\psi'+\lambda'+2/r)-2e^{2(\psi-\lambda)}\psi'^2$ from the products.
>
> Collecting terms, set $A=\psi''+\psi'^2-\psi'\lambda'$. The three independent curvatures reduce to
> $$
> R_{tt}=e^{2(\psi-\lambda)}(A+2\psi'/r),\quad
> R_{rr}=-A+2\lambda'/r,\quad
> R_{\theta\theta}=1-e^{-2\lambda}[1+r(\psi'-\lambda')].
> $$
>
> **3. Eliminate second derivatives and integrate.**
>
> - In vacuum with $\Lambda=0$ all three vanish. Adding $e^{2(\lambda-\psi)}R_{tt}+R_{rr}$ removes $A$ and gives $\psi'+\lambda'=0$.
> - Asymptotic flatness with time normalised at infinity sets the sum to zero. Put $f=e^{-2\lambda}=e^{2\psi}$. Then $R_{\theta\theta}=0$ becomes $1-f-rf'=0$, or $(rf)'=1$.
> - Integrating yields $f=1+C/r$.
>
> **4. Fix the integration constant with the Newtonian limit.**
>
> - Match $g_{tt}\simeq-(1+2\Phi)$ and $\Phi=-M/r$ in the weak exterior to find $C=-2M$. This fixes the coefficient and the sign in the Schwarzschild metric.
> - At $M=0$ both functions reduce to their flat values, including in spherical coordinates.

## Turn orbits into a one-dimensional problem

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7*

> [!derivation] Derivation
> **1.** Choose the equatorial plane by rotation. Killing constants are $E=f\dot t$, $\ell=r^2\dot\phi$.
>
> **2.** The norm of the tangent gives
> $$
> \dot r^2+V_{\rm eff}=E^2,\qquad V_{\rm eff}=f\left(\kappa+\frac{\ell^2}{r^2}\right),
> $$
> where $\kappa=1$ for proper-time timelike motion and $0$ for a null affine parameter.
>
> **3.** For null motion $V_{\rm eff}'=0$ at $r=3M$, a maximum.
>
> **4.** For timelike circular motion $V_{\rm eff}'=0$ gives $\ell^2=Mr^2/(r-3M)$.
>
> **5.** Substitution in $V_{\rm eff}''$ gives sign set by $r-6M$, so the innermost stable circular orbit is at $6M$.
>
> **6.** Set $u=1/r$, differentiate the radial energy equation with respect to $\phi$, and obtain $u''+u=M/\ell^2+3Mu^2$ for massive motion. Insert the leading Kepler solution $u_0=(1+e\cos\phi)/p$, $p=\ell^2/M\simeq a(1-e^2)$.
>
> **7.** The resonant part of $3Mu_0^2$ is $6Me\cos\phi/p^2$.
>
> **8.** It shifts the radial frequency from $1$ to $1-3M/p$ at first order and yields periapsis advance $6\pi M/p$ per orbit.
>
> **9.** For light $u''+u=3Mu^2$.
>
> - A straight-ray zeroth order $u_0=\sin\phi/b$ produces first-order deflection $4M/b$ after adjusting both asymptotes.
> - Static clock redshift and additional light-travel time (Shapiro delay) test other aspects of the same metric.

> [!example] Solar-limb bending · 🔵 Extra beyond
> With rounded solar $M=1.477\,\mathrm{km}$ and radius $6.96\times10^5\,\mathrm{km}$, $4M/b\simeq8.49\times10^{-6}\,\mathrm{rad}$, about $1.75$ arcseconds in this weak-field limit.

> [!example] Orbital scales for a toy black hole · 🔵 Extra beyond
> - For mass $10M_\odot$, $M\simeq14.77\,\mathrm{km}$. The horizon, photon sphere and timelike innermost stable circular orbit have areal radii $29.5$, $44.3$ and $88.6$ km.
> - Each corresponds to a different geometric question.

### Classify a circular orbit without plotting first

> [!derivation] Derivation
> **1.** For a timelike orbit,
> $$
> V'_{\rm eff}=\frac{2M}{r^2}-\frac{2\ell^2}{r^3}+\frac{6M\ell^2}{r^4}.
> $$
> At an extremum $Mr^2=\ell^2(r-3M)$.
>
> **2.** Differentiate again, substitute this relation, and find $V''_{\rm eff}=2M(r-6M)/[r^3(r-3M)]$. A local minimum is stable against sufficiently small radial perturbations at fixed angular momentum.
>
> **3.** At $6M$ the second derivative vanishes and the stable and unstable branches meet.
>
> - A null circular orbit has no term $f$ alone in the potential, so the extremum of $f/r^2$ is at $3M$. These are separate radii from the event horizon at $2M$.

> [!example] Predict the two extrema for the interactive default · 🔵 Extra beyond
> - Put $\ell/M=3.8$ and $x=r/M$. Solve $x^2-(3.8)^2x+3(3.8)^2=0$. The roots are $x\simeq4.252$ and $10.188$. The inner one is unstable and the outer one stable.
> - An orbit at $x=10.188$ sits in a local well; a small radial disturbance need not escape or plunge. For $\ell<\sqrt{12}M$ the discriminant is negative and no timelike circular orbit exists.

### Get the factor of four in the bending angle and the factor of six in perihelion advance

<span class="scope-extra-book">extra · book</span> *First-order orbital perturbation theory, $G=c=1$*

For a photon write $u=1/r$ and $b=\ell/E$. The radial first integral is $(du/d\phi)^2=b^{-2}-u^2+2Mu^3$. Differentiating and continuing by smoothness through a turning point gives $u''+u=3Mu^2$.

At $M=0$ choose $u_0=\sin\phi/b$, the straight line passing the origin at distance $b$. At order $M$, write $u=u_0+\delta u$. The source in the correction equation is $3M(1-\cos2\phi)/(2b^2)$. A particular solution is
$$
\delta u=\frac{M}{2b^2}(3+\cos2\phi),
$$
- since differentiating $\cos2\phi$ twice multiplies it by $-4$. Homogeneous $\sin\phi,\cos\phi$ terms correspond to resetting the leading amplitude and rotating the reference axes.
- With the symmetric choice displayed, the incoming asymptote has $u\simeq\phi/b+2M/b^2=0$, or $\phi_{\rm in}\simeq-2M/b$.
- The outgoing asymptote near $\pi$ has $\phi_{\rm out}\simeq\pi+2M/b$. Subtract the straight-line change $\pi$.
- The excess is $4M/b$. Restoring units gives $4GM_{\rm phys}/(bc^2)$. Counting only the displacement at one end misses a factor of two.

- For a bound massive orbit the unperturbed solution is $u_0=(1+e\cos\phi)/p$, with $p=\ell^2/M$. The relativistic correction is driven by $3Mu_0^2$.
- In its Fourier expansion the term at the orbit's own frequency is $(6Me/p^2)\cos\phi$. Because $(d^2/d\phi^2+1)(\phi\sin\phi)=2\cos\phi$, this source contributes $(3Me/p^2)\phi\sin\phi$.
- The constant and double-frequency pieces alter the shape without accumulating phase. Compare the growing term with the expansion of $(e/p)\cos[(1-\delta)\phi]$.
- Matching the coefficients gives $\delta=3M/p$. Consecutive perihelia are separated by $2\pi/(1-\delta)$, hence advance by $6\pi M/p$ to first order.

> [!intuition] A small shift per cycle can become a measurable angle
> - A correction at the natural frequency keeps arriving in step with the radial oscillation. Its apparently growing perturbation is the first term in a shifted-frequency cosine.
> - The radius stays bounded while the azimuth of minimum radius drifts.

- Both calculations require weak curvature on the sampled orbit. Light near the photon sphere can wind around the mass, and an orbit near the last stable orbit requires the full effective potential.
- A general proof of Birkhoff's theorem for time-dependent spherical coordinates is outside these static-exterior tests.

### Compute one other classical observable

> [!derivation] Derivation
> **1.** For a nearly radial photon in the weak exterior, $dt/dr=f^{-1}\simeq1+2M/r$ in magnitude.
>
> - Along a radial segment from $r_1$ to $r_2>r_1$, integrating the correction gives extra coordinate travel time $2M\ln(r_2/r_1)$ in time units with $c=1$.
> - A realistic solar Shapiro-delay calculation uses a nonradial trajectory and endpoint geometry, so this radial example illustrates the origin of the logarithm.
>
> **2.** Compare coordinates normalised consistently, rather than calling the coordinate delay a local reduction of light speed.

## Crossing the horizon

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7*

- Ingoing Eddington–Finkelstein time $v=t+r_*$, with $dr_*/dr=f^{-1}$, converts the radial metric to $-f\,dv^2+2\,dv\,dr$.
- Coefficients are regular at $r=2M$. Outgoing radial null curves obey $dr/dv=f/2$ and point to smaller $r$ once inside.
- The invariant $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=48M^2/r^6$ is finite at the horizon and diverges at $r=0$.

> [!intuition] Separate an awkward clock from the causal boundary
> - The original static coordinate network encounters a breakdown at the horizon. The ingoing chart shows trajectories crossing it.
> - Inside, even outward-pointed future light signals cannot escape to exterior infinity.


![[fig_gr05_orbit.png|650]]
*Timelike effective potentials are plotted for several angular momenta. The marginal circular orbit occurs at $6M$.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Schwarzschild circular orbits
> Compare the effective potential for different specific angular momenta and locate its circular orbits.
>
> ![[gr_orbits.png|720]]
>
> **Try:** Toggle the exact marginal orbit and see the two extrema merge at r/M = 6. Turn the toggle off and reduce the slider below √12 to remove both orbits.
>
> [▶ Open the tool in your browser](../Assets/interactive/gr_orbits.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gr_orbits.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Separate three kinds of horizon test

- A static clock rate tends to zero relative to infinity at $r=2M$. A freely falling clock can reach and cross it in finite proper time.
- The Eddington–Finkelstein null equation explains why those observations coexist with the loss of outward causal access.
- Finally, a local scalar made of curvature stays finite at the horizon. Use all three checks to distinguish a coordinate chart failure, an actual causal boundary, and a curvature singularity.

> [!connection] One exterior metric, several downstream calculations
> [[GR02 Spacetime Clocks Light Cones and Redshift]] uses $N=\sqrt f$ for held clocks. [[GR08 Horizons Kerr Geometry and Compact Stars]] joins a stellar interior to this exterior and treats rotating solutions. [[GR09 Rindler Horizons and Constant Curvature Spacetimes]] asks how local acceleration horizons connect to this geometry.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Spherical vacuum"] --> B
  B["Killing constants"] --> C
  C["Effective potential"] --> D["Tests and causal horizon"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The Schwarzschild solution gives one compactness scale. Curvature alters timelike and null orbits. A regular coordinate chart can cross the horizon, which is a causal boundary.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. The term $-2M/r$ is small when?
2. At what $r$ does the photon circular orbit occur?

> [!solution]- Solutions
> 1. $r\gg 2M$ in geometrised units and away from large velocities for a Newtonian orbit approximation.
> 2. $3M$ in geometrised units. It is unstable.

### Guided problem · Recover the energy and angular momentum of the ISCO

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Find $E$ and $\ell$ for the marginal circular orbit of a massive test particle around a nonrotating body. Compute its angular frequency in the time coordinate measured at infinity.
- State the physical regime in which a central object actually exposes this orbit.

> [!solution]- Worked solution
> 1. At $r=6M$, $\ell^2=Mr^2/(r-3M)=12M^2$. With no radial motion $E^2=f(1+\ell^2/r^2)=(2/3)(4/3)=8/9$. So $E=\sqrt{8/9}$ per unit rest mass.
> 2. Calculate $d\phi/dt=(\ell/r^2)/(E/f)=f\ell/(Er^2)$. Substituting the circular-orbit formulas gives $\sqrt{M/r^3}$. At $r=6M$ this is $1/(6\sqrt6 M)$ in geometrised units. Using SI time replaces $M$ in the denominator by $GM_{\rm SI}/c^3$.
> 3. A rotating body or material structure changes the application. For a spherical star with surface radius exceeding $6M$, the formal Schwarzschild ISCO is inside matter, where the exterior metric does not apply. A black hole has a vacuum exterior down to $2M$ in the idealised nonrotating model.
>
> **Final check.** The orbital frequency result uses asymptotic coordinate time, while $E$ comes from a conserved energy per unit rest mass. Neither alone is the reading of an arbitrary local observer at that radius.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. At $r=4M$ is a Schwarzschild circular orbit possible for a massive test body, and is it stable?
2. If a grazing ray's impact parameter doubles while $M$ is fixed and both rays stay weak-field, what happens to its deflection?
3. Why can a falling traveller cross $r=2M$ even though Schwarzschild coordinate time diverges?

> [!derivation]- Reasoning and checks
> 1. The angular momentum formula gives
>
> $$
> \begin{aligned}
> \ell^2&=Mr^2/(r-3M)\\
> &=16M^2
> \end{aligned},
> $$
>
> positive. The sign of $V''$ follows $r-6M<0$. An exactly circular timelike solution exists there but a small radial perturbation grows.
> 2. Both asymptotic shifts are proportional to $M/b$. The total $4M/b$ therefore halves. This scaling stops being accurate near the photon orbit.
> 3. In ingoing coordinates the radial metric is $-f\,dv^2+2\,dv\,dr$ and its two-dimensional determinant is $-1$ even at $f=0$. An ingoing null line has $v$ constant there and timelike paths can pass inward locally. The singular static time describes a clock network that cannot be held static on the horizon.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] §§10.4, 11.1–11.3.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §7, Schwarzschild solution and black holes.

