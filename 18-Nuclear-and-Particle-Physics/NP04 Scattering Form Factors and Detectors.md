---
title: "NP04 Scattering Form Factors and Detectors"
subject: nuclear-particle
type: chapter
chapter: 4
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP01 Scales Relativistic Kinematics and Thresholds]]","[[CM05 Scattering]]","[[Fourier Transform]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP04 Scattering Form Factors and Detectors

◀ [[NP03 Nuclear Decay and Reaction Rates]] · [[Nuclear and Particle Physics - Course Map]] · [[NP05 Hadrons Quarks and Discrete Symmetries]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Differential cross sections, Rutherford scattering, form factors, particle detection and Poisson counting.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Start with a beam of known particles per area per time, one target and a small detector at a known angle. A cross section assigns an effective area to the events seen in that angular bin.
> - Later, luminosity counts the exposure and efficiency describes the fraction a real apparatus accepts.

> [!key] After this chapter you can
> - Relate an observed count to a cross section.
> - Use the low-momentum form factor to infer a characteristic radius.

> [!definition] Definition · Differential cross section
> Divide the event rate into a solid-angle bin by incident flux per target and by the bin's solid angle. The result is an effective area per unit solid angle.

> [!model] Model · Rutherford limit
> Take two nonrelativistic point charges with a repulsive Coulomb interaction and an effectively single collision. A finite target or a detector with limited acceptance changes the measured distribution.

## Predict the rate for an ideal scatterer

<span class="scope-extra-book">extra · book</span> *Krane chs. 3, 7, 11; Griffiths ch. 6 and §8.2*

Differential cross section $d\sigma/d\Omega$ divides the outgoing event rate per solid angle by incoming flux (per target). Rutherford's potential has magnitude $Z_1Z_2e^2/(4\pi\epsilon_0r)$.

With repulsive point charges and nonrelativistic centre-of-momentum kinetic energy $E$, the hyperbolic orbit gives $b=K\cot(\theta/2)/(2E)$, $K=Z_1Z_2e^2/(4\pi\epsilon_0)$.

Cylindrical symmetry gives $d\sigma/d\Omega=b|\mathrm db/\mathrm d\theta|/\sin\theta$, so
$$
\frac{d\sigma}{d\Omega}=\left(\frac{K}{4E}\right)^2\csc^4(\theta/2).
$$
Relativistic electron scattering requires spin and recoil corrections. For finite targets, resolving their size changes the measured angular pattern further.

### Check the map from a beam spot to a differential rate

> [!derivation]+ Convert an incoming annulus into an outgoing solid angle
> **1.** For an incident beam with uniform flux density, particles with impact parameter between $b$ and $b+db$ fill an annulus of area $2\pi b\,db$.
>
> **2.** When each trajectory scatters to a unique angle, these particles emerge into solid angle $2\pi\sin\theta\,d\theta$.
>
> **3.** The differential area divided by that solid angle gives $b|db/d\theta|/\sin\theta$. Insert the Coulomb deflection function; $db/d\theta=-(K/4E)\csc^2(\theta/2)$ and $\sin\theta=2\sin(\theta/2)\cos(\theta/2)$.
>
> Set $u=\theta/2$, $b=(K/2E)\cot u$ and use the magnitude of $db/d\theta$. A wider incoming annulus scatters into a larger solid angle. Their ratio is
> $$
> \begin{aligned}
> \frac{d\sigma}{d\Omega}
> &=\frac{2\pi b\,|db|}{2\pi\sin\theta\,d\theta}
> =\frac{(K/2E)\cot u}{2\sin u\cos u}\frac{K}{4E}\csc^2 u\\
> &=\frac{K^2}{16E^2}\frac{\cos u}{\sin u}\frac{1}{\sin u\cos u}\frac1{\sin^2 u}
> =\left(\frac K{4E}\right)^2\csc^4(\theta/2).
> \end{aligned}
> $$
> The absolute value matters because the deflection decreases as $b$ increases.

> [!example] Angular sensitivity before adding finite size · 🔵 Extra beyond
> - Compare equal narrow solid-angle bins about $30^\circ$ and $90^\circ$. In the same ideal Rutherford measurement the ratio is $[\sin 45^\circ/\sin15^\circ]^4\simeq55.7$.
> - Near a forward angle, small acceptance or screening changes have a disproportionate effect on the count.

> [!pitfall] Solid angle is an area on a unit sphere
> Equal intervals of polar angle generally do not have equal solid angle. An angular histogram in $\theta$ has a different Jacobian from one in $\cos\theta$, and neither should be compared directly with $d\sigma/d\Omega$ without stating the bin geometry.

### Derive the impact parameter that produces a given scattering angle

<span class="scope-extra-book">extra · book</span> *Classical two-body scattering by a repulsive $K/r$ potential*

> [!proposition] Proposition · Rutherford's angular law
> For nonrelativistic elastic scattering by a repulsive point Coulomb potential, the cross section per solid angle is proportional to the inverse fourth power of the half-angle sine.

> [!intuition] Which assumption fails first?
> - Far from a real neutral atom its electrons screen the nuclear charge, so extending the unscreened law to arbitrarily small angles overcounts gently deflected particles.
> - Close enough to probe a charge distribution, the point-field assumption fails instead. That latter departure contains information on size.

> [!derivation]+ Derivation · Rutherford's angular law
>
> **1. Express the orbit in a radial inverse coordinate.**
>
> Imagine sending particles past a centre along parallel tracks. A detector measures their final directions, and the beam supplies a uniform number per area.
>
> The missing link is the orbit sending an incoming track at distance $b$ from the centre into direction $\theta$.
>
> Work in the relative coordinate with reduced mass $\mu$, incoming speed $v$, energy $E=\mu v^2/2$ and angular momentum $L=\mu vb$. For $u=1/r$ angular momentum conservation gives $\dot r=-(L/\mu)\,du/d\phi$.
>
> Inserting this into $\mu(\ddot r-r\dot\phi^2)=K/r^2$ gives
> $$
> u''+u=-\frac{\mu K}{L^2},\qquad
> u=\frac{\mu K}{L^2}(e\cos\phi-1).
> $$
>
> **2. Fix the orbit using energy and angular momentum.**
>
> - Primes denote differentiation with respect to polar angle, chosen to vanish at closest approach. There $\dot r=0$.
> - Substitute $u(0)$ in $E=L^2u(0)^2/(2\mu)+Ku(0)$ to obtain
>
>   $$
>   \begin{aligned}
>   e^2&=1+2EL^2/(\mu K^2)\\
>   &=1+(2Eb/K)^2
>   \end{aligned}.
>   $$
> - Far away $u=0$, hence $\cos\phi_\infty=1/e$.
>
> **3. Relate the two asymptotes to the deflection.**
>
> - The incoming velocity points *inward* along the first asymptote and the outgoing velocity points outward along the second.
> - Their deflection is $\theta=\pi-2\phi_\infty$. Consequently
>
>   $$
>   \begin{aligned}
>   \cot(\theta/2)&=\sqrt{e^2-1}\\
>   &=2Eb/K
>   \end{aligned}.
>   $$
>
> **4. Convert beam area into solid angle.**
>
> - The annulus $2\pi b\,|db|$ maps into the ring $2\pi\sin\theta\,|d\theta|$. Divide the two and insert $b=(K/2E)\cot(\theta/2)$.
> - Its derivative is $-(K/4E)\csc^2(\theta/2)$. Using $\sin\theta=2\sin(\theta/2)\cos(\theta/2)$ yields $d\sigma/d\Omega=(K/4E)^2\csc^4(\theta/2)$.
> - A head-on orbit has $b=0$ and reverses. Very large $b$ gives tiny deflection, explaining why the small-angle rate is so large.

> [!derivation] Derivation
> **1.** Spin-dependent electron scattering and the nuclear magnetic current require quantum amplitudes. Their full relativistic tensor calculation is outside the classical orbit proof.
>
> **2.** The electric and magnetic measurements later in this chapter retain that distinction.

## Measure a nuclear radius with a Fourier transform

<span class="scope-extra-book">extra · book</span> *Krane chs. 3, 7, 11; Griffiths ch. 6 and §8.2*

- In the single-scattering Born approximation, the amplitude for a normalised charge density factors into a pointlike amplitude and $F(\mathbf q)=\int d^3r\,\rho(\mathbf r)e^{i\mathbf q\cdot\mathbf r}$ in natural units.
- A central density gives $F(q)=4\pi\int dr\,r^2\rho(r)\sin(qr)/(qr)$. Expanding the sine yields $F(q)=1-q^2\langle r^2\rangle/6+\cdots$.
- The measured spatial size appears as a slope at small momentum transfer. A uniform sphere of radius $R$ gives $F(q)=3[\sin(qR)-qR\cos(qR)]/(qR)^3$.
- This is an illustrative static model. A proton at relativistic momentum transfer needs multiple form factors and inelastic channels beyond that model.

> [!intuition] Different parts of the charge distribution scatter with different phases
> - A very long wavelength adds all contributions in phase and sees the total charge. At shorter wavelength contributions at separated locations cancel in some directions.
> - The minima reveal the spatial scale.

> [!example] Low-momentum size · 🔵 Extra beyond
> For $r_{\rm rms}=3\,\mathrm{fm}$ and $q=0.10\,\mathrm{fm^{-1}}$, the leading estimate is $F=0.985$ and the cross-section ratio is approximately $|F|^2=0.970$. Recoil and model corrections are separate.

### Use symmetry before integrating the charge density

> [!derivation] Derivation
> **1.** Place $\mathbf q$ on the polar axis. The angular integral $\int_{-1}^{1}e^{iqr\mu}d\mu=2\sin(qr)/(qr)$ is where the sinc factor comes from.
>
> **2.** For a uniform sphere $\rho_0=3/(4\pi R^3)$, the radial integral becomes $(3/R^3q)\int_0^R r\sin(qr)dr$.
>
> **3.** Integration by parts gives $-\!R\cos(qR)/q+\sin(qR)/q^2$. This establishes the full form factor.
>
> **4.** Expand it using $\sin x=x-x^3/6+\cdots$ and $x\cos x=x-x^3/2+\cdots$. The numerator starts with $x^3/3$, recovering $F(0)=1$, and its next term is $-x^5/30$.
>
> **5.** Then $F=1-(qR)^2/10+\ldots$, consistent with $r_{\rm rms}^2=3R^2/5$.

> [!derivation] Derivation · Put a measured diffraction minimum back into length units
> **1.** The first nontrivial zero solves $\tan(qR)=qR$ at $qR\simeq4.4934$. Under the uniform-sphere model, a first minimum at $q=1.20\,\mathrm{fm}^{-1}$ means $R\simeq3.74$ fm and $r_{\rm rms}\simeq2.90$ fm.
>
> **2.** The inference is a model comparison. A diffuse interface changes the zeros and slopes.

> [!intuition] A minimum is a cancellation
> - Different regions of the target contribute with different phases. A small amplitude near that angle does not imply that little charge is present.
> - It implies that the phase-weighted contributions approximately cancel.

## Reconstruct a real measurement

<span class="scope-extra-book">extra · book</span> *Krane chs. 3, 7, 11; Griffiths ch. 6 and §8.2*

- Tracking in a magnetic field measures curvature, so $p_T[\mathrm{GeV}]\simeq0.300|q/e|B[\mathrm T]r[\mathrm m]$ for uniform perpendicular field.
- A calorimeter samples deposited energy. Scintillation converts deposited energy to light; semiconductors collect electron–hole pairs.
- Time-of-flight, energy loss and shower shape help identify particles. A detector uses calibration and acceptance corrections to map those signals to physics observables.

- With integrated luminosity $L_{\rm int}$, efficiency $\varepsilon$, background estimate $B$ and event count $N$, a simple estimate is $\sigma=(N-B)/(L_{\rm int}\varepsilon)$ for the stated fiducial selection.
- A Poisson count has standard deviation $\sqrt{\mu}$ for expected count $\mu$. Treat background, efficiency and luminosity uncertainties separately when constructing an inference.

> [!example] A narrow bin · 🔵 Extra beyond
> - For $N=100$, known $B=20$, $\varepsilon=0.8$ and $L_{\rm int}=10\,\mathrm{pb^{-1}}$, the estimate is $10\,\mathrm{pb}$.
> - Its approximate counting-only standard error is $\sqrt{100}/8=1.25\,\mathrm{pb}$. A less well known background adds uncertainty.


![[fig_np04_form.png|650]]
*A uniform sphere's form factor has diffraction zeros. A point source gives a constant unit form factor.*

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

### Join independent checks of detector response

- In a uniform magnetic field, curvature measures charge times field divided by transverse momentum because the transverse Lorentz force bends the momentum direction.
- The sign of curvature gives the sign of charge when the field and flight direction are known. A calorimeter instead sees how a particle transfers energy to matter.
- A charged curved track with electromagnetic energy deposition is a different signature from a neutral shower with no charged track upstream.
- A detector can compare redundant measurements to estimate efficiency, calibrate a scale or diagnose backgrounds.
- Unfolding a steep distribution also needs a model of event migration between measured and true bins.

> [!connection] Experimental layers carried forward
> [[NP06 QCD Phenomenology and Partons]] interprets patterns at large momentum transfer, where more final states can contribute than an elastic form factor alone describes. [[NP08 The Standard Model in Measurements]] carries the same acceptance and counting issues to resonance channels.

## Separate charge and magnetisation for a spin-half target

<span class="scope-extra-book">extra · book</span> *Griffiths §8.2; Martin & Shaw on elastic lepton scattering*

> [!derivation] Derivation
> **1.** For an on-shell spin-half target, current conservation, Lorentz covariance and parity permit a Dirac form factor $F_1(Q^2)$ and a Pauli form factor $F_2(Q^2)$ of the same two tensor structures used in [[QF14 Radiative and Collider Calculations]].
>
> **2.** For spacelike $Q^2$, use $\tau=Q^2/(4M^2)$, $G_E=F_1-\tau F_2$ and $G_M=F_1+F_2$. In the one-photon-exchange, negligible lepton mass approximation, define $\varepsilon=[1+2(1+\tau)\tan^2(\theta/2)]^{-1}$.
>
> **3.** With a conventional kinematic normalisation, the reduced unpolarised cross section is $\sigma_R=\varepsilon G_E^2+\tau G_M^2$.
>
> **4.** At fixed $Q^2$, varying beam energy and angle changes $\varepsilon$.
>
> **5.** The line slope measures $G_E^2$ and the intercept measures $\tau G_M^2$. A single bin cannot determine both terms independently.

> [!example] Fit a reduced two-point example · 🔵 Extra beyond
> - An idealised fixed-$Q^2$ scan gives $\sigma_R=0.50$ at $\varepsilon=0.25$ and $0.70$ at $\varepsilon=0.75$. Its slope is $0.40$ and intercept $0.40$.
> - If $\tau=0.20$, then $G_E^2=0.40$ and $G_M^2=2.0$. Squared form factors do not settle the individual signs by themselves.
> - Precision analyses account for radiative effects and the validity of the one-photon approximation.

> [!intuition] Vary how the probe weights two contributions
> - Holding $Q^2$ fixed makes the form factors constant in the scan. Changing the kinematic coefficient weights electric and magnetic components differently.
> - This is the same logic as finding a line’s slope and intercept from repeated observations, rather than assigning one measurement to one source.

### How to turn an axial slope into a radius with stated assumptions

<span class="scope-extra-beyond">extra · beyond</span> *Worked inference from illustrative form-factor values*

- Electron scattering probes the electromagnetic current. The weak charged current has an additional axial part.
- For an on-shell nucleon its axial matrix element contains $\bar u'\gamma^\mu\gamma^5 u\,G_A(Q^2)$ and a separate induced-pseudoscalar structure proportional to $q^\mu\gamma^5$.
- The spinor factors carry the symmetry and kinematics. The scalar function $G_A$ contains information about the target.
- Use $Q^2=-q^2>0$. A sign convention for the overall axial current cancels in the normalised ratio $F_A=G_A(Q^2)/G_A(0)$.

> [!definition] Definition
> - Define the squared axial radius by the small-$Q^2$ slope, $r_A^2=-6\,dF_A/dQ^2|_0$ in natural units.
> - The factor six matches the spherical form-factor expansion earlier in the chapter: angular averaging $(\mathbf q\cdot\mathbf r)^2/2$ gives $q^2r^2/6$.
> - For a relativistic nucleon the slope is the operative definition. Interpreting it as a literal static three-dimensional density requires more assumptions.

- Suppose an analysis has already separated the axial response from the other weak and vector terms and reports $F_A(0.10\,\mathrm{GeV}^2)=0.8264$.
- As a model impose a dipole shape $F_A=(1+Q^2/M_A^2)^{-2}$. Taking the inverse square root linearises it, giving $M_A^2=Q^2/(F_A^{-1/2}-1)\simeq1.00\,\mathrm{GeV}^2$.
- Differentiating the model at zero yields $r_A^2=12/M_A^2$. Multiply $r_A$ by $\hbar c=0.19733\,\mathrm{GeV\,fm}$ to obtain $r_A\simeq0.684$ fm.
- As a check, that model predicts $F_A(0.20\,\mathrm{GeV}^2)\simeq0.6944$.

> [!intuition] A single finite-resolution measurement is not a derivative
> - Use the straight secant from the origin to the same first point. It gives $r_A^2\simeq6(1-0.8264)/0.10=10.42\,\mathrm{GeV}^{-2}$, while the dipole gives $12.0\,\mathrm{GeV}^{-2}$.
> - The difference comes from curvature over the measured interval. Extra points close to zero test the extrapolation.
> - Replacing a measured cross section directly by $F_A^2$ would additionally ignore interference and other current components.

These are constructed values for testing a fit. Extracting an axial radius from neutrinos on a nuclear target also requires nuclear response, flux and detector models, which are outside this single-nucleon illustration.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Incident flux"] --> B
  B["Scattering amplitude"] --> C
  C["Detector response"] --> D["Inference and uncertainty"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Cross section is event rate divided by luminosity after response corrections. Form factors expose finite size.
> - Detector signals must be reconstructed and corrected for efficiency, background and resolution.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What does $F(0)$ equal for a charge distribution normalised to unit charge?
2. What happens to Rutherford $d\sigma/d\Omega$ as $\theta\to0$?

> [!solution]- Solutions
> 1. One.
> 2. It grows like $\theta^{-4}$ in the ideal unscreened model.

### Guided problem · Carry raw counts through a correction and a model comparison

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Two angular bins have equal luminosity and solid angle. After backgrounds they contain $180$ and $80$ events, with efficiencies $0.90$ and $0.50$ respectively.
- The point-target model predicts cross sections with ratio $2.00$ for bin 1 to bin 2. Find the efficiency-corrected ratio and infer the relative squared form factor if that is the only available correction to the model.

> [!solution]- Worked solution
> 1. Correct each yield separately to get $180/0.90=200$ and $80/0.50=160$. Equal luminosity and solid angle cancel in the ratio, which is $1.25$. The raw ratio would have been $2.25$.
> 2. If factorisation into point response and $|F|^2$ is valid, the squared-form-factor ratio is $1.25/2.00=0.625$. At fixed kinematics a weaker rate can reflect finite spatial extent even when the point model predicts the opposite ordering.
> 3. These two bins constrain a ratio, not the absolute radii without a form-factor model and momentum calibration. A resolution correction can move events between them if the scattering distribution rises sharply forward. Use the likelihood or a response map when those effects are appreciable.
>
> **Final check.** Efficiency enters the exposure, so divide by it. Multiplying by it would further suppress the bin with the less complete reconstruction.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. At a fixed Rutherford angle, double the relative kinetic energy. Which impact parameter contributes and how does the differential cross section change?
2. A uniform sphere has $F(q)=1-q^2R^2/10+\cdots$. What rms radius would a small-$q$ measurement infer?
3. In a two-bin angular detector, half the events in the left bin migrate right and none migrate left. Can a single common efficiency fix the angular distribution?

> [!derivation]- Reasoning and checks
> 1. $b=(K/2E)\cot(\theta/2)$ halves. Both $b$ and $|db/d\theta|$ halve in the area-to-solid-angle conversion, so $d\sigma/d\Omega$ falls by four. This assumes the charges remain nonrelativistic and pointlike.
> 2. Compare with $1-q^2\langle r^2\rangle/6$. Matching coefficients yields
>
> $$
> \langle r^2\rangle=3R^2/5.
> $$
>
> A diffraction radius $R$ and the root-mean-square radius refer to different integrals of the same model.
> 3. For true counts $(L,R)$ the observed counts are $(L/2,R+L/2)$. Total efficiency is one, so scaling cannot undo the migration. With known response the ideal inversion is $L=2N_L$, $R=N_R-N_L$, with uncertainties from both observed bins.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] §§3.1, 7.1–7.8, 11.4.
- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] ch. 6 and §8.2.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/fourier-analysis-and-integral-transforms/transforms.pdf#page=43|Avtar, Fourier transform in several dimensions (fourier.fourier-transform-rn), PDF p. 43]].

