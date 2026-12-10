---
title: "QF14 Radiative and Collider Calculations"
subject: qft
type: chapter
chapter: 14
part: "III · QFT II applications"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF08 Loop Corrections and Renormalisation]]","[[QF11 QCD and Colour Dynamics]]","[[QF12 Electroweak Theory Symmetry Breaking and Anomalies]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF14 Radiative and Collider Calculations

◀ [[QF13 Determinants Solitons and Instantons]] · [[Quantum Field Theory - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** QED magnetic moment and soft emission, QCD splitting and jet kinematics, Higgs widths and the scale anomaly.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - An on-shell external electron obeys $p^2=m^2$. A vertex describes its interaction with a photon. Lorentz symmetry and current conservation restrict the spin structures, while scalar form factors multiply those structures.
> - Projecting out one coefficient is analogous to taking a component of a vector in a chosen basis.

> [!key] After this chapter you can
> - Read the form factors in the on-shell electromagnetic vertex.
> - Connect a splitting kernel and a partial width to distinct experimental calculations.

> [!definition] Definition · Form factor and on-shell vertex
> A form factor is a scalar coefficient multiplying a symmetry-allowed tensor or spin structure. An on-shell external particle obeys its physical energy–momentum relation.

> [!assumption] Assumption · Electromagnetic vertex
> Use a parity-preserving current between equal-mass spinors and factor out the measured electric charge. Perturbative results retain the stated order in the coupling.

## A radiative correction exposes a second vertex structure

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7, 17, 19, 21 and projects; Schwartz on amplitudes and Higgs physics*

- For conserved coupling between on-shell spinors, the electromagnetic vertex can be parameterised by $\Gamma^\mu=F_1(q^2)\gamma^\mu+i\sigma^{\mu\nu}q_\nu F_2(q^2)/(2m)$ with

  $$
  \sigma^{\mu\nu}=\frac i2[\gamma^\mu,\gamma^\nu].
  $$
- The on-shell charge convention fixes $F_1(0)=1$.
- The Gordon identity rewrites $\bar u'\gamma^\mu u$ in terms of a convection current and a term proportional to $i\sigma^{\mu\nu}q_\nu/(2m)$.
- The magnetic moment therefore depends on $F_1(0)+F_2(0)$ and $a=(g-2)/2=F_2(0)$. The one-loop QED result $F_2(0)=\alpha/(2\pi)$ is finite.
- Deriving it requires projecting the Pauli structure from the regulated vertex and approaching $q^2=0$ only after combining denominators.
- Soft real emission meanwhile approximates the parent amplitude times a sum of factors $eQ_i(p_i\cdot\varepsilon)/(p_i\cdot k)$ with incoming and outgoing signs.
- Its squared logarithmically singular integral joins virtual corrections in inclusive cross sections.

> [!example] A first-order magnetic scale · 🔵 Extra beyond
> - With $\alpha\simeq1/137.036$, $\alpha/(2\pi)=0.0011614$. Higher orders and other interactions shift precision values.
> - This first term illustrates why a magnetic moment is a sensitive loop test.

### Get a finite anomalous moment from a parameter integral

An on-shell evaluation of the one-loop vertex introduces a small photon mass $\lambda_{\rm IR}$ as an intermediate infrared regulator. After projection on $i\sigma^{\mu\nu}q_\nu/(2m)$ and taking $q^2\to0$, a parameter representation is
$$
F_2(0)=\frac{\alpha}{2\pi}\int_0^1 dx\,
\frac{2x(1-x)^2}{(1-x)^2+x(\lambda_{\rm IR}/m)^2}.
$$
Set $\eta=\lambda_{\rm IR}/m$. For $0\le x<1$ write the integrand as $f_\eta(x)=2x/[1+x\eta^2/(1-x)^2]$.
- For each fixed interior $x$, $x\eta^2/(1-x)^2\to0$ as $\eta\to0$, hence $f_\eta(x)\to2x$.
- The denominator is at least one. Thus $0\le f_\eta(x)\le2x$ uniformly in $\eta$. Changing one endpoint has zero effect on the integral.
- Dominated convergence now licenses moving the limit inside:
$$
F_2(0)=\frac{\alpha}{2\pi}\lim_{\eta\to0}\int_0^1 f_\eta(x)\,dx
=\frac{\alpha}{2\pi}\int_0^1 2x\,dx
=\frac{\alpha}{2\pi}[x^2]_0^1=\frac{\alpha}{2\pi}.
$$

This explains why the finite Pauli contribution persists when the regulator is removed. The Dirac form factor and its momentum dependence must still be treated with vertex, external-leg and real-emission effects for inclusive observables.

> [!intuition] Different tensor structures expose different physics
> - Charge normalisation fixes the electrostatic response at zero momentum transfer. A term linear in momentum can survive in a magnetic coupling after extracting its coefficient.
> - Project onto the structure appropriate to the measurement before interpreting a loop result.

### Why a zero-momentum form factor measures the magnetic moment

<span class="scope-extra-book">extra · book</span> *On-shell current and the Gordon identity*

> [!proposition] Proposition · Magnetic moment from the on-shell vertex
> For a parity-preserving electromagnetic current with unit Dirac charge normalisation, the anomalous moment equals the Pauli form factor at zero momentum transfer.

> [!intuition] Two experiments on the same vertex
> - A uniform electrostatic potential measures the intercept. A weak magnetic field measures a spatial derivative of the response.
> - Charge normalisation can fix the first measurement while leaving a finite radiative correction in the second.

> [!derivation]+ Derivation · Magnetic moment from the on-shell vertex
>
> **1. Apply the external Dirac equations.**
>
> Let $q=p'-p$ be momentum given to a fermion of mass $m$. Set $\sigma^{\mu\nu}=i[\gamma^\mu,\gamma^\nu]/2$. Both external spinors obey the free Dirac equation. Acting with $\not{p}'$ to the left or $\not{p}$ to the right multiplies a spinor by $m$, so
> $$
> 2m\,\bar u'\gamma^\mu u
> =\bar u'(\not{p}'\gamma^\mu+\gamma^\mu\not{p})u
> =\bar u'[(p'+p)^\mu+i\sigma^{\mu\nu}q_\nu]u .
> $$
>
> **2. Identify convection and spin in the current.**
>
> - The second equality follows by splitting each gamma product into its anticommutator (the metric) and its commutator (the spin tensor).
> - In the vertex $F_1\gamma^\mu+F_2 i\sigma^{\mu\nu}q_\nu/(2m)$ this rewrites the convection term with coefficient $F_1$ and the spin term with coefficient $F_1+F_2$.
> - A static, spatially uniform scalar potential couples to the total charge and fixes $F_1(0)=1$ once that charge has been factored out.
> - A slowly varying vector potential couples the spatial spin term to the magnetic field, since multiplication by $i\mathbf q$ in momentum space is a spatial derivative and $\mathbf B=\nabla\times\mathbf A$.
>
> **3. Match the spin interaction to a measured moment.**
>
> - In the rest-frame Pauli limit the spin Hamiltonian is $-[e_f/(2m)][F_1(0)+F_2(0)]\,\boldsymbol\sigma\cdot\mathbf B$ for signed charge $e_f$.
> - Compare with $-g[e_f/(2m)]\,\mathbf S\cdot\mathbf B$, where $\mathbf S=\boldsymbol\sigma/2$. Thus $g=2[F_1(0)+F_2(0)]$ and $(g-2)/2=F_2(0)$.
> - Setting the loop coupling to zero returns $g=2$.
> - It is legitimate to take the coefficient at $q^2=0$ even though the spin term has an explicit $q$: the measurement extracts the *linear response to the curl* before taking the long-wavelength limit.

