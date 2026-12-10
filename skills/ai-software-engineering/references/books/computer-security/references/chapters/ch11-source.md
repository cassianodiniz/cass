# Software Security

<!-- PDF_PAGE: 598 -->

# PDF p. 598

## Chapter 11 Software Security

| 11.1 Software Security Issues                                 |
|---------------------------------------------------------------|
| Introducing Software Security and Defensive Programming       |
| 11.2 Handling Program Input                                   |
| Input Size and Buffer Overflow                                |
| Interpretation of Program Input                               |
| Validating Input Syntax                                       |
| Input Fuzzing                                                 |
| 11.3 Writing Safe Program Code                                |
| Correct Algorithm Implementation                              |
| Ensuring that Machine Language Corresponds to Algorithm       |
| Correct Interpretation of Data Values                         |
| Correct Use of Memory                                         |
| Preventing Race Conditions with Shared Memory                 |
| 11.4 Interacting with the Operating System and Other Programs |
| Environment Variables                                         |
| Using Appropriate, Least Privileges                           |
| Systems Calls and Standard Library Functions                  |
| Preventing Race Conditions with Shared System Resources       |
| Safe Temporary File Use                                       |
| Interacting with Other Programs                               |
| 11.5 Handling Program Output                                  |
| 11.6 Key Terms, Review Questions, and Problems                |

## Learning Objectives

After studying this chapter, you should be able to:

- Describe how many computer security vulnerabilities are a result of poor programming practices.
- Describe an abstract view of a program and detail where potential points of vulnerability exist in this view.

<!-- PDF_PAGE: 599 -->

# PDF p. 599

- Describe how a defensive programming approach will always validate any assumptions made and how it is designed to fail gracefully and safely whenever errors occur.
- Detail the many problems that occur as a result of incorrectly handling program input or failing to check its size or interpretation.
- Describe problems that occur in implementing some algorithm.
- Describe problems that occur as a result of interaction between programs and O/S components.
- Describe problems that occur when generating program output.

In Chapter 10, we described the problem of buffer overflows, which continue to be one of the most common and widely exploited software vulnerabilities. Although we discuss a number of countermeasures, the best defense against this threat is not to allow it to occur at all. That is, programs need to be written securely to prevent such vulnerabilities occurring.

More generally, buffer overflows are just one of a range of deficiencies found in poorly written programs. There are many vulnerabilities related to program deficiencies that result in the subversion of security mechanisms and allow unauthorized access and use of computer data and resources.

This chapter explores the general topic of software security . We introduce a simple model of a computer program that helps identify where security concerns may occur. We then explore the key issue of how to correctly handle program input to prevent many types of vulnerabilities and, more generally, how to write safe program code and manage the interactions with other programs and the operating system.

## 11.1 Software Security Issues

<!-- PDF_PAGE: 600 -->

# PDF p. 600

Introducing Software Security and Defensive
Programming
Many computer security vulnerabilities result from poor programming
practices, which the Veracode State of Software Security Report [VERA16]
notes are far more prevalent than most people think. The CWE Top 25 Most
Dangerous Software Errors list [CWE22], summarized in Table 11.1, details the
consensus view on the poor programming practices that are the cause of the
majority of cyber attacks. These errors are grouped into three categories:
insecure interaction between components, risky resource management, and
porous defenses. Similarly, the Open Web Application Security Project Top Ten
[OWAS21] list of critical Web application security flaws includes injection
flaws, which occur as a consequence of insufficient checking and validation of
data and error codes in programs. We will discuss such flaws in this chapter.
Awareness of these issues is a critical initial step in writing more secure
program code. Both of these sources emphasize the need for software
developers to address these known areas of concern and provide guidance on
how this is done. The NIST report NISTIR 8151 (Dramatically Reducing
Software Vulnerabilities, October 2016) presents a range of approaches with the
aim of dramatically reducing the number of software vulnerabilities. It
recommends the following:
• Stopping vulnerabilities before they occur by using improved methods for
      specifying, designing, and building software.
• Finding vulnerabilities before they can be exploited by using better testing
      techniques and more efficient use of multiple testing methods.
• Reducing the impact of vulnerabilities by building more resilient
      architectures.


Table 11.1

CWE TOP 25 Most Dangerous Software Errors (2022)




                                 Page 600 of 1641

