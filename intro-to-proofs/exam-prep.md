---
id: intro-to-proofs/exam-prep
aliases: ["Exam prep: Intro to Proofs"]
tags: [exam-prep, intro-to-proofs]
trust_tier: agent_written
---

# Exam prep: Intro to Proofs

<!-- kurooto:exam-prep (kept current by Kurooto from your courses; write your own notes outside these markers) -->
## Next assessment
End-sem (40% of the grade): date not announced yet. Portion announced 2026-11-18: everything discussed in class after the mid-sem till Monday 2026-11-16, excluding Peano's axioms: (1) functions (injection, surjection, bijection, composition, inverse); (2) cardinality (finite, countable, uncountable, Cantor's diagonal argument, $\mathbb Q$ countable, $(0,1)$ and $\mathbb R$ uncountable); (3) induction, strong induction, WOP, applications and their equivalence; (4) proofs of the 3 black-box statements used in the countability lectures; (5) construction of $\mathbb Z$ from the natural numbers and its properties (e.g. associativity of $+$ and $\cdot$); (6) group theory: group, abelian group, cyclic group, subgroup, examples; every subgroup of $\mathbb Z$ is $n\mathbb Z$; every subgroup of a cyclic group is cyclic (induction and WOP) (Classroom: announcement 2026-11-18). Mid-sem was held on 2026-09-25 (answer key: [[intro-to-proofs/2026-10-05-mid-term-paper-answer-key]]). Quizzes run in tutorials; Batch 1 team quiz (Assignments 6-9) questions and solutions are in [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]]; corrected answer sheet viewing was postponed to 2026-12-02 (11:00 AM–12:00 noon) in Room 41 near CCD (moved from Madhava Hall) (Classroom: announcements 2026-12-01). Evaluation: internal 20%, mid-sem 40%, end-sem 40% (Classroom: announcement 2026-08-04); final grade cut-off boundaries were posted on 2026-12-14 (Classroom: announcement 2026-12-14).

## Covered so far
- [[intro-to-proofs/2026-08-06-assignment-1]]: truth tables, De Morgan, tautology/contradiction/contingency, primes, Goldbach and twin prime conjectures
- [[intro-to-proofs/2026-08-13-assignment-2]]: conditionals (converse, contrapositive), quantifiers, negation, quantifier order
- [[intro-to-proofs/2026-09-03-assignment-4]]: posets (extremal elements, bounds, glb/lub), equivalence relations, partitions; 9 practice problems
- [[intro-to-proofs/2026-09-15-ordered-pairs]]: Kuratowski ordered pair and which other encodings work or fail
- [[intro-to-proofs/2026-09-15-tautology]]: tautology vs. merely true statement
- [[intro-to-proofs/2026-09-15-application-of-zorn-s-lemma]]: Zorn's lemma and the existence of a basis
- [[intro-to-proofs/2026-10-05-mid-term-paper-answer-key]]: mid-sem solutions: definitions, truth table, negations, set identities, indexed families, $[a]=[b]\iff a\sim b$, lub from glb
- [[intro-to-proofs/2026-10-08-assignment-5]]: not read (file not downloaded)
- [[intro-to-proofs/2026-10-08-assignment-6]]: not read (file not downloaded)
- [[intro-to-proofs/2026-10-15-assignment-7]]: countable sets, Cartesian products; questions 4 and 5 solved in [[intro-to-proofs/2026-10-19-solutions-assignment-7]]
- [[intro-to-proofs/2026-10-19-solutions-assignment-7]]: instructor solutions for Assignment 7 Q4 (subsets of countable sets) and Q5 (bijections on $A \times B$)
- [[intro-to-proofs/2026-10-20-countable-and-uncountable-sets-lectures-17-to-20]]: Lectures 17 to 20: countability of $\mathbb{Q}$, subset of countable is countable, Cantor's diagonal argument for uncountability of $(0, 1)$ and $\mathbb{R}$, continuum hypothesis
- [[intro-to-proofs/2026-10-22-assignment-8]]: Assignment 8: countability of unions, irrational numbers $\mathbb{R} \setminus \mathbb{Q}$, $\{0, 1\}^\mathbb{N}$, Cantor's theorem $|A| < |\mathcal{P}(A)|$, interval bijections $[0, 1) \sim (0, 1) \sim \mathbb{R}$, induction (PMI) identities and scope
- [[intro-to-proofs/2026-10-30-assignment-9]]: Assignment 9: strong induction, Well-Ordering Principle, equivalence of PMI/strong induction/WOP, WOP proofs (prime divisor, $\sqrt3$ irrational), $n^2+n$ even by WOP vs induction
- [[intro-to-proofs/2026-11-10-peano-s-axioms]]: Lecture 25: Peano axioms (P1)-(P3), predecessor lemma, addition defined from the successor, associativity, order, multiplication, isomorphism of Peano systems (excluded from the end-sem portion)
- [[intro-to-proofs/2026-11-12-assignment-10]]: Assignment 10: group axioms, abelian groups, $\mu_n$, $S^1$, a matrix group, permutation groups $S_n$, symmetries of a triangle, rectangle and square
- [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]]: team quiz with full solutions: functions on $x^2-4$, bijection $\mathbb N\times\mathbb N\to\{m<n\}$, diagonal argument, induction, strong induction ($4x+5y$), WOP ($\sqrt2$ irrational)

