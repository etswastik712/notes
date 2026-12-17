---
id: mt3184-differential-geometry-and-lie-groups/2026-12-06-final-exam
aliases: [MT3184 Final exam, Final exam]
tags: [mt3184, exam, final]
trust_tier: agent_written
---
# Final exam (2026-12-06)

## Covered
The exam paper (IISER Pune, Final Exam, 2026 August Semester, MT3184: Differential Geometry, instructor Tejas Kalelkar, dated 26-11-2026, 2 hrs, 40 marks) and the instructor's handwritten solutions. Standing assumptions in the instructions: $G$ is a connected Lie group with $\mathfrak g = \mathrm{Lie}(G)$, and $M$ is a smooth compact manifold.

The solutions PDF (`DG Final solutions.pdf`) is handwritten and read by OCR; A4 in particular is heavily garbled in the OCR text layer, and the rest contains OCR noise, so check the PDF for exact notation.

### Questions and solutions

1. **(5 points)** Let $H = \{A \in GL(3, \mathbb C) : \det(A) \in \mathbb R\}$. Prove that $H$ is a Lie subgroup of $GL(3, \mathbb C)$.
   - **Solution (A1):**
     - *Subgroup:* $I \in H$ ($\det I = 1 \in \mathbb R$). For $A, B \in H$, $\det(AB) = \det(A)\det(B) \in \mathbb R$, so $AB \in H$; for $A \in H$, $\det(A^{-1}) = (\det A)^{-1} \in \mathbb R$, so $A^{-1} \in H$.
     - *Closedness:* $\det : GL(3, \mathbb C) \to \mathbb C \setminus \{0\}$ is a polynomial map in the entries, hence continuous. Since $\mathbb R \setminus \{0\}$ is closed in $\mathbb C \setminus \{0\}$, $H = \det^{-1}(\mathbb R \setminus \{0\})$ is closed in $GL(3, \mathbb C)$.
     - By the Closed Subgroup Theorem, $H$ is an embedded Lie subgroup of $GL(3, \mathbb C)$.
   - **Practises:** Closed Subgroup Theorem (Thm 20.12), polynomial/continuous maps on matrix groups.

2. **(5 points)** Prove that if $G$ is abelian, then $\mathfrak g$ is abelian.
   - **Solution (A2):**
     - Consider the inversion map $i : G \to G$, $i(g) = g^{-1}$. Because $G$ is abelian, $i(gh) = (gh)^{-1} = h^{-1}g^{-1} = g^{-1}h^{-1} = i(g)i(h)$, so $i$ is a group homomorphism, and it is smooth by definition of a Lie group; thus $i$ is a Lie group homomorphism.
     - *Claim:* $di_e(X_e) = -X_e$ (so $i_* X = -X$) for all $X \in \mathfrak g$. Indeed, $m \circ (\mathrm{id}_G, i) : G \to G$ is the trivial constant homomorphism $g \mapsto e$. Differentiating at $e$ yields $dm_{(e,e)}(X_e, di_e(X_e)) = 0$, i.e., $X_e + di_e(X_e) = 0$, so $di_e(X_e) = -X_e$.
     - Since $i_* : \mathfrak g \to \mathfrak g$ is a Lie algebra homomorphism, for all $X, Y \in \mathfrak g$:
       $$[X, Y] = [-X, -Y] = [i_* X, i_* Y] = i_*[X, Y] = -[X, Y],$$
       hence $[X, Y] = 0$. Thus $\mathfrak g$ is abelian.
   - **Practises:** differential of inversion and multiplication at $e$, induced Lie algebra homomorphism $i_*$.

