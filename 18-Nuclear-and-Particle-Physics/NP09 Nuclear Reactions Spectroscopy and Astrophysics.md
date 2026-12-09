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

> [!intuition] Starting point
> - A channel specifies the particle species and internal states in the entrance or exit of a reaction. Expand an incident wave into states of definite orbital angular momentum.
> - Flux can leave each elastic channel into other final states while the sum over *all* channels still conserves probability.

> [!key] After this chapter you can
> - Use partial-wave absorption to find a reaction cross section.
> - Calculate a stellar reaction energy scale and use lifetimes to compare nuclear transitions.

> [!definition] Definition · Channel and partial wave
> A channel specifies incoming or outgoing species and their internal states. A partial wave is the component with a definite orbital angular momentum about the scattering centre.

> [!assumption] Assumption · Flux accounting
> For the spinless central example normalise the incident partial wave to unit flux. Elastic plus nonelastic flux totals one for the complete physical set of channels.

## Interpret elastic and reaction channels together

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

For a spinless central problem write $S_\ell=\eta_\ell e^{2i\delta_\ell}$, $0\le\eta_\ell\le1$. Its squared modulus is the fraction of incoming partial-wave flux remaining in the elastic channel. Sum the lost flux with its angular degeneracy:
$$
\sigma_{\rm reaction}=\frac{\pi}{k^2}\sum_\ell(2\ell+1)(1-\eta_\ell^2).
$$
- For a real elastic potential $\eta_\ell=1$ and phase shifts can still redistribute outgoing directions. An optical model uses an imaginary potential to represent loss to other channels.
- Direct transfer reactions help infer shell occupancies and orbital angular momentum. A compound resonance is instead inferred from energy dependence and branching, and may mix many configurations.

> [!intuition] Compare what leaves with where it leaves
> Elastic scattering can redirect the beam while keeping the same channel. A reaction removes part of that channel's flux. Both effects can occur for the same incoming partial wave.

> [!example] One absorbing wave · 🔵 Extra beyond
> At $k=1\,\mathrm{fm^{-1}}$, take only the $\ell=0$ wave with $\eta_0=0.5$ to have reaction loss.
>
> Its contribution is
>
> $$
> 0.75\pi\,\mathrm{fm^2}=2.36\,\mathrm{fm^2}\simeq23.6\,\mathrm{mb}.
> $$

### Recover the missing area from an elastic flux balance

> [!derivation]+ Add the elastic and reaction probabilities
> **1.** For a single incoming spinless partial wave, the elastic outgoing amplitude relative to a free reference is $(S_\ell-1)/(2ik)$. Its angle-integrated elastic contribution is $\pi(2\ell+1)|1-S_\ell|^2/k^2$.
>
> **2.** The reaction term is $\pi(2\ell+1)(1-|S_\ell|^2)/k^2$. Factor out $C_\ell=\pi(2\ell+1)/k^2$. Expanding the modulus keeps track of the interference with the incoming reference wave:
> $$
> \begin{aligned}
> |1-S_\ell|^2&=(1-S_\ell)(1-S_\ell^*)=1-S_\ell-S_\ell^*+|S_\ell|^2,\\
> (\sigma_{\rm el,\ell}+\sigma_{\rm reac,\ell})/C_\ell
> &=1-S_\ell-S_\ell^*+|S_\ell|^2+1-|S_\ell|^2\\
> &=2-(S_\ell+S_\ell^*)=2(1-\operatorname{Re}S_\ell).
> \end{aligned}
> $$
> As a check, a free wave has $S_\ell=1$ and both contributions vanish.
>
> **3.** This is the partial-wave total cross section recovered from the forward amplitude's imaginary part.
>
> **4.** It links elastic phases, reaction losses and unitarity in a directly checkable way.

> [!example] Compare pure absorption and pure reflection phase · 🔵 Extra beyond
> - A partial wave with $S_\ell=0$ has equal elastic and reaction contributions because the scattered wave includes the difference from free propagation.
> - A partial wave with $S_\ell=-1$ has no absorption and its elastic contribution is four times the geometric prefactor $\pi(2\ell+1)/k^2$.
> - A small elastic cross section therefore cannot be inferred just from a small reaction rate.

