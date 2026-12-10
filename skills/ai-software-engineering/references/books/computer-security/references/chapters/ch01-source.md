# Overview

<!-- PDF_PAGE: 37 -->

# PDF p. 37

## Chapter 1 Overview

1. 1.1 Computer Security Concepts
1. A Definition of Computer Security
2. Examples
3. The Challenges of Computer Security
4. A Model for Computer Security
2. 1.2 Threats, Attacks, and Assets
1. Threats and Attacks
2. Threats and Assets
3. 1.3 Security Functional Requirements
4. 1.4 Fundamental Security Design Principles
5. 1.5 Attack Surfaces and Attack Trees
1. Attack Surfaces
2. Attack Trees
6. 1.6 Computer Security Strategy
1. Security Policy
2. Security Implementation
3. Assurance and Evaluation
7. 1.7 Standards
8. 1.8 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Describe the key security requirements of confidentiality, integrity, and availability.
- Discuss the types of security threats and attacks that must be dealt with and give examples of the types of threats and attacks that apply to different categories of computer and network assets.
- Summarize the functional requirements for computer security.
- Explain the fundamental security design principles.
- Discuss the use of attack surfaces and attack trees.
- Understand the principle aspects of a comprehensive security strategy.

This chapter provides an overview of computer security. We begin with a discussion of what we mean by computer security. In essence, computer security deals with computer-related assets that are subject to a variety of threats and the various measures that are taken to protect those assets. Accordingly, the next section of this chapter provides a brief overview of the categories of computer-related assets that users and system managers wish to preserve and protect and offers a look at the various threats and attacks that can be made on those assets. Then, we survey the measures that can be taken to deal with such threats and attacks. This we do from three different viewpoints in Sections 1.3 through 1.5. We then lay out in general terms a computer security strategy.

The focus of this chapter, and indeed this book, is on three fundamental questions:

<!-- PDF_PAGE: 38 -->

# PDF p. 38

1. What assets do we need to protect?
2. How are those assets threatened?
3. What can we do to counter those threats?

<!-- PDF_PAGE: 39 -->

# PDF p. 39

## 1.1 Computer Security Concepts

## A Definition of Computer Security

The NIST Internal/Interagency Report NISTIR 7298 ( Glossary of Key Information Security Terms , July 2019) defines the term computer security as follows:

Computer Security: Measures and controls that ensure confidentiality, integrity, and availability of information processed and stored by a computer, including hardware, software, firmware, information data, and telecommunications.

This definition introduces three key objectives that are at the heart of computer security:

- Confidentiality: This term covers two related concepts:
- o Data confidentiality: 1 Assures that private or confidential information is not made available or disclosed to unauthorized individuals.
- o Privacy: Assures that individuals control or influence what information related to them may be collected and stored and by whom and to whom that information may be disclosed.
- Integrity: This term covers two related concepts:
- o Data integrity: Assures that information and programs are changed only in a specified and authorized manner.
- o System integrity: Assures that a system performs its intended function in an unimpaired manner, free from deliberate or inadvertent unauthorized manipulation of the system.
- Availability: Assures that systems work promptly and service is not denied to authorized users.

These three concepts form what is often referred to as the CIA triad . The three concepts embody the fundamental security objectives for both data and information and computing services. For example, the NIST standard FIPS 199 ( Standards for Security Categorization of Federal Information and Information Systems , February 2004) lists confidentiality, integrity, and availability as the three security objectives for information and information systems. FIPS 199 provides a useful characterization of these three objectives in terms of requirements and the definition of a loss of security in each category:

These three concepts form what is often referred to as the CIA triad . The three concepts embody the fundamental security objectives for both data and information and computing services. For example, the NIST standard FIPS 199 ( Standards for Security Categorization of Federal Information and Information Systems , February 2004) lists confidentiality, integrity, and availability as the three security objectives for information and information systems. FIPS 199 provides a useful characterization of these three objectives in terms of requirements and the definition of a loss of security in each category:

- Confidentiality : Preserving authorized restrictions on information access and disclosure, including means for protecting personal privacy and proprietary information. A loss of confidentiality is the unauthorized disclosure of information.

<!-- PDF_PAGE: 40 -->

# PDF p. 40

- Integrity : Guarding against improper information modification or destruction, including ensuring information nonrepudiation and authenticity. A loss of integrity is the unauthorized modification or destruction of information.
- Availability: Ensuring timely and reliable access to and use of information. A loss of availability is the disruption of access to or use of information or an information system.

Although the use of the CIA triad to define security objectives is well established, some in the security field feel that additional concepts are needed to present a complete picture (see Figure 1.1). Two of the most commonly mentioned are as follows:

- Authenticity: The property of being genuine and being able to be verified and trusted; confidence in the validity of a transmission, a message, or a message originator. This means verifying that users are who they say they are and that each input arriving at the system came from a trusted source.
- Accountability: The security goal that generates the requirement for actions of an entity to be traced uniquely to that entity. This supports nonrepudiation, deterrence, fault isolation, intrusion detection and prevention, and after-action recovery and legal action. Because truly secure systems are not yet an achievable goal, we must be able to trace a security breach to a responsible party. Systems must keep records of their activities to permit later forensic analysis to trace security breaches or to aid in transaction disputes.

Note that FIPS 199 includes authenticity under integrity.

Figure 1.1 Essential Network and Computer Security Requirements



### Visual source notes

Figure 1.1 places confidentiality, integrity, availability, authenticity, and accountability around data and services.

