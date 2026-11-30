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

> [!key] After this chapter you can
> - Read the form factors in the on-shell electromagnetic vertex.
> - Connect a splitting kernel and a partial width to distinct experimental calculations.

## A radiative correction exposes a second vertex structure

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7, 17, 19, 21 and projects; Schwartz on amplitudes and Higgs physics*

For conserved coupling between on-shell spinors, the electromagnetic vertex can be parameterised by $\Gamma^\mu=F_1(q^2)\gamma^\mu+i\sigma^{\mu\nu}q_\nu F_2(q^2)/(2m)$ with $\sigma^{\mu\nu}=\frac i2[\gamma^\mu,\gamma^\nu]$. The on-shell charge convention fixes $F_1(0)=1$. The Gordon identity rewrites $\bar u'\gamma^\mu u$ in terms of a convection current and a term proportional to $i\sigma^{\mu\nu}q_\nu/(2m)$. The magnetic moment therefore depends on $F_1(0)+F_2(0)$ and $a=(g-2)/2=F_2(0)$. The one-loop QED result $F_2(0)=\alpha/(2\pi)$ is finite. Deriving it requires projecting the Pauli structure from the regulated vertex and approaching $q^2=0$ only after combining denominators. Soft real emission meanwhile approximates the parent amplitude times a sum of factors $eQ_i(p_i\cdot\varepsilon)/(p_i\cdot k)$ with incoming and outgoing signs. Its squared logarithmically singular integral joins virtual corrections in inclusive cross sections.

> [!example] A first-order magnetic scale · 🔵 Extra beyond
> With $\alpha\simeq1/137.036$, $\alpha/(2\pi)=0.0011614$. Higher orders and other interactions shift precision values. This first term illustrates why a magnetic moment is a sensitive loop test.

### Get a finite anomalous moment from a parameter integral

An on-shell evaluation of the one-loop vertex introduces a small photon mass $\lambda_{\rm IR}$ as an intermediate infrared regulator. After projection on $i\sigma^{\mu\nu}q_\nu/(2m)$ and taking $q^2\to0$, a parameter representation is
$$
F_2(0)=\frac{\alpha}{2\pi}\int_0^1 dx\,
\frac{2x(1-x)^2}{(1-x)^2+x(\lambda_{\rm IR}/m)^2}.
$$
For fixed $x<1$ the factor of $(1-x)^2$ cancels in the regulator-free limit. The integrand is bounded by $2x$ throughout the interval and has pointwise limit $2x$ except at the endpoint, so its integral tends to one. This explains why the finite Pauli contribution persists when the regulator is removed. The Dirac form factor and its momentum dependence must still be treated with vertex, external-leg and real-emission effects for inclusive observables.

> [!intuition] Different tensor structures expose different physics
> Charge normalisation fixes the electrostatic response at zero momentum transfer. A term linear in momentum can survive in a magnetic coupling after extracting its coefficient. Project onto the structure appropriate to the measurement before interpreting a loop result.

## Hard emission and Higgs decays

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7, 17, 19, 21 and projects; Schwartz on amplitudes and Higgs physics*

For a high-energy collinear quark splitting, let the outgoing quark keep longitudinal fraction $z$. The real emission rate factorises at leading order into $\alpha_s\,P_{qq}^{\rm real}(z)\,dz\,dk_\perp^2/(2\pi k_\perp^2)$ with $P_{qq}^{\rm real}=C_F(1+z^2)/(1-z)$. For $z=1/2$, $P_{qq}^{\rm real}=10/3$ in SU(3). The $z\to1$ pole corresponds to soft gluon emission. A full evolution kernel uses a plus prescription and endpoint terms to combine real and virtual contributions. For separated jets use the full matrix element and a jet algorithm. Anomalous scaling is visible even in a classically massless gauge theory: the quantum trace includes a term $\beta(g)G_{\mu\nu}^aG^{a\mu\nu}/(2g)$ in canonical normalisation.

For a scalar Higgs with Yukawa vertex $-im_f/v$, summing the fermion spins yields $2N_c(m_f/v)^2(m_h^2-4m_f^2)$. Two-body phase space supplies an additional factor $\sqrt{1-4m_f^2/m_h^2}/(16\pi m_h)$, giving
$$
\Gamma(h\to f\bar f)=\frac{N_c m_h m_f^2}{8\pi v^2}\left(1-\frac{4m_f^2}{m_h^2}\right)^{3/2}.
$$
This formula uses tree parameters. QCD corrections and running masses matter for quarks. Photon and gluon pairs are loop-induced in the Standard Model. Two on-shell weak vectors require their full threshold energy; off-shell weak bosons give multibody channels below it.

> [!intuition] An allowed channel can still be hard to see
> The Higgs decay strength depends on the interaction, the accessible phase space and the background in the final state. The cleanest mass peak need not correspond to the largest branching fraction.

> [!example] Compare two light leptonic channels · 🔵 Extra beyond
> If $m_h$ is much larger than both lepton masses, the tree-level ratio of partial widths is $\Gamma_{\tau\tau}/\Gamma_{\mu\mu}\simeq(1.777/0.1057)^2\simeq283$. Phase-space factors change the ratio slightly.


![[fig_qf14_split.png|650]]
*Real quark-to-quark plus gluon splitting grows as the emitted gluon becomes soft. Virtual terms are needed for an inclusive evolution kernel.*

### Distinguish a mass effect from a flux or phase-space effect

For the Higgs amplitude $y\bar u v$, sum final spins via $y^2\operatorname{tr}[(\slashed p_1+m)(\slashed p_2-m)]$. The odd traces vanish and the remainder is $4y^2(p_1\cdot p_2-m^2)$. With $m_h^2=2m^2+2p_1\cdot p_2$ it is $2y^2(m_h^2-4m^2)$. The factor $m_h^2-4m^2$ is already part of the matrix element and the two-body phase space adds another square root. A pseudoscalar vertex changes the trace and therefore the threshold dependence. This is why spin and parity can affect the shape of an opening channel.

> [!example] Compute a near-threshold suppression · 🔵 Extra beyond
> In a toy scalar decay with $m_h=10$ and $m_f=4$ in matching units, the multiplier $(1-4m_f^2/m_h^2)^{3/2}$ is $0.36^{3/2}=0.216$. Comparing with the high-energy formula would overestimate this partial width by a factor about $4.63$ if the Yukawa strength is kept fixed.

### See how an endpoint prescription changes a calculation

The real splitting factor has a divergent integral at $z=1$. Its convolution with a smooth weight must account for virtual configurations with no resolved splitting. One way to see the subtraction is $\int_0^1 dz\, [1/(1-z)]_+ f(z)=\int_0^1 dz\,(f(z)-f(1))/(1-z)$. For $f(z)=z$ the result is $-1$, finite. Complete kernels combine this convention with explicit endpoint terms fixed by the relevant number or momentum sum rule. Real radiation pushes momentum into other channels while inclusive normalisations track both contributions.

> [!pitfall] A partial width need not rank detector signatures
> A rare clean channel can give a sharper fitted peak than a large branch with unresolved products. Use [[NP08 The Standard Model in Measurements]] to connect partial widths to efficiencies and backgrounds. [[NP06 QCD Phenomenology and Partons]] makes the same distinction for jets and resolution.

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

> [!example]- Solutions
> 1. As $N_c m_f^2$ at leading order.
> 2. It retains only the enhanced collinear limit and misses nonsingular pieces of the full matrix element.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§6.2–6.5, 7.4, 17.2–17.5, 19.5, 21.3 and the gluon-jet and Higgs projects.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on QED form factors, QCD jets and the Higgs boson.

