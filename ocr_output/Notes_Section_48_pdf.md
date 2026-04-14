# Notes_Section 48_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 48_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


48      Subgraphs
Let G and H be graphs. Then G is a                                                   of H if V (G) ⊆ V (H), and
E(G) ⊆ E(H).

Example: Let H = ({a, b, c, d, e, f } , {{a, c} , {a, d} , {d, e} , {e, f } , {d, f } , {b, d} , {c, d}}). Find a sub-
graph that includes all vertices of H.




     G is a                                         of H.

     H is a                                         of G.

Forming G by only removing edges of H, then G is a                                  of H. Here is
the relationship between the edges of G and H and the vertices of G and H respectively.




Formally, we obtain a spanning subgraph. Let G and H be graphs. We call G a spanning subgraph
of H provided G and H have all the same vertices. Thus the only allowable deletions from H are
edge deletions.
We need to be careful when we delete vertices. If a vertex is deleted to form a subgraph, we need to
also delete its incident edges. An edge can’t exists without endpoints. Here is the formal notation
for deleting a vertex v from a graph H:




Graphs obtained only by vertex deletion also have a special name.

Let H be a graph and let A be a subset of the vertices of H; that is, A ⊆ V (H).
The                                                          is the graph H[A] defined by




Example: Let H = ({a, b, c, d, e, f } , {{a, c} , {a, d} , {d, e} , {e, f } , {d, f } , {b, d} , {c, d} , {a, e} , {a, b}}).
Construct a graph G from H that

   1. is a spanning subgraph of H.

   2. is an induced subgraph of H.
Properties of Graphs
Let G be a graph. A subset of vertices S ⊆ V (G) is a                                                  provided any
two distinct vertices in S are adjacent. The                                                  of G is the size of the
largest                                  ; it is denoted                        .

Example: Let H = ({a, b, c, d, e, f } , {{a, c} , {a, d} , {d, e} , {e, f } , {d, f } , {b, d} , {c, d} , {a, e} , {a, b}}).
Find the cliques of H. What is ω(H)?




An important distinction: Maximal vs Maximum.


     Maximal: can’t be extended.

     Maximum: largest possible.




Let G be a graph. A subset of vertices S ⊆ V (G) is called an                    provided no two
vertices in S are adjacent. The                of G is the size of a largest independent set; it is
denoted by                   .

Another interpretation: a set S ⊆ V (G) is independent provided G[S] is an edgeless graph.

Example:
Let G be a graph. The   of G denoted by   defined by




Example:
Proposition 48.12: Let G be a graph. A subset of V (G) is a clique of G if and only if it is an
independent set of G. Furthermore,

                                  ω(G) = α(G)          α(G) = ω(G)




Proposition 48.13: Let G be a graph with at least six vertices. Then ω(G) ≥ 3, or ω(G) ≥ 3.




Homework:

    Read Chapter 9, Section 48.

    Do the following exercises: 48.1, 48.2, 48.3, 48.4, 48.5, 48.6, 48.7, 48.8, 48.10, 48.11, 48.12.

