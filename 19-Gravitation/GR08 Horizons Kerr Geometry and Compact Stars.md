---
title: "GR08 Horizons Kerr Geometry and Compact Stars"
subject: gravitation
type: chapter
chapter: 8
part: "III · GR II"
depth: "GR II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR05 Schwarzschild Geometry and Classical Tests]]","[[GR04 Einstein Equation and the Newtonian Limit]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR08 Horizons Kerr Geometry and Compact Stars

◀ [[GR07 Linearised Gravity and Gravitational Waves]] · [[Gravitation - Course Map]] · [[GR09 Rindler Horizons and Constant Curvature Spacetimes]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Causal and Penrose diagrams, horizon geometry, Kerr and charged solutions, TOV structure and black-hole thermodynamics.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - The same exterior mass and radius can surround different interiors. A fluid star needs a relation between pressure and energy density to close its structure equations.
> - A horizon instead concerns the fate of light rays. Keep the star's material boundary, the static limit and the event horizon distinct.

> [!key] After this chapter you can
> - Distinguish causal horizons, ergoregions and stellar surfaces.
> - Compare mechanical equilibrium in stars with the thermodynamics of stationary horizons.

> [!definition] Definition · Horizon and material surface
> An event horizon bounds the region unable to send light to future null infinity in the asymptotically flat case. A stellar surface is a material boundary where the interior fluid pressure reaches its surface value.

> [!model] Model · Hydrostatic star
> Use a static, spherical, isotropic perfect fluid with a regular centre. A specified equation of state closes the equations for the pressure and enclosed mass.

## Causal diagrams and rotating black holes

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7; Tong on black holes*

- An event horizon bounds the region that cannot send signals to future null infinity in an asymptotically flat spacetime.
- A conformal diagram rescales the metric by a positive factor away from its boundary so that null directions are preserved while infinity is drawn at finite coordinate location.
- For maximally extended Schwarzschild, the diagram has two exterior regions, a future interior and a past interior.
- A black hole formed by collapse occupies a different global diagram: draw the matter surface and follow light rays to identify the future horizon.
- The static chart alone cannot settle that global question.

- In geometrised units the Kerr spin parameter is $a=J/M$. Define $\Delta=r^2-2Mr+a^2$ in Boyer–Lindquist coordinates.
- For $|a|\le M$ its roots are $r_\pm=M\pm\sqrt{M^2-a^2}$, with $r_+$ the outer horizon. The outer static limit is $r_{\rm st}=M+\sqrt{M^2-a^2\cos^2\theta}$.
- The ergoregion between these surfaces allows negative energy relative to infinity for some trajectories. Frame dragging makes all future timelike observers co-rotate there.
- The Penrose process exploits energy and angular-momentum accounting in this region. Charged non-rotating Reissner–Nordström instead has $f=1-2M/r+Q^2/r^2$ with its own outer and inner roots.
- Neither inner horizon should be assumed stable under perturbations.

- At extremality the two roots merge and surface gravity vanishes in these stationary families.
- The electrovacuum uniqueness results relate an isolated, stationary, asymptotically flat black hole to the exterior parameters of mass, angular momentum and charge under regularity assumptions.
- This is the content of the familiar no-hair statement in that setting. Weak cosmic censorship concerns whether collapse exposes singular behaviour to distant observers.
- Strong cosmic censorship concerns whether generic initial data allow a unique maximal evolution, particularly near inner Cauchy horizons.
- Both are conjectural in general across classes of solutions.

> [!example] A Kerr scale comparison · 🔵 Extra beyond
> - At $a=0.8M$, $r_+=1.6M$. At the equator the outer static limit is $2M$, so the region has a coordinate width $0.4M$.
> - At the poles the two surfaces meet. These are areal-radius coordinates only in the nonrotating limit.

### Construct finite coordinates that preserve light directions

For Schwarzschild, introduce $r_*=r+2M\ln|r/(2M)-1|$, so the radial metric is $f(-dt^2+dr_*^2)=-f\,du\,dv$ with $u=t-r_*$ and $v=t+r_*$. In the exterior set $U=-e^{-u/(4M)}$ and $V=e^{v/(4M)}$. Differentiate the exponentials, then eliminate their product using $r_*$:
$$
\begin{aligned}
du&=-4M\,dU/U,&dv&=4M\,dV/V,\\
-UV&=\exp[(v-u)/(4M)]=\exp[r_*/(2M)]
=(r/2M-1)e^{r/(2M)},\\
-f\,du\,dv&=\frac{16M^2 f}{UV}\,dU\,dV\\
&=-16M^2\frac{(r-2M)/r}{(r-2M)/(2M)}e^{-r/(2M)}\,dU\,dV .
\end{aligned}
$$
The factor $r-2M$ cancels before taking the horizon limit. Restoring the angular term gives
$$
ds^2=-\frac{32M^3}{r} e^{-r/(2M)}\,dU\,dV+r^2d\Omega^2 .
$$
- The coefficient is finite and nonzero at $r=2M$, and the analytic chart continues across a horizon at $U=0$ or $V=0$.
- Null lines are constant $U$ or $V$. Apply increasing bounded functions such as $\arctan U$ and $\arctan V$ to compress infinities without changing null line directions.
- The curvature singularity is where the implicit relation reaches $r=0$. These steps explain what a conformal diagram has kept and discarded.

> [!intuition] Keep the directions of light while shrinking the paper
> - A Penrose diagram preserves whether a light ray can reach a region and how different infinities are arranged. The lengths of the drawn lines do not report travel times or areal distances.
> - Read the diagram as causal order.

## Pressure supports a compact star

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7; Tong on black holes*

For a static spherical perfect fluid use $G=c=1$, mass function $m(r)$, energy density $\epsilon$, and pressure $p$. The time equation gives $m'=4\pi r^2\epsilon$.

The radial equation gives the derivative of the logarithmic lapse as $(m+4\pi r^3p)/[r(r-2m)]$. Conservation $\nabla_\mu T^{\mu r}=0$ gives $p'=-(\epsilon+p)$ times that derivative. Together,
$$
\frac{dp}{dr}=-(\epsilon+p)\frac{m+4\pi r^3p}{r(r-2m)} .
$$
- This is the Tolman–Oppenheimer–Volkoff equation. Supply an equation of state, choose $m(0)=0$ and central pressure, and integrate until $p=0$ at the stellar surface.
- Outside that radius, join to the Schwarzschild metric. For $p\ll\epsilon$ and $2m/r\ll1$ the equation reduces to Newtonian pressure balance.
- [[NP02 Nuclear Binding and Nuclear Models]] explains why nuclear composition matters to the equation of state.

### Set up the centre of a stellar integration

> [!derivation]+ Start the stellar equations at a regular centre
> **1. Integrate the mass first.** Take $G=c=1$, a smooth spherical fluid with $\epsilon(r)=\epsilon_c+O(r^2)$, $p(r)=p_c+O(r^2)$, and $m(0)=0$. Integrate over concentric shells of areal radius $s$:
> $$
> m(r)=4\pi\int_0^r s^2[\epsilon_c+O(s^2)]\,ds
> =\tfrac{4\pi}{3}\epsilon_c r^3+O(r^5).
> $$
> **2. Count the powers before dividing.** Insert the expansion into the pressure equation. The numerator is cubic in $r$, while the apparent singular denominator is quadratic:
> $$
> \begin{aligned}
> m+4\pi r^3p&=4\pi(\epsilon_c/3+p_c)r^3+O(r^5),\\
> r(r-2m)&=r^2[1-\tfrac{8\pi}{3}\epsilon_c r^2+O(r^4)],\\
> p'&=-\frac{(\epsilon+p)(m+4\pi r^3p)}{r(r-2m)}
> =-4\pi(\epsilon_c+p_c)(\epsilon_c/3+p_c)r+O(r^3).
> \end{aligned}
> $$
> **3. Integrate the slope.** Since $\int_0^r s\,ds=r^2/2$, the first decrease in pressure is quadratic:
> $$
> p(r)=p_c-2\pi(\epsilon_c+p_c)(\epsilon_c/3+p_c)r^2+O(r^4).
> $$
> A positive central pressure and density give $p'(0)=0$ and negative curvature. These formulas initialise the integration at a small positive radius. A chosen equation of state then links $p$ to $\epsilon$. The surface mass and radius of one static solution alone do not establish its mode stability.

> [!example] Compare surface compactness and redshift · 🔵 Extra beyond
> - For a toy spherical star with $M=1.4M_\odot$ and areal radius $12$ km, $M$ in geometrised units is $2.07$ km and $2M/R\simeq0.345$.
> - A held surface clock has lapse $\sqrt{1-2M/R}\simeq0.809$. Its photon observed at infinity has redshift $z=1/N-1\simeq0.236$.
> - This uses the exterior metric and says nothing by itself about the interior density profile.

### Solve a stellar interior all the way to its central pressure

<span class="scope-extra-book">extra · book</span> *Exact constant-density perfect-fluid example, $G=c=1$*

> [!model] Model · Constant-density relativistic star
> Assume a static spherical perfect fluid, uniform energy density, a regular centre and zero pressure at the surface. These conditions determine its central pressure at fixed compactness.

> [!intuition] A surface redshift alone cannot tell you the interior pressure
> - Surface redshift depends on $M/R$. To find the stress needed at each layer one also needs the interior mass profile.
> - Choosing constant density made the entire integral calculable. A different density profile can have the same surface redshift.

> [!derivation]+ Derivation · Constant-density relativistic star
>
> **1. Reduce the mass and pressure equations.**
>
> The TOV equations couple mass and pressure. To see the effect of curvature independently of an uncertain equation of state, take constant energy density $\epsilon>0$, radius $R$ and surface pressure zero.
>
> Mass integrates to $m(r)=Mr^3/R^3$ with $M=4\pi\epsilon R^3/3$. Write $w=p/\epsilon$, $K=2M/R^3$ and $y(r)=\sqrt{1-Kr^2}$. Substitution in the pressure equation gives
> $$
> \frac{dw}{(1+w)(1+3w)}=-\frac{Kr\,dr}{2(1-Kr^2)} .
> $$
>
> **2. Integrate and impose the surface pressure.**
>
> - The left side integrates to $\tfrac12\ln[(1+3w)/(1+w)]$. On the right use $d(1-Kr^2)=-2Kr\,dr$ to get $\tfrac14\ln(1-Kr^2)$ plus a constant.
> - Evaluate between the surface, where $w=0$, and radius $r$. Exponentiating yields $(1+3w)/(1+w)=y(r)/y(R)$.
>
> **3. Recover the pressure profile.**
>
> Solve the linear equation in $w$:
> $$
> p(r)=\epsilon\,\frac{y(r)-y(R)}{3y(R)-y(r)},\qquad
> \frac{p_c}{\epsilon}=\frac{1-\sqrt{1-2M/R}}{3\sqrt{1-2M/R}-1}.
> $$
> The pressure vanishes at $R$ as required.
>
> **4. Test Newtonian and high-compactness limits.**
>
> - At small compactness $C=2M/R$, expanding the central expression gives $p_c/\epsilon\simeq C/4=M/(2R)$. This is also obtained by integrating Newtonian hydrostatic balance $p'=-\epsilon Mr/R^3$ from the surface.
> - For $C=0.4$ the exact ratio is about $0.170$, compared with $0.100$ at leading Newtonian order. As $C$ approaches $8/9$ from below the central pressure diverges even while the surface lies outside $2M$.

- Strict incompressibility is an idealisation with no realistic sound-speed response. This solution illustrates the compactness limit for this family.
- A proof of the general Buchdahl inequality and a microphysical neutron-star equation of state are outside this example.

### Integrate a compressible star and check the surface numerically

<span class="scope-extra-beyond">extra · beyond</span> *Reproducible dimensionless example for GR II*

- A realistic fluid changes density with pressure. As a controlled exercise choose $p=K\rho_0^2$, $\epsilon=\rho_0+p$, with rest-mass density $\rho_0$ and $G=c=1$.
- The second relation follows by integrating the isentropic first law $d(\epsilon/\rho_0)=-p\,d(1/\rho_0)$, taking $\epsilon/\rho_0\to1$ at low density.
- Both pressure and energy density have dimensions of inverse length squared, so measure mass and radius in $\sqrt K$.
- Define $y=K\rho_0$, $x=r/\sqrt K$, $u=m/\sqrt K$. Then $Kp=y^2$ and $K\epsilon=y+y^2$.
- A convenient unknown is enthalpy per unit inertial density, $h=\int_0^p dp'/(\epsilon+p')=\ln(1+2y)$, obtained by substituting $dp=2y\,dy/K$.
- Pressure can approach zero with a shallow slope, while $h$ has a finite surface derivative.

