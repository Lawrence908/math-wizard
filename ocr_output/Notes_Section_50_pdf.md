# Notes_Section 50_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 50_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


50     Trees
Definition 50.1: A                 is a walk of length at least three in which the first and last vertex
are the same but no other vertices are repeated.




Definition 50.2: Let G be a graph. If G contains no cycles, then we call G                   . Alterna-
tively, we call G a           .

Definition 50.3: A                  is a connected, acyclic graph.


Let’s think about trees of small order.
Properties of trees

Theorem 50.4: Let T be a tree, For any two vertices a and b in V (T ), there is a unique (a, b)-path.
Conversely,if G is a graph with the property that for any two vertices u, v, there is exactly one
(u, v)-path, then G must be a tree.

(Homework) Theorem 50.5: Let G be a connected graph. Then G is a tree if and only if every edge
of G is a cut edge.

Leaves

Definition 50.6: A                of a graph is a vertex of degree 1. They are also called
or            .

Theorem 50.7: Every tree with at least two vertices has a leaf.

(Homework) Proposition 50.8: Let T be a tree and let v be a leaf of T . Then T − v is a tree.

PROOF TEMPLATE: Proving theorems about trees by leaf deletion. (page 353 of your textbook)

To Prove: Some theorems about trees.

Proof. Prove the result by induction on the number of vertices in T .


    Base Case: Show the theorem is true for all trees on n = 1 vertices.


    Induction Hypothesis: Suppose the theorem is true for all trees on n = k vertices.


    Induction Step: Let T be a tree on n = k + 1 vertices. Let v be a leaf of T . Let T 0 = T − v.
     Note that T 0 is a tree on k vertices, so by induction T 0 satisfies the theorem. (WORK) Now use
     the fact that the theorem is true for T 0 to somehow prove that the conclusion of the theorem
     holds for T . (WORK; easier said than done sometimes!). Thus the result is proved by induction.



Theorem 50.9: Let T be a tree with n ≥ 1 vertices. Then T has n − 1 edges.
Spanning Trees

Definition 50.10: Let G be a graph. A                      of G is a spanning subgraph of G that is a
tree.




(Homework) Theorem 50.11: A graph has a spanning tree if and only if it is connected.




(Homework) Theorem 50.12: Let G be a connected graph on n ≥ 1 vertices. Then G is a tree if
and only if G has exactly n − 1 edges.




Homework:

    Read Chapter 9, Section 50.

    Do the following exercises: 50.1, 50.2, 50.3, 50.4, 50.6, 50.7, 50.9, 50.12, 50.13, 50.15.

