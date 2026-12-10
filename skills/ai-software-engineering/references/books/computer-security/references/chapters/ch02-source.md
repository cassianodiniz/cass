# Cryptographic Tools

<!-- PDF_PAGE: 81 -->

# PDF p. 81

## Chapter 2 Cryptographic Tools

## Chapter 2 Cryptographic Tools

### Visual source notes

Chapter 2 title graphic, Cryptographic Tools.

[Original PDF p. 81 — asset-p0081-01 no Drive](https://drive.google.com/file/d/1Dx2qWe9TvvRb-iQUsYOdQA0_N3CDNaC0/view?usp=drivesdk) `Imagens/computer-security/asset-p0081-01.png` · [Original PDF p. 81 — check-p0081 no Drive](https://drive.google.com/file/d/1aUPTXAA2gVHPv3glsjd-T_qhtPOzfi29/view?usp=drivesdk) `Imagens/computer-security/check-p0081.png`

<!-- PDF_PAGE: 82 -->

# PDF p. 82

## 2.1 Confidentiality with Symmetric Encryption

The universal technique for providing confidentiality for transmitted or stored data is symmetric encryption. This section introduces the basic concept of symmetric encryption. This is followed by an overview of the two most important symmetric encryption algorithms: the Data Encryption Standard (DES) and the Advanced Encryption Standard (AES), which are block encryption algorithms. Finally, this section introduces the concept of symmetric stream encryption algorithms.

<!-- PDF_PAGE: 83 -->

# PDF p. 83

## Symmetric Encryption

Symmetric encryption, also referred to as conventional encryption or single-key encryption, was the only type of encryption in use prior to the introduction of public-key encryption in the late 1970s. Countless individuals and groups, from Julius Caesar to the German U-boat force to present-day diplomatic, military, and commercial users, have used symmetric encryption for secret communication. It remains the more widely used of the two types of encryption.

A symmetric encryption scheme has five ingredients (see Figure 2.1):

- Plaintext: This is the original message or data that is fed into the algorithm as input.
- Encryption algorithm: The encryption algorithm performs various substitutions and transformations on the plaintext.
- Secret key: The secret key is also input into the encryption algorithm. The exact substitutions and transformations performed by the algorithm depend on the key.
- Ciphertext: This is the scrambled message produced as output. It depends on the plaintext and the secret key. For a given message, two different keys will produce two different ciphertexts.
- Decryption algorithm: This is essentially the encryption algorithm run in reverse. It takes the ciphertext and the secret key and produces the original plaintext.

## Figure 2.1

## Simplified Model of Symmetric Encryption



There are two requirements for secure use of symmetric encryption:

1. We need a strong encryption algorithm. At a minimum, we would like the algorithm to be such that an opponent who knows the algorithm and has access to one or more ciphertexts would be unable to decipher the ciphertext or figure out the key. This requirement is usually stated in a stronger form: The opponent should be unable to decrypt ciphertext or discover the key even if they are in possession of a number of ciphertexts together with the plaintext that produced each ciphertext.
2. The sender and receiver must have obtained copies of the secret key in a secure fashion and must keep the key secure. If someone can discover the key and knows the algorithm, all communication using this key is readable.

### Visual source notes

Symmetric encryption uses the same secret key for the encryption and decryption sides.

[Original PDF p. 83 — asset-p0083-01 no Drive](https://drive.google.com/file/d/1fz2fb-t1aGpSEUWO5h_RXi69hXPQemMj/view?usp=drivesdk) `Imagens/computer-security/asset-p0083-01.png` · [Original PDF p. 83 — check-p0083 no Drive](https://drive.google.com/file/d/1Ji0n11p7QuinuweCgUAkhPfCZypvro1G/view?usp=drivesdk) `Imagens/computer-security/check-p0083.png`

<!-- PDF_PAGE: 84 -->

# PDF p. 84

There are two general approaches to attacking a symmetric encryption scheme. The first attack is known as cryptanalysis. Cryptanalytic attacks rely on the nature of the algorithm plus perhaps some knowledge of the general characteristics of the plaintext, or even some sample plaintext-ciphertext pairs. This type of attack exploits the characteristics of the algorithm to attempt to deduce a specific plaintext or to deduce the key being used. If the attack succeeds in deducing the key, the effect is catastrophic: All future and past messages encrypted with that key are compromised.

The second method, known as the brute-force attack, is to try every possible key on a piece of ciphertext until an intelligible translation into plaintext is obtained. On average, half of all possible keys must be tried to achieve success. That is, if there are x different keys, on average an attacker would discover the actual key after tries. There is more to a bruteforce attack than simply running through all possible keys. Unless known plaintext is provided, the analyst must be able to recognize plaintext as plaintext. If the message is just plain text in English, then the result pops out easily, although the task of recognizing English would have to be automated. If the text message has been compressed before encryption, then recognition is more difficult. And if the message is some more general type of data, such as a numerical file, and this has been compressed, the problem becomes even more difficult to automate. Thus, to supplement the brute-force approach, some degree of knowledge about the expected plaintext is needed, and some means of automatically distinguishing plaintext from garble is also needed.

<!-- PDF_PAGE: 85 -->

# PDF p. 85

The most commonly used symmetric encryption algorithms are block ciphers. A block cipher
processes the plaintext input in fixed-size blocks and produces a block of ciphertext of equal
size for each plaintext block. The algorithm processes longer plaintext amounts as a series of
fixed-size blocks. The most important symmetric algorithms, all of which are block ciphers,
are the Data Encryption Standard (DES), triple DES, and the Advanced Encryption Standard
(AES); see Table 2.1. This subsection provides an overview of these algorithms. Chapter 20
will present the technical details.

Table 2.1

Comparison of Three Popular Symmetric Encryption Algorithms




Data Encryption Standard
For many years, the most widely used encryption scheme was based on the Data Encryption
Standard (DES) adopted in 1977 by the National Bureau of Standards, now the National
Institute of Standards and Technology (NIST), as FIPS 46 (Data Encryption Standard,
January 1977).3 The algorithm itself is referred to as the Data Encryption Algorithm (DEA).
DES takes a plaintext block of 64 bits and a key of 56 bits to produce a ciphertext block of 64
bits.

Concerns about the strength of DES fall into two categories: concerns about the algorithm
itself and concerns about the use of a 56-bit key. The first concern refers to the possibility
that cryptanalysis is possible by exploiting the characteristics of the DES algorithm. Over the
years, there have been numerous attempts to find and exploit weaknesses in the algorithm,
making DES the most-studied encryption algorithm in existence. Despite numerous
approaches, no one has so far reported a fatal weakness in DES.

A more serious concern is key length. With a key length of 56 bits, there are 256 possible
keys, which is approximately 7.2 x 106 keys. Given the speed of commercial off-the-shelf
processors, this key length is woefully inadequate. A paper from Seagate Technology
[SEAG08] suggests that a rate of one billion (109) key combinations per second is reasonable
for today’s multicore computers. Recent offerings confirm this. Both Intel and AMD now
offer hardware-based instructions to accelerate the use of AES. Tests run on a contemporary
multicore Intel machine resulted in an encryption rate of about half a billion encryptions per
second [BASU12]. Another recent analysis suggests that with contemporary supercomputer
technology, a rate of 1013 encryptions/s is reasonable [AROR12].



                                       Page 85 of 1641

### Verified original source excerpt

**Table 2.1. Comparison of Three Popular Symmetric Encryption Algorithms**

| Parameter | DES | Triple DES | AES |
| --- | --- | --- | --- |
| Plaintext block size (bits) | 64 | 64 | 128 |
| Ciphertext block size (bits) | 64 | 64 | 128 |
| Key size (bits) | 56 | 112 or 168 | 128, 192, or 256 |

DES = Data Encryption Standard. AES = Advanced Encryption Standard.

### Visual source notes

Table 2.1 compares DES, Triple DES, and AES block sizes and key lengths.

[Original PDF p. 85 — asset-p0085-01 no Drive](https://drive.google.com/file/d/19LQJLk_RMDUuWqFPQ52PwgxuYGjETh0D/view?usp=drivesdk) `Imagens/computer-security/asset-p0085-01.png` · [Original PDF p. 85 — check-p0085 no Drive](https://drive.google.com/file/d/147s6qfoRbr_Kn8di_fagv4pHr4syPl0L/view?usp=drivesdk) `Imagens/computer-security/check-p0085.png`

<!-- PDF_PAGE: 86 -->

# PDF p. 86

With these results in mind, Table 2.2 shows how much time is required for a brute-force
attack for various key sizes. As can be seen, a single PC can break DES in about a year; if
multiple PCs work in parallel, the time is drastically shortened. And today’s supercomputers
should be able to find a key in about an hour. Key sizes of 128 bits or greater are effectively
unbreakable using simply a brute-force approach. Even if we managed to speed up the
attacking system by a factor of 1 trillion 1012 it would still take over 100,000 years to break a
code using a 128-bit key.


Table 2.2
Average Time Required for Exhaustive Key Search




Fortunately, there are a number of alternatives to DES, the most important of which are triple
DES and AES, discussed in the remainder of this section.


Triple DES
The life of DES was extended by the use of triple DES (3DES), which involves repeating the
basic DES algorithm three times, using either two or three unique keys, for a key size of 112
or 168 bits. 3DES was first standardized for use in financial applications in ANSI standard
X9.17 in 1985. 3DES was incorporated as part of the Data Encryption Standard in 1999, with
the publication of FIPS 46-3, and then separately as NIST SP 800-67 (Recommendation for
the Triple Data Encryption Algorithm (TDEA) Block Cipher, November 2017).

3DES has two attractions that assure its widespread use over a number of years. First, with its
168-bit key length, it overcomes DES’s vulnerability to brute-force attack. Second, the
underlying encryption algorithm in 3DES is the same as in DES. This algorithm has been
subjected to more scrutiny than any other encryption algorithm over a longer period of time,
and no effective cryptanalytic attack based on the algorithm rather than brute force has been
found. Accordingly, there is a high level of confidence that 3DES is very resistant to
cryptanalysis. If security were the only consideration, then 3DES would be an appropriate
choice for a standardized encryption algorithm for decades to come.

The principal drawback of 3DES is that the algorithm is relatively sluggish in software. The
original DES was designed for mid-1970s hardware implementation and does not produce

                                        Page 86 of 1641

### Verified original source excerpt

**Table 2.2. Average Time Required for Exhaustive Key Search**

| Key Size (bits) | Cipher | Number of Alternative Keys | Time Required at 10⁹ decryptions/µs | Time Required at 10¹³ decryptions/µs |
| --- | --- | --- | --- | --- |
| 56 | DES | 2⁵⁶ ≈ 7.2 × 10¹⁶ | 2⁵⁵ µs = 1.125 years | 1 hour |
| 128 | AES | 2¹²⁸ ≈ 3.4 × 10³⁸ | 2¹²⁷ µs = 5.3 × 10²¹ years | 5.3 × 10¹⁷ years |
| 168 | Triple DES | 2¹⁶⁸ ≈ 3.7 × 10⁵⁰ | 2¹⁶⁷ µs = 5.8 × 10³³ years | 5.8 × 10²⁹ years |
| 192 | AES | 2¹⁹² ≈ 6.3 × 10⁵⁷ | 2¹⁹¹ µs = 9.8 × 10⁴⁰ years | 9.8 × 10³⁶ years |
| 256 | AES | 2²⁵⁶ ≈ 1.2 × 10⁷⁷ | 2²⁵⁵ µs = 1.8 × 10⁶⁰ years | 1.8 × 10⁵⁶ years |

**Arithmetic check of the source.** The elapsed times are approximately consistent with the stated rates per second. For example, dividing 2⁵⁵ by 10¹³ operations/second gives about one hour. The printed header and cell units are reproduced above. This is a historical comparison based on assumed throughput.

### Visual source notes

Table 2.2 compares key-space sizes and estimated exhaustive-search cost by assumed decryption rate.

[Original PDF p. 86 — asset-p0086-01 no Drive](https://drive.google.com/file/d/1D47b_3DNBFVKMms8d8RNQKtUKqvxDkVN/view?usp=drivesdk) `Imagens/computer-security/asset-p0086-01.png` · [Original PDF p. 86 — check-p0086 no Drive](https://drive.google.com/file/d/1-3c159-oWdgwERcKi7Vd5Ku27G-3MGB0/view?usp=drivesdk) `Imagens/computer-security/check-p0086.png`

<!-- PDF_PAGE: 87 -->

# PDF p. 87

efficient software code. 3DES, which requires three times as many calculations as DES, is
correspondingly slower. A secondary drawback is that both DES and 3DES use a 64-bit
block size. For reasons of both efficiency and security, a larger block size is desirable.

Advanced Encryption Standard
Because of its drawbacks, 3DES is not a reasonable candidate for long-term use. As a
replacement, NIST in 1997 issued a call for proposals for a new Advanced Encryption
Standard (AES) that would have a security strength equal to or better than 3DES and would
significantly improve efficiency. In addition to these general requirements, NIST specified
that AES must be a symmetric block cipher with a block length of 128 bits and support for
key lengths of 128, 192, and 256 bits. Evaluation criteria included security, computational
efficiency, memory requirements, hardware and software suitability, and flexibility.

In a first round of evaluation, 15 proposed algorithms were accepted. A second round
narrowed the field to 5 algorithms. NIST completed its evaluation process and published the
final standard as FIPS 197 (Advanced Encryption Standard, November 2001). NIST selected
Rijndael as the proposed AES algorithm. AES is now widely available in commercial
products. AES will be described in detail in Chapter 20.

Practical Security Issues

Typically, symmetric encryption is applied to a unit of data larger than a single 64-bit or 128-
bit block. E-mail messages, network packets, database records, and other plaintext sources
must be broken up into a series of fixed-length blocks for encryption by a symmetric block
cipher. The simplest approach to multiple-block encryption is known as electronic codebook
(ECB) mode, in which plaintext is handled b bits at a time and each block of plaintext is
encrypted using the same key. Typically b = 64 or b = 128. Figure 2.2a shows the ECB mode.
A plaintext of length nb is divided into n b-bit blocks (P1, P2, …, Pn). Each block is encrypted
using the same algorithm and the same encryption key to produce a sequence of n b-bit
blocks of ciphertext (C1, C2, …, Cn).




Figure 2.2 Types of Symmetric Encryption




                                       Page 87 of 1641

[Original PDF p. 87 — check-p0087 no Drive](https://drive.google.com/file/d/1-QUvtBUwRNXTTGG9SLRDJBHj9XXx_SBS/view?usp=drivesdk) `Imagens/computer-security/check-p0087.png`

<!-- PDF_PAGE: 88 -->

# PDF p. 88

For lengthy messages, the ECB mode may not be secure. A cryptanalyst may be able to exploit regularities in the plaintext to ease the task of decryption. For example, if it is known that the message always starts out with certain predefined fields, then the cryptanalyst may have a number of known plaintext-ciphertext pairs with which to work.

To increase the security of symmetric block encryption for large sequences of data, a number of alternative techniques have been developed, called modes of operation . These modes overcome the weaknesses of ECB; each mode has its own particular advantages. This topic will be explored in Chapter 20.

## Stream Ciphers

### Visual source notes

Independent plaintext blocks become ciphertext blocks in the illustrated ECB block-cipher model.

Stream encryption combines data with a pseudorandom keystream obtained from the shared key.

[Original PDF p. 88 — asset-p0088-01 no Drive](https://drive.google.com/file/d/1n_1w65fskaWYYm3wNTiQ-p6RoQx27aDd/view?usp=drivesdk) `Imagens/computer-security/asset-p0088-01.png` · [Original PDF p. 88 — asset-p0088-02 no Drive](https://drive.google.com/file/d/1RkZWT9JVyhwPHJC9qQWrLgr7PFXEnr3y/view?usp=drivesdk) `Imagens/computer-security/asset-p0088-02.png` · [Original PDF p. 88 — check-p0088 no Drive](https://drive.google.com/file/d/1_wf-6aM291ZeKfJ5UTQhKGmVlq1Ea2oa/view?usp=drivesdk) `Imagens/computer-security/check-p0088.png`

<!-- PDF_PAGE: 89 -->

# PDF p. 89

A block cipher processes the input one block of elements at a time, producing an output block for each input block. A stream cipher processes the input elements continuously, producing output one element at a time, as it goes along. Although block ciphers are far more common, there are certain applications in which a stream cipher is more appropriate. Examples will be given subsequently in this book.

A typical stream cipher encrypts plaintext one byte at a time, although a stream cipher may be designed to operate on one bit at a time or on units larger than a byte at a time. Figure 2.2b is a representative diagram of stream cipher structure. In this structure, a key is input into a pseudorandom bit generator that produces a stream of 8-bit numbers that are apparently random. A pseudorandom stream is one that is unpredictable without knowledge of the input key and that has an apparently random character (see Section 2.5). The output of the generator, called a keystream , is combined one byte at a time with the plaintext stream using the bitwise exclusive-OR (XOR) operation.

With a properly designed pseudorandom number generator, a stream cipher can be as secure as a block cipher of comparable key length. The primary advantage of a stream cipher is that stream ciphers are almost always faster and use far less code than do block ciphers. The advantage of a block cipher is that you can reuse keys. For applications that require encryption/decryption of a stream of data, such as over a data communications channel or a browser/Web link, a stream cipher might be the better alternative. For applications that deal with blocks of data, such as file transfer, e-mail, and database applications, block ciphers may be more appropriate. However, either type of cipher can be used in virtually any application.

<!-- PDF_PAGE: 90 -->

# PDF p. 90

2.2 Message Authentication
and Hash Functions
Encryption protects against passive attack (eavesdropping). A different requirement is to
protect against active attack (falsification of data and transactions). Protection against such
attacks is known as message or data authentication.

A message, file, document, or other collection of data is said to be authentic when it is
genuine and came from its alleged source. Message or data authentication is a procedure that
allows communicating parties to verify that received or stored messages are authentic. 4 The
two important aspects are to verify that the contents of the message have not been altered and
that the source is authentic. We may also wish to verify a message’s timeliness (it has not
been artificially delayed and replayed) and sequence relative to other messages flowing
between two parties. All of these concerns come under the category of data integrity, as was
described in Chapter 1.




Authentication Using Symmetric Encryption
                                        Page 90 of 1641

[Original PDF p. 90 — check-p0090 no Drive](https://drive.google.com/file/d/1btpj3F91WQIXH0zIHyDgDDuQspgj3GYV/view?usp=drivesdk) `Imagens/computer-security/check-p0090.png`

<!-- PDF_PAGE: 91 -->

# PDF p. 91

It would seem possible to perform authentication simply with the use of symmetric
encryption. If we assume that only the sender and receiver share a key (which is as it should
be), then only the genuine sender can encrypt a message successfully for the other participant,
provided the receiver can recognize a valid message. Furthermore, if the message includes an
error-detection code and a sequence number, the receiver is assured that no alterations have
been made and that sequencing is proper. If the message also includes a timestamp, the
receiver is assured that the message has not been delayed beyond the time normally expected
for network transit.

In fact, symmetric encryption alone is not a suitable tool for data authentication. To give one
simple example, in the ECB mode of encryption, if an attacker reorders the blocks of
ciphertext, then each block will still decrypt successfully. However, the reordering may alter
the meaning of the overall data sequence. Although sequence numbers may be used at some
level (e.g., each IP packet), it is typically not the case that a separate sequence number will be
associated with each b-bit block of plaintext. Thus, block reordering is a threat.




Message Authentication without Message Encryption

                                        Page 91 of 1641

[Original PDF p. 91 — check-p0091 no Drive](https://drive.google.com/file/d/1xsgj5cu2APOkE9t8l9FaCNx2zx8KlN-8/view?usp=drivesdk) `Imagens/computer-security/check-p0091.png`

<!-- PDF_PAGE: 92 -->

# PDF p. 92

Message Authentication without Message Encryption In this section, we examine several approaches to message authentication that do not rely on message encryption. In all of these approaches, an authentication tag is generated and appended to each message for transmission. The message itself is not encrypted and can be read at the destination independent of the authentication function at the destination.

Because the approaches discussed in this section do not encrypt the message, message confidentiality is not provided. As was mentioned, message encryption by itself does not provide a secure form of authentication. However, it is possible to combine authentication and confidentiality in a single algorithm by encrypting a message plus its authentication tag. Typically, however, message authentication is provided as a separate function from message encryption. [DAVI89] suggests three situations in which message authentication without confidentiality is preferable:

1. There are a number of applications in which the same message is broadcast to a number of destinations. Two examples are notification to users that the network is now unavailable and an alarm signal in a control center. It is cheaper and more reliable to have only one destination responsible for monitoring authenticity. Thus, the message must be broadcast in plaintext with an associated message authentication tag. The responsible system performs authentication. If a violation occurs, the other destination systems are alerted by a general alarm.
2. Another possible scenario is an exchange in which one side has a heavy load and cannot afford the time to decrypt all incoming messages. Authentication is carried out on a selective basis, with messages being chosen at random for checking.
3. Authentication of a computer program in plaintext is an attractive service. The computer program can be executed without having to decrypt it every time, which would be wasteful of processor resources. However, if a message authentication tag were attached to the program, it could be checked whenever assurance is required of the integrity of the program.

Thus, there is a place for both authentication and encryption in meeting security requirements.

## Message Authentication Code

One authentication technique involves the use of a secret key to generate a small block of data, known as a message authentication code (MAC), that is appended to the message. This technique assumes that two communicating parties, say A and B, share a common secret key KAB. When A has a message to send to B, it calculates the MAC as a complex function of the message and the key: MACM = F(KAB,M). 5  The message plus code are transmitted to the intended recipient. The recipient performs the same calculation on the received message, using the same secret key, to generate a new MAC. The received code is compared to the calculated code (see Figure 2.3). If we assume that only the receiver and the sender know the identity of the secret key, and if the received code matches the calculated code, then:

<!-- PDF_PAGE: 93 -->

# PDF p. 93

1. The receiver is assured that the message has not been altered. If an attacker alters the message but does not alter the code, then the receiver's calculation of the code will differ from the received code. Because the attacker is assumed not to know the secret key, the attacker cannot alter the code to correspond to the alterations in the message.
2. The receiver is assured that the message is from the alleged sender. Because no one else knows the secret key, no one else could prepare a message with a proper code.
3. If the message includes a sequence number (such as is used with X.25, HDLC, and TCP), then the receiver can be assured of the proper sequence because an attacker cannot successfully alter the sequence number.

Figure 2.3

## Message Authentication Using a Message Authentication Code (MAC)



A number of algorithms could be used to generate the code. Previously DES was used; however, AES would now be a more suitable choice. DES or AES is used to generate an encrypted version of the message, using one of the Modes of Use we discuss in Chapter 20. The CBC mode used to be used, but newer, more secure modes such as the Cipher-based Message Authentication Code (CMAC) are now recommended. The resulting MAC needs to be sufficiently large to provide sufficient collision resistance, as we will discuss shortly. A MAC of at least 256 bits or more is typical. There are also some Authenticated Encryption Modes of Use that provide both authentication and encryption at the same time. We list some of these in Table 20.3, and provide further details in Chapter 21.

### Visual source notes

A message authentication code (MAC) is generated and compared using the shared secret key.

[Original PDF p. 93 — asset-p0093-01 no Drive](https://drive.google.com/file/d/1YP6j6UfT6XwWDq_pypTDehxs_QzIm29L/view?usp=drivesdk) `Imagens/computer-security/asset-p0093-01.png` · [Original PDF p. 93 — check-p0093 no Drive](https://drive.google.com/file/d/1ZcE05wyYnFL6ZD_BXHCx9PzmcBIYmVTq/view?usp=drivesdk) `Imagens/computer-security/check-p0093.png`

<!-- PDF_PAGE: 94 -->

# PDF p. 94

The process just described is similar to encryption. One difference is that the authentication
algorithm need not be reversible, as it must be for decryption. It turns out that because of the
mathematical properties of the authentication function, it is less vulnerable to being broken
than encryption.

One-Way Hash Function
An alternative to the MAC is the one-way hash function. As with the MAC, a hash function
accepts a variable-size message M as input and produces a fixed-size message digest H(M) as
output (see Figure 2.4). Typically, the message is padded out to an integer multiple of some
fixed length (e.g., 1024 bits) and the padding includes the value of the length of the original
message in bits. The length field is a security measure to increase the difficulty for an
attacker to produce an alternative message with the same hash value.

Figure 2.4 Cryptographic Hash Function; h = H(M)




Unlike the MAC, a hash function does not take a secret key as input. Figure 2.5 illustrates
three ways in which the message can be authenticated using a hash function. The message
digest can be encrypted using symmetric encryption (see Figure 2.5a); if it is assumed that
only the sender and receiver share the encryption key, then authenticity is assured. The
message digest can also be encrypted using public-key encryption (see Figure 2.5b); this is
explained in Section 2.3. The public-key approach has two advantages: It provides a digital

                                        Page 94 of 1641

### Visual source notes

A hash function maps a variable-length input to a fixed-length output, using padding and a length field in the figure.

[Original PDF p. 94 — asset-p0094-01 no Drive](https://drive.google.com/file/d/14KsTX5Nz5MYzGOQPphAJ_vSgWASWgAAK/view?usp=drivesdk) `Imagens/computer-security/asset-p0094-01.png` · [Original PDF p. 94 — check-p0094 no Drive](https://drive.google.com/file/d/1_ehqbZXDGEDcGMcSZx2405OlOY8J1vQ3/view?usp=drivesdk) `Imagens/computer-security/check-p0094.png`

<!-- PDF_PAGE: 95 -->

# PDF p. 95

signature as well as message authentication, and it does not require the distribution of keys to
communicating parties.

Figure 2.5 Message Authentication Using a One-Way Hash Function




                                        Page 95 of 1641

### Visual source notes

Symmetric encryption protects the message digest used to check authentication in subfigure (a).

Public-key operation on the message digest is verified with the sender's public key in subfigure (b).

[Original PDF p. 95 — asset-p0095-01 no Drive](https://drive.google.com/file/d/167DHbYuoe2DQ9_UqUHHa3hUPn0ad8GqA/view?usp=drivesdk) `Imagens/computer-security/asset-p0095-01.png` · [Original PDF p. 95 — asset-p0095-02 no Drive](https://drive.google.com/file/d/1lUW2U6fYdZNfFXw68i0yenx2YxshEcfO/view?usp=drivesdk) `Imagens/computer-security/asset-p0095-02.png` · [Original PDF p. 95 — check-p0095 no Drive](https://drive.google.com/file/d/1KZh_e3A5niKW8MZ6UxOWm8-FvoOVrGxy/view?usp=drivesdk) `Imagens/computer-security/check-p0095.png`

<!-- PDF_PAGE: 96 -->

# PDF p. 96

These two approaches have an advantage over approaches that encrypt the entire message in that less computation is required. But an even more common approach is the use of a technique that avoids encryption altogether. Several reasons for this interest are pointed out in [TSUD92]:

- Encryption software is quite slow. Even though the amount of data to be encrypted per message is small, there may be a steady stream of messages into and out of a system.
- Encryption hardware costs are nonnegligible. Low-cost chip implementations of DES and AES are available, but the cost adds up if all nodes in a network must have this capability.
- Encryption hardware is optimized toward large data sizes. For small blocks of data, a high proportion of the time is spent in initialization/invocation overhead.
- An encryption algorithm may be protected by a patent.

Figure 2.5c shows a technique that uses a hash function but no encryption for message authentication. This technique, known as a keyed hash MAC, assumes that two communicating parties, say A and B, share a common secret key K . This secret key is incorporated into the process of generating a hash code. In the approach illustrated in Figure 2.5c, when A has a message to send to B, it calculates the hash function over the concatenation of the secret key and the message: MDM = H(K || M || K) 6  It then sends [M || MDM] to B. Because B possesses K , it can recompute H(K || M || K) and verify MDM. Because the secret key itself is not sent, it should not be possible for an attacker to modify an intercepted message. As long as the secret key remains secret, it should not be possible for an attacker to generate a false message.

Note that the secret key is used as both a prefix and a suffix to the message. If the secret key is used as either only a prefix or only a suffix, the scheme is less secure. This topic will be discussed in Chapter 21. Chapter 21 also describes a scheme known as HMAC, which is somewhat more complex than the approach of Figure 2.5c and which has become one of the standard approaches for a keyed hash MAC.

### Visual source notes

A shared secret contributes to the hash in subfigure (c).

[Original PDF p. 96 — asset-p0096-01 no Drive](https://drive.google.com/file/d/1GCeKlnN57HJftMn_fKA6UaLO7bI5EdZK/view?usp=drivesdk) `Imagens/computer-security/asset-p0096-01.png` · [Original PDF p. 96 — check-p0096 no Drive](https://drive.google.com/file/d/1W-Zx_PL1BMmvsvtZh3UqTg3N1gt_Ejkk/view?usp=drivesdk) `Imagens/computer-security/check-p0096.png`

<!-- PDF_PAGE: 97 -->

# PDF p. 97

## Secure Hash Functions

<!-- PDF_PAGE: 98 -->

# PDF p. 98

The one-way hash function, or secure hash function, is important not only in message
authentication but also in digital signatures. In this section, we begin with a discussion of
requirements for a secure hash function. Then we discuss specific algorithms.

Hash Function Requirements
The purpose of a hash function is to produce a “fingerprint” of a file, message, or other block
of data. To be useful for message authentication, a hash function H must have the following
properties:

   1. H can be applied to a block of data of any size.
   2. H produces a fixed-length output.
   3. H(x) is relatively easy to compute for any given x, making both hardware and
      software implementations practical.
   4. For any given code h, it is computationally infeasible to find x such that H(x) = h. A
      hash function with this property is referred to as one-way or preimage resistant.7
   5. For any given block x, it is computationally infeasible to find y≠x. with H (y) = H (x).
      A hash function with this property is referred to as second preimage resistant. This is
      sometimes referred to as weak collision resistant.
   6. It is computationally infeasible to find any pair (x, y) such that H (y) = H (x). A hash
      function with this property is referred to as collision resistant. This is sometimes
      referred to as strong collision resistant.

The first three properties are requirements for the practical application of a hash function to
message authentication.

The fourth property is the one-way property: It is easy to generate a code given a message but
virtually impossible to generate a message given a code. This property is important if the
authentication technique involves the use of a secret value (see Figure 2.5c). The secret value
itself is not sent; however, if the hash function is not one-way, an attacker can easily discover
the secret value. If the attacker can observe or intercept a transmission, the attacker obtains
the message M and the hash code MDM = H(K || M || K). The attacker then inverts the hash
function to obtain K || M || K = H-1(MDM). Because the attacker now has both M and
K || M || K, it is a trivial matter to recover K.

The fifth property guarantees that it is impossible to find an alternative message with the
same hash value as a given message. This prevents forgery when an encrypted hash code is
used (see Figure 2.5a and b). If this property were not true, an attacker would be capable of
the following sequence: First, observe or intercept a message plus its encrypted hash code;
second, generate an unencrypted hash code from the message; and third, generate an alternate
message with the same hash code.

A hash function that satisfies the first five properties in the preceding list is referred to as a
weak hash function. If the sixth property is also satisfied, then it is referred to as a strong hash
function. A strong hash function protects against an attack in which one party generates a
message for another party to sign. For example, suppose Alice agrees to sign an IOU for a
small amount that is sent to her by Bob. Suppose also that Bob can find two messages with

                                         Page 98 of 1641

[Original PDF p. 98 — check-p0098 no Drive](https://drive.google.com/file/d/1a26bkPFbUZYvragIEOMYTnIDE-U_Bhuv/view?usp=drivesdk) `Imagens/computer-security/check-p0098.png`

<!-- PDF_PAGE: 99 -->

# PDF p. 99

the same hash value, one that requires Alice to pay the small amount and one that requires a
large payment. Alice signs the first message, and Bob is then able to claim that the second
message is authentic.

In addition to providing authentication, a message digest also provides data integrity. It
performs the same function as a frame check sequence: If any bits in the message are
accidentally altered in transit, the message digest will be in error.



Security of Hash Functions

As with symmetric encryption, there are two approaches to attacking a secure hash function:
cryptanalysis and brute-force attack. As with symmetric encryption algorithms, cryptanalysis
of a hash function involves exploiting logical weaknesses in the algorithm.

The strength of a hash function against brute-force attacks depends solely on the length of the
hash code produced by the algorithm. For a hash code of length n, the level of effort required
is proportional to the following:


                       Preimage resistant                       2n

                       Second preimage resistant                2n

                       Collision resistant                      2n/2




If collision resistance is required (and this is desirable for a general-purpose secure hash
code), then the value 2n/2 determines the strength of the hash code against brute-force attacks.
Van Oorschot and Wiener [VANO94] presented a design for a $10 million collision search
machine for MD5, which has a 128-bit hash length, that could find a collision in 24 days.
Thus, a 128-bit code may be viewed as inadequate. The next step up, if a hash code is treated
as a sequence of 32 bits, is a 160-bit hash length. With a hash length of 160 bits, the same
search machine would require over four thousand years to find a collision. With today’s
technology, the time would be much shorter, so 160 bits now appears suspect.




Secure Hash Function Algorithms
In recent years, the most widely used hash functions are the Secure Hash Algorithm (SHA)
family. SHA was first developed by the National Institute of Standards and Technology
(NIST) and published as a federal information processing standard (FIPS 180) in 1993. When
weaknesses were discovered in SHA, a revised version was issued as FIPS 180-1 in 1995 and
is generally referred to as SHA-1. SHA-1 produces a hash value of 160 bits. In 2002, NIST

                                        Page 99 of 1641

[Original PDF p. 99 — check-p0099 no Drive](https://drive.google.com/file/d/1yA3MEewNsCWJbaVwSE6TXKWaqVoI6BsP/view?usp=drivesdk) `Imagens/computer-security/check-p0099.png`

<!-- PDF_PAGE: 100 -->

# PDF p. 100

produced a revised version of the standard, FIPS 180-2, that defined three new versions of SHA, with hash value lengths of 256, 384, and 512 bits, known as SHA-256, SHA-384, and SHA-512. These new versions, collectively known as SHA-2, have the same underlying structure and use the same types of modular arithmetic and logical binary operations as SHA1. SHA-2, particularly the 512-bit version, would appear to provide unassailable security. However, because of the structural similarity of SHA-2 to SHA-1, NIST decided to standardize a new hash function that is very different from SHA-2 and SHA-1. This new hash function, known as SHA-3, was published in 2015 and is now available as an alternative to SHA-2. We provide additional information on these functions in Chapter 21 and Appendix J.

## Other Applications of Hash Functions

We have discussed the use of hash functions for message authentication and for the creation of digital signatures (the latter will be discussed in more detail later in this chapter). Here are two other examples of secure hash function applications:

- Passwords: Chapter 3 will explain a scheme in which a hash of a password is stored by an operating system rather than the password itself. Thus, the actual password is

<!-- PDF_PAGE: 101 -->

# PDF p. 101

- not retrievable by a hacker who gains access to the password file. In simple terms, when a user enters a password, the hash of that password is compared to the stored hash value for verification. This application requires preimage resistance and perhaps second preimage resistance.
- Intrusion detection: Store the hash value for a file, H(F), for each file on a system and secure the hash values (e.g., on a write-locked drive or write-once optical disk that is kept secure). One can later determine if a file has been modified by recomputing H(F). An intruder would need to change F without changing H(F). This application requires weak second preimage resistance.

## 2.3 Public-Key Encryption

Of equal importance to symmetric encryption is public-key encryption, which finds use in message authentication and key distribution.

<!-- PDF_PAGE: 102 -->

# PDF p. 102

## Public-Key Encryption Structure

Public-key encryption, first publicly proposed by Diffie and Hellman in 1976 [DIFF76], is the first truly revolutionary advance in encryption in literally thousands of years. Public-key algorithms are based on mathematical functions rather than on simple operations on bit patterns, such as are used in symmetric encryption algorithms. More important, public-key cryptography is also known as asymmetric encryption , as it involves the use of two separate keys, in contrast to symmetric encryption, which uses only one key. The use of two keys has profound consequences in the areas of confidentiality, key distribution, and authentication.

<!-- PDF_PAGE: 103 -->

# PDF p. 103

Before proceeding, we should first mention several common misconceptions concerning public-key encryption. One is that public-key encryption is more secure from cryptanalysis than symmetric encryption. In fact, the security of any encryption scheme depends on (1) the length of the key and (2) the computational work involved in breaking a cipher. There is nothing in principle about either symmetric or public-key encryption that makes one superior to another from the point of view of resisting cryptanalysis. A second misconception is that public-key encryption is a general-purpose technique that has made symmetric encryption obsolete. On the contrary, because of the computational overhead of current public-key encryption schemes, there seems no foreseeable likelihood that symmetric encryption will be abandoned. Finally, there is a feeling that key distribution is trivial when using public-key encryption, compared to the rather cumbersome handshaking involved with key distribution centers for symmetric encryption. For public-key key distribution, some form of protocol is needed, often involving a central agent, and the procedures involved are no simpler or any more efficient than those required for symmetric encryption.

A public-key encryption scheme has six ingredients (see Figure 2.6a):

- Plaintext: This is the readable message or data that is fed into the algorithm as input.
- Encryption algorithm: The encryption algorithm performs various transformations on the plaintext.
- Public and private key: This is a pair of keys that have been selected so that if one is used for encryption, the other is used for decryption. The exact transformations performed by the encryption or decryption algorithms depend on the public or private key that is provided as input. 8
- Ciphertext: This is the scrambled message produced as output. It depends on the plaintext and the key. For a given message, two different keys will produce two different ciphertexts.
- Decryption algorithm: This algorithm accepts the ciphertext and the matching key and produces the original plaintext.

Figure 2.6 Public-Key Cryptography

<!-- PDF_PAGE: 104 -->

# PDF p. 104

As the names suggest, the public key of the pair is made public for others to use, while the
private key is known only to its owner. A general-purpose public-key cryptographic
algorithm relies on one key for encryption and a different but related key for decryption.

The essential steps are the following:


                                         Page 104 of 1641

### Visual source notes

The sender encrypts to a recipient’s public key and the recipient decrypts using the corresponding private key.

A public-key illustration distinguishes sender private-key operations from use of the corresponding public key.

[Original PDF p. 104 — asset-p0104-01 no Drive](https://drive.google.com/file/d/1SW43H_407hdjy2uZv_YxomuigDRbWdTu/view?usp=drivesdk) `Imagens/computer-security/asset-p0104-01.png` · [Original PDF p. 104 — asset-p0104-02 no Drive](https://drive.google.com/file/d/1b04r6HUkXXih773v4Y8uP8x7hbxxZ5ZL/view?usp=drivesdk) `Imagens/computer-security/asset-p0104-02.png` · [Original PDF p. 104 — check-p0104 no Drive](https://drive.google.com/file/d/1lH5mhux3qshc-oJmBdFgNBo8uJv7m41S/view?usp=drivesdk) `Imagens/computer-security/check-p0104.png`

<!-- PDF_PAGE: 105 -->

# PDF p. 105

1. Each user generates a pair of keys to be used for the encryption and decryption of
      messages.
   2. Each user places one of the two keys in a public register or other accessible file. This
      is the public key. The companion key is kept private. As Figure 2.6a suggests, each
      user maintains a collection of public keys obtained from others.
   3. If Bob wishes to send a private message to Alice, he encrypts the message using
      Alice’s public key.
   4. When Alice receives the message, she decrypts it using her private key. No other
      recipient can decrypt the message because only Alice knows her private key.

With this approach, all participants have access to public keys, and private keys are generated
locally by each participant and therefore need never be distributed. As long as a user protects
their private key, incoming communication is secure. At any time, a user can change the
private key and publish the companion public key to replace the old public key.

Figure 2.6b illustrates another mode of operation of public-key cryptography. In this scheme,
a user encrypts data using their own private key. Anyone who knows the corresponding
public key will then be able to decrypt the message.

Note that the scheme of Figure 2.6a is directed toward providing confidentiality. Only the
intended recipient should be able to decrypt the ciphertext because only the intended recipient
is in possession of the required private key. Whether confidentiality is actually provided
depends on a number of factors, including the security of the algorithm, whether the private
key is kept secure, and the security of any protocol of which the encryption function is a part.

The scheme of Figure 2.6b is directed toward providing authentication and/or data integrity.
If a user is able to successfully recover the plaintext from Bob’s ciphertext using Bob’s
public key, this indicates that only Bob could have encrypted the plaintext, thus providing
authentication. Further, no one but Bob would be able to modify the plaintext because only
Bob could encrypt the plaintext with his private key. Once again, the actual provision of
authentication or data integrity depends on a variety of factors. This issue will be addressed
primarily in Chapter 21, but other references are made to it where appropriate in this text.




Applications for Public-Key Cryptosystems

                                       Page 105 of 1641

[Original PDF p. 105 — check-p0105 no Drive](https://drive.google.com/file/d/19cuaCcu_HPJT1LYEaWIdPYdASz9TpoGu/view?usp=drivesdk) `Imagens/computer-security/check-p0105.png`

<!-- PDF_PAGE: 106 -->

# PDF p. 106

Public-key systems are characterized by the use of a cryptographic type of algorithm with
two keys, one held private and one available publicly. Depending on the application, the
sender uses either the sender’s private key or the receiver’s public key, or both, to perform
some type of cryptographic function. In broad terms, we can classify the use of public-key
cryptosystems into three categories: digital signature, symmetric key distribution, and
encryption of secret keys.

These applications will be discussed in Section 2.4. Some algorithms are suitable for all three
applications, whereas others can be used only for one or two of these applications. Table 2.3
indicates the applications supported by the algorithms discussed in this section.



Table 2.3 Applications for Public-Key Cryptosystems




Requirements for Public-Key Cryptography


                                       Page 106 of 1641

### Verified original source excerpt

**Table 2.3. Applications for Public-Key Cryptosystems**

| Algorithm | Digital Signature | Symmetric Key Distribution | Encryption of Secret Keys |
| --- | --- | --- | --- |
| RSA | Yes | Yes | Yes |
| Diffie-Hellman | No | Yes | No |
| DSS | Yes | No | No |
| Elliptic Curve | Yes | Yes | Yes |

### Visual source notes

Table 2.3 compares digital signatures, symmetric key distribution, and secret-key encryption for four public-key families.

[Original PDF p. 106 — asset-p0106-01 no Drive](https://drive.google.com/file/d/1Bd2Gvr3ZTuLbYhVchwe-x4meaQ7vY4Pg/view?usp=drivesdk) `Imagens/computer-security/asset-p0106-01.png` · [Original PDF p. 106 — check-p0106 no Drive](https://drive.google.com/file/d/1BvppmsrGMLNiso9bwl3kSx6vF_67yuBm/view?usp=drivesdk) `Imagens/computer-security/check-p0106.png`

<!-- PDF_PAGE: 107 -->

# PDF p. 107

The cryptosystem illustrated in Figure 2.6 depends on a cryptographic algorithm based on
two related keys. Diffie and Hellman postulated this system without demonstrating that such
algorithms exist. However, they did lay out the conditions that such algorithms must fulfill
[DIFF76]:

   1. It is computationally easy for a party B to generate a pair (public key PU b, private key
      PRb).
   2. It is computationally easy for a sender A, knowing the public key and the message to
      be encrypted, M, to generate the corresponding ciphertext:

                                       C = E (PUb, M)

   3. It is computationally easy for the receiver B to decrypt the resulting ciphertext using
      the private key to recover the original message:

                               M = D (PRb, C) = D [PRb, E (PUb, M)]

   4. It is computationally infeasible for an opponent, knowing the public key, PU b to
      determine the private key, PRb.
   5. It is computationally infeasible for an opponent, knowing the public key, PUb and a
      ciphertext, C, to recover the original message, M.

We can add a sixth requirement that, although useful, is not necessary for all public-key
applications:

   6. Either of the two related keys can be used for encryption, with the other used for
      decryption.

                      M = D [PUb, E (PRb, M)] = D [PRb, E (PUb, M)]




Asymmetric Encryption Algorithms


                                      Page 107 of 1641

### Verified original source excerpt

**Public-key encryption notation**

$$C=E(\mathrm{PU}_b,M).$$

$$M=D(\mathrm{PR}_b,C)=D[\mathrm{PR}_b,E(\mathrm{PU}_b,M)].$$

The sixth, optional property considered in the illustration is written as:

$$M=D[\mathrm{PU}_b,E(\mathrm{PR}_b,M)]=D[\mathrm{PR}_b,E(\mathrm{PU}_b,M)].$$

[Original PDF p. 107 — check-p0107 no Drive](https://drive.google.com/file/d/1AWpZN_MwFkDFIB1VCcdtyaMirRn7gnDY/view?usp=drivesdk) `Imagens/computer-security/check-p0107.png`

<!-- PDF_PAGE: 108 -->

# PDF p. 108

In this subsection, we briefly mention the most widely used asymmetric encryption
algorithms, which are all block ciphers. Chapter 21 will provide technical details.

RSA

One of the first public-key schemes was developed in 1977 by Ron Rivest, Adi Shamir, and
Len Adleman at MIT and was first published in 1978 [RIVE78]. The RSA scheme has since
reigned supreme as the most widely accepted and implemented approach to public-key
encryption. RSA is a block cipher in which the plaintext and ciphertext are integers between
0 and      for some n.

In 1977, the three inventors of RSA dared Scientific American readers to decode a cipher they
printed in Martin Gardner’s “Mathematical Games” column. They offered a $100 reward for
the return of a plaintext sentence, an event they predicted might not occur for some 40
quadrillion years. In April of 1994, a group working over the Internet and using over 1600
computers claimed the prize after only 8 months of work [LEUT94]. This challenge used a
public-key size (length of n) of 129 decimal digits, or around 428 bits. This result does not
invalidate the use of RSA; it simply means that larger key sizes must be used. Currently, a
1024-bit key size (about 300 decimal digits) is considered strong enough for virtually all
applications.

Diffie–Hellman Key Agreement
The first published public-key algorithm appeared in the seminal paper by Diffie and
Hellman that defined public-key cryptography [DIFF76] and is generally referred to as
Diffie–Hellman key exchange, or key agreement. A number of commercial products employ
this key exchange technique.

The purpose of the algorithm is to enable two users to securely reach agreement about a
shared secret that can be used as a secret key for subsequent symmetric encryption of
messages. The algorithm itself is limited to the exchange of the keys.



Digital Signature Standard
The National Institute of Standards and Technology (NIST) published this originally as FIPS
186 (Digital Signature Standard (DSS), May 1994). The DSS makes use of SHA-1 and
presents a new digital signature technique, the Digital Signature Algorithm (DSA). The DSS
was originally proposed in 1991 and was revised in 1993 in response to public feedback
concerning the security of the scheme. There were further revisions in 1998, 2000, 2009, and
most recently in 2013 as FIPS 186-4. The DSS uses an algorithm that is designed to provide
only the digital signature function. Unlike RSA, it cannot be used for encryption or key
exchange.

Elliptic Curve Cryptography
The vast majority of the products and standards that use public-key cryptography for
encryption and digital signatures use RSA. The bit length for secure RSA use has increased
                                      Page 108 of 1641

[Original PDF p. 108 — check-p0108 no Drive](https://drive.google.com/file/d/1frtc97bd8DTMlc8DhQfvzrJD4QmjAZme/view?usp=drivesdk) `Imagens/computer-security/check-p0108.png`

<!-- PDF_PAGE: 109 -->

# PDF p. 109

over recent years, and this has put a heavier processing load on applications using RSA. This
burden has ramifications, especially for electronic commerce sites that conduct large numbers
of secure transactions. Recently, a competing system has begun to challenge RSA: elliptic
curve cryptography (ECC). Already, ECC is showing up in standardization efforts, including
the IEEE (Institute of Electrical and Electronics Engineers) P1363 Standard for Public-Key
Cryptography.

The principal attraction of ECC compared to RSA is that it appears to offer equal security for
a far smaller bit size, thereby reducing processing overhead. On the other hand, although the
theory of ECC has been around for some time, it is only recently that products have begun to
appear and that there has been sustained cryptanalytic interest in probing for weaknesses.
Thus, the confidence level in ECC is not yet as high as that in RSA.




                                      Page 109 of 1641

[Original PDF p. 109 — check-p0109 no Drive](https://drive.google.com/file/d/1H9bSBiod8p_skLUEV8GSz0YgdbHhnv-o/view?usp=drivesdk) `Imagens/computer-security/check-p0109.png`

<!-- PDF_PAGE: 110 -->

# PDF p. 110

2.4 Digital Signatures and Key
Management
As mentioned in Section 2.3, public-key algorithms are used in a variety of applications. In
broad terms, these applications fall into two categories: digital signatures and various
techniques related to key management and distribution.

With respect to key management and distribution, there are at least three distinct aspects to
the use of public-key encryption in this regard:

   •   The secure distribution of public keys
   •   The use of public-key encryption to distribute secret keys
   •   The use of public-key encryption to create temporary keys for message encryption

This section provides a brief overview of digital signatures and the various types of key
management and distribution.




Digital Signature
                                       Page 110 of 1641

[Original PDF p. 110 — check-p0110 no Drive](https://drive.google.com/file/d/1_nA1z9shpW_UGOyDyE6DrOiofBWbenIw/view?usp=drivesdk) `Imagens/computer-security/check-p0110.png`

<!-- PDF_PAGE: 111 -->

# PDF p. 111

Digital Signature Public-key encryption can be used for authentication with a technique known as the digital signature. NIST FIPS 186-4 [ Digital Signature Standard (DSS) , July 2013] defines a digital signature as follows: The result of a cryptographic transformation of data that, when properly implemented, provides a mechanism for verifying origin authentication, data integrity, and signatory non-repudiation.

Thus, a digital signature is a data-dependent bit pattern generated by an agent as a function of a file, message, or other form of data block. Another agent can access the data block and its associated signature and verify that (1) the data block has been signed by the alleged signer and (2) the data block has not been altered since the signing. Further, the signer cannot repudiate the signature.

FIPS 186-4 specifies the use of one of three digital signature algorithms:

- Digital Signature Algorithm (DSA): The original NIST-approved algorithm, which is based on the difficulty of computing discrete logarithms.
- RSA Digital Signature Algorithm: Based on the RSA public-key algorithm.
- Elliptic Curve Digital Signature Algorithm (ECDSA): Based on elliptic-curve cryptography.

Figure 2.7 is a generic model of the process of making and using digital signatures. All of the digital signature schemes in FIPS 186-4 have this structure. Suppose Bob wants to send a message to Alice. Although it is not important that the message be kept secret, he wants Alice to be certain that the message is indeed from him. For this purpose, Bob uses a secure hash function, such as SHA-512, to generate a hash value for the message. That hash value, together with Bob's private key, serves as input to a digital signature generation algorithm that produces a short block that functions as a digital signature. Bob sends the message with the signature attached. When Alice receives the message plus the signature, she (1) calculates a hash value for the message and (2) provides the hash value and Bob's public key as inputs to a digital signature verification algorithm. If the algorithm returns the result that the signature is valid, Alice is assured that the message must have been signed by Bob. No one else has Bob's private key; therefore, no one else could have created a signature that could be verified for this message with Bob's public key. In addition, it is impossible to alter the message without access to Bob's private key, so the message is authenticated both in terms of source and in terms of data integrity.

Figure 2.7 Simplified Depiction of Essential Elements of Digital Signature Process

<!-- PDF_PAGE: 112 -->

# PDF p. 112

The digital signature does not provide confidentiality. That is, the message being sent is safe from alteration but not safe from eavesdropping. This is obvious in the case of a signature based on a portion of the message because the rest of the message is transmitted in the clear. Even in the case of complete encryption, there is no protection of confidentiality because any observer can decrypt the message by using the sender's public key.

## Public-Key Certificates

### Visual source notes

The sender signs a message digest and the recipient verifies the signature against the message.

[Original PDF p. 112 — asset-p0112-01 no Drive](https://drive.google.com/file/d/1nv0He3gf07ClRHgzWaUMLIZ3XfzAzhLr/view?usp=drivesdk) `Imagens/computer-security/asset-p0112-01.png` · [Original PDF p. 112 — check-p0112 no Drive](https://drive.google.com/file/d/1QT4mFxfspVw4ELTcI9Cilx-lmHSd_1Pe/view?usp=drivesdk) `Imagens/computer-security/check-p0112.png`

<!-- PDF_PAGE: 113 -->

# PDF p. 113

On the face of it, the point of public-key encryption is that the public key is public. Thus, if there is some broadly accepted public-key algorithm, such as RSA, any participant can send their public key to any other participant or broadcast the key to the community at large. Although this approach is convenient, it has a major weakness. Anyone can forge such a public announcement. That is, some user could pretend to be Bob and send a public key to another participant or broadcast such a public key. Until such time as Bob discovers the forgery and alerts other participants, the forger is able to read all encrypted messages intended for Bob and can use the forged keys for authentication.

The solution to this problem is the public-key certificate. In essence, a certificate consists of a public key plus a user ID of the key owner, with the whole block signed by a trusted third party. The certificate also includes some information about the third party plus an indication of the period of validity of the certificate. Typically, the third party is a certificate authority (CA) that is trusted by the user community, such as a government agency or a financial institution. A user can present their public key to the authority in a secure manner and obtain a signed certificate. The user can then publish the certificate. Anyone needing this user's public key can obtain the certificate and verify that it is valid by means of the attached trusted signature. Figure 2.8

Figure 2.8 Public-Key Certificate Use



The key steps can be summarized as follows:

1. User software (client) creates a pair of keys: one public and one private.

### Visual source notes

The certification authority signs identity and public-key information and the relying party verifies it.

[Original PDF p. 113 — asset-p0113-01 no Drive](https://drive.google.com/file/d/1dR2EZj6RPum-1ZoL-KBzZL5PFWBfr81t/view?usp=drivesdk) `Imagens/computer-security/asset-p0113-01.png` · [Original PDF p. 113 — check-p0113 no Drive](https://drive.google.com/file/d/140nicxs7h_BezJxP2RiErmrMofTs1gHM/view?usp=drivesdk) `Imagens/computer-security/check-p0113.png`

<!-- PDF_PAGE: 114 -->

# PDF p. 114

2. Client prepares an unsigned certificate that includes the user ID and user’s
               public key.
           3. User provides the unsigned certificate to a CA in some secure manner. This
               might require a face-to-face meeting, require the use of registered e-mail, or
               happen via a Web form with e-mail verification.
           4. CA creates a signature as follows:
                   a. CA uses a hash function to calculate the hash code of the unsigned
                       certificate. A hash function is one that maps a variable-length data
                       block or message into a fixed-length value called a hash code that we
                       described in Section 2.2, such as SHA family that we discuss in
                       Section 21.1.
                   b. CA generates a digital signature using the CA’s private key and a
                       signature generation algorithm.
           5. CA attaches the signature to the unsigned certificate to create a signed
               certificate.
           6. CA returns the signed certificate to client.
           7. Client may provide the signed certificate to any other user.
           8. Any user may verify that the certificate is valid as follows:
                   a. User calculates the hash code of certificate (not including signature).
                   b. User verifies digital signature using CA’s public key and the signature
                       verification algorithm. The algorithm returns a result of either
                       signature valid or invalid.




One scheme has become universally accepted for formatting public-key certificates: the
X.509 standard. X.509 certificates are used in most network security applications, including
IP Security (IPsec), Transport Layer Security (TLS), Secure Shell (SSH), and
Secure/Multipurpose Internet Mail Extension (S/MIME). We will examine most of these
applications in Part Five.




Symmetric Key Exchange Using Public-Key Encryption
With symmetric encryption, a fundamental requirement for two parties to communicate
securely is that they share a secret key. Suppose Bob wants to create a messaging application

                                       Page 114 of 1641

[Original PDF p. 114 — check-p0114 no Drive](https://drive.google.com/file/d/1c3ck-l7VfWD3Aq2KA2jzcoKgRaaTbsWY/view?usp=drivesdk) `Imagens/computer-security/check-p0114.png`

<!-- PDF_PAGE: 115 -->

# PDF p. 115

that will enable him to exchange e-mail securely with anyone who has access to the Internet
or to some other network that he and the other person share. Suppose Bob wants to do this
using symmetric encryption. With symmetric encryption, Bob and his correspondent, say,
Alice, must come up with a way to share a unique secret key that no one else knows. How are
they going to do that? If Alice is in the room next to Bob, Bob could generate a key and write
it down on a piece of paper or store it on a disk or thumb drive and hand it to Alice. But if
Alice is on the other side of the continent or the world, what can Bob do? He could encrypt
this key using symmetric encryption and e-mail it to Alice, but this means that Bob and Alice
must share a secret key to encrypt this new secret key. Furthermore, Bob and everyone else
who uses this new e-mail package faces the same problem with every potential
correspondent: Each pair of correspondents must share a unique secret key.

One approach is the use of Diffie–Hellman key exchange. This approach is indeed widely
used. However, it suffers from the drawback that, in its simplest form, it provides no
authentication of the two communicating partners. There are variations to Diffie–Hellman
that overcome this problem. In addition, there are protocols using other public-key algorithms
that achieve the same objective.




Digital Envelopes
Another application in which public-key encryption is used to protect a symmetric key is the
digital envelope, which can be used to protect a message without needing to first arrange for
sender and receiver to have the same secret key. A digital envelope is the equivalent of a
                                      Page 115 of 1641

[Original PDF p. 115 — check-p0115 no Drive](https://drive.google.com/file/d/1UBraCZV8tFffkDNBsMdS3K8cazA5hYz_/view?usp=drivesdk) `Imagens/computer-security/check-p0115.png`

<!-- PDF_PAGE: 116 -->

# PDF p. 116

sealed envelope containing an unsigned letter. The general approach is shown in Figure 2.9.
Suppose Bob wishes to send a confidential message to Alice, but they do not share a
symmetric secret key. Bob does the following:

   1.   Prepare a message.
   2.   Generate a random symmetric key that will be used this one time only.
   3.   Encrypt the message using symmetric encryption and the one-time key.
   4.   Encrypt the one-time key using public-key encryption with Alice’s public key.
   5.   Attach the encrypted one-time key to the encrypted message and send it to Alice.

Figure 2.9 Digital Envelopes




Only Alice is capable of decrypting the one-time key and therefore of recovering the original
message. If Bob obtained Alice’s public key by means of Alice’s public-key certificate, then
Bob is assured that it is a valid key.

A growing concern with the use of public key cryptography is that future developments in
quantum computers may enable the efficient solution of the hard problems used to provide
the security of public key schemes. Given this concern, NIST, in 2016, started a project to
identify and standardize algorithms that can resist future cyberattacks from quantum
computers. In NISTIR 8413, released in July 2022, they announced the selection of the first

                                      Page 116 of 1641

### Visual source notes

A digital envelope carries a symmetrically encrypted message and an encrypted session key.

The recipient opens the digital envelope with the private key and decrypts the message with the session key.

[Original PDF p. 116 — asset-p0116-01 no Drive](https://drive.google.com/file/d/1Ll_MWcU-ZTORg2bJqZObuk8HTpr-Woc-/view?usp=drivesdk) `Imagens/computer-security/asset-p0116-01.png` · [Original PDF p. 116 — asset-p0116-02 no Drive](https://drive.google.com/file/d/11DWPV0XmpgHLQdnIXFLnvsRDoWv0lr0H/view?usp=drivesdk) `Imagens/computer-security/asset-p0116-02.png` · [Original PDF p. 116 — check-p0116 no Drive](https://drive.google.com/file/d/1Gk8i8NRqEJ9XCsfukLdOjcxX7Une5Gt3/view?usp=drivesdk) `Imagens/computer-security/check-p0116.png`

<!-- PDF_PAGE: 117 -->

# PDF p. 117

four such algorithms: one for key exchange and three for digital signatures. This process
continues, with further algorithms likely to be selected.




                                      Page 117 of 1641

[Original PDF p. 117 — check-p0117 no Drive](https://drive.google.com/file/d/17QZf4YVLyr1CQLRe9EL9fDdlPPzyq2Hj/view?usp=drivesdk) `Imagens/computer-security/check-p0117.png`

<!-- PDF_PAGE: 118 -->

# PDF p. 118

2.5 Random and Pseudorandom Numbers
Random numbers play an important role in the use of encryption for various network security
applications. We provide a brief overview in this section. The topic is examined in detail in
Appendix D.




The Use of Random Numbers
                                      Page 118 of 1641

[Original PDF p. 118 — check-p0118 no Drive](https://drive.google.com/file/d/1fg5qyG9t75B5nBwJ3Y9BaMr-yrnk2lJG/view?usp=drivesdk) `Imagens/computer-security/check-p0118.png`

<!-- PDF_PAGE: 119 -->

# PDF p. 119

A number of network security algorithms based on cryptography make use of random numbers. For example:

- Generation of keys for the RSA public-key encryption algorithm (to be described in Chapter 21) and other public-key algorithms.
- Generation of a stream key for symmetric stream cipher.
- Generation of a symmetric key for use as a temporary session key or in creating a digital envelope.
- In a number of key distribution scenarios, such as Kerberos (to be described in Chapter 23), random numbers are used for handshaking to prevent replay attacks.
- Session key generation, whether done by a key distribution center or by one of the principals.

These applications give rise to two distinct and not necessarily compatible requirements for a sequence of random numbers: randomness and unpredictability.

## Randomness

Traditionally, the concern in the generation of a sequence of allegedly random numbers has been that the sequence of numbers be random in some well-defined statistical sense. The following two criteria are used to validate that a sequence of numbers is random:

- Uniform distribution: The distribution of numbers in the sequence should be uniform; that is, the frequency of occurrence of each of the numbers should be approximately the same.
- Independence: No one value in the sequence can be inferred from the others.

Although there are well-defined tests for determining that a sequence of numbers matches a particular distribution, such as the uniform distribution, there is no such test to 'prove' independence. Rather, a number of tests can be applied to demonstrate if a sequence does not exhibit independence. The general strategy is to apply a number of such tests until the confidence that independence exists is sufficiently strong.

In the context of our discussion, the use of a sequence of numbers that appear statistically random often occurs in the design of algorithms related to cryptography. For example, a fundamental requirement of the RSA public-key encryption scheme is the ability to generate prime numbers. In general, it is difficult to determine if a given large number N is prime. A brute-force approach would be to divide N by every odd integer less √N. If N is on the order of, say, 10 150  a not uncommon occurrence in public-key cryptography, such a brute-force approach is beyond the reach of human analysts and their computers. However, a number of effective algorithms exist that test the primality of a number by using a sequence of randomly chosen integers as input to relatively simple computations. If the sequence is sufficiently long (but far, far less than √10 150 ), the primality of a number can be determined with near certainty. This type of approach, known as randomization, crops up frequently in the design of algorithms. In essence, if a problem is too hard or time-consuming to solve exactly, a simpler, shorter approach based on randomization is used to provide an answer with any desired level of confidence.

<!-- PDF_PAGE: 120 -->

# PDF p. 120

## Unpredictability

In applications such as reciprocal authentication and session key generation, the requirement is not so much that the sequence of numbers be statistically random, but that the successive members of the sequence are unpredictable. With 'true' random sequences, each number is statistically independent of other numbers in the sequence and is therefore unpredictable. However, as discussed shortly, true random numbers are not always used; rather, sequences of numbers that appear to be random are generated by some algorithm. In this latter case, care must be taken that an opponent is not able to predict future elements of the sequence on the basis of earlier elements.

## Random versus Pseudorandom

Cryptographic applications typically make use of algorithmic techniques for random number generation. These algorithms are deterministic and therefore produce sequences of numbers that are not statistically random. However, if the algorithm is good, the resulting sequences

<!-- PDF_PAGE: 121 -->

# PDF p. 121

will pass many reasonable tests of randomness. Such numbers are referred to as
pseudorandom numbers.

You may be somewhat uneasy about the concept of using numbers generated by a
deterministic algorithm as if they were random numbers. Despite what might be called
philosophical objections to such a practice, it generally works. That is, under most
circumstances, pseudorandom numbers will perform as well as if they were random for a
given use. The phrase “as well as” is unfortunately subjective, but the use of pseudorandom
numbers is widely accepted. The same principle applies in statistical applications, in which a
statistician takes a sample of a population and assumes the results will be approximately the
same as if the whole population were measured.

A true random number generator (TRNG) uses a nondeterministic source to produce
randomness. Most operate by measuring unpredictable natural processes, such as pulse
detectors of ionizing radiation events, gas discharge tubes, and leaky capacitors. Intel has
developed a commercially available chip that samples thermal noise by amplifying the
voltage measured across undriven resistors [JUN99]. LavaRnd is an open source project for
creating truly random numbers using inexpensive cameras, open source code, and
inexpensive hardware. The system uses a saturated charge-coupled device (CCD) in a light-
tight can as a chaotic source to produce the seed. Software processes the result into truly
random numbers in a variety of formats. The first commercially available TRNG that
achieves bit production rates comparable with that of PRNGs is the Intel digital random
number generator (DRNG) [TAYL11], which has been offered on new multicore chips since
May 2012.




2.6 Practical Application: Encryption of Stored Data
One of the principal security requirements of a computer system is the protection of stored
data. Security mechanisms to provide such protection include access control, intrusion
detection, and intrusion prevention schemes, all of which are discussed in this book. The
book also describes a number of technical means by which these various security
mechanisms can be made vulnerable. But beyond technical approaches, these approaches can

                                      Page 121 of 1641

[Original PDF p. 121 — check-p0121 no Drive](https://drive.google.com/file/d/1Xug6OnL3R9BNSRZ6uENSFx9zlPyrF4T6/view?usp=drivesdk) `Imagens/computer-security/check-p0121.png`

<!-- PDF_PAGE: 122 -->

# PDF p. 122

become vulnerable because of human factors. We list a few examples here, based on
[ROTH05]:

   •   In December of 2004, Bank of America employees backed up and then sent to the
       bank’s backup data center tapes containing the names, addresses, bank account
       numbers, and Social Security numbers of 1.2 million government workers enrolled in
       a charge-card account. None of the data were encrypted. The tapes never arrived and
       indeed have never been found. Sadly, this method of backing up and shipping data is
       all too common. As another example, in April of 2005, Ameritrade blamed its
       shipping vendor for losing a backup tape containing unencrypted information on
       200,000 clients.
   •   In April of 2005, San Jose Medical group announced that someone had physically
       stolen one of its computers and potentially gained access to 185,000 unencrypted
       patient records.
   •   There have been countless examples of laptops lost at airports, stolen from a parked
       car, or taken while the user is away from their desk. If the data on the laptop’s hard
       drive are unencrypted, all of the data are available to the thief.

Although it is now routine for businesses to provide a variety of protections, including
encryption, for information that is transmitted across networks, via the Internet, or via
wireless devices, once data are stored locally (referred to as data at rest), there is often little
protection beyond domain authentication and operating system access controls. Data at rest
are often routinely backed up to secondary storage such as optical media, tape, or removable
disk and archived for indefinite periods. Further, even when data are erased from a hard disk,
until the relevant disk sectors are reused, the data are recoverable. Thus, it becomes attractive,
and indeed should be mandatory, to encrypt data at rest and combine this with an effective
encryption key management scheme.

There are a variety of ways to provide encryption services. A simple approach available for
use on a laptop is to use a commercially available encryption package such as Pretty Good
Privacy (PGP). PGP enables a user to generate a key from a password and then use that key
to encrypt selected files on the hard disk. The PGP package does not store the password. To
recover a file, the user enters the password and then PGP generates the key and decrypts the
file. As long as the user protects their password and does not use an easily guessable
password, the files are fully protected while at rest. Some more recent approaches are listed
in [COLL06]:

   •   Back-end appliance: This is a hardware device that sits between servers and storage
       systems and encrypts all data going from the server to the storage system and decrypts
       data going in the opposite direction. These devices encrypt data at close to wire speed,
       with very little latency. In contrast, encryption software on servers and storage
       systems slows backups. A system manager configures the appliance to accept requests
       from specified clients, for which unencrypted data are supplied.
   •   Library-based tape encryption: This is provided by means of a co-processor board
       embedded in the tape drive and tape library hardware. The co-processor encrypts data
       using a nonreadable key configured into the board. The tapes can then be sent off site
       to a facility that has the same tape drive hardware. The key can be exported via secure
       e-mail or a small flash drive that is transported securely. If the matching tape drive


                                        Page 122 of 1641

[Original PDF p. 122 — check-p0122 no Drive](https://drive.google.com/file/d/12_OEox8envVVRP0U_TYvSqUfi7hpOPvO/view?usp=drivesdk) `Imagens/computer-security/check-p0122.png`

<!-- PDF_PAGE: 123 -->

# PDF p. 123

hardware co-processor is not available at the other site, the target facility can use the
      key in a software decryption package to recover the data.
  •   Background laptop and PC data encryption: A number of vendors offer software
      products that provide encryption that is transparent to the application and the user.
      Some products encrypt all or designated files and folders. Other products, such as
      Windows BitLocker and macOS FileVault, encrypt an entire disk or disk image
      located on the user’s hard drive or maintained on a network storage device, with all
      data on the virtual disk encrypted. Various key management solutions are offered to
      restrict access to the owner of the data.




2.7 Key Terms, Review Questions, and Problems
Key Terms
  Advanced Encryption Standard (AES)
  asymmetric encryption
  authentication
  brute-force attack

                                      Page 123 of 1641

[Original PDF p. 123 — check-p0123 no Drive](https://drive.google.com/file/d/1s9MEHt8LjW6MWrizjqagsnClb7Ze0i-r/view?usp=drivesdk) `Imagens/computer-security/check-p0123.png`

<!-- PDF_PAGE: 124 -->

# PDF p. 124

Advanced Encryption Standard (AES) asymmetric encryption authentication brute-force attack ciphertext collision resistant confidentiality cryptanalysis data authentication Data Encryption Standard (DES) data integrity decryption algorithm Diffie-Hellman key exchange digital signature Digital Signature Algorithm (DSA) encryption algorithm hash function keystream message authentication message authentication code (MAC) modes of operation one-way one-way hash function plaintext preimage resistant private key pseudorandom number public key public-key certificate public-key encryption random number RSA second preimage resistant secret key Secure Hash Algorithm (SHA) secure hash function strong collision resistant symmetric encryption triple DES weak collision resistant

<!-- PDF_PAGE: 125 -->

# PDF p. 125

## Review Questions

- 2.1 What are the essential ingredients of a symmetric cipher?
- 2.2 How many keys are required for two people to communicate via a symmetric cipher?
- 2.3 What are the two principal requirements for the secure use of symmetric encryption?
- 2.4 List three approaches to message authentication.
- 2.5 What is a message authentication code?
- 2.6 Briefly describe the three schemes illustrated in Figure 2.5.
- 2.7 What properties must a hash function have to be useful for message authentication?
- 2.8 What are the principal ingredients of a public-key cryptosystem?
- 2.9 List and briefly define three uses of a public-key cryptosystem.
- 2.10 What is the difference between a private key and a secret key?
- 2.11 What is a digital signature?
- 2.12 What is a public-key certificate?
- 2.13 How can public-key encryption be used to distribute a secret key?

<!-- PDF_PAGE: 126 -->

# PDF p. 126

Problems
 1. 2.1 Suppose someone suggests the following way to confirm that the two of you are
    both in possession of the same secret key. You create a random bit string the length of
    the key, XOR it with the key, and send the result over the channel. Your partner
    XORs the incoming block with the key (which should be the same as your key) and
    sends it back. You check, and if what you receive is your original random string, you
    have verified that your partner has the same secret key, yet neither of you has ever
    transmitted the key. Is there a flaw in this scheme?
 2. 2.2 This problem uses a real-world example of a symmetric cipher from an old U.S.
    Special Forces manual (public domain). The document, filename Special Forces.pdf,
    is available in the Student Support Files area of the Pearson Companion Website at
    https://pearsonhighered.com/stallings.
        • a. Using the two keys (memory words) cryptographic and network security,
            encrypt the following message:

            Be at the third pillar from the left outside the lyceum theatre tonight at seven.
            If you are distrustful bring two friends.

            Make reasonable assumptions about how to treat redundant letters and excess
            letters in the memory words and how to treat spaces and punctuation. Indicate
            what your assumptions are.

            Note: The message is from the Sherlock Holmes novel The Sign of Four.

        •   b. Decrypt the ciphertext. Show your work.
        •   c. Comment on when it would be appropriate to use this technique and what
            its advantages are.

 3. 2.3 Consider a very simple symmetric block encryption algorithm in which 64-bit
    blocks of plaintext are encrypted using a 128-bit key. Encryption is defined as


                                   C = (P ⊕︀ K0) ⊞ K1
            where C = ciphertext, K = secret key, K0 = leftmost 64 bits of K,
        K1 = rightmost 64 bits of K, ⊕︀ exclusive or, and ⊞ is addition mod 264.
    a.  Show the decryption equation. That is, show the equation for P as a function of C,
        K1, and K2.
    b. Suppose an adversary has access to two sets of plaintexts and their corresponding
        ciphertexts and wishes to determine K. We have the following two equations:
                        C = (P ⊕︀ K0) ⊞ K1; C’ = (P’ ⊕︀ K0) ⊞ K1
            First, derive an equation in one unknown (e.g., K0). Is it possible to proceed
    further to solve for K0?




                                    Page 126 of 1641

### Verified original source excerpt

**Exercise 2.3**

The printed exercise defines the illustrative encryption expression as \(C=(P\oplus K_0)\boxplus K_1\). It uses 64-bit blocks and a 128-bit key split into two 64-bit halves. \(\boxplus\) is addition modulo \(2^{64}\).

[Original PDF p. 126 — check-p0126 no Drive](https://drive.google.com/file/d/1hFBBuCFuCpVo-c4eycIedMfnNgjdIILA/view?usp=drivesdk) `Imagens/computer-security/check-p0126.png`

<!-- PDF_PAGE: 127 -->

# PDF p. 127

4. 2.4 Perhaps the simplest “serious” symmetric block encryption algorithm is the Tiny
   Encryption Algorithm (TEA). TEA operates on 64-bit blocks of plaintext using a 128-
   bit key. The plaintext is divided into two 32-bit blocks (L0, R0), and the key is divided
   into four 32-bit blocks (K0, K1, K2, K3). Encryption involves repeated application of a
   pair of rounds, defined as follows for rounds i and i + 1:

                                            Li = Ri-1

                                            Ri = Li-1 ⊞ F (Ri-1, K0, K1, δi)

                                        Li+1 = Ri

                                    Ri+1 = Li ⊞ F (Ri, K2, K3, δi+1)

   where F is defined as:

                 F (M, Kj, Kk, δi) = ((M << 4) ⊞ Kj) ⊕ ((M>>5) ⊞ Kk) ⊕ (M + δi)

   and where the logical shift of x by y bits is denoted by x << y, the logical right shift
   of x by y bits is denoted by x >> y and δi is a sequence of predetermined constants.

       a. Comment on the significance and benefit of using the sequence of constants.
       b. Illustrate the operation of TEA using a block diagram or flow chart type of
          depiction.
       c. If only one pair of rounds is used, then the ciphertext consists of the 64-bit
          block (L2, R2). For this case, express the decryption algorithm in terms of
          equations.
       d. Repeat part (c) using an illustration similar to that used for part (b).



5. 2.5 In this problem, we will compare the security services that are provided by digital
   signatures (DS) and message authentication codes (MAC). We assume Oscar is able
   to observe all messages sent from Alice to Bob and vice versa. Oscar has no
   knowledge of any keys but the public one in case of DS. State whether and how (i)
   DS and (ii) MAC protect against each attack. The value auth(x) is computed with a
   DS or a MAC algorithm, respectively.

       a. (Message integrity) Alice sends a message x = “Transfer $1000 to Mark” in
          the clear and also sends auth(x) to Bob. Oscar intercepts the message and
          replaces “Mark” with “Oscar.” Will Bob detect this?
       b. (Replay) Alice sends a message x = “Transfer $1000 to Oscar” in the clear and
          also sends auth(x) to Bob. Oscar observes the message and signature and
          sends them 100 times to Bob. Will Bob detect this?




                                   Page 127 of 1641

### Verified original source excerpt

**Two TEA rounds in Exercise 2.4**

$$
\begin{aligned}
L_i &= R_{i-1}, \\
R_i &= L_{i-1}\boxplus F(R_{i-1},K_0,K_1,\delta_i), \\
L_{i+1} &= R_i, \\
R_{i+1} &= L_i\boxplus F(R_i,K_2,K_3,\delta_{i+1}).
\end{aligned}
$$

The function in the original exercise is \(F(M,K_j,K_k,\delta_i)=((M\ll4)\boxplus K_j)\oplus((M\gg5)\boxplus K_k)\oplus(M+\delta_i)\).

[Original PDF p. 127 — check-p0127 no Drive](https://drive.google.com/file/d/1BIO58EBxX4I1Dosq_Yq9PNch_G-XIS_V/view?usp=drivesdk) `Imagens/computer-security/check-p0127.png`

<!-- PDF_PAGE: 128 -->

# PDF p. 128

c. (Sender authentication with cheating third party) Oscar claims that he sent
          some message x with a valid auth(x) to Bob, but Alice claims the same. Can
          Bob clear the question in either case?
       d. (Authentication with Bob cheating) Bob claims that he received a message x
          with a valid signature auth(x) from Alice (e.g., “Transfer $1000 from Alice to
          Bob”), but Alice claims she never sent it. Can Alice clear this question in
          either case?



6. 2.6 Suppose H (m) is a collision-resistant hash function that maps a message of
   arbitrary bit length into an n-bit hash value. Is it true that, for all messages x,

   x’ with x ≠ x’, we have H(x) ≠ H(x’)? Explain your answer.



7. 2.7 This problem introduces a hash function similar in spirit to SHA that operates on
   letters instead of binary data. It is called the toy tetragraph hash (tth)9. Given a
   message consisting of a sequence of letters, tth produces a hash value consisting of
   four letters. First, tth divides the message into blocks of 16 letters, ignoring spaces,
   punctuation, and capitalization. If the message length is not divisible by 16, it is
   padded out with nulls. A four-number running total that starts out with the value (0, 0,
   0, 0) is maintained; this is input to a function, known as a compression function, for
   processing the first block. The compression function consists of two rounds. Round
   1: Get the next block of text and arrange it as a row-wise         block of text and
   convert it to numbers (A = 0, B = 1) For example, for the block
   ABCDEFGHIJKLMNOP, we have



            A     B     C    D              0    1     2     3
            E     F     G    H              4    5     6     7
            I     J     K    L              8    9     10    11
            M     N     O    P              12   13    14    15


   Then, add each column mod 26 and add the result to the running total, mod 26. In this
   example, the running total is (24, 2, 6, 10). Round 2: Using the matrix from round 1,
   rotate the first row left by 1, second row left by 2, third row left by 3, and reverse the
   order of the fourth row. In our example,



            A     B     C    D
            E     F     G    H

                                   Page 128 of 1641

[Original PDF p. 128 — check-p0128 no Drive](https://drive.google.com/file/d/1ZY7mmRIbMaaQGxle9FThjjCRu9IUx7KR/view?usp=drivesdk) `Imagens/computer-security/check-p0128.png`

<!-- PDF_PAGE: 129 -->

# PDF p. 129

I     J    K     L
             M     N    O     P               0     1      2     3
                                              4     5      6     7
                                              8     9      10    11
                                              12    13     14    15


    Now, add each column mod 26 and add the result to the running total. The new
    running total is (5, 7, 9, 11). This running total is now the input into the first round of
    the compression function for the next block of text. After the final block is processed,
    convert the final running total to letters. For example, if the message is
    ABCDEFGHIJKLMNOP, then the hash is FHJL.

            a. Draw figures of the overall tth logic and the compression function logic.
            b. Calculate the hash function for the 48-letter message “I leave twenty
               million dollars to my friendly cousin Bill.”
            c. To demonstrate the weakness of tth, find a 48-letter block that produces
               the same hash as that just derived. Hint: Use lots of As.

8. 2.8 Prior to the discovery of any specific public-key schemes, such as RSA, an
   existence proof was developed whose purpose was to demonstrate that public-key
   encryption is possible in theory. Consider the functions f1(x1) = z1, f2(x2, x2) = z2, f3(x2,
   x3) = z3 where all values are integers with 1≤ x1, y1 , z1 ≤ N. Function f1 can be
   represented by a vector M1 of length N, in which the kth entry is the value of f1(k).
   Similarly, f2 and f3 can be represented by N x N matrices M2 and M3. The intent is to
   represent the encryption/decryption process by table look-ups for tables with very
   large values of N. Such tables would be impractically huge but could, in principle, be
   constructed. The scheme works as follows: Construct M1 with a random permutation
   of all integers between 1 and N; that is, each integer appears exactly once in M1.
   Construct M2 so each row contains a random permutation of the first N integers.
   Finally, fill in M3 to satisfy the following condition:

                   f3 (f2 ( f1 (k), p), k) p for all k, p with 1 ≤ k, p ≤ N

    In words,

        1. M1 takes an input k and produces an output x.
        2. M2 takes inputs x and p, giving output z.
        3. M3 takes inputs z and k and produces p.




    The three tables, once constructed, are made public.


                                     Page 129 of 1641

[Original PDF p. 129 — check-p0129 no Drive](https://drive.google.com/file/d/1oCENdSNH7U_ms4AijMDVbWFZ5YITCeK5/view?usp=drivesdk) `Imagens/computer-security/check-p0129.png`

<!-- PDF_PAGE: 130 -->

# PDF p. 130

- a. It should be clear that it is possible to construct M3 to satisfy the preceding condition. As an example, fill in M3 for the following simple case:



| M1 =   |   5 | M2=   |   5 |   2 |   3 |   4 |   1 | M3=   |   5 |
|--------|-----|-------|-----|-----|-----|-----|-----|-------|-----|
| M1 =   |   4 | M2=   |   4 |   2 |   5 |   1 |   3 | M3=   |   1 |
| M1 =   |   2 | M2=   |   1 |   3 |   2 |   4 |   5 | M3=   |   3 |
| M1 =   |   3 | M2=   |   3 |   1 |   4 |   2 |   5 | M3=   |   4 |
| M1 =   |   1 | M2=   |   2 |   5 |   3 |   4 |   1 | M3=   |   2 |





Convention: The i th element of M1 corresponds to The i th row of M2 corresponds to the j th column of M2 corresponds to The i th row of M3 corresponds to the j th column of M3 corresponds to We can look at this in another way. The ith row of M1 corresponds to the ith column of M3 . The value of the entry in the i th row selects a row of M2 . The entries in the selected M3 column are derived from the entries in the selected M2 row. The first entry in the M2 row dictates where the value 1 goes in the M3 column. The second entry in the M2 row dictates where the value 2 goes in the M3 column, and so on.

- b. Describe the use of this set of tables to perform encryption and decryption between two users.
- c. Argue that this is a secure scheme.
9. 2.9 Construct a figure similar to Figure 2.9 that includes a digital signature to authenticate the message in the digital envelope.

## Chapter 3

### Visual source notes

The textbook exercise presents M1, M2, and M3 as small matrices.

[Original PDF p. 130 — asset-p0130-01 no Drive](https://drive.google.com/file/d/1lGf6e61iRZ_mzYASJvagmdSmPXPdfdFu/view?usp=drivesdk) `Imagens/computer-security/asset-p0130-01.png` · [Original PDF p. 130 — check-p0130 no Drive](https://drive.google.com/file/d/1DhEDvUA46KJT12_BJgcoNl_O38pe-99S/view?usp=drivesdk) `Imagens/computer-security/check-p0130.png`