- The on-shell two-form-factor description here assumes a parity-preserving electromagnetic vertex. The one-loop parameter integral above uses the QED vertex projection as input.
- Higher-loop precision magnetic-moment calculations are outside this application.

## Hard emission and Higgs decays

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7, 17, 19, 21 and projects; Schwartz on amplitudes and Higgs physics*

- For a high-energy collinear quark splitting, let the outgoing quark keep longitudinal fraction $z$.
- The real emission rate factorises at leading order into $\alpha_s\,P_{qq}^{\rm real}(z)\,dz\,dk_\perp^2/(2\pi k_\perp^2)$ with $P_{qq}^{\rm real}=C_F(1+z^2)/(1-z)$.
- For $z=1/2$, $P_{qq}^{\rm real}=10/3$ in SU(3). The $z\to1$ pole corresponds to soft gluon emission. A full evolution kernel uses a plus prescription and endpoint terms to combine real and virtual contributions.
- For separated jets use the full matrix element and a jet algorithm.
- Anomalous scaling is visible even in a classically massless gauge theory: the quantum trace includes a term $\beta(g)G_{\mu\nu}^aG^{a\mu\nu}/(2g)$ in canonical normalisation.

For a scalar Higgs with Yukawa vertex $-im_f/v$, summing the fermion spins yields $2N_c(m_f/v)^2(m_h^2-4m_f^2)$. Two-body phase space supplies an additional factor $\sqrt{1-4m_f^2/m_h^2}/(16\pi m_h)$, giving
$$
\Gamma(h\to f\bar f)=\frac{N_c m_h m_f^2}{8\pi v^2}\left(1-\frac{4m_f^2}{m_h^2}\right)^{3/2}.
$$
- This formula uses tree parameters. QCD corrections and running masses matter for quarks. Photon and gluon pairs are loop-induced in the Standard Model.
- Two on-shell weak vectors require their full threshold energy; off-shell weak bosons give multibody channels below it.

