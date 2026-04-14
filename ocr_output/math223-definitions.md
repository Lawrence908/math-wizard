# math223-definitions

Source: `subjects/university/discrete/lectures/math223-definitions.pdf`


## Embedded (machine-readable) text

```

math223-deﬁnitions.md                                                                                   2025-11-28




 MATH 223 – Core De nitions (Sections 8, 9, 13, 14)

 Section 8 — Lists
 List

 A list is an ordered sequence of objects.

 Notation for lists

 Lists are written using parentheses, with elements separated by commas.

 Length of a list

 The number of elements in the list.

 Empty list

 The unique list with no elements, denoted (), has length 0.

 Equality of lists

 Two lists are equal i

     1. They have the same length, and

     2. Their corresponding elements are equal.

 Multiplication Principle (Theorem 8.2)

 If there are n choices for position 1 and m for position 2, the number of 2-lists is:
 n · m.

 Generalized Multiplication Principle

 If a list has length t, and position i has nᵢ choices (independent of other positions), total lists:
 n₁ n₂ … nₜ.

 Lists from n objects

        With repetition allowed: n^k

        Without repetition: n (n−1) … (n−k+1) (falling factorial)

 Theorem 8.6

 Number of lists of length k chosen from n objects:


                                                           /
math223-deﬁnitions.md                                                                             2025-11-28


        With repetition: n^k

        Without repetition: n (n−1) … (n−k+1)



 Section 9 — Factorial
 Factorial

 For an integer n ≥ 1:
 n! = n (n−1) (n−2) … 1

 Special cases

        1! = 1

        0! = 1

 Product notation

 n! = ∏_{k=1}^n k

        ∏ means product.

        k is a dummy variable ranging from 1 to n.



 Section 13 — Combinatorial Proof
 Combinatorial proof

 A combinatorial proof shows an identity is true by nding a single counting question for which both sides
 of the equation count the same set of objects.

 Key principles

        Both sides must answer the same counting question.

        The objects counted on both sides must be identical.

        A summation usually signals case analysis.

        A product usually signals lists.

        Small examples give intuition (not a proof).

 Power set (De nition from notes)

 For a set A, the power set 𝓟(A) is the set of all subsets of A.
 If |A| = n, then |𝓟(A)| = 2ⁿ.


                                                       /
math223-deﬁnitions.md                                                       2025-11-28



 Section 14 — Relations
 Relation (De nition 14.1)

 A relation is a set of ordered pairs.

 If (x, y) ∈ R:
 x is related to y under R, written x R y.

 If (x, y) ∉ R:
 x is not related to y under R.

 Cartesian Product

 For sets A and B:
 A × B is the set of all ordered pairs (a, b) with a ∈ A and b ∈ B.

 Relation on / between sets (De nition 14.2)

        R is a relation on A if R ⊆ A × A.

        R is a relation between A and B if R ⊆ A × B.

 Inverse Relation (De nition 14.4)

 For relation R:
 R⁻¹ = { (y, x) : (x, y) ∈ R }

 Properties of Relations (De nition 14.7)

 Let R be a relation on A.

        Re exive: For all x ∈ A, (x, x) ∈ R.

        Irre exive: For all x ∈ A, (x, x) ∉ R.

        Symmetric: For all x, y ∈ A, if xRy then yRx.

        Antisymmetric: For all x, y ∈ A, if xRy and yRx, then x = y.

        Transitive: For all x, y, z ∈ A, if xRy and yRz, then xRz.



 Section 15 — Equivalence Relations
 Equivalence Relation (De nition 15.1)

 A relation R on a set A is an equivalence relation if and only if it is:

        Re exive: for all a ∈ A, (a, a) ∈ R


                                                            /
math223-deﬁnitions.md                                                                                  2025-11-28


        Symmetric: for all a, b ∈ A, if aRb then bRa

        Transitive: for all a, b, c ∈ A, if aRb and bRc then aRc

 Congruence Modulo n (De nition 15.3)

 For a positive integer n, integers x and y are congruent modulo n if
 x ≡ y (mod n)
 meaning
 n divides (x − y).

 Equivalence Class (De nition 15.6)

 If R is an equivalence relation on A and a ∈ A, the equivalence class of a, denoted [a], is
 { x ∈ A : x R a }.

 Basic Properties of Equivalence Classes

        a ∈ [a]

        aRb ⇔ [a] = [b]

        If x, y ∈ [a], then xRy

        If [a] ∩ [b] ≠ ∅, then [a] = [b]

 Corollary 15.13

 The equivalence classes of an equivalence relation form nonempty, pairwise disjoint sets whose union is A.



 Section 16 — Partitions
 Partition (De nition 16.1)

 A partition of a set A is a set of non-empty, pairwise disjoint subsets whose union is A.

 Terminology

        The subsets in a partition are called parts (also called blocks).

        Parts are non-empty.

        Parts are pairwise disjoint.

        The union of all parts is A.

 Equivalence Relations & Partitions

        Corollary 15.13 (restated): Equivalence classes of an equivalence relation form a partition of A.



                                                          /
math223-deﬁnitions.md                                                                                     2025-11-28


         Proposition 16.3: Given a partition P of A, the relation “is-in-the-same-part-as” is an equivalence
         relation.

         Proposition 16.4: The equivalence classes of this relation are exactly the parts of P.

 Theorem 16.6 — Counting Equivalence Classes

 If R is an equivalence relation on a nite set A and all classes have the same size m, then the number of
 classes is
 |A| / m.

 Counting Anagrams (General Formula)

 If a word has n letters, with counts r₁, r₂, …, rₘ for each repeated letter type, then the number of anagrams is
 n! / (r₁! r₂! … rₘ !).



 Section 17 — Binomial Coe                                       cients
 Binomial Coe             cient (De nition 17.1)

 $\binom{n}{k}$ is the number of k-element subsets of an n-element set.

 Important Values

         $\binom{n}{0} = 1$

         $\binom{n}{1} = n$

         $\binom{n}{k} = 0$ if k < 0 or k > n

         $\binom{n}{k} = \binom{n}{n-k}$

 Pascal's Identity (Proposition 17.10)

 $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$

 Closed Formula (Proposition 17.12)

 $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$

 Binomial Theorem (Theorem 17.8)

 $$(x + y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k$$

 Lattice Path Counting (from notes)

 A lattice path from bottom-left to top-right with only Up and Right steps corresponds to counting sequences
 of U and R, producing
 $\binom{n}{k}$
 where n = total steps and k = number of one type of step.

                                                         /
math223-deﬁnitions.md                                                                      2025-11-28




 Section 18 — Counting Multisets
 Multiset

 A multiset is an unordered collection of elements where repetition is allowed.

 Multiplicity

 The multiplicity of an element in a multiset is how many times it appears.

 Equality of Multisets

 Two multisets are equal if and only if they contain

        the same elements,

        with the same multiplicities.

 Cardinality of a Multiset

 The cardinality of a multiset is the sum of multiplicities of its elements.

 Multiset Counting Function (De nition 18.1)

 $\left(\binom{n}{k}\right)$
 denotes the number of multisets of cardinality k drawn from an n-element set.

 Key Recurrence (Proposition 18.6)

 $\left(\binom{n}{k}\right) = \left(\binom{n-1}{k}\right) + \left(\binom{n}{k-1}\right)$

 Closed Formula (Theorem 18.8)

 $\left(\binom{n}{k}\right) = \binom{n + k - 1}{k}$

 (From the “stars and bars” method shown in your notes.)



 Section 19 — Inclusion–Exclusion
 Two-Set Inclusion–Exclusion Formula

 For nite sets A and B in a universal set U:
 $$|A \cup B| = |A| + |B| - |A \cap B|$$

 Complement Formula

 Assuming U is nite:
 $$| \overline{A \cup B} | = |U| - |A \cup B| = |U| - |A| - |B| + |A \cap B|$$

                                                             /
math223-deﬁnitions.md                                                                                    2025-11-28


 Notation for Multiple Sets

 Let $A_1, A_2, \ldots, A_n$ be subsets of U.

        Intersections written as products:
        $A_1 \cap A_2$ is written as $A_1 A_2$.

        Sₖ notation (sum of all k-tuple intersections):

                 $S_1 = |A_1| + |A_2| + \dots + |A_n|$

                 $S_2 = |A_1A_2| + |A_1A_3| + \dots + |A_{n-1}A_n|$

                 …

                 $S_n = |A_1A_2A_3 \dots A_n|$.

 General Inclusion–Exclusion Formula (Theorem 19.1)

 $$|A_1 \cup A_2 \cup \dots \cup A_n| = S_1 - S_2 + S_3 - \dots + (-1)^{k-1} S_k + \dots + (-1)^{n-1} S_n$$

 Proof Technique (as stated in notes)

        Classify objects as good or bad.

        Count good objects directly if possible; otherwise count bad objects and subtract.

        Apply Inclusion–Exclusion to avoid double-counting.

 Derangements (de nition from notes)

 A derangement of ${1,2,\dots,n}$ is a list of length n (without repetition) in which
 $$\text{element } i \text{ is not in position } i \quad\text{for all } i$$



 Section 25 — The Pigeonhole Principle
 Pigeonhole Principle

 Let A and B be nite sets and $f : A \to B$.
 If
 $$|A| > |B|$$
 then at least two elements of A are mapped to the same element of B.

 Pigeon/Pigeonhole Interpretation (from notes)

 If $p$ pigeons occupy $c$ pigeonholes:

        If $p \le c$: each pigeon could have its own hole.

        If $p > c$: at least one hole contains two or more pigeons.


                                                           /
math223-deﬁnitions.md                                                                    2025-11-28


 (Your notes emphasize this as the intuitive picture behind the formal statement.)



 Section 47 — Fundamentals of Graph Theory
 Graph (De nition 47.1)

 A graph is a pair $G = (V, E)$ where:

        $V$ is a non-empty nite set of vertices,

        $E$ is a set of unordered pairs of distinct elements of $V$ called edges.

 Adjacency

 For $u, v \in V$:

        $u$ is adjacent to $v$ if ${u,v} \in E$.

        Write $u \sim v$ to mean $u$ is adjacent to $v$.

 Incident

 If $v$ is an endpoint of an edge $e$, then v is incident with e.

 Neighborhood

 $N(v)$ is the set of all vertices adjacent to $v$.

 Degree

 The degree of $v$, written $d(v)$, is the number of edges with which $v$ is incident.

 Handshaking Lemma (Theorem 47.5)

 $$\sum_{v \in V} d(v) = 2|E|$$

 Other vocabulary from notes

        Maximum degree: $\Delta(G)$.

        Minimum degree: $\delta(G)$.

        Order: $|V(G)|$.

        Size: $|E(G)|$.

        Regular graph: All vertices have the same degree.

        Complete graph: Every pair of distinct vertices is adjacent.




                                                        /
math223-deﬁnitions.md                                                                         2025-11-28



 Section 48 — Subgraphs
 Subgraph

 G is a subgraph of H if
 $$V(G) \subseteq V(H), \quad E(G) \subseteq E(H)$$

 Spanning Subgraph

 A subgraph G of H is spanning if $V(G) = V(H)$.
 (Only edge deletions are allowed.)

 Vertex Deletion

 For $v \in V(H)$:
 $$V(H - v) = V(H) \setminus {v}, \quad E(H - v) = {e \in E(H) : v \notin e}$$

 Induced Subgraph

 For $A \subseteq V(H)$, the induced subgraph $H[A]$ is:
 $$V(H[A]) = A,\quad E(H[A]) = {xy \in E(H) : x,y \in A}$$



 Properties of Graphs
 Clique

 A subset $S \subseteq V(G)$ is a clique if every two distinct vertices in S are adjacent.

 Clique Number

 $\omega(G)$ = size of the largest clique of G.

 Independent Set

 A subset $S \subseteq V(G)$ is independent if no two vertices in S are adjacent.

 Independence Number

 $\alpha(G)$ = size of the largest independent set.

 Complement of a Graph

 The complement $\overline{G}$ has:
 $$V(\overline{G}) = V(G), \quad E(\overline{G}) = {{x,y} : x \neq y,\ {x,y} \notin E(G)}$$

 Proposition 48.12

 A subset is a clique in G i   it is an independent set in $\overline{G}$.
 Also:
 $$\omega(G) = \alpha(\overline{G}), \quad \alpha(G) = \omega(\overline{G})$$
                                                             /
math223-deﬁnitions.md                                                                                    2025-11-28




 Section 49 — Connection
 Walk (De nition 49.1)

 A walk in G is a sequence of vertices $(v_0, v_1, \dots, v_\ell)$ where each $v_i$ is adjacent to $v_{i+1}$.
 The length is $\ell$, the number of edges traversed.

 Concatenation of Walks (De nition 49.2)

 If walk $W_1$ ends where walk $W_2$ begins, their concatenation $W_1 + W_2$ is another walk formed by
 joining the sequences.

 Path (De nition 49.3)

 A path is a walk in which no vertex is repeated.
 A $(u, v)$-path starts at u and ends at v.

 Path Graph (De nition 49.5)

 A path graph on n vertices is $P_n$, having vertex set ${v_1,\dots,v_n}$ and edges ${v_i v_{i+1}}$.

 Connected-to Relation (De nition 49.6)

 Vertices u and v are connected if there is a $(u, v)$-path.

 Lemma 49.7

 If there is an $(x, y)$-walk in G, then there is an $(x, y)$-path in G.

 Theorem 49.8

 The "is-connected-to" relation is an equivalence relation on $V(G)$.

 Component (De nition 49.9)

 A component of G is the subgraph induced on an equivalence class of the connected-to relation.

 Connected Graph (De nition 49.10)

 A graph is connected if every pair of vertices is connected by a path.

 Cut Vertex / Cut Edge (De nition 49.11)

        A cut vertex v: removing v increases the number of components.

        A cut edge e: removing e increases the number of components.

 Theorem 49.12

 If G is connected and e is a cut edge, then $G - e$ has exactly two components.

                                                            /
math223-deﬁnitions.md                                                                                  2025-11-28




 Section 50 — Trees
 Cycle (De nition 50.1)

 A cycle is a walk of length at least 3 in which the rst and last vertex are the same and no other vertex is
 repeated.

 Acyclic Graph / Forest (De nition 50.2)

 A graph with no cycles is acyclic or a forest.

 Tree (De nition 50.3)

 A tree is a connected, acyclic graph.

 Theorem 50.4

 A graph is a tree i   there is a unique path between every pair of vertices.

 Leaf (De nition 50.6)

 A leaf is a vertex of degree 1 (also called an end-vertex).

 Theorem 50.7

 Every tree with at least two vertices has a leaf.

 Proposition 50.8

 Removing a leaf from a tree leaves a tree.

 Theorem 50.9

 A tree with $n \ge 1$ vertices has n − 1 edges.

 Spanning Tree (De nition 50.10)

 A spanning tree of G is a spanning subgraph of G that is a tree.

 Theorem 50.11

 A graph has a spanning tree i     it is connected.

 Theorem 50.12

 For a connected graph on n vertices:
 G is a tree i   it has exactly n − 1 edges.




                                                         /

```


