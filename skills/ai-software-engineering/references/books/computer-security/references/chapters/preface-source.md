# Preface

<!-- PDF_PAGE: 10 -->

# PDF p. 10

## Preface

## What's New in the Fifth Edition

Since the fourth edition of this book was published, the field has seen continued innovations and improvements. In this new edition, we try to capture these changes while maintaining a broad and comprehensive coverage of the entire field. There have been a number of refinements to improve pedagogy and user-friendliness, updated references, and mention of recent security incidents, along with a number of more substantive changes throughout the book. The most noteworthy of these changes include:

- Multi-factor authentication and mobile authentication: Chapter 3 includes a new discussion on multi-factor authentication (MFA) in which the user presents two or more pieces of evidence (or factors) to verify their identity. This is increasingly used to address the known problems with just using a password for authentication. This is commonly done using either a hardware authentication token, or using SMS text messages or an authentication app on mobile devices, as we discuss.
- Mandatory access control (MAC): Chapter 4 includes some revised discussion on mandatory access controls that was previously included in the online Chapter 27. These controls are now included as part of the underlying security enhancements in recent releases of some Linux, macOS, and Windows systems.
- Social engineering and ransomware attacks: The discussion in Chapters 6 and 8 on social engineering, and its use in enabling ransomware attacks have been updated, reflecting the growing incidence of such attacks, and the need to defend against them. These defenses include improved security awareness training, as we discuss in Chapter 17.
- Supply-chain and business email compromise attacks: Chapter 8 includes new discussion on the growth of supply-chain and business email compromise (BEC) attacks, including the recent SolarWinds attack, which have been used to compromise many commercial and government organizations in recent years.
- Updated list of the most dangerous software errors: Chapter 11 includes an updated list of the Top 25 Most Dangerous Software Errors. It also discusses the recent widely exploited code injection attack on the Apache Log4j package.
- Updated list of essential controls: Chapter 12 includes updated lists of essential controls, including the Australian Signals Directorate's 'Essential Eight' that should be used by all organizations to improve the security of their operating systems.
- Trusted computer systems: Chapter 12 includes some revised discussion on trusted computer systems that was previously included in the online Chapter 27, which is relevant to the use of secure systems in some government organizations.
- Updated list of security controls: Chapter 15 includes a significantly updated list of the NIST security controls that should be considered when addressing identified security risks in organizations.
- Security awareness and training: Chapter 17 includes a significantly revised section on security awareness and training for personnel, which is of increasing importance given the rise in security incidents that result from deliberate or accidental personnel actions.
- European Union (EU) General Data Protection Regulation (GDPR): Chapter 19 includes a new section on the EU's 2016 GDPR that is effectively the global standard for the protection of personal data, its collection, access, and use.

<!-- PDF_PAGE: 11 -->

# PDF p. 11

- The ChaCha20 stream cipher: Chapter 20 includes a new section with details of the ChaCha20 stream cipher, replacing details of the now depreciated RC4 cipher.
- Galois Counter Mode: Appendix E now includes details of the new Galois Counter authenticated encryption mode of use for block ciphers.

## Background

Interest in education in computer security and related topics has been growing at a dramatic rate in recent years. This interest has been spurred by a number of factors, two of which stand out:

1. As information systems, databases, and Internet-based distributed systems and communication have become pervasive in the commercial world, coupled with the increased intensity and sophistication of security-related attacks, organizations now recognize the need for a comprehensive security strategy. This strategy encompasses the use of specialized hardware and software and trained personnel to meet that need.
2. Computer security education, often termed information security education or information assurance education , has emerged as a national goal in the United States and other countries, with national defense and homeland security implications. The NSA/DHS National Center of Academic Excellence in Information Assurance/Cyber Defense is spearheading a government role in the development of standards for computer security education.

Accordingly, the number of courses in universities, community colleges, and other institutions in computer security and related areas is growing.

## Objectives

The objective of this book is to provide an up-to-date survey of developments in computer security. Central problems that confront security designers and security administrators include defining the threats to computer and network systems, evaluating the relative risks of these threats, and developing cost-effective and user friendly countermeasures.

