---
title: "QF10 Yang–Mills Fields and Gauge Fixing"
subject: qft
type: chapter
chapter: 10
part: "III · QFT II"
depth: "QFT II · postgraduate"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[QF03 Noether Currents and the Electromagnetic Field]]","[[GT11 Matrix Lie Groups and Colour Representations]]","[[QF07 Path Integrals and Semiclassical Physics]]"]
tags: [subject/qft, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# QF10 Yang–Mills Fields and Gauge Fixing

◀ [[QF09 Running Couplings and Effective Actions]] · [[Quantum Field Theory - Course Map]] · [[QF11 QCD and Colour Dynamics]] ▶

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · QFT II · postgraduate

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Non-Abelian connections, curvature, parallel transport, pure gauge, gauge fixing, Faddeev–Popov ghosts and BRST.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!intuition] Starting point
> - Colour components are complex amplitudes referred to a local internal basis. Changing bases at one event independently of its neighbour changes a naive finite difference.
> - A connection tells you how to transport the neighbouring vector before subtracting it. The matrices need not commute, so transport order matters.

> [!key] After this chapter you can
> - Derive the commutator term in a non-Abelian field strength.
> - Read the interactions and explain the role of ghosts.

> [!definition] Definition · Connection and gauge orbit
> A connection specifies how to compare internal vectors at nearby events. The gauge orbit of a potential consists of all representatives related to it by allowed local changes of internal basis.

> [!assumption] Assumption · Perturbative gauge fixing
> Work near a background where the chosen gauge condition intersects an orbit locally with an invertible gauge-fixing operator after residual zero modes are accounted for.

## A local basis change requires a connection

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 15–16; Avtar group.lie-groups-algebras*

Take a matter field $\psi'=U(x)\psi$ in a representation of a Lie group. With $D_\mu=\partial_\mu-igA_\mu$, requiring $D'_\mu\psi'=UD_\mu\psi$ gives
$$
A'_\mu=UA_\mu U^{-1}-\frac{i}{g}(\partial_\mu U)U^{-1}.
$$
Compute $[D_\mu,D_\nu]=-igF_{\mu\nu}$. Applying it to a test field cancels derivatives on that field and leaves
$$
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu-ig[A_\mu,A_\nu],
\qquad F_{\mu\nu}'=UF_{\mu\nu}U^{-1}.
$$
- The trace $\mathcal L=-\tfrac12\operatorname{tr}F_{\mu\nu}F^{\mu\nu}=-\tfrac14F^a_{\mu\nu}F^{a\mu\nu}$ is gauge invariant.
- Squaring the derivative and commutator terms produces quadratic, cubic and quartic gauge pieces with couplings fixed by one $g$.
- The Abelian derivative part survives if the commutator vanishes.
- For an open path, the ordered parallel transporter transforms with a group matrix at each endpoint; the trace on a closed path is the Wilson loop.

> [!intuition] Compare a vector only after transporting its basis
> - Moving along a path can rotate internal coordinates. Difference of the endpoint components includes this change of coordinates unless a connection compensates it.
> - Traversing a loop compares two possible ways to transport back to the same point.

> [!example] A nonzero constant-field commutator · 🔵 Extra beyond
> In SU(2), choose $A_x=aT^1,A_y=bT^2$. Then $F_{xy}=gabT^3$. With $a=2,b=3,g=0.5$ the coefficient is $3$ in consistent units, even though both derivatives vanish.

### Carry the commutator through an infinitesimal loop

For a constant matrix connection along each segment, small transport lengths $\delta x,\delta y$ give exponentials of $X=ig A_x\delta x$ and $Y=ig A_y\delta y$.

One orientation of the completed loop is $e^X e^Y e^{-X}e^{-Y}$. **Multiply in the order travelled.** Let $O(3)$ collect products of total degree at least three in the side lengths.

In each product keep $XY$ distinct from $YX$:
$$
\begin{aligned}
e^Xe^Y&=1+X+Y+\tfrac12X^2+XY+\tfrac12Y^2+O(3),\\
e^Xe^Ye^{-X}&=1+Y+XY-YX+\tfrac12Y^2+O(3),\\
e^Xe^Ye^{-X}e^{-Y}&=1+XY-YX+O(3)\\
&=1-g^2[A_x,A_y]\delta x\,\delta y+O(3).
\end{aligned}
$$
- In the second line, the rightmost $-X$ multiplies the existing $Y$ from the right and produces $-YX$. This is precisely where noncommutativity enters.
- Reversing the loop reverses the sign.
- For slowly varying components along the loop, evaluating the opposite segments at slightly displaced points supplies derivative differences.
- The combined correction is proportional to $F_{xy}\delta x\delta y$ with orientation determining its sign.

