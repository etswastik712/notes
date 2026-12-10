---
title: "GR06 FLRW Geometry and Cosmological Expansion"
subject: gravitation
type: chapter
chapter: 6
part: "II · Field equation and solutions"
depth: "GR I · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GR04 Einstein Equation and the Newtonian Limit]]","[[GR02 Spacetime Clocks Light Cones and Redshift]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR06 FLRW Geometry and Cosmological Expansion

◀ [[GR05 Schwarzschild Geometry and Classical Tests]] · [[Gravitation - Course Map]] · [[GR07 Linearised Gravity and Gravitational Waves]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** FLRW metrics, the Friedmann and continuity equations, redshift, distance measures and cosmological eras.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Label an idealised galaxy by a fixed comoving coordinate. A time-dependent scale factor converts two nearby such labels into a ruler distance at a common cosmic time.
> - The history of that scale factor is inferred from light received today, which compares different emission times.

> [!key] After this chapter you can
> - Relate the scale factor to observed redshift.
> - Solve Friedmann evolution for simple fluids and distinguish distance measures.

> [!definition] Definition · Comoving coordinate and scale factor
> Comoving observers keep their spatial labels fixed. The scale factor converts a comoving separation into a proper distance measured on a slice of fixed cosmic time.

> [!model] Model · Homogeneous isotropic universe
> Use constant-curvature spatial slices and a coarse-grained perfect fluid. The density and equation of state determine the expansion history together with curvature and cosmological constant.

## Homogeneity and isotropy determine the geometry

<span class="scope-extra-book">extra · book</span> *Schutz ch. 12; Carroll §8*

- Use $ds^2=-c^2dt^2+a(t)^2[d\chi^2+S_k(\chi)^2d\Omega^2]$, with $S_k=\sin\chi,\chi,\sinh\chi$ for $k=+1,0,-1$ respectively.
- In this convention $a$ has units of length and $\chi$ is dimensionless. Comoving observers keep spatial coordinates fixed.
- Their proper time is the coordinate $t$ and physical radial distance at fixed $t$ is $a\chi$.

- For a radial light ray, $d\chi=\pm c\,dt/a(t)$. Compare two consecutive crests along the same comoving path.
- The integrals between emitter and receiver are equal, giving $\Delta t_{\rm em}/a_{\rm em}=\Delta t_{\rm rec}/a_{\rm rec}$ for short intervals.
- Hence $1+z=a_{\rm rec}/a_{\rm em}$. This uses local light speed $c$ at every event.

> [!intuition] Follow the wavelength between comoving markers
> When distances between comoving markers grow, wave crests carried through the expansion also separate in proportion to $a$. The redshift records the whole travel history through its endpoint scale factors.

## Friedmann evolution and the matter content

<span class="scope-extra-book">extra · book</span> *Schutz ch. 12; Carroll §8*

Write $\rho=\epsilon/c^2$. The Einstein equation gives
$$
H^2=\frac{8\pi G\rho}{3}-\frac{kc^2}{a^2}+\frac{\Lambda c^2}{3},\qquad
\frac{\ddot a}{a}=-\frac{4\pi G}{3}\left(\rho+\frac{3p}{c^2}\right)+\frac{\Lambda c^2}{3}.
$$
- An isotropic fluid has equal spatial stresses. Integrating its local conservation over a comoving volume gives $d(\epsilon a^3)=-p\,d(a^3)$, hence $\dot\rho+3H(\rho+p/c^2)=0$.
- Differentiating the first Friedmann equation and substituting this conservation relation recovers the second wherever $H\ne0$, with extension by continuity for smooth solutions.

- For constant $w=p/(\rho c^2)$, integration gives $\rho\propto a^{-3(1+w)}$. Pressureless matter dilutes as $a^{-3}$.
- Radiation has $w=1/3$ so each photon loses an additional factor $a^{-1}$. Vacuum energy has $w=-1$ and constant density.
- With $k=0$, negligible $\Lambda$, and a single component with $w>-1$, integrating $da/dt\propto a^{-(1+3w)/2}$ gives $a\propto t^{2/[3(1+w)]}$.
- Positive $\Lambda$ alone gives $H$ constant and exponential growth.

> [!example] A simple lookback calculation · 🔵 Extra beyond
> In a flat matter-only model $a/a_0=(t/t_0)^{2/3}$. Emission at $z=3$ occurred at $t=t_0/8$. The result depends on the assumed matter-only history.

### Connect the curvature equations to expanding rulers

For the flat model in Cartesian comoving coordinates and $c=1$, $g_{ij}=a^2\delta_{ij}$.

The nonzero time-dependent connection coefficients are $\Gamma^0_{ij}=a\dot a\delta_{ij}$ and $\Gamma^i_{0j}=H\delta^i_j$ together with the lower-index interchange.

**Compute both contractions before forming the Einstein tensor.** In $R_{00}$, only the derivative of $\Gamma^i_{i0}=3H$ (summed) and the product of the two time–space connections survive.

In $R_{ij}$ the spatial derivatives vanish by homogeneity:
$$
\begin{aligned}
R_{00}&=-\partial_t(3H)-3H^2=-3(\dot H+H^2)=-3\ddot a/a,\\
R_{ij}&=\left[\partial_t(a\dot a)+(3H)a\dot a-2H a\dot a\right]\delta_{ij}\\
&=(\dot a^2+a\ddot a+3\dot a^2-2\dot a^2)\delta_{ij}
=(a\ddot a+2\dot a^2)\delta_{ij}.
\end{aligned}
$$
The factor three counts spatial directions. The last two equal negative product terms in $R_{ij}$ place the time index in opposite connections. Trace with $g^{00}=-1$, $g^{ij}=a^{-2}\delta^{ij}$:
$$
\begin{aligned}
R&=(-1)(-3\ddot a/a)+3a^{-2}(a\ddot a+2\dot a^2)
=6(\ddot a/a+H^2),\\
G_{00}&=R_{00}-\tfrac12g_{00}R
=-3\ddot a/a+3(\ddot a/a+H^2)=3H^2 .
\end{aligned}
$$
- The acceleration cancels from this component. The spatial equation contains $-(2\ddot a/a+H^2)g_{ij}$. In the curved spatial case the intrinsic three-curvature adds the $k/a^2$ contribution to the first equation.
- This explicit flat calculation shows why the first equation is first order in time and the spatial one involves acceleration.

> [!derivation] Derivation · Derive the redshift law for radiation density two ways
> **1.** Energy conservation gives $\dot\epsilon+3H(\epsilon+p)=0$ with $c=1$.
>
> **2.** With $p=\epsilon/3$ it becomes
>
> $$
> \dot\epsilon+4H\epsilon=0,
> $$
>
> so $\epsilon\propto a^{-4}$. Independently, expanding volume lowers photon number density like $a^{-3}$, and redshift lowers energy per photon like $a^{-1}$.
>
> **3.** Both calculations agree when photons remain freely propagating and their number is conserved.

> [!intuition] Expansion history has two questions
> - “How fast is the ruler growing now?” is $H=\dot a/a$. “How is its speed changing?” refers to $\ddot a/a$. Density, pressure and $\Lambda$ can affect them differently.
> - An expanding matter-only universe can still decelerate.

### Where does the spatial curvature term come from, and can it mimic a fluid?

<span class="scope-extra-book">extra · book</span> *Constant-curvature spatial slices · set $c=1$ during the derivation*

> [!proposition] Proposition · Curvature contribution to the Friedmann constraint
> For an FLRW metric the curvature of each spatial slice contributes a term proportional to its sectional curvature divided by the square of the scale factor.

> [!intuition] Same expansion history, different ruler test
> - A homogeneous component with $p=-\epsilon/3$ dilutes like $a^{-2}$ and can mimic curvature in a fit to $H$ alone.
> - The geometry also determines the transverse size $aS_k(\chi)$ of a sphere. In a closed model its circumference at $\chi=\pi/2$ is $2\pi a$, whereas the flat model at the same $a,\chi$ gives $\pi^2a$.
> - Measuring both expansion and transverse distances probes the difference.

> [!derivation]+ Derivation · Curvature contribution to the Friedmann constraint
>
> **1. Trace intrinsic spatial curvature.**
>
> - Write $g_{ij}=a(t)^2\gamma_{ij}$ with time-independent $\gamma$.
> - At each fixed time the spatial Christoffel symbols of $g_{ij}$ are those of $\gamma$, since one inverse factor $a^{-2}$ cancels one factor $a^2$ in every spatial derivative.
> - In a three-dimensional isotropic space every tangent two-plane at a point has the same sectional curvature.
> - For the unit reference metric this gives
>
>   $$
>   R^{(3)}_{ijkl}=k(\gamma_{ik}\gamma_{jl}-\gamma_{il}\gamma_{jk}).
>   $$
> - Contract once: the first term counts three spatial dimensions and the second subtracts one, leaving $R^{(3)}_{ij}=2k\gamma_{ij}$.
> - Spatial contraction with the *physical* metric yields $R^{(3)}=6k/a^2$. This tells you what is actually curved even in a universe that has no material called curvature.
>
> **2. Combine spatial and time-dependent curvature.**
>
> In four dimensions the time-dependent connection terms in $R_{ij}$ are the same as in the flat calculation above, with $\delta_{ij}$ replaced by $\gamma_{ij}$. The purely spatial terms supply that extra $2k\gamma_{ij}$. Thus
> $$
> R_{00}=-3\ddot a/a,\quad
> R_{ij}=(a\ddot a+2\dot a^2+2k)\gamma_{ij},\quad
> R=6[\ddot a/a+(\dot a^2+k)/a^2].
> $$
>
> **3. Apply the time component of the field equation.**
>
> - Because $g_{00}=-1$, the combination $R_{00}+R/2$ cancels both second derivatives and gives $G_{00}=3(H^2+k/a^2)$.
> - Insert $T_{00}=\epsilon$ and move the $\Lambda$ term across. Restoring $c$ and $\rho=\epsilon/c^2$ yields the first Friedmann equation above, with exactly the displayed sign.
> - At fixed density, positive spatial curvature gives a smaller $H^2$.

Homogeneity and isotropy of the coarse-grained universe are physical inputs to FLRW. Perturbation growth, lensing along individual sight lines and a fit to cosmological survey data are outside this background derivation.

## Distances report different observations

<span class="scope-extra-book">extra · book</span> *Schutz ch. 12; Carroll §8*

- For observation today, line-of-sight comoving coordinate $\chi=(c/a_0)\int_0^z dz'/H(z')$. The corresponding transverse comoving distance is $D_M=a_0S_k(\chi)$.
- The angular diameter distance is $D_A=D_M/(1+z)$.
- The luminosity distance for photon-number conservation is $D_L=(1+z)D_M$, because energy per received photon and arrival rate each decrease by $1+z$.
- Thus $D_L=(1+z)^2D_A$. Use the appropriate observable to compare standard rulers and standard candles. The flatness parameter $\Omega_k=-kc^2/(a_0^2H_0^2)$ is a way to express the curvature term in the density budget.

