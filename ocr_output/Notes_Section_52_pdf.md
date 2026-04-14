# Notes_Section 52_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 52_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


52      Colouring
General Problem:

    Let G be a graph. We want to assign a colour to each vertex of G with the additional restriction
     that adjacent vertices must receive different colours.

You may be thinking...give them all different colours. Done! But what if you didn’t have unlimited
colours? Typically, we want to complete the task with as few colours as possible.

Now this is starting to resemble classic graph colouring problems. Two of which are map colouring
and exam scheduling.




Core Concepts

Definition 52.1: Let G be a graph and let k be a positive integer. A k-colouring of G is a function


We call this colouring                              provided


If a graph has a                                               , we call it                             .

Note: All colours don’t need to be used. So what does this mean for the function f ?



GOAL: use as few colours as possible.
Definition 52.2: Let G be a graph. The smallest positive integer k for which G is k-colourable
is called the                         of G. The                                 is denoted by
              .
Examples:




What does this mean for a graph G on n vertices?


To prove that                            we need to show:

   

   

Example:
Example:




Here is the general result.

Proposition 52.4: Let G be a subgraph of H. Then                                            .
Greedy Colouring: Let G be a graph of order n.

    Order the vertices of G, v1 , v2 , . . ., vn .

    Assign v1 colour 1.

    Once vertices v1 , v2 , . . ., vj have been assigned colours, where 1 ≤ j < n, the vj+1 vertex is
     assigned the smallest colour that is not assigned to any neighbour of vj+1 in the set {1, 2, . . . , vj }.

Proposition 52.5: Let G be a graph with maximum degree ∆. Then χ(G) ≤ ∆ + 1.


Colouring Cycles
Bipartite graphs

Proposition 52.7: A graph G is one-colourable if and only if it is edgeless.




Definition 52.8: A graph G is called bipartite provided it is 2-colourable.

Examples:




Proposition 52.9: Trees are bipartite.


Definition 52.10: Let n and m be positive integers. The complete bipartite graph Kn,m is a graph
whose vertices can be partitioned V = X ∪ Y such that




Theorem 52.11: A graph is bipartite if and only if it does not contain any odd cycle.

(Proof omitted for this class; please take a look at pages 364 and 365 of your textbook)

We can quickly determine if a graph is 2-colourable. We can also easily determine if a graph is not
2-colourable (use Theorem 52.11). However, characterizing graphs that are 3-colourable is difficult.
Remember: this doesn’t mean find one graph that is 3-colourable. The problem being difficult means
“give me ANY graph and decide whether or not it can be coloured with three colours”.


Homework:

    Read Chapter 9, Section 52.

    Do the following exercises: 52.2, 52.3, 52.5, 52.6, 52.7, 52.10, 52.11, 52.13, 52.14, 52.15, 52.16,
     52.18.

