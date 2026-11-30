---
title: "NP03 Nuclear Decay and Reaction Rates"
subject: nuclear-particle
type: chapter
chapter: 3
part: "I · Nuclear and particle foundations"
depth: "NPP I · final-year UG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[NP02 Nuclear Binding and Nuclear Models]]","[[QM08 Quantum Tunnelling]]"]
tags: [subject/nuclear-particle, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# NP03 Nuclear Decay and Reaction Rates

◀ [[NP02 Nuclear Binding and Nuclear Models]] · [[Nuclear and Particle Physics - Course Map]] · [[NP04 Scattering Form Factors and Detectors]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · NPP I · final-year UG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Decay laws, selection rules, alpha/beta/gamma decay, reaction energetics, resonances, fission and fusion as nuclear processes.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Compute a half-life, branching fraction and reaction $Q$ value.
> - Identify which parts of an allowed decay require a nuclear matrix element or barrier model.

## Rate, lifetime and energy release

<span class="scope-extra-book">extra · book</span> *Krane chs. 6, 8–11, 13–14; Griffiths §6.2*

If each nucleus has constant probability $\lambda\,dt$ of decaying over $dt$, $dN/dt=-\lambda N$ integrates to $N=N_0e^{-\lambda t}$. Activity is $\lambda N$ in becquerels. Mean life is $\tau=1/\lambda$ and half-life $t_{1/2}=(\ln2)/\lambda$. With open channels $\lambda=\sum_i\lambda_i$ and branch $b_i=\lambda_i/\lambda$. The QFT width is $\Gamma=\hbar\lambda$. The energy release in the parent rest frame is $Q=(M_{\rm in}-\sum M_{\rm out})c^2$, using nuclear or atomic masses consistently and accounting for captured or emitted electrons. For neutral atomic masses, beta minus uses the parent–daughter difference at ordinary nuclear precision. Beta plus costs an additional $2m_ec^2$.

> [!intuition] A decay clock records probabilities across an ensemble
> One nucleus has no known future decay time. A large ensemble gives a predictable exponential envelope. A daughter produced at a rate $\lambda_p N_p$ and depleted at $\lambda_dN_d$ can build up even while the parent falls.

> [!example] Count after two half-lives · 🔵 Extra beyond
> Starting with $8.0\times10^4$ nuclei of half-life $4.0\,\mathrm h$, at $8\,\mathrm h$ about $2.0\times10^4$ remain. Activity is $N\ln2/(4\times3600)\simeq0.963\,\mathrm{Bq}$. For a $30\%$ branch, its initial activity at that time is $0.289\,\mathrm{Bq}$.

## Three decay mechanisms

<span class="scope-extra-book">extra · book</span> *Krane chs. 6, 8–11, 13–14; Griffiths §6.2*

Alpha decay treats a preformed cluster phenomenologically. Between its turning points WKB gives penetrability $P\sim\exp[-(2/\hbar)\int_{r_1}^{r_2}\sqrt{2\mu(V(r)-Q)}dr]$. A slightly larger $Q$ lowers and shortens the forbidden region. The centrifugal term can suppress higher orbital angular momentum. The prefactor depends on the internal state and cluster formation. The Coulomb tail accounts for strong lifetime sensitivity.

Beta decay changes nuclear charge through the weak interaction. For beta minus the leptons are an electron and antineutrino, so the available energy is shared continuously. In the allowed approximation the spectrum scales as $F(Z,E)pE(E_0-E)^2$ for negligible neutrino mass and recoil, with $E$ the full electron energy. The factor $(E_0-E)^2$ comes from neutrino phase space after the energy delta fixes its energy. Fermi transitions use the isospin ladder with $\Delta J=0$; Gamow–Teller transitions use spin with $\Delta J=0,\pm1$ except $0\to0$. Allowed transitions keep parity. Actual strengths depend on the nuclear matrix elements. Electron capture instead produces a neutrino and leaves an atomic vacancy.

Gamma decay links nuclear levels. A photon multipole of order $L\ge1$ obeys $|J_i-J_f|\le L\le J_i+J_f$ with electric parity factor $(-1)^L$ and magnetic factor $(-1)^{L+1}$. Internal conversion transfers transition energy to an atomic electron. Energies and transition strengths together probe the level structure.

> [!example] Check a gamma assignment · 🔵 Extra beyond
> For $2^+\to0^+$, angular momentum forces $L=2$ and equal parity selects electric quadrupole E2. The $0^+\to0^+$ transition cannot emit a single real photon, since a photon cannot carry the required $L=0$ multipole.

## Reactions, resonances and energetics

<span class="scope-extra-book">extra · book</span> *Krane chs. 6, 8–11, 13–14; Griffiths §6.2*

A cross section multiplies incident flux and target number to set the event rate. Direct reactions preserve information about particular initial and final orbitals. A compound nucleus can redistribute the incident energy among many degrees of freedom before decaying. Near a single isolated resonance the reaction strength has Breit–Wigner form proportional to $\Gamma_{\rm in}\Gamma_{\rm out}/[(E-E_R)^2+\Gamma^2/4]$ where $\Gamma=\sum_i\Gamma_i$. An optical potential combines elastic scattering with absorption into other channels.

Splitting a heavy nucleus can release energy because medium-mass fragments have greater total binding. Fusion of light nuclei can release energy for the same reason. Charged fusion has a Coulomb tunnelling barrier even when it is energetically favourable. In stars, the product of the thermal tail and the penetrability selects an energy window. Nuclear uncertainties in that window affect astrophysical reaction rates.


![[fig_np03_decay.png|650]]
*A parent population falls exponentially in time. Branching fractions divide its total rate among channels.*

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Initial and final masses"] --> B
  B["Allowed channels"] --> C
  C["Matrix element and phase space"] --> D["Lifetime and cross sections"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Q values test energetics. Selection rules and matrix elements determine transition strengths. A parent lifetime sums partial rates. Resonances and tunnelling make rates sensitive to more than mass differences.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Two decay channels have rates $2$ and $3\,\mathrm{s^{-1}}$. Find lifetime and branch to the first.
2. Find the $Q$ value for going from total incoming rest-energy $100$ MeV to outgoing $105$ MeV.

> [!example]- Solutions
> 1. $\tau=1/5=0.20\,\mathrm s$ and branch $2/5=0.40$.
> 2. $Q=-5$ MeV. Fixed-target recoil generally raises the actual lab kinetic threshold above $5$ MeV.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] chs. 6, 8–11, 13–14.
- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] §6.2, phase space and the golden rule.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on radioactive decay and nuclear reactions.

