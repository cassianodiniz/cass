# Public-Key Cryptography and Message Authentication

<!-- PDF_PAGE: 1097 -->

# PDF p. 1097

mode of operation of DES with an initialization vector of zero (see Figure 20.6).
The data (e.g., message, record, file, or program) to be authenticated are
grouped into contiguous 64-bit blocks: 𝑃1 , 𝑃2 , . . . , 𝑃𝑁 . If necessary, the final
block is padded on the right with 0s to form a full 64-bit block. The MAC
consists of either the entire ciphertext block 𝐶𝑁 or the leftmost M bits of the
block with 16 ≤ 𝑀 ≤ 64 .Show the same result can be produced using the
cipher feedback mode.

20.16 Key distribution schemes using an access control center and/or a key
distribution center have central points vulnerable to attack. Discuss the security
implications of such centralization.

20.17 Suppose someone suggests the following way to confirm that the two of
you are both in possession of the same secret key. You create a random bit
string the length of the key, XOR it with the key, and send the result over the
channel. Your partner XORs the incoming block with the key (which should be
the same as your key) and sends it back. You check, and, if what you receive is
your original random string, you have verified that your partner has the same
secret key, yet neither of you has ever transmitted the key. Is there a flaw in this
scheme?




   Chapter 21
Public-Key Cryptography and Message Authentication


                                  Page 1097 of 1641