> [!intuition] Only the full circuit comes back to a comparable place
> - A basis at the end of an open path changes independently of the initial basis. For a loop the endpoints share the same local basis, so the holonomy changes only by conjugation.
> - Taking a trace eliminates that remaining basis rotation.

### Check the pure-gauge case by transporting matter

> [!derivation] Derivation
> **1.** Start from $A_\mu=0$ and transform to $A'_\mu=-(i/g)(\partial_\mu U)U^{-1}$.
>
> - Acting on $\psi'=U\psi$, the transformed derivative gives
>
>   $$
>   D'_\mu(U\psi)=U\partial_\mu\psi.
>   $$
>
>   Commuting two such derivatives gives zero because partials commute.
>
> **2.** Thus $F'=0$ despite a generally nonzero potential.
>
> **3.** The argument is local and assumes a smooth $U$ on the patch. Global holonomies on nontrivial domains can still carry information that cannot be removed by one globally admissible gauge choice.

## Choose representatives without changing observables

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder chs. 15–16; Avtar group.lie-groups-algebras*

- The naive path integral counts many potentials on the same gauge orbit. Insert a gauge condition $G[A]=0$ and the determinant of the infinitesimal change of $G[A^\theta]$ along that orbit.
- For covariant Lorenz gauge this operator is proportional to $\partial^\mu D_\mu$ in the adjoint representation.
- Exponentiating its determinant gives anticommuting scalar ghost fields $\bar c,c$. In Abelian theory $D_\mu$ is just $\partial_\mu$ on the gauge parameter, so the corresponding determinant is field independent.
- Non-Abelian ghosts couple to gauge fields and contribute inside loops. Physical external states obey the gauge constraints.
- BRST combines gauge variation with a ghost parameter into a nilpotent symmetry.
- Its perturbative identities constrain counterterms and pair unphysical components so amplitudes between physical states have the expected unitarity properties.

> [!example] Count the free spectrum before interactions · 🔵 Extra beyond
> - SU(3) has eight gauge potentials with four spacetime components each. In the free massless limit the physical helicity count is $8\times2=16$ per nonzero momentum.
> - The covariant gauge's intermediate components and ghosts are bookkeeping for amplitudes, not additional observable asymptotic particles.


![[fig_qf10_commutator.png|650]]
*Transport around a small loop detects the noncommuting connection even when its components are constant.*

### Locate the ghost coupling in the determinant

- Let $U=I+ig\theta^aT^a+O(\theta^2)$ in the matter convention used above.
- The gauge potential then varies as

  $$
  \delta A_\mu=\partial_\mu\theta-ig[A_\mu,\theta].
  $$
- For $G[A]=\partial^\mu A_\mu$, the variation is $\partial^\mu D^{\rm adj}_\mu\theta$. The Jacobian for reaching the selected representative is the determinant of that differential operator.
- A Gaussian integral over paired Grassmann variables supplies one determinant rather than its inverse, giving the ghost action $\int\bar c\,\partial D^{\rm adj}c$ up to signs from the chosen convention.
- Expanding $D^{\rm adj}$ yields both propagation and a ghost–gauge vertex. In simple Abelian covariant gauges the operator reduces to $\partial^2$, so the determinant is independent of $A$.
- The comparison explains why QED does not need interacting ghosts in that gauge.

> [!pitfall] A covariant gauge calculation retains unphysical variables temporarily
> - External physical states satisfy the constraints. Individual virtual contributions may depend on a gauge parameter and include ghosts.
> - Study unitarity or gauge independence only after combining the contributions the identities relate. The elementary orbit argument assumes a perturbative neighbourhood where the gauge condition selects a usable representative.

> [!connection] Compare the two kinds of curvature directly
> [[DM19 Metrics Connections and Curvature]] measures transport around a loop in tangent spaces. Here the loop acts in an internal representation with a different connection and source. [[QF11 QCD and Colour Dynamics]] specifies the internal representation and turns its matrix algebra into measurable colour factors.

