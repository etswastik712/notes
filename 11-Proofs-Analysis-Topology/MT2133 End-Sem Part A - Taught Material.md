---
title: "MT2133 End-Sem Part A: Taught Material (Induction to Groups)"
aliases: [MT2133 End-Sem A, End-sem taught, Proofs end-sem part A]
subject: analysis
type: exam-prep
scope: [taught]
by: [lecture-notes, own-notes]
status: draft
prereq: [PA04 Functions and Cardinality]
tags: [subject/analysis, type/exam-prep, taught, src/lecture-notes, src/own-notes, status/draft, quiz/proofs, quiz/pa-induction, quiz/pa-strong, quiz/pa-wop]
---
# MT2133 End-Sem, Part A: everything taught from induction onward

[[Proofs, Analysis and Topology - Course Map]] · Part B (harder, parallel material): [[MT2133 End-Sem Part B - Parallel Advanced]]

> [!abstract] What this note is
> - Every definition, theorem, worked proof and assignment/quiz problem **taught after functions, starting from induction**, written like a textbook chapter: Definition → Theorem → Proof → Example → Question.
> - **Portion** (Classroom announcement, 18 Nov 2026): everything after the mid-sem up to the class of Mon 16 Nov, **excluding Peano's axioms**. The parts of the portion covered here are items 3–6: induction, strong induction, WOP and their equivalence; proofs of the 3 black boxes; the construction of $\mathbb Z$; groups. Items 1–2 (functions, cardinality) come before induction and are in [[PA04 Functions and Cardinality]].
> - Convention throughout: $\mathbb N=\{1,2,3,\dots\}$, $N_k=\{1,\dots,k\}$, $N_0=\emptyset$.
> - **Questions** have collapsed solutions (click to open). Try first.

> [!warning] Which parts are reconstructed
> Your sources contain **no handout** for: Lecture 24 (PMI ⇒ WOP), the class proofs of the 3 black boxes, the construction of $\mathbb Z$, and subgroups / cyclic groups. For those sections (§4.2, §5, §7, §8.3–8.4) the **statements** follow the portion announcement and the Lecture 18 / L-25 handouts, and the **proofs are mine** (standard proofs, marked 🔵). Compare them with your class notes if you have them; the instructor's version may differ in detail but not in substance.

> [!key] Two-hour plan (Part A ≈ 80 min, Part B ≈ 40 min)
> | § | Topic | Min |
> |---|---|---|
> | 1 | Ordinary induction (A8 Q6–7, Quiz Q4) | 12 |
> | 2 | Strong induction (A9 Q1, Quiz Q5) | 10 |
> | 3 | Well-ordering principle (A9 Q3–4, Quiz Q6) | 12 |
> | 4 | PMI ⇔ strong induction ⇔ WOP | 8 |
> | 5 | Proofs of the 3 black boxes | 10 |
> | 6 | Peano (excluded, skim) | 3 |
> | 7 | Construction of $\mathbb Z$ | 10 |
> | 8 | Groups, subgroups, cyclic groups (A10) | 15 |

---

## 1. Ordinary induction (PMI) #quiz/pa-induction

> [!definition] Definition 1.1 (inductive set; PMI) [A8]
> A set $S\subseteq\mathbb N$ is **inductive** if $k\in S\Rightarrow k+1\in S$ for every $k\in\mathbb N$.
> **Principle of Mathematical Induction (PMI):** if $S\subseteq\mathbb N$ is inductive and $1\in S$, then $S=\mathbb N$.
> **Extended PMI:** if $P(m)$ is true and $P(k)\Rightarrow P(k+1)$ for every integer $k\ge m$, then $P(n)$ is true for every $n\ge m$.

Why extended PMI follows from PMI: apply PMI to $S=\{j\in\mathbb N: P(j+m-1)\text{ true}\}$. Then $1\in S$ because $P(m)$ holds, and $S$ is inductive because $P(j+m-1)\Rightarrow P(j+m)$. So $S=\mathbb N$, i.e. $P(n)$ holds for every $n\ge m$.

> [!key] The four mandatory parts (A8; marks are lost for missing any)
> 1. State $P(n)$ explicitly.
> 2. **Base case**: prove $P(1)$ (or $P(m)$).
> 3. **Inductive step**: "Assume $P(k)$ for an arbitrary $k\ge m$" and derive $P(k+1)$. You must *use* the hypothesis somewhere.
> 4. **Conclusion**: "Hence by PMI, $P(n)$ holds for all $n\ge m$."

> [!example] Example 1.2 [A8 Q6(a)] $\sum_{i=1}^n(2i-1)=n^2$
> $P(n)$: $\sum_{i=1}^n(2i-1)=n^2$. **Base:** $n=1$: $1=1^2$. **Step:** assume $P(k)$. Then
> $$\sum_{i=1}^{k+1}(2i-1)=\underbrace{\sum_{i=1}^{k}(2i-1)}_{=k^2\text{ by }P(k)}+(2k+1)=k^2+2k+1=(k+1)^2,$$
> which is $P(k+1)$. By PMI, $P(n)$ holds for all $n$.

> [!example] Example 1.3 [A8 Q6(b)] $\sum_{i=1}^n i\cdot i!=(n+1)!-1$
> **Base:** $1\cdot1!=1=2!-1$. **Step:** assume $P(k)$. Then
> $$\sum_{i=1}^{k+1}i\cdot i!=(k+1)!-1+(k+1)(k+1)!=(k+1)!\,(1+k+1)-1=(k+2)!-1.$$
> The trick is to factor out $(k+1)!$: then $(k+2)(k+1)!$ is $(k+2)!$ by definition of the factorial.

> [!example] Example 1.4 [A8 Q6(c)] $6\mid n^3+5n$
> **Base:** $1+5=6$. **Step:** assume $6\mid k^3+5k$. Expand:
> $$(k+1)^3+5(k+1)=k^3+3k^2+3k+1+5k+5=(k^3+5k)+3k(k+1)+6.$$
> The three summands are each divisible by 6: the first by hypothesis; the second because $k(k+1)$ is a product of consecutive integers, hence even, so $3k(k+1)$ is a multiple of $6$; the third trivially. A sum of multiples of 6 is a multiple of 6.

> [!example] Example 1.5 [A8 Q6(d)] $2^n>n^2$ for $n\ge5$ (extended PMI, base $m=5$)
> **Base:** $2^5=32>25$. **Step:** assume $2^k>k^2$ with $k\ge5$. Then $2^{k+1}=2\cdot2^k>2k^2$. It remains to see $2k^2\ge(k+1)^2$, i.e. $k^2-2k-1\ge0$, i.e. $(k-1)^2\ge2$, which holds for $k\ge3$, so certainly for $k\ge5$. Hence $2^{k+1}>(k+1)^2$.
> *Why the base is 5:* the claim fails at $n=2,3,4$ ($4=4$, $8<9$, $16=16$). The step itself works from $k=3$ on, but a step is useless without a true starting case.

