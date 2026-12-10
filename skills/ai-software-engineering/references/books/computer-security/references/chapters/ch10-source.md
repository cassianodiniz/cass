# Buffer Overflow

<!-- PDF_PAGE: 542 -->

# PDF p. 542

Chapter 10 Buffer Overflow
10.1 Stack Overflows
      Buffer Overflow Basics
      Stack Buffer Overflows
      Shellcode
10.2 Defending against Buffer Overflows
      Compile-Time Defenses
      Run-Time Defenses
10.3 Other Forms of Overflow Attacks
      Replacement Stack Frame
      Return to System Call
      Heap Overflows
      Global Data Area Overflows
      Other Types of Overflows
10.4 Key Terms, Review Questions, and Problems


Learning Objectives

After studying this chapter, you should be able to:

   •   Define what a buffer overflow is and list possible consequences.
   •   Describe how a stack buffer overflow works in detail.
   •   Define shellcode and describe its use in a buffer overflow attack.
   •   List various defenses against buffer overflow attacks.
   •   List a range of other types of buffer overflow attacks.


In this chapter, we turn our attention specifically to buffer overflow attacks.
This type of attack is one of the most common attacks seen and results from
careless programming in applications. The vulnerability advisories from
organizations such as CERT or SANS continue to include a significant
number of buffer overflow or heap overflow exploits, including a number of
serious, remotely exploitable vulnerabilities. Similarly, the highest ranked
item by far in the CWE Top 25 Most Dangerous Software Weaknesses list is
“Out-of-bounds Write,” which is a classic buffer overflow [CWE22]. These
can result in exploits to both operating systems and common applications
and still comprise the majority of exploits in widely deployed exploit toolkits
[VEEN12]. Yet this type of attack has been known since it was first widely
used by the Morris Internet Worm in 1988, and techniques for preventing its
occurrence are well-known and documented. Table 10.1 provides a brief

                              Page 542 of 1641

