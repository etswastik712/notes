---
title: TH09 Microstates Macrostates and Multiplicity
aliases: [TH09, microstates and macrostates, multiplicity chapter, equal a priori probability chapter, counting chapter, statistical meaning of entropy]
subject: thermo
type: chapter
chapter: 9
part: IV
scope: [taught, extra-book, extra-beyond]
by: [lecture-notes, book, own-notes, arijit, arun, bhagwat]
status: draft
prereq: ["[[TH04 The Second Law Carnot Engines and Entropy]]", "[[TH06 From Kinetic Theory to Statistical Mechanics]]", "[[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]]"]
tags: [subject/thermo, type/chapter, taught, extra/book, extra/beyond, src/lecture-notes, src/book, src/own-notes, status/draft, quiz/thermo, quiz/th-tut1, quiz/th-background, quiz/th-tut3, src/arijit, src/arun, src/bhagwat]
---
# TH09 · Microstates, Macrostates and Multiplicity

◀ [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] · [[Thermodynamics and Statistical Mechanics - Course Map|Course Map]] · Part II begins: [[SM01 Probability Large Numbers and Information]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> <span class="scope-taught">taught · in syllabus where indicated</span>

> [!syllabus] Syllabus map: what is in the syllabus and what is extra in this chapter
> **TD2213 taught coverage** · [[TD2213 Taught Coverage|Instructor and concept index]]
> - **Arijit** · Phase space, microstates, statistics and Tutorial 3 counting. [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=24|post midsem thermo, pp. 24–28]]
> - **Arun** · Phase space, microstates, labelled boxes and particle statistics · Most probable distribution, Stirling and fixed-energy counting · Equiprobable shells, stars and bars and tagged-particle probabilities · Box and oscillator spectra, Boltzmann weights, partition function and heat exchange · Tutorial 3 Q2–3, MPD and fixed-energy distributions · Tutorial 4, unrestricted and constrained occupancy, marginals and Boltzmann entropy. [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=4|arun, pp. 4–7]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=8|arun, pp. 8–10]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=11|arun, pp. 11–13]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=13|arun, pp. 13–15]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=3|tutorials, p. 3]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=4|tutorials, pp. 4–7]]
> - **Bhagwat** · Tutorial 3 Q1, dice, independence and inclusion–exclusion · Tutorial 4, comparing Boltzmann and Gibbs entropies in a uniform shell. [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=3|tutorials, p. 3]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=5|tutorials, pp. 5–7]]
>
> 🟢 **In syllabus (taught)**: Tutorials 3–4 on probability and microstates, plus the earlier pointers. MIT 8.333 Lecture 4 ends by saying that statistical mechanics must justify the laws, with $S=k_B\ln g$ and $g=1$ at $T=0$ ([[97dcd8dee3d3301cd7c27745b17b10b5_MIT8_333F13_Lec4.pdf#page=5|L4 §I.J, p.5]]); and [[TD2213_Tutorial1.pdf#page=1|Tutorial 1, Q4]] ("if body A is losing heat to body B, entropy generation will always be positive") is the thermodynamic statement whose *microscopic reason* is §4 here.
>
> - Tutorial 4 works through unrestricted occupancy, constrained microstates and Gibbs entropy.
>
> 🟡 **Extra · book** (requested by the user on 2026-11-04: "elaborate more microstate/macrostate and related stuff"):
> - Koks, *Microstates, Entropy and Quanta* (2018): §1.1–1.4 (counting, the binomial and its Gaussian limit), §2.1–2.5 (states, microstates, phase-space cells, the **fundamental postulate**), §3.5 and §3.8 (temperature and entropy from counting), §5.1 (the Boltzmann distribution), §7.9 (particle statistics from counting configurations)
> - Schroeder, *An Introduction to Thermal Physics*: Ch. 2 (two-state systems, the Einstein solid, interacting systems, large systems, the ideal gas, entropy) and §3.1–3.2 (temperature, entropy and heat)
> - Reif, *Fundamentals of Statistical and Thermal Physics*: §2.1–2.4 (state, ensemble, **basic postulates**, probability calculations), §2.5, §3.3–3.4; Blundell and Blundell, *Concepts in Thermal Physics*, §4.3 (microstates and macrostates)
>
> 🔵 **Extra · beyond** (my additions, labelled): the exact tables of §3–§4 and the numbers (`scripts/th09_numbers.py`), the **random-exchange simulation** of §5, the **exact enumeration** that shows the Boltzmann, Fermi–Dirac and Bose–Einstein laws emerging from equal weights of microstates (§6), and the figures (`fig_th09a.py`, `fig_th09b.py`).

> [!key] After this chapter you can
> - define **microstate**, **macrostate** and **multiplicity** $\Omega$, and say which one a given measurement specifies,
> - state the **fundamental postulate** (equal a priori probabilities) with its justification and its limits, and turn it into $P(\text{macrostate})=\Omega(\text{macrostate})/\Omega_{\rm total}$,
> - count the microstates of a **two-state system**, an **Einstein solid** and an **ideal gas** and quote the numbers (e.g. $\binom{100}{50}=1.01\times10^{29}$; $2^{-100}=10^{-30}$),
> - show that two systems in contact settle at the macrostate of maximum $\Omega_A\Omega_B$, that this peak has relative width $\sim1/\sqrt N$, and **derive** $1/T=\partial S/\partial U$ and the entropy generation $\delta Q(1/T_B-1/T_A)>0$ from counting,
> - derive the **Boltzmann distribution** by the method of the most probable distribution, and see it (and the Fermi–Dirac and Bose–Einstein laws) emerge from exact enumeration,
> - say what is and is not random in the "approach to equilibrium", and why a *microstate* of an unlikely macrostate is no less probable than one of a likely macrostate.

> [!intuition] The one-sentence story
> Give every microstate the same probability and the second law becomes bookkeeping: the equilibrium macrostate is simply the one with overwhelmingly the most microstates, temperature is the exchange rate between energy and $\ln\Omega$, and "irreversibility" is the statement that a system leaves a rare macrostate for a common one for the same reason that a shaken box of coins ends with about half heads.

<!-- intuition-v1 -->
```mermaid
flowchart LR
  A["microstate:<br/>complete description"] --> B["macrostate:<br/>few variables"]
  B --> C["multiplicity Omega<br/>= number of microstates"]
  D["postulate: all microstates<br/>of an isolated system<br/>are equally likely"] --> E["P(macrostate)<br/>= Omega / Omega_tot"]
  C --> E
  E --> F["equilibrium = the peak,<br/>width ~ 1/sqrt(N)"]
  F --> G["S = k ln Omega;<br/>1/T = dS/dU"]
  G --> H["second law,<br/>entropy generation > 0"]
  E --> I["Boltzmann, FD, BE<br/>from counting"]
```
*Concept map: every box is a section (§1 microstates … §6 distributions).*

![[fig_th09a_macrostates.png]]
*Figure TH9.1. A: probability of the macrostate "fraction $f$ of heads" for $N=10,\ 10^2,\ 10^3,\ 10^4$ (each curve divided by its maximum). B: two Einstein solids ($N_A=300$, $N_B=200$, $q=100$ quanta): the probability of $q_A$ quanta in A (bars: exact; line: Gaussian of width $5.36$). C: $S_{\rm tot}/k_B=\ln\Omega_A\Omega_B$ against $q_A$. D: probability that a gas is within 1% or 5% of half-and-half against $N$ (lines: Gaussian limit $\operatorname{erf}(\delta\sqrt{2N})$; dots: exact binomial; the lines overshoot the dots at small $N$ because the window contains only a few integers).*

![[fig_th09b_dynamics.png]]
*Figure TH9.2. A: a simulation of the postulate in motion: $q_A(t)$ and $S_{\rm tot}/k_B$ for solids A (300 oscillators) and B (200) exchanging $q=100$ quanta at random, all quanta starting in A. B: histogram of $q_A$ after relaxation against the exact multiplicity. C: occupation of a single oscillator: simulation, exact counting and the Boltzmann (geometric) law. D: the fraction of particles in each level, averaged over *all* microstates with equal weight ($N=10,\ 30,\ 120$), against the Boltzmann distribution.*

## 1. Microstates and macrostates

> [!intuition] A seating plan versus a headcount
> The seating plan names every person’s chair. A headcount just gives the number at each table. Many different plans can have the same headcount.

### 1.1 Definitions
> [!definition] Definition
> - A **microstate** is a complete specification of the system at the finest level the physics allows: in quantum mechanics a single energy eigenstate $|i\rangle$ (all occupation numbers or quantum numbers given); in classical mechanics a point $(\mathbf q,\mathbf p)$ of phase space, or, once a cell size $h^{3N}$ is fixed, one cell of it ([[Phase Space]]).
> - A **macrostate** is a specification by a few **macroscopic variables** (energy, volume, number of particles, the magnetisation, the number of heads, how many molecules lie in the left half…) and contains every microstate consistent with those values ([[Microstate]], [[Macrostate]]).
> - The **multiplicity** $\Omega(M)$ of a macrostate $M$ is the number of microstates in it ([[Multiplicity]]). The word "state" alone, as Koks notes (§2.1, p. 83), means whichever of the two the context implies.

> [!example] Examples (recomputed)
> | system | microstate | macrostate | numbers |
> |---|---|---|---|
> | two dice | the ordered pair $(a,b)$ | the sum | $36$ microstates, $11$ macrostates; $\Omega(7)=6$, $\Omega(2)=\Omega(12)=1$ |
> | 4 coins | $\mathrm{hhth},\ldots$ | number of heads $k$ | $\Omega(k)=1,4,6,4,1$; 16 microstates, 5 macrostates |
> | 100 coins (Blundell Ex. 4.1) | which coins are heads | number of heads | $2^{100}=1.27\times10^{30}$ microstates, $101$ macrostates; $\Omega(50)=1.01\times10^{29}$ |
> | spin-½ paramagnet | each spin up or down | $N_\uparrow$ (equivalently the energy) | same counting as coins |
> | Einstein solid ($N$ oscillators, $q$ quanta) | the quanta on each oscillator | $q$ (the energy) | $\Omega=\binom{q+N-1}{q}$ |
> | ideal gas | positions and momenta (cells) | $U,V,N$ (or the number in the left half) | $\Omega\propto V^NU^{3N/2}$ |
> | a quantum system | an eigenstate of $\hat H$ | $E$ in a window $[E,E+\delta E]$ | $\Omega(E)$ |

### 1.2 Which description is "the" macrostate depends on what you measure
- The macrostate is *not* a property of the system but of the **questions you ask**.
- Two shaken coins: the outcomes "both heads", "both tails", "one of each" are three macrostates (probabilities $\tfrac14,\tfrac14,\tfrac12$) of four microstates (Koks §2.1).
- If you cannot tell coin 1 from coin 2, the macrostate "one of each" is a single observable fact, but the microstates $\mathrm{ht}$ and $\mathrm{th}$ are still two.
- A six-molecule water–ink mixture in one dimension (Koks §2.1, Fig. 2.1) has $3!\times3!=36$ microstates (the three ink molecules permuted among themselves, and the three water molecules among themselves), yet only one macrostate "left half: ink, right half: water".
- Coarsening the macrostate (e.g. "the ink is somewhere in the glass") merges macrostates and raises $\Omega$; the **entropy $S=k_B\ln\Omega$ is the entropy of a chosen macrostate** (§4 and SM06 §2: "entropy depends on what you can distinguish").

### 1.3 Accessible states and the isolated system
- For an **isolated** system with energy fixed to a window $E\le E_i\le E+\delta E$ (volume and particle number fixed), the **accessible** microstates are those in that window; $\Omega(E,V,N)$ counts them ([[Accessible States]], [[Microcanonical Ensemble]]).
- For a macroscopic system the answer depends negligibly on $\delta E$ because $\Omega$ grows so fast with $E$ that $\ln\Omega$ is insensitive to the width (Koks §2.5, Reif §2.5; SM02 §4).
- Constraints (a wall that does not conduct heat or move, a conserved quantity) *remove* microstates from the accessible set; removing a constraint *adds* microstates: that is the origin of spontaneous change (§4).

> [!example] Worked example · Why a central macrostate outnumbers an extreme one
> <span class="scope-extra-beyond">extra · beyond</span>
>
> Toss four independent distinguishable fair coins and record only the number $n$ of heads. Every ordered history has probability $1/16$.
>
> **1.** For $n=2$, choose its two head positions. There are $4\times3/2=6$ choices; the division removes exchanging the two selected positions. For $n=4$ there is only one.
>
> **2.** The middle macrostate has probability $6/16$ and the extreme one $1/16$. Their Boltzmann entropy difference is $k_B\ln6$ on this finite state space.
>
> **3.** The enhancement came from counting compatible histories. If the individual histories have different probabilities, the count alone no longer determines their probability ratio.

## 2. The fundamental postulate

> [!postulate] Postulate of equal a priori probabilities (Reif §2.3, p. 58; Koks §2.1, p. 85)
> *An isolated system in equilibrium is equally likely to be found in any of its accessible microstates.* ([[Fundamental Postulate of Statistical Mechanics]])

**Consequence (the whole of the machinery).** If a macrostate $M$ contains $\Omega(M)$ of the $\Omega_{\rm tot}$ accessible microstates,
$$\boxed{\ P(M)=\frac{\Omega(M)}{\Omega_{\rm tot}}\ }.$$
Probability becomes counting. The equilibrium macrostate is the one with the largest multiplicity (§3–§4), and when $\Omega$ is astronomically peaked, it is the only macrostate ever seen.

- **What the postulate does *not* say** (Koks, p. 86).
- It does not say that the system jumps to any other microstate with equal probability in the next second; a fly released at a corner of a room takes time to reach a far corner, yet after a few minutes it is equally likely to be anywhere.
- The postulate is about the *long-time (or ensemble) distribution*, not the rate; "relaxation time" can be microseconds or centuries (Reif §2.3).

**Why it is reasonable** (four arguments, increasing in strength; none is a proof):
1. **No state is favoured.** Nothing in the laws of mechanics prefers one accessible microstate over another (Reif).
2. **Stationarity.** By Liouville's theorem (the density in phase space is conserved along the flow), a uniform distribution over the accessible region stays uniform for ever, so it is a possible equilibrium ([[Liouville's Theorem]]; SM02 §2). In quantum mechanics the analogue is that $\hat\rho=\Pi_{E,\delta E}/\Omega$ commutes with $\hat H$ (SM08 §2); Reif adds that the amplitudes must also have random phases.
3. **Ergodicity.** If the trajectory visits all accessible states with equal frequency, the time average equals the uniform average ([[Ergodic Hypothesis]]; SM02 §3, with the cat map and the Maxwell distribution derived from the hypersphere). Proven only for special systems.
4. **Maximum ignorance.** Among all distributions on the accessible states, the uniform one has the largest Shannon entropy, i.e. is the least biased ([[Maximum Entropy Principle]]; SM01 §7.4).