3. **(5 points)** Prove that $\mathbb R^n$ is the only simply-connected abelian $n$-dimensional Lie group.
   - **Solution (A3):**
     - Let $G$ be a simply-connected abelian $n$-dimensional Lie group. By Q2, $\mathfrak g = \mathrm{Lie}(G)$ is an abelian $n$-dimensional Lie algebra.
     - Let $\varphi : \mathfrak g \to \mathbb R^n$ be any linear isomorphism. Since $\mathfrak g$ is abelian, $\varphi([X, Y]) = 0 = [\varphi(X), \varphi(Y)]$ when $\mathbb R^n$ carries the trivial Lie bracket, so $\varphi$ is a Lie algebra isomorphism $\mathfrak g \xrightarrow{\sim} \mathbb R^n \cong \mathrm{Lie}(\mathbb R^n)$.
     - Since both $G$ and $\mathbb R^n$ are simply-connected Lie groups with isomorphic finite-dimensional Lie algebras, the Lie correspondence between simply-connected Lie groups and finite-dimensional Lie algebras (Cor 20.20) yields a Lie group isomorphism $\Phi : G \to \mathbb R^n$.
   - **Practises:** Lie correspondence (injectivity / Cor 20.20), abelian Lie groups and trivial brackets.

4. **(5 points)** Let $f, g \in C^\infty(M)$, let $X, Y \in \mathfrak X(M)$. Show that
   $$[fX, gY] = fg[X, Y] + (fXg)Y - (gYf)X.$$
   - **Solution (A4):**
     - In `DG Final solutions.pdf`, the handwritten proof works in local coordinates ($X = \sum X^i \partial_i$, $Y = \sum Y^j \partial_j$), though the intermediate algebra in the OCR text layer is heavily garbled (check the PDF for the coordinate calculation).
     - Direct verification on any $h \in C^\infty(M)$ via the Leibniz rule:
       $$[fX, gY](h) = fX(g\,Yh) - gY(f\,Xh) = f(Xg)(Yh) + fg\,X(Yh) - g(Yf)(Xh) - fg\,Y(Xh) = \big(fg[X,Y] + (fXg)Y - (gYf)X\big)(h).$$
   - **Practises:** Lie bracket as commutator of derivations, product rule for vector fields.

5. **(6 points)** Prove that any Lie subgroup of $G$ is an integral manifold of an involutive distribution in $G$.
   - **Solution (A5):**
     - Let $H \le G$ be a Lie subgroup with Lie algebra $\mathfrak h \cong T_e H \subset T_e G$. Define $D_g = d(L_g)_e(T_e H) \subset T_g G$ for all $g \in G$.
     - Since $d(L_g)_e : T_e G \to T_g G$ is a linear isomorphism, it restricts to an isomorphism $T_e H \xrightarrow{\sim} D_g$. Picking a basis $X_1, \dots, X_k$ of left-invariant vector fields in $\mathfrak g$ whose values at $e$ span $T_e H$, $(X_1)_g, \dots, (X_k)_g$ is a smooth global frame for $D$, so $D$ is a smooth rank-$k$ distribution.
     - *Involutivity:* Since $X_1, \dots, X_k$ lie in the subalgebra corresponding to $T_e H$, $[X_i, X_j]_g \in D_g$ for all $i, j$ and all $g \in G$. Any local sections $V, W$ of $D$ on an open $U \subset G$ can be written $V = \sum_i f^i X_i$, $W = \sum_j h^j X_j$ with $f^i, h^j \in C^\infty(U)$. By Q4, $[V, W]$ is a $C^\infty(U)$-linear combination of $[X_i, X_j]$ and $X_i$, so $[V, W]_g \in D_g$ for all $g \in U$. Thus $D$ is involutive.
     - *Integral manifold:* For every $h \in H$, left translation on $H$ is a diffeomorphism, so $T_h H = d(L_h)_e(T_e H) = D_h$. Therefore $H$ is an integral manifold of $D$ (Thm 19.25).
   - **Practises:** left-invariant distributions (Lemma 19.24 / Thm 19.25), involutivity via Q4.

