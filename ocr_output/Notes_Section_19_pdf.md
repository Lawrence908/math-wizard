# Notes_Section 19_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 19_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


19     Inclusion-Exclusion
Recall that earlier in the course, we proved that for finite sets A and B of a universal set U,

                                   |A| + |B| = |A ∪ B| + |A ∩ B|.

From this, we can consider how to write the cardinality of the union of two finite sets. In particular
we have the following.

                                   |A ∪ B| = |A| + |B| − |A ∩ B|.
We can use this to also derive counts for the complement of the union (assuming U is finite).

                  |A ∩ B| = |A ∪ B| = |U| − |A ∪ B| = |U| − |A| − |B| + |A ∩ B|.

Let’s take a look at an example of each case.
Nothing is special about two finite sets. We can consider how to count the union of any finite number
of finite sets. However, the expression for the union will appear a little more convoluted. That said,
the idea remains the same: first, we add the cardinalities of the individual sets. Secondly, consider
the cardinalities of their pairwise intersections and remove them from the count. Third, add back in
the cardinalities of the triple intersections, . . ., ± the cardinality of the n finite set intersection. This
is exactly the idea behind the inclusion-exclusion formula.

We introduce some notation so that it is easier to write this out. The notation differs from your
book, but we will use it often.

Let A1 , A2 , . . ., An be finite subsets of a universal set U. We write:

    Intersections as products. For example, A1 ∩ A2 will be written as A1 A2 .

    The sum of all cardinalities of all k-tuple intersections of the A0i s, will be denoted by Sk . For
     example,

       (a) S1 = |A1 | + |A2 | + . . . + |An |,
       (b) S2 = |A1 A2 | + |A1 A3 | + . . . + |An−1 An |,
       (c) . . .
       (d) Sn = |A1 A2 A3 . . . An |.

      In general we have,




                                                               n
                                                                
      Moreover, the number of terms for each sum Sk is         k
                                                                 .

Example:
Theorem 19.1 (Inclusion-Exclusion): Let A1 , A2 , . . ., An be finite sets. Then

               |A1 ∪ A2 ∪ . . . An | = S1 − S2 + S3 − . . . + (−1)k−1 Sk + . . . + (−1)n−1 Sn .



Proof technique: Using Inclusion-Exclusion

    Classify objects as “good” or “bad”. We want to count good objects, and omit bad ones.

    Determine if you can count good objects directly. If so, use Inclusion-Exclusion.

    If counting good objects directly is not possible, count bad ones and subtract this quantity
     from the total.

Example (List-counting): Consider lists of length k from an n-set. There are nk such lists. How
many lists are there if we add the restriction that numbers {1, 2, 3, . . . , n} must appear at least once?
Derangements: Consider the set {1, 2, 3, . . . , n}. There are n! lists of length n from an n-set, with-
out repetition. From such lists, derangements are the lists where element i is not in position i for all
i ∈ {1, 2, . . . , n}.

Example:




In general, how many derangements are there when elements are from an n-set? In other words, how
many lists of length n are there where element i is not in position i for every i ∈ {1, 2, . . . , n}?
(derangements continued)




Homework:

    Read Chapter 3, Section 19.

    Do the following exercises: 19.1, 19.2, 19.4, 19.5, 19.6, 19.7, 19.8.