[Original PDF p. 542 — check-p0542 no Drive](https://drive.google.com/file/d/1_UbwE80s5Bm4nY3EHzH4FDL0uT83tc0b/view?usp=drivesdk) `Imagens/computer-security/check-p0542.png`

<!-- PDF_PAGE: 543 -->

# PDF p. 543

history of some of the more notable incidents in the history of buffer
 overflow exploits. Unfortunately, due to a legacy of buggy code in widely
 deployed operating systems and applications, a failure to patch and update
 many systems, and continuing careless programming practices by
 programmers, it is still a major source of concern to security practitioners.
 This chapter focuses on how a buffer overflow occurs and what methods can
 be used to prevent or detect its occurrence.




 Table 10.1 A Brief History of Some Buffer Overflow Attacks




1988   The Morris Internet Worm used a buffer overflow exploit in “fingerd” as
       one of its attack mechanisms.

1995   A buffer overflow in NCSA httpd 1.3 is discovered and published on the
       Bugtraq mailing list by Thomas Lopatic.

1996   Aleph One publishes “Smashing the Stack for Fun and Profit”
       in Phrack magazine, giving a step-by-step introduction to exploiting
       stack-based buffer overflow vulnerabilities.

2001   The Code Red worm exploits a buffer overflow in Microsoft IIS 5.0.

       The Slammer worm exploits a buffer overflow in Microsoft SQL Server
2003
       2000.

2004   The Sasser worm exploits a buffer overflow in Microsoft Windows
       2000/XP Local Security Authority Subsystem Service (LSASS).




                              Page 543 of 1641

[Original PDF p. 543 — check-p0543 no Drive](https://drive.google.com/file/d/11GqcOGuPB4FReJ64H6dsTN8K1seMR-ms/view?usp=drivesdk) `Imagens/computer-security/check-p0543.png`

<!-- PDF_PAGE: 544 -->

# PDF p. 544

We begin with an introduction to the basics of buffer overflow. Then, we present details of the classic stack buffer overflow. This includes a discussion of how functions store their local variables on the stack and the consequence of attempting to store more data in them than there is space available. We continue with an overview of the purpose and design of shellcode, which is the custom code injected by an attacker and to which control is transferred as a result of the buffer overflow.

Next, we consider ways of defending against buffer overflow attacks. We start with the obvious approach of preventing them by not writing code that is vulnerable to buffer overflows in the first place. However, given the large existing body of buggy code, we also need to consider hardware and software mechanisms that can detect and thwart buffer overflow attacks. These include mechanisms to protect executable address space, techniques to detect stack modifications, and approaches that randomize the address space layout to hinder successful execution of these attacks.

Finally, we will briefly survey some of the other overflow techniques, including return to system call and heap overflows, and mention defenses against these.

<!-- PDF_PAGE: 545 -->

# PDF p. 545

10.1 Stack Overflows
Buffer Overflow Basics
A buffer overflow, also known as a buffer overrun or buffer overwrite, is
defined in NISTIR 7298 (Glossary of Key Information Security Terms, July
2019) as follows:



Buffer Overrun: A condition at an interface under which more input can
be placed into a buffer or data holding area than the capacity allocated,
overwriting other information. Adversaries exploit such a condition to
crash a system or to insert specially crafted code that allows them to
gain control of the system.

A buffer overflow can occur as a result of a programming error when a process
attempts to store data beyond the limits of a fixed-sized buffer and consequently
overwrites adjacent memory locations. These locations can hold other program
variables or parameters or program control flow data such as return addresses
and pointers to previous stack frames. The buffer, which is used by the program
to store data, can be located on the stack, in the heap, or in the data section of
the process. The consequences of this error include corruption of data used by
the program, unexpected transfer of control in the program, possible memory
access violations, and very likely eventual program termination. When done
deliberately as part of an attack on a system, the transfer of control can be to
code of the attacker’s choosing, resulting in the ability to execute arbitrary code
with the privileges of the attacked process.

To illustrate the basic operation of a buffer overflow, consider the C main
function given in Figure 10.1a. This contains three variables (valid, str1,
and str2),41 whose values will typically be saved in adjacent memory
locations. The order and location of these will depend on the type of variable
(local or global), the language and compiler used, and the target machine
architecture. However, for the purpose of this example, we will assume they are
saved in consecutive memory locations, from highest to lowest, as shown in
Figure 10.2.42 This will typically be the case for local variables in a C function

                                 Page 545 of 1641

[Original PDF p. 545 — check-p0545 no Drive](https://drive.google.com/file/d/1bORLPPHLCZDuoXbY8qNs_je01ahBhvxW/view?usp=drivesdk) `Imagens/computer-security/check-p0545.png`

<!-- PDF_PAGE: 546 -->

# PDF p. 546

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 547 -->

# PDF p. 547

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 548 -->

# PDF p. 548

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 549 -->

# PDF p. 549

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 550 -->

# PDF p. 550

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 551 -->

# PDF p. 551

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 552 -->

# PDF p. 552

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 553 -->

# PDF p. 553

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 554 -->

# PDF p. 554

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 555 -->

# PDF p. 555

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 556 -->

# PDF p. 556

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 557 -->

# PDF p. 557

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 558 -->

# PDF p. 558

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 559 -->

# PDF p. 559

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 560 -->

# PDF p. 560

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 561 -->

# PDF p. 561

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 562 -->

# PDF p. 562

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 563 -->

# PDF p. 563

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 564 -->

# PDF p. 564

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 565 -->

# PDF p. 565

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 566 -->

# PDF p. 566

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 567 -->

# PDF p. 567

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 568 -->

# PDF p. 568

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 569 -->

# PDF p. 569

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 570 -->

# PDF p. 570

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 571 -->

# PDF p. 571

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 572 -->

# PDF p. 572

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 573 -->

# PDF p. 573

## Buffer overflow mechanisms

Bound reads and writes, prefer memory-safe implementations, and enable compiler and operating system mitigations. Validate expected rejection and safe failure without constructing an exploit. The defenses are discussed from physical page 574.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 574 -->

# PDF p. 574

## 10.2 Defending Against Buffer Overflows

We have seen that finding and exploiting a stack buffer overflow is not that difficult. The large number of exploits over the previous few decades clearly illustrates this. There is consequently a need to defend systems against such attacks by either preventing them or at least detecting and aborting them. This section discusses possible approaches to implementing such protections. These can be broadly classified into two categories:

- Compile-time defenses, which aim to harden programs to resist attacks in new programs.
- Run-time defenses, which aim to detect and abort attacks in existing programs.

While suitable defenses have been known for a couple of decades, the very large existing base of vulnerable software and systems hinders their deployment. Hence the interest in run-time defenses, which can be deployed as operating systems and updates and can provide some protection for existing vulnerable programs. Most of these techniques are mentioned in [LHEE03].

<!-- PDF_PAGE: 575 -->

# PDF p. 575

Compile-Time Defenses
Compile-time defenses aim to prevent or detect buffer overflows by
instrumenting programs when they are compiled. The possibilities for doing this
range from choosing a high-level language that does not permit buffer
overflows to encouraging safe coding standards, using safe standard libraries, or
including additional code to detect corruption of the stack frame.
Choice of Programming Language

One possibility, as noted earlier, is to write the program using a modern high-
level programming language, one that has a strong notion of variable types and
what constitutes permissible operations on them. Such languages are not
vulnerable to buffer overflow attacks because their compilers include additional
code to enforce range checks automatically, removing the need for the
programmer to explicitly code them. The flexibility and safety provided by
these languages does come at a cost in resource use, both at compile time and
also in additional code that must executed at run time to impose checks such as
that on buffer limits. These disadvantages are much less significant than they
used to be, due to the rapid increase in processor performance. Increasingly,
programs are being written in these languages and hence should be immune to
buffer overflows in their code (though if they use existing system libraries or
run-time execution environments written in less safe languages, they may still
be vulnerable). As we also noted, the distance from the underlying machine
language and architecture also means that access to some instructions and
hardware resources is lost. This limits these languages’ usefulness in writing
code, such as device drivers, that must interact with such resources. For these
reasons, there is still likely to be at least some code written in less safe
languages such as C.
Safe Coding Techniques

If languages such as C are being used, then programmers need to be aware that
their ability to manipulate pointer addresses and access memory directly comes
at a cost. It has been noted that C was designed as a systems programming
language, running on systems that were vastly smaller and more constrained
than those we now use. This meant C’s designers placed much more emphasis
on space efficiency and performance considerations than on type safety. They
assumed that programmers would exercise due care in writing code using these
languages and take responsibility for ensuring the safe use of all data structures
and variables.
Unfortunately, as several decades of experience has shown, this has not been the
case. This may be seen in the large legacy body of potentially unsafe code in the


                                 Page 575 of 1641

[Original PDF p. 575 — check-p0575 no Drive](https://drive.google.com/file/d/1lArU8EFDgiQDOnja1wMrWl6wgMwE76jg/view?usp=drivesdk) `Imagens/computer-security/check-p0575.png`

<!-- PDF_PAGE: 576 -->

# PDF p. 576

Linux, UNIX, and Windows operating systems and applications, some of which
is potentially vulnerable to buffer overflows.
In order to harden these systems, the programmer needs to inspect the code and
rewrite any unsafe coding constructs in a safe manner. Given the rapid uptake of
buffer overflow exploits, this process has begun in some cases. A good example
is the OpenBSD project, which produces a free, multiplatform 4.4BSD-based
UNIX-like operating system. Among other technology changes, programmers
have undertaken an extensive audit of the existing code base, including the
operating system, standard libraries, and common utilities. This has resulted in
what is widely regarded as one of the safest operating systems in widespread
use. The OpenBSD project slogan since 2016 claimed, “Only two remote holes
in the default install, in a heck of a long time!” This is a clearly enviable record.
Microsoft programmers have also undertaken a major project in reviewing their
code base, partly in response to continuing bad publicity over the number of
vulnerabilities, including many buffer overflow issues, that have been found in
their operating systems and applications code. This has clearly been a difficult
process, though they claim that Vista and later Windows operating systems
benefit greatly from this process.
With regard to programmers working on code for their own programs, the
discipline required to ensure that buffer overflows are not allowed to occur is a
subset of the various safe programming techniques we will discuss in Chapter
11. Specifically, it means a mindset that codes not only for normal successful
execution, or for the expected, but is also constantly aware of how things might
go wrong and codes for graceful failure, always doing something sensible when
the unexpected occurs. More specifically, in the case of preventing buffer
overflows, it means always ensuring that any code that writes to a buffer must
first check to ensure that sufficient space is available. While the preceding
examples in this chapter have emphasized issues with standard library routines
such as gets() and with the input and manipulation of string data, the
problem is not confined to these cases. It is quite possible to write explicit code
to move values in an unsafe manner. Figure 10.10a shows an example of an
unsafe byte copy function. This code copies len bytes out of the from array
into the to array starting at position pos and returning the end position.
Unfortunately, this function is given no information about the actual size of the
destination buffer to and hence is unable to ensure that an overflow does not
occur. In this case, the calling code should ensure that the value of size+len
is not larger than the size of the to array. This also illustrates that the input is
not necessarily a string; it could just as easily be binary data, just carelessly
manipulated. Figure 10.10b shows an example of an unsafe byte input function.
It reads the length of binary data expected and then reads that number of bytes
into the destination buffer. Again, the problem is that this code is not given any
information about the size of the buffer and, hence, is unable to check for
possible overflow. These examples emphasize both the need to always verify
                                  Page 576 of 1641

[Original PDF p. 576 — check-p0576 no Drive](https://drive.google.com/file/d/1E1rUlIe2p60eRN3Fp7rf6xhGOiKMv20m/view?usp=drivesdk) `Imagens/computer-security/check-p0576.png`

<!-- PDF_PAGE: 577 -->

# PDF p. 577

the amount of space being used and the fact that problems can occur both with
plain C code and from calling standard library routines. A further complexity
with C is caused by array and pointer notations being almost equivalent, but
with slightly different nuances in use. In particular, the use of pointer arithmetic
and subsequent dereferencing can result in access beyond the allocated variable
space but in a less obvious manner. Considerable care is needed in coding such
constructs.
Figure 10.10 Examples of Unsafe C Code



int copy_buf(char *to, int pos, char *from, int len)
{
      int i;
      for (i=0; i<len; i++) {
            to[pos] = from[i];
            pos++;
       }
      return pos;
}


(a) Unsafe byte copy



short read_chunk(FILE fil, char *to)
{    short len;
     fread(&len, 2, 1, fil);                 /* read length of binary data */
     fread(to, 1, len, fil);                 /* read len bytes of binary data
     return len;
}

(b) Unsafe byte input


Language Extensions and Use of Safe Libraries

Given the problems that can occur in C with unsafe array and pointer
references, there have been a number of proposals to augment compilers to
automatically insert range checks on such references. While this is fairly easy
for statically allocated arrays, handling dynamically allocated memory is more
problematic because the size information is not available at compile time.
Handling this requires an extension to the semantics of a pointer to include
bounds information and the use of library routines to ensure that these values
are set correctly. Several such approaches are listed in [LHEE03]. However,
there is generally a performance penalty with the use of such techniques that

                                  Page 577 of 1641

### Original PDF monospaced lines

```text
      pos++;
 }
```

```text
short read_chunk(FILE fil, char *to)
{    short len;
     fread(&len, 2, 1, fil);            /* read length of binary data */
     fread(to, 1, len, fil);            /* read len bytes of binary data
     return len;
}
```

[Original PDF p. 577 — check-p0577 no Drive](https://drive.google.com/file/d/184vY8GMvL6FNWiWQbi_LKo8X_7_uFRBQ/view?usp=drivesdk) `Imagens/computer-security/check-p0577.png`

<!-- PDF_PAGE: 578 -->

# PDF p. 578

may or may not be acceptable. These techniques also require all programs and
libraries that require these safety features to be recompiled with the modified
compiler. While this can be feasible for a new release of an operating system
and its associated utilities, there will still likely be problems with third-party
applications.
A common concern with C comes from the use of unsafe standard library
routines, especially some of the string manipulation routines. One approach to
improving the safety of systems has been to replace these with safer variants.
This can include the provision of new functions, such as strlcpy() in the
BSD family of systems, including OpenBSD. Using these requires rewriting the
source to conform to the new safer semantics. Alternatively, it involves
replacement of the standard string library with a safer variant. Libsafe is a well-
known example of this. It implements the standard semantics but includes
additional checks to ensure that the copy operations do not extend beyond the
local variable space in the stack frame. So while it cannot prevent corruption of
adjacent local variables, it can prevent any modification of the old stack frame
and return address values and thus prevent the classic stack buffer overflow
types of attack we examined previously. This library is implemented as a
dynamic library, arranged to load before the existing standard libraries, and can
thus provide protection for existing programs without requiring them to be
recompiled, provided they dynamically access the standard library routines (as
most programs do). The modified library code has been found to typically be at
least as efficient as the standard libraries, and thus its use is an easy way of
protecting existing programs against some forms of buffer overflow attacks.
Stack Protection Mechanisms

An effective method for protecting programs against classic stack overflow
attacks is to instrument the function entry and exit code to set up and then check
its stack frame for any evidence of corruption. If any modification is found, the
program is aborted rather than allowing the attack to proceed. There are several
approaches to providing this protection, which we will discuss next.
Stackguard is one of the best known protection mechanisms. It is a GCC
compiler extension that inserts additional function entry and exit code. The
added function entry code writes a canary52 value below the old frame pointer
address, before the allocation of space for local variables. The added function
exit code checks that the canary value has not changed before continuing with
the usual function exit operations of restoring the old frame pointer and
transferring control back to the return address. Any attempt at a classic stack
buffer overflow would have to alter this value in order to change the old frame
pointer and return addresses and would thus be detected, resulting in the
program being aborted. For this defense to function successfully, it is critical
that the canary value be unpredictable, and it should be different on different

                                  Page 578 of 1641

[Original PDF p. 578 — check-p0578 no Drive](https://drive.google.com/file/d/1sHP8Uyi-Si0MDn_KqDvoMqOTTMiFnqMG/view?usp=drivesdk) `Imagens/computer-security/check-p0578.png`

<!-- PDF_PAGE: 579 -->

# PDF p. 579

systems. If this were not the case, the attacker would simply ensure that the
shellcode included the correct canary value in the required location. Typically, a
random value is chosen as the canary value on process creation and saved as
part of the process’s state. The code added to the function entry and exit then
use this value.
There are some issues with using this approach. First, it requires that all
programs needing protection be recompiled. Second, because the structure of
the stack frame has changed, it can cause problems with programs such as
debuggers, which analyze stack frames. However, the canary technique has
been used to recompile entire BSD and Linux distributions and provide them
with a high level of resistance to stack overflow attacks. Similar functionality is
available for Windows programs by compiling them using Microsoft’s /GS
Visual C++ compiler option.
Another variant to protect the stack frame is used by Stackshield and Return
Address Defender (RAD). These are also GCC extensions that include
additional function entry and exit code. These extensions do not alter the
structure of the stack frame. Instead, on function entry the added code writes a
copy of the return address to a safe region of memory that would be very
difficult to corrupt. On function exit, the added code checks the return address
in the stack frame against the saved copy and, if any change is found, aborts the
program. Because the format of the stack frame is unchanged, these extensions
are compatible with unmodified debuggers. Again, programs must be
recompiled to take advantage of these extensions.




                                  Page 579 of 1641

[Original PDF p. 579 — check-p0579 no Drive](https://drive.google.com/file/d/1JrZ0CRatisyXfbl9yheUm2Z-RKOlyfAI/view?usp=drivesdk) `Imagens/computer-security/check-p0579.png`

<!-- PDF_PAGE: 580 -->

# PDF p. 580

## Run-Time Defenses

As has been noted, most of the compile-time approaches require recompilation of existing programs. Hence, there is interest in run-time defenses that can be deployed as operating systems updates to provide some protection for existing vulnerable programs. These defenses involve changes to the memory management of the virtual address space of processes. These changes act to either alter the properties of regions of memory or to make predicting the location of targeted buffers sufficiently difficult to thwart many types of attacks.

## Executable Address Space Protection

Many of the buffer overflow attacks, such as the stack overflow examples in this chapter, involve copying machine code into the targeted buffer and then transferring execution to it. A possible defense is to block the execution of code on the stack on the assumption that executable code should only be found elsewhere in the process's address space.

To support this feature efficiently requires support from the processor's memory management unit (MMU) to tag pages of virtual memory as being nonexecutable . Some processors, such as the SPARC used by Solaris, have had support for this for some time. Enabling its use in Solaris requires a simple kernel parameter change. Other processors, such as the x86 family, did not have this support until the 2004 addition of the no-execute bit in its MMU. Extensions have been made available to Linux, BSD, and other UNIX-style systems to support the use of this feature. Some are also capable of protecting the heap as well as the stack, which is also the target of attacks, as we will discuss in Section 10.3. Support for enabling no-execute protection has also been included in Windows systems since XP SP2.

Making the stack (and heap) nonexecutable provides a high degree of protection against many types of buffer overflow attacks for existing programs; hence, the inclusion of this practice is standard in a number of recent operating systems releases. However, one issue is support for programs that do need to place executable code on the stack. This can occur, for example, in just-in-time compilers, such as is used in the Java Runtime system. Executable code on the stack is also used to implement nested functions in C (a GCC extension) and also Linux signal handlers. Special provisions are needed to support these requirements. Nonetheless, this is regarded as one of the best methods for protecting existing programs and hardening systems against some attacks.

## Address Space Randomization

Another run-time technique that can be used to thwart attacks involves manipulation of the location of key data structures in a process's address space.

<!-- PDF_PAGE: 581 -->

# PDF p. 581

In particular, recall that in order to implement the classic stack overflow attack,
the attacker needs to be able to predict the approximate location of the targeted
buffer. The attacker uses this predicted address to determine a suitable return
address to use in the attack to transfer control to the shellcode. One technique to
greatly increase the difficulty of this prediction is to change the address at
which the stack is located in a random manner for each process. The range of
addresses available on modern processors is large (32 bits), and most programs
only need a small fraction of that. Therefore, moving the stack memory region
around by a megabyte or so has minimal impact on most programs but makes
predicting the targeted buffer’s address almost impossible. This amount of
variation is also much larger than the size of most vulnerable buffers, so there is
no chance of having a large enough NOP sled to handle this range of addresses.
Again, this provides a degree of protection for existing programs, and while it
cannot stop the attack from proceeding, the program will almost certainly abort
due to an invalid memory reference. This defense can be bypassed if the
attacker is able to try a large number of attempted exploits on a vulnerable
program, each with different guesses for the buffer location.
Related to this approach is the use of random dynamic memory allocation (for
malloc() and related library routines). As we will discuss in Section 10.3,
there is a class of heap buffer overflow attacks that exploit the expected
proximity of successive memory allocations, or indeed the arrangement of the
heap management data structures. Randomizing the allocation of memory on
the heap makes the possibility of predicting the address of targeted buffers
extremely difficult, thus thwarting the successful execution of some heap
overflow attacks.
Another target of attack is the location of standard library routines. In an
attempt to bypass protections such as nonexecutable stacks, some buffer
overflow variants exploit existing code in standard libraries. These are typically
loaded at the same address by the same program. To counter this form of attack,
we can use a security extension that randomizes the order of loading standard
libraries by a program and their virtual memory address locations. This makes
the address of any specific function sufficiently unpredictable as to render the
chance of a given attack correctly predicting its address very low.
The OpenBSD system includes versions of all of these extensions in its
technological support for a secure system.




Guard Pages


                                 Page 581 of 1641

[Original PDF p. 581 — check-p0581 no Drive](https://drive.google.com/file/d/15uQigPah6541H6cerpDaYlH2pelMcqsc/view?usp=drivesdk) `Imagens/computer-security/check-p0581.png`

<!-- PDF_PAGE: 582 -->

# PDF p. 582

Guard Pages A final runtime technique that can be used places guard pages between critical regions of memory in a process's address space. Again, this exploits the fact that a process has much more virtual memory available than it typically needs. Gaps are placed between the ranges of addresses used for each of the components of the address space, as was illustrated in Figure 10.4. These gaps, or guard pages, are flagged in the MMU as illegal addresses, and any attempt to access them results in the process being aborted. This can prevent buffer overflow attacks, typically of global data, which attempt to overwrite adjacent regions in the process's address space, such as the global offset table, as we will discuss in Section 10.3.

A further extension places guard pages between stack frames or between different allocations on the heap. This can provide further protection against stack and heap overflow attacks, but at a cost in execution time supporting the large number of page mappings necessary.

<!-- PDF_PAGE: 583 -->

# PDF p. 583

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 584 -->

# PDF p. 584

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 585 -->

# PDF p. 585

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 586 -->

# PDF p. 586

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 587 -->

# PDF p. 587

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 588 -->

# PDF p. 588

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 589 -->

# PDF p. 589

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 590 -->

# PDF p. 590

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 591 -->

# PDF p. 591

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 592 -->

# PDF p. 592

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 593 -->

# PDF p. 593

## Memory corruption classes

Apply memory safety and allocation-lifetime checks to stack, heap, and global data handling. Verify compiler hardening and runtime mitigations and resolve unsafe buffer and pointer operations.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 594 -->

# PDF p. 594

10.4 Key Terms, Review
Questions, and Problems
Key Terms
address space
buffer
buffer overflow
buffer overrun
guard page
heap
heap overflow
library function
memory management
nonexecutable memory
no-execute
NOP sled
off-by-one
position independent
shell
shellcode
stack buffer overflow
stack frame
stack smashing




                        Page 594 of 1641

[Original PDF p. 594 — check-p0594 no Drive](https://drive.google.com/file/d/1iaZL7cWghWBTcGjQUoE9jQt2eA4drWAC/view?usp=drivesdk) `Imagens/computer-security/check-p0594.png`

<!-- PDF_PAGE: 595 -->

# PDF p. 595

## Buffer overflow review exercises

Review bounds validation, unsafe APIs, initialization, and compiler settings. Use safe code review and defensive regression tests to validate fixes.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 596 -->

# PDF p. 596

## Buffer overflow review exercises

Review bounds validation, unsafe APIs, initialization, and compiler settings. Use safe code review and defensive regression tests to validate fixes.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 597 -->

# PDF p. 597

## Buffer overflow review exercises

Review bounds validation, unsafe APIs, initialization, and compiler settings. Use safe code review and defensive regression tests to validate fixes.

> Defensive reference note for this physical page.
