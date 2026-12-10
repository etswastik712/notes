---
title: "GT11 Matrix Lie Groups and Colour Representations"
subject: group-theory
type: chapter
chapter: 11
part: "II · Continuous symmetry"
depth: "Prerequisite · final-year UG to PG"
scope: [extra-book, extra-beyond]
by: [book, self-study]
status: draft
prereq: ["[[GT10 Symmetry Representations and Characters]]","[[DM11 The Lie Algebra of a Lie Group]]"]
tags: [subject/group-theory, type/chapter, extra/book, extra/beyond, src/book, status/draft]
---
# GT11 Matrix Lie Groups and Colour Representations

◀ [[GT10 Symmetry Representations and Characters]] · [[Group Theory - Course Map]]

<span class="scope-extra-book">extra · book</span> <span class="scope-extra-beyond">extra · beyond</span> · Prerequisite · final-year UG to PG

> [!syllabus] Self-study scope
> - 🟡 **Extra · book:** Matrix Lie groups and algebras, SU(2), SU(3), fundamental and adjoint representations, Casimirs and singlets.
> - 🔵 **Extra · beyond:** worked numerical scenarios, practice and visualisation developed for this vault.

> [!key] After this chapter you can
> - Connect unitary matrices to infinitesimal generators.
> - Decompose the colour products that occur in quark models.

## From transformations to generators

<span class="scope-extra-book">extra · book</span> *Hall `1, 3–5; Avtar group.lie-groups-algebras and group.casimir-operators*

- For $U\in SU(N)$ require $U^\dagger U=I$ and $\det U=1$. Set $U(t)=I+itT+O(t^2)$. From unitarity, $T^\dagger=T$.
- From the determinant derivative, $\operatorname{tr}T=0$. There are $N^2-1$ real parameters in a traceless Hermitian matrix.
- Mathematicians use the anti-Hermitian tangent $iT$ while physicists often call $T$ the generator. For a chosen Hermitian basis write $[T^a,T^b]=if^{abc}T^c$ and $\operatorname{tr}(T^aT^b)=\delta^{ab}/2$ in the fundamental representation.

> [!intuition] The algebra records what infinitesimal order matters
> - Move a tiny step along each of two group directions, then undo each in the same order. The leading remainder has order $st$ and is proportional to the commutator.
> - Commuting directions leave no such remainder.

- A [[Lie Algebra Representation]] respects this bracket. In SU(2), $T^a=\sigma^a/2$. The rotation group of ordinary three-space is covered twice by SU(2).
- The matrices $\pm U$ act identically on $\mathbf r\cdot\boldsymbol\sigma$ by conjugation. Spinors themselves respond to $U$ rather than to that conjugation.
- At angle $2\pi$, a spin-$\tfrac12$ spinor picks up $-1$.

> [!example] Dimensions · 🔵 Extra beyond
> SU(2) has three generators while SU(3) has eight. A colour quark lives in a three-dimensional representation although the Lie algebra of the group has dimension eight.

### See the algebra in a finite rotation

- For a spinor $U(\theta)=\exp(-i\theta\sigma_z/2)$, use $\sigma_z^2=I$ and separate the even and odd powers. This gives $U=\cos(\theta/2)I-i\sin(\theta/2)\sigma_z$.
- Acting by conjugation on $\sigma_x$ yields $\cos\theta\,\sigma_x+\sin\theta\,\sigma_y$, so $U(2\pi)=-I$ acts trivially on the physical rotation matrix but nontrivially on the spinor.
- Lie algebras describe the local commutator relations. The global group tells which finite transformations and periodicities they integrate to.
- SU(2) and SO(3) have the same rotation Lie algebra up to isomorphism and different global covers.

> [!derivation] Derivation · Compute an infinitesimal loop with the Pauli generators
> **1.** Let $U_x=e^{-i\epsilon T_x}$ and $U_y=e^{-i\epsilon T_y}$. The group commutator $U_x U_y U_x^{-1}U_y^{-1}$ expands at order $\epsilon^2$ to $I-\epsilon^2[T_x,T_y]$.
>
> **2.** With $[T_x,T_y]=iT_z$ it is a small rotation about the third generator. Reversing the two directions changes the sign at this order.
>
> **3.** This algebra also underlies curvature in [[QF10 Yang–Mills Fields and Gauge Fixing]].

- A representation is a homomorphism into linear maps on some vector space. Its derivative carries each group generator to a matrix on that space.
- The dimension of the representation is the number of basis states, while the dimension of the Lie group is the number of generator directions.
- For spin one, the representation space has three states, and for spin one-half it has two. Both use three SU(2) generators.
- A reducible representation may split into several blocks with independent Casimir values.

### Derive the representation carried by an antiquark and by a gluon

<span class="scope-extra-book">extra · book</span> *Fundamental, dual and adjoint representations*

> [!derivation] Derivation
> **1.** A colour vector $q$ transforms to $Uq$.
>
> - A complex-linear functional $w$ on colour space assigns the number $wq$. Demanding this pairing retain its value fixes $w\to wU^{-1}$.
> - In a column basis for the dual the matrix is $(U^{-1})^T=U^*$ for unitary $U$.
>
> **2.** Expanding $U=\mathbf1+i\theta^a T^a+\cdots$ gives
>
> $$
> U^*=\mathbf1+i\theta^a[-(T^a)^*]+\cdots.
> $$
>
> This is the minus sign in the antiquark generators.
>
> **3.** It expresses invariance of the pairing. Simply changing the signs of all generators while keeping the same complex matrices would generally fail their commutation rules.

A quark times a dual vector gives a matrix $X=qw$. General matrices are linear combinations of these products. Under a colour change $X\to UXU^{-1}$, so its trace is unchanged. Decompose
$$
X=(\mathrm{tr}X)\mathbf1/N+\big[X-(\mathrm{tr}X)\mathbf1/N\big].
$$
- The first component is invariant, giving a singlet. The traceless subspace is preserved and has dimension $N^2-1$.
- Why call it adjoint? An infinitesimal conjugation changes $X$ by $i\theta^a[T^a,X]$. Expand traceless $X$ on the generators $T^b$.
- Their brackets express precisely the Lie algebra acting on itself.
- For $SU(3)$ this gives

  $$
  \mathbf3\otimes\bar{\mathbf3}=\mathbf1\oplus\mathbf8.
  $$
- Gauge fields carry this adjoint colour under *global* changes of basis. A space-dependent transformation brings the additional derivative term of [[QF10 Yang–Mills Fields and Gauge Fixing]].

> [!intuition] Why a red–antired basis state is not itself white
> - A matrix with entries $(1,0,0)$ on its diagonal has trace one but also a nonzero traceless part. Its singlet projection is $\mathbf1/3$.
> - With the trace inner product the squared norm of that projection is $1/3$, and the other $2/3$ belongs to the octet.
> - A basis label and an irreducible representation answer different questions.

The decomposition establishes the possible colour sectors. Which sectors appear as isolated particles is a dynamical QCD question. Confinement cannot be deduced from a dimension count.

## Products, singlets and colour factors

<span class="scope-extra-book">extra · book</span> *Hall `1, 3–5; Avtar group.lie-groups-algebras and group.casimir-operators*

