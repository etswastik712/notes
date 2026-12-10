---
title: "QF08 Loop Corrections and Renormalisation"
subject: qft
type: chapter
chapter: 8
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF07 Path Integrals and Semiclassical Physics]]","[[QF06 Perturbation Theory and QED Scattering]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF08 Loop Corrections and Renormalisation

◀ [[QF07 Path Integrals and Semiclassical Physics]] · [[Quantum Field Theory - Course Map]] · [[QF09 Running Couplings and Effective Actions]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** One-loop scalar integrals, power counting, counterterms, schemes, QED Ward identity and soft cancellation.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - A loop momentum is an internal variable unmeasured by the external detectors. A regulator limits or analytically defines the integration.
> - A renormalisation condition specifies the measured quantity held fixed as that regulator is removed. Keep the regulator scale distinct from the physical external momentum.

> [!key] After this chapter you can
> - Diagnose a superficially divergent graph.
> - Separate a regularisation convention from a physical renormalisation condition.

> [!definition] Definition · Regulator and subtraction
> A regulator makes an intermediate integral well defined. A subtraction condition fixes a parameter by specifying a value of the amplitude or propagator at a chosen momentum.

> [!assumption] Assumption · Perturbative expansion
> The coupling is small at the chosen scale. Keep all diagrams and counterterms at the stated order and compare predictions at common renormalisation conditions.

## Diagnose the ultraviolet behaviour

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7 and 10; Schwartz Part III*

- A scalar propagator behaves as $1/k^2$ at large Euclidean loop momentum. For connected $4$-dimensional $\phi^4$, the superficial degree is $D=4L-2I$.
- The topology gives $L=I-V+1$ and leg counting gives $4V=2I+E$. Thus $D=4-E$. Candidate UV counterterms have at most four fields, with derivative terms constrained by dimension and symmetry.
- A six-point graph overall converges by power counting but can contain divergent two- or four-leg subdiagrams.

> [!intuition] A loop samples unresolved structure
> - Its integration includes wavelengths much shorter than those of external particles. The external momenta can often be expanded relative to the large loop momentum.
> - The divergent pieces then look like local terms in the Lagrangian.

## Reduce a scalar bubble

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7 and 10; Schwartz Part III*

For Euclidean momentum $p$, combine denominators with $1/(AB)=\int_0^1 dx/[xA+(1-x)B]^2$. Shift loop momentum to obtain $k^2+\Delta$ with $\Delta=m^2+x(1-x)p^2$. In $d=4-\epsilon$,
$$
\mu^\epsilon\int\frac{d^dk}{(2\pi)^d}\frac{1}{(k^2+\Delta)^2}
=\frac{\mu^\epsilon\Gamma(\epsilon/2)}{(4\pi)^{2-\epsilon/2}}\Delta^{-\epsilon/2}
=\frac{1}{16\pi^2}\left(\frac{2}{\epsilon}-\gamma_E+\ln4\pi-\ln\frac{\Delta}{\mu^2}+O(\epsilon)\right).
$$
- To derive the gamma factor, insert $1/(k^2+\Delta)^2=\int_0^\infty ds\,s e^{-s(k^2+\Delta)}$ and do the Gaussian momentum integral.
- The pole is independent of $p$, so a local $\phi^4$ counterterm cancels it in the four-point function. Each of the three channels contributes a symmetry factor $1/2$.
- In $\overline{\rm MS}$ remove the pole and its conventional constants. In an on-shell scheme fix physical pole mass and residues by conditions directly on the propagator and amplitudes.
- Physical predictions agree to the calculated order after parameter conversion.

> [!example] A cutoff check · 🔵 Extra beyond
> - At $p=0$ the radial bubble integral with a cutoff is $(16\pi^2)^{-1}[\ln(1+\Lambda^2/m^2)+m^2/(\Lambda^2+m^2)-1]$.
> - With $\Lambda/m=10$ the bracket is $3.625$. Differentiating for $\Lambda\gg m$ gives $2/\Lambda$, consistent with logarithmic scaling.

### Build the bubble integral from two elementary integrals

<span class="scope-extra-book">extra · book</span> *One-loop integration with a Euclidean external momentum*

> [!proposition] Proposition · The massive scalar bubble has a local ultraviolet pole
> In four dimensions the divergent part of the one-loop scalar bubble is independent of external Euclidean momentum. Subtraction at two momenta leaves a finite difference.

> [!intuition] Why a local counterterm can fix this graph
> - Very large loop momentum sees $k$ and $k+p$ as almost identical. The leading divergent part therefore forgets $p$.
> - In position space a momentum-independent four-field coefficient multiplies fields at the same point. This is precisely the interaction already allowed in the action.

> [!derivation]+ Derivation · The massive scalar bubble has a local ultraviolet pole
>
> **1. Combine two propagator denominators.**
>
> Let the two propagator denominators be $A=k^2+m^2$ and $B=(k+p)^2+m^2$. Why is an integral over an unphysical number $x$ useful? Let $D(x)=B+x(A-B)$ with positive Euclidean $A,B$. The chain rule and the endpoint values give
> $$
> \begin{aligned}
> \frac{d}{dx}\frac1{D(x)}&=-\frac{A-B}{D(x)^2},\\
> \int_0^1\frac{dx}{D(x)^2}
> &=-\frac{1}{A-B}\left[\frac1{D(x)}\right]_0^1
> =\frac{1/B-1/A}{A-B}
> =\frac{(A-B)/(AB)}{A-B}=\frac1{AB}.
> \end{aligned}
> $$
> For $A=B$ the integrand is the constant $1/A^2$. The endpoint difference gives exactly $1/(AB)=\int_0^1dx/[xA+(1-x)B]^2$, including $A=B$ by continuity. Now expand the square in the combined denominator:
> $$
> xA+(1-x)B=[k+(1-x)p]^2+m^2+x(1-x)p^2 .
> $$
>
> **2. Turn the shifted momentum integral into a Gaussian.**
>
> A shift of loop momentum inside a translation-invariant regulator leaves a radial integral. Write its positive mass-squared term as $\Delta$. Use $\int_0^\infty t e^{-at}dt=1/a^2$.
>
> After exchanging the absolutely convergent integrations for $0<d<4$ and $\Delta>0$, each Cartesian momentum integral is Gaussian. Continuing the Gaussian result in $d$ gives
> $$
> I_d=\frac{\mu^{4-d}}{(4\pi)^{d/2}}\int_0^\infty
> t^{1-d/2}e^{-t\Delta}dt
> =\frac{\mu^{4-d}}{(4\pi)^{d/2}}\Gamma(2-d/2)\Delta^{d/2-2}.
> $$
>
> **3. Identify the divergent end of the parameter integral.**
>
> - The last equality follows by substituting $u=t\Delta$ in the defining gamma integral. Small $t$ allows large loop momenta.
> - At $d=4$ its measure becomes $dt/t$, the origin of the ultraviolet logarithm.
> - For $d=4-\epsilon$,
>
>   $$
>   \Gamma(\epsilon/2)=2/\epsilon-\gamma_E+\cdots,
>   $$
>
>   while $\mu^\epsilon\Delta^{-\epsilon/2}=1+(\epsilon/2)\ln(\mu^2/\Delta)+\cdots$.
> - Their product explains both the pole and the surviving $\ln\Delta$.
>
> **4. Identify what a local subtraction removes.**
>
> Only the pole and constant are independent of external momentum. Subtraction at two distinct momenta removes these common pieces and keeps a measurable difference.

- Analytic continuation to timelike $p$ can make $\Delta$ cross zero. There the $i0$ prescription fixes the branch of the logarithm.
- The positive Euclidean integral proof above has an explicit domain. An all-orders subtraction proof for overlapping divergences is outside this calculation.

### Carry a renormalised amplitude all the way through

> [!derivation] Derivation
> **1.** In the Euclidean scalar four-point vertex the tree term is $\lambda$.
>
> **2.** Write the three channel contributions as $-\lambda^2 I(P_i)/2$ in the effective-action vertex, with $P_i$ the momentum sum entering that channel and $I$ the bubble computed above.
>
> **3.** The minus sign follows from expanding the one-loop effective action's logarithm to second order in the background-dependent mass insertion.
>
> **4.** The local counterterm adds $+\delta\lambda$.
>
> - At a common subtraction point $P_i=0$ define $\Gamma^{(4)}(0)=\lambda_R$. To this order, choose $\delta\lambda=(3/2)\lambda_R^2I(0)$ if the starting renormalised tree term is $\lambda_R$.
> - Subtract and use
>
>   $$
>   I(P)-I(0)=-(16\pi^2)^{-1}\int_0^1 dx\,\ln[1+x(1-x)P^2/m^2].
>   $$
>
> **5.** The regulator cancels in the difference.
>
> **6.** The finite vertex increases logarithmically with the Euclidean scale at large $P^2$.

> [!derivation] Derivation · Check the low-momentum limit before trusting the logarithm
> **1.** At $P^2\ll m^2$ expand $\ln(1+z)\simeq z$. The $x$ integral is $P^2/(6m^2)$ because $\int_0^1x(1-x)dx=1/6$. A local coupling fixes the constant piece.
>
> **2.** The next analytic term has two derivatives.
>
> **3.** This is the same power-series logic as matching a heavy field in [[QF09 Running Couplings and Effective Actions]].

> [!example] Estimate the first finite correction · 🔵 Extra beyond
> - With $P^2/m^2=0.12$ in one channel and $\lambda_R=1$, the leading correction is $0.12/(192\pi^2)\simeq6.33\times10^{-5}$ in the Euclidean vertex.
> - If all three channels are compared at identical scales their contributions add. This small correction assumes the loop expansion is reliable and uses the low-momentum expansion of the log.

- At one loop the scalar tadpole has no external momentum through the loop. Its divergent shift changes the mass but leaves the coefficient of $p^2$ alone at that order.
- At higher orders such as the two-loop sunset, momentum can pass through the graph and a field-strength counterterm is needed.
- A divergent subgraph must be subtracted before declaring the remaining outer integral a purely new local divergence.

### Subtract a divergent loop inside another loop

<span class="scope-extra-book">extra · book</span> *QFT II · two-loop four-point graphs in massive scalar theory, after Peskin–Schroeder §10.5*

- At one loop the divergent part of the four-point bubble is independent of external momentum. Why can't we just subtract a constant from a two-loop graph as soon as we see it?
- Use a common regulator and call the one-loop scalar bubble $B(p)=D+f(p)$, suppressing channel couplings and symmetry factors.
- $D$ diverges and $f$ has a finite regulator-free limit. Set the subtraction momentum to zero in a massive Euclidean theory.
- A graph formed from two successive bubbles is proportional to $B(p)^2$. Subtracting its value at zero leaves $2D[f(p)-f(0)]$ as well as finite terms.
- This divergent function of momentum has no local constant counterterm.

Renormalise each divergent subgraph first. In the two-bubble chain there are two ways to replace a bubble by its one-loop counterterm $-B(0)$. The sum of the graph and these insertions is
$$
B(p)^2-2B(0)B(p)=[B(p)-B(0)]^2-B(0)^2 .
$$
- Now all the remaining divergence is a constant. The order-$\lambda^3$ vertex subtraction at zero removes it. The finite momentum-dependent piece of this topology is the square of the one-loop difference already calculated.
- This also predicts how a leading $\ln^2(p^2/m^2)$ can arise.

The other topology in this example has a bubble whose external momentum is itself integrated. A Euclidean scalar integral representing it has the form
$$
I(p,q)=\int\frac{d^4k}{(2\pi)^4}D(k)D(k+p)B(k+q),\qquad
D(k)=\frac1{k^2+m^2}.
$$
Here $D(k)$ denotes a propagator, distinct from the constant pole $D$ in the preceding algebra. Rename the finite bubble $b(k)=B(k)-B(0)$. The subgraph insertion replaces $B(k+q)$ with $b(k+q)$.

It grows only logarithmically at large $k$. But $d^4k\,D(k)^2\sim dk/k$, so the remaining integral still needs one overall subtraction. Subtract the *whole subtracted integrand* at $p=q=0$.

Before doing any integral, rearrange the difference as
$$
D(k)[D(k+p)-D(k)]\,b(k+q)
+D(k)^2[b(k+q)-b(k)] .
$$
- For fixed external momenta, $D(k+p)-D(k)=O(|k|^{-3})$ by subtracting the fractions. The bubble difference is $O(|k|^{-1})$ by differentiating its Feynman-parameter logarithm at large $k$.
- Including the radial measure, the two tails are bounded by constants times $(1+\ln |k|)dk/|k|^2$, which is integrable.
- At small Euclidean momentum $m>0$ keeps the denominators nonsingular. This gives a convergent representation for the momentum dependence of the second topology.
- External permutations change $p,q$ and use the same argument. Momentum-independent terms are fixed by the coupling condition.

> [!intuition] Ask which loop momentum is large
> - In one region a single internal momentum is huge while its neighbour stays comparable to the external momentum.
> - The high-momentum part then multiplies a very real low-momentum function. Replacing the subgraph by its local subtraction removes exactly that combination.
> - Only after this step is the remaining simultaneous high-momentum region local in the external data.

- The Euclidean zero-momentum subtraction used here differs by finite parts from the textbook's physical threshold condition.
- The calculation explains finiteness for these two topologies.
- A full timelike amplitude at all scattering angles with all diagram symmetry factors, and the all-orders forest formula, are outside this example.

## QED and different origins of divergences

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 6–7 and 10; Schwartz Part III*

- The physical mass follows from the propagator pole, its residue fixes field strength, and the renormalised charge needs a measurement or subtraction convention.
- Vertex and fermion field renormalisations in QED satisfy $Z_1=Z_2$ by the Ward–Takahashi identity. The photon vacuum polarisation is transverse.
- In momentum space it has tensor structure $(q^2\eta_{\mu\nu}-q_\mu q_\nu)\Pi(q^2)$ up to overall sign. Gauge-respecting regularisation and consistent counterterms retain these relations.

- Soft photon divergences come from low energy. Real emission below experimental resolution and virtual corrections both contribute to the same inclusive rate.
- Their infrared singularities cancel in the combined quantity. Soft logarithms and resolution dependence can remain.
- UV renormalisation sets short-distance parameters; it does not perform this real–virtual combination.

> [!example] Identify the regulator to remove · 🔵 Extra beyond
> - $\int_m^\Lambda dk/k=\ln(\Lambda/m)$ grows as the upper limit $\Lambda$ rises. $\int_\lambda^E dk/k=\ln(E/\lambda)$ grows as the lower regulator falls.
> - Both are logarithms, but the first models a UV effect and the second an infrared effect.


![[fig_qf08_loop.png|650]]
*The four-dimensional radial integrand of a scalar bubble tends to $1/k$ at high momentum, giving a logarithm.*

### Read mass and residue from the same denominator

> [!derivation] Derivation
> **1.** For a convention $D(p)=i/[p^2-m_0^2-\Sigma(p^2)+i0]$, the physical pole satisfies $m_{\rm phys}^2=m_0^2+\Sigma(m_{\rm phys}^2)$.
>
> **2.** Expand around it to find denominator $(p^2-m_{\rm phys}^2)[1-\Sigma'(m_{\rm phys}^2)]+\cdots$.
>
> **3.** The residue is $Z=[1-\Sigma'(m_{\rm phys}^2)]^{-1}$. Alternative self-energy sign conventions change both formulas consistently.
>
> **4.** The residue measures how strongly a chosen field couples to the one-particle pole and enters LSZ. An on-shell field renormalisation fixes it to one for that chosen rescaled field.

> [!intuition] Position, height and width are different fit questions
> - A detector spectrum may reveal where a peak sits, how steeply the inverse propagator changes and whether the state decays.
> - These inform mass, residue and width respectively. A mass counterterm cannot generally fix the slope of a momentum-dependent self-energy.

> [!pitfall] A subtracted loop is not usually zero
> - A renormalisation condition can force a loop correction to vanish at a reference point. Away from that point, the momentum dependence measures the shape the theory predicts.
> - Compare renormalised parameters specified in the same scheme before comparing numbers.

> [!connection] Why this matters in three tracks
> [[QF06 Perturbation Theory and QED Scattering]] explains pole residues and unitarity. [[QF14 Radiative and Collider Calculations]] uses a finite magnetic form factor. [[NP08 The Standard Model in Measurements]] connects total widths to both visible and invisible channels.

## Why a resolution cut belongs in the observable

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §§6.1–6.5 and 7.4*

- For sufficiently soft emitted momentum $k$, a radiation amplitude factors into the amplitude with no additional photon times a sum of external-line factors proportional to $p\cdot\varepsilon/(p\cdot k)$.
- The line already nearly on shell gives the inverse soft energy.
- Squaring produces a soft-energy factor proportional to $1/\omega^2$, while the massless one-particle measure $d^3k/(2\omega)$ contributes $\omega\,d\omega\,d\Omega/2$.
- Thus the unresolved real emission contains a $\int_{\lambda_{\rm IR}}^\Delta d\omega/\omega$ logarithm for detector cutoff $\Delta$ in the leading soft limit.
- The angular coefficient depends on charges and kinematics.
- A massive charge regulates a separate collinear enhancement, which need not cancel in a differential massless approximation without suitable inclusive definitions.

> [!derivation] Derivation · Track both logs with their signs
> **1.** If the coefficient for unresolved real radiation is $C>0$, the schematic real contribution is $C\ln(\Delta/\lambda_{\rm IR})$.
>
> **2.** The virtual correction to the exclusive channel contains the matching $-C\ln(E/\lambda_{\rm IR})$ with hard scale $E$. Adding gives $C\ln(\Delta/E)$.
>
> **3.** The artificial infrared regulator has gone.
>
> **4.** The detector resolution remains because a rate requiring no *resolved* photon is a different observable when $\Delta$ changes.
>
> **5.** The finite nonlogarithmic terms depend on the process and the definition of the cut.

> [!example] A detector cut changes a finite rate · 🔵 Extra beyond
> - Reduce $\Delta$ by a factor two at fixed hard scale. The leading logarithmic contribution shifts by $-C\ln2$. Compare two calculations only after confirming they use the same inclusive definition.
> - When $\ln(E/\Delta)$ is large, fixed-order perturbation theory can become unreliable even though the inclusive rate is finite.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Large-loop momenta"] --> B
  B["Regularised amplitudes"] --> C
  C["Counterterms"] --> D["Finite observables"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - Power counting detects candidate UV divergences. Regularisation defines intermediate expressions.
> - Counterterms absorb local UV contributions, while soft infrared effects cancel only in inclusive quantities with the appropriate resolution.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is $D$ for a six-point graph in four-dimensional $\phi^4$ theory?
2. Which equality does the QED Ward identity enforce in common renormalisation notation?

> [!solution]- Solutions
> 1. $D=-2$. Subgraphs can still diverge.
> 2. $Z_1=Z_2$ for the vertex and fermion wavefunction factors.

### Guided problem · Change a subtraction scale and verify a prediction

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

Model a one-loop observable by $A(E)=g(\mu)+b\,g(\mu)^2\ln(E/\mu)$ with $b>0$ and small $g$. Show how to move the subtraction scale by a factor two and verify that the observable does not change to the order kept.

> [!solution]- Worked solution
> 1. Differentiate at fixed $E$: $dA/d\ln\mu=\beta_g-b g^2+2b g\beta_g\ln(E/\mu)$. If $\beta_g$ begins at order $g^2$, the last term is order $g^3$. Independence through order $g^2$ fixes $\beta_g=b g^2$.
> 2. Take $g(2\mu)=g(\mu)+b g(\mu)^2\ln2+O(g^3)$. Insert this value and the shifted logarithm $\ln(E/\mu)-\ln2$ into $A(E)$. The extra tree shift cancels the change in the logarithm. Higher-order terms remain beyond the stated precision.
> 3. With illustrative $g(\mu)=0.10$, $b=1$, $E=4\mu$, the original expression gives $A\simeq0.11386$. If you move the scale to $2\mu$ and consistently discard all cubic terms, its tree shift and remaining log each supply about $0.00693$, giving the same result.
>
> **Final check.** A scale variation with fixed $g$ would instead change $A$ by $-b g^2\ln2$ and compare two input conventions inconsistently.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. At large Euclidean momentum, why is a scalar bubble logarithmic in four dimensions but ultraviolet finite in three?
2. Take $B(p)=10+0.4$ and $B(0)=10+0.1$ as a toy regulated graph. What is the subgraph-and-overall subtracted bubble-chain factor?
3. If a virtual correction contains $-a\ln(E/\lambda)$ and unresolved real emission gives $a\ln(\Delta E/\lambda)$, what remains when the regulator is removed?

> [!derivation]- Reasoning and checks
> 1. Two propagators yield $k^{-4}$. The radial measures scale as $k^3dk$ and $k^2dk$ respectively. The resulting tails $dk/k$ and $dk/k^2$ have different convergence at infinity. Positive mass can independently regulate the infrared.
> 2. Combine the two one-loop subtractions and the constant as $B(p)^2-2B(0)B(p)+B(0)^2=(0.3)^2=0.09$. Raising both regulator-dependent constants by a hundred leaves the answer unchanged. Subtracting only the squares would leave a growing cross term.
> 3. Add before taking the limit. The two $\ln\lambda$ terms cancel and the result is $a\ln(\Delta E/E)$. The remaining logarithm changes with the physical resolution, which defines the observable.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§6.1–6.5, 7.1, 7.4–7.5, 10.1–10.4.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] Part III, regulator dependence and loops.