```


## OCR (tesseract mode) -- 13 page(s)


### Page 1

MATH 223 N02
° ° J
19 Inclusion-Exclusion l) e Moca aw S 1 aw
Recall that earlier in the course, we proved that for finite sets A and B of a universal set U/,
|A|+|B] = |AUB|+|AN BI.
From this, we can consider how to write the cardinality of the union of two finite sets. In particular
we have the following.
|AU B| = |A] + |B] -|AN Bl.
We can use this to also derive counts for the complement of the union (assuming U/ is finite).
|AN B| =|AUB|= |u| -|AUB|= |u| - |A| - |B] +|AN BI.
Let’s take a look at an example of each case. iN
Ex J A= (a,b6,d3 B= Gece
Us (abc, 4,¢,F, 4 3
Au :
G Cabe del fg
ALB Cs 53
ANE 7 C403
A\ =e ¢ iJ j
6 - ( a, t € m0)

ANB = (E53



### Page 2

Ex: Jat A-labed3 B= Gee
Us (4,0, d,¢,F 4 j
Avg - Cabo de
AUB 7 C893
ANB - Cb 3
A = Ce,f, 93
& = Cad, 43
ANB * CE 53
[ANB | = ly{-/Al -! 61 + JANB|
= 7-4 -3 + Q
= 2



### Page 3

Nothing is special about two finite sets. We can consider how to count the union of any finite number
of finite sets. However, the expression for the union will appear a little more convoluted. That said,
the idea remains the same: first, we add the cardinalities of the individual sets. Secondly, consider
the cardinalities of their pairwise intersections and remove them from the count. Third, add back in
the cardinalities of the triple intersections, ..., + the cardinality of the n finite set intersection. This
is exactly the idea behind the inclusion-exclusion formula.
We introduce some notation so that it is easier to write this out. The notation differs from your
book, but we will use it often.
Let A,, Ag, ..., An be finite subsets of a universal set U/. We write:
e Intersections as products. For example, A; M A: will be written as Aj Ap.
e The sum of all cardinalities of all k-tuple intersections of the Ajs, will be denoted by S;,. For
example,
(a) Sy = |Ai| + |Ao| +... +t |An|,
(b) Sq = |AyAg| + |A1A3] +... + |An—1Anl,
(c) ...
(d) Sn = |A,A2A3 wae An|-
In general we have,
Su mmatren, a 6l R
L : \ Ver a ess(ble ‘
Se <> [AiAian Ay | ec c Il ( seleinns
9 K ot the Ais
Moreover, the number of terms for each sum Sj, is (2).
Example:
Ow nest pax e. f



### Page 4

Suppase there are 100 sbihenk regi etereds in classes
at VIA.
3S are encolled Ww Cormier SGlepce
“30 ae enrlled in num bec theary
1 ace enrolled in belt, comp wher tence and
NUM bee theory
How many stubeyls acen't enrolled Ws coun pater
Stings nar num ber theary e
Solubesn :
Lek A, be students in Comp Sei
Le Ax be stadents in Num theory
Lee Ube all shydenke
Nobe- A.D Ax % the  serdenks emp lle in bath
We pant
IA.VAa\= \A,nAal 2 lal - [A,UAa
=fu) ~(UA[ +1Aa )-1A,MAsl
2 100-((35+30)- 9)
= 44
oe There are 44 students af VIU yh,
ae ne& enaotled in Comp Sci nec
Num Theeoy .
Ler A, Ay. An be Lute subsets oF LU,
S = JA +1A,| + 1A,l +... + [An|
Sa = LA, Aa | lA. As! ¥ . 1A, A, |
Sr =F 1A; Aig Ais -- Aire | }
Caonrher
* eA, UALU,..UAn
Sn = IA AL... An | lekén
Lek A, Aa, A. aws Ag be Eas he. subseks of
S,= 1A] * JA.\ + lAs| + /Aal
S,-/A.A,| + /AjAz| + |AiAul + |AaAg| +
| ArAa| + IAsAu|
S3= JAA As| + Ih, Aa dal + [AAs Ag] *
| Aa Az Avg
Su =|AiAaAs Au |



### Page 5

Theorem 19.1 (Inclusion-Exclusion): Let Aj, Ao, ..., An be finite sets. Then
|Ay UAgU... An| = 51 — Sp +93 —... 4+ (-1)P Sp +... + (-1)" Sh.
Proof technique: Using Inclusion-Exclusion
e Classify objects as “good” or “bad”. We want to count good objects, and omit bad ones.
e Determine if you can count good objects directly. If so, use Inclusion-Exclusion.
e If counting good objects directly is not possible, count bad ones and subtract this quantity
from the total.
Example (List-counting): Consider lists of length k from an n-set. There are n* such lists. How
many lists are there if we add the restriction that numbers {1,2,3,...,n} must appear at least once?
on nex’ exe :



### Page 6

Theorem, 14,| Clndlusten -& veluston ) *
Lem A, Ar iit, An be  Foarhe ecKs,
then
[Ai UA Ue, UAnl = 5, - Sa tSe 7 et Ci Sen tll) S,
Poa®: Let Ay Aa..cAn be Fae aks,
Lek elements o&& A,UALU...UAn be  deneted
by XX, ee Xm.
We wewk te chew that fer any elem t
in A UALU.UAn the element only
Cankibutes once fo the Count on
each —stAe.
On the let hand side, b, delri ten af
the conten ot seks, cach clement of the
unfen js  tornheA enakly ence, Sice
55 dons heuve. repenteA elements, Se fee
any x; 6A VA,U..UA, xi ts counted
exacKy ence. or the IFt hand stde-
Se foc eat x; CA, UAgU-..UAn we need
hs show Tak x; only, contethukeg once
fe the came on the ght hand side. feo,
Suppose Xi belongs to K of the Aye [Ajen
Then fic Sx: contcbken K tmes
To the count Since. x1 belong tes K
of the Ays, Neve: We dont Know which
FE the Ays and its teelevant
The aunt ex: fom Sis K whrok
Can be cenrther as CK). thes oveccounts X!.
New, Since, Xj appesco In K oF the Ais,
we need to Consider parowtse, intersectins
othe Ay, in whieh xi belongs.
Cheosiag al| pairs of sels im Aj ba whieh
Xi belonge , there Contetbete (5) tres
to the Count, Sthee the previous shep
Over CounkeA the contri bubton oF x: be
the comb, we sublbrack (%) from the
X Con tet button -
Thes coul\ over Com en Sake 50) We
Conkinue aller rains ~ as we consider
the ceak of the A folk intecsechtons
whee 32 fek
In geneca | , const dering the mhersehya n
ok A Ay we have, (¢) fF hs odd
we adh back, iF Rds even we sebhect.
So ue hoe (-(ES (S-tK),
By exercise, I7.15 we Knew
(2)-C) (D-H)... 2 CF) <9
(S)=(4) -(+(S)~, 28)
= | Chen (4) )
Theos means x: S  CounheA exactly once on the
Myht hand stde. As x pas arbthrany, thes
Store foe all x: @A4,UVALU.UAn.
Thus
[A UAaU... UA, | 2S, Sa tS3. FCI SKS,



### Page 7

Example’ Lec-A, = £',2,3,5,6 7}
Aa 6 234 67,83
Ag=tS478 7,103
A\
(\*
A, UAz VAs |
= 1A, | © lAa\ As |
~/A,A 2} - IX As | - JA aAgls [A AaAs|
=~ 6+ -(-~4-B-34 2
=10
Lea =< =6
Con veh On ce In
IA\\ \Aa\ JAa|
[ . | + (
~ (Aa\ 9 LA, As| «Aa As |) ¥lAdads



### Page 8

E xom ple » (list Coun Xing )

AG k=n (nok bab) (a!)

"IE Kaa tehoky | = instead consiles
the universal set and cemove
the UnwonbeA Ite Com the
Coun.

Lek By be the callecdton of Insts
tak don't have |as an entry »

‘lek Qa be We collection of Iiske

tek dowd have Qi as an entry.
B4)en-\*L ek be the gollectlon of Idts
that dow  hewe ‘\ AS an entry,

Lek By be the wllectwon oF Ideby

(Thode Lenk eve n ays an entry,

LeAS count) Consides

\B.\ =(n-\*

Cheosins K elements from 2/3... 0]
16a\ ~ (,-1)*

Cheasing & elements Frm £1,3,..-n3
1B; | = (n~1)*
Choosing K elements Froyvn Ea, J-LjH «3

Bn Le et)*

Cheessng A elements Foam (1,.2,3,--n-13
So, S, = 1B, \ +] Bale... +1 Bal = nlo-IE(C)-D¥

Now Cong her Ppalrwisse \n bersetttons -

\n generat BNR; ace the )rsk

thak dowd have i and sy }234) én.

So we have IB; B l= (n-2)*

In tole we hove Sa (2 (n-a)*

I, General , the number of ) - Feld

i nkersechtans Psy | esen

Sy = (2) (n-D*
Nee We a\tecnake. abing avd
subtra cking terms 2S We shee by
aver Coun Vy then under C6 6uUn
eke. ak each shep.
This a ives
16, U Ba U.,, Bn
< C9) Ca — (2) nal. (2) (n-n)¥
= 2 (-\) (2) (n -L*

Conclusion L (ter eee he Zperrs)

re GF gent {sks ak \enak once

= nk — i yP bad" bots
2 )k - (= (ay 2"! (2) (n AS |
=(a)n% 8 CCD) (o-4)
= 2 (A) (I) in-*



### Page 9

_ Lists oF length 3
Exum ple i LeA n23 K=3 ‘few, fia}
i, < € 222,22 3 232, 3a, 233, 323,332, 3333
*
Sek & Heke & length 3 where Qe
entcien in the) come From (2,33 a a3
Ba = Ou, 03,131,311, 133,313, 33), 3333
Bs = C1 112 121 al 192, ala, gal, aaa3
16, |+|Ba\ =|a3)= S, = a4
Parcwee \ptersectrans °
Bi OBa = £3333
Bi NBs = €2223
Ba Nba = Ell}
16, 0 Ra 146.0 6a | = 1BaNesl = |
Sa 75
One) 62a Ok; = os
1B. 06.) Bz | = gw
‘\BUBaU Bs l= (8)cas® - (2) (3-2 +(3) (3-97
=3(§) - 305+ O
= Al c= @ “fab” ) te
# Geud \ks = Tok l - # of ‘bad’ Itsbs
= 3°-2|
= a7- 2|
= &
The means there are 6 Insts oF length
S fem a 8 dement sek phere 2a
eleynenk From the 8 element 5e*
Op pears at leagk once.
1a3, 13a, 213, 23/1, 31a, Bal



### Page 10

Nex s example *
leA ke and n=8
Licks of length 4+ feom a 3 etemenk set
E233 Where each elenerk A ppea cs at least
Once
16, |= £2292, 9923... 3333
1B, | = (3-14 sat2]€
Same foc G3 Bz
16, | =|Bal=|as)=16 5, - 48
Parcwme \nterseetnns °
By OBa = £3333} one element
_ 1 COMM VW
Bi Bz = C a22a9 ce tose wks,
Ba N6s = E13 So Ve overcardeA
16, NG )418,:063 | =1BaNe@s! = |
Sa 78
B10 62a Ok; = ~)
1B. N60 Bz | = gw
1B, UBauBsl=(3)as’ - (2)(3-a>' +(2) (3-34
= 3g) - 30S + O
- 4S <>» ,? “hak” | be
# Greed \yaks = Tok | - # of “bod” iis
= 37-465
= 81-45
= 36
The means there awe 36 Inte of lens 4h
+ From a 8 clement sek where Cay
element’ From the S&S element 5o*
Op pears at leasgk once.



### Page 11

Derangements: Consider the set {1,2,3,...,n}. There are n! lists of length n from an n-set, with-
out repetition. From such lists, derangements are the lists where element i is not in position 7 for all
i € {1,2,...,n}.

Example:

In general, how many derangements are there when elements are from an n-set? In other words, how
many lists of length n are there where element i is not in position 7 for every 7 € {1,2,...,n}?



### Page 12

Whit are we num bec et devany, ements oF £123)
(ne repettren)
= Ss 312 a3/ 2
£1,234 —_
, y ae ce wey, 4

2 32 Y | 3 4 | 2 “ry 1 4&3

2 4 2a B 3 4 a! 4H 3 1%

2 1 438 2 | 4 2 t & A\

3 3 S

We pall ose induscen erichaston by counting

thre looks we don * wane ank sur 6 Hat

them fom the behul.

The geond bokel of the Imtx ok an

n MAewrene sek Where leks howe no repediher

is ol
Lets pow Coun the “bad” lists

The, have enbtes that makh thelr
rn dox ;

e Le B, be the set of liter fF length n
Where, enites are Frm an n set, ro
repel bran ank | S&S MH positeor |

- LAR, be tre set of lotr Ff lenshh vn
Where enttes are From arn on sek, ro
repeki tren ang a 'S hn positron L

REALE since we usd Ack 3

Vn genera , \B, \ rs Whe num ber ot

licks oF length rh with A Mm positron A
a At den

Se
postive
Na
ND spaces
Se there aw n-| athe Spaces hy ll with
n-| num bers Foo Cha... n3~és3 PY)
There Ace (n-l) ! arrmang em tn Ss by
mol tp beubron poraap le
a\ Ocke aS

Now CNS Ags (ais wie. in tecae.cHons

Whik deen Mats coves pond we

OS an exam le ° Cony Aer GB, (1 Ba.

The 15 the se& o& Isty where |

oO In pos \ Hon | ond an TS Sn positten a.

They lok like 1&2  _— _ . _ all

Coun pleaten .

The nuw bec ow Wey Yo comple te the.

liste is (n-2)} Since pre femorved

ank 2 Gon the set and we aren't
allowing cepettion , and Insts care
ak leng dh Yn,

Oe,

S22 2180 1-03) (n-ayl TE?

poe de Rerk \cues the Issts
Bar in all poss ble otter Lsxing
way 5 TWwe en Wes,

or reiple (oc 3-Pold) intersections we have
where

53-2. 16, NB 06.1 =(3)(n-3)! veien

Sk = (2 Cn-k)!

Thes YS Wwe coun 1 of the nam ber

ot K-BIA twderseckons where -k& entnes

are Fixed tk, thels Correspon ding

pestdtens ank then com plete. the
\y Itsts in oll possible WAYS.
4YeKESy,
Now we have’
|B,0B.U...UB.| <0) G19) - (2) (ma)! + (aY(n-n)!
To Bak tne # ok got [pede (meaning the
Number of deran gemen & )
HE Lecampemente = n! —16,UB.0.., UR: |
al-[()(m-D) -(Dlv-ad! +2 Mand! |
(nl - (A) (H-! + (Dn ad! Cond!

= L q

2 CI)(2)(n-k)!
n |

= ke Ne ° a)
~ 2.6) “KMnek) (n-xy]

-S Cn* ob
K=9 k}
~n Sey _L

Kz0 kK!
n (-1)*
= | =
"SEI
Foc n=a3 k23
Nera n semente (Prom ane her perspective)

Cons tdver dere ng em on FS oF the elements
€1,2,33; M Za ning Jroky ot lens th 3,
no repet\ Hon avA element j ts not
WA Pesitto n j for [S343

8 = las, 1323 2,06.= (1a3 §
B= 4a3,3a13 Bing 123 3
6, = 123, a 3 B,nbe 6 1a3.3

So
3!-] Ie «léal + [65|] +) 1B,0Bal +1865 [+18.065 1)

Oe et

(7) (3-1)! (3) (3-2)!
— 16, NBM Bs |
“$_M_IE_Ea
63) (3-3),
= 3l_ (7) (3-0! « (3) (3-2)! - (3) (3-3)!
=€-6 +3 -|
=-2
_~
There ace 2 derans ements |
They oe 231, 319.



### Page 13

(derangements continued)
Homework:
e Read Chapter 3, Section 19.
e Do the following exercises: 19.1, 19.2, 19.4, 19.5, 19.6, 19.7, 19.8.

