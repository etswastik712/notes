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

> [!key] After this chapter you can
> - Derive the Newtonian field and its flux from a gravitational potential.
> - Calculate relative acceleration of two falling bodies.
> - Separate accelerometer readings, tidal measurements and coordinate acceleration.

## What a falling observer can measure

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

Drop two balls side by side from a short distance above Earth. Relative to the floor they both accelerate downward. Relative to a tiny freely falling laboratory, they are momentarily almost at rest. A precision measurement then shows them draw slightly closer together. Release them one above the other and they separate. The two observations distinguish a common acceleration from a gravitational gradient.

> [!intuition] Compare the two instruments
> A supported accelerometer reads roughly $g$ because the floor pushes on it. An ideal falling accelerometer reads zero. Two falling accelerometers separated by a baseline still register a changing separation if the field varies across the baseline. A constellation of freely moving masses measures tides.

In Newtonian notation a particle feels $m_g\mathbf g$ and responds with $m_i\mathbf a$. If $m_g/m_i$ is universal, choose units in which it is one and both masses fall with $\mathbf a=\mathbf g$, independent of composition within the test-body approximation. The weak equivalence principle concerns universal free fall. The Einstein equivalence principle adds that local non-gravitational physics in a freely falling frame has its special-relativistic form. Here local means a small enough spacetime region that tidal corrections are negligible for the measurement in question.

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
Dimensions agree because $\Phi$ is energy per mass in $\mathrm{m^2\,s^{-2}}$. Its Laplacian and $G\rho$ both have units $\mathrm{s^{-2}}$. In a spherical system with total radius $R$, symmetry implies $g_r(r)=-GM(<r)/r^2$. A uniform sphere has $g_r=-GM r/R^3$ inside and $-GM/r^2$ outside. A hollow spherical shell has zero interior field and a constant interior potential. Adding a constant to $\Phi$ leaves $\mathbf g$ independent of the chosen potential origin.

> [!intuition] A flux integral counts enclosed source
> Outside a spherical source, each larger sphere collects exactly the same total inward flux through more area. This is the origin of $r^{-2}$. In a uniform sphere, the enclosed mass grows as $r^3$ and wins over the growing area, so the field increases linearly toward the surface.

## Differentiate the field to find tides

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

Take a nearby test particle at $\mathbf r+\boldsymbol\xi$. Taylor expand the field about the reference particle:
$$
\ddot\xi_i=g_i(\mathbf r+\boldsymbol\xi)-g_i(\mathbf r)
=-\partial_i\partial_j\Phi(\mathbf r)\,\xi_j+O(|\boldsymbol\xi|^2).
$$
The matrix $\mathcal T_{ij}\equiv-\partial_i\partial_j\Phi$ is the Newtonian [[Tidal Tensor]]. Outside a spherical source
$$
\mathcal T_{ij}=\frac{GM}{r^3}(3n_i n_j-\delta_{ij}),\qquad \mathbf n=\hat{\mathbf r}.
$$
Apply it to $\mathbf n$ and to two perpendicular vectors. The radial eigenvalue is $2GM/r^3$, and both transverse eigenvalues are $-GM/r^3$. The trace is zero in vacuum even though each relative acceleration can be measurable. In general $\operatorname{tr}\mathcal T=-4\pi G\rho$. Inside a uniform sphere all three eigenvalues equal $-GM/R^3$.

![[fig_gr01_tides.png|680]]
*Arrows show relative acceleration in a frame falling with the centre of a small cloud outside a spherical body. Radial separations increase and transverse separations decrease.*

> [!example] Two masses 10 m apart near Earth · 🔵 Extra beyond
> Approximate Earth by a sphere with $R=6.371\times10^6\,\mathrm m$ and $GM/R^2=9.81\,\mathrm{m\,s^{-2}}$. For radial separation $10\,\mathrm m$, $\Delta a\simeq 2g\Delta r/R=3.08\times10^{-5}\,\mathrm{m\,s^{-2}}$ outward relative to the reference. For a transverse baseline of the same size the relative acceleration points inward and has half that magnitude. These are small corrections to the common $9.81\,\mathrm{m\,s^{-2}}$ shared by the two masses.

> [!example] A two-kilometre-altitude check in a toy uniform Earth · 🔵 Extra beyond
> At $r=R/2$ inside this model, the field magnitude is $4.905\,\mathrm{m\,s^{-2}}$. For a radial distance change of $2.0\,\mathrm{km}$, the field magnitude rises by $g\Delta r/R=3.08\times10^{-3}\,\mathrm{m\,s^{-2}}$. Just above the surface the field magnitude instead falls at slope $-2g/R$. The model joins continuously at the surface, where its idealised density jumps.

## Transform to a freely falling frame

<span class="scope-extra-book">extra · book</span> *Schutz §8.4; Carroll §4; Avtar vector calculus*

Let $\mathbf r=\mathbf X(t)+\mathbf x$, with $\ddot{\mathbf X}=\mathbf g(\mathbf X)$ and fixed axes. Then $\ddot{\mathbf x}=\mathbf g(\mathbf X+\mathbf x)-\mathbf g(\mathbf X)$. A uniform $\mathbf g$ has disappeared from these equations. Its derivatives have survived. The GR replacement for this reasoning is a local inertial frame on a geodesic, where the connection vanishes at a point and the Riemann tensor controls relative acceleration. [[GR03 Geodesics Curvature and Geodesic Deviation]] makes the replacement explicit.

> [!pitfall] Potential, field and tide answer three measurements
> Potential differences set an energy change per unit mass. First derivatives give the local Newtonian acceleration. Second derivatives give relative acceleration. Vacuum around a mass requires $\nabla^2\Phi=0$, a constraint on the trace, and still permits nonzero tides.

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
> $\mathbf g=-\nabla\Phi$ and $\nabla^2\Phi=4\pi G\rho$. A falling frame removes the uniform acceleration in its neighbourhood. The Hessian of the potential determines tidal forces. For a point mass it stretches radially and compresses transversely.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Show that the ratio of the transverse and radial tidal eigenvalues of a point mass is independent of $M$ and $r$.
2. Two initially comoving masses have radial separation $10\,\mathrm m$ near Earth. Estimate the change after $2\,\mathrm s$ with the initial local tidal acceleration kept fixed.
3. Find the tidal tensor for $\Phi=\Phi_0+\mathbf b\cdot\mathbf r$.

> [!example]- Solutions
> 1. The ratio is $-1/2$ because all eigenvalues share the factor $GM/r^3$.
> 2. $\tfrac12(3.08\times10^{-5})(2)^2=6.16\times10^{-5}\,\mathrm m$, about $62\,\mu\mathrm m$.
> 3. The Hessian is zero. The uniform field produces common acceleration and no Newtonian tides.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Bernard F Schutz - A First Course in General Relativity (2009).pdf|Schutz]], §8.4, Newtonian gravitational fields.
- [[Sean M. Carroll - Lecture notes on general relativity (1997).pdf|Carroll]], §4, equivalence principle and Newtonian limit.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/vector-calculus/integral-theorems.pdf|Avtar vector calculus, Integral theorems]]. Flux and the divergence theorem.