> [!example] Low-redshift scale · 🔵 Extra beyond
> Using toy $H_0=70\,\mathrm{km\,s^{-1}Mpc^{-1}}$ and $z=0.01$, the linear approximation gives $cz/H_0\simeq42.8\,\mathrm{Mpc}$. Peculiar velocities and higher-order expansion matter when using this estimate precisely.


![[fig_gr06_expansion.png|650]]
*Pure radiation, matter and de Sitter eras give different scale-factor histories under stated normalisations.*

### Convert an observed flux and angle in a single example

- For a hypothetical flat geometry take $D_M=1200$ Mpc at $z=0.5$.
- Then a standard ruler subtends the angle associated with $D_A=D_M/1.5=800$ Mpc, whereas a standard candle’s brightness follows $D_L=1.5D_M=1800$ Mpc.
- Their ratio is $2.25$, the square of $1+z$. In curved spatial sections use $a_0 S_k(\chi)$ for the transverse distance rather than $a_0\chi$.
- The source object's own calibration and the redshift measurement enter in addition to the geometry.

> [!pitfall] Recession and local velocity use different constructions
> - The derivative of proper separation on a comoving spatial slice is $HD$ for comoving bodies. At large distances this rate can exceed $c$ without any local observer measuring a massive object moving faster than light.
> - Local light speed and the integrated evolution of a distance between distant worldlines are different measurements.