The two ODEs, ready for integration, are
$$
\frac{du}{dx}=4\pi x^2(y+y^2),\qquad
\frac{dh}{dx}=-\frac{u+4\pi x^3y^2}{x(x-2u)},\qquad y=\tfrac12(e^h-1).
$$
- For $y_c=0.10$ set $e_c=y_c+y_c^2$, $p_c^*=y_c^2$, $h_c=\ln(1+2y_c)$. Begin at a small positive $x_0$ with $u_0=4\pi e_c x_0^3/3$ and $h_0=h_c-2\pi(e_c+3p_c^*)x_0^2/3$.
- This follows by inserting the regular centre expansion into the enthalpy ODE. Advance both unknowns together until $h$ first crosses zero.
- To reproduce the numbers, use a fourth-order Runge–Kutta step of length $d$ with state $Y=(h,u)$ and the right-hand side $F(x,Y)$.
- The slopes are $k_1=F(x,Y)$, $k_2=F(x+d/2,Y+dk_1/2)$, $k_3=F(x+d/2,Y+dk_2/2)$ and $k_4=F(x+d,Y+dk_3)$. Add $d(k_1+2k_2+2k_3+k_4)/6$ to $Y$.
- Across the final step interpolate both radius and mass at fraction $h_{\rm old}/(h_{\rm old}-h_{\rm new})$. The interpolation only locates the zero-pressure boundary.