> [!example] Example 1.6 [Team Quiz Q4] $\sum_{j=1}^n j(j+1)=\frac{n(n+1)(n+2)}3$
> **Base:** $1\cdot2=2=\frac{1\cdot2\cdot3}{3}$. **Step:** $\frac{k(k+1)(k+2)}3+(k+1)(k+2)=\frac{(k+1)(k+2)(k+3)}3$, by factoring out $(k+1)(k+2)$ and writing $1=\frac33$.

> [!example] Example 1.7 [A8 Q7(a)] An inductive step without a base proves nothing
> "Theorem": $n=n+1$ for all $n$. The step is *valid*: if $k=k+1$, adding 1 gives $k+1=k+2$. But $P(1)$ ($1=2$) is false, so the set $S$ of $n$ for which $P(n)$ holds is inductive but does not contain 1. In fact $S=\emptyset$: an empty set is (vacuously) inductive. PMI needs **both** hypotheses.

> [!example] Example 1.8 [A8 Q7(b)] Why induction does not work on $\mathbb Q$
> $P(x)$: "$x\ge1$" for $x\in\mathbb Q$. $P(1)$ holds and $P(x)\Rightarrow P(x+1)$ holds for all $x\in\mathbb Q$. This does **not** prove all rationals are $\ge1$ (false: $\tfrac12$).
> Reason: PMI is a property of $\mathbb N$, namely that $\mathbb N$ is exactly the set of things reached from 1 by repeatedly adding 1. Applied here it only gives $P(1),P(2),P(3),\dots$ i.e. $P$ on $\mathbb N\subset\mathbb Q$. Rationals such as $\tfrac12,0,-3$ are never reached from $1$ by $+1$ steps. Equivalently: $\mathbb Q$ has no "next element" after $x$ and no least element in $\{x>0\}$, so neither PMI nor WOP holds in $\mathbb Q$.

> [!question] Question 1.9 (same type as A8)
> Prove: (a) $4\mid 5^n-1$; (b) $\sum_{i=1}^n\frac1{i(i+1)}=\frac n{n+1}$; (c) $3^n\ge2n+1$ for all $n\in\mathbb N$.

> [!solution]- Solution 1.9
> (a) Base $5-1=4$. Step: $5^{k+1}-1=5(5^k-1)+4$; both terms divisible by 4.
> (b) Base $\frac12=\frac12$. Step: $\frac k{k+1}+\frac1{(k+1)(k+2)}=\frac{k(k+2)+1}{(k+1)(k+2)}=\frac{(k+1)^2}{(k+1)(k+2)}=\frac{k+1}{k+2}$.
> (c) Base $3\ge3$. Step: $3^{k+1}=3\cdot3^k\ge3(2k+1)=6k+3\ge2k+3=2(k+1)+1$.

---

## 2. Strong induction #quiz/pa-strong

> [!definition] Definition 2.1 (strong induction) [A9 Def. 1]
> For each $n\in\mathbb N$ let $P(n)$ be a statement. If **(i)** $P(1)$ is true, and **(ii)** for every $k\in\mathbb N$, the truth of all of $P(1),\dots,P(k)$ implies the truth of $P(k+1)$, then $P(n)$ is true for every $n\in\mathbb N$.
> Shifted version: start at $m$, hypothesis "$P(m),\dots,P(k)$ all true".

**When do you need it?** When $P(k+1)$ depends on a case further back than $P(k)$: a recurrence using two earlier terms, or a step that goes back by $3$ or $4$. **How many base cases?** As many as the furthest look-back. If the step uses $P(k+1-r)$, the step is only valid once $k+1-r$ is itself in range, so the first $r$ cases must be checked by hand.

> [!example] Example 2.2 [A9 Q1(a)] $a_1=1$, $a_2=3$, $a_n=a_{n-1}+a_{n-2}$: then $a_n<(7/4)^n$
> *(The PDF text is garbled: $a_1$ and the bound are not legible. $a_1=1$, bound $(7/4)^n$ is the standard version of this exercise, with the Lucas numbers 1, 3, 4, 7, 11, …; check your copy.)*
> **Base cases:** $a_1=1<1.75$, $a_2=3<3.0625=(7/4)^2$. **Step** ($k\ge2$, assume $a_j<(7/4)^j$ for all $j\le k$):
> $$a_{k+1}=a_k+a_{k-1}<\Big(\tfrac74\Big)^{k}+\Big(\tfrac74\Big)^{k-1}=\Big(\tfrac74\Big)^{k-1}\cdot\tfrac{11}4<\Big(\tfrac74\Big)^{k-1}\cdot\tfrac{49}{16}=\Big(\tfrac74\Big)^{k+1},$$
> since $\tfrac{11}4=\tfrac{44}{16}<\tfrac{49}{16}$.
> **Why two base cases:** the step for $a_{k+1}$ uses $a_{k-1}$, so it only makes sense for $k\ge2$, i.e. it first produces $a_3$. Neither $a_1$ nor $a_2$ is produced by the step, so both must be checked directly.

> [!example] Example 2.3 [A9 Q1(b)] $b_1=2$, $b_2=4$, $b_n=4b_{n-1}-4b_{n-2}$
> Compute $b_3=16-8=8$, $b_4=32-16=16$, $b_5=64-32=32$. **Guess** $b_n=2^n$.
> **Proof** (strong induction, two bases $b_1=2^1$, $b_2=2^2$). For $k\ge2$, assuming $b_j=2^j$ for $j\le k$:
> $$b_{k+1}=4\cdot2^k-4\cdot2^{k-1}=2^{k+2}-2^{k+1}=2^{k+1}.$$

> [!example] Example 2.4 [A9 Q1(c)] Every $n\ge8$ is $3x+5y$ ($x,y\ge0$); false for $7$
> $P(n)$: $n=3x+5y$ for some integers $x,y\ge0$. **Base cases** $8=3+5$, $9=3\cdot3$, $10=5\cdot2$.
> **Step:** let $n\ge11$ and assume $P(j)$ for all $8\le j<n$. Then $8\le n-3<n$, so $n-3=3x+5y$ and $n=3(x+1)+5y$.
> **Why three base cases:** the step goes back by 3, so it is valid only when $n-3\ge8$, i.e. $n\ge11$. The cases $8,9,10$ (one in each residue class mod 3) must be done by hand; from them the step reaches every larger number in the same class.
> **$7$ fails:** $y\in\{0,1\}$ (since $5y\le7$) needs $3x\in\{7,2\}$, neither a multiple of 3.

> [!example] Example 2.5 [Team Quiz Q5] Every $n\ge12$ is $4x+5y$; $11$ is not
> Bases: $12=4\cdot3$, $13=4\cdot2+5$, $14=4+5\cdot2$, $15=5\cdot3$. Step ($n\ge16$): $12\le n-4<n$, so $n-4=4x+5y$ and $n=4(x+1)+5y$. Four bases because the step goes back by 4. $11$: $y\in\{0,1,2\}$ needs $4x\in\{11,6,1\}$, impossible.

