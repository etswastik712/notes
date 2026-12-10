---
title: "QF09 Running Couplings and Effective Actions"
subject: qft
type: chapter
chapter: 9
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF08 Loop Corrections and Renormalisation]]","[[QF07 Path Integrals and Semiclassical Physics]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF09 Running Couplings and Effective Actions

◀ [[QF08 Loop Corrections and Renormalisation]] · [[Quantum Field Theory - Course Map]] · [[QF10 Yang–Mills Fields and Gauge Fixing]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** RG equations, operator dimensions, critical exponents, Wilson coefficients, OPE and the effective action.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Imagine two observers recording the same amplitude but choosing different subtraction momenta to define their couplings.
> - The beta function gives the change of the *reported coupling* needed for their predictions to agree. Integrating out a heavy species is another operation and requires matching at a common physical momentum.

> [!key] After this chapter you can
> - Solve a one-loop flow and interpret fixed points.
> - Match a heavy mediator to a local operator.
> - Distinguish the connected generator, 1PI effective action and Wilsonian action.

> [!definition] Definition · Running and matching
> Running changes the scale used to report a parameter within one effective description. Matching fixes parameters across two descriptions by requiring agreement for common low-energy measurements.

> [!assumption] Assumption · Scale hierarchy
> Expanding a heavy propagator in local operators assumes that the external invariant momenta are small compared with the heavy mass scale.

## Bare parameters give a scale equation

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11–13, 18; Schwartz on RG and EFT*

A physical quantity cannot depend on an arbitrary renormalisation scale $\mu$ once its parameters are converted consistently.

For renormalised $n$-point functions this produces a Callan–Symanzik equation of the form $(\mu\partial_\mu+\beta_i\partial_{g_i}+n\gamma_\phi)G^{(n)}=0$, with additional mass-running terms if present and $\gamma_\phi$ defined by the field normalisation.

The one-loop single-real-scalar result for $\lambda\phi^4/4!$ is $\beta_\lambda=3\lambda^2/(16\pi^2)$ in four dimensions, from the three bubble channels in [[QF08 Loop Corrections and Renormalisation]].

Integrating $d\lambda/\lambda^2=3d\ln\mu/(16\pi^2)$ gives
$$
\lambda(\mu)=\frac{\lambda(\mu_0)}{1-[3\lambda(\mu_0)/(16\pi^2)]\ln(\mu/\mu_0)} .
$$
Near the would-be pole the truncated perturbative expression loses reliability.

> [!example] Follow a weak coupling · 🔵 Extra beyond
> At $\lambda(\mu_0)=0.5$ and $\mu=2\mu_0$ the one-loop expression gives $\lambda\simeq0.5033$. A doubling of scale need not change a weakly coupled prediction much.

## Coarse-graining and critical behaviour

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11–13, 18; Schwartz on RG and EFT*

- In a Wilsonian description integrate out short waves and express the remaining action in fields rescaled to a common cutoff.
- Near a fixed point, linearising this map gives scaling directions. An operator of dimension $\Delta$ at the fixed point has coupling exponent $y=d-\Delta$.
- A relevant perturbation grows on moving to larger length; an irrelevant one shrinks. A dimensionless coupling with $y=0$ needs higher-order analysis.
- An interacting fixed point can change $\Delta$ by an anomalous dimension.

- In $d=4-\epsilon$, the scalar one-loop flow adds $-\epsilon\lambda$. Its nontrivial Wilson–Fisher root is $\lambda_*=16\pi^2\epsilon/3$.
- If a temperature-like scaling field has exponent $y_t$, rescale until $b^{y_t}|t|\sim1$. Since $\xi(t)=b\,\xi(b^{y_t}t)$, the correlation-length exponent is $\nu=1/y_t$.
- This accounts for universality across microscopic systems with the same long-distance fixed point.
- The nonlinear sigma model describes constrained angular degrees of freedom when a radial mode is heavy, and its coupling also admits an RG analysis.

> [!intuition] Lower resolution keeps the parameters you can still measure
> - A microscope with a coarser setting cannot determine every microscopic detail. Some changes in the microscopic model survive coarse-graining and affect large structures.
> - Others only affect small corrections.

### Compute how two perturbations compete

> [!derivation]+ Read a scaling exponent from the action
> **1.** For a Gaussian scalar in four dimensions $[\phi]=1$. A mass-squared term has $y=4-2=2$, a quartic is marginal at the classical level, and $\phi^6$ has $y=-2$.
>
> To compare descriptions at the same cutoff after coarse graining, write the old coordinate as $x=b x'$ with $b>1$. Preserving the free kinetic term requires $\phi(x)=b^{-1}\phi'(x')$ in four dimensions.
>
> For a perturbation $g_n\phi^n$ this gives
> $$
> \begin{aligned}
> d^4x&=b^4 d^4x',\qquad \partial_x\phi=b^{-2}\partial_{x'}\phi',\\
> \int d^4x\,(\partial_x\phi)^2&=b^{4-4}\int d^4x'\,(\partial_{x'}\phi')^2,\\
> \int d^4x\,g_n\phi^n&=\int d^4x'\,(b^{4-n}g_n)(\phi')^n,\\
> g_n'&=b^{y_n}g_n,\qquad y_n=4-n .
> \end{aligned}
> $$
> The volume factor competes with one inverse power of $b$ per field. A mass defect therefore grows by $4$ for $b=2$, while a small sextic coupling shrinks to $1/4$ of its previous value.
>
> **2.** The identification depends on the fixed point and definitions, because interacting fixed points include anomalous dimensions.