| $d$ with $x_0=d/10$ | Surface $R/\sqrt K$ | Surface $M/\sqrt K$ | $2M/R$ |
|---:|---:|---:|---:|
| 0.0020 | 1.004736 | 0.126957 | 0.252717 |
| 0.0010 | 1.004735 | 0.126957 | 0.252718 |
| 0.0005 | 1.004735 | 0.126957 | 0.252718 |

> [!intuition] Two checks before trusting a mass
> The mass derivative stays positive inside the fluid, and the lapse redshift at the surface inferred from compactness is $1/\sqrt{1-0.252718}-1\simeq0.157$. A negative enclosed mass or a positive interior enthalpy gradient would reveal a sign error even if successive numerical answers agreed.

- Changing $K$ rescales all masses and radii in this family while preserving these dimensionless outputs. The polytrope was chosen for a reproducible calculation.
- A single equilibrium yields no claim about a maximum stable neutron-star mass.

## Horizon thermodynamics

<span class="scope-extra-book">extra · book</span> *Schutz chs. 10–11; Carroll §7; Tong on black holes*

- For Schwarzschild restore constants and write $A=16\pi G^2M^2/c^4$ with $M$ now the physical mass. Semiclassically $T_H=\hbar c^3/(8\pi Gk_BM)$ and $S_{\rm BH}=k_Bc^3 A/(4G\hbar)$.
- Differentiate these expressions to check $d(Mc^2)=T_H\,dS_{\rm BH}$ in the nonrotating, uncharged case. Rotation and charge add work terms to the first law.
- Astrophysical-mass holes have very low temperatures in this calculation. The quantum-field derivation lies beyond the introductory calculation here.

