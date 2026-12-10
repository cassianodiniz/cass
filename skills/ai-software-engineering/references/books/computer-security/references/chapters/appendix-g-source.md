# Radix-64 Conversion

<!-- PDF_PAGE: 1394 -->

# PDF p. 1394

## Appendix G: Radix-64 Conversion

S/MIME make uses of an encoding technique referred to as radix-64 conversion. This technique maps arbitrary binary input into printable character output. The form of encoding has the following relevant characteristics:

1. The range of the function is a character set that is universally representable at all sites, not a specific binary encoding of that character set. Thus, the characters themselves can be encoded into whatever form is needed by a specific system. For example, the character 'E' is represented in an ASCII-based system as hexadecimal 45, and in an EBCDIC-based system as hexadecimal C5.
2. The character set consists of 65 printable characters, one of which is used for padding. With 26=6426=64 available characters, each character can be used to represent 6 bits of input.
3. No control characters are included in the set. Thus, a message encoded in radix 64 can traverse mail-handling systems that scan the data stream for control characters.
4. The hyphen character ('-') is not used. This character has significance in the RFC 822 format and should therefore be avoided.

Table G.1 shows the mapping of 6-bit input values to characters. The character set consists of the alphanumeric characters plus '+' and '/'. The '=' character is used as the padding character.

Table G.1 Radix-64 Encoding

|   6-Bit Value | Character Encoding   |   6-Bit Value | Character Encoding   |   6-Bit Value | Character Encoding   |   6-Bit Value | Character Encoding   |
|---------------|----------------------|---------------|----------------------|---------------|----------------------|---------------|----------------------|
|             0 | A                    |            16 | Q                    |            32 | g                    |            48 | w                    |

[Original PDF p. 1394 — check-p1394 no Drive](https://drive.google.com/file/d/1a1DyWt0og99oMu4ZltlkBeWRneRduENf/view?usp=drivesdk) `Imagens/computer-security/check-p1394.png`

<!-- PDF_PAGE: 1395 -->

# PDF p. 1395

Figure G.1 illustrates the simple mapping scheme. Binary input is processed in blocks of 3 octets, or 24 bits. Each set of 6 bits in the 24-bit block is mapped into a character. In the figure, the characters are shown encoded as 8-bit quantities. In this typical case, each 24-bit input is expanded to 32 bits of output.

|   1 | B   |   17 | R   |   33 | h   | 49    | x   |
|-----|-----|------|-----|------|-----|-------|-----|
|   2 | C   |   18 | S   |   34 | i   | 50    | y   |
|   3 | D   |   19 | T   |   35 | j   | 51    | z   |
|   4 | E   |   20 | U   |   36 | k   | 52    | 0   |
|   5 | F   |   21 | V   |   37 | l   | 53    | 1   |
|   6 | G   |   22 | W   |   38 | m   | 54    | 2   |
|   7 | H   |   23 | X   |   39 | n   | 55    | 3   |
|   8 | I   |   24 | Y   |   40 | o   | 56    | 4   |
|   9 | J   |   25 | Z   |   41 | p   | 57    | 5   |
|  10 | K   |   26 | a   |   42 | q   | 58    | 6   |
|  11 | L   |   27 | b   |   43 | r   | 59    | 7   |
|  12 | M   |   28 | c   |   44 | s   | 60    | 8   |
|  13 | N   |   29 | d   |   45 | t   | 61    | 9   |
|  14 | O   |   30 | e   |   46 | u   | 62    | +   |
|  15 | P   |   31 | f   |   47 | v   | 63    | /   |
|     |     |      |     |      |     | (pad) | =   |

<!-- PDF_PAGE: 1396 -->

# PDF p. 1396

Figure G.1 Printable Encoding of Binary Data into Radix-64 Format



For example, consider the 24-bit raw text sequence 00100011 01011100 10010001, which can be expressed in hexadecimal as 235C91. We arrange this input in blocks of 6 bits:

## 001000 110101 110010 010001

The extracted 6-bit decimal values are 8, 53, 50, and 17. Looking these up in Table G.1 yields the radix-64 encoding as the following characters: I1yR. If these characters are stored in 8-bit ASCII format with parity bit set to zero, we have in hexadecimal 49317952, or in binary:

01001001 00110001 01111001 01010010

### Visual source notes

Radix-64 encodes three input bytes as four output characters in the illustrated process.

[Original PDF p. 1396 — asset-p1396-01 no Drive](https://drive.google.com/file/d/1eVlC7J8INlfDrQBwz4cjx_n4vLxEJc_o/view?usp=drivesdk) `Imagens/computer-security/asset-p1396-01.png` · [Original PDF p. 1396 — check-p1396 no Drive](https://drive.google.com/file/d/1zxm7BjFip1Qt-bncVrQhj4QmedOMrPPL/view?usp=drivesdk) `Imagens/computer-security/check-p1396.png`
