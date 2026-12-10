---
title: "GR01 Newtonian Gravity Tides and Free Fall"
subject: gravitation
type: chapter
chapter: 1
part: "I · Foundations"
depth: "GR I · final-year UG entry"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[CM04 Central Forces and Effective One-Dimensional Motion]]","[[ED01 Electrostatics - Review]]"]
tags: [subject/gravitation, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GR01 Newtonian Gravity Tides and Free Fall

[[Gravitation - Course Map]] · [[GR02 Spacetime Clocks Light Cones and Redshift]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · GR I · final-year UG entry

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Newtonian field equations, spherical gravity, inertial and gravitational mass, tidal motion and the local free-fall limit.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Compare two experiments. Drop one accelerometer and read its internal force sensor. Drop two nearby test masses with equal velocities and measure how their separation changes.
> - These measurements already distinguish a uniform gravitational pull from a tide before introducing spacetime curvature.

> [!key] After this chapter you can
> - Derive the Newtonian field and its flux from a gravitational potential.
> - Calculate relative acceleration of two falling bodies.
> - Separate accelerometer readings, tidal measurements and coordinate acceleration.

> [!definition] Definition · Field and tide
> - The gravitational field is acceleration per unit test mass in Newtonian motion. A tide is the difference in acceleration across a small spatial separation.
> - It is measured by comparing two falling bodies.

> [!postulate] Postulate · Newtonian gravitational model
> Use inverse-square attraction, superposition and equal gravitational-to-inertial mass ratio for the test bodies.

## What a falling observer can measure

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

- Drop two balls side by side from a short distance above Earth. Relative to the floor they both accelerate downward.
- Relative to a tiny freely falling laboratory, they are momentarily almost at rest. A precision measurement then shows them draw slightly closer together.
- Release them one above the other and they separate. The two observations distinguish a common acceleration from a gravitational gradient.

> [!intuition] Compare the two instruments
> - A supported accelerometer reads roughly $g$ because the floor pushes on it. An ideal falling accelerometer reads zero.
> - Two falling accelerometers separated by a baseline still register a changing separation if the field varies across the baseline.
> - A constellation of freely moving masses measures tides.

- In Newtonian notation a particle feels $m_g\mathbf g$ and responds with $m_i\mathbf a$.
- If $m_g/m_i$ is universal, choose units in which it is one and both masses fall with $\mathbf a=\mathbf g$, independent of composition within the test-body approximation.
- The weak equivalence principle concerns universal free fall. The Einstein equivalence principle adds that local non-gravitational physics in a freely falling frame has its special-relativistic form.
- Here local means a small enough spacetime region that tidal corrections are negligible for the measurement in question.

### The scale of the free-fall claim

- An ideal accelerometer measures the non-gravitational force per unit inertial mass acting to keep its parts together.
- On the floor, the restoring force is nonzero. When the laboratory and instrument are released together, their common gravitational acceleration disappears from this relative reading.
- The approximation uses a small test body, negligible self-gravity, and brief times or small regions over which gradients cannot noticeably separate its parts.

> [!intuition] Compare riding a lift and spanning an entire planet
> - A tiny falling lift can compare its own clock, accelerometer and ruler. It cannot remove differences between free fall on opposite sides of Earth.
> - “Local” measures the range of the apparatus relative to the scale on which the gravitational field varies.

> [!example] What each reading means · 🔵 Extra beyond
> - Hold a $0.20\,\mathrm{kg}$ accelerometer near Earth's surface. A stand supplies $1.96\,\mathrm N$ of upward force.
> - Release it in vacuum.
> - Its Newtonian downward acceleration is still $9.81\,\mathrm{m\,s^{-2}}$, but its accelerometer reading changes from about $9.81$ to about zero.
> - This translates directly to the proper acceleration distinction in GR. Its own worldline can be geodesic even as nearby free bodies drift relative to it.

## Potential, flux and spherical symmetry

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

Write $\mathbf g=-\nabla\Phi$. For an isolated mass $M$, choose $\Phi\to0$ at infinity:
$$
\Phi=-\frac{GM}{r},\qquad \mathbf g=-\frac{GM}{r^2}\hat{\mathbf r}.
$$
Across a sphere centred on the source the flux is $-4\pi GM$. For an arbitrary source density superpose the individual masses. The signed flux contributed by each element is $-4\pi G\,dm$ if inside the surface and zero if outside, since entering and leaving contributions then cancel. Gauss's law and the divergence theorem give
$$
\oint_{\partial V}\mathbf g\cdot d\mathbf A=-4\pi G M_{\rm enc},\qquad
\nabla\cdot\mathbf g=-4\pi G\rho,\qquad
\nabla^2\Phi=4\pi G\rho.
$$
- Dimensions agree because $\Phi$ is energy per mass in $\mathrm{m^2\,s^{-2}}$. Its Laplacian and $G\rho$ both have units $\mathrm{s^{-2}}$.
- In a spherical system with total radius $R$, symmetry implies $g_r(r)=-GM(<r)/r^2$. A uniform sphere has $g_r=-GM r/R^3$ inside and $-GM/r^2$ outside.
- A hollow spherical shell has zero interior field and a constant interior potential. Adding a constant to $\Phi$ leaves $\mathbf g$ independent of the chosen potential origin.

> [!intuition] A flux integral counts enclosed source
> - Outside a spherical source, each larger sphere collects exactly the same total inward flux through more area. This is the origin of $r^{-2}$.
> - In a uniform sphere, the enclosed mass grows as $r^3$ and wins over the growing area, so the field increases linearly toward the surface.

### Derive the shell theorem directly from the inverse-square law

<span class="scope-extra-book">extra · book</span> *Newtonian potential of a thin uniform spherical shell*

> [!theorem] Theorem · Newton's shell theorem
> For an inverse-square force, a thin uniform spherical shell produces zero force inside and the field of a central point mass outside.

> [!intuition] A constant potential can carry information
> A freely released test mass anywhere inside feels zero acceleration, yet moving it from the cavity to infinity requires work $GMm/R$. Figuring out whether an accelerometer responds or whether a distant reference can detect a potential difference requires deciding whether the observable uses a derivative or a difference.

> [!proof]+ Proof · Newton's shell theorem
>
> **1. Sum potentials over rings of equal polar angle.**
>
> Stand inside a thin shell. Material on the near side pulls more strongly per kilogram, so why is the net force zero? Add *potentials* first.
>
> For a shell of radius $R$, total mass $M$ and uniform surface density $\sigma=M/(4\pi R^2)$, put the observation point on the polar axis at distance $r$ from the centre.
>
> A surface element at polar angle $\theta$ lies at distance $s=\sqrt{r^2+R^2-2rR\cos\theta}$. Its contribution to potential per unit test mass is $-G\,dm/s$.
>
> A ring of that polar angle has mass $2\pi R^2\sigma\sin\theta\,d\theta$. Substitution gives
> $$
> \Phi(r)=-2\pi G R^2\sigma
> \int_0^\pi\frac{\sin\theta\,d\theta}{s}
> =-\frac{2\pi GR\sigma}{r}\int_{|R-r|}^{R+r} ds .
> $$
>
> **2. Compare the radial integrals inside and outside.**
>
> - The second step used $s\,ds=rR\sin\theta\,d\theta$. Outside, the length of the integration interval is $2R$, giving $\Phi=-GM/r$.
> - Inside it is $2r$, giving $\Phi=-GM/R$. At the centre that value follows by continuity or directly since every mass element is at distance $R$.
> - The potential is continuous at the surface. Its radial derivative jumps because the ideal thin shell places finite mass on a surface of zero thickness.

> [!derivation] Derivation
> **1.** Now build an extended spherical body out of shells.
>
> - Exterior shells add constants to the interior potential and disappear upon differentiation. Interior shells act like point masses at the centre.
>
> **2.** This proves the $M(<r)$ rule independently of using Gauss's law.
>
> **3.** It also states exactly where symmetry entered: at fixed $\theta$ each ring was uniformly weighted. An irregular shell generally produces an interior field.

- The inverse-square force, its superposition and the equality of inertial and passive gravitational mass are physical inputs to Newtonian gravity.
- This shell proof does not establish the equivalence principle experimentally. Strong-field relativistic gravity is outside the Newtonian approximation.

### Integrate inward to get the continuous potential

> [!derivation] Derivation
> **1.** Inside a uniform spherical body $\partial_r\Phi=GM r/R^3$.
>
> **2.** Integrate between $R$ and $r$ instead of inventing a separate zero of potential.
>
> **3.** Since $\Phi(R)=-GM/R$,
> $$
> \Phi(r)=-\frac{GM}{2R}\left(3-\frac{r^2}{R^2}\right),\qquad r\le R .
> $$
> The interior and exterior values and first derivatives agree at $R$. Their second derivatives need not, because the density jumps there in this model.
>
> **4.** The Poisson equation holds in each region. There is no surface delta because the first derivative is continuous.

> [!derivation] Derivation · Check the local differential equation at the centre
> **1.** In spherical symmetry $\nabla^2\Phi=r^{-2}\partial_r(r^2\partial_r\Phi)$.
>
> For the interior, $r^2\partial_r\Phi=GM r^3/R^3$, hence
>
> $$
> \begin{aligned}
> \nabla^2\Phi&=3GM/R^3\\
> &=4\pi G\rho
> \end{aligned}.
> $$
>
> **2.** At $r=0$ the limit is finite. Outside, $r^2\partial_r\Phi=GM$ is constant and the Laplacian vanishes.

> [!example] Energy and local acceleration in the same model · 🔵 Extra beyond
> - Using $GM/R=gR$ for the adopted Earth model, the surface-to-centre potential difference in magnitude is
>
>   $$
>   GM/(2R)=3.13\times10^7\,\mathrm{J\,kg^{-1}}.
>   $$
> - The acceleration *at* the centre is zero. A potential difference integrates the field along a path, so these two facts are compatible.

## Differentiate the field to find tides

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

> [!derivation] Derivation
> **1.** Take a nearby test particle at $\mathbf r+\boldsymbol\xi$. Taylor expand the field about the reference particle:
> $$
> \ddot\xi_i=g_i(\mathbf r+\boldsymbol\xi)-g_i(\mathbf r)
> =-\partial_i\partial_j\Phi(\mathbf r)\,\xi_j+O(|\boldsymbol\xi|^2).
> $$
> The matrix $\mathcal T_{ij}\equiv-\partial_i\partial_j\Phi$ is the Newtonian [[Tidal Tensor]]. Outside a spherical source
> $$
> \mathcal T_{ij}=\frac{GM}{r^3}(3n_i n_j-\delta_{ij}),\qquad \mathbf n=\hat{\mathbf r}.
> $$
> Apply it to $\mathbf n$ and to two perpendicular vectors.
>
> **2.** The radial eigenvalue is $2GM/r^3$, and both transverse eigenvalues are $-GM/r^3$.
>
> **3.** The trace is zero in vacuum even though each relative acceleration can be measurable.
>
> - In general $\operatorname{tr}\mathcal T=-4\pi G\rho$. Inside a uniform sphere all three eigenvalues equal $-GM/R^3$.

![[fig_gr01_tides.png|680]]
*Arrows show relative acceleration in a frame falling with the centre of a small cloud outside a spherical body. Radial separations increase and transverse separations decrease.*

> [!example] Two masses 10 m apart near Earth · 🔵 Extra beyond
> - Approximate Earth by a sphere with $R=6.371\times10^6\,\mathrm m$ and $GM/R^2=9.81\,\mathrm{m\,s^{-2}}$.
> - For radial separation $10\,\mathrm m$, $\Delta a\simeq 2g\Delta r/R=3.08\times10^{-5}\,\mathrm{m\,s^{-2}}$ outward relative to the reference.
> - For a transverse baseline of the same size the relative acceleration points inward and has half that magnitude.
> - These are small corrections to the common $9.81\,\mathrm{m\,s^{-2}}$ shared by the two masses.

> [!example] A two-kilometre-altitude check in a toy uniform Earth · 🔵 Extra beyond
> - At $r=R/2$ inside this model, the field magnitude is $4.905\,\mathrm{m\,s^{-2}}$.
> - For a radial distance change of $2.0\,\mathrm{km}$, the field magnitude rises by
>
>   $$
>   g\Delta r/R=3.08\times10^{-3}\,\mathrm{m\,s^{-2}}.
>   $$
> - Just above the surface the field magnitude instead falls at slope $-2g/R$. The model joins continuously at the surface, where its idealised density jumps.

### Derive the point-mass matrix and test its approximation

> [!derivation]+ Differentiate the force in the direction of the separation
> **1. Specify the observable.** Release two small test masses at $\mathbf x$ and $\mathbf x+\boldsymbol\xi$.
>
> - To first order in separation their relative acceleration is $\delta a_i=\mathcal T_{ij}\xi_j$, where $\mathcal T_{ij}=\partial_j a_i=-\partial_j\partial_i\Phi$.
> - Evaluate outside a point mass, where $r>0$.
>
> **2. Differentiate the distance.** In Cartesian coordinates $r^2=\sum_k x_k^2$. The chain rule gives
> $$
> 2r\,\partial_j r=2x_j,\qquad
> \partial_j r=\frac{x_j}{r},\qquad
> \partial_j r^{-n}=-n r^{-n-1}\frac{x_j}{r}.
> $$
> **3. Differentiate the potential twice.** Put $\Phi=-GM r^{-1}$ and $n_i=x_i/r$. On the second line differentiate the numerator and denominator separately.
> $$
> \begin{aligned}
> \partial_i\Phi&=(-GM)(-r^{-2})(x_i/r)=GM x_i r^{-3},\\
> \partial_j\partial_i\Phi&=GM\big[(\partial_j x_i)r^{-3}+x_i(\partial_j r^{-3})\big]\\
> &=GM\left[\frac{\delta_{ij}}{r^3}-3\frac{x_ix_j}{r^5}\right],\\
> \mathcal T_{ij}&=\frac{GM}{r^3}(3n_i n_j-\delta_{ij}).
> \end{aligned}
> $$
> **4. Read the stretch along an actual rod.** A radial unit rod has $\mathbf n\cdot\mathbf n=1$. A transverse unit rod $\mathbf e$ has $\mathbf n\cdot\mathbf e=0$. Therefore
> $$
> \mathcal T\mathbf n=(GM/r^3)(3\mathbf n-\mathbf n)=2(GM/r^3)\mathbf n,\qquad
> \mathcal T\mathbf e=(GM/r^3)(0-\mathbf e)=-(GM/r^3)\mathbf e .
> $$
> In a radial–transverse basis the diagonal is $(GM/r^3)(2,-1,-1)$. Any short separation decomposes along those directions. The trace check $2-1-1=0$ applies in vacuum.

> [!intuition] A tiny square changes shape before its area tells you much
> - Think of three small rods in mutually perpendicular directions. The radial rod stretches twice as fast, in its initial relative acceleration per length, as either tangential rod contracts.
> - The trace therefore vanishes outside the source. Its zero value encodes the summed change, while the distorted shape exposes individual tidal eigenvalues.

> [!derivation] Derivation · Compare with an exact finite-baseline difference
> **1.** For a radial offset $h$, let the positive direction point outward.
>
> **2.** The exact relative acceleration is $GM(1/r^2-1/(r+h)^2)$.
>
> **3.** Set $x=h/r$ and expand $(1+x)^{-2}=1-2x+3x^2+\cdots$. The relative acceleration is $(GM/r^2)(2h/r-3h^2/r^2+\cdots)$.
>
> **4.** The omitted term is small when $h/r\ll 1$.
>
> **5.** At $h=10$ m near Earth the first correction is about $2.4$ parts per million of the linear tidal term.
>
> **6.** At planetary scales, the linear approximation no longer tracks the exact field.

### Apply the result to a second physical setting

- A distant source pulls on both Earth and its oceans. For a far point mass $M_s$ at distance $D$, its common acceleration is $GM_s/D^2$, but its tidal coefficient is $GM_s/D^3$.
- This extra inverse distance changes how the Moon and Sun compare.
- Using rounded mass and distance ratios $M_{\rm Sun}/M_{\rm Moon}\simeq2.71\times10^7$ and $D_{\rm Sun}/D_{\rm Moon}\simeq389$, the ratio of solar to lunar tidal coefficients is about $0.46$.
- This is an illustrative static gradient comparison. Real ocean tides also depend on Earth rotation, coastlines and fluid response.

> [!connection] A tide is the bridge shared by this and the geometry chapter
> - Near the surface, normal forces and Newtonian acceleration are distinct. Near a relativistic body, a falling observer sets the connection to zero along the reference trajectory in a suitable frame.
> - Read [[GR03 Geodesics Curvature and Geodesic Deviation]] to see why that observer still measures curvature using a separation vector.

## Transform to a freely falling frame

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

- Let $\mathbf r=\mathbf X(t)+\mathbf x$, with $\ddot{\mathbf X}=\mathbf g(\mathbf X)$ and fixed axes.
- Then

  $$
  \ddot{\mathbf x}=\mathbf g(\mathbf X+\mathbf x)-\mathbf g(\mathbf X).
  $$
- A uniform $\mathbf g$ has disappeared from these equations. Its derivatives have survived.
- The GR replacement for this reasoning is a local inertial frame on a geodesic, where the connection vanishes at a point and the Riemann tensor controls relative acceleration.
- [[GR03 Geodesics Curvature and Geodesic Deviation]] makes the replacement explicit.

> [!pitfall] Potential, field and tide answer three measurements
> - Potential differences set an energy change per unit mass. First derivatives give the local Newtonian acceleration.
> - Second derivatives give relative acceleration. Vacuum around a mass requires $\nabla^2\Phi=0$, a constraint on the trace, and still permits nonzero tides.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Tides in a falling frame
> Compare radial stretching and transverse compression near a spherical Earth.
>
> ![[gr_free_fall.png|720]]
>
> **Try:** At a 10 m baseline and 2 s, the radial separation grows by about 62 μm. The transverse separation falls by about 31 μm in the same time.
>
> [▶ Open the tool in your browser](../Assets/interactive/gr_free_fall.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/gr_free_fall.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### From a uniform-field frame to a potential expansion

- In the translated frame expand $\Phi(\mathbf X+\mathbf x)=\Phi(\mathbf X)+x_i\partial_i\Phi(\mathbf X)+\frac12x_ix_j\partial_i\partial_j\Phi(\mathbf X)+\cdots$.
- The constant contributes no force. The term linear in $\mathbf x$ is exactly cancelled by the frame's inertial acceleration because $\ddot{\mathbf X}=-\nabla\Phi(\mathbf X)$.
- The effective local potential begins at quadratic order, and its gradient gives the relative acceleration $\mathcal T\mathbf x$.
- This argument also separates an arbitrary offset of $\Phi$ from genuine local information.

> [!example]- Predict the separation for a general initial offset
> - Keep the near-Earth tidal matrix constant during a short fall. For an initially comoving offset $(10,10,0)$ m, both components start at rest.
> - The radial adjustment in two seconds is about $+61.6\,\mu\mathrm m$; the transverse adjustment is $-30.8\,\mu\mathrm m$.
> - The vector need not keep pointing in the same direction because the eigenvalues differ. If the apparatus instead begins with relative velocity, add $\dot{\boldsymbol\xi}(0)t$ before comparing the curvature-induced change.

> [!pitfall] Compare directions before assigning a sign
> - In the radial direction gravity gets *weaker* farther out, so the more distant member accelerates outward relative to the reference even though both accelerate inward in the ground frame.
> - A positive tidal eigenvalue means stretching. It does not change the sign of the total gravitational force.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Mass density"] --> B["Poisson equation"]
  B --> C["Potential"]
  C --> D["Field and free fall"]
  D --> E["Relative acceleration"]
  E --> F["Spacetime curvature"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - $\mathbf g=-\nabla\Phi$ and $\nabla^2\Phi=4\pi G\rho$. A falling frame removes the uniform acceleration in its neighbourhood.
> - The Hessian of the potential determines tidal forces. For a point mass it stretches radially and compresses transversely.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Show that the ratio of the transverse and radial tidal eigenvalues of a point mass is independent of $M$ and $r$.
2. Two initially comoving masses have radial separation $10\,\mathrm m$ near Earth. Estimate the change after $2\,\mathrm s$ with the initial local tidal acceleration kept fixed.
3. Find the tidal tensor for $\Phi=\Phi_0+\mathbf b\cdot\mathbf r$.

> [!solution]- Solutions
> 1. The ratio is $-1/2$ because all eigenvalues share the factor $GM/r^3$.
> 2. $\tfrac12(3.08\times10^{-5})(2)^2=6.16\times10^{-5}\,\mathrm m$, about $62\,\mu\mathrm m$.
> 3. The Hessian is zero. The uniform field produces common acceleration and no Newtonian tides.

### Guided problem · Build a local tidal measurement from three baselines

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A freely falling lab releases three marker pairs at equal initial length $\ell_b$, with mutually perpendicular separation directions.
- Show what the sum of their fractional relative accelerations measures. Then compare two ideal measurements of the same sphere's source, one inside a constant-density region and one just outside.

> [!solution]- Worked solution
> 1. Let each initial separation be $\boldsymbol\xi_a=\ell_b\mathbf e_a$ in an orthonormal frame. Its longitudinal relative acceleration per length is $e_a^i\mathcal T_{ij}e_a^j$. Summing uses $\sum_a e_a^i e_a^j=\delta^{ij}$, giving $\operatorname{tr}\mathcal T=-4\pi G\rho$ independently of the apparatus orientation.
> 2. Inside a uniform sphere each eigenvalue is $-GM/R^3$. Taking the radius and surface gravity in the chapter gives $GM/R^3=g/R\simeq1.54\times10^{-6}\,\mathrm{s^{-2}}$. All baselines initially contract, and the summed reading is $-4.62\times10^{-6}\,\mathrm{s^{-2}}$. Just outside, one eigenvalue is $+3.08\times10^{-6}$ while the two perpendicular ones are $-1.54\times10^{-6}$ each. Their sum is zero, despite each individual separation changing.
> 3. A single local reading cannot normally distinguish orientation from density. Three independent directions separate the trace from directional distortion. In the relativistic theory the tidal tensor contracts the Riemann tensor with a particular observer's tangent, and different stress sources enter curvature via the Einstein equation. The three-baseline experiment is a clear Newtonian precursor.
>
> **Final check.** The idealised jump in trace tracks the abrupt density boundary. The radial gravitational acceleration itself is continuous as derived from the potential.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. What do the three eigenvalues of the Newtonian tidal tensor sum to inside uniform matter?
2. Two distant point masses have equal $M/D^2$ at a laboratory, but the second lies twice as far away. Which has the larger tidal coefficient?
3. What local measurement distinguishes a sealed cavity at the centre of a thin spherical shell from one in otherwise empty Newtonian space?

> [!derivation]- Reasoning and checks
> 1.
>
> $$
> \mathrm{tr}\,\mathcal T=-\nabla^2\Phi=-4\pi G\rho.
> $$
>
> Isotropy then gives each eigenvalue $-4\pi G\rho/3$. Neighbouring freely falling particles converge along each axis in this example.
> 2. Equal uniform acceleration implies $M_2=4M_1$. The tidal ratio is $4/2^3=1/2$. The nearer mass produces the larger tide despite their identical leading accelerations.
> 3. Every point in the cavity has the same potential and zero field due to the shell. Purely local Newtonian force and tidal measurements cannot distinguish them. Work measured while transporting a mass to an external reference can reveal the potential difference.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]], §8.4, Newtonian gravitational fields.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]], §4, equivalence principle and Newtonian limit.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/vector-calculus/integral-theorems.pdf|Avtar vector calculus, Integral theorems]]. Flux and the divergence theorem.

