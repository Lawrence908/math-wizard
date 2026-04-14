# Notes_Section 8 copy

Source: `subjects/university/discrete/lectures/Notes_Section 8 copy.pdf`


## Embedded (machine-readable) text

```

MATH 223 N02


8       Lists


A list is an                                             of objects.

Notation matters! Lists are written with                                              and each element is
separated by a                .

Examples:

     (1, 2, 2)

     (1, 2, Z)

     (1, 2, (b, c))

Notice that:

     Order is significant. (1, 2, 2) is different from (2, 1, 2).

     Repetition may be allowed. (L, L, R, L) is a valid list.

The length of a list is                                                in the list.

For example, the list (3, 4, 5, Z, Q) has length five.

The empty list is the list with                                  . It is denoted by                  . It
has length                  .

Order Matters!! If a, b and c are different, the lists (a, b, c) and (b, c, a) are not the equal.

When are two lists equal? Two lists are equal if:


    


    

Example: When are the lists (a, b, c) and (x, y, z) equal?
Let’s Count! How many lists are there of a given length? It depends on:

   

   

Consider a specific case before we fully generalize. Suppose we are interested in lists of length two,
where the first element is from the set {1, 2, 3} and the second element is from the set {1, 2}. How
many lists are there?

We carefully organize our information to count these lists. Consider the following chart:




This is the setup for ordered pairs:

    Index the rows by the elements from the first set.

    Index the columns by the elements of the second set.

    Entries of the ordered pairs are determined from the row and column they occupy in the chart.

Each element from the first set needs to be paired with every element from the second set. So there
will be | {1, 2} | = 2 ordered pairs per row. In total, there are | {1, 2, 3} | · | {1, 2} | = 3 · 2 = 6 ordered
pairs in the chart.

What if we had the following sets: {1, 2, . . . , n} and {1, 2, . . . , m}, where

    the first entry of the ordered pair is from {1, 2, . . . , n}, and

    the second entry of the ordered pair is from {1, 2, . . . , m}?
For the ordered pair case, we generalize using the following theorem.

Theorem 8.2:([Multiplication Principle]) Consider two-element lists for which there are n choices
for the first element, and for each choice of the first element there are m choices for the second
element. Then the number of such lists is n · m.

This principle extends to longer lists.

Theorem:([Generalized Multiplication Principle]) Consider lists of length t where the number of
choices for each position does not depend on any choices made in earlier positions. If there are n1
choices for the first element, n2 choices for the second element, . . . , nt choices for the element in
position t, then there are n1 · n2 · . . . · nt lists in total.

Example: Consider the set of letters {a, b, c, d, e}. How many ways are there to form a three-letter
sequence, with repetitions allowed, and the sequence must contain at least one a?




Repetition versus No Repetition
When thinking about word problems, our counts will differ if repetition is allowed or not.

Suppose we want to make lists of length k from an n-element set.

(a) If repetition is allowed, then there are                                        lists.



(b) If repetition is not allowed, then there are                                         lists.



The second case is called the falling factorial. Both results are summarized in the following theorem.
Theorem 8.6: The number of lists of length k whose elements are chosen from a pool of n possible
elements is




Homework:

    Read Chapter 2, Section 8.

    Do the following exercises: 8.2, 8.3, 8.6, 8.11, 8.13, 8.14, 8.15, 8.16, 8.19.

```


## OCR (tesseract mode) -- 5 page(s)


### Page 1