## OCR (tesseract mode) -- 11 page(s)


### Page 1

math223-definitions.md 2025-11-28
MATH 223 - Core Definitions (Sections 8, 9, 13, 14)
Section 8 — Lists
List
A list is an ordered sequence of objects.

Notation For lists
Lists are written using parentheses, with elements separated by commas.
Length of a list
The number of elements in the list.
Empty list
The unique list with no elements, denoted ( ), has length 0.
Equality of lists
Two lists are equal iff

1. They have the same length, and

2. Their corresponding elements are equal.
Multiplication Principle (Theorem 8.2)
IF there are n choices for position 1 and m For position 2, the number of 2-lists is:
nem
Generalized Multiplication Principle
If a list has length t, and position / has ni choices (independent of other positions), total lists:
Na Mow Me
Lists From n objects

e With repetition allowed: nk

e Without repetition:n (n-1) .. (n-k+1) (falling Factorial)
Theorem 8.6
Number of lists of length k chosen from n objects:

/



### Page 2

math223-definitions.md 2025-11-28
e With repetition: nk
e Without repetition:n (n-1) .. (n-k+1)
Section 9 — Factorial
Factorial
For an integer n2 1:
n! =n (n-1) (n-2) .2
Special cases
edi sit
e OF =1
Product notation
n! = []_{k=1}4n k
* [| means product.
e kisa dummy variable ranging from 1 ton.
Section 13 — Combinatorial Proof
Combinatorial proof
A combinatorial proof shows an identity is true by Finding a single counting question For which both sides
of the equation count the same set of objects.
Key principles
¢ Both sides must answer the same counting question.
¢ The objects counted on both sides must be identical.
e« Asummation usually signals case analysis.
¢ Aproduct usually signals lists.
¢ Small examples give intuition (not a proof).
Power set (Definition From notes)
For aset A, the power set ? (A) is the set of all subsets of A.
If |A| =n, then |P(A)| = 2°.
/



### Page 3

math223-definitions.md 2025-11-28
Section 14 — Relations
Relation (Definition 14.1)
A relation is a set of ordered pairs.
IF(x, y) © R:
xis related to y under R, writtenx Ry.
F(x, y) €R:
xis not related to y under R.
Cartesian Product
For sets A and B:
A» Bis the set of all ordered pairs (a, b) witha €©A andb €B.
Relation on / between sets (Definition 14.2)
¢ RisarelationonAifREAxA.
¢ Ris arelation between A and B if RGA B.
Inverse Relation (Definition 14.4)
For relation R:
R*+={ (y, xX) + OG y) © R }
Properties of Relations (Definition 14.7)
Let R be arelation on A.
e Reflexive: For allx GA, (x, x) ER.
¢ Irreflexive: For allx EA, (x, x) ER.
¢ Symmetric: For all x, y € A, if xRy then yRx.
e Antisymmetric: For all x, y € A, if xRy and yRx, then x = y.
¢ Transitive: For all x, y,z € A, if xRy and yRz, then xRz.
Section 15 — Equivalence Relations
Equivalence Relation (Definition 15.1)
A relation R on a set A is an equivalence relation if and only if it is:
¢ Reflexive: for alla GA, (a,a) ER
/