> [!question] Question 2.6
> (a) Show every $n\ge18$ is $4x+7y$ ($x,y\ge0$) and that $17$ is not. How many base cases?
> (b) $a_1=1$, $a_2=2$, $a_n=a_{n-1}+2a_{n-2}$. Guess and prove a closed form.

> [!solution]- Solution 2.6
> (a) Four bases ($18=4+14$, $19=12+7$, $20=4\cdot5$, $21=7\cdot3$); step $n=4(x+1)+7y$ from $n-4\ge18$. $17$: $y\in\{0,1,2\}$ needs $4x\in\{17,10,3\}$, none divisible by 4.
> (b) $a_3=4$, $a_4=8$: guess $a_n=2^{n-1}$. Two bases hold. Step: $a_{k+1}=2^{k-1}+2\cdot2^{k-2}=2^{k-1}+2^{k-1}=2^k$.

---

## 3. The well-ordering principle (WOP) #quiz/pa-wop

> [!definition] Definition 3.1 (least element; WOP) [A9 Def. 2]
> For $S\subseteq\mathbb N$, $m\in S$ is a **least element** if $m\le s$ for every $s\in S$; we write $m=\min S$.
> **WOP:** every **nonempty** subset of $\mathbb N$ has a least element.

> [!theorem] Proposition 3.2 (uniqueness of the minimum)
> If $m,m'$ are both least elements of $S$, then $m=m'$.

> [!proof]- Proof
> $m\le m'$ because $m$ is least and $m'\in S$; $m'\le m$ likewise. Antisymmetry of $\le$ gives $m=m'$.

> [!key] The WOP template (A9 remark; marks depend on it)
> 1. Let $S$ = the set of **counterexamples** (or a set built for the purpose). **Say what $S$ is.**
> 2. Suppose $S\ne\emptyset$. **Say why WOP applies**: $S\subseteq\mathbb N$ (or $\mathbb N\cup\{0\}$, or $\{n\ge m\}$) and nonempty.
> 3. Let $m=\min S$.
> 4. Produce an element of $S$ **smaller than $m$**. Contradiction, so $S=\emptyset$.

> [!theorem] Theorem 3.3 [A9 Q3(b)] Every nonempty $A\subseteq\mathbb Z$ that is bounded below has a least element
> (Consequently WOP holds for $\mathbb N\cup\{0\}$ and for $\{n\in\mathbb Z:n\ge m\}$, as stated on A9.)

> [!proof]- Proof
> Let $L$ be a lower bound: $a\ge L$ for all $a\in A$. Shift: $B=\{a-L+1:a\in A\}$. Each $a-L+1\ge1$, so $B\subseteq\mathbb N$, and $B\ne\emptyset$. By WOP $B$ has a least element $b_0=a_0-L+1$ with $a_0\in A$. For any $a\in A$, $a-L+1\ge b_0$, i.e. $a\ge a_0$. So $a_0=\min A$. The shift is a bijection that preserves order, which is why a least element of $B$ gives one for $A$.

> [!example] Example 3.4 [A9 Q3(a)] Every integer $n\ge2$ has a prime divisor
> Let $S=\{n\ge2: n\text{ has no prime divisor}\}$; suppose $S\ne\emptyset$; by WOP (for $\{n\ge2\}$) let $m=\min S$.
> $m$ is not prime (a prime divides itself). So $m=ab$ with $1<a<m$. Since $2\le a<m$, $a\notin S$ (it is smaller than the least element of $S$), so some prime $p\mid a$. Then $p\mid a\mid m$, so $m$ has a prime divisor: contradiction.

> [!example] Example 3.5 [Team Quiz Q6] $\sqrt2$ is irrational, by least denominator
> Uses: $p^2$ even $\Rightarrow p$ even (if $p$ odd, $p^2$ odd).
> Suppose $\sqrt2=p/q$. Then $D=\{q\in\mathbb N:\exists p\in\mathbb Z,\ p^2=2q^2\}$ is nonempty. Let $q=\min D$ with partner $p$.
> $p^2=2q^2$ is even, so $p=2u$; then $4u^2=2q^2$, so $q^2=2u^2$ is even, so $q=2v$, and then $4v^2=2u^2$, i.e. $u^2=2v^2$. Hence $v\in D$ (partner $u$), and $v=q/2<q$, contradicting minimality.
> *Quiz warning:* "write $p/q$ in lowest terms" does not count as using WOP; the contradiction must be an explicit **smaller element of $D$**.

> [!example] Example 3.6 [A9 Q3(c)] No rational has square $3$
> Lemma: $3\mid p^2\Rightarrow3\mid p$. (If $p=3t\pm1$ then $p^2=9t^2\pm6t+1$ leaves remainder 1.)
> $D=\{q\in\mathbb N:\exists p,\ p^2=3q^2\}$, $q=\min D$. Then $3\mid p^2$, so $p=3u$, $9u^2=3q^2$, $q^2=3u^2$, so $q=3v$, $u^2=3v^2$: $v\in D$, $v<q$. Contradiction.

> [!example] Example 3.7 [A9 Q4] $n^2+n$ is even: by WOP and by induction, compared
> **(a) WOP.** Let $S=\{n:n^2+n\text{ odd}\}$, suppose nonempty, $m=\min S$. $m\ne1$ since $1+1=2$ is even. So $m-1\in\mathbb N$, and
> $$m^2+m=\big[(m-1)^2+(m-1)\big]+2m.$$
> If $(m-1)^2+(m-1)$ were even, $m^2+m$ would be even. So it is odd, i.e. $m-1\in S$ with $m-1<m$: contradiction.
> **(b) Induction.** Base $2$. Step: $(k+1)^2+(k+1)=(k^2+k)+2(k+1)$, even + even.
> **(c) Comparison.** The identity used is the same: (a) uses "$P(m-1)\Rightarrow P(m)$" in contrapositive form "$\lnot P(m)\Rightarrow\lnot P(m-1)$". The WOP proof is the inductive step read backwards from the first failure. This is the idea behind the equivalence in §4.

> [!question] Question 3.8
> (a) Prove $\sqrt5$ is irrational by WOP. (b) Prove $3\mid n^3-n$ for all $n$ by WOP.

> [!solution]- Solution 3.8
> (a) Squares mod 5 are $0,1,4$, so $5\mid p^2\Rightarrow5\mid p$. Then repeat Example 3.6 with 5: $q=\min D$, $p=5u$, $q^2=5u^2$, $q=5v$, $v\in D$, $v<q$.
> (b) $S$ = failures, $m=\min S$, $m\ne1$ ($0$ is divisible). $m^3-m=\big[(m-1)^3-(m-1)\big]+3m^2-3m$. If $3\mid(m-1)^3-(m-1)$ then $3\mid m^3-m$, so $m-1\in S$: contradiction.