> [!derivation] Derivation · Check the two fixed points in $4-\epsilon$
> **1.** Write $\beta=-\epsilon\lambda+A\lambda^2$ with $A=3/(16\pi^2)$. At $\lambda=0$ the slope is $-\epsilon$.
>
> **2.** At $\lambda_\star=\epsilon/A$ it is $+\epsilon$. Solve $d(\delta\lambda)/d\ln\mu=\beta'(\lambda_\star)\delta\lambda$ to get $(\mu/\mu_0)^{\beta'}$.
>
> **3.** As $\mu$ decreases, positive slope attracts in this coupling direction.
>
> - Other perturbations, especially the mass direction, may still be relevant and must be tuned. RG stability refers to flow direction and to a particular perturbation.

> [!pitfall] Two sign conventions are used in the same discussion
> - $\mu$ increases toward shorter distances, while $b$ increases toward longer distances. If a deviation grows with $b$, it shrinks as $\mu$ increases.
> - Before deciding whether a fixed point attracts, specify the direction along which you integrate.

## Matching, local operators and the 1PI action

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 11–13, 18; Schwartz on RG and EFT*

- With a heavy scalar $X$ linearly coupled to a slowly varying source $J$, the classical Lagrangian after integration by parts is $-\tfrac12X(\Box+M^2)X+gXJ$.
- Substitute its field equation $X=g(\Box+M^2)^{-1}J$ to get $g^2J(\Box+M^2)^{-1}J/2$. Expand the inverse in $\Box/M^2$.
- The first local term is $g^2J^2/(2M^2)$, followed by derivative corrections. Matching fixes coefficients at a scale of order $M$.
- Running them to the experiment scale resums logs and operators with the same allowed quantum numbers can mix.

> [!example] How big is the next correction? · 🔵 Extra beyond
> With $|p^2|=0.01M^2$, a single propagator expansion has a next term one percent of the leading term before any symmetry or coefficient suppression.

- The operator product expansion writes a short-distance product as $\mathcal O_A(x)\mathcal O_B(0)\sim\sum_i C_i(x,\mu)\mathcal O_i(0,\mu)$.
- It separates scale-dependent coefficients from matrix elements, as in moments of deep inelastic scattering.
- The 1PI effective action is instead the Legendre transform of the connected generator, with mean field $\phi_{\rm cl}=\delta W/\delta J$ in a consistent source convention.
- Its derivatives generate 1PI vertices. For a constant background it gives an effective potential, and stationary points describe vacua.
- A Wilsonian action is defined using a momentum cutoff on the fields retained. These objects answer different questions and agree on observables when used consistently.