[Original PDF p. 600 — check-p0600 no Drive](https://drive.google.com/file/d/1p3mlnuHIwIGXKEQs7kc29h-Hs2DPqge2/view?usp=drivesdk) `Imagens/computer-security/check-p0600.png`

<!-- PDF_PAGE: 601 -->

# PDF p. 601

## Software Error Category: Insecure Interaction between Components

2. Improper Neutralization of Input During Web Page Generation ('Cross -site Scripting')
3. Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
4. Improper Input Validation
6. Improper Neutralization of Special Elements used in an OS Command ('OS Command Injec tion')
9. Cross-Site Request Forgery (CSRF)
10. Unrestricted Upload of File with Dangerous Type
12. Deserialization of Untrusted Data
17. Improper Neutralization of Special Elements used in a Command ('Command Injection')
21. Server-Side Request Forgery (SSRF)
24. Improper Restriction of XML External Entity Reference
25. Improper Control of Generation of Code ('Code Injection')

## Software Error Category: Risky Resource Management

1. Out-of-bounds Write
5. Out-of-bounds Read
7. Use After Free
8. Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
11. NULL Pointer Dereference
13. Integer Overflow or Wraparound

<!-- PDF_PAGE: 602 -->

# PDF p. 602

19. Improper Restriction of Operations within the Bounds of a Memory Buffer
22. Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')
23. Uncontrolled Resource Consumption

## Software Error Category: Porous Defenses

14. Improper Authentication
15. Use of Hard-coded Credentials
16. Missing Authorization
18. Missing Authentication for Critical Function
20. Incorrect Default Permissions

Software security is closely related to software quality and software reliability , but with subtle differences. Software quality and reliability is concerned with the accidental failure of a program as a result of some theoretically random, unanticipated input, system interaction, or use of incorrect code. These failures are expected to follow some form of probability distribution. The usual approach to improve software quality is to use some form of structured design and testing to identify and eliminate as many bugs as is reasonably possible from a program. The testing usually involves variations of likely inputs and common errors, with the intent of minimizing the number of bugs that would be seen in general use. The concern is not the total number of bugs in a program, but how often they are triggered, resulting in program failure.

Software security differs in that the attacker chooses the probability distribution, targeting specific bugs that result in a failure that can be exploited by the attacker. These bugs may often be triggered by inputs that differ dramatically from what is usually expected and hence are unlikely to be identified by common testing approaches. Writing secure, safe code requires attention to all aspects of how a program executes, the environment it executes in, and the type of data it processes. Nothing can be assumed, and all potential errors must be checked. These issues are highlighted in the following definition of defensive programming :

<!-- PDF_PAGE: 603 -->

# PDF p. 603

Defensive or Secure Programming is the process of designing and implementing software so it continues to function even when under attack. Software written using this process is able to detect erroneous conditions resulting from some attack and to either continue executing safely or fail gracefully. The key rule in defensive programming is to never assume anything, but to check all assumptions and to handle any possible error states.

This definition emphasizes the need to make explicit any assumptions about how a program will run and the types of input it will process. To help clarify the issues, consider the abstract model of a program shown in Figure 11.1. 55  This illustrates the concepts taught in most introductory programming courses. A program reads input data from a variety of possible sources, processes that data according to some algorithm, and then generates output, possibly to multiple different destinations. It executes in the environment provided by some operating system, using the machine instructions of some specific processor type. While processing the data, the program will use system calls and possibly other programs available on the system. These may result in data being saved or modified on the system or cause some other side effect as a result of the program execution. All of these aspects can interact with each other, often in complex ways.

Figure 11.1 Abstract View of Program

<!-- PDF_PAGE: 604 -->

# PDF p. 604

When writing a program, programmers typically focus on what is needed to
solve whatever problem the program addresses. Hence, their attention is on the
steps needed for success and the normal flow of execution of the program rather
than considering every potential point of failure. They often make assumptions
about the type of inputs a program will receive and the environment it executes
in. Defensive programming means these assumptions need to be validated by
the program and all potential failures handled gracefully and safely. Correctly
anticipating, checking, and handling all possible errors will certainly increase
the amount of code needed in, and the time taken to write, a program. This
conflicts with business pressures to keep development times as short as possible
to maximize market advantage. Unless software security is a design goal that is
addressed from the start of program development, a secure program is unlikely
to result.
The 2022 compromise of customer data from Australian telecommunications
provider Optus is a clear example. The breach apparently occurred because
Optus used a public-facing Application Program Interface (API) with access to
sensitive internal data that did not include any form of authentication or rate
limiting. This was a clear failure to consider all possible uses of this API, and to
implement a secure design that would be resistant to malicious use. The breach
exposed personal data for around 10 million customers, with significant
monetary and reputational consequences for Optus.
Further, when changes are required to a program, the programmer often focuses
on the changes required and what needs to be achieved. Again, defensive
programming means that the programmer must carefully check any assumptions

                                  Page 604 of 1641

### Visual source notes

The program model separates input, processing, output, other programs, file system, DBMS, and network interactions.

[Original PDF p. 604 — asset-p0604-01 no Drive](https://drive.google.com/file/d/1YW5lNyBTWn3gf4XpfdMUlD03CxjqHhtV/view?usp=drivesdk) `Imagens/computer-security/asset-p0604-01.png` · [Original PDF p. 604 — check-p0604 no Drive](https://drive.google.com/file/d/1ix-oCuj5_r6moGL6a4b1BYjtEEYtMl3s/view?usp=drivesdk) `Imagens/computer-security/check-p0604.png`

<!-- PDF_PAGE: 605 -->

# PDF p. 605

made, check and handle all possible errors, and carefully check any interactions
with existing code. Failure to identify and manage such interactions can result
in incorrect program behavior and the introduction of vulnerabilities into a
previously secure program.
Defensive programming thus requires a changed mindset to traditional
programming practices, with the emphasis on programs that solve the desired
problem for most users, most of the time. This changed mindset means the
programmer needs an awareness of the consequences of failure and the
techniques used by attackers. Paranoia is a virtue because the enormous growth
in vulnerability reports really does show that attackers are out to get you! This
mindset has to recognize that normal testing techniques will not identify many
of the vulnerabilities that may exist but that are triggered by highly unusual and
unexpected inputs. It means that lessons must be learned from previous failures,
ensuring that new programs will not suffer the same weaknesses. It means that
programs should be engineered, as far as possible, to be as resilient as possible
in the face of any error or unexpected condition. Defensive programmers have
to understand how failures can occur and the steps needed to reduce the chance
of them occurring in programs.
The necessity for security and reliability to be design goals from the inception
of a project has long been recognized by most engineering disciplines. Society
in general is intolerant of bridges collapsing, buildings falling down, or
airplanes crashing. The design of such items is expected to provide a high
likelihood that these catastrophic events will not occur. Software development
has not yet reached this level of maturity, and society tolerates far higher levels
of failure in software than it does in other engineering disciplines. This is
despite the best efforts of software engineers and the development of a number
of software development and quality standards such as ISO 12207 (Information
technology - Software lifecycle processes, 1997) or [SEI06]. While the focus of
these standards is on the general software development life cycle, they
increasingly identify security as a key design goal. Recent years have seen
increasing efforts to improve secure software development processes. The
Software Assurance Forum for Excellence in Code (SAFECode), with a number
of major IT industry companies as members, develops publications outlining
industry best practices for software assurance and providing practical advice for
implementing proven methods for secure software development, including
[SAFE18]. We will discuss many of their recommended software security
practices in this chapter.
However, the broader topic of software development techniques and standards,
and the integration of security with them, is well beyond the scope of this text.
[MCGR06] and [VIEG01] provide much greater detail on these topics.
[SAFE18] recommends incorporating threat modeling, also known as risk
analysis, as part of the design process. We will discuss this area more generally

                                 Page 605 of 1641

[Original PDF p. 605 — check-p0605 no Drive](https://drive.google.com/file/d/1ftPH8_QkEGcOsE-iYRXP6MV62sBWruSR/view?usp=drivesdk) `Imagens/computer-security/check-p0605.png`

<!-- PDF_PAGE: 606 -->

# PDF p. 606

in Chapter 14. Here, we explore some specific software security issues that
should be incorporated into a wider development methodology. We examine the
software security concerns of the various interactions with an executing
program, as illustrated in Figure 11.1. We start with the critical issue of safe
input handling, followed by security concerns related to algorithm
implementation, interaction with other components, and program output. When
looking at these potential areas of concern, it is worth acknowledging that many
security vulnerabilities result from a small set of common mistakes. We discuss
a number of these.
The examples in this chapter focus primarily on problems seen in Web
application security. The rapid development of such applications, often by
developers with insufficient awareness of security concerns, and their
accessibility via the Internet to a potentially large pool of attackers mean these
applications are particularly vulnerable. However, we emphasize that the
principles discussed apply to all programs. Safe programming practices should
always be followed, even for seemingly innocuous programs, because it is very
difficult to predict the future uses of programs. It is always possible that a
simple utility that was designed for local use may later be incorporated into a
larger application, perhaps Web-enabled, with significantly different security
concerns.




                                 Page 606 of 1641

[Original PDF p. 606 — check-p0606 no Drive](https://drive.google.com/file/d/1goojtzGOlR1Ex_eVa2yhtsngaNsZeins/view?usp=drivesdk) `Imagens/computer-security/check-p0606.png`

<!-- PDF_PAGE: 607 -->

# PDF p. 607

## 11.2 Handling Program Input

Incorrect handling of program input is one of the most common failings in software security. Program input refers to any source of data that originates outside the program and whose value was not explicitly known by the programmer when the code was written. This obviously includes data read into the program from user keyboard or mouse entry, files, or network connections. However, it also includes data supplied to the program in the execution environment, the values of any configuration or other data read from files by the program, and values supplied by the operating system to the program. All sources of input data, and any assumptions about the size and type of values they take, have to be identified. Those assumptions must be explicitly verified by the program code, and the values must be used in a manner consistent with these assumptions. The two key areas of concern for any input are the size of the input and the meaning and interpretation of the input.

<!-- PDF_PAGE: 608 -->

# PDF p. 608

## Input Size and Buffer Overflow

When reading or copying input from some source, programmers often make assumptions about the maximum expected size of input. If the input is text entered by the user, either as a command-line argument to the program or in response to a prompt for input, the assumption is often that this input will not exceed a few lines in size. Consequently, the programmer allocates a buffer of typically 512 or 1024 bytes to hold this input but often does not check to confirm that the input is indeed no more than this size. If it does exceed the size of the buffer, then a buffer overflow occurs, which can potentially compromise the execution of the program. We discussed the problems of buffer overflows in detail in Chapter 10. Testing of such programs may well not identify the buffer overflow vulnerability, as the test inputs provided would usually reflect the range of inputs the programmers expect users to provide. These test inputs are unlikely to include sufficiently large inputs to trigger the overflow, unless this vulnerability is being explicitly tested.

A number of widely used standard C library routines, some listed in Table 10.2, compound this problem by not providing any means of limiting the amount of data transferred to the space available in the buffer. We discuss a range of safe programming practices related to preventing buffer overflows in Section 10.2. These include the use of safe string and buffer copying routines and an awareness of these software security traps by programmers.

Writing code that is safe against buffer overflows requires a mindset that regards any input as dangerous and processes it in a manner that does not expose the program to danger. With respect to the size of input, this means either using a dynamically sized buffer to ensure that sufficient space is available or processing the input in buffer-sized blocks. Even if dynamically sized buffers are used, care is needed to ensure that the space requested does not exceed available memory. Should this occur, the program must handle this error gracefully. This may involve processing the input in blocks, discarding excess input, terminating the program, or any other action that is reasonable in response to such an abnormal situation. These checks must apply wherever data whose value is unknown enter or are manipulated by the program. They must also apply to all potential sources of input.

<!-- PDF_PAGE: 609 -->

# PDF p. 609

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 610 -->

# PDF p. 610

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 611 -->

# PDF p. 611

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 612 -->

# PDF p. 612

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 613 -->

# PDF p. 613

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 614 -->

# PDF p. 614

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 615 -->

# PDF p. 615

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 616 -->

# PDF p. 616

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 617 -->

# PDF p. 617

## Injection and cross-site scripting risks

Separate data from executable syntax with safe APIs and parameter binding. Use context-specific output encoding, strict input constraints, and a defense-in-depth web configuration. Verify that untrusted input is processed as data.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 618 -->

# PDF p. 618

Validating Input Syntax
Given that the programmer cannot control the content of input data, it is
necessary to ensure that such data conform with any assumptions made about
the data before subsequent use. If the data are textual, these assumptions may be
that the data contain only printable characters, have certain HTML markup, or
are the name of a person, a userid, an e-mail address, a filename, and/or a URL.
Alternatively, the data might represent an integer or other numeric value. A
program using such input should confirm that it meets these assumptions. An
important principle is that input data should be compared against what is
wanted, accepting only valid input, known as allowlisting. The alternative is to
compare the input data with known dangerous values, known as denylisting.
The problem with this approach is that new problems and methods of bypassing
existing checks continue to be discovered. By trying to block known dangerous
input data, an attacker using a new encoding may succeed. By only accepting
known safe data, the program is more likely to remain secure.
This type of comparison is commonly done using regular expressions. It may be
explicitly coded by the programmer or may be implicitly included in a supplied
input processing routine. Figures 11.2d and 11.3b show examples of these two
approaches. A regular expression is a pattern composed of a sequence of
characters that describe allowable input variants. Some characters in a regular
expression are treated literally, and the input compared to them must contain
those characters at that point. Other characters have special meanings, allowing
the specification of alternative sets of characters, classes of characters, and
repeated characters. Details of regular expression content and usage vary from
language to language. An appropriate reference should be consulted for the
language in use.
If the input data fail the comparison, they could be rejected. In this case, a
suitable error message should be sent to the source of the input to allow it to be
corrected and reentered. Alternatively, the data may be altered to conform. This
generally involves escaping metacharacters to remove any special
interpretation, thus rendering the input safe.
Figure 11.5 illustrates a further issue of multiple, alternative encodings of the
input data. This could occur because the data are encoded in HTML or some
other structured encoding that allows multiple representations of characters. It
can also occur because some character set encodings include multiple encodings
of the same character. This is particularly obvious with the use of Unicode and
its UTF-8 encoding. Traditionally, computer programmers assumed the use of a
single common character set, which in many cases was ASCII. This 7-bit
character set includes all the common English letters, numbers, and punctuation
characters. It also includes a number of common control characters used in
computer and data communications applications. However, it is unable to

                                 Page 618 of 1641

[Original PDF p. 618 — check-p0618 no Drive](https://drive.google.com/file/d/14DXcc3I8901iRs7AMla1bk39n_ItxGbE/view?usp=drivesdk) `Imagens/computer-security/check-p0618.png`

<!-- PDF_PAGE: 619 -->

# PDF p. 619

represent neither the additional accented characters used in many European
languages nor the much larger number of characters used in languages such as
Chinese and Japanese. There is a growing requirement to support users around
the globe and to interact with them using their own languages. The Unicode
character set is now widely used for this purpose. It is the native character set
used in the Java language, for example. It is also the native character set used by
operating systems such as Windows XP and later. Unicode uses a 16-bit value
to represent each character. This provides sufficient characters to represent most
of those used by the world’s languages. However, many programs, databases,
and other computer and co mmunications applications assume an 8-bit character
representation, with the first 128 values corresponding to ASCII. To
accommodate this, a Unicode character can be encoded as a 1- to 4-byte
sequence using the UTF-8 encoding. Any specific character is supposed to have
a unique encoding. However, if the strict limits in the specification are ignored,
common ASCII characters may have multiple encodings. For example, the
forward slash character “/”, used to separate directories in a UNIX filename, has
the hexadecimal value “2F” in both ASCII and UTF-8. UTF-8 also allows the
redundant, longer encodings “C0 AF” and “E0 80 AF”. While strictly only
the shortest encoding should be used, many Unicode decoders accept any valid
equivalent sequence.
Consider the consequences of multiple encodings when validating input. There
is a class of attacks that attempt to supply an absolute pathname for a file to a
script that expects only a simple local filename. The common check to prevent
this is to ensure that the supplied filename does not start with “/” and does not
contain any “../” parent directory references. If this check only assumes the
correct, shortest UTF-8 encoding of slash, then an attacker using one of the
longer encodings could avoid this check. This precise attack and flaw was used
against a number of versions of Microsoft’s IIS Web server in the late 1990s. A
related issue occurs when the application treats a number of characters as
equivalent. For example, a case insensitive application that also ignores letter
accents could have 30 equivalent representations of the letter A. These
examples demonstrate the problems both with multiple encodings and with
checking for dangerous data values rather than accepting known safe values. In
this example, a comparison against a safe specification of a filename would
have rejected some names with alternate encodings that were actually
acceptable. However, it would definitely have rejected the dangerous input
values.
Given the possibility of multiple encodings, the input data must first be
transformed into a single, standard, minimal representation. This process is
called canonicalization and involves replacing alternate, equivalent encodings
by one common value. Once this is done, the input data can then be compared
with a single representation of acceptable input values. There may potentially be
a large number of input and output fields that require checking. [SAFE18] and

                                 Page 619 of 1641

[Original PDF p. 619 — check-p0619 no Drive](https://drive.google.com/file/d/1wpRyh2zf47NQE0354pPXFZjc2iHGX4eO/view?usp=drivesdk) `Imagens/computer-security/check-p0619.png`

<!-- PDF_PAGE: 620 -->

# PDF p. 620

others recommend the use of anti-XSS libraries, or Web UI frameworks with
integrated XSS protection, that automate much of the checking process, rather
than writing explicit checks for each field.
There is an additional concern when the input data represents a numeric value.
Such values are represented on a computer by a fixed-size value. Integers are
commonly 8, 16, 32, and now 64 bits in size. Floating-point numbers may be
32, 64, 96, or other numbers of bits, depending on the computer processor used.
These values may also be signed or unsigned. When the input data are
interpreted, the various representations of numeric values, including optional
sign, leading zeroes, decimal values, and power values, must be handled
appropriately. The subsequent use of numeric values must also be monitored.
Problems particularly occur when a value of one size or form is cast to another.
For example, a buffer size may be read as an unsigned integer. It may later be
compared with the acceptable maximum buffer size. Depending on the language
used, the size value that was input as unsigned may subsequently be treated as a
signed value in some comparison. This leads to a vulnerability because negative
values have the top bit set. This is the same bit pattern used by large positive
values in unsigned integers. So the attacker could specify a very large actual
input data length, which is treated as a negative number when compared with
the maximum buffer size. Being a negative number, it clearly satisfies a
comparison with a smaller, positive buffer size. However, when used, the actual
data are much larger than the buffer allows, and an overflow occurs as a
consequence of incorrect handling of the input size data. Once again, care is
needed to check assumptions about data values and to ensure that all use is
consistent with these assumptions.




                                Page 620 of 1641

[Original PDF p. 620 — check-p0620 no Drive](https://drive.google.com/file/d/1Sosh9JFmypj70Aj7OnQgQAESUHF4K3ax/view?usp=drivesdk) `Imagens/computer-security/check-p0620.png`

<!-- PDF_PAGE: 621 -->

# PDF p. 621

## Input Fuzzing

Clearly, there is a problem with anticipating and testing for all potential types of nonstandard inputs that might be exploited by an attacker to subvert a program. A powerful, alternative approach called fuzzing was developed by Professor Barton Miller at the University of Wisconsin Madison in 1989. This is a software testing technique that uses randomly generated data as inputs to a program. The range of inputs that may be explored is very large. They include direct textual or graphic input to a program, random network requests directed at a Web or other distributed service, or random parameter values passed to standard library or system functions. The intent is to determine whether the program or function correctly handles all such abnormal inputs or whether it crashes or otherwise fails to respond appropriately. In the latter cases, the program or function clearly has a bug that needs to be corrected. The major advantage of fuzzing is its simplicity and its freedom from assumptions about the expected input to any program, service, or function. The cost of generating large numbers of tests is very low. Further, such testing assists in identifying reliability as well as security deficiencies in programs.

While the input can be completely randomly generated, it may also be randomly generated according to some template. Such templates are designed to examine likely scenarios for bugs. This might include excessively long inputs or textual inputs that contain no spaces or other word boundaries. When used with network protocols, a template might specifically target critical aspects of the protocol. The intent of using such templates is to increase the likelihood of locating bugs. The disadvantage is that the templates incorporate assumptions about the input. Hence, bugs triggered by other forms of input would be missed. This suggests that a combination of these approaches is needed for a reasonably comprehensive coverage of the inputs.

Professor Miller's team has applied fuzzing tests to a number of common operating systems and applications. These include common command-line and GUI applications running on Linux, Windows, and macOS. The results of these tests are summarized in [MILL07], which identifies a number of programs with bugs in these various systems. Other organizations have used these tests on a variety of systems and software.

While fuzzing is a conceptually very simple testing method, it does have its limitations. In general, fuzzing only identifies simple types of faults with handling of input. If a bug exists that is triggered by only a small number of very specific input values, fuzzing is unlikely to locate it. However, the types of bugs it does locate are very often serious and potentially exploitable. Hence, it ought to be deployed as a component of any reasonably comprehensive testing strategy.

<!-- PDF_PAGE: 622 -->

# PDF p. 622

A number of tools to perform fuzzing tests are now available and are used by organizations and individuals to evaluate the security of programs and applications. They include the ability to fuzz command-line arguments, environment variables, Web applications, file formats, network protocols, and various forms of interprocess communications. A number of suitable black box test tools, include fuzzing tests, are described in [MIRA05]. Such tools are being used by organizations to improve the security of their software. Fuzzing is also used by attackers to identify potentially useful bugs in commonly deployed software. Hence, it is becoming increasingly important for developers and maintainers to also use this technique to locate and correct such bugs before they are found and exploited by attackers.

<!-- PDF_PAGE: 623 -->

# PDF p. 623

## 11.3 Writing Safe Program Code

The second component of our model of computer programs is the processing of the input data according to some algorithm. For procedural languages like C and its descendants, this algorithm specifies the series of steps taken to manipulate the input to solve the required problem. High-level languages are typically compiled and linked into machine code, which is then directly executed by the target processor. In Section 10.1, we discussed the typical process structure used by executing programs. Alternatively, a high-level language such as Java may be compiled into an intermediate language that is then interpreted by a suitable program on the target system. The same may be done for programs written using an interpreted scripting language. In all cases, the execution of a program involves the execution of machine language instructions by a processor to implement the desired algorithm. These instructions will manipulate data stored in various regions of memory and in the processor's registers.

From a software security perspective, the key issues are whether the implemented algorithm correctly solves the specified problem, whether the machine instructions executed correctly represent the high-level algorithm specification, and whether the manipulation of data values in variables, as stored in machine registers or memory, is valid and meaningful.

<!-- PDF_PAGE: 624 -->

# PDF p. 624

Correct Algorithm Implementation
The first issue is primarily one of good program development technique. The
algorithm may not correctly implement all cases or variants of the problem.
This might allow some seemingly legitimate program input to trigger program
behavior that was not intended, providing an attacker with additional
capabilities. While this may be an issue of inappropriate interpretation or
handling of program input, as we discussed in Section 11.2, it may also be
inappropriate handling of what should be valid input. The consequence of such
a deficiency in the design or implementation of the algorithm is a bug in the
resulting program that could be exploited.
A good example of this was the bug in some early releases of the Netscape Web
browser. The implementation of the random number generator used to generate
session keys for secure Web connections was inadequate [GOWA01]. The
assumption was that these numbers should be unguessable, short of trying all
alternatives. However, due to a poor choice of the information used to seed this
algorithm, the resulting numbers were relatively easy to predict. As a
consequence, it was possible for an attacker to guess the key used and then
decrypt the data exchanged over a secure Web session. This flaw was fixed by
reimplementing the random number generator to ensure that it was seeded with
sufficient unpredictable information that it was not possible for an attacker to
guess its output.
Another well-known example is the TCP session spoof or hijack attack. This
extends the concept we discussed in Section 7 .1 of sending source spoofed
packets to a TCP server. In this attack, the goal is not to leave the server with
half-open connections, but rather to fool it into accepting packets using a
spoofed source address that belongs to a trusted host but actually originates on
the attacker’s system. If the attack succeeds, the server can be convinced to run
commands or provide access to data allowed for a trusted peer, but not
generally. To understand the requirements for this attack, consider the TCP
three-way connection handshake illustrated in Figure 7.2. Recall that because a
spoofed source address is used, the response from the server will not be seen by
the attacker, who will not therefore know the initial sequence number provided
by the server. However, if the attacker can correctly guess this number, a
suitable ACK packet can be constructed and sent to the server, which then
assumes that the connection is established. Any subsequent data packet is
treated by the server as coming from the trusted source, with the rights assigned
to it. The hijack variant of this attack waits until some authorized external user
connects and logs in to the server. Then the attacker attempts to guess the
sequence numbers used and to inject packets with spoofed details to mimic the
next packets the server expects to see from the authorized user. If the attacker
guesses correctly, then the server responds to any requests using the access
rights and permissions of the authorized user. There is an additional complexity
                                 Page 624 of 1641

[Original PDF p. 624 — check-p0624 no Drive](https://drive.google.com/file/d/1vTOHOIdNRq_IpVRNDgmtCrxViBvOL9AA/view?usp=drivesdk) `Imagens/computer-security/check-p0624.png`

<!-- PDF_PAGE: 625 -->

# PDF p. 625

to these attacks. Any responses from the server are sent to the system whose
address is being spoofed. Because they acknowledge packets this system has not
sent, the system will assume there is a network error and send a reset (RST)
packet to terminate the connection. The attacker must ensure that the attack
packets reach the server and are processed before this can occur. This may be
achieved by launching a denial-of-service attack on the spoofed system while
simultaneously attacking the target server.
The implementation flaw that permits these attacks is that the initial sequence
numbers used by many TCP/IP implementations are far too predictable. In
addition, the sequence number is used to identify all packets belonging to a
particular session. The TCP standard specifies that a new, different sequence
number should be used for each connection so packets from previous
connections can be distinguished. Potentially this could be a random number
(subject to certain constraints). However, many implementations used a highly
predictable algorithm to generate the next initial sequence number. The
combination of the implied use of the sequence number as an identifier and
authenticator of packets belonging to a specific TCP session and the failure to
make them sufficiently unpredictable enables the attack to occur. A number of
recent operating system releases now support truly randomized initial sequence
numbers. Such systems are immune to these types of attacks.
Another variant of this issue is when the programmers deliberately include
additional code in a program to help test and debug it. While this is valid during
program development, all too often this code remains in production releases of a
program. At the very least, this code could inappropriately release information
to a user of the program. At worst, it may permit a user to bypass security
checks or other program limitations and perform actions they would not
otherwise be allowed to perform. This type of vulnerability was seen in the
sendmail mail delivery program in the late 1980s and was famously
exploited by the Morris Internet Worm. The implementers of sendmail had
left in support for a DEBUG command that allowed the user to remotely query
and control the running program [SPAF89]. The worm used this feature to
infect systems running versions of sendmail with this vulnerability. The
problem was aggravated because the sendmail program ran using superuser
privileges and hence had unlimited access to change the system. We will
discuss the issue of minimizing privileges further in Section 11.4.
A further example concerns the implementation of an interpreter for high- or
intermediate-level languages. The assumption is that the interpreter correctly
implements the specified program code. Failure to adequately reflect the
language semantics could result in bugs that an attacker might exploit. This was
clearly seen when some early implementations of the Java Virtual Machine
(JVM) inadequately implemented the security checks specified for remotely
sourced code, such as in applets [DEFW96]. These implementations permitted

                                 Page 625 of 1641

[Original PDF p. 625 — check-p0625 no Drive](https://drive.google.com/file/d/1Xq0Cwv2yrewUepg6VpOilgt_ILmyuu2s/view?usp=drivesdk) `Imagens/computer-security/check-p0625.png`

<!-- PDF_PAGE: 626 -->

# PDF p. 626

an attacker to introduce code remotely, such as on a webpage, but trick the JVM
interpreter into treating it as locally sourced and, hence, trusted code with much
greater access to the local system and data.
These examples illustrate the care that is needed when designing and
implementing a program. It is important to specify assumptions carefully, such
as that a generated random number should indeed be unpredictable, in order to
ensure that these assumptions are satisfied by the resulting program code.
Traditionally these specifications and checks are handled informally as design
goals and code comments. An alternative is the use of formal methods in
software development and analysis that ensures that the software is correct by
construction. Such approaches have been known for many years but have also
been considered too complex and difficult for general use. One area where they
have been used is in the development of trusted computing systems, that we
briefly introduce in Chapter 12. However, NISTIR 8151 notes that this is
changing and encourages their further development and more widespread use. It
is also very important to identify debugging and testing extensions to the
program and to ensure that they are removed or disabled before the program is
distributed and used.




                                 Page 626 of 1641

[Original PDF p. 626 — check-p0626 no Drive](https://drive.google.com/file/d/19SRBDajojvwgE0MfB5xoYLpctxsFRSET/view?usp=drivesdk) `Imagens/computer-security/check-p0626.png`

<!-- PDF_PAGE: 627 -->

# PDF p. 627

## Ensuring that Machine Language Corresponds to Algorithm

The second issue concerns the correspondence between the algorithm specified in some programming language and the machine instructions that are run to implement it. This issue is one that is largely ignored by most programmers. The assumption is that the compiler or interpreter does indeed generate or execute code that validly implements the language statements. When this is considered, the issue is typically one of efficiency, usually addressed by specifying the required level of optimization flags to the compiler.

With compiled languages, as Ken Thompson famously noted in [THOM84], a malicious compiler programmer could include instructions in the compiler to emit additional code when some specific input statements were processed. These statements could even include part of the compiler so that these changes could be reinserted when the compiler source code was compiled, even after all trace of them had been removed from the compiler source. If this were done, the only evidence of these changes would be found in the machine code. Locating this would require careful comparison of the generated machine code with the original source. For large programs with many source files, this would be an exceedingly slow and difficult task, one that, in general, is very unlikely to be done.

The development of trusted computer systems with a very high assurance level is the one area where this level of checking is required. Specifically, certification of computer systems using a Common Criteria assurance level of EAL 7 requires validation of the correspondence among design, source code, and object code, as we mention in Chapter 12.

<!-- PDF_PAGE: 628 -->

# PDF p. 628

## Correct Interpretation of Data Values

The next issue concerns the correct interpretation of data values. At the most basic level, all data on a computer are stored as groups of binary bits. These are generally saved in bytes of memory, which may be grouped together as a larger unit, such as a word or longword value. They may be accessed and manipulated in memory, or they may be copied into processor registers before being used. Whether a particular group of bits is interpreted as representing a character, an integer, a floating-point number, a memory address (pointer), or some more complex interpretation depends on the program operations used to manipulate it and ultimately on the specific machine instructions executed. Different languages provide varying capabilities for restricting and validating assumptions on the interpretation of data in variables. If the language includes strong typing, then the operations performed on any specific type of data will be limited to appropriate manipulations of the values. 60  This greatly reduces the likelihood of inappropriate manipulation and use of variables introducing a flaw in the program. Other languages, though, allow a much more liberal interpretation of data and permit program code to explicitly change their interpretation. The widely used language C has this characteristic, as we discussed in Section 10.1. In particular, it allows easy conversion between interpreting variables as integers and interpreting them as memory addresses (pointers). This is a consequence of the close relationship between C language constructs and the capabilities of machine language instructions, and it provides significant benefits for system level programming. Unfortunately, it also allows a number of errors caused by the inappropriate manipulation and use of pointers. The prevalence of buffer overflow issues, as we discussed in Chapter 10, is one consequence. A related issue is the occurrence of errors due to the incorrect manipulation of pointers in complex data structures, such as linked lists or trees, resulting in corruption of the structure or the changing of incorrect data values. Any such programming bugs could provide a means for an attacker to subvert the correct operation of a program or simply to cause it to crash.

The best defense against such errors is to use a strongly typed programming language. However, even when the main program is written in such a language, it will still access and use operating system services and standard library routines, which are currently most likely written in languages like C and could potentially contain such flaws. The only counter to this is to monitor any bug reports for the system being used and to try to not use any routines with known, serious bugs. If a loosely typed language like C is used, then due care is needed whenever values are cast between data types to ensure that their use remains valid.

<!-- PDF_PAGE: 629 -->

# PDF p. 629

## Correct Use of Memory

Related to the issue of interpretation of data values is the allocation and management of dynamic memory storage, generally using the process heap. Many programs that manipulate unknown quantities of data use dynamically allocated memory to store data when required. This memory must be allocated when needed and released when done. If a program fails to correctly manage this process, the consequence may be a steady reduction in memory available on the heap to the point where it is completely exhausted. This is known as a memory leak , and often the program will crash once the available memory on the heap is exhausted. This provides an obvious mechanism for an attacker to implement a denial-of-service attack on such a program.

Many older languages, including C, provide no explicit support for dynamically allocated memory. Instead, support is provided by explicitly calling standard library routines to allocate and release memory. Unfortunately, in large, complex programs, determining exactly when dynamically allocated memory is no longer required can be a difficult task. As a consequence, memory leaks in such programs can easily occur and can be difficult to identify and correct. Library variants that implement much higher levels of checking and debugging such allocations can be used to assist this process.

Other languages like Java and C++ manage memory allocation and release automatically. While such languages do incur an execution overhead to support this automatic management, the resulting programs are generally far more reliable. The use of such languages is strongly encouraged to avoid memory management problems.

<!-- PDF_PAGE: 630 -->

# PDF p. 630

## Preventing Race Conditions with Shared Memory

Another topic of concern is management of access to common, shared memory by several processes or threads within a process. Without suitable synchronization of accesses, it is possible that values may be corrupted, or changes lost, due to overlapping access, use, and replacement of shared values. The resulting race condition occurs when multiple processes and threads compete to gain uncontrolled access to some resource. This problem is a wellknown and documented issue that arises when writing concurrent code, whose solution requires the correct selection and use of appropriate synchronization primitives. Even so, it is neither easy nor obvious what is the most appropriate and efficient choice. If an incorrect sequence of synchronization primitives is chosen, it is possible for the various processes or threads to deadlock, each waiting on a resource held by the other. There is no easy way of recovering from this flaw without terminating one or more of the programs. An attacker could trigger such a deadlock in a vulnerable program to implement a denial-ofservice upon it. In large, complex applications, ensuring that deadlocks are not possible can be very difficult. Care is needed to carefully design and partition the problem to limit areas where access to shared memory is needed and to determine the best primitives to use.

<!-- PDF_PAGE: 631 -->

# PDF p. 631

## 11.4 Interacting with the Operating System and Other Programs

The third component of our model of computer programs is that they execute on a computer system under the control of an operating system. This aspect of a computer program is often not emphasized in introductory programming courses; however, from the perspective of writing secure software, it is critical. Excepting dedicated embedded applications, in general, programs do not run in isolation on most computer systems. Rather, they run under the control of an operating system that mediates access to the resources of that system and shares their use between all the currently executing programs.

The operating system constructs an execution environment for a process when a program is run, as illustrated in Figure 10.4. In addition to the code and data for the program, the process includes information provided by the operating system. This includes environment variables, which may be used to tailor the operation of the program, and any command-line arguments specified for the program. All such data should be considered external inputs to the program whose values need validation before use, as discussed in Section 11.2.

Generally, these systems have a concept of multiple users on the system. Resources, like files and devices, are owned by a user and have permissions granting access with various rights to different categories of users. We discussed these concepts in detail in Chapter 4. From the perspective of software security, programs need access to the various resources, such as files and devices, they use. Unless appropriate access is granted, these programs will likely fail. However, excessive levels of access are also dangerous because any bug in the program could then potentially compromise more of the system.

There are also concerns when multiple programs access shared resources, such as a common file. This is a generalization of the problem of managing access to shared memory, which we discussed in Section 11.3. Many of the same concerns apply, and appropriate synchronization mechanisms are needed.

We now discuss each of these issues in more detail.

<!-- PDF_PAGE: 632 -->

# PDF p. 632

Environment Variables
Environment variables are a collection of string values inherited by each
process from its parent that can affect the way a running process behaves. The
operating system includes these in the process’s memory when it is constructed.
By default, they are a copy of the parent’s environment variables. However, the
request to execute a new program can specify a new collection of values to use
instead. A program can modify the environment variables in its process at any
time, and these in turn will be passed to its children. Some environment variable
names are well known and used by many programs and the operating system.
Others may be custom to a specific program. Environment variables are used on
a wide variety of operating systems, including all UNIX variants, DOS and
Microsoft Windows systems, and others.
Well-known environment variables include the variable PATH, which specifies
the set of directories to search for any given command; IFS, which specifies the
word boundaries in a shell script; and LD_LIBRARY_PATH, which specifies
the list of directories to search for dynamically loadable libraries. All of these
have been used to attack programs.
The security concern for a program is that these provide another path for
untrusted data to enter a program and hence need to be validated. The most
common use of these variables in an attack is by a local user on some system
attempting to gain increased privileges on the system. The goal is to subvert a
program that grants superuser or administrator privileges, coercing it to run
code of the attacker’s selection with these higher privileges.
Some of the earliest attacks using environment variables targeted shell scripts
that executed with the privileges of their owner rather that executed with the
privileges of their owner rather than the user running them. Consider the simple
example script shown in Figure 11.6a. This script, which might be used by an
ISP, takes the identity of some user, strips any domain specification if included,
and then retrieves the mapping for that user to an IP address. Because that
information is held in a directory of privileged user accounting information,
general access to that directory is not granted. Instead, the script is run with the
privileges of its owner, which does have access to the relevant directory. This
type of simple utility script is very common on many systems. However, it
contains a number of serious flaws. The first concerns the interaction with the
PATH environment variable. This simple script calls two separate programs:
sed and grep. The programmer assumes that the standard system versions of
these scripts would be called. But they are specified just by their filename. To
locate the actual program, the shell will search each directory named in the
PATH variable for a file with the desired name. The attacker simply has to
redefine the PATH variable to include a directory they control, which contains a

                                  Page 632 of 1641

[Original PDF p. 632 — check-p0632 no Drive](https://drive.google.com/file/d/1U8zTuBNW5jRdxEb43xjIP1fHls2OhgLn/view?usp=drivesdk) `Imagens/computer-security/check-p0632.png`

<!-- PDF_PAGE: 633 -->

# PDF p. 633

## Process environment and privilege boundaries

Minimize subprocess privileges and explicitly supply a trusted environment. Use fixed program paths and constrained arguments, and validate environment-dependent behavior.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 634 -->

# PDF p. 634

## Process environment and privilege boundaries

Minimize subprocess privileges and explicitly supply a trusted environment. Use fixed program paths and constrained arguments, and validate environment-dependent behavior.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 635 -->

# PDF p. 635

## Process environment and privilege boundaries

Minimize subprocess privileges and explicitly supply a trusted environment. Use fixed program paths and constrained arguments, and validate environment-dependent behavior.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 636 -->

# PDF p. 636

## Process environment and privilege boundaries

Minimize subprocess privileges and explicitly supply a trusted environment. Use fixed program paths and constrained arguments, and validate environment-dependent behavior.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 637 -->

# PDF p. 637

## Process environment and privilege boundaries

Minimize subprocess privileges and explicitly supply a trusted environment. Use fixed program paths and constrained arguments, and validate environment-dependent behavior.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 638 -->

# PDF p. 638

## Process environment and privilege boundaries

Minimize subprocess privileges and explicitly supply a trusted environment. Use fixed program paths and constrained arguments, and validate environment-dependent behavior.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 639 -->

# PDF p. 639

## Systems Calls and Standard Library Functions

Except on very small, embedded systems, no computer program contains all of the code it needs to execute. Rather, programs make calls to the operating system to access the system's resources, and they make calls to standard library functions to perform common operations. When using such functions, programmers commonly make assumptions about how they actually operate. Most of the time they do indeed seem to perform as expected. However, there are circumstances when the assumptions a programmer makes about these functions are not correct. The result can be that the program does not perform as expected. Part of the reason for this is that programmers tend to focus on the particular program they are developing and view it in isolation. However, on most systems this program will simply be one of many running and sharing the available system resources. The operating system and library functions attempt to manage their resources in a manner that provides the best performance to all the programs running on the system. This does result in requests for services being buffered, resequenced, or otherwise modified to optimize system use. Unfortunately, there are times when these optimizations conflict with the goals of the program. Unless the programmer is aware of these interactions and explicitly codes for them, the resulting program may not perform as expected.

An excellent illustration of these issues is given by Venema in his discussion of the design of a secure file shredding program [VENE06]. The problem is how to securely delete a file so its contents cannot subsequently be recovered. Just using the standard file delete utility or system call does not suffice, as this simply removes the linkage between the file's name and its contents. The contents still exist on the disk until those blocks are eventually reused in another file. Reversing this operation is relatively straightforward, and undelete programs have existed for many years to do this. Even when blocks from a deleted file are reused, the data in the files can still be recovered because not all traces of the previous bit values are removed [GUTM96]. Consequently, the standard recommendation is to repeatedly overwrite the data contents with several distinct bit patterns to minimize the likelihood of the original data being recovered. Hence, a secure file shredding program might perhaps implement the algorithm like that shown in Figure 11.7a. However, when an obvious implementation of this algorithm was tried, the file contents were still recoverable afterwards. Venema details a number of flaws in this algorithm that mean the program does not behave as expected. These flaws relate to incorrect assumptions about how the relevant system functions operate and include the following:

- When the file is opened for writing, the system will write the new data to the same disk blocks as the original data. In practice, the operating system may well assume that the existing data are no longer required, remove them from association with the file, and then allocate new unused blocks

<!-- PDF_PAGE: 640 -->

# PDF p. 640

## System calls and program input

Use APIs that take arguments as data, avoid unnecessary shell interpretation, and test privilege boundaries and error handling.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 641 -->

# PDF p. 641

## System calls and program input

Use APIs that take arguments as data, avoid unnecessary shell interpretation, and test privilege boundaries and error handling.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 642 -->

# PDF p. 642

## System calls and program input

Use APIs that take arguments as data, avoid unnecessary shell interpretation, and test privilege boundaries and error handling.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 643 -->

# PDF p. 643

Preventing Race Conditions with Shared System
Resources
There are circumstances in which multiple programs need to access a common
system resource, often a file containing data created and manipulated by
multiple programs. Examples include mail client and mail delivery programs
sharing access to a user’s mailbox file, or various users of a Web CGI script
updating the same file used to save submitted form values. This is a variant of
the issue discussed in Section 11.3—synchronizing access to shared memory.
As in that case, the solution is to use an appropriate synchronization mechanism
to serialize the accesses to prevent errors. The most common technique is to
acquire a lock on the shared file, ensuring that each process has appropriate
access in turn. There are several methods used for this, depending on the
operating system in use.
The oldest and most general technique is to use a lockfile. A process must
create and own the lockfile in order to gain access to the shared resource. Any
other process that detects the existence of a lockfile must wait until it is
removed before creating its own to gain access. There are several concerns with
this approach. First, it is purely advisory. If a program chooses to ignore the
existence of the lockfile and access the shared resource, then the system will not
prevent this. All programs using this form of synchronization must cooperate. A
more serious flaw occurs in the implementation. The obvious implementation is
first to check that the lockfile does not exist and then create it. Unfortunately,
this contains a fatal deficiency. Consider two processes, each attempting to
check and create this lockfile. The first checks and determines that the lockfile
does not exist. However, before it is able to create the lockfile, the system
suspends the process to allow other processes to run. At this point the second
process also checks that the lockfile does not exist, creates it, and proceeds to
start using the shared resource. Then it is suspended and control returns to the
first process, which proceeds to also create the lockfile and access the shared
resource at the same time. The data in the shared file will then likely be
corrupted. This is a classic illustration of a race condition. The problem is that
the process of checking that the lockfile does not exist and then creating the
lockfile must be executed one after the other, without the possibility of
interruption. This is known as an atomic operation. The correct
implementation in this case is not to test separately for the presence of the
lockfile, but to always attempt to create it. The specific options used in the file
create state that if the file already exists, then the attempt must fail and return a
suitable error code. If it fails, the process waits for a period and then tries again
until it succeeds. The operating system implements this function as an atomic
operation, providing guaranteed controlled access to the resource. While the use
of a lockfile is a classic technique, it has the advantage that the presence of a
lock is quite clear because the lockfile is seen in a directory listing. It also

                                  Page 643 of 1641

[Original PDF p. 643 — check-p0643 no Drive](https://drive.google.com/file/d/1C88Tdt6DxqiBR_XmqeHqxo2_1H8b5xT8/view?usp=drivesdk) `Imagens/computer-security/check-p0643.png`

<!-- PDF_PAGE: 644 -->

# PDF p. 644

## Temporary files and shared resources

Use secure temporary file APIs and atomic operations. Verify ownership, restrictive permissions, and freedom from race conditions across process boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 645 -->

# PDF p. 645

## Temporary files and shared resources

Use secure temporary file APIs and atomic operations. Verify ownership, restrictive permissions, and freedom from race conditions across process boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 646 -->

# PDF p. 646

## Temporary files and shared resources

Use secure temporary file APIs and atomic operations. Verify ownership, restrictive permissions, and freedom from race conditions across process boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 647 -->

# PDF p. 647

## Temporary files and shared resources

Use secure temporary file APIs and atomic operations. Verify ownership, restrictive permissions, and freedom from race conditions across process boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 648 -->

# PDF p. 648

11.5 Handling Program Output
The final component of our model of computer programs is the generation of
output as a result of the processing of input and other interactions. This output
might be stored for future use (e.g., in files or a database), be transmitted over a
network connection, or be destined for display to some user. As with program
input, the output data may be classified as binary or textual. Binary data may
encode complex structures, such as requests to an X-Windows display system to
create and manipulate complex graphical interface display components. Or the
data could be complex binary network protocol structures. If representing
textual information, the data will be encoded using some character set and
possibly representing some structured output, such as HTML.
In all cases, it is important from a program security perspective that the output
really does conform to the expected form and interpretation. If directed to a
user, it will be interpreted and displayed by some appropriate program or
device. If this output includes unexpected content, then anomalous behavior
may result, with detrimental effects on the user. A critical issue here is the
assumption of common origin. If a user is interacting with a program, the
assumption is that all output seen was created by, or at least validated by, that
program. However, as the discussion of cross-site scripting (XSS) attacks in
Section 11.2 illustrates, this assumption may not be valid. A program may
accept input from one user, save it, and subsequently display it to another user.
If this input contains content that alters the behavior of the program or device
displaying the data, and the content is not adequately sanitized by the program,
then an attack on the user is possible.
Consider two examples. The first involves simple text-based programs run on
classic time-sharing systems when purely textual terminals, such as the VT100,
were used to interact with the system.64 Such terminals often supported a set of
function keys, which could be programmed to send any desired sequence of
characters when pressed. This programming was implemented by sending a
special escape sequence.65 The terminal would recognize these sequences and,
rather than displaying the characters on the screen, would perform the requested
action. In addition to programming the function keys, other escape sequences
were used to control formatting of the textual output (bold, underline, etc.), to
change the current cursor location, and critically to specify that the current
contents of a function key should be sent, as if the user had just pressed the key.
Together, these capabilities could be used to implement a classic command
injection attack on a user, which was a favorite student prank in previous years.
The attacker would get the victim to display some carefully crafted text on their
terminal. This could be achieved by convincing the victim to run a program,
having it included in an e-mail message, or having it written directly to the
victim’s terminal if the victim permitted this. The displayed text was some

                                  Page 648 of 1641

[Original PDF p. 648 — check-p0648 no Drive](https://drive.google.com/file/d/1bIPsuFzVDmbYJJA2RFDPF7DZOv2w_Zgq/view?usp=drivesdk) `Imagens/computer-security/check-p0648.png`

<!-- PDF_PAGE: 649 -->

# PDF p. 649

innocent message to distract the targeted user, but it also included a number of
escape sequences that programmed a function key to send some selected
command and then the command to send that text as if the programmed
function key had been pressed. If the text was displayed by a program that
subsequently exited, then the text sent from the programmed function key
would be treated as if the targeted user had typed it as their next command.
Hence, the attacker could make the system perform any desired operation the
user was permitted to do. This could include deleting the user’s files or
changing the user’s password. With this simple form of attack, the user would
see the commands and the response being displayed and know it had occurred,
though too late to prevent it. With more subtle combinations of escape
sequences, it was possible to capture and prevent this text from being displayed,
hiding the fact of the attack from direct observation by the user until its
consequences became obvious. A more modern variant of this attack exploits
the capabilities of an insufficiently protected X-terminal display to similarly
hijack and control one or more of the user’s sessions.
The key lesson illustrated by this example concerns the user’s expectations of
the type of output that would be sent to the user’s terminal display. The user
expected the output to be primarily pure text for display. If a program such as a
text editor or mail client used formatted text or the programmable function keys,
then it was trusted not to abuse these capabilities. And indeed, most such
programs encountered by users did indeed respect these conventions. Programs
like a mail client, which displayed data originating from other users, needed to
filter such text to ensure that any escape sequences included in them were
disabled. The issue for users then was to identify other programs that could not
be so trusted and if necessary filter their output to foil any such attack. Another
lesson seen here, and even more so in the subsequent X-terminal variant of this
attack, was to ensure that untrusted sources were not permitted to direct output
to a user’s display. In the case of traditional terminals, this meant disabling the
ability of other users to write messages directly to the user’s display. In the case
of X-terminals, it meant configuring the authentication mechanisms so only
programs run at the user’s command were permitted to access the user’s
display.
The second example is the classic cross-site scripting (XSS) attack using a
guestbook on some Web server. If the guestbook application fails adequately to
check and sanitize any input supplied by one user, then this can be used to
implement an attack on users subsequently viewing these comments. This attack
exploits the assumptions and security models used by Web browsers when
viewing content from a site. Browsers assume all of the content was generated
by that site and is equally trusted. This allows programmable content like
JavaScript to access and manipulate data and metadata, such as cookies,
associated with the site. The issue here is that not all data were generated by, or


                                  Page 649 of 1641

[Original PDF p. 649 — check-p0649 no Drive](https://drive.google.com/file/d/1ZpLXNikchyx-ZEj3UlWYriEzGsE8BCRH/view?usp=drivesdk) `Imagens/computer-security/check-p0649.png`

<!-- PDF_PAGE: 650 -->

# PDF p. 650

under the control of, that site. Rather, the data came from some other, untrusted
user.
Any programs that gather and rely on third-party data have to be responsible for
ensuring that any subsequent use of such data is safe and does not violate the
user’s assumptions. These programs must identify what is permissible output
content and filter any possibly untrusted data to ensure that only valid output is
displayed. The simplest filtering alternative is to remove all HTML markup.
This will certainly make the output safe but can conflict with the desire to allow
some formatting of the output. The alternative is to allow just some safe markup
through. As with input filtering, the focus should be on allowing only what is
safe rather than trying to remove what is dangerous, as the interpretation of
dangerous may well change over time.
Another issue here is that different character sets allow different encodings of
meta characters, which may change the interpretation of what is valid output. If
the display program or device is unaware of the specific encoding used, it might
make a different assumption to the program, possibly subverting the filtering.
Hence, it is important for the program to either explicitly specify encoding
where possible or otherwise ensure that the encoding conforms to the display
expectations. This is the obverse of the issue of input canonicalization, in which
the program ensures that it has a common minimal representation of the input to
validate. In the case of Web output, it is possible for a Web server to specify
explicitly the character set used in the Content-Type HTTP response header.
Unfortunately, this is not specified as often as it should be. If not specified,
browsers will make an assumption about the default character set to use. This
assumption is not clearly codified; therefore, different browsers can and do
make different choices. If Web output is being filtered, the character set should
be specified.
Note that in these examples of security flaws that result from program output,
the target of compromise was not the program generating the output but rather
the program or device used to display the output. It could be argued that this is
not the concern of the programmer, as the program is not subverted. However, if
the program acts as a conduit for attack, the programmer’s reputation will be
tarnished, and users may well be less willing to use the program. In the case of
XSS attacks, a number of well-known sites were implicated in these attacks and
suffered adverse publicity.




                                 Page 650 of 1641

[Original PDF p. 650 — check-p0650 no Drive](https://drive.google.com/file/d/1PVOeMURVTzPfrpbfu0csz9QQ9wkjQX8B/view?usp=drivesdk) `Imagens/computer-security/check-p0650.png`

<!-- PDF_PAGE: 651 -->

# PDF p. 651

11.6 Key Terms, Review
Questions, and Problems
Key Terms
atomic operation
canonicalization
code injection
command injection
cross-site scripting (XSS) attack
defensive programming
environment variable
fuzzing
injection attack
least privilege
memory leak
privilege escalation
race condition
regular expression
secure programming
software quality
software reliability
software security
SQL injection
XSS reflection




                           Page 651 of 1641

[Original PDF p. 651 — check-p0651 no Drive](https://drive.google.com/file/d/1GRyjyR3s1bxXC0tSGiT1QTe4RH3m5PHG/view?usp=drivesdk) `Imagens/computer-security/check-p0651.png`

<!-- PDF_PAGE: 652 -->

# PDF p. 652

## Review Questions

11.1 Define the difference between software quality and reliability and software security.

11.2 Define defensive programming .

11.3 List some possible sources of program input.

11.4 Define an injection attack. List some examples of injection attacks. What are the general circumstances in which injection attacks are found?

11.5 State the similarities and differences between command injection and SQL injection attacks.

11.6 Define a cross-site scripting attack. List an example of such an attack.

11.7 State the main technique used by a defensive programmer to validate assumptions about program input.

11.8 State a problem that can occur with input validation when the Unicode character set is used.

11.9 Define input fuzzing . State where this technique should be used.

11.10 List several software security concerns associated writing safe program code.

11.11 Define race condition . State how it can occur when multiple processes access shared memory.

11.12 Identify several concerns associated with the use of environment variables by shell scripts.

11.13 Define the principle of least privilege.

11.14 Identify several issues associated with the correct creation and use of a lockfile.

11.15 Identify several issues associated with the correct creation and use of a temporary file in a shared directory.

11.16 List some problems that may result from a program sending unvalidated input from one user to another user.

<!-- PDF_PAGE: 653 -->

# PDF p. 653

## Software security review exercises

Review input validation, safe API use, error handling, output encoding, and privilege boundaries in authorized environments.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 654 -->

# PDF p. 654

## Software security review exercises

Review input validation, safe API use, error handling, output encoding, and privilege boundaries in authorized environments.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 655 -->

# PDF p. 655

## Software security review exercises

Review input validation, safe API use, error handling, output encoding, and privilege boundaries in authorized environments.

> Defensive reference note for this physical page.