> [!intuition] Three boundaries answer different questions
> - The stellar surface marks where material pressure reaches zero. The Kerr static limit marks where a fixed spatial position loses its timelike interpretation.
> - The horizon marks what signals can reach the exterior.

> [!example] Mass rescaling · 🔵 Extra beyond
> Doubling the Schwarzschild mass doubles the horizon radius, multiplies its entropy by four, and halves its Hawking temperature. Check the first-law dimensions using energy, temperature and entropy in SI units.


![[fig_gr08_horizons.png|650]]
*For Kerr, the outer static limit and horizon meet at the poles and separate away from them.*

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

### Check the first law and the role of surface gravity

> [!derivation] Derivation
> **1.** Restoring constants,
>
> $$
> S_{\rm BH}=4\pi k_BGM^2/(\hbar c),
> $$
>
> so $dS_{\rm BH}/dM=8\pi k_BGM/(\hbar c)$.
>
> **2.** Multiplying by $T_H=\hbar c^3/(8\pi Gk_BM)$ gives $c^2$, the derivative of mass energy.
>
> **3.** The temperature can also be expressed in terms of a stationary horizon's surface gravity with time normalised at infinity. In the Schwarzschild case this gives the same inverse mass law.
>
> **4.** This is a semiclassical result, using quantum fields in a classical geometry. Classical area and horizon mechanics alone give a first-law analogue with no radiation spectrum.

> [!pitfall] “Inside the ergoregion” does not mean “inside the horizon”
> - The static limit refers to the stationary Killing vector changing causal character. A suitably rotating timelike observer may still escape the ergoregion.
> - The event horizon instead removes outgoing causal access to future infinity.

