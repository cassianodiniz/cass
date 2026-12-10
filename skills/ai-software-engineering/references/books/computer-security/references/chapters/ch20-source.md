# Symmetric Encryption and Message Confidentiality

<!-- PDF_PAGE: 1044 -->

# PDF p. 1044

## Chapter 20 Symmetric Encryption and Message Confidentiality

20.1 Symmetric Encryption Principles

Cryptography

Cryptanalysis

Feistel Cipher Structure

20.2 Data Encryption Standard

Data Encryption Standard

Triple DES

20.3 Advanced Encryption Standard

Overview of the Algorithm

Algorithm Details

20.4 Stream Ciphers

Stream Cipher Structure

The RC4 Stream Cipher

The ChaCha20 Stream Cipher

20.5 Cipher Block Modes of Operation

Electronic Codebook Mode

Cipher Block Chaining Mode

Cipher Feedback Mode

Counter Mode

20.6 Key Distribution

20.7 Key Terms, Review Questions, and Problems

Learning Objectives

## After studying this chapter, you should be able to:

- Explain the basic principles of symmetric encryption.
- Understand the significance of the Feistel cipher structure.
- Describe the structure and function of DES.
- Distinguish between two-key and three-key triple DES.
- Describe the structure and function of AES.
- Compare and contrast stream encryption and block cipher encryption.
- Distinguish among the major block cipher modes of operation.
- Discuss the issues involved in key distribution.

<!-- PDF_PAGE: 1045 -->

# PDF p. 1045

Symmetric encryption , also referred to as conventional encryption, secret-key, or single-key encryption, was the only type of encryption in use prior to the development of public-key encryption in the late 1970s. 88  It remains by far the most widely used of the two types of encryption.

This chapter begins with a look at a general model for the symmetric encryption process; this will enable us to understand the context within which the algorithms are used. Then, we look at three important block encryption algorithms: DES, triple DES, and AES. Next, the chapter introduces symmetric stream encryption and describes the stream ciphers RC4 and ChaCha20. We then examine the application of these algorithms to achieve confidentiality.

<!-- PDF_PAGE: 1046 -->

# PDF p. 1046

## 20.1 Symmetric Encryption Principles

At this point, the reader should review Section 2.1. Recall that a symmetric encryption scheme has five ingredients (see Figure 2.1):

- Plaintext: This is the original message or data that is fed into the algorithm as input.
- Encryption algorithm: The encryption algorithm performs various substitutions and transformations on the plaintext.
- Secret key: The secret key is also input to the algorithm. The exact substitutions and transformations performed by the algorithm depend on the key.
- Ciphertext: This is the scrambled message produced as output. It depends on the plaintext and the secret key. For a given message, two different keys will produce two different ciphertexts.
- Decryption algorithm: This is essentially the encryption algorithm run in reverse. It takes the ciphertext and the same secret key and produces the original plaintext.

<!-- PDF_PAGE: 1047 -->

# PDF p. 1047

## Cryptography

Cryptography is the study of the design of encryption and decryption algorithms that are used to ensure the secrecy and/or authenticity of messages. Cryptographic systems are generically classified along three independent dimensions:

- The type of operations used for transforming plaintext to ciphertext. All encryption algorithms are based on two general principles: substitution, in which each element in the plaintext (bit, letter, group of bits or letters) is mapped into another element, and transposition, in which elements in the plaintext are rearranged. The fundamental requirement is that no information be lost (i.e., that all operations be reversible). Most systems, referred to as product systems, involve multiple stages of substitutions and transpositions.
- The number of keys used. If both sender and receiver use the same key, the system is referred to as symmetric, single-key, secret-key, or conventional encryption. If the sender and receiver each use a different key, the system is referred to as asymmetric , two-key, or public-key encryption .
- The way in which the plaintext is processed. A block cipher processes the input one block of elements at a time, producing an output block for each input block. A stream cipher processes the input elements continuously, producing output one element at a time as it goes along.

<!-- PDF_PAGE: 1048 -->

# PDF p. 1048

## Cryptanalysis

The process of attempting to break a cryptographic system to discover the plaintext or key is known as cryptanalysis . The strategy used by the cryptanalyst depends on the nature of the encryption scheme and the information available to the cryptanalyst.

Table 20.1 summarizes the various types of cryptanalytic attacks, based on the amount of information known to the cryptanalyst. The most difficult problem is presented when all that is available is the ciphertext only . In some cases, not even the encryption algorithm is known, but in general, we can assume the opponent does know the algorithm used for encryption. One possible attack under these circumstances is the brute-force attack which tries all possible keys. If the key space is very large, this becomes impractical. Thus, the opponent must rely on an analysis of the ciphertext itself, generally applying various statistical tests to it. To use this approach, the opponent must have some general idea of the type of plaintext that is concealed, such as English or French text, an EXE file, a Java source listing, an accounting file, and so on.

Table 20.1 Types of Attacks on Encrypted Messages

| Type of Attack   | Known to Cryptanalyst                                                                                                                                                  |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ciphertext only  | • Encryption algorithm • Ciphertext to be decoded                                                                                                                      |
| Known plaintext  | • Encryption algorithm • Ciphertext to be decoded • One or more plaintext - ciphertext pairs formed with the secret key                                                |
| Chosen plaintext | • Encryption algorithm • Ciphertext to be decoded • Plaintext message chosen by cryptanalyst, together with its corresponding ciphertext generated with the secret key |

