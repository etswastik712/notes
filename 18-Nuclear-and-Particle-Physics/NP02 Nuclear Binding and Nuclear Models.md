---
title: "NP02 Nuclear Binding and Nuclear Models"
subject: nuclear-particle
type: chapter
chapter: 2
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP01 Scales Relativistic Kinematics and Thresholds]]","[[QM07 The Finite Square Well]]","[[QM15 Angular Momentum Addition and Identical Particles]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP02 Nuclear Binding and Nuclear Models

◀ [[NP01 Scales Relativistic Kinematics and Thresholds]] · [[Nuclear and Particle Physics - Course Map]] · [[NP03 Nuclear Decay and Reaction Rates]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Nuclear size, mass defects, separation energies, the liquid-drop and Fermi-gas models, shell closures and collective motion.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - $Z$ counts protons, $N$ neutrons and $A=N+Z$. A positive binding energy is the energy you must return to take a bound ground state apart into free nucleons at rest.
> - Some models predict trends; shell gaps, radii and individual level energies must ultimately be tested against data.

> [!key] After this chapter you can
> - Compute binding and separation energies using consistent masses.
> - Explain which observables distinguish bulk, single-particle and collective descriptions.
> - Connect shell degeneracy to angular momentum and the Pauli principle.

> [!definition] Definition · Binding and separation energy
> Binding energy is the work required to separate a ground-state nucleus into free nucleons. A separation energy compares the masses before and after removing a specified nucleon or pair.

> [!observation] Observation · Approximate saturation
> Measured radii across many nuclei grow roughly as $A^{1/3}$. This motivates a nearly constant bulk density. Shell closures and deformation require additional structure.

## Mass differences measure binding

<span class="scope-extra-book">extra · book</span> *Krane §§3.1–3.4 and chs. 4–5; Martin & Shaw, nuclear models*

- For proton number $Z$, neutron number $N$, and $A=Z+N$, nuclear binding is $B=(Zm_p+Nm_n-M_{\rm nuc})c^2$. With neutral atomic masses use $\big[ZM({}^{1}\mathrm H)+Nm_n-M_{\rm atom}\big]c^2$ at ordinary nuclear precision.
- Electron rest masses cancel. Atomic binding differences can matter for precision spectroscopy and low-$Q$ transitions.
- The last neutron costs $S_n=B(Z,N)-B(Z,N-1)$ to remove. It can be weakly held even when the average $B/A$ is substantial.

> [!intuition] Average price and marginal price are different
> - If the whole nucleus separates into free particles, the energy cost is $B$. If only the last neutron leaves, the other nucleons remain bound.
> - The difference between the two neighbouring nuclei gives the cost of that single change.

> [!example] Why the deuteron is lightly bound · 🔵 Extra beyond
> - Atomic isotope masses $1.007825\,\mathrm u$ for hydrogen and $2.014102\,\mathrm u$ for deuterium, with $m_n=1.008665\,\mathrm u$, give a mass defect $0.002388\,\mathrm u$.
> - At $931.494\,\mathrm{MeV/u}$ this gives $B\simeq2.225\,\mathrm{MeV}$ and $B/A\simeq1.11\,\mathrm{MeV}$. The deuteron has only one neutron, so its neutron separation energy equals its total binding energy.

- The approximate radii $R=r_0A^{1/3}$ with $r_0\simeq1.2\,\mathrm{fm}$ imply nearly constant interior density. For a uniform sphere $R$ is its outer radius, and $r_{\rm rms}=\sqrt{3/5}R$ by radial integration.
- Real charge densities are diffuse. The short-range effective interaction among colour-neutral nucleons and quantum saturation motivate bulk models.
- Low-energy nuclear forces depend on spin and isospin and include tensor and many-body components. The deuteron is predominantly an $S$ wave with a smaller $D$ component indicating tensor coupling.

### Work from atomic masses to a separation energy

**Definition.** $S_n$ is the energy needed to remove a neutron and leave the products infinitely separated, at rest in their centre-of-momentum frame. Write the nuclear binding energy as $B(Z,N)=[Zm_p+Nm_n-M_{\rm nuc}(Z,N)]c^2$ and subtract the two inventories:
$$
\begin{aligned}
S_n &=B(Z,N)-B(Z,N-1)\\
&=\big[Zm_p+Nm_n-M_{\rm nuc}(Z,N)\\
&\qquad{}-Zm_p-(N-1)m_n+M_{\rm nuc}(Z,N-1)\big]c^2\\
&=\big[M_{\rm nuc}(Z,N-1)+m_n-M_{\rm nuc}(Z,N)\big]c^2 .
\end{aligned}
$$
- A positive separation energy means the separated ground-state products have higher rest energy. In neutral atomic masses the electron masses cancel at fixed $Z$, up to small isotope-dependent electronic binding corrections.
- The electron count is the same for the atomic parents, so the electron rest-mass bookkeeping is particularly simple.
- A proton separation energy using atomic masses adds a neutral hydrogen mass instead, so the atom on the product side has the same total electron count as the initial atom.
- Leaving an excited daughter raises the threshold by its excitation energy. A binding energy quoted per particle cannot reveal this feature without differences between neighbouring masses.

> [!example] A marginal binding estimate with rounded inputs · 🔵 Extra beyond
> - Using $M({}^{12}\mathrm C)=12\,\mathrm u$, $M({}^{13}\mathrm C)\simeq13.003355\,\mathrm u$, and $m_n\simeq1.008665\,\mathrm u$, the final minus initial mass for neutron removal from carbon-13 is $0.005310\,\mathrm u$.
> - Multiply by $931.494\,\mathrm{MeV/u}$ to get $S_n\simeq4.946\,\mathrm{MeV}$. An excited carbon-12 daughter would require more.
> - In capture by ground-state carbon-12 the same mass difference appears as released energy, less any recoil.

### Infer saturation from a radius model

> [!model] Uniform sphere with a sharp radius
> Let $A$ count nucleons, $\rho_0$ be their constant number density, and $R=r_0 A^{1/3}$. A thin spherical shell has volume $4\pi r^2dr$. Normalising the distribution shows how its radius can grow while its density stays fixed:
> $$
> A=\int_0^R4\pi r^2\rho_0\,dr=\frac{4\pi\rho_0 R^3}{3}
> \quad\Longrightarrow\quad
> \rho_0=\frac{3A}{4\pi r_0^3 A}=\frac{3}{4\pi r_0^3}.
> $$
> At $r_0=1.2\,\mathrm{fm}$ this gives about $0.138$ nucleons per $\mathrm{fm}^3$.

> [!derivation]+ Convert the edge radius to an rms radius
> **1. Weight a shell by its probability.** A randomly chosen nucleon lies in the shell with probability $dP=4\pi r^2\rho_0\,dr/A$. Thus weighting by the *squared* distance introduces a second factor of $r^2$.
> $$
> \begin{aligned}
> \langle r^2\rangle&=\int_0^R r^2\,dP
> =\frac{4\pi\rho_0\int_0^R r^4dr}{4\pi\rho_0\int_0^R r^2dr}\\
> &=\frac{[r^5/5]_0^R}{[r^3/3]_0^R}
> =\frac{R^5}{5}\frac3{R^3}=\tfrac35 R^2 .
> \end{aligned}
> $$
> **2. Interpret the measurement.** $r_{\rm rms}=\sqrt{3/5}\,R<R$, as required for a nontrivial distribution supported inside the sphere. Electrons probe the charge distribution. Its rms radius converts to a sharp radius by this factor only within the uniform model. Real nuclei can have diffuse edges or deformation, and hadronic measurements help constrain the neutron distribution.

> [!intuition] A diffuse edge changes one radius more than another
> A little charge far from the centre matters strongly to an average weighted by $r^2$. Two distributions can enclose nearly the same charge inside one nominal radius while having different rms radii.

## Liquid-drop and Fermi-gas estimates

<span class="scope-extra-book">extra · book</span> *Krane §§3.1–3.4 and chs. 4–5; Martin & Shaw, nuclear models*

The [[Semi-Empirical Mass Formula]] organises binding by scaling:
$$
B=a_v A-a_s A^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}
-a_a\frac{(N-Z)^2}{A}+\delta .
$$
- The volume term counts short-range binding neighbours, and the surface term corrects missing neighbours. Coulomb costs rise approximately as charge squared over radius.
- With separate Fermi seas for protons and neutrons, pushing the two densities apart raises the total kinetic energy, since the Fermi kinetic energy density scales as $n^{5/3}$.
- Expanding around $N=Z$ yields a quadratic asymmetry contribution. Interactions also affect its coefficient. Pairing increases binding for even–even nuclei, decreases it for odd–odd nuclei, and a simple fit sets $\delta=0$ for odd $A$.

- At fixed $A$, ignore pairing and replace $Z(Z-1)$ with $Z^2$. Maximising $B$ gives $Z_\star=A/[2+a_c A^{2/3}/(2a_a)]$.
- Repulsion shifts the valley toward neutron-rich heavy nuclei. For a precise beta-stability line include the proton–neutron mass difference and pairing, and compare actual adjacent masses.

> [!example] A valley estimate · 🔵 Extra beyond
> - For $A=120$, $a_c=0.71\,\mathrm{MeV}$ and $a_a=23\,\mathrm{MeV}$, the formula gives $Z_\star\simeq50.5$. The decimal locates a smooth optimum.
> - Allowed nuclei have integer $Z$ and their measured masses reveal structure at the scale where the fit is smoothed over.

![[fig_np02_binding.png|680]]
*The semi-empirical terms produce a broad maximum in binding per nucleon. The curves evaluate a model, with shell and pairing corrections omitted here.*

### Why does nuclear binding approximately saturate while electric repulsion does not?

<span class="scope-extra-book">extra · book</span> *Long-distance nuclear force and the liquid-drop approximation*

- The empirical radius law gave a roughly constant interior density. That observation alone does not say why the binding per nucleon stays roughly constant.
- If every pair interacted equally, there would be $A(A-1)/2$ pairs. To get an energy proportional to $A$ instead, each particle deep inside must have only a finite effective number of binding neighbours.
- A short-range interaction in a nearly uniform medium does exactly this: within distance $\ell$ there are roughly $4\pi\rho_0\ell^3/3$ neighbours, independent of the total size once $R\gg\ell$.
- A layer of thickness $\ell$ at the surface misses some of these neighbours. Its population scales as $4\pi R^2\ell\,\rho_0\propto A^{2/3}$.
- These counts explain the powers and the opposite signs of the bulk and surface terms. They do not determine the empirical coefficients.

Where could a finite length come from in a field description? In natural units consider the static response of a free scalar to a point source, $(-\nabla^2+m^2)G=\delta^3(\mathbf r)$.

Away from the source spherical symmetry gives $\nabla^2 G=(rG)''/r$. Thus $rG$ solves $u''=m^2u$. Keep the decaying exponential at infinity for $m>0$.

The coefficient follows by integrating over a tiny sphere: the volume integral of $m^2G$ tends to zero, leaving $-4\pi r^2G'\to1$. Consequently
$$
G(r)=\frac{e^{-mr}}{4\pi r}.
$$
- Its $m\to0$ limit is the long-range Coulomb kernel. A nonzero exchange mass gives a length $\ell=\hbar c/(mc^2)$.
- With a pion mass-energy around $140$ MeV this length is about $1.4$ fm. The scalar example derives the range. The pion carries spin-parity $0^-$ and isospin, with momentum-dependent nucleon couplings.
- Its actual exchange produces spin, isospin and tensor dependence beyond this radial example.
- A pion range by itself cannot predict saturation density, which also involves the balance of attraction, short-distance repulsion, fermion motion and many-body effects.

> [!intuition] Two uses of the word strong
> - Colour binds quarks into colour-singlet nucleons. At nuclear distances a proton and neutron are already composite singlets.
> - The lightest allowed exchanged hadrons can propagate farthest between them because their mass gives the slowest exponential decay.
> - This relates the pion in [[QF11 QCD and Colour Dynamics]] to the range inferred here without treating two nuclei as externally visible colour charges.

### Show where two bulk powers come from

> [!derivation] Derivation
> **1.** For a sphere of radius $R$, charge $Z e$ and constant charge density, assemble thin shells.
>
> **2.** At intermediate radius $r$, the enclosed charge is $Q(r)=Ze(r/R)^3$ and the differential charge is $dQ=3Ze\,r^2\,dr/R^3$. Bringing the next shell to $r$ contributes $Q(r)dQ/(4\pi\epsilon_0 r)$.
>
> **3.** Integrate $r^4$ to obtain
>
> $$
> U_C=3(Ze)^2/(20\pi\epsilon_0 R).
> $$
>
> Dividing by charge pairs suggests using $Z(Z-1)$ in a fit to exclude self-energy.
>
> **4.** Inserting $R\propto A^{1/3}$ gives the Coulomb scaling.
>
> **5.** The surface term scales with $4\pi R^2$, so per nucleon its correction decreases as $A^{-1/3}$.

> [!derivation] Derivation · Expand the Fermi-gas asymmetry explicitly
> **1.** At fixed density set $N=(A/2)(1+\delta_a)$ and $Z=(A/2)(1-\delta_a)$.
>
> **2.** For either species the zero-temperature particle density fixes $k_F^3\propto n$, and mean kinetic energy per particle scales as $k_F^2$.
>
> **3.** Thus the summed kinetic term contains $(1+\delta_a)^{5/3}+(1-\delta_a)^{5/3}=2+(10/9)\delta_a^2+O(\delta_a^4)$.
>
> **4.** Multiplying by $A$ gives a leading penalty proportional to $(N-Z)^2/A$.
>
> **5.** It costs energy to make one species climb higher into its own Fermi sea.
>
> **6.** The fitted symmetry energy also contains interaction effects.

> [!example] Why a smooth optimum can hide pairing · 🔵 Extra beyond
> - At $A=120$ compare trial isobars $Z=50$ and $Z=51$ using only $a_cZ^2/A^{1/3}+a_a(A-2Z)^2/A$.
> - Their difference is $\Delta E=a_c(51^2-50^2)/120^{1/3}+a_a(18^2-20^2)/120\simeq-0.03\,\mathrm{MeV}$ with the adopted coefficients, nearly flat at the optimum.
> - The real mass comparison needs pairing and mass differences. An even–even nucleus receives extra pairing binding, while the neighbouring odd–odd one can lose it.

### Calculate the Coulomb coefficient and use mass differences to test the model

<span class="scope-extra-book">extra · book</span> *Uniformly charged drop and neighbouring ground-state masses*

> [!model] Model · Electrostatic energy of a uniform nuclear drop
> Represent the nuclear charge as a uniform sphere and the nuclear size by the empirical radius law. This model predicts the Coulomb scaling term and leaves shell structure to be tested with mass differences.

> [!derivation]+ Derivation · Electrostatic energy of a uniform nuclear drop
>
> **1. Assemble the sphere in successive charged shells.**
>
> The Coulomb term in the binding formula is negative because separating like charges releases their repulsion energy. To find its size, assemble a uniform sphere shell by shell. At radius $r$ we have already assembled $Q(r)=Ze(r/R)^3$. Bringing in a thin shell $dQ=3Ze\,r^2dr/R^3$ from infinity costs potential times charge,
> $$
> dU=\frac{1}{4\pi\epsilon_0}\frac{Q(r)dQ}{r},\qquad
> U=\frac{(Ze)^2}{4\pi\epsilon_0}\frac{3}{R^6}\int_0^R r^4dr
> =\frac35\frac{(Ze)^2}{4\pi\epsilon_0R}.
> $$
>
> **2. Translate electrostatic energy into a binding coefficient.**
>
> - Every new shell interacts with the charge already present, so pairs were counted once. Put $R=r_0 A^{1/3}$. Since the proton is already assigned its measured rest mass, the nuclear binding model counts interactions among *different* protons.
> - Replacing $Z^2$ by $Z(Z-1)$ approximates that removal of self pairs. With $e^2/(4\pi\epsilon_0)\simeq1.44\,\mathrm{MeV\,fm}$ and $r_0=1.2$ fm, this elementary estimate gives $a_c=0.72$ MeV.
> - The constant can be compared with a mass fit. A diffuse surface and charge correlations change its value.
>
> **3. Form an observable that cancels smooth trends.**
>
> How do mass measurements expose where a smooth drop misses shell structure? At fixed proton number define $S_{2n}(N)=B(N)-B(N-2)$. Then
> $$
> S_{2n}(N)-S_{2n}(N+2)=2B(N)-B(N-2)-B(N+2).
> $$
>
> **4. Interpret a local change in the observable.**
>
> - A term linear in $N$, such as the bulk volume binding at fixed $Z$, cancels identically. A smoothly curved binding energy leaves a slowly varying residual.
> - Filling a new, more weakly bound orbital can give a sharp positive spike at the last filled shell. Using two-neutron differences compares even nuclei to even nuclei and reduces odd–even staggering.

> [!example] Which part of the table carried the evidence? · 🔵 Extra beyond
> - Take illustrative successive even-$N$ bindings $100,116,126$ MeV. The last pair before the central nucleus costs $16$ MeV to remove and the first pair beyond it costs $10$ MeV.
> - The gap indicator is $6$ MeV. Add $3$ MeV per neutron to the fitted smooth contribution and both separation energies increase by $6$ MeV.
> - Their *difference* stays put. Deformation can also change rapidly, so a spin assignment or excitation spectrum gives an independent check.

Determining the underlying nuclear interaction uniquely from these masses is outside the model. Several different many-body Hamiltonians can reproduce the same finite set of energy differences.

## Shells, spin–orbit splitting and collective evidence

<span class="scope-extra-book">extra · book</span> *Krane §§3.1–3.4 and chs. 4–5; Martin & Shaw, nuclear models*

In a mean field, each proton or neutron occupies a state labelled by orbital angular momentum $\ell$ and total $j=\ell\pm\frac12$. There are $2j+1$ values of $m_j$ for one type of nucleon. A strong nuclear spin–orbit term changes the shell order. Since
$$
\frac{\mathbf L\cdot\mathbf S}{\hbar^2}
=\frac{j(j+1)-\ell(\ell+1)-3/4}{2},
$$
- its eigenvalues are $\ell/2$ and $-(\ell+1)/2$. An effective coefficient with the nuclear sign lowers the aligned $j=\ell+1/2$ partner.
- Filling shells accounts for magic numbers $2,8,20,28,50,82,126$ in their familiar stability regions. This is an approximate pattern that can change far from stability.
- Closed shells tend to be unusually stable and harder to excite. In an odd-$A$ nucleus near a closure, one unpaired nucleon often predicts the ground-state $J^\pi$.
- Three magnetic substates of an orbital $\ell=1$ become six once spin is included, split into $j=3/2$ (four) and $j=1/2$ (two).

> [!intuition] Read a spectrum before you choose a model
> - A smooth curve across many nuclides tests a bulk expression. An abrupt change across one neutron number tests shell occupancy.
> - A sequence of low-lying levels with nearly fixed spacing in $J(J+1)$ often tests collective rotation of a deformed shape.

- A rotational band of a simple even–even deformed rotor has $E_J-E_0=\hbar^2J(J+1)/(2\mathcal I)$ for $J=0,2,4,\ldots$.
- Therefore $E_{4^+}/E_{2^+}=10/3$ when energies are measured from the ground state. A simple quadrupole vibrator instead gives roughly twice the first phonon energy for the two-phonon multiplet.
- Electromagnetic moments and transition strengths provide further tests of deformation and model limitations.

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Nuclear size and form factor
> Adjust a spherical charge radius and watch its diffraction pattern move through momentum space.
>
> ![[np_form_factor.png|720]]
>
> **Try:** Start with an rms radius of 3 fm. At q = 0.10 fm⁻¹, compare the exact uniform-sphere result with the low-momentum estimate |F|² ≈ 0.970.
>
> [▶ Open the tool in your browser](../Assets/interactive/np_form_factor.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/np_form_factor.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Solve a shell assignment instead of memorising it

> [!derivation] Derivation
> **1.** In a $d$ orbital, $\ell=2$, so $\mathbf L\cdot\mathbf S/\hbar^2$ gives $+1$ for $j=5/2$ and $-3/2$ for $j=3/2$.
>
> **2.** If the effective spin–orbit Hamiltonian contributes $-A_{\rm so}\mathbf L\cdot\mathbf S/\hbar^2$ with $A_{\rm so}>0$, the $5/2$ level is lower by $2.5A_{\rm so}$.
>
> **3.** It fits six identical nucleons while the upper level fits four.
>
> - Parity of a single orbital is $(-1)^\ell$, so both are positive-parity levels despite the different $j$.
> - Two identical valence nucleons can couple to several total $J$ values subject to exchange symmetry, and a paired ground state often selects zero.

> [!pitfall] “Odd nucleon gives the spin” is a model estimate
> - It works most directly near a closed even core with limited mixing. Residual interactions, deformation and configuration mixing can change the ground state.
> - Compare measured spectra, transition strengths and separation energies to decide which model assumptions are adequate.

> [!connection] Cross-check using two different kinds of evidence
> [[QM15 Angular Momentum Addition and Identical Particles]] explains the allowed occupancy and addition of the individual $j$ values. [[NP04 Scattering Form Factors and Detectors]] extracts a radius from elastic scattering. [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]] uses level widths and multipole strengths to test the shell or collective interpretation.

> [!example]- Compare two low-lying spectra
> - Suppose both nuclei have a first $2^+$ at $0.12$ MeV. The first has a $4^+$ at $0.40$ MeV, close to the rotor value $(10/3)(0.12)$.
> - The second has a $4^+$ near $0.24$ MeV, compatible with a two-phonon energy. Energies alone do not establish either model.
> - Look for the other predicted members, characteristic electromagnetic transition strengths, and evidence for a deformed mean charge distribution before deciding.

### Infer a rotational moment of inertia from multiple levels

<span class="scope-extra-beyond">extra · beyond</span> *Original nuclear spectroscopy problem with constructed energies*

> [!model] Rigid even–even rotor
> - For an axial rotational band with $J=0,2,4,\ldots$, take the ground-state excitation energy as zero and $E_J=A\,J(J+1)$, $A=\hbar^2/(2\mathcal I)$.
> - This is a structural hypothesis with one fitted parameter. The three energies below are illustrative.

> [!example]+ Fit the band, then test the model
> **1. Transform the independent variable.** Suppose the $2^+,4^+,6^+$ excitation energies are $90,300,615$ keV, each with an independent $3$ keV standard error.
>
> - Their $x=J(J+1)$ values are $6,20,42$. The first two give $E/x=15$ keV. That alone cannot establish that the third level belongs to a rigid band.
>
> **2. Derive the fitted slope.** With equal errors minimise $\chi^2=\sum_i(E_i-Ax_i)^2/\sigma^2$.
>
> - Setting its derivative to zero gives $\hat A=\sum x_iE_i/\sum x_i^2=(540+6000+25830)/(36+400+1764)=14.714$ keV.
> - Curvature gives $\sigma_A=\sigma/\sqrt{\sum x_i^2}=0.064$ keV if the noise assumptions and model hold. The inferred inertia is $\mathcal I/\hbar^2=1/(2\hat A)=0.0340$ keV$^{-1}$.
>
> **3. Examine the residuals.** The predicted energies are $88.28,294.27,617.97$ keV.
>
> - The residuals in units of the stated errors are approximately $+0.57,+1.91,-0.99$. Their squares sum to about $4.96$ for two residual degrees of freedom.
> - A small formal error on a fitted parameter leaves open whether the model describes every level.
>
> **4. Ask what observation would distinguish interpretations.** A changing effective inertia, configuration mixing, or a misassigned level can all change the pattern.
>
> - Independent spins, transition branches and reduced electric quadrupole strengths test the band assignment. Energies alone do not uniquely reconstruct a nuclear wavefunction.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Masses and radii"] --> B["Bulk binding"]
  A --> C["Separation-energy gaps"]
  C --> D["Shell closures"]
  E["Spectra and transitions"] --> F["Collective motion"]
  B --> G["Reaction energetics"]
  D --> G
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Binding is a mass defect and separation energies are neighbouring differences. Liquid-drop terms track size, charge and asymmetry.
> - Shell occupancies explain local gaps and spins. Collective motion leaves its own signature in rotational and vibrational spectra.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. $B(Z,N)=125\,\mathrm{MeV}$ and $B(Z,N-1)=118\,\mathrm{MeV}$. Find $S_n$.
2. An odd nucleon occupies a $d_{5/2}$ level outside a spin-zero positive-parity core. Predict $J^\pi$.
3. An ideal even–even rotor has $E_{2^+}=0.10\,\mathrm{MeV}$. Predict $E_{4^+}$.

> [!solution]- Solutions
> 1. $7\,\mathrm{MeV}$.
> 2. $5/2^+$ because $\ell=2$ and the core contributes $0^+$.
> 3. $(10/3)0.10=0.333\,\mathrm{MeV}$.

### Guided problem · Use isotope differences to diagnose a structural change

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- An illustrative isotope sequence with $Z$ fixed has neutron separation energies $S_n=8.2$, $7.4$, $3.4$ and $2.8$ MeV at $N=48,49,50,51$.
- Explain what extra information you would need to assign a shell closure. Then construct $S_{2n}$ from these data and choose one simple comparison that exposes a change.

> [!solution]- Worked solution
> 1. By definition $S_{2n}(Z,N)=B(Z,N)-B(Z,N-2)=S_n(Z,N)+S_n(Z,N-1)$. For $N=49,50,51$ the sums are $15.6$, $10.8$ and $6.2$ MeV. Pairing often makes neighbouring odd and even $S_n$ values zigzag, so plotting $S_{2n}$ for even $N$ helps smooth much of that alternation.
> 2. These data already show a drop around the range, but they do not give a secure shell assignment. An even-$N$ shell-gap indicator compares $S_{2n}(N)$ with $S_{2n}(N+2)$. To test specifically for a gap just after $N=50$, obtain the $N=52$ separation energy as well. Compare with neighbouring proton numbers to see whether the pattern tracks neutron structure.
> 3. Use spectroscopy as a second test: unusually high energy of the first $2^+$ or weak quadrupole collectivity near the candidate closure would be consistent with a robust shell. Shape transitions or changes in deformation can also affect separation differences. Distinguish a model-grounded interpretation from a closure inferred from one irregular point.
>
> **Final check.** The two-neutron sum removes one intermediate binding energy exactly. It should always reproduce the same result as the difference of the two tabulated endpoint binding energies.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. If the same short-range interaction acted in a two-dimensional constant-density drop, how would its boundary correction scale with particle number?
2. Why does a two-neutron separation energy from neutral atomic masses avoid subtracting two electron rest masses?
3. For a short-range kernel $e^{-r/\ell}/r$, compare its value at $2\ell$ with that at $\ell$.

> [!derivation]- Reasoning and checks
> 1. The area scales as $R^2\propto A$. The number within a fixed interaction length of the boundary scales as the circumference $R\propto A^{1/2}$. This contrasts with $A^{2/3}$ for the surface of a three-dimensional drop.
> 2. Neighbouring isotopes have the same proton number and electron count. In $M_{\rm atom}(Z,N-2)+2m_n-M_{\rm atom}(Z,N)$ the electron rest masses cancel. Small isotope-dependent electronic binding corrections are a separate precision issue.
> 3. The ratio is $(e^{-2}/2\ell)/(e^{-1}/\ell)=1/(2e)\simeq0.184$. Pure $1/r$ would give $1/2$. The extra exponential is why nearby nucleons dominate the simple range argument.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]], chs. 3–5, nuclear properties, the two-nucleon interaction and structure models.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]], nuclear properties and nuclear models.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=26|Avtar, Addition of angular momenta (group.clebsch-gordan), PDF p. 26]].