> [!connection] Compare the sources of horizons
> [[GR09 Rindler Horizons and Constant Curvature Spacetimes]] derives an observer-dependent horizon in flat spacetime and compares it with de Sitter and AdS. [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]] connects other nuclear observables to stellar settings.

### Understand where the inverse temperature comes from

- Near a nonextremal static horizon, [[GR09 Rindler Horizons and Constant Curvature Spacetimes]] reduces the radial-time metric to $-\kappa^2\rho^2dt^2+d\rho^2$ for $c=1$.
- Continue $t\to-it_E$. The resulting positive metric $d\rho^2+\rho^2d(\kappa t_E)^2$ is a flat polar plane near its origin if $\kappa t_E$ has period $2\pi$.
- Any other period makes a conical defect at the origin.
- A thermal Euclidean correlation function has imaginary-time period $\beta=1/T$ in natural units, as in [[QF07 Path Integrals and Semiclassical Physics]].
- Matching the smooth period gives $T=\kappa/(2\pi)$ in those units. With $\kappa=1/(4M)$ in Schwarzschild coordinates it recovers the inverse mass result above.
- This derivation identifies the thermal period of the regular equilibrium construction.
- The outgoing Hawking flux in a collapse spacetime also requires a quantum-state choice and propagation from the horizon, with transmission probabilities that modify the observed spectrum.

> [!intuition] Local smoothness fixes a global clock period
> - Ordinary polar coordinates can wrap by only one full turn around a smooth origin. Here imaginary time plays the angular role.
> - Requiring regularity fixes its period and connects geometric surface gravity to thermal correlations.

### Derive the frequency filter between the horizon and a distant observer

