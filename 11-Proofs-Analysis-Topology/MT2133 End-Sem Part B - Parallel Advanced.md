---
title: "MT2133 End-Sem Part B: Parallel Advanced Material"
aliases: [MT2133 End-Sem B, End-sem advanced, Proofs end-sem part B]
subject: analysis
type: exam-prep
scope: [extra-beyond]
by: [own-notes]
status: draft
prereq: [MT2133 End-Sem Part A - Taught Material]
tags: [subject/analysis, type/exam-prep, extra/beyond, src/own-notes, status/draft, quiz/proofs, quiz/pa-induction, quiz/pa-strong, quiz/pa-wop]
---
# MT2133 End-Sem, Part B: harder material parallel to what was taught

◀ [[MT2133 End-Sem Part A - Taught Material]] · [[Proofs, Analysis and Topology - Course Map]]

> [!abstract] What this note is
> - Results that were **not** in the lectures or assignments, but are the natural harder versions of them: the kind of thing an end-sem "prove that…" can ask using only the taught tools (PMI, strong induction, WOP, the black boxes, the $\mathbb Z$ construction, the group axioms).
> - Everything here is 🔵 (my selection and proofs). ★ = closest to the taught material, so do these first.
> - Same layout as Part A: Definition → Theorem → Proof (collapsed) → Questions (solutions collapsed). Numbering B1.1, B1.2, …
> - **Budget ≈ 40 min:** do all ★ items (≈ 25 min), then the mixed exam set in §B8.

---

## B1. Induction: harder standard results

> [!theorem] ★ B1.1 Bernoulli's inequality
> For $x\ge-1$ and $n\in\mathbb N$: $(1+x)^n\ge1+nx$.

> [!proof]- Proof
> Base: equality. Step: $(1+x)^{k+1}=(1+x)^k(1+x)\ge(1+kx)(1+x)$. **This multiplication needs $1+x\ge0$**, which is where $x\ge-1$ is used. The right side is $1+(k+1)x+kx^2\ge1+(k+1)x$.

> [!theorem] ★ B1.2 $n!>2^n$ for $n\ge4$
> Base $24>16$. Step: $(k+1)!=(k+1)k!>(k+1)2^k\ge2\cdot2^k$ since $k+1\ge2$.

> [!theorem] ★ B1.3 Sums
> $$\sum_{k=1}^nk^2=\frac{n(n+1)(2n+1)}6,\qquad\sum_{k=1}^nk^3=\Big(\frac{n(n+1)}2\Big)^2,\qquad\sum_{k=0}^{n-1}r^k=\frac{r^n-1}{r-1}\ (r\ne1).$$

> [!proof]- Proof (steps only)
> Squares: $\frac{k(k+1)(2k+1)}6+(k+1)^2=\frac{(k+1)(2k^2+7k+6)}6=\frac{(k+1)(k+2)(2k+3)}6$.
> Cubes: $\frac{k^2(k+1)^2}4+(k+1)^3=\frac{(k+1)^2(k^2+4k+4)}4=\frac{(k+1)^2(k+2)^2}4$.
> Geometric: $\frac{r^k-1}{r-1}+r^k=\frac{r^{k+1}-1}{r-1}$.

> [!theorem] ★ B1.4 Divisibility batch (same pattern as A8 Q6(c))
> For all $n\in\mathbb N$: $3\mid4^n-1$; $7\mid11^n-4^n$; $5\mid n^5-n$; $9\mid n^3+(n+1)^3+(n+2)^3$.

> [!proof]- Proof (the step identity in each)
> - $4^{k+1}-1=4(4^k-1)+3$.
> - $11^{k+1}-4^{k+1}=11(11^k-4^k)+7\cdot4^k$. The trick is to add and subtract $11\cdot4^k$.
> - $(k+1)^5-(k+1)=(k^5-k)+5(k^4+2k^3+2k^2+k)$.
> - Going from $n$ to $n+1$ replaces $n^3$ by $(n+3)^3$, and $(n+3)^3-n^3=9n^2+27n+27=9(n^2+3n+3)$. Base: $1+8+27=36$.

