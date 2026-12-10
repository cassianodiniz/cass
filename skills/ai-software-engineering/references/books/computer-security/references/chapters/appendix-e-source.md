# Message Authentication Codes Based on Block Ciphers

<!-- PDF_PAGE: 1369 -->

# PDF p. 1369

Appendix E: Message
Authentication Codes Based on
Block Ciphers
            1. E.1 Cipher-Based Message Authentication Code (CMAC)
            2. E.2 Counter with Cipher Block Chaining Message
            Authentication Code (CCM)
            3. E.3 Galois Counter Mode (GCM)
In this section, we look at several MACs based on the use of a block cipher.




                               Page 1369 of 1641

[Original PDF p. 1369 — check-p1369 no Drive](https://drive.google.com/file/d/19GwrX7DgLO_TNGJJU75mkZeXF7GFlW-Z/view?usp=drivesdk) `Imagens/computer-security/check-p1369.png`

<!-- PDF_PAGE: 1370 -->

# PDF p. 1370

E.1 Cipher-Based Message
Authentication Code (CMAC)
The Cipher-based Message Authentication Code (CMAC) mode of
operation was defined for use with AES and triple DES, though it may be used
with any block cipher. It is specified in NIST SP 800-38B.

First, let us consider the operation of CMAC when the message is an integer
multiple n of the cipher block length b. For 𝐴𝐸𝑆, 𝑏 = 128,and for triple
𝐷𝐸𝑆, 𝑏 = 64. 𝑇he message is divided into n blocks (𝑀1 , 𝑀2 , … , 𝑀𝑛 ). 𝑇he
algorithm makes use of a k-bit encryption key K and a b-bit constant 𝐾1 .For
AES, the key size k is 128, 192, or 256 bits; for triple DES, the key size is 112
or 168 bits. CMAC is calculated as follows (see Figure E.1):

                       𝐶1   =           E(𝐾, 𝑀1 )
                       𝐶2   =        E(𝐾, [𝑀2 ⊕ 𝐶1 ])
                       𝐶3   =        E(𝐾, [𝑀3 ⊕ 𝐶2 ])
                        ⋮
                       𝐶𝑛   =    E(𝐾, [𝑀𝑛 ⊕ 𝐶𝑛−1 ⊕ 𝐾1 ])
                       𝑇    =          MSB 𝑇𝑙𝑒𝑛 (𝐶𝑛 )




                                 Page 1370 of 1641

[Original PDF p. 1370 — check-p1370 no Drive](https://drive.google.com/file/d/1O3v9RS0LsMiRXBNLH2vVw-SRjwj3hdIC/view?usp=drivesdk) `Imagens/computer-security/check-p1370.png`

<!-- PDF_PAGE: 1371 -->

# PDF p. 1371

Figure E.1 Cipher-Based Message Authentication Code (CMAC)




Where

               𝑇 = message authentication code, also referred to as the tag,

                            𝑇len = bit length of 𝑇, and

                𝑀𝑆𝐵𝑠 (𝑋) = the 𝑠 leftmost bits of the bit string 𝑋.


If the message is not an integer multiple of the cipher block length, then the
final block is padded to the right (least significant bits) with a 1 and as many 0s
as necessary so the final block is also of length b. The CMAC operation then
proceeds as before, except that a different b-bit key,     , is used instead of



To generate the two b-bit keys, the block cipher is applied to the block that
consists entirely of 0 bits. The first subkey is derived from the resulting

                                 Page 1371 of 1641

### Visual source notes

The inset contains X₃ in the next step of the example.

CMAC differs in its treatment of a complete final block and a padded final block.

[Original PDF p. 1371 — asset-p1357-02 no Drive](https://drive.google.com/file/d/1LeJYmjs25kcyVgEJWmRuNhIcKyiM0c7O/view?usp=drivesdk) `Imagens/computer-security/asset-p1357-02.png` · [Original PDF p. 1371 — asset-p1371-01 no Drive](https://drive.google.com/file/d/1w_a3JgojNsovNUzdSRtyTIbTKREmQmBp/view?usp=drivesdk) `Imagens/computer-security/asset-p1371-01.png` · [Original PDF p. 1371 — check-p1371 no Drive](https://drive.google.com/file/d/1bJGJOz8WaHnIcMRGKqMCGpqd9qSDFDrw/view?usp=drivesdk) `Imagens/computer-security/check-p1371.png`

<!-- PDF_PAGE: 1372 -->

# PDF p. 1372

ciphertext by a left shift of one bit and, conditionally, by XORing a constant
that depends on the block size. The second subkey is derived in the same
manner from the first subkey.




                                Page 1372 of 1641

[Original PDF p. 1372 — check-p1372 no Drive](https://drive.google.com/file/d/1dTAbF42tM1EFQ2yxcUBkhP1151Xa5RUY/view?usp=drivesdk) `Imagens/computer-security/check-p1372.png`

<!-- PDF_PAGE: 1373 -->

# PDF p. 1373

## E.2 Counter with Cipher Block Chaining Message Authentication Code (CCM)

The Counter with Cipher Block Chaining Mode (CCM) mode of operation was standardized by NIST specifically to support the security requirements of IEEE 802.11 WiFi wireless local area networks but can be used in any networking application requiring authenticated encryption. It is defined in NISTSP800-38C. Authenticated encryption is a term used to describe encryption systems that simultaneously protect confidentiality and authenticity (integrity) of communications, as we describe in Chapter 21. Many applications and protocols require both forms of security, but until recently, the two services have been designed separately.

The key algorithmic ingredients of CCM are the AES encryption algorithm (see Section 20.3), the CTR mode of operation (see Section 20.5), and the CMAC authentication algorithm. A single key K is used for both encryption and MAC algorithms. The input to the CCM encryption process consists of three elements:

1. Data that will be both authenticated and encrypted. This is the plaintext message P of data block.
2. Associated data A that will be authenticated but not encrypted. An example is a protocol header that must be transmitted in the clear for proper protocol operation but which needs to be authenticated.
3. A nonce N that is assigned to the payload and the associated data. This is a unique value that is different for every instance during the lifetime of a protocol association

<!-- PDF_PAGE: 1374 -->

# PDF p. 1374

and is intended to prevent replay attacks and certain other types of attacks.

Figure E.2 illustrates the operation of CCM. For authentication, the input includes the nonce, the plaintext, and the associated data. This input is formatted as a sequence of blocks through . The first block contains the nonce plus some formatting bits that indicate the lengths of the N , P , and A elements. This is followed by zero or more blocks that contain P , followed by zero of more blocks that contain A . The resulting sequence of blocks serves as input to the CMAC algorithm, which produces a MAC value with length Tlen , which is less than or equal to the block length (see Figure E.2a).

Figure E.2 Counter with Cipher Block Chaining-MessageAuthentication Code (CCM)

<!-- PDF_PAGE: 1375 -->

# PDF p. 1375

For encryption, a sequence of counters is generated that must be independent of the nonce. The authentication tag is encrypted in CTR mode using the single counter The Tlen most significant bits of the output are XORed with the tag to produce an encrypted tag. The remaining counters are used for the CTR mode encryption of the plaintext (see Figure 20.9). The encrypted plaintext is concatenated with the encrypted tag to form the ciphertext output (see Figure E.2b).

### Visual source notes

CCM combines authentication of formatted inputs with counter-mode protection of plaintext and tag.

[Original PDF p. 1375 — asset-p1375-01 no Drive](https://drive.google.com/file/d/1clqhqMOPhmRwtsws8mnPfgS6I9n9nAUs/view?usp=drivesdk) `Imagens/computer-security/asset-p1375-01.png` · [Original PDF p. 1375 — check-p1375 no Drive](https://drive.google.com/file/d/1Kwh3n8AowDAnTi-SY6fYYH7HQOAdqM1x/view?usp=drivesdk) `Imagens/computer-security/check-p1375.png`

<!-- PDF_PAGE: 1376 -->

# PDF p. 1376

## E.3 Galois Counter Mode (GCM)

The Galois Counter Mode (GCM) mode of operation is also an authenticated encryption mode. It is standardized by NIST in NISTSP800-38D and is designed to be parallelizable so that it can provide high throughput with low cost and low latency. In essence, the message is encrypted in a variant of the CTR mode. The resulting ciphertext is multiplied with key material and message length information over to generate the authenticator tag. The standard also specifies a mode of operation that supplies the MAC only, known as GMAC.

The GCM mode makes use of two functions: GHASH, which is a keyed hash function, and GCTR, which is essentially the CTR mode with the counters determined by a simple increment by one operation.

takes a input the hash key H and a bit string X such that bits for some positive integer m and produces a 128-bit MAC value. The function may be specified as follows (Figure E.3a):

1. Let denote the unique sequence of blocks such that . m−1
2. Let be a block of 128 zeros, designated as .
3. For , where designates multiplication in
4. Return .

<!-- PDF_PAGE: 1377 -->

# PDF p. 1377

Figure E.3 GCM Authentication and Encryption Functions




The                function can be expressed as


(𝑋1 • 𝐻   𝑚   ) ⊕ (𝑋2 • 𝐻   𝑚−1   ) ⊕ . . .⊕ (𝑋𝑚−1 • 𝐻   2   ) ⊕ (𝑋𝑚 • 𝐻)


This formulation has desirable performance implications. If the same hash key
is to be used to authenticate multiple messages, then the values           can
be precalculated one time for use with each message to be authenticated. Then,
the blocks of the data to be authenticated (             ) can be processed in
parallel, because the computations are independent of one another.


                                     Page 1377 of 1641

### Visual source notes

The GCM component diagram shows GHASH and the counter-based GCTR transform.

[Original PDF p. 1377 — asset-p1377-01 no Drive](https://drive.google.com/file/d/1RmrxJB5QFwxz6p1Im0HWXqayWBLSJp5g/view?usp=drivesdk) `Imagens/computer-security/asset-p1377-01.png` · [Original PDF p. 1377 — check-p1377 no Drive](https://drive.google.com/file/d/18c8W-qt_TPjSUYKR9he3U7vROcgqDx0r/view?usp=drivesdk) `Imagens/computer-security/check-p1377.png`

<!-- PDF_PAGE: 1378 -->

# PDF p. 1378

takes a input a secret key K and a bit string X arbitrary length
and returns a ciphertext Y of bit length       . The function may be specified as
follows (Figure E.3b):

   1. If X is the empty string, then return the empty string as Y.
   2. Let                       . That is, n is the smallest integer greater than or
      equal to              .
   3. Let 𝑋1 , 𝑋2 , … , 𝑋𝑛−1 , 𝑋𝑛∗ denote the unique sequence of bit strings such
      that

                             𝑋 = 𝑋1 ||𝑋2 ||. . . ||𝑋𝑛−1 ||𝑋𝑛∗ ;

   𝑋1 , 𝑋2 , . . . , 𝑋𝑛−1 , are complete 128-bit blocks.

   4. Let               .
   5. For       to n, let 𝐶𝐵𝑖 = inc32 (𝐶𝐵𝑖−1 ), where the inc32 (𝑆)function
      increments the rightmost 32 bits of S by 1 mod , and the remaining bits
      are unchanged.
   6. For 𝑖 = 1 to 𝑛 − 1, do 𝑌𝑖 = 𝑋𝑖 ⊕ E(𝐾, 𝐶𝐵𝑖 ).
   7. Let . 𝑌𝑛∗ = 𝑋𝑛∗ ⊕ MSBlen(𝑋𝑛∗) (E(𝐾, 𝐶𝐵𝑛 )) 𝑌𝑛∗ = 𝑋𝑛∗ ⊕
      MSBlen(𝑋𝑛∗ )(E(𝐾, 𝐶𝐵𝑛 ))
   8. Let 𝑌 = 𝑌1 || 𝑌2 || . . . || 𝑌𝑛−1 || 𝑌𝑛∗
   9. Return Y.



Note that the counter values can be quickly generated and that the encryption
operations can be performed in parallel.

We can now define the overall authenticated encryption function (Figure E.4).
The input consists of a secret key K, an initialization vector IV, a plaintext P,
and additional authenticated data A. The notation        means the s-bit binary
representation of the nonnegative integer x. The steps are as follows:

   1. Let                   .
   2. Define a block,      , as

   1. If               , then let                 .
   2. If               , then let                                 , and
      let                                             .

   3. Let                               .

                                    Page 1378 of 1641

[Original PDF p. 1378 — check-p1378 no Drive](https://drive.google.com/file/d/1ZrvxwqHTsbDVB9NxKtrRgAnpidUXPMyf/view?usp=drivesdk) `Imagens/computer-security/check-p1378.png`

<!-- PDF_PAGE: 1379 -->

# PDF p. 1379

4. Let                             and let
   5. Define a block, S, as



   6. Let                           , where t is the supported tag length.
   7. Return (C, T).

Figure E.4 Galois Counter—Message Authentication Code (GCM)




The diagram consists of two major steps where the G HASH function takes two
inputs to produce a tag in the output. In step 1, the G HASH key, denoted by H,
is generated by encrypting a block of all zeros with the secret key K. In step 2,
the initialization vector Roman numeral 4 and a plaintext both result to produce
G C T R. The plaintext produces G C T R with the help of a key K while the
initialization vector is encoded first and then generates the precounter block J
subscript 0, which is further sent to the incr function, and with the help of the
key K produces G C T R. The G C T R produces an additional authenticated
data denoted by A, 0 superscript v, a ciphertext denoted by C, 0 superscript u,

                                Page 1379 of 1641

### Visual source notes

The GCM authenticated-encryption figure combines associated data, ciphertext, GHASH, GCTR, and a tag.

[Original PDF p. 1379 — asset-p1379-01 no Drive](https://drive.google.com/file/d/1pa5T0zhejlRDIJ9Al8GXLmOWYGoR_4ka/view?usp=drivesdk) `Imagens/computer-security/asset-p1379-01.png` · [Original PDF p. 1379 — check-p1379 no Drive](https://drive.google.com/file/d/1g-_9tj2tVr5kPO_xSJGjFV3T_ZN-1iCk/view?usp=drivesdk) `Imagens/computer-security/check-p1379.png`

<!-- PDF_PAGE: 1380 -->

# PDF p. 1380

bit string A of length 64 bits, and bit string C of length 64 bits. The outputs
from Step 1 and Step 2 are sent to G C T R with the key K and block J subscript
0, which are further sent through M S B subscript t before giving out the output
tag.

In step 1, the hash key is generated by encrypting a block of all zeros with the
secret key K. In step 2, the precounter block        is generated from the IV. In
particular, when the length of the IV is 96 bits, then the padding string           is
appended to the IV to form the precounter block. Otherwise, the IV is padded
with the minimum number of 0 bits, possibly none, so that the length of the
resulting string is a multiple of 128 bits (the block size); this string in turn is
appended with 64 additional 0 bits, followed by the 64-bit representation of the
length of the IV, and the GHASH function is applied to the resulting string to
form the precounter block.

Thus, GCM is based on the CTR mode of operation and adds a MAC that
authenticates both the message and additional data that requires only
authentication. The function that computes the hash uses only multiplication in
a Galois field. This choice was made because the operation of multiplication is
easy to perform within a Galois field and is easily implemented in hardware.
The CTR-based authenticated encryption approach is the most efficient mode of
operation for high-speed packet networks.




                                  Page 1380 of 1641

[Original PDF p. 1380 — check-p1380 no Drive](https://drive.google.com/file/d/1Q4aB9XUUKZLfzRtwzDmz09t1-cMdYXa_/view?usp=drivesdk) `Imagens/computer-security/check-p1380.png`
