---
title: "QF11 QCD and Colour Dynamics"
subject: qft
type: chapter
chapter: 11
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GT11 Matrix Lie Groups and Colour Representations]]","[[QF10 Yang–Mills Fields and Gauge Fixing]]","[[QF09 Running Couplings and Effective Actions]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF11 QCD and Colour Dynamics

◀ [[QF10 Yang–Mills Fields and Gauge Fixing]] · [[Quantum Field Theory - Course Map]] · [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** QCD action, colour factors, asymptotic freedom, confinement, chiral symmetry and the partonic regime.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A flavour is a quark species such as up or down. Colour is its three-component gauge index. A rotation of the colour basis mixes the components of a given flavour.
> - The strong coupling measures the strength of their interaction at a specified resolution. The number of active flavours affects the scale dependence.

> [!key] After this chapter you can
> - Compute the sign and size of short-distance colour interactions.
> - Explain running, confinement and residual nuclear forces as different parts of the same hierarchy.

> [!definition] Definition · Colour representation and resolution
> A representation specifies how the components of a quark or gluon rotate when the colour basis changes. A resolution scale sets the size of the distances probed by a measurement.

> [!model] Model · QCD field content
> Use an SU(3) gauge field and Dirac quarks in its fundamental representation. Short-distance running assumes weak coupling and counts the flavours active at that scale.

## Colour algebra in the Lagrangian

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §§16.5–17.6 and 19.3; Schwartz on QCD*

- The QCD Lagrangian is $-\frac14G^a_{\mu\nu}G^{a\mu\nu}+\sum_f\bar q_f(i\gamma^\mu D_\mu-m_f)q_f$ with gauge group $SU(3)_c$ and $D_\mu=\partial_\mu-ig_sG_\mu^aT^a$.
- Flavour labels quark types, while colour labels the three-dimensional representation for each one. Gluons are in the adjoint and their cubic and quartic interactions follow from the curvature.
- Meson colour indices contract to the singlet $\delta^i{}_j$, while ordinary baryons have an antisymmetric $\epsilon_{ijk}$.
- These singlet structures constrain the remaining spin, flavour and spatial factors by the Pauli principle.

- At short distance a nonrelativistic one-gluon exchange gives $V_R(r)=\alpha_s(T_1\cdot T_2)_R/r$. Combining two generators and squaring yields $T_1\cdot T_2=(C_R-C_1-C_2)/2$.
- Thus a colour-singlet $q\bar q$ attracts with coefficient $-4/3$ and an octet has $+1/6$. This comparison is for a colour-channel calculation; isolated coloured constituents are absent from the physical asymptotic spectrum.

> [!example] A colour factor becomes a scale estimate · 🔵 Extra beyond
> - For $\alpha_s=0.2$ and $r^{-1}=2\,\mathrm{GeV}$ the singlet exchange gives $V\simeq-0.533\,\mathrm{GeV}$ and the octet gives $+0.0667\,\mathrm{GeV}$.
> - The calculation demonstrates the tree-level sign and normalisation. Real binding energies also depend on motion and nonperturbative contributions.

### Work out singlet colour without choosing red, green or blue axes

> [!derivation]+ Resolve a colour exchange into two index contractions
> **1.** For generators in the fundamental normalisation, add $T^0=I/\sqrt{2N}$ to form an orthonormal basis of all $N\times N$ Hermitian matrices under $2\operatorname{tr}(T^AT^B)$. For any matrix $M$, expand in that basis. The coefficients follow by multiplying by $T^A$ and taking the trace:
> $$
> \begin{aligned}
> M&=\sum_A c_AT^A,\qquad c_A=2\operatorname{tr}(T^A M),\\
> M_{ij}&=2\sum_{A,k,l}(T^A)_{ij}(T^A)_{kl}M_{lk}.
> \end{aligned}
> $$
> Choose $M$ with just its $lk$ entry equal to one. Its $ij$ entry is $\delta_{il}\delta_{jk}$, so comparing the two expressions gives
>
> $$
> \sum_A(T^A)_{ij}(T^A)_{kl}=\delta_{il}\delta_{jk}/2.
> $$
>
> Subtract the identity term to get
> $$
> \sum_a(T^a)_{ij}(T^a)_{kl}
> =\tfrac12(\delta_{il}\delta_{jk}-\delta_{ij}\delta_{kl}/N).
> $$
> The two terms show how a colour amplitude rearranges neighbouring labels and how the traceless projection removes the unwanted singlet generator. Individual components depend on the chosen basis.
>
> **2.** The Casimir or a sum over physical colour factors is invariant.

> [!derivation] Derivation · Compute the diquark channel as another check
> **1.** Acting on a tensor of two fundamental indices, the identity gives
>
> $$
> T_1\cdot T_2=(\mathsf P-I/N)/2,
> $$
>
> with $\mathsf P$ the interchange of the indices. In SU(3), the antisymmetric $\bar3$ has $\mathsf P=-1$ and eigenvalue $-2/3$.
>
> **2.** The symmetric $6$ has $\mathsf P=+1$ and eigenvalue $+1/3$.
>
> **3.** This fixes the one-gluon-exchange sign in each channel.
>
> **4.** It does not turn an isolated coloured diquark into a free observed particle.

> [!intuition] A colour singlet carries no uncompensated generator
> - Represent a colour-neutral quark–antiquark state by the identity matrix divided by $\sqrt N$. Conjugating it by any colour rotation changes nothing.
> - Multiplying it by the total generator produces the commutator with the identity, which is zero.

## Why the coupling changes with resolution

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §§16.5–17.6 and 19.3; Schwartz on QCD*

At one loop, $\mu\,dg_s/d\mu=-\beta_0g_s^3/(16\pi^2)$, with $\beta_0=(11/3)C_A-(4/3)T_Fn_f=11-2n_f/3$. The quark term screens colour, while the gauge and ghost sector in a covariant calculation produces the net antiscreening term. Integrating for $\alpha_s=g_s^2/(4\pi)$ gives
$$
\alpha_s(\mu)=\frac{4\pi}{\beta_0\ln(\mu^2/\Lambda^2)}
$$
- for a fixed active-flavour count and at scales safely larger than $\Lambda$. Match effective theories across quark thresholds.
- The log running slows the variation at high $\mu$, enabling perturbative predictions for suitably inclusive observables.

> [!example] Two scales in a fixed-flavour model · 🔵 Extra beyond
> For $n_f=5$ and toy $\Lambda=0.20\,\mathrm{GeV}$, the one-loop expression gives $\alpha_s(10\,\mathrm{GeV})=0.2095$ and $\alpha_s(100\,\mathrm{GeV})=0.1319$. These values demonstrate the dependence within one effective flavour count.

### Calculate the one-loop coefficient in a weak background field

<span class="scope-extra-book">extra · book</span> *QFT II · background-field method, Peskin–Schroeder §§16.6–16.7*

> [!proposition] Proposition · One-loop running of the strong coupling
> At weak coupling the gauge and Dirac-quark fluctuations contribute respectively positive and negative terms to the first QCD beta coefficient in the convention used here.

> [!intuition] Count spin response as well as orbital response
> - A charged scalar's orbital factor alone decreases at order $B^2$. The spin-one field's magnetic response is large enough to reverse it, even after redundant gauge modes are removed.
> - Counting eight gluons and a number of quarks without their spin and charge weights could never give the running coefficient.

> [!derivation]+ Derivation · One-loop running of the strong coupling
>
> **1. Choose a field whose energy measures the coupling.**
>
> - Why do gauge fields and quarks contribute with different signs, and where does $11$ come from? Measure the energy of a slowly varying test colour field.
> - Rescale the potential to absorb $g$ into the connection, choose a generator $H$ with $\mathrm{tr}_{F}H^2=1/2$, and take the background field strength to be $BH$ in the $12$ plane.
> - Its classical Euclidean action density is $B^2/(2g^2)$. A fluctuation in an eigenstate of $H$ behaves in this background like a field of Abelian charge $q$, the eigenvalue.
> - A quantum correction proportional to $B^2$ thus measures the change in $1/g^2$.
>
> **2. Count the orbital modes.**
>
> - In a gauge with potential proportional to $Bx_1$ along direction 2, a Fourier mode of momentum $p_2$ sees $-\partial_1^2+(p_2-qBx_1)^2$.
> - This is a displaced oscillator with eigenvalues $(2n+1)|qB|$. The allowed oscillator centres occupy the sample with degeneracy per area $|qB|/(2\pi)$, since adjacent allowed $p_2$ differ by $2\pi/L_2$.
> - Summing $e^{-s(2n+1)|qB|}$ as a geometric series gives $1/[2\sinh(s|qB|)]$. The two remaining free directions have a Gaussian integral $1/(4\pi s)$.
> - The heat trace per volume is therefore $(4\pi s)^{-2}x/\sinh x$, where $x=sqB$. Its small-$s$ expansion starts at $1-x^2/6$ inside the free prefactor.
>
> **3. Include vector, fermion and ghost weights.**
>
> - The quadratic vector operator in background Feynman gauge has its covariant Laplacian plus the spin term proportional to $2i q F_{\mu\nu}$.
> - For this field only the $12$ block mixes. Diagonalising its two circular polarisations gives opposite shifts $\pm2qB$ and two unshifted components.
> - The spin trace is $2+2\cosh 2x$. The vector Gaussian contributes half a trace-log, and a complex scalar ghost subtracts one.
> - Their combined spin weight is $(2+2\cosh 2x)/2-1=\cosh 2x$. For a Dirac fermion, squaring the Dirac operator produces shifts $\pm qB$, each twice, from its spin commutator.
> - The fermion determinant gives the opposite sign and squaring gives a factor one-half. Its weight is $-2\cosh x$.
>
> **4. Read the logarithm as a change in the coupling.**
>
> - Multiply by the orbital factor. In the gauge sector the quadratic coefficient is $2-1/6=11/6$. Per Dirac fermion it is $-2(1/2-1/6)=-2/3$.
> - Sum $q^2$ over the modes: by definition $\mathrm{tr}_{\rm adj}H^2=C_A$ and $\mathrm{tr}_F H^2=T_F$. Set $b=11C_A/6-2T_Fn_f/3$.
> - Using $\log K=-\int ds\,e^{-sK}/s$ up to a field-independent constant, the short-distance contribution to the effective Lagrangian is $-b B^2\ln(\Lambda_{\rm UV}^2/\mu^2)/(16\pi^2)$.
> - Here the trace prefactor $s^{-2}$ cancelled $s^2$ from $x^2$, leaving the logarithmic integral $ds/s$. Compare with $B^2/(2g^2)$ and differentiate at fixed bare coupling:
>
>   $$
>   d(1/g^2)/d\ln\mu=4b/(16\pi^2).
>   $$
> - Since the left side equals $-2g^{-3}dg/d\ln\mu$, the usual coefficient is $\beta_0=2b$.

- Only the ultraviolet, small-$s$ coefficient was used. Long-time behaviour of a constant chromomagnetic background, including its instability, is outside this running-coupling measurement.
- $n_f$ counts flavours light compared with the scale being probed.

### Match the running coupling through a change of description

> [!derivation] Derivation
> **1.** Far below a heavy-quark mass, virtual effects of that quark can be absorbed into the parameters of a lower-flavour theory and higher-dimensional interactions. Far above its threshold, treat it as active in the running.
>
> **2.** At leading order pick a matching scale near the quark mass and choose the two different values of $\Lambda_{n_f}$ so $\alpha_s$ agrees across it. Keeping one $\Lambda$ with different $\beta_0$ values would make the piecewise formula jump at the same scale.

> [!example] A leading-order matching exercise · 🔵 Extra beyond
> - Suppose $\alpha_s(5\,\mathrm{GeV})=0.22$.
> - For an illustrative four-flavour side, $\beta_0=25/3$, so
>
>   $$
>   \Lambda_4=5\exp[-2\pi/(\beta_0\,0.22)]\simeq0.162\,\mathrm{GeV}.
>   $$
> - The five-flavour side has $\beta_0=23/3$ and $\Lambda_5\simeq0.120\,\mathrm{GeV}$. Both describe the same input at the matching point.
> - Their different slopes express different degrees of freedom. These are toy leading-order scales, not fitted QCD parameters.

> [!pitfall] The perturbative pole is a warning about the expansion
> - Near the one-loop $\Lambda$, the logarithm is too small for $\alpha_s$ to be a good perturbative parameter. Use hadronic effective theory or nonperturbative input in that regime.
> - A pole in a truncated formula is not a measurement of a confining string.

## From partons to hadrons

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §§16.5–17.6 and 19.3; Schwartz on QCD*

- Confinement concerns the physical colour-neutral spectrum. A growing coupling tells us where a perturbation series stops being reliable.
- Confinement itself requires nonperturbative evidence. In a pure-gauge theory an area-law expectation for a large rectangular Wilson loop implies a linear static potential.
- In QCD with dynamical quarks the string between test sources can break into colour-neutral hadrons.
- Low-energy light quark QCD also has approximate chiral symmetry; spontaneous breaking yields light pseudoscalar mesons, with nonzero quark masses lifting their masses.
- Lattice gauge theory handles the nonperturbative regime numerically. An effective nuclear force acts between colour-neutral nucleons, with pion exchange relevant at longer nuclear distances.

> [!intuition] A jet preserves a short-distance direction through long-distance hadronisation
> - A hard process transfers a large momentum. Gluon radiation shares it among a cascade, then colour-neutral hadrons carry it into the detector.
> - Infrared-safe jet observables limit sensitivity to unresolved radiation. [[NP06 QCD Phenomenology and Partons]] connects this picture to measurements.


![[fig_qf11_running.png|650]]
*The fixed-flavour one-loop formula decreases as the scale rises. The low-scale region signals loss of perturbative control.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: One-loop running of the strong coupling
> Change the active flavour count and compare the strong coupling at two scales in a fixed-flavour model.
>
> ![[qf_colour_running.png|720]]
>
> **Try:** With five flavours and illustrative Λ = 0.20 GeV, compare 10 GeV and 100 GeV. The coupling falls from about 0.2095 to 0.1319.
>
> [▶ Open the tool in your browser](../Assets/interactive/qf_colour_running.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/qf_colour_running.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Why light quarks can make a much lighter pion

<span class="scope-extra-book">extra · book</span> *Two-flavour chiral symmetry and its leading low-energy action*

- The colour coupling acts in the same way on left and right chiral quarks. Set the up and down quark masses to zero for a moment.
- The kinetic terms then admit independent flavour rotations $q_L\to Lq_L$, $q_R\to Rq_R$, $L,R\in SU(2)$. A vacuum condensate with $\langle\bar q_{Rj}q_{Li}\rangle$ proportional to $\delta_{ij}$ stays fixed only if $L=R$.
- This vacuum pattern is a physical input supported by the hadron spectrum and nonperturbative QCD. The six continuous generators leave three unbroken and three broken.
- A slowly varying rotation along the three broken directions costs gradient energy and no uniform potential energy in the massless limit.
- These excitations have the quantum numbers of the three pions.

> [!definition] Pion field and mass input
> Write $X=\tau^a\pi^a/f$, $U=e^{iX}$, so $U\to LUR^\dagger$. The $\tau^a$ are Pauli matrices, $f$ sets the field scale and $M=\operatorname{diag}(m_u,m_d)$ records explicit symmetry breaking. Work only to quadratic order in the pion fields and leading order in quark masses. The coefficient $B$ is a low-energy input.

> [!derivation]+ Read the mass only after normalising the field
> **1. Expand the kinetic term.** At this order each factor with a derivative needs only its linear term. Use $\operatorname{tr}(\tau^a\tau^b)=2\delta^{ab}$:
> $$
> \begin{aligned}
> \partial_\mu U&=i\partial_\mu X+\cdots,\qquad \partial_\mu U^\dagger=-i\partial_\mu X+\cdots,\\
> \mathcal L_{\rm kin}^{(2)}
> &=\tfrac{f^2}{4}\operatorname{tr}(\partial_\mu X\,\partial^\mu X)
> =\tfrac{f^2}{4f^2}\operatorname{tr}(\tau^a\tau^b)\partial_\mu\pi^a\partial^\mu\pi^b\\
> &=\tfrac12\partial_\mu\pi^a\partial^\mu\pi^a .
> \end{aligned}
> $$
> The coefficient is the canonical one. A mass read from the following potential can therefore be used directly in the dispersion relation.
>
> **2. Find the even part of the exponential.** The linear terms in $U+U^\dagger$ cancel. In $X^2$, the product $\pi^a\pi^b$ is symmetric in $a,b$, hence its contraction with $\epsilon^{abc}$ vanishes:
> $$
> \begin{aligned}
> U+U^\dagger&=(1+iX-\tfrac12X^2+\cdots)+(1-iX-\tfrac12X^2+\cdots)=2\mathbf1-X^2+O(X^4),\\
> X^2&=\frac{\pi^a\pi^b}{f^2}
> (\delta^{ab}\mathbf1+i\epsilon^{abc}\tau^c)
> =\frac{\pi^a\pi^a}{f^2}\mathbf1 .
> \end{aligned}
> $$
> **3. Match the quadratic coefficient.** In $\mathcal L_M=(f^2B/2)\operatorname{tr}[M(U+U^\dagger)]$, the trace of the constant shifts the energy origin. The field-dependent part is
> $$
> \mathcal L_M^{(2)}
> =-\frac{f^2B}{2}\frac{\pi^a\pi^a}{f^2}\operatorname{tr}M
> =-\tfrac12 B(m_u+m_d)\pi^a\pi^a
> =-\tfrac12 m_\pi^2\pi^a\pi^a .
> $$
> Thus $m_\pi^2=B(m_u+m_d)$ at this order. Doubling both small quark masses multiplies the pion mass by $\sqrt2$. The result uses the assumed vacuum symmetry breaking. The constants $B,f$ require measurements or nonperturbative QCD, and other hadrons need not obey the same scaling.

> [!intuition] Turn the whole orientation versus twist it locally
> - In the chiral limit every uniform vacuum orientation has the same energy. Rotating one region relative to its neighbours costs gradient energy.
> - Small quark masses give even a uniform rotation a restoring force, producing a nonzero energy at zero momentum.

A proof of confinement from continuum QCD and a computation of the condensate from first principles are outside the perturbative derivation. Running the coupling until it becomes large cannot supply either result.

### Carry experimental evidence across the scale boundary

- In a high-energy annihilation event, a hard outgoing quark often starts a collinear shower. Successive splittings use smaller transverse momenta, so their coupling should be evaluated at an appropriate local scale.
- At much lower transverse momentum the description switches to neutral hadrons.
- An infrared-safe observable changes only continuously under soft or collinear changes, so the perturbative prediction for the hard part survives this reorganisation.
- Heavy quarkonium has a different hierarchy. A slowly moving heavy pair can admit a short-distance colour potential with relativistic and long-distance corrections.
- Light hadron masses involve dynamically broken chiral symmetry and cannot be estimated by simply adding mass parameters of valence quarks.

> [!connection] Pick which measurement tests which claim
> [[GT11 Matrix Lie Groups and Colour Representations]] gives the generator algebra. [[NP06 QCD Phenomenology and Partons]] gives the measured annihilation ratio, scaling violations and jets. [[NP02 Nuclear Binding and Nuclear Models]] uses nucleons as low-energy degrees of freedom, where colour dynamics has already been reorganised into hadronic structure.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["SU(3) gauge fields"] --> B
  B["Colour exchange and gluon interaction"] --> C
  C["Running and confinement"] --> D["Jets and hadrons"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - The gluon carries adjoint colour. Quarks screen and gauge effects yield net antiscreening for the physical flavour count.
> - Short-distance amplitudes and long-distance hadron physics require different tools.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is $\beta_0$ for SU(3) with three active flavours?
2. What colour factor is used for the short-distance octet quark–antiquark potential?

> [!solution]- Solutions
> 1. $11-2=9$.
> 2. $T_1\cdot T_2=+1/6$, which gives repulsion in this channel.

### Guided problem · Compare hard and soft colour estimates with the same model

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Use the chapter's illustrative five-flavour running expression and estimate $\alpha_s$ at $10$ and $100$ GeV. Separately compute the ratio of the singlet and octet short-distance potentials at a common $r$.
- Explain which comparison is perturbatively controlled.

> [!solution]- Worked solution
> 1. Use $\beta_0=23/3$ and $\Lambda=0.20$ GeV. The logs are $2\ln(50)$ and $2\ln(500)$. The coupling falls from about $0.2095$ to about $0.1319$. Squared-amplitude effects can magnify this change, but the actual power of $g_s$ depends on the process.
> 2. In the potential ratio the common $\alpha_s/r$ cancels. Singlet to octet is $(-4/3)/(1/6)=-8$. The negative ratio compares attraction to repulsion under the same short-distance calculation. It is not a statement about free octet bound-state energies.
> 3. Run the scale down near $\Lambda$ and the loop expansion fails even though the group theory remains exact. The loss of perturbative control concerns the use of the exchange approximation for a long-distance physical system, not the validity of the representation decomposition.
>
> **Final check.** The scale choice and the colour channel are independent inputs. Changing energy does not turn a representation singlet into an octet.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. What happens to the one-loop sign if an SU(3) theory has seventeen light Dirac flavours in the fundamental?
2. In two-flavour chiral theory, halve both quark masses while holding the low-energy constants fixed. Predict the leading pion mass ratio.
3. For a singlet quark–antiquark pair, show that $T_1\cdot T_2=-C_F$.

> [!derivation]- Reasoning and checks
> 1. $\beta_0=11-34/3=-1/3$. With the text's minus sign for $dg/d\ln\mu$, weak coupling grows toward larger $\mu$. This is a hypothetical field content and is different from physical QCD.
> 2. $m_\pi^2=B(m_u+m_d)$ falls by a factor two, so
>
> $$
> m'_\pi/m_\pi=1/\sqrt2.
> $$
>
> Electromagnetic effects and higher-order quark mass terms were omitted.
> 3. $(T_1+T_2)^2$ annihilates a singlet. Both constituent quadratic Casimirs are $C_F$, including on the conjugate representation. Expanding the square gives
>
> $$
> 0=2C_F+2T_1\cdot T_2.
> $$
>
> The negative factor gives attraction in the short-distance Coulomb potential.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§16.5–16.7, ch. 17 and §19.3.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on QCD, jets and factorisation.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=68|Avtar, Casimir operators (group.casimir-operators), PDF p. 68]].