> [!connection] Match this to the other relativity chapters
> [[GR02 Spacetime Clocks Light Cones and Redshift]] compares stationary clocks in a static metric. Here the endpoints are comoving and the metric evolves. [[GR09 Rindler Horizons and Constant Curvature Spacetimes]] distinguishes the flat slicing of de Sitter from its static patch and horizon.

## Build an expansion history from measured components

<span class="scope-extra-book">extra · book</span> *Schutz ch. 12; Carroll §8*

> [!definition] Definition
> Define present critical mass density $\rho_{c0}=3H_0^2/(8\pi G)$ and $\Omega_{j0}=\rho_{j0}/\rho_{c0}$. Treat $\Lambda$ as a constant term $\Omega_{\Lambda0}=\Lambda c^2/(3H_0^2)$. At $a=a_0$, the Friedmann constraint says $\Omega_{r0}+\Omega_{m0}+\Omega_{\Lambda0}+\Omega_{k0}=1$. Express every term at emission in $z$:
> $$
> \frac{H(z)^2}{H_0^2}
> =\Omega_{r0}(1+z)^4+\Omega_{m0}(1+z)^3+
> \Omega_{k0}(1+z)^2+\Omega_{\Lambda0}.
> $$
> - The curvature term has its own scale dependence. It represents spatial geometry rather than a new material species.
> - Each component is normalised to the *present* critical density here. The fraction relative to the instantaneous critical density also divides by $H(z)^2/H_0^2$.

