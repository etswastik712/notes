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

### Recover the missing area from an elastic flux balance

For a single incoming spinless partial wave, the elastic outgoing amplitude relative to a free reference is $(S_\ell-1)/(2ik)$. Its angle-integrated elastic contribution is $\pi(2\ell+1)|1-S_\ell|^2/k^2$. The reaction term is $\pi(2\ell+1)(1-|S_\ell|^2)/k^2$. Adding them leaves $2\pi(2\ell+1)(1-\operatorname{Re}S_\ell)/k^2$. This is the partial-wave total cross section recovered from the forward amplitude's imaginary part. It links elastic phases, reaction losses and unitarity in a directly checkable way.

> [!example] Compare pure absorption and pure reflection phase · 🔵 Extra beyond
> A partial wave with $S_\ell=0$ has equal elastic and reaction contributions because the scattered wave includes the difference from free propagation. A partial wave with $S_\ell=-1$ has no absorption and its elastic contribution is four times the geometric prefactor $\pi(2\ell+1)/k^2$. A small elastic cross section therefore cannot be inferred just from a small reaction rate.

## Read structure from line strengths

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

Multiply the total decay rate by the branch for the desired radiative transition after accounting for conversion and competing channels. For electromagnetic multipole $L$, radiative rate scales as $E_\gamma^{2L+1}B(\pi L;i\to f)$, where $B$ is the reduced matrix element squared divided by $2J_i+1$. The energy power combines photon phase space with the long-wavelength multipole amplitude. Compare $B$ values and energy sequences together. An enhanced E2 band indicates correlated charge motion when other model assumptions hold.

### Use both the level energy and its transition lifetime

Suppose two candidate E2 lines have the same efficiency-corrected branching fractions and widths. A higher photon energy alone gives a faster rate because $p_\gamma=E_\gamma/c$ increases and the multipole amplitude carries powers of $p_\gamma R$. Dividing the rate by $E_\gamma^5$ compares their reduced strengths. In an even–even rotational band, predictable angular momentum factors connect transitions between adjacent even-$J$ levels. A set of energies scaling like $J(J+1)$ and consistent enhanced E2 strengths supports the rotational model more strongly than a single matching energy ratio.

> [!intuition] Correct for how easily a photon escapes the calculation
> A faster decay might simply have more photon phase space. Remove that dependence before relating the rate to nuclear collectivity. The corrected strength answers how much the nuclear charge distribution participates in the transition.

## Average rates over a stellar energy distribution

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

For nonresonant charged reactants approximate $\sigma(E)=S(E)e^{-\sqrt{E_G/E}}/E$, with $E_G=2\mu c^2(\pi\alpha Z_1Z_2)^2$ and slowly varying $S(E)$. The Maxwell energy density contributes $\sqrt E e^{-E/(k_BT)}$ and the speed contributes another $\sqrt E$. The $E$ factors cancel and the exponent is $-E/(k_BT)-\sqrt{E_G/E}$. Differentiating it locates the maximum at $E_0=[E_G(k_BT)^2/4]^{1/3}$. At higher energies the thermal factor wins and at lower energies penetration wins. A nearby narrow resonance can invalidate the smooth-$S$ approximation.

> [!example] Find the thermal reaction scale · 🔵 Extra beyond
> For toy $E_G=500\,\mathrm{keV}$ and $k_BT=1\,\mathrm{keV}$, the maximum is at $E_0=5.0\,\mathrm{keV}$. The reacting particles are sampled from the thermal tail.


![[fig_np09_window.png|650]]
*Thermal and penetration factors multiply to form an illustrative Gamow window.*

### Estimate a range of contributing thermal energies

Set $f(E)=E/(k_BT)+\sqrt{E_G/E}$. At $E_0$, $f''(E_0)=3/(2E_0k_BT)$ after using the stationarity condition. Quadratic expansion gives a factor $\exp[-(E-E_0)^2/(2\sigma_E^2)]$ with $\sigma_E^2=2E_0k_BT/3$. For the toy example $E_0=5$ keV and $k_BT=1$ keV this gives a local standard-width estimate $1.83$ keV. The true integrand is asymmetric and the approximation improves when the contributing band is narrow relative to $E_0$ and $S(E)$ varies slowly. Nearby resonance strength needs separate treatment rather than being absorbed into a smooth factor.

> [!pitfall] A cross section at $k_BT$ is not a thermal rate
> The rate averages $\sigma v$ with the velocity distribution. Barrier suppression can make the main contribution come from energies far above $k_BT$. State whether a quoted energy is the thermal scale or the rate integrand's peak.

> [!connection] The relevant input changes with the problem
> [[NP02 Nuclear Binding and Nuclear Models]] supplies masses and possible levels. [[NP03 Nuclear Decay and Reaction Rates]] gives the channel widths. [[GR08 Horizons Kerr Geometry and Compact Stars]] uses dense nuclear matter in a different setting, where the equilibrium equation of state matters more than an isolated reaction rate.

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

