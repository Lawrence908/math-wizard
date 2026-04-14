# Notes_Section 17_pdf

Source: `subjects/university/discrete/lectures/Notes_Section 17_pdf.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


17      Binomial Coefficients
Main goal is to answer the question: How many subsets of size k does an n-element set have?
                                                                                      n
                                                                                       
Definition 17.1 (Binomial Coefficient) Let n, k ∈ N = {0, 1, 2, . . .}. The symbol    k
                                                                                           denotes the
number of k-element subsets of an n-element set.
        n
        
Note:   k
            is read as n choose k.

Ultimately, we want to build our way up to the Binomial Theorem:

Let n ∈ N, then
                                                n  
                                           n
                                               X   n n−k k
                                     (x + y) =       x y .
                                               k=0
                                                   k
Example: Consider subsets of a five element set. Let’s look at each case one-by-one, in a systematic
way.
Important observations:

    For all n ∈ N, n0 = 1.
                      



    For all n ∈ Z+ = {1, 2, 3, . . .},   n
                                              
                                          1
                                                  = n.



    If k < 0 or k > n, then     n
                                  
                                 k
                                      = 0.




Proposition 17.5: Let n be an integer with n ≥ 2. Then
                                                                  n−1
                                 n                                  X
                                    = 1 + 2 + 3 + . . . + (n − 1) =     k.
                                 2                                  k=1




Proposition 17.7: Let n, k ∈ N with 0 ≤ k ≤ n. Then
                                                 
                                        n        n
                                           =         .
                                        k      n−k




Theorem 17.8: Let n ∈ N, then
                                                     n  
                                                    X
                                                     n  n n−k k
                                          (x + y) =       x y .
                                                    k=0
                                                        k




Proposition 17.10 (Pascal’s Identity): Let n, k be integers with 0 < k < n. Then
                                                     
                                n       n−1          n−1
                                    =           +           .
                                k       k−1            k



                                             n
                                              
Proposition 17.12 (Formula for               k
                                               ): Let n and k be integers with 0 ≤ k ≤ n. Then
                                                   
                                                   n        n!
                                                      =            .
                                                   k    k!(n − k)!
Counting Lattice Paths
Consider a 9 × 9 grid. Suppose we want to determine the number of ways to get from the bottom
left corner to the top right corner by only moving one unit up (vertically) at a time or one unit right
at a time. In how many ways can this be done?


                               11

                               10

                                9

                                8

                                7

                                6

                                5

                                4

                                3

                                2

                                1

                                0
                          −1        0   1   2   3   4   5   6   7   8   9   10   11
                               −1


Solution:
Let’s take one more look at the Binomial Theorem.

Theorem 17.8: Let n ∈ N, then
                                                n  
                                            n
                                               X   n n−k k
                                     (x + y) =       x y .
                                               k=0
                                                   k




Exercise 17.12. Look down the middle column of Pascal’s triangle. Notice that, except for the very
top 1, all these numbers are even. Why?




Homework:

    Read Chapter 3, Section 17.

    Do the following exercises: 17.6, 17.7, 17.10, 17.11, 17.12, 17.14, 17.15, 17.16, 17.19, 17.20.

```


## OCR (tesseract mode) -- 11 page(s)


### Page 1

MATH 223 N02
17 Binomial Coefficients
Main goal is to answer the question: How many subsets of size k does an n-element set have?
Definition 17.1 (Binomial Coefficient) Let n,k € N = {0,1,2,...}. The symbol ('?) denotes the
number of k-element subsets of an n-element set.
Note: (”) is read as n choose k.
Ultimately, we want to build our way up to the Binomial Theorem:
Let n € N, then
n_ ~ n n—k, k
(x+y) > ( ‘) ety”,
k=0
Example: Consider subsets of a five element set. Let’s look at each case one-by-one, in a systematic
way.
Lek S20i,2,3,453 Here r= 5



### Page 2

. Lek S=0,2,3,4, 53 Here 9 28 . . . . . . . . .
0 (Sa |S atl cheer coe

from S.(in gene) (2)=1) , |
. . elemerst- Room? S There are 5 Wags C1} fa Joke
yma Den
Ket (8) -10 # ways to choose Ro
. Clement, Len S. there we 10 wos noe
K3 (8) 210 oF nye be cheeme 3 me
. . . al hs Eno yn S. Thee we 10 veys . .
there te | colreapendence behveon CS) and (%) tn being
. . 6k | corn plewmenkS (Lay £> £34.53) . . . .
ty CaS

