---
title: "NP09 Nuclear Reactions Spectroscopy and Astrophysics"
subject: nuclear-particle
type: chapter
chapter: 9
part: "III · Advanced nuclear physics"
depth: "Advanced NPP · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP02 Nuclear Binding and Nuclear Models]]","[[NP03 Nuclear Decay and Reaction Rates]]","[[NP04 Scattering Form Factors and Detectors]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP09 Nuclear Reactions Spectroscopy and Astrophysics

◀ [[NP08 The Standard Model in Measurements]] · [[Nuclear and Particle Physics - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · Advanced NPP · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Partial waves, reaction resonances, spectroscopy, reduced matrix elements and stellar reaction rates.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Use partial-wave absorption to find a reaction cross section.
> - Calculate a stellar reaction energy scale and use lifetimes to compare nuclear transitions.

## Interpret elastic and reaction channels together

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

For a spinless central problem write $S_\ell=\eta_\ell e^{2i\delta_\ell}$, $0\le\eta_\ell\le1$. Its squared modulus is the fraction of incoming partial-wave flux remaining in the elastic channel. Sum the lost flux with its angular degeneracy:
$$
\sigma_{\rm reaction}=\frac{\pi}{k^2}\sum_\ell(2\ell+1)(1-\eta_\ell^2).
$$
For a real elastic potential $\eta_\ell=1$ and phase shifts can still redistribute outgoing directions. An optical model uses an imaginary potential to represent loss to other channels. Direct transfer reactions help infer shell occupancies and orbital angular momentum. A compound resonance is instead inferred from energy dependence and branching, and may mix many configurations.

> [!intuition] Compare what leaves with where it leaves
> Elastic scattering can redirect the beam while keeping the same channel. A reaction removes part of that channel's flux. Both effects can occur for the same incoming partial wave.

> [!example] One absorbing wave · 🔵 Extra beyond
> At $k=1\,\mathrm{fm^{-1}}$, take only the $\ell=0$ wave with $\eta_0=0.5$ to have reaction loss. Its contribution is $0.75\pi\,\mathrm{fm^2}=2.36\,\mathrm{fm^2}\simeq23.6\,\mathrm{mb}$.

## Read structure from line strengths

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

Multiply the total decay rate by the branch for the desired radiative transition after accounting for conversion and competing channels. For electromagnetic multipole $L$, radiative rate scales as $E_\gamma^{2L+1}B(\pi L;i\to f)$, where $B$ is the reduced matrix element squared divided by $2J_i+1$. The energy power combines photon phase space with the long-wavelength multipole amplitude. Compare $B$ values and energy sequences together. An enhanced E2 band indicates correlated charge motion when other model assumptions hold.

## Average rates over a stellar energy distribution

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

For nonresonant charged reactants approximate $\sigma(E)=S(E)e^{-\sqrt{E_G/E}}/E$, with $E_G=2\mu c^2(\pi\alpha Z_1Z_2)^2$ and slowly varying $S(E)$. The Maxwell energy density contributes $\sqrt E e^{-E/(k_BT)}$ and the speed contributes another $\sqrt E$. The $E$ factors cancel and the exponent is $-E/(k_BT)-\sqrt{E_G/E}$. Differentiating it locates the maximum at $E_0=[E_G(k_BT)^2/4]^{1/3}$. At higher energies the thermal factor wins and at lower energies penetration wins. A nearby narrow resonance can invalidate the smooth-$S$ approximation.

> [!example] Find the thermal reaction scale · 🔵 Extra beyond
> For toy $E_G=500\,\mathrm{keV}$ and $k_BT=1\,\mathrm{keV}$, the maximum is at $E_0=5.0\,\mathrm{keV}$. The reacting particles are sampled from the thermal tail.


![[fig_np09_window.png|650]]
*Thermal and penetration factors multiply to form an illustrative Gamow window.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Incident channel"] --> B
  B["Elastic and reaction flux"] --> C
  C["Nuclear spectroscopy"] --> D["Stellar rates"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Phase shifts describe elastic redistribution. Loss of elastic flux describes reactions. Transition strengths expose structure after removing the photon phase-space dependence. Stellar charged-particle rates depend on the product of thermal and barrier factors.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. A partial wave has $|S_\ell|=1$. What does it contribute to the reaction cross section?
2. If two E2 transitions have equal reduced strength but one has double the photon energy, what is their rate ratio?

> [!example]- Solutions
> 1. Zero. Its phase can still affect elastic scattering.
> 2. $2^5=32$ in the long-wavelength approximation.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] chs. 10–12 and 14.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on nuclear reactions and fusion.