![[fig_qf09_flow.png|650]]
*Linearised RG flows near a fixed point show relevant and irrelevant deviations under coarse-graining.*

<!-- interactive:start (generated by scripts/embed_interactive.py; edit the tool in scripts/interactive/tools/, not this block) -->
> [!interactive]+ Interactive: One-loop running of the strong coupling
> Change the active flavour count and compare the strong coupling at two scales in a fixed-flavour model.
>
> ![[qf_colour_running.png|720]]
>
> **Try:** With five flavours and illustrative Λ = 0.20 GeV, compare 10 GeV and 100 GeV. The coupling falls from about 0.2095 to 0.1319.
>
> [▶ Open the tool in your browser](../Assets/interactive/qf_colour_running.html) · [absolute link](file:///home/swastik/Documents/notes/Assets/interactive/qf_colour_running.html) · all tools and coverage: [[Interactive Tools]]

<!-- interactive:end -->

### Derive a one-loop effective potential for a constant background

> [!derivation] Derivation
> **1.** Start with a real scalar and classical potential $V_0(\phi)=m^2\phi^2/2+\lambda\phi^4/4!$.
>
> **2.** Write $\phi=\varphi+\eta$ where $\varphi$ is constant.
>
> **3.** The quadratic fluctuation operator has effective mass $M^2(\varphi)=m^2+\lambda\varphi^2/2$. In the stable regime $M^2>0$, the one-loop contribution per volume is $\frac12\int d^d k/(2\pi)^d\ln[k^2+M^2(\varphi)]$, plus counterterms and a choice of constant vacuum offset.
>
> **4.** Differentiate with respect to $M^2$ to get the simpler tadpole integral $\frac12\int 1/(k^2+M^2)$. In dimensional regularisation the derivative after $\overline{\mathrm{MS}}$ subtraction is $M^2[\ln(M^2/\mu^2)-1]/(32\pi^2)$.
>
> **5.** Integrate back to obtain
> $$
> V_1(\varphi)=\frac{M^4(\varphi)}{64\pi^2}
> \left[\ln\!\left(\frac{M^2(\varphi)}{\mu^2}\right)-\frac32\right]
> $$
> up to the constant and tree parameters in the same scheme.
>
> **6.** The log can generate shape that is absent at tree level.
>
> - In the Coleman–Weinberg mechanism, one balances tree and loop contributions with consistent coupling counting, so the loop term can help set a symmetry-breaking scale.
> - A full scalar-QED calculation must include the gauge sector and a specified gauge and scheme.
>
> **7.** When the logarithm is large, RG improvement is needed before trusting the fixed-order potential.

> [!example] Track a scale choice in a stable scalar background · 🔵 Extra beyond
> - At one background value with $M^2=4\mu^2$, its one-loop bracket is $\ln4-1.5\simeq-0.114$. Choosing $\mu=M$ changes the explicit bracket to $-1.5$, and the running tree parameters change as well.
> - Compare full, consistently run predictions instead of interpreting this isolated one-loop term as a scale-independent energy shift.

> [!connection] What to carry between chapters
> - Use [[QF08 Loop Corrections and Renormalisation]] for the regulated tadpole and bubble logic. [[QF11 QCD and Colour Dynamics]] applies running in a gauge theory.
> - [[NP07 Weak Interactions Mixing and Neutrinos]] uses the heavy-propagator expansion to recover Fermi theory.

### A radiative minimum in massless scalar electrodynamics

<span class="scope-extra-book">extra · book</span> *QFT II · Coleman–Weinberg potential at leading nontrivial order*

> [!proposition] Proposition · A radiatively generated minimum
> In weakly coupled massless scalar electrodynamics with the stated loop counting, the leading effective potential can have a stable nonzero radial minimum.

> [!intuition] How a dimensionless theory remembers a length
> - Changing the energy at which you specify the coupling changes its numerical value. The minimum condition ties that running coupling to a physical scale.
> - Writing the potential in terms of $v$ is dimensional transmutation. A generic large tree quartic would swamp the small loop effect.

> [!derivation]+ Derivation · A radiatively generated minimum
>
> **1. Identify the background-dependent mass and leading terms.**
>
> - Consider a single complex scalar of electric charge $e$, with no classical mass and tree potential $\lambda\varphi^4/24$ along a real background $\Phi=\varphi/\sqrt2$.
> - The charge and quartic are independent inputs. Can a stationary point occur at a *nonzero* scale? The kinetic term $|D\Phi|^2$ gives the vector mass $m_A^2=e^2\varphi^2$.
> - A background-dependent zero-point energy can therefore change the shape of the potential. Work in Landau gauge in dimensional regularisation and choose the weak-coupling counting $\lambda=O(e^4/(16\pi^2))$.
> - Scalar fluctuation masses squared scale as $\lambda\varphi^2$, so their one-loop determinants are of order $\lambda^2\varphi^4/(16\pi^2)$ and are higher order in this counting.
>
> **2. Count vector modes before removing the regulator.**
>
> In $d=4-2\varepsilon$ there are $d-1$ transverse vector eigenmodes contributing the field-dependent Gaussian.
>
> A single bosonic log-determinant contributes $m_A^4[-1/\bar\varepsilon+\ln(m_A^2/\mu^2)-3/2]/(64\pi^2)$ before modified minimal subtraction, with $1/\bar\varepsilon=1/\varepsilon-\gamma_E+\ln4\pi$.
>
> Multiplying the pole by $3-2\varepsilon$ leaves a finite $+2$ in addition to $3(-3/2)$. This explains the vector constant $-5/6$ after factoring out three. Consequently
> $$
> V(\varphi)=\frac{\lambda}{24}\varphi^4+
> A\varphi^4\!\left[\ln\frac{e^2\varphi^2}{\mu^2}-\frac56\right],
> \qquad A=\frac{3e^4}{64\pi^2}.
> $$
>
> **3. Use stationarity to eliminate the quartic.**
>
> - Choose $\mu$ near $ev$ so that the logarithm is small near the stationary point $v>0$.
> - Differentiate:
>
>   $$
>   V'=\varphi^3[\lambda/6+4A(\ln(e^2\varphi^2/\mu^2)-1/3)].
>   $$
> - Enforcing $V'(v)=0$ trades the value of the dimensionless quartic at this scale for the scale $v$. Using this relation everywhere in $V$ yields $A\varphi^4[\ln(\varphi^2/v^2)-1/2]$.
>
> **4. Test stability and extract a scale ratio.**
>
> - Its second derivative at $v$ is $8Av^2>0$. Its value there is below the limiting value at the origin within this leading expression.
> - The leading scalar-to-vector mass-squared ratio is $8A/e^2=3e^2/(8\pi^2)$. This predicts a parametrically lighter radial excitation.

- An off-shell effective potential and its field coordinate depend on gauge and scheme. The example uses a specified gauge and leading power counting.
- A fully gauge-independent higher-order pole-mass extraction, or using the expression arbitrarily far away where large logarithms spoil the expansion, lies outside this calculation.

### Derive a short-distance operator expansion that can actually be tested

<span class="scope-extra-book">extra · book</span> *Free-field example of an operator product expansion*

> [!derivation] Derivation
> **1.** The operator product expansion says that two nearby insertions, viewed by distant probes, act like a sum of local insertions.
>
> - What sets the powers of distance? Work in the four-dimensional Euclidean free massless scalar. Its propagator $D(r)$ solves $-\nabla^2D=\delta^4(x)$.
> - Away from $r=0$ rotational invariance gives $(r^3 D')'=0$.
>
> **2.** Integrate over a small ball around the source.
>
> **3.** The three-sphere surface area is $2\pi^2r^3$, so $-2\pi^2r^3D'=1$.
>
> **4.** Integrating in $r$, with decay at infinity, gives $D=1/(4\pi^2r^2)$.
>
> **5.** The coefficient is fixed by the unit source.

For two elementary fields Wick's rule gives $\phi(x)\phi(0)=D(r)\mathbf1+:\!\phi(x)\phi(0)\!:$ inside correlators with the other insertions away from the pair. Colons subtract the vacuum contraction. The smooth remainder in such correlators can be expanded around zero. The first terms are
$$
\phi(x)\phi(0)\sim\frac{\mathbf1}{4\pi^2 r^2}
+:\!\phi^2(0)\!:+x^\mu:\!(\partial_\mu\phi)\phi\!:(0)+\cdots .
$$
- The left side has mass dimension two. Each derivative on the right gains one dimension and each $x^\mu$ loses one, so every term has the same total dimension.
- Taking a vacuum expectation value leaves just the first term here. For a more demanding check insert two distant fields at $y,z$.
- The identity term gives $D(x)D(y-z)$. The quadratic term gives $2D(y)D(z)$ to leading order, because each field at the origin can pair with either distant field.
- These reproduce the three Wick pairings of the exact four-point function as $x\to0$.

> [!intuition] A small pair has a recognisable signature from far away
> - The singular identity coefficient is common to every distant probe. The next coefficient multiplies a local operator whose matrix element remembers the state and the probe.
> - This is how the same coefficients can be useful in several measurements.

- Interactions can add logarithms and mix operators with matching quantum numbers. The free calculation supplies a derivation of the structure.
- An all-orders convergence theorem for interacting operator expansions is outside this chapter.

### Work through a two-operator mixing example

> [!derivation] Derivation
> **1.** Suppose two local operators with the same symmetries have scale derivative $\mu\,d\mathbf O/d\mu=-\gamma\mathbf O$.
>
> **2.** Write the effective interaction as $\mathbf C^T\mathbf O$. Its scale independence requires $\mu\,d\mathbf C/d\mu=\gamma^T\mathbf C$ at this order.
>
> **3.** This is why coefficient running uses the transpose of the operator matrix with these column conventions.
>
> **4.** If $\gamma$ is constant in the interval,
>
> $$
> \mathbf C(\mu)=\exp[\gamma^T\ln(\mu/\mu_0)]\mathbf C(\mu_0).
> $$
>
> **5.** For a running coupling replace the simple exponential by an integrated evolution, with scale ordering if the matrices at different scales do not commute.

> [!example] Generate a coefficient through mixing · 🔵 Extra beyond
> - In illustrative scaled units take $\gamma=\left(\begin{smallmatrix}0&0.1\\0&0\end{smallmatrix}\right)$ and $\mathbf C(\mu_0)=(1,0)^T$.
> - Since $(\gamma^T)^2=0$, the exponential stops at its linear term. At $\mu=\mu_0/2$, $C_2=0.1\ln(1/2)\simeq-0.0693$ even though $C_2(\mu_0)=0$.
> - The operator basis and matching inputs determine what this shift contributes to any matrix element. This is an algebra check, not a QCD anomalous-dimension matrix.

> [!pitfall] Running alone does not generate an observable dependence on an arbitrary scale
> - The operator matrix elements run oppositely to their coefficient combinations. Varying the coefficient without updating the operator is an inconsistent prediction.
> - Compare combinations defined in the same operator basis and subtraction scheme.

### Watch a real weak operator acquire a second colour contraction

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §18.2 · leading logarithms in the current–current sector*

- Below the $W$ mass, tree-level exchange can create a product of two colour-singlet left currents.
- Call this $Q_s=(\bar d_i\gamma^\mu P_L u_i)(\bar v_j\gamma_\mu P_L s_j)$ where $u,v$ here denote two up-type **quark fields**, and $i,j$ are colours.
- Choose distinct flavours for the two currents to isolate current–current mixing. Define $Q_x$ by interchanging the colours on the two unbarred fields.
- Gluons exchanged between the two currents insert $T^a_{ij}T^a_{kl}=(\delta_{il}\delta_{kj}-\delta_{ij}\delta_{kl}/N_c)/2$.
- Thus even a pure singlet-current initial condition needs both contractions when viewed at another scale. The identity fixes the relative colour weights.

To isolate the running, take the one-loop spin and graph sum from the weak-current calculation as an input. In the ordered basis $(Q_s,Q_x)$ and convention $\mu\,dC/d\mu=(\alpha_s/4\pi)\gamma_0^T C$, it gives
$$
\gamma_0=\begin{pmatrix}-6/N_c&6\\6&-6/N_c\end{pmatrix}.
$$
> [!assumption] Inputs to the scale evolution
> The common factor six in the displayed matrix comes from the one-loop graphs and their Dirac numerators. The colour identity accounts for the relative coefficient $-1/N_c$. Use $N_c=3$ and stay in an interval of scales with fixed active flavour content. The following steps derive the leading-log solution given that matrix.

> [!derivation]+ Find the combinations that evolve independently
> **1. Write out the coupled equations.** Put $t=\ln\mu$, $a_s=\alpha_s/(4\pi)$ and use the symmetry of $\gamma_0$. Multiplying the matrix by the coefficient vector gives
> $$
> \dot C_s=a_s(-2C_s+6C_x),\qquad
> \dot C_x=a_s(6C_s-2C_x).
> $$
> Each coefficient feeds the other. The columns differ only by interchange of $s$ and $x$, which suggests taking their sum and difference.
>
> **2. Change basis.** Set $C_+=C_s+C_x$ and $C_-=C_s-C_x$. Add and subtract the two derivatives *before* factorising:
> $$
> \begin{aligned}
> \dot C_+&=a_s[(-2+6)C_s+(6-2)C_x]=4a_s C_+,\\
> \dot C_-&=a_s[(-2-6)C_s+(6+2)C_x]=-8a_s C_- .
> \end{aligned}
> $$
> Thus $\gamma_+=4$ and $\gamma_-=-8$. The opposite signs allow one combination to shrink while the other grows.
>
> **3. Use the coupling to measure the change of scale.** The same $t$ governs $\dot\alpha_s=-\beta_0\alpha_s^2/(2\pi)$. Divide the logarithmic derivatives while $C_\pm$ is nonzero:
> $$
> \begin{aligned}
> \frac{d\ln|C_\pm|}{dt}&=\gamma_\pm\frac{\alpha_s}{4\pi},&
> \frac{d\ln\alpha_s}{dt}&=-\frac{\beta_0\alpha_s}{2\pi},\\
> \frac{d\ln|C_\pm|}{d\ln\alpha_s}
> &=\frac{\gamma_\pm\alpha_s/(4\pi)}{-\beta_0\alpha_s/(2\pi)}
> =-\frac{\gamma_\pm}{2\beta_0},\\
> \ln\left|\frac{C_\pm(\mu)}{C_\pm(M)}\right|
> &=-\frac{\gamma_\pm}{2\beta_0}\ln\frac{\alpha_s(\mu)}{\alpha_s(M)} .
> \end{aligned}
> $$
> The sign of a nonzero coefficient is preserved by this homogeneous equation. Exponentiating gives $C_\pm(\mu)=C_\pm(M)[\alpha_s(M)/\alpha_s(\mu)]^{\gamma_\pm/(2\beta_0)}$. A zero initial coefficient in this diagonal basis stays zero.

> [!example] Return to the original currents · 🔵 Extra beyond
> Take $C_s(M)=1$, $C_x(M)=0$, $\beta_0=9$ and an illustrative coupling ratio $1/2$. Then both initial $C_\pm$ equal one. Substitution and inversion of the change of basis give
> $$
> \begin{aligned}
> C_+(\mu)&=2^{-4/18}\simeq0.857,& C_-(\mu)&=2^{8/18}\simeq1.361,\\
> C_s(\mu)&=\tfrac12(C_++C_-)\simeq1.109,&
> C_x(\mu)&=\tfrac12(C_+-C_-)\simeq-0.252 .
> \end{aligned}
> $$
> At equal scales the coupling ratio is one, so $C_x$ returns to zero. At different scales this induced coefficient enters a physical amplitude with matrix elements evaluated at the same $\mu$.

> [!intuition] A colourless mediator can leave a coloured bookkeeping problem
> - The heavy boson is already gone at these energies.
> - Quarks still exchange gluons after the local weak interaction has been matched, and a gluon can connect quarks originally belonging to different currents.
> - That is the physical process represented by the off-diagonal entries.

Flavour thresholds require matching, and contracting a same-flavour quark pair can bring in additional operators. The full hadronic weak Hamiltonian and next-to-leading matching are outside this two-operator illustration.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Regulated theory"] --> B
  B["Change of scale"] --> C
  C["Running couplings"] --> D["Effective predictions"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Renormalisation-scale dependence compensates explicit logarithms. Integrating out heavy modes produces a hierarchy of local operators. Fixed points organise critical behaviour.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. What is the canonical mass dimension of $\phi^6$ in four free spacetime dimensions?
2. In the scalar example, what happens at $\lambda=0$?

> [!solution]- Solutions
> 1. Six. Its coefficient has dimension $-2$.
> 2. The one-loop beta function vanishes; this is the Gaussian fixed point.

### Guided problem · Build the first two EFT operators for slow scattering

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

Integrate out a scalar mediator $X$ of mass $M$ coupled to $J$ as in the chapter. At spacelike momentum $p^2=-Q^2$ compare the exact factor to the approximation with and without the first derivative operator at $Q/M=0.2$ and $Q/M=0.8$.

> [!solution]- Worked solution
> 1. With $\Box\to-p^2$, the inverse is $M^{-2}/[1+Q^2/M^2]$. Let $x=Q^2/M^2$. The constant term is one in units of $M^{-2}$, and the next approximation is $1-x$. The next omitted term is $+x^2$.
> 2. At $Q/M=0.2$, $x=0.04$. The exact factor is $0.96154$, the constant estimate $1$, and the first derivative estimate $0.96$. The latter has fractional error $0.0016$. At $Q/M=0.8$, $x=0.64$ gives exact $0.60976$ and derivative estimate $0.36$, with fractional error $0.4096$.
> 3. The expansion gains predictivity only when the estimated omitted powers are small for the observable. Other operators with the same dimension can occur when permitted by the symmetries and depend on the matching theory. The single-mediator example isolates only one such contribution.
>
> **Final check.** The fractional error after truncating at $1-x$ is exactly $x^2$ here because $(1-x)(1+x)=1-x^2$.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Why is the identity term in the free scalar OPE proportional to $r^{-2}$ rather than $r^{-4}$?
2. In the radiative potential $V=A\varphi^4[\ln(\varphi^2/v^2)-1/2]$, calculate $V'(v)$ and $V''(v)$ without using the quoted result.
3. What happens to the two weak colour coefficients when the two renormalisation scales coincide?

> [!derivation]- Reasoning and checks
> 1. The two fields each have mass dimension one and the identity has dimension zero. Its coefficient must carry dimension two. Integrating the Green equation over a four-ball fixes the full coefficient to $1/(4\pi^2r^2)$.
> 2. The derivative of the logarithm contributes $2/\varphi$ and cancels the derivative of the constant term. Thus
>
> $$
> V'=4A\varphi^3\ln(\varphi^2/v^2).
> $$
>
> Differentiation again gives $12A\varphi^2\ln(\varphi^2/v^2)+8A\varphi^2$. At $v$ these give zero and $8Av^2$.
> 3. The coupling ratio becomes one, so both powers in $C_\pm$ become one for singlet matching. Then $C_s=(1+1)/2=1$ and $C_x=(1-1)/2=0$. Mixing accumulated only across the interval in scale.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§11.1–11.6, 12.1–12.5, 13.1–13.3, 18.1–18.5.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on RG and effective field theory.

