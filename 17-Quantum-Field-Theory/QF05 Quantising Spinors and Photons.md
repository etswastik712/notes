---
title: "QF05 Quantising Spinors and Photons"
subject: qft
type: chapter
chapter: 5
part: "II · QFT I"
depth: "QFT I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QM14 Relativistic Quantum Mechanics and Dirac Spinors]]","[[QF03 Noether Currents and the Electromagnetic Field]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF05 Quantising Spinors and Photons

◀ [[QF04 Quantising the Free Scalar Field]] · [[Quantum Field Theory - Course Map]] · [[QF06 Perturbation Theory and QED Scattering]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Dirac, Weyl and Majorana fields, fermionic quantisation and the free photon.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A spinor carries components mixed by rotations and boosts. The bar means $\bar u=u^\dagger\gamma^0$, and a slash means $\not{p}=\gamma^\mu p_\mu$.
> - The field has both frequency signs even when prepared particles have positive measured energy. Track the operator on each frequency branch to see why.

> [!key] After this chapter you can
> - Read positive-energy particle and antiparticle operators in a spinor expansion.
> - Count physical photon helicities and apply the fermionic occupancy rule.

> [!definition] Definition · Anticommutator and helicity
> The anticommutator is $\{A,B\}=AB+BA$. Helicity is the component of spin along the direction of momentum. Each describes a different property of a quantum state.

> [!postulate] Postulate · Free-field statistics
> - Independent fermionic modes obey the canonical anticommutation relations. Transverse photon modes obey bosonic commutation relations.
> - The energy and occupancy tests below give consequences of these inputs.

## Spinors and antiparticle operators

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 3; Schwartz chs. 8, 10–12*

- Use [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]].
- For each momentum there are two independent positive-energy spinors $u_s$ and two independent negative-frequency spinors $v_s$, satisfying $(\not{p}-m)u_s=0$ and $(\not{p}+m)v_s=0$ for $p^0=E_{\mathbf p}>0$.
- Their complete spin sums are $\sum_s u_s\bar u_s=\not{p}+m$ and $\sum_s v_s\bar v_s=\not{p}-m$ in the usual relativistic normalisation.
- Write the quantum field with $b_s u_s e^{-ipx}$ and $d_s^\dagger v_s e^{ipx}$. $b$ annihilates a particle and $d^\dagger$ creates an antiparticle.
- The Hermitian adjoint appears in the charge density.

- Impose $\{\psi_\alpha(t,\mathbf x),\psi_\beta^\dagger(t,\mathbf y)\}=\delta_{\alpha\beta}\delta^3(\mathbf x-\mathbf y)$.
- In a box this implies $\{d,d^\dagger\}=1$ and $\{b,b^\dagger\}=1$ per mode. The pre-reordering Hamiltonian contains $E(b^\dagger b-dd^\dagger)$.
- Since $dd^\dagger=1-d^\dagger d$, subtracting the constant leaves $E(b^\dagger b+d^\dagger d)$. The charge operator instead has opposite signs for the two populations.
- A complete local relativistic theory uses spin–statistics; the single-mode reordering is one way to see the consequence in this example.
- Lorentz covariance and positive energy must hold alongside locality.

> [!intuition] Follow the changes to a shared account
> - Both excitations add energy. They have opposite effects on a conserved signed charge. A single operator field includes both possibilities, which explains why one-particle wave mechanics alone misses pair production.

> [!example] Exercise the one-mode algebra · 🔵 Extra beyond
> For $E=2$ and unit particle charge, one particle and one antiparticle contribute energy $4$ and net charge zero. $(b^\dagger)^2|0\rangle=0$ because the anticommutator $\{b^\dagger,b^\dagger\}$ vanishes.

- A Weyl spinor has two complex components of one chirality. A massive Dirac field combines chiralities coupled by the mass.
- A Majorana condition identifies the field with its charge conjugate and removes independent particle and antiparticle operators.
- Electric charge forbids such a condition for an electron. A neutral massive fermion can have a Majorana mass if its symmetries allow it.

### Derive the spin sums from explicit plane waves