<span class="scope-extra-book">extra · book</span> *GR II · massless minimally coupled scalar outside Schwarzschild. [Boonserm and Visser, Schwarzschild greybody factors](https://arxiv.org/abs/0806.2209)*

> [!definition] Greybody factor
> - $\Gamma_\ell(\omega)$ is the transmitted fraction of flux in one angular mode at angular frequency $\omega$. Here $\Gamma$ denotes a dimensionless probability, distinct from a decay width.
> - Use $G=c=\hbar=k_B=1$.

> [!assumption] State of the quantum field
> - Treat the exterior geometry as fixed during the measurement.
> - Use the late-time outgoing Hawking occupation appropriate to collapse, regular on the future horizon with no incoming thermal bath at infinity.
> - This state choice supplies the thermal factor. The classical radial wave equation determines how much of it reaches infinity.

> [!derivation]+ From the scalar wave equation to the measured spectrum
> **1. Separate the angles.** Write $f=1-2M/r$ and $\Phi=e^{-i\omega t}Y_{\ell m}u(r)/r$.
>
> - The scalar equation is
>
>   $$
>   -f^{-1}\partial_t^2\Phi+r^{-2}\partial_r(r^2 f\partial_r\Phi)+r^{-2}\Delta_\Omega\Phi=0.
>   $$
> - Since $\Delta_\Omega Y_{\ell m}=-\ell(\ell+1)Y_{\ell m}$, each angular pattern evolves independently. A spherical outgoing wave in flat space decreases as $1/r$, motivating the factor removed from $u$.
>
> **2. Identify the exterior barrier.** The radial product is $r^2 f\,\partial_r(u/r)=f(ru'-u)$. Differentiate, multiply by $f/r$, and use $d/dr_*=f\,d/dr$ to collect the second derivative. One obtains
> $$
> \frac{d^2u}{dr_*^2}+\big[\omega^2-V_\ell(r)\big]u=0,\qquad
> V_\ell=f\left[\frac{\ell(\ell+1)}{r^2}+\frac{2M}{r^3}\right].
> $$
> The first term is the angular barrier. The second arises from the radial geometry and persists even for $\ell=0$. Both ends have $V_\ell\to0$.
>
> **3. Define the scattering measurement.** Send a unit incoming mode from large radius.
>
> - There $u\simeq e^{-i\omega r_*}+\mathcal R e^{i\omega r_*}$. Impose $u\simeq\mathcal T e^{-i\omega r_*}$ at the future horizon, so waves cross it inward in this absorption problem.
> - For real $V_\ell$, subtract the complex-conjugate radial equation times $u$ from the original times $u^*$. The derivative of $u^*u'-u(u')^*$ with primes in $r_*$ vanishes.
> - Equal flux at the two ends gives
>
>   $$
>   \Gamma_\ell=|\mathcal T|^2=1-|\mathcal R|^2.
>   $$
> - Reciprocity gives the same transmission probability for the outgoing channel.
>
> **4. Predict a flux per frequency.** The bosonic occupation is $(e^{\omega/T_H}-1)^{-1}$ and $T_H=1/(8\pi M)$. Observation over time $\Delta t$ supplies a Fourier-mode spacing $2\pi/\Delta t$.
>
> Thus each radial channel contributes $1/(2\pi)$ modes per unit time per unit angular frequency. Summing its $2\ell+1$ angular states and weighting by transmission gives
> $$
> \frac{d^2N}{dt\,d\omega}=\frac1{2\pi}\sum_{\ell=0}^{\infty}
> \frac{(2\ell+1)\Gamma_\ell(\omega)}{e^{8\pi M\omega}-1}.
> $$
> Multiply by $\omega$ to obtain energy flux in these units. In an illustrative single channel with $|\mathcal R|^2=0.8$, only one-fifth of its thermal number flux is transmitted.

> [!intuition] Which part of the calculation knows about temperature?
> - The same real potential scatters an ordinary classical wave sent from infinity. It supplies the filter even without a quantum state.
> - The population of the outgoing modes comes from the state of the field.
> - A full Bogoliubov-coefficient calculation for a collapsing geometry and numerical transmission curves for each spin are outside this GR II derivation.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Compactness and vacuum geometry"] --> B
  B["Horizons and rotation"] --> C
  C["Interior stellar balance"] --> D["Black-hole thermodynamics"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - A horizon is a global causal boundary. Rotation creates a separate ergoregion. Static compact stars balance pressure against curvature.
> - Horizon temperature and entropy introduce quantum and thermodynamic scales.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Can a timelike observer stay at fixed Boyer–Lindquist spatial coordinates within the Kerr ergoregion?
2. How does Schwarzschild temperature scale with mass?

> [!solution]- Solutions
> 1. No. The stationary Killing vector is spacelike there.
> 2. As $M^{-1}$.

### Guided problem · Compare two stellar observations with one compactness

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- For a stationary spherical star with no exterior matter, suppose spectral modelling gives surface redshift $z=0.25$.
- Infer its compactness $2M/R$. If an independent measurement gives $M=1.4M_\odot$, estimate $R$. Explain why the result does not supply the central density.

> [!solution]- Worked solution
> 1. The Schwarzschild surface lapse is $N=(1+z)^{-1}$ for a held source observed at infinity. At $z=0.25$, $N=0.8$. So $f(R)=N^2=0.64$ and $2M/R=0.36$.
> 2. With $M=1.477(1.4)$ km in length units, $R=2M/0.36\simeq11.5$ km. This uses a spherical nonrotating exterior and attributes the full spectral shift to gravitation.
> 3. The exterior relates the total mass and the areal radius. Multiple density profiles can share those quantities. The TOV equation needs an equation of state and central data to infer interior structure. Additional waveform or tidal measurements can give complementary information.
>
> **Final check.** The radius is the area-based coordinate of a surface, not a proper distance integrated from the centre through an unspecified interior.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Use the constant-density solution at $2M/R=3/4$ to find $p_c/\epsilon$.
2. If $K$ in the worked polytrope is multiplied by four at fixed $K\rho_{0c}$, what happens to physical radius, mass and compactness?
3. Why do the Kerr outer horizon and static limit coincide at the poles?

> [!derivation]- Reasoning and checks
> 1. The surface square root is $1/2$. Substitution gives $(1-1/2)/(3/2-1)=1$. Relativistic pressure is as large as energy density in this deliberately idealised model.
> 2. The dimensionless integration has identical initial data and gives identical numbers. Radius and mass in geometric units multiply by $\sqrt4=2$. Their ratio and the surface redshift stay fixed.
> 3. The two radii involve $\sqrt{M^2-a^2}$ and $\sqrt{M^2-a^2\cos^2\theta}$ respectively in geometrised units. At a pole $\cos^2\theta=1$ so they match. At the equator rotation gives a finite intervening ergoregion for $a\ne0$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] §§10.3–10.7, 11.2–11.5.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §7, extended Schwarzschild and Kerr geometry.
- [David Tong, General Relativity, §6](https://www.damtp.cam.ac.uk/user/tong/gr.html), diagrams, charge and rotation.