## Read structure from line strengths

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

- Multiply the total decay rate by the branch for the desired radiative transition after accounting for conversion and competing channels.
- For electromagnetic multipole $L$, radiative rate scales as $E_\gamma^{2L+1}B(\pi L;i\to f)$, where $B$ is the reduced matrix element squared divided by $2J_i+1$.
- The energy power combines photon phase space with the long-wavelength multipole amplitude. Compare $B$ values and energy sequences together.
- An enhanced E2 band indicates correlated charge motion when other model assumptions hold.

### Use both the level energy and its transition lifetime

- Suppose two candidate E2 lines have the same efficiency-corrected branching fractions and widths.
- A higher photon energy alone gives a faster rate because $p_\gamma=E_\gamma/c$ increases and the multipole amplitude carries powers of $p_\gamma R$.
- Dividing the rate by $E_\gamma^5$ compares their reduced strengths. In an even–even rotational band, predictable angular momentum factors connect transitions between adjacent even-$J$ levels.
- A set of energies scaling like $J(J+1)$ and consistent enhanced E2 strengths supports the rotational model more strongly than a single matching energy ratio.

> [!intuition] Correct for how easily a photon escapes the calculation
> - A faster decay might simply have more photon phase space. Remove that dependence before relating the rate to nuclear collectivity.
> - The corrected strength answers how much the nuclear charge distribution participates in the transition.

### Derive the photon-energy power in a nuclear transition rate

<span class="scope-extra-book">extra · book</span> *Long-wavelength electric multipoles in a radiative transition*

> [!proposition] Proposition · Energy dependence of electric multipole emission
> At long wavelength a radiative electric transition of order L has a rate proportional to the reduced strength times the photon energy to power 2L+1.

> [!derivation]+ Derivation · Energy dependence of electric multipole emission
>
> **1. Normalise the photon field in a box.**
>
> - A gamma line at twice the energy can be much faster even with very similar nuclear wavefunctions. Start with an electric dipole transition.
> - The interaction in the long-wavelength limit is $-\mathbf d\cdot\mathbf E$, where $\mathbf d$ is the nuclear dipole operator.
> - A single photon of frequency $\omega$ in box volume $V$ has energy $\hbar\omega$. Field energy is proportional to $V|\mathbf E|^2$, so the squared electric field matrix element scales as $\hbar\omega/V$.
> - Thus the squared transition matrix element contains $\omega|\mathbf d_{fi}|^2/V$ up to angular and universal factors.
>
> **2. Count final modes at the transition energy.**
>
> - Next count the outgoing modes. The number of momenta in a shell is proportional to $V k^2 dk$. With $E_\gamma=\hbar ck$ and fixed transition energy, the energy delta function supplies $dk/dE_\gamma=1/(\hbar c)$.
> - The available mode density therefore scales as $V\omega^2$. Fermi's golden rule multiplies this density by the squared matrix element.
> - Volume cancels, leaving $\Gamma_{E1}\propto\omega^3|\mathbf d_{fi}|^2$. Isolating a reduced matrix element averages over initial magnetic projections and sums the final ones, giving the usual $B(E1)$.
>
> **3. Count one gradient for each extra multipole order.**
>
> - For an electric quadrupole the field must change across the nucleus. Taylor expand $E_i(\mathbf r)=E_i(0)+r_j\partial_jE_i(0)+\cdots$.
> - A plane wave makes each extra derivative contribute $k$. Relative to E1, an electric multipole of order $L$ introduces $L-1$ such gradients into the amplitude and hence $k^{2(L-1)}$ into the rate.
> - Together with the dipole power this gives $E_\gamma^{2L+1}B(EL)$. The expansion parameter is $kR=E_\gamma R/(\hbar c)$.
> - For a $1$ MeV photon and $R=5$ fm it is about $0.025$, so higher multipoles usually carry a strong geometrical suppression.
> - Symmetry can still forbid the lower one.