> [!theorem] ★ B1.5 De Moivre (the engine behind $\mu_n$ in A10)
> $(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta$ for $n\in\mathbb N$.

> [!proof]- Proof
> Step: multiply $(\cos k\theta+i\sin k\theta)(\cos\theta+i\sin\theta)$ and use the addition formulas $\cos(A+B)=\cos A\cos B-\sin A\sin B$, $\sin(A+B)=\sin A\cos B+\cos A\sin B$. Consequence: $z_1=\cos\frac{2\pi}n+i\sin\frac{2\pi}n$ satisfies $z_1^k=z_k$, so $\mu_n=\langle z_1\rangle$ is cyclic.

> [!theorem] B1.6 Binomial theorem
> $(x+y)^n=\sum_{k=0}^n\binom nkx^ky^{n-k}$, using Pascal's rule $\binom{n}{k-1}+\binom nk=\binom{n+1}k$.

> [!proof]- Proof sketch
> Multiply the formula for $n$ by $(x+y)$, shift the index in the $x$-part, and combine the coefficients of $x^ky^{n+1-k}$ by Pascal's rule. Pascal's rule itself: put $\frac{n!}{(k-1)!(n-k+1)!}+\frac{n!}{k!(n-k)!}$ over the common denominator $k!(n+1-k)!$.

> [!theorem] ★ B1.7 $|\mathcal P(A)|=2^n$ if $|A|=n$
> Induction on $n$. $\mathcal P(\emptyset)=\{\emptyset\}$. If $A'=A\cup\{x\}$ with $x\notin A$, then $\mathcal P(A')$ is the **disjoint** union of $\mathcal P(A)$ (subsets without $x$) and $\{B\cup\{x\}:B\in\mathcal P(A)\}$ (subsets with $x$), and the second is in bijection with $\mathcal P(A)$. So $2^n+2^n=2^{n+1}$. (Compare Cantor: $|A|<|\mathcal P(A)|$; here $n<2^n$, which is also a quick induction.)

> [!theorem] B1.8 Generalised De Morgan, and the triangle inequality for $n$ terms
> $\big(\bigcup_{i=1}^nA_i\big)^c=\bigcap_{i=1}^nA_i^c$; $|x_1+\dots+x_n|\le|x_1|+\dots+|x_n|$.
> Both by induction: group the first $n$ terms as one, apply the two-term law, then the hypothesis. *(The two-term law is the base case and is also used in the step.)*

> [!theorem] ★ B1.9 Strengthening the hypothesis
> $\sum_{k=1}^n\frac1{k^2}\le2$ cannot be proved by induction directly: the hypothesis "$\le2$" leaves no room for the next term. Prove the **stronger** $\sum_{k=1}^n\frac1{k^2}\le2-\frac1n$.

> [!proof]- Proof
> Base $1\le1$. Step: $2-\frac1k+\frac1{(k+1)^2}\le2-\frac1{k+1}\iff\frac1{(k+1)^2}\le\frac1k-\frac1{k+1}=\frac1{k(k+1)}$. True.
> **Lesson:** a stronger statement gives a stronger hypothesis to use in the step.

> [!example] ★ B1.10 Spot the error: "all horses are the same colour"
> "Proof": $P(n)$: any $n$ horses have one colour. $P(1)$ is true. Step: from $k+1$ horses, remove the first: the rest share a colour; remove the last: the rest share a colour; the two groups overlap, so all match.
> **Error:** for $k=1$ (going from 1 to 2 horses) the two groups $\{h_2\}$ and $\{h_1\}$ **do not overlap**. The step fails at exactly one value, which breaks the whole chain. Same moral as A8 Q7(a): check that the step is valid for **every** $k$ from the base on.

> [!example] B1.11 Trominoes
> A $2^n\times2^n$ board with any one square removed can be tiled by L-trominoes. Step: cut into four $2^{n-1}\times2^{n-1}$ quarters; the missing square is in one quarter; put one tromino at the centre covering one corner square of each of the other three quarters; now each quarter has exactly one square missing, so the hypothesis tiles each.

> [!theorem] B1.12 AM–GM by forward–backward induction
> $\frac{x_1+\dots+x_n}n\ge\sqrt[n]{x_1\cdots x_n}$ for $x_i\ge0$.
> **Forward:** $n=2$ is $(\sqrt{x}-\sqrt y)^2\ge0$; from $n$ to $2n$, apply the $n$ case to each half and then the $2$ case to the two means. This gives all $n=2^k$. **Backward:** from $n$ to $n-1$, apply the $n$ case to $x_1,\dots,x_{n-1}$ together with $x_n=A$ (their mean). Details: [[Forward-Backward Induction]].