[Original PDF p. 40 — asset-p0040-01 no Drive](https://drive.google.com/file/d/1HwtUOnc_pA6oYKKu3T-vqh2xYWLxMvfy/view?usp=drivesdk) `Imagens/computer-security/asset-p0040-01.png` · [Original PDF p. 40 — check-p0040 no Drive](https://drive.google.com/file/d/1AOIXQ2gs_UM41AnU1VvTa7LpIIW7-l6R/view?usp=drivesdk) `Imagens/computer-security/check-p0040.png`

<!-- PDF_PAGE: 41 -->

# PDF p. 41

Examples
We now provide some examples of applications that illustrate the requirements just
enumerated.2 For these examples, we use three levels of impact on organizations or
individuals should there be a breach of security (i.e., a loss of confidentiality, integrity, or
availability). These levels are defined in FIPS 199:

    •   Low: The loss could be expected to have a limited adverse effect on organizational
        operations, organizational assets, or individuals. A limited adverse effect means that,
        for example, the loss of confidentiality, integrity, or availability might (i) cause a
        degradation in mission capability to an extent and duration that the organization is
        able to perform its primary functions, but the effectiveness of the functions is
        noticeably reduced; (ii) result in minor damage to organizational assets; (iii) result in
        minor financial loss; or (iv) result in minor harm to individuals.
    •   Moderate: The loss could be expected to have a serious adverse effect on
        organizational operations, organizational assets, or individuals. A serious adverse
        effect means that, for example, the loss might (i) cause a significant degradation in
        mission capability to an extent and duration that the organization is able to perform its
        primary functions, but the effectiveness of the functions is significantly reduced; (ii)
        result in significant damage to organizational assets; (iii) result in significant financial
        loss; or (iv) result in significant harm to individuals that does not involve loss of life
        or serious life-threatening injuries.
    •   High: The loss could be expected to have a severe or catastrophic adverse effect on
        organizational operations, organizational assets, or individuals. A severe or
        catastrophic adverse effect means that, for example, the loss might (i) cause a severe
        degradation in or loss of mission capability to an extent and duration that the
        organization is not able to perform one or more of its primary functions; (ii) result in
        major damage to organizational assets; (iii) result in major financial loss; or (iv) result
        in severe or catastrophic harm to individuals involving loss of life or serious life-
        threatening injuries.

Confidentiality

Student grade information is an asset whose confidentiality is considered to be highly
important by students. In the United States, the release of such information is regulated by the
Family Educational Rights and Privacy Act (FERPA). Grade information should be available
only to students, their parents, and employees who require the information to do their job.
Student enrollment information may have a moderate confidentiality rating. While still
covered by FERPA, this information is seen by more people on a daily basis, is less likely to
be targeted than grade information, and results in less damage if disclosed. Directory
information, such as lists of students or faculty or departmental lists, may be assigned a low
confidentiality rating or indeed no rating. This information is typically freely available to the
public and published on a school’s website.

Integrity

Several aspects of integrity are illustrated by the example of a hospital patient’s allergy
information stored in a database. The doctor should be able to trust that the information is
correct and current. Now, suppose an employee (e.g., a nurse) who is authorized to view and
update this information deliberately falsifies the data to cause harm to the hospital. The
database needs to be restored to a trusted state quickly, and it should be possible to trace the

                                         Page 41 of 1641

[Original PDF p. 41 — check-p0041 no Drive](https://drive.google.com/file/d/1fFeK3SNsT3W3VXUAx0pEAQQ9ldNYdkZu/view?usp=drivesdk) `Imagens/computer-security/check-p0041.png`

<!-- PDF_PAGE: 42 -->

# PDF p. 42

error back to the person responsible. Patient allergy information is an example of an asset
with a high requirement for integrity. Inaccurate information could result in serious harm or
death to a patient and expose the hospital to massive liability.

An example of an asset that may be assigned a moderate level of integrity requirement is a
website that offers a forum to registered users to discuss some specific topic. Either a
registered user or a hacker could falsify some entries or deface the website. If the forum
exists only for the enjoyment of the users, brings in little or no advertising revenue, and is not
used for something important such as research, then potential damage is not severe. The
website administrator may experience some data, financial, and time loss.

An example of a low-integrity requirement is an anonymous online poll. Many websites, such
as news organizations, offer these polls to their users with very few safeguards. However, the
inaccuracy and unscientific nature of such polls is well understood

Availability

The more critical a component or service is, the higher the level of availability required.
Consider a system that provides authentication services for critical systems, applications, and
devices. An interruption of service results in the inability of customers to access computing
resources and staff to access the resources they need to perform critical tasks. The loss of the
service translates into a large financial loss in lost employee productivity and potential
customer loss.

An example of an asset that would typically be rated as having a moderate availability
requirement is a public website for a university that provides information for current and
prospective students and donors. Such a site is not a critical component of the university’s
information system, but its unavailability will cause some embarrassment.

An online telephone directory lookup application would be classified as a low availability
requirement. Although the temporary loss of the application may be an annoyance, there are
other ways to access the information, such as a hardcopy directory or the operator.




                                        Page 42 of 1641

[Original PDF p. 42 — check-p0042 no Drive](https://drive.google.com/file/d/1vx_Vkuo5E627wIEaZrRF9zSfd0Mz7zjP/view?usp=drivesdk) `Imagens/computer-security/check-p0042.png`

<!-- PDF_PAGE: 43 -->

# PDF p. 43

## The Challenges of Computer Security

Computer security is both fascinating and complex. Some of the reasons are as follows:

1. Computer security is not as simple as it might first appear to the novice. The requirements seem to be straightforward; indeed, most of the major requirements for security services can be given self-explanatory one-word labels: confidentiality, authentication, nonrepudiation, and integrity. But the mechanisms used to meet those requirements can be quite complex, and understanding them may involve rather subtle reasoning.
2. In developing a particular security mechanism or algorithm, one must always consider potential attacks on those security features. In many cases, successful attacks are designed by looking at the problem in a completely different way and therefore exploiting an unexpected weakness in the mechanism.
3. Because of Point 2, the procedures used to provide particular services are often counterintuitive. Typically, a security mechanism is complex, and it is not obvious from the statement of a particular requirement that such elaborate measures are needed. Only when the various aspects of the threat are considered do elaborate security mechanisms make sense.
4. Once various security mechanisms have been designed, it is necessary to decide where to use them. This is true both in terms of physical placement (e.g., at what points in a network are certain security mechanisms needed) and in a logical sense (e.g., at what layer or layers of an architecture such as TCP/IP [Transmission Control Protocol/Internet Protocol] should mechanisms be placed).
5. Security mechanisms typically involve more than a particular algorithm or protocol. They also require that participants possess some secret information (e.g., an encryption key), which raises questions about the creation, distribution, and protection of that secret information. There may also be a reliance on communications protocols whose behavior may complicate the task of developing the security mechanism. For example, if the proper functioning of the security mechanism requires setting time limits on the transit time of a message from sender to receiver, then any protocol or network that introduces variable, unpredictable delays may render such time limits meaningless.
6. Computer security is essentially a battle of wits between a perpetrator who tries to find holes and the designer or administrator who tries to close them. The great advantage that the attacker has is that they need only find a single weakness, while the designer must find and eliminate all weaknesses to achieve perfect security.
7. There is a natural tendency on the part of users and system managers to perceive little benefit from security investment until a security failure occurs.
8. Security requires regular, even constant, monitoring, and this is difficult in today's short-term, overloaded environment.
9. Security is still too often an afterthought and is incorporated into a system after the design is complete, rather than being an integral part of the design process.
10. Many users and even security administrators view strong security as an impediment to efficient and user-friendly operation of an information system or use of information.

The difficulties just enumerated will be encountered in numerous ways as we examine the various security threats and mechanisms throughout this book.

<!-- PDF_PAGE: 44 -->

# PDF p. 44

A Model for Computer Security

We now introduce some terminology that will be useful throughout the book. Table 1.1
defines terms and Figure 1.2, based on [CCPS12a], shows the relationship among some of
these terms. We start with the concept of a system resource or asset that users and owners
wish to protect. The assets of a computer system can be categorized as follows:

   •     Hardware: Including computer systems and other data processing, data storage, and
         data communications devices.
   •     Software: Including the operating system, system utilities, and applications.
   •     Data: Including files and databases, as well as security-related data, such as password
         files.
   •     Communication facilities and networks: Local and wide area network
         communication links, bridges, routers, and so on.

Table 1.1
Computer Security Terminology

Adversary (threat agent)

Individual, group, organization, or government that conducts or has the intent to conduct
detrimental activities.

Attack

Any kind of malicious activity that attempts to collect, disrupt, deny, degrade, or destroy
information system resources or the information itself.

Countermeasure

A device or technique that has as its objective the impairment of the operational effectiveness
of undesirable or adversarial activity, or the prevention of espionage, sabotage, theft, or
unauthorized access to or use of sensitive information or information systems.

Risk

A measure of the extent to which an entity is threatened by a potential circumstance or event,
and typically a function of 1) the adverse impacts that would arise if the circumstance or
event occurs; and 2) the likelihood of occurrence.

Security Policy

A set of criteria for the provision of security services. It defines and constrains the activities
of a data processing facility in order to maintain a condition of security for systems and data.

System Resource (Asset)

A major application, general support system, high impact program, physical plant, mission
critical system, personnel, equipment, or a logically related group of systems.

Threat

                                         Page 44 of 1641

[Original PDF p. 44 — check-p0044 no Drive](https://drive.google.com/file/d/1CIuztTVq1Zb9O8BukSXveE8eeiT6ZCzi/view?usp=drivesdk) `Imagens/computer-security/check-p0044.png`

<!-- PDF_PAGE: 45 -->

# PDF p. 45

Any circumstance or event with the potential to adversely impact organizational operations (including mission, functions, image, or reputation), organizational assets, individuals, other organizations, or the Nation through an information system via unauthorized access, destruction, disclosure, modification of information, and/or denial of service.

## Vulnerability

Weakness in an information system, system security procedures, internal controls, or implementation that could be exploited or triggered by a threat source.

Figure 1.2

## Security Concepts and Relationships



In the context of security, our concern is with the vulnerabilities of system resources. [NRC02] lists the following general categories of vulnerabilities of a computer system or network asset:

- The system can be corrupted so that it does the wrong thing or gives wrong answers. For example, stored data values may differ from what they should be because they have been improperly modified.
- The system can become leaky . For example, someone who should not have access to some or all of the information available through the network obtains such access.
- The system can become unavailable or very slow. That is, using the system or network becomes impossible or impractical.

These three general types of vulnerability correspond to the concepts of integrity, confidentiality, and availability, enumerated earlier in this section.

### Visual source notes

Owners value assets and apply countermeasures to reduce risk. Threat agents cause threats that increase risk.

[Original PDF p. 45 — asset-p0045-01 no Drive](https://drive.google.com/file/d/1vN5jOIJdQVYZEhPJCNLUBc3kf7_TsV8g/view?usp=drivesdk) `Imagens/computer-security/asset-p0045-01.png` · [Original PDF p. 45 — check-p0045 no Drive](https://drive.google.com/file/d/11iXrvcFYXhkgPvVi778L_x_8VvtMHVUA/view?usp=drivesdk) `Imagens/computer-security/check-p0045.png`

<!-- PDF_PAGE: 46 -->

# PDF p. 46

Corresponding to the various types of vulnerabilities of a system resource are threats that are capable of exploiting those vulnerabilities. A threat represents a potential security harm to an asset. An attack is a threat that is carried out (threat action) and, if successful, leads to an undesirable violation of security, or threat consequence. The agent carrying out the attack is referred to as an attacker or threat agent. We can distinguish two types of attacks:

- Active attack: An attempt to alter system resources or affect their operation.
- Passive attack: An attempt to learn or make use of system information that does not affect system resources.
- We can also classify attacks based on the origin of the attack:
- Inside attack: Initiated by an entity inside the security perimeter (an 'insider'). The insider is authorized to access system resources but uses them in a way not approved by those who granted the authorization.
- Outside attack: Initiated from outside the perimeter by an unauthorized or illegitimate user of the system (an 'outsider'). On the Internet, potential outside attackers range from amateur pranksters to organized criminals, international terrorists, and hostile governments.

Finally, a countermeasure is any means taken to deal with a security attack. Ideally, a countermeasure can be devised to prevent a particular type of attack from succeeding. When prevention is not possible or fails in some instance, the goal is to detect the attack and then recover from the effects of the attack. A countermeasure may itself introduce new vulnerabilities. In any case, residual vulnerabilities may remain after the imposition of countermeasures. Such vulnerabilities may be exploited by threat agents representing a residual level of risk to the assets. Owners will seek to minimize that risk given other constraints.

<!-- PDF_PAGE: 47 -->

# PDF p. 47

## 1.2 Threats, Attacks, and Assets

We now turn to a more detailed look at threats, attacks, and assets. First, we look at the types of security threats that must be dealt with, and then we give some examples of the types of threats that apply to different categories of assets.

## Threats and Attacks

Table 1.2, based on RFC 4949, describes four kinds of threat consequences and lists the kinds of attacks that result in each consequence.

Table 1.2

## Threat Consequences and the Types of Threat Actions that Cause Each Consequence

| Threat Consequence                                                                                                          | Threat Action (Attack)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Unauthorized Disclosure A circumstance or event whereby an entity gains unauthorized access to data.                        | Exposure: Sensitive data are directly released to an unauthorized entity. Interception: An unauthorized entity directly accesses sensitive data traveling between authorized sources and destinations. Inference: A threat action whereby an unauthorized entity indirectly accesses sensitive data (but not necessarily the data contained in the communication) by reasoning from characteristics or by-products of communications. Intrusion: An unauthorized entity gains access to sensitive data by circumventing a system's security protections. |
| Deception A circumstance or event that may result in an authorized entity receiving false data and believing it to be true. | Masquerade: An unauthorized entity gains access to a system or performs a malicious act by posing as an authorized entity. Falsification: False data deceive an authorized entity. Repudiation: An entity deceives another by falsely denying responsibility for an act.                                                                                                                                                                                                                                                                                 |
| Disruption A circumstance or event that interrupts or prevents the correct operation of system services and functions.      | Incapacitation: Prevents or interrupts system operation by disabling a system component. Corruption: Undesirably alters system operation by adversely modifying system functions or data.                                                                                                                                                                                                                                                                                                                                                                |

[Original PDF p. 47 — check-p0047 no Drive](https://drive.google.com/file/d/1evZwt8_pYMWc_v1JU9GKMg_VF53t2oUM/view?usp=drivesdk) `Imagens/computer-security/check-p0047.png`

<!-- PDF_PAGE: 48 -->

# PDF p. 48

Obstruction: A threat action that interrupts
                                               delivery of system services by hindering system
                                               operation.
Usurpation                                     Misappropriation: An entity assumes
                                               unauthorized logical or physical control of a
A circumstance or event that results in        system resource.
control of system services or functions by an
unauthorized entity.                          Misuse: Causes a system component to perform a
                                              function or service that is detrimental to system
                                              security.

Unauthorized disclosure is a threat to confidentiality. The following types of attacks can
result in this threat consequence:

   •   Exposure: This can be deliberate, as when an insider intentionally releases sensitive
       information, such as credit card numbers, to an outsider. It can also be the result of a
       human, hardware, or software error, which results in an entity gaining unauthorized
       knowledge of sensitive data. There have been numerous instances of this, such as
       universities accidentally posting confidential student information on the Web.
   •   Interception: Interception is a common attack in the context of communications. On
       a shared local area network (LAN), such as a wireless LAN or a broadcast Ethernet,
       any device attached to the LAN can receive a copy of packets intended for another
       device. On the Internet, a determined hacker can gain access to e-mail traffic and
       other data transfers. All of these situations create the potential for unauthorized access
       to data.
   •   Inference: An example of inference is known as traffic analysis, in which an
       adversary is able to gain information from observing the pattern of traffic on a
       network, such as the amount of traffic between particular pairs of hosts on the
       network. Another example is the inference of detailed information from a database by
       a user who has only limited access; this is accomplished by repeated queries whose
       combined results enable inference.
   •   Intrusion: An example of intrusion is an adversary gaining unauthorized access to
       sensitive data by overcoming the system’s access control protections.

Deception is a threat to either system integrity or data integrity. The following types of
attacks can result in this threat consequence:

   •   Masquerade: One example of masquerade is an attempt by an unauthorized user to
       gain access to a system by posing as an authorized user; this could happen if the
       unauthorized user has learned another user’s logon ID and password. Another
       example is malicious logic, such as a Trojan horse, which appears to perform a useful
       or desirable function but actually gains unauthorized access to system resources or
       tricks a user into executing other malicious logic.
   •   Falsification: This refers to the altering or replacing of valid data or the introduction
       of false data into a file or database. For example, a student may alter their grades on a
       school database.
   •   Repudiation: In this case, a user either denies sending data or denies receiving or
       possessing the data.

Disruption is a threat to availability or system integrity. The following types of attacks can
result in this threat consequence:

                                        Page 48 of 1641

[Original PDF p. 48 — check-p0048 no Drive](https://drive.google.com/file/d/1RefmCW2UXOnQ_jrRX-9yRCXQElu9rbc6/view?usp=drivesdk) `Imagens/computer-security/check-p0048.png`

<!-- PDF_PAGE: 49 -->

# PDF p. 49

- Incapacitation : This is an attack on system availability. This could occur as a result of physical destruction of or damage to system hardware. More typically, malicious software, such as Trojan horses, viruses, or worms, could operate in such a way as to disable a system or some of its services.
- Corruption: This is an attack on system integrity. Malicious software in this context could operate in such a way that system resources or services function in an unintended manner. Or a user could gain unauthorized access to a system and modify some of its functions. An example of the latter is a user placing backdoor logic in the system to provide subsequent access to a system and its resources by other than the usual procedure.
- Obstruction: One way to obstruct system operation is to interfere with communications by disabling communication links or altering communication control information. Another way is to overload the system by placing excess burden on communication traffic or processing resources.

Usurpation is a threat to system integrity. The following types of attacks can result in this threat consequence:

- Misappropriation : This can include theft of service. An example is a distributed denial of service attack, when malicious software is installed on a number of hosts to be used as platforms to launch traffic at a target host. In this case, the malicious software makes unauthorized use of processor and operating system resources.
- Misuse: Misuse can occur by means of either malicious logic or a hacker who has gained unauthorized access to a system. In either case, security functions can be disabled or thwarted.

<!-- PDF_PAGE: 50 -->

# PDF p. 50

Examples

We now provide some examples of applications that illustrate the requirements just
enumerated.2 For these examples, we use three levels of impact on organizations or
individuals should there be a breach of security (i.e., a loss of confidentiality, integrity, or
availability). These levels are defined in FIPS 199:

    •   Low: The loss could be expected to have a limited adverse effect on organizational
        operations, organizational assets, or individuals. A limited adverse effect means that,
        for example, the loss of confidentiality, integrity, or availability might (i) cause a
        degradation in mission capability to an extent and duration that the organization is
        able to perform its primary functions, but the effectiveness of the functions is
        noticeably reduced; (ii) result in minor damage to organizational assets; (iii) result in
        minor financial loss; or (iv) result in minor harm to individuals.
    •   Moderate: The loss could be expected to have a serious adverse effect on
        organizational operations, organizational assets, or individuals. A serious adverse
        effect means that, for example, the loss might (i) cause a significant degradation in
        mission capability to an extent and duration that the organization is able to perform its
        primary functions, but the effectiveness of the functions is significantly reduced; (ii)
        result in significant damage to organizational assets; (iii) result in significant financial
        loss; or (iv) result in significant harm to individuals that does not involve loss of life
        or serious life-threatening injuries.
    •   High: The loss could be expected to have a severe or catastrophic adverse effect on
        organizational operations, organizational assets, or individuals. A severe or
        catastrophic adverse effect means that, for example, the loss might (i) cause a severe
        degradation in or loss of mission capability to an extent and duration that the
        organization is not able to perform one or more of its primary functions; (ii) result in
        major damage to organizational assets; (iii) result in major financial loss; or (iv) result
        in severe or catastrophic harm to individuals involving loss of life or serious life-
        threatening injuries.

Confidentiality

Student grade information is an asset whose confidentiality is considered to be highly
important by students. In the United States, the release of such information is regulated by the
Family Educational Rights and Privacy Act (FERPA). Grade information should be available
only to students, their parents, and employees who require the information to do their job.
Student enrollment information may have a moderate confidentiality rating. While still
covered by FERPA, this information is seen by more people on a daily basis, is less likely to
be targeted than grade information, and results in less damage if disclosed. Directory
information, such as lists of students or faculty or departmental lists, may be assigned a low
confidentiality rating or indeed no rating. This information is typically freely available to the
public and published on a school’s website.

Integrity

Several aspects of integrity are illustrated by the example of a hospital patient’s allergy
information stored in a database. The doctor should be able to trust that the information is
correct and current. Now, suppose an employee (e.g., a nurse) who is authorized to view and
update this information deliberately falsifies the data to cause harm to the hospital. The
database needs to be restored to a trusted state quickly, and it should be possible to trace the

                                         Page 50 of 1641

[Original PDF p. 50 — check-p0050 no Drive](https://drive.google.com/file/d/1Ym4483jyEG0m_K6MTl54CCDUSSyzaPnT/view?usp=drivesdk) `Imagens/computer-security/check-p0050.png`

<!-- PDF_PAGE: 51 -->

# PDF p. 51

error back to the person responsible. Patient allergy information is an example of an asset
with a high requirement for integrity. Inaccurate information could result in serious harm or
death to a patient and expose the hospital to massive liability.

An example of an asset that may be assigned a moderate level of integrity requirement is a
website that offers a forum to registered users to discuss some specific topic. Either a
registered user or a hacker could falsify some entries or deface the website. If the forum
exists only for the enjoyment of the users, brings in little or no advertising revenue, and is not
used for something important such as research, then potential damage is not severe. The
website administrator may experience some data, financial, and time loss.

An example of a low-integrity requirement is an anonymous online poll. Many websites, such
as news organizations, offer these polls to their users with very few safeguards. However, the
inaccuracy and unscientific nature of such polls is well un



Availability

The more critical a component or service is, the higher the level of availability required.
Consider a system that provides authentication services for critical systems, applications, and
devices. An interruption of service results in the inability of customers to access computing
resources and staff to access the resources they need to perform critical tasks. The loss of the
service translates into a large financial loss in lost employee productivity and potential
customer loss.

An example of an asset that would typically be rated as having a moderate availability
requirement is a public website for a university that provides information for current and
prospective students and donors. Such a site is not a critical component of the university’s
information system, but its unavailability will cause some embarrassment.

An online telephone directory lookup application would be classified as a low availability
requirement. Although the temporary loss of the application may be an annoyance, there are
other ways to access the information, such as a hardcopy directory or the operator.




                                        Page 51 of 1641

[Original PDF p. 51 — check-p0051 no Drive](https://drive.google.com/file/d/1OZm4NyCkkKDttMysZeZiBpNPwvlVJ5Cw/view?usp=drivesdk) `Imagens/computer-security/check-p0051.png`

<!-- PDF_PAGE: 52 -->

# PDF p. 52

## Threats and Attacks

Table 1.2, based on RFC 4949, describes four kinds of threat consequences and lists the kinds of attacks that result in each consequence.

Table 1.2 Threat Consequences and the Types of Threat Actions that Cause Each Consequence

| Threat Consequence                                                                                                          | Threat Action (Attack)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Unauthorized Disclosure A circumstance or event whereby an entity gains unauthorized access to data.                        | Exposure: Sensitive data are directly released to an unauthorized entity. Interception: An unauthorized entity directly accesses sensitive data traveling between authorized sources and destinations. Inference: A threat action whereby an unauthorized entity indirectly accesses sensitive data (but not necessarily the data contained in the communication) by reasoning from characteristics or by-products of communications. Intrusion: An unauthorized entity gains access to sensitive data by circumventing a system's security protections. |
| Deception A circumstance or event that may result in an authorized entity receiving false data and believing it to be true. | Masquerade: An unauthorized entity gains access to a system or performs a malicious act by posing as an authorized entity. Falsification: False data deceive an authorized entity. Repudiation: An entity deceives another by falsely denying responsibility for an act.                                                                                                                                                                                                                                                                                 |
| Disruption A circumstance or event that interrupts or prevents the correct operation of system services and functions.      | Incapacitation: Prevents or interrupts system operation by disabling a system component. Corruption: Undesirably alters system operation by adversely modifying system functions or data. Obstruction: A threat action that interrupts delivery of system services by hindering system operation.                                                                                                                                                                                                                                                        |
| Usurpation A circumstance or event that results in control of system services or functions by an unauthorized entity.       | Misappropriation: An entity assumes unauthorized logical or physical control of a system resource.                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

[Original PDF p. 52 — check-p0052 no Drive](https://drive.google.com/file/d/1rncL4ow-bxwusUAKTjM8thyYm6XZczgC/view?usp=drivesdk) `Imagens/computer-security/check-p0052.png`

<!-- PDF_PAGE: 53 -->

# PDF p. 53

Source

: Based on RFC 4949

Unauthorized disclosure is a threat to confidentiality. The following types of attacks can result in this threat consequence:

- Exposure: This can be deliberate, as when an insider intentionally releases sensitive information, such as credit card numbers, to an outsider. It can also be the result of a human, hardware, or software error, which results in an entity gaining unauthorized knowledge of sensitive data. There have been numerous instances of this, such as universities accidentally posting confidential student information on the Web.
- Interception: Interception is a common attack in the context of communications. On a shared local area network (LAN), such as a wireless LAN or a broadcast Ethernet, any device attached to the LAN can receive a copy of packets intended for another device. On the Internet, a determined hacker can gain access to e-mail traffic and other data transfers. All of these situations create the potential for unauthorized access to data.
- Inference: An example of inference is known as traffic analysis, in which an adversary is able to gain information from observing the pattern of traffic on a network, such as the amount of traffic between particular pairs of hosts on the network. Another example is the inference of detailed information from a database by a user who has only limited access; this is accomplished by repeated queries whose combined results enable inference.
- Intrusion : An example of intrusion is an adversary gaining unauthorized access to sensitive data by overcoming the system's access control protections.

Deception is a threat to either system integrity or data integrity. The following types of attacks can result in this threat consequence:

- Masquerade: One example of masquerade is an attempt by an unauthorized user to gain access to a system by posing as an authorized user; this could happen if the unauthorized user has learned another user's logon ID and password. Another example is malicious logic, such as a Trojan horse, which appears to perform a useful or desirable function but actually gains unauthorized access to system resources or tricks a user into executing other malicious logic.
- Falsification : This refers to the altering or replacing of valid data or the introduction of false data into a file or database. For example, a student may alter their grades on a school database.
- Repudiation : In this case, a user either denies sending data or denies receiving or possessing the data.

Disruption is a threat to availability or system integrity. The following types of attacks can result in this threat consequence:

- Incapacitation : This is an attack on system availability. This could occur as a result of physical destruction of or damage to system hardware. More typically, malicious

Misuse: Causes a system component to perform a function or service that is detrimental to system security.

<!-- PDF_PAGE: 54 -->

# PDF p. 54

- software, such as Trojan horses, viruses, or worms, could operate in such a way as to disable a system or some of its services.
- Corruption: This is an attack on system integrity. Malicious software in this context could operate in such a way that system resources or services function in an unintended manner. Or a user could gain unauthorized access to a system and modify some of its functions. An example of the latter is a user placing backdoor logic in the system to provide subsequent access to a system and its resources by other than the usual procedure.
- Obstruction: One way to obstruct system operation is to interfere with communications by disabling communication links or altering communication control information. Another way is to overload the system by placing excess burden on communication traffic or processing resources.

Usurpation is a threat to system integrity. The following types of attacks can result in this threat consequence:

- Misappropriation : This can include theft of service. An example is a distributed denial of service attack, when malicious software is installed on a number of hosts to be used as platforms to launch traffic at a target host. In this case, the malicious software makes unauthorized use of processor and operating system resources.
- Misuse: Misuse can occur by means of either malicious logic or a hacker who has gained unauthorized access to a system. In either case, security functions can be disabled or thwarted.

<!-- PDF_PAGE: 55 -->

# PDF p. 55

Threats and Assets
The assets of a computer system can be categorized as hardware, software, data, and
communication lines and networks. In this subsection, we briefly describe these four
categories and relate these to the concepts of integrity, confidentiality, and availability
introduced in Section 1.1 (see Figure 1.3 and Table 1.3).

Figure 1.3 Scope of Computer Security




Note: This figure depicts security concerns other than physical security, including control of
access to computers systems, safeguarding of data transmitted over communications systems,
and safeguarding of stored data.

The two systems are shown by two blocks and the data has to be transmitted from one system
to the other. The 4 basic components of computer security can be read in the diagram as
follows. 1. Access to the data must be controlled (protection). 2. Access to the computer
facility must be controlled (user authentication). 3. Data must be securely transmitted through
networks (network security). 4. Sensitive files must be secure (file security). Within each
block, three circles depict the processes representing users. Further, two small rectangular
blocks are shown opposite to the circles receiving the data from the users where the data must
be protected. Two circles are shown below each block that depicts the case when the users
make requests. An arrow heading from these circles to the block suggests a guard between
the two.

Table 1.3 Computer and Network Assets, with Examples of Threats

                              Availability            Confidentiality              Integrity

                                         Page 55 of 1641

### Visual source notes

Guards protect computer access and mediate data protection, user authentication, and network security.

[Original PDF p. 55 — asset-p0055-01 no Drive](https://drive.google.com/file/d/1bXNw6qmXkBXKy6FB0Ej9iP1wO-4XYcbd/view?usp=drivesdk) `Imagens/computer-security/asset-p0055-01.png` · [Original PDF p. 55 — check-p0055 no Drive](https://drive.google.com/file/d/17LS2YOMJi8xYlaDx0TubMOmHbDlJLnXs/view?usp=drivesdk) `Imagens/computer-security/check-p0055.png`

<!-- PDF_PAGE: 56 -->

# PDF p. 56

Hardware Equipment is stolen or        An unencrypted      A door sensor is replaced
                    disabled, thus denying        USB drive is        with one that sends a closed
                    service.                      stolen.             status, regardless of actual
                                                                      door position, at certain
                                                                      times.
            Software Programs are deleted,        An unauthorized A working program is
                     denying access to users.     copy of software is modified, either to cause it
                                                  made.               to fail during execution or to
                                                                      cause it to do some
                                                                      unintended task.
                Data Files are deleted, denying   An unauthorized Existing files are modified
                     access to users.             read of data is     or new files are fabricated.
                                                  performed. An
                                                  analysis of
                                                  statistical data
                                                  reveals underlying
                                                  data.
  Communication Messages are destroyed or         Messages are read. Messages are modified,
      Lines and deleted. Communication            The traffic pattern delayed, reordered, or
      Networks lines or networks are              of messages is      duplicated. False messages
                rendered unavailable.             observed.           are fabricated.



Hardware

A major threat to computer system hardware is the threat to availability. Hardware is the most
vulnerable to attack and the least susceptible to automated controls. Threats include
accidental and deliberate damage to equipment as well as theft. The proliferation of personal
computers and workstations and the widespread use of LANs increase the potential for losses
in this area. Theft of USB drives can lead to loss of confidentiality. Physical and
administrative security measures are needed to deal with these threats.

Software

Software includes the operating system, utilities, and application programs. A key threat to
software is an attack on availability. Software, especially application software, is often easy
to delete. Software can also be altered or damaged to render it useless. Careful software
configuration management, which includes making backups of the most recent version of
software, can maintain high availability. A more difficult problem to deal with is software
modification that results in a program that still functions but that behaves differently than
before, which is a threat to integrity/authenticity. Computer viruses and related attacks fall
into this category. A final problem is protection against software piracy. Although certain
countermeasures are available, by and large the problem of unauthorized copying of software
has not been solved.

Data

Hardware and software security are typically concerns of computing center professionals or
individual concerns of personal computer users. A much more widespread problem is data


                                       Page 56 of 1641

[Original PDF p. 56 — check-p0056 no Drive](https://drive.google.com/file/d/1cSBziNFlvHw6sem85gsnRaTONFHSBgb7/view?usp=drivesdk) `Imagens/computer-security/check-p0056.png`

<!-- PDF_PAGE: 57 -->

# PDF p. 57

security, which involves files and other forms of data controlled by individuals, groups, and
business organizations.

Security concerns with respect to data are broad, encompassing availability, secrecy, and
integrity. In the case of availability, the concern is with the destruction of data files, which
can occur either accidentally or maliciously.

The obvious concern with secrecy is the unauthorized reading of data files or databases, and
this area has been the subject of perhaps more research and effort than any other area of
computer security. A less obvious threat to secrecy involves the analysis of data and
manifests itself in the use of so-called statistical databases, which provide summary or
aggregate information. Presumably, the existence of aggregate information does not threaten
the privacy of the individuals involved. However, as the use of statistical databases grows,
there is an increasing potential for disclosure of personal information. In essence,
characteristics of constituent individuals may be identified through careful analysis. For
example, if one table records the aggregate of the incomes of respondents A, B, C, and D and
another records the aggregate of the incomes of A, B, C, D, and E, the difference between the
two aggregates would be the income of E. This problem is exacerbated by the increasing
desire to combine data sets. In many cases, matching several sets of data for consistency at
different levels of aggregation requires access to individual units. Thus, the individual units,
which are the subject of privacy concerns, are available at various stages in the processing of
data sets.

Finally, data integrity is a major concern in most installations. Modifications to data files can
have consequences ranging from minor to disastrous.

Communication Lines and Networks

Network security attacks can be classified as passive attacks and active attacks. A passive
attack attempts to learn or make use of information from the system, but it does not affect
system resources. An active attack attempts to alter system resources or affect their operation.

Passive attacks are in the nature of eavesdropping on, or monitoring, transmissions. The goal
of the attacker is to obtain information that is being transmitted. Two types of passive attacks
are the release of message contents and traffic analysis.

The release of message contents is easily understood. A telephone conversation, an
electronic mail message, and a transferred file may contain sensitive or confidential
information. We would like to prevent an opponent from learning the contents of these
transmissions.

A second type of passive attack, traffic analysis, is more subtle. Suppose we had a way of
masking the contents of messages or other information traffic so opponents, even if they
captured the message, could not extract the information from it. The most common technique
for masking contents is encryption. If we had encryption protection in place, an opponent
might still be able to observe the pattern of these messages. The opponent could determine
the location and identity of communicating hosts and could observe the frequency and length
of messages being exchanged. This information might be useful in guessing the nature of the
communication that was taking place.




                                         Page 57 of 1641

[Original PDF p. 57 — check-p0057 no Drive](https://drive.google.com/file/d/1LZ44q4nqRSUg5kcodukAGrfL6KEGMqym/view?usp=drivesdk) `Imagens/computer-security/check-p0057.png`

<!-- PDF_PAGE: 58 -->

# PDF p. 58

Passive attacks are very difficult to detect because they do not involve any alteration of the data. Typically, the message traffic is sent and received in an apparently normal fashion and neither the sender nor receiver is aware that a third party has read the messages or observed the traffic pattern. However, it is feasible to prevent the success of these attacks, usually by means of encryption. Thus, the emphasis in dealing with passive attacks is on prevention rather than detection.

Active attacks involve some modification of the data stream or the creation of a false stream and can be subdivided into four categories: replay, masquerade, modification of messages, and denial of service.

Replay involves the passive capture of a data unit and its subsequent retransmission to produce an unauthorized effect.

A masquerade takes place when one entity pretends to be a different entity. A masquerade attack usually includes one of the other forms of active attack. For example, authentication sequences can be captured and replayed after a valid authentication sequence has taken place, thus enabling an authorized entity with few privileges to obtain extra privileges by impersonating an entity that has those privileges.

Modification of messages simply means that some portion of a legitimate message is altered, or that messages are delayed or reordered, to produce an unauthorized effect. For example, a message stating, 'Allow Abigail Flores to read confidential file accounts' is modified to say, 'Allow Isidora Martinez to read confidential file accounts.'

The denial of service prevents or inhibits the normal use or management of communication facilities. This attack may have a specific target; for example, an entity may suppress all messages directed to a particular destination (e.g., the security audit service). Another form of service denial is the disruption of an entire network, either by disabling the network or by overloading it with messages so as to degrade performance.

Active attacks present the opposite characteristics of passive attacks. Although passive attacks are difficult to detect, measures are available to prevent their success. On the other hand, it is quite difficult to prevent active attacks absolutely because to do so would require physical protection of all communication facilities and paths at all times. Instead, the goal is to detect them and to recover from any disruption or delays caused by them. Because the detection has a deterrent effect, it may also contribute to prevention.

<!-- PDF_PAGE: 59 -->

# PDF p. 59

1.3 Security Functional Requirements
There are a number of ways of classifying and characterizing the countermeasures that may
be used to reduce vulnerabilities and deal with threats to system assets. In this section, we
view countermeasures in terms of functional requirements, and we follow the classification
defined in FIPS 200 (Minimum Security Requirements for Federal Information and
Information Systems, March 2006). This standard enumerates 17 security-related areas with
regard to protecting the confidentiality, integrity, and availability of information systems and
the information processed, stored, and transmitted by those systems. The areas are defined in
Table 1.4.

Table 1.4 Security Requirements

Access Control: Limit information system access to authorized users, processes acting on
behalf of authorized users, or devices (including other information systems) and to the types
of transactions and functions that authorized users are permitted to exercise.

Awareness and Training: (i) Ensure that managers and users of organizational information
systems are made aware of the security risks associated with their activities and of the
applicable laws, regulations, and policies related to the security of organizational information
systems; and (ii) ensure that personnel are adequately trained to carry out their assigned
information security-related duties and responsibilities.

Audit and Accountability: (i) Create, protect, and retain information system audit records to
the extent needed to enable the monitoring, analysis, investigation, and reporting of unlawful,
unauthorized, or inappropriate information system activity; and (ii) ensure that the actions of
individual information system users can be uniquely traced to those users so they can be held
accountable for their actions.

Certification, Accreditation, and Security Assessments: (i) Periodically assess the security
controls in organizational information systems to determine if the controls are effective in
their application; (ii) develop and implement plans of action designed to correct deficiencies
and reduce or eliminate vulnerabilities in organizational information systems; (iii) authorize
the operation of organizational information systems and any associated information system
connections; and (iv) monitor information system security controls on an ongoing basis to
ensure the continued effectiveness of the controls.

Configuration Management: (i) Establish and maintain baseline configurations and
inventories of organizational information systems (including hardware, software, firmware,
and documentation) throughout the respective system development life cycles; and (ii)
establish and enforce security configuration settings for information technology products
employed in organizational information systems.

Contingency Planning: Establish, maintain, and implement plans for emergency response,
backup operations, and postdisaster recovery for organizational information systems to
ensure the availability of critical information resources and continuity of operations in
emergency situations.

Identification and Authentication: Identify information system users, processes acting on
behalf of users, or devices, and authenticate (or verify) the identities of those users, processes,
or devices, as a prerequisite to allowing access to organizational information systems.
                                        Page 59 of 1641

[Original PDF p. 59 — check-p0059 no Drive](https://drive.google.com/file/d/1Grk355DcEQwMcRG9hUwVI47vwsOgVnHL/view?usp=drivesdk) `Imagens/computer-security/check-p0059.png`

<!-- PDF_PAGE: 60 -->

# PDF p. 60

Incident Response: (i) Establish an operational incident-handling capability for organizational information systems that includes adequate preparation, detection, analysis, containment, recovery, and user-response activities; and (ii) track, document, and report incidents to appropriate organizational officials and/or authorities.

Maintenance: (i) Perform periodic and timely maintenance on organizational information systems; and (ii) provide effective controls on the tools, techniques, mechanisms, and personnel used to conduct information system maintenance.

Media Protection: (i) Protect information system media, both paper and digital; (ii) limit access to information on information system media to authorized users; and (iii) sanitize or destroy information system media before disposal or release for reuse.

Physical and Environmental Protection: (i) Limit physical access to information systems, equipment, and the respective operating environments to authorized individuals; (ii) protect the physical plant and support infrastructure for information systems; (iii) provide supporting utilities for information systems; (iv) protect information systems against environmental hazards; and (v) provide appropriate environmental controls in facilities containing information systems.

Planning: Develop, document, periodically update, and implement security plans for organizational information systems that describe the security controls in place or planned for the information systems and the rules of behavior for individuals accessing the information systems.

Personnel Security: (i) Ensure that individuals occupying positions of responsibility within organizations (including third-party service providers) are trustworthy and meet established security criteria for those positions; (ii) ensure that organizational information and information systems are protected during and after personnel actions such as terminations and transfers; and (iii) employ formal sanctions for personnel failing to comply with organizational security policies and procedures.

Risk Assessment: Periodically assess the risk to organizational operations (including mission, functions, image, or reputation), organizational assets, and individuals resulting from the operation of organizational information systems and the associated processing, storage, or transmission of organizational information.

Systems and Services Acquisition: (i) Allocate sufficient resources to adequately protect organizational information systems; (ii) employ system development life cycle processes that incorporate information security considerations; (iii) employ software usage and installation restrictions; and (iv) ensure that third-party providers employ adequate security measures to protect information, applications, and/or services outsourced from the organization.

System and Communications Protection: (i) Monitor, control, and protect organizational communications (i.e., information transmitted or received by organizational information systems) at the external boundaries and key internal boundaries of the information systems; and (ii) employ architectural designs, software development techniques, and systems engineering principles that promote effective information security within organizational information systems.

<!-- PDF_PAGE: 61 -->

# PDF p. 61

System and Information Integrity: (i) Identify, report, and correct information and information system flaws in a timely manner; (ii) provide protection from malicious code at appropriate locations within organizational information systems; and (iii) monitor infor

The requirements listed in FIPS 200 encompass a wide range of countermeasures to security vulnerabilities and threats. Roughly, we can divide these countermeasures into two categories: those that require computer security technical measures (covered in Parts One and Two), either hardware, software, or both; and those that are fundamentally management issues (covered in Part Three).

Each of the functional areas may involve both computer security technical measures and management measures. Functional areas that primarily require computer security technical measures include access control, identification and authentication, system and communication protection, and system and information integrity. Functional areas that primarily involve management controls and procedures include awareness and training; audit and accountability; certification, accreditation, and security assessments; contingency planning; maintenance; physical and environmental protection; planning; personnel security; risk assessment; and systems and services acquisition. Functional areas that overlap computer security technical measures and management controls include configuration management, incident response, and media protection.

Note that the majority of the functional requirements areas in FIPS 200 are either primarily issues of management or at least have a significant management component, as opposed to purely software or hardware solutions. This may be new to some readers and is not reflected in many of

FIPS 200 provides a useful summary of the principal areas of concern, both technical and managerial, with respect to computer security. This book attempts to cover all of these areas.

<!-- PDF_PAGE: 62 -->

# PDF p. 62

## 1.4 Fundamental Security Design Principles

Despite years of research and development, it has not been possible to develop security design and implementation techniques that systematically exclude security flaws and prevent all unauthorized actions. In the absence of such foolproof techniques, it is useful to have a set of widely agreed design principles that can guide the development of protection mechanisms. The National Centers of Academic Excellence in Information Assurance/Cyber Defense, which is jointly sponsored by the U.S. National Security Agency and the U.S. Department of Homeland Security, lists the following as fundamental security design principles [NCAE13]:

- Economy of mechanism
- Fail-safe defaults
- Complete mediation
- Open design
- Separation of privilege
- Least privilege
- Least common mechanism
- Psychological acceptability
- Isolation
- Encapsulation
- Modularity
- Layering
- Least astonishment

The first eight listed principles were first proposed in [SALT75] and have withstood the test of time. In this section, we briefly discuss each principle.

Economy of mechanism means that the design of security measures embodied in both hardware and software should be as simple and small as possible. The motivation for this principle is that a relatively simple, small design is easier to test and verify thoroughly. With a complex design, there are many more opportunities for an adversary to discover and exploit subtle weaknesses that may be difficult to spot ahead of time. The more complex the mechanism is, the more likely it is to possess exploitable flaws. Simple mechanisms tend to have fewer exploitable flaws and require less maintenance. Furthermore, because configuration management issues are simplified, updating or replacing a simple mechanism becomes a less intensive process. In practice, this is perhaps the most difficult principle to honor. There is a constant demand for new features in both hardware and software, complicating the security design task. The best that can be done is to keep this principle in mind during system design to try to eliminate unnecessary complexity.

Fail-safe default means that access decisions should be based on permission rather than exclusion. That is, the default situation is lack of access, and the protection scheme identifies conditions under which access is permitted. This approach exhibits a better failure mode than the alternative approach, where the default is to permit access. A design or implementation mistake in a mechanism that gives explicit permission tends to fail by refusing permission, a safe situation that can be quickly detected. On the other hand, a design or implementation mistake in a mechanism that explicitly excludes access tends to fail by allowing access, a failure that may long go unnoticed in normal use. For example, most file access systems work on this principle and virtually all protected services on client/server systems work this way.

<!-- PDF_PAGE: 63 -->

# PDF p. 63

Complete mediation means that every access must be checked against the access control
mechanism. Systems should not rely on access decisions retrieved from a cache. In a system
designed to operate continuously, this principle requires that, if access decisions are
remembered for future use, careful consideration be given to how changes in authority are
propagated into such local memories. File access systems appear to provide an example of a
system that complies with this principle. However, typically, once a user has opened a file, no
check is made to see if permissions change. To fully implement complete mediation, every
time a user reads a field or record in a file or a data item in a database, the system must
exercise access control. This resource-intensive approach is rarely used.

Open design means that the design of a security mechanism should be open rather than
secret. For example, although encryption keys must be secret, encryption algorithms should
be open to public scrutiny. The algorithms can then be reviewed by many experts, and users
can therefore have high confidence in them. This is the philosophy behind the National
Institute of Standards and Technology (NIST) program of standardizing encryption and hash
algorithms and has led to the widespread adoption of NIST-approved algorithms.

Separation of privilege is defined in [SALT75] as a practice in which multiple privilege
attributes are required to achieve access to a restricted resource. A good example of this is
multifactor user authentication, which requires the use of multiple techniques, such as a
password and a smart card, to authorize a user. The term is also now applied to any technique
in which a program is divided into parts that are limited to the specific privileges they require
in order to perform a specific task. This is used to mitigate the potential damage of a
computer security attack. One example of this latter interpretation of the principle is
removing high-privilege operations to another process and running that process with the
higher privileges required to perform its tasks. Day-to-day interfaces are executed in a lower-
privileged process.

Least privilege means that every process and every user of the system should operate using
the least set of privileges necessary to perform the task. A good example of the use of this
principle is role-based access control, which will be described in Chapter 4. The system
security policy can identify and define the various roles of users or processes. Each role is
assigned only those permissions needed to perform its functions. Each permission specifies a
permitted access to a particular resource (such as read and write access to a specified file or
directory and connect access to a given host and port). Unless permission is granted
explicitly, the user or process should not be able to access the protected resource. More
generally, any access control system should allow each user only the privileges that are
authorized for that user. There is also a temporal aspect to the least privilege principle. For
example, system programs or administrators who have special privileges should have those
privileges only when necessary; when they are doing ordinary activities the privileges should
be withdrawn. Leaving them in place just opens the door to accidents.

Least common mechanism means that the design should minimize the functions shared by
different users, providing mutual security. This principle helps reduce the number of
unintended communication paths and reduces the amount of hardware and software on which
all users depend, thus making it easier to verify if there are any undesi

Psychological acceptability implies that the security mechanisms should not interfere unduly
with the work of users and at the same time should meet the needs of those who authorize
access. If security mechanisms hinder the usability or accessibility of resources, users may
opt to turn off those mechanisms. Where possible, security mechanisms should be transparent
to the users of the system or at most introduce minimal obstruction. In addition to not being

                                        Page 63 of 1641

[Original PDF p. 63 — check-p0063 no Drive](https://drive.google.com/file/d/1OpwknZNInww9c1M0RtzMICxMqxFoPsB4/view?usp=drivesdk) `Imagens/computer-security/check-p0063.png`

<!-- PDF_PAGE: 64 -->

# PDF p. 64

intrusive or burdensome, security procedures must reflect the user’s mental model of
protection. If the protection procedures do not make sense to the user or if the user must
translate their image of protection into a substantially different protocol, the user is likely to
make errors.

Isolation is a principle that applies in three contexts. First, public access systems should be
isolated from critical resources (data, processes, etc.) to prevent disclosure or tampering. In
cases in which the sensitivity or criticality of the information is high, organizations may want
to limit the number of systems on which that data are stored and isolate them, either
physically or logically. Physical isolation may include ensuring that no physical connection
exists between an organization’s public access information resources and an organization’s
critical information. When implementing logical isolation solutions, layers of security
services and mechanisms should be established between public systems and secure systems
that are responsible for protecting critical resources. Second, the processes and files of
individual users should be isolated from one another except where it is explicitly desired. All
modern operating systems provide facilities for such isolation, so individual users have
separate, isolated process space, memory space, and file space, with protections for
preventing unauthorized access. And finally, security mechanisms should be isolated in the
sense of preventing access to those mechanisms. For example, logical access control may
provide a means of isolating cryptographic software from other parts of the host system and
for protecting cryptographic software from tampering and the keys from replacement or
disclosure.

Encapsulation can be viewed as a specific form of isolation based on object-oriented
functionality. Protection is provided by encapsulating a collection of procedures and data
objects in a domain of its own so that the internal structure of a data object is accessible only
to the procedures of the protected subsystem and the procedures may be called only at
designated domain entry points.

Modularity in the context of security refers both to the development of security functions as
separate, protected modules and to the use of a modular architecture for mechanism design
and implementation. With respect to the use of separate security modules, the design goal
here is to provide common security functions and services, such as cryptographic functions,
as common modules. For example, numerous protocols and applications make use of
cryptographic functions. Rather than implementing such functions in each protocol or
application, a more secure design is provided by developing a common cryptographic module
that can be invoked by numerous protocols and applications. The design and implementation
effort can then focus on the secure design and implementation of a single cryptographic
module, including mechanisms to protect the module from tampering. With respect to the use
of a modular architecture, each security mechanism should be able to support migration to
new technology or an upgrade to new features without requiring an entire system redesign.
The security design should be modular so that individual parts of the security design can be
upgraded without the requirement to modify the entire system.

Layering refers to the use of multiple, overlapping protection approaches addressing the
people, technology, and operational aspects of information systems. By using multiple,
overlapping protection approaches, the failure or circumvention of any individual protection
approach will not leave the system unprotected. We will see throughout this book that a
layering approach is often used to provide multiple barriers between an adversary and
protected information or services. This technique is often referred to as defense in depth.



                                         Page 64 of 1641

[Original PDF p. 64 — check-p0064 no Drive](https://drive.google.com/file/d/1khGmXVlHclAsN6Pwwn2uBoxd_VRpllnv/view?usp=drivesdk) `Imagens/computer-security/check-p0064.png`

<!-- PDF_PAGE: 65 -->

# PDF p. 65

Least astonishment means that a program or user interface should always respond in the
way that is least likely to astonish the user. For example, the mechanism for authorization
should be transparent enough to a user that the user has a good intuitive understanding of how
the security goals map to the provided security mechanism.




                                      Page 65 of 1641

[Original PDF p. 65 — check-p0065 no Drive](https://drive.google.com/file/d/1RoNebHISQyIFltVT9gzdFeAi_M2VZHwp/view?usp=drivesdk) `Imagens/computer-security/check-p0065.png`

<!-- PDF_PAGE: 66 -->

# PDF p. 66

## 1.5 Attack Surfaces and Attack Trees

Section 1.2 provided an overview of the spectrum of security threats and attacks facing computer and network systems. Section 8.1 will go into more detail about the nature of attacks and the types of adversaries that present security threats. In this section, we elaborate on two concepts that are useful in evaluating and classifying threats: attack surfaces and attack trees.

<!-- PDF_PAGE: 67 -->

# PDF p. 67

## Attack Surfaces

An attack surface consists of the reachable and exploitable vulnerabilities in a system [BELL16, MANA11, HOWA03]. Examples of attack surfaces are the following:

- Open ports on outward-facing Web and other servers and code listening on those ports
- Services available on the inside of a firewall
- Code that processes incoming data, e-mail, XML, office documents, and industryspecific custom data exchange formats
- Interfaces, SQL, and web forms
- An employee with access to sensitive information that is vulnerable to a social engineering attack

Attack surfaces can be categorized as follows:

- Network attack surface: This category refers to vulnerabilities over an enterprise network, wide-area network, or the Internet. Included in this category are network protocol vulnerabilities, such as those used for a denial-of-service attack, disruption of communications links, and various forms of intruder attacks.
- Software attack surface: This refers to vulnerabilities in application, utility, or operating system code. A particular focus in this category is Web server software.
- Human attack surface: This category refers to vulnerabilities created by personnel or outsiders, such as social engineering, human error, and trusted insiders.

An attack surface analysis is a useful technique for assessing the scale and severity of threats to a system. A systematic analysis of points of vulnerability makes developers and security analysts aware of where security mechanisms are required. Once an attack surface is defined, designers may be able to find ways to make the surface smaller, thus making the task of the adversary more difficult. The attack surface also provides guidance on setting priorities for testing, strengthening security measures, or modifying the service or application.

As illustrated in Figure 1.4, the use of layering, or defense in depth, and attack surface reduction complement each other in mitigating security risk.

Figure 1.4 Defense in Depth and Attack Surface



### Visual source notes

Defense in depth and a smaller attack surface lower relative security risk in the matrix.

[Original PDF p. 67 — asset-p0067-01 no Drive](https://drive.google.com/file/d/11w6oXfcqcxpxwdit-ZNVwZBxTFexGBK5/view?usp=drivesdk) `Imagens/computer-security/asset-p0067-01.png` · [Original PDF p. 67 — check-p0067 no Drive](https://drive.google.com/file/d/1xObhPoqz8nKURhB6UzCSDMVTUNLdE1d2/view?usp=drivesdk) `Imagens/computer-security/check-p0067.png`

<!-- PDF_PAGE: 68 -->

# PDF p. 68

## Attack Trees

An attack tree is a branching, hierarchical data structure that represents a set of potential techniques for exploiting security vulnerabilities [MAUW05, MOOR01, SCHN99]. The security incident that is the goal of the attack is represented as the root node of the tree, and the ways by which an attacker could reach that goal are iteratively and incrementally represented as branches and subnodes of the tree. Each subnode defines a subgoal, and each subgoal may have its own set of further subgoals, and so on. The final nodes on the paths outward from the root, that is, the leaf nodes, represent different ways to initiate an attack. Each node other than a leaf is either an AND-node or an OR-node. To achieve the goal represented by an AND-node, the subgoals represented by all of that node's subnodes must be achieved; for an OR-node, at least one of the subgoals must be achieved. Branches can be labeled with values representing difficulty, cost, or other attack attributes so that alternative attacks can be compared.

The motivation for the use of attack trees is to effectively exploit the information available on attack patterns. Organizations such as CERT publish security advisories that have enabled the development of a body of knowledge about both general attack strategies and specific attack patterns. Security analysts can use the attack tree to document security attacks in a structured form that reveals key vulnerabilities. The attack tree can guide both the design of systems and applications and the choice and strength of countermeasures.

Figure 1.5, based on a figure in [DIMI07], is an example of an attack tree analysis for an Internet banking authentication application. The root of the tree is the objective of the attacker, which is to compromise a user's account. The shaded boxes on the tree are the leaf nodes, which represent events that comprise the attacks. The white boxes are categories that consist of one or more specific attack events (leaf nodes). Note that in this tree, all the nodes other than leaf nodes are OR-nodes. The analysis used to generate this tree considered the three components involved in authentication:

- User terminal and user (UT/U): These attacks target the user equipment, including the tokens that may be involved, such as smartcards or other password generators, as well as the actions of the user.
- Communications channel (CC): This type of attack focuses on communication links.
- Internet banking server (IBS): These types of attacks are offline attacks against the servers that host the Internet banking application.

Figure 1.5 An Attack Tree for Internet Banking Authentication

<!-- PDF_PAGE: 69 -->

# PDF p. 69

Five overall attack strategies can be identified, each of which exploits one or more of the three components. The five strategies are as follows:

- User credential compromise: This strategy can be used against many elements of the attack surface. There are procedural attacks, such as monitoring a user's actions to observe a PIN or other credential or theft of the user's token or handwritten notes. An adversary may also compromise token information by using a variety of token attack tools, such as hacking the smartcard or using a brute force approach to guess the PIN. Another possible strategy is to embed malicious software to compromise the user's login and password. An adversary may also attempt to obtain credential information via the communication channel (sniffing). Finally, an adversary may use various means to engage in communication with the target user, as shown in Figure 1.5.
- Injection of commands: In this type of attack, the attacker is able to intercept communication between the UT and the IBS. Various schemes can be used to impersonate the valid user and thus gain access to the banking system.
- User credential guessing: It is reported in [HILT06] that brute force attacks against some banking authentication schemes are feasible by sending random usernames and passwords. The attack mechanism is based on distributed zombie personal computers hosting automated programs for username- or password-based calculation.

### Visual source notes

Bank account compromise threat tree groups credential compromise, injection, credential guessing, policy violations, and session risks for threat modeling.

[Original PDF p. 69 — asset-p0069-01 no Drive](https://drive.google.com/file/d/1N_uP6nFYWl2k10VgCRGtE07_I-pFnsG0/view?usp=drivesdk) `Imagens/computer-security/asset-p0069-01.png` · [Original PDF p. 69 — check-p0069 no Drive](https://drive.google.com/file/d/1fRm8knQAWid2ray-OWC9p0fLFFN16KV5/view?usp=drivesdk) `Imagens/computer-security/check-p0069.png`

<!-- PDF_PAGE: 70 -->

# PDF p. 70

- Security policy violation: For example, by violating the bank's security policy in combination with weak access control and logging mechanisms, an employee may cause an internal security incident and expose a customer's account.
- Use of known authenticated session: This type of attack persuades or forces the user to connect to the IBS with a preset session ID. Once the user authenticates to the server, the attacker may utilize the known session ID to send packets to the IBS, spoofing the user's identity.

Figure 1.5 provides a thorough view of the different types of attacks on an Internet banking authentication application. Using this tree as a starting point, security analysts can assess the risk of each attack and, using the design principles outlined in the preceding section, design a comprehensive security facility. [DIMO07] provides a good account of the results of this design effort.

<!-- PDF_PAGE: 71 -->

# PDF p. 71

1.6 Computer Security Strategy
We conclude this chapter with a brief look at the overall strategy for providing computer
security. [LAMP04] suggests that a comprehensive security strategy involves three aspects:

   •   Specification/policy: What is the security scheme supposed to do?
   •   Implementation/mechanisms: How does it do it?
   •   Correctness/assurance: Does it really work?




                                      Page 71 of 1641

[Original PDF p. 71 — check-p0071 no Drive](https://drive.google.com/file/d/1KQkk9-fVR0bTOmSN0u39JeYZzQ3hyU4h/view?usp=drivesdk) `Imagens/computer-security/check-p0071.png`

<!-- PDF_PAGE: 72 -->

# PDF p. 72

## Security Policy

The first step in devising security services and mechanisms is to develop a security policy. Those involved with computer security use the term security policy in various ways. At the least, a security policy is an informal description of desired system behavior [NRC91]. Such informal policies may reference requirements for security, integrity, and availability. More usefully, a security policy is a formal statement of rules and practices that specify or regulate how a system or organization provides security services to protect sensitive and critical system resources (RFC 4949). Such a formal security policy lends itself to being enforced by the system's technical controls as well as its management and operational controls.

In developing a security policy, a security manager needs to consider the following factors:

- The value of the assets being protected
- The vulnerabilities of the system
- Potential threats and the likelihood of attacks

Further, the manager must consider the following trade-offs:

- Ease of use versus security: Virtually all security measures involve some penalty in the area of ease of use. The following are some examples. Access control mechanisms require users to remember passwords and perhaps perform other access control actions. Firewalls and other network security measures may reduce available transmission capacity or slow response time. Virus-checking software reduces available processing power and introduces the possibility of system crashes or malfunctions due to improper interaction between the security software and the operating system.
- Cost of security versus cost of failure and recovery: In addition to ease of use and performance costs, there are direct monetary costs in implementing and maintaining security measures. All of these costs must be balanced against the cost of security failure and recovery if certain security measures are lacking. The cost of security failure and recovery must take into account not only the value of the assets being protected and the damages resulting from a security violation, but also the risk, which is the probability that a particular threat will exploit a particular vulnerability with a particular harmful result.

Security policy is thus a business decision, possibly influenced by legal requirements.

<!-- PDF_PAGE: 73 -->

# PDF p. 73

## Assurance and Evaluation

Those who are 'consumers' of computer security services and mechanisms (e.g., system managers, vendors, customers, and end users) desire to believe that the security measures in place work as intended. That is, security consumers want to feel that the security infrastructure of their systems meets security requirements and enforces security policies. These considerations bring us to the concepts of assurance and evaluation.

Assurance is an attribute of an information system that provides grounds for having confidence that the system operates such that the system's security policy is enforced. This encompasses both system design and system implementation. Thus, assurance deals with the questions, 'Does the security system design meet its requirements?' and 'Does the security system implementation meet its specifications?' Assurance is expressed as a degree of confidence, not in terms of a formal proof that a design or implementation is correct. The state of the art of proving designs and implementations is such that it is not possible to provide absolute proof. Much work has been done in developing formal models that define requirements and characterize designs and implementations, together with logical and mathematical techniques for addressing these issues. But assurance is still a matter of degree.

Evaluation is the process of examining a computer product or system with respect to certain criteria. Evaluation involves testing and may also involve formal analytic or mathematical techniques. The central thrust of work in this area is the development of evaluation criteria that can be applied to any security system (encompassing security services and mechanisms) and that are broadly supported for making product comparisons.

<!-- PDF_PAGE: 74 -->

# PDF p. 74

## 1.7 Standards

Many of the security techniques and applications described in this book have been specified as standards. Additionally, standards have been developed to cover management practices and the overall architecture of security mechanisms and services. Throughout this book, we will describe the most important standards in use or that are being developed for various aspects of computer security. Various organizations have been involved in the development or promotion of these standards. The most important (in the current context) of these organizations are as follows:

- National Institute of Standards and Technology: NIST is a U.S. federal agency that deals with measurement science, standards, and technology related to U.S. government use and to the promotion of U.S. private sector innovation. Despite its national scope, NIST Federal Information Processing Standards (FIPS) and Special Publications (SP) have a worldwide impact.
- Internet Society: ISOC is a professional membership society with worldwide organizational and individual membership. It provides leadership in addressing issues that confront the future of the Internet and is the organization home for the groups responsible for Internet infrastructure standards, including the Internet Engineering Task Force (IETF) and the Internet Architecture Board (IAB). These organizations develop Internet standards and related specifications, all of which are published as Requests for Comments (RFCs).
- ITU-T: The International Telecommunication Union (ITU) is a United Nations agency in which governments and the private sector coordinate global telecom networks and services. The ITU Telecommunication Standardization Sector (ITU-T) is one of the three sectors of the ITU. ITU-T's mission is the production of standards covering all fields of telecommunications. ITU-T standards are referred to as Recommendations.
- ISO: The International Organization for Standardization (ISO) is a worldwide federation of national standards bodies from more than 140 countries. ISO is a nongovernmental organization that promotes the development of standardization and related activities with a view to facilitating the international exchange of goods and services and to developing cooperation in the spheres of intellectual, scientific, technological, and economic activity. ISO's work results in international agreements that are published as International Standards.

A more detailed discussion of these organizations is contained in Appendix C. A list of ISO and NIST documents referenced in this book is provided at the end of the book.

<!-- PDF_PAGE: 75 -->

# PDF p. 75

## 1.8 Key Terms, Review Questions, and Problems

## Key Terms

1. access control
2. active attack
3. adversary
4. asset
5. assurance
6. attack
7. attack surface
8. attack tree
9. authentication
10. authenticity
11. availability
12. complete mediation
13. confidentiality
14. corruption
15. countermeasure
16. data confidentiality
17. data integrity
18. denial of service
19. disruption
20. economy of mechanism
21. encapsulation
22. evaluation
23. exposure
24. fail-safe defaults
25. falsification
26. incapacitation
27. inference
28. inside attack
29. integrity
30. interceptions
31. intrusion
32. isolation
33. layering
34. least astonishment
35. least common mechanism
36. least privilege
37. masquerade
38. misappropriation
39. misuse
40. modularity
41. obstruction
42. open design
43. outside attack
44. passive attack

<!-- PDF_PAGE: 76 -->

# PDF p. 76

45. prevent
46. privacy
47. psychological acceptability
48. replay
49. repudiation
50. risk
51. security policy
52. separation of privilege
53. system integrity
54. system resource
55. threat agent
56. traffic analysis
57. unauthorized disclosure
58. usurpation
59. vulnerabilities




                                  Page 76 of 1641

[Original PDF p. 76 — check-p0076 no Drive](https://drive.google.com/file/d/1V3BvbmdJsIIazM1m7f5PjIMbZIv1qMXb/view?usp=drivesdk) `Imagens/computer-security/check-p0076.png`

<!-- PDF_PAGE: 77 -->

# PDF p. 77

Review Questions
  1.   1.1 Define computer security.
  2.   1.2 What is the difference between passive and active security threats?
  3.   1.3 List and briefly define categories of passive and active network security attacks.
  4.   1.4 List and briefly define the fundamental security design principles.
  5.   1.5 Explain the difference between an attack surface and an attack tree.




                                       Page 77 of 1641

[Original PDF p. 77 — check-p0077 no Drive](https://drive.google.com/file/d/1cKOi3DpFRNS7_twXXzkeky2pM1FU-Jzd/view?usp=drivesdk) `Imagens/computer-security/check-p0077.png`

<!-- PDF_PAGE: 78 -->

# PDF p. 78

## Problems

1. 1.1 Consider an automated teller machine (ATM) to which users provide a personal identification number (PIN) and a card for account access. Give examples of confidentiality, integrity, and availability requirements associated with the system and, in each case, indicate the degree of importance of the requirement.
2. 1.2 Repeat Problem 1.1 for a telephone switching system that routes calls through a switching network based on the telephone number requested by the caller.
3. 1.3 Consider a desktop publishing system used to produce documents for various organizations.
- a. a. Give an example of a type of publication for which confidentiality of the stored data is the most important requirement.
- b. b. Give an example of a type of publication in which data integrity is the most important requirement.
- c. c. Give an example in which system availability is the most important requirement.
4. 1.4 For each of the following assets, assign a low, moderate, or high impact level for the loss of confidentiality, availability, and integrity, respectively. Justify your answers.
- a. a. An organization managing public information on its Web server.
- b. b. A law enforcement organization managing extremely sensitive investigative information.
- c. c. A financial organization managing routine administrative information (not privacy-related information).
- d. d. An information system used for large acquisitions in a contracting organization contains both sensitive, pre-solicitation phase contract information and routine administrative information. Assess the impact for the two data sets separately and the information system as a whole.
- e. e. A power plant contains a SCADA (supervisory control and data acquisition) system controlling the distribution of electric power for a large military installation. The SCADA system contains both real-time sensor data and routine administrative information. Assess the impact for the two data sets separately and the information system as a whole.
5. 1.5 Consider the following general code for allowing access to a resource:
- a. Explain the security flaw in this program.
- b. Rewrite the code to avoid the flaw.

```
DWORD dwRet = IsAccessAllowed(...);
if (dwRet == ERROR_ACCESS_DENIED) {
// Security check failed.
// Inform user that access is denied.
} else {
// Security check OK.
}
```

Hint : Consider the design principle of fail-safe defaults.

6. 1.6 Develop an attack tree for gaining access to the contents of a physical safe.

<!-- PDF_PAGE: 79 -->

# PDF p. 79

7. 1.7 Consider a company whose operations are housed in two buildings on the same property: one building is headquarters; the other building contains network and computer services. The property is physically protected by a fence around the perimeter. The only entrance to the property is through a guarded front gate. The local networks are split between the Headquarters' LAN and the Network Services' LAN. Internet users connect to the Web server through a firewall. Remote VPN users get access to a particular server on the Network Services' LAN. Develop an attack tree in which the root node represents disclosure of proprietary secrets. Include physical, social engineering, and technical attacks. The tree may contain both AND and OR nodes. Develop a tree that has at least 15 leaf nodes.
8. 1.8 It is useful to read some of the classic tutorial papers on computer security; these provide a historical perspective from which to appreciate current work and thinking. A selection of these papers is available in the Student Support Files area of the Pearson Companion Website at https://pearsonhighered.com/stallings. Read all these papers and compose a 500-1000-word paper (or 8-12 slide presentation) that summarizes the key concepts that emerge from these papers, emphasizing

<!-- PDF_PAGE: 80 -->

# PDF p. 80

## Part 1

## Computer Security Technology and Principles

## Part 1 Computer Security Technology and Principles

### Visual source notes

Opening graphic for Part 1, Computer Security Technology and Principles.

[Original PDF p. 80 — asset-p0080-01 no Drive](https://drive.google.com/file/d/1Q88Wq5738ZnD6JohP_T7cSYcZUHKKDJP/view?usp=drivesdk) `Imagens/computer-security/asset-p0080-01.png` · [Original PDF p. 80 — check-p0080 no Drive](https://drive.google.com/file/d/14qItKisU4r1q9t4yIgvojYrCNjezsVd_/view?usp=drivesdk) `Imagens/computer-security/check-p0080.png`
