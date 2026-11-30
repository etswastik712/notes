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

> [!key] After this chapter you can
> - Relate an observed count to a cross section.
> - Use the low-momentum form factor to infer a characteristic radius.

## Predict the rate for an ideal scatterer

<span class="scope-extra-book">extra · book</span> *Krane chs. 3, 7, 11; Griffiths ch. 6 and §8.2*

Differential cross section $d\sigma/d\Omega$ divides the outgoing event rate per solid angle by incoming flux (per target). Rutherford's potential has magnitude $Z_1Z_2e^2/(4\pi\epsilon_0r)$. With repulsive point charges and nonrelativistic centre-of-momentum kinetic energy $E$, the hyperbolic orbit gives $b=K\cot(\theta/2)/(2E)$, $K=Z_1Z_2e^2/(4\pi\epsilon_0)$. Cylindrical symmetry gives $d\sigma/d\Omega=b|\mathrm db/\mathrm d\theta|/\sin\theta$, so
$$
\frac{d\sigma}{d\Omega}=\left(\frac{K}{4E}\right)^2\csc^4(\theta/2).
$$
Relativistic electron scattering requires spin and recoil corrections. For finite targets, resolving their size changes the measured angular pattern further.

## Measure a nuclear radius with a Fourier transform

<span class="scope-extra-book">extra · book</span> *Krane chs. 3, 7, 11; Griffiths ch. 6 and §8.2*

In the single-scattering Born approximation, the amplitude for a normalised charge density factors into a pointlike amplitude and $F(\mathbf q)=\int d^3r\,\rho(\mathbf r)e^{i\mathbf q\cdot\mathbf r}$ in natural units. A central density gives $F(q)=4\pi\int dr\,r^2\rho(r)\sin(qr)/(qr)$. Expanding the sine yields $F(q)=1-q^2\langle r^2\rangle/6+\cdots$. The measured spatial size appears as a slope at small momentum transfer. A uniform sphere of radius $R$ gives $F(q)=3[\sin(qR)-qR\cos(qR)]/(qR)^3$. This is an illustrative static model. A proton at relativistic momentum transfer needs multiple form factors and inelastic channels beyond that model.

> [!intuition] Different parts of the charge distribution scatter with different phases
> A very long wavelength adds all contributions in phase and sees the total charge. At shorter wavelength contributions at separated locations cancel in some directions. The minima reveal the spatial scale.

> [!example] Low-momentum size · 🔵 Extra beyond
> For $r_{\rm rms}=3\,\mathrm{fm}$ and $q=0.10\,\mathrm{fm^{-1}}$, the leading estimate is $F=0.985$ and the cross-section ratio is approximately $|F|^2=0.970$. Recoil and model corrections are separate.

## Reconstruct a real measurement

<span class="scope-extra-book">extra · book</span> *Krane chs. 3, 7, 11; Griffiths ch. 6 and §8.2*

Tracking in a magnetic field measures curvature, so $p_T[\mathrm{GeV}]\simeq0.300|q/e|B[\mathrm T]r[\mathrm m]$ for uniform perpendicular field. A calorimeter samples deposited energy. Scintillation converts deposited energy to light; semiconductors collect electron–hole pairs. Time-of-flight, energy loss and shower shape help identify particles. A detector uses calibration and acceptance corrections to map those signals to physics observables.

With integrated luminosity $L_{\rm int}$, efficiency $\varepsilon$, background estimate $B$ and event count $N$, a simple estimate is $\sigma=(N-B)/(L_{\rm int}\varepsilon)$ for the stated fiducial selection. A Poisson count has standard deviation $\sqrt{\mu}$ for expected count $\mu$. Treat background, efficiency and luminosity uncertainties separately when constructing an inference.

> [!example] A narrow bin · 🔵 Extra beyond
> For $N=100$, known $B=20$, $\varepsilon=0.8$ and $L_{\rm int}=10\,\mathrm{pb^{-1}}$, the estimate is $10\,\mathrm{pb}$. Its approximate counting-only standard error is $\sqrt{100}/8=1.25\,\mathrm{pb}$. A less well known background adds uncertainty.


![[fig_np04_form.png|650]]
*A uniform sphere's form factor has diffraction zeros. A point source gives a constant unit form factor.*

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
> Cross section is event rate divided by luminosity after response corrections. Form factors expose finite size. Detector signals must be reconstructed and corrected for efficiency, background and resolution.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What does $F(0)$ equal for a charge distribution normalised to unit charge?
2. What happens to Rutherford $d\sigma/d\Omega$ as $\theta\to0$?

> [!example]- Solutions
> 1. One.
> 2. It grows like $\theta^{-4}$ in the ideal unscreened model.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] `3.1, 7.1–7.8, 11.4.
- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] ch. 6 and §8.2.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/fourier-analysis-and-integral-transforms/transforms.pdf#page=43|Avtar, Fourier transform in several dimensions (fourier.fourier-transform-rn), PDF p. 43]].