**Where it can fail:** systems with additional conserved quantities (integrable systems), glasses, systems that have not equilibrated, and any system that is not isolated (then the relevant distribution is canonical, §6, SM03).

## 3. Counting that can be done by hand

> [!intuition] Count assignments before comparing their probabilities
> In three coin flips, two heads has three ordered realisations while all heads has one. The same counting principle applies to particle levels.

### 3.1 The two-state system (coins, spins)
$N$ two-state objects (coins; spin-½ magnets in a field; up/down) have $2^N$ microstates and $\Omega(N,k)=\binom Nk$ macrostates "k up". For $N=10$: $1,10,45,120,210,252,210,\ldots$; for $N=100$: $\Omega(50)=1.0089\times10^{29}$ out of $1.2677\times10^{30}$, so $P(50)=0.0796$; **no single macrostate is probable**, but a *band* is. With Stirling's formula (SM01 §5), writing $f=k/N$:
$$\ln\Omega=N\Big[-f\ln f-(1-f)\ln(1-f)\Big]-\tfrac12\ln(2\pi Nf(1-f)),\qquad\frac{S}{Nk_B}=-f\ln f-(1-f)\ln(1-f).$$
It peaks at $f=\tfrac12$ with $\ln\Omega_{\max}\simeq N\ln2$ and, expanding about the peak, $\Omega(f)\propto\exp[-2N(f-\tfrac12)^2]$, a Gaussian of standard deviation $\sigma_k=\sqrt N/2$ in $k$, i.e. **relative width $1/\sqrt N$ in $f$**.

> [!example] How sharp is the macrostate? (recomputed; Fig. TH9.1A, D)
> | $N$ | $\sigma_k=\sqrt N/2$ | $P(k=N/2)$ | $P(\lvert f-\tfrac12\rvert\le0.01)$ | $P(\lvert f-\tfrac12\rvert\le0.05)$ |
> |---|---|---|---|---|
> | 10 | 1.58 | 0.2461 | 0.2461 | 0.2461 |
> | 100 | 5.00 | 0.0796 | 0.2357 | 0.7288 |
> | 1000 | 15.8 | 0.0252 | 0.4933 | 0.9986 |
> | 10 000 | 50.0 | 0.0080 | 0.9556 | 1.0000 |
>
> The probability of the *single* most probable macrostate falls like $1/\sqrt N$ (more outcomes), while the probability of "within $1\%$ of it" rises to 1 like $\operatorname{erf}(0.01\sqrt{2N})$.
>
> For $N=100$: $P(k\ge60)=0.0284$,
>
> $$
> \begin{aligned}
> P(k=100)&=2^{-100}\\
> &=7.9\times10^{-31}
> \end{aligned}.
> $$

*Energy as the macrostate.* In a field $B$ each spin has energy $\mp\mu B$, so $U=-(N_\uparrow-N_\downarrow)\mu B$ and the energy macrostate is the same as the count of up spins: $S(U)=k_B\ln\binom N{N_\uparrow}$, and $1/T=\partial S/\partial U$ (§4) gives $kT=2\mu B/\ln\frac{N_\uparrow}{N_\downarrow}$. (Derivation: $N_\uparrow=\tfrac12(N-U/\mu B)$, so $\partial S/\partial U=k_B\ln\frac{N_\downarrow}{N_\uparrow}\cdot\frac{-1}{2\mu B}$, using $\mathrm d\ln\binom Nn/\mathrm dn=\ln\frac{N-n}{n}$.) More up spins than down (the low-energy, aligned majority) gives $T>0$; $N_\uparrow<N/2$ means $U>0$ and $T<0$ (SM02 §5; [[Negative Temperature]]).

### 3.2 The Einstein solid
A solid of $N$ oscillators sharing $q$ indistinguishable quanta of energy $\varepsilon$ has
$$\Omega(N,q)=\binom{q+N-1}{q}\qquad(\text{"stars and bars": }q\text{ quanta and }N-1\text{ dividers}).$$
For $N=3$: $q=0,1,2,\dots,6$ give $\Omega=1,3,6,10,15,21,28$ ([[Einstein Solid]]; Schroeder §2.2, p. 53). For large $N,\ q$, Stirling gives
$$\frac{S}{Nk_B}=(1+r)\ln(1+r)-r\ln r,\qquad r=\frac qN,$$
and $\frac1T=\frac{\partial S}{\partial U}=\frac1{\varepsilon}\frac{\partial S}{\partial q}=\frac{k_B}{\varepsilon}\ln\frac{q+N}{q}$, so $\ k_BT/\varepsilon=1/\ln(1+1/r)$; the energy $U=q\varepsilon=N\varepsilon/(e^{\varepsilon/kT}-1)$ and the heat capacity are the Einstein formulas of SM03 §4.3.

> [!example] The temperature scale of a solid (recomputed)
> | $q/N$ | 0.1 | 0.5 | 1 | 2 | 5 |
> |---|---|---|---|---|---|
> | $k_BT/\varepsilon=1/\ln(1+1/r)$ | 0.417 | 0.910 | 1.443 | 2.466 | 5.485 |
> | $C/Nk_B=x^2e^x/(e^x-1)^2$, $x=\varepsilon/kT$ | 0.633 | 0.905 | 0.961 | 0.986 | 0.997 |
> | $S/Nk_B$ | 0.335 | 0.955 | 1.386 | 1.910 | 2.703 |
>
> $C\to Nk_B$ (Dulong–Petit per mode) when $kT\gg\varepsilon$ and $S$ grows only logarithmically in $U$: $S\to Nk_B\ln(eq/N)$ ($2.61$ against the exact $2.70$ at $q/N=5$). At low $T$ the heat capacity falls: *the heat capacity is a statement about how fast $\ln\Omega$ grows with energy.*

### 3.3 The ideal gas
Each of the $N$ molecules can be anywhere in $V$: dividing $V$ into cells of volume $v_0$ gives $(V/v_0)^N$ positional microstates, so $\Omega\propto V^N$.

The momenta must satisfy $\sum p_i^2/2m=U$, a sphere of radius $\sqrt{2mU}$ in $3N$-dimensional momentum space whose surface scales as $U^{(3N-1)/2}$, so $\Omega\propto U^{3N/2}$.

