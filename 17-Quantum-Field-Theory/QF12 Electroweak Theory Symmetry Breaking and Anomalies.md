---
title: "QF12 Electroweak Theory Symmetry Breaking and Anomalies"
subject: qft
type: chapter
chapter: 12
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF10 Yang–Mills Fields and Gauge Fixing]]","[[GT11 Matrix Lie Groups and Colour Representations]]","[[QM14 Relativistic Quantum Mechanics and Dirac Spinors]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF12 Electroweak Theory Symmetry Breaking and Anomalies

◀ [[QF11 QCD and Colour Dynamics]] · [[Quantum Field Theory - Course Map]] · [[QF13 Determinants Solitons and Instantons]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Goldstone modes, Higgs mechanism, electroweak mixing and chiral anomalies.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Masses of small fluctuations are read from the quadratic action about a stable vacuum. First locate that vacuum.
> - Then test which transformations move it, and expand along those directions. The gauge coupling and scalar potential are inputs.
> - The surviving photon and the vector mass relation follow from them.

> [!key] After this chapter you can
> - Derive electroweak gauge-boson masses from the scalar kinetic term.
> - Check a gauge-anomaly cancellation for one fermion generation.

> [!definition] Definition · Generator and vacuum direction
> A generator gives the infinitesimal change of a field under a continuous transformation. At a chosen vacuum it either vanishes there or points along a direction in the orbit of degenerate vacua.

> [!model] Model · Electroweak vacuum
> Use the stated gauge representations and scalar potential with a stable nonzero vacuum. The measured couplings and vacuum scale enter the predictions.

## Global breaking and the gauge case

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11, 19–21; Schwartz on electroweak interactions*

- With a complex scalar potential $V=-\mu^2|\phi|^2+\lambda|\phi|^4$ ($\mu^2,\lambda>0$), minima form a circle. Their radius is $v/\sqrt2$, $v^2=\mu^2/\lambda$.
- Write $\phi=(v+h)e^{i\theta/v}/\sqrt2$. The radial mode $h$ has mass squared $2\lambda v^2$; the global phase mode has no potential, illustrating a Goldstone boson.
- In a gauged version the kinetic term contains $\tfrac12(v+h)^2(\partial_\mu\theta/v-qA_\mu)^2$. Choosing a representative with $\theta=0$ produces mass $qv$ in magnitude for $A_\mu$.
- The scalar angular degree of freedom supplies its longitudinal polarisation.

> [!intuition] Compare a valley of configurations with a family of descriptions
> - A global symmetry connects physically different vacuum orientations and permits low-energy waves of that orientation.
> - In the gauge theory an orientation change can be compensated by the connection. The physical spectrum now contains the massive-vector polarisation instead.

### Prove the massless-mode count and watch one direction become longitudinal

<span class="scope-extra-book">extra · book</span> *Goldstone's argument for a smooth classical potential*

> [!theorem] Theorem · Broken global generators give flat potential directions
> At a stationary vacuum of a smooth globally invariant scalar potential, every independent broken-generator tangent lies in the kernel of its Hessian. A gauged tangent can become a vector's longitudinal mode.

> [!intuition] How to recognise the surviving photon
> - Apply a proposed local generator to the electroweak vacuum. If it annihilates the vacuum, its gauge potential gets no quadratic term from $|DH|^2$.
> - The neutral mixing matrix below performs this same test in components.

> [!proof]+ Proof · Broken global generators give flat potential directions
>
> **1. Differentiate the symmetry identity.**
>
> Collect the real scalar components in a column $\varphi$. A continuous symmetry moves them infinitesimally by $\delta\varphi=\epsilon T\varphi$.
>
> Symmetry of the potential means its slope along this direction vanishes for *every* configuration: $\partial_i V\, (T\varphi)_i=0$. Differentiate with respect to $\varphi_j$ and evaluate at a stationary vacuum $v$. The product rule gives
> $$
> (\partial_j\partial_iV)_v(Tv)_i+(\partial_iV)_vT_{ij}=0 .
> $$
>
> **2. Identify the null eigenvector.**
>
> - The second term vanishes by stationarity.
> - The Hessian in the first term is the mass-squared matrix for canonically normalised real fields, since it is the coefficient of the quadratic Taylor term.
> - If $Tv\ne0$, it has a zero eigenvector. If $Tv=0$, the equation reads $0=0$ and predicts no new mode. Count independent tangent vectors, since different generators can point in the same direction.
> - The proof applies at a stable vacuum in a relativistic scalar theory. A complete quantum Goldstone theorem uses current matrix elements as well.
>
> **3. Expand the local gauge model.**
>
> What changes if the symmetry is gauged? In the simple Abelian case take $\phi=(v+h)e^{i\pi/v}/\sqrt2$ and $D_\mu=\partial_\mu-igA_\mu$. Expanding the kinetic energy to quadratic order gives
> $$|D\phi|^2=\tfrac12(\partial h)^2+\tfrac12(\partial_\mu\pi-gvA_\mu)^2+\cdots .$$
>
> **4. Count physical polarisations.**
>
> Under a local transformation $\pi\to\pi+v\alpha$ and $A_\mu\to A_\mu+\partial_\mu\alpha/g$. Define $B_\mu=A_\mu-\partial_\mu\pi/(gv)$. This combination is invariant and $F(B)=F(A)$ because mixed partials commute.
>
> The square becomes $g^2v^2B_\mu B^\mu/2$. For a free massive vector its equation is $\partial_\mu F^{\mu\nu}+g^2v^2B^\nu=0$. Take a divergence.
>
> Commuting partial derivatives makes their product symmetric, while $F^{\mu\nu}$ is antisymmetric. Relabelling the two dummy indices proves the contraction vanishes:
> $$
> \begin{aligned}
> D&=\partial_\nu\partial_\mu F^{\mu\nu}
> =\partial_\mu\partial_\nu F^{\nu\mu}=-D\quad\Longrightarrow\quad D=0,\\
> 0&=D+g^2v^2\partial_\nu B^\nu
> \quad\Longrightarrow\quad \partial_\nu B^\nu=0\qquad(gv\ne0).
> \end{aligned}
> $$
> - This last division is exactly where the vector mass is needed. In its rest frame this sets $B^0=0$, leaving three independent spatial polarisations.
> - Originally we had two photon polarisations plus two real scalar components. Afterwards there are three vector polarisations and one radial scalar.
> - All four degrees of freedom are accounted for.

- The anomalous triangle coefficient used later is a quantum loop input. Charge sums test whether its gauge-breaking part cancels.
- Deriving that coefficient with a regulated chiral fermion measure is outside the scalar symmetry-breaking proof.

## Derive the electroweak masses

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11, 19–21; Schwartz on electroweak interactions*

> [!derivation] Derivation
> **1.** Use one Higgs doublet with hypercharge $Y=1/2$ and $Q=T_3+Y$.
>
> **2.** For $H=(0,v/\sqrt2)^T$ the covariant derivative gives charged mass $m_W=gv/2$ and a neutral mass term $v^2(gW^3-g'B)^2/8$. Diagonalise with $\tan\theta_W=g'/g$:
> $$
> Z=\cos\theta_W W^3-\sin\theta_W B,\quad A=\sin\theta_W W^3+\cos\theta_W B,\quad
> m_Z=\tfrac v2\sqrt{g^2+g'^2},\quad m_A=0 .
> $$
> - The charge is
>
>   $$
>   \begin{aligned}
>   e&=g\sin\theta_W\\
>   &=g'\cos\theta_W
>   \end{aligned}.
>   $$
> - Yukawa terms connect left- and right-handed multiplets using $H$ or its conjugate and yield $m_f=y_f v/\sqrt2$ after symmetry breaking.
> - Diagonalising up and down quark Yukawa matrices rotates their charged-current coupling into the CKM matrix.

> [!example] Check the scale at tree level · 🔵 Extra beyond
> - For $v=246\,\mathrm{GeV}$, $g=0.65$ and $g'=0.36$, $m_W=80.0\,\mathrm{GeV}$, $m_Z=91.4\,\mathrm{GeV}$ and $\sin^2\theta_W=0.235$.
> - These rounded toy inputs illustrate the relation. Radiative corrections and scheme definitions matter for precision fits.

- In $R_\xi$ gauges choose a gauge-fixing function that cancels vector–Goldstone mixing at quadratic order. Individual graphs can depend on $\xi$ while physical on-shell observables do not.
- At energies large compared with the vector mass, a longitudinal-vector amplitude is related to the corresponding Goldstone amplitude up to normalisation and mass-suppressed corrections.
- This allows a controlled high-energy description of longitudinal scattering.

### Follow the two entries of the doublet

In $D_\mu=\partial_\mu-ig\,(\sigma^a/2)W_\mu^a-ig'B_\mu Y$, the vacuum has $T_3=-1/2$ and $Y=1/2$.

The off-diagonal matrices $T^1,T^2$ move the vacuum vector into the other doublet component, which produces $g^2v^2W^+_\mu W^{-\mu}/4$.

The diagonal terms act on the filled lower component and produce the neutral combination $gW^3-g'B$. Its mass matrix is proportional to
$$
\begin{pmatrix}g^2&-gg'\\-gg'&g'^2\end{pmatrix}.
$$
- Its determinant vanishes and its trace is $g^2+g'^2$. The zero eigenvector is proportional to $(g',g)$ and the massive eigenvector to $(g,-g')$.
- The electric generator $Q=T_3+Y$ annihilates the vacuum, explaining the zero eigenvalue without diagonalising it.
- Rotating the fermion couplings by the same angle gives a photon factor $eQ$ and a $Z$ factor proportional to $T_3-\sin^2\theta_W Q$ for each chiral component.

> [!derivation] Derivation · Why the electron Yukawa term respects hypercharge
> **1.** In $\bar L_L H e_R$, the hypercharges are $+1/2$, $+1/2$, and $-1$, so they sum to zero.
>
> **2.** The SU(2) doublet index contracts between $\bar L_L$ and $H$.
>
> **3.** With $H$ replaced by its lower-component vacuum, the term becomes $-(y_e v/\sqrt2)\bar e_L e_R$ plus its conjugate.
>
> **4.** The up-quark Yukawa instead needs $\tilde H=i\sigma^2H^*$, which has hypercharge $-1/2$ and a vacuum in the upper component.

> [!example] Predict two different neutral couplings · 🔵 Extra beyond
> - At toy $\sin^2\theta_W=0.235$, a left electron has $T_3-\sin^2\theta_WQ=-0.265$. Its right component has $T_3=0$ and gives $+0.235$.
> - Both have $Q=-1$ for the photon. A parity-sensitive measurement can therefore test weak chiral couplings even when charge measurements cannot distinguish the two.

## Classical currents can acquire quantum anomalies

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11, 19–21; Schwartz on electroweak interactions*

An anomaly is a quantum violation of a classical current relation caused by the regularised measure or loop calculation. For a gauged symmetry the fermion content must cancel it.

For $SU(2)^2U(1)_Y$, each left-handed doublet contributes its hypercharge times the same quadratic index. For one generation $3(1/6)+(-1/2)=0$, where three counts colour.

Include right-handed multiplets as left-handed conjugates for the cubic Abelian test:
$$
6(1/6)^3+3(-2/3)^3+3(1/3)^3+2(-1/2)^3+1^3=0.
$$
There are also mixed colour, gravitational and global $SU(2)$ consistency checks. In contrast, a global axial-current anomaly can describe a real effect, for example the anomalous electromagnetic contribution to neutral pion decay.


![[fig_qf12_higgs.png|650]]
*The potential has a radial restoring curvature at the minimum. The angular coordinate follows the vacuum orbit.*

### Where the axial anomaly coefficient comes from

<span class="scope-extra-book">extra · book</span> *QFT II · spectral flow of a massless Dirac field. [Tong, Gauge Theory, ch. 3](https://davidtong.org/teaching/gauge-theory/)*

> [!definition] Axial charge
> - For one massless Dirac field let $N_R,N_L$ be the right- and left-handed fermion numbers, measured relative to the filled negative-energy vacuum.
> - Define $Q_5=N_R-N_L$. The conserved electric charge is proportional to their sum. Use $\hbar=c=1$, positive charge $q$, and uniform parallel fields along $+z$.

> [!proposition] Axial charge production in parallel fields
> With right-handed positive-energy modes travelling along $+z$ in the lowest level for $qB>0$, the axial density changes at rate $q^2\mathbf E\cdot\mathbf B/(2\pi^2)$ for this single Dirac fermion. The vector charge stays fixed.

> [!derivation]+ Count levels crossing zero energy
> **1. Find the unpaired spin channel.** For the right-handed Weyl Hamiltonian $H_R=\boldsymbol\sigma\cdot\boldsymbol\pi$, squaring as in [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] gives
>
> $$
> H_R^2=\boldsymbol\pi^2-q\sigma_z B.
> $$
>
> - The transverse oscillator contributes $(2n+1)qB$. At $n=0$ only spin up cancels that transverse energy. On this unpaired mode $H_R=p_z$ and $H_L=-p_z$.
> - Higher transverse levels have a gap at zero, so they cannot change the count by crossing it.
>
> **2. Count copies of this one-dimensional channel.** In a transverse box of area $A=L_x L_y$ with gauge $A_y=Bx$, each allowed $p_y$ labels an orbit centred at $x=p_y/(qB)$.
>
> - Adjacent allowed momenta differ by $2\pi/L_y$. The number of distinct centres per area is therefore $qB/(2\pi)$, taking the large-box limit.
>
> **3. Move the occupied momenta.** A weak electric field shifts longitudinal kinetic momentum by $dp_z=qE\,dt$.
>
> - The spacing of momenta in a box of length $L_z$ is $2\pi/L_z$. Each channel therefore has $qE/(2\pi)$ states per unit length per unit time passing through $p_z=0$.
> - Multiplying by the degeneracy per area gives $r=q^2EB/(4\pi^2)$ crossings per volume per time on each branch.
>
> **4. Count the hole as well as the particle.** Initially the right branch has all $p_z<0$ occupied.
>
> - As momenta shift right, occupied states enter the positive-energy part. The left branch initially has $p_z>0$ occupied at negative energy.
> - The same shift leaves holes near zero there. Hence $\dot n_R=+r$, $\dot n_L=-r$, $\dot n_R+\dot n_L=0$ and $\dot n_R-\dot n_L=2r$.
> - Reversing either field reverses the axial rate.

> [!intuition] Why a classical symmetry can fail this test
> - Each one-particle branch conserves chirality during the shift. The vacuum against which particles and holes are counted extends down the entire spectrum.
> - Defining its subtraction to preserve electric charge leaves an imbalance between right and left. This is a quantum statement about the many-body current.

- The derivation fixes the Abelian axial coefficient in this background and convention. The non-Abelian triangle diagrams and the regularisation of a general chiral gauge theory require additional group traces.
- The cancellation tests below specify which of those traces must vanish.

### Compare the anomaly tests rather than memorising one sum

- For $SU(3)^2U(1)_Y$, the left quark doublet contributes two fundamentals with $Y=1/6$. The conjugates of the right up and down singlets carry $Y=-2/3,+1/3$.
- The shared quadratic colour index multiplies $2(1/6)-2/3+1/3=0$. For a mixed gravitational hypercharge test sum *all* hypercharges including their multiplicities: $6(1/6)+3(-2/3)+3(1/3)+2(-1/2)+1=0$.
- A generation also has four left weak doublets, three coloured quark copies and one lepton copy, which avoids the odd-doublet global SU(2) anomaly.
- These calculations use left-handed fields throughout.
- Keeping right-handed fields as if they contributed identically to left-handed ones would reverse the needed conjugations and spoil the count.

> [!intuition] Classical invariance leaves work to do at the quantum level
> - A classically conserved current can acquire a loop contribution depending on how the quantum theory is regulated.
> - A global anomaly produces a physical selection-rule modification.
> - For a gauge redundancy the same effect would undermine the relations that remove unphysical states, so the matter representations need to cancel it.

> [!connection] Put projectors and masses back into measurements
> [[QM14 Relativistic Quantum Mechanics and Dirac Spinors]] defines left and right chiral fields. [[NP07 Weak Interactions Mixing and Neutrinos]] uses the charged current and mixing matrices. [[QF14 Radiative and Collider Calculations]] applies the mass-proportional Higgs coupling to partial widths.

## Count longitudinal states and check the high-energy limit

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §§20.1 and 21.1–21.2; Schwartz ch. 28*

> [!derivation] Derivation
> **1.** For a massive vector with $k^\mu=(E,0,0,p)$ in mostly-minus signature, the longitudinal polarisation can be written $\varepsilon_L^\mu=(p,0,0,E)/m$.
>
> **2.** It obeys $k\cdot\varepsilon_L=0$ and $\varepsilon_L^2=-1$. As $E$ grows at fixed mass, individual components become large even though the invariant norm stays fixed.
>
> **3.** Compare $\varepsilon_L^\mu$ with $k^\mu/m$: their differences have entries of size $(E-p)/m=m/(E+p)$.
>
> **4.** This is of order $m/E$ at high energy. A naive contraction by $k^\mu/m$ can overestimate growth if gauge-related diagrams cancel.
>
> **5.** In a gauge-fixed spontaneously broken theory, contracting an on-shell amplitude with the momentum is related by the broken-phase identities to an amplitude with the corresponding would-be Goldstone external line, with a mass factor and convention-dependent phases.
>
> **6.** Combining with the high-energy estimate yields the longitudinal–Goldstone equivalence for properly normalised amplitudes.
>
> **7.** The approximation is useful where all relevant energy scales are large compared with the gauge-boson mass and no suppressed leading term invalidates the comparison.

> [!intuition] The large component tests cancellations, not extra polarisation states
> - A massive spin-one particle has three physical polarisations. The high-energy expression for the longitudinal one has large coordinate components whose contribution is constrained by the gauge theory.
> - Using one diagram in isolation can hide the cancellation that keeps the whole prediction under control.

> [!example] Estimate the polarisation difference · 🔵 Extra beyond
> - For $E=10m$, $p/m=\sqrt{99}\simeq9.95$. The individual large components are near ten, while the components of $\varepsilon_L-k/m$ have magnitudes around $0.05$.
> - This only estimates the polarisation-vector difference. An error bound on the full amplitude also depends on its contractions and the kinematics.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Chiral gauge group"] --> B
  B["Scalar vacuum"] --> C
  C["Massive vectors and massless photon"] --> D["Quantum consistency"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - The Higgs vacuum leaves the electromagnetic generator unbroken. Gauge bosons get mass from the scalar kinetic term.
> - Anomaly cancellation constrains gauge representations at the quantum level.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Given $g'=0$, find $m_Z/m_W$.
2. Does a neutral-current anomaly in a gauged symmetry describe a small tolerated correction?

> [!solution]- Solutions
> 1. They are equal at tree level in this limit.
> 2. A gauge anomaly would obstruct the consistency of the gauge theory. Global anomalies can describe measurable violations of classical global-current conservation.

### Guided problem · Recover electromagnetism after mixing two gauge potentials

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Take $g=0.65$ and $g'=0.36$.
- Use the eigenvectors of the neutral mass matrix to compute the photon and $Z$ coefficients for the upper and lower components of the left quark doublet.
- Then recompute them for a left lepton doublet.

> [!solution]- Worked solution
> 1. The massless photon axis has $\sin\theta_W=g'/\sqrt{g^2+g'^2}$ and $\cos\theta_W=g/\sqrt{g^2+g'^2}$. On a state with charges $(T_3,Y)$, the $A$ coefficient is $g\sin\theta_W T_3+g'\cos\theta_WY=eQ$. The $Z$ coefficient is $\sqrt{g^2+g'^2}(T_3-\sin^2\theta_W Q)$.
> 2. For the quark doublet $Y=1/6$, the photon factors in units of $e$ are $+2/3$ and $-1/3$. The $Z$ factors after extracting $\sqrt{g^2+g'^2}$ are about $+0.343$ and $-0.422$. For $Y=-1/2$, they are $0,-1$ for the photon and $+0.500,-0.265$ for the $Z$.
> 3. The neutral member of the lepton doublet has no photon coupling, while the same state has a neutral weak interaction. The vacuum's lower component is electrically neutral for a similar generator-combination reason, though its field representation is different.
>
> **Final check.** The charge calculation is independent of the numerical mixing angle once $e$ is factored out. The neutral weak factors retain that angle.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. If $Tv=0$ for one generator, does the differentiated symmetry identity force a massless scalar in that direction?
2. Set $g'=0$ but retain $g$ and the Higgs doublet vacuum. Read the neutral mass eigenvectors in this limit.
3. How can a right-handed charged fermion contribute to anomaly sums written entirely in terms of left-handed fields?

> [!derivation]- Reasoning and checks
> 1. It gives
>
> $$
> \begin{aligned}
> M^2(Tv)&=M^2 0\\
> &=0
> \end{aligned},
> $$
>
> which is true for *any* mass matrix. Only a nonzero tangent supplies a zero eigenvector. Count the dimension of the vacuum orbit.
> 2. The neutral matrix is diagonal with entries proportional to $g^2,0$ in the $(W^3,B)$ basis. The $W^3$ is massive and the uncoupled $B$ is free. This checks the mixing algebra without dividing by a vanishing coupling.
> 3. Use its charge-conjugate left-handed field in the conjugate representation. Its Abelian charge changes sign, so a cubic charge contributes $(-Y)^3=-Y^3$. Summing both chiralities with the same sign of charge would miss this convention.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§11.1, 19.2–19.5, 20.1–20.3 and 21.1–21.3.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on the Higgs mechanism and the Standard Model.