MATH 223 N02
8 Lists
A list is an ordeced SEG Agence of objects.
Notation matters! Lists are written with Par ew thes < and each element is
separated bya COmmay _.
Examples:
© (1,22) fede | seeonh 2 Hird J
2122) 7, Q feek o& mbegers
6 (1.2(b0)  Cbhe> Ik ac an element
Notice that:
e Order is significant. (1, 2,2) is different from (2, 1, 2).
e Repetition may be allowed. (L, L,R, L) is a valid list.
The length of a list is pum bec of elements _ in the list.
For example, the list (3, 4,5, Z,Q) has length five.
The empty list is the list with NO emen's . It is denoted by ¢ ) . It
has length O Berg .
Order Matters!! If a, b and c are different, the lists (a,b,c) and (b,c,a) are not the equal.
When are two lists equal? Two lists are equal if:
. thes Naver We same leg tn and
«Cement corres pending posns are egal.
Example: When are the lists (a,b,c) and (a, y, z) equal?
whew a=, bay | eeZ.



### Page 2

Let’s Count! How many lists are there of a given length? It depends on:
° Ye lengyy of the let
could be the scm
0 Ob\eckR Wwe are cheers Krom ( ; 5 <
or Liflerent 9 posM:
Consider a specific case before we fully generalize. Suppose we are interested in lists of length two,
where the first element is from the set {1,2,3} and the second element is from the set {1,2}. How
many lists are there?
We carefully organize our information to count these lists. Consider the following chart:
[ a CAs bow soond sok , ! | /
Cha BE APC As] =
{ 6,0 (1,2) & Lede gskactey o/ | ’ 6
Cows \ or
z 6 v/
fom 7 6 2D Cayo Le Hey Mt
3 me, 6 wi
ac (3,) Ga eb weeny
ox
This is the setup for ordered pairs:
e Index the rows by the elements from the first set.
e Index the columns by the elements of the second set.
e Entries of the ordered pairs are determined from the row and column they occupy in the chart.
Each element from the first set needs to be paired with every element from the second set. So there
will be | {1,2} | = 2 ordered pairs per row. In total, there are | {1,2,3}|-|{1,2}| = 3-2 = 6 ordered
pairs in the chart.
What if we had the following sets: {1,2,...,n} and {1,2,...,m}, where
e the first entry of the ordered pair is from {1,2,...,n}, and
e the second entry of the ordered pair is from {1,2,...,m}?
| 2 aoe -
| 3g mm oa nl x 1 £1,2,...n3f -~yxm ordgarek AS
CO dD 3) ) P
a 21 / / (ra n m
8 3,1
n (9, | ) ( ‘) m)



### Page 3

For the ordered pair case, we generalize using the following theorem.
Theorem 8.2:({Multiplication Principle]) Consider two-element lists for which there are n choices
for the first element, and for each choice of the first element there are m choices for the second
element. Then the number of such lists is n+ m.
This principle extends to longer lists.
Theorem:((Generalized Multiplication Principle]) Consider lists of length t where the number of
choices for each position does not depend on any choices made in earlier positions. If there are n1
choices for the first element, nz choices for the second element, ..., mn; choices for the element in
position t, then there are n,-ng-...- nz lists in total.
Example: Consider the set of letters {a,b,c,d,e}. How many ways are there to form a three-letter
sequence, with repetitions allowed, and the sequence must contain at least one a?
—>
6 n nex + he ey e
Repetition versus No Repetition
When thinking about word problems, our counts will differ if repetition is allowed or not.
Suppose we want to make lists of length k from an n-element set.
K
(a) If repetition is allowed, then there are Oo...rAexk nM lists.
non n
n(a-!) (n-a) we (nk)
(b) If repetition is not allowed, then there are Oi C7 .-. eK lists.
now n-k-l =
“(tn
oy
The second case is called the falling factorial. Both results are summarized in the following theorem.



### Page 4

Theorem 8.4 [math plicatren Poract ple]
feuwmbe theorem
Proof (Dicerk Court) Lek the rm chotees Re the Pest
element be denoted buy OX Kap, KP and
Yhe m chores for the Second Clement
de note. by CY Ys, ym 3,
wrete the lists to a dock, indexing Cos by
*«; kien) and Colinas, by Wes le) om,
Y, Ya tae Ym
OL) lwpd-o6 bs yn)
v4
Xn (vnyy,) Cm yaor (Xn, Ym)
Row I Conkeatns all ists Where. Ky is the fiat
entey , fox lei4n.
Stmelarly , Colwyn oY Contam all Joly that hans. Mi
as the Second entty , 12) om
Theses are m otdered fais (es Cow, aad NY feows,
This there are mim Suh lists.
i.)
Theorem [Gepeuiteeh Multipeatrun Principle
Rewer be Then nem
Proc® (By Induction)
a) Base Pes Te | ant teQ
tel: Ese Wists of length I there. are A Chepee for the
Prat and owl, ontn, , Thee are n such Its.
t=: For |toke, of lensth ~, Thesrem €. a prewd Urs
fesalt Meantas here ace N° 1? Insts of
beng Q. WF there ane 1, Mewes f- Pick entry,
ank Da chetees far seeend entry |
GQ Inbuctron Hyp othects | Suppere that Por Its of
len, T-| Where t23 there ano. WD.)
O18. O4-|
Itsks in toba |.
@ Induckton Step i Gonsther tists of Jength ¢.
They look Ite (x) Xa,-e, Xe, Xe)
bldg
)y (Ge Kae Xe )x4 )|
reakery the Prk +21 efemmts
tagethe- wi allow for
Us te Prk count ordered
Poses , then freck dewn He
Coan.
IE there are my chowes for (x Kaye)
ant ny Choves for Xp , then Vere, ace
ce the induchnren hypotherts , M=N, Paez, Oey
Stace Cx, xa, tee Xe-1) hws lem ch +-{,
Thes there ane
MP =D Aven, tebe les,
oF lengy + a
Ex:
MeMod | (Dyrerk, Artre Rint a)
Fy the Firgte a ™ povteon
Dy ae peuteites
s 5 €& # oF tov Poe
cach entire,
y bodeh there. are 16-5225 suk Rest,
by the muhtplralten prtenale
im il a = b AE Wrest
tik bee #1 6 G2 DO by mal protrergle
as
Catt doe Le Gb, malt prroiple
| swh Ile? ty addel
lb = Ir ° ;
qoraorlb=- ¢| ¢ > 7 SIMA Aetactole
Mrthadr 2 (Wee sublnckron pxtreip Je)
We count lists skh 3 feo bay by 04,3
hen pemeve onen tha” dork conker a,
The fatal Number of kas 5$+5.S5 = as by mall peveple
The nombec of My Oe, the donk canbe a ts
4.4.4 = 64 ; hus by subhebmn percple, there.
are. las - 464 =, | such [’sts.



### Page 5

Theorem 8.6: The number of lists of length & whose elements are chosen from a pool of n possible
elements is
n* Ff roped ron tS allo we,
(n Yc .E peperten cs net allo wed,
Homework:
e Read Chapter 2, Section 8.
¢ Do the following exercises: 8.2, 8.3, 8.6, 8.11, 8.13, 8.14, 8.15, 8.16, 8.19.