[Original PDF p. 1048 — check-p1048 no Drive](https://drive.google.com/file/d/1UKBnlp2fmBJhuuzxqF7MI-CCjvRaEBwN/view?usp=drivesdk) `Imagens/computer-security/check-p1048.png`

<!-- PDF_PAGE: 1049 -->

# PDF p. 1049

| Chosen ciphertext   | • Encryption algorithm • Ciphertext to be decoded • Purported ciphertext chosen by cryptanalyst, together with its corresponding decrypted plaintext generated with the secret key                                                                                                                      |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Chosen text         | • Encryption algorithm • Ciphertext to be decoded • Plaintext message chosen by cryptanalyst, together with its corresponding ciphertext generated with the secret key • Purported ciphertext chosen by cryptanalyst, together with its corresponding decrypted plaintext generated with the secret key |

The ciphertext-only attack is the easiest to defend against because the opponent has the least amount of information with which to work. In many cases, however, the analyst has more information. The analyst may be able to capture one or more plaintext messages as well as their encryptions. Or the analyst may know that certain plaintext patterns will appear in a message. For example, a file that is encoded in the Postscript format always begins with the same pattern, or there may be a standardized header or banner to an electronic funds transfer message, and so on. All these are examples of known plaintext . With this knowledge, the analyst may be able to deduce the key on the basis of the way in which the known plaintext is transformed.

Closely related to the known-plaintext attack is what might be referred to as a probable-word attack. If the opponent is working with the encryption of some general prose message, they may have little knowledge of what is in the message. However, if the opponent is after some very specific information, then parts of the message may be known. For example, if an entire accounting file is being transmitted, the opponent may know the placement of certain key words in the header of the file. As another example, the source code for a program developed by a corporation might include a copyright statement in some standardized position.

<!-- PDF_PAGE: 1050 -->

# PDF p. 1050

If the analyst is able somehow to get the source system to insert into the system a message chosen by the analyst, then a chosen-plaintext attack is possible. In general, if the analyst is able to choose the messages to encrypt, the analyst may deliberately pick patterns that can be expected to reveal the structure of the key.

Table 20.1 lists two other types of attack: chosen ciphertext and chosen text. These are less commonly employed as cryptanalytic techniques but are nevertheless possible avenues of attack.

Only relatively weak algorithms fail to withstand a ciphertext-only attack. Generally, an encryption algorithm is designed to withstand a known-plaintext attack.

An encryption scheme is computationally secure if the ciphertext generated by the scheme meets one or both of the following criteria:

- The cost of breaking the cipher exceeds the value of the encrypted information.
- The time required to break the cipher exceeds the useful lifetime of the information.

Unfortunately, it is very difficult to estimate the amount of effort required to cryptanalyze ciphertext successfully. However, assuming there are no inherent mathematical weaknesses in the algorithm, then a brute-force attack has to be used, and here we can make some reasonable estimates about costs and time.

A brute-force attack involves trying every possible key until an intelligible translation of the ciphertext into plaintext is obtained. On average, half of all possible keys must be tried to achieve success. This type of attack is discussed in Section 2.1.

<!-- PDF_PAGE: 1051 -->

# PDF p. 1051

## Feistel Cipher Structure

Many symmetric block encryption algorithms, including DES, have a Feistel cipher structure first described by Horst Feistel of IBM in 1973 [FEIS73] and shown in Figure 20.1. The inputs to the encryption algorithm are a plaintext block of length 2 w bits and a key K . The plaintext block is divided into two halves, and The two halves of the data pass through n rounds of processing and then combine to produce the ciphertext block. Each round i has as inputs and derived from the previous round, as well as a subkey derived from the overall K . In general, the subkeys are different from K and from each other and are generated from the key by a subkey generation algorithm.

Figure 20.1 Classical Feistel Network



### Visual source notes

The Feistel network structure uses round keys, a round function, swaps, and XOR operations.

[Original PDF p. 1051 — asset-p1051-01 no Drive](https://drive.google.com/file/d/1V-DVJYqyP5zLRebKTxfluSF2jrTyNbDX/view?usp=drivesdk) `Imagens/computer-security/asset-p1051-01.png` · [Original PDF p. 1051 — check-p1051 no Drive](https://drive.google.com/file/d/1LrZX9U2nFOZq4jkTZ3IccKKBcHDHemtx/view?usp=drivesdk) `Imagens/computer-security/check-p1051.png`

<!-- PDF_PAGE: 1052 -->

# PDF p. 1052

All rounds have the same structure. A substitution is performed on the left half of the data. This is done by applying a round function F to the right half of the data and then taking the exclusive-OR (XOR) of the output of that function and the left half of the data. The round function has the same general structure for each round but is parameterized by the round subkey  Following this substitution, a permutation is performed that consists of the interchange of the two halves of the data.

The Feistel structure is a particular example of the more general structure used by all symmetric block ciphers. In general, a symmetric block cipher consists of a sequence of rounds, with each round performing substitutions and permutations conditioned by a secret key value. The exact realization of a symmetric block cipher depends on the choice of the following parameters and design features:

- Block size: Larger block sizes mean greater security (all other things being equal) but reduced encryption/decryption speed. A block size of 128 bits is a reasonable tradeoff and is nearly universal among recent block cipher designs.
- Key size: Larger key size means greater security but may decrease encryption/decryption speed. The most common key lengths in modern algorithms are 128 or 256 bits.
- Number of rounds: The essence of a symmetric block cipher is that a single round offers inadequate security but that multiple rounds offer increasing security. A typical size is 16 rounds.
- Subkey generation algorithm: Greater complexity in this algorithm should lead to greater difficulty of cryptanalysis.
- Round function: Again, greater complexity generally means greater resistance to cryptanalysis.

There are two other considerations in the design of a symmetric block cipher:

- Fast software encryption/ decryption : In many cases, encryption is embedded in applications or utility functions in such a way as to preclude a hardware implementation. Accordingly, the speed of execution of the algorithm becomes a concern.
- Ease of analysis: Although we would like to make our algorithm as difficult as possible to cryptanalyze, there is great benefit in making the algorithm easy to analyze. That is, if the algorithm can be concisely and clearly explained, it is easier to analyze that algorithm for cryptanalytic vulnerabilities and, therefore, develop a higher level of assurance as to its

<!-- PDF_PAGE: 1053 -->

# PDF p. 1053

strength. DES, for example, does not have an easily analyzed functionality.

Decryption with a symmetric block cipher is essentially the same as the encryption process. The rule is as follows: Use the ciphertext as input to the algorithm but use the subkeys in reverse order. That is, use in the first round, in the second round, and so on until is used in the last round. This is a nice feature because it means we need not implement two different algorithms, one for encryption and one for decryption.

<!-- PDF_PAGE: 1054 -->

# PDF p. 1054

## 20.2 Data Encryption Standard

The most commonly used symmetric encryption algorithms are block ciphers. A block cipher processes the plaintext input in fixed-size blocks and produces a block of ciphertext of equal size for each plaintext block. This section and the next focus on the three most important symmetric block ciphers: the Data Encryption Standard (DES), triple DES (3DES), and the Advanced Encryption Standard (AES).

<!-- PDF_PAGE: 1055 -->

# PDF p. 1055

## Data Encryption Standard

The most widely used encryption scheme is based on the Data Encryption Standard (DES) adopted in 1977 by the National Bureau of Standards, now the National Institute of Standards and Technology (NIST), as FIPS 46 ( Data Encryption Standard , January 1977). The algorithm itself is referred to as the Data Encryption Algorithm (DEA). 89

The DES algorithm can be described as follows: The plaintext is 64 bits in length, and the key is 56 bits in length; longer plaintext amounts are processed in 64-bit blocks. The DES structure is a minor variation of the Feistel network shown in Figure 20.1. There are 16 rounds of processing. From the original 56bit key, 16 subkeys are generated, one of which is used for each round.

The process of decryption with DES is essentially the same as the encryption process. The rule is as follows: Use the ciphertext as input to the DES algorithm, but use the subkeys in reverse order. That is, use on the first iteration, on the second iteration, and so on until is used on the sixteenth and last iteration.

<!-- PDF_PAGE: 1056 -->

# PDF p. 1056

Triple DES
Triple DES (3DES) was first standardized for use in financial applications in
ANSI standard X9.17 in 1985. 3DES was incorporated as part of the Data
Encryption Standard in 1999 with the publication of FIPS 46-3, which has since
been replaced by NIST SP 800-67 (Recommendation for the Triple Data
Encryption Algorithm (TDEA) Block Cipher, November 2017).

3DES uses three keys and three executions of the DES algorithm. The function
follows an encrypt-decrypt-encrypt (EDE) sequence (see Figure 20.2a):

                         𝐶 = E (𝐾3 , D(𝐾2 , E(𝐾1 , 𝑝)))

Where

                                𝐶 = ciphertext
                                𝑃 = plaintext




                  E(𝐾, 𝑋) = DES encryption of 𝑋 using key 𝐾
                  D(𝐾, 𝑌) = DES decryption of 𝑌 using key 𝐾


Figure 20.2 Triple DES




                               Page 1056 of 1641

### Verified original source excerpt

**Triple DES encryption**

$$C=E(K_3,D(K_2,E(K_1,P))).$$

[Original PDF p. 1056 — check-p1056 no Drive](https://drive.google.com/file/d/17nZb8tRoCLpaJW_6pbjXZ0IfM9sWeb9n/view?usp=drivesdk) `Imagens/computer-security/check-p1056.png`

<!-- PDF_PAGE: 1057 -->

# PDF p. 1057

Decryption is simply the same operation with the keys reversed (see Figure
20.2b):



                         𝑃 = D (𝐾1 , E(𝐾2 , D(𝐾3 , C)))

There is no cryptographic significance to the use of decryption for the second
stage of 3DES encryption. Its only advantage is that it allows users of 3DES to
decrypt data encrypted by users of the older single DES.


          𝐶 = E (𝐾1 , D(𝐾1 , E(𝐾1 , 𝑃))) = E(𝐾, 𝑃)


With three distinct keys, 3DES has an effective key length of 168 bits. FIPS 46-
3 also allows for the use of two keys with this provides for a key length of 112
bits. FIPS 46-3 includes the following guidelines for 3DES:

• 3DES is the FIPS approved symmetric encryption algorithm of choice.
• The original DES, which uses a single 56-bit key, is permitted under the
      standard for legacy systems only. New procurements should support
      3DES.


                                Page 1057 of 1641

### Verified original source excerpt

**Triple DES decryption**

$$P=D(K_1,E(K_2,D(K_3,C))).$$

The diagram shows the inverse processing sequence, using keys \(K_3,K_2,K_1\) in that order.

### Visual source notes

Triple DES uses encrypt–decrypt–encrypt for encryption and the inverse sequence for decryption.

[Original PDF p. 1057 — asset-p1057-01 no Drive](https://drive.google.com/file/d/12aAw_9oE9hBI33OObGGXC0TuaeOUkTR1/view?usp=drivesdk) `Imagens/computer-security/asset-p1057-01.png` · [Original PDF p. 1057 — check-p1057 no Drive](https://drive.google.com/file/d/1jrLDseySX2k4Dn6wNU2Dh1t1jyd_9MN6/view?usp=drivesdk) `Imagens/computer-security/check-p1057.png`

<!-- PDF_PAGE: 1058 -->

# PDF p. 1058

- Government organizations with legacy DES systems are encouraged to transition to 3DES.
- It is anticipated that 3DES and the Advanced Encryption Standard (AES) will coexist as FIPS-approved algorithms, allowing for a gradual transition to AES.

It is easy to see that 3DES is a formidable algorithm. Because the underlying cryptographic algorithm is DEA, 3DES can claim the same resistance to cryptanalysis based on the algorithm as is claimed for DEA. Further, with a 168-bit key length, brute-force attacks are effectively impossible.

Ultimately, AES is intended to replace 3DES, but this process will take a number of years. NIST anticipates that 3DES will remain an approved algorithm (for U.S. government use) for the foreseeable future.

<!-- PDF_PAGE: 1059 -->

# PDF p. 1059

20.3 Advanced Encryption Standard
The Advanced Encryption Standard (AES) was issued as a federal
information processing standard FIPS 197 (Advanced Encryption Standard,
November 2001). It is intended to replace DES and triple DES with an
algorithm that is more secure and efficient.




                              Page 1059 of 1641

[Original PDF p. 1059 — check-p1059 no Drive](https://drive.google.com/file/d/1ekNirpJDcB-0tgy_3lnnHGSQDaNTJPQN/view?usp=drivesdk) `Imagens/computer-security/check-p1059.png`

<!-- PDF_PAGE: 1060 -->

# PDF p. 1060

## Overview of the Algorithm

AES uses a block length of 128 bits and a key length that can be 128, 192, or 256 bits. In the description of this section, we assume a key length of 128 bits, which is likely to be the one most commonly implemented.

Figure 20.3 shows the overall structure of AES. The input to the encryption and decryption algorithms is a single 128-bit block. In FIPS 197, this block is depicted as a square matrix of bytes. This block is copied into the State array, which is modified at each stage of encryption or decryption. After the final stage, State is copied to an output matrix. Similarly, the 128-bit key is depicted as a square matrix of bytes. This key is then expanded into an array of key schedule words; each word is 4 bytes, and the total key schedule is 44 words for the 128-bit key. The ordering of bytes within a matrix is by column. So, for example, the first 4 bytes of a 128-bit plaintext input to the encryption cipher occupy the first column of the in matrix, the second 4 bytes occupy the second column, and so on. Similarly, the first 4 bytes of the expanded key, which form a word, occupy the first column of the w matrix.

Figure 20.3 AES Encryption and Decryption



Page 1060 of 1641

### Visual source notes

AES encryption and decryption diagrams show Add Round Key, substitution, shifts, Mix Columns, inverse operations, and key expansion.

[Original PDF p. 1060 — asset-p1060-01 no Drive](https://drive.google.com/file/d/10kAj7d3Xt04mqWiLgC-ChKD4lj4p3aoT/view?usp=drivesdk) `Imagens/computer-security/asset-p1060-01.png` · [Original PDF p. 1060 — check-p1060 no Drive](https://drive.google.com/file/d/1hJBvNHmY9AM71SmQAYqraYN5emxAH-Ed/view?usp=drivesdk) `Imagens/computer-security/check-p1060.png`

<!-- PDF_PAGE: 1061 -->

# PDF p. 1061

The following comments give some insight into AES:

1. One noteworthy feature of this structure is that it is not a Feistel structure. Recall that in the classic Feistel structure, half of the data block is used to modify the other half of the data block, then the halves are swapped. AES does not use a Feistel structure but processes the entire data block in parallel during each round using substitutions and permutation.
2. The key that is provided as input is expanded into an array of forty-four, 32-bit words,  Four distinct words (128 bits) serve as a round key for each round.
3. Four different stages are used, one of permutation and three of substitution:
- Substitute Bytes: Uses a table, referred to as an S-box, 90  to perform a byte-by-byte substitution of the block.
- Shift Rows: A simple permutation that is performed row by row.
- Mix Columns: A substitution that alters each byte in a column as a function of all of the bytes in the column.
- Add Round key: A simple bitwise XOR of the current block with a portion of the expanded key.
4. The structure is quite simple. For both encryption and decryption, the cipher begins with an Add Round Key stage followed by nine rounds that each includes all four stages, followed by a tenth round of three stages. Figure 20.4 depicts the structure of a full encryption round.

Figure 20.4 AES Encryption Round

<!-- PDF_PAGE: 1062 -->

# PDF p. 1062

5. Only the Add Round Key stage makes use of the key. For this reason, the cipher begins and ends with an Add Round Key stage. Any other stage applied at the beginning or end is reversible without knowledge of the key and, therefore, would add no security.
6. The Add Round Key stage by itself would not be formidable. The other three stages together scramble the bits but by themselves would provide no security because they do not use the key. We can view the cipher as alternating operations of XOR encryption (Add Round Key) of a block followed by scrambling of the block (the other three stages), followed by XOR encryption and so on. This scheme is both efficient and highly secure.
7. Each stage is easily reversible. For the Substitute Byte, Shift Row, and Mix Columns stages, an inverse function is used in the decryption algorithm. For the Add Round Key stage, the inverse is achieved by XORing the same round key to the block, using the result that
8. As with most block ciphers, the decryption algorithm makes use of the expanded key in reverse order. However, the decryption algorithm is not identical to the encryption algorithm. This is a consequence of the particular structure of AES.
9. Once it is established that all four stages are reversible, it is easy to verify that decryption does recover the plaintext. Figure 20.3 lays out encryption

### Visual source notes

The single AES round shows Sub Bytes, Shift Rows, Mix Columns, and Add Round Key on the state.

[Original PDF p. 1062 — asset-p1062-01 no Drive](https://drive.google.com/file/d/1Df3E-uDNM5vGmUp50NhpIidjRFZOXJzu/view?usp=drivesdk) `Imagens/computer-security/asset-p1062-01.png` · [Original PDF p. 1062 — check-p1062 no Drive](https://drive.google.com/file/d/1YdV136PL95qZd-65jmWgkTO2xjbqEWIG/view?usp=drivesdk) `Imagens/computer-security/check-p1062.png`

<!-- PDF_PAGE: 1063 -->

# PDF p. 1063

and decryption going in opposite vertical directions. At each horizontal
    point (e.g., the dashed line in the figure), State is the same for both
    encryption and decryption.
10. The final round of both encryption and decryption consists of only three
    stages. Again, this is a consequence of the particular structure of AES and
    is required to make the cipher reversible.




                             Page 1063 of 1641

[Original PDF p. 1063 — check-p1063 no Drive](https://drive.google.com/file/d/1R3ANZiLex7iBoLpdHyA2FLcKwwk2UH8h/view?usp=drivesdk) `Imagens/computer-security/check-p1063.png`

<!-- PDF_PAGE: 1064 -->

# PDF p. 1064

Algorithm Details
We now look briefly at the principal elements of AES in more detail. A more
detailed description is given in [STAL20a].
Substitute Bytes Transformation

The forward substitute byte transformation, called SubBytes, is a simple
table lookup. AES defines a matrix of byte values, called an S-box (see Table
20.2a), that contains a permutation of all possible 256, 8-bit values. Each
individual byte of State is mapped into a new byte in the following way: The
leftmost 4 bits of the byte are used as a row value, and the rightmost 4 bits are
used as a column value. These row and column values serve as indexes into the
S-box to select a unique 8-bit output value. For example, the hexadecimal
value91 {95} references row 9, column 5 of the S-box, which contains the value
{2A}. Accordingly, the value {95} is mapped into the value {2A}.


Table 20.2

AES S-Boxes




                                Page 1064 of 1641

[Original PDF p. 1064 — check-p1064 no Drive](https://drive.google.com/file/d/1zcryLeBY2N74zXkCK-jlJDxy_NCEXEX8/view?usp=drivesdk) `Imagens/computer-security/check-p1064.png`

<!-- PDF_PAGE: 1065 -->

# PDF p. 1065

Page 1065 of 1641

### Verified original source excerpt

**AES substitution lookup tables**

**(a) S-box**

| x \ y | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 63 | 7C | 77 | 7B | F2 | 6B | 6F | C5 | 30 | 01 | 67 | 2B | FE | D7 | AB | 76 |
| 1 | CA | 82 | C9 | 7D | FA | 59 | 47 | F0 | AD | D4 | A2 | AF | 9C | A4 | 72 | C0 |
| 2 | B7 | FD | 93 | 26 | 36 | 3F | F7 | CC | 34 | A5 | E5 | F1 | 71 | D8 | 31 | 15 |
| 3 | 04 | C7 | 23 | C3 | 18 | 96 | 05 | 9A | 07 | 12 | 80 | E2 | EB | 27 | B2 | 75 |
| 4 | 09 | 83 | 2C | 1A | 1B | 6E | 5A | A0 | 52 | 3B | D6 | B3 | 29 | E3 | 2F | 84 |
| 5 | 53 | D1 | 00 | ED | 20 | FC | B1 | 5B | 6A | CB | BE | 39 | 4A | 4C | 58 | CF |
| 6 | D0 | EF | AA | FB | 43 | 4D | 33 | 85 | 45 | F9 | 02 | 7F | 50 | 3C | 9F | A8 |
| 7 | 51 | A3 | 40 | 8F | 92 | 9D | 38 | F5 | BC | B6 | DA | 21 | 10 | FF | F3 | D2 |
| 8 | CD | 0C | 13 | EC | 5F | 97 | 44 | 17 | C4 | A7 | 7E | 3D | 64 | 5D | 19 | 73 |
| 9 | 60 | 81 | 4F | DC | 22 | 2A | 90 | 88 | 46 | EE | B8 | 14 | DE | 5E | 0B | DB |
| A | E0 | 32 | 3A | 0A | 49 | 06 | 24 | 5C | C2 | D3 | AC | 62 | 91 | 95 | E4 | 79 |
| B | E7 | C8 | 37 | 6D | 8D | D5 | 4E | A9 | 6C | 56 | F4 | EA | 65 | 7A | AE | 08 |
| C | BA | 78 | 25 | 2E | 1C | A6 | B4 | C6 | E8 | DD | 74 | 1F | 4B | BD | 8B | 8A |
| D | 70 | 3E | B5 | 66 | 48 | 03 | F6 | 0E | 61 | 35 | 57 | B9 | 86 | C1 | 1D | 9E |
| E | E1 | F8 | 98 | 11 | 69 | D9 | 8E | 94 | 9B | 1E | 87 | E9 | CE | 55 | 28 | DF |
| F | 8C | A1 | 89 | 0D | BF | E6 | 42 | 68 | 41 | 99 | 2D | 0F | B0 | 54 | BB | 16 |

**(b) Inverse S-box**

| x \ y | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 52 | 09 | 6A | D5 | 30 | 36 | A5 | 38 | BF | 40 | A3 | 9E | 81 | F3 | D7 | FB |
| 1 | 7C | E3 | 39 | 82 | 9B | 2F | FF | 87 | 34 | 8E | 43 | 44 | C4 | DE | E9 | CB |
| 2 | 54 | 7B | 94 | 32 | A6 | C2 | 23 | 3D | EE | 4C | 95 | 0B | 42 | FA | C3 | 4E |
| 3 | 08 | 2E | A1 | 66 | 28 | D9 | 24 | B2 | 76 | 5B | A2 | 49 | 6D | 8B | D1 | 25 |
| 4 | 72 | F8 | F6 | 64 | 86 | 68 | 98 | 16 | D4 | A4 | 5C | CC | 5D | 65 | B6 | 92 |
| 5 | 6C | 70 | 48 | 50 | FD | ED | B9 | DA | 5E | 15 | 46 | 57 | A7 | 8D | 9D | 84 |
| 6 | 90 | D8 | AB | 00 | 8C | BC | D3 | 0A | F7 | E4 | 58 | 05 | B8 | B3 | 45 | 06 |
| 7 | D0 | 2C | 1E | 8F | CA | 3F | 0F | 02 | C1 | AF | BD | 03 | 01 | 13 | 8A | 6B |
| 8 | 3A | 91 | 11 | 41 | 4F | 67 | DC | EA | 97 | F2 | CF | CE | F0 | B4 | E6 | 73 |
| 9 | 96 | AC | 74 | 22 | E7 | AD | 35 | 85 | E2 | F9 | 37 | E8 | 1C | 75 | DF | 6E |
| A | 47 | F1 | 1A | 71 | 1D | 29 | C5 | 89 | 6F | B7 | 62 | 0E | AA | 18 | BE | 1B |
| B | FC | 56 | 3E | 4B | C6 | D2 | 79 | 20 | 9A | DB | C0 | FE | 78 | CD | 5A | F4 |
| C | 1F | DD | A8 | 33 | 88 | 07 | C7 | 31 | B1 | 12 | 10 | 59 | 27 | 80 | EC | 5F |
| D | 60 | 51 | 7F | A9 | 19 | B5 | 4A | 0D | 2D | E5 | 7A | 9F | 93 | C9 | 9C | EF |
| E | A0 | E0 | 3B | 4D | AE | 2A | F5 | B0 | C8 | EB | BB | 3C | 83 | 53 | 99 | 61 |
| F | 17 | 2B | 04 | 7E | BA | 77 | D6 | 26 | E1 | 69 | 14 | 63 | 55 | 21 | 0C | 7D |

### Visual source notes

The source prints the AES S-box and inverse S-box as two hexadecimal lookup grids.

[Original PDF p. 1065 — asset-p1065-01 no Drive](https://drive.google.com/file/d/1wVhkilWibOFkWaiiZ51sIYXQ7auY2AlN/view?usp=drivesdk) `Imagens/computer-security/asset-p1065-01.png` · [Original PDF p. 1065 — check-p1065 no Drive](https://drive.google.com/file/d/1gxnptJmN7CdLBmFv6GG8zX3AXlCQw5LW/view?usp=drivesdk) `Imagens/computer-security/check-p1065.png`

<!-- PDF_PAGE: 1066 -->

# PDF p. 1066

Here is an example of the SubBytes transformation:
The S-box is constructed using properties of finite fields. The topic of finite
fields is beyond the scope of this book; it is discussed in detail in [STAL20a].




The inverse substitute byte transformation, called InvSubBytes, makes use of
the inverse S-box shown in Table 20.2b. Note, for example, that the input {2A}
produces the output {95}, and the input {95} to the S-box produces {2A}.
The S-box is designed to be resistant to known cryptanalytic attacks.
Specifically, the AES developers sought a design that has a low correlation
between input bits and output bits and the property that the output cannot be
described as a simple mathematical function of the input.
Shift Row Transformation

For the forward shift row transformation, called ShiftRows, the first row of
State is not altered. For the second row, a 1-byte circular left shift is performed.
For the third row, a 2-byte circular left shift is performed. For the third row, a 3-
byte circular left shift is performed. The following is an example of ShiftRows:




                                  Page 1066 of 1641

### Verified original source excerpt

**AES round example, Sub Bytes and Shift Rows**

Input state:

| Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- |
| EA | 04 | 65 | 85 |
| 83 | 45 | 5D | 96 |
| 5C | 33 | 98 | B0 |
| F0 | 2D | AD | C5 |

The figure then shows Sub Bytes:

| Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- |
| 87 | F2 | 4D | 97 |
| EC | 6E | 4C | 90 |
| 4A | C3 | 46 | E7 |
| 8C | D8 | 95 | A6 |

After Shift Rows:

| Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- |
| 87 | F2 | 4D | 97 |
| 6E | 4C | 90 | EC |
| 46 | E7 | 4A | C3 |
| A6 | 8C | D8 | 95 |

### Visual source notes

The AES worked example displays the input state and the output of Sub Bytes.

The same AES state is rearranged by Shift Rows.

[Original PDF p. 1066 — asset-p1066-01 no Drive](https://drive.google.com/file/d/1FJFBieEgeOv-n-8yWPgoWNfZXWteFITT/view?usp=drivesdk) `Imagens/computer-security/asset-p1066-01.png` · [Original PDF p. 1066 — asset-p1066-02 no Drive](https://drive.google.com/file/d/1zc0QBeyaoWnvB4AgQQTjdTXgW_mFwnGD/view?usp=drivesdk) `Imagens/computer-security/asset-p1066-02.png` · [Original PDF p. 1066 — check-p1066 no Drive](https://drive.google.com/file/d/1gu-cvzyQwMib-aPxzL4FcjnIInx9_ZIz/view?usp=drivesdk) `Imagens/computer-security/check-p1066.png`

<!-- PDF_PAGE: 1067 -->

# PDF p. 1067

The inverse shift row transformation, called InvShiftRows, performs the
circular shifts in the opposite direction for each of the last three rows with a 1-
byte circular right shift for the second row and so on.
The shift row transformation is more substantial than it may first appear. This is
because the State, as well as the cipher input and output, is treated as an array
of four 4-byte columns. Thus, on encryption, the first 4 bytes of the plaintext are
copied to the first column of State and so on. Further, as will be seen, the round
key is applied to State column by column. Thus, a row shift moves an
individual byte from one column to another, which is a linear distance of a
multiple of 4 bytes. In addition, note the transformation ensures that the 4 bytes
of one column are spread out to four different columns.
Mix Column Transformation

The forward mix column transformation, called MixColumns, operates on
each column individually. Each byte of a column is mapped into a new value
that is a function of all 4 bytes in the column. The mapping makes use of
equations over finite fields. The following is an example of MixColumns:




The mapping is designed to provide a good mixing among the bytes of each
column. The mix column transformation combined with the shift row
transformation ensures that after a few rounds all output bits depend on all input
bits.
Add Round Key Transformation

In the forward add round key transformation, called AddRoundKey, the 128
bits of State are bitwise XORed with the 128 bits of the round key. The
operation is viewed as a column-wise operation between the four bytes of a
State column and one word of the round key; it can also be viewed as a byte-
level operation. The following is an example of AddRoundKey:



                                  Page 1067 of 1641

### Verified original source excerpt

**AES round example, Mix Columns output**

| Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- |
| 47 | 40 | A3 | 4C |
| 37 | D4 | 70 | 9F |
| 94 | E4 | 3A | 42 |
| ED | A5 | A6 | BC |

### Visual source notes

The Mix Columns example mixes each post-shift column using the AES transform.

[Original PDF p. 1067 — asset-p1067-01 no Drive](https://drive.google.com/file/d/1dABBgV1IueyD7kiIg3Nxw5jiOJhClcN9/view?usp=drivesdk) `Imagens/computer-security/asset-p1067-01.png` · [Original PDF p. 1067 — check-p1067 no Drive](https://drive.google.com/file/d/1_B9vL7YxnqzdxWj17aphj0PotJEBQxEA/view?usp=drivesdk) `Imagens/computer-security/check-p1067.png`

<!-- PDF_PAGE: 1068 -->

# PDF p. 1068

The first matrix is State, and the second matrix is the round key.

      The inverse add round key transformation is identical to the forward add
      round key transformation because the XOR operation is its own inverse.

      The add round key transformation is as simple as possible and affects
      every bit of State. The complexity of the round key expansion plus the
      complexity of the other stages of AES ensure security.

      AES Key Expansion
      The AES key expansion algorithm takes as input a 4-word (16-byte) key
      and produces a linear array of 44 words (176 bytes). This is sufficient to
      provide a 4-word round key for the initial Add Round Key stage and each
      of the 10 rounds of the cipher.

The key is copied into the first four words of the expanded key. The remainder
of the expanded key is filled in four words at a time. Each added word
     depends on the immediately preceding word,          and the word four
positions back,       A complex finite-field algorithm is used in generating the
expanded key.




                                Page 1068 of 1641

### Verified original source excerpt

**AES round example, Add Round Key**

Round key:

| Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- |
| AC | 19 | 28 | 57 |
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |

State after adding the round key:

| Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- |
| EB | 59 | 8B | 1B |
| 40 | 2E | A1 | C3 |
| F2 | 38 | 13 | 42 |
| 1E | 84 | E7 | D2 |

**Arithmetic check of the source.** The last printed byte is D2. The two printed operands BC and 6A XOR to D6. The original result remains in the table.

### Visual source notes

The Add Round Key example XORs the intermediate state with a round-key matrix.

[Original PDF p. 1068 — asset-p1068-01 no Drive](https://drive.google.com/file/d/1XQ8m94kaLHX0QqreLAMufy0rLke6QBNg/view?usp=drivesdk) `Imagens/computer-security/asset-p1068-01.png` · [Original PDF p. 1068 — check-p1068 no Drive](https://drive.google.com/file/d/1bhc4PJIXE-tdAQAkW8eGby4tY6mZHsyd/view?usp=drivesdk) `Imagens/computer-security/check-p1068.png`

<!-- PDF_PAGE: 1069 -->

# PDF p. 1069

## 20.4 Stream Ciphers and RC4

A block cipher processes the input one block of elements at a time, producing an output block for each input block. A stream cipher processes the input elements continuously, producing output one element at a time as it goes along. Although block ciphers are far more common, there are certain applications in which a stream cipher is more appropriate. Examples are given subsequently in this book. We begin with an overview of stream cipher structure and then examine the RC4 and ChaCha20 stream ciphers.

<!-- PDF_PAGE: 1070 -->

# PDF p. 1070

Stream Cipher Structure
A typical stream cipher encrypts plaintext 1 byte at a time, although a stream
cipher may be designed to operate on 1 bit at a time or on units larger than a
byte at a time. Figure 2.3b is a representative diagram of stream cipher
structure. In this structure, a key is input to a pseudorandom bit generator that
produces a stream of 8-bit numbers that are apparently random. A
pseudorandom stream is one that is unpredictable without knowledge of the
input key and that has an apparently random character. The output of the
generator, called a keystream, is combined 1 byte at a time with the plaintext
stream using the bitwise exclusive-OR (XOR) operation. For example, if the
next byte generated by the generator is 01101100 and the next plaintext byte is
11001100, then the resulting ciphertext byte is:



                 11001100                plaintext
                ⊕ 01101100               key stream
                  10100000               ciphertext


Decryption requires the use of the same pseudorandom sequence.


                 10100000                ciphertext
                ⊕ 01101100               key stream
                  11001100               plaintext


With a properly designed pseudorandom number generator, a stream cipher can
be as secure as block cipher of comparable key length. The primary advantage
of a stream cipher is that stream ciphers are almost always faster and use far less
code than do block ciphers. The RC4 stream cipher, for example, can be
implemented in just a few lines of code. The advantage of a block cipher is that
you can reuse keys. However, if two plaintexts are encrypted with the same key
using a stream cipher, then cryptanalysis is often quite simple [DAWS96]. If the
two ciphertext streams are XORed together, the result is the XOR of the original
plaintexts. If the plaintexts are text strings, credit card numbers, or other byte
streams with known properties, then cryptanalysis may be successful.

For applications that require encryption/decryption of a stream of data, such as
over a data communications channel or a browser/Web link, a stream cipher
might be the better alternative. For applications that deal with blocks of data,
                                 Page 1070 of 1641

### Original PDF monospaced lines

```text
 11001100        plaintext
                 key stream
```

```text
              ciphertext
10100000
```

```text
              plaintext
11001100
```

[Original PDF p. 1070 — check-p1070 no Drive](https://drive.google.com/file/d/1OzB3O0tSovTOHhkkpNnVTvwLCF3PRw3p/view?usp=drivesdk) `Imagens/computer-security/check-p1070.png`

<!-- PDF_PAGE: 1071 -->

# PDF p. 1071

such as file transfer, e-mail, and database, block ciphers may be more
appropriate. However, either type of cipher can be used in virtually any
application




                                Page 1071 of 1641

[Original PDF p. 1071 — check-p1071 no Drive](https://drive.google.com/file/d/1f8FmVWf0wnN0bcxhMeelpQ1yuMBT9pe4/view?usp=drivesdk) `Imagens/computer-security/check-p1071.png`

<!-- PDF_PAGE: 1072 -->

# PDF p. 1072

## The RC4 Stream Cipher

The RC4 stream cipher was designed in 1987 by Ron Rivest for RSA Security. It is a variable-key-size stream cipher with byte-oriented operations. The algorithm is based on the use of a random permutation. Analysis shows that the period of the cipher is overwhelmingly likely to be greater than  [ROBS95]. Eight to sixteen machine operations are required per output byte, and the cipher can be expected to run very quickly in software. RC4 was used in the SSL/TLS (Secure Sockets Layer/Transport Layer Security) standards that have been defined for communication between Web browsers and servers. It is also used in the WEP (Wired Equivalent Privacy) protocol and the newer Wi-Fi Protected Access (WPA) protocol that are part of the IEEE 802.11 wireless LAN standard. RC4 was kept as a trade secret by RSA Security. In September 1994, the RC4 algorithm was anonymously posted on the Internet on the Cypherpunks anonymous remailers list.

A number of papers have been published analyzing methods of attacking RC4. Until recently, none of these approaches seemed practical against RC4 with a reasonable key length, such as 128 bits. A more serious problem was reported in [FLUH01]. The authors demonstrate that the WEP protocol, intended to provide confidentiality on 802.11 wireless LAN networks, is vulnerable to a particular attack approach. In essence, the problem is not with RC4 itself but the way in which keys are generated for use as input to RC4. This particular problem does not appear to be relevant to other applications using RC4 and can be remedied in WEP by changing the way in which keys are generated. This problem points out the difficulty in designing a secure system that involves both cryptographic functions and protocols that make use of them. Recent cryptanalysis results have approached being practically exploitable. Hence in 2015, the IETF published RFC 7465 that prohibits the use of RC4 in TLS.

<!-- PDF_PAGE: 1073 -->

# PDF p. 1073

The ChaCha20 Stream Cipher
The ChaCha20 stream cipher is the 20-round version of the ChaCha stream
cipher family developed by Daniel J. Bernstein in 2008 [BERN08]. It is closely
related to his earlier 2005 Salsa20 stream cipher that was approved by the
European eStream project which identified a selection of stream ciphers for
widespread use. ChaCha20 uses a pseudorandom round function based on add-
XOR-rotate (AXR) operations on an internal state of sixteen 32 bit words
arranged as a matrix. Use of these 32 bit addition, bitwise addition (XOR), and
rotation operations avoids the possibility of timing attacks in software
implementations of this cipher. They can be efficiently implemented on modern
CPUs, and can provide better performance than software implementations of
AES.
ChaCha20 has been adopted as a replacement for RC4 in a number of
algorithms. Google adopted a variant of it, using a 32 bit counter and a 96 bit
nonce, for use in TLS over TCP in 2014. This usage was standardized by the
IETF in RFC 7539 in 2015, which was then replaced by RFC 8439 in 2018. It
was also specified for use in IPSec, that we describe in Chapter 22. In these
standards, ChaCha20 is combined with the Poly1305 message authentication
algorithm, also designed by Bernstein, that together form an efficient
authenticated encryption algorithm. This combination was also adopted by the
OpenSSH secure remote login protocol. ChaCha20 is also used in several
pseudo-random number generators, replacing earlier use of RC4.
Algorithm Details

The ChaCha20 algorithm is remarkably simple and quite easy to explain. We
follow the description given in RFC 8439. The initial state includes a 128 bit
constant, a 256 bit key, a 32 bit counter, and a 96 bit nonce. Note that
Bernstein’s original specification [BERN08] used 64 bit counters and nonce.
This change is not cryptographically significant, though it does reduce the
maximum length of data that may be encrypted. The constant is just the ASCII
values for the string “expand 32-byte k.” The use of a counter allows the easy
decryption of any 64 byte block in a stream of up to blocks (256 GiB). As with
all stream ciphers, the initial state must be different for each stream encrypted.
This means the 96 bit nonce must be unique for each stream. RFC 8439
provides some guidance on the selection of the nonce.
The initial state of sixteen 32 bit words, arranged in a matrix, is created from
these values as shown on the left side of Figure 20.5.
Figure 20.5

ChaCha20 State Matrix Initialization and Indexing

                                 Page 1073 of 1641

[Original PDF p. 1073 — check-p1073 no Drive](https://drive.google.com/file/d/14RHMGCv5o6eXL85vBj25maH1clxBau67/view?usp=drivesdk) `Imagens/computer-security/check-p1073.png`

<!-- PDF_PAGE: 1074 -->

# PDF p. 1074

ChaCha20 State Matrix Initialization and Indexing ChaCha uses a quarter-round function with four AXR operations on four 32 bit words at a time, for efficient implementation. Assume the state matrix elements are indexed from 0 to 15 as shown on the right side of Figure 20.5. Then the quarter-round function on four of these words is defined (in C-like pseudocode) as follows:

| exppa,, 99   | “nd 3”   | “2-by"   | "te k'   |
|--------------|----------|----------|----------|
| Key          | Key      | Key      | Key      |
| Key          | Key      | Key      | Key      |
| Counter      | Nonce    | Nonce    | Nonce    |

|   0 |   1 |   2 |   3 |
|-----|-----|-----|-----|
|   4 |   5 |   6 |   7 |
|   8 |   9 |  10 |  11 |
|  12 |  13 |  14 |  15 |

```
QR(a, b, c, d):
      a += b;  d ^= a;  d <<<= 16;
      c += d;  b ^= c;  b <<<= 12;
      a += b;  d ^= a;  d <<<= 8;
      c += d;  b ^= c;  b <<<= 7;
      end
```

The ChaCha20 algorithm uses 20 rounds to compute a new state value. These rounds comprise four quarter-round functions on different groups of words. Alternate rounds operate on either columns or diagonals. This can be considered as 10 double rounds operating on the state matrix s as follows:

```
double_round(s):
   // Odd round
   QR(s[0], s[4], s[8],  s[12]) // 1st column
   QR(s[1], s[5], s[9],  s[13]) // 2nd column
   QR(s[2], s[6], s[10], s[14]) // 3rd column
   QR(s[3], s[7], s[11], s[15]) // 4th column
   // Even round
   QR(s[0], s[5], s[10], s[15]) // diagonal 1 (main d
iagonal)
   QR(s[1], s[6], s[11], s[12]) // diagonal 2
```

### Visual source notes

The ChaCha20 state layout includes constants, key words, counter, nonce, and indexed word positions.

[Original PDF p. 1074 — asset-p1074-01 no Drive](https://drive.google.com/file/d/1oump9Gm9n9x1Zji5xWSv1aGB1hjsXuZY/view?usp=drivesdk) `Imagens/computer-security/asset-p1074-01.png` · [Original PDF p. 1074 — check-p1074 no Drive](https://drive.google.com/file/d/1cpgaHKRmnkc0I_smgXfKUBvylkv7Zdod/view?usp=drivesdk) `Imagens/computer-security/check-p1074.png`

<!-- PDF_PAGE: 1075 -->

# PDF p. 1075

```
   QR(s[2], s[7], s[8],  s[13]) // diagonal 3
   QR(s[3], s[4], s[9],  s[14]) // diagonal 4
   End
```

The final state is then added to the initial state to create the next block of the stream key. The overall ChaCha20 block function is as follows:

```
chacha20_block(key, counter, nonce):
   state = constants | key | counter | nonce
   initial_state = state
   for i=1 upto 10
          double_round(state)
          end
   state += initial_state
   return state
   end
```

This block function is called repeatedly, with the counter incremented each time, to generate the stream key which is XOR'd with each block of the message plaintext or ciphertext when encrypting or decrypting, respectively. On the final block, only as many bits as needed of the stream key are XOR'd with the message. If a specific block of the message needs to be encrypted or decrypted, then this function can be called with the required counter value in order to create the necessary stream key for that specific block.

The ChaCha20 cipher is designed to provide 256-bit security, provided the nonce is unique. Several papers have been published describing possible attacks on reduced round versions of ChaCha. To date, these have only been able to possibly break six- or seven-round versions of the cipher [AFKR08]. The full 20-round version is believed secure.

<!-- PDF_PAGE: 1076 -->

# PDF p. 1076

20.5 Cipher Block Modes of Operation
A symmetric block cipher processes one block of data at a time. In the case of
DES and 3DES, the block length is 64 bits. For longer amounts of plaintext, it is
necessary to break the plaintext into 64-bit blocks (padding the last block if
necessary). To apply a block cipher in a variety of applications, five modes of
operation were originally defined by NIST SP 800-38A (Recommendation for
Block Cipher Modes of Operation: Methods and Techniques, December 2001).
Additional modes are defined in NIST SP 800-38B (CMAC), 38C (CCM) and
38D (GCM), and OCB is defined in RFC 7253. These modes are intended to
cover virtually all the possible applications of encryption for which a block
cipher could be used. These modes are intended for use with any symmetric
block cipher, including triple DES and AES. The modes are summarized in
Table 20.3, and four of these are described briefly in the remainder of this
section. We describe the OCB mode in Chapter 21, and the CMAC, CCM, and
GCM modes in Appendix E.
Table 20.3 Block Cipher Modes of Operation




                                Page 1076 of 1641

[Original PDF p. 1076 — check-p1076 no Drive](https://drive.google.com/file/d/19qAMMsMbV49XHGXRwRa4FlaF5vgpwF0u/view?usp=drivesdk) `Imagens/computer-security/check-p1076.png`

<!-- PDF_PAGE: 1077 -->

# PDF p. 1077

| Mode                        | Description                                                                                                                                                                                              | Typical Application                                                                       |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| Electronic Codebook (ECB)   | Each block of plaintext bits is encoded independently using the same key.                                                                                                                                | • Secure transmission of single values (e.g., an encryption key)                          |
| Cipher Block Chaining (CBC) | The input to the encryption algorithm is the XOR of the next block of plaintext and the preceding block of ciphertext.                                                                                   | • General-purpose block-oriented transmission • Authentication (CBC-MAC) using last block |
| Cipher Feedback (CFB)       | Input is processed s bits at a time. Preceding ciphertext is used as input to the encryption algorithm to produce pseudorandom output, which is XORed with plaintext to produce next unit of ciphertext. | • General-purpose stream-oriented transmission • Authentication                           |
| Output Feedback (OFB)       | Similar to CFB, except that the input to the encryption algorithm is the preceding pseudorandom output.                                                                                                  | • Stream-oriented transmission over noisy channel (e.g., satellite communication)         |
| Counter (CTR)               | Each block of plaintext is XORed with an encrypted counter. The counter is incremented for each subsequent block.                                                                                        | • General-purpose block-oriented transmission                                             |

<!-- PDF_PAGE: 1078 -->

# PDF p. 1078

|                                                 |                                                                                                                                                                   | • Useful for high- speed requirements                             |
|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| Cipher-based Message Authentication Code (CMAC) | A variation of CBC-MAC mode that adjusts the final message block for greater security before using it to create the final block which is the authentication code. | • Authentication                                                  |
| Offset Codebook (OCB)                           | Each block of plaintext is XORed with a unique offset before encryption, and an encrypted authentication code is generated.                                       | • Authenticated Encryption on a stream                            |
| Counter with Cipher Block Chaining Mode (CCM)   | Provide both confidentiality and the authentication by combining Counter (CTR) and Cipher Block Chaining (CBC-MAC) modes.                                         | • Authenticated Encryption where the data is available in advance |
| Galois Counter Mode (GCM)                       | Provide both confidentiality and the authentication by combining Counter (CTR) mode with a Galois polynomial MAC.                                                 | • Authenticated Encryption on a stream                            |

<!-- PDF_PAGE: 1079 -->

# PDF p. 1079

## Electronic Codebook Mode

The simplest way to proceed is what is known as electronic codebook (ECB) mode, in which plaintext is handled b bits at a time and each block of plaintext is encrypted using the same key (see Figure 2.3a). The term codebook is used because, for a given key, there is a unique ciphertext for every b-bit block of plaintext. Therefore, one can imagine a gigantic codebook in which there is an entry for every possible b-bit plaintext pattern showing its corresponding ciphertext.

With ECB, if the same b-bit block of plaintext appears more than once in the message, it always produces the same ciphertext. Because of this, for lengthy messages, the ECB mode may not be secure. If the message is highly structured, it may be possible for a cryptanalyst to exploit these regularities. For example, if it is known that the message always starts out with certain predefined fields, then the cryptanalyst may have a number of known plaintext-ciphertext pairs with which to work. If the message has repetitive elements with a period of repetition a multiple of b-bits, then these elements can be identified by the analyst. This may help in the analysis or may provide an opportunity for substituting or rearranging blocks.

To overcome the security deficiencies of ECB, we would like a technique in which the same plaintext block if repeated produces different ciphertext blocks.

<!-- PDF_PAGE: 1080 -->

# PDF p. 1080

Cipher Block Chaining Mode
In the cipher block chaining (CBC) mode (see Figure 20.6), the input to the
encryption algorithm is the XOR of the current plaintext block and the
preceding ciphertext block; the same key is used for each block. In effect, we
have chained together the processing of the sequence of plaintext blocks. The
input to the encryption function for each plaintext block bears no fixed
relationship to the plaintext block. Therefore, repeating patterns of b-bits are not
exposed.
Figure 20.6 Cipher Block Chaining (CBC) Mode




For decryption, each cipher block is passed through the decryption algorithm.
The result is XORed with the preceding ciphertext block to produce the
plaintext block. To see that this works, we can write
               𝐶𝑗 = E(𝐾, [𝐶𝑗−1 ⊕ 𝑃𝑗 ])
where E[K, X] is the encryption of plaintext X using key K, and is the
exclusive-OR operation. Then,


                                 Page 1080 of 1641

### Verified original source excerpt

**Cipher block chaining**

$$C_j=E(K,[C_{j-1}\oplus P_j]).$$

### Visual source notes

CBC feeds the previous ciphertext block into the encryption and decryption relationship.

[Original PDF p. 1080 — asset-p1080-01 no Drive](https://drive.google.com/file/d/1DmufBBpzkADdG1Znxj1CBz2aKYfa16ni/view?usp=drivesdk) `Imagens/computer-security/asset-p1080-01.png` · [Original PDF p. 1080 — check-p1080 no Drive](https://drive.google.com/file/d/1NW8nzY_8g7SPPVy0kWjIekOvH_E-NL_p/view?usp=drivesdk) `Imagens/computer-security/check-p1080.png`

<!-- PDF_PAGE: 1081 -->

# PDF p. 1081

## Cipher Block Chaining

The CBC decryption relation recovers the plaintext block with (P_j=C_{j-1}\oplus D(K,C_j)). For the first block use (P_1=\mathrm{IV}\oplus D(K,C_1)).

The source discusses the dependence of confidentiality and integrity on initialization, authenticated inputs, and the processing mode. For defensive implementation, use maintained authenticated-encryption interfaces and verify ciphertext, parameters, and tags before relying on plaintext. The CBC demonstration on the preceding page gives the normal encrypt/decrypt structure.

<!-- PDF_PAGE: 1082 -->

# PDF p. 1082

## Cipher Feedback Mode

It is possible to convert any block cipher into a stream cipher by using the cipher feedback (CFB) mode . A stream cipher eliminates the need to pad a message to be an integral number of blocks. It also can operate in real time. Thus, if a character stream is being transmitted, each character can be encrypted and transmitted immediately using a character-oriented stream cipher.

One desirable property of a stream cipher is that the ciphertext be of the same length as the plaintext. Thus, if 8-bit characters are being transmitted, each character should be encrypted using 8 bits. If more than 8 bits are used, transmission capacity is wasted.

Figure 20.7 depicts the CFB scheme. In the figure, it is assumed that the unit of transmission is s bits; a common value is  As with CBC, the units of plaintext are chained together, so the ciphertext of any plaintext unit is a function of all the preceding plaintext.

Figure 20.7 s -bit Cipher Feedback (CFB) Mode

P1





### Visual source notes

CFB shows a shift-register feedback relationship for encryption and decryption.

[Original PDF p. 1082 — asset-p1082-01 no Drive](https://drive.google.com/file/d/1w9p_rhCIm7NjGNOU2-UcpYP5A0gJjEt2/view?usp=drivesdk) `Imagens/computer-security/asset-p1082-01.png` · [Original PDF p. 1082 — check-p1082 no Drive](https://drive.google.com/file/d/1PELACTux50mazhBspuwwjb9ChUdPT87g/view?usp=drivesdk) `Imagens/computer-security/check-p1082.png`

<!-- PDF_PAGE: 1083 -->

# PDF p. 1083

First, consider encryption. The input to the encryption function is a b-bit shift
register that is initially set to some initialization vector (IV). The leftmost (most
significant) s bits of the output of the encryption function are XORed with the
first unit of plaintext to produce the first unit of ciphertext       which is then
transmitted. In addition, the contents of the shift register are shifted left by s
bits, and is placed in the rightmost (least significant) s bits of the shift
register. This process continues until all plaintext units have been encrypted.

For decryption, the same scheme is used, except that the received ciphertext unit
is XORed with the output of the encryption function to produce the plaintext
unit. Note that it is the encryption function that is used, not the decryption
function. This is easily explained. Let        be defined as the most significant s
bits of X. Then,

                              𝐶1 = 𝑃1 ⊕ S𝑠 [E(𝐾, IV)]
Therefore,
                              𝑃1 = 𝐶1 ⊕ S𝑠 [E(𝐾, IV)]
The same reasoning holds for subsequent steps in the process .




                                  Page 1083 of 1641

### Verified original source excerpt

**Cipher feedback, first segment**

$$C_1=P_1\oplus S_s[E(K,\mathrm{IV})],\qquad P_1=C_1\oplus S_s[E(K,\mathrm{IV})].$$

[Original PDF p. 1083 — check-p1083 no Drive](https://drive.google.com/file/d/1pg8z23R2S4KE1MqO_IGPxzIGKX5icZoo/view?usp=drivesdk) `Imagens/computer-security/check-p1083.png`

<!-- PDF_PAGE: 1084 -->

# PDF p. 1084

## Counter Mode

Although interest in the counter (CTR) mode has increased recently with applications to ATM (asynchronous transfer mode) network security and IPSec (IP security), this mode was proposed early on (e.g., [DIFF79]).

Figure 20.8 depicts the CTR mode. A counter equal to the plaintext block size is used. The only requirement stated in SP 800-38A is that the counter value must be different for each plaintext block that is encrypted. Typically, the counter is initialized to some value and then incremented by 1 for each subsequent block (modulo 2 𝑏 , where b is the block size). For encryption, the counter is encrypted then XORed with the plaintext block to produce the ciphertext block; there is no chaining. For decryption, the same sequence of counter values is used with each encrypted counter XORed with a ciphertext block to recover the corresponding plaintext block.

Figure 20.8 Counter (CTR) Mode



[LIPM00] lists the following advantages of CTR mode:

- Hardware efficiency: Unlike the three chaining modes, encryption (or decryption) in CTR mode can be done in parallel on multiple blocks of plaintext or ciphertext. For the chaining modes, the algorithm must

### Visual source notes

CTR combines distinct counter blocks with plaintext or ciphertext through the same keystream operation.

[Original PDF p. 1084 — asset-p1084-01 no Drive](https://drive.google.com/file/d/1JEVUFmSlKLkJv_kOFybRcI9VwBEvhqI1/view?usp=drivesdk) `Imagens/computer-security/asset-p1084-01.png` · [Original PDF p. 1084 — check-p1084 no Drive](https://drive.google.com/file/d/14cTaqrjlStcHqhhBbgAyeWmZD_WX-TIB/view?usp=drivesdk) `Imagens/computer-security/check-p1084.png`

<!-- PDF_PAGE: 1085 -->

# PDF p. 1085

- complete the computation on one block before beginning on the next block. This limits the maximum throughput of the algorithm to the reciprocal of the time for one execution of block encryption or decryption. In CTR mode, the throughput is only limited by the amount of parallelism that is achieved.
- Software efficiency: Similarly, because of the opportunities for parallel execution in CTR mode, processors that support parallel features, such as aggressive pipelining, multiple instruction dispatch per clock cycle, a large number of registers, and SIMD instructions, can be effectively utilized.
- Preprocessing: The execution of the underlying encryption algorithm does not depend on input of the plaintext or ciphertext. Therefore, if sufficient memory is available and security is maintained, preprocessing can be used to prepare the output of the encryption boxes that feed into the XOR functions in Figure 20.8. When the plaintext or ciphertext input is presented, then the only computation is a series of XORs. Such a strategy greatly enhances throughput.
- Random access: The i th block of plaintext or ciphertext can be processed in random access fashion. With the chaining modes, block 𝐶𝑖 cannot be computed until the i -1prior block are computed. There may be applications in which a ciphertext is stored, and it is desired to decrypt just one block; for such applications, the random access feature is attractive.
- Provable security: It can be shown that CTR is at least as secure as the other modes discussed in this section.
- Simplicity: Unlike ECB and CBC modes, CTR mode requires only the implementation of the encryption algorithm and not the decryption algorithm. This matters most when the decryption algorithm differs substantially from the encryption algorithm, as it does for AES. In addition, the decryption key scheduling need not be implemented.

<!-- PDF_PAGE: 1086 -->

# PDF p. 1086

## 20.6 Key Distribution

For symmetric encryption to work, the two parties to an exchange must share the same key, and that key must be protected from access by others. Furthermore, frequent key changes are usually desirable to limit the amount of data compromised if an attacker learns the key. Therefore, the strength of any cryptographic system rests with the key distribution technique, a term that refers to the means of delivering a key to two parties that wish to exchange data, without allowing others to see the key. Key distribution can be achieved in a number of ways. For two parties, A and B:

- A key could be selected by A and physically delivered to B.
- A third party could select the key and physically deliver it to A and B.
- If A and B have previously and recently used a key, one party could transmit the new key, encrypted using the old key, to the other.
- If A and B each have an encrypted connection to a third party C, C could deliver a key on the encrypted links to A and B.

Options 1 and 2 call for manual delivery of a key. For link encryption between two directly connected devices, this is a reasonable requirement because each link encryption device is only going to be exchanging data with its partner on the other end of the link. However, for end-to-end encryption over a network, manual delivery is awkward. In a distributed system, any given host or terminal may need to engage in exchanges with many other hosts and terminals over time. Thus, each device needs a number of keys supplied dynamically. The problem is especially difficult in a wide area distributed system.

Option 3 is a possibility for either link encryption or end-to-end encryption, but if an attacker ever succeeds in gaining access to one key, then all subsequent keys are revealed. Even if frequent changes are made to the link encryption keys, these should be done manually. To provide keys for end-to-end encryption, option 4 is preferable.

Figure 20.9 illustrates an implementation that satisfies option 4 for end-to-end encryption. In the figure, link encryption is ignored. This can be added, or not, as required. For this scheme, two kinds of keys are identified:

- Session key: When two end systems (hosts, terminals, etc.) wish to communicate, they establish a logical connection (e.g., virtual circuit). For the duration of that logical connection, all user data are encrypted with a one-time session key. At the conclusion of the session, or connection, the session key is destroyed.
- Permanent key: A permanent key is a key used between entities for the purpose of distributing session keys.The configuration consists of the following elements:

<!-- PDF_PAGE: 1087 -->

# PDF p. 1087

- Key distribution center: The key distribution center (KDC) determines which systems are allowed to communicate with each other. When permission is granted for two systems to establish a connection, the KDC provides a one-time session key for that connection.
- Security service module (SSM): This module, which may consist of functionality at one protocol layer, performs end-to-end encryption and obtains session keys on behalf of users.

Figure 20.9 Automatic Key Distribution for Connection-Oriented Protocol



The steps involved in establishing a connection are shown in Figure 20.9. When one host wishes to set up a connection to another host, it transmits a connectionrequest packet (step 1). The SSM saves that packet and applies to the KDC for permission to establish the connection (step 2). The communication between the SSM and the KDC is encrypted using a key derivation key shared only by this SSM and the KDC. If the KDC approves the connection request, it generates the session key and delivers it to the two appropriate SSMs using a unique permanent key for each SSM (step 3). The requesting SSM can now release the connection request packet, and a connection is set up between the two end systems (step 4). All user data exchanged between the two end systems are encrypted by their respective SSMs using the one-time session key.

The automated key distribution approach provides the flexibility and dynamic characteristics needed to allow a number of terminal users to access a number of hosts and for the hosts to exchange data with each other.

### Visual source notes

A key distribution center provides a session key in the textbook symmetric key distribution model.

[Original PDF p. 1087 — asset-p1087-01 no Drive](https://drive.google.com/file/d/1VCtN4XhdV4WidMnLIE9vqffcZL8SvFXa/view?usp=drivesdk) `Imagens/computer-security/asset-p1087-01.png` · [Original PDF p. 1087 — check-p1087 no Drive](https://drive.google.com/file/d/1bKILCgfQjlqM7_cCwmexIlAakn7e0Cgh/view?usp=drivesdk) `Imagens/computer-security/check-p1087.png`

<!-- PDF_PAGE: 1088 -->

# PDF p. 1088

Another approach to key distribution uses public-key encryption, which we discuss in Chapter 21.

<!-- PDF_PAGE: 1089 -->

# PDF p. 1089

## 20.7 Key Terms, Review Questions, and Problems

## Key Terms

Advanced Encryption Standard (AES)

block cipher

brute-force attack

ChaCha20 stream cipher

cipher block chaining (CBC) mode

cipher feedback (CFB) mode

ciphertext

computationally secure

counter (CTR) mode

cryptanalysis

cryptography

Data Encryption Standard (DES)

Decryption

electronic codebook (ECB) mode

encryption

end-to-end encryption

Feistel cipher

key derivation key

key distribution

key distribution center

keystream

link encryption

modes of operation

plaintext

RC4 stream cipher

session key stream cipher symmetric encryption triple DES (3DES)

<!-- PDF_PAGE: 1090 -->

# PDF p. 1090

session key stream cipher symmetric encryption triple DES (3DES)

<!-- PDF_PAGE: 1091 -->

# PDF p. 1091

## Review Questions

20.1 What are the essential ingredients of a symmetric cipher?

20.2 What are the two basic functions used in encryption algorithms?

20.3 How many keys are required for two people to communicate via a symmetric cipher?

20.4 What is the difference between a block cipher and a stream cipher?

20.5 What are the two general approaches to attacking a cipher?

20.6 Why do some block cipher modes of operation only use encryption while others use both encryption and decryption?

20.7 What is triple encryption?

20.8 Why is the middle portion of 3DES a decryption rather than an encryption?

20.9 What is the difference between link and end-to-end encryption?

20.10 List ways in which secret keys can be distributed to two communicating parties.

20.11 What is the difference between a session key and a key derivation key?

20.12 What is a key distribution center?

<!-- PDF_PAGE: 1092 -->

# PDF p. 1092

Problems
20.1 Show that Feistel decryption is the inverse of Feistel encryption.

20.2 Consider a Feistel cipher composed of 16 rounds with block length 128
bits and key length 128 bits. Suppose for a given k, the key scheduling
algorithm determines values for the first 8 round keys, 𝑘1 , 𝑘2 , . . . 𝑘8 , then sets

                    𝑘9 = 𝑘8 , 𝑘10 = 𝑘7 , 𝑘11 = 𝑘6 , . . . , 𝑘16 = 𝑘1


Suppose you have a ciphertext c. Explain how, with access to an encryption
oracle, you can decrypt c and determine m using just a single oracle query. This
shows that such a cipher is vulnerable to a chosen plaintext attack. (An
encryption oracle can be thought of as a device that, when given a plaintext,
returns the corresponding ciphertext. The internal details of the device are not
known to you, and you cannot break open the device. You can only gain
information from the oracle by making queries to it and observing its
responses.)

20.3 For any block cipher, the fact that it is a nonlinear function is crucial to its
security. To see this, suppose we have a linear block cipher EL that encrypts
128-bit blocks of plaintext into 128-bit blocks of ciphertext. Let EL(k, m)
denote the encryption of a 128-bit message m under a key k (the actual bit
length of k is irrelevant). Thus,


EL(𝑘, [𝑚1 ⊕ 𝑚2 ]) = EL(𝑘, 𝑚1 ) ⊕ EL(𝑘, 𝑚1 ) for all 128‐ bit patterns 𝑚1 , 𝑚2
Describe how, with 128 chosen ciphertexts, an adversary can decrypt any
ciphertext without knowledge of the secret key k. (A “chosen ciphertext” means
that an adversary has the ability to choose a ciphertext and then obtain its
decryption. Here, you have 128 plaintext/ciphertext pairs with which to work,
and you have the ability to chose the value of the ciphertexts.)

20.4 An important property of the round function in ciphers is diffusion, that is
how many output bits a single input bit change can affect. Consider the
ChaCha20 quarter round function QR(a, b, c, d). Assume one bit s changed in
input word a. Can this single bit change potentially change bits in all of the
other 3 words b, c, d?

20.5 Determine how much memory is needed to store all the variables in a
software implementation of the ChaCha20 block function. Is this amount small
enough to allow the algorithm to be used in limited resource devices, such as
used in Internet of Things devices?

                                   Page 1092 of 1641

[Original PDF p. 1092 — check-p1092 no Drive](https://drive.google.com/file/d/1JXUclNtvP5VaFqiXiSVOBoQmP4XF0TTr/view?usp=drivesdk) `Imagens/computer-security/check-p1092.png`

<!-- PDF_PAGE: 1093 -->

# PDF p. 1093

20.6 With the ECB mode, if there is an error in a block of the transmitted ciphertext, only the corresponding plaintext block is affected. However, in the CBC mode, this error propagates. For example, an error in the transmitted (see Figure 20.6) obviously corrupts and

- a. Are any blocks beyond affected?
- b. Suppose there is a bit error in the source version of Through how many ciphertext blocks is this error propagated? What is the effect at the receiver?
3. 20.7 Suppose an error occurs in a block of ciphertext on transmission using CBC. What effect is produced on the recovered plaintext blocks?
4. 20.8 You want to build a hardware device to do block encryption in the cipher block chaining (CBC) mode using an algorithm stronger than DES. 3DES is a good candidate. Figure 20.10 shows two possibilities, both of which follow from the definition of CBC. Which of the two would you choose:
- a. For security?
- b. For performance?

Figure 20.10

Use of Triple DES in CBC Mode

<!-- PDF_PAGE: 1094 -->

# PDF p. 1094

(a) One-loop CBC



(b) Three-loop CBC



### Visual source notes

The exercise compares one-loop CBC and three-loop CBC arrangements.

[Original PDF p. 1094 — asset-p1094-01 no Drive](https://drive.google.com/file/d/1MBZAHlnPupq0a8-ZEnAHt4vXlaRAUtxM/view?usp=drivesdk) `Imagens/computer-security/asset-p1094-01.png` · [Original PDF p. 1094 — check-p1094 no Drive](https://drive.google.com/file/d/1iOmev-3_WSB2UctTnV-x0KDp-l48z-FY/view?usp=drivesdk) `Imagens/computer-security/check-p1094.png`

<!-- PDF_PAGE: 1095 -->

# PDF p. 1095

- 20.9 Can you suggest a security improvement to either option in Figure 20.10, using only three DES chips and some number of XOR functions? Assume you are still limited to two keys.
- 20.10 Fill in the remainder of this table:
- 20.11 CBC-Pad is a block cipher mode of operation used in the older RC5 block cipher, but it could be used in any block cipher. CBC-Pad handles plaintext of any length. The ciphertext is longer than the plaintext by at most the size of a single block. Padding is used to assure that the plaintext input is a multiple of the block length. It is assumed that the original plaintext is an integer number of bytes. This plaintext is padded at the end from 1 to bb bytes, where bb equals the block size in bytes. The pad bytes are all the same and set to a byte that represents the number of bytes of padding. For example, if there are 8 bytes of padding, each byte has the bit pattern 00001000. Why not allow zero bytes of padding? That is, if the original plaintext is an integer multiple of the block size, why not refrain from padding?
- 20.12 Padding may not always be appropriate. For example, one might wish to store the encrypted data in the same memory buffer that originally contained the plaintext. In that case, the ciphertext must be the same length as the original plaintext. A mode for that purpose is the ciphertext stealing (CTS) mode. Figure 20.11a shows an implementation of this mode.
- a. Explain how it works.

| Mode   | Encrypt                                                      | Decrypt                                                     |
|--------|--------------------------------------------------------------|-------------------------------------------------------------|
| ECB    | 𝐶 𝑗 = E(𝐾,𝑃 𝑗 ) 𝑗 = 1, . . .,𝑁                               | 𝑃 𝑗 = D(𝐾,𝐶 𝑗 ) 𝑗 = 1, . . .,𝑁                              |
| CBC    | 𝐶 1 = E(𝐾, [𝑃 1 ⊕IV]) 𝐶 𝑗 = E(𝐾,[𝑃 𝑗 ⊕𝐶 𝑗-1 ]) 𝑗 = 2, . ..,𝑁 | 𝑃 1 = D(𝐾,𝐶 1 ) ⊕ IV 𝑃 𝑗 = D(𝐾,𝐶 𝑗 ) ⊕ 𝐶 𝑗-1 𝑗 = 2, . . .,𝑁 |
| CFB    |                                                              |                                                             |
| CTR    |                                                              |                                                             |

<!-- PDF_PAGE: 1096 -->

# PDF p. 1096

## b. Describe how to decrypt C𝑛-1 and C𝑛 .

Figure 20.11

## Block Cipher Modes for Plaintext Not a Multiple of Block Size



- 20.13 Figure 20.11b shows an alternative to CTS for producing ciphertext of equal length to the plaintext when the plaintext is not an integer multiple of the block size.
- a. Explain the algorithm.
- b. Explain why CTS is preferable to this approach illustrated in Figure 20.11b .

20.14 If a bit error occurs in the transmission of a ciphertext character in 8-bit CFB mode, how far does the error propagate?

20.15 One of the most widely used message authentication codes (MACs), referred to as the Data Authentication Algorithm, is based on DES. The algorithm is both a FIPS publication (FIPS PUB 113) and an ANSI standard (X9.17). The algorithm can be defined as using the cipher block chaining (CBC)

### Visual source notes

The exercise compares ciphertext stealing for a partial block with an alternative construction.

[Original PDF p. 1096 — asset-p1096-01 no Drive](https://drive.google.com/file/d/1n5ldyVkjb84w5R92KpF7mMZdMjMr-Pyv/view?usp=drivesdk) `Imagens/computer-security/asset-p1096-01.png` · [Original PDF p. 1096 — check-p1096 no Drive](https://drive.google.com/file/d/1Q0YCnBEM2NQZfaBBzbkgwZabCdX6QURD/view?usp=drivesdk) `Imagens/computer-security/check-p1096.png`
