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

> [!intuition] Starting point
> - Pick one parent nucleus at rest. Its decay probability per unit time sets how many survive, but says nothing on its own about which daughter is produced.
> - Keep the total disappearance rate, a partial rate to one channel, and the energy release in that channel as three separate quantities.

> [!key] After this chapter you can
> - Compute a half-life, branching fraction and reaction $Q$ value.
> - Identify which parts of an allowed decay require a nuclear matrix element or barrier model.

> [!definition] Definition · Lifetime and width
> The mean life is the average time from preparation to decay. The full width at half maximum is the separation of the two energies at which a line has half its peak intensity.

> [!model] Model · Constant decay probability per unit time
> For an isolated state in its exponential regime, each surviving member has probability $\lambda dt$ to decay in a short interval. Daughter populations and competing channels must be counted separately.

## Rate, lifetime and energy release

<span class="scope-extra-book">extra · book</span> *Krane chs. 6, 8–11, 13–14; Griffiths §6.2*

- If each nucleus has constant probability $\lambda\,dt$ of decaying over $dt$, $dN/dt=-\lambda N$ integrates to $N=N_0e^{-\lambda t}$.
- Activity is $\lambda N$ in becquerels. Mean life is $\tau=1/\lambda$ and half-life $t_{1/2}=(\ln2)/\lambda$. With open channels $\lambda=\sum_i\lambda_i$ and branch $b_i=\lambda_i/\lambda$.
- The QFT width is $\Gamma=\hbar\lambda$.
- The energy release in the parent rest frame is $Q=(M_{\rm in}-\sum M_{\rm out})c^2$, using nuclear or atomic masses consistently and accounting for captured or emitted electrons.
- For neutral atomic masses, beta minus uses the parent–daughter difference at ordinary nuclear precision. Beta plus costs an additional $2m_ec^2$.

> [!intuition] A decay clock records probabilities across an ensemble
> - One nucleus has no known future decay time. A large ensemble gives a predictable exponential envelope. A daughter produced at a rate $\lambda_p N_p$ and depleted at $\lambda_dN_d$ can build up even while the parent falls.

> [!example] Count after two half-lives · 🔵 Extra beyond
> - Starting with $8.0\times10^4$ nuclei of half-life $4.0\,\mathrm h$, at $8\,\mathrm h$ about $2.0\times10^4$ remain.
> - Activity is $N\ln2/(4\times3600)\simeq0.963\,\mathrm{Bq}$. For a $30\%$ branch, its initial activity at that time is $0.289\,\mathrm{Bq}$.

### How a finite observation time produces the golden rule

<span class="scope-extra-book">extra · book</span> *Griffiths §6.2 for phase space and the golden rule. Here $\lambda$ is a probability per unit time and $\Gamma=\hbar\lambda$ is an energy.*