```


## OCR (tesseract mode) -- 7 page(s)


### Page 1

MATH 223 N02
50. ='Trees
Definition 50.1: A cycle, is a walk of length at least three in which the first and last vertex
are the same but no other vertices are repeated.
A cycle ey N vertices mS demoted by Cn
Exam le Exavuple Const dem
r J “Pp re arph
SG EA
an eam bebbe.d Cz ig
Definition 50.2: Let G be a graph. If G contains no cycles, then we call G acye) ye_. Alterna-
tively, we call Ga Fores.
Definition 50.3: A_ +ree is a connected, acyclic graph.
Let’s think about trees of small order.
@
a @
e e 9 5
° ch
° w a
K, compleke. 0, paxh en ) Pat on ,
graph on jwp verbse (3 (f* on ) vertices
3 veckes ‘
ane verter
g °
o



### Page 2

Properties of trees
Theorem 50.4: Let T be a tree, For any two vertices a and b in V(T), there is a unique (a, b)-path. * ;
Conversely,if G is a graph with the property that for any two vertices u, v, there is exactly one
(u,v)-path, then G must be a tree.
(Homework) Theorem 50.5: Let G be a connected graph. Then G is a tree if and only if every edge
of G is a cut edge. % homework
Leaves
Definition 50.6: A_ leaf ofa graph is a vertex of degree 1. They are also called endvettreies
OF en data per Wet ee
Theorem 50.7: Every tree with at least two vertices has a leaf. >
(Homework) Proposition 50.8: Let T’ be a tree and let v be a leaf of T. Then T — v is a tree.
PROOF TEMPLATE: Proving theorems about trees by leaf deletion. (page 353 of your textbook)
To Prove: Some theorems about trees.
Proof. Prove the result by induction on the number of vertices in T.
e Base Case: Show the theorem is true for all trees on n = 1 vertices.
e Induction Hypothesis: Suppose the theorem is true for all trees on n = k vertices.
e Induction Step: Let T be a tree on n = k +1 vertices. Let v be a leaf of T. Let T’ = T —v.
Note that T” is a tree on k vertices, so by induction T” satisfies the theorem. (WORK) Now use
the fact that the theorem is true for 7” to somehow prove that the conclusion of the theorem
holds for T. (WORK; easier said than done sometimes!). Thus the result is proved by induction.
Theorem 50.9: Let T be a tree with n > 1 vertices. Then T has n — 1 edges.



### Page 3

We will prove thake We Fallo wns are equivalent:
~ Gre a bree
- G is conneckeA anh acy elie
- Gis connected ank every edge oF G ag a cat-edge
- Betireen any twe vertcres of G there, K& a Uniywe path
-G ts conmeckeA and 1E(6)| = |V(G)/ -|



### Page 4

A graphs is a ¥ree, F and only iP there ts
a Ang we. pakin bekweer ang two ver WNofes,
Pref: >” Su pote Tos a tre, ank let a be VOT)
Exstence, ° EO aceinstran oF a tree, we Know that trees
ace camneckeA thug thee exits an Ca, b)-path
Unigueness : (ProaF b, contraction)
Suppose (at least) due differen paths P and Q
thar exist Rom a to b. Morte that Pand O
may oveclap So pe cant Canutenate the
paths: The Pate are Asfenen* (64 assumo Man)
SO there @xst® ak Jeast one edse thet is
differmt between path» P and Q, Suppose
a to X ace The same, and note the %
May egua x, Se the Paths look )'Ke*
P: Aw, AX my~wi ab
Qian. nwxvzan.,..~vb where y AZ
Se xyeE(P) and xy # EC)
Also nate teak Qs a parr se It can't
Re peak Ver Metes so xy deca n'< appear
élsenmere on GQ.
Cansx der T-xy, We clatm Theat there exnsts
On (x, y)- path in T -xy,
Neice hod the Fella wing iS an Gs, y) ~ walk
in Trxy :
Stack ak x . Follow Po Loom x bs a and then
Eollow G@ Bom a to b. Thereafter Pallow
?-! frm b ts y.
Ths tS an Cxy > walk in T-xy,
Since. The  nelk existe in T-xu, be Lemma
44.7, thee exsts an Ox, y) path Nay T-xy,
call ie KR,
Thee is ak lest one mere vertex othe,
than xX and y on R, Since xy fsnt an
edge in GQ.
Pating xy back into the grmpeh we noetie
thed xy with Ro Cremben % Cycle in T-
The S a conrad dete beeause T was
Ossumed fs be a tree, which ms aclic
by deRaitten.
Therefore, there me at mowt one (a6) “ah
iw T-
This Preved UN i gueness,
"—" (then im)



### Page 5

Every tree UNH ab leant TWwe vertiies hag a
leaf.

Prse€ : Lek T he a tree, with at east tire yertteres .
Ler - be a lang eat path in T. Stace T ps conn ected
and con ting at least tye Vertes , P has +twe or
mere yectrotes,

Se P looks like =
Vo VV we he Ve phere, Az |
Claim . The vectctes Vo and Ve acre | eames -
Proof : Suppose. by Wer, af contradic tron that Vo iS not
a lee, So Vo has at least twee nerg h bours
(vy, ts one of then) , Since, d(w)22
Led x#V be, ansther neigh bare ot Ve.
Note, x can’ be on P otherwise 1
woulk have a oy he.
Prepewd x to P, aull the ner path Q,
So Q@ looks ke!
KYM OV Yew Ve
Buk Qots a pak thak ds longer then P and
P wos gasumeh to be a longest pak . Thes
1S GQ Con Tradtalknan | Hence Vo fea leaf.
Statlarly Ve Sa lexE ( try repredn clas the
prevre4ue acgnm eh foc Vi)
Thee 1 hae a leak Din Facdn Be has at lemat



### Page 6

Thearem 50. %

Le T ben tee wt yj2zl vecmies.
Then T Was n - | edges.

Proo€ : Lea TV be a tree wth n=] verWeres
We rere the pes alt bu nhuetreon using lent
delete «.

Base Case: Clatm: The Hheorem ig tree,
when n =|
Proek « he T - has one verter , n2/
ther T has ~O ek, os and we.
Check : }-|20 edges.
Thr satnfres The theurem statement

Induckton Hy notherts : Suppore ToS a Wee on nek
vertites ant T hey kK-! ednee.

| ndacbas Shep: beh TT’ be a pee on Kt! verter
We jyeot ts show thot TT has ke edges
Consider ron lea € voek T’ (by thesren 50,7 sich,
ao leaF excets) Lok T= Tov. Mebe thet
TY hwe K yecticnes anh so ba the
\nductten hy pothes(s Ty. ha k-| eds os.

Since v & a lea of TS d CV) = [, memnins

Tend ving ‘+ on ly removed one, edoe,

Hence T' has one mere ehdoe than T and sq
lEGQO[=1E) Jel = GI) +l =e

This mplies thar T’ has K edges which

Proves the result. _



### Page 7

Spanning Trees
Definition 50.10: Let G be a graph. A Sponuing Sve of G is a spanning subgraph of G that is a
tree.
Tete are
a Core he, Spirming des aft the aciginn | greph There ose
others.
(Homework) Theorem 50.11: A graph has a spanning tree if and only if it is connected.
Only ne rain amph .
(Homework) Theorem 50.12: Let G be a connected graph on n > 1 vertices. Then G is a tree if
and only if G has exactly n — 1 edges.
Homework:
e Read Chapter 9, Section 50.
e Do the following exercises: 50.1, 50.2, 50.3, 50.4, 50.6, 50.7, 50.9, 50.12, 50.13, 50.15.