### Page 4

math223-definitions.md 2025-11-28
¢ Symmetric: for all a,b € A, if aRb then bRa
¢ Transitive: For all a,b, c EA, if aRb and bRc then aRc
Congruence Modulo n (Definition 15.3)
For a positive integer n, integers x and y are congruent modulo n if
x =y (mod n)
meaning
n divides (x — y).
Equivalence Class (Definition 15.6)
IF R is an equivalence relation on A and a € A, the equivalence class of a, denoted [a], is
{x €A:xRa}.
Basic Properties of Equivalence Classes
« a€[a]
¢ aRb = [a] = [b]
¢ IFx,y & [a], then xRy
« IF [a] n [b] # ©, then [a] = [b]
Corollary 15.13
The equivalence classes of an equivalence relation Form nonempty, pairwise disjoint sets whose union is A.
Section 16 — Partitions
Partition (Definition 16.1)
A partition of a set A is a set of non-empty, pairwise disjoint subsets whose union is A.
Terminology
e The subsets ina partition are called parts (also called blocks).
e Parts are non-empty.
¢ Parts are pairwise disjoint.
e The union of all parts is A.
Equivalence Relations & Partitions
¢ Corollary 15.13 (restated): Equivalence classes of an equivalence relation Form a partition of A.
/



### Page 5