With cells $h^{3N}$ and the factor $1/N!$ for identical particles (Gibbs, SM02 §7; SM08 §5.1):
$$\Omega(U,V,N)=f(N)\,V^N\,U^{3N/2}\quad\Longrightarrow\quad\Delta S=Nk_B\ln\frac{V_2}{V_1}+\tfrac32Nk_B\ln\frac{U_2}{U_1}.$$
(Koks §2.3–2.5, Schroeder §2.5, p. 68; the full Sackur–Tetrode entropy, with all constants, is SM02 §6.) For one mole, doubling $V$ gives $\Delta S=R\ln2=5.763$ J K$^{-1}$ and doubling $T$ at constant $V$ gives $\tfrac32R\ln2=8.645$ J K$^{-1}$.

> [!example] A gas in a box (recomputed)
> *All $N$ molecules in the left half:* $P=2^{-N}$: $10^{-30.1}$ ($N=100$), $10^{-90.3}$ ($N=300$), $10^{-301.0}$ ($N=1000$), $10^{-1.8\times10^{23}}$ for a mole. If a box of $100$ molecules is examined every picosecond, the expected wait to see them all on one side is about $2^{100}\times10^{-12}\ \mathrm s=1.3\times10^{18}$ s $\approx3$ ages of the universe (Kac's lemma, SM02 §2.3); at $N=300$ it is $\approx5\times10^{60}$ times the age of the universe.
> *A one-part-in-$10^9$ imbalance.* For one mole, $P(\text{left fraction}>\tfrac12+10^{-9})\approx\exp(-2N\delta^2)=\exp(-1.2\times10^6)$: the fluctuations are $\sim N^{-1/2}\sim10^{-12}$, so a macroscopic imbalance is not "rare", it is *absent*.

## 4. Two systems in contact: the second law as counting

> [!intuition] A heat transfer changes both multiplicities
> Passing a quantum to one solid increases its number of arrangements and reduces the donor’s. Compare the product. The favoured energy split is where that product is largest.

### 4.1 The multiplicity of the combined system
- Let two systems A and B exchange energy only with each other, the pair isolated with total energy $U$. A macrostate of the pair is specified by $U_A$ (then $U_B=U-U_A$).
- The microstates of the pair with that split number $\Omega_A(U_A)\Omega_B(U-U_A)$ (any microstate of A with any of B), and the total is

  $$
  \Omega_{\rm tot}=\sum_{U_A}\Omega_A\Omega_B.
  $$
- By the postulate $P(U_A)=\Omega_A(U_A)\Omega_B(U-U_A)/\Omega_{\rm tot}$.

> [!example] The smallest example (recomputed, Schroeder §2.3)
> $N_A=N_B=3$, $q=6$: $\Omega_{\rm tot}=\binom{11}{6}=462$.
> | $q_A$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
> |---|---|---|---|---|---|---|---|
> | $\Omega_A$ | 1 | 3 | 6 | 10 | 15 | 21 | 28 |
> | $\Omega_B$ | 28 | 21 | 15 | 10 | 6 | 3 | 1 |
> | $\Omega_A\Omega_B$ | 28 | 63 | 90 | 100 | 90 | 63 | 28 |
> | $P(q_A)$ | 0.061 | 0.136 | 0.195 | **0.217** | 0.195 | 0.136 | 0.061 |
>
> Even here the even split is the most probable, but only by a factor $3.6$ over "all in one".

> [!example] A larger example: $N_A=300$, $N_B=200$, $q=100$ (recomputed; Fig. TH9.1B, C)
> $\ln\Omega_{\rm tot}=267.02$. **Peak at $q_A=60=qN_A/(N_A+N_B)$** (energy shared in proportion to size), $P(\text{peak})=0.0741$, $\ln\Omega(\text{peak})=264.42$ ($S/k_B$). Width $\sigma=5.36$; $P(|q_A-60|\le5)=0.695$, $P(\le10)=0.950$. The extremes: $P(q_A=80)=4.0\times10^{-5}$ ($S/k_B=256.9$) and $P(q_A=100)=1.8\times10^{-20}$ ($S/k_B=221.6$). The ratio $e^{(264.4-221.6)}=e^{42.8}$ says: *the state with all energy in A is $4\times10^{18}$ times rarer than the peak* even for 500 oscillators.
> **Sharpness grows with size**: for $N_A=N_B=N$, $q=2N$: $\sigma/\langle q_A\rangle=0.309,\ 0.0998,\ 0.0316,\ 0.0100$ for $N=10,\ 10^2,\ 10^3,\ 10^4$, i.e. $\approx1/\sqrt N$ (the number of microstates multiplies; the *relative* spread shrinks). For $N\sim10^{23}$ it is $\sim10^{-12}$.

### 4.2 Temperature from counting
The peak of $\Omega_A(U_A)\Omega_B(U-U_A)$, i.e. of $\ln\Omega_A+\ln\Omega_B=(S_A+S_B)/k_B$, satisfies
$$\frac{\partial S_A}{\partial U_A}=\frac{\partial S_B}{\partial U_B}\qquad\Longrightarrow\qquad\boxed{\ \frac1T\equiv\frac{\partial S}{\partial U}\Big|_{V,N}\ }$$
- with $S=k_B\ln\Omega$ ([[Boltzmann Entropy]], [[Statistical Entropy]]; Koks §3.5, Schroeder §3.1).
- Two bodies at equilibrium therefore have equal $\partial S/\partial U$, which we *call* $1/T$: the zeroth law (TH01 §2) is a consequence of counting, and the thermodynamic entropy of TH04 (with $\mathrm dS=\delta Q_{\rm rev}/T$) agrees with $k_B\ln\Omega$ up to a constant.
- In the same way, exchange of volume gives $\partial S/\partial V=P/T$ (mechanical equilibrium) and exchange of particles gives $\partial S/\partial N=-\mu/T$ (diffusive equilibrium): the three equilibrium conditions of TH05 §2.
- Because $\Omega$ multiplies for independent parts, $S$ **adds**; this is why the logarithm is the right measure.

### 4.3 Heat flow and entropy generation: Tutorial 1, Q4 from first principles
> [!example] Entropy generated when A at $T_A$ loses heat to B at $T_B$ (microscopic version)
> Move $\delta U$ from A to B. Then $\delta\ln\Omega_{\rm tot}=\delta\ln\Omega_A+\delta\ln\Omega_B=-\frac{\delta U}{k_BT_A}+\frac{\delta U}{k_BT_B}$, hence
> $$\delta S_{\rm gen}=k_B\,\delta\ln\Omega_{\rm tot}=\delta U\Big(\frac1{T_B}-\frac1{T_A}\Big)>0\quad\text{if }T_A>T_B,$$
> exactly the expression of TH08 §2.
>
> **What the counting adds:** the heat flows from A to B *because the pair has more microstates afterwards* (more positive $\delta\ln\Omega$), which is also why $T_A>T_B$ means "A has the smaller $\partial S/\partial U$".
>
> Heat flowing from B to A would **decrease** $\ln\Omega_{\rm tot}$: it is not forbidden by any force or law of motion; it is merely improbable by a factor $e^{\Delta S/k}$.
> - *Numbers (Fig. TH9.1B, with the solids of §4.1).* At $q_A=80$ (A holds 80 of the 100 quanta): $k_BT_A/\varepsilon=1/\ln(1+300/80)=0.642$ and $k_BT_B/\varepsilon=1/\ln(1+200/20)=0.417$, so A is hotter.
> - Passing one quantum from A to B raises $S/k_B$ by $1/(k_BT_B/\varepsilon)-1/(k_BT_A/\varepsilon)=2.398-1.558=0.840$ (continuum slopes) against the exact finite-difference $\ln\Omega(79)-\ln\Omega(80)=0.794$ (the slopes are evaluated at the end point, not the mid-point).
> - At the peak $q_A=60$ the two temperatures coincide: $k_BT_A=k_BT_B=0.558\,\varepsilon$ and the entropy is stationary.

### 4.4 Why this *is* the second law
- Immediately after a constraint is lifted (a partition removed, a thermal contact made), the system is in some macrostate of tiny multiplicity compared with the one it can now reach; all microstates being equally likely, it moves, in effect, to the macrostate that contains almost all of them.
- The entropy $k_B\ln\Omega$ therefore increases to its maximum.
- **The second law is not a force: it is a probability statement** whose reliability grows as $e^{N}$ (Koks §3.8: "the odds are overwhelmingly likely").
- The $1/\sqrt N$ width is the quantitative content of "thermodynamic fluctuations are negligible".
- For small systems (a nanoparticle, 100 molecules) the probability of seeing entropy *decrease* is not negligible, which is the subject of fluctuation theorems (SM31, planned); and the problem of why the microscopic laws, which are time-reversible, give this one-way behaviour is treated in SM04 §7 (Loschmidt, Zermelo, the Kac ring) and SM06 §7 (the Past Hypothesis).

## 5. The postulate in motion: a simulation

The solids A (300 oscillators) and B (200 oscillators) share $q=100$ quanta, all initially in A. *Rule:* at each step pick two oscillators $i,j$ uniformly at random from the 500; if $i$ holds a quantum, move one to $j$.

The proposal $i\to j$ and its reverse $j\to i$ have the same probability $1/N^2$, so the chain obeys **detailed balance with equal weights**: its stationary distribution is uniform over all $\binom{599}{100}$ microstates, which is the postulate (the rule is chosen to realise it; the rule does *not* mimic physical dynamics).

Result (seed 20261104; 600 000 steps; Fig. TH9.2):
- $q_A(t)$ falls from 100 to $94$ after 100 steps and to $67$ after 1000 steps (then wanders about 60: $68$ at $10^4$, $53$ at $10^5$ steps); $S_{\rm tot}/k_B$ rises from $221.6$ to $263.6$ by step 1000 and fluctuates about $263.98$ thereafter. **No force drives it; there are simply far more microstates on the far side** (Fig. TH9.2A).
- After 40 000 steps, $\langle q_A\rangle=59.87$ (exact 60) and $\sigma=5.10$ (exact $5.36$; the $5\%$ shortfall is the finite run with strongly correlated successive samples, not a bias of the rule). The histogram of 28 000 samples matches the exact multiplicity to within $0.0053$ in probability, with exact peak value $0.0741$ (Fig. TH9.2B).
- **One oscillator:** $P(n=0,1,2,3)=0.8331,\ 0.1392,\ 0.0232,\ 0.0038$ in the simulation, $0.8331,\ 0.1393,\ 0.0231,\ 0.0038$ from the exact counting $\binom{q-n+N-2}{q-n}/\binom{q+N-1}{q}$, and $(1-r)r^n$ with $r=\tfrac16$ (the Boltzmann form) $=0.8333,\ 0.1389,\ 0.0231,\ 0.0039$ (Fig. TH9.2C): *counting alone produces an exponential law*; §6 explains why.

## 6. The Boltzmann, Fermi–Dirac and Bose–Einstein laws from counting

> [!intuition] The energy budget changes the relative weight of states
> - Putting energy into one particle leaves less for the rest. How quickly the bath loses possible arrangements controls how fast the Boltzmann weight falls.
> - Quantum statistics additionally changes which occupations are allowed.

### 6.1 Most probable distribution (Boltzmann's derivation; Koks §5.1 and §7.9, Reif Ch. 6 preliminaries)
Let $N$ weakly interacting, *distinguishable* particles (localised oscillators or spins) occupy levels $\varepsilon_i$ of degeneracy $g_i$, with $N_i$ in level $i$. The macrostate is $\{N_i\}$ with $\sum N_i=N$, $\sum N_i\varepsilon_i=E$. Its multiplicity is
$$W(\{N_i\})=\frac{N!}{\prod_iN_i!}\prod_ig_i^{N_i}\quad\text{(choose which particles go to which level, and which of the }g_i\text{ states).}$$
Maximise $\ln W\simeq N\ln N-\sum_i[N_i\ln N_i-N_i-N_i\ln g_i]$ with Lagrange multipliers $\alpha,\beta$ for the two constraints:
$$
\begin{aligned}
\frac{\partial}{\partial N_i}\Big[\ln W-\alpha\sum_jN_j-\beta\sum_jN_j\varepsilon_j\Big]&=-\ln\frac{N_i}{g_i}-\alpha-\beta\varepsilon_i\\
&=0\ \Longrightarrow\ \boxed{N_i=g_i\,e^{-\alpha}\,e^{-\beta\varepsilon_i}}.
\end{aligned}
$$
- The multiplier $\beta$ is identified as $1/k_BT$ by comparing $\delta S=k_B\delta\ln W=\beta k_B\,\delta E$ at fixed $N$ with $\delta S=\delta E/T$ (§4.2).
- $e^{-\alpha}=N/Z$ with $Z=\sum_ig_ie^{-\beta\varepsilon_i}$ the partition function ([[Method of the Most Probable Distribution]], [[Boltzmann Distribution]]; SM03 §1).
- *Is the most probable distribution the typical one?* Yes when $W$ is sharply peaked (it is: $\ln W_{\max}$ of order $N$, width of order $\sqrt N$ in each $N_i$, the same Gaussian mechanism as in §3.1).
- The numerical check below tests this directly.

> [!example] An exact enumeration (recomputed; Fig. TH9.2D)
> Levels $\varepsilon=0,1,2,3,4$ (non-degenerate), total energy $E=N\varepsilon_1$ (mean energy $1$). Boltzmann with $\beta=0.5661$ predicts the fractions $(0.4594,\ 0.2608,\ 0.1481,\ 0.0841,\ 0.0477)$. Enumerate **every** occupancy vector, weight it by $N!/\prod N_i!$ (the number of microstates), and average:
> | $N$ | vectors | microstates | most probable vector $N_i/N$ | max $\lvert\bar N_i/N-\text{Boltzmann}\rvert$ |
> |---|---|---|---|---|
> | 10 | 23 | $7.2\times10^4$ | (0.40, 0.30, 0.20, 0.10, 0) | 0.0145 |
> | 30 | 297 | $2.0\times10^{16}$ | (0.467, 0.233, 0.167, 0.100, 0.033) | 0.0047 |
> | 60 | 1906 | $4.6\times10^{33}$ | (0.467, 0.250, 0.150, 0.083, 0.050) | 0.0023 |
> | 120 | 13 561 | $3.4\times10^{68}$ | (0.458, 0.267, 0.142, 0.083, 0.050) | 0.0012 |
>
> The deviation falls as $1/N$. *Equal weights for microstates, the postulate, alone deliver the Boltzmann law.*

### 6.2 Indistinguishable particles: Fermi–Dirac and Bose–Einstein
For indistinguishable particles the number of ways to put $n_i$ particles in the $g_i$ states of level $i$ is $\binom{g_i}{n_i}$ (**fermions**: at most one per state) or $\binom{n_i+g_i-1}{n_i}$ (**bosons**: any number), and $W=\prod_i(\text{these})$ (SM08 §4.2). The same Lagrange maximisation gives
$$\frac{n_i}{g_i}=\frac{1}{e^{\alpha+\beta\varepsilon_i}+1}\ \ (\text{FD}),\qquad\frac{n_i}{g_i}=\frac1{e^{\alpha+\beta\varepsilon_i}-1}\ \ (\text{BE}),\qquad\frac{n_i}{g_i}\to e^{-\alpha-\beta\varepsilon_i}\ \ (\text{MB, }n_i\ll g_i)$$
([[Fermi-Dirac Distribution]], [[Bose-Einstein Distribution]]). **Exact enumeration** (recomputed): 6 levels $\varepsilon=0,1,\dots,5$, each with $g$ states, $N=2g$ particles and total energy $E=3g$ (mean energy $1.5$ per particle): $g=8,\ 16,\ 32$ gives $N=16,\ 32,\ 64$ and $E=24,\ 48,\ 96$. Averaging $n_i/g$ over all microstates with equal weight and comparing with the FD/BE formulae at the $(\alpha,\beta)$ that fit $N,E$ gives maximum deviations:

| $g$ (system size) | 8 | 16 | 32 |
|---|---|---|---|
| Fermi–Dirac | 0.0063 | 0.0031 | 0.0015 |
| Bose–Einstein | 0.0302 | 0.0150 | 0.0075 |

each halving as the system doubles ($1/N$ convergence): the quantum distributions, too, are what equal weights produce in the thermodynamic limit.

## 7. Pitfalls and how to think about them
> [!pitfall] Seven traps
> 1. **Every microstate is equally (un)likely.** A specific sequence of 100 coins with all heads has probability $2^{-100}$, *the same as any other specific sequence*. The macrostate "100 heads" is improbable because it has **one** microstate; "50 heads" is probable because it has $10^{29}$. "All quanta in A" in §4.1 is rare for the same reason.
> 2. **Macrostate is defined by what you measure** (§1.2); change the question, change $\Omega$ and $S$. Entropy "of the system" always carries an unstated macrostate definition.
> 3. **Not "disorder".** The multiplicity counts accessible microstates; "disorder" is a picture, not a definition. A crystal freezing from a melt lowers the system's entropy (the surroundings gain more through the latent heat, TH08 §1), and hard spheres at high density order into a lattice because that *increases* the free volume per sphere and hence $\Omega$ (recalled).
> 4. **$\Omega$ depends on the cell size** (classical): $S$ is defined up to an additive constant; only $\Delta S$ is meaningful until $h$ (and $N!$ for identical particles) is imposed (SM02 §7–8, SM08).
> 5. **The postulate is for isolated systems.** For a system in contact with a bath, microstates of the system alone are *not* equally likely: they carry the Boltzmann weight (SM03).
> 6. **Probability of a macrostate $\ne$ rate.** The postulate says nothing about how fast equilibrium is reached (§2).
> 7. **Small systems fluctuate.** $1/\sqrt N$ is only small when $N$ is large: 100 molecules in a box spend a visible fraction of time in the $55:45$ states (Fig. TH9.1D).

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: Why equilibrium is overwhelmingly likely: multiplicity and entropy
> Two Einstein solids exchange q_tot quanta of energy.
>
> ![[sm_multiplicity.png|720]]
>
> **Try:** With N_A = N_B and q_tot = 100: peak at q_A = 50. Grow N to 300: the relative width shrinks ~1/√N. Make N_A larger than N_B: the energy is shared in proportion to the sizes (equal temperatures).
>
> [▶ Open the tool in your browser](../Assets/interactive/sm_multiplicity.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/sm_multiplicity.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

## TD2213 Tutorial 4: counting with and without an energy constraint
<span class="scope-taught">taught</span> *Arun for occupancy and marginal counting · Bhagwat for the Gibbs-entropy comparison · [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=4|Tutorial 4, p. 4]], [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=5|Tutorial 4, p. 5]], [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=6|Tutorial 4, p. 6]] and [[physics/thermodynamics-stat-mech/lecture-notes-slides/tutorials.pdf#page=7|Tutorial 4, p. 7]] · questions in the notebook export, counts recomputed*

> [!intuition] Choose the counting rule by checking the constraint
> - Without a fixed energy, each labelled particle has a full menu of levels. With five quanta shared across everyone, each choice shrinks the remaining budget.
> - That is why Tutorial 4 changes from a simple power to a sum over allowed occupation vectors.

### Questions 1–2: unrestricted occupancy

- With $N$ labelled particles and $M$ equally accessible levels, each particle independently chooses a level and $W_{\rm total}=M^N$.
- The occupation vector has weight $N!/\prod_j n_j!$. Moving one particle from a level with occupation $a$ to one with $b$ multiplies the weight by $a/(b+1)$.
- Therefore any maximiser has occupations differing by at most one. All examples here have $M\mid N$.

| $N$ | $M$ | Occupation per level | $W_{\rm total}$ | $W_{\rm MPD}$ | $k_B\ln W_{\rm MPD}$ (J/K) |
|---:|---:|---:|---:|---:|---:|
| 10 | 2 | 5 | $2^{10}$ | 252 | $7.634\times10^{-23}$ |
| 20 | 2 | 10 | $2^{20}$ | 184756 | $1.674\times10^{-22}$ |
| 40 | 2 | 20 | $2^{40}$ | 137846528820 | $3.541\times10^{-22}$ |
| 40 | 4 | 10 | $4^{40}$ | $4.7054\times10^{21}$ | $6.890\times10^{-22}$ |
| 40 | 8 | 5 | $8^{40}$ | $1.8976\times10^{31}$ | $9.944\times10^{-22}$ |

> [!verify] Entropy of the most probable macrostate
> - The notebook's two-level $N=40$ calculation uses $\ln W_{\rm MPD}\simeq26.6$. The exact multiplicity gives $25.6494$.
> - The corresponding full equiprobable ensemble has entropy $k_BN\ln M$. These two entropies have the same leading extensive term at fixed $M$ as $N$ grows.

> [!example] Lecture comparison: keep the particle count fixed and open a third level
> - The [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=9|notebook, p. 9]] separately uses $N=10,30,60$ for two unrestricted levels.
> - The log multiplicities at the most probable split are $5.529$, $18.860$ and $39.312$, respectively. For $N=60$, opening a third level changes the most probable occupation from $(30,30)$ to $(20,20,20)$.
> - Thus $S_{\rm MPD}/k_B$ rises from $\ln\binom{60}{30}=39.312$ to $\ln[60!/(20!)^3]=61.621$. For the full ensembles the comparison is instead $60\ln 2$ versus $60\ln 3$.

### Question 3: total energy fixed at five quanta

- Write each occupation as $(n_0,\dots,n_4)$, with $\sum n_j=N$ and $\sum jn_j=5$. The table below lists the occupied *positive* levels as partitions of 5, with the remaining particles at level 0.
- Each column gives $N!/\prod_jn_j!$. A dash denotes a partition that requires more particles than are available.

| Positive levels | $N=2$ | $N=4$ | $N=6$ |
|---|---:|---:|---:|
| $4+1$ | 2 | 12 | 30 |
| $3+2$ | 2 | 12 | 30 |
| $3+1+1$ | — | 12 | 60 |
| $2+2+1$ | — | 12 | 60 |
| $2+1+1+1$ | — | 4 | 60 |
| $1+1+1+1+1$ | — | — | 6 |
| **Total** | **4** | **52** | **246** |

For a randomly selected particle,

$$
p_j=\sum_\alpha W_\alpha n_{j,\alpha}/(N W_{\rm total}).
$$

Each row below gives the numerator vector and its common denominator.

| $N$ | $(p_0,p_1,p_2,p_3,p_4)$ | $S_B=S_G$ (J/K) |
|---:|---|---:|
| 2 | $(0,2,2,2,2)/8$ | $1.914\times10^{-23}$ |
| 4 | $(72,60,40,24,12)/208$ | $5.455\times10^{-23}$ |
| 6 | $(726,420,210,90,30)/1476$ | $7.601\times10^{-23}$ |

![[fig_th09_fixed_energy.png]]

*Figure TH9.3. The same five quanta are spread over two, four or six labelled particles. Increasing the particle count makes level zero more likely for a tagged particle, while its mean energy falls from $5/2$ to $5/6$ of a quantum. Bars use exact enumeration. 🔵 Extra · beyond. The figure visualises the taught question.*

- The probabilities sum to 1 and $\sum_j jp_j=5/N$.
- All $W_{\rm total}$ microstates in the fixed-energy shell have probability $1/W_{\rm total}$, so the Gibbs sum gives exactly $k_B\ln W_{\rm total}$, equal to the Boltzmann entropy of that shell.
- The fixed-energy constraint couples particles: for $N=2$, a particle at level 1 forces the other to level 4.
- Adding a particle in level 0 preserves each previous assignment and makes new assignments possible, which explains the increase in entropy here.
- Compare [[SM02 Phase Space Liouville and the Microcanonical Ensemble]] and the [multiplicity visualisation](../Assets/interactive/sm_multiplicity.html) above.

### Arun’s lecture examples: energy exchange and the finite bath
<span class="scope-taught">taught</span> *[[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=11|Arun, pp. 11–15]]* · <span class="scope-extra-beyond">extra · beyond</span> *exact checks and the unrestricted shell count*

[[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=11|Arun notebook, p. 11]], [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=12|Arun notebook, p. 12]], [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=13|Arun notebook, p. 13]] and [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=15|Arun notebook, p. 15]] extend the same argument. With $N$ labelled oscillators and $q$ quanta, a tagged oscillator at level $j$ leaves $q-j$ quanta for $N-1$ oscillators. Thus
$$p_j=\frac{\binom{q-j+N-2}{N-2}}{\binom{q+N-1}{N-1}}\qquad (0\le j\le q,\ N\ge2).$$
For $N=9$ and $q=7$, the total is $\binom{15}{7}=6435$. The canonical exponential comes from expanding the bath entropy in the subsystem energy, as in [[SM03 The Canonical Ensemble]].