> [!derivation]+ Solve the block equations and sum over spins
> **1.** In the Dirac basis use $\gamma^0=\operatorname{diag}(I,-I)$ and $\boldsymbol\gamma=\left(\begin{smallmatrix}0&\boldsymbol\sigma\\-\boldsymbol\sigma&0\end{smallmatrix}\right)$.
>
> **2.** For a two-component orthonormal spin basis $\xi_s$, let $u_s(\mathbf p)=\sqrt{E+m}\big(\xi_s,\,\boldsymbol\sigma\cdot\mathbf p\,\xi_s/(E+m)\big)^T$.
>
> **3.** Write $u=(\chi,\eta)^T$ and $P=\boldsymbol\sigma\cdot\mathbf p$. The Dirac equation is a pair of two-component equations,
> $$
> \begin{pmatrix}(E-m)I&-P\\ P&-(E+m)I\end{pmatrix}
> \binom{\chi}{\eta}=0
> \quad\Longrightarrow\quad
> P\chi-(E+m)\eta=0
> \quad\Longrightarrow\quad
> \eta=\frac{P\chi}{E+m}.
> $$
> For a positive-energy massive solution $E+m>0$, so this division is legitimate. Inserting the answer in the upper row gives $(E-m)\chi=P^2\chi/(E+m)$.
>
> **4.** The upper block then gives $(E-m)(E+m)=p^2$. In the spin sum use $\sum_s\xi_s\xi_s^\dagger=I$ and $(\boldsymbol\sigma\cdot\mathbf p)^2=p^2I$.
>
> **5.** Multiplying by $\gamma^0$ for the barred spinor gives upper diagonal block $(E+m)I$, lower diagonal block $-(E-m)I$, and off-diagonal blocks $-\boldsymbol\sigma\cdot\mathbf p,+\boldsymbol\sigma\cdot\mathbf p$. These are exactly $\not{p}+m$.
>
> **6.** The $v$ spinors follow from the opposite sign of the mass in the equation, with their upper and lower solutions interchanged.

> [!example] Rest normalisation and what it means · 🔵 Extra beyond
> - For $m=2$ and $\mathbf p=0$, the positive-energy spin sum is $\operatorname{diag}(4,4,0,0)$. Its rank is two. A positive-energy rest solution still has two possible spin states although each has four components in this representation.

> [!intuition] Completeness fills the allowed subspace
> A spin sum removes the choice of spin basis while preserving the sector being summed over. When the trace over a squared amplitude later replaces a list of external spinors, the projector identity is what makes the replacement possible.

### Quantise a single fermionic state with matrices

- Use the basis $|0\rangle,|1\rangle$ and matrices $b=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$ and $b^\dagger=\left(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\right)$.
- Then $b^\dagger b=\operatorname{diag}(0,1)$ and $bb^\dagger=\operatorname{diag}(1,0)$, so their sum is the identity.
- For several states anticommutation means reordering two creators changes a sign. A convention for ordering the one-particle labels fixes a basis, while probabilities are independent of this ordering.
- The exchange sign is the operator version of the antisymmetric states in [[QM15 Angular Momentum Addition and Identical Particles]].

- For the causal test at a spacelike separation, the anticommutator of the free spinor field with its barred field is obtained by applying $i\not{\partial}+m$ to the scalar commutator function, up to a convention for its overall factor.
- This follows from the two spin sums. It vanishes spacelike because the scalar commutator vanishes throughout that region.
- Even local fermionic observables, such as conserved currents, are built from bilinears and commute at spacelike separation.
- Positive energy and a local observable algebra are both needed for the physical interpretation.

### How does a negative-frequency mode give positive energy and opposite charge?

<span class="scope-extra-book">extra · book</span> *Free Dirac Hamiltonian and its conserved phase charge*

> [!proposition] Proposition · Antiparticles carry positive excitation energy
> With fermionic anticommutation and vacuum subtraction, a free Dirac antiparticle has positive energy and the opposite phase charge to its particle.

> [!intuition] Count the change caused by preparing one state
> - Compare the vacuum and the state after one positron is prepared. Energy rises, and electric charge rises by $+e$ if the particle branch describes electrons of charge $-e$.
> - Applying the same creator twice gives zero because $\{d_s^\dagger,d_s^\dagger\}=0$. A positron of another momentum can still be added.

