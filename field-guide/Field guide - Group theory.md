---
title: "Field guide - Group theory"
type: reference
scope: [extra-beyond]
tags: [field-guide, agent-written, extra/beyond, src/web]
made: 2026-12-28
---
# Field guide: Group theory

> [!extra-beyond] 🔵 Extra · beyond
> 49 short entries around [Group theory](https://en.wikipedia.org/wiki/Group_theory). The texts are the openings of Wikipedia articles, shortened, CC BY-SA 4.0. Nothing here was taught or checked against a course.

**Papers per year** with these words in title or abstract: 8 in 1950, 880 in 2025 (OpenAlex, 2026-12-28).

## In time

- **1802** Niels Henrik Abel, born
- **1811** Évariste Galois, born
- **1821** Arthur Cayley, born
- **1842** Sophus Lie, born
- **1849** Ferdinand Georg Frobenius, born
- **1979** Monstrous moonshine, discovered

## Ideas

### Group theory
In abstract algebra, group theory studies the algebraic structures known as groups. The concept of a group is central to abstract algebra: other well-known algebraic structures, such as rings, fields, and vector spaces, can all be seen as groups endowed with additional operations and axioms. Groups recur throughout mathematics, and the methods of group theory have influenced many parts of algebra. Linear algebraic groups and Lie groups are two branches of group theory that have experienced advances and have become subject areas in their own right. Various physical systems, such as crystals and the hydrogen atom, and three of the four known fundamental forces in the universe, may be modelled by symmetry groups.

- Next to: [[#Niels Henrik Abel]], [[#Arthur Cayley]], [[#Ferdinand Georg Frobenius]], [[#Word problem for groups]], [[#Cayley's theorem]], [[#Sophus Lie]], [[#Schur's lemma]]
- [Article](https://en.wikipedia.org/wiki/Group_theory)

### Group
In mathematics, a group is a set with an operation that combines any two elements of the set to produce a third element within the same set. The following conditions must hold: the operation is associative, it has an identity element, and every element of the set has an inverse element. For example, the integers with the addition operation form a group. The concept of a group was elaborated for handling, in a unified way, many mathematical structures such as numbers, geometric shapes and polynomial roots. Because the concept of groups is ubiquitous in numerous areas both within and outside mathematics, some authors consider it as a central organizing principle of contemporary mathematics.

- In these notes: [[Group]]
- Next to: [[#Ferdinand Georg Frobenius]], [[#Arthur Cayley]], [[#Wallpaper group]], [[#Composition series]], [[#Root system]], [[#Sophus Lie]], [[#Schur's lemma]]
- [Article](https://en.wikipedia.org/wiki/Group_%28mathematics%29)

### Subgroup
In group theory, a branch of mathematics, a subset of a group G is a subgroup of G if the members of that subset form a group with respect to the group operation in G. Formally, given a group G under a binary operation ∗, a subset H of G is called a subgroup of G if H also forms a group under the operation ∗. More precisely, H is a subgroup of G if the restriction of ∗ to H × H is a group operation on H. This is often denoted H ≤ G, read as "H is a subgroup of G". The trivial subgroup of any group is the subgroup {e} consisting of just the identity element. A proper subgroup of a group G is a subgroup H which is a proper subset of G (that is, H ≠ G). This is often represented notationally by H < G, read as "H is a proper subgroup of G".

- In these notes: [[Subgroup]]
- Next to: [[#Wallpaper group]], [[#Isomorphism theorems]], [[#Cayley's theorem]], [[#Coset]], [[#Conjugacy class]], [[#Character theory]], [[#Space group]]
- [Article](https://en.wikipedia.org/wiki/Subgroup)

### Normal subgroup
In abstract algebra, a normal subgroup (also known as an invariant subgroup or self-conjugate subgroup) is a subgroup that is invariant under conjugation by members of the group of which it is a part. In other words, a subgroup N of the group G is normal in G if and only if gng−1∈N for all g∈G and n∈N. The usual notation for this relation is N◃G. Normal subgroups are important because they (and only they) can be used to construct quotient groups of the given group. Furthermore, the normal subgroups of G are precisely the kernels of group homomorphisms with domain G, which means that they can be used to internally classify those homomorphisms. Évariste Galois was the first to realize the importance of the existence of normal subgroups.

- In these notes: [[Normal Subgroup]]
- Next to: [[#Composition series]], [[#Isomorphism theorems]], [[#Évariste Galois]], [[#Coset]], [[#Conjugacy class]], [[#Galois theory]], [[#Cayley graph]]
- [Article](https://en.wikipedia.org/wiki/Normal_subgroup)

### Quotient group
In the branch of mathematics known as group theory, a quotient group or factor group is a group obtained by aggregating similar elements of a larger group using an equivalence relation that preserves some of the group structure (the rest of the structure is "factored out"). The elements of the group are cosets of a subgroup within the original larger group. For example, the cyclic group of addition modulo n can be obtained from the group of integers under addition by identifying elements that differ by a multiple of n and defining a group structure that operates on each such class (known as a congruence class) as a single entity.

- In these notes: [[Quotient Group]]
- Next to: [[#Word problem for groups]], [[#Isomorphism theorems]], [[#Presentation of a group]], [[#Coset]], [[#Space group]], [[#Lagrange's theorem]], [[#Monstrous moonshine]]
- [Article](https://en.wikipedia.org/wiki/Quotient_group)

### Coset
In mathematics, specifically group theory, a subgroup H of a group G may be used to decompose the underlying set of G into disjoint, equal-size subsets called cosets. There are left cosets and right cosets. Cosets (both left and right) have the same number of elements (cardinality) as does H. Furthermore, H itself is both a left coset and a right coset. The number of left cosets of H in G is equal to the number of right cosets of H in G. This common value is called the index of H in G and is usually denoted by [G: H]. Cosets are a basic tool in the study of groups; for example, they play a central role in Lagrange's theorem that states that for any finite group G, the number of elements of every subgroup H of G divides the number of elements of G.

- In these notes: [[Coset]]
- Next to: [[#Cayley's theorem]], [[#Évariste Galois]], [[#Conjugacy class]], [[#Character theory]], [[#Lagrange's theorem]], [[#Rubik's Cube group]], [[#Sylow theorems]], [[#Quotient group]]
- [Article](https://en.wikipedia.org/wiki/Coset)

### Lagrange's theorem
In the mathematical field of group theory, Lagrange's theorem states that if H is a subgroup of any finite group G, then |H| is a divisor of |G|. That is, the order (number of elements) of every subgroup divides the order of the whole group. The theorem is named after Joseph-Louis Lagrange. The following variant states that for a subgroup H of a finite group G, not only is |G|/|H| an integer, but its value is the index [G:H], defined as the number of left cosets of H in G. This variant holds even if G is infinite, provided that |G|, |H|, and [G:H] are interpreted as cardinal numbers.

- In these notes: [[Lagrange's Theorem]]
- Next to: [[#Coset]], [[#Monstrous moonshine]], [[#Rubik's Cube group]], [[#Nilpotent group]], [[#Sylow theorems]], [[#Free group]], [[#Quaternion group]], [[#Quotient group]]
- [Article](https://en.wikipedia.org/wiki/Lagrange%27s_theorem_%28group_theory%29)

### Group homomorphism
In mathematics, given two groups, (G,∗) and (H, ·), a group homomorphism from (G,∗) to (H, ·) is a function h: G → H such that for all u and v in G it holds that h(u∗v)=h(u)⋅h(v) where the group operation on the left side of the equation is that of G and on the right side that of H. From this property, one can deduce that h maps the identity element eG of G to the identity element eH of H, h(eG)=eH and it also maps inverses to inverses in the sense that h(u−1)=h(u)−1. Hence one can say that h "is compatible with the group structure". In areas of mathematics where one considers groups endowed with additional structure, a homomorphism sometimes means a map that respects not only the group structure (as above) but also the extra structure.

- Next to: [[#Cayley's theorem]], [[#Schur's lemma]], [[#Isomorphism theorems]], [[#Presentation of a group]], [[#Conjugacy class]], [[#Cayley graph]], [[#Representation theory]]
- [Article](https://en.wikipedia.org/wiki/Group_homomorphism)

### Isomorphism theorems
In mathematics, specifically abstract algebra, the isomorphism theorems (also known as Noether's isomorphism theorems) are theorems that describe the relationship among quotients, homomorphisms, and subobjects. Versions of the theorems exist for groups, rings, vector spaces, modules, Lie algebras, and other algebraic structures. In universal algebra, the isomorphism theorems can be generalized to the context of algebras and congruences.

- In these notes: [[Isomorphism Theorems]]
- Next to: [[#Schur's lemma]], [[#Presentation of a group]], [[#Lie algebra]], [[#Semidirect product]], [[#Quotient group]], [[#Subgroup]], [[#Group homomorphism]], [[#Normal subgroup]]
- [Article](https://en.wikipedia.org/wiki/Isomorphism_theorems)

### Cyclic group
In abstract algebra, a cyclic group or monogenous group is a group that is generated by a single element. That is, it is a set of invertible elements with a single associative binary operation, and it contains an element g such that every other element of the group may be obtained by repeatedly applying the group operation to g or its inverse. Each element can be written as an integer power of g in multiplicative notation, or as an integer multiple of g in additive notation. This element g is called a generator of the group. Every infinite cyclic group is isomorphic to the additive group of Z, the integers. Every finite cyclic group of order n is isomorphic to the additive group of Z/nZ, the integers modulo n.

- In these notes: [[Cyclic Group]]
- Next to: [[#Word problem for groups]], [[#Wallpaper group]], [[#Composition series]], [[#Presentation of a group]], [[#Galois theory]], [[#Cayley graph]], [[#Conjugacy class]]
- [Article](https://en.wikipedia.org/wiki/Cyclic_group)

### Abelian group
In mathematics, an abelian group,[note 1] also called a commutative group, is a group in which the result of applying the group operation to two group elements does not depend on the order in which they are written. That is, the group operation is commutative. With addition as an operation, the integers and the real numbers form abelian groups, and the concept of an abelian group may be viewed as a generalization of these examples. Abelian groups are named after the Norwegian mathematician Niels Henrik Abel. The concept of an abelian group underlies many fundamental algebraic structures, such as fields, rings, vector spaces, and algebras.

- Next to: [[#Niels Henrik Abel]], [[#Wallpaper group]], [[#Schur's lemma]], [[#Isomorphism theorems]], [[#Évariste Galois]], [[#Conjugacy class]], [[#Galois theory]]
- [Article](https://en.wikipedia.org/wiki/Abelian_group)

### Symmetric group
In abstract algebra, particularly in group theory, the symmetric group defined over any set is the group whose elements are all the bijections from the set to itself, and whose group operation is the composition of functions. In particular, the finite symmetric group Sn defined over a finite set of n symbols consists of the permutations that can be performed on the n symbols. Since there are n! (n factorial) such permutation operations, the order (number of elements) of the symmetric group Sn is n!.

- In these notes: [[Symmetric Group]]
- Next to: [[#Cayley's theorem]], [[#Dynkin diagram]], [[#Presentation of a group]], [[#Representation theory]], [[#Conjugacy class]], [[#Galois theory]], [[#Space group]]
- [Article](https://en.wikipedia.org/wiki/Symmetric_group)

### Alternating group
In mathematics, an alternating group is the group of even permutations of a finite set. The alternating group on a set of n elements is called the alternating group of degree n, or the alternating group on n letters and denoted by An or Alt(n).

- In these notes: [[Alternating Group]]
- Next to: [[#Schur's lemma]], [[#Évariste Galois]], [[#Galois theory]], [[#Cayley graph]], [[#Space group]], [[#Monstrous moonshine]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Alternating_group)

### Dihedral group
In mathematics, a dihedral group is the group of symmetries of a regular polygon, which includes rotations and reflections. Dihedral groups are among the simplest examples of finite groups, and they play an important role in group theory, geometry, and chemistry. The notation for the dihedral group differs in geometry and abstract algebra. In geometry, Dn or Dihn refers to the symmetries of the n-gon, a group of order 2n. In abstract algebra, D2n refers to this same dihedral group. This article uses the geometric convention, Dn.

- In these notes: [[Dihedral Group]]
- Next to: [[#Wallpaper group]], [[#Dynkin diagram]], [[#Presentation of a group]], [[#Representation theory]], [[#Conjugacy class]], [[#Cayley graph]], [[#Character theory]]
- [Article](https://en.wikipedia.org/wiki/Dihedral_group)

### Quaternion group
In group theory, the quaternion group Q8 (sometimes just denoted by Q) is a non-abelian group of order eight, isomorphic to the eight-element subset {1,i,j,k,−1,−i,−j,−k} of the quaternions under multiplication. It is given by the group presentation Q8=⟨e¯,i,j,k∣e¯2=e,i2=j2=k2=ijk=e¯⟩, where e is the identity element and e commutes with the other elements of the group. These relations, discovered by W. R. Hamilton, also generate the quaternions as an algebra over the real numbers. Another presentation of Q8 is Q8=⟨a,b∣a4=e,a2=b2,ba=a−1b⟩. Like many other finite groups, it can be realized as the Galois group of a certain field of algebraic numbers.

- In these notes: [[Quaternion Group]]
- Next to: [[#Presentation of a group]], [[#Galois theory]], [[#Cayley graph]], [[#Character theory]], [[#Space group]], [[#Lagrange's theorem]], [[#Monstrous moonshine]]
- [Article](https://en.wikipedia.org/wiki/Quaternion_group)

### Group action
In mathematics, an action of a group G on a set S is, loosely speaking, an operation that takes an element of G and an element of S and produces another element of S. More formally, it is a group homomorphism from G to the automorphism group of S (the set of all bijections on S along with group operation being function composition). One says that G acts on S. Many sets of transformations form a group under function composition; for example, the rotations around a point in the plane. It is often useful to consider the group as an abstract group, and to say that one has a group action of the abstract group that consists of performing the transformations of the group of transformations.

- In these notes: [[Group Action]]
- Next to: [[#Wallpaper group]], [[#Cayley's theorem]], [[#Schur's lemma]], [[#Coset]], [[#Conjugacy class]], [[#Lie algebra]], [[#Monstrous moonshine]]
- [Article](https://en.wikipedia.org/wiki/Group_action)

### Conjugacy class
In mathematics, especially group theory, two elements a and b of a group are conjugate if there is an element g in the group such that b=gag−1. This is an equivalence relation whose equivalence classes are called conjugacy classes. In other words, each conjugacy class is closed under the maps a↦gag−1, with g an element of the group. Members of the same conjugacy class cannot be distinguished by using only the group structure, and therefore share many properties. The study of conjugacy classes of non-abelian groups is fundamental for the study of their structure. For an abelian group, each conjugacy class is a set containing one element (singleton set). Functions that are constant for members of the same conjugacy class are called class functions.

- In these notes: [[Conjugacy Class]]
- Next to: [[#Coset]], [[#Cayley graph]], [[#Character theory]], [[#Rubik's Cube group]], [[#Sylow theorems]], [[#Free group]], [[#Group action]], [[#E8]]
- [Article](https://en.wikipedia.org/wiki/Conjugacy_class)

### Sylow theorems
In mathematics, specifically in the field of finite group theory, the Sylow theorems are a collection of theorems named after the Norwegian mathematician Peter Ludwig Sylow that give detailed information about the number of subgroups of fixed order that a given finite group contains. The Sylow theorems form a fundamental part of finite group theory and have very important applications in the classification of finite simple groups. For a prime number p, a p-group is a group in which the order of every element is a power of p; for finite groups, this is equivalent to the group's cardinality being a power of p. A Sylow p-subgroup of a group G is a maximal p-subgroup—that is, a p-subgroup of G not contained in any strictly larger p-subgroup.

- In these notes: [[Sylow Theorems]]
- Next to: [[#Ferdinand Georg Frobenius]], [[#Coset]], [[#Conjugacy class]], [[#Character theory]], [[#Lagrange's theorem]], [[#Monstrous moonshine]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Sylow_theorems)

### Simple group
In mathematics, a simple group is a nontrivial group whose only normal subgroups are the trivial group and the group itself. A group that is not simple can be broken into two smaller groups, namely a nontrivial normal subgroup and the corresponding quotient group. This process can be repeated, and for finite groups one eventually arrives at uniquely determined simple groups, by the Jordan–Hölder theorem. The complete classification of finite simple groups, completed in 2004, is a major milestone in the history of mathematics.

- In these notes: [[Simple Group]]
- Next to: [[#Word problem for groups]], [[#Composition series]], [[#Évariste Galois]], [[#Galois theory]], [[#Character theory]], [[#Space group]], [[#Monstrous moonshine]]
- [Article](https://en.wikipedia.org/wiki/Simple_group)

### Classification of finite simple groups
In mathematics, the classification of finite simple groups (popularly called the enormous theorem) is a result of group theory stating that every finite simple group is either cyclic, or alternating, or belongs to a broad infinite class called the groups of Lie type, or else it is one of twenty-six exceptions, called sporadic (the Tits group is sometimes regarded as a sporadic group because it is not strictly a group of Lie type, in which case there would be 27 sporadic groups). The proof consists of tens of thousands of pages in several hundred journal articles written by about 100 authors, published mostly between 1955 and 2004.

- Next to: [[#Arthur Cayley]], [[#Ferdinand Georg Frobenius]], [[#Composition series]], [[#Dynkin diagram]], [[#Évariste Galois]], [[#Representation theory]], [[#Character theory]]
- [Article](https://en.wikipedia.org/wiki/Classification_of_finite_simple_groups)

### Monster group
In the area of abstract algebra known as group theory, the monster group M (also known as the Fischer–Griess monster, the friendly giant, or simply the Monster) is the largest sporadic simple group; it has order The finite simple groups have been completely classified. Every such group belongs to one of 18 countably infinite families or is one of 26 sporadic groups that do not follow such a systematic pattern. The monster group contains 20 sporadic groups (including itself) as subquotients. Robert Griess, who proved the existence of the monster in 1982, has called those 20 groups the happy family, and the remaining six exceptions pariahs. It is difficult to give a good constructive definition of the monster because of its complexity.

- Next to: [[#Wallpaper group]], [[#Dynkin diagram]], [[#Galois theory]], [[#Character theory]], [[#Space group]], [[#Monstrous moonshine]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Monster_group)

### Monstrous moonshine
In mathematics, monstrous moonshine, or moonshine theory, is the unexpected connection between the monster group M and modular functions, in particular the j function. The initial numerical observation was made by John McKay in 1978, and the phrase was coined by John Conway and Simon P. Norton in 1979.

- Next to: [[#Character theory]], [[#Lie algebra]], [[#Lagrange's theorem]], [[#Free group]], [[#Nilpotent group]], [[#Sylow theorems]], [[#Semidirect product]], [[#Quaternion group]]
- [Article](https://en.wikipedia.org/wiki/Monstrous_moonshine)

### Composition series
In abstract algebra, a composition series provides a way to break up an algebraic structure, such as a group or a module, into simple pieces. The need for considering composition series in the context of modules arises from the fact that many naturally occurring modules are not semisimple, hence cannot be decomposed into a direct sum of simple modules. A composition series of a module M is a finite increasing filtration of M by submodules such that the successive quotients are simple and serves as a replacement of the direct sum decomposition of M into its simple constituents. A composition series may not exist, and when it does, it need not be unique.

- In these notes: [[Composition Series]]
- Next to: [[#Galois theory]], [[#Rubik's Cube group]], [[#Solvable group]], [[#Simple group]], [[#Classification of finite simple groups]], [[#Normal subgroup]], [[#Cyclic group]], [[#Group]]
- [Article](https://en.wikipedia.org/wiki/Composition_series)

### Solvable group
In mathematics, more specifically in the field of group theory, a solvable group or soluble group is a group that can be constructed from abelian groups using extensions. Equivalently, a solvable group is a group whose derived series terminates in the trivial subgroup.

- In these notes: [[Solvable Group]]
- Next to: [[#Ferdinand Georg Frobenius]], [[#Composition series]], [[#Évariste Galois]], [[#Galois theory]], [[#Lie algebra]], [[#Space group]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Solvable_group)

### Nilpotent group
In mathematics, specifically group theory, a nilpotent group is a group that has an upper central series that terminates with itself. Equivalently, it has a central series of finite length, or its lower central series terminates with the trivial group. Intuitively, a nilpotent group is a group that is "almost abelian". This idea is motivated by the fact that nilpotent groups are solvable, and for finite nilpotent groups, two elements having relatively prime orders must commute. It is also true that finite nilpotent groups are supersolvable. The concept was introduced in the 1930s by Russian mathematician Sergei Chernikov. Nilpotent groups arise in Galois theory, as well as in the classification of groups.

- In these notes: [[Nilpotent Group]]
- Next to: [[#Ferdinand Georg Frobenius]], [[#Galois theory]], [[#Cayley graph]], [[#Lie algebra]], [[#Lagrange's theorem]], [[#Monstrous moonshine]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Nilpotent_group)

### Semidirect product
In mathematics, specifically in group theory, the concept of a semidirect product is a generalization of a direct product. It is usually denoted with the symbol ⋊. There are two closely related concepts of semidirect product: an inner semidirect product is a particular way in which a group can be made up of two subgroups, one of which is a normal subgroup. an outer semidirect product is a way to construct a new group from two given groups by using the Cartesian product as a set and a particular multiplication operation. As with direct products, there is a natural equivalence between inner and outer semidirect products, and both are commonly referred to simply as semidirect products.

- In these notes: [[Semidirect Product]]
- Next to: [[#Isomorphism theorems]], [[#Presentation of a group]], [[#Representation theory]], [[#Lie algebra]], [[#Space group]], [[#Monstrous moonshine]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Semidirect_product)

### Free group
In mathematics, the free group FS over a given set S consists of all words that can be built from members of S, considering two words to be different unless their equality follows from the group axioms (e.g. st=suu−1t but s≠t−1 for s,t,u∈S). The members of S are called generators of FS, and the number of generators is the rank of the free group. An arbitrary group G is called free if it is isomorphic to FS for some subset S of G, that is, if there is a subset S of G such that every element of G can be written in exactly one way as a product of finitely many elements of S and their inverses (disregarding trivial variations such as st=suu−1t).

- Next to: [[#Word problem for groups]], [[#Presentation of a group]], [[#Conjugacy class]], [[#Cayley graph]], [[#Monstrous moonshine]], [[#Lagrange's theorem]], [[#Rubik's Cube group]]
- [Article](https://en.wikipedia.org/wiki/Free_group)

### Presentation of a group
In mathematics, a presentation is one method of specifying a group. A presentation of a group G comprises a set S of generators—so that every element of the group can be written as a product of powers of some of these generators—and a set R of relations among those generators. We then say G has presentation ⟨S∣R⟩. Informally, G has the above presentation if it is the "freest group" generated by S subject only to the relations R. Formally, the group G is said to have the above presentation if it is isomorphic to the quotient of a free group on S by the normal subgroup generated by the relations R. As a simple example, the cyclic group of order n has the presentation ⟨a∣an=1⟩, where 1 is the group identity.

- Next to: [[#Word problem for groups]], [[#Isomorphism theorems]], [[#Cayley graph]], [[#Free group]], [[#Quaternion group]], [[#Semidirect product]], [[#Quotient group]], [[#Symmetric group]]
- [Article](https://en.wikipedia.org/wiki/Presentation_of_a_group)

### Word problem for groups
In mathematics, especially in the area of abstract algebra known as combinatorial group theory, the word problem for a finitely generated group G is the algorithmic problem of deciding whether two words in the generators represent the same element of G. The word problems for certain groups provide well-known examples of undecidable problems. If A is a finite set of generators for G, then the word problem is the membership problem for the formal language of all words in A and a formal set of inverses that map to the identity under the natural map from the free monoid with involution on A to the group G.

- Next to: [[#Presentation of a group]], [[#Cayley graph]], [[#Free group]], [[#Quotient group]], [[#Simple group]], [[#Cyclic group]], [[#Group theory]]
- [Article](https://en.wikipedia.org/wiki/Word_problem_for_groups)

### Cayley graph
In mathematics, a Cayley graph, also known as a Cayley color graph, Cayley diagram, group diagram, or color group, is a graph that encodes the abstract structure of a group. Its definition is suggested by Cayley's theorem (named after Arthur Cayley), and uses a specified set of generators for the group. It is a central tool in combinatorial and geometric group theory. The structure and symmetry of Cayley graphs make them particularly good candidates for constructing expander graphs.

- Next to: [[#Word problem for groups]], [[#Arthur Cayley]], [[#Cayley's theorem]], [[#Presentation of a group]], [[#Representation theory]], [[#Conjugacy class]], [[#Free group]], [[#Nilpotent group]]
- [Article](https://en.wikipedia.org/wiki/Cayley_graph)

### Cayley's theorem
In the mathematical discipline of group theory, Cayley's theorem, named in honour of Arthur Cayley, states that every group G is isomorphic to a subgroup of a symmetric group. More specifically, G is isomorphic to a subgroup of the symmetric group Sym⁡(G) whose elements are the permutations of the underlying set of G. Explicitly, for each g∈G, the left-multiplication-by-g map ℓg:G→G sending each element x to gx is a permutation of G, and the map G→Sym⁡(G) sending each element g to ℓg is an injective homomorphism, so it defines an isomorphism from G onto a subgroup of Sym⁡(G). The homomorphism G→Sym⁡(G) can also be understood as arising from the left translation action of G on the underlying set G. When G is finite, Sym⁡(G) is finite too.

- Next to: [[#Arthur Cayley]], [[#Coset]], [[#Cayley graph]], [[#Galois theory]], [[#Group action]], [[#Subgroup]], [[#Symmetric group]], [[#Group homomorphism]]
- [Article](https://en.wikipedia.org/wiki/Cayley%27s_theorem)

### Representation theory
Representation theory is a branch of mathematics that studies abstract algebraic structures by representing their elements as linear transformations of vector spaces. In essence, a representation makes an abstract algebraic object more concrete by describing its elements by matrices and their algebraic operations (for example, matrix addition, matrix multiplication). The algebraic objects amenable to such a description include groups, associative algebras and Lie algebras. The most prominent of these (and historically the first) is the representation theory of groups, in which elements of a group are represented by invertible matrices such that the group operation is matrix multiplication.

- Next to: [[#Root system]], [[#Sophus Lie]], [[#Schur's lemma]], [[#Dynkin diagram]], [[#Cayley graph]], [[#Lie algebra]], [[#Character theory]], [[#Semidirect product]]
- [Article](https://en.wikipedia.org/wiki/Representation_theory)

### Character theory
In mathematics, more specifically in group theory, the character of a group representation is a function on the group that associates to each group element the trace of the corresponding matrix. The character carries the essential information about the representation in a more condensed form. Georg Frobenius initially developed representation theory of finite groups entirely based on the characters, and without any explicit matrix realization of representations themselves. This is possible because a complex representation of a finite group is determined (up to isomorphism) by its character.

- Next to: [[#Ferdinand Georg Frobenius]], [[#Schur's lemma]], [[#Coset]], [[#Conjugacy class]], [[#Representation theory]], [[#Lie algebra]], [[#Monstrous moonshine]], [[#Sylow theorems]]
- [Article](https://en.wikipedia.org/wiki/Character_theory)

### Schur's lemma
In mathematics, Schur's lemma is an elementary but useful statement in representation theory of groups and algebras. In the group case it says that if M and N are two finite-dimensional irreducible representations of a group G and φ is a linear map from M to N that commutes with the action of the group, then either φ is invertible, or φ = 0. An important special case occurs when M = N, i.e. φ is a self-map; in particular, for representations over an algebraically closed field (e.g. ℂ), any element of the center of a group must act as a scalar operator (a scalar multiple of the identity) on M. The lemma is named after Issai Schur who used it to prove the Schur orthogonality relations and develop the basics of the representation theory of finite groups.

- Next to: [[#Isomorphism theorems]], [[#Representation theory]], [[#Character theory]], [[#Lie algebra]], [[#Alternating group]], [[#Group action]], [[#Group homomorphism]], [[#Abelian group]]
- [Article](https://en.wikipedia.org/wiki/Schur%27s_lemma)

### Lie algebra
In mathematics, a Lie algebra is a vector space 𝔤 together with an operation called the Lie bracket, an alternating bilinear map 𝔤×𝔤→𝔤, that satisfies the Jacobi identity. In other words, a Lie algebra is an algebra over a field for which the multiplication operation (called the Lie bracket) is alternating and satisfies the Jacobi identity. The Lie bracket of two vectors x and y is denoted [x,y]. A Lie algebra is typically a non-associative algebra. However, every associative algebra gives rise to a Lie algebra, consisting of the same vector space with the commutator Lie bracket, [x,y]=xy−yx.

- In these notes: [[Lie Algebra]]
- Next to: [[#Root system]], [[#Sophus Lie]], [[#Isomorphism theorems]], [[#Schur's lemma]], [[#Dynkin diagram]], [[#Representation theory]], [[#Character theory]], [[#Monstrous moonshine]]
- [Article](https://en.wikipedia.org/wiki/Lie_algebra)

### Root system
In mathematics, a root system is a configuration of vectors in a Euclidean space satisfying certain geometrical properties. The concept is fundamental in the theory of Lie groups and Lie algebras, especially the classification and representation theory of semisimple Lie algebras. Since Lie groups (and some analogues such as algebraic groups) and Lie algebras have become important in many parts of mathematics during the twentieth century, the apparently special nature of root systems belies the number of areas in which they are applied. Further, the classification scheme for root systems, by Dynkin diagrams, occurs in parts of mathematics with no overt connection to Lie theory (such as singularity theory).

- Next to: [[#Sophus Lie]], [[#Dynkin diagram]], [[#Representation theory]], [[#Lie algebra]], [[#Lorentz group]], [[#Special unitary group]], [[#E8]], [[#Group]]
- [Article](https://en.wikipedia.org/wiki/Root_system)

### Dynkin diagram
In the mathematical field of Lie theory, a Dynkin diagram, named for Eugene Dynkin, is a type of graph with some edges doubled or tripled (drawn as a double or triple line). Dynkin diagrams arise in the classification of semisimple Lie algebras over algebraically closed fields, in the classification of Weyl groups and other finite reflection groups, and in other contexts. Various properties of the Dynkin diagram (such as whether it contains multiple edges, or its symmetries) correspond to important features of the associated Lie algebra. The term "Dynkin diagram" can be ambiguous.

- Next to: [[#Root system]], [[#Sophus Lie]], [[#Representation theory]], [[#Lie algebra]], [[#Monster group]], [[#Special unitary group]], [[#Lorentz group]], [[#E8]]
- [Article](https://en.wikipedia.org/wiki/Dynkin_diagram)

### E8
In mathematics, E8 is any of several closely related exceptional simple Lie groups, linear algebraic groups or Lie algebras of dimension 248; the same notation is used for the corresponding root lattice, which has rank 8. The designation E8 comes from the Cartan–Killing classification of the complex simple Lie algebras, which fall into four infinite series labeled An, Bn, Cn, Dn, and five exceptional cases labeled G2, F4, E6, E7, and E8. The E8 algebra is the largest and most complicated of these exceptional cases.

- Next to: [[#Root system]], [[#Sophus Lie]], [[#Dynkin diagram]], [[#Conjugacy class]], [[#Space group]], [[#Rubik's Cube group]], [[#Lorentz group]]
- [Article](https://en.wikipedia.org/wiki/E8_%28mathematics%29)

### Special unitary group
In mathematics, the special unitary group of degree n, denoted SU(n), is the Lie group of n × n unitary matrices with determinant 1. The matrices of the more general unitary group may have complex determinants with absolute value 1, rather than real 1 in the special case. The group operation is matrix multiplication. The special unitary group is a normal subgroup of the unitary group U(n), consisting of all n × n unitary matrices. As a compact classical group, U(n) is the group that preserves the standard inner product on ℂn. It is itself a subgroup of the general linear group, SU⁡(n)⊂U⁡(n)⊂GL⁡(n,ℂ).

- Next to: [[#Root system]], [[#Sophus Lie]], [[#Dynkin diagram]], [[#Representation theory]], [[#Space group]], [[#Rubik's Cube group]], [[#Lorentz group]]
- [Article](https://en.wikipedia.org/wiki/Special_unitary_group)

### Lorentz group
In physics and mathematics, the Lorentz group is the group of all Lorentz transformations of Minkowski spacetime, the classical and quantum setting for all (non-gravitational) physical phenomena. The Lorentz group is named for the Dutch physicist Hendrik Lorentz. For example, the following laws, equations, and theories respect Lorentz symmetry: The kinematical laws of special relativity The local (differential) structure of general relativity Maxwell's field equations in the theory of electromagnetism The Dirac equation in the theory of the electron The Standard Model of particle physics The Lorentz group expresses the fundamental symmetry of space and time of all known fundamental laws of nature.

- Next to: [[#Root system]], [[#Sophus Lie]], [[#Dynkin diagram]], [[#Representation theory]], [[#Space group]], [[#Rubik's Cube group]], [[#Special unitary group]], [[#E8]]
- [Article](https://en.wikipedia.org/wiki/Lorentz_group)

### Space group
In mathematics, physics and chemistry, a space group is the symmetry group of a repeating pattern in space, usually in three dimensions. The elements of a space group (its symmetry operations) are the rigid transformations of the pattern that leave it unchanged. Usually the term is applied to groups that repeat in all three dimensions, but the line groups and the wallpaper groups also apply, or can apply, to three-dimensional arrangements. The space groups that repeat in all three dimensions are classified into 219 distinct types, or 230 types if chiral copies are considered distinct. Space groups are discrete cocompact groups of isometries of an oriented Euclidean space in any number of dimensions.

- Next to: [[#Wallpaper group]], [[#Rubik's Cube group]], [[#Quaternion group]], [[#Semidirect product]], [[#Monster group]], [[#Alternating group]], [[#Quotient group]], [[#Special unitary group]]
- [Article](https://en.wikipedia.org/wiki/Space_group)

### Wallpaper group
A wallpaper group (or plane symmetry group or plane crystallographic group) is a mathematical classification of a two-dimensional repetitive pattern, based on the symmetries in the pattern. Such patterns occur frequently in architecture and decorative art, especially in textiles, tiles, and wallpaper. The simplest wallpaper group, Group p1, applies when there is no symmetry beyond simple translation of a pattern in two dimensions. The following patterns have more forms of symmetry, including some rotational and reflectional symmetries: Examples A and B have the same wallpaper group; it is called p4m in the IUCr notation and *442 in the orbifold notation. Example C has a different wallpaper group, called p4g or 4*2.

- Next to: [[#Space group]], [[#Monster group]], [[#Group action]], [[#Subgroup]], [[#Dihedral group]], [[#Cyclic group]], [[#Abelian group]], [[#Group]]
- [Article](https://en.wikipedia.org/wiki/Wallpaper_group)

### Rubik's Cube group
The Rubik's Cube group (G,⋅) represents the mathematical structure of the Rubik's Cube mechanical puzzle. Each element of the set G corresponds to a cube move, which is the effect of any sequence of rotations of the cube's faces. With this representation, not only can any cube move be represented, but any position of the cube as well, by detailing the cube moves required to rotate the solved cube into that position. Indeed, with the solved position as a starting point, there is a one-to-one correspondence between each of the legal positions of the Rubik's Cube and the elements of G. The group operation ⋅ is the composition of cube moves, corresponding to the result of performing one cube move after another.

- Next to: [[#Composition series]], [[#Coset]], [[#Conjugacy class]], [[#Space group]], [[#Lagrange's theorem]], [[#Sylow theorems]], [[#Free group]], [[#Nilpotent group]]
- [Article](https://en.wikipedia.org/wiki/Rubik%27s_Cube_group)

### Galois theory
In mathematics, Galois theory, originally introduced by Évariste Galois, provides a connection between field theory and group theory. This connection, the fundamental theorem of Galois theory, allows reducing certain problems in field theory to group theory, which makes them simpler and easier to understand. Galois introduced the subject for studying roots of polynomials. This allowed him to characterize the polynomial equations that are solvable by radicals in terms of properties of the permutation group of their roots—an equation is by definition solvable by radicals if its roots may be expressed by a formula involving only integers, nth roots, and the four basic arithmetic operations.

- Next to: [[#Niels Henrik Abel]], [[#Arthur Cayley]], [[#Composition series]], [[#Cayley's theorem]], [[#Évariste Galois]], [[#Nilpotent group]], [[#Monster group]], [[#Alternating group]]
- [Article](https://en.wikipedia.org/wiki/Galois_theory)

## People

### Évariste Galois
Évariste Galois (French: [evaʁist ɡalwa]; 25 October 1811 – 31 May 1832) was a French mathematician and political activist. While still in his teens, he was able to determine a necessary and sufficient condition for a polynomial to be solvable by radicals, thereby solving a problem that had been open for 350 years. His work laid the foundations for Galois theory and group theory, two major branches of abstract algebra. Galois was a staunch Republican and was heavily involved in the political turmoil that surrounded the French Revolution of 1830. As a result of his political activism, he was arrested repeatedly, serving one jail sentence of several months.

- Next to: [[#Niels Henrik Abel]], [[#Arthur Cayley]], [[#Coset]], [[#Galois theory]], [[#Alternating group]], [[#Simple group]], [[#Solvable group]], [[#Classification of finite simple groups]]
- [Article](https://en.wikipedia.org/wiki/%C3%89variste_Galois)

### Niels Henrik Abel
Niels Henrik Abel ( AH-bəl, Norwegian: [ˌnɪls ˈhɛ̀nːɾɪk ˈɑ̀ːbl̩]; 5 August 1802 – 6 April 1829) was a Norwegian mathematician who made pioneering contributions in a variety of fields. His most famous single result is the first complete proof demonstrating the impossibility of solving the general quintic equation in radicals. This question was one of the outstanding open problems of his day, and had been unresolved for over 250 years. He was also an innovator in the field of elliptic functions and the discoverer of Abelian functions. He made his discoveries while living in poverty and died at the age of 26 from tuberculosis. Most of his work was done in six or seven years of his working life.

- Next to: [[#Sophus Lie]], [[#Évariste Galois]], [[#Galois theory]], [[#Abelian group]], [[#Group theory]]
- [Article](https://en.wikipedia.org/wiki/Niels_Henrik_Abel)

### Arthur Cayley
Arthur Cayley (16 August 1821 – 26 January 1895) was an English mathematician who worked mostly on algebra. He helped found the modern British school of pure mathematics, and was a professor at Trinity College, Cambridge for 35 years. He postulated what is now known as the Cayley–Hamilton theorem—that every square matrix is a root of its own characteristic polynomial, and verified it for matrices of order 2 and 3. He was the first to define the concept of an abstract group, a set with a binary operation satisfying certain laws, as opposed to Évariste Galois' concept of permutation groups. In group theory, Cayley tables, Cayley graphs, and Cayley's theorem are named in his honour, as well as Cayley's formula in combinatorics.

- Next to: [[#Cayley's theorem]], [[#Évariste Galois]], [[#Galois theory]], [[#Cayley graph]], [[#Classification of finite simple groups]], [[#Group theory]], [[#Group]]
- [Article](https://en.wikipedia.org/wiki/Arthur_Cayley)

### Sophus Lie
Marius Sophus Lie ( LEE; Norwegian: [liː]; 17 December 1842 – 18 February 1899) was a Norwegian mathematician. He largely created the theory of continuous symmetry and applied it to the study of geometry and differential equations. He also made substantial contributions to the development of algebra.

- Next to: [[#Niels Henrik Abel]], [[#Root system]], [[#Dynkin diagram]], [[#Representation theory]], [[#Lie algebra]], [[#Lorentz group]], [[#Special unitary group]], [[#E8]]
- [Article](https://en.wikipedia.org/wiki/Sophus_Lie)

### Ferdinand Georg Frobenius
Ferdinand Georg Frobenius (26 October 1849 – 3 August 1917) was a German mathematician, best known for his contributions to the theory of elliptic functions, differential equations, number theory, and to group theory. He is known for the famous determinantal identities, known as Frobenius–Stickelberger formulae, governing elliptic functions, and for developing the theory of biquadratic forms. He was also the first to introduce the notion of rational approximations of functions (nowadays known as Padé approximants), and gave the first full proof for the Cayley–Hamilton theorem. He also lent his name to certain differential-geometric objects in modern mathematical physics, known as Frobenius manifolds.

- Next to: [[#Character theory]], [[#Sylow theorems]], [[#Nilpotent group]], [[#Solvable group]], [[#Classification of finite simple groups]], [[#Group theory]], [[#Group]]
- [Article](https://en.wikipedia.org/wiki/Ferdinand_Georg_Frobenius)

<!-- vanta: above this line is rewritten, below it is yours -->