## Must know
- Logical equivalence $\sim$ is not equality $=$; De Morgan: $\lnot(P\lor Q)\sim\lnot P\land\lnot Q$ and $\lnot(P\land Q)\sim\lnot P\lor\lnot Q$; $(P\Rightarrow Q)\sim(\lnot P\lor Q)$; $P\lor Q\sim\lnot(\lnot P\land\lnot Q)$ (Classroom: Assignment 1 Q3).
- Contrapositive $\lnot Q\Rightarrow\lnot P$ is equivalent to $P\Rightarrow Q$; the converse $Q\Rightarrow P$ is not. "$P$ only if $Q$", "$P$ is sufficient for $Q$" and "$Q$ is necessary for $P$" all express $P\Rightarrow Q$ (Classroom: Assignment 2 Q1).
- Order of quantifiers matters: $\forall x\,\exists y\,(y>x)$ is not the same as $\exists y\,\forall x\,(y>x)$ (Classroom: Assignment 2 Q6).
- Ordered pair property (OP): $(A,B)=(C,D)\iff A=C$ and $B=D$; a proposed encoding $F$ is valid iff $F(A,B)=F(C,D)\iff A=C,\ B=D$.
- Kuratowski encoding: $(A,B)=\{\{A\},\{A,B\}\}$; $\bigcap(A,B)=\{A\}$, $\bigcup(A,B)=\{A,B\}$. $\{A,B\}$, $\{\{A\},\{B\}\}$ and $\{A,\{B\}\}$ fail; $\{A,\{A,B\}\}$ works in ZFC but needs Regularity.
- $(A,A)=\{\{A\}\}\ne\{A\}$ by Regularity (else $A\in A$); this is a consequence, not the defining property.
- Tautology: a compound statement true under every truth assignment, a property of logical form. True statement $\not\Rightarrow$ tautology (e.g. $0\ne1$, $5<7$); $(P\land Q)\Rightarrow P$, $P\lor\lnot P$ and $P\land(P\Rightarrow Q)\Rightarrow Q$ are tautologies (Classroom: mid-sem Q1-Q2). A contradiction is false under every assignment, e.g. $P\land\lnot P$ (Classroom: Assignment 1 Q4).
- Partial order: reflexive ($a \le a$), antisymmetric ($a \le b \land b \le a \implies a=b$), transitive ($a \le b \land b \le c \implies a \le c$). Equivalence relation: reflexive, symmetric, transitive (mid-sem Q1).
- Negation rules: $\lnot(\forall x\,p)\sim\exists x\,\lnot p$; $\lnot(\exists y\,q)\sim\forall y\,\lnot q$; $\lnot(P\Rightarrow Q)\sim P\land\lnot Q$ (mid-sem Q3, Assignment 2).
- $A\times B=B\times A\Rightarrow A=B$ fails only when one set is empty and the other is not; a minimum need not exist when minimal elements do (e.g. $\{2,3\}$ under divisibility) (mid-sem Q4).
- Chain: subset of a poset with every two elements comparable. Maximal element $m$: $m\le x\Rightarrow x=m$.
- Zorn's Lemma: a nonempty poset in which every chain has an upper bound has a maximal element.
- Basis of a vector space: every vector space over a field has a basis (poset of linearly independent subsets ordered by inclusion; union of a chain is independent; maximal element spans).
- Equivalence classes: $[a]=[b]\iff a\sim b$; two equivalence classes are either identical or disjoint; equivalence relations on $A$ are in bijection with partitions of $A$ (mid-sem Q7, Assignment 4 Q8-Q9).
- Minimum is unique if it exists; every nonempty finite poset has at least one maximal and one minimal element.
- Lub from glb: if every nonempty subset of a poset has a glb and $S$ has an upper bound, then $\mathrm{lub}(S)=\mathrm{glb}(\text{upper bounds of }S)$ (mid-sem Q8).
- Congruence mod $n$: $a\equiv b\pmod n\Rightarrow a^2\equiv b^2\pmod n$; $\bigcup_{n\in\mathbb N}n\mathbb Z=\mathbb Z$, $\bigcap_{n\in\mathbb N}n\mathbb Z=\{0\}$.
- Injective: $f(x)=f(z)\Rightarrow x=z$; surjective: every $y$ in the codomain is $f(x)$ for some $x$; bijective: both. To show non-injective give $x\ne z$ with $f(x)=f(z)$; to show non-surjective give a codomain element with no pre-image. Restricting a non-injective $f$ to a suitable domain can give a bijection onto its image: $x^2-4$ on $D=[0,\infty)$ is a bijection onto $[-4,\infty)$ (Classroom: team quiz Q1).
- Finite set: $A = \emptyset$ or there exists a bijection $A \to \{1, 2, \dots, k\}$ for some $k \in \mathbb{N}$ (Classroom: Lecture 17).
- Equicardinality: $|A| = |B| \iff \exists$ bijection $A \to B$. Cardinality equivalence $\sim$ is reflexive, symmetric ($f^{-1}$), and transitive ($g \circ f$) (Classroom: Lecture 17-18).
- Countable set: a set is countable if it is finite or in bijection with $\mathbb{N}$ ($|A| = \aleph_0$) (Classroom: Lecture 17).
- Countability of $\mathbb{Q}$: $\mathbb{Q}_{>0}$ is countable via diagonal grid traversal of reduced fractions $m/n$; $\mathbb{Q}_{<0}$ is countable via $x \mapsto -x$; $\mathbb{Q} = \mathbb{Q}_{<0} \cup \{0\} \cup \mathbb{Q}_{>0}$ is countably infinite via $f(1)=0$, $f(2k)=a_k$, $f(1+2t)=-a_t$ (Classroom: Lecture 17).
- Subsets of countable sets: if $A \subseteq B$ and $B$ is finite, $A$ is finite; if $B$ is countably infinite, any non-empty subset $A \subseteq B$ is countable (well-ordering extraction of increasing indices $n_{k+1} = \min\{n > n_k : f(n) \in A\}$) (Classroom: Lecture 18, Assignment 7 Q4).
- Uncountable set criterion: if $A \subseteq B$ and $A$ is uncountable, then $B$ is uncountable (Classroom: Lecture 18, Assignment 8).
- Proper subset non-equivalence: a finite set is never in bijection with any of its proper subsets. Conversely, any infinite set is in bijection with a proper subset (e.g. $\mathbb{N} \sim \text{odd natural numbers}$ via $n \mapsto 2n-1$) (Classroom: Lecture 18).
- $S=\{(m,n)\in\mathbb N^2:m<n\}$ is countably infinite: $F(a,b)=(a,a+b)$ is a bijection $\mathbb N\times\mathbb N\to S$ (injective: compare coordinates; surjective: $F(m,n-m)=(m,n)$) (Classroom: team quiz Q2).
- Uncountability of $(0, 1)$: every real in $(0, 1)$ has a unique normalized decimal representation (not ending in infinite 9s); no function $f: \mathbb{N} \to (0, 1)$ is surjective by Cantor's diagonal argument (perturber $b_k = 3$ if $a_{kk} \ne 3$, $b_k = 7$ if $a_{kk}=3$ satisfies $b \notin \operatorname{Im}(f)$) (Classroom: Lecture 19).
- Interval equicardinality: any open interval $(a, b) \sim (0, 1)$ via linear bijection $f(x) = a + (b-a)x$. $(0, 1) \sim \mathbb{R}$ via piecewise bijection $f(x) = 1 - \frac{1}{2x}$ on $(0, 1/2]$ and $\frac{1}{2(1-x)} - 1$ on $[1/2, 1)$ with inverse $g(y) = \frac{1}{2(1-y)}$ for $y \le 0$ and $1 - \frac{1}{2(1+y)}$ for $y \ge 0$. Hence $(a, b)$ and $\mathbb{R}$ are uncountable, with $|\mathbb{R}| = \mathfrak{c} = 2^{\aleph_0}$ (Classroom: Lecture 19-20).
- Boundary absorption (Hilbert hotel): $[0, 1) \sim (0, 1)$ via $g(0) = 1/2$, $g(1/n) = 1/(n+1)$ for $n \ge 2$, $g(x) = x$ otherwise; hence $[0, 1] \sim (0, 1) \sim \mathbb{R}$ (Classroom: Assignment 8 Q5).
- Countable union of countable sets: if $\{A_i\}_{i \in \mathbb{N}}$ are pairwise disjoint and countably infinite with bijections $f_i: \mathbb{N} \to A_i$, then $F((i, n)) = f_i(n)$ is a bijection $\mathbb{N} \times \mathbb{N} \to \bigcup_{i \in \mathbb{N}} A_i$, so $\bigcup_{i \in \mathbb{N}} A_i$ is countably infinite (Classroom: Assignment 8 Q2).
- Irrationals: $\mathbb{R} \setminus \mathbb{Q}$ is uncountable (if countable, $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$ would be countable) (Classroom: Assignment 8 Q1).
- Sequence space: $\{0, 1\}^\mathbb{N}$ is uncountable via diagonal sequence $b_n = 1 - a_{nn}$ (Classroom: Assignment 8 Q3). Variant: sequences with first entry $0$ form an uncountable set; diagonalise on positions $n+1$ via $b_{n+1}=1-a^{(n)}_{n+1}$, $b_1=0$, so $b$ stays in the set; infiniteness shown by the sequences with a single $1$ at position $2,3,\dots$ (Classroom: team quiz Q3).
- Cantor's Theorem: for every set $A$, $|A| < |\mathcal{P}(A)|$; no function $f: A \to \mathcal{P}(A)$ is surjective, because $B = \{a \in A : a \notin f(a)\} \notin \operatorname{Im}(f)$ (Classroom: Lecture 20, Assignment 8 Q4).
- Continuum Hypothesis (CH): there is no set $X$ with $\aleph_0 < |X| < \mathfrak{c}$; independent of ZFC (Gödel 1940, Cohen 1963) (Classroom: Lecture 20).
- Inductive sets and PMI: $S \subseteq \mathbb{N}$ is inductive if $k \in S \implies k+1 \in S$. If $1 \in S$ and $S$ is inductive, $S = \mathbb{N}$. Every induction proof requires: (1) predicate $P(n)$, (2) base case, (3) inductive hypothesis $P(k) \implies P(k+1)$, (4) conclusion by PMI (Classroom: Assignment 8).
- Identity $\sum_{j=1}^n j(j+1)=\frac{n(n+1)(n+2)}3$: base $n=1$ gives $2$; step adds $(k+1)(k+2)$ to $\frac{k(k+1)(k+2)}3$ (Classroom: team quiz Q4).
- Strong induction: if (i) $P(1)$ is true and (ii) for every $k\in\mathbb N$, $P(1),\dots,P(k)$ all true implies $P(k+1)$ true, then $P(n)$ holds for every $n\in\mathbb N$ (Classroom: Assignment 9).
- Representability: every $n\ge12$ is $4x+5y$ ($x,y\ge0$); base cases $12,13,14,15$ (four, because the step goes back by $4$); step $n=4(x+1)+5y$ from $n-4$; $11$ is not representable (Classroom: team quiz Q5).
- Least element: $m\in S$ is a least element of $S\subseteq\mathbb N$ if $m\le s$ for all $s\in S$; it is unique, written $m=\min S$. Well-Ordering Principle (WOP): every nonempty subset of $\mathbb N$ has a least element; it also holds for $\mathbb N\cup\{0\}$ and $\{n\in\mathbb Z:n\ge m\}$ (Classroom: Assignment 9).
- PMI, strong induction and WOP are equivalent statements about $\mathbb N$ (Classroom: Assignment 9).
- WOP proof template: let $S$ be the set of counterexamples, suppose $S\ne\emptyset$, take $m=\min S$ and produce a counterexample smaller than $m$; always say which set the least element is taken from and why it is nonempty (Classroom: Assignment 9).
- $\sqrt2$ irrational by WOP: $D=\{q\in\mathbb N:\exists p\in\mathbb Z,\ p^2=2q^2\}$; if nonempty take $q=\min D$; $p$ even, $p=2u$, then $q^2=2u^2$ so $q=2v$ and $v\in D$ with $v<q$, a contradiction. Uses: $p^2$ even $\Rightarrow$ $p$ even (Classroom: team quiz Q6; same method for $\sqrt3$ in Assignment 9 Q3(c)).
- Peano system (excluded from the end-sem portion, but the construction of $\mathbb Z$ builds on it): a set $N$ with a distinguished element $1$ and a function $s:N\to N$ such that (P1) $1\notin\operatorname{Im}(s)$; (P2) $s$ is injective; (P3) if $S\subseteq N$, $1\in S$ and $s(S)\subseteq S$, then $S=N$. (P3) is PMI written with $s(k)$ for $k+1$ (Classroom: L-25, Lecture 25).
- Each Peano axiom is independent: $X=\{1\}$, $s(1)=1$ violates only (P1); $X=\{1,2\}$, $s(1)=s(2)=2$ violates only (P2); $\mathbb N\cup\mathbb N'$ (disjoint copy) violates only (P3) (Classroom: L-25).
- Predecessor lemma: every $n\ne1$ equals $s(m)$ for exactly one $m$; proof by (P3) on $S=\{1\}\cup\operatorname{Im}(s)$, uniqueness by (P2) (Classroom: L-25).
- Addition is defined by $n+1:=s(n)$ and $n+s(m):=s(n+m)$, i.e. $n+(m+1)=(n+m)+1$; this rule is a definition, not associativity. Multiplication: $n\cdot1:=n$, $n\cdot(m+1):=n\cdot m+n$ (Classroom: L-25).
- From the Peano axioms: $1+n=n+1$ (Theorem 3); $(a+b)+c=a+(b+c)$ by induction on $c$ (Theorem 4); with $a<b$ meaning $b=a+x$ for some $x$, $a<b\Rightarrow a+1\le b$ (Theorem 5). Lemma 1 and Theorem 5 are the two facts behind PMI $\Rightarrow$ WOP (Classroom: L-25).
- Any two Peano systems are isomorphic (bijection taking $1\mapsto1$ and commuting with successors); ZFC supplies a model via $0=\emptyset$, $s(x)=x\cup\{x\}$ and the Axiom of Infinity (Classroom: L-25).
- Binary operation: a function $*:G\times G\to G$ on a nonempty set $G$; it already includes closure, $a*b\in G$ for all $a,b\in G$ (Classroom: Assignment 10).
- Group: a pair $(G,*)$ with $G$ nonempty and $*$ a binary operation such that (G1) $(a*b)*c=a*(b*c)$ for all $a,b,c$; (G2) there is $e\in G$ with $e*a=a*e=a$ for all $a$; (G3) for every $a$ there is $b$ with $a*b=b*a=e$. The identity $e$ is unique, each inverse $b=a^{-1}$ is unique, and the order of $G$ is $|G|$ (Classroom: Assignment 10).
- Abelian group: $a*b=b*a$ for all $a,b\in G$; non-abelian if $a*b\ne b*a$ for some $a,b$ (Classroom: Assignment 10).
- Permutation group: a permutation of a nonempty set $X$ is a bijection $X\to X$; $\mathrm{Sym}(X)$ is a group under composition with identity $\mathrm{id}_X$ and inverse $f^{-1}$; $f\circ g$ means "first $g$, then $f$". $S_n=\mathrm{Sym}(\{1,\dots,n\})$ has $n!$ elements; two-row notation $\begin{pmatrix}1&2&3\\2&3&1\end{pmatrix}$ is the same as the cycle $(1\ 2\ 3)$ (Classroom: Assignment 10).
- Examples to check against the axioms: $\mu_n=\{z\in\mathbb C:z^n=1\}$ (exactly $n$ elements $z_k=\cos\frac{2\pi k}{n}+i\sin\frac{2\pi k}{n}$), the unit circle $S^1$, and $T=\left\{\begin{pmatrix}1&a\\0&1\end{pmatrix}:a\in\mathbb R\right\}$ under matrix multiplication (Classroom: Assignment 10 Q1-Q3).