---

## 4. PMI ⇔ strong induction ⇔ WOP #quiz/pa-induction #quiz/pa-wop

A9 says these three statements about $\mathbb N$ were proved equivalent in class. The cycle **PMI ⇒ WOP ⇒ strong ⇒ PMI** proves all of them, since each arrow chains to the others.

> [!theorem] Theorem 4.1 (strong induction ⇒ PMI)
> Assume strong induction. If $P(1)$ holds and $P(k)\Rightarrow P(k+1)$ for all $k$, then $P(n)$ holds for all $n$.

> [!proof]- Proof
> The hypotheses of strong induction hold: (i) is $P(1)$; for (ii), if $P(1),\dots,P(k)$ are all true then in particular $P(k)$ is, so $P(k+1)$ is. Strong induction concludes $P(n)$ for all $n$. (Strong induction has a *weaker* hypothesis to verify, so it is at least as strong.)

> [!theorem] Theorem 4.2 (PMI ⇒ WOP) [Lecture 24, Thm 1; no handout, proof 🔵]
> Assume PMI. Every nonempty $S\subseteq\mathbb N$ has a least element.

> [!proof]- Proof (🔵; uses "nothing lies strictly between $k$ and $k+1$", L-25 Thm 5)
> Suppose $S\subseteq\mathbb N$ has **no** least element; we show $S=\emptyset$. Let
> $$T=\{n\in\mathbb N:\ 1,2,\dots,n\notin S\}.$$
> - $1\in T$: if $1\in S$, then $1$ would be least in $S$ (no natural number is $<1$). So $1\notin S$.
> - $T$ is inductive: let $k\in T$, so $1,\dots,k\notin S$. If $k+1\in S$, then every $s\in S$ satisfies $s\ge k+1$: an $s<k+1$ would satisfy $s\le k$ (nothing lies strictly between $k$ and $k+1$), but $1,\dots,k\notin S$. So $k+1$ would be least in $S$, contrary to assumption. Hence $k+1\notin S$ and $k+1\in T$.
>
> By PMI, $T=\mathbb N$, so no $n$ lies in $S$: $S=\emptyset$. Contrapositive: nonempty $\Rightarrow$ has a least element.
> L-25 says the Lecture 24 proof uses exactly two facts: Theorem 5 above and the predecessor lemma (every $m\ne1$ is $k+1$ for some $k$), the latter if you phrase the step as going from $m-1$ to $m$.

> [!theorem] Theorem 4.3 (WOP ⇒ strong induction) [A9 Q2(a)]
> Assume WOP and let $P$ satisfy (i), (ii) of Definition 2.1. Then $P(n)$ holds for all $n$.

> [!proof]- Proof
> Let $S=\{n\in\mathbb N:P(n)\text{ false}\}$ and suppose $S\ne\emptyset$. By WOP let $m=\min S$.
> $m\ne1$ by (i). So $m=k+1$ with $k\ge1$, and $1,\dots,k\notin S$ (they are smaller than the least element), i.e. $P(1),\dots,P(k)$ are all true. By (ii), $P(k+1)=P(m)$ is true, contradicting $m\in S$. So $S=\emptyset$.

> [!theorem] Theorem 4.4 (PMI ⇒ strong induction, directly) 🔵
> Let $Q(n)$ be "$P(1)\wedge\cdots\wedge P(n)$". (i) gives $Q(1)$. If $Q(k)$, then (ii) gives $P(k+1)$, so $Q(k+1)$. PMI gives $Q(n)$ for all $n$, hence $P(n)$.

> [!question] Question 4.5
> Prove WOP ⇒ PMI directly (without passing through strong induction).

> [!solution]- Solution 4.5
> Let $S\subseteq\mathbb N$ be inductive with $1\in S$. Suppose $S\ne\mathbb N$; then $C=\mathbb N\setminus S\ne\emptyset$; let $m=\min C$. $m\ne1$ since $1\in S$, so $m=k+1$ with $k\in\mathbb N$, $k<m$, hence $k\notin C$, i.e. $k\in S$. $S$ inductive gives $k+1=m\in S$: contradiction.

---

## 5. Proofs of the three black boxes #quiz/pa-induction

Lecture 18 assumed three facts "in the next two lectures", promising proofs after induction. The portion (item 4) asks for those proofs.

> [!definition] Recall (Lectures 17–18)
> $A\sim B$ means there is a bijection $A\to B$; $\sim$ is reflexive, symmetric ($f^{-1}$) and transitive ($g\circ f$). $A$ is **finite** if $A=\emptyset$ or $A\sim N_k$ for some $k$; **countable** if finite or $A\sim\mathbb N$.

> [!theorem] The black boxes (Lecture 18, verbatim)
> 1. There is no injection $N_{n+1}\to N_n$ for all $n\ge1$. (I.e. if $N_m\sim N_n$ then $m=n$.)
> 2. A subset of $N_k$ is finite, i.e. if $A\subseteq N_k$ then $A\sim N_j$ for some $j\le k$.
> 3. Every subset of $\mathbb N$ is countable. (Well-ordering principle.)

> [!theorem] Black box 1 (pigeonhole) 🔵
> For every $n\ge1$ there is no injection $N_{n+1}\to N_n$. Consequently $N_m\sim N_n\Rightarrow m=n$.

> [!proof]- Proof (induction on $n$)
> **Base $n=1$:** any $f:N_2\to N_1$ has $f(1)=f(2)=1$, not injective.
> **Step:** assume there is no injection $N_{k+1}\to N_k$, and suppose $f:N_{k+2}\to N_{k+1}$ is injective. Two cases.
> - $k+1\notin f(N_{k+1})$: then $f|_{N_{k+1}}$ is an injection $N_{k+1}\to N_k$. Contradiction.
> - $k+1=f(j)$ for some $j\le k+1$: let $\tau$ swap $j$ and $k+2$ in $N_{k+2}$ (a bijection), and $g=f\circ\tau$, still injective, with $g(k+2)=k+1$. Since $g$ is injective, no element of $N_{k+1}$ maps to $k+1$, so $g|_{N_{k+1}}$ is an injection $N_{k+1}\to N_k$. Contradiction.
>
> (The swap trick is the same one as in Lecture 18, Proposition 2.)
> **Consequence:** if $N_m\sim N_n$ with $m>n$, restricting the bijection to $N_{n+1}\subseteq N_m$ gives an injection $N_{n+1}\to N_n$. Impossible; by symmetry $m<n$ is impossible too.

> [!theorem] Black box 2 🔵
> If $A\subseteq N_k$ then $A\sim N_j$ for some $j\le k$.

