# SHA-3

<!-- PDF_PAGE: 1422 -->

# PDF p. 1422

## Appendix J: SHA-3

J.1 The Origins of SHA-3 J.2 Evaluation Criteria for SHA-3 J.3 The Sponge Construction J.4 The SHA-3 Iteration Function f

Structure of f Theta Step Function Rho Step Function Pi Step Function Chi Step Function Iota Step Function

J.5 Recommended Reading

The winning design for the Secure Hash Algorithm 3 (SHA-3) was announced by NIST (National Institute of Standards and Technology) in October 2012. SHA-3 is a cryptographic hash function that is intended to complement SHA-2 as the approved standard for a wide range of applications. In this chapter, we first look at the evaluation criteria used by NIST to select a candidate and then examine the hash function itself.

<!-- PDF_PAGE: 1423 -->

# PDF p. 1423

## J.1 The Origins of SHA-3

In 2005, NIST announced the intention to phase out approval of SHA-1 and move to a reliance on SHA-2 by 2010. Shortly thereafter, a research team described an attack in which two separate messages could be found that deliver the same SHA-1 hash using 269269 operations, far fewer than the 280280 operations previously thought needed to find a collision with an SHA-1 hash [WANG05]. This result has hastened the transition to SHA-2. SHA-2, particularly the 512-bit version, would appear to provide unassailable security. However, SHA-2 shares the same structure and mathematical operations as its predecessors, and this is a cause for concern. Because it will take years to find a suitable replacement for SHA-2, should it become vulnerable, NIST decided to begin the process of developing a new hash standard.

Accordingly, NIST announced in 2007 a competition to produce the next generation NIST hash function, to be called SHA-3. The basic requirements that must be satisfied by any candidate for SHA-3 are the following:

1. It must be possible to replace SHA-2 with SHA-3 in any application by a simple drop-in substitution. Therefore, SHA-3 must support hash value lengths of 224, 256, 384, and 512 bits.

2. SHA-3 must preserve the online nature of SHA-2. That is, the algorithm must process comparatively small blocks (512 or 1024 bits) at a time instead of requiring that the entire message be buffered in memory before processing it.

NIST received 64 entries by October 31, 2008, and selected 51 candidate algorithms to advance to the first round on December 10, 2008, and 14 to advance to the second round on July 24, 2009. Based on the public feedback and internal reviews of the second-round candidates, NIST selected five SHA3 finalists to advance to the third (and final) round of the competition on December 9, 2010. NIST completed its evaluation process and announced a final standard in 2012. NIST selected Keccak for the SHA-3 algorithm.

<!-- PDF_PAGE: 1424 -->

# PDF p. 1424

Keccak was designed by a team of cryptographers from Belgium and Italy: Guido Bertoni, Joan Daemen, 101  Michaël Peeters, and Gilles Van Assche. In their announcement, NIST explained the choice as follows:

NIST chose KECCAK over the four other excellent finalists for its elegant design, large security margin, good general performance, excellent efficiency in hardware implementations, and for its flexibility. KECCAK uses a new 'sponge construction' chaining mode, based on a fixed permutation, that can readily be adjusted to trade generic security strength for throughput, and can generate larger or smaller hash outputs as required. The KECCAK designers have also defined a modified chaining mode for KECCAK that provides authenticated encryption. The role of SHA-3 is somewhat different from that of AES. In the case of AES, NIST approved AES as a replacement for DEA and 3DEA. Although 3DEA is still considered secure, it is not efficient and has a smaller key length than one of the AES options. On the other hand, SHA-2 has held up well and NIST considers it secure for general use. So SHA-3 is a complement or alternative to SHA-2 rather than a replacement. The relatively compact nature of SHA-3 may make it useful for so-called 'embedded' or smart devices that connect to electronic networks but are not themselves full-fledged computers. Examples include sensors in a building-wide security system and home appliances that can be remotely controlled.

<!-- PDF_PAGE: 1425 -->

# PDF p. 1425

## J.2 Evaluation Criteria for SHA-3

It is worth examining the criteria used by NIST to evaluate potential candidates. These criteria span the range of concerns for the practical application of modern cryptographic hash functions. When NIST issued its original request for candidate algorithm nominations in 2007, the request stated that candidate algorithms would be compared based on the factors shown in Table J.1 (ranked in descending order of relative importance). The three categories of criteria were:

1. Security: The evaluation considered the relative security of the candidates compared to each other and to SHA-2. In addition, specific security requirements related to various applications and resistance to attacks are included in this category.
2. Cost: NIST intends SHA-3 to be practical in a wide range of applications. Accordingly, SHA-3 must have high computational efficiency, so as to be usable in high-speed applications, such as broadband links, and low-memory requirements.
3. Algorithm and implementation characteristics: This category includes a variety of considerations, including flexibility, suitability for a variety of hardware and software implementations, and simplicity, which will make an analysis of security more straightforward.

<!-- PDF_PAGE: 1426 -->

# PDF p. 1426

