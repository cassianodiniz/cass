# Malicious Software

<!-- PDF_PAGE: 293 -->

# PDF p. 293

## Chapter 6 Malicious Software

- 6.1 Types of Malicious Software (Malware)
1. A Broad Classification of Malware
2. Attack Kits
3. Attack Sources
- 6.2 Advanced Persistent Threat
- 6.3 Propagation-Infected Content-Viruses
1. The Nature of Viruses
2. Macro and Scripting Viruses
3. Viruses Classification
- 6.4 Propagation-Vulnerability Exploit-Worms
1. Target Discovery
2. Worm Propagation Model
3. The Morris Worm
4. A Brief History of Worm Attacks
5. State of Worm Technology
6. Mobile Code
7. Mobile Phone Worms
8. Client-Side Vulnerabilities and Drive-by-Downloads
9. Clickjacking
- 6.5 Propagation-Social Engineering-Spam E-Mail, Trojans
1. Spam (Unsolicited Bulk) E-Mail
2. Trojan Horses
3. Mobile Phone Trojans
- 6.6 Payload-System Corruption
1. Data Destruction and Ransomware
2. Real-World Damage
3. Logic Bomb
- 6.7 Payload-Attack Agent-Zombie, Bots
1. Uses of Bots
2. Remote Control Facility

<!-- PDF_PAGE: 294 -->

# PDF p. 294

• 6.8 Payload—Information Theft—Keyloggers, Phishing, Spyware


    1. Credential Theft, Keyloggers, and Spyware
    2. Phishing and Identity Theft
    3. Reconnaissance, Espionage, and Data Exfiltration

• 6.9 Payload—Stealthing—Backdoors, Rootkits


    1.   Backdoor
    2.   Rootkit
    3.   Kernel Mode Rootkits
    4.   Virtual Machine and Other External Rootkits

• 6.10 Countermeasures


    1.   Malware Countermeasure Approaches
    2.   Host-Based Scanners and Signature-Based Anti-Virus
    3.   Perimeter Scanning Approaches
    4.   Distributed Intelligence Gathering Approaches

•   6.11 Key Terms, Review Questions, and Problems

Learning Objectives
After studying this chapter, you should be able to:

    •    Describe three broad mechanisms malware uses to propagate.
    •    Understand the basic operation of viruses, worms, and Trojans.
    •    Describe four broad categories of malware payloads.
    •    Understand the different threats posed by bots, spyware, and rootkits.
    •    Describe some malware countermeasure elements.
    •    Describe three locations for malware detection mechanisms.

Malicious software, or malware, arguably constitutes one of the most significant categories
of threats to computer systems. NIST SP 800-83 (Guide to Malware Incident Prevention and
Handling for Desktops and Laptops, July 2013) defines malware as “a program that is
inserted into a system, usually covertly, with the intent of compromising the confidentiality,
integrity, or availability of the victim’s data, applications, or operating system or otherwise
annoying or disrupting the victim.” Hence, we are concerned with the threat malware poses to
application programs, to utility programs such as editors and compilers, and to kernel-level
programs. We are also concerned with its use on compromised or malicious websites and
servers, or in specially crafted spam e-mails or other messages, which aim to trick users into
revealing sensitive personal information.

This chapter examines the wide spectrum of malware threats and countermeasures. We begin
with a survey of various types of malware and offer a broad classification based first on the
means malware uses to spread or propagate and then on the variety of actions or payloads
used once the malware has reached a target. Propagation mechanisms include those used by
                                        Page 294 of 1641