> [!derivation] Derivation · Find when acceleration changes sign
> **1.** In a flat model with matter and positive $\Lambda$, neglect radiation at low redshift.
>
> **2.** The acceleration equation is proportional to $-\Omega_{m0}(1+z)^3/2+\Omega_{\Lambda0}$.
>
> **3.** Set it to zero to obtain
>
> $$
> 1+z_{\rm acc}=(2\Omega_{\Lambda0}/\Omega_{m0})^{1/3}.
> $$
>
> - Matter–vacuum *density equality* instead has the factor one rather than two. Pressure in the acceleration equation explains why these are different epochs.

> [!example] Compare the dominant terms using toy inputs · 🔵 Extra beyond
> - With $\Omega_{m0}=0.3$, $\Omega_{\Lambda0}=0.7$ and flat space, the acceleration changes sign near $z=0.67$, while equality occurs near $z=0.33$.
> - At $z=2$, the squared Hubble ratio is $0.3(27)+0.7=8.8$, so $H/H_0\simeq2.97$. These are illustrative parameters.
> - A fitted cosmology also depends on data, model, and parameter correlations.

### Use a separate integral for lookback time

- Differentiate $1+z=a_0/a(t)$ to get $\dot z=-(1+z)H$. Thus lookback time is $\int_0^z dz'/[(1+z')H(z')]$. Comoving distance instead has differential $c\,dz'/H(z')$ in the flat case.
- The extra redshift factor appears because distance integrates the coordinate speed $c/a$, while lookback counts the ticks of comoving clocks.
- Using the same integral for both would overestimate the time accumulated in high-redshift intervals.

> [!intuition] Distances and times weight history differently
> - Early on, the same interval of cosmic time moves a light ray across more fixed comoving grid cells because they are smaller.
> - The distance integral includes that factor. A comoving clock just counts the interval itself.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Spatial homogeneity and isotropy"] --> B
  B["Friedmann equations"] --> C
  C["Scale factor and redshift"] --> D["Distances and eras"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Expansion changes proper separation at fixed comoving coordinates. The Friedmann equation relates $H$ to density, curvature and $\Lambda$.
> - Photon redshift reports the ratio of scale factors.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. If $a$ doubles, how does a radiation energy density change?
2. What is $z$ for emission when $a=a_0/3$?

> [!solution]- Solutions
> 1. It falls by $2^4=16$.
> 2. $z=2$.

### Guided problem · Derive the age and a distance in a matter-only model

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Assume $k=0$, $\Lambda=0$ and pressureless matter. Normalise $a/a_0=1$ at observation. Derive $t_0$ in terms of $H_0$ and calculate the comoving transverse distance at $z=3$.
- Compare that with angular diameter and luminosity distances.

> [!solution]- Worked solution
> 1. From the density scaling, $H(z)=H_0(1+z)^{3/2}$. Also $a\propto t^{2/3}$, so $H(t)=2/(3t)$ and $t_0=2/(3H_0)$. This is a result for that idealised history, not a general relation between age and today's Hubble constant.
> 2. In a flat model $D_M=(c/H_0)\int_0^z(1+z')^{-3/2}dz'=(2c/H_0)[1-(1+z)^{-1/2}]$. At $z=3$ this is $c/H_0$.
> 3. The angular diameter distance is $c/(4H_0)$, and luminosity distance is $4c/H_0$. Both use the same geometry with different source-to-observer conversions. The ratio is $16=(1+z)^2$.
>
> **Final check.** At small $z$ the distance expansion starts at $cz/H_0$. That limiting agreement is a check of the sign and coordinate interpretation.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For a flat, radiation-only universe without $\Lambda$, determine the age ratio at scale factors $a_0/3$ and $a_0$.
2. An object at $z=1$ has angular diameter distance $1.6$ Gpc. Under photon conservation what luminosity distance is inferred?
3. Does measuring $\dot a>0$ at one time imply $\ddot a>0$ at that time?

> [!derivation]- Reasoning and checks
> 1. Conservation gives $\rho\propto a^{-4}$, whence $H\propto a^{-2}$. Integrating $\dot a\propto a^{-1}$ from the big bang gives $t\propto a^2$. The ratio is $1/9$.
> 2. One factor $1+z$ accounts for the difference between emission and reception scale factors and another relates luminosity flux to transverse distance. Thus $D_L=(1+z)^2D_A=6.4$ Gpc.
> 3. No. For a flat dust-only solution $a\propto t^{2/3}$ the first derivative is positive and the second negative. The first Friedmann equation constrains $H^2$, while the acceleration equation involves $\rho+3p/c^2$ and $\Lambda$.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]] §§12.1–12.4.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]] §8, cosmology.