math223-definitions.md 2025-11-28
¢ Proposition 16.3: Given a partition P of A, the relation “is-in-the-same-part-as” is an equivalence
relation.
¢ Proposition 16.4: The equivalence classes of this relation are exactly the parts of P.
Theorem 16.6 — Counting Equivalence Classes
IF R is an equivalence relation on a finite set A and all classes have the same size m, then the number of
classes is
|A|/m.
Counting Anagrams (General Formula)
IF a word has n letters, with counts fy, fo, ..., fm For each repeated letter type, then the number of anagrams is
n!/ (rl fe! ... fm!).
Section 17 — Binomial Coefficients
Binomial Coefficient (Definition 17.1)
$\binom{n}{k}$ is the number of k-element subsets of an n-element set.
Important Values
e $\binom{n}{0} = 1$
e $\binom{n}{1} =n$
¢ $\binom{n}{k} = 0$ iFk<Oork>n
¢ $\binom{n}{k} = \binom{n}{n-k}$
Pascal's Identity (Proposition 17.10)
$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$
Closed Formula (Proposition 17.12)
$\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$
Binomial Theorem (Theorem 17.8)
$$(x + y)4n = \sum_{k=0}4n \binom{n}{k} x*{n-k} y*k$$
Lattice Path Counting (from notes)
A lattice path From bottom-left to top-right with only Up and Right steps corresponds to counting sequences
of Uand R, producing
$\binom{n}{k}$
where n = total steps and k = number of one type of step.
/