6. **(6 points)** Suppose that $M$ admits a nowhere vanishing vector field. Show that there exists a smooth map $F : M \to M$ such that $F$ is homotopic to the identity and for all $x \in M$, $F(x) \neq x$.
   - **Solution (A6):**
     - Let $V \in \mathfrak X(M)$ satisfy $V_p \neq 0$ for all $p \in M$. Because $M$ is compact, $V$ is complete and has a global flow $\theta : \mathbb R \times M \to M$.
     - For each $p \in M$, pick a chart $(U, \varphi)$ centred at $p$ with $V_q = \sum_{i=1}^m V^i(q)\partial_i|_q$. Since $V_p \neq 0$, some component $V^j(p) \neq 0$; shrink $U$ so that $V^j(q) \neq 0$ for all $q \in U$.
     - Choose an open neighbourhood $(-\varepsilon_p, \varepsilon_p) \times V_p$ of $(0, p)$ in $\mathbb R \times M$ with $\theta((-\varepsilon_p, \varepsilon_p) \times V_p) \subset U$. Then $\frac{\partial \theta^j}{\partial t}(t, q) = V^j(\theta(t, q)) \neq 0$ (of constant sign) on $(-\varepsilon_p, \varepsilon_p) \times V_p$, so $\theta^j(t, q) - \theta^j(0, q) = \int_0^t \frac{\partial \theta^j}{\partial s}(s, q)\,ds \neq 0$ for $t \in (-\varepsilon_p, \varepsilon_p) \setminus \{0\}$ and $q \in V_p$. Hence $\theta(t, q) \neq q$ on $((-\varepsilon_p, \varepsilon_p) \setminus \{0\}) \times V_p$.
     - By compactness of $M$, the open cover $\{V_p\}_{p \in M}$ has a finite subcover $\{V_{p_1}, \dots, V_{p_N}\}$. Pick $\varepsilon \in (0, \min_{1 \le i \le N} \varepsilon_{p_i})$ (e.g. $\varepsilon = \frac{1}{2}\min_i \varepsilon_{p_i} > 0$).
     - Set $F(q) = \theta(\varepsilon, q)$. Then $F : M \to M$ is smooth, and for every $q \in M$, $q \in V_{p_i}$ for some $i$ with $0 < \varepsilon < \varepsilon_{p_i}$, so $F(q) \neq q$.
     - Define $H : M \times [0, 1] \to M$ by $H(q, s) = \theta(s\varepsilon, q)$. Then $H$ is smooth with $H(q, 0) = \theta(0, q) = q$ and $H(q, 1) = \theta(\varepsilon, q) = F(q)$, so $F$ is homotopic to $\mathrm{id}_M$.
   - **Practises:** completeness of vector fields on compact manifolds, global flows, compactness arguments.