## Typical questions
- Build truth tables (up to three variables), verify equivalences such as De Morgan, classify as tautology/contradiction/contingency: [[intro-to-proofs/2026-08-06-assignment-1]] Q1-Q5.
- Express a conditional in "only if", "sufficient", "necessary" forms; write converse and contrapositive; negate conditionals as $P\land\lnot Q$: [[intro-to-proofs/2026-08-13-assignment-2]] Q1-Q2.
- Symbolise quantified statements, negate them and compare truth values (including quantifier order and the $L(x,y)$ likes-book family): Assignment 2 Q3-Q8.
- Minimal/maximal, minimum/maximum, bounds, glb/lub of a subset of a poset (divisibility, power set, product order, subspaces): [[intro-to-proofs/2026-09-03-assignment-4]] Q1-Q4.
- Decide whether a relation is an equivalence relation and find its classes; build relations with prescribed properties: Assignment 4 Q5-Q7.
- Prove uniqueness of the minimum, existence of maximal elements in finite posets, classes equal or disjoint, equivalence relation $\leftrightarrow$ partition: Assignment 4 Q8-Q9.
- Test whether a set expression is a valid ordered pair: [[intro-to-proofs/2026-09-15-ordered-pairs]].
- Decide whether a statement is a tautology (truth table) vs. just true: [[intro-to-proofs/2026-09-15-tautology]]; build a truth table: mid-sem Q2.
- Negate quantified statements and decide which version is true: mid-sem Q3.
- Prove set identities by double inclusion; compute unions and intersections of indexed families: mid-sem Q5-Q6 in [[intro-to-proofs/2026-10-05-mid-term-paper-answer-key]].
- Prove $[a]=[b]\iff a\sim b$; list a congruence class: mid-sem Q7.
- Prove a lub exists from glb hypotheses: mid-sem Q8.
- Zorn's lemma argument for existence of a maximal object: [[intro-to-proofs/2026-09-15-application-of-zorn-s-lemma]].
- Find the image and pre-image of a function, decide injectivity/surjectivity, and choose a domain making it a bijection (e.g. $x^2-4$): [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]] Q1.
- Construct and prove an explicit bijection $\mathbb N\times\mathbb N\to\{(m,n):m<n\}$ and deduce countability: [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]] Q2.
- Diagonal argument for a restricted sequence space (first entry fixed): [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]] Q3.
- Prove non-empty subset of a countable set is countable (induction for finite sets, well-ordering minimum extraction for countably infinite): [[intro-to-proofs/2026-10-19-solutions-assignment-7]] Q4.
- Prove $A \times B$ is countably infinite given $A, B$ countably infinite: [[intro-to-proofs/2026-10-19-solutions-assignment-7]] Q5.
- Prove a set is countable by exhibiting an explicit bijection or diagonal traversal with $\mathbb{N}$: [[intro-to-proofs/2026-10-20-countable-and-uncountable-sets-lectures-17-to-20]] (e.g. $\mathbb{Q}$, $\mathbb{Z}$, $E$).
- Prove a countable union of countable sets is countable: [[intro-to-proofs/2026-10-22-assignment-8]] Q2.
- Prove a set is uncountable by showing an uncountable subset or by contradiction using union of countable sets: [[intro-to-proofs/2026-10-22-assignment-8]] Q1b ($\mathbb{R} \setminus \mathbb{Q}$).
- Execute Cantor's diagonal argument: on decimal expansions in $(0, 1)$ ([[intro-to-proofs/2026-10-20-countable-and-uncountable-sets-lectures-17-to-20]]) or on binary sequences $\{0, 1\}^\mathbb{N}$ ([[intro-to-proofs/2026-10-22-assignment-8]] Q3).
- Prove Cantor's theorem $|A| < |\mathcal{P}(A)|$ using the diagonal set $B = \{a \in A : a \notin f(a)\}$: [[intro-to-proofs/2026-10-22-assignment-8]] Q4.
- Construct bijections between intervals with differing boundary points ($[0, 1) \sim (0, 1) \sim [0, 1] \sim \mathbb{R}$): [[intro-to-proofs/2026-10-22-assignment-8]] Q5, [[intro-to-proofs/2026-10-20-countable-and-uncountable-sets-lectures-17-to-20]].
- Mathematical induction proofs: summations (e.g. $\sum j(j+1)$, [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]] Q4), factorials, divisibility ($6 \mid n^3 + 5n$), and inequalities ($2^n > n^2$ for $n \ge 5$): [[intro-to-proofs/2026-10-22-assignment-8]] Q6.
- Conceptual analysis of PMI: explaining why inductive step without base case is insufficient, and why PMI cannot prove statements on $\mathbb{Q}$: [[intro-to-proofs/2026-10-22-assignment-8]] Q7.
- Strong induction on recurrences (bound a sequence, guess and prove a closed form) and on representability ($n=3x+5y$ for $n\ge8$, $n=4x+5y$ for $n\ge12$; how many base cases, why the smallest failing value fails): [[intro-to-proofs/2026-10-30-assignment-9]] Q1, [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]] Q5.
- Prove WOP implies strong induction via $\min$ of the set of failures: [[intro-to-proofs/2026-10-30-assignment-9]] Q2.
- WOP proofs: every $n\ge2$ has a prime divisor, nonempty subsets of $\mathbb Z$ bounded below have a least element, no rational has square 2 or 3: [[intro-to-proofs/2026-10-30-assignment-9]] Q3, [[intro-to-proofs/2026-11-18-team-quiz-assignments-6-9-with-solutions]] Q6.
- Prove $n^2+n$ is even by WOP and by ordinary induction, and compare the two: [[intro-to-proofs/2026-10-30-assignment-9]] Q4.
- Check which Peano axioms a given structure satisfies; prove cancellation, $n\cdot1=1\cdot n$, distributivity, "no $n<1$", and antisymmetry of $<$ from (P1)-(P3): exercises (a)-(e) in [[intro-to-proofs/2026-11-10-peano-s-axioms]] (Peano's axioms are excluded from the end-sem portion).
- Verify the group axioms (closure, associativity, identity, inverses, commutativity) for $\mu_4$ from its multiplication table, for $\mu_n$, for $S^1$ (inverse $=\bar z$) and for the matrix set $T$: [[intro-to-proofs/2026-11-12-assignment-10]] Q1-Q3.
- List the symmetries of an equilateral triangle as elements of $S_3$ in two-row notation, show they form all of $S_3$ and decide whether it is abelian; repeat for a non-square rectangle and a square: [[intro-to-proofs/2026-11-12-assignment-10]] Q4.

## Gaps
- End-sem date not announced. No due dates were given in Classroom for Assignments 1, 2, 4, 5, 6, 7, 8, 9 and 10.
- Assignments 3, 5, and 6: files could not be downloaded, so their problem statements are not in the notes.
- Assignment 7: Questions 1 to 3 are not in the notes (only solutions for Questions 4 and 5 were posted).
- Assignment 9 Q1(a): the PDF text is garbled ($a_1$ and the bound are not legible); check the original.
- Assignments 1, 2, 9 and 10 are filed as problem lists only; no solutions were posted, so worked answers are not in the notes.
- End-sem topics with no notes in this folder yet: composition and inverse of functions (theorems), the proofs of the 3 black-box statements used in the countability lectures, the construction of $\mathbb Z$ from the natural numbers (and associativity of its $+$ and $\cdot$), subgroups, cyclic groups, "every subgroup of $\mathbb Z$ is $n\mathbb Z$" and "every subgroup of a cyclic group is cyclic". Assignment 10 only covers group axioms, abelian groups and permutation groups; the class notation for groups is not cross-checked with their chapter [[10-Group-Theory/GT01 Groups Subgroups and Cosets]]. Which three statements count as the "black-box" ones is not stated in the post.
- Lecture 24 (PMI $\Rightarrow$ WOP, Theorem 1) is referred to by Lecture 25 but is not in the notes. The Recursion Theorem and the "further results" in Lecture 25 were taken as given without full proofs (Peano's axioms themselves are excluded from the end-sem).
- Their own chapters on this material ([[11-Proofs-Analysis-Topology/PA05 Induction and the Number Systems]], [[11-Proofs-Analysis-Topology/PA08 Mathematical Induction]], [[11-Proofs-Analysis-Topology/PA09 Strong Induction and Recursion]], [[11-Proofs-Analysis-Topology/PA10 Well-Ordering and Well-Ordered Pairs]]) are not yet cross-checked with the class notation.
<!-- /kurooto:exam-prep -->
