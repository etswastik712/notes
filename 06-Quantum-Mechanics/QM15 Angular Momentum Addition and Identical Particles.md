---
title: "QM15 Angular Momentum Addition and Identical Particles"
subject: qm
type: chapter
chapter: 15
part: "IV · QM II bridge"
depth: "QM II · final-year UG prerequisite"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QM09 The Stern-Gerlach Experiment and Spin]]","[[Angular Momentum Algebra]]"]
tags: [subject/qm, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QM15 Angular Momentum Addition and Identical Particles

◀ [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] · [[Quantum Mechanics - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QM II · final-year UG prerequisite

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Angular momentum addition, singlet and triplet states, exchange symmetry and occupancy.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Construct the two-spin singlet and triplet.
> - Apply exchange symmetry to spin and orbital factors together.

## Replace separate spin projections with total spin

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 4; Avtar group.angular-momentum and group.clebsch-gordan*

- For two angular momenta $\mathbf J=\mathbf J_1+\mathbf J_2$, and $J^2=J_1^2+J_2^2+2\mathbf J_1\cdot\mathbf J_2$.
- Starting from the maximum $m=m_1+m_2=j_1+j_2$, apply $J_-=J_{1-}+J_{2-}$ to generate the largest multiplet. In the orthogonal complement repeat with the next highest weight.
- This yields each $j$ from $|j_1-j_2|$ to $j_1+j_2$ once for the product of two irreducibles.

> [!intuition] The same state space has two useful ways to label it
> Separate projections are natural when each spin is measured independently. The combined $j,m$ labels are natural when the Hamiltonian is rotation invariant and spin coupling controls the energy.

> [!example] Two spin halves · 🔵 Extra beyond
> - From $|\uparrow\uparrow\rangle$, lowering gives $(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle)/\sqrt2$ at $m=0$ and $|\downarrow\downarrow\rangle$ at $m=-1$.
> - These are the symmetric $j=1$ triplet. The orthogonal difference at $m=0$ is annihilated by raising and lowering, and is the antisymmetric $j=0$ singlet.

### Do a full lowering operation and check the normalisation

- Starting at $|1,1\rangle=|\uparrow\uparrow\rangle$, the total lowering operator gives $\hbar\sqrt2|1,0\rangle$.
- Acting on the product gives $\hbar(|\downarrow\uparrow\rangle+|\uparrow\downarrow\rangle)$, so the combined $m=0$ triplet is their normalised sum.
- The orthogonal difference is the only remaining vector in that $m=0$ subspace. Applying $J_+$ to it cancels the two terms.
- Applying $J_-$ cancels again. Its $J^2$ eigenvalue is zero because $J^2=J_-J_++J_z^2+\hbar J_z$. This is why two states with the same measured total projection can have different total spin.

> [!example] A product measurement and a total-spin measurement · 🔵 Extra beyond
> - Prepare $|\uparrow\downarrow\rangle$. Expanding it as $(|1,0\rangle+|0,0\rangle)/\sqrt2$ predicts equal probabilities for total spin one and zero.
> - In both outcomes $J_z=0$. Measuring $J_z$ alone gives no information about which total-spin multiplet was obtained.

### Count a larger product without guessing degeneracies

- For $\ell=2$ and $s=1/2$, the product has $(2\ell+1)(2s+1)=10$ dimensions. The highest weight gives $j=5/2$ and six states.
- The remaining four form $j=3/2$.
- For $j=5/2,m=3/2$, lowering the highest state $|m_\ell=2,\uparrow\rangle$ gives the normalised combination $(2|1,\uparrow\rangle+|2,\downarrow\rangle)/\sqrt5$, with the $m_\ell$ label inside each ket.
- The orthogonal combination has $j=3/2$. The coefficients follow from $\sqrt{\ell(\ell+1)-m_\ell(m_\ell-1)}=2$ and unit spin lowering.

> [!intuition] Count states before choosing a Hamiltonian
> Re-labelling a basis cannot create or remove state dimensions. If the multiplet sizes fail to add back to the product size, something went wrong in the angular-momentum decomposition or a forbidden subspace was omitted without explanation.

### Prove the triangle range by counting states at each projection

<span class="scope-extra-book">extra · book</span> *Addition of two angular momenta*

> [!proposition] Allowed total spins
> Coupling angular momenta $j_1\ge j_2$ gives one copy of each spin from $j_1-j_2$ through $j_1+j_2$, in unit steps. Use the orthogonal decomposition of a finite unitary rotation representation into irreducible spin multiplets.

> [!proof]+ Count the states a ladder must contain
> **1. Choose the count.** Why can the ladder construction skip neither a spin nor a copy?
>
> - Suppose $j_1\ge j_2$. Let $n_M$ count product states with $m_1+m_2=M$ for $M\ge0$ in the allowed integer or half-integer sequence.
>
> **2. Enforce both projection bounds.** For each such state $m_1=M-m_2$ must lie between $-j_1$ and $j_1$, while $m_2$ lies between $-j_2$ and $j_2$.
>
> - For $0\le M\le j_1-j_2$ every value of $m_2$ fits, so $n_M=2j_2+1$. From $M=j_1-j_2$ up to $j_1+j_2$, the lower bound on $m_2$ is $M-j_1$, giving $n_M=j_1+j_2-M+1$.
>
> **3. Count the contribution from one multiplet.** Each spin-$J$ irreducible multiplet contributes exactly one state at projection $M$ if $J\ge M$.
>
> **4. Subtract the adjacent counts.** Consequently $n_M-n_{M+1}$ counts copies of spin *exactly* $M$.
>
> - For $M<j_1-j_2$ the difference is zero. From $j_1-j_2$ through $j_1+j_2$ it equals one, taking the next count beyond the maximum to be zero.
> - This proves the lower and upper limits and the multiplicity using just the known single-spin ladder and the existence of an orthogonal decomposition for unitary rotations.

> [!example] Two spin-one states · 🔵 Extra beyond
> - At $M=2$ the only pair is $(1,1)$. At $M=1$ there are two pairs. At $M=0$ there are three. Subtraction gives one spin-2, one spin-1 and one spin-0 sector, with dimensions $5+3+1=9$.
> - In particular, knowing that three basis pairs have projection zero does not mean that three independent singlets exist.

- Rotationally allowed quantum numbers only say where a transition *can* have support. Its strength requires the operator and states.
- Computing the reduced nuclear matrix element from a many-body interaction is outside this kinematic rule.

## Exchange acts on all labels

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 4; Avtar group.angular-momentum and group.clebsch-gordan*

- Identical fermions have an antisymmetric full wavefunction under exchange, and identical bosons a symmetric one.
- For two independent orbitals, $(|a,b\rangle-|b,a\rangle)/\sqrt2$ is the fermion state when $a,b$ are orthonormal complete one-particle states.
- For $a=b$ the numerator vanishes. The Slater determinant extends the antisymmetrisation to larger sets.

- A spatially symmetric pair of electrons can share a spatial orbital if its spin is a singlet. For two nucleons in an isospin description, spin, spatial and isospin factors enter the exchange sign together.
- Use [[NP02 Nuclear Binding and Nuclear Models]] to apply this idea to shell filling.

> [!example] Level splitting for a spin pair · 🔵 Extra beyond
> - With $H=A\mathbf S_1\cdot\mathbf S_2/\hbar^2$ and $A=2\,\mathrm{meV}$, the triplet energy is $A/4=0.50\,\mathrm{meV}$.
> - The singlet is at $-3A/4=-1.50\,\mathrm{meV}$. The gap is $2.0\,\mathrm{meV}$.


![[fig_qm15_spin.png|650]]
*The four uncoupled states are rearranged into a three-state triplet and one singlet.*

### Separate the consequences of exchange from forces between particles

- For two normalised orthogonal orbitals $a,b$, the symmetric and antisymmetric spatial states are $(|a,b\rangle\pm|b,a\rangle)/\sqrt2$.
- If the orbitals overlap, the appropriate norm denominator is $\sqrt{2(1\pm|\langle a|b\rangle|^2)}$, found by expanding the inner product.
- For identical orbitals the antisymmetric numerator vanishes.
- In the determinant form of an $N$-fermion state, making two occupied one-particle labels the same makes two columns equal, which makes the state zero.
- The one-particle labels include all quantum numbers, including spin.

- For two electrons in the same spatial orbital, the spatial part is symmetric and the spin part must be the singlet.
- For a spin triplet, different spatial orbitals can form an antisymmetric combination. These occupancy statements follow from exchange.
- The energetic ordering of the resulting states depends on the Hamiltonian, including Coulomb and exchange matrix elements, and cannot be read from antisymmetry alone.

> [!example] Read the exchange symmetry of a nuclear pair · 🔵 Extra beyond
> - In an isospin formulation, the two-nucleon spin triplet is symmetric and the isospin singlet antisymmetric. An even orbital $L$ is spatially symmetric under interchange of the relative coordinate.
> - The product “even orbital, spin triplet, isospin singlet” is antisymmetric overall, compatible with the deuteron's dominant spin-triplet $S$ wave and its $D$ admixture.

> [!pitfall] Pauli applies to the full exchangeable state
> - It does not say every spin factor has to be antisymmetric. It also does not exclude two electrons from the same spatial orbital when their spin state can be the singlet.
> - Check both the distinguishing labels and all factors under the same exchange operation.

> [!connection] See three uses of the same product rule
> [[NP02 Nuclear Binding and Nuclear Models]] uses occupancy and spin–orbit splitting. [[NP05 Hadrons Quarks and Discrete Symmetries]] uses isospin lowering and adds a colour factor to the complete state. [[QF05 Quantising Spinors and Photons]] gives operator anticommutation as the many-state implementation.

> [!example] Worked example · Derive the exchange projectors
> <span class="scope-extra-beyond">extra · beyond</span>
>
> Exchange both complete particle labels with a linear operator $P$. Exchanging twice restores the starting state, so $P^2=1$.
>
> **1.** For any trial state $v$, set $v_+=(v+Pv)/2$ and $v_-=(v-Pv)/2$. Applying $P$ returns $+v_+$ and $-v_-$ respectively.
>
> **2.** Adding recovers $v$. Applying either projector twice reproduces itself, and applying the opposite projector gives zero by cancellation.
>
> **3.** For $v=|a,a\rangle$, exchange gives $Pv=v$, so $v_-=0$. The Pauli restriction refers to the full one-particle state including spin.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Two spin spaces"] --> B
  B["Total J"] --> C
  C["Exchange parity"] --> D["Fermion occupancy"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Addition decomposes the tensor product into multiplets. Exchange acts on the entire state. Antisymmetric many-fermion states enforce the Pauli principle.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Give the allowed $j$ when $\ell=2$ and $s=1/2$.
2. Can a spin triplet of identical electrons share one spatial orbital?

> [!solution]- Solutions
> 1. $j=5/2,3/2$ with six and four substates.
> 2. No. Its spin factor is symmetric and would require an antisymmetric spatial state, which vanishes for the same orbital.

### Guided problem · Work out an exchange-allowed spin and spatial pairing

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

Two identical electrons occupy orthonormal spatial orbitals $a$ and $b$. Construct states with total spin $S=0$ and $S=1$, and explain what happens to each construction as both spatial orbitals become identical.

> [!solution]- Worked solution
> 1. A spin singlet contributes a minus sign under particle exchange, so multiply it by $(|a,b\rangle+|b,a\rangle)/\sqrt2$. The triplet is symmetric in spin, so multiply each of its three projections by $(|a,b\rangle-|b,a\rangle)/\sqrt2$. The complete states are antisymmetric.
> 2. As $b$ approaches $a$ the orthonormal formula ceases to be the correct normalisation. Use the overlap-dependent norm in the chapter. At exact equality, the antisymmetric orbital wavefunction cannot be normalised because its numerator vanishes. The symmetric orbital product becomes the unit-normalised product $|a,a\rangle$.
> 3. Thus two electrons can share one spatial orbital only through spin antisymmetry in this simple problem. Occupying the same orbital and the same spin state would produce two identical full one-particle labels and a zero determinant.
>
> **Final check.** The result predicts state availability. The Hamiltonian is still needed to compare the energies of allowed spin configurations.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]], §4.2, angular momentum and addition.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=26|Avtar handbook, Addition of angular momenta (group.clebsch-gordan), PDF p. 26]]