For the Fourier normalisation used in step 3, see [[physics/mathematical-physics/books/avtar-mathematical-methods/fourier-analysis-and-integral-transforms/transforms.pdf#page=25|Avtar, Plancherel’s theorem, PDF p. 25]].

> [!assumption] One weak interaction and many accessible final states
> - Prepare a parent energy eigenstate $i$ at time zero. Write $H=H_0+V$, with $V$ time independent. Use final eigenstates of $H_0$ counted in a large box, then take the continuum limit.
> - Over the observation time the parent must still have survival probability close to one.

> [!proposition] Golden rule for a smooth continuum
> For weak coupling and approximately constant $\rho(E)\overline{|V_{fi}|^2}$ near the initial energy, the inclusive transition probability has a time window with slope $\lambda=2\pi\rho(E_i)\overline{|V_{fi}|^2}/\hbar$. Here $\rho(E)$ counts final states per unit energy and the bar averages states at that energy.

> [!derivation]+ Take the energy sum before taking the long-time limit
> **1. Project the Schrödinger equation.** With $H_0|n\rangle=E_n|n\rangle$, write $|\psi(t)\rangle=\sum_n c_n(t)e^{-iE_nt/\hbar}|n\rangle$. Differentiating the exponential produces the same $E_n$ term as $H_0$:
> $$
> \begin{aligned}
> i\hbar\partial_t|\psi\rangle&=\sum_n(i\hbar\dot c_n+E_nc_n)e^{-iE_nt/\hbar}|n\rangle,\\
> (H_0+V)|\psi\rangle&=\sum_n c_ne^{-iE_nt/\hbar}(E_n|n\rangle+V|n\rangle),\\
> i\hbar\dot c_f&=\sum_n V_{fn}c_n e^{i(E_f-E_n)t/\hbar}.
> \end{aligned}
> $$
> The last line cancels the free terms, projects onto $\langle f|$, and multiplies by $e^{iE_ft/\hbar}$. Prepare only $i$. To first order in $V$, take $c_n=\delta_{ni}$ on the right.
>
> **2. Integrate the amplitude for one final level.** For $f\ne i$, $c_f(0)=0$. Write $\Delta E=E_f-E_i$ and $x=\Delta Et/(2\hbar)$. The phase difference between early and late transfers creates the oscillatory envelope:
> $$
> \begin{aligned}
> c_f^{(1)}(t)&=-\frac{iV_{fi}}{\hbar}\int_0^t e^{i\Delta Et'/\hbar}\,dt'\\
> &=-\frac{iV_{fi}}{\hbar}\,t\,\frac{e^{2ix}-1}{2ix}
> =-\frac{iV_{fi}}{\hbar}\,t\,e^{ix}\frac{e^{ix}-e^{-ix}}{2ix}\\
> &=-\frac{iV_{fi}}{\hbar}\,t\,e^{ix}\operatorname{sinc}x,\\
> P_f(t)&=\frac{|V_{fi}|^2t^2}{\hbar^2}\operatorname{sinc}^2x .
> \end{aligned}
> $$
> Here $\operatorname{sinc}x=\sin x/x$ with value one at zero. The peak grows as $t^2$. Its first zero is $|x|=\pi$, or $|\Delta E|=2\pi\hbar/t$.
>
> **3. Count the area under that peak.** For a dense continuum use $\sum_f\to\int\rho(E)dE$. Put $W(E)=\rho(E)\overline{|V_{fi}|^2}$. Since $dE=(2\hbar/t)dx$,
> $$
> \begin{aligned}
> P_{\rm out}(t)&=\frac{t^2}{\hbar^2}\int dE\,W(E)
> \operatorname{sinc}^2\!\left(\frac{(E-E_i)t}{2\hbar}\right)\\
> &\simeq\frac{2t}{\hbar}W(E_i)\int_{-\infty}^{\infty}\operatorname{sinc}^2x\,dx .
> \end{aligned}
> $$
> - Take $E_i$ well inside the continuum. If $d$ is the level spacing and $\Delta$ the energy scale over which $W$ varies, the window is $d\ll 2\pi\hbar/t\ll\Delta$.
> - It contains many levels while sampling almost the same $W$ at each. Parent depletion must still be small.
>
> **4. Evaluate the normalisation and read off the rate.** For the unit-height pulse $w(s)=1$ on $[-1,1]$ and zero elsewhere, its Fourier transform is
>
> $$
> \begin{aligned}
> \widehat w(x)&=\int_{-1}^{1}e^{-ixs}ds\\
> &=2\operatorname{sinc}x
> \end{aligned}.
> $$
>
> Plancherel then gives
> $$
> 4\int\operatorname{sinc}^2x\,dx
> =2\pi\int |w(s)|^2ds=4\pi,\qquad
> P_{\rm out}(t)\simeq\frac{2\pi}{\hbar}W(E_i)t .
> $$
> The extra $1/t$ from the width reduces a single state's $t^2$ to the continuum's $t$. The slope has units $[\rho V^2/\hbar]=1/\mathrm{time}$.
>
> **5. State the extra assumption behind exponential survival.** If every surviving parent sees this same rate on successive coarse time intervals, its survival probability $S$ obeys
> $$
> S(t+dt)=S(t)(1-\lambda dt)
> \ \Longrightarrow\ \frac{dS}{S}=-\lambda\,dt
> \ \Longrightarrow\ \ln\frac{S(t)}{S(0)}=-\lambda t .
> $$
> With $S(0)=1$, $S(t)=e^{-\lambda t}$. This last argument extends the rate law past the short-depletion calculation by assuming a constant conditional rate.

> [!example] A detector that resolves just one final level · 🔵 Extra beyond
> - Imagine a box with only one level in the peak. At exact resonance the weak-transition answer from step 2 scales as $t^2$.
> - Doubling the time quadruples that level's probability while perturbation theory holds. A continuum instead gives roughly twice the total probability.
> - The difference comes from the shrinking range of energies that add coherently.

### Determine whether a daughter accumulates

> [!derivation] Derivation
> **1.** For parent rate $\lambda_p$ and daughter rate $\lambda_d$, assume one branch with fraction $b$, no initial daughter and no further feed.
>
> **2.** Solve $\dot N_d+\lambda_dN_d=b\lambda_pN_0e^{-\lambda_p t}$ by multiplying by $e^{\lambda_dt}$ and integrating from zero:
> $$
> N_d(t)=\frac{b\lambda_pN_0}{\lambda_d-\lambda_p}
> \big(e^{-\lambda_p t}-e^{-\lambda_dt}\big).
> $$
> For equal rates the limit is $b\lambda_pN_0te^{-\lambda_pt}$.
>
> **3.** For a stable daughter use $\lambda_d=0$ to recover $N_d=bN_0(1-e^{-\lambda_pt})$.
>
> **4.** The daughter *activity* is $\lambda_dN_d$, which vanishes in that stable limit even though its population rises.

> [!example] Locate the maximum before quoting an activity · 🔵 Extra beyond
> - With parent and daughter half-lives four hours and one hour, $\lambda_d=4\lambda_p$. Differentiating the population shows a maximum at $t=\ln(\lambda_d/\lambda_p)/(\lambda_d-\lambda_p)=8/3$ hours.
> - At that moment production equals loss, not because the parent stopped changing, but because its decreasing feed has just fallen to the daughter's instantaneous demand.

> [!pitfall] Energy units and rates use an $\hbar$ conversion
> - A width in MeV is an energy. A half-life in seconds is a time. Before converting, check whether the definition uses the mean lifetime $\Gamma=\hbar/\tau$ or the half-life $\Gamma=\hbar\ln2/t_{1/2}$.

## Three decay mechanisms

<span class="scope-extra-book">extra · book</span> *Krane chs. 6, 8–11, 13–14; Griffiths §6.2*

- Alpha decay treats a preformed cluster phenomenologically. Between its turning points WKB gives penetrability $P\sim\exp[-(2/\hbar)\int_{r_1}^{r_2}\sqrt{2\mu(V(r)-Q)}dr]$.
- A slightly larger $Q$ lowers and shortens the forbidden region. The centrifugal term can suppress higher orbital angular momentum.
- The prefactor depends on the internal state and cluster formation. The Coulomb tail accounts for strong lifetime sensitivity.

- Beta decay changes nuclear charge through the weak interaction. For beta minus the leptons are an electron and antineutrino, so the available energy is shared continuously.
- In the allowed approximation the spectrum scales as $F(Z,E)pE(E_0-E)^2$ for negligible neutrino mass and recoil, with $E$ the full electron energy.
- The factor $(E_0-E)^2$ comes from neutrino phase space after the energy delta fixes its energy. Fermi transitions use the isospin ladder with $\Delta J=0$; Gamow–Teller transitions use spin with $\Delta J=0,\pm1$ except $0\to0$.
- Allowed transitions keep parity. Actual strengths depend on the nuclear matrix elements. Electron capture instead produces a neutrino and leaves an atomic vacancy.

- Gamma decay links nuclear levels.
- A photon multipole of order $L\ge1$ obeys $|J_i-J_f|\le L\le J_i+J_f$ with electric parity factor $(-1)^L$ and magnetic factor $(-1)^{L+1}$.
- Internal conversion transfers transition energy to an atomic electron. Energies and transition strengths together probe the level structure.

> [!example] Check a gamma assignment · 🔵 Extra beyond
> For $2^+\to0^+$, angular momentum forces $L=2$ and equal parity selects electric quadrupole E2. The $0^+\to0^+$ transition cannot emit a single real photon, since a photon cannot carry the required $L=0$ multipole.

### Where the allowed beta selection rules come from

<span class="scope-extra-book">extra · book</span> *Low-momentum weak transitions between nuclear states*

- In a beta decay the weak interaction changes a neutron into a proton or the reverse. The outgoing leptons sample the transition at points across the nucleus.
- Their spatial phase is approximately $e^{i\mathbf q\cdot\mathbf r/\hbar}=1+i\mathbf q\cdot\mathbf r/\hbar+\cdots$.
- For a few MeV of momentum transfer and a few fm of radius, $qR/\hbar$ is small. Keeping only the constant term defines an *allowed* transition.
- Changes of spatial parity require an operator odd under $\mathbf r\to-\mathbf r$, so the leading spatial term preserves parity.
- Higher terms can contribute to so-called forbidden transitions, with a suppression dependent on this expansion.

- At leading nonrelativistic order the vector charge acts as a sum of isospin-changing operators $\sum_a\tau_a^\pm$ on nucleons, with no spin index.
- This is the **Fermi** operator. As a rotational scalar it cannot carry away nuclear angular momentum and therefore connects equal $J$.
- The spatial axial current acts as $\sum_a\boldsymbol\sigma_a\tau_a^\pm$, the **Gamow–Teller** operator. Spin is an axial vector, unchanged by spatial inversion, but it transforms with rank one under rotations.
- Coupling a vector to spin $J_i$ produces final spins from $|J_i-1|$ to $J_i+1$ in unit steps, just as in [[QM15 Angular Momentum Addition and Identical Particles]].
- In particular a vector acting on $J_i=0$ can produce only $J_f=1$. This is the reason $0\to0$ has no allowed Gamow–Teller part.

> [!example] Predict an amplitude that vanishes before doing any integral · 🔵 Extra beyond
> - Compare $0^+\to0^+$, $0^+\to1^+$ and $0^+\to1^-$. The first admits a leading Fermi matrix element if isospin permits it.
> - The second admits a leading Gamow–Teller matrix element. The third changes parity and needs a higher-order operator.
> - Angular momentum and parity identify candidate matrix elements. The nuclear wavefunctions still decide whether an allowed candidate is large, small or zero.

The relative vector and axial coupling strengths are physical inputs for the nuclear calculation. A microscopic computation of each transition strength is outside this selection-rule argument.

### Derive the allowed beta spectrum shape in a simple limit

> [!model] Allowed beta decay and its energy budget
> - Use $c=1$, a massless neutrino and a heavy daughter whose recoil energy can be neglected. Write $E_e$ for the electron's *total* energy and $E_0$ for its largest allowed value.
> - In the allowed approximation the nuclear transition strength is independent of lepton momentum over the spectrum.
> - Integrate over directions and absorb angular factors and couplings in a constant $C$.

> [!derivation]+ Count momentum shells before imposing the energy constraint
> **1. Write the two radial measures.** In three dimensions $d^3p=p^2dp\,d\Omega$. The count of final states, with the electron Coulomb correction $F$, therefore gives
> $$
> d\lambda=C F(Z,E_e)\,p_e^2dp_e\,p_\nu^2dp_\nu\,\delta(E_0-E_e-E_\nu).
> $$
> **2. Fix the neutrino energy.** For a massless neutrino $E_\nu=p_\nu$. Put $a=E_0-E_e$. The function $a-p_\nu$ has derivative $-1$, so the absolute Jacobian of its simple zero is one:
> $$
> \int_0^\infty p_\nu^2\delta(a-p_\nu)\,dp_\nu
> =\begin{cases}a^2,&a>0,\\0,&a<0.\end{cases}
> $$
> **3. Change the horizontal axis from momentum to electron energy.** Differentiate the mass-shell condition:
> $$
> E_e^2=p_e^2+m_e^2
> \ \Longrightarrow\ 2E_e\,dE_e=2p_e\,dp_e
> \ \Longrightarrow\ p_e^2dp_e=p_eE_e\,dE_e .
> $$
> **4. Combine the two factors.** For $m_e\le E_e\le E_0$,
> $$
> \frac{d\lambda}{dE_e}=C\,F(Z,E_e)\,p_eE_e(E_0-E_e)^2 .
> $$
> - Close to the upper endpoint the neutrino shell shrinks to zero. If neutrino mass matters, $dE_\nu/dp_\nu=p_\nu/E_\nu$ turns the neutrino factor into $p_\nu E_\nu$.
> - Recoil changes the energy constraint itself. The reduced nuclear matrix element and spin sums set the overall normalisation.

> [!intuition] Why a three-body decay gives a continuous spectrum
> - The electron and neutrino can share the available kinetic energy in many ways while the daughter carries recoil.
> - Near the endpoint the neutrino has little available momentum and its phase space shrinks. Two-body alpha decay instead fixes a definite kinetic-energy split for each resolved daughter level.

> [!example] Separate Q value from alpha kinetic energy · 🔵 Extra beyond
> - If a heavy parent emits an alpha with daughter mass about $220\,\mathrm u$ and $Q=6.0$ MeV, the equal and opposite momenta divide the nonrelativistic kinetic energy inversely to the masses.
> - The alpha receives $Q(220/224)\simeq5.89$ MeV, and the daughter receives roughly $0.11$ MeV. An excited daughter subtracts its excitation energy from the kinetic budget before that split.

### Derive the link between a lifetime and a line width

<span class="scope-extra-book">extra · book</span> *Isolated unstable level observed through its decay products*

> [!proposition] Proposition · Width of an exponentially decaying level
> For an isolated level with exponential survival, the intrinsic line has full width at half maximum equal to the reduced Planck constant divided by the mean life.

> [!derivation]+ Derivation · Width of an exponentially decaying level
>
> **1. Transform the decaying amplitude to energy space.**
>
> If the probability for the prepared level to survive to time $t$ is $e^{-t/\tau}$, its *amplitude* has magnitude $e^{-t/(2\tau)}$. A level of energy $E_R$ accumulates phase $e^{-iE_Rt/\hbar}$. Prepare it at $t=0$ and analyse the amplitude at measured energy $E$ by a Fourier transform:
> $$
> A(E)\propto\int_0^\infty dt\,
>  e^{i(E-E_R)t/\hbar}e^{-t/(2\tau)}
> =\frac{1}{1/(2\tau)-i(E-E_R)/\hbar}.
> $$
>
> **2. Locate the half-height points.**
>
> - The positive real part of the denominator makes the upper-end term vanish. Taking its modulus squared gives a line proportional to $[(E-E_R)^2+(\hbar/2\tau)^2]^{-1}$.
> - At the peak the denominator equals $(\hbar/2\tau)^2$. To halve the peak height, double the denominator, which gives the two energies $E_R\pm\hbar/(2\tau)$.
> - Their separation is the full width $\Gamma=\hbar/\tau$. This argument fixes the factor of two that an uncertainty-principle estimate leaves ambiguous.
>
> **3. Derive partial widths and branching fractions.**
>
> - If two independent decay channels have short-time probabilities $\lambda_1dt$ and $\lambda_2dt$, survival over $dt$ is $1-(\lambda_1+\lambda_2)dt$ to first order.
> - Therefore $\tau^{-1}=\lambda_1+\lambda_2$ and $\Gamma=\Gamma_1+\Gamma_2$, with $\Gamma_i=\hbar\lambda_i$. The probability of eventually seeing channel 1 is the integral $\int_0^\infty\lambda_1 e^{-t/\tau}dt=\Gamma_1/\Gamma$.
> - Opening another channel broadens the intrinsic line and changes the first channel's branching fraction, even at fixed $\lambda_1$.

> [!example] Does the spectrometer resolve the lifetime? · 🔵 Extra beyond
> - For $\tau=10^{-12}$ s and $\hbar\simeq6.58\times10^{-16}$ eV s the intrinsic width is $6.58\times10^{-4}$ eV. An instrument with a $0.10$ eV response will mostly measure its own response width.
> - Equating that observed width to $\hbar/\tau$ would infer a much shorter lifetime. A timing measurement or a response fit is needed.

> [!derivation] Derivation
> An exponential over the relevant time interval and a slowly varying coupling to the decay channel are model inputs. Exact short-time and very late-time departures from exponential survival and interference among overlapping resonances are outside this line-shape derivation.

## Reactions, resonances and energetics

<span class="scope-extra-book">extra · book</span> *Krane chs. 6, 8–11, 13–14; Griffiths §6.2*

- A cross section multiplies incident flux and target number to set the event rate. Direct reactions preserve information about particular initial and final orbitals.
- A compound nucleus can redistribute the incident energy among many degrees of freedom before decaying.
- Near a single isolated resonance the reaction strength has Breit–Wigner form proportional to $\Gamma_{\rm in}\Gamma_{\rm out}/[(E-E_R)^2+\Gamma^2/4]$ where $\Gamma=\sum_i\Gamma_i$.
- An optical potential combines elastic scattering with absorption into other channels.

- Splitting a heavy nucleus can release energy because medium-mass fragments have greater total binding. Fusion of light nuclei can release energy for the same reason.
- Charged fusion has a Coulomb tunnelling barrier even when it is energetically favourable. In stars, the product of the thermal tail and the penetrability selects an energy window.
- Nuclear uncertainties in that window affect astrophysical reaction rates.


![[fig_np03_decay.png|650]]
*A parent population falls exponentially in time. Branching fractions divide its total rate among channels.*

> [!connection] Follow the same rate through different descriptions
> [[QM08 Quantum Tunnelling]] supplies the semiclassical barrier picture. [[NP07 Weak Interactions Mixing and Neutrinos]] explains why a short-range weak vertex enters beta decay. [[NP09 Nuclear Reactions Spectroscopy and Astrophysics]] uses branching ratios and threshold behaviour to constrain structure and reaction rates.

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
> - Q values test energetics. Selection rules and matrix elements determine transition strengths. A parent lifetime sums partial rates.
> - Resonances and tunnelling make rates sensitive to more than mass differences.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. Two decay channels have rates $2$ and $3\,\mathrm{s^{-1}}$. Find lifetime and branch to the first.
2. Find the $Q$ value for going from total incoming rest-energy $100$ MeV to outgoing $105$ MeV.

> [!solution]- Solutions
> 1. $\tau=1/5=0.20\,\mathrm s$ and branch $2/5=0.40$.
> 2. $Q=-5$ MeV. Fixed-target recoil generally raises the actual lab kinetic threshold above $5$ MeV.

### Guided problem · Get an allowed nuclear transition and a useful lifetime

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- A toy excited $2^+$ level decays to a $0^+$ ground state.
- An internal-conversion electron is emitted in one quarter as many decays as gamma photons of that transition, and the level's half-life is $2.0$ ns.
- Assume there are no other branches. Find the photon multipole and the two partial rates.

> [!solution]- Worked solution
> 1. Angular momentum conservation allows only $L=2$ and the even parity change selects electric quadrupole E2. Internal conversion provides a different way to transfer the same nuclear excitation energy.
> 2. The total rate is $\ln2/(2.0\times10^{-9}\mathrm s)=3.47\times10^8\,\mathrm{s^{-1}}$. If the conversion rate is $0.25\lambda_\gamma$, solve $1.25\lambda_\gamma=\lambda$. This gives $\lambda_\gamma\simeq2.77\times10^8$ and $\lambda_{\rm conv}\simeq0.693\times10^8\,\mathrm{s^{-1}}$.
> 3. A photon count estimates only the radiative partial rate after correcting the observing efficiency. A rate inferred from the total lifetime without accounting for conversion would overstate the reduced E2 radiation strength.
>
> **Final check.** The two partial rates must add to the total and the photon branch is $0.80$.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. A decay has branching fractions $0.75$ and $0.25$ and mean life $4$ ns. Find its two partial rates.
2. For an allowed $1^+\to1^+$ nuclear beta transition, must one of Fermi and Gamow–Teller vanish on angular-momentum grounds?
3. If instrumental broadening is negligible and the half-maximum points of a line are at $E_R\pm0.001$ eV, find the mean life.

> [!derivation]- Reasoning and checks
> 1. The total rate is $1/4=0.25\,\mathrm{ns}^{-1}$. Multiply by each fraction to get $0.1875$ and $0.0625\,\mathrm{ns}^{-1}$. The rates add to the inverse mean life.
> 2. Rank zero allows $1\to1$ and rank one also includes final $J=1$. Parity is unchanged. Both are possible on these criteria. Isospin, wavefunctions and couplings decide whether either matrix element vanishes.
> 3. The full width is $0.002$ eV. Dividing $\hbar=6.58\times10^{-16}$ eV s by this width gives $3.29\times10^{-13}$ s. Using the half width instead doubles the inferred lifetime.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Kenneth S. Krane - Introductory Nuclear Physics (1988).pdf|Krane]] chs. 6, 8–11, 13–14.
- [[D. J. Griffiths - Introduction to Elementary Particles, 2ed (2008).pdf|Griffiths]] §6.2, phase space and the golden rule.
- [[Brian Robert Martin, Graham Shaw - Nuclear and Particle Physics - An Introduction (2019).pdf|Martin & Shaw]] on radioactive decay and nuclear reactions.