The following basic themes unify the discussion:

- Principles: Although the scope of this book is broad, there are a number of basic principles that appear repeatedly as themes and that unify this field. Examples are issues relating to authentication and access control. The book highlights these principles and examines their application in specific areas of computer security.
- Design approaches: The book examines alternative approaches to meeting specific computer security requirements.
- Standards: Standards have come to assume an increasingly important, indeed dominant, role in this field. An understanding of the current status and future direction of technology requires a comprehensive discussion of the related standards.
- Real-world examples: A number of chapters include a section that shows the practical application of that chapter's principles in a real-world environment.

Support of ACM/IEEE Cybersecurity Curricula 2017

<!-- PDF_PAGE: 12 -->

# PDF p. 12

The book is intended for both an academic and a professional audience. As a textbook, it is intended as a one- or two-semester undergraduate course for computer science, computer engineering, and electrical engineering majors. This edition is designed to support the recommendations of the ACM/IEEE Cybersecurity Curricula 2017 (CSEC2017). The CSEC2017 curriculum recommendation includes eight knowledge areas. Table P.1 shows the support for the these knowledge areas provided in this textbook. It also identifies six crosscutting concepts that are designed to help students explore connections among the knowledge areas, and are fundamental to their ability to understand the knowledge area regardless of the underlying computing discipline. These concepts, which are topics we introduce in Chapter 1 , are as follows:

- Confidentiality: Rules that limit access to system data and information to authorized persons.
- Integrity: Assurance that the data and information are accurate and trustworthy.
- Availability: The data, information, and system are accessible.
- Risk: Potential for gain or loss.
- Adversarial thinking: A thinking process that considers the potential actions of the opposing force working against the desired result.
- Systems thinking: A thinking process that considers the interplay between social and technical constraints to enable assured operations.

Table P.1 Coverage of CSEC2017 Cybersecurity Curricula

| Knowledge Units    | Essentials                                                                                                                                                                                                                                                                                   | Textbook Coverage                                                                                                                  |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| Data Security      | • Basic cryptography concepts • Digital forensics • End-to-end secure communications • Data integrity and authentication • Information storage security                                                                                                                                      | Part 1-Network Security Technology and Principles Part 3-Management Issues Part 4-Cryptographic Algorithms Part 5-Network Security |
| Software Security  | • Fundamental design principles including least privilege, open design, and abstraction • Security requirements and role in design • Implementation issues • Static and dynamic testing • Configuring and patching • Ethics, especially in development, testing and vulnerability disclosure | 1-Overview Part 2-Software Security 19-Legal and Ethical Aspects                                                                   |
| Component Security | • Vulnerabilities of system components • Component lifecycle                                                                                                                                                                                                                                 | 1-Overview 8-Intrusion Detection 10-Buffer Overflow 11-Software Security                                                           |