---

## B2. Strong induction: harder standard results

> [!theorem] ★ B2.1 Fundamental theorem of arithmetic, existence
> Every $n\ge2$ is a product of primes.

> [!proof]- Proof (strong induction from 2)
> If $n$ is prime, done (a product of one prime). Otherwise $n=ab$ with $2\le a,b<n$; by the strong hypothesis both $a$ and $b$ are products of primes, so $n$ is too. **Ordinary induction fails here:** $P(n-1)$ says nothing about the factors $a,b$.

> [!theorem] ★ B2.2 Fibonacci facts ($F_1=F_2=1$, $F_{n}=F_{n-1}+F_{n-2}$)
> (a) $F_n<2^n$. (b) $\sum_{i=1}^nF_i=F_{n+2}-1$. (c) $\gcd(F_n,F_{n+1})=1$. (d) Cassini: $F_{n+1}F_{n-1}-F_n^2=(-1)^n$ ($n\ge2$). (e) Binet: $F_n=\frac{\varphi^n-\psi^n}{\sqrt5}$, $\varphi,\psi=\frac{1\pm\sqrt5}2$.

> [!proof]- Proofs
> (a) Two bases; $F_{k+1}<2^k+2^{k-1}<2^{k+1}$.
> (b) Ordinary induction: $F_{k+2}-1+F_{k+1}=F_{k+3}-1$.
> (c) A common divisor of $F_n,F_{n+1}$ divides $F_{n+1}-F_n=F_{n-1}$; descend to $\gcd(F_1,F_2)=1$ (or by WOP: take the least $n$ where it fails).
> (d) Base $n=2$: $2\cdot1-1=1$. Step: $F_{k+2}F_k-F_{k+1}^2=(F_{k+1}+F_k)F_k-F_{k+1}(F_k+F_{k-1})=F_k^2-F_{k+1}F_{k-1}=-(-1)^k$.
> (e) $\varphi,\psi$ are roots of $x^2=x+1$, so $\varphi^{k+1}=\varphi^k+\varphi^{k-1}$ (same for $\psi$); strong induction with the two bases $F_1=F_2=1$.

> [!theorem] ★ B2.3 Linear recurrences (the A9 Q1(b) pattern)
> If $a_n=pa_{n-1}+qa_{n-2}$ and $x^2=px+q$ has distinct roots $\alpha,\beta$, then $a_n=A\alpha^n+B\beta^n$; for a repeated root $\alpha$, $a_n=(A+Bn)\alpha^n$. Constants come from $a_1,a_2$; the proof is strong induction with two bases.

> [!example] B2.4
> (a) $a_1=1,a_2=5,a_n=5a_{n-1}-6a_{n-2}$: roots $2,3$; $a_n=3^n-2^n$ (check $a_3=19=27-8$).
> (b) $c_1=4,c_2=12,c_n=4c_{n-1}-4c_{n-2}$ (same recurrence as A9 Q1(b), new start): $c_n=(n+1)2^n$. Step: $4(k+1)2^k-4k2^{k-1}=2^{k+1}(2k+2-k)=(k+2)2^{k+1}$.

> [!theorem] ★ B2.5 The coin (Frobenius) problem, generalising A9 Q1(c) and Quiz Q5
> For coprime $a,b\ge2$, $ab-a-b$ is **not** of the form $ax+by$ ($x,y\ge0$), and every larger integer is. ($3,5\to7$; $4,5\to11$; $4,7\to17$; $5,7\to23$.)

> [!proof]- Proof of the "not" part
> Suppose $ab-a-b=ax+by$. Then $ab=a(x+1)+b(y+1)$. So $a\mid b(y+1)$, and since $\gcd(a,b)=1$, $a\mid y+1$, so $y+1\ge a$. Likewise $x+1\ge b$. Then $a(x+1)+b(y+1)\ge2ab>ab$. Contradiction.
> "Every larger integer": strong induction with $a$ base cases $ab-a-b+1,\dots,ab-b$, step back by $a$. (The base cases need checking; in an exam the numbers are specific.)