```


## OCR (tesseract mode) -- 9 page(s)


### Page 1

MATH 223 N02
52 Colouring
General Problem:
e Let G be a graph. We want to assign a colour to each vertex of G with the additional restriction
that adjacent vertices must receive different colours.
You may be thinking...give them all different colours. Done! But what if you didn’t have unlimited
colours? Typically, we want to complete the task with as few colours as possible.
Now this is starting to resemble classic graph colouring problems. Two of which are map colouring
and exam scheduling. =
<
_~ —. | — i,
 \ b a \
oy
a
2
a. |
Core Concepts
Definition 52.1: Let G be a graph and let k be a positive integer. A k-colouring of G is a function
£:v(G) > £1,2,...,K3
We call this colouring ec provided —
ee Wxy6EGG) Fx) 4Fly)
Ifa graph has a prmpec K- Coloantn 4 , we call it K-caloncable .
Note: All colours don’t need to be used. So what does this mean for the function f?
£ does’ NeeA Yo be onto ( nek all Colorcs need to be used)
Note’ thek iF a ome” te a- Colour dfe, hen \e ts also 8-coloumble,
GOAL: use as few colours as possible. 4- colournble ete. just lgnere The new Colours,
Think of the colors as resoures ank peaduires ape expensive



### Page 2

<
toa — | ————~
1 , a \ b a \
Ck» ’
Je , 2
oie. |
Q Gn 724 colar thes m ap with only 4 colours 7
14, we use prdveed a Cofourtay wsing “¢ coloucs
6) Can ye Colour Any map with 4 colours ©
(ve Avswer— ths basher .\
Scheduling errata
Vechtcres, ? Classes
Edson | Ie a otudeme is reg tehered Mn bath Aasses
there estat, 44 edye bedvicen che twe
Veckutes,
Queen What ~% tre mmtmum Wmber & dme sb
needed bs avoid — conflrrh?
AH 223
—
(TS
CTI) / jp 3/0
CAATH HI
CSCI 30(



### Page 3

Definition 52.2: Let G be a graph. The smallest positive integer k for which G is k-colourable
is called the gdaramahea Number of G. The _chmma th. number is denoted by
Z(G) |
Examples: a 2
i
2 Ale) = |
{ KCn)=2 ° le
K(@eS
1 eo
lo k
4 g ; aH ?
What does this mean for a graph G on n vertices? Ks
AaAéAn
To prove that AG) ak we need to show:
<
e me K (and a Colouring thak weeles woth K- colours and it ~~ exper)
@) > ;

ox Ew 4 (show thek ik sett (estible to calonre the geoph with ree (Alors )

Example: Ls Il
> usner 4 Shrearchira |
6 ‘ \ 2 2 > tes, there Ss at
6.
} a Jena 6ne Ave in
, the
iS, ; J raph , #0
Xb) 22
(aye > 2 2
AL 3 a No, wv (+2 by the
We Gund 3-colercing. 2~ cols
vony above. 2
Qo we néed thr vray i) A(4) 22
colouce © Po we need this mang a
lo lous 2



### Page 4

Example: G Kk
Za |
wT x(k) = |
ala)=a
HLH) 22
Here is the general result.
a

Proposition 52.4: Let G be a subgraph of H. Then ALG) 2 ACH ) :
Greedy Colouring: Let G be a graph of order n.

e Order the vertices of G, v1, v2, ..., Un- >)

e Assign v; colour 1.

¢ Once vertices v1, v2, ..., vj have been assigned colours, where 1 < j <n, the vj;41 vertex is

assigned the smallest colour that is not assigned to any neighbour of vj+; in the set {1,2,...,v;}.
Proposition 52.5: Let G be a graph with maximum degree A. Then x(G) < A+1.
Colouring Cycles
Convide- cycles, mm” GA, whee wy OH CG) ov)
2 q
A I I
‘ TT aN a ‘! ss
4 3 2 “tg, 1 an 2
t

Caster Nn even vs n odd.
Nn even; Xx



### Page 5

Propesstion 52. 4
Lek G be a subgceeh of =H
Then 2 (6) = XCH)
Poot: Ler G be a Su bs cach of H and Supese
That H needs X(H colous ty prpels Colouc
H. Then there exist
FV) —>£1,2,--.,2¢H)}
such thee for alll x, ye ECH) F(x) # fC).
Now consider a Sulgen G of H, B,
deBnitfan of a sudgeph, ECG) SEH) and
VOGIEVCH) and 50 for every xye ECG)
We have. ECx) # FC4), by usng the co lowras
of £ applied ta the vec ttetes of G.
Az F pepecly Coloucs H and G Ss a Su dgryeh
at H | £ pepecly Colours Gt.
Se we have that
PG) 4 2X(H)
a
example
v A-4+
Vb We hae At! colours
Va Vs £234,593
Vs Vs v= V4 7?
Va > Vs -7
V2 23 Ve?



### Page 6

Proposition 52.9
lek Gr be a gmew wilh maximum
degree A. Then (4942 Ar.
ok: bet G be a gmeh of order Nn with
Max nun degree A. LA Yhe  yerttates oe
G be denoted by Vi Va, +++, Vn and sovyo se.
the Colours are, €1,2,..., d+13
We wank to show thik we can popecty Ca lour
G with Atl clus.
Suppose the vertices, are orcbered by thes r
indteses, IW Ineremalng ataer.,
* Consider y,. Assign V, the colour 1.
° Next consider Va, IF va is adjacent to vy, Oss\on
1k the colour 2. Othenntse Vi 88 Golorced
“We conbnue Colours the verbotes basek an
whether they are adjacenk te [revo ves ley
ColonceA yer Heles,
© Aer da lor etng vetictes, CV) rs V5 j, cons der
Vjel , )44 Zn-l, The yerterx vi + wi'/|
gek Color.geA a Previously used colour tf it
iS Not ad\ ~ cont to all verbclexs in EV pe YS
In parbeulac, WE assign Wel the cdlouc of the
smallec< indexed vertex thet hasn't been
useA by one of jts neighbors.
Since. Vyel has deg me. ak mest A, all of Vyrt's
Nerghbeucs are = Wy Ope V3 then we have
Spare Colour Lor Ver, Thrs g Yvacan teen Wwe coy)
Colour Vjel-
Coninue Unis al gorithm unk! il Verte are
Colored, Mate the Process will end as mn iS
finite. Hence
AGE As |
|



### Page 7

Convider- cycles, va) Cr ’ luhak % % CGn) 2
2
{ | IN 3 I A {
] y
oO, pe | LO:
Cemsiter Nn even vs. n ohh.
evens (Cn) 2 Since we bleach he Cool oncing
ak any Ver tex Cte Gmph iS Vertex tronsy'tive)
4 then its nerghbours neeA another colour and
a WherenFher atlernate. colouring the nershbours
aN Be a rrper colouring unth 2 coloucs .
Hon) > 2 Since. A an edge in Gr, Hence. XGn)od
when vy tS even
n Cbd: Not 2 coloucable but 3 Golous su fre,
ACGny=3 $F wn is odd.
a
IAN 3
—



### Page 8

Bipartite graphs
Proposition 52.7: A graph G is one-colourable if and only if it is edgeless.
Definition 52.8: A graph G is called bipartite provided it is 2-colourable.
\ a
Examples: '
2 a 2 |
a 1 2 1 ; 2
\ ?
\ ! |
f a 2 f)
\
Proposition 52.9: Trees are bipartite. +
Definition 52.10: Let n and m be positive integers. The complete bipartite graph K,,,, is a graph
whose vertices can be partitioned V = X UY such that
SZ Kie+
«lxl=n EE yls5
Za
Wilem BON
eE CK eth”,
‘ VueX, Wyey ~Y n,m) ard N\o eAge Nag be th endpomts
In x and no edge hus both ondpont,
in y .
Theorem 52.11: A graph is bipartite if and only if it does not contain any odd cycle.
(Proof omitted for this class; please take a look at pages 364 and 365 of your textbook)
We can quickly determine if a graph is 2-colourable. We can also easily determine if a graph is not
2-colourable (use Theorem 52.11). However, characterizing graphs that are 3-colourable is difficult.
Remember: this doesn’t mean find one graph that is 3-colourable. The problem being difficult means
“sive me ANY graph and decide whether or not it can be coloured with three colours” .
Homework:
e Read Chapter 9, Section 52.
e Do the following exercises: 52.2, 52.3, 52.5, 52.6, 52.7, 52.10, 52.11, 52.13, 52.14, 52.15, 52.16,
52.18.



### Page 9

Propass Hon 52.4: T reeg are Dipacts be.
Prof: (6, induchton on the Nun ber of yertiures)
Le the too colucs be cred and flue
Base Case.’ ie 1S an Sselated vertex, it ts
bipartite. . Why ©
X(K,) = [42 (A Sing le vectesc ty |-colonmble
by preposition 52.7 )
In duckten Ry pothests - Every hoee with N- vertctes
ts bi pactite,
| nduetoon Step : LA TV be a2 bree with 61 yerteres,
LeA vy be a leaF oF Te Note that v
exist by Theorem 50.7,
Consider Y= 1 -y. Synce TT! ig a tree
with 4 verraies T! fs bipac the, by The,
In Suckon hy pothests . So there. exists Aa (mper
+ we cp louring oF vv, Say with color red
ank blue. Now call the Neighbour of Von T, w.
\E ow wos colonmA blue in VT, we colour v pred,
\¢ Wo wag ColoucwA ced in Tv, we colour Vv ble
Ustag he colarcing oT! ag tT Wwitth the colous
assignmenk desctibed above for V, we found a proper
a colour ing oF TT. Hence, 1 ts brpactte.