- The conjugate representation acts as $U^*$ on conjugate vectors, with Hermitian generators $-T^{a*}$. Identify $V\otimes V^*$ with matrices $M$ transforming as $UMU^\dagger$.
- Split $M=(\operatorname{tr}M)I/N+[M-(\operatorname{tr}M)I/N]$. This gives $3\otimes\bar3=1\oplus8$ in SU(3). The adjoint is the action on its algebra by conjugation.
- Three fundamentals have an invariant totally antisymmetric tensor $\epsilon_{ijk}$, since its transform is multiplied by $\det U=1$.
- Two fundamentals decompose into $\bar3\oplus6$ by antisymmetrising or symmetrising.

- The quadratic Casimir $T^aT^a=C_R I$ on an irreducible representation $R$. It commutes with every generator because the commutator contracts antisymmetric structure constants with a symmetric product.
- In the fundamental, taking a trace gives $C_F=(N^2-1)/(2N)$, hence $4/3$ in SU(3). For the adjoint $C_A=N$ in this normalisation.

> [!example] One operator compares two channels · 🔵 Extra beyond
> - On two constituents, $2T_1\cdot T_2=C_{\rm total}-C_1-C_2$. For a quark and antiquark, a singlet gives $T_1\cdot T_2=-4/3$, whereas an octet gives $(3-8/3)/2=1/6$.
> - This is the group factor behind the short-distance potentials in [[QF11 QCD and Colour Dynamics]].


![[fig_gt11_colour.png|650]]
*Colour products for a quark and antiquark split into a singlet and an octet.*

### Project onto colour-neutral and charged subspaces

