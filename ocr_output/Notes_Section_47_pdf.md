# Notes_Section 47_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 47_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


47      Fundamentals of Graph Theory
There are a lot of applications that we will talk about in time. As a sneak peak, a few include
scheduling, map colouring, searching websites, and the spread of disease. Before we explore some of
these applications, we need to appreciate the mathematical structures of graphs. That is the focus
for this section.

Definition 47.1: A graph is a pair                              where            is a
and         is a set of                                    .


     The elements of V are called                                         .

     The elements of E are called                                         .

Example: Let G = ({a, b, c, d, e, f } , {{a, c} , {a, d} , {d, e} , {e, f } , {d, f }}).

We can draw the relationships of G as follows:




We can also draw the relationships of G like this:




NOTE: the picture of a graph is not the graph itself. The graph itself is described above in terms of
the relationships between elements of V . Why does this matter?
Let G = (V, E) be a graph and let u, v ∈ V . We say that u is                                      to v
provided            . The notation                 means that u is
to v.

Note: We don’t say u is connected to v because “connected” has a different meaning. (more on this
later)

A few more definitions:

    If {u, v} is an edge in G, then we call u and v                              .

    Suppose v is an endpoint of e, then we say that                                                   .

Let’s think a little more about adjacency. In particular is-adjacent-to is a relation on V . Let’s check
the five properties to see what (if any) hold.




This highlights the importance of precision with the definition of a graph. Though, the one described
here is really a                           . In particular, it doesn’t allow
and                             .
Example: Construct a graph that is transitive.




Let G = (V, E) be a graph and let v, u ∈ V .

    If u and v are adjacent in G, then u and v are                                       . The set of all
                                of v is called                                    of v and is denoted by




    The                            of v is the number of edges with which v is incident.
     The                            of v is denoted                    or
     (assuming no confusion will come of it!) .


Example (continued): Let G = ({a, b, c, d, e, f } , {{a, c} , {a, d} , {d, e} , {e, f } , {d, f }}). Determine
the degree of each vertex. Notice anything about the sum of the degrees you calculated?
Theorem 47.5: Let G = (V, E). The sum of the degrees of the vertices in G is twice the number of
edges; that is,                      X
                                         d(v) = 2|E|.
                                            v∈V




More notation and vocabulary

    Maximum and minimum degree:

    Regular graphs:

    Vertex and edge sets:

    Order:

    Size:

    Complete graphs:

Homework:

    Read Chapter 9, Section 47.

    Do the following exercises: 47.1, 47.2, 47.3, 47.10, 47.12, 47.13, 47.15, 47.16, 47.17, 47.19, 47.20.