> [!derivation]+ Derivation · Antiparticles carry positive excitation energy
>
> **1. Separate positive and negative frequencies in the Hamiltonian.**
>
> Put the field in a box so one label $s$ stands for one discrete momentum and spin. Normalise the one-particle spinors to one for this box calculation.
>
> The first-quantised Dirac Hamiltonian $h=-i\boldsymbol\alpha\cdot\nabla+\beta m$ has eigenvalues $+E_s$ and $-E_s$.
>
> The field expansion places an annihilator $b_s$ on the positive branch and a creator $d_s^\dagger$ on the negative branch.
>
> In $H=\int\psi^\dagger h\psi\,d^3x$, orthogonality removes cross terms between different eigenmodes. A single pair of modes contributes
> $$
> H_s=E_s b_s^\dagger b_s-E_s d_s d_s^\dagger .
> $$
>
> **2. Reorder one mode and measure its energy.**
>
> - Apply the fermion algebra $d_sd_s^\dagger=1-d_s^\dagger d_s$. Subtracting the constant vacuum energy leaves
>
>   $$
>   H_s^{\rm exc}=E_s(b_s^\dagger b_s+d_s^\dagger d_s).
>   $$
> - In particular $H_s^{\rm exc}d_s^\dagger|0\rangle=E_s d_s^\dagger|0\rangle$.
> - If one tries the bosonic rule $dd^\dagger=1+d^\dagger d$ at this step, the excitation energy of the second branch has the wrong sign and repeatedly adding quanta would lower the energy without bound.
>
> **3. Repeat the calculation for the charge.**
>
> - The phase charge is a second measurement. With particle charge $q$, $Q=q\int\psi^\dagger\psi\,d^3x$. The identity operator between the spinors gives both branches the *same* sign before reordering.
> - After subtracting the vacuum charge, $Q_s=q(b_s^\dagger b_s-d_s^\dagger d_s)$. Thus $d_s^\dagger|0\rangle$ has charge $-q$ at energy $+E_s$.
> - The opposite signs for antiparticle energy and charge before the two reorderings come from the two operators being measured.
> - Only the Hamiltonian contains the negative Dirac eigenvalue.

- This is the free-spinor energy test.
- The general spin–statistics theorem for all local relativistic fields takes additional assumptions about the vacuum, positivity and Lorentz symmetry.
- Its axiomatic proof is outside this chapter.

## Photons and the gauge constraint

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder ch. 3; Schwartz chs. 8, 10–12*

- In radiation gauge for a free field in vacuum, $\mathbf k\cdot\boldsymbol\varepsilon_\lambda=0$, with two helicities $\lambda=\pm1$.
- Each transverse mode is a bosonic oscillator. In a covariant calculation, a gauge choice yields additional potential components in intermediate expressions.
- Gauge invariance of an on-shell amplitude enforces the Ward identity: replacing an external photon's polarisation by its momentum gives zero when the full set of contributions at that order is included.
- For a conserved current the longitudinal term in a covariant photon propagator drops out upon contraction.

> [!example] Choose one representative · 🔵 Extra beyond
> When $k=(10,0,0,10)$ a representative of each linear transverse polarisation is $\epsilon_x=(0,1,0,0)$ or $\epsilon_y=(0,0,1,0)$. Adding $0.2\,k$ changes the time and longitudinal components but $\epsilon\cdot k$ stays zero, since $k^2=0$.


![[fig_qf05_occupation.png|650]]
*A single bosonic mode allows repeated occupancy. A single fermionic one-particle state allows occupancy zero or one.*

### Why current conservation kills longitudinal exchange

