# math122formulaSheet

Source: `subjects/university/calculus2/lectures/math122formulaSheet.pdf`


## Embedded (machine-readable) text

```

Math 122 Formula Sheet                                                                                                                   2024-2025

Summation Formulae
    n                               n                                      n                                               n
    X                               X           n(n + 1)                   X              n(n + 1)(2n + 1)                 X             n2 (n + 1)2
            c = cn                         i=                                      i2 =                                           i3 =
                                                   2                                             6                                            4
     i =1                           i =1                                    i =1                                           i =1



Inverse Trigonometric Functions
                                                                                                             Z
     d                    1                                d                  1                                   dx               x 
        (arcsin x ) = √                                       (arcsec x ) = √                                    √        = arcsin      +C
     dx                 1 − x2                             dx              x x2 − 1                              a2 − x 2           a
                                                                                                             Z
     d                   −1                                d                  −1                                 dx       1        x 
        (arccos x ) = √                                       (arccsc x ) = √                                           =   arctan      +C
     dx                 1 − x2                             dx              x x2 − 1                            a2 + x 2   a          a
                                                                                                             Z
     d                  1                                  d                  −1                                   dx         1        x 
        (arctan x ) =                                         (arccot x ) =                                     √          = arcsec         +C
     dx               1 + x2                               dx               1 + x2                             x x 2 − a2     a         a


Particular Trigonometric Integrals
    Z                                                                                Z
        sec x dx = ln | sec x + tan x | + C                                               csc x dx = ln | csc x − cot x | + C


Trigonometric Identities
    sin2 x + cos2 x = 1                                               1 − cos (2x )                          sin (2x ) = 2 sin x cos x
                                                           sin2 x =
               2          2                                                2
    1 + tan x = sec x
                                                                      1 + cos (2x )
    1 + cot2 x = csc2 x                                    cos2 x =                                          cos (2x ) = cos2 x − sin2 x
                                                                           2


Taylor’s Formula
                                           f ′′ (a)            f ′′′ (a)                    f (n) (a)            f (n+1) (z )
    f (x ) = f (a) + f ′ (a)(x − a) +               (x − a)2 +           (x − a)3 + · · · +           (x − a)n +              (x − a)n+1
                                               2                  3!                           n!                 (n + 1)!


Maclaurin Series
             ∞
             X xn                   x2   x3
    ex =                =1+x +         +    + ··· ,         −∞<x <∞
             n=0
                   n!               2!   3!
               ∞
               X                x 2n+1      x3   x5
    sin x =          (−1)n              =x−    +    − ··· ,              −∞<x <∞
               n=0
                              (2n + 1)!     3!   5!
                ∞
               X          x 2n     x2   x4
    cos x =        (−1)n       =1−    +    − ··· ,                    −∞<x <∞
               n=0
                         (2n)!     2!   4!
            ∞
      1    X
         =     xn = 1 + x + x2 + x3 + · · · ,                 −1<x <1
     1−x   n=0
                         ∞
                        X         x n+1     x2   x3   x4
    ln (1 + x ) =           (−1)n       =x−    +    −    + ··· ,                   −1<x <1
                        n=0
                                  n+1       2    3    4
                         ∞
                        X         x 2n+1     x3   x5   x7
    arctan (x ) =           (−1)n        =x−    +    −    + ··· ,                    −1<x <1
                        n=0
                                  2n + 1     3    5    7


                                                                                                                                           p. 1 of 2
Math 122 Formula Sheet                                                                                                        2024-2025

Series
                             ∞
                             X                 a
    Geometric Series:              ar n−1 =       ,       −1<r <1
                             n=1
                                              1−r


                ∞
                X 1
    p-Series:              converges if p > 1 and diverges if p ≤ 1.
                n=1
                      np


                                                                  P∞
    P∞ for Divergence: If limn→∞ an ̸= 0, then
    Test                                                            n=1 an diverges.        If limn→∞ an = 0, no conclusion can be made:
      n=1 an may converge or may diverge.




    Integral Test: If an = f (n) where the function f is continuous, positive and decreasing on [1, ∞), then
                                       ∞
                                       X                                             Z ∞
                                              an converges if and only if                  f (x ) dx converges.
                                       n=1                                           1




    Comparison Test: Suppose 0 ≤ an ≤ bn .
           P∞                            P∞
     (a) If n=1 bn converges then so does n=1 an
           P∞                           P∞
     (b) If n=1 an diverges then so does n=1 bn


                                                P∞                 P∞
    Limit Comparison Test: Suppose                   n=1 an and       n=1 bn are series of positive terms. If

                                                          an
                                                    lim        = c where c > 0 and c is finite
                                                 n→∞ bn
                           P∞            P∞
    then either both        n=1 an and        n=1 bn converge or they both diverge.



                                                          P∞                         P∞
    Alternating Series Test: For the series                n=1 (−1)
                                                                      n−1
                                                                            bn (or               n
                                                                                         n=1 (−1) bn   ), if
      (i) bn > 0 for each n,
     (ii) bn+1 ≤ bn for each n, and
     (iii) limn→∞ bn = 0
    then the series converges.


                                                                    P∞                                    P∞
    Absolute convergence implies convergence: If                       n=1 |an | converges, so does            n=1 an .



                                      P∞
    Ratio Test: For the series           n=1 an :

               an+1
     (a) If lim     = L < 1 then the series is absolutely convergent.
           n→∞  an
                  an+1
     (b) If lim        = L > 1 then the series is divergent.
           n→∞     an
                  an+1
     (c) If lim        = 1 then the test fails: series may be convergent or divergent.
           n→∞     an


                                                                                                                               p. 2 of 2

```