```


## OCR (tesseract mode) -- 6 page(s)


### Page 1

MATH 223 N02
47 Fundamentals of Graph Theory
There are a lot of applications that we will talk about in time. As a sneak peak, a few include
scheduling, map colouring, searching websites, and the spread of disease. Before we explore some of
these applications, we need to appreciate the mathematical structures of graphs. That is the focus
for this section.
Definition 47.1: A graph is a pair G = (y E ) where V isa_pen =emory Frntice sek
and E is a set Of tum -Aemente subsoks o9f V
e The elements of V are called Vers .
e The elements of E are called Anes .
Example: Let G = ({a,b,c.d,e, f}{{a,c}, {ad} {d,e}, fe, fF}. {d, fH).
GQ het Ver ank edger
We can draw the % hate () cM follows: 5
b
a ov
e
£ S d
e
We can also draw the relationships of G like this:
Cc
w
£ e
ad
NOTE: the picture of a graph is not the graph itself. The graph itself is described above in terms of
the relationships between elements of V. Why does this matter? {
The explicate celabtend vps are, wndereload bekween mar) wag S
(orc a poossuets + The (AWEe Ce e
ak & he 2 gota Len -



### Page 2

Let G = (V,£) be a graph and let u,v € V. We say that wu is add ace to v
provided fa vié F . The notation Uvey means that wu is a Ayacen<
to v.
1. . Note: We gonit say u is connected to v because “connected” has a different meaning. (more on this
8 ~ teAene. (7 Ne, Pel lene mobs urn Frey
later) ivek mers Enujel bab baud s fap
awk Hay dows Salish, the defloshron of
A few mote tefinitians>).
Serle Yon oe ull newer hove (4/63 as thie voller
© Lf upabris aat edge ie Gy themweeall u and vu _Ywe, enre ows of the eds e.
elommis) In nartialac, fuju) ts never en eb
2 ' SAGAS Ge. "
e Saippose-v-ig ancehdpoint of e, then we say that VY 1 10 a denrhe wit &- .
Let’s think a little more about adjacency. In particular is-adjacent-to is a relation on V. Let’s check
the five properties to see what (if any) hold.
Is rFlexive. ©
Ne weg ve impltess ureu ¥ ueVv
wht means Ex ujseE bak fu nsob} .
an nus Aseron't satis E Whe, Aathion
Ae on edge. Cas atven>
15 & ievflextve.?
Yes, we wlll never howe. furs as ls ~ symmeteic.®
the violates the ddinittes af a sek Y
eS Su pore UNV then Eav J6F.
( cant have. repeated elements ») ln parttealar ? ‘
This iS phe same as fu, a3 and so VU,
Eu, a3 1S Never GH age in G Be
Ong Uw a\f | .
6“ anki Samm eketa?
Wok aouelly . Akt symmetric MEANS
Any ank Vauw tmplies Usv.
(lense do your heme werk to inveadty abe
the (werd) wheres Hog Case),
\g ~ teanst hoe ?
Not always , consider dhe graph .
G= Cia, 33, C123, £ 2,33)
This highlights the importance of precision with the definition of a graph. Though, the one described
here is really a nple WK . In particular, it doesn’t allow looPs (edge Fron A to “isd l)
and WeaA _e melt 2 byes)
M Can’ HY) lu, v3 Can'\ afipess mare than ance im. the ataphs
we Ass cuss -



### Page 3

ls © pflextye ©
Noe wees ve impltes unu YueV
hth means f4uteE buk Car3el3
And hus dsern't sabish, the. ddfattion
Aw Of) edge Cas given >
Is © ioreRlerdue ’
Yes, We will never pave furs as
thes viclates the Adinitten ef a sek
(cart have repented elements) Ip parker
fun} ts never an ebge in G foc
Any wel
Is ~ symmetcic ©
Yes, Suppose UNV then Cav Ie,
This is the same as C,H} and go VA
len Oni same ekcta °
Wek oguelly . Aad symmetric means
ANY mk Vrouw twrplies UA=V.
(Please des your heme werk te invea thy abe,
the (weird) lnteres Hong Case),
lg ~ toanet ive &
Nok eilways, consi Ser dhe graph .
Ge (ta, 33 (123 £ 2,33)



### Page 4

Example: Construct a graph that is transitive.
C1, a, 3,43
2
So = (
Sop 6243.4 0,36, 900
—~ 6307843) |
os 3, &7,8,43)
Let G = (V, E) be a graph and let v,u € V.
e If uw and v are adjacent in G, then u and v are _ Ney Wbeuts . The set of all
ne tgnb aunc$s of v is called _n e\anbore bon 4 of v and is denoted by
e The degree, of v is the number of edges with which v is incident.
The A x tee of v is denoted Ag V ) or A Cv )
(assuming nd confusion will come of it!) .
Example (continued): Let G = ({a,b,c,d,e, f},{{a,c}, {a,d}, {d,e}, {e, f}, {d, f}}). Determine
the degree of each vertex. Notice anything about the sum of the degrees you calculated?
bo NG) = &e, 3 dd = 2
a 2 ‘
=O
cr née ES ao |
Cpa
Nc) = C43 Me) =
NTA b». e)=
¥, = €a,e FS le)* 2
- Jd, Nie): €4 @3 5
>”
N ( e ) = 4 A y 25 é .
SSO FIO ble: Hae edges
2 WE \



### Page 5

Theorem 47.5: Let G = (V, E). The sum of the degrees of the vertices in G is twice the number of
edges; that is,
So d(v) = 2\E}.
veV
More notation and vocabulary A GG) is max degree
e Maximum and minimum degree: iG) 35 mn de ~s
e Regular graphs: All verttses haw the same degree: i ris d
Comman Wee, we say th
e Vertex and edge Sets: (4) “6 a 7 “3d meh * rege lar
Order: th i a verktvizs | EG) rs sek of etyes, oFlen We Sey Vv, anh E.
© Order: The erber o& gah Q=CVED og carbtonlthy oF Vine IVI,
e Size: The stze of GAVE) ig carbine Why of EF we IE \
e Complete graphs: LeA G le « Sp, iF all veckuses ane adioumk then G TS complete.
Homework:
e Read Chapter 9, Section 47.
e Do the following exercises: 47.1, 47.2, 47.3, 47.10, 47.12, 47.13, 47.15, 47.16, 47.17, 47.19, 47.20.



### Page 6

Theo ce 47.4
Pro: Lek GV, E) and let
V= EV Va. Ma3
Make a matcve (or array , oF table) whose
rows and columns are indexed
by the vectvies oF Gr. An entry
in the makarx te | iF the
Tow and golumn Indteies colvespond
to adyercent vertivies In Gi-
Otherwise the enh > Ze.
Question How many Ils are tn the
desi bed  matoix®
RUS: Te eush edge in G, the edve
™ coumbeA Ywetce. Suppose Vi and
Vy LAY su Chak &v;, vy; 7eE,
Then the matrdc entry \4 and gt
both have Lous an entry Gt
is corresponding Yo the same edge
in G). the tebel amber of L's
over on WV possible edyes Is Ale.
LHS: Consder a vow # the mabetor,
Say pow i. he pow consi ders
all akin cenct 22 to Vi in Gr. b,
Congtrucktan of the mat,
there MM a one in every co lam
CoCreapan ding $3 pertere adjacent
bo Ve, GB. dePinitisn of desee ,
LM) ty exactly the number oF
V's a pew 1. AS we went
drecmine the number of 1s wy
the entire matnx, Sum ng te
degrees over all ows jives the
resulle. Thus, here are
= acy) 1b in the metre.
We counteh the number of
fi Mm he mates in too
AalRerent wes, thus,
& stv) = 21E\
vo |

