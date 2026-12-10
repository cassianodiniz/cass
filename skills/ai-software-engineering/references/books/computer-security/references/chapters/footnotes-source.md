# Footnotes

<!-- PDF_PAGE: 1634 -->

# PDF p. 1634

Footnotes
1
  RFC 4949 (Internet Security Glossary, August 2007) defines information as “facts
and ideas, which can be represented (encoded) as various forms of data”
and data as “information in a specific physical representation, usually a
sequence of symbols that have meaning; especially a representation of
information that can be processed or produced by a computer.” Security
literature typically does not make much of a distinction; nor does this book.
2
  These examples are taken from a security policy document published by the
Information Technology Security and Privacy Office at Purdue University. 3 See
Appendix C for more information on NIST and similar organizations, and the
“List of NIST and ISO Documents” for related publications that we discuss. FIPS
46 was revised several times, and finally withdrawn in 2005, replaced by Triple
DES and AES.4 For simplicity, for the remainder of this section, we refer
to message authentication. By this, we mean both authentication of transmitted
messages and of stored data (data authentication).5 Because messages may be
any size and the MAC is a small fixed size, there must theoretically be many
messages that result in the same MAC. However, it should be infeasible in
practice to find pairs of such messages with the same MAC. This is known as
collision resistance.6 ∥∥ denotes concatenation.7 For f(x) = y, x is said to be a
preimage of y. Unless f is one-to-one, there may be multiple preimage values
for a given y.8 The key used in symmetric encryption is typically referred to as
a secret key. The two keys used for public-key encryption are referred to as
the public key and the private key. Invariably, the private key is kept secret,
but it is referred to as a private key rather than a secret key to avoid confusion
with symmetric encryption. 9 I thank William K. Mason and The American
Cryptogram Association for providing this example. 10 Typically, the password is
stored in hashed form on the server and this hash code may not be secret, as
explained subsequently in this
chapter. 11 www.openwall.com/john/pro/12 www.openwall.com/passwdqc// 13 Th
e Bloom filter involves the use of probabilistic techniques. There is a small
probability that some passwords not in the dictionary will be rejected. It is
often the case in designing algorithms that the use of probabilistic techniques
results in a less time-consuming or less complex solution, or both. 14 Note that
the permissions that apply to a directory are distinct from those that apply to
any file or directory it contains. The fact that a user has the right to write to the
directory does not give the user the right to write to a file in that directory. That
is governed by the permissions of the specific file. The user would, however,
have the right to rename the file. 15 Most UNIX systems impose a limit on the
maximum number of groups to which any user may belong, as well as to the
total number of groups possible on the system. 16 The “*” does not stand for


                                  Page 1634 of 1641

