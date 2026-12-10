---
title: "NP07 Weak Interactions Mixing and Neutrinos"
subject: nuclear-particle
type: chapter
chapter: 7
part: "II · Particle interactions"
depth: "Advanced NPP · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP03 Nuclear Decay and Reaction Rates]]","[[QM14 Relativistic Quantum Mechanics and Dirac Spinors]]","[[QF12 Electroweak Theory Symmetry Breaking and Anomalies]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP07 Weak Interactions Mixing and Neutrinos

◀ [[NP06 QCD Phenomenology and Partons]] · [[Nuclear and Particle Physics - Course Map]] · [[NP08 The Standard Model in Measurements]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · Advanced NPP · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Charged and neutral weak currents, effective Fermi theory, CKM, CP violation and neutrino oscillation.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - The weak charged current picks states by flavour. Free propagation picks states by mass. A mixing matrix is the change of basis connecting those two preparations and measurements.
> - The phases of interfering amplitudes matter even when the detector ultimately records separate events.

> [!key] After this chapter you can
> - Connect a low-energy four-fermion vertex to $W$ exchange.
> - Predict a neutrino oscillation probability and distinguish mixing from decay.

> [!definition] Definition · Flavour and mass basis
> A weak charged-current measurement selects a flavour. Free propagation multiplies each mass eigenstate by its own phase. A mixing matrix gives their overlap.

> [!assumption] Assumption · Coherent oscillations
> Different neutrino mass components remain indistinguishable in production and detection and overlap along the measured baseline. Averaging phases or losing overlap reduces interference.

## A heavy mediator looks like a contact interaction

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 9; Martin & Shaw on weak interactions and flavour*

- Charged currents couple the left-chiral members of weak doublets. A factor $P_L=(1-\gamma^5)/2$ makes the coupling chiral.
- Exchange of a $W$ at $|q^2|\ll m_W^2$ replaces $1/(q^2-m_W^2)$ by $-1/m_W^2$. With the usual $V-A$ currents written using $1-\gamma^5$, $G_F/\sqrt2=g^2/(8m_W^2)=1/(2v^2)$ at tree level.
- A neutral $Z$ current has different vector and axial couplings to each field. Nuclear beta decay and muon decay probe the charged current at low energy, while high energies access the mediator directly.

> [!example] Estimate the effective coupling · 🔵 Extra beyond
> - $v=246\,\mathrm{GeV}$ gives
>
>   $$
>   G_F=1/(\sqrt2v^2)\simeq1.17\times10^{-5}\,\mathrm{GeV^{-2}}.
>   $$
> - Neglecting electron mass and radiative corrections, the muon rate scales as $G_F^2m_\mu^5/(192\pi^3)$. The fifth power follows from dimensional analysis once this is the only available mass scale.

### Work out the weak propagator's regime

> [!derivation]+ Match the low-momentum weak interaction
> **1.** The charged-current leptonic vertex can be written $(g/\sqrt2)\bar\nu_L\gamma^\mu e_L W_\mu^+$ plus the conjugate.
>
> **2.** Since $\bar\nu_L\gamma^\mu e_L=\bar\nu\gamma^\mu P_L e$, replacing both $P_L$ by $(1-\gamma^5)/2$ introduces two factors of $1/2$. For $|q^2|\ll m_W^2$, factor the mass out of the denominator and expand the geometric series. Working with the magnitude of the coefficient in the usual Fermi interaction gives
> $$
> \begin{aligned}
> \frac1{q^2-m_W^2}&=-\frac1{m_W^2}\left(1+\frac{q^2}{m_W^2}+\cdots\right),\\
> \frac{G_F}{\sqrt2}
> &=\left(\frac{g}{\sqrt2}\right)^2\frac1{m_W^2}
> \left(\frac12\right)^2
> =\frac{g^2}{8m_W^2}.
> \end{aligned}
> $$
> Each half comes from expressing one left-handed current in terms of a $V-A$ current. The next term in the propagator gives the relative size $|q^2|/m_W^2$ of this approximation's first momentum correction.
>
> **3.** This makes the normalisation meaningful instead of just comparing the dimensions of $G_F$.

> [!example] Estimate the leading propagation correction · 🔵 Extra beyond
> - With $m_W=80$ GeV, a process with $|q|$ of order $1$ GeV has $|q^2|/m_W^2\sim1.6\times10^{-4}$. The exact propagator is well approximated by its first local term for this purpose.
> - Other corrections such as QED radiation or nuclear structure can be much larger. As momentum approaches the boson scale, the propagator's momentum dependence and resonance width become essential.

> [!pitfall] Chirality and direction of travel answer different questions
> - Chirality comes from a projector in the Lagrangian. Helicity describes spin along measured momentum.
> - For ultrarelativistic weak processes they are closely related, with the particle–antiparticle assignments accounted for, but a mass or a frame change matters to the helicity interpretation.

### Derive the CKM matrix and count which complex phases can matter

<span class="scope-extra-book">extra · book</span> *Charged weak currents in the mass basis*

> [!proposition] Proposition · Physical phases of quark mixing
> For three generations of nondegenerate Dirac quarks the charged current has one irreducible complex phase. With two generations it has none.

> [!intuition] A phase needs two paths to reveal itself
> - A single matrix element changes phase if you rename a state. A quartet $V_{ij}V_{kl}V_{il}^*V_{kj}^*$ is invariant because each row and column phase occurs with both signs.
> - Complex conjugation reverses its imaginary part. Such combinations can enter interference observables. A nonzero phase by itself does not predict a particular branching asymmetry without the competing amplitudes.

> [!derivation]+ Derivation · Physical phases of quark mixing
>
> **1. Rotate the two quark sectors into mass eigenstates.**
>
> Write the weak-basis quark columns as $u'_L=U_u u_L$, $d'_L=U_d d_L$, where the columns on the right have definite masses. Why two different rotations? The up and down Yukawa matrices are independent parameters.
>
> Each can be diagonalised by its own left and right unitary rotations, just as a general matrix has left and right singular vectors. The weak charged current in the original basis pairs the components of each doublet. Substitution gives
> $$
> \bar u'_L\gamma^\mu d'_L=\bar u_L\gamma^\mu (U_u^\dagger U_d)d_L,\qquad V=U_u^\dagger U_d .
> $$
>
> **2. Compare charged and neutral currents.**
>
> - The matrices act on flavour while $\gamma^\mu$ acts on spin.
> - For a neutral current within either sector the same substitution gives $U_u^\dagger U_u$ or $U_d^\dagger U_d$, both the identity, for generation-independent charges.
> - This explains the absence of tree-level flavour-changing neutral gauge currents. It is an experimentally consequential difference between the currents.
>
> **3. Count the unitary degrees of freedom.**
>
> - An $n\times n$ unitary matrix has $n^2$ real parameters: start with $2n^2$ real entries and subtract the $n^2$ real constraints in $V^\dagger V=1$.
> - An ordinary real rotation uses $n(n-1)/2$ angles. The remaining $n(n+1)/2$ are phases.
>
> **4. Remove unobservable changes of phase.**
>
> - Arbitrarily rephasing each up or down Dirac mass eigenstate preserves its mass. There are $2n$ candidate rephasings, but a phase common to all quarks cancels out of $V$.
> - Subtract $2n-1$ phases. For generic nondegenerate masses the number of irreducible phases is $(n-1)(n-2)/2$. Two generations can therefore exhibit mixing with one angle and zero CP phases.
> - Three generations allow three angles and one CP phase.

> [!derivation] Derivation
> Fermion masses and mixing angles are measured inputs in this theory. Calculating them from a theory of flavour, or fitting all CKM data, is outside the Standard Model treatment here.

## Flavour may be different from a mass eigenstate

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 9; Martin & Shaw on weak interactions and flavour*

- Quark masses are diagonal in one basis per up- and down-type multiplet. Their left-handed unitary basis changes differ, leaving $V_{\rm CKM}$ in the charged current.
- The two-generation limit is a rotation (Cabibbo mixing). With three generations an irreducible complex phase can generate CP violation.
- A difference of decay rates generally also needs interference of contributions with differing absorptive or final-state phases.
- In neutral meson systems mixing itself adds an interferometer between propagation and decay.

For neutrinos, the charged-current flavour state is $|\nu_\alpha\rangle=\sum_iU_{\alpha i}^*|\nu_i\rangle$. After distance $L$ a relativistic mass state carries relative phase $m_i^2L/(2E)$ in natural units. Interference yields a two-flavour transition probability
$$
P(\nu_\alpha\to\nu_\beta)=\sin^2(2\theta)\sin^2\!\left(1.267\frac{\Delta m^2[\mathrm{eV^2}]L[\mathrm{km}]}{E[\mathrm{GeV}]}\right).
$$
- The phase follows by expanding $E_i\simeq E+m_i^2/(2E)$ for nearly common momentum and setting propagation time approximately $L$.
- The full result uses three flavours, additional phases, and matter potentials when relevant. Three-flavour oscillation measurements require nonzero mass splittings and mixing.
- They do not determine the overall mass offset by themselves.

> [!intuition] The production basis and the propagation basis differ
> - A weak process labels the state by the accompanying charged lepton. While travelling, the state picks up one phase per mass component.
> - A later weak measurement projects their recombined amplitudes back onto a flavour.

> [!example] Find a first maximum · 🔵 Extra beyond
> For $\Delta m^2=2.5\times10^{-3}\,\mathrm{eV^2}$ and $E=1\,\mathrm{GeV}$, the first maximum of the sine squared occurs near $L=496\,\mathrm{km}$. At that point the probability is $\sin^2(2\theta)$ in the two-flavour vacuum approximation.


![[fig_np07_oscillation.png|650]]
*A two-flavour vacuum probability oscillates with baseline divided by energy.*

### Calculate the oscillation from amplitudes before taking the square

> [!derivation] Derivation
> **1.** For two flavours and one real mixing angle choose $|\nu_\alpha\rangle=\cos\theta|\nu_1\rangle+\sin\theta|\nu_2\rangle$ and $|\nu_\beta\rangle=-\sin\theta|\nu_1\rangle+\cos\theta|\nu_2\rangle$.
>
> - After propagation the transition amplitude is $\sin\theta\cos\theta(e^{-i\phi_2}-e^{-i\phi_1})$. Its square is $4\sin^2\theta\cos^2\theta\sin^2[(\phi_2-\phi_1)/2]$.
> - Only after subtracting the two phases do we square.
>
> **2.** With $\phi_i=m_i^2L/(2E)$ the sine argument has $\Delta m^2L/(4E)$, which becomes the numerical unit-conversion factor in the formula above.
>
> **3.** The survival probability is one minus the transition probability in this closed two-state model. In three flavours there are multiple frequencies and CP-sensitive interference.

> [!intuition] A common phase is like shifting the zero of a clock
> - Interference depends on how far two clocks drift relative to each other. Adding exactly the same phase to both signals leaves the measured contrast unchanged.
> - Oscillations determine mass-squared differences because that drift depends on differences.

- For electron neutrinos in ordinary matter, coherent forward charged-current scattering adds an effective potential $V=\sqrt2G_F n_e$ to the electron-flavour entry of the flavour-basis Hamiltonian for neutrinos.
- It reverses sign for antineutrinos. Diagonalising the combined vacuum and matter terms changes the effective mixing angle and eigenvalue gap.
- Matter effects are energy- and density-dependent, so a vacuum-only fit can miss important structure. Coherent propagation is part of the oscillation approximation.
- Averaging over an unresolvable range of phases washes out the oscillatory signal.

> [!connection] Which chapter handles the next link?
> - Use [[QF12 Electroweak Theory Symmetry Breaking and Anomalies]] for the origin of $m_W$ and the chiral neutral couplings.
> - [[NP03 Nuclear Decay and Reaction Rates]] uses weak phase space in nuclei. [[NP08 The Standard Model in Measurements]] turns these coupling differences into observed channels.

## Follow matter mixing with a two-by-two Hamiltonian

<span class="scope-extra-book">extra · book</span> *Martin & Shaw on neutrino mixing in matter*

Subtract a multiple of the identity because it generates only a common propagation phase. Put $\Delta=\Delta m^2/(2E)$ and let $\nu_\alpha$ be the electron flavour.

The vacuum part is $\tfrac{\Delta}{2}(-\cos2\theta\,\sigma_z+\sin2\theta\,\sigma_x)$ in the chosen flavour order. Add $\operatorname{diag}(V,0)$ and subtract its trace part. Its two eigenvalues then split by
$$
\Delta_m=\sqrt{(\Delta\cos2\theta-V)^2+\Delta^2\sin^22\theta},
\qquad \sin^22\theta_m=\frac{\Delta^2\sin^22\theta}{\Delta_m^2}.
$$
For constant density, use $\theta_m$ and phase $\Delta_m L/2$ in the oscillation calculation. A varying density needs piecewise or continuous evolution, and an adiabatic approximation only when the local eigenvectors change slowly compared with the local gap.

> [!derivation] Derivation · Find the maximum effective mixing
> **1.** The off-diagonal term does not change as $V$ varies.
>
> **2.** The two diagonal entries become equal at $V=\Delta\cos2\theta$.
>
> **3.** The eigenvectors at that point are equal-amplitude mixtures, so $\sin^22\theta_m=1$ if the off-diagonal term is nonzero.
>
> **4.** This is the matter resonance. Which sector reaches it depends on the signs of $\Delta m^2$ and $V$, including the sign reversal for antineutrinos.

> [!example] Compare mixing and oscillation frequency · 🔵 Extra beyond
> - For toy $\theta=15^\circ$, vacuum $\sin^22\theta=1/4$. At resonance $V=0.866\Delta$, its effective value rises to one, while the eigenvalue gap falls to $0.5|\Delta|$.
> - Maximum effective mixing changes the oscillation amplitude, and the gap controls the period independently.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Chiral currents"] --> B
  B["Fermi interaction"] --> C
  C["Flavour mixtures"] --> D["Interference and CP"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Weak charged currents connect left chiral particle fields and mix flavours. Their low-energy local interaction is a heavy-propagator approximation.
> - Neutrino oscillations measure differences in propagation phases.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Why does the leading neutrino oscillation probability depend on mass-squared differences?
2. Why does a collider at momentum transfers comparable to $m_W$ need the full $W$ propagator?

> [!solution]- Solutions
> 1. A common phase cancels from the modulus squared, leaving differences of $m_i^2L/(2E)$.
> 2. The expansion in $q^2/m_W^2$ ceases to be a controlled local approximation.

### Guided problem · Infer why a flavour signal averages away

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- In a two-flavour toy model take $\sin^22\theta=0.8$. An experiment samples a broad energy range for which the propagation phase is nearly uniform across many periods.
- Predict the mean transition probability and contrast it with the first maximum and with genuinely vanishing mixing.

> [!solution]- Worked solution
> 1. For a nearly uniform phase, average $\sin^2\varphi$ to $1/2$, giving mean conversion $0.4$. At a phase maximum the conversion would instead be $0.8$. Energy averaging removes the visible modulation without in general removing conversion.
> 2. If mixing vanishes, the prefactor is zero at all energies, so the mean transition is zero. A large spread in baseline or energy can hide oscillatory structure, but persistent flavour fractions can still constrain mixing.
> 3. In real data the flux, interaction cross section and efficiency weight the phase average. The uniform phase result is a useful limiting check, not a replacement for integrating those weights.
>
> **Final check.** The mean survival probability is $0.6$ in this ideal two-channel example.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. If all three neutrino mass eigenvalues are equal, can a non-diagonal mixing matrix alone produce vacuum oscillation?
2. For two flavours, $\Delta m^2=2.5\times10^{-3}\,\mathrm{eV}^2$ and $E=1$ GeV, estimate the first vacuum maximum.
3. Why can a unitary redefinition remove phases from a charged current without changing any decay rate?

> [!derivation]- Reasoning and checks
> 1. Every component acquires the same phase. The amplitude reduces to that common phase times $\sum_i U_{\beta i}U^*_{\alpha i}=\delta_{\beta\alpha}$. A relative propagation phase is required.
> 2. Set the phase $1.267\Delta m^2L/E=\pi/2$. This gives $L\simeq496$ km. The height of the maximum is $\sin^2(2\theta)$, independently of that distance in vacuum.
> 3. Rephasing a quark multiplies the relevant row or column of $V$ by a unit complex phase. External states change convention too. Absolute squares and invariant products in interference terms are unchanged. Counting only combinations surviving such rephasings isolates physical phases.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] ch. 9.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on weak interactions, mixing and CP.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/linear-algebra/eigen.pdf|Avtar handbook, Eigenvalues and eigenvectors]].