### Page 6

math223-definitions.md 2025-11-28

Section 18 — Counting Multisets
Multiset
A multiset is an unordered collection of elements where repetition is allowed.
Multiplicity
The multiplicity of an element in a multiset is how many times it appears.
Equality of Multisets
Two multisets are equal if and only if they contain

« the same elements,

¢ with the same multiplicities.
Cardinality of a Multiset
The cardinality of a multiset is the sum of multiplicities of its elements.
Multiset Counting Function (Definition 18.1)
S\leFt(\binom{n}{k}\right)$
denotes the number of multisets of cardinality k drawn From an n-element set.
Key Recurrence (Proposition 18.6)
S\leFt(\binom{n}{k}\right) = \leFt(\binom{n-1}{k}\right) + \leFt(\binom{n}{k-1}\right)$
Closed Formula (Theorem 18.8)
S\leFt(\binom{n}{k}\right) = \binom{n + k - 1}{k}$
(From the “stars and bars” method shown in your notes.)
Section 19 — Inclusion—Exclusion
Two-Set Inclusion-Exclusion Formula
For finite sets A and B in a universal set U:
$$|A\cup B] = [A] + |B] - A \cap BI$$
Complement Formula
Assuming U is Finite:
$$| \overline{A \cup B} | = |U|- |A \cup B] = |U] - [A] - |B] + |A \cap B/S$