> [!theorem] B2.6 Binary representation
> Every $n\in\mathbb N$ is a sum of distinct powers of 2. Strong induction: if $n$ is even, $n=2m$ with $m<n$, so double the representation of $m$; if $n$ is odd, $n-1$ is even ($n=1$ is $2^0$), represent it, and add $2^0$, which is not yet used because $n-1$ is even.

> [!example] B2.7 Chocolate bar
> Breaking an $n$-square bar into single squares always takes exactly $n-1$ breaks, whatever order you break in. Strong induction: the first break gives pieces of sizes $a+b=n$, needing $(a-1)+(b-1)$ further breaks, total $1+(a-1)+(b-1)=n-1$.

---

## B3. WOP and elementary number theory

> [!theorem] ★ B3.1 Bézout
> For $a,b\in\mathbb Z$ not both $0$, the least positive element $d$ of $\{ax+by:x,y\in\mathbb Z\}$ is $\gcd(a,b)$.

> [!proof]- Proof (WOP + division, the pattern of Part A Thm 8.12)
> The set has positive elements (e.g. $a^2+b^2$), so by WOP a least one $d=ax_0+by_0$ exists. Divide: $a=qd+r$, $0\le r<d$; then $r=a(1-qx_0)+b(-qy_0)$ is in the set, so $r>0$ would contradict minimality. So $d\mid a$; likewise $d\mid b$. Any common divisor $c$ divides $ax_0+by_0=d$, so $d$ is the greatest.

> [!theorem] ★ B3.2 Euclid's lemma, and uniqueness of prime factorisation
> If $p$ is prime and $p\mid ab$ then $p\mid a$ or $p\mid b$. Hence factorisation into primes is unique up to order.

> [!proof]- Proof
> If $p\nmid a$ then $\gcd(p,a)=1$, so $1=px+ay$; multiply by $b$: $b=pbx+aby$, and $p$ divides both terms.
> **Uniqueness by WOP:** let $n$ be the least number with two different factorisations $p_1\cdots p_r=q_1\cdots q_s$. Then $p_1\mid q_1\cdots q_s$, so $p_1=q_j$ for some $j$ (Euclid, applied repeatedly). Cancel it: $n/p_1<n$ has two different factorisations, contradicting minimality.

> [!theorem] ★ B3.3 $\sqrt n$ is irrational unless $n$ is a perfect square (WOP)
> *(Generalises A9 Q3(c) and Quiz Q6 without any divisibility lemma.)*

> [!proof]- Proof
> Suppose $\sqrt n=p/q$ is rational and not an integer. Let $m=\lfloor\sqrt n\rfloor$, so $0<\sqrt n-m<1$. Let $D=\{q\in\mathbb N:q\sqrt n\in\mathbb Z\}$, nonempty; $q=\min D$. Put $q'=q(\sqrt n-m)=q\sqrt n-qm\in\mathbb Z$. Then $0<q'<q$, and $q'\sqrt n=qn-m(q\sqrt n)\in\mathbb Z$, so $q'\in D$. This contradicts minimality.