> [!example] Divide away the kinematic advantage · 🔵 Extra beyond
> - Compare two pure E2 radiative partial rates.
> - If the higher-energy line has twice the photon energy and eight times the rate, its reduced strength is only $8/2^5=1/4$ of the lower-energy line's strength.
> - Correct branching fractions and conversion before making this inference.

> [!derivation] Derivation
> - The long-wavelength argument establishes a scaling law. Absolute reduced matrix elements depend on the nuclear states.
> - Computing them from realistic many-body wavefunctions is outside this spectroscopy example.

## Average rates over a stellar energy distribution

<span class="scope-extra-book">extra · book</span> *Krane chs. 10–12, 14; Martin & Shaw on nuclear reactions*

- For nonresonant charged reactants approximate $\sigma(E)=S(E)e^{-\sqrt{E_G/E}}/E$, with $E_G=2\mu c^2(\pi\alpha Z_1Z_2)^2$ and slowly varying $S(E)$.
- The Maxwell energy density contributes $\sqrt E e^{-E/(k_BT)}$ and the speed contributes another $\sqrt E$. The $E$ factors cancel and the exponent is $-E/(k_BT)-\sqrt{E_G/E}$.
- Differentiating it locates the maximum at $E_0=[E_G(k_BT)^2/4]^{1/3}$. At higher energies the thermal factor wins and at lower energies penetration wins.
- A nearby narrow resonance can invalidate the smooth-$S$ approximation.

> [!example] Find the thermal reaction scale · 🔵 Extra beyond
> For toy $E_G=500\,\mathrm{keV}$ and $k_BT=1\,\mathrm{keV}$, the maximum is at $E_0=5.0\,\mathrm{keV}$. The reacting particles are sampled from the thermal tail.


![[fig_np09_window.png|650]]
*Thermal and penetration factors multiply to form an illustrative Gamow window.*

### Estimate a range of contributing thermal energies

- Set $f(E)=E/(k_BT)+\sqrt{E_G/E}$. At $E_0$, $f''(E_0)=3/(2E_0k_BT)$ after using the stationarity condition. Quadratic expansion gives a factor $\exp[-(E-E_0)^2/(2\sigma_E^2)]$ with $\sigma_E^2=2E_0k_BT/3$.
- For the toy example $E_0=5$ keV and $k_BT=1$ keV this gives a local standard-width estimate $1.83$ keV.
- The true integrand is asymmetric and the approximation improves when the contributing band is narrow relative to $E_0$ and $S(E)$ varies slowly.
- Nearby resonance strength needs separate treatment rather than being absorbed into a smooth factor.

> [!pitfall] A cross section at $k_BT$ is not a thermal rate
> - The rate averages $\sigma v$ with the velocity distribution. Barrier suppression can make the main contribution come from energies far above $k_BT$.
> - State whether a quoted energy is the thermal scale or the rate integrand's peak.

> [!connection] The relevant input changes with the problem
> [[NP02 Nuclear Binding and Nuclear Models]] supplies masses and possible levels. [[NP03 Nuclear Decay and Reaction Rates]] gives the channel widths. [[GR08 Horizons Kerr Geometry and Compact Stars]] uses dense nuclear matter in a different setting, where the equilibrium equation of state matters more than an isolated reaction rate.

## Distinguish a resonant rate from a smooth barrier rate

<span class="scope-extra-book">extra · book</span> *Krane chs. 11 and 14*