> [!example] Nine particles, seven quanta: 15 macrostates and 6,435 microstates
> - In the [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=11|notebook, pp. 11–12]], the positive-energy levels occupied are the integer partitions of seven.
> - Group by $k$, the number of particles above level zero. For $k=1,\ldots,7$ there are $1,3,4,3,2,1,1$ occupation vectors, giving **15** in total.
> - Independently, choosing which $k$ particles are excited and then assigning seven positive quanta to them gives $\binom9k\binom6{k-1}$ labelled microstates.
> - The corresponding counts are $9,216,1260,2520,1890,504,36$, which sum to **6435**.

> [!intuition] The exact finite-bath weights change their slope
> - Adjacent levels obey $p_{j+1}/p_j=(q-j)/(q-j+N-2)$. For this shell, the first two ratios are $1/2$ and $6/13$.
> - A canonical geometric distribution uses a constant ratio $e^{-\beta\varepsilon}$. The finite bath gets depleted as more quanta go into the tagged particle.
> - The adjacent-ratio check is 🔵 extra · beyond.

- In the notebook's two groups of ten two-level particles, redistributing six excitations from a $(2,4)$ split to $(3,3)$ increases the multiplicity of the specified split from $\binom{10}{2}\binom{10}{4}=9450$ to $\binom{10}{3}^2=14400$.
- The entropy gain between those macrostates is $k_B\ln(14400/9450)=0.4212\,k_B$. If all excitation splits are allowed, the full shell has $\binom{20}{6}=38760$ microstates.

