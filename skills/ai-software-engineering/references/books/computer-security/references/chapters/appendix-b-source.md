# Some Aspects of Number Theory

<!-- PDF_PAGE: 1306 -->

# PDF p. 1306

Appendix B: Some Aspects of
Number Theory
         B.1 Prime and Relatively Prime Numbers

              Divisors
              Prime Numbers
              Relatively Prime Numbers
         B.2 Modular Arithmetic

               Modular Arithmetic Operations
               Inverses
         B.3 Fermat’s and Euler’s Theorems

                  1. Fermat’s Theorem
                  2. Euler’s Totient Function
                  3. Euler’s Theorem
This appendix provides some background on number theory concepts
referenced in this text.




                             Page 1306 of 1641

[Original PDF p. 1306 — check-p1306 no Drive](https://drive.google.com/file/d/1WSqUpmHdyw4v8P_M4s37kBlYY90xOk0r/view?usp=drivesdk) `Imagens/computer-security/check-p1306.png`

<!-- PDF_PAGE: 1307 -->

# PDF p. 1307

B.1 Prime and Relatively Prime
Numbers
In this section, unless otherwise noted, we deal only with nonnegative integers.
The use of negative integers would introduce no essential differences.




                                Page 1307 of 1641

[Original PDF p. 1307 — check-p1307 no Drive](https://drive.google.com/file/d/1Omz0V8pPVWLYtzxhIwcE3u1fszfbAIXO/view?usp=drivesdk) `Imagens/computer-security/check-p1307.png`

<!-- PDF_PAGE: 1308 -->

# PDF p. 1308

## Divisors

We say that divides a if for some m , where a , b , and m are integers. That is, b divides a if there is no remainder on division. The notation is commonly used to mean b divides a . Also, if we say that b is a divisor of a . For example, the positive divisors of 24 are 1, 2, 3, 4, 6, 8, 12, and 24.

The following relations hold:

- If then
- If and then
- Any divides 0.
- If and then for arbitrary integers m and n .

To see this last point, note that

1. If then g is of the form for some integer
2. If then h is of the form for some integer

So,

```
mg + nh = mbg ₁ + nbh 1 =b × (mg , + nh 1)
```

and therefore b divides

<!-- PDF_PAGE: 1309 -->

# PDF p. 1309

Prime Numbers

An integer     is a prime number if its only divisors are and        Prime
numbers play a critical role in number theory, and in the algorithms discussed in
Chapter 21.

Any integer      can be factored in a unique way as



where                 are prime numbers, and where each        is a positive integer.
For example,             and

It is useful to cast this in another way. If P is the set of all prime numbers, then
any positive integer can be written uniquely in the following form:




The right-hand side is the product over all possible prime numbers p; for any
particular value of a, most of the exponents will be 0.

The value of any given positive integer can be specified by simply listing all the
nonzero exponents in the foregoing formulation. Thus, the integer 12 is
represented by              and the integer 18 is represented by
Multiplication of two numbers is equivalent to adding the corresponding
exponents:



What does it mean, in terms of these prime factors, to say that    Any integer
of the form can be divided only by an integer that is of a lesser or equal
power of the same prime number, with          Thus, we can say




                                  Page 1309 of 1641

### Verified original source excerpt

**Prime power factorization**

$$a=\prod_{p\in P}p^{a_p},\qquad a_p\ge 0.$$

### Visual source notes

The prime-factorization notation writes an integer as a product of prime powers with nonnegative exponents.

[Original PDF p. 1309 — asset-p1309-01 no Drive](https://drive.google.com/file/d/1CGkYQwKM00_GWdJh4KzVeGUGdzY-Usmx/view?usp=drivesdk) `Imagens/computer-security/asset-p1309-01.png` · [Original PDF p. 1309 — check-p1309 no Drive](https://drive.google.com/file/d/1E1qcpKiaf_4rLY0SGnU6Go4Vr0k2_5cx/view?usp=drivesdk) `Imagens/computer-security/check-p1309.png`

<!-- PDF_PAGE: 1310 -->

# PDF p. 1310

Relatively Prime Numbers
We will use the notation gcd(a, b) to mean the greatest common divisor of a
and b. The positive integer c is said to be the greatest common divisor of a and
b if

   1. c is a divisor of a and of b;
   2. any divisor of a and b is a divisor of c.

An equivalent definition is the following:



Because we require that the greatest common divisor be positive,
                                                     In
general,                          For example,
Also, because all nonzero integers divide 0, we have

It is easy to determine the greatest common divisor of two positive integers if
we express each integer as the product of primes. For
example,

In general,




Determining the prime factors of a large number is no easy task, so the
preceding relationship does not directly lead to a way of calculating the greatest
common divisor.

The integers a and b are relatively prime if they have no prime factors in
common; that is, if their only common factor is 1. This is equivalent to saying
that a and b are relatively prime if              For example, 8 and 15 are
relatively prime because the divisors of 8 are 1, 2, 4, and 8, and the divisors of
15 are 1, 3, 5, and 15, so 1 is the only number on both lists.




                                 Page 1310 of 1641

### Verified original source excerpt

**Greatest common divisor**

$$k=\gcd(a,b)\implies k_p=\min(a_p,b_p)\quad\text{for all }p.$$

### Visual source notes

The GCD relation chooses the minimum of the two prime exponents.

[Original PDF p. 1310 — asset-p1310-01 no Drive](https://drive.google.com/file/d/1mqB2HZz5pfi4iNP4cmKoFDN30sh5Qbyq/view?usp=drivesdk) `Imagens/computer-security/asset-p1310-01.png` · [Original PDF p. 1310 — check-p1310 no Drive](https://drive.google.com/file/d/16vsfcZ-HNwoG57A31TGg28b6Lltq6D_P/view?usp=drivesdk) `Imagens/computer-security/check-p1310.png`

<!-- PDF_PAGE: 1311 -->

# PDF p. 1311

## B.2 Modular Arithmetic

Given any positive integer n and any nonnegative integer a , if we divide a by n , we get an integer quotient q and an integer remainder r that obey the following relationship:

where is the largest integer less than or equal to x .

Figure B.1 demonstrates that, given a and positive n , it is always possible to find q and r that satisfy the preceding relationship. Represent the integers on the number line; a will fall somewhere on that line (positive a is shown, a similar demonstration can be made for negative a ). Starting at 0, proceed to n , 2 n , up to qn such that and The distance from qn to a is r , and we have found the unique values of q and r . The remainder r is often referred to as a residue.

Figure B.1 The Relationship



- (a) General relationship: The number line is marked with the following. At the left end: 0, n, 2 n, 3 n. At the right end: q n, a, and (q plus 1) n. The interval from q n to (q plus 1) n, is marked n using a curly bracket. The interval from q n to a is marked r using a curly bracket. (b) Example: 70 equals (4 multiplied by 15) plus 10: The number line is marked from left to right with the following: 0, 15, 30, 45, 60, 70, and 75. Where 30 equals 2 multiplied by 15, 45 equals 3 multiplied by 15, 60 equals 4 multiplied by 15, and 75 equals 5 multiplied by 15. The interval from 60 to 75 is marked 15 using a curly bracket. The interval from 60 to 70 is marked 10 using a curly bracket.

### Visual source notes

The number line explains quotient and remainder and illustrates 70 = 4 × 15 + 10.

[Original PDF p. 1311 — asset-p1311-01 no Drive](https://drive.google.com/file/d/1BpmLiPSYipQ3EF6eFjG07Kc28hexyexr/view?usp=drivesdk) `Imagens/computer-security/asset-p1311-01.png` · [Original PDF p. 1311 — check-p1311 no Drive](https://drive.google.com/file/d/1VY8h1J6XSQTf-nzInwDZ4E0L4_I0quYq/view?usp=drivesdk) `Imagens/computer-security/check-p1311.png`

<!-- PDF_PAGE: 1312 -->

# PDF p. 1312

If a is an integer and n is a positive integer, we define a mod n to be the
remainder when a is divided by n. Thus, for any integer a, we can always write



Two integers a and b are said to be congruent modulo n,
if                      This is written         For example,
and                Note that if           then

The modulo operator has the following properties:




   4.

To demonstrate the first point, if        then            for some k. So, we
can write          Therefore,             (remainder when        is divided by
n) = (remainder when b is divided by n)           . The remaining points are
as easily proved.




                               Page 1312 of 1641

### Verified original source excerpt

**Number decomposition**

$$a=\lfloor a/n\rfloor\times n+(a\bmod n).$$

### Visual source notes

The modular arithmetic identity decomposes a into a multiple of n and its remainder.

[Original PDF p. 1312 — asset-p1312-01 no Drive](https://drive.google.com/file/d/1BY9mVzqyzcQPJAG9NStq2-q62p4ia_o0/view?usp=drivesdk) `Imagens/computer-security/asset-p1312-01.png` · [Original PDF p. 1312 — check-p1312 no Drive](https://drive.google.com/file/d/1H5JomREydDuHnth7rDafRqevMUSnOhhj/view?usp=drivesdk) `Imagens/computer-security/check-p1312.png`

<!-- PDF_PAGE: 1313 -->

# PDF p. 1313

Modular Arithmetic Operations

The (mod n) operator maps all integers into the set of integers
This suggests the question: Can we perform arithmetic operations within the
confines of this set? It turns out that we can; the technique is known as modular
arithmetic.

Modular arithmetic exhibits the following properties:

                 1.
                 2.
                 3.

We demonstrate the first property. Define               and
Then, we can write           for some integer j, and           for some integer
k. Then,




The remaining properties are as easily proved.




                                Page 1313 of 1641

### Verified original source excerpt

**Addition modulo n**

$$
\begin{aligned}
(a+b)\bmod n
&=(r_a+jn+r_b+kn)\bmod n \\
&=(r_a+r_b+(k+j)n)\bmod n \\
&=(r_a+r_b)\bmod n \\
&=[(a\bmod n)+(b\bmod n)]\bmod n.
\end{aligned}
$$

### Visual source notes

The proof rewrites addition using remainders before reducing the sum modulo n.

The source repeats the modular addition proof figure.

[Original PDF p. 1313 — asset-p1313-01 no Drive](https://drive.google.com/file/d/18cIZ06ULSDYhP_C4n5A2vpXkCxyLBiQe/view?usp=drivesdk) `Imagens/computer-security/asset-p1313-01.png` · [Original PDF p. 1313 — asset-p1313-02 no Drive](https://drive.google.com/file/d/1QMSS-ZE8AtD29jzcDciMluYpZhZNzyV5/view?usp=drivesdk) `Imagens/computer-security/asset-p1313-02.png` · [Original PDF p. 1313 — check-p1313 no Drive](https://drive.google.com/file/d/1zeAJRDJ25aULYlfm1dKCmPAhIL1_9gha/view?usp=drivesdk) `Imagens/computer-security/check-p1313.png`

<!-- PDF_PAGE: 1314 -->

# PDF p. 1314

Inverses

As in ordinary arithmetic, we can write the following:

(B.1)




For example,                            implies that              Equation (B.1)
is consistent with the existence of an additive inverse. Adding the additive
inverse of a to both sides of Equation (B.1), we have




However, the following statement is true only with the attached condition:

(B.2)




Similar to the case of Equation (B.1), we can say that Equation (B.2) is
consistent with the existence of a multiplicative inverse. Applying the
multiplicative inverse of a to both sides of Equation (B.2), we have




The proof that we must add the condition in Equation (B.2) is beyond the scope
of this text, but is explored in [STAL20a].




                                Page 1314 of 1641

### Verified original source excerpt

**Cancellation in modular arithmetic**

Additive:
$$((-a)+a+b)\equiv((-a)+a+c)\pmod n,\qquad b\equiv c\pmod n.$$

Multiplicative:
If \(ab\equiv ac\pmod n\) and \(a\) is relatively prime to \(n\), multiplying by \(a^{-1}\) gives \(b\equiv c\pmod n\).

### Visual source notes

The modular proof applies the additive inverse to both sides of the congruence.

The original inset identifies the condition needed for modular cancellation.

The proof cancels the multiplicative factor using its inverse modulo n.

[Original PDF p. 1314 — asset-p1314-01 no Drive](https://drive.google.com/file/d/1Sd757SrdUEfUesjgUCgYfsnW5u679OOg/view?usp=drivesdk) `Imagens/computer-security/asset-p1314-01.png` · [Original PDF p. 1314 — asset-p1314-02 no Drive](https://drive.google.com/file/d/1jUjSu-xnQpE9CD8ve_kgvDxVFEWqNV9S/view?usp=drivesdk) `Imagens/computer-security/asset-p1314-02.png` · [Original PDF p. 1314 — asset-p1314-03 no Drive](https://drive.google.com/file/d/1fUNJLyxx8gYnwBv_aHoqWW2ijazsqhqN/view?usp=drivesdk) `Imagens/computer-security/asset-p1314-03.png` · [Original PDF p. 1314 — check-p1314 no Drive](https://drive.google.com/file/d/1M6r8hVEdjEYgaoubzITK8LTcbfqlQoyx/view?usp=drivesdk) `Imagens/computer-security/check-p1314.png`

<!-- PDF_PAGE: 1315 -->

# PDF p. 1315

B.3 Fermat’s and Euler’s Theorems
Two theorems that play important roles in public-key cryptography are
Fermat’s theorem and Euler’s theorem.




                              Page 1315 of 1641

[Original PDF p. 1315 — check-p1315 no Drive](https://drive.google.com/file/d/1-9E8icNUuwEFVle0o3t6NN3uZH-piPd5/view?usp=drivesdk) `Imagens/computer-security/check-p1315.png`

<!-- PDF_PAGE: 1316 -->

# PDF p. 1316

Fermat’s Theorem

Fermat’s theorem states the following: If p is prime and a is a positive integer
not divisible by p, then

(B.3)


Proof: Consider the set of positive integers less than
                                and multiply each element by a, modulo p, to get
the set
None of the elements of X is equal to zero because p does not divide a.
Furthermore, no two of the integers in X are equal. To see this, assume that
                             where                              Because a is
relatively prime to p, we can eliminate a from both sides of the equation [see
Equation (B.2)], resulting in                           This last equality is
impossible because both j and k are positive integers less than p. Therefore, we
know the         elements of X are all positive integers, with no two elements
equal. We can conclude the X consists of the set of integers
                        in some order. Multiplying the numbers in both sets
and taking the result mod p yields




We can cancel the (p- 1)! term because it is relatively prime to p [see Equation
(B.2)]. This yields Equation (B.3).


                𝑎     =              7, 𝑝 = 19
               72     =           49 ≡ 11 (mod 19)
               74     ≡           121 ≡ 7 (mod 19)
               78     ≡           49 ≡ 11 (mod 19)
               716    ≡           121 ≡ 7 (mod 19)
              𝑎𝑝−1    =   7 = 7 × 72 ≡ 7 × 11 ≡ 1 (mod 19)
                           18  16


An alternative form of Fermat’s theorem is also useful: If p is prime and a is a
positive integer, then

(B.4)


                                 Page 1316 of 1641

### Verified original source excerpt

**Product used in the Fermat proof**

$$a\times 2a\times\cdots\times (p-1)a\equiv (p-1)!\pmod p,$$

$$a^{p-1}(p-1)!\equiv(p-1)!\pmod p.$$

### Visual source notes

The displayed equations derive the factorial relation used in the Fermat proof.

[Original PDF p. 1316 — asset-p1316-01 no Drive](https://drive.google.com/file/d/1hSjhv8vaiQdRbZSi_LiIc5IruF_AWREK/view?usp=drivesdk) `Imagens/computer-security/asset-p1316-01.png` · [Original PDF p. 1316 — check-p1316 no Drive](https://drive.google.com/file/d/1gYVuPSvUP-Jq9HFkbahnB6MwxIWCs12Q/view?usp=drivesdk) `Imagens/computer-security/check-p1316.png`

<!-- PDF_PAGE: 1317 -->

# PDF p. 1317

𝑎𝑝 ≡ 𝑎 (mod 𝑝)
Note that the first form of the theorem [Equation (B.3)] requires that a be
relatively prime to p, but this form does not.
                             𝑝 = 5, 𝑎 = 3
                 𝑎𝑝 = 35 = 243 ≡ 3 (mod 5) = 𝑎 (mod 𝑝)
                            𝑝 = 5, 𝑎 = 10
         𝑎𝑝 = 105 = 100000 ≡ 10 (mod 5) ≡ 0 (mod 5) = 𝑎 (mod 𝑝)




                                 Page 1317 of 1641

[Original PDF p. 1317 — check-p1317 no Drive](https://drive.google.com/file/d/1Jeo_EGgL6mm5YCJ1hmfbmn0cDTYDrL2x/view?usp=drivesdk) `Imagens/computer-security/check-p1317.png`

<!-- PDF_PAGE: 1318 -->

# PDF p. 1318

## Euler's Totient Function

Before presenting Euler's theorem, we need to introduce an important quantity in number theory, referred to as Euler's totient function and written defined as the number of positive integers less than n and relatively prime to n

Determine and

Because 37 is prime, all of the positive integers from 1 through 36 are relatively prime to 37. Thus,

To determine we list all of the positive integers less than 35 that are relatively prime to it:

```
1, 2, 3, 4, 6, 8, 9, 11, 12, 13, 16, 17, 18, 19, 22, 23, 24, 26, 27, 29, 31, 32, 33, 34.
```

There are 24 numbers on the list, so

Table B.1 lists the first 30 values of The value is without meaning, but is defined to have the value 1.

### Verified original source excerpt

**Residues illustrated in the source**

1, 2, 3, 4, 6, 8, 9, 11, 12, 13, 16, 17, 18, 19, 22, 23, 24, 26, 27, 29, 31, 32, 33, 34.

### Visual source notes

The image lists the residues used by the example of relatively prime values.

[Original PDF p. 1318 — asset-p1318-01 no Drive](https://drive.google.com/file/d/1nuH2LYuziUECN-789-v26OD4bO3CwOYD/view?usp=drivesdk) `Imagens/computer-security/asset-p1318-01.png` · [Original PDF p. 1318 — check-p1318 no Drive](https://drive.google.com/file/d/1x-SpxfNg32CkE0mIcglGbRtYFKhFAATU/view?usp=drivesdk) `Imagens/computer-security/check-p1318.png`

<!-- PDF_PAGE: 1319 -->

# PDF p. 1319

Table B.1 Some Values of Euler’s Totient Function


 n                                n                                  n

 1               1                11                 10              21              12

 2               1                12                   4             22              10
 3               2                13                 12              23              22
 4               2                14                   6             24                  8

 5               4                15                   8             25              20

 6               2                16                   8             26              12
 7               6                17                 16              27              18

 8               4                18                   6             28              12

 9               6                19                 18              29              28

 10              4                20                   8             30                  8


It should be clear that for a prime number p,




Now suppose we have two prime numbers p and q, with                           Then we

can show that for




To see that                                          consider that the set of positive
integers less than n is the set                                  The integers in this
set that are not relatively prime to n are the set


                                  Page 1319 of 1641

### Verified original source excerpt

**Euler’s totient notation**

The figure marks the Euler totient function as \(\phi(n)\). For prime \(p\), \(\phi(p)=p-1\). Another symbol inset on the same page displays the distinct-prime condition \(p\ne q\).

**Table B.1. Some Values of Euler’s Totient Function**

| n | φ(n) | n | φ(n) | n | φ(n) |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 11 | 10 | 21 | 12 |
| 2 | 1 | 12 | 4 | 22 | 10 |
| 3 | 2 | 13 | 12 | 23 | 22 |
| 4 | 2 | 14 | 6 | 24 | 8 |
| 5 | 4 | 15 | 8 | 25 | 20 |
| 6 | 2 | 16 | 8 | 26 | 12 |
| 7 | 6 | 17 | 16 | 27 | 18 |
| 8 | 4 | 18 | 6 | 28 | 12 |
| 9 | 6 | 19 | 18 | 29 | 28 |
| 10 | 4 | 20 | 8 | 30 | 8 |

### Visual source notes

The appendix shows the Euler totient symbol in its own image.

The source repeats the Euler totient symbol.

The totient of a prime p is p − 1.

The source repeats the relation for the totient of a prime.

The example assumes distinct primes p and q.

The inset gives the displayed algebraic definition of w.

[Original PDF p. 1319 — asset-p1319-01 no Drive](https://drive.google.com/file/d/1Lv-TXJR2A0C4TVM2ADFbuuRaweZxtpFT/view?usp=drivesdk) `Imagens/computer-security/asset-p1319-01.png` · [Original PDF p. 1319 — asset-p1319-04 no Drive](https://drive.google.com/file/d/1nEAVr_jytBo08Q2aoiT18IPz1mVCtkX1/view?usp=drivesdk) `Imagens/computer-security/asset-p1319-04.png` · [Original PDF p. 1319 — asset-p1319-05 no Drive](https://drive.google.com/file/d/1aRMrrQIO2z07rIDMy2yoDguhbY8hoAkN/view?usp=drivesdk) `Imagens/computer-security/asset-p1319-05.png` · [Original PDF p. 1319 — asset-p1319-06 no Drive](https://drive.google.com/file/d/1MATVwMoW6J0PF-ga2wUFJqRNQvTPj3VK/view?usp=drivesdk) `Imagens/computer-security/asset-p1319-06.png` · [Original PDF p. 1319 — asset-p1319-07 no Drive](https://drive.google.com/file/d/1OOIe3hElDI_k62yKFKuajSnZ-fHA_JVV/view?usp=drivesdk) `Imagens/computer-security/asset-p1319-07.png` · [Original PDF p. 1319 — asset-p1319-08 no Drive](https://drive.google.com/file/d/1OBIHNd760sa_PWYpzzbEdZIsOmKwYNbI/view?usp=drivesdk) `Imagens/computer-security/asset-p1319-08.png` · [Original PDF p. 1319 — verified-table-1319 no Drive](https://drive.google.com/file/d/1Gt_jqjVk3NtaSHOrI8gVOkVUKuNk3vd1/view?usp=drivesdk) `Imagens/computer-security/verified-table-1319.png` · [Original PDF p. 1319 — check-p1319 no Drive](https://drive.google.com/file/d/1zSkhfu-ZetSHDSGoHH6T7E3lRSMPJsNa/view?usp=drivesdk) `Imagens/computer-security/check-p1319.png`

<!-- PDF_PAGE: 1320 -->

# PDF p. 1320

and the set
Accordingly,
                  𝜙(𝑛) =       (𝑝𝑞 − 1) − [(𝑞 − 1) + (𝑝 − 1)]
                       =             𝑝𝑞 − (𝑝 + 𝑞) + 1
                       =             (𝑝 − 1) × (𝑞 − 1)
                       =                𝜙(𝑝) × 𝜙(𝑞)

          𝜙(21) = 𝜙(3) × 𝜙(7) = (3 − 1) × (7 − 1) = 2 × 6 = 12

where the 12 integers are
{1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19, 20}




                                  Page 1320 of 1641

[Original PDF p. 1320 — check-p1320 no Drive](https://drive.google.com/file/d/1-AIoJJ0llAiZCD6fBwbb2SIlDXTbWdMi/view?usp=drivesdk) `Imagens/computer-security/check-p1320.png`

<!-- PDF_PAGE: 1321 -->

# PDF p. 1321

Euler’s Theorem
Euler’s theorem states that for every a and n that are relatively prime,
(B.5)

                                 𝑎𝜙(𝑛) ≡ 1 (mod 𝑛)

                              𝑎 = 3; 𝑛 = 10;
                          𝜙(𝑛)
            𝜙(10) = 4𝑎      = 34 = 81 ≡ 1 (mod 10) = 1 (mod 𝑛)
                              𝑎 = 2; 𝑛 = 11;
                      𝜙(𝑛)
          𝜙(11) = 10𝑎      = 210 = 1024 ≡ 1 (mod 11) = 1 (mod 𝑛)

Proof: Equation (B.5) is true if n is prime, because in that case
                          , and Fermat’s theorem holds. However, it also holds
for any integer n. Recall that           is the number of positive integers less
than n that are relatively prime to n. Consider the set of such integers, labeled as
follows:
                               𝑅 = {𝑥1 , 𝑥2 , … , 𝑥𝜙(𝑛) }

That is, each element 𝑥𝑖 𝑜f R is a unique positive integer less than n with
gcd(𝑥𝑖 , 𝑛) = 1.Now multiply each element by a, modulo n
               𝑆 = {(𝑎𝑥1 mod 𝑛), (𝑎𝑥2 mod 𝑛), … , (𝑎𝑥𝜙(𝑛) mod 𝑛)}


The set S is a permutation of R by the following line of reasoning:

   1. Because a is relatively prime to n and 𝑥𝑖 is relatively prime to n, 𝑎𝑥𝑖 must
      also be relatively prime to n. Thus, all the members of S are integers that
      are less than n and that are relatively prime to n.
   2. There are no duplicates in S. Refer to Equation (B.2). If 𝑎𝑥𝑖 mod 𝑛 =
      𝑎𝑥𝑗 mod 𝑛, 𝑡hen 𝑥𝑖 = 𝑥𝑗 .

Therefore,




                                  Page 1321 of 1641

[Original PDF p. 1321 — check-p1321 no Drive](https://drive.google.com/file/d/1OEfBdPgyMQ-iaif5_iawGVwgnLBP1tOW/view?usp=drivesdk) `Imagens/computer-security/check-p1321.png`

<!-- PDF_PAGE: 1322 -->

# PDF p. 1322

𝜙(𝑛)                           𝜙(𝑛)
                              ∏ (𝑎𝑥𝑖 mod 𝑛) = ∏ 𝑥𝑖
                             𝑖=1                             𝑖=1
                             𝜙(𝑛)              𝜙(𝑛)
                              ∏ 𝑎𝑥𝑖 ≡ ∏ 𝑥𝑖 (mod 𝑛)
                              𝑖=1              𝑖=1
                                       𝜙(𝑛)           𝜙(𝑛)
                           𝜙(𝑛)
                       𝑎          × [ ∏ 𝑥𝑖 ] ≡ ∏ 𝑥𝑖 (mod 𝑛)
                                        𝑖=1           𝑖=1
                                       𝜙(𝑛)
                                   𝑎          ≡ 1 (mod 𝑛)

This is the same line of reasoning we applied to the proof of Fermat’s theorem.




                                    Page 1322 of 1641

[Original PDF p. 1322 — check-p1322 no Drive](https://drive.google.com/file/d/13l42jQWjADU_lnFS1R7SPP4sNBP5287H/view?usp=drivesdk) `Imagens/computer-security/check-p1322.png`