```


## OCR (tesseract mode) -- 7 page(s)


### Page 1

MATH 223 N02
48 Subgraphs
Let G and H be graphs. Then Gisa SA6aq Qn \y of H if V(G) C V(#), and
E(G) C E(#). 5
Example: Let H = ({a,b,c,d,e, f}, {{a, c} , {a, d} , {d,e} , {e, f} , {d, f}, {b, d} , {c, d}}). Find a sub-
graph that includes all vertices of H.
6 6
He a \ Gn a ‘ Gaz (la bred of 3a, 23 Cad?
,
ce | / c £4, 2}, c,433 )
4 4
c e
eGisa Su 6 gmph of H.
e Hisa Su pergcre h of G.
Forming G by only removing edges of H, then G is a Spanning subg mo yy __ of H. Here is
the relationship between the edges of G and H and the vértices of G and H respectively.
lel GeH-e
thon Va) = VU He = NCS
ak E (wre) =ECH) e
a %
(Gau3)
Formally, we obtain a spanning subgraph. Let G and H be graphs. We call G a spanning subgraph
of H provided G and H have all the same vertices. Thus the only allowable deletions from H are
edge deletions.
a b b
We \ Ge * Gre (larbrerd 0 f Bla, 03, Ca,43})
c oCIe_|y c
§ a
- 4
4 e
a



### Page 2

We need to be careful when we delete vertices. If a vertex is deleted to form a subgraph, we need to
also delete its incident edges. An edge can’t exists without endpoints. Here is the formal notation
for deleting a vertex v from a graph H:
VCH ~v ) = VCH) - 43
aw E(H-v)= €e6E(h): vd @ 5
Graphs obtained only by vertex deletion also have a special name.
Let H be a graph and let A be a subset of the vertices of H; that is, AC V(H).
The Sube vaph & H inthiceh an A is the graph HA] defined by
ond E(HLAT) 2 fy eFE (tH): XGA and yer }
Example: Let H = ({a,b,¢,d,¢, f}.{{a,ch,{a,d} {d,e}. {e, F}.{d, f} {bd} {ed}, {a,e} (a, 0}}).
Construct a graph G from H that
1. is a spanning subgraph of H.
2. is an induced subgraph of H.
Ss fearing, ] ngreed
| . b 2 Gt < @ b
a
G ct
c
d 4
2 )
-(¢ G mb CAS (6n,03,6, 13, 64,63 643,£b,433)
Gr= (lab, cb, 03, (Lr,03 43, 65,43
bo,3, (83?)



### Page 3

Properties of Graphs
Let G be a graph. A subset of vertices S C V(G) is a cls g We provided any
two distinct vertices in S are adjacent. The C\iig ue Aum bec _ of G is the size of the
largest Clig Ue ; it is denoted” y(t -
Example: Let H = ({a,b,¢,d,¢, f}.{{a,ch {ad} {d,e} {c.f} .{d, f}{b.d} {ed}, {a,e} (a, 0}}).
Find the cliques e H. What is w(H)! Cligues >|
A . a Ca, 3 fa A3, (d,exe, 8 fd, F506, a fo,dS fa, ef £a, 65
fa, 6,3, (a, AZ. Ca,a eild eX)
P &
Varwently tre on singletons fod 643,623, 643,663 (63
\, A No Myneg uw stze. 4.
e
w(H)=3
An important distinction: Maximal vs Maximum.
HAL1,a, 3,43, € 1,73, 0a, 33, 23,4302 43)
e Maximal: can’t be extended. 3
e Maximum: largest possible. Ly
U “of
© £133 19 g@ mantral as 1 can) be evlenbed Clits mens ure cunt pat
3 oe Hin the sek anh chill Wave ow eltgue)
«(2,343 NS & ynaxt fy FH
: xtrmurn  ClNWyne JL DS lames ang can't $
bsg bonbed . 9 “ °
Let G be a graph. A subset of vertices S C V(G) is called an iy de. pendent seXprovided no two
vertices in S' are adjacent. The indepenbence of G is the size of a largest independent set; it is
denoted by aA(G) .
Another interpretation: a set S C V(G) is independent provided G[S] is an edgeless graph.
{ N depers exe Num bec of the Poll ovc/in
Example: eck ad wn owns omphs .
° , > ° XxX
A(G>: 6s ok (4)=Q a(k)-O



### Page 4

Let G be a graph. The _Com plement of G denoted by Ga defined by
V(G) =VCay
ans ECG) = tuys %y EVCG) xy anh xy ¢E(G)}
Example: Coors
Ader the Aosph oF & as fillous
4
4
(
3 wo
5 + ~
5 4
a G



### Page 5

Proposition 48.12: Let G be a graph. A subset of V(G) is a clique of G if and only if it is an
independent set of G. Furthermore, *
clhyue ie
w(G) = a(G) a(G) = w(G)
Lek GO be x gmp:
Proposition 48.13: Let G be a graph with at least six vertices. Then w(G) > 3, or w(G) > 3.
Homework:
e Read Chapter 9, Section 48.
e Do the following exercises: 48.1, 48.2, 48.3, 48.4, 48.5, 48.6, 48.7, 48.8, 48.10, 48.11, 48.12.



### Page 6

Propertron 4S \X (Proof >
"43"! Congyder- a cligue In G@, Lek $ sVCG) be the
Verhutes ae hide Ny re
ae the Firs dtetemen*, we need to Peve both
A i ceckts ns ot the dtyue. By defuns tron oF a chy ue,
ead ver bese af S 3s - Ady acent to every ether Ay tine’
vertex m &,
The wp lies by dePinsita a ok the com plement oF Gr
G, thal S\u7e x ye E CG) then xy cElG).
Ag tha tS bre frac al pelrs a dastuct Vvertiates,
in S, no pate of vertreien oF S in G will be adjacent
Thus, $ forms an indepen dent st in G.
—_" Stmilacly, Consider a sek of Verrietes, S$ 2VG)
Sudn thee for entry pac ~Y eS , FY , xyvé¢ EF (&)
Thus 8 is aw in dependen + sel ja Gq by deBy ihren -
(6, definition © the 6oph complemen €, this hmples
XM & F(a),
Ass VWs 1S true foc all frases of dastwnet vee Vues ot Ss,
Wr meus S Booms an alts we in Gq, by deRnitvesn
ok a eltgue.
Tog ekner, tha ghiwed Chale ~ subset of ver hates
SS  @ cligue of G Fo and only iF Ure, Same
su bsek of verheles Forms on nbep entenk ch tn G.
6
Ficthermere. ] w(G) = x(G ) a(G) . w(G )
(Poask’ Conkn ved)
Fre the Fucthermpece. skatement, we will prove.
w (4) = =(G), and You wl pwve. a( 4&- w(G) fer
homewe HK,
Let G be a gph and Suppose the ligue Ruy ber
Ths means there exists S2VG) suk that S ts
maximum ” Gi where (he vertes of S form
ren Clyne i Gi. Now, by the First- sttemen- bat
we paver , S 2£V(G) tS an Independant se#
G Se we have. That:
w (G)4 «= (4)
sep amre
Now , shart witty oa AG mA In dependent set S in
Gs. By the ddinl tron the Mdeperdent set, Mis means
for all, x, yes x#y xy # (a)
By defint to, of the co ma lement o& a jms thi YNEan S
foc all x, ye S2VCG) we  hawe x,y e E(S),
Further mere, in G, b, deRnt tten ow oe eltg wre, hrs
imp les S Ss &H chyne In G.
Hence.
wlG) 2 «(4G)
Putting these together, ua ack
wigs «(@)s w CG) whtt, mens
G) =a(G)
w(G) zo st ee
Home werk: P rove, — NT
| «(ew GIN *
KHINT xe



### Page 7

Propesi tHe © 48,13:
LeaA f& be oa gph with at lenak six Ver Were
Then w (Gr) 23 or w (G)>3,
Proof Lee G be oa gmk with ak least stx vectityes,
Lek v eVCG). Then etther @ A(v)283 om
@ dv) <8.
Ge |: Suppose awv)28. ler XY, Zz be. three
6F vss Neighboucs.
Vv
(er'4 pack _
\ the Pickuse,
\F they dekt exist iN G
JN ( then they exist in G@ y
oN
\F any At the edges, «KY, ya sC Xz 45%, the
G con alag cllgne ae size 3 se w(G)23
Othe wee 1F none of the edges xy, YS
oo x2 exisk In Gy, then bu de astron Ae
j™mels corrplemen, they all exh tn G&. So
w(G)>3.
Case 2: Suppose dwy< 3.
Since G hag at lenak- CG vertices, other than
Vi, there ace S other vectht creas iw Gr. Given
the Magimum deg ree - Vi, here are  leagt
S vertices whyohk vi ts not adl event to
We call thete Vertises non -nesyhboure,
Leks labeA them a& x, Y and Zz and Use
dashed ltnee fo tnttearte non -e-dees,
IF aM three egee xy, YA and x2 erst, then
w (&) 23 v
Se
Other wee, one of more, oF the edges xy, yo
OF xz are, rissiny From G, and se there is
an indepenben’ set in G a stze at leat
Cligue of stze ab leat 3. So %
WCG)23 a ‘
In etther case, Wlh)23 of w(&)23