- In a covariant gauge the gauge-dependent part of the propagator is proportional to $k_\mu k_\nu$. An exchanged photon between two conserved external currents contributes $J^\mu D_{\mu\nu}J'^\nu$.
- The gauge-dependent term vanishes because $k\cdot J=k\cdot J'=0$.
- For example, between on-shell Dirac spinors of equal mass $k=p'-p$ gives

  $$
  \begin{aligned}
  \bar u(p')\not{k} u(p)
  &=\bar u(p')(\not{p}'-\not{p})u(p)\\
  &=(\bar u(p')\not{p}')u(p)-\bar u(p')(\not{p}\,u(p))\\
  &=m\bar u(p')u(p)-\bar u(p')m u(p)=0 .
  \end{aligned}
  $$
- The two Dirac equations are needed because the matrices act on different spinors. For a full amplitude with more vertices, cancellations can require adding several diagrams.

> [!pitfall] A propagator numerator is a device for calculations
> A covariant sum can contain components not seen by a physical photon detector. Count two transverse polarisations for external photons, or use a covariant polarisation sum only after checking its contractions with conserved on-shell amplitudes.

> [!connection] Spinor counting reaches physical rates
> Continue from [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] to the trace calculation in [[QF06 Perturbation Theory and QED Scattering]]. [[NP07 Weak Interactions Mixing and Neutrinos]] uses the same chiral projectors with different gauge couplings.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Lorentz representations"] --> B
  B["Spinor and vector fields"] --> C
  C["Quantisation rules"] --> D["Particles and helicities"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Anticommutators give positive fermion excitation energies and Pauli occupancy. Gauge constraints leave two photon helicities.
> - Weyl describes chirality, and Majorana describes a self-conjugacy condition.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. When can a spin-half field have a Majorana mass?
2. How many physical photon polarisations for a fixed nonzero momentum?

> [!solution]- Solutions
> 1. When its gauge representation and other exact charges permit a self-conjugate field and the invariant mass term.
> 2. Two.

### Guided problem · Calculate a tree-level current without gauge artefacts

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- An on-shell massive fermion changes momentum from $p$ to $p'$ at a photon vertex. Show why the gauge-dependent longitudinal propagator does not contribute between two such currents.
- Then explain why a single ordering of Compton scattering does not give the same check.

> [!solution]- Worked solution
> 1. Current conservation follows from $k_\mu J^\mu=\bar u(p')(\not{p}'-\not{p})u(p)=0$. The $\not{p}'$ matrix acts on the outgoing barred spinor and $\not{p}$ on the incoming spinor. Each yields the same mass times the same scalar bilinear, so the difference vanishes.
> 2. If the propagator changes by a function times $k_\mu k_\nu$, contraction with the two currents produces the product $(k\cdot J)(k\cdot J')$. Thus the exchange amplitude is insensitive to that gauge-dependent term when the current legs meet the stated conditions.
> 3. In Compton scattering, an external photon's $\not{k}$ next to an internal fermion propagator can be written as the difference of two inverse fermion propagators. The external inverse kills its on-shell spinor. The internal inverse cancels the adjacent internal propagator, leaving a residual term. The two possible photon orderings produce opposite residual terms, so the full amplitude obeys the Ward replacement while either ordering alone generally does not.
>
> **Final check.** Always specify the full perturbative order included when using a Ward identity as an amplitude check.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For one fermion mode, compute $\langle0|bb^\dagger|0\rangle$ and $\langle0|b^\dagger b|0\rangle$. Which one appears before reordering an antiparticle?
2. What energy and charge do $b^\dagger_s d^\dagger_t|0\rangle$ carry relative to vacuum?
3. Why do circular transverse polarisations have helicities of opposite sign?

> [!derivation]- Reasoning and checks
> 1. Since $b|0\rangle=0$ the second vanishes, and anticommutation gives the first as one. The negative-frequency term in the Hamiltonian contains $dd^\dagger$ before normal ordering, so its vacuum constant has to be separated.
> 2. The two number operators each contribute one at their respective labels. The energy is $E_s+E_t$ and the charge is $q-q=0$. Charge conservation allows pair production subject to the additional energy and momentum constraints.
> 3. A rotation about a wavevector along $z$ sends $\hat x\pm i\hat y$ to $e^{\mp i\theta}(\hat x\pm i\hat y)$ under an active rotation. These are eigenvectors of the rotation with opposite unit angular projections. Gauss's law removes a longitudinal free-wave electric field.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§3.2–3.6.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] §§8.2–8.5, 10.6, 11 and 12.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=74|Avtar, Clifford algebras and spinors (group.clifford-algebras), PDF p. 74]].