For one isolated narrow resonance in a nonrelativistic reaction, approximate its entrance and exit partial widths as constant across the peak. In a spinless entrance-channel example, the cross section has shape
$$
\sigma(E)\simeq\frac{\pi}{k^2}\,(2J+1)
\frac{\Gamma_{\rm in}\Gamma_{\rm out}}{(E-E_R)^2+\Gamma^2/4}
$$
- when the target and projectile have spin zero, with additional spin weights for general entrance states. The normalisation assumes the resonance dominates the channel and treats interference with smooth background separately.
- The peak denominator contributes $4/\Gamma^2$.
- Integrating the narrow Lorentzian over energy gives $2\pi/\Gamma$, so the integrated strength scales as $\Gamma_{\rm in}\Gamma_{\rm out}/\Gamma$.
- The integrated strength, rather than the peak alone, matters in a thermal average when the resonance is much narrower than the thermal weighting changes.
- Multiplying the Maxwell average by the narrow line then makes $e^{-E_R/(k_BT)}$ a strong sensitivity to its position.

> [!example] A tall line and a useful rate are different comparisons · 🔵 Extra beyond
> - Two toy resonances have the same ratio of partial widths and the same energy and spin factors, but one has all widths scaled by $1/5$.
> - Its peak cross section in the constant-width model stays the same. Its integrated strength falls by $1/5$ because the peak narrows.
> - If the thermal weight varies slowly across both lines, the integrated reaction contribution falls by the same factor.

> [!pitfall] Far from the line centre the widths need not be constant
> Thresholds, interfering levels and changing penetrability can modify the simple line shape. A narrow-width integration is only appropriate when kinematic factors and the nonresonant background are smooth on the scale of the line.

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
> - Phase shifts describe elastic redistribution. Loss of elastic flux describes reactions. Transition strengths expose structure after removing the photon phase-space dependence.
> - Stellar charged-particle rates depend on the product of thermal and barrier factors.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. A partial wave has $|S_\ell|=1$. What does it contribute to the reaction cross section?
2. If two E2 transitions have equal reduced strength but one has double the photon energy, what is their rate ratio?

> [!solution]- Solutions
> 1. Zero. Its phase can still affect elastic scattering.
> 2. $2^5=32$ in the long-wavelength approximation.

### Guided problem · Estimate how a thermal window moves with temperature

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- In the same smooth-$S(E)$ model, increase $k_BT$ from 1 keV to 2 keV at fixed $E_G=500$ keV. Predict the location and local width of the Gamow window.
- How does that affect a narrow reaction resonance near 8 keV?

> [!solution]- Worked solution
> 1. The peak scales as $E_0\propto (k_BT)^{2/3}$. Thus $E_0'=5(2^{2/3})\simeq7.94$ keV. The local variance is $2E_0'k_BT/3\simeq10.6\,\mathrm{keV^2}$ and the width estimate is $3.25$ keV.
> 2. At the warmer condition the resonance sits near the maximum of the nonresonant weight. Its own height and width determine whether it dominates. A slowly varying $S(E)$ formula cannot describe that enhancement by itself.
> 3. The window calculation locates energies worth investigating, but an actual rate still needs nuclear matrix elements or cross-section measurements over that range.
>
> **Final check.** The window moves by less than a factor two and broadens. That follows from balancing two different exponent powers.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. For one $p$ wave with $\eta_1=0.8$, find its contribution to $\sigma_{\rm reaction}$ in units of $\pi/k^2$.
2. Two pure E1 lines have equal reduced strengths and energies in ratio $3/2$. What is their radiative partial-width ratio?
3. When can one replace a narrow resonance's Maxwell weight by its value at $E_R$ in a thermal average?

> [!derivation]- Reasoning and checks
> 1. The outgoing elastic flux fraction is $0.8^2=0.64$. Multiply the missing $0.36$ by $2\ell+1=3$, giving $1.08$. A phase of $S_1$ would affect elastic angular interference but drops out of this loss.
> 2. The photon mode density contributes two powers of energy and the field matrix element one. Thus the ratio is $(3/2)^3=27/8$. To test the prediction compare partial radiative widths for these specific lines.
> 3. The Boltzmann factor varies by a fractional amount of order $\Gamma/(k_BT)$ across one width, so require $\Gamma\ll k_BT$. Thresholds and the other energy-dependent factors must also be sufficiently far away or smooth across the peak. Narrow compared with $E_R$ alone is insufficient.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] chs. 10–12 and 14.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on nuclear reactions and fusion.