> [!intuition] An allowed channel can still be hard to see
> The Higgs decay strength depends on the interaction, the accessible phase space and the background in the final state. The cleanest mass peak need not correspond to the largest branching fraction.

> [!example] Compare two light leptonic channels · 🔵 Extra beyond
> If $m_h$ is much larger than both lepton masses, the tree-level ratio of partial widths is $\Gamma_{\tau\tau}/\Gamma_{\mu\mu}\simeq(1.777/0.1057)^2\simeq283$. Phase-space factors change the ratio slightly.


![[fig_qf14_split.png|650]]
*Real quark-to-quark plus gluon splitting grows as the emitted gluon becomes soft. Virtual terms are needed for an inclusive evolution kernel.*

### Distinguish a mass effect from a flux or phase-space effect

- For the Higgs amplitude $y\bar u v$, sum final spins via $y^2\operatorname{tr}[(\not{p}_1+m)(\not{p}_2-m)]$.
- The odd traces vanish and the remainder is $4y^2(p_1\cdot p_2-m^2)$. With $m_h^2=2m^2+2p_1\cdot p_2$ it is $2y^2(m_h^2-4m^2)$.
- The factor $m_h^2-4m^2$ is already part of the matrix element and the two-body phase space adds another square root.
- A pseudoscalar vertex changes the trace and therefore the threshold dependence. This is why spin and parity can affect the shape of an opening channel.

> [!example] Compute a near-threshold suppression · 🔵 Extra beyond
> In a toy scalar decay with $m_h=10$ and $m_f=4$ in matching units, the multiplier $(1-4m_f^2/m_h^2)^{3/2}$ is $0.36^{3/2}=0.216$. Comparing with the high-energy formula would overestimate this partial width by a factor about $4.63$ if the Yukawa strength is kept fixed.

### See how an endpoint prescription changes a calculation

- The real splitting factor has a divergent integral at $z=1$. Its convolution with a smooth weight must account for virtual configurations with no resolved splitting.
- One way to see the subtraction is

  $$
  \int_0^1 dz\, [1/(1-z)]_+ f(z)=\int_0^1 dz\,(f(z)-f(1))/(1-z).
  $$
- For $f(z)=z$ the result is $-1$, finite. Complete kernels combine this convention with explicit endpoint terms fixed by the relevant number or momentum sum rule.
- Real radiation pushes momentum into other channels while inclusive normalisations track both contributions.

> [!pitfall] A partial width need not rank detector signatures
> - A rare clean channel can give a sharper fitted peak than a large branch with unresolved products. Use [[NP08 The Standard Model in Measurements]] to connect partial widths to efficiencies and backgrounds.
> - [[NP06 QCD Phenomenology and Partons]] makes the same distinction for jets and resolution.

## Revisit Compton scattering from kinematics to a limit

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §5.5; Schwartz §13.5*