- Use a normalised quark–antiquark singlet $|S\rangle=(|r\bar r\rangle+|g\bar g\rangle+|b\bar b\rangle)/\sqrt3$.
- Under $U\otimes U^*$ the amplitude matrix transforms as $I\mapsto UIU^\dagger=I$. A basis product $|r\bar r\rangle$ therefore has singlet weight $|\langle S|r\bar r\rangle|^2=1/3$.
- By contrast $|r\bar g\rangle$ corresponds to an off-diagonal traceless matrix and has no singlet component.
- The overlap is basis-dependent for such a trial colour state, whereas the singlet projection operator and subspace are representation invariants.

- For three fundamentals the totally antisymmetric amplitude tensor is $\epsilon_{ijk}/\sqrt6$. Acting with three group matrices produces $\det U$ times the original tensor.
- With $U\in SU(3)$ it stays fixed. With an arbitrary overall U(1) phase, all three factors would acquire the same phase and the determinant would no longer be one.
- This illustrates the role of the “special” condition. Differentiating the invariance in one generator gives $(T_1^a+T_2^a+T_3^a)|S_3\rangle=0$.
- It is the infinitesimal version used to test whether a product carries net colour.

> [!example] Predict a baryon pair factor inside the singlet · 🔵 Extra beyond
> - Square the total generator on the singlet. The three individual Casimirs contribute $3C_F=4$. Hence $2\sum_{i<j}T_i\cdot T_j=-4$.
> - Symmetry among the pairs gives $T_i\cdot T_j=-2/3$ on the singlet, the same antisymmetric pair factor obtained from $\bar3\subset 3\otimes3$.

> [!pitfall] Distinguish two SU(3)s
> - Colour labels how each quark couples to gluons. Flavour SU(3) is an approximate organisation of light $u,d,s$ states.
> - Equal dimensions and identical multiplication rules do not make the group actions physically interchangeable.

> [!connection] Use the blocks in two different tracks
> [[NP05 Hadrons Quarks and Discrete Symmetries]] uses the singlet to explain compatibility with Pauli statistics. [[QF11 QCD and Colour Dynamics]] uses the Casimir eigenvalues in exchange amplitudes and scale running.

## Map of this chapter

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

~~~mermaid
flowchart LR
  A["Matrix groups"] --> B
  B["Generators"] --> C
  C["Tensor products"] --> D["Singlets and invariant operators"]
~~~

## Summary

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

> [!summary]
> - The group composes finite transformations. The algebra describes their tangents and commutators. Fundamental, conjugate and adjoint representations describe different actions of the same group.

## Practice

<span class="scope-extra-beyond">extra · beyond</span> *Synthesis and checks for self-study*

1. How many generators does SU(4) have?
2. Why does the singlet in $V\otimes V^*$ correspond to the identity?

> [!solution]- Solutions
> 1. $4^2-1=15$.
> 2. It commutes with all group matrices under $M\mapsto U M U^\dagger$.

### Guided problem · Find which basis products contain colour singlets

<span class="scope-extra-beyond">extra · beyond</span> *Original study problem*

- Work in the simplified $3\otimes\bar3$ representation. Find the singlet projection of $|r\bar r\rangle-|g\bar g\rangle$ and of $|r\bar r\rangle+|g\bar g\rangle+|b\bar b\rangle$.
- Then classify the remainder.

> [!solution]- Worked solution
> 1. Translate each product into a matrix. The first is diagonal with trace zero, so its projection $\operatorname{tr}(M)I/3$ vanishes. It lies entirely in the adjoint subspace, regardless of overall normalisation.
> 2. The second is the identity and stays fixed under $UMU^\dagger$. It is entirely singlet and is normalised by dividing by $\sqrt3$ if the basis products are orthonormal.
> 3. For a general $M$, subtract its trace projection. The remainder is traceless and transforms by conjugation within that subspace. Computing a trace is simpler than expanding eight generator coefficients when you only need to test singlet overlap.
>
> **Final check.** The dimensions $1+8=9$ provide an independent count of the product space.

## Provenance

<span class="scope-extra-book">extra · book</span> *Reading and derivation references*

- [[Brian C. Hall - Lie Groups, Lie Algebras, and Representations (2015).pdf|Hall]], chs. 1, 3–5, matrix groups, Lie algebras and representations.
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=3|Avtar handbook, Matrix Lie groups and Lie algebras (group.lie-groups-algebras), PDF p. 3]]
- [[physics/mathematical-physics/books/avtar-mathematical-methods/groups-and-representations/lie.pdf#page=68|Avtar handbook, Casimir operators (group.casimir-operators), PDF p. 68]]