Table J.1 NIST Evaluation Criteria for SHA-3
                                                SECURITY

         •     Applications of the hash function: Algorithms having the same hash length will be
         compared for the security that may be provided in a wide variety of cryptographic applications,
         including digital signatures (FIPS 186-2), key derivation (NIST SP 800-56A), hash-based message
         authentication codes (FIPS 198), and deterministic random bit generators (SP 800-90).
         •     Specific requirements when hash functions are used to support HMAC, pseudorandom
         functions (PRFs), and randomized hashing: The criteria list specific security requirements for
         these applications.
         •     Addition security requirements: Specific collision and preimage-resistant criteria.
         •     Evaluations relating to attack resistance: Hash algorithms will be evaluated against
         attacks or observations that may threaten existing or proposed applications, or demonstrate some
         fundamental flaw in the design, such as exhibiting nonrandom behavior and failing statistical tests.
         •     Other consideration factors: The quality of the security arguments/proofs, the clarity of
         the documentation of the algorithm, the quality of the analysis on the algorithm performed by the
         submitters, the simplicity of the algorithm, and the confidence of NIST and the cryptographic
         community in the algorithm’s long-term security may all be considered.

                                                   COST

         •     Computational efficiency: Computational efficiency refers to the execution speed of the
         algorithm. The evaluation of the computational efficiency of the candidate algorithms will be
         applicable to both hardware and software implementations. The Round 1 analysis by NIST will
         focus primarily on software implementations; hardware implementations will be addressed more
         thoroughly during the Round 2 analysis.
         •     Memory requirements: Memory requirements include such factors as gate counts for
         hardware implementations, and code size and RAM requirements for software implementations.
         The memory required to implement a candidate algorithm—for both hardware and software
         implementations of the algorithm— will be considered during the evaluation process. The Round
         1 analysis will focus primarily on software implementations; hardware implementations will be
         addressed more thoroughly during Round 2.
         •     Flexibility: Candidate algorithms with greater flexibility will meet the needs of more users
         than less flexible algorithms, and therefore, are preferable. However, some extremes of
         functionality are of little practical use (e.g., extremely short message digest lengths)—for those


                                      Page 1426 of 1641