> [!proof]- Proof (induction on $k$)
> **Base $k=1$:** $A=\emptyset=N_0$ or $A=\{1\}=N_1$.
> **Step:** assume the claim for $k$, and let $A\subseteq N_{k+1}$.
> - If $k+1\notin A$: $A\subseteq N_k$, so $A\sim N_j$ with $j\le k\le k+1$.
> - If $k+1\in A$: $A'=A\setminus\{k+1\}\subseteq N_k$, so there is a bijection $g:A'\to N_j$ with $j\le k$. Extend by $k+1\mapsto j+1$. This is a bijection $A\to N_{j+1}$ (injective since $j+1\notin g(A')$; onto since $N_{j+1}=N_j\cup\{j+1\}$), and $j+1\le k+1$.

> [!theorem] Black box 3 🔵
> Every subset $A\subseteq\mathbb N$ is countable.

> [!proof]- Proof (WOP + recursion)
> If $A$ is finite we are done. Suppose $A$ is infinite. Define recursively
> $$n_1=\min A,\qquad n_{k+1}=\min\big(A\setminus\{n_1,\dots,n_k\}\big).$$
> Each set is nonempty (otherwise $A=\{n_1,\dots,n_k\}$ would be finite), so WOP applies. Let $f(k)=n_k$.
> - **Strictly increasing** (so injective): $n_{k+1}\in A\setminus\{n_1,\dots,n_{k-1}\}$, whose minimum is $n_k$, so $n_{k+1}\ge n_k$; and $n_{k+1}\ne n_k$. Hence $n_k\ge k$ by induction.
> - **Onto $A$:** let $a\in A$. Since $n_a\ge a$, the set $\{k:n_k\ge a\}$ is nonempty; let $k$ be its least element. For $i<k$, $n_i<a$, so $a\notin\{n_1,\dots,n_{k-1}\}$, so $a\in A\setminus\{n_1,\dots,n_{k-1}\}$. That set has minimum $n_k$, so $n_k\le a$. With $n_k\ge a$: $n_k=a$.
>
> So $f:\mathbb N\to A$ is a bijection. (This is the instructor's "$n_{k+1}=\min\{n>n_k: f(n)\in A\}$" argument of Assignment 7 Q4, specialised to $A\subseteq\mathbb N$.)

> [!theorem] Consequences proved in Lecture 18 from the black boxes
> - **Prop 1** (from BB 2): $A\subseteq B$, $B$ finite $\Rightarrow A$ finite. (Restrict a bijection $B\to N_k$ to $A$.)
> - **Prop 2:** $B\sim N_k$, $x\in B\Rightarrow B\setminus\{x\}\sim N_{k-1}$. (Compose with the swap $\sigma$ of $f(x)$ and $k$, then restrict.)
> - **Corollary** (from BB 1): a finite set is not equivalent to any proper subset. If $A\subsetneq B\sim N_k$, then $A\subseteq B\setminus\{x\}\sim N_{k-1}$, so $A\sim N_j$ with $j<k$; $A\sim B$ would give $N_j\sim N_k$.
> - **Prop 3:** $\mathbb N$ is infinite ($n\mapsto2n-1$ onto the odd numbers, a proper subset).
> - **Corollary** (from BB 3): a subset of a countable set is countable; a superset of an uncountable set is uncountable.

> [!question] Question 5.1
> Using the black boxes, prove: if $f:N_n\to N_n$ is injective then it is surjective.

> [!solution]- Solution 5.1
> $f$ is a bijection $N_n\to f(N_n)\subseteq N_n$. If $f(N_n)\ne N_n$, then $N_n$ is equivalent to a proper subset of itself, contradicting the Corollary (a finite set is not equivalent to a proper subset).

---

## 6. Peano's axioms (L-25), **excluded from the end-sem**: skim only

Excluded by the portion. Still worth 3 minutes, because §4.2 and §7 rest on it.

> [!definition] Definition 6.1 (Peano system)
> A set $N$ with a distinguished element $1$ and a map $s:N\to N$ such that (P1) $1\notin\operatorname{Im}s$; (P2) $s$ injective; (P3) if $S\subseteq N$, $1\in S$, $s(S)\subseteq S$ then $S=N$ (this is PMI).
> Each axiom is needed: $\{1\}$, $s(1)=1$ fails only (P1); $\{1,2\}$, $s\equiv2$ fails only (P2); $\mathbb N\sqcup\mathbb N'$ fails only (P3).

Facts from L-25: Lemma 1 (every $n\ne1$ has a unique predecessor); $n+1:=s(n)$, $n+s(m):=s(n+m)$; Thm 3 $1+n=n+1$; Thm 4 associativity of $+$ (induction on $c$); $a<b$ iff $b=a+x$; Thm 5 $a<b\Rightarrow a+1\le b$; $n\cdot1:=n$, $n(m+1):=nm+n$. Stated without proof: commutativity, cancellation, trichotomy, and the laws for $\cdot$. Any two Peano systems are isomorphic. ZFC model: $0=\emptyset$, $s(x)=x\cup\{x\}$.

> [!question]- Exercises (a)–(e) of L-25, with solutions
> (a) $a+c=b+c\Rightarrow a=b$: induction on $c$. $c=1$: $s(a)=s(b)\Rightarrow a=b$ by (P2). Step: $(a+c)+1=(b+c)+1\Rightarrow a+c=b+c$ (P2) $\Rightarrow a=b$ (IH).
> (b) $n\cdot1=1\cdot n$: induction on $n$; $1\cdot(k+1)=1\cdot k+1=k+1=(k+1)\cdot1$.
> (c) $a(b+c)=ab+ac$: induction on $c$; $a(b+(c+1))=a((b+c)+1)=a(b+c)+a=(ab+ac)+a=ab+(ac+a)=ab+a(c+1)$.
> (d) No $n<1$: $1=n+x$ is impossible, since $n+x$ is $s(n)$ (if $x=1$) or $s(n+y)$ (if $x=y+1$), and $1$ is not a successor (P1).
> (e) If $a<b$ and $b<a$ then $b=a+x$, $a=b+y$, so $a=a+(x+y)$. But $a+z\ne a$ for all $z$: by induction on $a$, $1+z=s(z)\ne1$; if $(k+1)+z=k+1$ then $(k+z)+1=k+1$, so $k+z=k$ by (P2), contradicting the hypothesis.

---

## 7. Construction of $\mathbb Z$ from $\mathbb N$ (portion item 5; proofs 🔵)

**Idea** (L-25 remark): an integer is "a difference $a-b$" of naturals, but many pairs give the same difference ($5-2=4-1$). So declare pairs equivalent when their differences agree, *phrased without subtraction*: $a-b=c-d\iff a+d=b+c$. The operations are then the formulas that $(a-b)+(c-d)$ and $(a-b)(c-d)$ would give.

> [!definition] Definition 7.1
> On $\mathbb N\times\mathbb N$ define $(a,b)\sim(c,d)\iff a+d=b+c$. Let $\mathbb Z=(\mathbb N\times\mathbb N)/\!\sim$ and write $[a,b]$ for the class of $(a,b)$. Define
> $$[a,b]+[c,d]=[a+c,\ b+d],\qquad [a,b]\cdot[c,d]=[ac+bd,\ ad+bc].$$
> (From $(a-b)(c-d)=(ac+bd)-(ad+bc)$.)

> [!theorem] Theorem 7.2 $\sim$ is an equivalence relation

> [!proof]- Proof
> **Reflexive:** $a+b=b+a$ (commutativity in $\mathbb N$). **Symmetric:** $a+d=b+c\Rightarrow c+b=d+a$. **Transitive:** if $a+d=b+c$ and $c+f=d+e$, add them: $(a+f)+(c+d)=(b+e)+(c+d)$. **Cancel** $c+d$ (cancellation in $\mathbb N$): $a+f=b+e$, i.e. $(a,b)\sim(e,f)$. Cancellation is essential here, because subtraction is not available in $\mathbb N$.

> [!theorem] Theorem 7.3 $+$ and $\cdot$ are well defined
> The result does not depend on which representatives are chosen.

> [!proof]- Proof
> Suppose $(a,b)\sim(a',b')$, i.e. $a+b'=b+a'=:s$. It suffices to change one argument at a time, then repeat for the other.
> **Addition:** $(a+c)+(b'+d)=(a+b')+c+d=(b+a')+c+d=(b+d)+(a'+c)$, so $(a+c,b+d)\sim(a'+c,b'+d)$.
> **Multiplication:** we need $(ac+bd)+(a'd+b'c)=(ad+bc)+(a'c+b'd)$. Group by $c$ and $d$:
> $$\text{LHS}=c(a+b')+d(b+a')=cs+ds,\qquad\text{RHS}=d(a+b')+c(b+a')=ds+cs.$$
> Equal. Changing the *second* factor works the same way, because the formula $[ac+bd,\,ad+bc]$ is symmetric under swapping $(a,b)\leftrightarrow(c,d)$.
> **Why this matters:** without it, "$[a,b]+[c,d]$" could have two different values, and the operation would not be a function on $\mathbb Z$.

> [!theorem] Theorem 7.4 (associativity, as named in the portion)
> $(x+y)+z=x+(y+z)$ and $(xy)z=x(yz)$ for all $x,y,z\in\mathbb Z$.

> [!proof]- Proof
> Let $x=[a,b]$, $y=[c,d]$, $z=[e,f]$.
> **Addition:** both sides are $[a+c+e,\ b+d+f]$ by associativity in $\mathbb N$.
> **Multiplication:**
> $$(xy)z=[ac+bd,\ ad+bc][e,f]=[ace+bde+adf+bcf,\ acf+bdf+ade+bce],$$
> $$x(yz)=[a,b][ce+df,\ cf+de]=[ace+adf+bcf+bde,\ acf+ade+bce+bdf].$$
> The same four terms appear in each coordinate (commutativity/associativity of $+$ and $\cdot$, and distributivity, in $\mathbb N$).

> [!theorem] Proposition 7.5 (zero, negatives, commutativity)
> $0:=[1,1]=[n,n]$ satisfies $x+0=x$; $-[a,b]:=[b,a]$ satisfies $[a,b]+[b,a]=[a+b,b+a]=0$; $+$ and $\cdot$ are commutative (the formulas are symmetric). Hence $(\mathbb Z,+)$ is an abelian group (§8). $1_{\mathbb Z}=[2,1]$ is a multiplicative identity: $[a,b][2,1]=[2a+b,\ a+2b]\sim[a,b]$ since $2a+b+b=a+2b+a$.

*Why $[1,1]$ and not $[0,0]$:* the class uses $\mathbb N=\{1,2,\dots\}$, so $0$ is not available as a coordinate. $[n+1,1]$ plays the role of $n$ (see Part B for the embedding $\mathbb N\hookrightarrow\mathbb Z$).

> [!question] Question 7.6
> (a) Show $(2,5)\sim(7,10)$ and compute $[2,5]\cdot[4,1]$; interpret. (b) Show negation $[a,b]\mapsto[b,a]$ is well defined.

> [!solution]- Solution 7.6
> (a) $2+10=12=5+7$. $[2,5][4,1]=[8+5,\ 2+20]=[13,22]$; $13+9=22$, so this is $[1,10]$, i.e. "$-9$". Check: $(2-5)(4-1)=-9$.
> (b) $a+b'=b+a'\Rightarrow b+a'=a+b'$, which says $(b,a)\sim(b',a')$.

---

## 8. Groups (A10 + portion item 6)

### 8.1 Definitions [A10]

> [!definition] Definition 8.1 (binary operation; group; abelian)
> A **binary operation** on a nonempty set $G$ is a function $*:G\times G\to G$. Closure ($a*b\in G$) is therefore *part of* the definition.
> A **group** is $(G,*)$ with: (G1) $(a*b)*c=a*(b*c)$; (G2) there is $e$ with $e*a=a*e=a$ for all $a$; (G3) for each $a$ there is $b$ with $a*b=b*a=e$.
> **Order** $|G|$ = number of elements. **Abelian**: $a*b=b*a$ for all $a,b$; non-abelian if some pair fails.

> [!theorem] Proposition 8.2 (uniqueness of identity and inverses) [stated on A10]
> The identity is unique; each $a$ has exactly one inverse, written $a^{-1}$.

> [!proof]- Proof
> If $e,e'$ are identities: $e=e*e'=e'$ (first because $e'$ is an identity, then because $e$ is).
> If $b,c$ are inverses of $a$: $b=b*e=b*(a*c)=(b*a)*c=e*c=c$. Associativity is the step that makes this work.

> [!definition] Definition 8.3 (permutations; $S_n$) [A10]
> A **permutation** of a nonempty set $X$ is a bijection $X\to X$. $\mathrm{Sym}(X)$ is a group under composition: identity $\mathrm{id}_X$, inverse $f^{-1}$ (exists because $f$ is bijective), associativity of composition, closure (a composite of bijections is a bijection). **Convention:** $f\circ g$ = *first $g$, then $f$*. $S_n=\mathrm{Sym}(N_n)$ has $n!$ elements. $\begin{pmatrix}1&2&3\\2&3&1\end{pmatrix}=(1\ 2\ 3)$.

### 8.2 The A10 examples

> [!example] Example 8.4 [A10 Q1(a)] $\mu_4=\{1,i,-1,-i\}$
> | $\cdot$ | $1$ | $i$ | $-1$ | $-i$ |
> |---|---|---|---|---|
> | $1$ | $1$ | $i$ | $-1$ | $-i$ |
> | $i$ | $i$ | $-1$ | $-i$ | $1$ |
> | $-1$ | $-1$ | $-i$ | $1$ | $i$ |
> | $-i$ | $-i$ | $1$ | $i$ | $-1$ |
> **Read off the table:** closure (every entry is in $\mu_4$); identity $1$ (its row copies the header); inverses (a $1$ in every row: $i^{-1}=-i$, $(-1)^{-1}=-1$); abelian (the table is symmetric about the diagonal); associativity is inherited from $\mathbb C$. Order 4. Also $\mu_4=\{i^0,i^1,i^2,i^3\}$ is **cyclic**, generated by $i$ (or $-i$).

> [!example] Example 8.5 [A10 Q1(b)] $\mu_n=\{z\in\mathbb C:z^n=1\}$ is an abelian group of order $n$
> Closure: $(zw)^n=z^nw^n=1$. Identity $1^n=1$. Inverse: $z^n=1\Rightarrow z\ne0$ and $(z^{-1})^n=(z^n)^{-1}=1$. Associativity and commutativity are inherited from $(\mathbb C^\times,\cdot)$. $|\mu_n|=n$ (given: the roots $z_k=\cos\frac{2\pi k}n+i\sin\frac{2\pi k}n$, $k=0,\dots,n-1$). Note $z_k=z_1^k$ (De Moivre), so $\mu_n=\langle z_1\rangle$ is cyclic.

> [!example] Example 8.6 [A10 Q2] $S^1=\{|z|=1\}$
> Closure: $|zw|=|z||w|=1$. Identity $1$. Inverse: $z\bar z=|z|^2=1$, so $z^{-1}=\bar z$, and $|\bar z|=1$. Abelian, associative (inherited). It contains every $\mu_n$.

> [!example] Example 8.7 [A10 Q3] $T=\left\{\begin{pmatrix}1&a\\0&1\end{pmatrix}:a\in\mathbb R\right\}$
> $\begin{pmatrix}1&a\\0&1\end{pmatrix}\begin{pmatrix}1&b\\0&1\end{pmatrix}=\begin{pmatrix}1&a+b\\0&1\end{pmatrix}$. So we get closure, identity ($a=0$), inverse ($-a$) and commutativity ($a+b=b+a$), even though matrix multiplication in general is not commutative. Multiplying in $T$ is just adding the top-right entries.

> [!example] Example 8.8 [A10 Q4] Symmetries of a triangle, rectangle, square
> **Triangle** (vertices $1,2,3$): a symmetry permutes the vertices and is determined by that permutation, so the symmetries form a subset of $S_3$. Identity $e$; rotations $(1\,2\,3)$, $(1\,3\,2)$; reflections fixing one vertex, $(2\,3)$, $(1\,3)$, $(1\,2)$. That is six, and $|S_3|=3!=6$, so the symmetry group **is** $S_3$. **Not abelian:**
> $$(1\,2)\circ(2\,3)=(1\,2\,3),\qquad(2\,3)\circ(1\,2)=(1\,3\,2).$$
> (Track $1$ in the first: $(2\,3)$ fixes it, then $(1\,2)$ sends it to $2$.)
> **Non-square rectangle** (vertices $1,2,3,4$ cyclically, $1$ top-left): $e$, the half-turn $(1\,3)(2\,4)$, and two reflections $(1\,2)(3\,4)$ and $(1\,4)(2\,3)$. There are **4**, and the group is **abelian**: every element is its own inverse, and the product of any two non-identity elements is the third (the Klein four-group). It is not cyclic, since no element has order 4.
> **Square:** 4 rotations $e,(1\,2\,3\,4),(1\,3)(2\,4),(1\,4\,3\,2)$ and 4 reflections $(1\,2)(3\,4),(1\,4)(2\,3),(1\,3),(2\,4)$: **8**, **non-abelian**. For $r=(1\,2\,3\,4)$, $s=(2\,4)$: $r\circ s=(1\,2)(3\,4)$ but $s\circ r=(1\,4)(2\,3)$.

### 8.3 Subgroups and cyclic groups (portion; no handout, proofs 🔵)

> [!definition] Definition 8.9 (subgroup; powers; cyclic group)
> $H\subseteq G$ is a **subgroup** ($H\le G$) if $H\ne\emptyset$, $H$ is closed under $*$ and under inverses. It is then a group with the same identity ($e=aa^{-1}\in H$).
> **Powers:** $a^0=e$, $a^{n+1}=a^n a$ (recursion), $a^{-n}=(a^{-1})^n$. **Cyclic subgroup** $\langle a\rangle=\{a^n:n\in\mathbb Z\}$. $G$ is **cyclic** if $G=\langle a\rangle$ for some $a$ (a generator).
> In additive notation ($\mathbb Z$): $a^n$ becomes $na$, so $\langle a\rangle=a\mathbb Z$.

> [!theorem] Lemma 8.10 (exponent laws) 🔵
> $a^ma^n=a^{m+n}$ and $(a^m)^n=a^{mn}$ for all $m,n\in\mathbb Z$. In particular $\langle a\rangle$ is a subgroup.

> [!proof]- Proof sketch (induction)
> For $m,n\ge0$: induct on $n$; $a^ma^{n+1}=a^ma^na=a^{m+n}a=a^{m+n+1}$. Negative exponents: use $a^{-1}a=e$ to reduce to the nonnegative case (case analysis on signs). $(a^m)^n$: induct on $n$ using the first law. Then $\langle a\rangle$ is closed ($a^ma^n=a^{m+n}$), contains $e=a^0$ and inverses ($(a^m)^{-1}=a^{-m}$).

> [!theorem] Lemma 8.11 (division algorithm; needed for both theorems below) 🔵
> For $a\in\mathbb Z$, $n\in\mathbb N$ there are unique $q,r\in\mathbb Z$ with $a=qn+r$ and $0\le r<n$.

> [!proof]- Proof (WOP)
> $R=\{a-qn:q\in\mathbb Z\}\cap(\mathbb N\cup\{0\})$ is nonempty (take $q=-|a|$: $a+|a|n\ge0$). By WOP on $\mathbb N\cup\{0\}$ let $r=a-qn=\min R$. If $r\ge n$ then $r-n=a-(q+1)n\in R$ is smaller. So $0\le r<n$.
> Uniqueness: $qn+r=q'n+r'$ gives $n\mid r-r'$ with $|r-r'|<n$, so $r=r'$, $q=q'$.

> [!theorem] Theorem 8.12 (portion) Every subgroup of $(\mathbb Z,+)$ is $n\mathbb Z$ for a unique $n\ge0$
> ($n=0$ gives $\{0\}$; otherwise $n\in\mathbb N$.)

> [!proof]- Proof (WOP + division)
> Let $H\le\mathbb Z$. If $H=\{0\}$, $H=0\mathbb Z$. Otherwise $H$ contains some $h\ne0$, and also $-h$, so $S=H\cap\mathbb N\ne\emptyset$. **By WOP** let $n=\min S$: the least positive element of $H$.
> - $n\mathbb Z\subseteq H$: $n\in H$; $kn=n+\dots+n\in H$ for $k\ge1$ by induction (closure); $0\in H$; $-kn\in H$ (inverses).
> - $H\subseteq n\mathbb Z$: let $h\in H$, and write $h=qn+r$, $0\le r<n$. Then $r=h-qn\in H$ (since $h$ and $qn$ are in $H$). If $r>0$, then $r\in S$ and $r<n=\min S$. Contradiction. So $r=0$ and $h=qn$.
>
> Uniqueness: $n$ is recovered as the least positive element of $n\mathbb Z$.
> **Pattern to remember:** the least positive element generates, because any remainder would be a smaller positive element.

> [!theorem] Theorem 8.13 (portion) Every subgroup of a cyclic group is cyclic

> [!proof]- Proof (same pattern, in exponents)
> Let $G=\langle a\rangle$ and $H\le G$. If $H=\{e\}$, $H=\langle e\rangle$. Otherwise some $a^k\in H$ with $k\ne0$, and $a^{-k}=(a^k)^{-1}\in H$ too, so $S=\{k\in\mathbb N:a^k\in H\}\ne\emptyset$. **By WOP** let $m=\min S$. Claim $H=\langle a^m\rangle$.
> - $\supseteq$: $a^m\in H$ and $H$ is a subgroup, so all $(a^m)^q\in H$.
> - $\subseteq$: every element of $H\subseteq G$ is some $a^k$. Write $k=qm+r$, $0\le r<m$. By Lemma 8.10, $a^r=a^k\,(a^m)^{-q}\in H$. If $r>0$ then $r\in S$, $r<m$: contradiction. So $r=0$, $a^k=(a^m)^q$.
>
> Theorem 8.12 is the special case $G=\mathbb Z=\langle1\rangle$.

> [!example] Example 8.14 (subgroups of $\mu_6$)
> $\mu_6=\langle\omega\rangle$, $\omega=e^{2\pi i/6}$. By 8.13 every subgroup is $\langle\omega^m\rangle$, where $m$ is the least positive exponent in it. One finds $\langle\omega\rangle=\mu_6$, $\langle\omega^2\rangle=\mu_3$, $\langle\omega^3\rangle=\{\pm1\}=\mu_2$, $\langle\omega^6\rangle=\{1\}$, one for each divisor $1,2,3,6$ of 6. ($\langle\omega^4\rangle=\langle\omega^2\rangle$ and $\langle\omega^5\rangle=\mu_6$.)

> [!question] Question 8.15
> (a) Is $(\mathbb Z,-)$ a group? $(\mathbb Z\setminus\{0\},\cdot)$? $(\mathbb Q\setminus\{0\},\cdot)$?
> (b) Is $2\mathbb Z\cup3\mathbb Z$ a subgroup of $\mathbb Z$? Is $4\mathbb Z\cap6\mathbb Z$? Which $n\mathbb Z$ is it?
> (c) Find all generators of $\mu_4$, and all subgroups of $\mu_4$.
> (d) Show $H=\{e,(1\,2\,3),(1\,3\,2)\}\le S_3$ and that $H$ is cyclic.

> [!solution]- Solution 8.15
> (a) $(\mathbb Z,-)$: no. Subtraction is not associative ($(1-1)-1\ne1-(1-1)$). $(\mathbb Z\setminus\{0\},\cdot)$: no, since $2$ has no inverse in $\mathbb Z$. $(\mathbb Q\setminus\{0\},\cdot)$: yes, abelian.
> (b) $2+3=5\notin2\mathbb Z\cup3\mathbb Z$: not closed, so no. $4\mathbb Z\cap6\mathbb Z$ is a subgroup (an intersection of subgroups: nonempty, closed, inverses); by 8.12 it is $n\mathbb Z$ with $n$ its least positive element, $n=12$.
> (c) Generators $i$ and $-i$ (powers of $-1$ give only $\pm1$). Subgroups: $\{1\}$, $\{\pm1\}=\langle-1\rangle$, $\mu_4$.
> (d) $(1\,2\,3)^2=(1\,3\,2)$, $(1\,2\,3)^3=e$; so $H=\langle(1\,2\,3)\rangle$, a subgroup by Lemma 8.10.

---

## Summary checklist (tick before the exam)

- [x] Four parts of an induction proof; extended PMI; A8 Q6 (a)–(d), Quiz Q4; A8 Q7 (a),(b) explanations
- [x] Strong induction: number of base cases = look-back; A9 Q1 (a)–(c); Quiz Q5; why 7 and 11 fail
- [x] WOP template; A9 Q3 (a)–(c); Quiz Q6 (smaller denominator!); A9 Q4 and the comparison
- [x] The cycle PMI ⇒ WOP ⇒ strong ⇒ PMI (and WOP ⇒ PMI directly)
- [x] Proofs of black boxes 1–3; Lecture 18 consequences
- [x] $\mathbb Z$: relation, equivalence, well-definedness of $+,\cdot$, associativity, $0=[1,1]$, $-[a,b]=[b,a]$
- [x] Group axioms; uniqueness of $e$ and $a^{-1}$; A10 Q1–Q4 (tables, $\bar z$, $T$, triangle/rectangle/square)
- [x] Subgroup, cyclic; division algorithm; subgroups of $\mathbb Z$ are $n\mathbb Z$; subgroups of cyclic are cyclic

## Provenance

| Item | Source (read 2026-12-22) |
|---|---|
| Portion | Classroom announcement 18 Nov 2026 (`math/proofs-analysis-topology/classroom-sources.json`) |
| §1 | [[Assignment-8.pdf]] Def. 2, Problems 6–7 (via [[intro-to-proofs/2026-10-22-assignment-8]]); Team Quiz Q4 |
| §2–§3, §4.3 | [[Assignment-9.pdf]] (read in full; Q1(a) garbled); [[Team_Quiz_Assignments_6-9_with_Solutions.pdf]] Q5–Q6 |
| §4.2 | Statement and the two facts used: [[L-25.pdf]] p. 2 ("This is the fact used in Lecture-24…"). Proof 🔵 |
| §5 | Black-box statements and Props 1–3: [[Countable-Uncountable-sets.pdf]] p. 2–3 (Lecture 18). Proofs 🔵; BB 3 follows the A7 Q4 instructor solution's construction |
| §6 | [[L-25.pdf]] pp. 1–3 |
| §7 | Pairs-as-differences remark: [[L-25.pdf]] p. 2; statements: portion. Proofs 🔵 |
| §8.1–8.2 | [[Assignment-10.pdf]] (via [[intro-to-proofs/2026-11-12-assignment-10]]); worked answers 🔵 |
| §8.3 | Theorem statements: portion. Definitions and proofs 🔵; see also [[GT01 Groups Subgroups and Cosets]], [[GT03 Cyclic and Abelian Groups and Direct Products]] |