K=a4 (3)=5 He oe Wry & Vo choose. ’

oe, wlemerts « Prom S. there are S ways. ——
omen fe. Prom SS, There te | nay Aare



### Page 3

Important observations:
e For alln EN, (5) =1.
e For alln € Z* = {1,2,3,...}, (") =n.
elfk<0ork>n, then (2) =0.
Proposition 17.5: Let n be an integer with n > 2. Then
n n-1
(!) =1424+34...4(n-1)= Sok.
k=1 E
Proposition 17.7: Let n,k © N with 0 <k<n. Then
n\ n
k) \n-k}
Theorem 17.8: Let n € N, then
(+= So ("ory
k=0
Proposition 17.10 (Pascal’s Identity): Let n,k be integers with 0 < k <n. Then
n\  (n-1 4 n—-1
k}) \k-1 kop)
Proposition 17.12 (Formula for (2): Let n and k be integers with 0 < k <n. Then
n\ n!
kk) RM(n—k)V



### Page 4

Paapost tte 750
. . Lek in be an. Integer with 922. When : ae
n=l
. . (2) = )eaedetla-l = 2k . . . .
AAA ee
nT
. . LHS. . Ros... Ce
Prost Leb a be on tabeger with =A,
| Quzeton How wa two element subset
ace. Wnere vam an n-elementk sf?
EMS: b defini Hon (2) counts, the number, . .
6 tee clement su brets From an. n-clement
RUS: Consider commen de element sabets
ak Cla... ,n3 by list, the sabsets in
pews by the Smallest element
Rew Blement [36 pated with ench
a =l Onescen for the ster Clement
hence there are nel subsets of earhsnality, |
where 1 tg. the . smallesé element.
Row ds Flement 2  peteek with each
heme Geom S\i1,a3, there ace
N-2 elements tn S\E,23 82 there are
Ae subsoke 08 Size Qo whee 2m...
— Bow): Element) rs paired with enh element
38a from SN ELG Ji. Chere ore
n-) cements ™ éN (1, 2,133 50
there are nd subsets oF sted where,
ts the, smallee’ element
ln BRL, be the adbbitton - prmmaple, We lwe
Ve dtunen-| 2 SK Subecks of stze 2 Pam a clement
sek. el
We commeb the fin -elemerk subsets oF an
needle gek jn two ways hence
(2) ek



### Page 5

| Propositon 177. Ce re
Lek UKEN with OFKE0 ee
then (CR) = Gre) ee
Poo: Le na, KEN witty OFkE0,

Qurecdvon : How weny K cAemmenk subsek are thee of
aw n- demerfe sok © . . . . . . . .
. ERS: By dation /. (2) v5 Extocle, Counking He.

Num ber a O&K element subseks fre an

— needement. see
BAS! Consiber the subsets  stze K fron
an pchemen sk, S.

Cor eau subsek 6 srze kK, A, there ire ©
nek aements fer S which are nok MAL

Jels calf the subset A whieh contains the
ak demmts not WA, Be
(As thy ie He for coh subset of sleek,
— there Sa one-to-one Corres pendence a
— pekween the sutieds of the size X anh
the subceks Slee nk. ee
Hence the count en Thre number of
— subseks of stze K avh the numbe of
— Subseks oF stew A-K iy the Same,
; Thus, the gGves a. Counk of (nee) subsehg
oN size Ke, ee
We corked the subsehs o& size k Caman
n-Aement- sek Ww . Pwo Wey § , . . . . .

A . re

Co, (2) 2 Gr) 7 re



### Page 6