### Why the ghost must transform as well

<span class="scope-extra-book">extra · book</span> *Perturbative BRST algebra in the matter convention of this chapter*

> [!proposition] Proposition · Closure of the BRST transformations
> In the stated gauge convention, nilpotence on matter fixes the ghost variation. The same choice makes the transformation square to zero on the ghost and the connection.

> [!intuition] Why removing redundant states has a consistent algebra
> - If a state is a BRST variation, applying the BRST charge once more annihilates it. The space of variations therefore fits inside the space annihilated by the charge.
> - This allows one to identify two annihilated states differing by a variation when describing physical polarisations.
> - The quotient would fail to be defined this way if the operation did not square to zero.

> [!derivation]+ Derivation · Closure of the BRST transformations
>
> **1. Use the graded product rule on the matter field.**
>
> An infinitesimal gauge change on matter is $\delta\psi=ig\theta\psi$. Replace its commuting parameter by an anticommuting matrix $c=c^aT^a$ and denote the resulting odd operation by $s$, so $s\psi=igc\psi$.
>
> “Odd” means $s(c\psi)=(sc)\psi-c(s\psi)$ because moving the operation past one ghost gives a minus sign. Demanding that two successive operations give zero now determines the ghost's own change:
> $$
> s^2\psi=ig(sc)\psi+g^2cc\psi=0
> \quad\Longrightarrow\quad sc=ig\,cc .
> $$
>
> **2. Identify the Lie algebra component.**
>
> - This product belongs to the Lie algebra after scalar extension by the ghosts. Indeed $c^ac^b$ is antisymmetric, so $cc=\tfrac12 c^ac^b[T^a,T^b]$.
> - With $[T^a,T^b]=if^{abc}T^c$ we get $sc^c=-g f^{abc}c^ac^b/2$. In the Abelian case it vanishes immediately.
>
> **3. Verify nilpotence on the remaining fields.**
>
> - Another application gives $s^2c=ig[(sc)c-c(sc)]=0$ by associativity. On the gauge field set $sA_\mu=D_\mu c$. Applying $s$ again gives $D_\mu(sc)-ig\{D_\mu c,c\}$, where both factors in the anticommutator are odd.
> - The product rule gives $D_\mu(cc)=(D_\mu c)c+c(D_\mu c)$, so these terms cancel too. This is the meaning of *nilpotence* here.

This algebra assumes a locally usable gauge fixing and a symmetry-preserving quantum prescription. Global gauge copies and a nonperturbative definition of BRST cohomology are outside the perturbative course.

## Derive the sourced Yang–Mills equation

<span class="scope-extra-book">extra · book</span> *Peskin–Schroeder §§15.2, 16.1*

> [!derivation] Derivation
> **1.** Vary $F_{\mu\nu}$ using
>
> $$
> D_\mu^{\rm adj}X=\partial_\mu X-ig[A_\mu,X].
> $$
>
> - The change is
>
>   $$
>   \delta F_{\mu\nu}=D_\mu^{\rm adj}\delta A_\nu-D_\nu^{\rm adj}\delta A_\mu.
>   $$
> - In the action density $-\tfrac12\operatorname{tr}F^2$, antisymmetry and trace cyclicity combine the two terms.
>
> **2.** Integrate the derivative and commutator by parts *inside the trace*, producing $2\operatorname{tr}[(D_\mu F^{\mu\nu})\delta A_\nu]$. Defining $J^\nu$ by matter variation $-2\operatorname{tr}(J^\nu\delta A_\nu)$ gives the convention $D_\mu F^{\mu\nu}=J^\nu$.
>
> **3.** The sign of a component current depends on the chosen matter-coupling convention. Under a gauge transformation both sides rotate adjointly.

> [!derivation] Derivation · Check covariant conservation without choosing a gauge
> **1.** Apply $D_\nu$ to the field equation.
>
> **2.** Because $F^{\mu\nu}$ is antisymmetric,
>
> $$
> D_\nu D_\mu F^{\mu\nu}=\tfrac12[D_\nu,D_\mu]F^{\mu\nu}.
> $$
>
> **3.** The commutator is proportional to $[F_{\nu\mu},F^{\mu\nu}]$ with the summed indices, which vanishes in Cartesian coordinates using a diagonal metric, and therefore tensorially.
>
> **4.** Thus $D_\nu J^\nu=0$. The right side need not have zero componentwise ordinary divergence. Gauge fields can exchange colour with matter, and the full statement is covariant.