/



### Page 7

math223-definitions.md 2025-11-28
Notation For Multiple Sets
Let $A_1, A_2, \ldots, A_n$ be subsets of U.
e Intersections written as products:
$A_1\cap A_2$ is written as $A_1A_2S.
¢ S,notation (sum of all k-tuple intersections):
o $$ 1=|A_1|+|A_2|+\dots + |A_n|$
o $$ 2=|A 1A 2|+|A_1A_3| +\dots + |A_{n-1}A_n|$
oO ..
© $8 n=|A_1A_2A 3\dotsA nfs.
General Inclusion—Exclusion Formula (Theorem 19.1)
SS|A_1 \cup A_2 \cup \dots \cup A_n| = S_1-S_2+S 3-\dots + (-1)*{k-1} S_k + \dots + (-1){n-1} S_n$$
Proof Technique (as stated in notes)
¢ Classify objects as good or bad.
¢ Count good objects directly if possible; otherwise count bad objects and subtract.
e Apply Inclusion—Exclusion to avoid double-counting.
Derangements (definition From notes)
A derangement of ${1,2,\dots,n}§ is a list of length n (without repetition) in which
$$\text{element } i \text{ is not in position } i \quad\text{For all} i$$
Section 25 — The Pigeonhole Principle
Pigeonhole Principle
Let A and B be finite sets and $F: A\to BS.
IF
SSIAl > IBI$$
then at least two elements of A are mapped to the same element of B.
Pigeon/Pigeonhole Interpretation (from notes)
IF $p$ pigeons occupy $c$ pigeonholes:
e IF $p \le cS: each pigeon could have its own hole.
e IF $p>c$: at least one hole contains two or more pigeons.
/



### Page 8

math223-definitions.md 2025-11-28
(Your notes emphasize this as the intuitive picture behind the Formal statement.)
Section 47 — Fundamentals of Graph Theory
Graph (Definition 47.1)

A graph is a pair $G = (V, E)$ where:

¢ $VS is anon-empty finite set of vertices,

¢ SES is aset of unordered pairs of distinct elements of $V$ called edges.
Adjacency
For $u, v \in VS:

¢ $uS is adjacent to $vS if ${u,v}\in ES.

e Write Su \sim v$ to mean $u$ is adjacent to $v$.
Incident
IF Sv$ is an endpoint of an edge $e$, then vis incident with e.
Neighborhood
SN(v)S is the set of all vertices adjacent to $vS.
Degree
The degree of $v5, written $d(v)§, is the number of edges with which $v$ is incident.
Handshaking Lemma (Theorem 47.5)
$$\sum_{v \in V} d(v) = 2|E|$$
Other vocabulary From notes

¢ Maximum degree: $\Delta(G)$.

¢ Minimum degree: $\delta(G)s.

¢ Order: §|V(G)|S.

° Size: $|E(G)|S.

¢ Regular graph: All vertices have the same degree.