- The same export uses a [[QM04 The Particle in a Box|particle in a box]] for translational energy. For a one-dimensional well of width $L$, $E_n=h^2n^2/(8mL^2)$ with $n\ge1$.
- In a two-dimensional rectangular box of sides $a,b$, separability gives $E_{n_x,n_y}=h^2(n_x^2/a^2+n_y^2/b^2)/(8m)$.
- For vibration in the [[QM05 The Harmonic Oscillator|harmonic approximation]], $E_n=(n+\tfrac12)h\nu$ with $n\ge0$.
- The notebook mentions rotational energy as a separate contribution. These spectra provide possible $\epsilon_j$ in $Z=\sum_j e^{-\beta\epsilon_j}$, with degeneracy included when summing by energy level.
- [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=13|Arun, p. 13]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=14|Arun, p. 14]]

> [!example] Adding one quantum at a time
> - Arun’s three labelled particles in levels $0,\varepsilon,2\varepsilon,\ldots$ have $1$, $3$ and $6$ microstates at total energies $0,\varepsilon,2\varepsilon$.
> - At $2\varepsilon$, there are three choices for assigning both quanta to one particle and three choices for assigning one quantum to each of two particles.
> - This is [[Fixed-Energy Occupancy Counting]]. [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=14|Arun, p. 14]]

> [!example] Start with two labelled boxes
> - For two labelled particles, the four assignments are $AA,AB,BA,BB$, where each letter is the box occupied by one particular particle.
> - The two shapes, together and split, each have two assignments. For three labelled particles the corresponding shapes are $3+0$ and $2+1$, with $2$ and $6$ assignments.
> - The split shape has probability $6/8$ when the eight assignments are equiprobable.
> - See the [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=6|OneNote enumeration]] and the [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=26|parallel notebook, p. 26]].

> [!example] Three labels, three boxes and the meaning of a distribution
> Arun and Arijit group the $3^3=27$ assignments into shapes. All three in one box gives $3$ assignments. A $2+1$ split gives $3\times2\times3=18$ across all placements of the double and single occupancies. One in each box gives $3!=6$.
>
> For a **specified** occupation vector such as $(2,1,0)$ there are only $3$ assignments. The two counts answer different questions.
> [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=6|Arun, p. 6]] · [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=26|Arijit, p. 26]]