[Original PDF p. 294 — check-p0294 no Drive](https://drive.google.com/file/d/1hoFCVN1rbzWAJC9389x3zO0Z7umZSMrn/view?usp=drivesdk) `Imagens/computer-security/check-p0294.png`

<!-- PDF_PAGE: 295 -->

# PDF p. 295

viruses, worms, and Trojans. Payloads include system corruption, bots, phishing, spyware,
and rootkits. The discussion concludes with a review of countermeasure approaches.sss




                                     Page 295 of 1641

[Original PDF p. 295 — check-p0295 no Drive](https://drive.google.com/file/d/1PyJX409K-OiowWzpbypSf6zLhnTDFcP2/view?usp=drivesdk) `Imagens/computer-security/check-p0295.png`

<!-- PDF_PAGE: 296 -->

# PDF p. 296

## Chapter 6

## Malicious Software

- 6.1 Types of Malicious Software (Malware)
1. A Broad Classification of Malware
2. Attack Kits
3. Attack Sources
- 6.2 Advanced Persistent Threat
- 6.3 Propagation-Infected Content-Viruses
1. The Nature of Viruses
2. Macro and Scripting Viruses
3. Viruses Classification
- 6.4 Propagation-Vulnerability Exploit-Worms
1. Target Discovery
2. Worm Propagation Model
3. The Morris Worm
4. A Brief History of Worm Attacks
5. State of Worm Technology
6. Mobile Code
7. Mobile Phone Worms
8. Client-Side Vulnerabilities and Drive-by-Downloads
9. Clickjacking
- 6.5 Propagation-Social Engineering-Spam E-Mail, Trojans
1. Spam (Unsolicited Bulk) E-Mail
2. Trojan Horses
3. Mobile Phone Trojans
- 6.6 Payload-System Corruption
1. Data Destruction and Ransomware
2. Real-World Damage
3. Logic Bomb
- 6.7 Payload-Attack Agent-Zombie, Bots

<!-- PDF_PAGE: 297 -->

# PDF p. 297

1. Uses of Bots
   2. Remote Control Facility

• 6.8 Payload—Information Theft—Keyloggers, Phishing, Spyware


   1. Credential Theft, Keyloggers, and Spyware
   2. Phishing and Identity Theft
   3. Reconnaissance, Espionage, and Data Exfiltration

• 6.9 Payload—Stealthing—Backdoors, Rootkits


   1. Backdoor
   2. Rootkit
   3. Kernel Mode Rootkits
   4. Virtual Machine and Other External Rootkits

• 6.10 Countermeasures


   1. Malware Countermeasure Approaches
   2. Host-Based Scanners and Signature-Based Anti-Virus
   3. Perimeter Scanning Approaches
   4. Distributed Intelligence Gathering Approaches

• 6.11 Key Terms, Review Questions, and Problems

Learning Objectives
After studying this chapter, you should be able to:

   •   Describe three broad mechanisms malware uses to propagate.
   •   Understand the basic operation of viruses, worms, and Trojans.
   •   Describe four broad categories of malware payloads.
   •   Understand the different threats posed by bots, spyware, and rootkits.
   •   Describe some malware countermeasure elements.
   •   Describe three locations for malware detection mechanisms.

Malicious software, or malware, arguably constitutes one of the most
significant categories of threats to computer systems. NIST SP 800-83 (Guide to
Malware Incident Prevention and Handling for Desktops and Laptops, July
2013) defines malware as “a program that is inserted into a system, usually
covertly, with the intent of compromising the confidentiality, integrity, or
availability of the victim’s data, applications, or operating system or otherwise
annoying or disrupting the victim.” Hence, we are concerned with the threat

                                      Page 297 of 1641

[Original PDF p. 297 — check-p0297 no Drive](https://drive.google.com/file/d/185Rda21Spwslaj7NTunR5CXCSELM4AxK/view?usp=drivesdk) `Imagens/computer-security/check-p0297.png`

<!-- PDF_PAGE: 298 -->

# PDF p. 298

malware poses to application programs, to utility programs such as editors and
compilers, and to kernel-level programs. We are also concerned with its use on
compromised or malicious websites and servers, or in specially crafted spam e-
mails or other messages, which aim to trick users into revealing sensitive
personal information.

This chapter examines the wide spectrum of malware threats and
countermeasures. We begin with a survey of various types of malware and offer
a broad classification based first on the means malware uses to spread or
propagate and then on the variety of actions or payloads used once the malware
has reached a target. Propagation mechanisms include those used by viruses,
worms, and Trojans. Payloads include system corruption, bots, phishing,
spyware, and rootkits. The discussion concludes with a review of
countermeasure approaches.




                                Page 298 of 1641

[Original PDF p. 298 — check-p0298 no Drive](https://drive.google.com/file/d/1yZadlTzf7tfPyF8loh0l_cMV6ynJfvJN/view?usp=drivesdk) `Imagens/computer-security/check-p0298.png`

<!-- PDF_PAGE: 299 -->

# PDF p. 299

## 6.1 Types of Malicious Software (Malware)

The terminology in this area presents problems because of a lack of universal agreement on all of the terms and because some of the categories overlap. Table 6.1 is a useful guide to some of the terms in use.

Table 6.1 Terminology for Malicious Software (Malware)

| Name                             | Description                                                                                                                                                                                                                                             |
|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Advanced Persistent Threat (APT) | Cybercrime directed at business and political targets, using a wide variety of intrusion technologies and malware, applied persistently and effectively to specific targets over an extended period, often attributed to state-sponsored organizations. |
| Adware                           | Advertising that is integrated into software. It can result in pop- up ads or redirection of a browser to a commercial site.                                                                                                                            |
| Attack kit                       | Set of tools for generating new malware automatically using a variety of supplied propagation and payload mechanisms.                                                                                                                                   |
| Auto-rooter                      | Malicious hacker tools used to break into new machines remotely.                                                                                                                                                                                        |
| Backdoor (trapdoor)              | Any mechanism that bypasses a normal security check; it may allow unauthorized access to functionality in a program or onto a compromised system.                                                                                                       |
| Downloaders                      | Code that installs other items on a machine that is under attack. It is normally included in the malware code first inserted onto a compromised system to then import a larger malware package.                                                         |
| Drive-by-download                | An attack using code on a compromised website that exploits a browser vulnerability to attack a client system when the site is viewed.                                                                                                                  |
| Exploits                         | Code specific to a single vulnerability or set of vulnerabilities.                                                                                                                                                                                      |
| Flooders (DoS client)            | Used to generate a large volume of data to attack networked computer systems by carrying out some form of denial-of-service (DoS) attack.                                                                                                               |
| Keyloggers                       | Captures keystrokes on a compromised system.                                                                                                                                                                                                            |
| Logic bomb                       | Code inserted into malware by an intruder. A logic bomb lies dormant until a predefined condition is met; the code then triggers some payload.                                                                                                          |
| Macro virus                      | A type of virus that uses macro or scripting code, typically embedded in a document or document template and triggered when the document is viewed or edited, to run and replicate itself into other such documents.                                    |
| Mobile code                      | Software (e.g., script and macro) that can be shipped unchanged to a heterogeneous collection of platforms and executed with identical semantics.                                                                                                       |
| Rootkit                          | Set of hacker tools used after an attacker has broken into a computer system and gained root-level access.                                                                                                                                              |
| Spammer programs                 | Used to send large volumes of unwanted e-mail.                                                                                                                                                                                                          |
| Spyware                          | Software that collects information from a computer and transmits it to another system by monitoring keystrokes, screen data, and/or                                                                                                                     |

[Original PDF p. 299 — check-p0299 no Drive](https://drive.google.com/file/d/1v8GxZhf_1xkKEgkbRMih7BdS_c4Po9RW/view?usp=drivesdk) `Imagens/computer-security/check-p0299.png`

<!-- PDF_PAGE: 300 -->

# PDF p. 300

|              | network traffic, or by scanning files on the system for sensitive information.                                                                                                                                                            |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Trojan horse | A computer program that appears to have a useful function but also has a hidden and potentially malicious function that evades security mechanisms, sometimes by exploiting legitimate authorizations of a system entity that invokes it. |
| Virus        | Malware that, when executed, tries to replicate itself into other executable machine or script code; when it succeeds, the code is said to be infected. When the infected code is executed, the virus also executes.                      |
| Worm         | A computer program that can run independently and can propagate a complete working version of itself onto other                                                                                                                           |
| Logic bomb   | Code inserted into malware by an intruder. A logic bomb lies d                                                                                                                                                                            |

<!-- PDF_PAGE: 301 -->

# PDF p. 301

## A Broad Classification of Malware

A number of authors attempt to classify malware, as shown in the survey and proposal of [HANS04]. Although a range of aspects can be used, one useful approach classifies malware into two broad categories, based first on how it spreads or propagates to reach the desired targets, then on the actions or payloads it performs once a target is reached.

Propagation mechanisms include infection of existing executable or interpreted content by viruses that is subsequently spread to other systems, exploit of software vulnerabilities either locally or over a network by worms or drive-bydownloads to allow the malware to replicate, and social engineering attacks that convince users to bypass security mechanisms to install Trojans or to respond to phishing attacks.

Earlier approaches to malware classification distinguished between those that need a host program, being parasitic code such as viruses, and those that are independent, self-contained programs run on the system, such as worms, Trojans, and bots. Another distinction used was between malware that does not replicate, such as Trojans and spam e-mail, and malware that does, including viruses and worms.

Payload actions performed by malware once it reaches a target system can include corruption of system or data files; theft of service in order to make the system a zombie agent of attack as part of a botnet; theft of information from the system, especially of logins, passwords, or other personal details by keylogging or spyware programs; and stealthing, in which the malware hides its presence on the system from attempts to detect and block it.

While early malware tended to use a single means of propagation to deliver a single payload, as it evolves, we see a growth of blended malware that incorporates a range of both propagation mechanisms and payloads that increase its ability to spread, hide, and perform a range of actions on targets. A blended attack uses multiple methods of infection or propagation to maximize the speed of contagion and the severity of the attack. Some malware even supports an update mechanism that allows it to change the range of propagation and payload mechanisms utilized once it is deployed.

In the following sections, we survey these various categories of malware and then follow with a discussion of appropriate countermeasures.

<!-- PDF_PAGE: 302 -->

# PDF p. 302

## Malware tooling and threat sources

Assess exposure and harden high-risk execution paths. Keep endpoint detections, software updates, and application allowlisting in scope.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 303 -->

# PDF p. 303

## Malware tooling and threat sources

Assess exposure and harden high-risk execution paths. Keep endpoint detections, software updates, and application allowlisting in scope.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 304 -->

# PDF p. 304

6.2 Advanced Persistent Threat

Advanced Persistent Threats (APTs) have risen to prominence in recent years.
These are not a new type of malware, but rather the well-resourced, persistent
application of a wide variety of intrusion technologies and malware to selected
targets, usually business or political. APTs are typically attributed to state-
sponsored organizations, with some attacks likely from criminal enterprises as
well. We will discuss these categories of intruders further in Section 8.1.

APTs differ from other types of attack by their careful target selection and
persistent, often stealthy, intrusion efforts over extended periods. A number of
high-profile attacks, including Aurora, RSA, APT1, and Stuxnet, are often cited
as examples. They are named as a result of these characteristics:

   •   Advanced: Use by the attackers of a wide variety of intrusion
       technologies and malware, including the development of custom malware
       if required. The individual components may not necessarily be technically
       advanced but are carefully selected to suit the chosen target.
   •   Persistent: Determined application of the attacks over an extended
       period against the chosen target in order to maximize the chance of
       success. A variety of attacks may be progressively, and often stealthily,
       applied until the target is compromised.
   •   Threats: Threats to the selected targets as a result of organized, capable,
       and well-funded attackers who intend to compromise the specifically
       chosen targets. The active involvement of people in the process greatly
       raises the threat level from that due to automated attacks tools and raises
       the likelihood of a successful attack as well.

The aim of these attacks varies from theft of intellectual property or security-
and infrastructure-related data to the physical disruption of infrastructure.
Techniques used include social engineering, spear-phishing e-mails, supply
chain attacks, and drive-by-downloads from selected compromised websites
likely to be visited by personnel in the target organization. We discuss these and
other attacks in the following sections. The intent is to infect the target with
sophisticated malware with multiple propagation mechanisms and payloads.
Once attackers have gained initial access to systems in the target organization, a
further range of attack tools are used to maintain and extend their access.

As a result, these attacks are much harder to defend against due to this specific
targeting and persistence. It requires a combination of technical
countermeasures, such as those we will discuss later in this chapter, as well as
awareness training to assist personnel to resist such attacks, as we will discuss
in Chapter 17. Even with current best-practice countermeasures, the use of zero-
day exploits and new attack approaches means that some of these attacks are
likely to succeed [SYMA16, MAND13]. Thus, multiple layers of defense are

                                 Page 304 of 1641

[Original PDF p. 304 — check-p0304 no Drive](https://drive.google.com/file/d/14WPG_-Z3T_tyxgIJ673VsXbNaCICueFa/view?usp=drivesdk) `Imagens/computer-security/check-p0304.png`

<!-- PDF_PAGE: 305 -->

# PDF p. 305

needed, with mechanisms to detect, respond to, and mitigate such attacks. These
may include monitoring for malware command and control traffic and detection
of exfiltration traffic.




                                Page 305 of 1641

[Original PDF p. 305 — check-p0305 no Drive](https://drive.google.com/file/d/1WhcTZ4_opi0pw5LSYYRkcuzsWKEx6KZS/view?usp=drivesdk) `Imagens/computer-security/check-p0305.png`

<!-- PDF_PAGE: 306 -->

# PDF p. 306

## 6.3 Propagation-Infected Content-Viruses

The first category of malware propagation concerns parasitic software fragments, known as a computer virus, that attach themselves to some existing executable content. A fragment may be machine code that infects some existing application, utility, or system program, or even the code used to boot a computer system. Computer virus infections formed the majority of malware seen in the early personal computer era. The term 'computer virus' is still often used to refer to malware in general, rather than just computer viruses specifically. More recently, the virus software fragment has been some form of scripting code, typically used to support active content within data files such as Microsoft Word documents, Excel spreadsheets, or Adobe PDF documents.

<!-- PDF_PAGE: 307 -->

# PDF p. 307

## File-based and macro malware

Use application controls, block untrusted scripts and macros, and scan at file, endpoint, and other trust boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 308 -->

# PDF p. 308

## File-based and macro malware

Use application controls, block untrusted scripts and macros, and scan at file, endpoint, and other trust boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 309 -->

# PDF p. 309

## File-based and macro malware

Use application controls, block untrusted scripts and macros, and scan at file, endpoint, and other trust boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 310 -->

# PDF p. 310

## File-based and macro malware

Use application controls, block untrusted scripts and macros, and scan at file, endpoint, and other trust boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 311 -->

# PDF p. 311

## File-based and macro malware

Use application controls, block untrusted scripts and macros, and scan at file, endpoint, and other trust boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 312 -->

# PDF p. 312

## File-based and macro malware

Use application controls, block untrusted scripts and macros, and scan at file, endpoint, and other trust boundaries.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 313 -->

# PDF p. 313

## Viruses Classification

There has been a continuous arms race between virus writers and writers of anti-virus software since viruses first appeared. As effective countermeasures are developed for existing types of viruses, newer types are developed. There is no simple or universally agreed-upon classification scheme for viruses. In this section, we follow [AYCO06] and classify viruses along two orthogonal axes: the type of target the virus tries to infect and the method the virus uses to conceal itself from detection by users and anti-virus software.

A virus classification by target includes the following categories:

- Boot sector infector: Infects a master boot record 18  or boot record and spreads when a system is booted from the disk containing the virus.
- File infector: Infects files that the operating system or shell consider to be executable.
- Macro virus: Infects files with macro or scripting code that is interpreted by an application.
- Multipartite virus: Infects files in multiple ways. Typically, the multipartite virus is capable of infecting multiple types of files, so virus eradication must deal with all of the possible sites of infection.
- Multipartite virus: Infects files in multiple ways. Typically, the multipartite virus is capable of infecting multiple types of files, so virus eradication must deal with all of the possible sites of infection.

A virus classification by concealment strategy includes the following categories:

- Encrypted virus: A form of virus that uses encryption to obscure its content. A portion of the virus creates a random encryption key and encrypts the remainder of the virus. The key is stored with the virus. When an infected program is invoked, the virus uses the stored random key to decrypt the virus. When the virus replicates, a different random key is selected. Because the bulk of the virus is encrypted with a different key for each instance, there is no constant bit pattern to observe.
- Stealth virus: A form of virus explicitly designed to hide itself from detection by anti-virus software. Thus, the entire virus, not just a payload, is hidden. It may use code mutation, compression, or rootkit techniques to achieve this.
- Polymorphic virus: A form of virus that creates copies during replication that are functionally equivalent but have distinctly different bit patterns in order to defeat programs that scan for viruses. In this case, the 'signature' of the virus will vary with each copy. To achieve this variation, the virus may randomly insert superfluous instructions or interchange the order of independent instructions. A more effective approach is to use encryption. The strategy of the encryption virus is followed. The portion of the virus that is responsible for generating keys and performing

<!-- PDF_PAGE: 314 -->

# PDF p. 314

- encryption/decryption is referred to as the mutation engine . The mutation engine itself is altered with each use.
- Metamorphic virus: As with a polymorphic virus, a metamorphic virus mutates with every infection. The difference is that a metamorphic virus rewrites itself completely at each iteration, using multiple transformation techniques and thus increasing the difficulty of detection. Metamorphic viruses may change their behavior as well as their appearance.

<!-- PDF_PAGE: 315 -->

# PDF p. 315

## 6.4 Propagation-Vulnerability Exploit-Worms

The next category of malware propagation concerns the exploit of software vulnerabilities, such as those we will discuss in Chapters 10 and 11, which are commonly exploited by computer worms and in hacking attacks on systems. A worm is a program that actively seeks out more machines to infect. Each infected machine serves as an automated launching pad for attacks on other machines. Worm programs exploit software vulnerabilities in client or server programs to gain access to each new system. They can use network connections to spread from system to system. They can also spread through shared media, such as USB drives or CD and DVD data disks. E-mail worms can spread in macro or script code included in documents attached to e-mail or to instant messenger file transfers. Upon activation, the worm may replicate and propagate again. In addition to propagation, the worm usually carries some form of payload, which we will discuss later.

The concept of a computer worm was introduced in John Brunner's 1975 SF novel The Shockwave Rider . The first known worm implementation was done in Xerox Palo Alto Labs in the early 1980s. It was nonmalicious, searching for idle systems to use to run a computationally intensive task.

To replicate itself, a worm uses some means to access remote systems. These include the following, most of which are still in active use:

- Electronic mail or instant messenger facility: A worm e-mails a copy of itself to other systems or sends itself as an attachment via an instant message service so that its code is run when the e-mail or attachment is received or viewed.
- File sharing: A worm either creates a copy of itself or infects other suitable files as a virus on removable media such as a USB drive; it then executes when the drive is connected to another system using the autorun mechanism, by exploiting some software vulnerability, or when a user opens the infected file on the target system.
- Remote execution capability: A worm executes a copy of itself on another system, either by using an explicit remote execution facility or by exploiting a program flaw in a network service to subvert its operations (as we will discuss in Chapters 10 and 11).
- Remote file access or transfer capability: A worm uses a remote file access or transfer service to another system to copy itself from one system to the other, where users on that system may then execute it.
- Remote login capability: A worm logs on to a remote system as a user and then uses commands to copy itself from one system to the other, where it then executes.

<!-- PDF_PAGE: 316 -->

# PDF p. 316

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 317 -->

# PDF p. 317

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 318 -->

# PDF p. 318

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 319 -->

# PDF p. 319

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 320 -->

# PDF p. 320

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 321 -->

# PDF p. 321

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 322 -->

# PDF p. 322

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 323 -->

# PDF p. 323

## Network worms

Reduce vulnerable exposure, patch promptly, segment networks, and watch for automated lateral propagation and unexpected connection patterns.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 324 -->

# PDF p. 324

## Mobile code and browser abuse

Sandbox active content, patch clients, limit risky browser capabilities, and prevent unauthorized framing where appropriate.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 325 -->

# PDF p. 325

## Mobile code and browser abuse

Sandbox active content, patch clients, limit risky browser capabilities, and prevent unauthorized framing where appropriate.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 326 -->

# PDF p. 326

## Mobile code and browser abuse

Sandbox active content, patch clients, limit risky browser capabilities, and prevent unauthorized framing where appropriate.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 327 -->

# PDF p. 327

## Mobile code and browser abuse

Sandbox active content, patch clients, limit risky browser capabilities, and prevent unauthorized framing where appropriate.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 328 -->

# PDF p. 328

## Mobile code and browser abuse

Sandbox active content, patch clients, limit risky browser capabilities, and prevent unauthorized framing where appropriate.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 329 -->

# PDF p. 329

6.5 Propagation—Social
Engineering—Spam E-Mail,
Trojans
The final category of malware propagation we consider involves social
engineering, “tricking” users to assist in the compromise of their own systems
or personal information. This can occur when a user views and responds to
some SPAM e-mail or permits the installation and execution of some Trojan
horse program or scripting code.




                                Page 329 of 1641

[Original PDF p. 329 — check-p0329 no Drive](https://drive.google.com/file/d/1may-gmwBSabDKsU5t9Xd_CxXWAJl7ENe/view?usp=drivesdk) `Imagens/computer-security/check-p0329.png`

<!-- PDF_PAGE: 330 -->

# PDF p. 330

## Trojans and social engineering

Check origin and integrity before allowing software to run. Train users to verify unusual requests and enforce application controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 331 -->

# PDF p. 331

## Trojans and social engineering

Check origin and integrity before allowing software to run. Train users to verify unusual requests and enforce application controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 332 -->

# PDF p. 332

## Trojans and social engineering

Check origin and integrity before allowing software to run. Train users to verify unusual requests and enforce application controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 333 -->

# PDF p. 333

## Trojans and social engineering

Check origin and integrity before allowing software to run. Train users to verify unusual requests and enforce application controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 334 -->

# PDF p. 334

## Trojans and social engineering

Check origin and integrity before allowing software to run. Train users to verify unusual requests and enforce application controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 335 -->

# PDF p. 335

## 6.6 Payload-System Corruption

Once malware is active on the target system, the next concern is what actions it will take on this system. That is, what payload does it carry? Some malware has a nonexistent or nonfunctional payload. Its only purpose, either deliberate or due to accidental early release, is to spread. More commonly, it carries one or more payloads that perform covert actions for the attacker.

An early payload seen in a number of viruses and worms resulted in data destruction on the infected system when certain trigger conditions were met [WEAV03]. A related payload is one that displays unwanted messages or content on the user's system when triggered. More seriously, another variant attempts to inflict real-world damage on the system. All of these actions target the integrity of the computer system's software or hardware, or of the user's data. These changes may not occur immediately, but instead only when specific trigger conditions are met that satisfy their logic-bomb code.

<!-- PDF_PAGE: 336 -->

# PDF p. 336

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 337 -->

# PDF p. 337

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 338 -->

# PDF p. 338

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 339 -->

# PDF p. 339

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 340 -->

# PDF p. 340

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 341 -->

# PDF p. 341

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 342 -->

# PDF p. 342

## Ransomware and command-and-control

Use dedicated and tested backups, restrict cross-system privileges, monitor egress, and isolate suspicious hosts through an approved response process.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 343 -->

# PDF p. 343

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 344 -->

# PDF p. 344

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 345 -->

# PDF p. 345

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 346 -->

# PDF p. 346

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 347 -->

# PDF p. 347

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 348 -->

# PDF p. 348

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 349 -->

# PDF p. 349

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 350 -->

# PDF p. 350

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 351 -->

# PDF p. 351

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 352 -->

# PDF p. 352

## Credential theft, phishing, and persistence

Use layered identity protection, endpoint integrity monitoring, and recovery from trusted media when integrity is uncertain. Review privileged access and rotate affected credentials as part of authorized response.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 353 -->

# PDF p. 353

6.10 Countermeasures
We now consider possible countermeasures for malware. These are generally
known as “anti-virus” mechanisms, as they were first developed to specifically
target virus infections. However, they have evolved to address most of the types
of malware we discuss in this chapter.




                                Page 353 of 1641

[Original PDF p. 353 — check-p0353 no Drive](https://drive.google.com/file/d/1F-aWJdvbTs0M1jdT2BTk-cRKLtXRMztt/view?usp=drivesdk) `Imagens/computer-security/check-p0353.png`

<!-- PDF_PAGE: 354 -->

# PDF p. 354

## Malware Countermeasure Approaches

The ideal solution to the threat of malware is prevention: Do not allow malware to get into the system in the first place, or block the ability of it to modify the system. This goal is, in general, nearly impossible to achieve, although taking suitable countermeasures to harden systems and users in preventing infection can significantly reduce the number of successful malware attacks. NIST SP 800-83 suggests there are four main elements of prevention: policy, awareness, vulnerability mitigation, and threat mitigation. Having a suitable policy to address malware prevention provides a basis for implementing appropriate preventative countermeasures.

One of the first countermeasures that should be employed is to ensure all systems are as current as possible, with all patches applied, in order to reduce the number of vulnerabilities that might be exploited on the system. The next is to set appropriate access controls on the applications and data stored on the system to reduce the number of files that any user can access, and hence potentially infect or corrupt, as a result of them executing some malware code. These measures directly target the key propagation mechanisms used by worms, viruses, and some Trojans. We will discuss them further in Chapter 12 when we discuss hardening operating systems and applications.

The third common propagation mechanism, which targets users in a social engineering attack, can be countered using appropriate user awareness and training. This aims to equip users to be more aware of these attacks and less likely to take actions that result in their compromise. NIST SP 800-83 provides examples of suitable awareness issues. We will return to this topic in Chapter 17.

If prevention fails, then technical mechanisms can be used to support the following threat mitigation options:

- Detection: Once the infection has occurred, determine that it has occurred and locate malware.
- Identification: Once detection has been achieved, identify the specific malware that has infected the system.
- Removal: Once the specific malware has been identified, remove all traces of malware virus from all infected systems so it cannot spread further.

If detection succeeds but either identification or removal is not possible, then the alternative is to discard any infected or malicious files and reload a clean backup version. In the case of some particularly nasty infections, this may require a complete wipe of all storage and a rebuild of the infected system from known clean media.

<!-- PDF_PAGE: 355 -->

# PDF p. 355

To begin, let us consider some requirements for effective malware countermeasures:

- Generality: The approach taken should be able to handle a wide variety of attacks.
- Timeliness: The approach should respond quickly so as to limit the number of infected programs or systems and the consequent activity.
- Resiliency: The approach should be resistant to evasion techniques employed by attackers to hide the presence of their malware.
- Minimal denial-of-service costs: The approach should result in minimal reduction in capacity or service due to the actions of the countermeasure software and should not significantly disrupt normal operation.
- Transparency: The countermeasure software and devices should not require modification to existing (legacy) OSs, application software, and hardware.
- Global and local coverage: The approach should be able to deal with attack sources both from outside and inside the enterprise network.

Achieving all these requirements often requires the use of multiple approaches in a defense-in-depth strategy.

Detection of the presence of malware can occur in a number of locations. It may occur on the infected system, where some host-based 'anti-virus' program is running, monitoring data imported into the system and the execution and behavior of programs running on the system. Or, it may take place as part of the perimeter security mechanisms used in an organization's firewall and intrusion detection systems (IDS). Lastly, detection may use distributed mechanisms that gather data from both host-based and perimeter sensors, potentially over a large number of networks and organizations, in order to obtain the largest-scale view of the movement of malware. We now consider each of these approaches in more detail.

<!-- PDF_PAGE: 356 -->

# PDF p. 356

Host-Based Scanners and Signature-Based Anti-Virus
    The first location where anti-virus software is used is on each end system. This
    gives the software the maximum access to information on not only the behavior
    of the malware as it interacts with the targeted system, but also the smallest
    overall view of malware activity. The use of anti-virus software on personal
    computers is now widespread, in part caused by the explosive growth in
    malware volume and activity. This software can be regarded as a form of host-
    based intrusion detection system, which we will discuss more generally in
    Section 8.4. Advances in virus and other malware technology and in anti-virus
    technology and other countermeasures go hand in hand. Early malware used
    relatively simple and easily detected code and, hence, could be identified and
    purged with relatively simple anti-virus software packages. As the malware
    arms race has evolved, both the malware code and, necessarily, anti-virus
    software have grown more complex and sophisticated.
    [STEP93] identifies four generations of anti-virus software:
•    First generation: simple scanners
•    Second generation: heuristic scanners
•    Third generation: activity traps
•    Fourth generation: full-featured protection


    A first-generation scanner requires a malware signature to identify the malware.
    The signature may contain “wildcards” but matches essentially the same
    structure and bit pattern in all copies of the malware. Such signature-specific
    scanners are limited to the detection of known malware. Another type of first-
    generation scanner maintains a record of the length of programs and looks for
    changes in length as a result of virus infection.
    A second-generation scanner does not rely on a specific signature. Rather, the
    scanner uses heuristic rules to search for probable malware instances. One class
    of such scanners looks for fragments of code that are often associated with
    malware. For example, a scanner may look for the beginning of an encryption
    loop used in a polymorphic virus and discover the encryption key. Once the key
    is discovered, the scanner can decrypt the malware to identify it and then
    remove the infection and return the program to service.
    Another second-generation approach is integrity checking. A checksum can be
    appended to each program. If malware alters or replaces some program without
    changing the checksum, then an integrity check will catch this change. To
    counter malware that is sophisticated enough to change the checksum when it
    alters a program, an encrypted hash function can be used. The encryption key is
    stored separately from the program so the malware cannot generate a new hash

                                    Page 356 of 1641

[Original PDF p. 356 — check-p0356 no Drive](https://drive.google.com/file/d/1ZFQDDWIsNCCFkN6_mxqoS0VYdRQhAfud/view?usp=drivesdk) `Imagens/computer-security/check-p0356.png`

<!-- PDF_PAGE: 357 -->

# PDF p. 357

code and encrypt that. By using a hash function rather than a simpler checksum,
the malware is prevented from adjusting the program to produce the same hash
code as before. If a protected list of programs in trusted locations is kept, this
approach can also detect attempts to replace or install rogue code or programs in
these locations.
Third-generation programs are memory-resident programs that identify malware
by its actions rather than its structure in an infected program. Such programs
have the advantage that it is not necessary to develop signatures and heuristics
for a wide array of malware. Rather, it is necessary only to identify the small set
of actions that indicate malicious activity is being attempted and then to
intervene. This approach uses dynamic analysis techniques, such as those we
will discuss in the next sections.
Fourth-generation products are packages consisting of a variety of anti-virus
techniques used in conjunction. These include scanning and activity trap
components. In addition, such a package includes access control capability,
which limits the ability of malware to penetrate a system and then limits its
ability to update files in order to propagate.
The arms race continues. With fourth-generation packages, a more
comprehensive defense strategy is employed, broadening the scope of defense
to more general-purpose computer security measures. These include more
sophisticated anti-virus approaches.
Sandbox Analysis

One method of detecting and analyzing malware involves running potentially
malicious code in an emulated sandbox or on a virtual machine. These allow the
code to execute in a controlled environment, where its behavior can be closely
monitored without threatening the security of a real system. These environments
range from sandbox emulators that simulate the memory and CPU of a target
system, up to full virtual machines, of the type we will discuss in Section 12.8,
that replicate the full functionality of target systems but which can easily be
restored to a known state. Running potentially malicious software in such
environments enables the detection of complex encrypted, polymorphic, or
metamorphic malware. The code must transform itself into the required
machine instructions, which it then executes to perform the intended malicious
actions. The resulting unpacked, transformed, or decrypted code can then be
scanned for known malware signatures, or its behavior can be monitored as
execution continues for possibly malicious activity [EGEL12, KERA16]. This
extended analysis can be used to develop anti-virus signatures for new,
unknown malware.
The most difficult design issue with sandbox analysis is to determine how long
to run each interpretation. Typically, malware elements are activated soon after
                                 Page 357 of 1641

[Original PDF p. 357 — check-p0357 no Drive](https://drive.google.com/file/d/1iQwlhuaIfifruakCJc3fcNhJbVoZBGHe/view?usp=drivesdk) `Imagens/computer-security/check-p0357.png`

<!-- PDF_PAGE: 358 -->

# PDF p. 358

a program begins executing, but recent malware increasingly uses evasion
    approaches such as extended sleep to evade detection in the analysis time used
    by sandbox systems [KERA16]. The longer the scanner emulates a particular
    program, the more likely it is to catch any hidden malware. However, the
    sandbox analysis has only a limited amount of time and resources available,
    given the need to analyze large amounts of potential malware.
    As analysis techniques improve, an arms race has developed between malware
    authors and defenders. Some malware checks to see if it is running in a sandbox
    or virtualized environment and suppresses malicious behavior if so. Other
    malware includes extended sleep periods before engaging in malicious activity
    in an attempt to evade detection before the analysis terminates. Or the malware
    may include a logic bomb looking for a specific date or a specific system type
    or network location before engaging in malicious activity, which the sandbox
    environment does not match. In response, analysts adapt their sandbox
    environments to attempt to evade these tests. This race continues.
    Host-Based Dynamic Malware Analysis

    Unlike heuristics or fingerprint-based scanners, dynamic malware analysis or
    behavior-blocking software integrates with the operating system of a host
    computer and monitors program behavior in real time for malicious actions
    [CONR02, EGEL12]. It is a type of host-based intrusion prevention system,
    which we will discuss further in Section 9.6. This software monitors the
    behavior of possibly malicious code, looking for potentially malicious actions,
    similar to the sandbox systems we discussed in the previous section. However,
    it then has the capability to block malicious actions before they can affect the
    target system. Monitored behaviors can include the following:
•      Attempts to open, view, delete, and/or modify files
•      Attempts to format disk drives and other unrecoverable disk operations
•      Modifications to the logic of executable files or macros
•      Modification of critical system settings, such as start-up settings
•      Scripting of e-mail and instant messaging clients to send executable content
•      Initiation of network communications
    Because dynamic analysis software can block suspicious software in real time,
    it has an advantage over such established anti-virus detection techniques as
    fingerprinting or heuristics. There are literally trillions of different ways to
    obfuscate and rearrange the instructions of a virus or worm, many of which will
    evade detection by a fingerprint scanner or heuristic. Eventually, however
    malicious code must make a well-defined request to the operating system.
    Given that the behavior blocker can intercept all such requests, it can identify
    and block malicious actions regardless of how obfuscated the program logic
    appears to be.


                                     Page 358 of 1641

[Original PDF p. 358 — check-p0358 no Drive](https://drive.google.com/file/d/1QoHR2JN6tERDnDWPMuZqlWMIoi6qF8dy/view?usp=drivesdk) `Imagens/computer-security/check-p0358.png`

<!-- PDF_PAGE: 359 -->

# PDF p. 359

Dynamic analysis alone has limitations. Because the malicious code must run
on the target machine before all its behaviors can be identified, it can cause
harm before it has been detected and blocked. For example, a new item of
malware might shuffle a number of seemingly unimportant files around the hard
drive before modifying a single file and being blocked. Even though the actual
modification was blocked, the user may be unable to locate their files, causing a
loss of productivity or possibly worse.
Spyware Detection and Removal

Although general anti-virus products include signatures to detect spyware, the
threat this type of malware poses, and its use of stealthing techniques, means
that a range of spyware-specific detection and removal utilities exist. These
specialize in the detection and removal of spyware and provide more robust
capabilities. Thus, they complement, and should be used along with, more
general anti-virus products.
Rootkit Countermeasures

Rootkits can be extraordinarily difficult to detect and neutralize, particularly so
for kernel-level, virtual machine, or other low-level rootkits. Many of the
administrative tools that could be used to detect a rootkit or its traces can be
compromised by the rootkit precisely so that it is undetectable.
Countering rootkits requires a variety of network- and computer-level security
tools. Both network-based and host-based IDSs can look for the code signatures
of known rootkit attacks in incoming traffic. Host-based anti-virus software can
also be used to recognize the known signatures.
Of course, there are always new rootkits and modified versions of existing
rootkits that display novel signatures. For these cases, a system needs to look
for behaviors that could indicate the presence of a rootkit, such as the
interception of system calls or a keylogger interacting with a keyboard driver.
Such behavior detection is far from straightforward. For example, anti-virus
software typically intercepts system calls.
Another approach is to do some sort of file integrity check. An example of this
is RootkitRevealer, a freeware package from SysInternals. The package
compares the results of a system scan using APIs with the actual view of storage
using instructions that do not go through an API. Because a rootkit conceals
itself by modifying the view of storage seen by administrator calls,
RootkitRevealer catches the discrepancy.
If a kernel-level or virtual machine rootkit is detected, the only secure and
reliable way to recover is to do an entire new OS install on the infected


                                  Page 359 of 1641

[Original PDF p. 359 — check-p0359 no Drive](https://drive.google.com/file/d/1jFPrSklOzzsc9yikTWVwQVp6OwrKa5_V/view?usp=drivesdk) `Imagens/computer-security/check-p0359.png`

<!-- PDF_PAGE: 360 -->

# PDF p. 360

machine. If a low-level rootkit, such as a UEFI rootkit, is detected, then
hardware replacement may be needed.




                                 Page 360 of 1641

[Original PDF p. 360 — check-p0360 no Drive](https://drive.google.com/file/d/1NDRt-V0vzvN6wiviGDTCgGBbmSTZlyhf/view?usp=drivesdk) `Imagens/computer-security/check-p0360.png`

<!-- PDF_PAGE: 361 -->

# PDF p. 361

Perimeter Scanning Approaches
The next location where anti-virus software is used is on an organization’s
firewall and IDS. It is typically included in e-mail and Web proxy services
running on these systems. It may also be included in the traffic analysis
component of an IDS. This gives the anti-virus software access to malware in
transit over a network connection to any of the organization’s systems,
providing a larger scale view of malware activity. This software may also
include intrusion prevention measures, blocking the flow of any suspicious
traffic and thus preventing it from reaching and compromising some target
system, either inside or outside the organization.
However, this approach is limited to scanning the malware content, as it does
not have access to any behavior observed when it runs on an infected system.
Two types of monitoring software may be used:

   • Ingress monitors: These are located at the border between the enterprise
     network and the Internet. They can be part of the ingress filtering
     software of a border router, external firewall, or separate passive monitor.
     These monitors can use either anomaly or signature and heuristic
     approaches to detect malware traffic, as we will discuss further in Chapter
     8. A honeypot can also capture incoming malware traffic. An example of
     a detection technique for an ingress monitor is to look for incoming
     traffic to unused local IP addresses.
   • Egress monitors: These can be located at the egress point of individual
     LANs on the enterprise network as well as at the border between the
     enterprise network and the Internet. In the former case, the egress monitor
     can be part of the egress filtering software of a LAN router or switch. As
     with ingress monitors, the external firewall or a honeypot can house the
     monitoring software. Indeed, the two types of monitors can be installed in
     one device. The egress monitor is designed to catch the source of a
     malware attack by monitoring outgoing traffic for signs of scanning or
     other suspicious behavior. This monitoring could look for the common
     sequential or random scanning behavior used by worms and rate limit or
     block it. It may also be able to detect and respond to abnormally high e-
     mail traffic such as that used by mass e-mail worms or spam payloads. It
     may also implement data exfiltration “data-loss” technical
     countermeasures, monitoring for unauthorized transmission of sensitive
     information out of the organization.

Perimeter monitoring can also assist in detecting and responding to botnet
activity by detecting abnormal traffic patterns associated with this activity.
Once bots are activated and an attack is underway, such monitoring can be used
to detect the attack. However, the primary objective is to try to detect and
disable the botnet during its construction phase, using the various scanning
                                Page 361 of 1641

[Original PDF p. 361 — check-p0361 no Drive](https://drive.google.com/file/d/1K6zSvwGvE-7lxkdVw-tOfQr3m8dXGAuu/view?usp=drivesdk) `Imagens/computer-security/check-p0361.png`

<!-- PDF_PAGE: 362 -->

# PDF p. 362

techniques we have just discussed to identify and block the malware that is used
to propagate this type of payload.




                                Page 362 of 1641

[Original PDF p. 362 — check-p0362 no Drive](https://drive.google.com/file/d/14k5sRNFpZKec8wac8HUeUah6CZKGE9wA/view?usp=drivesdk) `Imagens/computer-security/check-p0362.png`

<!-- PDF_PAGE: 363 -->

# PDF p. 363

## Distributed Intelligence Gathering Approaches

The final location where anti-virus software is used is in a distributed configuration. It gathers data from a large number of both host-based and perimeter sensors and relays this intelligence to a central analysis system able to correlate and analyze the data and which can then return updated signatures and behavior patterns to enable all of the coordinated systems to respond and defend against malware attacks. A number of such systems have been proposed. This is a specific example of a distributed intrusion prevention system (IPS) for targeting malware, which we will discuss further in Section 9.6.

<!-- PDF_PAGE: 364 -->

# PDF p. 364

## 6.11 Key Terms, Review Questions, and Problems

## Key Terms

- advanced persistent threat
- adware
- attack kit
- backdoor
- blended attack
- boot-sector infector
- bot
- botnet
- crimeware
- data exfiltration
- downloader
- drive-by-download
- infection vector
- keyloggers
- logic bomb
- macro virus
- malicious software
- malware
- metamorphic virus
- mobile code
- payload
- phishing
- polymorphic virus
- propagate
- ransomware
- rootkit
- scanning
- spear-phishing
- spyware
- stealth virus
- trapdoor
- Trojan horse
- virus
- watering-hole attack
- worm
- zombie

<!-- PDF_PAGE: 365 -->

# PDF p. 365

- zero-day exploit

[Original PDF p. 365 — check-p0365 no Drive](https://drive.google.com/file/d/1RX8u3rkjRnxzUv5_CyUOuOvXGVi8Icf7/view?usp=drivesdk) `Imagens/computer-security/check-p0365.png`

<!-- PDF_PAGE: 366 -->

# PDF p. 366

## Review Questions

- 6.1 What are three broad mechanisms that malware can use to propagate?
- 6.2 What are four broad categories of payloads that malware may carry?
- 6.3 What characteristics of an advanced persistent threat give it that name?
- 6.4 What are typical phases of operation of a virus or worm?
- 6.5 What mechanisms can a virus use to conceal itself?
- 6.6 What is the difference between machine executable and macro viruses?
- 6.7 What means can a worm use to access remote systems to propagate?
- 6.8 What is a 'drive-by-download' and how does it differ from a worm?
- 6.9 How does a Trojan enable malware to propagate? How common are Trojans on computer systems? Or on mobile platforms?
- 6.10 What is a 'logic bomb'?
- 6.11 What is the difference between a backdoor, a bot, a keylogger, spyware, and a rootkit? Can they all be present in the same malware?
- 6.12 What is the difference between a 'phishing' attack and a 'spearphishing' attack, particularly in terms of who the target may be?
- 6.13 List some of the different levels in a system that a rootkit may use.
- 6.14 Describe some malware countermeasure elements.
- 6.15 List three places malware mitigation mechanisms may be located.
- 6.16 Briefly describe the four generations of anti-virus software.

<!-- PDF_PAGE: 367 -->

# PDF p. 367

## Malware review exercises

Practice recognizing signs of unauthorized code, identifying trust boundaries, and choosing prevention, detection, isolation, and restoration controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 368 -->

# PDF p. 368

## Malware review exercises

Practice recognizing signs of unauthorized code, identifying trust boundaries, and choosing prevention, detection, isolation, and restoration controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 369 -->

# PDF p. 369

## Malware review exercises

Practice recognizing signs of unauthorized code, identifying trust boundaries, and choosing prevention, detection, isolation, and restoration controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 370 -->

# PDF p. 370

## Malware review exercises

Practice recognizing signs of unauthorized code, identifying trust boundaries, and choosing prevention, detection, isolation, and restoration controls.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 371 -->

# PDF p. 371

## Malware review exercises

Practice recognizing signs of unauthorized code, identifying trust boundaries, and choosing prevention, detection, isolation, and restoration controls.

> Defensive reference note for this physical page.