[Original PDF p. 1097 — check-p1097 no Drive](https://drive.google.com/file/d/1a1ckQlswWJU7PX7oIZMj610IXpaL10xH/view?usp=drivesdk) `Imagens/computer-security/check-p1097.png`

<!-- PDF_PAGE: 1098 -->

# PDF p. 1098

- 21.1 Secure Hash Functions

Simple Hash Functions The SHA Secure Hash Function SHA-3

- 21.2 HMAC

HMAC Design Objectives HMAC Algorithm Security of HMAC

- 21.3 Authenticated Encryption
- 21.4 The RSA Public-Key Encryption Algorithm
- Description of the Algorithm The Security of RSA
- 21.5 Diffie-Hellman and Other Asymmetric Algorithms
- Diffie-Hellman Key Exchange Other Public-Key Cryptography Algorithms
- 21.6 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Understand the operation of SHA-1 and SHA-2.
- Present an overview of the use of HMAC for message authentication.
- Present an overview of authenticated encryption and the OCB mode.
- Describe the RSA algorithm.
- Describe the Diffie-Hellman algorithm.

This chapter provides technical detail on the topics introduced in Sections 2.2 through 2.4.

<!-- PDF_PAGE: 1099 -->

# PDF p. 1099

## 21.1 Secure Hash Functions

The one-way hash function, or secure hash function, is important not only in message authentication but also in digital signatures. The requirements for, and security of, secure hash functions are discussed in Section 2.2. Here, we look at several hash functions, concentrating on perhaps the most widely used family of hash functions, Secure Hash Algorithm (SHA).

<!-- PDF_PAGE: 1100 -->

# PDF p. 1100

Simple Hash Functions
All hash functions operate using these general principles. The input (message,
file, etc.) is viewed as a sequence of n-bit blocks. The input is processed one
block at a time in an iterative fashion to produce an n-bit hash function.
One of the simplest hash functions is the bit-by-bit exclusive-OR (XOR) of
every block. This can be expressed as follows:

                           𝐶𝑖 = 𝑏𝑖1 ⊕ 𝑏𝑖2 ⊕ … ⊕ 𝑏𝑖𝑚
Where


                  𝐶i    = 𝑖th bit of the hash code, 1 ≤ 𝑖 ≤ 𝑛,
                  𝑚     = number of 𝑛-bit blocks in the input,
                  𝑏ij   =        𝑖th bit in 𝑗th block, and
                  ⊕     =            XOR operation.




Figure 21.1 illustrates this operation; it produces a simple parity for each bit
position and is known as a longitudinal redundancy check. It is reasonably
effective for random data as a data integrity check. Each n-bit hash value is
equally likely. Thus, the probability that a data error will result in an unchanged
hash value is     . With more predictably formatted data, the function is less
effective. For example, in most normal text files, the high-order bit of each octet
is always zero. So if a 128-bit hash value is used, instead of an effectiveness of
     , the hash function on this type of data has an effectiveness of




                                 Page 1100 of 1641

### Verified original source excerpt

**Simple bitwise XOR hash example**

$$C_i=b_{i1}\oplus b_{i2}\oplus\cdots\oplus b_{im}.$$

The example illustrates how to combine the \(i\)th position across \(m\) input blocks. The following page explains why such a simple operation is unsuitable as a security hash.

[Original PDF p. 1100 — check-p1100 no Drive](https://drive.google.com/file/d/1InTX1aWGU4uYtD_HQ_Tu9IR8T8s2QxdQ/view?usp=drivesdk) `Imagens/computer-security/check-p1100.png`

<!-- PDF_PAGE: 1101 -->

# PDF p. 1101

Figure 21.1 Simple Hash Function Using Bitwise XOR

|         | Bit1   | Bit2   |           | Bit n   |
|---------|--------|--------|-----------|---------|
| Block 1 | b11    | b21    |           | bn1     |
| Block 2 | b12    | b{22   |           | bn2     |
|         | b1m    | b2m    |           | bnm     |
| Block m | C1     | C2     | Hash code | "       |

A simple way to improve matters is to perform a 1-bit circular shift, or rotation, on the hash value after each block is processed. The procedure can be summarized as follows:

1. Initially set the n -bit hash value to zero.
2. Process each successive n -bit block of data as follows:
- a. Rotate the current hash value to the left by 1 bit.
- b. XOR the block into the hash value.

This has the effect of 'randomizing' the input more completely and overcoming any regularities that appear in the input.

Although the second procedure provides a good measure of data integrity, it is virtually useless for data security when an encrypted hash code is used with a plaintext message as in Figures 2.5a and b. Given a message, it is an easy matter to produce a new message that yields that hash code: Simply prepare the desired alternate message, then append an n -bit block that forces the new message plus block to yield the desired hash code.

Although a simple XOR or rotated XOR (RXOR) is insufficient if only the hash code is encrypted, you may still feel that such a simple function could be useful when the message as well as the hash code is encrypted. But one must be careful. A technique originally proposed by the National Bureau of Standards used the simple XOR applied to 64-bit blocks of the message and then an encryption of the entire message that used the cipher block chaining (CBC) mode. We can define the scheme as follows: Given a message consisting of a sequence of 64-bit blocks define the hash code C as the block-byblock XOR or all blocks and append the hash code as the final block:

### Visual source notes

The bit-wise XOR example combines message blocks to produce a simple illustrative hash code.

[Original PDF p. 1101 — asset-p1101-01 no Drive](https://drive.google.com/file/d/1HFuFiLYeaQthFfU4RgYif4TjjC4dlLG-/view?usp=drivesdk) `Imagens/computer-security/asset-p1101-01.png` · [Original PDF p. 1101 — check-p1101 no Drive](https://drive.google.com/file/d/1UMMRKN4kayySAR1x0DDG3wlP9qGkrpb1/view?usp=drivesdk) `Imagens/computer-security/check-p1101.png`

<!-- PDF_PAGE: 1102 -->

# PDF p. 1102

𝑋1    =      𝐼𝑉 ⊕ D(𝐾, 𝑌1 )
                          𝑋𝑖    =     𝑌𝑖−1 ⊕ D(𝐾, 𝑌𝑖 )
                         𝑋𝑁+1   =    𝑌𝑁 ⊕ D(𝐾, 𝑌𝑁+1 )

But      is the hash code:

 𝑋𝑁+1    =                      𝑋1 ⊕ 𝑋2 ⊕ … ⊕ 𝑋𝑁
         = [𝐼𝑉 ⊕ D(𝐾, 𝑌1 )] ⊕ [𝑌1 ⊕ D(𝐾, 𝑌2 )] ⊕ … ⊕ [𝑌𝑁−1 ⊕ D(𝐾, 𝑌𝑁 )]
Because the terms in the preceding equation can be XORed in any order, it
follows that the hash code would not change if the ciphertext blocks were
permuted.




                                Page 1102 of 1641

[Original PDF p. 1102 — check-p1102 no Drive](https://drive.google.com/file/d/1Swa5spaRZqpl-P_eyj_zc8yq1W1Y4MoU/view?usp=drivesdk) `Imagens/computer-security/check-p1102.png`

<!-- PDF_PAGE: 1103 -->

# PDF p. 1103

## The SHA Secure Hash Function

In recent years, the most widely used family of hash function has been the Secure Hash Algorithm (SHA). Indeed, because virtually every other widely used hash function had been found to have substantial cryptanalytic weaknesses, SHA was more or less the last remaining standardized hash algorithm by 2005. SHA was developed by the National Institute of Standards and Technology (NIST) and published as FIPS 180 in 1993. When weaknesses were discovered in SHA (now known as SHA-0), a revised version was issued as FIPS 180-1 in 1995 and is referred to as SHA-1. The actual standards document is entitled 'Secure Hash Standard.' SHA-1 is also specified in RFC 3174 ( US Secure Hash Algorithm 1 (SHA1) , 2001), which essentially duplicates the material in FIPS 180-1 but adds a C code implementation.

SHA-1 produces a hash value of 160 bits. In 2002, NIST produced a revised version of the standard, FIPS 180-2, that defined three new versions of SHA with hash value lengths of 256, 384, and 512 bits known as SHA-256, SHA384, and SHA-512, respectively (see Table 21.1). Collectively, these hash algorithms are known as SHA-2. These new versions have the same underlying structure and use the same types of modular arithmetic and logical binary operations as SHA-1. A revised document was issued as FIPS 180-3 in 2008, which added a 224-bit version of SHA-256, whose hash value is obtained by truncating the 256-bit hash value of SHA-256. SHA-1 and SHA-2 are also specified in RFC 6234 ( US Secure Hash Algorithms (SHA and SHA-based HMAC and HKDF ), 2011), which essentially duplicates the material in FIPS 180-3 but adds a C code implementation. The most recent version is FIPS 180-4 [ Secure Hash Standard (SHS) , August 2015], which added two variants of SHA-512 with 224-bit and 256-bit hash sizes, as SHA-512 is more efficient than SHA-256 on many 64-bit systems.

<!-- PDF_PAGE: 1104 -->

# PDF p. 1104

Table 21.1

           Comparison of SHA Parameters




                                                                                 SHA-     SHA-
                 SHA-1      SHA-224     SHA-256       SHA-384     SHA-512
                                                                                512/224   512/256


Message
size


Word size          32          32          32           64           64            64          64


Block size         512         512        512          1024         1024         1024         1024

Message
digest             160         224        256           384         512           224         256
size

Number
                   80          64          64           80           80            80          80
of steps

Security           80          112        128           192         256           112         128



              Notes:     1. All sizes are measured in bits.
                         2. Security refers to the fact that a birthday attack on a message
                            digest of size n produces a collision with a work factor of
                            approximately         .


           In 2005, NIST announced the intention to phase out approval of SHA-1 and
           move to a reliance on SHA-2 by 2010. Shortly thereafter, a research team
           described an attack in which two separate messages could be found that deliver
           the same SHA-1 hash using operations, far fewer than the operations
           previously thought needed to find a collision with an SHA-1 hash [WANG05].
           This result has hastened the transition to SHA-2.
           In this section, we provide a description of SHA-512. The other versions are
           quite similar. The algorithm takes as input a message with a maximum length of
                                           Page 1104 of 1641

[Original PDF p. 1104 — check-p1104 no Drive](https://drive.google.com/file/d/1lKUYEQ3Jj7NsfU7IXDiOULxz02DFAHgf/view?usp=drivesdk) `Imagens/computer-security/check-p1104.png`

<!-- PDF_PAGE: 1105 -->

# PDF p. 1105

less than bits and produces as output a 512-bit message digest. The input is
processed in 1024-bit blocks. Figure 21.2 depicts the overall processing of a
message to produce a digest. The processing consists of the following steps:



   • Step 1: Append padding bits. The message is padded so its length is
     congruent to 896 modulo 1024                              Padding is always
     added, even if the message is already of the desired length. Thus, the
     number of padding bits is in the range of 1 to 1024. The padding consists
     of a single 1-bit followed by the necessary number of 0-bits.
   • Step 2: Append length. A block of 128 bits is appended to the message.
     This block is treated as an unsigned 128-bit integer (most significant byte
     first) and contains the length of the original message (before the padding).

The outcome of the first two steps yields a message that is an integer multiple of
1024 bits in length. In Figure 21.2, the expanded message is represented as the
sequence of 1024-bit blocks                  so the total length of the expanded
message is

      • Step 3: Initialize hash buffer. A 512-bit buffer is used to hold
      intermediate and final results of the hash function. The buffer can be
      represented as eight 64-bit registers (a, b, c, d, e, f, g, h). These registers
      are initialized to the following 64-bit integers (hexadecimal values).




      • Step 4: Process message in 1024-bit (128-word) blocks. The heart of
      the algorithm is a module that consists of 80 rounds; this module is
      labeled F in Figure 21.2. The logic is illustrated in Figure 21.3.

Each round takes as input the 512-bit buffer value abcdefgh and updates the
contents of the buffer. At input to the first round, the buffer has the value of the
intermediate hash value,       Each round t makes use of a 64-bit value
derived from the current 1024-bit block being processed            Each round also
makes use of an additive constant      where             indicates one of the 80
rounds. These words represent the first 64 bits of the fractional parts of the cube
roots of the first 80 prime numbers. The constants provide a “randomized” set
of 64-bit patterns, which should eliminate any regularities in the input data. The
operations performed during a round consist of circular shifts and primitive
Boolean functions based on AND, OR, NOT, and XOR.

                                  Page 1105 of 1641

### Verified original source excerpt

**Initial SHA-512 hash words**

| Word | Hexadecimal value |
| --- | --- |
| a | 6A09E667F3BCC908 |
| b | BB67AE8584CAA73B |
| c | 3C6EF372FE94F82B |
| d | A54FF53A5F1D36F1 |
| e | 510E527FADE682D1 |
| f | 9B05688C2B3E6C1F |
| g | 1F83D9ABFB41BD6B |
| h | 5BE0CD19137E2179 |

### Visual source notes

The image prints the eight initial SHA-512 hash words in hexadecimal.

[Original PDF p. 1105 — asset-p1105-01 no Drive](https://drive.google.com/file/d/1TDkqCncsLkg889z8gJcpUaKbRW8U5818/view?usp=drivesdk) `Imagens/computer-security/asset-p1105-01.png` · [Original PDF p. 1105 — check-p1105 no Drive](https://drive.google.com/file/d/1RJLsJ5QyWftzUZ6rKg2HvtRgYV9Ngq82/view?usp=drivesdk) `Imagens/computer-security/check-p1105.png`

<!-- PDF_PAGE: 1106 -->

# PDF p. 1106

1. The output of the eightieth round is added to the input to the first round to produce The addition is done independently for each of the eight words in the buffer with each of the corresponding words in using addition modulo
1. · Step 5: Output. After all N 1024-bit blocks have been processed, the output from the N th stage is the 512-bit message digest.

Figure 21.2

## Message Digest Generation Using SHA-512



Figure 21.3 SHA-512 Processing of a Single 1024-Bit Block

X

### Visual source notes

SHA-512 pads and divides the input into 1,024-bit blocks before chaining the compression results.

[Original PDF p. 1106 — asset-p1106-01 no Drive](https://drive.google.com/file/d/139UlG8Za47fGE8fEXcJZoNN28lLGQZRF/view?usp=drivesdk) `Imagens/computer-security/asset-p1106-01.png` · [Original PDF p. 1106 — check-p1106 no Drive](https://drive.google.com/file/d/1xMrRkyaW9qwDM_FBo0aWKzM9u0m9eR-w/view?usp=drivesdk) `Imagens/computer-security/check-p1106.png`

<!-- PDF_PAGE: 1107 -->

# PDF p. 1107

The SHA-512 algorithm has the property that every bit of the hash code is a
function of every bit of the input. The complex repetition of the basic function F
produces results that are well mixed; that is, it is unlikely that two messages

                                Page 1107 of 1641

### Visual source notes

The SHA-512 compression diagram shows the message schedule and 80 rounds.

[Original PDF p. 1107 — asset-p1107-01 no Drive](https://drive.google.com/file/d/1ZorL4IBEvSlkxlROAMYCqAL8H8i-n6cb/view?usp=drivesdk) `Imagens/computer-security/asset-p1107-01.png` · [Original PDF p. 1107 — check-p1107 no Drive](https://drive.google.com/file/d/1ALdDnP4hlcTMsnRbHFlSRVVTRtGw_4WR/view?usp=drivesdk) `Imagens/computer-security/check-p1107.png`

<!-- PDF_PAGE: 1108 -->

# PDF p. 1108

chosen at random, even if they exhibit similar regularities, will have the same hash code. Unless there is some hidden weakness in SHA-512, which has not so far been published, the difficulty of coming up with two messages having the same message digest is on the order of operations, while the difficulty of finding a message with a given digest is on the order of operations.

<!-- PDF_PAGE: 1109 -->

# PDF p. 1109

## SHA-3

SHA-2, particularly the 512-bit version, would appear to provide unassailable security. However, SHA-2 shares the same structure and mathematical operations as its predecessors, and this is a cause for concern. Because it would take years to find a suitable replacement for SHA-2, should it become vulnerable, NIST announced in 2007 a competition to produce the next generation NIST hash function, to be called SHA-3 . The basic requirements that needed to be satisfied by any candidate for SHA-3 are the following:

1. It must be possible to replace SHA-2 with SHA-3 in any application by a simple drop-in substitution. Therefore, SHA-3 must support hash value lengths of 224, 256, 384, and 512 bits.
2. SHA-3 must preserve the online nature of SHA-2. That is, the algorithm must process comparatively small blocks (512 or 1024 bits) at a time instead of requiring that the entire message be buffered in memory before processing it.

After an extensive consultation and vetting process, NIST selected a winning submission and formally published SHA-3 as FIPS 202 ( SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions , August 2015).

The structure and functions used for SHA-3 are substantially different from those shared by SHA-2 and SHA-1. Thus, if weaknesses are discovered in either SHA-2 or SHA-3, users have the option to switch to the other standard. SHA-2 has held up well, and NIST considers it secure for general use. So for now, SHA-3 is a complement to SHA-2 rather than a replacement. The relatively compact nature of SHA-3 may make it useful for so-called 'embedded' or smart devices that connect to electronic networks but are not themselves fullfledged computers. Examples include sensors in a building-wide security system and home appliances that can be controlled remotely. A detailed presentation of SHA-3 is provided in Appendix J.

<!-- PDF_PAGE: 1110 -->

# PDF p. 1110

## 21.2 HMAC

In this section, we look at the hash code approach to message authentication. Appendix E looks at message authentication based on block ciphers. In recent years, there has been increased interest in developing a MAC derived from a cryptographic hash code, such as SHA-1. The motivations for this interest are as follows:

- Cryptographic hash functions generally execute faster in software than conventional encryption algorithms, such as AES.
- Library code for cryptographic hash functions is widely available.

A hash function such as SHA-1 was not designed for use as a MAC and cannot be used directly for that purpose because it does not rely on a secret key. There have been a number of proposals for the incorporation of a secret key into an existing hash algorithm. The approach that has received the most support is HMAC [BELL96]. HMAC has been issued as RFC 2104 (HMAC: KeyedHashing for Message Authentication, 1997), has been chosen as the mandatoryto-implement MAC for IP Security, and is used in other Internet protocols, such as Transport Layer Security (TLS) and Secure Electronic Transaction (SET).

<!-- PDF_PAGE: 1111 -->

# PDF p. 1111

## HMAC Design Objectives

RFC 2104 lists the following design objectives for HMAC:

- To use, without modifications, available hash functions-in particular, hash functions that perform well in software and for which code is freely and widely available.
- To allow for easy replaceability of the embedded hash function in case faster or more secure hash functions are found or required.
- To preserve the original performance of the hash function without incurring a significant degradation.
- To use and handle keys in a simple way.
- To have a well-understood cryptographic analysis of the strength of the authentication mechanism based on reasonable assumptions on the embedded hash function.

The first two objectives are important to the acceptability of HMAC. HMAC treats the hash function as a 'black box.' This has two benefits. First, an existing implementation of a hash function can be used as a module in implementing HMAC. In this way, the bulk of the HMAC code is prepackaged and ready to use without modification. Second, if it is ever desired to replace a given hash function in an HMAC implementation, all that is required is to remove the existing hash function module and drop in the new module. This could be done if a faster hash function were desired. More important, if the security of the embedded hash function were compromised, the security of HMAC could be retained simply by replacing the embedded hash function with a more secure one.

The last design objective in the preceding list is, in fact , the main advantage of HMAC over other proposed hash-based schemes. HMAC can be proven secure provided that the embedded hash function has some reasonable cryptographic strengths. We return to this point later in this section, but first we examine the structure of HMAC.

<!-- PDF_PAGE: 1112 -->

# PDF p. 1112

HMAC Algorithm
Figure 21.4 illustrates the overall operation of HMAC. Let us define the following terms:




Figure 21.4 HMAC Structure




                                     Page 1112 of 1641

### Verified original source excerpt

**Notation printed for HMAC**

| Symbol | Meaning in source |
| --- | --- |
| H | Embedded hash function, e.g., SHA-512 |
| M | Message input to HMAC, including padding specified in the embedded hash function |
| Yᵢ | ith block of M, 0 ≤ i ≤ L − 1 |
| L | Number of blocks in M |
| b | Number of bits in a block |
| n | Length of the hash code produced by the embedded hash function |
| K | Secret key. The text describes hashing keys longer than b and recommends a key length of at least n bits. |
| K⁺ | The source describes leading zeros until the result is b bits in length. |
| ipad | 00110110 (36 hexadecimal), repeated b/8 times |
| opad | 01011100 (5C hexadecimal), repeated b/8 times |

Read the table as the notation of this edition. For production use, rely on a verified standard-library HMAC implementation.

### Visual source notes

The HMAC notation panel defines the embedded hash, key, blocks, pads, and lengths.

A second source rendering repeats the HMAC notation panel.

[Original PDF p. 1112 — asset-p1112-01 no Drive](https://drive.google.com/file/d/1ggSzr5CntXCsW8yLCyTXJ8obXqFbLJBk/view?usp=drivesdk) `Imagens/computer-security/asset-p1112-01.png` · [Original PDF p. 1112 — asset-p1112-02 no Drive](https://drive.google.com/file/d/1WE3qaYoIBvHLOAbeKU36f5BOdalNac6q/view?usp=drivesdk) `Imagens/computer-security/asset-p1112-02.png` · [Original PDF p. 1112 — check-p1112 no Drive](https://drive.google.com/file/d/1zWHPVTVKVjXBK4D4UmhAfwiBvK50IKZh/view?usp=drivesdk) `Imagens/computer-security/check-p1112.png`

<!-- PDF_PAGE: 1113 -->

# PDF p. 1113

Then, HMAC can be expressed as follows:



In words, HMAC(K, ,M) =H[(K + opad) +) ipad)

### Verified original source excerpt

**HMAC formula in the original figure**

$$\mathrm{HMAC}(K,M)=H[(K^+\oplus\mathrm{opad})\,\Vert\,H[(K^+\oplus\mathrm{ipad})\,\Vert\,M]].$$

The source notation uses \(H\) for the embedded hash and \(K^+\) for the normalized key presented in its notation on physical page 1112.

### Visual source notes

The HMAC diagram uses inner and outer keyed hash operations and the two pads.

The displayed HMAC equation combines the padded key, two pad constants, and message.

[Original PDF p. 1113 — asset-p1113-01 no Drive](https://drive.google.com/file/d/1n-yq8cDv0Z8671E7OUGq1-Z8TElIGy-k/view?usp=drivesdk) `Imagens/computer-security/asset-p1113-01.png` · [Original PDF p. 1113 — asset-p1113-02 no Drive](https://drive.google.com/file/d/1o1i2l8Ck2faRNCGLD9k4a-pKnZIYPBKI/view?usp=drivesdk) `Imagens/computer-security/asset-p1113-02.png` · [Original PDF p. 1113 — check-p1113 no Drive](https://drive.google.com/file/d/16AyYnu5pKQIQoRzj9GqZmLSdKFuWtZHv/view?usp=drivesdk) `Imagens/computer-security/check-p1113.png`

<!-- PDF_PAGE: 1114 -->

# PDF p. 1114

1. Append zeros to the left end of K to create a b -bit string (e.g., if K is of length 160 bits and then K will be appended with 44 zero bytes ).
2. XOR (bitwise exclusive-OR) with ipad to produce the b -bit block
3. Append M to
4. Apply H to the stream generated in step 3.
5. XOR with opad to produce the b -bit block
6. Append the hash result from step 4 to
7. Apply H to the stream generated in step 6 and output the result.

Note the XOR with ipad results in flipping one-half of the bits of K . Similarly, the XOR with opad results in flipping one-half of the bits of K but a different set of bits. In effect, by passing  and  through the hash algorithm, we have pseudorandomly generated two keys from K .

HMAC should execute in approximately the same time as the embedded hash function for long messages. HMAC adds three executions of the basic hash function (for   and the block produced from the inner hash).

<!-- PDF_PAGE: 1115 -->

# PDF p. 1115

Security of HMAC
The security of any MAC function based on an embedded hash function
depends in some way on the cryptographic strength of the underlying hash
function. The appeal of HMAC is that its designers have been able to prove an
exact relationship between the strength of the embedded hash function and the
strength of HMAC.
The security of a MAC function is generally expressed in terms of the
probability of successful forgery with a given amount of time spent by the
forger and a given number of message-MAC pairs created with the same key. In
essence, it is proved in [BELL96] that for a given level of effort (time, message-
MAC pairs) on messages generated by a legitimate user and seen by the
attacker, the probability of successful attack on HMAC is equivalent to one of
the following attacks on the embedded hash function:
1. The attacker is able to compute an output of the compression function even
    with an IV that is random, secret, and unknown to the attacker.
2. The attacker finds collisions in the hash function even when the IV is random
    and secret.

In the first attack, we can view the compression function as equivalent to the
hash function applied to a message consisting of a single b-bit block. For this
attack, the IV of the hash function is replaced by a secret, random value of n
bits. An attack on this hash function requires either a brute-force attack on the
key, which is a level of effort on the order of 2𝑛 , or a birthday attack, which is
a special case of the second attack discussed next.

In the second attack, the attacker is looking for two messages, M and 𝑀′ , that
produce the same hash: H(𝑀) = H(𝑀′ ). This is the birthday attack mentioned
previously. We have stated that this requires a level of effort of 2𝑛⁄2 for a hash
length of n. On this basis, the security of the earlier MD5 hash function was
called into question because a level of effort of 264 looks feasible with today’s
technology. Does this mean that a 128-bit hash function, such as MD5, is
unsuitable for HMAC? The answer is no because of the following argument. To
attack MD5, the attacker can choose any set of messages and work on these
offline on a dedicated computing facility to find a collision. Because the
attacker knows the hash algorithm and the default IV, the attacker can generate
the hash code for each of the messages that the attacker generates. However,
when attacking HMAC, the attacker cannot generate message/code pairs offline
because the attacker does not know K. Therefore, the attacker must observe a
sequence of messages generated by HMAC under the same key and perform the
attack on these known messages. For a hash code length of 128 bits, this
requires 264 observed blocks (272 bits) generated using the same key. On a 1-

                                 Page 1115 of 1641

[Original PDF p. 1115 — check-p1115 no Drive](https://drive.google.com/file/d/1GjGMAq9OcKtZSEuNfROlZHdsDAOfHR7Z/view?usp=drivesdk) `Imagens/computer-security/check-p1115.png`

<!-- PDF_PAGE: 1116 -->

# PDF p. 1116

Gbps link, one would need to observe a continuous stream of messages with no
change in key for about 150,000 years in order to succeed. Thus, if speed is a
concern, it is acceptable to use MD5 rather than SHA as the embedded hash
function for HMAC, although use of MD5 is now uncommon.




                               Page 1116 of 1641

[Original PDF p. 1116 — check-p1116 no Drive](https://drive.google.com/file/d/1XXNpFM1Atji468L80CeNGQ2ujLuv-EP-/view?usp=drivesdk) `Imagens/computer-security/check-p1116.png`

<!-- PDF_PAGE: 1117 -->

# PDF p. 1117

## 21.3 Authenticated Encryption

Authenticated encryption (AE) is a term used to describe encryption systems that simultaneously protect confidentiality and authenticity (integrity) of communications; that is, AE provides both message encryption and message authentication. Many applications and protocols require both forms of security, but until recently, the two services have been designed separately. AE is implemented using a block cipher mode structure. We mentioned the Counter with Cipher Block Chaining Mode (CCM) and Galois Counter Mode (GCM) authenticated encryption modes in Table 20.3. These modes are defined in NIST publications SP 800-38C and SP 800-38D, respectively. We provide further details of the CCM and GCM modes in Appendix E.2. In this section, we examine the Offset Codebook (OCB) mode [ROGA03]. OCB is an NIST proposed block cipher mode of operation [ROGA01] and is a proposed Internet Standard defined in RFC 7253 ( The OCB Authenticated-Encryption Algorithm , 2014). OCB is also approved as an authenticated encryption technique in the IEEE 802.11 wireless LAN standard. And, as mentioned in Chapter 13, OCB is included in MiniSec, the open-source IoT security module.

A key objective for OCB is efficiency. This is achieved by minimizing the number of encryptions required per message and by allowing for parallel operation on the blocks of a message.

Figure 21.5 shows the overall structure for OCB encryption and authentication. Typically, AES is used as the encryption algorithm. The message M to be encrypted and authenticated is divided into n -bit blocks with the exception of the last block, which may be less than n bits. Typically, 𝑛 = 128. Only a single pass through the message is required to generate both the ciphertext and the authentication code. The total number of blocks is 𝑚 = ⌈len(𝑀)/𝑛⌉ .

<!-- PDF_PAGE: 1118 -->

# PDF p. 1118

Figure 21.5 OCB Encryption and Authentication



The diagram uses the following terms. n refers to block length in bits. UpperCase N refers to nonce. l e n of UpperCase M OpenSquareBracket m CloseSquareBracket refers to the length of UpperCase M OpenSquareBracket m CloseSquareBracket represented as an n-bit integer. trunc of Y of m refers to deletes least significant bits so that the result is the same length as UpperCase M

### Visual source notes

OCB authenticated encryption offsets message blocks and supplies a final tag.

[Original PDF p. 1118 — asset-p1118-01 no Drive](https://drive.google.com/file/d/1u0K-65xlI6gixTdfk6STZ2x_p4-tZizE/view?usp=drivesdk) `Imagens/computer-security/asset-p1118-01.png` · [Original PDF p. 1118 — check-p1118 no Drive](https://drive.google.com/file/d/1F4w4XwyuJeUf6so9hacKn3TGSsusUtYk/view?usp=drivesdk) `Imagens/computer-security/check-p1118.png`

<!-- PDF_PAGE: 1119 -->

# PDF p. 1119

OpenSquareBracket m CloseSquareBracket. pad refers to a pad with the least significant 0 bits to length n. tau symbol refers to the length of the authentication tag. Initially, L and R are used to form Z OpenSquareBracket 1 CloseSquareBracket, Z OpenSquareBracket 2 CloseSquareBracket, and so on. For example, E subscript K receives 0 superscript n and produces L. The X OR gate then receives L and N, sending its output to E subscript K, which produces R. Blocks UpperCase M OpenSquareBracket 1 CloseSquareBracket to UpperCase M OpenSquareBracket m minus 1 CloseSquareBracket, then undergo paired processes. Each M proceeds directly to a series of X OR functions, leading to the checksum, and it joins a corresponding Z input at a separate X OR function. The output of this X OR function enters E subscript K, and the output of E subscript K joins the same Z value at another X OR function to produce a corresponding C value. Additionally, UpperCase M OpenSquareBracket m CloseSquareBracket enters the l e n function, and the output of the l e n function joins L of negative 1 at the first of 2 X OR functions. The output of this X OR function joins Z OpenSquareBracket m CloseSquareBracket at the second X OR function, which then sends X OpenSquareBracket m CloseSquareBracket to E subscript K. E subscript K subsequently produces Y OpenSquareBracket m CloseSquareBracket. Y OpenSquareBracket m CloseSquareBracket joins UpperCase M OpenSquareBracket m CloseSquareBracket at yet another X OR function, which produces C OpenSquareBracket m CloseSquareBracket. The pad function receives C OpenSquareBracket m CloseSquareBracket, as well as Y OpenSquareBracket m CloseSquareBracket, and it sends output to the X OR function that produces the checksum. A final X OR function receives the checksum, as well as Z OpenSquareBracket m CloseSquareBracket, sending the resulting output to E subscript K. The first tau bits function receives the output of E subscript K, along with input tau, and it produces the output tag.

<!-- PDF_PAGE: 1120 -->

# PDF p. 1120

Note the encryption structure for OCB is similar to that of electronic codebook
(ECB) mode. Each block is encrypted independently of the other blocks, so that
it is possible to perform all m encryptions simultaneously. As was mentioned in
Chapter 20, with ECB, if the same b-bit block of plaintext appears more than
once in the message, it always produces the same ciphertext. Because of this,
for lengthy messages, the ECB mode may not be secure. OCB eliminates this
property by using an offset      for each block     such that each     is unique;
the offset is XORed with the plaintext and XORed again with the encrypted
output. Thus, with encryption key K we have



                         C[𝑖] = E𝐾 (M[𝑖] ⊕ Z[𝑖]) ⊕ Z[𝑖]

where       is the encryption of plaintext X using key K, and is the
exclusive-OR operation. Because of the use of the offset, two blocks in the
same message that are identical will produce two different ciphertexts.

The upper part of Figure 21.5 indicates how the        s are generated. An arbitrary
n-bit value N, called the nonce, is chosen; the only requirement is that if
multiple messages are encrypted with the same key, a different nonce must be
used each time such that each nonce is only used once. Each different value of
N will produce a different set of     . Thus, if two different messages have
identical blocks in the same position in the message, they will produce different
ciphertexts because the      will be different.

The calculation of the     is somewhat complex and is summarized in the
following equations:

                 L(0) = L = E𝐾 (0𝑛 )          0𝑛 consists of n zero bits.
                   R = E𝐾 (N ⊕ 𝐿)
                 L(𝑖) = 2 ⋅ L(𝑖 − 1)                  1≤i≤𝑚
                    Z[1] = L ⊕ R
           Z[𝑖 ] = 𝑍 (𝑖 − 1) ⊕ L(ntz(𝑖 ))             1≤i≤𝑚

The operator refers to multiplication over the finite field            a discussion
of finite fields is beyond our scope and is covered in [STAL20a]. The operator
ntz(i) denotes the number of trailing (least significant) zeros in i. The resulting
    values are a maximal Hamming distance apart [WALK05].

Thus, the values    are a function of both the nonce and the encryption key.
The nonce does not need to be kept secret and is communicated to the recipient
in a manner outside the scope of the specification.

                                  Page 1120 of 1641

[Original PDF p. 1120 — check-p1120 no Drive](https://drive.google.com/file/d/1VyDyZuHl54rhRXOWv6rUOK91nH8DUuzi/view?usp=drivesdk) `Imagens/computer-security/check-p1120.png`

<!-- PDF_PAGE: 1121 -->

# PDF p. 1121

Because the length of M may not be an integer multiple of n, the final block is
treated differently as shown in Figure 21.5. The length of         , represented as
an n-bit integer, is used to calculate                                            is
defined as L/2 over the finite field or, equivalently,        Next,
                   Then,       is truncated to len(    ) bits (by deleting the
necessary number of least significant bits) and XORed with            . Thus, the
final ciphertext C is the same length as the original plaintext M.

A checksum is produced from the message M as follows:

              checksum = M[1] ⊕ M[2] ⊕ … ⊕ Y[m] ⊕ C[m]0∗

where          consists of      padded with least significant bits to the length n.
Finally, an authentication tag of length is generated, using the same key as is
used for encryption:



                   tag = first 𝜏 bits of E𝐾 (checksum ⊕ 𝑍[𝑚])

The bit length of the tag varies according to the application. The size of the tag
controls the level of authentication. To verify the authentication tag, the
decryptor can recompute the checksum, then recompute the tag, and finally
check that is equal to the one that was sent. If the ciphertext passes the test, then
OCB produces the plaintext normally.
Figure 21.6 summarizes the OCB algorithms for encryption and decryption. It is
easy to see that decryption is the inverse of encryption. We have

                E𝐾 (M[𝑖] ⊕ Z[𝑖])    ⊕       Z[𝑖] = C[𝑖]
                E𝐾 (M[𝑖] ⊕ Z[𝑖])    =       C[𝑖] ⊕ Z[𝑖]
              D𝐾 (E𝐾 (M[𝑖] ⊕ Z[𝑖])) =     D𝐾 (C[𝑖] ⊕ Z[𝑖])
                   M[𝑖] ⊕ Z[𝑖]      =     D𝐾 (C[𝑖] ⊕ Z[𝑖])
                      M[𝑖]          = D𝐾 (C[𝑖] ⊕ Z[𝑖]) ⊕ Z[𝑖]




                                  Page 1121 of 1641

[Original PDF p. 1121 — check-p1121 no Drive](https://drive.google.com/file/d/1RxaItgcEpw0lERfimoYwwrxFhiQO9zvr/view?usp=drivesdk) `Imagens/computer-security/check-p1121.png`

<!-- PDF_PAGE: 1122 -->

# PDF p. 1122

## Figure 21.6

## OCB Algorithms

```
algorithm OCB-Encrypt K (N, M) Partition M into M[1] . . . M[m] L←L(0)←EK(0ⁿ) R←EK(N⊕L) for i ← 1 to m do L(i) ← 2 · L(i − 1) L(−1) = L · 2−1 Z[1]←L⊕R for i ← 2 to m do Z[i] ← Z[i − 1] ⊕ L(ntz(i)) for i ← 1 to m − 1 do C[i]←EK(M[i]⊕Z[i])⊕Z[i] X[m]← len(M[m]) ⊕ L(−1) ⊕ Z[m] Y[m]←EK(X[m]) C[m] ← M[m]⊕ (first len(M[m]) bits of Y[m]) Checksum← M[1]⊕...⊕M[m−1]⊕C[m]0*⊕Y[m] Tag ← EK(Checksum ⊕ Z[m]) [first τ bits]
```

```
algorithm OCB-Decrypt K (N, M) Partition M into M[1] . . . M[m] L←L(0)←EK(0ⁿ) R←EK(N⊕L) for i ← 1 to m do L(i) ← 2 · L(i − 1) L(−1) = L· 2−1 Z[1]←L⊕R for i ← 2 to m do Z[i] ← Z[i − 1] ⊕ L(ntz(i)) for i ← 1 to m − 1 do M[i]←DK(C[i]⊕Z[i])⊕Z[i] X[m]←len(M[m])⊕L(−1)⊕Z[m] Y[m]←EK(X[m]) M[m] ← (first len(C[m]) bits of Y[m]) ⊕ C[m] Checksum ← M[1]⊕...⊕M[m−1]⊕C[m]0*⊕Y[m] Tag′← EK(Checksum ⊕ Z[m]) [first τ bits]
```

### Visual source notes

The figure displays the textbook OCB encryption and decryption algorithms.

[Original PDF p. 1122 — asset-p1122-01 no Drive](https://drive.google.com/file/d/1aEHzswKj9hc6ThIzMbe_8a2JxGTLkZu8/view?usp=drivesdk) `Imagens/computer-security/asset-p1122-01.png` · [Original PDF p. 1122 — check-p1122 no Drive](https://drive.google.com/file/d/1cuT0NPoAowrpemwxmsxGlJ4mowPSCJlv/view?usp=drivesdk) `Imagens/computer-security/check-p1122.png`

<!-- PDF_PAGE: 1123 -->

# PDF p. 1123

## 21.4 The RSA Public-key Encryption Algorithm

Perhaps the most widely used public-key algorithms are RSA and DiffieHellman.  Recall from Chapter 2 that public-key cryptography, also know as two-key or asymmetric cryptography, uses a pair of related keys: a public key and a private key .  We examine RSA plus some security considerations in this section. 92  Diffie-Hellman is covered in Section 21.5.

<!-- PDF_PAGE: 1124 -->

# PDF p. 1124

Description of the Algorithm
RSA was one of the first public-key schemes, developed in 1977 by Ron Rivest,
Adi Shamir, and Len Adleman at MIT and first published in 1978 [RIVE78].
The RSA scheme has since that time reigned supreme as the most widely
accepted and implemented approach to public-key encryption. RSA is a block
cipher in which the plaintext and ciphertext are integers between 0 and for
some n.

Encryption and decryption are of the following form for some plaintext block M
and ciphertext block C:

                𝐶    =                  𝑀𝑒 mod 𝑛
                𝑀    =    𝐶 𝑑 mod 𝑛 = (𝑀𝑒 )𝑑 mod 𝑛 = 𝑀𝑒𝑑 mod 𝑛


Both sender and receiver must know the values of n and e, and only the receiver
knows the value of d. This is a public-key encryption algorithm with a public
key of             and a private key of            For this algorithm to be
satisfactory for public-key encryption, the following requirements must be met:

   1. It is possible to find values of e, d, n such that       for all
   2. It is relatively easy to calculate and for all values of
   3. It is infeasible to determine d given e and n.

The first two requirements are easily met. The third requirement can be met for
large values of e and n.

More should be said about the first requirement. We need to find a relationship
of the form


                                  𝑀𝑒𝑑 mod 𝑛 = 𝑀
The preceding relationship holds if e and d are multiplicative inverses modulo
      where      is the Euler totient function. It is shown in Appendix B that for
p, q prime,                               referred to as the Euler totient of n, is
the number of positive integers less than n and relatively prime to n. The
relationship between e and d can be expressed as

                                 𝑒𝑑 mod 𝜙(𝑛) = 1
This is equivalent to saying
                               𝑒𝑑 mod 𝜙(𝑛) =      1𝑑
                                mod 𝜙(𝑛)   =      𝑒 −1


                                 Page 1124 of 1641

[Original PDF p. 1124 — check-p1124 no Drive](https://drive.google.com/file/d/1yoDoh4w-Y9szZdKRns2jEE5n1o3GfaOG/view?usp=drivesdk) `Imagens/computer-security/check-p1124.png`

<!-- PDF_PAGE: 1125 -->

# PDF p. 1125

That is, e and d are multiplicative inverses mod According to the rules of modular arithmetic, this is true only if d (and, therefore, e

) is relatively prime to Equivalently, that is, the greatest common divisor of and d is 1.

Figure 21.7 summarizes the RSA algorithm. Begin by selecting two prime numbers, p and q , and calculating their product n , which is the modulus for encryption and decryption. Next, we need the quantity Then, select an integer e that is relatively prime to [i.e., the greatest common divisor of e and is 1]. Finally, calculate d as the multiplicative inverse of e , modulo It can be shown that d and e have the desired properties.

```
Key Generation Select p,q p and q both prime, p≠q Calculate n = p × q Calculate φ(n) = (p − 1)(q − 1) Select integer e gcd(φ(n), e) = 1; 1 < e < φ(n) Calculate d de mod φ(n) = 1 Public key KU = {e, n } Private key KR = {d, n }
```

Figure 21.7 The RSA Algorithm

## Encryption

M &lt; n

(u ) a =

## Decryption

C

M = Cª (mod n)

Plaintext:

Ciphertext:

Ciphertext:

Plaintext:

Suppose user A has published its public key, and user B wishes to send the message M to A. Then, B calculates and transmits C . On receipt of this ciphertext, user A decrypts by calculating

An example, from [SING99], is shown in Figure 21.8. For this example, the keys were generated as follows:

1. Select two prime numbers, and
2. Calculate
3. Calculate

### Visual source notes

The RSA overview distinguishes key generation, public and private components, encryption, and decryption.

[Original PDF p. 1125 — asset-p1125-01 no Drive](https://drive.google.com/file/d/1AX-60r7clHYCqceuPFUCc0zO68tUqye6/view?usp=drivesdk) `Imagens/computer-security/asset-p1125-01.png` · [Original PDF p. 1125 — check-p1125 no Drive](https://drive.google.com/file/d/1nfy50injaSFG-saF7zda_hmQ-IZOHYB8/view?usp=drivesdk) `Imagens/computer-security/check-p1125.png`

<!-- PDF_PAGE: 1126 -->

# PDF p. 1126

4. Select e such that e is relatively prime to         and less than         we
      choose
   5. Determine d such that de mod           and       The correct value is
           because

Figure 21.8 Example of RSA Algorithm




The resulting keys are public key              and private key
The example shows the use of these keys for a plaintext input of         For
encryption, we need to calculate               . Exploiting the properties of
modular arithmetic, we can do this as follows:

887 mod 187    =    [(884 mod 187) × (882 mod 187) × (881 mod 187)]mod 187
881 mod 187    =                               88
882 mod 187    =                      7744 mod 187 = 77
884 mod 187    =                   59,969,536 mod 187 = 132
887 mod 187    =        (88 × 77 × 132) mod 187 = 894,432 mod 187 = 11



For decryption, we calculate 𝑀 = 1123 mod 187:

  1123 mod 187     =    [(111 mod 187) × (112 mod 187) × (114 mod 187) ×
                             (118 mod 187) × (118 mod 187)]mod 187
  111 mod 187      =                           11
  112 mod 187      =                           121
  114 mod 187      =                  14,641 mod 187 = 55
  118 mod 187      =                214,358,881 mod 187 = 33
  1123 mod 187     =    (11 × 121 × 55 × 33 × 33) mod 187 = 79, 720, 245
                                          mod 187 = 88




                                 Page 1126 of 1641

### Visual source notes

The small RSA example maps plaintext 88 to ciphertext 11 and back to plaintext 88.

[Original PDF p. 1126 — asset-p1126-01 no Drive](https://drive.google.com/file/d/153BeM8RAu1bGKL2dzO4hOll_1Zy0Zvj-/view?usp=drivesdk) `Imagens/computer-security/asset-p1126-01.png` · [Original PDF p. 1126 — check-p1126 no Drive](https://drive.google.com/file/d/1ktHSVckEUuCuxdQrqGWxhxY4Ue9CfeyO/view?usp=drivesdk) `Imagens/computer-security/check-p1126.png`

<!-- PDF_PAGE: 1127 -->

# PDF p. 1127

The Security of RSA
Four possible approaches to attacking the RSA algorithm are as follows:
• Brute force: This involves trying all possible private keys.
• Mathematical attacks: There are several approaches, all equivalent in effort
       to factoring the product of two primes.
• Timing attacks: These depend on the running time of the decryption
       algorithm.
• Chosen ciphertext attacks: This type of attack exploits properties of the
       RSA algorithm. A discussion of this attack is beyond the scope of this
       book.
The defense against the brute force approach is the same for RSA as for other
cryptosystems, which is to use a large key space. Thus, the larger the number of
bits in d the better. However, because the calculations involved both in key
generation and in encryption/decryption are complex, the larger the size of the
key the slower the system will run.
In this subsection, we provide an overview of mathematical and timing attacks.
The Factoring Problem

We can identify three approaches to attacking RSA mathematically:
• Factor n into its two prime factors. This enables calculation of
      𝜙(𝑛) = (𝑝 − 1) × (𝑞 − 1), which in turn enables determination of d ≡
      𝑒 −1 (mod 𝜙(𝑛)).
• Determine 𝜙(𝑛) directly without first determining p and q. Again, this
      enables determination of d ≡ 𝑒 −1 (mod 𝜙(𝑛)).
• Determine d directly without first determining 𝜙(𝑛).

Most discussions of the cryptanalysis of RSA have focused on the task of
factoring n into its two prime factors. Determining 𝜙(𝑛) given n is equivalent
to factoring n [RIBE96]. With presently known algorithms, determining d given
e and n appears to be at least as time consuming as the factoring problem.
Hence, we can use factoring performance as a benchmark against which to
evaluate the security of RSA.
For a large n with large prime factors, factoring is a hard problem, but not as
hard as it used to be. Just as it had done for DES, RSA Laboratories issued
challenges for the RSA cipher with key sizes of 100, 110, 120, and so on, digits.
The latest challenge to be met is the RSA-250 challenge with a key length of
250 decimal digits, or 829 bits. Table 21.2 shows the results to date.
Table 21.2 Progress in Factorization

                                Page 1127 of 1641

[Original PDF p. 1127 — check-p1127 no Drive](https://drive.google.com/file/d/1arkoV8mK3eq3W9AjGj4ephjttJRpEyGT/view?usp=drivesdk) `Imagens/computer-security/check-p1127.png`

<!-- PDF_PAGE: 1128 -->

# PDF p. 1128

|   Number of Decimal Digits |   Number of Bits | Date Achieved   |
|----------------------------|------------------|-----------------|
|                        100 |              332 | April 1991      |
|                        110 |              365 | April 1992      |
|                        120 |              398 | June 1993       |
|                        129 |              428 | April 1994      |
|                        130 |              431 | April 1996      |
|                        140 |              465 | February 1999   |
|                        155 |              512 | August 1999     |
|                        160 |              530 | April 2003      |
|                        174 |              576 | December 2003   |
|                        200 |              663 | May 2005        |
|                        193 |              640 | November 2005   |
|                        232 |              768 | December 2009   |
|                        212 |              704 | July 2012       |
|                        240 |              795 | December 2019   |
|                        250 |              829 | February 2020   |

A striking fact about Table 21.2 concerns the method used. Until the mid-1990s, factoring attacks were made using an approach known as the quadratic sieve. The attack on RSA-130 used a newer algorithm, the generalized number field sieve (GNFS), and was able to factor a larger number than RSA-129 at only 20% of the computing effort.

<!-- PDF_PAGE: 1129 -->

# PDF p. 1129

The threat to larger key sizes is twofold: the continuing increase in computing power and the continuing refinement of factoring algorithms. We have seen that the move to a different algorithm resulted in a tremendous speedup. We can expect further refinements in the GNFS, and the use of an even better algorithm is also a possibility. In fact, a related algorithm, the special number field sieve (SNFS), can factor numbers with a specialized form considerably faster than the generalized number field sieve. It is reasonable to expect a breakthrough that would enable a general factoring performance in about the same time as SNFS or even better. Thus, we need to be careful in choosing a key size for RSA. For the near future, a key size in the range of 1024 to 2048 bits seems secure.

In addition to specifying the size of n , a number of other constraints have been suggested by researchers. To avoid values of n that may be factored more easily, the algorithm's inventors suggest the following constraints on p and q :

1. p and q should differ in length by only a few digits. Thus, for a 1024-bit key (309 decimal digits), both p and q should be on the order of magnitude of to
2. Both and should contain a large prime factor.
3. should be small.

In addition, it has been demonstrated that if and then d can be easily determined [WIEN90].

## Timing Attacks

If one needed yet another lesson about how difficult it is to assess the security of a cryptographic algorithm, the appearance of timing attacks provides a stunning one. Paul Kocher, a cryptographic consultant, demonstrated that a snooper can determine a private key by keeping track of how long a computer takes to decipher messages [KOCH96]. Timing attacks are applicable not just to RSA but also to other public-key cryptography systems. This attack is alarming for two reasons: It comes from a completely unexpected direction, and it is a ciphertext-only attack.

A timing attack is somewhat analogous to a burglar guessing the combination of a safe by observing how long it takes for someone to turn the dial from number to number. The attack exploits the common use of a modular exponentiation algorithm in RSA encryption and decryption, but the attack can be adapted to work with any implementation that does not run in fixed time. In the modular exponentiation algorithm, exponentiation is accomplished bit by bit with one modular multiplication performed at each iteration and an additional modular multiplication performed for each 1 bit.

<!-- PDF_PAGE: 1130 -->

# PDF p. 1130

As Kocher points out in his paper, the attack is simplest to understand in an extreme case. Suppose the target system uses a modular multiplication function that is very fast in almost all cases but in a few cases takes much more time than an entire average modular exponentiation. The attack proceeds bit-by-bit starting with the leftmost bit, Suppose the first j bits are known (to obtain the entire exponent, start with and repeat the attack until the entire exponent is known). For a given ciphertext, the attacker can complete the first j iterations. The operation of the subsequent step depends on the unknown exponent bit. If the bit is set, will be executed. For a few values of a and d , the modular multiplication will be extremely slow, and the attacker knows which these are. Therefore, if the observed time to execute the decryption algorithm is always slow when this particular iteration is slow with a 1 bit, then this bit is assumed to be 1. If a number of observed execution times for the entire algorithm are fast, then this bit is assumed to be 0.

In practice, modular exponentiation implementations do not have such extreme timing variations in which the execution time of a single iteration can exceed the mean execution time of the entire algorithm. Nevertheless, there is enough variation to make this attack practical. For details, see [KOCH96].

Although the timing attack is a serious threat, there are simple countermeasures that can be used, including the following:

- Constant exponentiation time: Ensure that all exponentiations take the same amount of time before returning a result. This is a simple fix but does degrade performance.
- Random delay: Better performance could be achieved by adding a random delay to the exponentiation algorithm to confuse the timing attack. Kocher points out that if defenders do not add enough noise, attackers could still succeed by collecting additional measurements to compensate for the random delays.
- Blinding: Multiply the ciphertext by a random number before performing exponentiation. This process prevents the attacker from knowing what ciphertext bits are being processed inside the computer and, therefore, prevents the bit-by-bit analysis essential to the timing attack.

RSA Data Security incorporates a blinding feature into some of its products. The private-key operation is implemented as follows:

1. Generate a secret random number r between 0 and
2. Compute where e is the public exponent.
3. Compute with the ordinary RSA implementation.

<!-- PDF_PAGE: 1131 -->

# PDF p. 1131

4. Compute                  In this equation,      is the multiplicative inverse
      of r mod n. It can be demonstrated that this is the correct result by
      observing that

RSA Data Security reports a 2 to 10% performance penalty for blinding.




                                 Page 1131 of 1641

[Original PDF p. 1131 — check-p1131 no Drive](https://drive.google.com/file/d/1tgH4CsuHWS2rtgWY43Up8gKnuRo_nWIa/view?usp=drivesdk) `Imagens/computer-security/check-p1131.png`

<!-- PDF_PAGE: 1132 -->

# PDF p. 1132

21.5 Diffie-hellman and Other
Asymmetric Algorithms
Diffie-Hellman Key Exchange
The first published public-key algorithm appeared in the seminal paper
by Diffie and Hellman that defined public-key cryptography [DIFF76]
and is generally referred to as the Diffie-Hellman key exchange. A
number of commercial products employ this key exchange technique.

21.5 Diffie-hellman and Other Asymmetric Algorithms

Diffie-Hellman Key Exchange
The first published public-key algorithm appeared in the seminal paper by Diffie and
Hellman that defined public-key cryptography [DIFF76] and is generally referred to as the
Diffie-Hellman key exchange. A number of commercial products employ this key exchange
technique.

The purpose of the algorithm is to enable two users to derive a shared secret key securely that
can then be used for subsequent encryption of messages. The algorithm itself is limited to the
exchange of the keys.

The Diffie-Hellman algorithm depends for its effectiveness on the difficulty of computing
discrete logarithms. Briefly, we can define the discrete logarithm in the following way. First,
we define a primitive root of a prime number p as one whose powers generate all the integers
from 1 to        That is, if a is a primitive root of the prime number p, then the numbers

                            𝑎 mod 𝑝, 𝑎2 mod 𝑝, … , 𝑎𝑝−1 mod 𝑝

are distinct and consist of the integers from 1 through      in some permutation.

For any integer b less than p and a primitive root a of prime number p, one can find a unique
exponent i such that

                            𝑏 = 𝑎𝑖 mod 𝑝       where 0 ≤ 𝑖 ≤ (𝑝 − 1)

The exponent i is referred to as the discrete logarithm, or index, of b for the base a, mod p.
                                      93
We denote this value as




                                       Page 1132 of 1641

[Original PDF p. 1132 — check-p1132 no Drive](https://drive.google.com/file/d/17yn5nl6SCfe2-piw0TScKxfDO4FwpnQv/view?usp=drivesdk) `Imagens/computer-security/check-p1132.png`

<!-- PDF_PAGE: 1133 -->

# PDF p. 1133

The Algorithm

With this background, we can define the Diffie-Hellman key exchange, which is summarized
in Figure 21.9. For this scheme, there are two publicly known numbers: a prime number q,
and an integer that is a primitive root of q. Suppose the users A and B wish to exchange a
key. User A selects a random integer         and computes                   Similarly, user B
independently selects a random integer        and computes                      Each side keeps
the X value private and makes the Y value available publicly to the other side. User A
computes the key as              , and user B computes the key as                      These
two calculations produce identical results:

                              𝐾    =     (𝑌𝐵 ) 𝑋𝐴 mod 𝑞
                                   = (𝛼 𝑋𝐵 mod 𝑞) 𝑋𝐴 mod 𝑞
                                   =    (𝛼 𝑋𝐵 ) 𝑋𝐴 mod 𝑞
                                   =     𝛼 𝑋𝐵 𝑋𝐴 mod 𝑞
                                   =    (𝛼 𝑋𝐴 ) 𝑋𝐵 mod 𝑞
                                   = (𝛼 𝑋𝐴 mod 𝑞) 𝑋𝐵 mod 𝑞
                                   =     (𝑌𝐴 ) 𝑋𝐵 mod 𝑞




                                       Page 1133 of 1641

[Original PDF p. 1133 — check-p1133 no Drive](https://drive.google.com/file/d/1XLxERmrINtO5UGB6Km8skVEpAuBVhbQq/view?usp=drivesdk) `Imagens/computer-security/check-p1133.png`

<!-- PDF_PAGE: 1134 -->

# PDF p. 1134

Figure 21.9 The Diffie-Hellman Key Exchange Algorithm




The result is that the two sides have exchanged a secret value. Furthermore, because
𝑋𝐴 and 𝑋𝐵 are private, an adversary only has the following ingredients to work with: q,
𝛼, 𝑌𝐴 , and 𝑌𝐵 . Thus, the adversary is forced to take a discrete logarithm to determine the key.
For example, to determine the private key of user B, an adversary must compute
                          𝑋𝐵 = d log𝛼, 𝑞 (𝑌𝐵 )




                                       Page 1134 of 1641

### Visual source notes

The Diffie-Hellman figure separates shared public parameters, each party’s private/public key pair, and shared-secret computation.

[Original PDF p. 1134 — asset-p1134-01 no Drive](https://drive.google.com/file/d/1aqDpKwarDt1GPh_Kg4w2Xw6UVnKNqpK-/view?usp=drivesdk) `Imagens/computer-security/asset-p1134-01.png` · [Original PDF p. 1134 — check-p1134 no Drive](https://drive.google.com/file/d/1WJL0fiuigTr1L_UBDJv9ySiU_ahnMXcl/view?usp=drivesdk) `Imagens/computer-security/check-p1134.png`

<!-- PDF_PAGE: 1135 -->

# PDF p. 1135

The adversary can then calculate the key K in the same manner as user
B calculates it.

The security of the Diffie-Hellman key exchange lies in the fact that,
while it is relatively easy to calculate exponentials modulo a prime, it is
very difficult to calculate discrete logarithms. For large primes, the latter
task is considered infeasible.

Here is an example. Key exchange is based on the use of the prime number
𝑞 = 353and a primitive root of 353, in this case 𝛼 = 3. A and B select secret keys 𝑋𝐴 = 97
and 𝑋𝐵 = 233,respectively. Each computes its public key:

                         A computes𝑌𝐴 = 397 mod 353 = 40
                        B computes𝑌𝐵 = 3233 mod 353 = 248
After they exchange public keys, each can compute the common secret
key:


           A computes K = (𝑌𝐵 ) 𝑋𝐴 mod 353 = 24897 mod 353 = 160
           B 𝐶𝑜𝑚𝑝𝑢𝑡𝑒𝑠 𝐾 = (𝑌𝐴 ) 𝑋𝐵 mod 353 = 40233 mod 353 = 160


We assume an attacker would have available the following information:



          𝑞 = 353; 𝛼 = 3; 𝑌𝐴 = 40; 𝑌𝐵 = 248
In this simple example, it would be possible by brute force to determine the secret key 160. In
particular, an attacker E can determine the common key by discovering a solution to the
equation 3𝑎 mod 353 = 40 or the equation 3𝑏 mod 353 = 248.The brute force approach is to
calculate powers of 3 modulo 353, stopping when the result equals either 40 or 248. The
desired answer is reached with the exponent value of 97, which provides 397 mod 353 =
40.

With larger numbers, the problem becomes impractical.

Key Exchange Protocols
Figure 21.10 shows a simple key exchange protocol that makes use of the
Diffie-Hellman calculation. Suppose user A wishes to set up a connection with
                                      Page 1135 of 1641

[Original PDF p. 1135 — check-p1135 no Drive](https://drive.google.com/file/d/1ZIDio8j3Ij9OSUG-c5CHADiKru3N2LB5/view?usp=drivesdk) `Imagens/computer-security/check-p1135.png`

<!-- PDF_PAGE: 1136 -->

# PDF p. 1136

user B and use a secret key to encrypt messages on that connection. User A can
generate a one-time private key     calculate    and send that to user B. User B
responds by generating a private value     calculating    and sending to user
A. Both users can now calculate the key. The necessary public values q and
would need to be known ahead of time. Alternatively, user A could pick values
for q and and include those in the first message.

Figure 21.10
Diffie-Hellman Key Exchange




                                Page 1136 of 1641

### Visual source notes

The Alice and Bob diagram illustrates a textbook Diffie-Hellman exchange and independent shared-secret derivation.

[Original PDF p. 1136 — asset-p1136-01 no Drive](https://drive.google.com/file/d/1jzWo2G-GpDiE75UjKddUWrmSWMBejrho/view?usp=drivesdk) `Imagens/computer-security/asset-p1136-01.png` · [Original PDF p. 1136 — check-p1136 no Drive](https://drive.google.com/file/d/1Zz6k6NcUg3yVZ9fyq_sb77wv1RJQLwE2/view?usp=drivesdk) `Imagens/computer-security/check-p1136.png`

<!-- PDF_PAGE: 1137 -->

# PDF p. 1137

As an example of another use of the Diffie-Hellman algorithm, suppose in a group of users (e.g., all users on a LAN) each generates a long-lasting private key and calculates a public key. These public values, together with global public values for q and 𝛼, are stored in some central directory. At any time, user B can access user A's public value, calculate a secret key, and use that to send an encrypted message to user A. If the central directory is trusted, then this form of communication provides both confidentiality and a degree of authentication. Because only A and B can determine the key, no other user can read the message (confidentiality). User A knows that only user B could have created a message using this key (authentication). However, the technique does not protect against replay attacks.

## Man-in-the-Middle Attack

The protocol depicted in Figure 21.10 is insecure against a man-in-the-middle attack . Suppose Alice and Bob wish to exchange keys, and Darth is the adversary. The attack proceeds as follows:

1. Darth prepares for the attack by generating two random private keys, and , and then computing the corresponding public keys, and
2. Alice transmits to Bob.
3. Darth intercepts and transmits to Bob. Darth also calculates A
4. Bob receives and calculates X B mod q .
5. Bob transmits to Alice.
6. Darth intercepts and transmits to Alice. Darth calculates B
7. Alice receives and calculates X A modq . D2

At this point, Bob and Alice think that they share a secret key, but instead Bob and Darth share secret key K 1, and Alice and Darth share secret key K 2. All future communication between Bob and Alice is compromised in the following way:

1. Alice sends an encrypted message .
2. Darth intercepts the encrypted message and decrypts it to recover
3. Darth sends Bob or where is any message. In the first case, Darth simply wants to eavesdrop on the communication

<!-- PDF_PAGE: 1138 -->

# PDF p. 1138

without altering it. In the second case, Darth wants to modify the message
      going to Bob.

The key exchange protocol is vulnerable to such an attack because it does not
authenticate the participants. This vulnerability can be overcome with the use of
digital signatures and public-key certificates; as mentioned in Chapter 2.




                                Page 1138 of 1641

[Original PDF p. 1138 — check-p1138 no Drive](https://drive.google.com/file/d/1Rgpj4buZXWjm7bu1w9V0AK1xbTl8rved/view?usp=drivesdk) `Imagens/computer-security/check-p1138.png`

<!-- PDF_PAGE: 1139 -->

# PDF p. 1139

Other Public-Key Cryptography Algorithms
Two other public-key algorithms have found commercial acceptance: DSS,
and elliptic-curve cryptography. In addition, a range of new post-quantum
cryptographic algorithms are being developed.

Digital Signature Standard
The National Institute of Standards and Technology (NIST) has published this
as Federal Information Processing Standard FIPS 186-4 [Digital Signature
Standard (DSS), July 2013]. The Digital Signature Standard (DSS) makes
use of the SHA-1 and presents a new digital signature technique, the Digital
Signature Algorithm (DSA). The DSS was originally proposed in 1991 and
revised in 1993 in response to public feedback concerning the security of the
scheme. There were further minor revisions in 1996 and 2013. The DSS uses
an algorithm that is designed to provide only the digital signature function.
Unlike RSA, it cannot be used for encryption or key exchange.

Elliptic-Curve Cryptography
The vast majority of the products and standards that use public-key
cryptography for encryption and digital signatures use RSA. The bit length for
secure RSA use has increased over recent years, and this has put a heavier
processing load on applications using RSA. This burden has ramifications,
especially for electronic commerce sites that conduct large numbers of secure
transactions. Recently, a competing system has begun to challenge
RSA: elliptic curve cryptography (ECC). Already, ECC is showing up in
standardization efforts, including the IEEE P1363 Standard for Public-Key
Cryptography. A version of ECC used for digital signature is included as an
option in FIPS 186-4.

The principal attraction of ECC compared to RSA is that it appears to offer
equal security for a far smaller bit size, thereby reducing processing overhead.
On the other hand, although the theory of ECC has been around for some time,
it is only recently that products have begun to appear, and that there has been


                                Page 1139 of 1641

[Original PDF p. 1139 — check-p1139 no Drive](https://drive.google.com/file/d/16hLFdQZu7Z8fkcmbQzmajH8ZkVv979WE/view?usp=drivesdk) `Imagens/computer-security/check-p1139.png`

<!-- PDF_PAGE: 1140 -->

# PDF p. 1140

sustained cryptanalytic interest in probing for weaknesses. Thus, the
confidence level in ECC is not yet as high as that in RSA.

ECC is fundamentally more difficult to explain than either RSA or Diffie-
Hellman, and a full mathematical description is beyond the scope of this book.
The technique is based on the use of a mathematical construct known as the
elliptic curve.

Post-Quantum Cryptography
As we mentioned in Chapter 2, a growing concern with the use of public key
cryptography is that future developments in quantum computers may enable
the efficient solution of the hard problems used to provide the security of
public key schemes. Given this concern, NIST, in 2016, started a project to
identify and standardize algorithms that can resist future cyberattacks from
quantum computers. In NISTIR 8413, released in July 2022, they announced
the selection of the first four such algorithms: one for key exchange
(CRYSTALS–KYBER) and three for digital signatures (CRYSTALS–
Dilithium, FALCON, and SPHINCS). This process continues, with further
algorithms with different applications likely to be selected. Further details of
the approaches used by these algorithms are given in [STAL20a]. Designers of
cryptographic systems should be aware of these developments, and plan to
include these new algorithms as they become accepted and standardized.




                                Page 1140 of 1641

[Original PDF p. 1140 — check-p1140 no Drive](https://drive.google.com/file/d/14K3fSfniJm9AJDSA4_cembCWVGQWVStW/view?usp=drivesdk) `Imagens/computer-security/check-p1140.png`

<!-- PDF_PAGE: 1141 -->

# PDF p. 1141

21.6 Key Terms, Review Questions,
and Problems
Key Terms
     Authenticated encryption (AE)
     Diffie-Hellman key exchange
     Digital Signature Standard (DSS)
     elliptic-curve cryptography (ECC)
     factoring
     HMAC
     key exchange
     man-in-the-middle attack
     MD5
     Offset Codebook (OCB) mode
     private key
     public key
     public-key certificate
     public-key encryption
     RSA
     Secure Hash Algorithm (SHA)
     SHA-1
     SHA-2
     SHA-3
     timing attacks




                         Page 1141 of 1641

[Original PDF p. 1141 — check-p1141 no Drive](https://drive.google.com/file/d/1vcgQkCfWRLFHHOU0XBjTGrFjijJRuzC3/view?usp=drivesdk) `Imagens/computer-security/check-p1141.png`

<!-- PDF_PAGE: 1142 -->

# PDF p. 1142

## Review Questions

- 21.1 In the context of a hash function, what is a compression function?
- 21.2 What basic arithmetical and logical functions are used in SHA-1?
- 21.3 What changes in HMAC are required in order to replace one underlying hash function with another?
- 21.4 What functions do authenticated encryption systems provide?
- 21.5 What are the four possible approaches to attacking RSA?
- 21.6 Briefly explain Diffie-Hellman key exchange.

<!-- PDF_PAGE: 1143 -->

# PDF p. 1143

Problems
         1. 21.1 Consider a 32-bit hash function defined as the
         concatenation of two 16-bit functions, XOR and RXOR,
         defined in Section 21.2 as “two simple hash functions.”
        a. Will this checksum detect all errors caused by an odd
        number of error bits? Explain.
        b. Will this checksum detect all errors caused by an even
        number of error bits? If not, characterize the error patterns that
        will cause the checksum to fail.
        c. Comment on the effectiveness of this function for use as a
        hash function for authentication.


 21.2

 a. Consider the following hash function. Messages are in the form of a
 sequence of decimal numbers,                      . The hash value h is


 calculated as               , for some predefined value n. Does this hash
 function satisfy the requirements for a hash function listed in Section 2.2?
 Explain your answer.



 b. Repeat part (a) for the hash function

 c. Calculate the hash function of part (b) for                           and
        .

 21.3 It is possible to use a hash function to construct a block cipher with a
 structure similar to DES. Because a hash function is one way and a block
 cipher must be reversible (to decrypt), how is it possible?
 21.4 Now, consider the opposite problem: using an encryption algorithm to
 construct a one-way hash function. Consider using RSA with a known key.

                               Page 1143 of 1641

### Verified original source excerpt

**Two exercise expressions**

$$\left(\sum_{i=1}^{t}a_i\right)\bmod n.$$

$$h=\left(\sum_{i=1}^{t}a_i^2\right)\bmod n.$$

### Visual source notes

The exercise image shows a hash-like sum reduced modulo n.

The exercise image shows the sum of squared components reduced modulo n.

[Original PDF p. 1143 — asset-p1143-01 no Drive](https://drive.google.com/file/d/1bvNCwesVZDfeY5NjwfSDH0IMxmTUV_EX/view?usp=drivesdk) `Imagens/computer-security/asset-p1143-01.png` · [Original PDF p. 1143 — asset-p1143-02 no Drive](https://drive.google.com/file/d/11EasNENxPRG7eKJOP5Z82uWMAVAMwYST/view?usp=drivesdk) `Imagens/computer-security/asset-p1143-02.png` · [Original PDF p. 1143 — check-p1143 no Drive](https://drive.google.com/file/d/1BvlCLARkz4cQ_7d7CgvAwWsDl9kIB7z9/view?usp=drivesdk) `Imagens/computer-security/check-p1143.png`

<!-- PDF_PAGE: 1144 -->

# PDF p. 1144

Then, process a message consisting of a sequence of blocks as follows: Encrypt the first block, XOR the result with the second block and encrypt again, and so on. Show that this scheme is not secure by solving the following problem. Given a two-block message B1, B2, and its hash

RSAH(B1, B2) = RSA (RSA (B1) ⊕ B2)

and given an arbitrary block C1, choose C2 so that Thus, the hash function does not satisfy weak collision resistance.

21.5 Figure 21.11 shows an alternative means of implementing HMAC.

Describe the operation of this implementation.

What potential benefit does this implementation have over that shown in Figure 21.4?

Figure 21.11

Alternative Implementation of HMAC

<!-- PDF_PAGE: 1145 -->

# PDF p. 1145

21.6 Perform encryption and decryption using the RSA algorithm as in
Figure 21.8 for the following:

      a.         ;           ,       ;

      b.                 ,           ;

      c.     ;           ,           ;

      d.             ;           ,       ;

      e.             ;       ,       ;

Hint: Decryption is not as hard as you think; use some finesse.

21.7 In a public-key system using RSA, you intercept the ciphertext
sent to a user whose public key is          What is the plaintext M?


                                             Page 1145 of 1641

### Visual source notes

The HMAC diagram separates the state precomputed for a key from the operations computed for each message.

[Original PDF p. 1145 — asset-p1145-01 no Drive](https://drive.google.com/file/d/16atC694MxtNnGFcfHV-mvcHaknn9P5Sa/view?usp=drivesdk) `Imagens/computer-security/asset-p1145-01.png` · [Original PDF p. 1145 — check-p1145 no Drive](https://drive.google.com/file/d/1R0IYWMQ7SXYGq7a59ZyG2BNK_87kWw-P/view?usp=drivesdk) `Imagens/computer-security/check-p1145.png`

<!-- PDF_PAGE: 1146 -->

# PDF p. 1146

21.8 In an RSA system, the public key of a given user is                  What
is the private key of this user?

21.9 Suppose we have a set of blocks encoded with the RSA algorithm and
we do not have the private key. Assume         e is the public key. Suppose
also someone tells us they know one of the plaintext blocks has a common
factor with n. Does this help us in any way?

21.10 Consider the following scheme:

      1. Pick an odd number, E.

      2. Pick two prime numbers, P and Q, where                      is
      evenly divisible by E.

      3. Multiply P and Q to get N.


      4. Calculate

Is this scheme equivalent to RSA? Show why or why not.

21.11 Suppose Bob uses the RSA cryptosystem with a very large modulus n
for which the factorization cannot be found in a reasonable amount of time.
Suppose Alice sends a message to Bob by representing each alphabetic
character as an integer between 0 and 25                     and then
encrypting each number separately using RSA with large e and large n. Is
this method secure? If not, describe the most efficient attack against this
encryption method.

21.12 Consider a Diffie-Hellman scheme with a common prime              and a
primitive root

      a. If user A has public key       , what is A’s private key   ?

      b. If user B has public key       , what is the shared secret key K?




                             Page 1146 of 1641

### Verified original source excerpt

**Displayed exercise expression**

$$D=\frac{(P-1)(Q-1)(E-1)+1}{E}.$$

This is an expression from the exercise with its stated assumptions and example parameters.

### Visual source notes

The RSA exercise inset displays the textbook expression for D in the specified example.

[Original PDF p. 1146 — asset-p1146-01 no Drive](https://drive.google.com/file/d/1sFk-Cf9mlAOMBPZGAuujwyB0JQX79ZpP/view?usp=drivesdk) `Imagens/computer-security/asset-p1146-01.png` · [Original PDF p. 1146 — check-p1146 no Drive](https://drive.google.com/file/d/1QC_1Y3xg56hZwEofjtddb7ToQmKEO2m3/view?usp=drivesdk) `Imagens/computer-security/check-p1146.png`