- For an electron initially at rest, $p=(m,\mathbf0)$, with incident photon $k$ and outgoing photon $k'$, use $p'=p+k-k'$ and impose $p'^2=m^2$.
- The terms $k^2$ and $k'^2$ vanish.
- Divide the remaining relation by two to get

  $$
  m(\omega-\omega')=\omega\omega'(1-\cos\theta).
  $$
- Hence

  $$
  \omega'/\omega=[1+(\omega/m)(1-\cos\theta)]^{-1}.
  $$
- The angle controls the momentum transfer, so even at fixed incident energy the scattered photon does not have one unique energy.

The two diagrams exchange their photon order along the electron line, with denominators $2p\cdot k$ and $-2p\cdot k'$. Summing both makes the Ward replacement cancel as in [[QF05 Quantising Spinors and Photons]]. The unpolarised tree-level laboratory result is
$$
\frac{d\sigma}{d\Omega}
=\frac{\alpha^2}{2m^2}r^2\left(r+\frac1r-\sin^2\theta\right),
\qquad r=\frac{\omega'}{\omega}.
$$
- One factor of $r^2$ is explicit in the conversion of amplitude and phase space to lab variables. The angular bracket describes the rest of the spin and kinematics dependence.
- For $\omega/m\ll1$, $r\to1$ and the result reduces to $(\alpha^2/2m^2)(1+\cos^2\theta)$. Integrating the limit gives the Thomson cross section $8\pi\alpha^2/(3m^2)$.

> [!example] Large recoil changes a backward event · 🔵 Extra beyond
> - At $\omega=m$ and $\theta=\pi$, $r=1/3$. The angular cross section divided by its low-energy value at the same angle is $(1/9)(1/3+3)/2=5/27\simeq0.185$.
> - At $\theta=0$, the photon keeps its energy and the angular cross section matches the forward low-energy value at tree level.
> - The difference comes from recoil and spin weighting, not from choosing different couplings.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Amplitude"] -->
  B["Kinematic limits"] -->
  C["Inclusive observables"] -->
  D["Precision tests"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Form factors encode radiative corrections and infrared-safe observables require the right sum over states. A decay width combines interaction strengths with available phase space.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. How does the high-energy small-mass Higgs fermionic width scale with mass at fixed $m_h$?
2. Why does the splitting approximation alone fail for three widely separated hard jets?

> [!solution]- Solutions
> 1. As $N_c m_f^2$ at leading order.
> 2. It retains only the enhanced collinear limit and misses nonsingular pieces of the full matrix element.

### Guided problem · Find what dependence survives in a partial-width ratio

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Consider a toy scalar of mass $12$ decaying to two fermion species, with masses $1$ and $5$ in matching units and the same colour multiplicity.
- Their couplings are proportional to their masses. Compare the widths with and without the exact phase-space factor.

> [!solution]- Worked solution
> 1. At high energy the ratio of heavier to lighter channels would be $5^2/1^2=25$. This keeps the Yukawa mass dependence and approximates both final velocities by one.
> 2. Use $\beta_f=\sqrt{1-4m_f^2/m_h^2}$. For mass five the squared velocity is $11/36$, while for mass one it is $35/36$. The exact tree-level ratio is $25(11/35)^{3/2}\simeq4.40$. The heavy coupling is larger, but the heavier channel loses both available phase space and spinor amplitude strength.
> 3. For $m_h\le10$, the heavier on-shell channel closes, and the high-energy ratio is meaningless. In a real measurement, running parameters and radiative corrections may affect the ratios further. The qualitative lesson follows from checking the two-body threshold first.
>
> **Final check.** A common colour multiplicity and common scalar mass cancel from the ratio. Neither cancellation removes the velocity dependence.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For a signed charge $q$ and $F_1(0)=1$, suppose $F_2(0)=0.002$. Find $g$ and which quantity was changed.
2. How does the soft emission factor behave if the photon energy is reduced tenfold at fixed angle to a massive charged particle?
3. For a scalar decaying to a fermion pair just above threshold, why can the width scale as the cube of the final speed?

> [!derivation]- Reasoning and checks
> 1. The Gordon decomposition gives
>
> $$
> \begin{aligned}
> g&=2(1+0.002)\\
> &=2.004
> \end{aligned}.
> $$
>
> The electric charge stays fixed through $F_1(0)$, while the coefficient of the spin–magnetic-field term increases.
> 2. $p\cdot k$ is linear in the soft energy and $p\cdot\varepsilon$ stays finite, so the leading amplitude factor grows tenfold. The one-photon measure supplies $\omega d\omega$, giving a logarithmic $d\omega/\omega$ after squaring away from a collinear singularity.
> 3. Two-body phase space supplies one power of $\beta$. The scalar spin trace contains $p_1\cdot p_2-m_f^2=(m_h^2-4m_f^2)/2$, proportional to $\beta^2$. Their product yields $\beta^3$, so a heavy fermion's larger Yukawa coupling need not overcome threshold suppression.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§6.2–6.5, 7.4, 17.2–17.5, 19.5, 21.3 and the gluon-jet and Higgs projects.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on QED form factors, QCD jets and the Higgs boson.

