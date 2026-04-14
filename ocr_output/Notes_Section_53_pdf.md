# Notes_Section 53_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 53_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


53       Planar Graphs
Recall that a graph has a formal definition. In particular, we have the following.


Definition 47.1: A graph is a pair G = (V, E), where V is a non-empty finite set and E is a set of
two-element subsets of V .


Remember that a drawing isn’t a graph. A graph is what is defined in Definition 47.1. A drawing of
a graph helps us visualize and understand its structure. Some language and results in this section we
will accept as truth and use without proof. The depth of some of the results require entire courses
(for example, Topology). We will explore how to use some results, and define terms for the purposes
of what we will be doing in this section.


A                                     is a curve that joins two distinct points in the plane and does NOT
cross itself.


A curve is                                    if it starts and ends at the same point.


A                                     is a                                 whose first and last point is
the only point that repeats.


Theorem 53.1 (Jordan Curve): A simple closed curve in the plane divides the plane into two
regions: the inside of the curve and the outside of the curve.


It may seem obvious but it is actually quite difficult to prove.


Embeddings
An                                     of a graph is a collection of points and curves in a plane that
satisfies the following conditions:

      Each vertex of the graph is assigned a point in the plane (x-and y- coordinates).

      Distinct vertices receive distinct points.

      Each edge of the graph is assigned a curve in the plane.

      If e = xy is an edge, then the endpoints of the curve for e are exactly the points assigned to x
       and y. No other vertex is on this curve.
An embedding of a graph is                                    if:

     All curves are simple (i.e., don’t cross themselves)

     The curves from two edges don’t intersect, except two edges incident to the same vertex.
      Meaning they intersect only at an endpoint.

Examples:




Definition 53.2: A                                    graph is a graph that has a crossing-free embed-
ding in the plane.


Determining if an embedding of a graph satisfies this definition could be a challenging task. Amaz-
ingly, there is a theorem that characterizes all such graphs. We will get there eventually. First, we
set the stage.


Euler’s Formula
A                                   or                                 of an embedding is a piece of
the plane cut off by the embedding.


Example: Consider the following embedding. How many faces does it have?




There is a wonderful connection between the number of edges, number of vertices and the number of
faces in planar embeddings.
Theorem 53.3: Let G be a connected planar graph with n vertices and m edges. Consider any
crossing-free embedding of G in the plane, and let f be the number of faces of this embedding. Then

                                          n − m + f = 2.

Important information:

    Each curve has two sides.

    A curve representing an edge incident to a leaf has both sides in the same face.

    The                                  of a face in a planar embedding of a graph is the number
     of edges on the boundary of that face.

Proposition 53.4: Let G be a planar graph. The sum of the degrees of the faces in a crossing-free
embedding of G in the plane equals 2|E(G)|.
Corollary 53.5: Let G be a planar graph with at least two edges. Then

                                       |E(G)| ≤ 3|V (G)| − 6.

Furthermore, if G does not contain K3 as a subgraph, then

                                       |E(G)| ≤ 2|V (G)| − 4.

Something that is important to note is that Corollary 53.5 isn’t if and only if. That means just
because |E(G)| ≤ 3|V (G)| − 6 is satisfied, we can’t conclude that G is planar.


Corollary 53.6: Let G be a planar graph with minimum degree δ, then δ ≤ 5.

Nonplanar Graphs: A graph that is not planar is called nonplanar.


Proposition 53.7: The graph K5 is nonplanar.

Proposition 53.8: The graph K3,3 is nonplanar.



Definition: A subdivision of G is formed from G by replacing edges with paths.


If a graph is planar, then so are its subdivisions. Notably, if a graph is nonplanar, then so are its
subdivisions.

Theorem 53.9: A graph is planar if and only if it does not contain a subdivision of K5 or K3,3 as
a subgraph.
Colouring Planar Graphs


Theorem 53.10 (Four colour): If G is a planar graph, then χ(G) ≤ 4.


Proposition 53.11 (Six colour): If G is a planar graph, then χ(G) ≤ 6.