> [!theorem] B3.4 More irrationality
> $\sqrt p$ for prime $p$ (Euclid's lemma version of the Quiz Q6 proof); $\log_23$ ($2^a=3^b$ with $a,b\ge1$ would make an even number equal an odd one); $\sqrt2+\sqrt3$ (if rational $r$, then $\sqrt3=r-\sqrt2$, so $3=r^2-2r\sqrt2+2$, making $\sqrt2$ rational).

> [!theorem] ★ B3.5 Infinitely many primes
> Given primes $p_1,\dots,p_k$, the number $N=p_1\cdots p_k+1\ge2$ has a prime divisor (A9 Q3(a)) that cannot be any $p_i$ (it would divide $1$).

> [!theorem] B3.6 Where WOP fails
> $\mathbb Z$, $\mathbb Q_{\ge0}$, $\mathbb R_{\ge0}$ are not well-ordered by $\le$: $\{-1,-2,\dots\}$ has no least element, and $\{1/n\}$ or $(0,1)$ has none either. A nonempty subset of $\mathbb Z$ that is **bounded above** has a **greatest** element: apply Part A Thm 3.3 to $\{-a\}$.

---

## B4. Finite sets: what induction gives you after the black boxes

> [!theorem] ★ B4.1 Pigeonhole, general form
> If $m>n$, no map $N_m\to N_n$ is injective. *(BB 1 plus restriction to $N_{n+1}$.)* Typical use: among $n+1$ integers two are congruent mod $n$.

> [!theorem] ★ B4.2 Self-maps of a finite set
> For $f:N_n\to N_n$: injective $\iff$ surjective $\iff$ bijective.

> [!proof]- Proof
> Injective ⇒ surjective: Part A Q5.1.
> Surjective ⇒ injective: let $g(y)=\min f^{-1}(y)$ (WOP; no axiom of choice needed). Then $f\circ g=\mathrm{id}$ and $g$ is injective, hence surjective by the first part, hence a bijection with $f=g^{-1}$.

> [!theorem] B4.3 Arithmetic of finite sets
> (a) $A\sim N_m$, $B\sim N_n$, $A\cap B=\emptyset\Rightarrow A\cup B\sim N_{m+n}$ via $h=f$ on $A$, $h=m+g$ on $B$.
> (b) $A\times B\sim N_{mn}$: induction on $n$, since $A\times N_{k+1}=(A\times N_k)\sqcup(A\times\{k+1\})$.
> (c) The image of a finite set is finite: label $A\cong N_k$, send each $y\in f(A)$ to the least label of a preimage; this injects $f(A)$ into $N_k$, then apply BB 2.
> (d) Every nonempty finite **totally** ordered set has a maximum (induction on size; compare A4 Q8(b) for posets, where only a *maximal* element is guaranteed).

> [!theorem] B4.4 Dedekind-infinite (beyond)
> $A$ is infinite $\iff$ $A$ is equivalent to a proper subset of itself. "⇐" is the Lecture 18 Corollary. "⇒" needs a countably infinite subset $\{a_1,a_2,\dots\}\subseteq A$ (this uses the axiom of countable choice); then shift $a_i\mapsto a_{i+1}$ and fix everything else (the Hilbert-hotel map of A8 Q5).

---

## B5. More on $\mathbb Z$

> [!theorem] ★ B5.1 Embedding $\mathbb N\hookrightarrow\mathbb Z$
> $\iota(n)=[n+1,1]$ is injective and preserves $+$ and $\cdot$.

> [!proof]- Proof
> Injective: $(m+1,1)\sim(n+1,1)\iff m+2=n+2\iff m=n$ (cancellation).
> $\iota(m)+\iota(n)=[m+n+2,2]=[m+n+1,1]$. Check: $(m+n+2)+1=2+(m+n+1)$.
> $\iota(m)\iota(n)=[(m+1)(n+1)+1,\ (m+1)+(n+1)]=[mn+m+n+2,\ m+n+2]\sim[mn+1,1]$.

> [!theorem] ★ B5.2 Every integer is $\iota(n)$, $0$, or $-\iota(n)$, exactly one
> For $[a,b]$, use trichotomy in $\mathbb N$. If $a=b+x$: $(a,b)\sim(x+1,1)$, so it is $\iota(x)$. If $a=b$: it is $0$. If $b=a+x$: $(a,b)\sim(1,x+1)$, so it is $-\iota(x)$. "Exactly one" also follows from trichotomy.

> [!theorem] B5.3 Order, distributivity, no zero divisors
> - $[a,b]<[c,d]\iff a+d<b+c$. **Well defined:** if $a+b'=a'+b$, then $a+d<b+c\iff a+d+b'<b+c+b'\iff a'+b+d<b+c+b'\iff a'+d<c+b'$ (uses $x<y\iff x+z<y+z$ in $\mathbb N$).
> - $x(y+z)=xy+xz$: expand both sides in pairs; the same eight products appear.
> - $xy=0\Rightarrow x=0$ or $y=0$: by B5.2, write $x=\pm\iota(m)$, $y=\pm\iota(n)$; then $xy=\pm\iota(mn)\ne0$.

> [!theorem] B5.4 The same construction gives $\mathbb Q$
> On $\mathbb Z\times(\mathbb Z\setminus\{0\})$: $(a,b)\sim(c,d)\iff ad=bc$. **Transitivity needs cancellation of a nonzero factor**, i.e. B5.3 (no zero divisors): from $ad=bc$ and $cf=de$ get $adf=bcf=bde$, so $d(af-be)=0$ with $d\ne0$.

---

## B6. Groups: standard results one step beyond A10

> [!theorem] ★ B6.1 Basic laws
> $(ab)^{-1}=b^{-1}a^{-1}$; $(a^{-1})^{-1}=a$; cancellation $ab=ac\Rightarrow b=c$; $ax=b$ has the unique solution $x=a^{-1}b$. So **each element appears exactly once in every row and column** of a group table, which gives a quick test for a table not being a group.

> [!proof]- Proof
> $(ab)(b^{-1}a^{-1})=a(bb^{-1})a^{-1}=e$, then use uniqueness of inverses. Cancellation: multiply on the left by $a^{-1}$. Row $a$ of the table is the map $x\mapsto ax$, a bijection with inverse $y\mapsto a^{-1}y$.

> [!theorem] ★ B6.2 Abelian criteria
> (a) If $a^2=e$ for all $a$, then $G$ is abelian. (b) If $(ab)^2=a^2b^2$ for all $a,b$, then $G$ is abelian.

> [!proof]- Proof
> (a) $a=a^{-1}$ for all $a$, so $ab=(ab)^{-1}=b^{-1}a^{-1}=ba$. (This explains the rectangle group in A10 Q4(c).)
> (b) $abab=aabb$; cancel $a$ on the left and $b$ on the right: $ba=ab$.

> [!theorem] ★ B6.3 Subgroup tests
> (a) **One-step:** $\emptyset\ne H\subseteq G$ is a subgroup iff $a,b\in H\Rightarrow ab^{-1}\in H$.
> (b) **Finite:** a nonempty **finite** $H$ closed under the operation is a subgroup.

> [!proof]- Proof
> (a) Take $b=a$: $e\in H$. Take $a=e$: $b^{-1}\in H$. Then $ab=a(b^{-1})^{-1}\in H$.
> (b) For $a\in H$, the powers $a,a^2,\dots$ lie in finite $H$, so $a^i=a^j$ with $i<j$, giving $a^{j-i}=e$. Then $a^{-1}=a^{j-i-1}\in H$ (which is $e$ if $j-i=1$).

> [!theorem] ★ B6.4 Intersections, unions, and $\mathbb Z$
> (a) An intersection of subgroups is a subgroup. (b) $H\cup K$ is a subgroup iff $H\subseteq K$ or $K\subseteq H$.
> (c) $m\mathbb Z\subseteq n\mathbb Z\iff n\mid m$; $m\mathbb Z\cap n\mathbb Z=\operatorname{lcm}(m,n)\mathbb Z$; $m\mathbb Z+n\mathbb Z=\gcd(m,n)\mathbb Z$.

> [!proof]- Proof
> (b) If neither contains the other, pick $h\in H\setminus K$ and $k\in K\setminus H$. If $hk\in H$ then $k=h^{-1}(hk)\in H$; if $hk\in K$ then $h\in K$. Either way a contradiction, so $hk\notin H\cup K$.
> (c) Each set on the left is a subgroup, hence $d\mathbb Z$ with $d$ its least positive element (Part A Thm 8.12). For $\cap$: the least positive common multiple. For $+$: the least positive $mx+ny$, which is $\gcd$ by Bézout (B3.1). **Bézout falls out of the subgroup theorem.**

> [!definition] B6.5 Order of an element
> $o(a)$ = least $n\in\mathbb N$ with $a^n=e$ (by WOP, if any such $n$ exists); otherwise $o(a)=\infty$.

> [!theorem] ★ B6.6
> (a) If $o(a)=n$: $a^k=e\iff n\mid k$, and $\langle a\rangle=\{e,a,\dots,a^{n-1}\}$ with these $n$ elements distinct, so $|\langle a\rangle|=o(a)$.
> (b) Cyclic $\Rightarrow$ abelian ($a^ma^n=a^{m+n}=a^na^m$). The converse is false: the Klein four-group (A10 Q4(c)); $(\mathbb Q,+)$.
> (c) In $\langle a\rangle$ of order $n$: $o(a^k)=\frac n{\gcd(n,k)}$; the generators are the $a^k$ with $\gcd(k,n)=1$; there is **exactly one subgroup of each order $d\mid n$**, namely $\langle a^{n/d}\rangle$.

> [!proof]- Proof
> (a) Divide $k=qn+r$: $a^k=a^r$ (Lemma 8.10), and $a^r=e$ with $0<r<n$ would contradict minimality of $n$. So $a^k=e\iff r=0$. Distinctness: $a^i=a^j$ with $0\le i<j<n$ gives $a^{j-i}=e$ with $0<j-i<n$.
> (c) Subgroups: by Part A Thm 8.13 any $H=\langle a^m\rangle$ with $m$ the least positive exponent in $H$; since $a^n=e\in H$, the division argument gives $m\mid n$, and $|H|=n/m$. So the order $d$ determines $m=n/d$, which means one subgroup per divisor. For $o(a^k)$: $(a^k)^j=e\iff n\mid kj\iff\frac n{\gcd}\mid j$.
> Why $(\mathbb Q,+)$ is not cyclic: if $\mathbb Q=\langle p/q\rangle$, then $\frac p{2q}$ would be an integer multiple $t\cdot\frac pq$, forcing $t=\frac12$.

> [!example] ★ B6.7 All subgroups of $S_3$
> Orders of elements: $e$ (1), three transpositions (2), two 3-cycles (3). There is no element of order 6, so $S_3$ is **not cyclic**. Subgroups: $\{e\}$; $\{e,(1\,2)\}$, $\{e,(1\,3)\}$, $\{e,(2\,3)\}$; $A_3=\{e,(1\,2\,3),(1\,3\,2)\}$; $S_3$. There are none of order 4 or 5, and any subgroup with two different transpositions contains their product, a 3-cycle, and then is all of $S_3$.

> [!theorem] B6.8 Centre
> $Z(G)=\{z:zg=gz\ \forall g\}$ is a subgroup (one-step test: if $z,w\in Z(G)$ then $zw^{-1}g=zgw^{-1}=gzw^{-1}$, using $w^{-1}g=gw^{-1}$, which follows from $wg=gw$). $Z(S_3)=\{e\}$; $Z(G)=G\iff G$ abelian.

> [!definition] B6.9 Isomorphism
> A bijection $\phi:G\to H$ with $\phi(ab)=\phi(a)\phi(b)$.

> [!theorem] B6.10 Every infinite cyclic group is isomorphic to $\mathbb Z$; every cyclic group of order $n$ is isomorphic to $\mu_n$
> $\phi(k)=a^k$. It is a homomorphism by the exponent laws and onto by definition of $\langle a\rangle$. If $o(a)=\infty$, $a^i=a^j$ with $i\ne j$ would give finite order, so $\phi$ is injective. For order $n$, use $z_1^k\mapsto a^k$, well defined by B6.6(a).

> [!theorem] ★ B6.11 Cross-topic: cyclic groups are countable, so $(\mathbb R,+)$ and $(S^1,\cdot)$ are not cyclic
> $k\mapsto a^k$ maps $\mathbb Z$ (countable) onto $\langle a\rangle$, and the image of a countable set is countable. $\mathbb R$ and $S^1$ are uncountable ($S^1\sim[0,2\pi)\sim\mathbb R$, A8 Q5).

> [!theorem] B6.12 Lagrange (a pointer only)
> For finite $G$ and $H\le G$, $|H|$ divides $|G|$. This needs cosets, which were not in the portion. See [[GT01 Groups Subgroups and Cosets]]. B6.6(c) is the cyclic special case, proved above without cosets.

---

## B7. Equivalence of the principles: variations

> [!question] B7.1
> (a) Show that WOP for $\{n\in\mathbb Z:n\ge m\}$ implies extended PMI starting at $m$.
> (b) Prove directly from PMI that every nonempty subset of $\mathbb N\cup\{0\}$ has a least element.
> (c) Why does PMI ⇒ WOP fail for $\mathbb Q_{>0}$ with $s(x)=x+1$?

> [!solution]- Solutions
> (a) Copy Part A Solution 4.5, with $\min$ taken in $\{n\ge m\}$, and $m$ in the role of 1.
> (b) If $0\in S$ it is least. Otherwise $S\subseteq\mathbb N$ and Part A Thm 4.2 applies. (Or shift: $S+1\subseteq\mathbb N$.)
> (c) Induction from 1 by $+1$ only reaches $\mathbb N$, so the inductive conclusion "$S=$ everything" is false in $\mathbb Q_{>0}$. The proof of Thm 4.2 also breaks at "nothing lies between $k$ and $k+1$".

---

## B8. Mixed exam set (try under exam conditions, ≈ 15 min)

> [!question] B8.1
> Prove by induction that $\sum_{k=1}^n k\cdot2^k=(n-1)2^{n+1}+2$.

> [!solution]- Solution
> Base: $2=0+2$. Step: $(k-1)2^{k+1}+2+(k+1)2^{k+1}=2k\cdot2^{k+1}+2=k\,2^{k+2}+2$, which is the formula at $n=k+1$.

> [!question] B8.2
> Using WOP, prove that every nonempty set of positive rationals with bounded denominators has a least element, and give an example showing "bounded denominators" is needed.

> [!solution]- Solution
> Let every element be $p/q$ with $1\le q\le Q$. Then $q\mid Q!$, so $x\mapsto Q!\,x$ sends the set into $\mathbb N$, injectively and preserving order (multiplication by a positive number). By WOP the image has a least element; its preimage is least in the original set. Counterexample: $\{1/n:n\in\mathbb N\}$ has no least element.

> [!question] B8.3
> Let $G$ be a group with $|G|=4$. Prove $G$ is abelian.

> [!solution]- Solution
> $G$ is finite, so each $a$ has finite order (its powers must repeat; see B6.6(a)), and $o(a)\le4$ since $e,a,\dots,a^{o(a)-1}$ are distinct.
> - If some $a$ has order 4, $G=\langle a\rangle$ is cyclic, hence abelian (B6.6(b)).
> - Order 3 is impossible: $G=\{e,a,a^2,b\}$, and $ab$ cannot be any of them. $ab=e\Rightarrow b=a^2$; $ab=a\Rightarrow b=e$; $ab=a^2\Rightarrow b=a$; $ab=b\Rightarrow a=e$ (cancellation, B6.1).
> - Otherwise every element satisfies $a^2=e$, so $G$ is abelian by B6.2(a).

> [!question] B8.4
> Prove that $(\mathbb Z,+)$, built as in Part A §7, has no subgroup $H$ with $3\mathbb Z\subsetneq H\subsetneq\mathbb Z$.

> [!solution]- Solution
> $H=n\mathbb Z$ (Thm 8.12) with $3\mathbb Z\subseteq n\mathbb Z$, so $n\mid3$ (B6.4(c)), so $n=1$ ($H=\mathbb Z$) or $n=3$ ($H=3\mathbb Z$).

> [!question] B8.5
> Prove that the set of finite subsets of $\mathbb N$ is countable, and that the set of all subsets is not.

> [!solution]- Solution
> Finite: $F\mapsto\sum_{i\in F}2^{i-1}$ is a bijection onto $\mathbb N\cup\{0\}$, by binary representation (B2.6, uniqueness by the same strong induction). All subsets: Cantor, $|\mathbb N|<|\mathcal P(\mathbb N)|$ (A8 Q4).

> [!question] B8.6
> Show that every $n\ge1$ can be written as $n=2^a\cdot m$ with $a\ge0$ and $m$ odd, uniquely.

> [!solution]- Solution
> Existence by strong induction: odd $n$ is $2^0n$; even $n=2k$ with $k<n$, so $k=2^am$ and $n=2^{a+1}m$. Uniqueness: if $2^am=2^bm'$ with $a<b$, then $m=2^{b-a}m'$ is even. Contradiction.

---

## Provenance

All of Part B is 🔵: my selection of results parallel to the taught material in [[MT2133 End-Sem Part A - Taught Material]], with proofs written for this note. No book passages are cited. Related vault chapters: [[PA08 Mathematical Induction]], [[PA09 Strong Induction and Recursion]], [[PA10 Well-Ordering and Well-Ordered Pairs]], [[GT01 Groups Subgroups and Cosets]], [[GT03 Cyclic and Abelian Groups and Direct Products]].
