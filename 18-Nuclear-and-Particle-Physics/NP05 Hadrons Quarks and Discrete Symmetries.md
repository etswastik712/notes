---
title: "NP05 Hadrons Quarks and Discrete Symmetries"
subject: nuclear-particle
type: chapter
chapter: 5
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GT11 Matrix Lie Groups and Colour Representations]]","[[QM15 Angular Momentum Addition and Identical Particles]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP05 Hadrons Quarks and Discrete Symmetries

◀ [[NP04 Scattering Form Factors and Detectors]] · [[Nuclear and Particle Physics - Course Map]] · [[NP06 QCD Phenomenology and Partons]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Particle families, flavour and isospin multiplets, meson/baryon spectroscopy and discrete symmetries.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Quark flavour labels which interactions can connect two states. Total spin labels rotations, parity reverses space, and charge conjugation exchanges particles and antiparticles.
> - Decide which interaction acts before imposing a conservation rule. In particular the weak interaction can change strangeness.

> [!key] After this chapter you can
> - Construct charge, strangeness and baryon number from quark content.
> - Apply parity and charge conjugation to simple particle states.

> [!definition] Definition · Flavour, isospin and CP
> Flavour distinguishes quark species. Isospin is an approximate internal rotation of the light up and down quarks. CP combines particle–antiparticle exchange and spatial inversion.

> [!assumption] Assumption · Interaction-specific selection rules
> Apply a symmetry constraint only to interactions that respect it to the desired accuracy. Isospin and CP conservation in the examples are approximations with identifiable breaking effects.

## Choose the quantum numbers that track the interaction

<span class="scope-extra-book">extra · book</span> *Griffiths chs. 1–2, 4–5; Avtar group.product-representations*

- Quarks and leptons are spin-half matter fields. Hadrons are colour-neutral composite states. The valence picture of a baryon uses three quarks, and an ordinary meson uses a quark and an antiquark.
- Gluons and sea quarks contribute to the full state. For light quarks $Q_u=+2/3$, $Q_d=Q_s=-1/3$ in units of $e$.
- Quarks contribute baryon number $1/3$, and strange quarks contribute strangeness $-1$. Antiquarks reverse the signs.

> [!example] Two strange hadrons · 🔵 Extra beyond
> - $\Lambda^0$ has valence content $uds$, so charge $0$, baryon number $1$, strangeness $-1$. $K^+$ has $u\bar s$ with charge $+1$, baryon number $0$ and strangeness $+1$.
> - The opposite strange signs are a useful check in strong production.

- Isospin treats $u,d$ as a doublet. Neglect their small mass difference and electromagnetism and the strong interaction approximately respects this SU(2).
- Proton and neutron form a doublet and pions a triplet. The approximate flavour SU(3) of $u,d,s$ gives octets and decuplets, with larger breaking from the strange-quark mass.
- Flavour SU(3) relates different quark types. Colour SU(3) is a gauge symmetry acting on each type and generates the QCD interaction.

> [!intuition] Sort the same cards by two independent labels
> - One label says which quark flavour is present. Another labels its internal colour component. Multiplying or rearranging the flavour multiplets does not change the requirement that physical hadrons be colour singlets.

- Spin, spatial, flavour and colour factors together give the correct exchange symmetry.
- The $\Delta^{++}$ with three $u$ quarks in a spatially symmetric spin-$3/2$ state is compatible with Pauli exchange because its colour factor is antisymmetric.
- Heavy quarkonium can sometimes be modelled by a short-range attractive potential joined to confinement physics.
- In light hadrons relativistic and chiral effects are more significant. The valence picture explains quantum numbers more directly than it predicts masses.

### Derive an isospin amplitude ratio with ladder operators

> [!definition] Coupled and charge bases
> - Pions form an isospin triplet with $I_\pi=1$ and $m_\pi=1,0,-1$. The proton and neutron form a doublet with $I_N=1/2$ and $m_N=\pm1/2$.
> - The only product with maximal projection $M=3/2$ is $|\pi^+p\rangle=|3/2,3/2\rangle$.

> [!derivation]+ Lower the same state in the two bases
> **1. Lower the total isospin.** In units $\hbar=1$, the ladder coefficient is $\sqrt{(I+M)(I-M+1)}$. Starting at $I=M=3/2$ gives
> $$
> I_-|3/2,3/2\rangle=\sqrt{(3)(1)}\,|3/2,1/2\rangle .
> $$
> **2. Lower the pion and the nucleon separately.** The product rule for the total generator is $I_-=I_{-,\pi}\otimes1+1\otimes I_{-,N}$. Its two terms have coefficients $\sqrt{(2)(1)}$ and $\sqrt{(1)(1)}$:
> $$
> I_-|\pi^+p\rangle=\sqrt2|\pi^0p\rangle+|\pi^+n\rangle .
> $$
> **3. Equate the two calculations.** Divide by $\sqrt3$ to normalise the result:
> $$
> |3/2,1/2\rangle=\sqrt{2/3}|\pi^0p\rangle+\sqrt{1/3}|\pi^+n\rangle,\qquad
> 2/3+1/3=1 .
> $$
> **4. Translate to a measured rate.** For a pure $I=3/2$ strong decay with common reduced amplitude $A$ and equal phase space,
> $$
> \frac{\Gamma(\pi^0p)}{\Gamma(\pi^+n)}
> =\frac{|A|^2(2/3)}{|A|^2(1/3)}=2 .
> $$
> A consistent phase convention can change signs in step 3. The squared ratios survive. Different physical masses or electromagnetic amplitudes can change the measured ratio.

> [!example] Follow charges and flavour through both products · 🔵 Extra beyond
> - Both $\pi^0p$ and $\pi^+n$ carry charge $+1$ and baryon number one. Isospin does more than reject forbidden total charges.
> - The normalised product decomposition fixes relative amplitudes for the allowed charge modes under its symmetry assumptions.

> [!intuition] Projection of one multiplet onto a detector basis
> - The resonance is conveniently labelled by total $I$ and $I_3$. Track detectors distinguish pion and nucleon charges instead.
> - A Clebsch–Gordan coefficient translates the resonance's state into those recorded combinations.

## Parity, charge conjugation, time reversal and CP

<span class="scope-extra-book">extra · book</span> *Griffiths chs. 1–2, 4–5; Avtar group.product-representations*

- Parity sends $\mathbf x\to-\mathbf x$; a relative orbital state of angular momentum $L$ contributes $(-1)^L$. A $q\bar q$ pair carries $P=(-1)^{L+1}$.
- For a neutral self-conjugate $q\bar q$ eigenstate, $C=(-1)^{L+S}$. Charge conjugation exchanges particles with antiparticles and flips charges.
- Time reversal reverses momenta and angular momenta and is antiunitary. The CPT theorem assumes locality, Lorentz invariance and ordinary unitary QFT.
- CP may still be violated, as neutral kaon mixing and decays demonstrate.

> [!example] Classify a vector quarkonium state · 🔵 Extra beyond
> - For $L=0,S=1$ the total $J=1$. Then $P=-1$ and $C=-1$, giving $1^{--}$. For $S=0$ at the same $L$ one gets $0^{-+}$.
> - The different spin assignments help explain distinct decay patterns.


![[fig_np05_flavour.png|650]]
*The light baryon octet is organised by isospin projection and strangeness.*

### Check discrete quantum numbers before constructing a process

> [!derivation] Derivation
> **1.** The neutral pion has $J^{PC}=0^{-+}$ in the simple $L=S=0$ description.
>
> - Two photons each change sign under charge conjugation, and their product is even. Their two-photon invariant mass identifies a pion peak as in [[NP01 Scales Relativistic Kinematics and Thresholds]].
> - A charged meson on its own is generally not a charge-conjugation eigenstate because $C$ changes its charge, even though its neutral partner in a multiplet can have a defined eigenvalue.
> - Orbital parity ties a spatial inversion to $(-1)^L$, but total parity also includes each constituent's intrinsic factor.
>
> **2.** Consider neutral kaons. Strong production labels a strangeness eigenstate, while weak evolution can mix it with the opposite strangeness state.
>
> **3.** If CP were exact the mixtures proportional to $K^0\pm\bar K^0$ in a suitable phase convention would have definite CP and their decays would obey the corresponding channel selection.
>
> - A small observed wrong-CP decay and interference reveal the approximation's limits.
> - Quantitative mixing uses eigenvalues of an effective Hamiltonian with both mass and width, developed conceptually in [[NP07 Weak Interactions Mixing and Neutrinos]].

> [!pitfall] An exact symmetry and an approximate one make different predictions
> - Electric charge conservation rules out a channel outright. Approximate strong isospin motivates ratios and recognisable multiplets, with residual differences allowed.
> - Weak interactions can violate parity even though charge remains conserved.

> [!connection] Reuse the state algebra before the gauge theory
> [[QM15 Angular Momentum Addition and Identical Particles]] gives the lowering construction. [[GT11 Matrix Lie Groups and Colour Representations]] explains why an antisymmetric colour tensor is available for three fundamentals. [[QF11 QCD and Colour Dynamics]] distinguishes that internal gauge symmetry from the flavour classification here.

### How can a neutral kaon change flavour without violating probability conservation?

<span class="scope-extra-book">extra · book</span> *Griffiths, neutral mesons · CP-conserving limit, $\hbar=1$*

> [!model] Model · Neutral-kaon mixing with conserved CP
> Represent a flavour state by two CP propagation eigenstates with independent masses and decay widths. The observed flavour probabilities then include interference and survival.

> [!intuition] A long flight makes a state selection
> - A detector far downstream mainly sees whichever propagation component survives the flight. A detector using a strong interaction there again selects a flavour.
> - These are two experimentally different questions one can ask of the same state.

> [!derivation]+ Derivation · Neutral-kaon mixing with conserved CP
>
> **1. Choose the propagation basis.**
>
> - Strong interactions distinguish $|K^0\rangle=|d\bar s\rangle$ from $|\bar K^0\rangle=|s\bar d\rangle$ by strangeness.
> - Weak interactions can connect them through intermediate states. The basis picked by strong production therefore need not diagonalise subsequent evolution.
> - Choose phases so that CP interchanges these flavour states.
> - If the effective weak evolution conserves CP, its eigenstates can be chosen as
>
>   $$
>   |K_\pm\rangle=(|K^0\rangle\pm|\bar K^0\rangle)/\sqrt2.
>   $$
> - The sum and difference acquire opposite CP signs by direct exchange.
>
> **2. Evolve each component and project onto flavour.**
>
> Prepare $K^0$ at time zero. Each component acquires $e_\pm(t)=\exp[-im_\pm t-\Gamma_\pm t/2]$ in proper time. The half width in the amplitude follows from squaring it to obtain survival probability. Projection back onto the two flavour states gives amplitudes $(e_++e_-)/2$ and $(e_+-e_-)/2$. Taking their absolute squares,
> $$
> P_{K^0,\bar K^0}(t)=\tfrac14
> \left[e^{-\Gamma_+t}+e^{-\Gamma_-t}
> \ \mathbin{\pm}\ 2e^{-(\Gamma_++\Gamma_-)t/2}\cos((m_+-m_-)t)\right],
> $$
> with the upper sign for $K^0$.
>
> **3. Check probability including the decay channels.**
>
> - At $t=0$ the probabilities are one and zero. Their sum at later times is $(e^{-\Gamma_+t}+e^{-\Gamma_-t})/2$. The missing probability is in decay products.
> - If both widths vanish these become ordinary complementary oscillation probabilities.
> - If the masses coincide but the widths differ, the short-lived component is filtered out and the surviving state can still project onto the other flavour.

- CP conservation is a simplifying input to this calculation. In real kaons the long- and short-lived states have small CP impurities.
- Extracting the direct and indirect CP-violating parameters from kaon data is outside this two-state example.

## Use a mass splitting to learn what the valence picture leaves out

<span class="scope-extra-book">extra · book</span> *Griffiths ch. 5, quarkonium and baryon spectroscopy*

- A quarkonium potential baseline might include a short-distance colour attraction and a rising long-distance term.
- At leading spin-independent order, states with different total spin but the same space wavefunction can share a gross energy.
- A spin-spin correction can split them.
- For two spin halves write

  $$
  H_{\rm hf}=A\,\mathbf S_1\cdot\mathbf S_2/\hbar^2.
  $$
- The eigenvalue is $+A/4$ in the triplet and $-3A/4$ in the singlet by expanding total $S^2$. Thus an empirical splitting estimates the effective coefficient for that spatial level.
- In a short-range contact model, the coefficient depends on the spatial wavefunction near the origin. This is why a splitting need not persist unchanged across the orbital spectrum.

> [!example] Diagnose an illustrative multiplet · 🔵 Extra beyond
> - If a spin-triplet $S$-wave level is 120 MeV above the matching singlet, this model gives $A=120$ MeV. The degeneracy-weighted centroid is $(3E_{\rm triplet}+E_{\rm singlet})/4$, because the triplet has three spin projections.
> - Relative to that centroid the shifts are $+30$ and $-90$ MeV. The calculation extracts one hyperfine parameter and leaves the baseline energy to the spin-independent dynamics.

- QCD also supports colour-neutral states with additional valence structure, and meson–meson or baryon–meson degrees of freedom can contribute to spectroscopy.
- The simple $q\bar q$ and $qqq$ rules classify ordinary mesons and baryons at introductory level. Models for an individual unusual peak need more evidence, such as decay patterns, thresholds and angular distributions.
- See [[QF11 QCD and Colour Dynamics]] for why colour neutrality remains the organising condition.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Quark flavours"] --> B
  B["Composite states"] --> C
  C["Symmetry multiplets"] --> D["Decay selection rules"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Flavour organises approximate multiplets and colour confines physical hadrons to singlets. Discrete symmetries constrain allowable amplitudes and diagnose weak-interaction effects.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find charge and baryon number for $udd$.
2. Find $J^{PC}$ for neutral flavour-self-conjugate $q\bar q$ with $L=S=0$.

> [!solution]- Solutions
> 1. $0$ and $1$, the neutron valence assignment.
> 2. $0^{-+}$.

### Guided problem · Find the allowed valence wavefunction before choosing a decay

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

For a baryon with valence content $sss$, assume the spin and orbital state belongs to the lowest spatially symmetric shell and the colour part is the SU(3) singlet. Determine the charge, strangeness, baryon number and allowed total spin for this pattern.

> [!solution]- Worked solution
> 1. Each strange quark contributes charge $-1/3$, strangeness $-1$ and baryon number $1/3$. The aggregate gives $Q=-1$, $S=-3$, $B=1$.
> 2. Three identical flavours mean the flavour factor is symmetric. The lowest spatial product is symmetric by assumption. The colour singlet is totally antisymmetric. Thus the spin factor must be totally symmetric for the entire identical-quark state to be antisymmetric.
> 3. The symmetric sector of three spin-halves is the $J=3/2$ multiplet. Starting at $|\uparrow\uparrow\uparrow\rangle$ and lowering gives four symmetric vectors. Mixed-symmetry spin-$1/2$ states have the wrong permutation behaviour for this particular spatial and flavour assignment. The valence pattern describes the usual $\Omega^-$ classification.
>
> **Final check.** This argument uses colour to satisfy Pauli exchange and does not derive the baryon's measured mass or lifetime.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For a $q\bar q$ pair with $L=1,S=1$, list allowed $J$ and parity.
2. With equal kaon widths and $\Delta m\,t=\pi$, which flavour survives if the initial state was $K^0$?
3. Would replacing all up quarks by down quarks in a multiplet leave every experimental mass identical?

> [!derivation]- Reasoning and checks
> 1. Adding $1$ and $1$ gives $J=0,1,2$. Meson parity is $(-1)^{L+1}=+$ because the intrinsic particle–antiparticle parities contribute a minus sign. A neutral self-conjugate member has $C=(-1)^{L+S}=+$.
> 2. The relative phase reverses one CP component, and the sum representing $K^0$ cancels. The surviving amplitude lies entirely in $\bar K^0$. Its unconditional probability is $e^{-\Gamma t}$, accounting for decays before measurement.
> 3. Exact isospin symmetry would give equal strong-interaction masses at equal up and down mass. Quark mass differences and electromagnetism break that symmetry. Isospin still constrains the pattern of amplitudes where those effects are small.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] chs. 1–2, 4–5.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on hadrons and symmetries.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/representations.pdf#page=30|Avtar, Product representations and selection rules (group.product-representations), PDF p. 30]].