> [!intuition] Rotate the internal measuring axes as you compare neighbouring currents
> - Saying a colour current is conserved requires indicating how you compare its components at different events. The connection supplies that comparison.
> - A physical gauge-invariant result can be extracted after the gauge-dependent pieces are assembled.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Local basis change"] --> B
  B["Gauge connection"] --> C
  C["Curvature and self-coupling"] --> D["Gauge-fixed quantum amplitudes"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> Covariance fixes the connection rule. Its commutator creates gluon self-interactions. Gauge fixing and the ghost determinant handle redundant functional integration.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. If every $A_\mu$ is proportional to a single generator, what happens to $[A_\mu,A_\nu]$?
2. When is a Wilson line's trace gauge invariant without extra endpoint fields?

> [!solution]- Solutions
> 1. It vanishes.
> 2. For a closed loop, so the two endpoint conjugations occur at the same point.

### Guided problem · Check a non-Abelian field using two equivalent calculations

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Use $A_x=aT^1,A_y=bT^2$ in SU(2) with all other components zero and no coordinate variation. Derive its local field strength and the leading holonomy of a small rectangle.
- Rotate both components by a constant group element and determine what happens to their trace invariant.

> [!solution]- Worked solution
> 1. Derivatives vanish and $-ig[A_x,A_y]=-ig\,ab\,iT^3=gabT^3$. The gauge curvature is nonzero although the components are constant. The expansion of $e^Xe^Ye^{-X}e^{-Y}$ with $X=ig aT^1\delta x$ and $Y=ig bT^2\delta y$ gives commutator $-ig^2abT^3\delta x\delta y$ for that ordering. It agrees in magnitude with $igF_{xy}$ times the area and has the orientation sign fixed by the chosen ordering.
> 2. For a constant $U$ the derivative term in the gauge transformation vanishes. Both potentials and their commutator transform by conjugation. Their field strength remains nonzero, while $\operatorname{tr}(F_{xy}^2)=g^2a^2b^2/2$ is unchanged because of cyclicity.
> 3. If both potentials instead share one generator, the field strength is zero for this constant example and the rectangular holonomy is the identity. Thus nonzero coordinates $A_x,A_y$ alone cannot decide between the two cases.
>
> **Final check.** The trace of the small loop starts responding at quadratic order in the area correction because the linear curvature generator is traceless. A nonzero generator and a gauge-invariant trace can start at different orders.

### Test the derivation on a changed assumption

<span class="scope-extra-beyond">extra · beyond</span> *Original practice*

1. Can two constant gauge potentials along perpendicular spatial directions have zero field strength?
2. Why is the ghost transformation proportional to the Lie bracket rather than the symmetric generator product?
3. A gauge transformation acts on a Wilson line as $W\to U_fWU_i^{-1}$. Under what condition does its trace remove the endpoint dependence?

> [!derivation]- Reasoning and checks
> 1. The derivative terms vanish. If both are proportional to the same generator their commutator vanishes too. Potentials along two noncommuting generators can yield a nonzero field even though they are constant.
> 2. Under interchange $a,b$, $c^ac^b$ changes sign. Contracting it with the symmetric anticommutator gives zero term by term in the summed pair. The antisymmetric generator bracket survives.
> 3. When the line closes, $U_f=U_i$ at the common endpoint. Cyclicity then gives
>
> $$
> \mathrm{tr}(U_iWU_i^{-1})=\mathrm{tr}W.
> $$
>
> For an open line one can instead attach matter factors with compensating endpoint transformations.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Michael E. Peskin, Daniel V. Schroeder - An Introduction To Quantum Field Theory (2018).pdf|Peskin–Schroeder]] §§15.1–15.4 and 16.1–16.6.
- [[Matthew D. Schwartz - Quantum Field Theory and the Standard Model (2013).pdf|Schwartz]] on gauge invariance, non-Abelian quantisation and ghosts.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=3|Avtar, Matrix Lie groups and Lie algebras (group.lie-groups-algebras), PDF p. 3]].

