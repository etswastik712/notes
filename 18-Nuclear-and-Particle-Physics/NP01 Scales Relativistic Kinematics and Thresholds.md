---
title: "NP01 Scales Relativistic Kinematics and Thresholds"
subject: nuclear-particle
type: chapter
chapter: 1
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG entry"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[ED11 Relativistic Electrodynamics]]","[[QM01 From Waves to Probabilities]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP01 Scales Relativistic Kinematics and Thresholds

[[Nuclear and Particle Physics - Course Map]] · [[NP02 Nuclear Binding and Nuclear Models]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG entry

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Energy–length scales, four-momentum, invariant mass, two-body decay and fixed-target thresholds.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A track gives a three-momentum and a calorimeter estimates energy. Combine these as a four-vector for each particle, add the four-vectors, and then ask which combinations all inertial observers agree on.
> - Here $c=1$, so a mass quoted in MeV is its rest-energy scale.

> [!key] After this chapter you can
> - Match a probe's momentum transfer to the scale it can resolve.
> - Use $s$ to calculate thresholds in any inertial frame.
> - Predict decay-product momenta and reconstruct a parent mass.

> [!definition] Definition · Invariant mass and threshold
> Invariant mass is the total energy in the centre-of-momentum frame, divided by $c^2$. A kinematic threshold is the lowest incident energy permitting final particles on their mass shells.

> [!postulate] Postulate · Four-momentum conservation
> The total incoming four-momentum equals the total outgoing four-momentum in an isolated reaction. At threshold the available centre-of-momentum energy just supplies the final rest masses for a massive final state.

## Choose a description by the scale of the experiment

<span class="scope-extra-book">extra · book</span> *Griffiths §§3.1–3.5; Krane ch. 2; Avtar group.lorentz-group*

- A nucleus has a size of order a few femtometres. Slow enough probes see its total charge and mass. A larger momentum transfer can resolve a charge distribution or individual nucleons.
- At still shorter distances, nucleon scattering reveals quark and gluon structure. What looks pointlike depends on the experiment's spatial resolution.
- A rough spatial scale is $\hbar/q$ for spatial momentum transfer $q$. Each Fourier component responds to a different spatial scale, as in [[Fourier Transform]].

> [!intuition] Take a photograph with different resolutions
> - A blurred portrait gives the location and outline of a head. A sharper image reveals features. Higher momentum transfer plays the role of shorter wavelength in the image.
> - The probability of getting decisive data still depends on the interaction and detector.

- Use $c=\hbar=1$ in relativistic calculations. Thus energy, mass and momentum share units. When restoring distances $\hbar c\simeq197.33\,\mathrm{MeV\,fm}$.
- For instance, $q=200\,\mathrm{MeV}$ corresponds to $\hbar c/q=0.987\,\mathrm{fm}$, and $q=2\,\mathrm{GeV}$ to $0.0987\,\mathrm{fm}$.
- Use the spatial momentum transfer in an appropriate frame for that heuristic. In relativistic analyses the invariant $Q^2=-q^\mu q_\mu$ often characterises a spacelike probe.

### Convert the scale estimate before plugging numbers in

In ordinary units a plane wave with momentum $p$ has spatial phase $px/\hbar$. Compare two equal weak scatterers at $\mathbf r$ and $\mathbf r+\mathbf d$. With momentum transfer $\mathbf q=\mathbf p_{\rm in}-\mathbf p_{\rm out}$, the incident and outgoing plane-wave phases at each centre combine as follows:
$$
\begin{aligned}
A_1&=a\,e^{i\mathbf q\cdot\mathbf r/\hbar},&
A_2&=a\,e^{i\mathbf q\cdot(\mathbf r+\mathbf d)/\hbar},\\
A_1+A_2&=A_1(1+e^{i\delta}),&
\delta&=\mathbf q\cdot\mathbf d/\hbar,\\
|A_1+A_2|^2&=|a|^2(1+e^{i\delta})(1+e^{-i\delta})
=2|a|^2(1+\cos\delta).
\end{aligned}
$$
- For $|\delta|\ll1$, $\cos\delta=1-\delta^2/2+\cdots$. The measured intensity then changes only quadratically with separation.
- If $qd/\hbar\ll1$ all contributions add almost in phase and it is difficult to distinguish their locations. This is the reason for using $\hbar/q$ as the resolution scale rather than the full wavelength $h/q$.
- Details of the target, kinematics and instrumental acceptance determine how much information is recoverable near that scale.

> [!example] Convert fm to a characteristic energy · 🔵 Extra beyond
> - A charge distribution with radius $R=4$ fm is beginning to be resolved when $qR/\hbar\sim1$, or $qc\sim197.33/4\simeq49.3$ MeV.
> - For $qc=5$ MeV the dimensionless phase is near $0.10$ across one radius. For $qc=500$ MeV it is about $10$, so substantial cancellation is possible.
> - [[NP04 Scattering Form Factors and Detectors]] turns this phase into a measurable form factor.

> [!pitfall] Beam momentum and momentum transfer differ
> - A large beam momentum permits resolution. A nearly forward elastic scattering event can still exchange very little momentum.
> - In high-energy analyses $Q^2$ and the spatial $|\mathbf q|^2$ coincide only when the energy transfer is negligible in the chosen frame.

## Keep four-momentum through the whole calculation

<span class="scope-extra-book">extra · book</span> *Griffiths §§3.1–3.5; Krane ch. 2; Avtar group.lorentz-group*

Use $p^\mu=(E,\mathbf p)$ and $\eta=(+---)$, so $p^2=m^2$ for one on-shell particle. The observer's three-momentum and energy change under boosts in [[ED11 Relativistic Electrodynamics]].

The [[Invariant Mass]] of a collection is $M_{\rm inv}^2=(\sum_i p_i)^2$. It is the squared total energy in the centre-of-momentum frame when that frame exists.

For two photons, $p_i^2=0$ and $\mathbf p_1\cdot\mathbf p_2=E_1E_2\cos\theta$, giving
$$
M_{\gamma\gamma}^2=2E_1E_2(1-\cos\theta).
$$

> [!example] Reconstruct a two-photon parent · 🔵 Extra beyond
> - Two $70\,\mathrm{MeV}$ photons at an opening angle of $150^\circ$ give $M_{\gamma\gamma}=135.23\,\mathrm{MeV}$.
> - The value comes from both energies and their angle. A reconstructed peak in many events helps identify a parent while background can populate the same region.

For a two-body decay $M\to m_1+m_2$ in its rest frame, $p_2=P-p_1$ gives $m_2^2=M^2+m_1^2-2ME_1$. Then
$$
E_1=\frac{M^2+m_1^2-m_2^2}{2M},\qquad
|\mathbf p_1|=|\mathbf p_2|=
\frac{\sqrt{[M^2-(m_1+m_2)^2][M^2-(m_1-m_2)^2]}}{2M}.
$$
- Real momenta and positive outgoing energies require $M\ge m_1+m_2$. The result determines whether phase space exists.
- Matrix elements and selection rules determine whether there is a nonzero rate.

### Make a decay table in the parent rest frame

- The Källén expression can be written as $p_\star=\sqrt{\lambda(M^2,m_1^2,m_2^2)}/(2M)$, where $\lambda(x,y,z)=x^2+y^2+z^2-2xy-2xz-2yz$.
- It appears because $E_1^2-m_1^2$ is a difference of two terms that factors into physical and pseudothreshold pieces.
- Positive energies and conservation select $M\ge m_1+m_2$. A formal nonnegative square root at $M\le|m_1-m_2|$ would assign an unacceptable outgoing energy for that decay.

> [!derivation] Derivation · Derive the momentum without using the Källén formula as a lookup
> **1.** With $P=(M,0)$ and $p_2=P-p_1$, the identity $p_2^2=M^2+m_1^2-2ME_1$ immediately gives $E_1$.
>
> **2.** Then
>
> $$
> 4M^2p_\star^2=(M^2+m_1^2-m_2^2)^2-4M^2m_1^2.
> $$
>
> Factor the difference of squares as $[(M-m_1)^2-m_2^2][(M+m_1)^2-m_2^2]$.
>
> **3.** Multiplying the four linear factors in pairs gives the two bracketed factors stated above.

> [!example] An asymmetric decay and its lab energies · 🔵 Extra beyond
> - A parent of mass $8$ decays to masses $3$ and $1$. In its rest frame $E_1=4.5$, $E_2=3.5$ and $p_\star=\sqrt{4.5^2-3^2}\simeq3.354$.
> - If its lab speed is $0.6$, particle 1 emitted parallel to the boost has $E_{1,\max}=\gamma(E_1+\beta p_\star)\simeq8.14$.
> - Emission directly backward gives $E_{1,\min}\simeq3.11$. The two-body momentum is fixed in the parent frame, while a detector can see a range of energies from differently oriented decays.

- The photon formula is the $m_1=m_2=0$ special case in any lab frame. Halve the angle and the mass can change even if the measured photon energies stay the same.
- If the errors are small, differentiating $M^2$ gives fractional variation $\delta M/M\simeq\tfrac12(\delta E_1/E_1+\delta E_2/E_2+\cot(\theta/2)\delta\theta)$.
- Collimated photon pairs amplify angular uncertainties.

> [!intuition] A decay has a definite rest-frame scale and a variable lab view
> - A rotating pair of equal and opposite arrows has the same lengths in its own frame. Boost it and the forward arrow gains energy while the backward arrow loses energy.
> - The four-vector sum retains the parent mass across every such view.

### Translate the rest-frame answer into what a detector measures

<span class="scope-extra-beyond">extra · beyond</span> *Worked derivation for a spin-zero parent decaying to two photons*

> [!proposition] Proposition · Lab energy spectrum of a boosted two-photon decay
> For isotropic decay at fixed boost, the lab energy of a randomly selected photon is uniform between two endpoints whose product is the squared rest-frame photon energy.

> [!derivation]+ Derivation · Lab energy spectrum of a boosted two-photon decay
>
> **1. Boost a photon from the parent rest frame.**
>
> A rest-frame decay has just one photon energy, $E_\star=M/2$. Why does a moving sample produce a *band* of energies? Choose the lab $z$ axis along the parent's motion. In its rest frame the photon has $p_\star^z=E_\star\cos\theta_\star$ in $c=1$ units. A boost to the lab mixes time and longitudinal momentum, giving
> $$
> E_\gamma=\gamma E_\star(1+\beta\cos\theta_\star),\qquad
> p_\gamma^z=\gamma E_\star(\cos\theta_\star+\beta).
> $$
>
> **2. Check angles and total energy.**
>
> - Transverse momentum is unchanged. Dividing the second formula by the first gives the lab angle's cosine and shows why directions crowd forward for a fast parent.
> - The other photon has $\cos\theta_\star$ reversed, so their measured energies add to $2\gamma E_\star=\gamma M$ at every angle.
> - This is an immediate conservation check.
>
> **3. Transform the probability density.**
>
> - For a spin-zero parent there is no preferred direction in its rest frame. A uniform solid angle gives probability $dP=d\cos\theta_\star/2$ after integrating over azimuth using the positive integration measure.
> - The linear energy relation then gives $dP/dE_\gamma=1/(2\gamma\beta E_\star)$ between endpoints $E_\pm=\gamma E_\star(1\pm\beta)$ for a randomly chosen photon.
> - The density integrates to one because the interval width is $2\gamma\beta E_\star$.
>
> **4. Recover the invariant scale.**
>
> The endpoint product $E_+E_-=E_\star^2$ is independent of boost. When $\beta\to0$ the band collapses to the single rest-frame line.

> [!example] Reconstruct a parent without knowing its speed in advance
> - Suppose ideal monoenergetic parents give endpoints at $50$ and $200$ MeV. Then $M=2\sqrt{E_+E_-}=200$ MeV, the lab energy of each parent is $250$ MeV, and $\beta=(200-50)/(200+50)=0.60$.
> - A photon at the centre of the band came out sideways in the parent rest frame. Its lab angle has $\cos\theta=0.60$.

- The flat band assumes isotropic rest-frame emission, a common boost and full acceptance. Spin alignment, a distribution of parent speeds or an angular cut changes the measured shape.
- A detector response model belongs to [[NP04 Scattering Form Factors and Detectors]]. Predicting an absolute decay probability from kinematics alone is outside scope.

## Why colliders use opposing beams

<span class="scope-extra-book">extra · book</span> *Griffiths §§3.1–3.5; Krane ch. 2; Avtar group.lorentz-group*

For projectile $a$ and target $b$ at rest, $s=(p_a+p_b)^2=m_a^2+m_b^2+2m_bE_a$.

At threshold the outgoing particles have no relative motion in their own centre-of-momentum frame, so $s_{\rm th}=(\sum_f m_f)^2$ for the stated final state.

Any conserved charge can force additional products into that sum. Solving for the lab kinetic energy gives
$$
K_{a,\rm th}=\frac{(\sum_f m_f)^2-(m_a+m_b)^2}{2m_b}.
$$
Equal-mass beams with equal opposing momenta have $s=(2E_{\rm beam})^2$. A fixed target still requires the outgoing system to carry the lab momentum, leaving less energy for the creation of rest mass.

![[fig_np01_threshold.png|680]]
*For equal-mass beams, centre-of-momentum energy increases linearly with collider beam energy and only as the square root of the beam energy at high energy in a fixed-target experiment.*

> [!example] A fixed-target pion threshold · 🔵 Extra beyond
> - For $p+p\to p+p+\pi^0$, take rounded masses $m_p=938.27$ and $m_{\pi}=134.98$ MeV.
> - Then
>
>   $$
>   K_{\rm lab}=2m_\pi+m_\pi^2/(2m_p)=279.67\,\mathrm{MeV}.
>   $$
> - An equal-beam collider needs each beam proton to have $K=67.49\,\mathrm{MeV}$. Actual yield tends to vanish at exact threshold as available phase space closes.

> [!pitfall] State the energy before comparing experiments
> - A lab beam energy can mean total or kinetic energy. An accelerator announcement frequently gives centre-of-momentum energy.
> - $s$ is the square of this energy. Keep all three quantities labelled.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Fixed-target and collider thresholds
> Compare how much of the lab kinetic energy goes into the invariant mass of the final state.
>
> ![[np_threshold.png|720]]
>
> **Try:** For a rest-mass addition of 134.98 MeV, the fixed target needs about 279.67 MeV while equal opposing beams each need 67.49 MeV.
>
> [▶ Open the tool in your browser](../Assets/interactive/np_threshold.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/np_threshold.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Recoil and threshold as an energy budget

- For a target at rest and a light projectile such as a photon, $s=m_b^2+2m_bE_\gamma$. At threshold for $\gamma+p\to p+\pi^0$, this gives $E_\gamma=m_\pi+m_\pi^2/(2m_p)\simeq144.69$ MeV using the rounded masses above.
- The $9.71$ MeV beyond the pion mass is recoil. The final products have zero *relative* velocity at threshold. They share a nonzero lab velocity because the initial photon brought momentum.

- For the proton beam example, the lab momentum near threshold is $p_a=\sqrt{K(K+2m_p)}$. With $K\simeq279.67$ MeV, $p_a\simeq776.6$ MeV and $E_a+m_p\simeq2156.2$ MeV.
- Their ratio gives centre-of-momentum speed about $0.360c$. In that frame every product can be at rest at threshold.
- Boosting back makes all products move together.

> [!derivation] Derivation · Recover a familiar nonrelativistic rule for endothermic reactions
> **1.** Write the outgoing mass sum as $m_a+m_b+\Delta$ with $\Delta>0$.
>
> **2.** Then the exact expression is
>
> $$
> K_{\rm th}=\Delta(1+m_a/m_b)+\Delta^2/(2m_b).
> $$
>
> To leading order in a small energy deficit, the first factor is the usual threshold-recoil correction.
>
> **3.** The full formula keeps the term quadratic in the deficit.

> [!connection] Kinematics is only the first step
> [[NP03 Nuclear Decay and Reaction Rates]] takes the allowed final states and asks how often transitions occur. [[QF06 Perturbation Theory and QED Scattering]] turns interaction amplitudes into rates with the same Lorentz-invariant phase space. [[Natural and Geometrised Units]] keeps the conversion between MeV, centimetres and femtometres explicit when needed.

### Work from conservation first

- Before evaluating a threshold, check initial and final charges, baryon number if relevant, available energy and the specification of the target.
- If a proposed channel is kinematically permitted but violates an exact conserved charge, changing the beam energy cannot make it allowed.
- If the channel is permitted and reaction products leave at different angles, those angles reflect dynamics and phase space, not a failure of four-momentum conservation.

> [!example]- A failed energy-only argument
> - A single photon in empty space cannot decay to an electron and positron even if its energy exceeds $2m_e$. The invariant of its initial four-vector is zero, and the final pair has invariant at least $2m_e$.
> - Near a nucleus the nucleus can carry recoil, so the initial participants and total invariant have changed.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Momentum transfer"] --> B["Resolution"]
  C["Four-momentum"] --> D["Invariant mass"]
  D --> E["Decay and thresholds"]
  E --> F["Cross sections and rates"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Resolution improves with momentum transfer. Add four-momenta before squaring. At threshold, the products' centre-of-momentum energy is their rest-mass sum.
> - Phase space restricts rates but cannot fix them alone.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Find the invariant mass of two head-on $30\,\mathrm{MeV}$ photons. Repeat for parallel photons.
2. For a parent of mass $10$ decaying to masses $3$ and $4$, find both rest-frame energies and the momentum.
3. Show the high-energy scaling of fixed-target $\sqrt{s}$.

> [!solution]- Solutions
> 1. Head-on gives $60\,\mathrm{MeV}$. Parallel gives zero and has no massive centre-of-momentum frame.
> 2. $E_1=4.65$, $E_2=5.35$ and $|\mathbf p|=\sqrt{4.65^2-3^2}\simeq3.55$ in the same energy units.
> 3. For $E_a\gg (m_a^2+m_b^2)/(2m_b)$, $\sqrt{s}\simeq\sqrt{2m_bE_a}$.

### Guided problem · Find the threshold and then keep doing kinematics

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A photon strikes a resting proton and produces a proton plus a neutral pion. Use the rounded masses in this chapter.
- At threshold calculate the incident photon energy and the pion's lab energy. Explain why the threshold photon energy exceeds the final pion energy.
- Then predict how the result changes if the target is assumed infinitely heavy.

> [!solution]- Worked solution
> 1. Set $m=m_p$, $m_\pi=\mu$. The initial invariant is $m^2+2mE_\gamma$; the final invariant at threshold is $(m+\mu)^2$. Hence $E_\gamma=\mu+\mu^2/(2m)\simeq144.69$ MeV.
> 2. In the centre-of-momentum frame both products are at rest at threshold. The final system's boost factor to the lab is $\gamma_{\rm cm}=(m+E_\gamma)/(m+\mu)\simeq1.00905$. Thus the pion’s lab energy is about $136.20$ MeV and the proton’s lab energy is about $946.76$ MeV.
> 3. Energy used above the pion's rest energy is the *combined* recoil kinetic energy. Of approximately $9.71$ MeV above $\mu$, about $1.22$ goes to pion kinetic energy and $8.49$ to proton recoil. The same boost gives the two their shared velocity. Taking a much heavier target of unchanged mass before and after keeps its recoil momentum but reduces the kinetic price, so $E_\gamma\to\mu$ in that limit.
>
> **Final check.** The outgoing lab energies add to the incoming $m+E_\gamma$. Summing rest masses alone gives only the invariant threshold in the centre-of-momentum frame.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Two equal-energy photons move parallel. Does doubling both energies double their combined invariant mass?
2. Show why threshold means all final massive products share one velocity in the lab.
3. An isotropic two-photon decay has lab endpoints $25$ and $100$ MeV. Find the parent mass and the energy of a photon emitted backwards in its rest frame.

> [!derivation]- Reasoning and checks
> 1. Their total energy and the magnitude of total momentum are equal, hence $M^2=E_{\rm tot}^2-|\mathbf p_{\rm tot}|^2=0$ at either energy. A large beam energy alone does not create centre-of-momentum energy.
> 2. In the centre-of-momentum frame the sum $\sum_i\sqrt{m_i^2+p_i^2}$ is minimised by every $\mathbf p_i=0$, consistent with zero net momentum. A common boost then gives every product the same lab velocity. Equal lab momenta would generally be wrong for unequal masses.
> 3. The mass is $2\sqrt{25\cdot100}=100$ MeV. Backward emission has $\cos\theta_\star=-1$ in the boost formula and gives the lower endpoint, $25$ MeV. The other photon carries $100$ MeV to conserve energy.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths, Introduction to Elementary Particles]], ch. 3, printed pp. 89–113.
- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]], ch. 2, nuclear units and scales.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=50|Avtar, The Lorentz group (group.lorentz-group), PDF p. 50]].