¢ Complete graph: Every pair of distinct vertices is adjacent.

/



### Page 9

math223-definitions.md 2025-11-28
Section 48 — Subgraphs
Subgraph
Gis a subgraph of H if
$$V(G) \subseteg V(H), \quad E(G) \subseteq E(H)$$
Spanning Subgraph
A subgraph G of H is spanning if $V(G) = V(H)$.
(Only edge deletions are allowed.)
Vertex Deletion
For $v \in V(H)S:
SSV(H - v) = V(H) \setminus {v}, \quad E(H - v) = {e \in E(H) : v \notin e}$$
Induced Subgraph
For $A \subseteq V(H)S, the induced subgraph SH[A]$ is:
SSV(HIA]) = A,\quad E(HIA)) = {xy \in E(H) : xy \in A}SS
Properties of Graphs
Clique
A subset $S \subseteq V(G)$ is a clique if every two distinct vertices in S are adjacent.
Clique Number
$\omega(G)$ = size of the largest clique of G.
Independent Set
A subset $S \subseteq V(G)$ is independent if no two vertices in S are adjacent.
Independence Number
$\alpha(G)$ = size of the largest independent set.
Complement of a Graph
The complement $\overline{G}$§ has:
$$V(\overline{G}) = V(G), \quad E(\overline{G}) = {{x,y} : x \neq y,\ {x,y} \notin E(G)}$$
Proposition 48.12
A subset is a clique in G iff it is an independent set in $\overline{G}$.
Also:
$$\omega(G) = \alpha(\overline{G}), \quad \alpha(G) = \omega(\overline{G})$$
/



### Page 10

math223-definitions.md 2025-11-28
Section 49 — Connection
Walk (Definition 49.1)
A walk in G is a sequence of vertices $(v_0, v_1, \dots, v_\ell)S where each $v_i$ is adjacent to $v_{i+1}$.
The length is $\ell$, the number of edges traversed.
Concatenation of Walks (Definition 49.2)
IF walk SW_15 ends where walk $W_2S5 begins, their concatenation $W_1 + W_2S is another walk formed by
joining the sequences.
Path (Definition 49.3)
A path is a walk in which no vertex is repeated.
A $(u, v)$-path starts at u and ends at v.
Path Graph (Definition 49.5)
A path graph on n vertices is $P_n$, having vertex set ${v_1,\dots,v_n}$ and edges ${v_iv_{i+1}}$.
Connected-to Relation (Definition 49.6)
Vertices u and v are connected if there is a $(u, v)$-path.
Lemma 49.7
If there is an $(x, y)$-walk in G, then there is an $(x, y)$-path in G.
Theorem 49.8
The "is-connected-to" relation is an equivalence relation on $V(G)S.
Component (Definition 49.9)
A component of Gis the subgraph induced on an equivalence class of the connected-to relation.
Connected Graph (Definition 49.10)
A graph is connected if every pair of vertices is connected by a path.
Cut Vertex / Cut Edge (Definition 49.11)
e Acut vertex v: removing v increases the number of components.
e Acut edge e: removing e increases the number of components.
Theorem 49.12
IF Gis connected and e is a cut edge, then $G - e$ has exactly two components.
/



### Page 11

math223-definitions.md 2025-11-28
Section 50 — Trees
Cycle (Definition 50.1)
A cycle is a walk of length at least 3 in which the first and last vertex are the same and no other vertex is
repeated.
Acyclic Graph / Forest (Definition 50.2)
A graph with no cycles is acyclic or a forest.
Tree (Definition 50.3)
A tree is a connected, acyclic graph.
Theorem 50.4
A graph is a tree iff there is a unique path between every pair of vertices.
Leaf (Definition 50.6)
A leaf is a vertex of degree 1 (also called an end-vertex).
Theorem 50.7
Every tree with at least two vertices has a leaf.
Proposition 50.8
Removing a leaf from a tree leaves a tree.
Theorem 50.9
A tree with $n \ge 1$ vertices has n - 1 edges.
Spanning Tree (Definition 50.10)
A spanning tree of Gis a spanning subgraph of G that is a tree.
Theorem 50.11
A graph has a spanning tree iff it is connected.
Theorem 50.12
For a connected graph on n vertices:
Gis a tree iff it has exactly n- 1 edges.
/