> [!example] Sum of two fair dice
> In Arijit’s example, the ordered pairs lie in a $6\times6$ grid and each sum runs along a diagonal. For $s=2,\ldots,12$, the diagonal lengths are $1,2,3,4,5,6,5,4,3,2,1$. Divide by $36$ to obtain the probability mass function. The sum of seven has six realisations, so $P(S=7)=1/6$.
> [[physics/thermodynamics-stat-mech/lecture-notes-slides/post midsem thermo.pdf#page=25|Arijit, p. 25]]

> [!verify] Fermionic counting in the notebook
> [[physics/thermodynamics-stat-mech/lecture-notes-slides/arun.pdf#page=6|Arun notebook, p. 6]] and the following page give seven for three identical fermions in three distinct boxes. If each box represents one single-particle state, there is one allowed occupation, $(1,1,1)$. A different count would require additional states, such as a specified spin degeneracy. The distinguishable and bosonic totals are $27$ and $10$ under the same three-state assumption.

## Map of this chapter
> [!connection] How TH09 connects
> **Builds on:** [[TH04 The Second Law Carnot Engines and Entropy]] (entropy, lost work), [[TH06 From Kinetic Theory to Statistical Mechanics]] (§5: $S=k_B\ln\Omega$, Sackur–Tetrode), [[TH08 Gibbs Energy Equilibrium Constants and Phase Boundaries]] (entropy generation, $\Delta S_{\rm univ}=-\Delta G/T$).
> **Leads to:** [[SM01 Probability Large Numbers and Information]] (Stirling, the saddle point and large deviations that make the peaks sharp, Shannon entropy), [[SM02 Phase Space Liouville and the Microcanonical Ensemble]] (the rigorous version: Liouville, ergodicity, $\Omega(E,V,N)$, Gibbs paradox, Einstein solids), [[SM03 The Canonical Ensemble]] (contact with a bath), [[SM06 Entropy Information and the Arrow of Time]] (five entropies, Landauer, the Past Hypothesis), [[SM08 Quantum Ensembles and Identical Particles]] (counting for bosons and fermions).
> **Concepts:** [[Microstate]] · [[Macrostate]] · [[Multiplicity]] · [[Fundamental Postulate of Statistical Mechanics]] · [[Accessible States]] · [[Two-State System]] · [[Method of the Most Probable Distribution]] · [[Statistical Temperature]] · [[Einstein Solid]] · [[Boltzmann Entropy]] · [[Statistical Entropy]] · [[Microcanonical Ensemble]] · [[Binomial Distribution]] · [[Probability Rules for Microstate Counting]] · [[Fixed-Energy Occupancy Counting]]
> **Other subjects:** [[Binomial Distribution]] and [[Central Limit Theorem]] (Probability: the macrostate peaks are binomial and Gaussian), [[Random Walk]] (Probability), [[Quantum Mechanics - Course Map|Quantum Mechanics]] (energy eigenstates as microstates).

## Summary
> [!summary] Cheat-sheet
> - **Definitions:** microstate = complete specification; macrostate = few variables; $\Omega(M)$ = number of microstates in $M$. Dice: $36$ micro, $11$ macro; $100$ coins: $2^{100}=1.27\times10^{30}$, $\Omega(50)=1.01\times10^{29}$.
> - **Postulate:** isolated system in equilibrium: all accessible microstates equally likely; $P(M)=\Omega(M)/\Omega_{\rm tot}$; about the *distribution*, not the rate.
> - **Counting:** two-state $\binom Nk$ (width $\sqrt N/2$, relative $1/\sqrt N$); Einstein solid $\binom{q+N-1}q$, $k_BT/\varepsilon=1/\ln(1+N/q)$; ideal gas $\Omega\propto V^NU^{3N/2}$, free expansion $Nk_B\ln2$, all in half $2^{-N}$.
> - **Contact:** maximise $\Omega_A\Omega_B$: $\partial S_A/\partial U_A=\partial S_B/\partial U_B$, $1/T=\partial S/\partial U$, $P/T=\partial S/\partial V$, $-\mu/T=\partial S/\partial N$; $N_A=300$, $N_B=200$, $q=100$: peak $q_A=60$, $\sigma=5.36$, $P(100)=1.8\times10^{-20}$.
> - **Entropy generation:** $\delta S_{\rm gen}=\delta U(1/T_B-1/T_A)>0$; a prob. statement ($e^{\Delta S/k}$), not a force.
> - **Distributions:** $W=N!\prod g_i^{N_i}/N_i!$ → $N_i\propto g_ie^{-\beta\varepsilon_i}$; $\binom{g}{n}$ → FD; $\binom{n+g-1}n$ → BE; exact enumeration agrees to $1/N$.

## Practice
1. **Dice.** For two dice give the multiplicity of every sum, $P(7)$, $P(2)$, and the number of microstates and macrostates. Repeat for three dice and the sum $10$.
2. **Coins.** For $N=4$ coins list $\Omega(k)$ and the probability of exactly 2 heads. For $N=100$ find $P(k=50)$, $P(k\ge60)$ and $P(k=100)$.
3. **Stars and bars.** Count the microstates of an Einstein solid with $N=3$ oscillators and $q=4$ quanta, and list them as occupancy triples.
4. **Two small solids.** For $N_A=N_B=3$, $q=6$ reproduce the table of §4.1; what is the probability that A holds at most 1 quantum?
5. **Two larger solids.** For $N_A=300$, $N_B=200$, $q=100$ find the most probable $q_A$, the standard deviation, $P(q_A=80)$ and how many times rarer than the peak the state with all 100 quanta in A is.
6. **Gaussian width.** Show that $\Omega(N,k)\propto\exp[-2N(f-\tfrac12)^2]$ near $f=\tfrac12$ and obtain $\sigma_k=\sqrt N/2$.
7. **Einstein temperature.** For $q/N=1$ find $k_BT/\varepsilon$, $S/Nk_B$ and $C/Nk_B$.
8. **Free expansion.** One mole of an ideal gas doubles its volume: find $\Delta S$ and $\Delta\ln\Omega$. What is the probability that the $N=100$ molecules in a box all return to one half, and how long (one examination per picosecond) would one wait on average?
9. **Heat flow.** At $q_A=80$ in the solids of §4.1, find $T_A$ and $T_B$ (in $\varepsilon/k_B$), the entropy gain for transferring one quantum A→B and the probability ratio of the reverse transfer.
10. **Tutorial 1 Q4, microscopically.** Show that if $\ln\Omega_{\rm tot}=\ln\Omega_A(U_A)+\ln\Omega_B(U-U_A)$ and a heat $\delta Q$ moves from A to B, then $\delta S_{\rm gen}=\delta Q(1/T_B-1/T_A)$ and explain why it is positive. #quiz/th-tut1
11. **Most probable distribution.** Maximise $\ln W$ for $N$ distinguishable particles over non-degenerate levels with fixed $N$ and $E$ and obtain $N_i\propto e^{-\beta\varepsilon_i}$. Identify $\beta$.
12. **Counting identical particles.** For $N=3$ identical particles in $g=5$ single-particle states give the number of microstates for distinguishable particles, bosons and fermions, and compare with $g^N/N!$.
13. **Macrostate choice.** In the 100-coin box: $\Omega$ of "exactly 50 heads", of "between 45 and 55 heads", and the entropy difference $\Delta S/k_B$ between them.
14. **Why Boltzmann's factor?** In the Einstein-solid simulation (A: 300, B: 200, $q=100$) the probability that one given oscillator holds $n$ quanta is geometric with $r=\tfrac16$. Derive $r$ from $\langle n\rangle=q/N=0.2$ and the geometric law $\langle n\rangle=r/(1-r)$, and compare with the exact $P(n)$.
15. **Two dice, AND and OR (Tutorial 3 Q1).** Two fair distinguishable dice, red and blue. Find (a) $P(\text{red even AND blue odd})$, (b) $P(\text{red shows 2 OR blue shows 5})$, (c) $P\big((\text{red even AND blue odd})\text{ OR }(\text{both dice equal})\big)$. State the AND and OR rules you use and say when each may be used.
16. **$W_{\rm MPD}$ for two, three and $M$ levels (Tutorial 3 Q2).** (a) For $N$ distinguishable particles in two levels with no energy constraint, maximise $\ln W$ with Stirling's approximation and show $W_{\rm MPD}=N!/[(N/2)!]^2$. (b) Extend to three levels and to $M$ levels. (c) How good is "$\ln W_{\rm MPD}=\ln W_{\rm total}=N\ln M$", and is it true that $W_{\rm MPD}\to W_{\rm total}$ for large $N$? (d) For which $N$ is the formula meaningful?
17. **Three particles, five levels, five quanta (Tutorial 3 Q3).** Levels $E_i=i$ ($i=0,\dots,4$), three distinguishable particles, total energy $5$. List the distributions, the occupation numbers and the number of microstates of each, and the total. How many microstates would **identical bosons** and **identical fermions** have?
18. **Particles prefer the ground state (class notebook, p. 28).** Three distinguishable particles, levels $0,1,2,3$, total energy $3$. List the distributions, their $W$ and probabilities, and the probability that a given particle is in each level.
19. **Eight particles in two levels (class notebook, p. 27).** For $N=8$ distinguishable particles in two levels with no constraint, tabulate $W(k)$ for $k$ in the upper level, find $W_{\rm MPD}$ and its fraction of all microstates, and compare $\ln W_{\rm MPD}$ with $N\ln2$.

> [!solution]- Solutions
> 1. Sum $s=2..12$: $\Omega=1,2,3,4,5,6,5,4,3,2,1$; $P(7)=6/36=1/6$, $P(2)=1/36$; $36$ microstates, $11$ macrostates. Three dice, sum 10: $27$ of the $216$ ordered triples ($P=0.125$).
> 2. $N=4$: $\Omega(k)=1,4,6,4,1$; $P(2)=6/16=0.375$. $N=100$: $P(50)=1.0089\times10^{29}/1.2677\times10^{30}=0.0796$; $P(\ge60)=0.0284$; $P(100)=7.9\times10^{-31}$.
> 3. $\Omega=\binom{6}{4}=15$: $(4,0,0)\times3$, $(3,1,0)\times6$, $(2,2,0)\times3$, $(2,1,1)\times3$: $3+6+3+3=15$ ✓.
> 4. See table; $P(q_A\le1)=(28+63)/462=0.197$.
> 5. Peak $q_A=60$; $\sigma=5.36$; $P(q_A=80)=3.98\times10^{-5}$; $P(100)=1.8\times10^{-20}$, $P(60)/P(100)=0.0741/1.8\times10^{-20}=4.1\times10^{18}$ (equivalently $e^{264.42-221.57}=e^{42.85}$).
> 6. $\ln\binom Nk\simeq N\ln2-\tfrac12\ln(\pi N/2)-2N(f-\tfrac12)^2$ from Stirling and $s(f)=-f\ln f-(1-f)\ln(1-f)$ with $s''(\tfrac12)=-4$ (so $\tfrac12s''\,(f-\tfrac12)^2=-2(f-\tfrac12)^2$). In $k=Nf$: $\exp[-2(k-N/2)^2/N]$, i.e. $\sigma_k^2=N/4$.
> 7. $x=\ln2=0.6931$; $k_BT/\varepsilon=1.4427$; $S/Nk_B=2\ln2=1.3863$; $C/Nk_B=x^2e^x/(e^x-1)^2=0.4805\times2/1=0.9609$.
> 8. $\Delta S=Nk_B\ln2=R\ln2=5.763$ J K$^{-1}$, $\Delta\ln\Omega=N\ln2=4.17\times10^{23}$. $N=100$: $2^{-100}=7.9\times10^{-31}$; wait $2^{100}\times10^{-12}\ \mathrm s=1.27\times10^{18}$ s $=4\times10^{10}$ yr $\approx3$ ages of the universe.
> 9. $k_BT_A/\varepsilon=1/\ln(1+300/80)=0.642$, $k_BT_B/\varepsilon=1/\ln(1+200/20)=0.417$; $\delta S/k_B=1/0.417-1/0.642=0.840$ (exact finite difference $0.794$). Moving one quantum A→B multiplies $\Omega_{\rm tot}$ by $e^{0.794}=2.21$; moving one quantum B→A multiplies it by $e^{-0.848}=0.43$, so the first outcome is $5.2$ times as probable as the second per quantum.
> 10. $\delta\ln\Omega_A=-\delta Q/(k_BT_A)$ (A loses $\delta Q$), $\delta\ln\Omega_B=+\delta Q/(k_BT_B)$; sum times $k_B$ is $\delta S_{\rm gen}=\delta Q(1/T_B-1/T_A)$, positive because heat flows only if $T_A>T_B$, i.e. $\partial S_A/\partial U_A<\partial S_B/\partial U_B$: moving energy toward the system whose $\ln\Omega$ grows faster with energy raises $\ln\Omega_{\rm tot}$.
> 11. See §6.1: $N_i=Ne^{-\beta\varepsilon_i}/Z$; $\beta=1/k_BT$ from $\delta S=k_B\beta\delta E$.
> 12. Distinguishable: $5^3=125$; bosons $\binom{7}{3}=35$; fermions $\binom53=10$; $g^N/N!=20.8$ (the ratios $1.68$ and $0.48$: $g=5\not\gg N^2$).
> 13. $\Omega(50)=1.0089\times10^{29}$; $\Omega(45\le k\le55)=0.72875\times1.2677\times10^{30}=9.24\times10^{29}$; $\Delta S/k_B=\ln(9.24\times10^{29}/1.0089\times10^{29})=\ln9.16=2.21$ (the coarser macrostate has $9.2$ times more microstates).
> 14. $\langle n\rangle=r/(1-r)=0.2\Rightarrow r=0.2/1.2=1/6$; $P(n)=(1-r)r^n=0.8333,\ 0.1389,\ 0.0231,\ 0.0039$ against the exact $0.8331,\ 0.1393,\ 0.0231,\ 0.0038$.
> 15. $36$ ordered pairs. (a) The dice are independent, so **AND multiplies**: $\frac12\cdot\frac12=\frac14$ ($9$ of $36$ pairs). (b) **OR adds and subtracts the overlap**: $P(A\cup B)=P(A)+P(B)-P(A\cap B)=\frac16+\frac16-\frac1{36}=\frac{11}{36}=30.56\%$ (the single common outcome is $(2,5)$). (c) The two events are **mutually exclusive** (a pair cannot have red even, blue odd *and* equal faces: equal faces have the same parity), so the overlap is $0$ and the probabilities add: $\frac9{36}+\frac6{36}=\frac{15}{36}=\frac5{12}=41.67\%$ (checked by enumeration). The product rule needs **independence**; the sum rule without the subtraction needs **mutual exclusivity**. Microscopically: the *microstates* of the pair of dice are the $36$ ordered pairs and each has probability $\frac1{36}$ (the fundamental postulate of §2); every probability here is (favourable microstates)/(all microstates).
> 16. (a) With $N_1$ in level 1, $W=\frac{N!}{N_1!(N-N_1)!}$ and, by $\ln x!\simeq x\ln x-x$, $\ln W=N\ln N-N_1\ln N_1-(N-N_1)\ln(N-N_1)$; $\dfrac{\mathrm d\ln W}{\mathrm dN_1}=\ln\dfrac{N-N_1}{N_1}=0\Rightarrow N_1=\frac N2$, and $\dfrac{\mathrm d^2\ln W}{\mathrm dN_1^2}=-\dfrac N{N_1(N-N_1)}=-\dfrac4N<0$ (a maximum; the sheet does not check the sign). So $W_{\rm MPD}=\dfrac{N!}{[(N/2)!]^2}$. (b) By the same maximisation (or symmetry: no constraint distinguishes the levels) $n_i=N/M$ and $W_{\rm MPD}=\dfrac{N!}{[(N/M)!]^M}$, $\ln W_{\rm MPD}\simeq N\ln N-N-M\big(\tfrac NM\ln\tfrac NM-\tfrac NM\big)=N\ln M$ ($M=3$: $N\ln3$, the sheet's "$\ln W_{\rm total}$" with $W_{\rm total}=3^N$). (c) The claim holds for the **logarithm to leading order**, not for $W$: with the Stirling prefactor, $\dfrac{W_{\rm MPD}}{M^N}\simeq\dfrac{M^{M/2}}{(2\pi N)^{(M-1)/2}}\to0$. Numbers (`th_t3_numbers.py`): $M=2$, $N=100$: $W_{\rm MPD}/2^N=0.0796$ ($\sqrt{2/\pi N}=0.0798$), $N=10^6$: $0.0008$; $M=3$: $N=300$: $2.75\times10^{-3}$ ($3\sqrt3/2\pi N=2.76\times10^{-3}$), and $\ln W_{\rm MPD}/\ln W_{\rm total}=0.9821,\ 0.9975,\ 0.99996$ for $N=300,\ 3000,\ 3\times10^5$. So the single most probable distribution is a vanishing *fraction* of all microstates but carries essentially all the *entropy*, $\ln W_{\rm MPD}/N\to\ln M$. (d) $N/M$ must be an **integer** (divisibility by $M$); the sheet says "$N$ has to be even", which is the condition only for $M=2$.
> 17. The levels $0,1,2,3,4$ with three particles and total $5$ allow exactly four distributions (multisets of levels summing to $5$): $\{0,1,4\}$: $(n_0,\dots,n_4)=(1,1,0,0,1)$, $W=\frac{3!}{1!1!1!}=6$; $\{0,2,3\}$: $(1,0,1,1,0)$, $W=6$; $\{1,1,3\}$: $(0,2,0,1,0)$, $W=\frac{3!}{2!1!}=3$; $\{1,2,2\}$: $(0,1,2,0,0)$, $W=3$. **Total $W=18$** (enumeration of all $5^3=125$ ordered assignments finds the same $18$ with sum $5$); the most probable distribution is shared by the first two, each with probability $\frac6{18}=\frac13$. Identical particles: **bosons** have one microstate per distribution, $4$; **fermions** need three *different* levels, only $\{0,1,4\}$ and $\{0,2,3\}$, $2$. The Boltzmann-corrected count $W/N!=18/6=3$ lies between them ([[#6. The Boltzmann, Fermi–Dirac and Bose–Einstein laws from counting|§6]]).
> 18. Distributions (multisets of levels with sum $3$): **A** $\{0,0,3\}$, $W_A=\frac{3!}{2!\,1!}=3$; **B** $\{0,1,2\}$, $W_B=3!=6$; **C** $\{1,1,1\}$, $W_C=1$; $W_{\rm tot}=\mathbf{10}$ (the $\binom52=10$ ordered assignments with sum $3$, checked by enumeration), so $P_A=\frac3{10}$, $P_B=\frac6{10}$, $P_C=\frac1{10}$. A given particle is in level $0$ with probability $\frac23\cdot\frac3{10}+\frac13\cdot\frac6{10}+0=\frac{12}{30}=\frac4{10}$; in level $1$: $\frac13\cdot\frac6{10}+\frac33\cdot\frac1{10}=\frac9{30}=\frac3{10}$; level $2$: $\frac13\cdot\frac6{10}=\frac2{10}$; level $3$: $\frac13\cdot\frac3{10}=\frac1{10}$ (sum $=1$). $P_0>P_1>P_2>P_3$: **"particles prefer the ground state"** (the Boltzmann factor in miniature, §6).
> 19. $W(k)=\binom8k=1,\ 8,\ 28,\ 56,\ \mathbf{70},\ 56,\ 28,\ 8,\ 1$ (total $2^8=256$; the notebook's table (p. 27) lists the seven distributions $n_1=1,\dots,7$ with $W=8,28,56,70,56,28,8$, i.e. $254$ microstates, and leaves out the two extreme distributions with $W=1$ each, so that all $256$ add up). $W_{\rm MPD}=70$ is only $70/256=27.3\%$ of all microstates, yet $\ln W_{\rm MPD}=4.249$ is already $77\%$ of $N\ln2=5.545$; as $N\to\infty$ the **logarithms** agree ($\ln W_{\rm MPD}\to\ln W_{\rm tot}=N\ln2$), not $W$ itself (see the flag above: the page writes "as $N\to\infty$, $W_{\rm MPD}\to W_{\rm tot}$").

> [!verify] Tutorial 3 Q2: two statements on the instructor's sheet (added 2026-11-12)
> (1) The "proof for your knowledge" of the three-level case ends with "for a very large $N$, $W_{\rm MPD}\to W_{\rm total}$" and then verifies only $\ln W_{\rm MPD}=\ln W_{\rm total}=N\ln3$. The *logarithms* agree to leading order, but $W_{\rm MPD}/W_{\rm total}\sim3\sqrt3/(2\pi N)\to0$ (Practice 16(c)); read the sheet's arrow as "$\ln W_{\rm MPD}\to\ln W_{\rm total}$ in ratio". (2) The closing remark "the total number of particles has to be even" for an $M$-level system should read "divisible by $M$". Also, the table of Q3 is solved for total energy **exactly** $5$, although the closing sentence says "a constraint of maximum 5 quanta".

## Provenance
> [!provenance]- Source map for this chapter
> | Topic | Source | Scope |
> |---|---|---|
> | $S=k_B\ln g$, $g=1$ at $T=0$ (pointer); entropy generation of heat transfer (Tutorial 1 Q4) | [[97dcd8dee3d3301cd7c27745b17b10b5_MIT8_333F13_Lec4.pdf#page=5\|MIT L4 §I.J, p.5]]; [[TD2213_Tutorial1.pdf#page=1\|Tutorial 1, Q4]] | taught (pointer) |
> | microstates, macrostates, the fundamental postulate, accessible states, phase-space cells, density of states | Koks Ch. 2 (§2.1 p. 83, §2.3 p. 91, §2.4 p. 95, §2.5 p. 116; PDF = printed + 20); Reif §2.1–2.5, §3.3–3.4 (§2.3 basic postulates p. 58, §2.4 p. 60, §2.5 p. 61; djvu = printed + 17); Blundell §4.3 (p. 35; PDF = printed + 19) | extra/book |
> | the binomial, Gaussian limit, ink drop | Koks §1.1–1.4 (pp. 2–30) | extra/book |
> | temperature, entropy, second law, negative temperature from counting | Koks §3.5 (p. 148), §3.8 (p. 167), §3.9 (p. 177); Schroeder §3.1–3.2 (pp. 85–98) | extra/book |
> | two-state systems, Einstein solid, interacting systems, large systems, ideal gas multiplicity, entropy | Schroeder Ch. 2 (§2.1 p. 49, §2.2 p. 53, §2.3 p. 56, §2.4 p. 60, §2.5 p. 68, §2.6 p. 74; djvu = printed + 10) | extra/book |
> | Boltzmann distribution, particle statistics from counting | Koks §5.1 (p. 277) and §7.9 (p. 432); Reif Ch. 6 | extra/book |
> | all tables, the exact enumerations, the random-exchange simulation, the width and sharpness numbers | `scripts/th09_numbers.py`, `fig_th09a.py`, `fig_th09b.py` | extra/beyond |
> | Practice 15–17: dice AND/OR, $W_{\rm MPD}$ for two-, three- and $M$-level systems by Stirling and maximisation, three particles in five levels (18 microstates) | [[TD2213-Tutorial-03_Revised_Questions.pdf]] (questions, 1 p.) and [[TD2213_Tutorial_03_Revised_Solutions.pdf]] (14 pp.: typed Q1 and Q3, handwritten Q2 on pp. 7–12; all read this session); solutions and numbers checked in `scripts/th_t3_numbers.py` | taught (Tutorial 3) |
> | Practice 18–19 (three particles in four levels; eight particles in two levels) and the lecture's Tutorial 3 solutions | [[post midsem thermo.pdf#page=27\|post-midsem notebook pp. 27–28]] (rotated photographs; pp. 27–28 read zoomed; the lecture's Q1(c) is $\frac14+\frac16=\frac{10}{24}=\frac5{12}$, the same as the sheet) | taught (class notes, inferred) |
>
> **Flags.** (1) I read Koks §2.1 and §3.8 and Reif §2.3–2.4 in detail and Blundell's Example 4.1 and Schroeder's table of contents; the other cited sections were not read line by line, and the book's own digits for $\binom{100}{k}$ are garbled in the text layer, so every number here is recomputed. (2) The "age of the universe" comparison uses $4.35\times10^{17}$ s (recalled). (3) The simulation rule is a *sampler of the postulate*, not a model of the real dynamics; its agreement with exact counting is a check on code and counting, not evidence for the postulate. (4) Pitfall 3 (disorder) is stated qualitatively; hard-sphere freezing is recalled, not derived here. (5) The solutions to Practice 8 and 14 use rounded values; Practice 12's $g^N/N!$ ratio is for illustration since $g\not\gg N^2$ there. (6) The MIT lectures and the tutorials do not say whether counting arguments are examined; the chapter is optional.

**References.** Koks, D. *Microstates, Entropy and Quanta* (2018) · Schroeder, D. V. *An Introduction to Thermal Physics* (2000), Ch. 2–3 · Reif, F. *Fundamentals of Statistical and Thermal Physics* (1965; 2009 reprint), Ch. 1–3 · Blundell, S. J. and Blundell, K. M. *Concepts in Thermal Physics* (2nd ed.), Ch. 4 · Boltzmann, L. (1877) · Planck, M. (1901) · Gibbs, J. W. (1902).

## Across subjects
- [[Binomial Distribution]] and [[Central Limit Theorem]] (Probability): the multiplicity of the "$k$ up" macrostate is binomial and its peak is the Gaussian of the CLT; $1/\sqrt N$ is the CLT width ([[SM01 Probability Large Numbers and Information]]).
- [[Quantum Mechanics - Course Map|Quantum Mechanics]]: an energy eigenstate is a microstate; the Einstein solid is $N$ quantum oscillators ([[QM06 The Oscillator Toolbox]]); identical particles reduce the counting (SM08).
- [[Evolution of Earth and Life - Course Map|Earth and life]]: the arrow of time and the entropy budget of the Earth rest on the same counting ([[SM06 Entropy Information and the Arrow of Time]] §4 and §7).

## Tutorial 3 solved in full (added 2026-11-12; outside the 13 November quiz scope) #quiz/th-tut3
*Source: [[TD2213-Tutorial-03_Revised_Questions.pdf]] (questions) and [[TD2213_Tutorial_03_Revised_Solutions.pdf]] (the instructor's solutions: typed Q1 and Q3, handwritten Q2 on pp. 7–12), plus the lecture version in the class notebook ([[post midsem thermo.pdf#page=27|pp. 27–28]]). Practice 15–17 above give the answers in short form; this is the full write-up. Numbers: `scripts/th_t3_numbers.py`, `scripts/rest_numbers.py`.*

### Question 1: two distinguishable dice (red, blue): the AND and OR rules
The sample space is the $6\times6=36$ ordered pairs (red, blue), all equally likely (the fundamental postulate in miniature): $P(A)=\dfrac{\text{favourable microstates}}{36}$.
- **(a) red even AND blue odd.** The dice are independent, so **AND multiplies**: $P=\frac36\cdot\frac36=\frac14$. Enumeration: $\{2,4,6\}\times\{1,3,5\}$ has $9$ pairs, $\frac9{36}=\frac14=25\%$.
- **(b) red shows 2 OR blue shows 5.** **OR adds and subtracts the overlap** (inclusion–exclusion): $P(R_2)+P(B_5)-P(R_2\wedge B_5)=\frac16+\frac16-\frac1{36}=\frac{11}{36}=30.56\%$. Enumeration: $6$ pairs with red $=2$, $6$ with blue $=5$, the pair $(2,5)$ counted twice: $6+6-1=11$.
- **(c) (red even AND blue odd) OR both dice equal.** The two events are **mutually exclusive** (equal faces have equal parity, so they cannot be "even and odd"), the overlap is $0$: $P=\frac9{36}+\frac6{36}=\frac{15}{36}=\frac5{12}=41.67\%$. In the lecture notebook (p. 27) this reads $P(\text{red even \& blue odd})+P(\text{both same})-P(\text{both})=\frac14+\frac16=\frac{10}{24}=\frac5{12}$ (the same number).
- **Rules:** AND $\to$ product (needs **independence**); OR $\to$ sum minus the overlap (the plain sum needs **mutual exclusivity**).

### Question 2: the most probable distribution $W_{\rm MPD}$ for two, three and $M$ levels
**(a) Two levels, $N$ distinguishable particles, no energy constraint.** With $N_1$ particles in level 1 and $N-N_1$ in level 2, $W(N_1)=\dfrac{N!}{N_1!\,(N-N_1)!}$. Maximise $\ln W$ (the logarithm is monotonic and $W>0$, so it has the same maximiser) using **Stirling's approximation** $\ln x!\simeq x\ln x-x$ (valid for large $x$):
$$\ln W\simeq N\ln N-N_1\ln N_1-(N-N_1)\ln(N-N_1),\qquad\frac{\mathrm d\ln W}{\mathrm dN_1}=-\ln N_1+\ln(N-N_1)=\ln\frac{N-N_1}{N_1}.$$
Setting it to zero gives $N-N_1=N_1$, $\boxed{N_1=N/2}$; the second derivative $-\dfrac N{N_1(N-N_1)}=-\dfrac4N<0$ confirms a **maximum** (the sheet does not check this). Hence
$$
\begin{aligned}
W_{\rm MPD}&=\frac{N!}{\big[(N/2)!\big]^2}\\
&=\binom N{N/2}.
\end{aligned}
$$
*Check by hand and by machine:* $N=100$: $\binom{100}{50}=1.0089\times10^{29}$ against $2^{100}=1.2677\times10^{30}$.

**(b) Three levels and $M$ levels.** For occupations $n_1,\dots,n_M$ with $\sum n_i=N$, $W=\dfrac{N!}{n_1!\cdots n_M!}$. **Lagrange multipliers:** maximise $\ln W-\lambda\big(\sum n_i-N\big)$ using Stirling: $\partial/\partial n_i$ gives $-\ln n_i-\lambda=0$, so **all $n_i$ are equal**, $n_i=N/M$ (and $\ln W$ is concave in the $n_i$, so this is the unique maximum; machine search: $M=4$, $N=12$: the integer maximiser is $(3,3,3,3)$). Therefore
$$\boxed{W_{\rm MPD}=\frac{N!}{\big[(N/M)!\big]^M}}\quad(M=3:\ N!/[(N/3)!]^3),$$
- which requires **$N$ divisible by $M$** (the sheet says "$N$ even", which is the condition only for $M=2$).
- **The sheet's check "$\ln W_{\rm MPD}=\ln W_{\rm total}$":** $\ln W_{\rm MPD}\simeq N\ln N-N-M\big(\frac NM\ln\frac NM-\frac NM\big)=N\ln M=\ln M^N=\ln W_{\rm total}$ (each of the $N$ particles can be in any of the $M$ levels: $W_{\rm total}=M^N$).
- **Caveat** (the flag above): the *logarithms* agree to leading order, but the ratio $W_{\rm MPD}/M^N\simeq M^{M/2}/(2\pi N)^{(M-1)/2}$ tends to $0$.
- Numbers: $M=3$: $\ln W_{\rm MPD}/\ln W_{\rm total}=0.8904,\ 0.9821,\ 0.9975,\ 0.99996$ for $N=30,\,300,\,3000,\,3\times10^5$; $M=2$, $N=100$: ratio $0.0796$ ($\sqrt{2/\pi N}=0.0798$).
- *Physical content:* the most probable distribution dominates **in the entropy** ($S=k_B\ln W$), not in the count.

### Question 3: three distinguishable particles, five equally spaced levels, total energy $5$
Levels $E_i=i$ ($i=0,\dots,4$) and $\sum E=5$. The occupation lists $(n_0,\dots,n_4)$ and their microstates $W=\dfrac{3!}{\prod n_i!}$; the explicit microstates (particles $A,B,C$ written as the string of their levels):

| distribution | energies | $(n_0,n_1,n_2,n_3,n_4)$ | $W$ | the microstates |
|---|---|---|---|---|
| 1 | $0+1+4$ | $(1,1,0,0,1)$ | $6$ | 014, 041, 104, 140, 401, 410 |
| 2 | $0+2+3$ | $(1,0,1,1,0)$ | $6$ | 023, 032, 203, 230, 302, 320 |
| 3 | $1+1+3$ | $(0,2,0,1,0)$ | $3$ | 113, 131, 311 |
| 4 | $1+2+2$ | $(0,1,2,0,0)$ | $3$ | 122, 212, 221 |

- **Total $W=18$** ($=$ the number of ordered triples in $\{0,\dots,4\}^3$ with sum $5$; the instructor's "Answer $=18$").
- Probabilities of the macrostates: $\frac6{18},\frac6{18},\frac3{18},\frac3{18}$. The sheet's closing sentence says "a constraint of *maximum* 5 quanta" but the table is solved for total energy **exactly** $5$.
- Identical bosons: $4$ microstates; identical fermions: $2$ ($\{0,1,4\}$, $\{0,2,3\}$).

### The lecture's extra examples (notebook pp. 27–28)
- **Eight distinguishable particles in two levels:** $W(n_1)=\binom8{n_1}$; the class table lists $n_1=1,\dots,7$ with $W=8,28,56,70,56,28,8$ (total $254$, plus the two single-level distributions with $W=1$ each: $2^8=256$); $W_{\rm MPD}=70$ is $27.3\%$ of all microstates.
- **Three distinguishable particles, levels $0,1,2,3$, total energy $3$:** distributions $\{0,0,3\}$ ($W=3$), $\{0,1,2\}$ ($W=6$), $\{1,1,1\}$ ($W=1$), total $10$ with probabilities $\frac3{10},\frac6{10},\frac1{10}$, and a given particle is in level $0,1,2,3$ with probability $\frac4{10},\frac3{10},\frac2{10},\frac1{10}$: **"particles prefer the ground state"** (Practice 18). The lecture then states "for constant $N$, as the number of states increases (when states are equally accessible) $S$ increases"; $S=k_B\ln\Omega$.