Theorem 53.12 (Five colour): If G is a planar graph, then χ(G) ≤ 5.
Homework:

    Read Chapter 9, Section 53.

    Do the following exercises: 53.2, 53.3, 53.4, 53.5, 53.8, 53.10, 53.11, 53.12.

```


## OCR (tesseract mode) -- 10 page(s)


### Page 1

MATH 223 N02

53 Planar Graphs
Recall that a graph has a formal definition. In particular, we have the following.
Definition 47.1: A graph is a pair G = (V, £), where V is a non-empty finite set and F is a set of
two-element subsets of V.
Remember that a drawing isn’t a graph. A graph is what is defined in Definition 47.1. A drawing of
a graph helps us visualize and understand its structure. Some language and results in this section we
will accept as truth and use without proof. The depth of some of the results require entire courses
(for example, Topology). We will explore how to use some results, and define terms for the purposes
of what we will be doing in this section.
A stm ple. cucve is a curve that joins two distinct points in the plane and does NOT
cross itself.
A curve is Closed if it starts and ends at the same point.
A Simple closed Cucve isa Simp le Curve _ whose first and last point is
the only point that repeats.
Theorem 53.1 (Jordan Curve): A simple closed curve in the plane divides the plane into two
regions: the inside of the curve and the outside of the curve.
It may seem obvious but it is actually quite difficult to prove.
Embeddings
An éywm beds: ng of a graph is a collection of points and curves in a plane that
satisfies the following conditions:

e Each vertex of the graph is assigned a point in the plane (a-and y- coordinates).

e Distinct vertices receive distinct points.

e Each edge of the graph is assigned a curve in the plane.

e If e = xy is an edge, then the endpoints of the curve for e are exactly the points assigned to «

and y. No other vertex is on this curve.



### Page 2

An embedding of a graph is Closing Pree, if:
e All curves are simple (i-e., don’t cross themselves)
e The curves from two edges don’t intersect, except two edges incident to the same vertex.
Meaning they intersect only at an endpoint.
Examples:
nok cross “Free. Cressi - Free
embeAbing © Ky embeddrurys o& Ky
Definition 53.2: A plan ac graph is a graph that has a crossing-free embed-
ding in the plane.
Determining if an embedding of a graph satisfies this definition could be a challenging task. Amaz-
ingly, there is a theorem that characterizes all such graphs. We will get there eventually. First, we
set the stage.
Euler’s Formula
A Lace or cea\ on of an embedding is a piece of
the plane cut off by the embedding. XQ
#1
Fx
Example: Consider the following embedding. How many faces does it have?
Faces, labelled la, and 3 ace ca lleA bou ndek
Facog CRrani be ore)
=
Face 4 Ny Unbounded
fy
There is a wonderful connection between the number of edges, number of vertices and the number of
faces in plangy embeddings. VN na
m Nn



### Page 3

Theorem 53.3: Let G be a connected planar graph with n vertices and m edges. Consider any
crossing-free embedding of G in the plane, and let f be the number of faces of this embedding. Then
n—-m+f=2. >
2
Important information: a
1 | | ,

e Each curve has two sides. ‘ - =

e A curve representing an edge incident to a leaf has both sides in the same face.

e The A ca cee of a face in a planar embedding of a graph is the number

of edges on the boundary of that face.
Proposition 53.4: Let G be a planar graph. The sum of the degrees of the faces in a crossing-free
embedding of G in the plane equals 2|E(G)|.
Corollary 53.5: Let G be a planar graph with at least two edges. Then
|E(G)| < 3|V(G@)| — 6.
Furthermore, if G does not contain /3 as a subgraph, then
|E(G)| < 2|V(G@)| — 4.

Something that is important to note is that Corollary 53.5 isn’t if and only if. That means just
because |£(G)| < 3|V(G)| — 6 is satisfied, we can’t conclude that G is planar.
Corollary 53.6: Let G be a planar graph with minimum degree 4, then 6 < 5.
Nonplanar Graphs: A graph that is not planar is called nonplanar.
Proposition 53.7: The graph Ks is nonplanar.
Proposition 53.8: The graph K33 is nonplanar.
Definition: A subdivision of G is formed from G by replacing edges with paths.
If a graph is planar, then so are its subdivisions. Notably, if a graph is nonplanar, then so are its
subdivisions.
Theorem 53.9: A graph is planar if and only if it does not contain a subdivision of Ks; or [3.3 as
a subgraph.



### Page 4

Thearemm 09-9
oak: (6, inducten on the yum ber of eda ea)
leA G be A conpected Planer - gph wath nN verleres
Base Case: Suppose. Go hon yerttees, $% a connected
Qlanse gamph with, the Ferrest num bee of
ay woven! ednes. In such case, Gra Nee, and so
g0% Gohas n~l edges Meaning men -|, where
Mm the muy, ber of edseg in G.
As G woa tree and kos planac, constdec
oN crossing - Free. embedding o& G A tree
only has one Fue (the unbounded Farce).
So we cheek the formule !
a-G@-D +) =n-n+ el=2y
mm  &
ln duckan Hy pothesis | Sap pore all conne ced planar
gmphs With wn verticies and m edges sabefy
nes Fooynu lo :
An-~m+ F=2
Inductran Step > Leh G be a connected planar
graph with n vectrtes and mel edges.
As G = planac, \b hus & crsstng Pree
em bedding . leA FC be the nuyn ber of
Laces iw the em bedding, We need to show
N-(mM+l)e Fa.
Lee 6 be an edge o— G that ig nok oo
cut -edge.. Stnce G hag more than n-\ edges,
nos all oF its edges ore Cat edges - So e
exists anh G-e — connected .<— We need
thes so tk we can apply the, Inductwen hype thests. )
Remove & Lam G's em bedding . We Are lePE with
A cessing Ree em bedding o& Gre, ant Ge ts
Planar, Conneckeh and hes Nn yeriircfes and
(mtl)-l 2m edges, We need te shew thet
the pumbecs of Facea ig Fl.
Since e@ ws noe a catredge, TeMeaving &
Mewes wo fueeg, Ss the Pace count goes
down by |. Bg, in duickten, Wwe nave Hod
n-m+ @-\)=2
n-m—-|*22
n~(sel)+ F2Q2 = Ths oy what we were
toy ing bs show.
The Srcmula helde Foc ~ conneckeda planar graph
ws Any nN yerttctesn ank Mm + | edg ea -
Thes concludes the Proof. 7



### Page 5

Corollary 93-3:
LeA GH lL. a (lana graph with ak least two
edyen . Then
IEG@)|43 Ilvi@)1-6
Proof :
Without loss oF generalthy , G ts conneckeA, (IF jt
weren't connecteh, we could jnsteah Conspher a
Supergceh oF G by including rN Single edge
between ds Permmnt Components , an@ at attme unhtl
Whe supergcuph is conneckeh ).
lek G bea connected planer areph, with af
Jenck 2 edges, A geph bens conmected with of
leaa 2 obser tn plres N23, Whee n ig the
Num ber of ver betes.
Const der OW crossing “Pree em bedbing oF G.
Proposition 53.4 feAls Us that the sum at the.
deyree 2 the Faces vs AEG).
On the ® ther hand every Face, has des ree. at
least three.
So '
2IEGG)| = 3-F
Bute cecall thak wn-me+F 22 so Fea-Nnem
Hence ~aleEG@)1+3-F = 3(Aa-ntem)
QI EG@I>E6 -Bn+ Bm
Iv(ad| LET@Y
AlE@|*+6 - aivie)[ + 31E@ |
—> ZIV - 621EG)I.
|



### Page 6

Cocellacty 53.6: Led Gk. a planar 9 meh w (th
miai mum deg ree 5, hen g2s.
Pant: (8, contradteben) , lea G be a plane Gimph
With Minimum deyree §, Let yp be the oer
Con te, dec to a Suppese §(G) 26.
Stace §G@)2=6é ats im plres Trot G has at lest
7 Ver Heres.
We wil show Yrode m <3n-6 doeen't hold.
We no mw = v >6
know 2 28! »26n
l |
Theare my 47.5.
= dm 2 &n
> m >3y > 8n-6 > Mm >SH-E.
So m>3n-6 Con Trad icks G being planar, by
Cornllary 53.5,
Thee Geren G mus sakes Fy $(G) 25.



### Page 7

Propost ton 53,7: The Seoph Kgs tS Non -llanec.
Peal? (by Gontrad{(cton) Suppose Ks iS planac.
by Croley 535, we know IE (@) 123) VG) -€
rmrask hd. lee kz IVK5)I=5 and
1E Ke)l= m 2( 2) =/0.
Se we have thal
\E(ks) 1 4 3|v (xe) -&
19 23 (S)-¢
loz |6-6
10 & |
Whidk = a contrmdiahton,
|



### Page 8

Ks, « cd
Proposition 53.8 og ition 53.8 : The Gre ph Kz,3 is now —Planec,
Proof: (By Con brad on) Suppose Kas hs planee.
Note Kz iS not a subgraph L K3,3, why ?
Lex x and y be the. pas Ht ke. sets, ate Kzs ( Vertex seds,
Wht have no adjacenctes ). le ks pp ia sufiraph
of Ks3, the verHees of Kz ynust belons ts the
they belons be.
GQ) 1e all yertteten oF ks were assumed fe betony
b x oe Y, we have oN Con bra dsc hte n Stance
X and Y ane hoth Assumed to have no adj acerures
between their verhctes , respect Fall,
(2) \E the yerNc tes, are split beAvee n K and Y
withauk loss ok genera hy , supflose 2 ver Neves, of
Ky ares tn X and the other verkex ss ih Y,
Ths 's a con Wade te n SMte there, are no
cdg ex betwee, the vec hites, of x.
Hence Kz Ss ne a sudgmph at K3,3 .
by wollacy 535, 1EC&)1 22 1VCG)-4 must held.
We chek thek tars indech helhs we awe.
LECG@)1=9  gyd ING) 26 |
So Tf 2U6)-423 5
LL
This S A contradiction bo K3,3 betny planac.
There Fore k33 is nen - planar —_
wy iy Subhintstion of Ks
Cesar
Subhistst, Ky Theorem



### Page 9

Colouring Planar Graphs
Theorem 53.10 (Four colour): If G is a planar graph, then (G) < 4.
Prqposition 53.11 (Six colour): If G is a planar graph, then \(G) < 6.
Theorem 53.12 (Five colour): If G is a planar graph, then \(G) < 5.
Homework:

e Read Chapter 9, Section 53.

e Do the following exercises: 53.2, 53.3, 53.4, 53.5, 53.8, 53.10, 53.11, 53.12.



### Page 10

Propostron 63 Nl: (Six colorc) : Gs ao planac amph
then X(a)e6.
Prost : ( 6, Indu chen on the num ber af Vertates of Gr)
Base Cases: Clatm: The Yheorem ig trre for ang
Planac am ph G On G yecthkfes of less,
Prost Assia n Cac verter, a Ci Peren
Lalowc . Thess gees a 6 co lourcag of
G and thus K(G\E © as reguaired
| nductten Hypothests « Suppose. that all planac gmphs with
YW Yerttetes are 6 coloura ble ( Hyis
means X(a4)4 6),
Ind uctten Stee: lee G be a planac g@=ph on nel
Ver totes,
a, cocollacy 53.6 we Know there expats a
veckex of G&, Say Vy sudh the dA) <5.
Lee the stra yer ticles ok a be fv; : l4ien3
So Vetus [eiten3u &v3.
lek G'=G-v, SG % planae and G has n
Veo Hodes,
by Inductton , Gy 1S G@-calorcaéle. Propecly Colour
G' win 6 colours yea £&.
New mvke the colowctng on Gas Pllows.
Call 3 the Colouring o—§ G defined ag ji VCe) —?
€1,4,3,4.5,63 where gy =Fiiy VYieten.
and 3 i) =J where )¢& CR (Vic): Vk e NCv)3,
\n works assign V a colouc That wean ‘+
Assigned be any oe its netshboucs Vit the
Cunchtan €. Note thak 3 extrs smce V has
at most 5 neighbencs..
Thss ba pmpec colours ng oF G with 6 colours.
Hence X(Q)=Z 6.
|