— Exumpre (Dropasstion ZI
Lek. NAC 83,453 0 we war be rehete
“4\RAF
So BS (2 » HEC!) a
© Saik | Ape Whee Wey) we nak te Constrck the
BZ clement subrely Pan a S A seb using |
dhe Iedemerk subsers freon a Yelomenk xt ah
the 3 ements. subsehs Pro, a 4 element god
Be 6,233 Be Be
Conshdec the subseks € Size 3 Com A. uhych
A have . the Clement 5 re
— @ dokk hove the clmetS 0
(1) \e S 1s: included We, need yup Bu rA the. . . .
BEY 83,43 and we mly need 2 ekemenis
(in all possible Wag 5) Swe SF to wm the subset
(Thr | bs. by Cf) 26 thee. awe, 6 subselg oF
Sizes fo A wth 5 as. 4 nurkee
re en 9 os eS
. . . . . . . . . el Ys > {| 4,5 3 . .
. . . . . . . . . £2,33 > 113,57 . . .
CO Ea FS PEA AGI
BH RR HSS
Together, These Counts. give (4 (4) (3): 16 |
subsets of Size 3 From a S- elemenT set
(2): # ar ways bo dhoose 3 Aen whi Lrom
teil gk Be
en oa)
(2 bus, 33,01,8, 43, 61,253, C1, 343.013, $3,014,550 |
| B8693,55 684,83, 654583
. (4)< (C23 €1,33, 1,43, (33, £3, 43, (3,433 | |
4 2
(4) - €01,2,3), (1,3, 4,13, 43, C2, 3,433



### Page 7

Age VTIO Baas Way)
Lek n,K he integers wih OfLKEN,
Pace 7” i” . eyes ote peken ——
© Quuesivon® How nang K element subseks of
an A-element. sek ace. there & CB
LYS: Cy den cron (2) counks the. number a
KK -clemenS © subsets of ann...
— elemendS sek Be
BUS: Consider one of the elements of
. the n-eleynen get C18, 03 to be. . . .
* Spece| Les call the Speci | element
on. We will cunt the sudsebs of
_ size K with niank the subsets of size -
KR utthead nn. The, sam of these comts
will sive the. fehl number of subsels
ok SE Ke BO
IE we include “y” yy the subset we
neck tO Il the peak o€ the subset
nt clemen’s from (1a end There
ace nel elements in. this sek and ve
need to cheese Kl oF them.
© By deBathton, the aumber of wars fo
Qa years tre subseks which include n
emg se Oe Ce
AD. (rei), re a,
IF we dork tnplube "nh" then ve need
— elemenks from (r-U-element sete
Qe ne 'd, By deBniSton the yumber
eK ways 0  dhoesing K elements fem. —
an (n-l\- element sek is (%/) SC
; \n taka b, the ak Mitten por ciple, . we. . ; .
_ have (p21) + (%) Kelemen’ subsekg of
- an on element sek, ; ; ; ; ; ; ; ; .
” We Lounkeé the K- element subsets gf
an. n-tlemenk sek in two VRE
So :
PAYS lpi Tae Ce



### Page 8

Proposition 1712 (Foomala for (RY)
Lek ns K be tateges WK OfKen
then (2) = ph
kh (n-k)!
Poot Leb nk be integers with Ofken
Queatts n! Haw navy K-element’ subsets

0k. an nblement sek are thee
LHS: By deRniston (2) rs counbigg the
— bubseks ef stze K film Gn deelemen
BAYS: Coxe, K-element repettWen fee.

Sets , witty entres from an p-temenk
— seky and two Its ace eguivalen -F a
—  heg share the same elements,
There ace (ne Insts with K-elements
— frenn an n-clemen® sek pity no
pepe
— Fartneemone the number af Gpivalence
. classes, (accounting. far the, Fact Tho Tne
Iisks are = cemsidereA egurvalent if they

share the Same ekmens) is )
Thee One 8 (ne 0)la-D(n-@. (n-(ken)) (x)!
RRL (ek)

= pn!

Co KU(n-k)) re
-) We counted K-clemen- subseks oF an
—  relement sok in two ways, 50 0 |.
CC SK adledl a)



### Page 9

Counting Lattice Paths
Consider a 9 x 9 grid. Suppose we want to determine the number of ways to get from the bottom
left corner to the top right corner by only moving one unit up (vertically) at a time or one unit right
at a time. In how many ways can this be done?
u
10
s|| -
| ms
6
:) TS
| A
3 —
fi)
1 |__|
-1 "hd 1 2 3 4 5 6 7 8 gG to it
-1
Solution: (2,4, 6,8 1012 [ub [£183 (18) says
Pu RvR UR vVRYURURYVRURE
i a 7 SA TO 0
We hoe a Int of lengih IS Eau envy s U (up) ot
A (cape) ana we rote, A of each jeter
Le
How many este oF 71 Us and q Rss:
SpectGy the. Ys and the cedt Ace | tes be R's Cheese.
{Fhe paslins £ theltd b& USs thes corregrade be
ChaesMs Subsets of Size 4 frm an |¥ element set,
Ie 13!
t \ | fs ) >
. ny Hay, Ww a Ul por fe Ways fr (4 7 ry
\allvce paths Fron the boltom left to dhe bop Cayht



### Page 10

Let’s take one more look at the Binomial Theorem.
Theorem 17.8: Let n € N, then ———— >
(e@+y)"= S @ ar kyk,
k=0 k
Lee A=1,9,3} Subelg RA By Sireag. feplue Ox
® 1-37
ee {43 660 Xm x fo groupe
fe 0 pos (a3 coo yx be hew
1 a 3 (33 Gt Oo K Y KITS wan ys
€ 1,23 oo \ <7, 7
3 vx
(1,3 | \o a 3
69,33 1! xe?
1,2, man Y973 +1
(x wy) es (x + yx + Wary):
= x
=XX% t xXy + Xyix exyy + yor * pay + YR Yry
_—(3) 2.0 2\ a1 , i) ; >
=(3)x¥ + (?)x*y + C3)x'y + (2) x?
= |x? + Sx*y + 3xy? « 13
Exercise 17.12. Look down the middle column of Pascal’s triangle. Notice that, except for the very
top 1, all these numbers are even. Why?
(4) 08, G3
When inking ok the counbs y these are subsechy (\, 35 63,43
Whose, complements have the sme stZe. Thus thes C143 2,33
Are i
(* reA bs enh other and «co There mug
be an even num ber ae these su bsefe
Homework:
e Read Chapter 3, Section 17.
e Do the following exercises: 17.6, 17.7, 17.10, 17.11, 17.12, 17.14, 17.15, 17.16, 17.19, 17.20.



### Page 11

. Pro: \We ULe A ca, 6 (rea teorter \ argument . be show .
tak the eC hank sthe expand te the
Ryle hand side Be
, no
. . — Coralher! xey) = Candle ey Dx ry), (x €y)
At ec, skep In the yrltip leer a, ve cheese.
xX a Y fer each teem 2 the Expanste ny
. thece. are two. OhertLcr and. we Take. them. yn .
.  Syerq . Weng. possible. . oo, re
Thus Wwe aan thnk of His as cons frveting
teste ok length Nn, in tehms . of where the. y's
bre Si timbeh, Nelo, the lists will be completed |
wily x's In the fematains flesfons thug we
Can pelate the buck _ choosing ferthens foc
the.’ in, the n-edement. Its
— Gnsrer subseks at | an n-demenk set of size kK
These wr ll be the Ke postttens in the ts &
. fac the ys - Choos'ay KK” posttons for the ys .
ta all (rssble way s gives (2) teoms. (nsthe 2.
the expan ston wWhidh | we eee tegethcr as
Nike we hove of unwie we are cheamc Kyi tn the
lige Bley Y (tre ree ae x's) | ° Ky re
— Thes, eveall XK, 0£K20 we have
4)
heh 3 emectly Yhe ra@ht herd side of
the Gin eX panSton : a