7. **(8 points)** For any $g \in G$, let $R_g : G \to G$ be $R_g(h) = hg$. Let $\mathrm{Ad}$ denote the adjoint representation of $G$. Let $X, Y \in \mathfrak g$, $t \in \mathbb R$, $e \in G$ the identity, and $\theta_t$ the flow of $X$.
   - **(a)** Prove that $(\mathrm{Ad}(g)Y)_e = dR_{g^{-1}}(Y_g)$.
     - *Solution (A7a):* Conjugation is $C_g = R_{g^{-1}} \circ L_g$. Since $\mathrm{Ad}(g) = (C_g)_*$ and $Y$ is left-invariant ($d(L_g)_e(Y_e) = Y_g$),
       $$(\mathrm{Ad}(g)Y)_e = d(C_g)_e(Y_e) = d(R_{g^{-1}})_g\big(d(L_g)_e(Y_e)\big) = d(R_{g^{-1}})_g(Y_g).$$
   - **(b)** Prove that $R_{\exp(tX)} = \theta_t$.
     - *Solution (A7b):* The maximal integral curve of $X$ starting at $e$ is $\alpha(t) = \exp(tX)$, and the maximal integral curve starting at $g$ is $t \mapsto \theta_t(g)$. Since $X$ is left-invariant, $L_g$ sends integral curves of $X$ to integral curves of $X$: for $\gamma = L_g \circ \alpha$, $\gamma(0) = g$ and $\gamma'(t) = d(L_g)_{\alpha(t)}(X_{\alpha(t)}) = X_{\gamma(t)}$. By uniqueness of maximal integral curves starting at $g$, $\theta_t(g) = \gamma(t) = g\exp(tX) = R_{\exp(tX)}(g)$ for all $g \in G$, so $\theta_t = R_{\exp(tX)}$.
   - **(c)** Prove that $\mathrm{Ad}_*(X)(Y) = [X, Y]$.
     - *Solution (A7c):* Differentiating at $t = 0$ and combining (a) and (b) (with $R_{\exp(-tX)} = \theta_{-t}$ and $\exp(tX) = \theta_t(e)$):
       $$(\mathrm{Ad}_*(X)(Y))_e = \left.\frac{d}{dt}\right|_{t=0} (\mathrm{Ad}(\exp(tX))Y)_e = \left.\frac{d}{dt}\right|_{t=0} d(R_{\exp(-tX)})_{\exp(tX)}(Y_{\exp(tX)}) = \left.\frac{d}{dt}\right|_{t=0} d(\theta_{-t})_{\theta_t(e)}(Y_{\theta_t(e)}) = (\mathcal L_X Y)_e = [X, Y]_e.$$
       Since both $\mathrm{Ad}_*(X)(Y)$ and $[X, Y]$ are left-invariant vector fields in $\mathfrak g$ (determined by their values at $e$), $\mathrm{Ad}_*(X)(Y) = [X, Y]$.
   - **Practises:** adjoint representation $\mathrm{Ad}$ and $\mathrm{Ad}_* = \mathrm{ad}$ (Thm 20.27), flow of left-invariant vector fields, Lie derivative $\mathcal L_X Y = [X, Y]$.

## From the post
Final exam and its solutions.

## Files
- [Final.pdf](https://drive.google.com/file/d/1QMo-gTaWB-gW9nEXckkxMGaGiOYOnNVD/view?usp=drive_web): the exam paper, read in full.
- [DG Final solutions.pdf](https://drive.google.com/file/d/10wZsE8vdKHKquEy3e1IWRbv6IX-r_8K1/view?usp=drive_web): handwritten instructor solutions, read by OCR; A4's local-coordinate algebra is heavily garbled and other solutions have minor OCR noise, so check the PDF for exact details.

## Related
- [[mt3184-differential-geometry-and-lie-groups/2026-11-06-october-26-30]]: Closed Subgroup Theorem (Q1)
- [[mt3184-differential-geometry-and-lie-groups/2026-10-26-hw9]]: abelian Lie group $\iff$ abelian Lie algebra (Q2)
- [[mt3184-differential-geometry-and-lie-groups/2026-11-16-november-9-13]]: Lie correspondence (Q3), flows of left-invariant fields and $\mathrm{Ad}_* = \mathrm{ad}$ (Q7)
- [[mt3184-differential-geometry-and-lie-groups/2026-11-06-november-2-6]]: Lie subgroups as integral manifolds of involutive distributions, Thm 19.25 (Q5)
- [[mt3184-differential-geometry-and-lie-groups/2026-10-16-october-12-16]]: flows, completeness, and Lie derivative $\mathcal L_V W = [V, W]$ (Q6, Q7)
- [[mt3184-differential-geometry-and-lie-groups/2026-11-18-november-16-20]]: $\mathrm{Ad}$, $\mathrm{ad}$, and abelian group $\iff$ abelian Lie algebra (Q2, Q7)
- [[mt3184-differential-geometry-and-lie-groups/2026-11-16-hw11]]: homework on $\mathrm{Ad}$, $\mathrm{ad}$, and flows of left-invariant fields (Q7)

<!-- kurooto:materialf5e4398f -->
## Concepts in DG Final solutions
[[zettel/involutive-distribution-from-a-lie-subgroup]]
<!-- /kurooto:materialf5e4398f -->