[Original PDF p. 12 — check-p0012 no Drive](https://drive.google.com/file/d/1p2uedy7Tx2wJXoGsZkrIjL5G93EU9Hgt/view?usp=drivesdk) `Imagens/computer-security/check-p0012.png`

<!-- PDF_PAGE: 13 -->

# PDF p. 13

|                         | • Secure component design principles • Supply chain management security • Security testing • Reverse engineering                                           |                                                                                                                                                       |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Connection Security     | • Systems, architecture, models, and standards • Physical component interfaces • Software component interfaces • Connection attacks • Transmission attacks | Part 5-Network Security 8-Intrusion Detection 9-Firewalls and Intrusion Prevention Systems 13-Cloud and IoT Security                                  |
| System Security         | • Holistic approach • Security policy • Authentication • Access control • Monitoring • Recovery • Testing • Documentation                                  | 1-Overview 3-User Authentication 4-Access Control 14-IT Security Management and Risk Assessment 15-IT Security Controls, Plans, and Procedures        |
| Human Security          | • Identity management • Social engineering • Awareness and understanding • Social behavioral privacy and security • Personal data privacy and security     | 3-User Authentication 4-Access Control 6-Malicious Software 17-Human Resources Security 19-Legal and Ethical Aspects                                  |
| Organizational Security | • Risk management • Governance and policy • Laws, ethics, and compliance • Strategy and planning                                                           | 14-IT Security Management and Risk Assessment 15-IT Security Controls, Plans, and Procedures 17-Human Resources Security 19-Legal and Ethical Aspects |
| Societal Security       | • Cybercrime • Cyber law • Cyber ethics • Cyber policy • Privacy                                                                                           | 8-Intrusion Detection 19-Legal and Ethical Aspects                                                                                                    |

This text discusses all of these knowledge areas and crosscutting concepts.

## Coverage of CISSP Subject Areas

<!-- PDF_PAGE: 14 -->

# PDF p. 14

This book provides coverage of all the subject areas specified for CISSP (Certified Information Systems Security Professional) certification. The CISSP designation from the International Information Systems Security Certification Consortium is often referred to as the 'gold standard' when it comes to information security certification. It is the only universally recognized certification in the security industry. Many organizations, including the U.S. Department of Defense and many financial institutions, now require that cyber security personnel have the CISSP certification. In 2004, CISSP became the first IT program to earn accreditation under the international standard ISO/IEC 17024 ( General Requirements for Bodies Operating Certification of Persons ).

The CISSP examination is based on the Common Body of Knowledge (CBK), a compendium of information security best practices developed and maintained by , a nonprofit organization. The CBK is made up of 8 domains that comprise the body of knowledge that is required for CISSP certification.

The eight domains are as follows, with an indication of where the topics are covered in this textbook:

- Security and risk management: Confidentiality, integrity, and availability concepts; security governance principles; risk management; compliance; legal and regulatory issues; professional ethics; and security policies, standards, procedures, and guidelines. (Chapter 14)
- Asset security: Information and asset classification; ownership (e.g. data owners, system owners); privacy protection; appropriate retention; data security controls; and handling requirements (e.g., markings, labels, storage). (Chapters 5, 15, 16, 19)
- Security architecture and engineering: Engineering processes using secure design principles; security models; security evaluation models; security capabilities of information systems; security architectures, designs, and solution elements vulnerabilities; web-based systems vulnerabilities; mobile systems vulnerabilities; embedded devices and cyber-physical systems vulnerabilities; cryptography; and site and facility design secure principles; physical security. (Chapters 1, 2, 13, 15, 16)
- Communication and network security: Secure network architecture design (e.g., IP and non-IP protocols, segmentation); secure network components; secure communication channels; and network attacks. (Part Five)
- Identity and access management: Physical and logical assets control; identification and authentication of people and devices; identity as a service (e.g. cloud identity); third-party identity services (e.g., on-premise); access control attacks; and identity and access provisioning lifecycle (e.g., provisioning review). (Chapters 3, 4, 8, 9)
- Security assessment and testing: Assessment and test strategies; security process data (e.g., management and operational controls); security control testing; test outputs (e.g., automated, manual); and security architectures vulnerabilities. (Chapters 14, 15, 18)
- Security operations: Investigations support and requirements; logging and monitoring activities; provisioning of resources; foundational security operations concepts; resource protection techniques; incident management; preventative measures; patch and vulnerability management; change management processes; recovery strategies; disaster recovery processes and plans; business continuity planning and exercises; physical security; and personnel safety concerns. (Chapters 11, 12, 15, 16, 17)

<!-- PDF_PAGE: 15 -->

# PDF p. 15

- Software development security: Security in the software development lifecycle; development environment security controls; software security effectiveness; and acquired software security impact. (Part Two)

## Support for NCAE-C Certification

The National Centers of Academic Excellence in Cybersecurity (NCAE-C) program is managed by the National Security Agency, with partners including the Cybersecurity and Infrastructure Security Agency (CISA) and the Federal Bureau of Investigation (FBI). The NCAE-C program office collaborates closely with the National Institute of Standards and Technology (NIST), the National Science Foundation (NSF), the Department of Defense Office of the Chief Information Officer (DoD-CIO), and US Cyber Command (CYBERCOM). The goal of this program is to promote higher education and research in cyber defense and produce professionals with cyber defense expertise in order expand to the cybersecurity workforce and to reduce vulnerabilities in our national infrastructure. Academic institutions may choose from three designations: Cyber Defense, Cyber Research, and Cyber Operations. To achieve that purpose, NSA/DHS have defined a set of Knowledge Units that must be supported in the curriculum to gain NCAE-C designation. Each Knowledge Unit is composed of a minimum list of required topics to be covered and one or more outcomes or learning objectives. Designation is based on meeting a certain threshold number of core and optional Knowledge Units. In the area of Cyber Defense, the 2022 Foundational Knowledge Units are as follows:

- Cybersecurity foundations: Provides students with a basic understanding of the fundamental concepts behind cybersecurity including attacks, defenses, and incidence response.
- Cybersecurity principles: Provides students with basic security design fundamentals that help create systems that are worthy of being trusted.
- IT systems components: Provides students with a basic understanding of the hardware and software components in an information technology system and their roles in system operation.

This book provides extensive coverage in these foundational areas, as well as coverage of many of the other technical, nontechnical, and optional Knowledge Units.

## Plan of the Text

The book is divided into five parts (see Chapter 0):

- Computer Security Technology and Principles
- Software and System Security
- Management Issues
- Cryptographic Algorithms
- Network Security

The text includes an extensive glossary, a list of frequently used acronyms, and a bibliography. Each chapter includes homework problems, review questions, a list of key words, and suggestions for further reading.

<!-- PDF_PAGE: 16 -->

# PDF p. 16

Student Resources




For this new edition, a tremendous amount of original supporting material for students is
available online at pearsonhighered.com/stallings. The Companion Website, at
Pearsonhighered.com/cs-resources (search for Stallings).

The Companion Website contains the following support materials:

   •   Homework problems and solutions: In addition to the homework problems in the
       book, more homework problems and solutions are made available to students to test
       their understanding and deepen learning.
   •   Support Files: Provides collections of useful papers and a Recommended Reading
       list.




Instructor Support Materials


                                       Page 16 of 1641

### Visual source notes

Original QR code in the student resources section.

[Original PDF p. 16 — asset-p0016-01 no Drive](https://drive.google.com/file/d/15DRtBPYkoG-mfqr2xvwlIIPwoopq10R9/view?usp=drivesdk) `Imagens/computer-security/asset-p0016-01.png` · [Original PDF p. 16 — asset-p0016-02 no Drive](https://drive.google.com/file/d/1H0kiIwQS0xuN2NJ27RI_ZuUgABN9VV6p/view?usp=drivesdk) `Imagens/computer-security/asset-p0016-02.png` · [Original PDF p. 16 — check-p0016 no Drive](https://drive.google.com/file/d/1wWXrdHLkeYMGWw1Yap5rPwNhSzUmcWj_/view?usp=drivesdk) `Imagens/computer-security/check-p0016.png`

<!-- PDF_PAGE: 17 -->

# PDF p. 17

Instructor Support Materials The major goal of this text is to make it as effective a teaching tool for this exciting and fastmoving subject as possible. This goal is reflected both in the structure of the book and in the supporting material. The text is accompanied by the following supplementary material to aid the instructor:

- Projects manual: Project resources including documents and portable software, plus suggested project assignments for all of the project categories listed in the following section
- Solutions manual: Solutions to end-of-chapter Review Questions and Problems
- PowerPoint slides: A set of slides covering all chapters, suitable for use in lecturing
- PDF files: Reproductions of all figures and tables from the book
- Test bank: A chapter-by-chapter set of questions

All of these support materials are available on the Instructor Resource Center (IRC) for this textbook, which can be reached through the publisher's Website www.pearsonhighered.com. To gain access to the IRC, please contact your local Pearson sales representative via https://www.pearson.com/us/contact-us/find-your-rep.html or call Pearson Faculty Services at 1-800-922-0579.

## Projects and Other Student Exercises

For many instructors, an important component of a computer security course is a project or set of projects by which the student gets hands-on experience to reinforce concepts from the text. The instructor's support materials created for this text not only include guidance on how to assign and structure the projects but also include a set of user manuals for various project types and assignments, all written especially for this book. Instructors can assign work in the following areas:

- Hacking exercises: Two projects that enable students to gain an understanding of the issues in intrusion detection and prevention.
- Laboratory exercises: A series of projects that involve programming and experimenting with concepts from the book.
- Security education (SEED) projects: The SEED projects are a set of hands-on exercises, or labs, covering a wide range of security topics.
- Research projects: A series of research assignments that instruct the students to research a particular topic on the Internet and write a report.
- Programming projects: A series of programming projects that cover a broad range of topics and that can be implemented in any suitable language on any platform.
- Practical security assessments: A set of exercises to examine current infrastructure and practices of an existing organization.
- Firewall projects: A portable network firewall visualization simulator is provided, together with exercises for teaching the fundamentals of firewalls.
- Case studies: A set of real-world case studies, including learning objectives, case description, and a series of case discussion questions.
- Reading/report assignments: A list of papers that can be assigned for reading and writing a report, plus suggested assignment wording
- Writing assignments: A list of writing assignments to facilitate learning the material.

<!-- PDF_PAGE: 18 -->

# PDF p. 18

This diverse set of projects and other student exercises enables the instructor to use the book as one component in a rich and varied learning experience and to tailor a course plan to meet the specific needs of the instructor and students. See Appendix A in this book for details.

## Acknowledgments

This new edition has benefited from review by a number of people, who gave generously of their time and expertise. The following professors and instructors reviewed all or a large part of the manuscript: Bernardo Palazzi (Brown University), Jean Mayo (Michigan Technological University), Scott Kerlin (University of North Dakota), Philip Campbell (Ohio University), Scott Burgess (Humboldt State University), Stanley Wine (Hunter College/CUNY), and E. Mauricio Angee (Florida International University).

Thanks also to the many people who provided detailed technical reviews of one or more chapters: Umair Manzoor (UmZ), Adewumi Olatunji (FAGOSI Systems, Nigeria), Rob Meijer, Robin Goodchil, Greg Barnes (Inviolate Security LLC), Arturo Busleiman (Buanzo Consulting), Ryan M. Speers (Dartmouth College), Wynand van Staden (School of Computing, University of South Africa), Oh Sieng Chye, Michael Gromek, Samuel Weisberger, Brian Smithson (Ricoh Americas Corp, CISSP), Josef B. Weiss (CISSP), Robbert-Frank Ludwig (Veenendaal, ActStamp Information Security), William Perry, Daniela Zamfiroiu (CISSP), Rodrigo Ristow Branco, George Chetcuti (Technical Editor, TechGenix), Thomas Johnson (Director of Information Security at a banking holding company in Chicago, CISSP), Robert Yanus (CISSP), Rajiv Dasmohapatra (Wipro Ltd), Dirk Kotze, Ya'akov Yehudi, and Stanley Wine (Adjunct Lecturer, Computer Information Systems Department, Zicklin School of Business, Baruch College).

Dr. Lawrie Brown would first like to thank Bill Stallings for the pleasure of working with him to produce this text. I would also like to thank my colleagues in the School of Engineering and Information Technology, UNSW Canberra at the Australian Defence Force Academy for their encouragement and support. In particular, thanks to Gideon Creech, Edward Lewis, and Ben Whitham for discussion and review of some of the chapter content.

Finally, we would like to thank the many people responsible for the publication of the book, all of whom did their usual excellent job. This includes the staff at Pearson, particularly our editor Tracy Johnson, with support from Carole Snyder, Erin Sullivan, and Rajul Jain. Also Mahalakshmi Usha and the team at Integra for their support with the production of the book. Thanks also to the marketing and sales staffs at Pearson, without whose efforts this book would not be in front of you.