[Original PDF p. 1634 — check-p1634 no Drive](https://drive.google.com/file/d/1PkXiOlXGFVI7DLiv5c1nmEuaKDejJ53-/view?usp=drivesdk) `Imagens/computer-security/check-p1634.png`

<!-- PDF_PAGE: 1635 -->

# PDF p. 1635

anything. No one could think of an appropriate name for the property during
the writing of the first report on the model. The asterisk was a dummy
character entered in the draft so a text editor could rapidly find and replace all
instances of its use once the property was named. No name was ever devised,
and so the report was published with the “*” intact. 17 The following syntax
definition conventions are used. Elements separated by a vertical line are
alternatives. A list of alternatives is grouped in curly brackets. Square brackets
enclose optional elements. That is, the elements inside the square brackets
may or may not be present. 18 Use of this term is ONLY in association with the
official terminology used in industry specifications and standards, and in no
way diminishes Pearson’s commitment to promoting diversity, equity, and
inclusion, and challenging, countering and/or combating bias and stereotyping
in the global population of the learners we serve. 19 In Greek mythology, the
Trojan horse was used by the Greeks during their siege of Troy. Epeios
constructed a giant hollow wooden horse in which 30 of the most valiant Greek
heroes concealed themselves. The rest of the Greeks burned their
encampment and pretended to sail away but actually hid nearby. The Trojans,
convinced the horse was a gift and the siege over, dragged the horse into the
city. That night, the Greeks emerged from the horse and opened the city gates
to the Greek army. A bloodbath ensued, resulting in the destruction of Troy
and the death or enslavement of all its citizens. 20 On UNIX systems, the
administrator, or superuser, account is called root; hence the term root
access.21 The kernel is the portion of the OS that includes the most heavily used
and most critical portions of software. Kernel mode is a privileged mode of
execution reserved for the kernel. Typically, kernel mode allows access to
regions of main memory that are unavailable to processes executing in a less-
privileged mode; it also enables execution of certain machine instructions that
are restricted to the kernel mode. 22 The System Management Mode (SMM) is a
relatively obscure mode on Intel processors used for low-level hardware
control, with its own private memory space and execution environment, that is
generally invisible to code running outside (e.g., in the operating system). 23 The
Unified Extensible Firmware Interface (UEFI) replaces the older BIOS firmware,
and is used to boot operating systems or run diagnostics on most modern
computer systems. 24 The diagnostic “ping” command is a common network
utility used to test connectivity to the specified destination. It sends TCP/IP
ICMP echo request packets to the destination and measures the time taken for
the echo response packet to return, if at all. Usually these packets are sent at a
controlled rate; however, the flood option specifies that they should be sent as
fast as possible. This is usually specified as “ping –f”.25 ICMP packets created in
response to other ICMP packets are typically the first to be discarded.26 This is
known as “egress filtering.”27 Internet Relay Chat (IRC) was one of the earlier
instant messaging systems developed and has a number of open source server

                                 Page 1635 of 1641

[Original PDF p. 1635 — check-p1635 no Drive](https://drive.google.com/file/d/1AQmAgizsh7bkoGQYm3CU98-aHfYIbKCr/view?usp=drivesdk) `Imagens/computer-security/check-p1635.png`

<!-- PDF_PAGE: 1636 -->

# PDF p. 1636

implementations. It is a popular choice for attackers to use and modify as a
handler program able to control large numbers of agents. Using the standard
chat mechanisms, the attacker can send a message that is relayed to all agents
connected to that channel on the server. Alternatively, the message may be
directed to just one or a defined group of agents. 28 See [STAL14] for a more
detailed description of SIP operation. 29 Chargen is the character generator
diagnostic service that returns a stream of characters to the client that
connects to it. Connection-less Lightweight Directory Access Protocol (CLDAP) is
an alternative shared Internet directory access protocol from Microsoft.
Domain Name Service (DNS) is used to translate between names and IP
addresses. The Simple Network Management Protocol (SNMP) is used to
manage network devices by sending queries to which they can respond with
large volumes of detailed management information. The Internet Security
Association and Key Management Protocol (ISAKMP) provides the framework
for managing keys in the IP Security Architecture (IPsec), as we will discuss in
Chapter 22. 30 See Appendix H for an overview of DNS. 31 Note that while the
title uses the term Ingress Filtering, the RFC actually describes Egress Filtering,
with the behavior we discuss. True ingress filtering rejects outside packets
using source addresses that belong to the local network. This provides
protection against only a small number of
attacks. 32 https://attack.mitre.org/matrices/enterprise/ 33 https://www.nist.gov/i
tl/executive-order-14028-improving-nations-cybersecurity/software-security-
supply-chains34 Audit records play a more general role in computer security
than just intrusion detection. See Chapter 18 for a full discussion. 35 Firewalls
will be discussed in detail in Chapter 9. In essence, a firewall is designed to
protect one or a connected set of networks on the inside of the firewall from
Internet and other traffic from outside the firewall. The firewall does this by
restricting traffic and rejecting potentially threatening packets. 36 Typically,
banner grabbing consists of initiating a connection to a network server and
recording the data that are returned at the beginning of the session. This
information can specify the name of the application, the version number, and
even the operating system that is running the server [DAMR03].37 A worm is a
program that can replicate itself and send copies from computer to computer
across network connections. Upon arrival, the worm may be activated to
replicate and propagate again. In addition to propagation, the worm usually
performs some unwanted
function. 38 https://www.honeynet.org/ 39 https://www.snort.org/ 40 Details of
IPSec will be provided in Chapter 22. For this discussion, all that we need to
know is that IPSec adds one or more additional headers to the IP packet to
support encryption and authentication functions. 41 In this example, the flag
variable is saved as an integer rather than a Boolean. This is done both
because it is the classic C style and to avoid issues of word alignment in its

                                 Page 1636 of 1641

[Original PDF p. 1636 — check-p1636 no Drive](https://drive.google.com/file/d/1_BBMbxMwSNgRxk1kijAXaQvXsK0os6DB/view?usp=drivesdk) `Imagens/computer-security/check-p1636.png`

<!-- PDF_PAGE: 1637 -->

# PDF p. 1637

storage. The buffers are deliberately small to accentuate the buffer overflow
issue being illustrated. 42 Address and data values are specified in hexadecimal
in this and related figures. Data values are also shown in ASCII where
appropriate. 43 In C, the logical values FALSE and TRUE are simply integers with
the values 0 and 1 (or indeed any nonzero value), respectively. Symbolic
defines are often used to map these symbolic names to their underlying value,
as was done in this program. 44 This and all subsequent examples in this
chapter were created using an older Knoppix Linux system running on a
Pentium processor using the GNU GCC compiler and GDB debugger. 45 The
newline (NL) or linefeed (LF) character is the standard end-of-line terminator
for UNIX systems, and hence for C, and is the character with the ASCII value
0x0a.46 Strings in C are stored in an array of characters and are terminated
with the NULL character, which has the ASCII value 0x00. Any remaining
locations in the array are undefined and typically contain whatever value was
previously saved in that area of memory. This can be clearly seen in the value
of the variable str2 in the “Before” column of Figure 10.2. 47 Early programming
languages such as Fortran did not do this, and as a consequence Fortran
functions could not be called recursively.48 Perl—the Practical Extraction and
Report Language—is a very widely used interpreted scripting language. It is
usually installed by default on UNIX, Linux, and derivative systems and is
available for most other operating systems. 49 There are other unsafe routines
that may be commonly used, including a number that are OS specific.
Microsoft maintains a list of unsafe Windows library calls; the list should be
consulted while programming for Windows systems [HOWA07]. 50 There are
two conventions for writing x86 assembly language: Intel and AT&T. Among
other differences, they use opposing orders for the operands. All of the
examples in this chapter use the AT&T convention because that is what the
GNU GCC compiler tools used to create these examples accept and
generate. 51 These machine registers are all now 32 bits long. However, some
can also be used as a 16-bit register (being the lower half of the register) or 8-
bit registers (relative to the 16-bit version) if needed.52 Named after the miner’s
canary used to detect poisonous air in a mine and thus warn the miners in time
for them to escape. 53 Note that while this is not the case with the GCC compiler
used for the examples in this chapter, it is a common arrangement with many
other compilers. 54 Realistically, such a structure would have more fields,
including flags and pointers to other such structures so they can be linked
together. However, the basic attack we discuss here, with minor modifications,
would still work. 55 This figure expands and elaborates on Figure 1-1 in
[WHEE03]. 56 Shell metacharacters are used to separate or combine multiple
commands. In this example, the ‘;’ separates distinct commands run in
sequence. 57 The use of die to terminate a Perl CGI is not recommended. It is
used here for brevity in the example. A well-designed script should display a

                                 Page 1637 of 1641

[Original PDF p. 1637 — check-p1637 no Drive](https://drive.google.com/file/d/15pIsth4W2MGDNVGcIiJ6vOt5TXT2q7kw/view?usp=drivesdk) `Imagens/computer-security/check-p1637.png`

<!-- PDF_PAGE: 1638 -->

# PDF p. 1638

rather more informative error message about the problem and suggest that
the user go back and correct the supplied input. 58 The abbreviation XSS is used
for cross-site scripting to distinguish it from the common abbreviation of CSS,
meaning cascading style sheets used in web pages. 59 HTML character entities
allow any character from the character set used to be encoded. For example,
&#60; represents the “<<” character.60 Provided that the compiler or
interpreter does not contain any bugs in the translation of the high-level
language statements to the machine instructions actually
executed. 61 Privileged network services use port numbers less than 1024. On
UNIX and related systems, only the root user is granted the privilege to bind to
these ports. 62 The macOS X F_FULLFSYNC fcntl system call commands the drive
to flush all buffered data to permanent storage. 63 Tripwire is used to scan all
directories and files on a system, detecting any important files that have
unauthorized changes. Tripwire can be used to detect attempts to subvert the
system by an attacker. It can also detect incorrect program behavior that is
causing unexpected changes to files. 64 Common terminal programs typically
emulate such a device when interacting with a command-line shell on a local or
remote system. 65 So designated because such sequences almost always
started with the escape (ESC) character from the ASCII character
set.66 https://www.commoncriteriaportal.org/ 67 Semantic confidentiality means
that, if the same plaintext is encrypted twice, the two resulting ciphertexts are
different.68 Adapted from table 1 in ISO 27005 and part of figure 1 in ISO
31000. 69 Adapted from the details provided in various sections of ISO
13335.70 https://www.sans.org/information-security-policy/ 71 Available in the
Student Support Files area of the Pearson Companion Website at
https://pearsonhighered.com/stallings 72 Adapted from the Executive Summary
of NIST SP 800-82 (Guide to Industrial Control Systems (ICS) Security, May
2015). 73 This table, along with tables 16.3 and 16.4, is adapted from those given
in ISO 27005, ISO 31000, [SASN13], and [SA04] but with descriptions expanded
and generalized to apply to a wider range of organizations. 74 The tables used in
this chapter are chosen to illustrate a more detailed level of analysis than used
in some other standards, such as the three levels in FIPS199 noted in Chapter
1.75 This example has been adapted and expanded from a 2003 study by Peter
Hoek. For our purposes, the name of the original company and any identifying
details have been changed.76 This document, as well as the full
CompanySecurity Policy document, is available in the Student Support Files
area of the Pearson Companion Website at
https://pearsonhighered.com/stallings. 77 https://csrc.nist.gov/projects/awarene
ss-training-education78 See https://www.sans.org/information-security-policy/
and select “Acceptable Use Policy.” 79 NIST SP 800-12 (An Introduction to
Computer Security: The NIST Handbook, October 1995) points out that some
security experts make a distinction between an audit trail and an audit log as

                                Page 1638 of 1641

[Original PDF p. 1638 — check-p1638 no Drive](https://drive.google.com/file/d/1NouRPVgW-jvRvJF5ACU-ocquF7ylr5CG/view?usp=drivesdk) `Imagens/computer-security/check-p1638.png`

<!-- PDF_PAGE: 1639 -->

# PDF p. 1639

follows: A log is a record of events made by a particular software package, and
an audit trail is an entire history of an event, possibly using several logs.
However, common usage within the security community does not make use of
this definition. We do not make a distinction in this book. 80 Telecommunication
Standardization Sector of the International Telecommunications Union. See
Appendix C for a discussion of this and other standards-making
organizations. 81 International Organization for Standardization. See Appendix C
for a discussion of this and other standards-making organizations, and the List
of NIST and ISO Documents.82 See the book website for the link to this
software. 83 This definition is from the New York Law School Course on
Cybercrime, Cyberterrorism, and Digital Law Enforcement (information-
retrieval.info/cybercrime/index.html). 84 The 2001 Convention on Cybercrime is
the first international treaty seeking to address Internet crimes by harmonizing
national laws, improving investigative techniques, and increasing cooperation
among nations. It was developed by the Council of Europe and has been
ratified by 43 nations, including the United States. The Convention includes a
list of crimes that each signatory state must transpose into its own law. 85 Note
that the sum of the figures in the last three columns for a given row may
exceed 100% because a respondent may report multiple incidents in multiple
source categories (e.g., a respondent experiences both insider and outsider
denial-of-service attacks). 86 Copyright is automatically assigned to newly
created works in countries that subscribe to the Berne convention, which
encompasses the vast majority of nations. Some countries, such as the United
States, provide additional legal protection if the work is registered. 87 Figure
19.6 is an abridged version of the ACM Code. 88 Public-key encryption was first
described in the open literature in 1976; the US National Security Agency (NSA)
and the (then) UK CESG claim to have discovered it some years earlier. 89 The
terminology is a bit confusing. Until recently, the terms DES and DEA could be
used interchangeably. However, the most recent edition of the DES document
includes a specification of the DEA described here plus the triple DEA (3DES)
described subsequently. Both DEA and 3DES are part of the Data Encryption
Standard. Further, until the recent adoption of the official term 3DES, the triple
DEA algorithm was typically referred to as triple DES and written as 3DES. For
the sake of convenience, we will use 3DES. 90 The term S-box, or substitution
box, is commonly used in the description of symmetric ciphers to refer to a
table used for a table-lookup type of substitution mechanism. 91 In FIPS 197, a
hexadecimal number is indicated by enclosing it in curly brackets. We use that
convention. 92 This section uses some elementary concepts from number
theory. For a review, see Appendix B. 93 Many texts refer to the discrete
logarithm as the index. There is no generally agreed notation for this concept,
much less an agreed name.94 In this context, we are discussing access control
as a security function. This is a different function than medium access control

                                Page 1639 of 1641

[Original PDF p. 1639 — check-p1639 no Drive](https://drive.google.com/file/d/1WItpoRBa5gPfL1I0YMyK4HBWe099ZtPz/view?usp=drivesdk) `Imagens/computer-security/check-p1639.png`

<!-- PDF_PAGE: 1640 -->

# PDF p. 1640

as described in Section 24.2. Unfortunately, the literature and the standards
use the term access control in both contexts. 95 This term, and some other
related terms in this section, may differ from the terms found in the official
IEEE 802.11 specifications. The terms used in the official specifications DO NOT
align with Pearson's commitment to promoting diversity, equity, and inclusion,
and challenging, countering and/or combating bias and stereotyping in the
global population of the learners we serve.96 While MAC is commonly used in
cryptography to refer to a message authentication code, the term MIC is used
instead in connection with 802.11i because MAC has another standard
meaning, medium access control, in networking. 97 Student Companion website
can be accessed from https://pearsonhighered.com/stallings. 98 ISO is not an
acronym (in which case it would be IOS), but a word, derived from the
Greek isos, meaning “equal.” 99 A polynomial-time algorithm of order k is one
whose running time is bounded by a polynomial of order k.100 As of late 2022.
There may also be IPv6 addresses associated with these names. You should be
able to demonstrate the name/address function by connecting your Web
browser to your local ISP’s Web server. The ISP should provide a ping or
nslookup tool that allows you to enter a domain name and retrieve an IP
address. Such a tool is typically available on user operating systems as well
using commands such as host or nslookup. 101 Joan Daemen is one of the two
designers of Rijndael, the winner of the AES competition a decade
earlier. 102 The KECCAK documentation refers to f as a permutation. As we shall
see, it involves both permutations and substitutions. We refer to f as
the iteration function because it is the function that is executed once for each
iteration, that is, once for each block of the message that is processed. 103 Note
that the first index (x) designates a column, and the second index (y) designates
a row. This is in conflict with the convention used in most mathematics
sources, where the first index designates a row and the second index
designates a column. (e.g., Knuth, D., The Art of Computer Programming, Volume
1, Fundamental Algorithms; and Korn, G., and Korn, T., Mathematical Handbook
for Scientists and Engineers.)104 If f and g are two functions, then the
function F with the equation y = F (x) = g [f (x)] is called
the composition of f and g and is denoted as F=g∘f�=�∘�.




                                Page 1640 of 1641

[Original PDF p. 1640 — check-p1640 no Drive](https://drive.google.com/file/d/1Dt3LCqwJSnJ5KI6y9jE0b6-y4Gva4c_V/view?usp=drivesdk) `Imagens/computer-security/check-p1640.png`

<!-- PDF_PAGE: 1641 -->

# PDF p. 1641

Page 1641 of 1641

[Original PDF p. 1641 — check-p1641 no Drive](https://drive.google.com/file/d/1nhcGkP_jVhzmAYQSiVX17-n5rRGESl1U/view?usp=drivesdk) `Imagens/computer-security/check-p1641.png`