[Original PDF p. 1426 — check-p1426 no Drive](https://drive.google.com/file/d/1J2V_6wY3aHT3CEpOjj0DRIHVKXwvKWmh/view?usp=drivesdk) `Imagens/computer-security/check-p1426.png`

<!-- PDF_PAGE: 1427 -->

# PDF p. 1427

cases, preference will not be given. Some examples of 'flexibility' may include (but are not limited to) the following:

1.

1.

- a. The algorithm has a tunable parameter, which allows the selection of a range of possible security/performance tradeoffs.
- b. The algorithm can be implemented securely and efficiently on a wide variety of platforms, including constrained environments, such as smart cards.
- c. Implementations of the algorithm can be parallelized to achieve higher performance efficiency.

## ALGORITHM AND IMPLEMENTATION CHARACTERISTICS

- Simplicity: A candidate algorithm shall be judged according to relative simplicity of design.

Scroll right to view entire table

Source: NISTIR 7620, Status Report on the First Round of the SHA-3 Cryptographic Hash Algorithm Competition , September 2009.

<!-- PDF_PAGE: 1428 -->

# PDF p. 1428

[Original PDF p. 1428 — check-p1428 no Drive](https://drive.google.com/file/d/16zLX0iHgOK9HeTFa3cUFXd1GcPdCYjpq/view?usp=drivesdk) `Imagens/computer-security/check-p1428.png`

<!-- PDF_PAGE: 1429 -->

# PDF p. 1429

## J.3 The Sponge Construction

The underlying structure of SHA-3 is a scheme referred to by its designers as a sponge construction [BERT07, BERT11]. The sponge construction has the same general structure as other iterated hash functions. The sponge function takes an input message and partitions it into fixed-size blocks. Each block is processed in turn with the output of each iteration fed into the next iteration, finally producing an output block.

The sponge function is defined by three parameters:

1. f is the internal function used to process each input block. 102
2. r is the size in bits of the input blocks, called the bitrate.
3. pad is the padding algorithm.

A sponge function allows both variable length input and output, making it a flexible structure that can be used for a hash function (fixed length output), a pseudorandom number generator (fixed length input), and other cryptographic functions. Figure J.1 illustrates this point. An input message of n bits is partitioned into k fixed-size blocks of r bits each. If necessary, the message is padded to achieve a length that is an integer multiple of r bits. The resulting partition is the sequence of blocks 𝑃 0 ,   𝑃 1 ,   … ,   𝑃 𝑘-1 , with n=k*r. For uniformity, padding is always added, so that if  n mod r=0, a padding block of r bits is added. The actual padding algorithm is a parameter of the function. The sponge specification proposes [BERT11] two padding schemes:

- Simple padding: Denoted by pad 10*, appends a single bit 1 followed by the minimum number of bits 0 such that the length of the result is a multiple of the block length.
- Multirate padding: Denoted by pad 10*1, appends a single bit 1 followed by the minimum number of bits 0 followed by a single bit 1 such that the length of the result is a multiple

<!-- PDF_PAGE: 1430 -->

# PDF p. 1430

of the block length. This is the simplest padding scheme that allows secure use of the same f with different rates r.

Figure J.1 Sponge Function: Input and Output



After processing all of the blocks, the sponge function generates a sequence of output blocks . The number of output blocks generated is determined by the number of output bits desired. If the desired output is bits, then j blocks are produced, such that .

Figure J.2 shows the iterated structure of the sponge function. The sponge construction operates on a state variable s of length , which is initialized to all zeros and modified at each iteration. The value r is called the bitrate. This value is the block size used to partition the input message. The term bitrate reflects the fact that r is the number of bits processed at each iteration: the larger the value of r , the greater the rate at which message bits are processed by the sponge construction. The value c is referred to as the capacity . A discussion of the security implications of the capacity is beyond our scope. In essence, the capacity is a measure of the achievable complexity of the sponge construction and, therefore, the achievable level of security. A given implementation can trade claimed security for speed by increasing the capacity c and decreasing the bitrate r accordingly, or vice versa. The default values for KECCAK are , , and therefore .

### Visual source notes

The sponge function divides padded input and variable-length output into rate-sized portions.

[Original PDF p. 1430 — asset-p1430-01 no Drive](https://drive.google.com/file/d/1IgbJLFyIeoURLE_MEPSvW6GsCPC4Iaw9/view?usp=drivesdk) `Imagens/computer-security/asset-p1430-01.png` · [Original PDF p. 1430 — check-p1430 no Drive](https://drive.google.com/file/d/1leBSXBXrGmh7hWzjQa6DDA5coJwjhhOt/view?usp=drivesdk) `Imagens/computer-security/check-p1430.png`

<!-- PDF_PAGE: 1431 -->

# PDF p. 1431

Figure J.2 Sponge Construction



- (a) Absorbing 1 phase

The sponge construction consists of two phases. The absorbing phase proceeds as follows: For each iteration, the input block to be processed is padded with zeroes to extend its length from r bits to b bits. Then, the bitwise XOR of the extended message block and s is formed to create a b -bit input to the iteration function f . The output of f is the value of s for the next iteration.

r

Zo

Z1

r

f

- (b) Squeezing phase

b

### Visual source notes

The diagram distinguishes the SHA-3 sponge absorbing and squeezing phases.

[Original PDF p. 1431 — asset-p1431-01 no Drive](https://drive.google.com/file/d/13yTfT7IsaPsUnWiH9rr90pCc8VpHr3LG/view?usp=drivesdk) `Imagens/computer-security/asset-p1431-01.png` · [Original PDF p. 1431 — check-p1431 no Drive](https://drive.google.com/file/d/138vnFr2IJwMoGqxjhCNN9ey7M7LZsoRA/view?usp=drivesdk) `Imagens/computer-security/check-p1431.png`

<!-- PDF_PAGE: 1432 -->

# PDF p. 1432

If the desired output length satisfies          , then at the completion of the absorbing phase,
the first bits of s are returned and the sponge construction terminates. Otherwise, the sponge
construction enters the squeezing phase. To begin, the first r bits of s are retained as block
    . Then, the value of s is updated with repeated executions of f, and at each iteration, the
first r bits of s are retained as block and concatenated with previously generated blocks.
The process continues through            iterations until we have                        . At this
point, the first bits of output blocks                         are returned.

Note the absorbing phase has the structure of a typical hash function. A common case will be
one in which the desired hash length is equal to the input block length; that is,    . In that
case, the sponge construction terminates after the absorbing phase. If a longer output than b
bits is required, then the squeezing phase is employed. Thus, the sponge construction is quite
flexible. For example, a short message with a length r could be used as a seed and the sponge
construction would function as a pseudorandom number generator.

To summarize, the sponge construction is a simple iterated
construction for building a function F with variable-length input and
arbitrary output length based on a fixed-length transformation or
permutation f operating on a fixed number b of bits. The sponge
construction is defined formally in [BERT11] as follows:

Algorithm The sponge construction SPONGE[f, pad, r]


Require:

   1. Interface:                                                     and

                                     2.
   3. for                   do


                                          1.
   4. end for

   5. while              do

                                               1.
   6. end while
   7. return

In the algorithm definition, the following notation is used: is the length in bits
of a bit string M. A bit string M can be considered as a sequence of blocks of

                                       Page 1432 of 1641

### Verified original source excerpt

**Sponge absorbing and squeezing steps**

Initialization: \(P=M\Vert\operatorname{pad}[r](|M|)\), \(s=0^b\).

For each input block: \(s=s\oplus(P_i\Vert 0^{b-r})\), then \(s=f(s)\).

To extend the output after applying the permutation: \(Z=Z\Vert\lfloor s\rfloor_r\).

### Visual source notes

The image shows padded message P and the all-zero initial state.

The absorbing step XORs an input portion into the state and applies f.

The squeezing step applies f and appends a portion of state to output.

[Original PDF p. 1432 — asset-p1432-01 no Drive](https://drive.google.com/file/d/1j1Kfyu12fyoYCrN6AQpCckD6JJHfNeSS/view?usp=drivesdk) `Imagens/computer-security/asset-p1432-01.png` · [Original PDF p. 1432 — asset-p1432-02 no Drive](https://drive.google.com/file/d/1Ghgyi14e25Lj7UGWaAN1pG16V0I7i48v/view?usp=drivesdk) `Imagens/computer-security/asset-p1432-02.png` · [Original PDF p. 1432 — asset-p1432-03 no Drive](https://drive.google.com/file/d/1hba0cfZ-4wcFgvs7cbSHZkOJ3ZT7Dl9t/view?usp=drivesdk) `Imagens/computer-security/asset-p1432-03.png` · [Original PDF p. 1432 — check-p1432 no Drive](https://drive.google.com/file/d/1NeK3rf_tHM49lwMDI16zRlczOEKakYVC/view?usp=drivesdk) `Imagens/computer-security/check-p1432.png`

<!-- PDF_PAGE: 1433 -->

# PDF p. 1433

some fixed length x, where the last block may be shorter. The number of blocks
of M is denoted by    . The blocks of M are denoted by and the index ranges
from 0 to        . The expression      denotes the truncation of M to its first
bits.

The overall structure of SHA-3 is expressed as Keccak[r, c]. Table J.2 shows
the supported values of r and c. SHA-3 makes use of the iteration function f,
labeled Keccak-f, which is described in the next section. The overall SHA-3
function is a sponge function expressed as Keccak[r, c] to reflect that SHA-3
has two operational parameters, r, the message block size, and c, the capacity,
with the default of           bits. As Table J.2 indicates, the hash function
security associated with the sponge construction is a function of the capacity c.

Table J.2 SHA-3 Parameters



 Message digest size                        224           256          384            512

                                          No            No            No              No
 Message size
                                        maximum       maximum       maximum         maximum

 Block size (bitrate r)                    1152          1088          832            576

 Word size                                    64           64           64             64

 Number of rounds                             24           24           24             24

 Capacity c                                 448           512          768           1024

 Collision resistance                          2112          2128         2192          2256

 Second preimage resistance                    2224          2256            2384       2512




                                 Page 1433 of 1641

### Verified original source excerpt

**Table J.2. SHA-3 Parameters**

| Message digest size | 224 | 256 | 384 | 512 |
| --- | --- | --- | --- | --- |
| Message size | No maximum | No maximum | No maximum | No maximum |
| Block size (bitrate r) | 1152 | 1088 | 832 | 576 |
| Word size | 64 | 64 | 64 | 64 |
| Number of rounds | 24 | 24 | 24 | 24 |
| Capacity c | 448 | 512 | 768 | 1024 |
| Collision resistance | 2¹¹² | 2¹²⁸ | 2¹⁹² | 2²⁵⁶ |
| Second preimage resistance | 2²²⁴ | 2²⁵⁶ | 2³⁸⁴ | 2⁵¹² |

[Original PDF p. 1433 — verified-table-1433 no Drive](https://drive.google.com/file/d/1BZWPw5PgYjmOathBp0XfnVpixx67QpJG/view?usp=drivesdk) `Imagens/computer-security/verified-table-1433.png` · [Original PDF p. 1433 — check-p1433 no Drive](https://drive.google.com/file/d/166e7Baf7LSynjOwbUxT7WXu4TlKtoAUL/view?usp=drivesdk) `Imagens/computer-security/check-p1433.png`

<!-- PDF_PAGE: 1434 -->

# PDF p. 1434

Note: All sizes and security levels are measured in bits.


In terms of the sponge algorithm defined above, Keccak[r, c] is defined as



We now turn to a discussion of the iteration function Keccak-f.




                                Page 1434 of 1641

[Original PDF p. 1434 — check-p1434 no Drive](https://drive.google.com/file/d/1HioR8re2VFbdA0ylbVDpuxSke2cSESIV/view?usp=drivesdk) `Imagens/computer-security/check-p1434.png`

<!-- PDF_PAGE: 1435 -->

# PDF p. 1435

J.4 The SHA-3 Iteration Function f

We now examine the iteration function Keccak-f used to process each
successive block of the input message. Recall that f takes as input a 1600-bit
variable s consisting of r bits, corresponding to the message block size followed
by c bits, referred to as the capacity. For internal processing within f, the input
state variable s is organized as a          array a. The 64-bit units are referred to
as lanes. For our purposes, we generally use the notation a[x, y, z] to refer to an
individual bit with the state array. When we are more concerned with operations
that affect entire lanes, we designate the       matrix as L[x, y], where each entry
in L is a 64-bit lane. The use of indices within this matrix is shown in Figure
J.3.103 Thus, the columns are labeled        through       the rows are labeled
through        and the individual bits within a lane are labeled      through       .
The mapping between the bits of s and those of a is

                              𝑠[64(5𝑦 + 𝑥) + 𝑧] = a[𝑥, 𝑦, 𝑧].
Figure J.3 SHA-3 State Matrix




We can visualize this with respect to the matrix in Figure J.3. When treating the
state as a matrix of lanes, the first lane in the lower left corner, L[0, 0],
corresponds to the first 64 bits of s. The lane in the second column, lowest row,
L[1, 0], corresponds to the next 64 bits of s. Thus, the array a is filled with the
bits of s starting with row      and proceeding row by row.



                                  Page 1435 of 1641

### Structured original table

|       | x = 0   | x = 1   | x = 2   | x = 3   | x = 4   |
|-------|---------|---------|---------|---------|---------|
| y = 4 | L[0, 4] | L[1, 4] | L[2, 4] | L[3,4]  | L[4, 4] |
| y = 3 | L[0, 3] | L[1, 3] | L[2, 3] | L[3,3]  | L[4, 3] |
| y = 2 | L[0,2]  | L[1, 2] | L[2, 2] | L[3,2]  | L[4, 2] |
| y = 1 | L[0, 1] | L[1, 1] | L[2, 1] | L[4, 1] | L[4, 1] |
| y = 0 | [0 0]]  | L[1,0]  | L[2, 0] | L[3,0]  | L[4,0]  |

### Visual source notes

The SHA-3 state is indexed as a 5 × 5 matrix of 64-bit lanes, each with a bit index.

[Original PDF p. 1435 — asset-p1435-01 no Drive](https://drive.google.com/file/d/1BNLrqMdWNnFurV1m6B-3QHwmBWsVAlBJ/view?usp=drivesdk) `Imagens/computer-security/asset-p1435-01.png` · [Original PDF p. 1435 — check-p1435 no Drive](https://drive.google.com/file/d/11VpsMlNei5_1BupmeK5nbiLchae3NRiU/view?usp=drivesdk) `Imagens/computer-security/check-p1435.png`

<!-- PDF_PAGE: 1436 -->

# PDF p. 1436

## Structure of f

The function f is executed once for each input block of the message to be hashed. The function takes as input the 1600-bit state variable and converts it into a matrix of 64-bit lanes. This matrix then passes through 24 rounds of processing. Each round consists of five steps, and each step updates the state matrix by permutation or substitution operations. As shown in Figure J.4, the rounds are identical with the exception of the final step in each round, which is modified by a round constant that differs for each round.

Figure J.4 SHA-3 Iteration Function f



The application of the five steps can be expressed as the composition 104  of functions:

### Visual source notes

The round diagram shows theta, rho, pi, chi, and iota repeated through the permutation.

[Original PDF p. 1436 — asset-p1436-01 no Drive](https://drive.google.com/file/d/1sRa2dlLHh8ma8E4c9Xf2AbxELFKCsIVl/view?usp=drivesdk) `Imagens/computer-security/asset-p1436-01.png` · [Original PDF p. 1436 — check-p1436 no Drive](https://drive.google.com/file/d/1M1rEOgVzgP_9Z9BPuZFjJBpHfXU8TLLN/view?usp=drivesdk) `Imagens/computer-security/check-p1436.png`

<!-- PDF_PAGE: 1437 -->

# PDF p. 1437

Table J.3 summarizes the operation of the five steps. The steps have a simple description leading to a specification that is compact and in which no trapdoor can be hidden. The operations on lanes in the specification are limited to bitwise Boolean operations (XOR, AND, NOT) and rotations. There is no need for table-lookups, arithmetic operations, or data-dependent rotations. Thus, SHA-3 is easily and efficiently implemented in either hardware or software.

Table J.3 Step Functions in SHA-3

| Function   | Type         | Description                                                                                                                                                          |
|------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|            | Substitution | New value of each bit in each word depends its current value and on one bit in each word of the preceding column and one bit of each word in the succeeding column.  |
|            | Permutation  | The bits of each word are permuted using a circular bit shift. W [0, 0] is not affected.                                                                             |
|            | Permutation  | Words are permuted in the matrix. W [0, 0] is not affected.                                                                                                          |
|            | Substitution | New value of each bit in each word depends on its current value and on one bit in the next word in the same row and one bit in the second-next word in the same row. |
|            | Substitution | W [0, 0] is updated by XOR with a round constant.                                                                                                                    |

We examine each of the step functions in turn.

[Original PDF p. 1437 — check-p1437 no Drive](https://drive.google.com/file/d/1B1B_fgiAter08yOgaaP9rkJuWVnBHFJK/view?usp=drivesdk) `Imagens/computer-security/check-p1437.png`

<!-- PDF_PAGE: 1438 -->

# PDF p. 1438

Theta Step Function
The KECCAK reference defines the function as follows. For bit z in column x,
row y:

(J.1)
 𝜃: 𝑎[𝑥, 𝑦, 𝑧]
                               4                          4

              ← 𝑎[𝑥, 𝑦, 𝑧] ⊕ ∑        𝑎[(𝑥 − 1), 𝑦, 𝑧] ⊕ ∑       𝑎[(𝑥 + 1), 𝑦, (𝑧
                             𝑦 ′ =0                     𝑦 ′ =0
              − 1)]

where the summations are XOR operations. We can see more clearly what this
operation accomplishes with reference to Figure J.5a. First, define the bitwise
XOR of the lanes in column x as:

           𝐶[𝑥] = 𝐿[𝑥, 0] ⊕ 𝐿[𝑥, 1] ⊕ 𝐿[𝑥, 2] ⊕ 𝐿[𝑥, 3] ⊕ 𝐿[𝑥, 4]



Figure J.5 Theta and Chi Step Functions




                                Page 1438 of 1641

### Visual source notes

The θ and χ examples illustrate neighboring lanes, rotation, conjunction, and XOR.

[Original PDF p. 1438 — asset-p1438-01 no Drive](https://drive.google.com/file/d/1cVDQ_I4sidMCI2X-HsujTzy1TAd9Ljzi/view?usp=drivesdk) `Imagens/computer-security/asset-p1438-01.png` · [Original PDF p. 1438 — check-p1438 no Drive](https://drive.google.com/file/d/1i_XBORQsHuXiR6N6x6cDh1PD7UaziwfH/view?usp=drivesdk) `Imagens/computer-security/check-p1438.png`

<!-- PDF_PAGE: 1439 -->

# PDF p. 1439

Consider lane L[x, y] in column x, row y. The first summation in Equation (J.1)
performs a bitwise XOR of the lanes in column                   to form the 64-bit
lane         . The second summation performs a bitwise XOR of the lanes in
column               , then rotates the bits within the 64-bit lane so the bit in
position z is mapped into position              . This forms the lane
                 . These two lanes and L[x, y] are combined by bitwise XOR to
form the updated value of L[x, y]. This can be expressed as:

              𝐿[𝑥, 𝑦] ← 𝐿[𝑥, 𝑦] ⊕ 𝐶[𝑥 − 1] ⊕ ROT(𝐶[𝑥 + 1], 1)

Figure J.5a illustrates the operation on L[3, 2]. The same operation is performed
on all of the other lanes in the matrix.



Several observations are in order. Each bit in a lane is updated using the bit
itself, and one bit in the same bit position from each lane in the preceding
column, and one bit in the adjacent bit position from each lane in the
succeeding column. Thus, the updated value of each bit depends on 11 bits.
This provides good mixing. Also, the theta step provides good diffusion,
which means that changing one bit position in the source affects the value of
many of the hash bits. The designers of KECCAK state that the theta step
provides a high level of diffusion on average and that without theta, the round
function would not provide diffusion of any significance.




                                 Page 1439 of 1641

[Original PDF p. 1439 — check-p1439 no Drive](https://drive.google.com/file/d/19BD9xQrsWaRNjbPy1ACJD_7KD-XoQV2I/view?usp=drivesdk) `Imagens/computer-security/check-p1439.png`

<!-- PDF_PAGE: 1440 -->

# PDF p. 1440

Rho Step Function
The function is defined as follows:



otherwise,

(J.2)




with t satisfying         and                    in

It is not immediately obvious what this step performs, so let us look at the
process in detail:

   1. The lane in position                 , that is, L[0, 0], is unaffected. For all
      other words, a circular bit shift within the lane is performed.
   2. The variable t, with          , is used to determine both the amount of the
      circular bit shift and which lane is assigned which shift value.
   3. The 24 individual bit shifts that are performed have the respective

      values                        .
   4. The shift determined by the value of t is performed on the lane in position
      (x, y) in the   matrix of lanes. Specifically, for each value of t, the

        corresponding matrix position is defined by                       . For
        example, for   , we have:




                                  Page 1440 of 1641

### Verified original source excerpt

**SHA-3 ρ step**

The ρ step shifts a lane’s bit coordinate by the offset \(\frac{(t+1)(t+2)}{2}\bmod 64\). The printed recurrence uses

$$\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}0&1\\2&3\end{pmatrix}^{t}\begin{pmatrix}1\\0\end{pmatrix}.$$

### Visual source notes

The ρ step shifts the lane bit coordinate by the specified triangular-number offset.

The matrix recurrence computes the lane coordinates for the ρ step.

The rotation offset is reduced modulo 64.

A second inset shows the matrix recurrence for the coordinates.

[Original PDF p. 1440 — asset-p1440-01 no Drive](https://drive.google.com/file/d/1J7eMbXLzfDP_zMeLcHzQcMsCsXMjRRd0/view?usp=drivesdk) `Imagens/computer-security/asset-p1440-01.png` · [Original PDF p. 1440 — asset-p1440-02 no Drive](https://drive.google.com/file/d/1KtCdy5LNuJY4Ot_81VlUkutajaNWMJ-_/view?usp=drivesdk) `Imagens/computer-security/asset-p1440-02.png` · [Original PDF p. 1440 — asset-p1440-03 no Drive](https://drive.google.com/file/d/1rOBtPkyIUKHnkrVRh58DSyyx3waT_ZTH/view?usp=drivesdk) `Imagens/computer-security/asset-p1440-03.png` · [Original PDF p. 1440 — asset-p1440-04 no Drive](https://drive.google.com/file/d/1dwzK2BN2GA6DoxI9KDVz1mEV9fDFzYQT/view?usp=drivesdk) `Imagens/computer-security/asset-p1440-04.png` · [Original PDF p. 1440 — check-p1440 no Drive](https://drive.google.com/file/d/1aZZ7uGL3z30BhztnXBC6p4EISdJPfR2U/view?usp=drivesdk) `Imagens/computer-security/check-p1440.png`

<!-- PDF_PAGE: 1441 -->

# PDF p. 1441

Table J.4a shows the calculations that are performed to determine the amount of
the bit shift and the location of each bit shift value. Note all of the rotation
amounts are different. Table J.4b shows the rotation values for each lane in the
matrix.

Table J.4
      T               g(t)            g(t) mod 64           x, y
       0                1                    1              1, 0
       1                3                    3              0, 2
       2                6                    6              2, 1
       3               10                  10               1, 2
       4               15                  15               2, 3
       5               21                  21               3, 3
       6               28                  28               3, 0
       7               36                  36               0, 1
       8               45                  45               1, 3
       9               55                  55               3, 1
     10                66                   2               1, 4
     11                78                  14               4, 4
     12                91                  27               4, 0
     13               105                  41               0, 3
     14               120                  56               3, 4
     15               136                   8               4, 3
     16               153                  25               3, 2
     17               171                  43               2, 2
     18               190                  62               2, 0
                                Page 1441 of 1641

### Structured original table

|   T |   g(t) |   g(t) mod 64 | x, y   |
|-----|--------|---------------|--------|
|   0 |      1 |             1 | 1, 0   |
|   1 |      3 |             3 | 0, 2   |
|   2 |      6 |             6 | 2, 1   |
|   3 |     10 |            10 | 1, 2   |
|   4 |     15 |            15 | 2, 3   |
|   5 |     21 |            21 | 3, 3   |
|   6 |     28 |            28 | 3, 0   |
|   7 |     36 |            36 | 0, 1   |
|   8 |     45 |            45 | 1, 3   |
|   9 |     55 |            55 | 3, 1   |
|  10 |     66 |             2 | 1, 4   |
|  11 |     78 |            14 | 4, 4   |
|  12 |     91 |            27 | 4, 0   |
|  13 |    105 |            41 | 0, 3   |
|  14 |    120 |            56 | 3, 4   |
|  15 |    136 |             8 | 4, 3   |
|  16 |    153 |            25 | 3, 2   |
|  17 |    171 |            43 | 2, 2   |
|  18 |    190 |            62 | 2, 0   |

### Verified original source excerpt

**Coordinate example**

For the shown iteration, \(\bigl(\begin{smallmatrix}0&1\\2&3\end{smallmatrix}\bigr)^3\bigl(\begin{smallmatrix}1\\0\end{smallmatrix}\bigr)\bmod 5=\bigl(\begin{smallmatrix}1\\2\end{smallmatrix}\bigr)\).

### Visual source notes

The source example works a matrix recurrence modulo 5 and obtains the coordinate (1, 2).

[Original PDF p. 1441 — asset-p1441-01 no Drive](https://drive.google.com/file/d/1jDwTvuPz5Dq90jHSD_Hs0RSjp-haGPNm/view?usp=drivesdk) `Imagens/computer-security/asset-p1441-01.png` · [Original PDF p. 1441 — check-p1441 no Drive](https://drive.google.com/file/d/14BvhvJYlEYklmdVvFLZ-fiSRPjEPdAvO/view?usp=drivesdk) `Imagens/computer-security/check-p1441.png`

<!-- PDF_PAGE: 1442 -->

# PDF p. 1442

19             210                     18             0, 4
       20             231                     39             4, 2
       21             253                     61             2, 4
       22             276                     20             4, 1
       23             300                     44             1, 1


Note: 𝑔(𝑡) = (𝑡 + 1)(𝑡 + 2)/2
                         𝑥     0 1 𝑡 1
                        (𝑦) = (   ) ( ) mod 5
                               2 3 0
Calculation of values and positions


              X=0           X=1           X=2          X=3          X=4
 Y=4          18            2             61           56           14
 Y=3          41            45            15           21           8
 Y=2          3             10            43           25           39
 Y=1          36            44            6            55           20
 Y=0          0             1             62           28           27




The Q function thus consists of a simple permutation (circular shift) within each
lane. The intent is to provide diffusion within each lane. Without this function,
diffusion between lanes would be very slow.




                                 Page 1442 of 1641

[Original PDF p. 1442 — check-p1442 no Drive](https://drive.google.com/file/d/1LmMEkniDd7-tcdrrfU3dOnqTuEsSM51U/view?usp=drivesdk) `Imagens/computer-security/check-p1442.png`

<!-- PDF_PAGE: 1443 -->

# PDF p. 1443

Pi Step Function
The function is defined as follows:

(J.3)
                                                𝑥     0   1 𝑥′
                 𝜋:   𝑎[𝑥, 𝑦] ← 𝑎[𝑥′, 𝑦′], with(𝑦) = (     )( )
                                                      2   3 𝑦′

This can be rewritten as                        . Thus, the lanes within the
matrix are moved so the new x position equals the old y position, and the new y
position is determined by                . Figure J.6 helps in visualizing this
permutation. Lanes that are along the same diagonal (increasing in y value
going from left to right) prior to are arranged on the same row in the matrix
after is executed. Note the position of L[0, 0] is unchanged.

Figure J.6 Pi Step Function




                                Page 1443 of 1641

### Visual source notes

The π step permutes lane positions. The figure shows the state before and after the permutation.

[Original PDF p. 1443 — asset-p1443-01 no Drive](https://drive.google.com/file/d/1oMa6kVAcQ-8G8ZJgRMOd2sbD0h50crhH/view?usp=drivesdk) `Imagens/computer-security/asset-p1443-01.png` · [Original PDF p. 1443 — check-p1443 no Drive](https://drive.google.com/file/d/1dnM7Nd-_TMfeOJgCaf5Fr9xeG6XLJ9B3/view?usp=drivesdk) `Imagens/computer-security/check-p1443.png`

<!-- PDF_PAGE: 1444 -->

# PDF p. 1444

Thus, the step is a permutation of lanes: the lanes move position within the
     matrix. The step is a permutation of bits: bits within a lane are rotated.
Note the step matrix positions are calculated in the same way that, for the
step, the one-dimensional sequence of rotation constants is mapped to the lanes
of the matrix.




                                Page 1444 of 1641

[Original PDF p. 1444 — check-p1444 no Drive](https://drive.google.com/file/d/1QOsJeck-Z7DJ6fcmweqxnE4ntIpfynop/view?usp=drivesdk) `Imagens/computer-security/check-p1444.png`

<!-- PDF_PAGE: 1445 -->

# PDF p. 1445

Chi Step Function
The function is defined as follows:

(J.4)


This function operates to update each bit based on its current value and the
value of the corresponding bit position in the next two lanes in the same row.
The operation is more clearly seen if we consider a single bit a[x, y, z] and write
out the Boolean expression:

        𝑎[𝑥, 𝑦, 𝑧] ← 𝑎[𝑥, 𝑦, 𝑧] ⊕ (NOT(𝑎[𝑥 + 1, 𝑦, 𝑧]))AND(𝑎[𝑥 + 2, 𝑦, 𝑧])

Figure J.5b illustrates the operation of the function on the bits of the lane L[3,
2]. This is the only one of the step functions that is a nonlinear mapping.
Without it, the SHA-3 round function would be linear.




                                 Page 1445 of 1641

[Original PDF p. 1445 — check-p1445 no Drive](https://drive.google.com/file/d/19ePoEbWNGV7ndc5JF1mMiPSdu8yXNbCL/view?usp=drivesdk) `Imagens/computer-security/check-p1445.png`

<!-- PDF_PAGE: 1446 -->

# PDF p. 1446

Iota Step Function
The function is defined as follows:

(J.5)
                              𝜄:    𝑎 ← 𝑎 ⊕ 𝑅𝐶[𝑖𝑟 ]

This function combines each array element with a round constant that differs for
each round. It breaks up any symmetry induced by the other four routines. In
fact, Equation (J.5) is somewhat misleading. The round constant is applied only
to the first lane of the internal state array. We express this is as follows:

                    𝐿[0, 0] ← 𝐿[0, 0] ⊕ RC[𝑖𝑟 ] 0 ≤ 𝑖𝑟 ≤ 24


Table J.5 lists the 24 64-bit round constants. Note the Hamming weight, or
number of 1 bits, in the round constants ranges from 1 to 6. Most of the bit
positions are zero and thus do not change the corresponding bits in L[0, 0]. If
we take the cumulative OR of all 24 round constants, we get

Table J.5
Round Constants in SHA-3




                                   Page 1446 of 1641

[Original PDF p. 1446 — check-p1446 no Drive](https://drive.google.com/file/d/19eZTHgwgLwKigrZqC3iogNoEefcRlBxB/view?usp=drivesdk) `Imagens/computer-security/check-p1446.png`

<!-- PDF_PAGE: 1447 -->

# PDF p. 1447

|   Round | Constant (hexadecimal)   |   Number of 1 bits |
|---------|--------------------------|--------------------|
|       0 | 0000000000000001         |                  1 |
|       1 | 0000000000008082         |                  3 |
|       2 | 800000000000808A         |                  5 |
|       3 | 8000000080008000         |                  3 |
|       4 | 000000000000808B         |                  5 |
|       5 | 0000000080000001         |                  2 |
|       6 | 8000000080008081         |                  5 |
|       7 | 8000000000008009         |                  4 |
|       8 | 000000000000008A         |                  3 |
|       9 | 0000000000000088         |                  2 |
|      10 | 0000000080008009         |                  4 |
|      11 | 000000008000000A         |                  3 |
|      12 | 000000008000808B         |                  6 |
|      13 | 800000000000008B         |                  5 |
|      14 | 8000000000008089         |                  5 |
|      15 | 8000000000008003         |                  4 |
|      16 | 8000000000008002         |                  3 |
|      17 | 8000000000000080         |                  2 |
|      18 | 000000000000800A         |                  3 |
|      19 | 800000008000000A         |                  4 |
|      20 | 8000000080008081         |                  5 |

<!-- PDF_PAGE: 1448 -->

# PDF p. 1448

|   21 |   8000000000008080 |   3 |
|------|--------------------|-----|
|   22 |   0000000080000001 |   2 |
|   23 |   8000000080008008 |   4 |

## RC[0] OR RC[1] OR  …  OR RC[23] = 800000008000808B

Thus, only 7 bit positions are active and can affect the value of L [0, 0]. Of course, from round to round, the permutations and substitutions propagate the effects of the  function to all of the lanes and all of the bit positions in the matrix. It is easily seen that the disruption diffuses through and to all lanes of the state after a single round.

<!-- PDF_PAGE: 1449 -->

# PDF p. 1449

J.5 Recommended Reading
[CRUZ11] provides background on the development of SHA-3 and an
overview of the five finalists. [PREN10] provides a good background on the
cryptographic developments that led to the need for a new has algorithm.
[BURR08] discusses the rationale for the new hash standard and NIST’s
strategy for developing it.




Acronyms
                              Page 1449 of 1641

[Original PDF p. 1449 — check-p1449 no Drive](https://drive.google.com/file/d/1NEEDYhoyFfRVdHemxoyVXmSCs-YOIA0K/view?usp=drivesdk) `Imagens/computer-security/check-p1449.png`

<!-- PDF_PAGE: 1450 -->

# PDF p. 1450

| 3DES   | Triple Data Encryption Standard                |
|--------|------------------------------------------------|
| ABAC   | Attribute-Based Access Control                 |
| ACL    | Access Control List                            |
| AES    | Advanced Encryption Standard                   |
| AH     | Authentication Header                          |
| ANSI   | American National Standards Institute          |
| CA     | Certificate Authority                          |
| CBC    | Cipher Block Chaining                          |
| CC     | Common Criteria                                |
| CFB    | Cipher Feedback                                |
| CMAC   | Cipher-Based Message Authentication Code       |
| DAC    | Discretionary Access Control                   |
| DBMS   | Database Management System                     |
| DDoS   | Distributed Denial of Service                  |
| DES    | Data Encryption Standard                       |
| DLP    | Data Loss Prevention                           |
| DMZ    | Demilitarized Zone                             |
| DNS    | Domain Name System                             |
| DoS    | Denial of Service                              |
| DSA    | Digital Signature Algorithm                    |
| DSS    | Digital Signature Standard                     |
| ECB    | Electronic Codebook                            |
| ESP    | Encapsulating Security Payload                 |
| FIPS   | Federal Information Processing Standard        |
| IAB    | Internet Architecture Board                    |
| ICMP   | Internet Control Message Protocol              |
| IDS    | Intrusion Detection System                     |
| IETF   | Internet Engineering Task Force                |
| IoT    | Internet of Things                             |
| IP     | Internet Protocol                              |
| IPS    | Intrusion Prevention System                    |
| IPsec  | IP Security                                    |
| ISO    | International Organization for Standardization |
| ITU    | International Telecommunication Union          |
| ITU-T  | ITU Telecommunication Standardization Sector   |
| IV     | Initialization Vector                          |
| KDC    | Key Distribution Center                        |
| MAC    | Mandatory Access Control                       |
