---
title: "QM14 Relativistic Quantum Mechanics and Dirac Spinors"
subject: qm
type: chapter
chapter: 14
part: "IV · QM II bridge"
depth: "QM II · final-year UG prerequisite"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QM03 States Operators and Measurement]]","[[QM09 The Stern-Gerlach Experiment and Spin]]","[[ED11 Relativistic Electrodynamics]]"]
tags: [subject/qm, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QM14 Relativistic Quantum Mechanics and Dirac Spinors

◀ [[QM13 The Probability Current and Ehrenfest Theorem]] · [[Quantum Mechanics - Course Map]] · [[QM15 Angular Momentum Addition and Identical Particles]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QM II · final-year UG prerequisite

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Klein–Gordon and Dirac equations, conserved currents, spinor components, helicity and chirality.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Factor the relativistic dispersion relation as a matrix equation.
> - Show why the Dirac current has positive time component.
> - Distinguish a spinor wavefunction from a quantum field.

## Linearise the mass shell

<span class="scope-extra-book">extra · book</span> *Griffiths particle physics §7.1–7.3; Schwartz chs. 10–11; Avtar group.clifford-algebras*

The relativistic condition is $E^2=\mathbf p^2+m^2$ in natural units. The scalar wave equation becomes second-order in time. Dirac sought a first-order equation $H=\boldsymbol\alpha\cdot\mathbf p+\beta m$.

Squaring it forces $\{\alpha_i,\alpha_j\}=2\delta_{ij}$, $\{\alpha_i,\beta\}=0$, $\beta^2=I$. Four-dimensional matrices realise all these conditions.

With $\gamma^0=\beta$ and $\gamma^i=\beta\alpha_i$, $\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}$ and
$$
(i\gamma^\mu\partial_\mu-m)\psi=0,\qquad \eta=(+---).
$$
Multiplying by $i\gamma^\nu\partial_\nu+m$ gives $(\Box+m^2)\psi=0$ componentwise, because commuting partial derivatives kill the antisymmetric gamma-matrix part. The first-order condition still relates components and limits independent solutions.

> [!intuition] The matrices keep the cross terms out
> - With ordinary numbers, trying to square a sum of momentum components produces cross terms. Anticommuting matrices cancel them in pairs.
> - The cost is an internal vector of amplitudes instead of a single scalar.

> [!example] Two scales on the same shell · 🔵 Extra beyond
> For $m=3$, $|\mathbf p|=4$, the frequency branches are $E=\pm5$. A positive-frequency wave packet has speed $4/5$. At rest $E=+3$ and there are two independent spin states.

### Why taking a square root needs matrices

- In the linear Hamiltonian square, first write

  $$
  (\sum_i\alpha_i p_i)^2=\sum_i\alpha_i^2 p_i^2+\sum_{i<j}(\alpha_i\alpha_j+\alpha_j\alpha_i)p_ip_j.
  $$
- The mass cross term is $m\sum_i(\alpha_i\beta+\beta\alpha_i)p_i$.
- Momentum components can be varied independently in the free problem, so each off-diagonal coefficient must vanish and each diagonal coefficient must be one.
- A single real number cannot have a vanishing anticommutator with another nonzero real number. The matrices implement the needed cancellation without changing the mass shell.
- With $\alpha^i=\left(\begin{smallmatrix}0&\sigma^i\\\sigma^i&0\end{smallmatrix}\right)$ and $\beta=\operatorname{diag}(I,-I)$ the properties follow directly from the Pauli identities and block signs.

> [!derivation] Derivation · Solve the free plane wave as two coupled blocks
> **1.** Set $\psi=u e^{-iEt+i\mathbf p\cdot\mathbf x}$ and write $u=(\varphi,\chi)^T$. The equation reads $(E-m)\varphi=(\boldsymbol\sigma\cdot\mathbf p)\chi$ and $(E+m)\chi=(\boldsymbol\sigma\cdot\mathbf p)\varphi$.
>
> **2.** For positive energy, eliminate the lower block to get $(E^2-m^2)\varphi=p^2\varphi$, and $\chi=(\boldsymbol\sigma\cdot\mathbf p)\varphi/(E+m)$.
>
> **3.** The free spin label resides in the arbitrary two-component choice of $\varphi$.
>
> **4.** At rest $\chi=0$. At $p\ll m$, the lower component's amplitude is suppressed by $p/(2m)$. Near the ultrarelativistic limit its magnitude can become comparable to the upper component.

- Some conventions use $\psi^\dagger\psi=1$ per discrete state; relativistic spin sums often use $u_s^\dagger u_s=2E$ with the matching continuum measure.
- For a momentum eigenstate in infinite space the spatial part itself is delta-normalised. Choose a normalisation once, carry it through the amplitudes, and convert if comparing notes.

> [!example] Test explicit amplitudes before interpreting spin · 🔵 Extra beyond
> - For $\mathbf p=(0,0,4)$, mass $3$ and positive-energy spin along $+z$, $E=5$ and $\chi=(4/8)\varphi$. Normalising $u^\dagger u=1$ gives components $(2/\sqrt5,0,1/\sqrt5,0)$.
> - The lower components contribute $1/5$ of the norm. Reversing the momentum flips that lower component's sign for the same chosen spin direction.
> - It also flips helicity.

## Current, chirality and the antiparticle bridge

<span class="scope-extra-book">extra · book</span> *Griffiths particle physics §7.1–7.3; Schwartz chs. 10–11; Avtar group.clifford-algebras*

- The Dirac adjoint is $\bar\psi=\psi^\dagger\gamma^0$.
- Combine the equation with its adjoint, $(\partial_\mu\bar\psi)i\gamma^\mu=-m\bar\psi$, and the mass terms cancel in $\partial_\mu(\bar\psi\gamma^\mu\psi)=0$.
- Its time component is $j^0=\psi^\dagger\psi\ge0$.
- For a complex Klein–Gordon field the analogous current changes sign when the phase circulation reverses, so it has a charge interpretation after quantisation.

> [!definition] Definition
> - Define $\gamma^5=i\gamma^0\gamma^1\gamma^2\gamma^3$ and $P_{L,R}=(1\mp\gamma^5)/2$. Chirality labels these Lorentz representations.
> - Helicity projects spin along momentum, so an observer overtaking a massive particle can change its helicity. For a free massless positive-energy particle the left chiral spinor has negative helicity, and the right chiral spinor positive helicity.
> - A mass term couples the two chiralities. A massive charged Dirac field contains particle and antiparticle degrees of freedom.
> - [[QF05 Quantising Spinors and Photons]] builds the Fock space and assigns positive excitation energy to both.

> [!example] Track the boost · 🔵 Extra beyond
> A massive particle travelling at $0.5c$ along its spin has positive helicity. An observer boosted at $0.8c$ in the same direction sees velocity $(0.5-0.8)/(1-0.4)c=-0.5c$ with the same spin axis for this collinear boost, so the helicity sign flips.


![[fig_qm14_branches.png|650]]
*Two Dirac frequency branches share the same relativistic mass shell.*

### Check the probability current in the Schrödinger form

- Starting from $i\partial_t\psi=(-i\boldsymbol\alpha\cdot\nabla+\beta m)\psi$, differentiate $\psi^\dagger\psi$.
- Mass pieces cancel because $\beta$ is Hermitian.
- The remaining terms are

  $$
  -(\partial_i\psi^\dagger)\alpha_i\psi-\psi^\dagger\alpha_i\partial_i\psi=-\partial_i j^i.
  $$
- Hence

  $$
  \mathbf j=\psi^\dagger\boldsymbol\alpha\psi.
  $$
- At nonzero $c$, the velocity current is $c\psi^\dagger\boldsymbol\alpha\psi$. For the spinor in the example, $j_z=2(2/\sqrt5)(1/\sqrt5)=0.8$ with norm one, consistent with $p/E=4/5$.
- A vanishing mean current is possible even when the state has substantial spatial probability. Local density and transport are distinct quantities.

> [!pitfall] Representations change which block looks simple
> - In a Dirac basis the distinction between upper and lower components is convenient near rest. In a Weyl basis chirality is diagonal.
> - The labels “upper” and “lower” depend on the matrix representation. The eigenvalues of a physical operator and transformations of projectors are representation independent.

### Take the nonrelativistic limit systematically

- For positive-frequency slow motion write $\psi=e^{-imt}(\varphi,\chi)^T$.
- The two equations become $i\dot\varphi=(\boldsymbol\sigma\cdot\mathbf p)\chi$ and $i\dot\chi=(\boldsymbol\sigma\cdot\mathbf p)\varphi-2m\chi$.
- If the residual frequency is small compared with $2m$, solve the second approximately as

  $$
  \chi=(\boldsymbol\sigma\cdot\mathbf p)\varphi/(2m).
  $$
- Then $i\dot\varphi=\mathbf p^2\varphi/(2m)$, the free Schrödinger equation for a two-component spin amplitude.
- In a minimally coupled field, replace $\mathbf p$ by $\boldsymbol\pi=\mathbf p-q\mathbf A$. Noncommuting components give $(\boldsymbol\sigma\cdot\boldsymbol\pi)^2=\pi^2-q\,\boldsymbol\sigma\cdot\mathbf B$ in natural units.
- This is the Pauli magnetic interaction at leading order. The limit assumes slowly varying fields and kinetic energies far below the rest energy.

> [!intuition] Remove the fast rest-energy oscillation first
> Taking the nonrelativistic limit of the full frequency without removing $m$ would hide the slow kinetic motion. Extracting the common phase gives the wavefunction that evolves on the familiar QM timescale.

> [!connection] The roles of the same equation change across subjects
> [[QM13 The Probability Current and Ehrenfest Theorem]] develops density and flux for the Schrödinger equation. Here the spinor remains a wavefunction in a one-particle problem. [[QF05 Quantising Spinors and Photons]] instead interprets the spinor components as field operators and uses the negative-frequency branch for antiparticles. [[NP07 Weak Interactions Mixing and Neutrinos]] uses the same algebra for chiral currents.

### Recover the Pauli magnetic interaction and its sign

<span class="scope-extra-book">extra · book</span> *Low-energy limit of the minimally coupled Dirac equation*

> [!derivation] Derivation · Recover the Pauli magnetic interaction and its sign
> **1.** For a particle of signed electric charge $q$ set $\boldsymbol\pi=-i\hbar\nabla-q\mathbf A$ in SI conventions. With the rest-energy phase factored out, write the Dirac spinor in the standard representation as upper and lower two-component spinors $\varphi,\chi$. The two coupled equations are
> $$
> (i\hbar\partial_t-qV)\varphi=c\,\boldsymbol\sigma\cdot\boldsymbol\pi\,\chi,\qquad
> (2mc^2+i\hbar\partial_t-qV)\chi=c\,\boldsymbol\sigma\cdot\boldsymbol\pi\,\varphi .
> $$
> - When the residual energy and potential are small relative to $2mc^2$, the second equation gives $\chi\simeq(\boldsymbol\sigma\cdot\boldsymbol\pi)\varphi/(2mc)$.
> - Put this into the first equation. Its kinetic operator becomes $(\boldsymbol\sigma\cdot\boldsymbol\pi)^2/(2m)$.
> - If momenta commuted, this would just be ordinary kinetic energy. The vector potential varies in space, so check the commutator on a test wavefunction.
> - Differentiating $A_j\psi$ gives
>
>   $$
>   \begin{aligned}
>   [\pi_i,\pi_j]&=iq\hbar(\partial_i A_j-\partial_j A_i)\\
>   &=iq\hbar\epsilon_{ijk}B_k
>   \end{aligned}.
>   $$
>
> **2.** Use
>
> $$
> \sigma_i\sigma_j=\delta_{ij}+i\epsilon_{ijk}\sigma_k.
> $$
>
> The antisymmetric part of $\pi_i\pi_j$ contributes half its commutator. Since $\sum_{ij}\epsilon_{ijk}\epsilon_{ij\ell}=2\delta_{k\ell}$, the square becomes $\boldsymbol\pi^2-q\hbar\,\boldsymbol\sigma\cdot\mathbf B$. Therefore
> $$
> H_{\rm slow}=\frac{\boldsymbol\pi^2}{2m}+qV-\frac{q}{m}\mathbf S\cdot\mathbf B,\qquad \mathbf S=\frac{\hbar}{2}\boldsymbol\sigma .
> $$
> - For an electron $q=-e$, the spin state aligned with $\mathbf B$ has *higher* energy than the anti-aligned spin state at the same orbital energy.
> - Comparing with $-g(q/2m)\mathbf S\cdot\mathbf B$ gives $g=2$. This explains the tree-level value to which [[QF14 Radiative and Collider Calculations]] adds a loop correction.

> [!intuition] How can a potential produce an observable field?
> - The symmetric momentum product accounts for orbital kinetic energy. The antisymmetric product probes what changes when you interchange two infinitesimal displacements, so the gauge-invariant curl appears.
> - This gives a single algebraic origin for both terms.

- Minimal electromagnetic coupling is the physical input. The expansion drops relativistic corrections including spin–orbit and Darwin terms at the next order.
- Quantised photon corrections belong to QFT.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Relativistic dispersion"] --> B
  B["Clifford algebra"] --> C
  C["First-order equation"] --> D["Spinor states and QFT"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> The Dirac equation incorporates the relativistic mass shell and has a locally conserved current. Its negative-frequency branch leads to antiparticles when the field is quantised.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find the eigenvalues of $H=\beta m$ when $\beta^2=I$.
2. What does $m$ do in a two-component chiral basis?

> [!solution]- Solutions
> 1. $\pm m$ in Dirac theory, each twice for a massive free spinor.
> 2. It couples left- and right-handed components.

### Guided problem · Recover the expected velocity from the spinor itself

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Take a positive energy spinor with mass $4$ and momentum $3$ along $z$, with upper Pauli spin along $+z$. Set its norm to one.
- Compute its lower-component fraction and its current. Compare with the derivative of its energy.

> [!solution]- Worked solution
> 1. The mass shell gives $E=5$. The lower amplitude relative to the upper amplitude is $3/(5+4)=1/3$. Hence the squared norms of the two blocks are $9/10$ and $1/10$.
> 2. For this spin, $\alpha_z$ exchanges the two nonzero components. Thus $j_z=2(3/\sqrt{10})(1/\sqrt{10})=0.6$ in natural units, matching $dE/dp=p/E$.
> 3. In the nonrelativistic limit the lower amplitude goes to $p/(2m)$ and $j_z$ approaches $p/m$. The Pauli spin label persists in the upper component even as the lower becomes small.
>
> **Final check.** Squaring the two components to get a probability and multiplying them to get a current are distinct operations.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]], §§7.1–7.3, explicitly relativistic wave equations.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=74|Avtar handbook, Clifford algebras and spinors (group.clifford-algebras), PDF p. 74]]
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]], chs. 10–11, spinor representations and solutions.