## OCR (tesseract mode) -- 2 page(s)


### Page 1

Math 122 Formula Sheet 2024-2025
Summation Formulae
n n n n
. n(n+1) 2 n(nt+1)(2n+1) 3 W(n+1)?
doe=en Via a ae Ves
i=l i=l i=1 i=l
Inverse Trigonometric Functions
d (arcsin x) 1 d (arcsec x) 1 | x arcsin (=) +C€
— inx) = ——— — x) = ——— = = in ( —
dx V1 —x2 dx xV/x2—1 [x xe a
d -1 d -1 dx 1 x
x (arecosx) - aS apy (areescx) = xe | Paena arctan () +C
d 1 d -1 dx 1 x
a _ a _ ot NaC
ax (arctan x) = Tp ax (arccot x) = Tp | xJ@ae a arcsec (=) +
Particular Trigonometric Integrals
[scx dx = In|secx + tanx| + C [xx dx = In| csc x — cotx| + C
Trigonometric Identities
sin?x + cos*x = 1 sin?x — 1 — cos (2x) sin (2x) = 2sin x cos x
2
1+ tan?x = sec?x
1+ cos (2x
1+ cot?x = csc?x cos*x = Li eos(en) cos (2x) = cos*x — sin?x
Taylor’s Formula
fl! fl" Fn) f(n+1)
f(x) = f(a) + f’(a)(x — a) + Oe —a)+ Ox —aptet PO. —a)"+ eerie —a)rt
Maclaurin Series
wal x? x3
w= atltxt a tat —0<x<oo
n=0
oo 2n41 3 35
inx = 1p ay XL. Lg
sinx =) 1) (Qnty * 3 to , wo<x<0oo
oe 2n 2 4
_ 1p aj XX. Ee ;
cosx = )°( 1) ni 2 ata , 00 < x < 00
n=0
1 00
Toy STEER EO He, -1l<x<l
n=0
oo ntl 2 \3 yA
x x x x
In(1 = 1p — =, 242-2 4..., -1 1
n(1+x) a Ya xo atgcgto <x<
oo Qn41 3 5 yt
x x x x
arctan(x) =D (Wong =X gt eet , -l<x<l
p. 1 of 2



### Page 2

Math 122 Formula Sheet 2024-2025
Series
= a
Geometric Series: rn | 1
Year ia <r<
n=1
oo
. 1 . . .
p-Series: > — converges if p > 1 and diverges if p < 1.
ma
Test for Divergence: If lim,—o0. an 4 0, then ant an diverges. If limp— oo an = 0, no conclusion can be made:
21 an May converge or may diverge.
Integral Test: If a, = f(n) where the function f is continuous, positive and decreasing on [1, 00), then
oo oo
> an converges if and only if | f(x) dx converges.
n=1 1
Comparison Test: Suppose 0 < an < by.
(a) If 307°, by converges then so does 77° an
(b) If S7°°, a, diverges then so does 37°, by
Limit Comparison Test: Suppose ~~, a, and )7°°, b, are series of positive terms. If
lim 22 =c where c>0 and cis finite
noo by
then either both 7°, a, and )>°°, by converge or they both diverge.
Alternating Series Test: For the series > ,(—1)""1b, (or ra (-1)" bn ), if
(i) by > 0 for each n,
(ii) Baya < by for each n, and
(iii) limasoc by = 0
then the series converges.
Absolute convergence implies convergence: If )~7°, |an| converges, so does )77°, an.
Ratio Test: For the series 77°, an:
(a) If lim cal = L <1 then the series is absolutely convergent.
noo | an
. antl soe
(b) If lim || = L> 1 then the series is divergent.
n—00 | an
a
(c) If lim || = 1 then the test fails: series may be convergent or divergent.
n—00 | ap
p. 2 of 2

