# Operating System Security

<!-- PDF_PAGE: 656 -->

# PDF p. 656

## Chapter 12 Operating System Security

12.1 Introduction to Operating System Security

12.2 System Security Planning

12.3 Operating Systems Hardening

Operating System Installation: Initial Setup and Patching

Remove Unnecessary Services, Applications, and Protocols

Configure Users, Groups, and Authentication

Configure Resource Controls

Install Additional Security Controls

Test the System Security

12.4 Application Security

Application Configuration

Encryption Technology

12.5 Security Maintenance

Logging

Data Backup and Archive

12.6 Linux/Unix Security

Patch Management

Application and Service Configuration

Users, Groups, and Permissions

Remote Access Controls

Logging and Log Rotation

Application Security Using a chroot jail

Security Testing

12.7 Windows Security

Patch Management

Users Administration and Access Controls

Application and Service Configuration

Other Security Controls

Security Testing

12.8 Virtualization Security

Virtualization Alternatives

Virtualization Security Issues

Securing Virtualization Systems

Virtualized Infrastructure Security

Virtual Firewall

12.9 Trusted Computer Systems Reference Monitors

<!-- PDF_PAGE: 657 -->

# PDF p. 657

Reference Monitors
TCSEC and Common Criteria
12.10 Trusted Platform Module
Authenticated Boot Service
Certification Service
Encryption Service
TPM Functions
Protected Storage
12.11 Key Terms, Review Questions, and Problems


Learning Objectives
After studying this chapter, you should be able to:
• List the steps needed in the process of securing a system.
• Detail the need for planning system security.
• List the basic steps used to secure the base operating system.
• List the additional steps needed to secure key applications.
• List steps needed to maintain security.
• List some specific aspects of securing Unix/Linux systems.
• List some specific aspects of securing Windows systems.
• List steps needed to maintain security in virtualized systems.
• Understand the concept of trusted systems.
• Briefly explain the role of the Common Criteria in information technology
       security evaluation.
• Discuss hardware approaches to trusted computing.


Computer client and server systems are central components of the IT
infrastructure for most organizations. The client systems provide access to
organizational data and applications supported by the servers housing those data
and applications. However, given that most large software systems will almost
certainly have a number of security weaknesses, as we discussed in Chapter 6
and in the previous two chapters, it is currently necessary to manage the
installation and continuing operation of these systems to provide appropriate
levels of security despite the expected presence of these vulnerabilities. In some
circumstances, we may be able to use trusted computing systems designed and
evaluated to provide security by design.
In this chapter, we discuss how to provide systems security as a hardening
process that includes planning, installation, configuration, update, and
maintenance of the operating system and the key applications in use, following

                                 Page 657 of 1641

[Original PDF p. 657 — check-p0657 no Drive](https://drive.google.com/file/d/1GrRXmG9b3yr8AwJCHhqQU8APuehJHqRD/view?usp=drivesdk) `Imagens/computer-security/check-p0657.png`

<!-- PDF_PAGE: 658 -->

# PDF p. 658

the general approach detailed in NIST SP 800-123 (Guide to General Server
Security, July 2008). We consider this process for the operating system, then
consider key applications in general, and then discuss some specific aspects in
relation to Linux and Windows systems in particular. We continue with a
discussion on securing virtualized systems, in which multiple virtual machines
may execute on the one physical system. Finally we conclude with an
introduction to trusted computer systems and the trusted platform module.
We can view a system as having a number of layers, with the physical hardware
at the bottom; the base operating system above, including privileged kernel
code, APIs, and services; and finally user applications and utilities in the top
layer, as shown in Figure 12.1. This figure also shows the presence of UEFI (or
BIOS) and possibly other code that is external to, and largely not visible from,
the operating system kernel but is used when booting the system or to support
low-level hardware control. Each of these layers of code needs appropriate
hardening measures in place to provide appropriate security services. And each
layer is vulnerable to attack from below, should the lower layers not also be
secured appropriately.
Figure 12.1 Operating System Security Layers




A number of reports note that the use of a small number of basic hardening measures can
prevent a large proportion of the attacks seen in recent years. Since 2010, the
Australian Signals Directorate (ASD) list of the “Strategies to Mitigate Cyber
Security Incidents” [ACSC17] notes that implementing just four of these
strategies would have prevented at least 85% of the targeted cyber intrusions
investigated by ASD. The four strategies are:
  1. Allow-list approved applications
  2. Patch third-party applications
  3. Patch operating system vulnerabilities and use the latest versions
  4. Restrict administrative privileges

                                     Page 658 of 1641

### Visual source notes

The operating-system architecture separates applications, kernel/firmware boundaries, and hardware.

[Original PDF p. 658 — asset-p0658-01 no Drive](https://drive.google.com/file/d/1qosts3kFTraeHNSmyYRKrcDEXS2Porh-/view?usp=drivesdk) `Imagens/computer-security/asset-p0658-01.png` · [Original PDF p. 658 — check-p0658 no Drive](https://drive.google.com/file/d/1_hS1hyH-xIAH2D3PyP1m9SddFgj7uiyI/view?usp=drivesdk) `Imagens/computer-security/check-p0658.png`

<!-- PDF_PAGE: 659 -->

# PDF p. 659

More recently, in 2017 they updated this list and also published the 'Essential Eight,' designed to protect Microsoft Windows-based Internet-connected systems. It adds the following items:

5. Configure Microsoft Office macro settings
6. User application hardening
7. Multifactor authentication
8. Regular backups

Collectively these assist in creating a defense-in-depth system. We discuss these strategies, and many others in the ASD list, in this chapter. Note that these strategies largely align with those in lists of 'Critical Security Controls' developed by DHS, NSA, the Department of Energy, SANS, and others in the United States.

<!-- PDF_PAGE: 660 -->

# PDF p. 660

## 12.1 Introduction to Operating System Security

As we noted above, computer client and server systems are central components of the IT infrastructure for most organizations, may hold critical data and applications, and are a necessary tool for the function of an organization. Accordingly, we need to be aware of the expected presence of vulnerabilities in operating systems and applications as distributed and the existence of worms scanning for such vulnerabilities at high rates, such as those we discussed in Section 6.3. Thus, it is quite possible for a system to be compromised during the installation process, before it can install the latest patches or implement other hardening measures. Hence, building and deploying a system should be a planned process designed to counter such a threat and to maintain security during its operational lifetime.

NIST SP 800-123 states that this process must:

- Assess risks and plan the system deployment.
- Secure the underlying operating system and then the key applications.
- Ensure any critical content is secured.
- Ensure appropriate network protection mechanisms are used.
- Ensure appropriate processes are used to maintain security.

We addressed the selection of network protection mechanisms in Chapter 9, and we will examine the other items in the rest of this chapter.

<!-- PDF_PAGE: 661 -->

# PDF p. 661

## 12.2 System Security Planning

The first step in deploying new systems is planning. Careful planning will help to ensure that the new system is as secure as possible and complies with any necessary policies. This planning should be informed by a wider security assessment of the organization, since every organization has distinct security requirements and concerns. We will discuss this wider planning process in Chapters 14 and 15.

The aim of the specific system installation planning process is to maximize security while minimizing costs. Wide experience shows that it is much more difficult and expensive to 'retro-fit' security at a later time than it is to plan and provide it during the initial deployment process. This planning process needs to determine the security requirements for the system, its applications and data, and its users. This then guides the selection of appropriate software for the operating system and applications and provides guidance on appropriate user configuration and access control settings. It also guides the selection of other hardening measures required. The plan also needs to identify appropriate personnel to install and manage the system, noting the skills required and any training needed.

NIST SP 800-123 provides a list of items that should be considered during the system security planning process. While its focus is on secure server deployment, much of the list applies equally well to client system design. This list includes consideration of:

- The purpose of the system, the type of information stored, the applications and services provided, and their security requirements.
- The categories of users of the system, the privileges they have, and the types of information they can access.
- How the users are authenticated.
- How access to the information stored on the system is managed.
- What access the system has to information stored on other hosts, such as file or database servers, and how this is managed.
- Who will administer the system and how they will manage the system (via local or remote access).
- Any additional security measures required on the system, including the use of host firewalls, anti-virus or other malware protection mechanisms, and logging.

<!-- PDF_PAGE: 662 -->

# PDF p. 662

## 12.3 Operating Systems Hardening

The first critical step in securing a system is to secure the base operating system upon which all other applications and services rely. A good security foundation

needs a properly installed, patched, and configured operating system. Unfortunately, the default configuration for many operating systems often maximizes ease of use and functionality, rather than security. Further, since every organization has its own security needs, the appropriate security profiles, and hence configurations, will also differ. What is required for a particular system should be identified during the planning phase, as we have just discussed.

While the details of how to secure each specific operating system differ, the broad approach is similar. Appropriate security configuration guides and checklists exist for most common operating systems, and these should be consulted, though always informed by the specific needs of each organization and its systems. In some cases, automated tools may be available to further assist in securing the system configuration.

While the details of how to secure each specific operating system differ, the broad approach is similar. Appropriate security configuration guides and checklists exist for most common operating systems, and these should be consulted, though always informed by the specific needs of each organization and its systems. In some cases, automated tools may be available to further assist in securing the system configuration.

NIST SP 800-123 suggests the following basic steps that should be used to secure an operating system:

- Install and patch the operating system
- Harden and configure the operating system to adequately address the identified security needs of the system by: - Removing unnecessary services, applications, and protocols - Configuring users, groups, and permissions - Configuring resource controls
- Install and configure additional security controls, such as anti-virus, hostbased firewalls, and intrusion detection systems (IDS), if needed
- Test the security of the basic operating system to ensure that the steps taken adequately address its security needs

<!-- PDF_PAGE: 663 -->

# PDF p. 663

Operating System Installation: Initial Setup and Patching
System security begins with the installation of the operating system. As we have
already noted, a network-connected, unpatched system is vulnerable to exploit
during its installation or continued use. Hence, it is important that the system
not be exposed while in this vulnerable state. Ideally, new systems should be
constructed on a protected network. This may be a completely isolated network,
with the operating system image and all available patches transferred to it using
removable media such as DVDs or USB drives. Given the existence of malware
that can propagate using removable media, as we discussed in Chapter 6, care is
needed to ensure the media used here is not infected. Alternatively, a network
with severely restricted access to the wider Internet may be used. Ideally, it
should have no inbound access and have outbound access only to the key sites
needed for the system installation and patching process. In either case, the full
installation and hardening process should occur before the system is deployed to
its intended, more accessible, and hence vulnerable, location.
The initial installation should install the minimum necessary for the desired
system, with additional software packages included only if they are required for
the function of the system. We explore the rationale for minimizing the number
of packages on the system shortly.
The overall boot process must also be secured. This may require adjusting
options on, or specifying a password required for changes to, the UEFI (or
BIOS) code used when the system initially boots. It may also require limiting
from which media the system is normally permitted to boot. This is necessary to
prevent an attacker from changing the boot process to install a covert
hypervisor, such as we discussed in Section 6.8, or to just boot a system of their
choice from external media in order to bypass the normal system access controls
on locally stored data. The use of a cryptographic file system may also be used
to address this threat, as we will note later.
Care is also required with the selection and installation of any additional device
driver code, since this executes with full kernel level privileges but is often
supplied by a third party. The integrity and source of such driver code must be
carefully validated given the high level of trust it has. A malicious driver can
potentially bypass many security controls to install malware. This was done in
both the Blue Pill demonstration rootkit, which we discussed in Section 6.9, and
the Stuxnet worm, which we described in Section 6.4.
Given the continuing discovery of software and other vulnerabilities for
commonly used operating systems and applications, it is critical that a system
be kept as up to date as possible, with all critical security related patches
installed. Indeed, doing this addresses one of the four key ASD mitigation
strategies we listed previously. Nearly all commonly used systems now provide

                                 Page 663 of 1641

[Original PDF p. 663 — check-p0663 no Drive](https://drive.google.com/file/d/1wUb4pTJkiTyz5L57fozW8ZoPqMDxw5Nc/view?usp=drivesdk) `Imagens/computer-security/check-p0663.png`

<!-- PDF_PAGE: 664 -->

# PDF p. 664

utilities that can automatically download and install security updates. These
tools should be configured and used to minimize the length of time any system
is vulnerable to weaknesses for which patches are available.
On change-controlled systems, there can be a perception that running automatic
updates may be detrimental, as they may on rare but significant occasions
introduce instability. However, ASD notes that the delay in testing patches can
leave systems vulnerable to compromise and that it believes that automatic
update is preferable. For systems on which availability and uptime are of
paramount importance, you may need to stage and validate all patches on test
systems before deploying them in production. However, this process should be
as timely as possible.




                                Page 664 of 1641

[Original PDF p. 664 — check-p0664 no Drive](https://drive.google.com/file/d/1FUrAyaRpqttxooCtDSAw9k7CZ2EN4CLh/view?usp=drivesdk) `Imagens/computer-security/check-p0664.png`

<!-- PDF_PAGE: 665 -->

# PDF p. 665

## Remove Unnecessary Services, Applications, and Protocols

Because any of the software packages running on a system may contain software vulnerabilities, if fewer software packages are available to run, then the risk is reduced. There is clearly a balance between usability-providing all software that may be required at some time-with security and a desire to limit the amount of software installed. The range of services, applications, and protocols required will vary widely between organizations and indeed between systems within an organization. The system planning process should identify what is actually required for a given system so that a suitable level of functionality is provided while eliminating software that is not required to improve security.

The default configuration for most distributed systems is set to maximize ease of use and functionality, rather than security. When performing the initial installation, the supplied defaults should not be used, but rather the installation should be customized so only the required packages are installed. If additional packages are needed later, they can be installed when they are required. NIST SP 800-123 and many of the security hardening guides provide lists of services, applications, and protocols that should not be installed if not required.

NIST SP 800-123 also states a strong preference for not installing unwanted software, rather than installing and then later removing or disabling it. It argues this preference because it notes that many uninstall scripts fail to completely remove all components of a package. It also notes that disabling a service means that while it is not available as an initial point of attack, should an attacker succeed in gaining some access to a system, then disabled software could be reenabled and used to further compromise a system. It is better for security if unwanted software is not installed and is thus not available for use at all.

<!-- PDF_PAGE: 666 -->

# PDF p. 666

## Configure Users, Groups, and Authentication

Not all users with access to a system will have the same access to all data and resources on that system. All modern operating systems implement access controls to data and resources, as we discussed in Chapter 4. Nearly all provide some form of discretionary access controls. Some systems may provide rolebased or mandatory access control mechanisms as well.

The system planning process should consider the categories of users on the system, the privileges they have, the types of information they can access, and how and where they are defined and authenticated. Some users will have elevated privileges to administer the system; others will be normal users, sharing appropriate access to files and other data as required. There may even be guest accounts with very limited access. The last of the four key ASD mitigation strategies is to restrict elevated privileges to only those users who require them. Further, it is highly desirable that such users only access elevated privileges when needed to perform some task that requires them and to otherwise access the system as normal users. This improves security by providing a smaller window of opportunity for an attacker to exploit the actions of such privileged users. Some operating systems provide special tools or access mechanisms to assist administrative users to elevate their privileges only when necessary and to appropriately log these actions.

One key decision is whether the users, the groups they belong to, and their authentication methods are specified locally on the system or will use a centralized authentication server. Whichever is chosen, the appropriate details are now configured on the system, including the recommended use of multifactor authentication.

Also at this stage, any default accounts included as part of the system installation should be secured. Those which are not required should be either removed or at least disabled. System accounts that manage services on the system should be set so they cannot be used for interactive logins. Any passwords installed by default should be changed to new values with appropriate security.

Any policy that applies to authentication credentials, and especially to password security, is also configured. This includes details of which authentication methods are accepted for different methods of account access. It also includes details of the required length, complexity, and age allowed for passwords. We discussed some of these issues in Chapter 3.

<!-- PDF_PAGE: 667 -->

# PDF p. 667

## Configure Resource Controls

Once the users and their associated groups are defined, appropriate permissions can be set on data and resources to match the specified policy. This may be to limit which users can execute some programs, especially those that modify the system state. Or it may be to limit which users can read or write data in certain directory trees. Many of the security hardening guides provide lists of recommended changes to the default access configuration to improve security.

<!-- PDF_PAGE: 668 -->

# PDF p. 668

## Install Additional Security Controls

Further security improvement may be possible by installing and configuring additional security tools such as anti-virus software, host-based firewalls, IDS or IPS software, or application allow-listing. Some of these may be supplied as part of the operating systems installation but not configured and enabled by default. Others are third-party products that are acquired and used.

Given the widespread prevalence of malware, as we discussed in Chapter 6, appropriate anti-virus (which as noted addresses a wide range of malware types) is a critical security component on many systems. Anti-virus products have traditionally been used on Windows systems, since their high use made them a preferred target for attackers. However, the growth of other platforms, particularly smartphones, has led to more malware being developed for them. Hence, appropriate anti-virus products should be considered for any system as part of its security profile.

Host-based firewalls, IDS, and IPS software also may improve security by limiting remote network access to services on the system. If remote access to a service is not required, though some local access is, then such restrictions help secure such services from remote exploit by an attacker. Firewalls are traditionally configured to limit access by port or protocol from some or all external systems. Some may also be configured to allow access from or to specific programs on the systems, to further restrict the points of attack, and to prevent an attacker from installing and accessing their own malware. IDS and IPS software may include additional mechanisms such as traffic monitoring or file integrity checking to identify and even respond to some types of attack.

Another additional control is to allow-list applications. This limits the programs that can execute on the system to just those in an explicit list. Such a tool can prevent an attacker from installing and running their own malware and is the first of the four key ASD mitigation strategies. While this will improve security, it functions best in an environment with a predictable set of applications that users require. Any change in software usage would require a change in the configuration, which may result in increased IT support demands. Not all organizations or all systems will be sufficiently predictable to suit this type of control, although its use is highly recommended if at all feasible.

<!-- PDF_PAGE: 669 -->

# PDF p. 669

## Test the System Security

The final step in the process of initially securing the base operating system is security testing. The goal is to ensure that the previous security configuration steps are correctly implemented and to identify any possible vulnerabilities that must be corrected or managed.

Suitable checklists are included in many security hardening guides. There are also programs specifically designed to review a system to ensure that it meets the basic security requirements and to scan for known vulnerabilities and poor configuration practices. This should be done following the initial hardening of the system and then repeated periodically as part of the security maintenance process.

<!-- PDF_PAGE: 670 -->

# PDF p. 670

## 12.4 Application Security

Once the base operating system is installed and appropriately secured, the required services and applications must next be installed and configured. The steps for this very much mirror the list already given in the previous section. The concern, as with the base operating system, is to only install software on the system that is required to meet its desired functionality in order to reduce the number of places vulnerabilities may be found. On client systems, software such as Java, PDF viewers, Flash, Web browsers, and Microsoft Office are known targets and need to be secured. Indeed the ASD 'Essential Eight' provides specific guidance for hardening these applications. On server systems, software that provides remote access or service, including Web, database, and file access servers, is of particular concern, since an attacker may be able to exploit this to gain remote access to the system.

Each selected service or application must be installed, configured, and then patched to the most recent supported secure version appropriate for the system. This may be from additional packages provided with the operating system distribution or from a separate third-party package. As with the base operating system, utilizing an isolated, secure build network is preferred.

<!-- PDF_PAGE: 671 -->

# PDF p. 671

## Application Configuration

Any application-specific configuration is then performed. This may include creating and specifying appropriate data storage areas for the application and making appropriate changes to the application or service default configuration details.

Some applications or services may include default data, scripts, or user accounts. These should be reviewed, only retained if required, and suitably secured. A well-known example of this is found with Web servers, which often include a number of example scripts, quite a few of which are known to be insecure. These should not be used as supplied, but should be removed unless needed and secured.

As part of the configuration process, careful consideration should be given to the access rights granted to the application. Again, this is of particular concern with remotely accessed services, such as Web and file transfer services. The server application should not be granted the right to modify files unless that function is specifically required. A very common configuration fault seen with Web and file transfer servers is for all the files supplied by the service to be owned by the same 'user' account that the server executes as. The consequence is that any attacker able to exploit some vulnerability in either the server software or a script executed by the server may be able to modify any of these files. The large number of 'Web defacement' attacks is clear evidence of this type of insecure configuration. Much of the risk from this form of attack is reduced by ensuring that most of the files can be read, but not written, by the server. Only those files that need to be modified, to store uploaded form data or logging files, for example, should be writeable by the server. Instead the files should mostly be owned and modified by the users on the system who are responsible for maintaining the information.

<!-- PDF_PAGE: 672 -->

# PDF p. 672

## Encryption Technology

Encryption is a key enabling technology that may be used to secure data both in transit and when stored, as we discussed in Chapter 2 and in Parts Four and Five. If such technologies are required for the system, then they must be configured and appropriate cryptographic keys created, signed, and secured.

If secure network services are provided, most likely using either TLS or IPsec, then suitable public and private keys must be generated for each of them. Then X.509 certificates are created and signed by a suitable certificate authority, linking each service identity with the public key in use, as we will discuss in Section 23.2. If secure remote access is provided using Secure Shell (SSH), then an appropriate server, and possibly client keys, must be created.

Cryptographic file systems are another use of encryption. If desired, these must be created and secured with suitable keys.

<!-- PDF_PAGE: 673 -->

# PDF p. 673

## 12.5 Security Maintenance

Once the system is appropriately built, secured, and deployed, the process of maintaining security is continuous. This results from the constantly changing environment, the discovery of new vulnerabilities, and the exposure to new threats. NIST SP 800-123 suggests that this process of security maintenance includes the following additional steps:

- Monitoring and analyzing logging information
- Performing regular backups
- Recovering from security compromises
- Regularly testing system security
- Using appropriate software maintenance processes to patch and update all critical software and to monitor and revise configuration as needed

We have already noted the need to configure automatic patching and update where possible or to have a timely process to manually test and install patches on high-availability systems. We have also noted that the system should be regularly tested using checklist or automated tools where possible. We will discuss the process of incident response in Section 17.4. We now consider the critical logging and backup procedures.

<!-- PDF_PAGE: 674 -->

# PDF p. 674

## Logging

NIST SP 800-123 notes that 'logging is a cornerstone of a sound security posture.' Logging is a reactive control that can only inform you about bad things that have already happened. But effective logging helps ensure that in the event of a system breach or failure, system administrators can more quickly and accurately identify what happened and thus most effectively focus their remediation and recovery efforts. The key is to ensure that you capture the correct data in the logs and are then able to appropriately monitor and analyze these data. Logging information can be generated by the system, network, and applications. The range of logging data acquired should be determined during the system planning stage, as it depends on the security requirements and information sensitivity of the server.

Logging can generate significant volumes of information. It is important that sufficient space is allocated for it. A suitable automatic log rotation and archive system should also be configured to assist in managing the overall size of the logging information.

Manual analysis of logs is tedious and is not a reliable means of detecting adverse events. Rather, some form of automated analysis is preferred, as it is more likely to identify abnormal activity. Intrusion Detection Systems, such as those we discuss in Chapter 8, perform such automated analysis.

We will discuss the process of logging further in Chapter 18.

<!-- PDF_PAGE: 675 -->

# PDF p. 675

## Data Backup and Archive

Performing regular backups of data on a system is another critical control that assists with maintaining the integrity of the system and user data. There are many reasons why data can be lost from a system, including hardware or software failures or accidental or deliberate corruption. There may also be legal or operational requirements for the retention of data. Backup is the process of making copies of data at regular intervals, allowing the recovery of lost or corrupted data over relatively short time periods of a few hours to some weeks. Archive is the process of retaining copies of data over extended periods of time, being months or years, in order to meet legal and operational requirements to access past data. These processes are often linked and managed together, although they do address distinct needs.

The needs and policy relating to backup and archive should be determined during the system planning stage. Key decisions include whether the backup copies are kept online or offline and whether copies are stored locally or transported to a remote site. The trade-offs include ease of implementation and cost versus greater security and robustness against different threats.

A good example of the consequences of poor choices here was seen in the attack on an Australian hosting provider in early 2011. The attackers destroyed not only the live copies of thousands of customers' sites, but also all of the online backup copies. As a result, many customers who had not kept their own backup copies lost all of their site content and data, with serious consequences for many of them and for the hosting provider as well. In other examples, many organizations that only retained onsite backups have lost all their data as a result of fire or flooding in their IT center. These risks must be appropriately evaluated.

<!-- PDF_PAGE: 676 -->

# PDF p. 676

## 12.6 Linux/Unix Security

Having discussed the process of enhancing security in operating systems through careful installation, configuration, and management, we now consider some specific aspects of this process as it relates to Unix and Linux systems.

There are a large range of resources available to assist administrators of these systems, including many texts, for example Evi Nemeth's well regarded handbook [NEME17], online resources such as the 'Linux Documentation Project,' and specific system hardening guides such as those provided by the 'NSA-Security Configuration Guides.' These resources should be used as part of the system security planning process in order to incorporate procedures appropriate to the security requirements identified for the system.

<!-- PDF_PAGE: 677 -->

# PDF p. 677

## Patch Management

Ensuring that system and application code is kept up to date with security patches is a widely recognized and critical control for maintaining security.

Modern Unix and Linux distributions typically include tools for automatically downloading and installing software updates, including security updates, which can minimize the time a system is vulnerable to known vulnerabilities for which patches exist. For example, Red Hat, Fedora, and CentOS include up2date or yum ; SuSE includes yast ; and Debian uses apt-get , though you must run it as a cron job for automatic updates. It is important to configure whichever update tool is provided on the distribution in use to install at least critical security patches in a timely manner.

As noted earlier, high-availability systems that do not run automatic updates because they may possibly introduce instability should validate all patches on test systems before deploying them to production systems.

<!-- PDF_PAGE: 678 -->

# PDF p. 678

## Application and Service Configuration

Configuration of applications and services on Unix and Linux systems is most commonly implemented using separate text files for each application and service. System-wide configuration details are generally located either in the ' /etc ' directory or in the installation tree for a specific application. Where appropriate, individual user configurations that can override the system defaults are located in hidden 'dot' files in each user's home directory. The name, format, and usage of these files are very much dependent on the particular system version and applications in use. Hence, the systems administrators responsible for the secure configuration of such a system must be suitably trained and familiar with them.

Traditionally, these files were individually edited using a text editor, with any changes made taking effect either when the system was next rebooted or when the relevant process was sent a signal indicating that it should reload its configuration settings. Current systems often provide a GUI interface to these configuration files to ease management for novice administrators. Using such a manager may be appropriate for small sites with a limited number of systems. Organizations with larger numbers of systems may instead employ some form of centralized management, with a central repository of critical configuration files that can be automatically customized and distributed to the systems they manage.

The most important changes needed to improve system security are to disable services, especially remotely accessible services, and applications that are not required and to then ensure that applications and services that are needed are appropriately configured, following the relevant security guidance for each.

<!-- PDF_PAGE: 679 -->

# PDF p. 679

## Users, Groups, and Permissions

As we described in Section 4.4, Unix and Linux systems implement discretionary access control to all file system resources. These include not only files and directories but also devices, processes, memory, and indeed most system resources. Access is specified as granting read, write, and execute permissions to each of owner, group, and others for each resource, as shown in Figure 4.5. These are set using the chmod command. Some systems also support extended file attributes with access control lists that provide more flexibility by specifying these permissions for each entry in a list of users and groups. These extended access rights are typically set and displayed using the getfacl and setfacl commands. These commands can also be used to specify set user or set group permissions on the resource.

Information on user accounts and group membership are traditionally stored in the /etc/passwd and /etc/group files, though modern systems also have the ability to import these details from external repositories queried using LDAP or NIS, for example. These sources of information, and indeed of any associated authentication credentials, are specified in the PAM (pluggable authentication module) configuration for the system, often using text files in the /etc/pam.d directory.

In order to partition access to information and resources on the system, users need to be assigned to appropriate groups granting them any required access. The number and assignments to groups should be decided during the system security planning process and then configured in the appropriate information repository, whether locally using the configuration files in /etc or on some centralized database. At this time, any default or generic users supplied with the system should be checked and removed if not required. Other accounts that are required but are not associated with a user who needs to login should have login capability disabled and any associated password or authentication credential removed.

Guides to hardening Unix and Linux systems also often recommend changing the access permissions for critical directories and files in order to further limit access to them. Programs that set user (setuid) to root or set group (setgid) to a privileged group are key targets for attackers. As we discussed in detail in Section 4.4, such programs execute with superuser rights or with access to resources belonging to the privileged group, no matter which user executes them. A software vulnerability in such a program can potentially be exploited by an attacker to gain these elevated privileges. This is known as a local exploit.

<!-- PDF_PAGE: 680 -->

# PDF p. 680

A software vulnerability in a network server could be triggered by a remote attacker. This is known as a remote exploit.

It is widely accepted that the number and size of setuid root programs in particular should be minimized. They cannot be eliminated, as superuser privileges are required to access some resources on the system. The programs that manage user login and allow network services to bind to privileged ports are examples. However, other programs that were once setuid root for programmer convenience can function as well if made setgid to a suitable privileged group that has the necessary access to some resource. Programs to display system state or deliver mail have been modified in this way. System hardening guides may recommend further changes and indeed the removal of some such programs that are not required on a particular system.

<!-- PDF_PAGE: 681 -->

# PDF p. 681

## Remote Access Controls

Given that remote exploits are of concern, it is important to limit access to only those services required. This function may be provided by a perimeter firewall, as we discussed in Chapter 9. However, host-based firewall or network access control mechanisms may provide additional defenses. Unix and Linux systems support several alternatives for this.

The TCP Wrappers library and tcpd daemon provide one mechanism that network servers may use. Lightly loaded services may be 'wrapped' using tcpd , which listens for connection requests on their behalf. It confirms that any request is permitted by configured policy before accepting it and invoking the server program to handle it. Requests that are rejected are logged. More complex and heavily loaded servers incorporate this functionality into their own connection management code using the TCP Wrappers library and the same policy configuration files. These files are /etc/hosts.allow and /etc/hosts.deny , which should be set as policy requires.

There are several host firewall programs that may be used. Linux systems primarily use the iptables program to configure the netfilter kernel module. This provides comprehensive, though complex, stateful packet filtering, monitoring, and modification capabilities. BSD-based systems (including macOS) now use the pf program with similar capabilities. Most systems provide an administrative utility to generate common configurations and to select which services will be permitted to access the system. These should be used unless there are non-standard requirements, given the skill and knowledge needed to run these programs to edit their configuration files.

<!-- PDF_PAGE: 682 -->

# PDF p. 682

## Logging and Log Rotation

Most applications can be configured to log with levels of detail ranging from 'debugging' (maximum detail) to 'none.' Some middle setting is usually the best choice, but you should not assume that the default setting is necessarily appropriate.

In addition, many applications allow you to specify either a dedicated file to write application event data to or a syslog facility to use when writing log data to /dev/log . If you wish to handle system logs in a consistent, centralized manner, it is usually preferable for applications to send their log data to /dev/log . Note, however, that logrotate can be configured to rotate any logs on the system, whether written by syslogd, Syslog-NG , or individual applications.

<!-- PDF_PAGE: 683 -->

# PDF p. 683

## Application Security Using a Chroot Jail

Some network-accessible services do not require access to the full file system, but rather only need a limited set of data files and directories for their operation. FTP is a common example of such a service. It provides the ability to download files from, and upload files to, a specified directory tree. If such a server were compromised and had access to the entire system, an attacker could potentially access and compromise data elsewhere. Unix and Linux systems provide a mechanism to run such services in a chroot jail, which restricts the server's view of the file system to just a specified portion. This is done using the chroot system call that confines a process to some subset of the file system by mapping the root of the filesystem '/' to some other directory (e.g.,

/srv/ftp/public appears to actually be in / (e.g., the 'real' directory

/srv/ftp/public/etc/myconfigfile

/etc/myconfigfile in the chroot jail). Files in directories outside the chroot jail (e.g., /srv/www or /etc.

). To the 'chrooted' server, everything in this chroot jail appears as ) are not visible or reachable at all.

Chrooting therefore helps contain the effects of a given server being compromised or hijacked. The main disadvantage of this method is added complexity: A number of files (including all executable libraries used by the server), directories, and devices needed must be copied into the chroot jail. Determining just what needs to go into the jail for the server to work properly can be tricky, though detailed procedures for chrooting many different applications are available.

Troubleshooting a chrooted application can also be difficult. Even if an application explicitly supports this feature, it may behave in unexpected ways when run chrooted. Note also that if the chrooted process runs as root, it can 'break out' of the chroot jail with little difficulty. Still, the advantages usually far outweigh the disadvantages of chrooting network services.

<!-- PDF_PAGE: 684 -->

# PDF p. 684

## Security Testing

The system hardening guides such as those provided by the 'NSA-Security Configuration Guides' include security checklists for a number of Unix and Linux distributions that may be followed.

There are also a number of commercial and open-source tools available to perform system security scanning and vulnerability testing. One of the best known is 'Nessus.' This was originally an open-source tool and was commercialized in 2005, though some limited free-use versions are available. 'Tripwire' is a well-known file integrity checking tool that maintains a database of cryptographic hashes of monitored files and scans to detect any changes, whether as a result of malicious attack or simply accidental or incorrectly managed update. This also was originally an open-source tool but now has both commercial and free variants available. The 'Nmap' network scanner is another well-known and deployed assessment tool that focuses on identifying and profiling hosts on the target network and the network services they offer.

<!-- PDF_PAGE: 685 -->

# PDF p. 685

## 12.7 Windows Security

We now consider some specific issues with the secure installation, configuration, and management of Microsoft Windows systems. These systems have for many years formed a significant portion of all 'general purpose' system installations. Hence, they have been specifically targeted by attackers and consequently security countermeasures are needed to deal with these challenges. The process of providing appropriate levels of security still follows the general outline we describe in this chapter.

Again, there are a large range of resources available to assist administrators of these systems, including online resources such as the 'Microsoft Security Tools &amp; Checklists' and specific system hardening guides such as those provided by the 'NSA-Security Configuration Guides.'

<!-- PDF_PAGE: 686 -->

# PDF p. 686

Patch Management
The “Windows Update” service and the “Windows Server Update Services”
assist with the regular maintenance of Microsoft software and should be
configured and used. Many other third-party applications also provide automatic
update support, and these should be enabled for selected applications.




                                Page 686 of 1641

[Original PDF p. 686 — check-p0686 no Drive](https://drive.google.com/file/d/1L99XvRHOulZqZEqJU_o18z3lg8E-qdM_/view?usp=drivesdk) `Imagens/computer-security/check-p0686.png`

<!-- PDF_PAGE: 687 -->

# PDF p. 687

Users Administration and Access Controls
Users and groups in Windows systems are defined with a Security ID (SID).
This information may be stored and used locally on a single system in the
Security Account Manager (SAM). It may also be centrally managed for a
group of systems belonging to a domain, with the information supplied by a
central Active Directory (AD) system using the LDAP protocol. Most
organizations with multiple systems will manage them using domains. These
systems can also enforce common policy on users on any system in the domain.
Windows systems implement discretionary access controls to system resources
such as files, shared memory, and named pipes. The access control list has a
number of entries that may grant or deny access rights to a specific SID, which
may be for an individual user or for some group of users. Windows Vista and
later systems also include mandatory integrity controls. These label all objects,
such as processes and files, and all users as being of low, medium, high, or
system integrity level. Then whenever data are written to an object, the system
first ensures that the subject’s integrity is equal to or higher than the object’s
level. This implements a form of the Biba Integrity model [BIBA77], that
specifically targets the issue of untrusted remote code executing in, for example,
Windows Internet Explorer, to try to modify local resources.
Windows systems also define privileges, which are system wide and granted to
user accounts. Examples of privileges include the ability to back up the
computer (which requires overriding the normal access controls to obtain a
complete backup) or the ability to change the system time. Some privileges are
considered dangerous, as an attacker may use them to damage the system.
Hence, they must be granted with care. Others are regarded as benign and may
be granted to many or all user accounts.
As with any system, hardening the system configuration can include further
limiting the rights and privileges granted to users and groups on the system.
Because the access control list gives deny entries greater precedence, you can
set an explicit deny permission to prevent unauthorized access to some resource,
even if the user is a member of a group that otherwise grants access.
When accessing files on a shared resource, a combination of share and NTFS
permissions may be used to provide additional security and granularity. For
example, you can grant full control to a share but read-only access to the files
within it. If access-based enumeration is enabled on shared resources, it can
automatically hide any objects that a user is not permitted to read. This is useful
with shared folders containing many users’ home directories, for example.

You should also ensure that users with administrative rights use them only when
required and otherwise access the system as normal users. The User Account

                                  Page 687 of 1641

[Original PDF p. 687 — check-p0687 no Drive](https://drive.google.com/file/d/1E0JBnw7FEqvORRo1CoKjzp8RdqNDExS_/view?usp=drivesdk) `Imagens/computer-security/check-p0687.png`

<!-- PDF_PAGE: 688 -->

# PDF p. 688

Control (UAC) provided in Vista and later systems assists with this
requirement. These systems also provide Low Privilege Service Accounts that
may be used for long-lived service processes, such as file, print, and DNS
services that do not require elevated privileges.




                               Page 688 of 1641

[Original PDF p. 688 — check-p0688 no Drive](https://drive.google.com/file/d/1G9C8i97CwMN7rpFbhYk3aGi3PS5IJTBx/view?usp=drivesdk) `Imagens/computer-security/check-p0688.png`

<!-- PDF_PAGE: 689 -->

# PDF p. 689

## Application and Service Configuration

Unlike Unix and Linux systems, much of the configuration information in Windows systems is centralized in the Registry, which forms a database of keys and values that may be queried and interpreted by applications on these systems.

Changes to these values can be made within specific applications, setting preferences in the application that are then saved in the registry using the appropriate keys and values. This approach hides the detailed representation from the administrator. Alternatively, the registry keys can be directly modified using the 'Registry Editor.' This approach is more useful for making bulk changes, such as those recommended in hardening guides. These changes may also be recorded in a central repository and pushed out whenever a user logs in to a system within a network domain.

<!-- PDF_PAGE: 690 -->

# PDF p. 690

## Other Security Controls

Given the predominance of malware that targets Windows systems, it is essential that suitable anti-virus, anti-spyware, personal firewall, and other malware and attack detection and handling software packages are installed and configured on such systems. This is clearly needed for network connected systems, as shown by the high-incidence numbers in reports such as [VERI22]. However, as the Stuxnet attacks in 2010 show, even isolated systems updated using removable media are vulnerable and thus must also be protected.

Current generation Windows systems include some basic firewall and malware countermeasure capabilities, which should certainly be used at a minimum. However, many organizations find that these should be augmented with one or more of the many commercial products available. One issue of concern is undesirable interactions between anti-virus and other products from multiple vendors. Care is needed when planning and installing such products to identify possible adverse interactions and to ensure the set of products in use are compatible with each other.

Windows systems also support a range of cryptographic functions that may be used where desirable. These include support for encrypting files and directories using the Encrypting File System (EFS) and for full-disk encryption with AES using BitLocker.

<!-- PDF_PAGE: 691 -->

# PDF p. 691

## Security Testing

The system hardening guides such as those provided by the 'NSA-Security Configuration Guides' also include security checklists for various versions of Windows.

There are also a number of commercial and open-source tools available to perform system security scanning and vulnerability testing of Windows systems. Larger organizations are likely better served using one of the larger, centralized, commercial security analysis suites available.

<!-- PDF_PAGE: 692 -->

# PDF p. 692

## 12.8 Virtualization Security

Virtualization refers to a technology that provides an abstraction of the computing resources used by some software, which thus runs in a simulated environment called a virtual machine (VM). There are many types of virtualization; however, in this section we are most interested in full virtualization . This allows multiple full operating system instances to execute on virtual hardware, supported by a hypervisor that manages access to the actual physical hardware resources. Benefits arising from using virtualization include better efficiency in the use of the physical system resources than is typically seen using a single operating system instance. This is particularly evident in the provision of virtualized server systems. Virtualization can also provide support for multiple distinct operating systems and associated applications on the one physical system. This is more commonly seen on client systems.

There are a number of additional security concerns raised in virtualized systems as a consequence both of the multiple operating systems executing side by side and of the presence of the virtualized environment and hypervisor as a layer below the operating system kernels and the security services they provide. [CLEE09] presents a survey of some of the security issues arising from such a use of virtualization, a number of which we will discuss further.

<!-- PDF_PAGE: 693 -->

# PDF p. 693

Virtualization Alternatives
The hypervisor is software that sits between the hardware and the VMs and acts
as a resource broker. Simply put, it allows multiple VMs to safely coexist on a
single physical server host and share that host’s resources. The virtualizing
software provides abstraction of all physical resources (such as processor,
memory, network, and storage) and thus enables multiple computing stacks,
called virtual machines, to be run on a single physical host.
Each VM includes an OS, called the guest OS. This OS may be the same as the
host OS, if present, or a different one. For example, a guest Windows OS could
be run in a VM on top of a Linux host OS. The guest OS, in turn, supports a set
of standard library functions and other binary files and applications. From the
point of view of the applications and the user, this stack appears as an actual
machine with hardware and an OS; thus, the term virtual machine is
appropriate. In other words, it is the hardware that is being virtualized.
The principal functions performed by a hypervisor are the following:
• Execution management of VMs: Includes scheduling VMs for execution,
      virtual memory management to ensure VM isolation from other VMs,
      and context switching between various processor states. Also includes
      isolation of VMs to prevent conflicts in resource usage and emulation of
      timer and interrupt mechanisms.
• Devices emulation and access control: Emulating all network and storage
      (block) devices that different native drivers in VMs are expecting and
      mediating access to physical devices by different VMs.
• Execution of privileged operations by hypervisor for guest VMs: Certain
      operations invoked by guest OSs, instead of being executed directly by
      the host hardware, may have to be executed on its behalf by the
      hypervisor because of their privileged nature.
• Management of VMs (also called VM lifecycle management): Configuring
      guest VMs and controlling VM states (e.g., Start, Pause, Stop).
• Administration of hypervisor platform and hypervisor software: Involves
      the setting of parameters for user interactions with the hypervisor host as
      well as hypervisor software.
Type 1 Hypervisor

There are two types of hypervisors, distinguished by whether there is an OS
between the hypervisor and the host. A type 1 hypervisor (see Figure 12.2a) is
loaded as a software layer directly onto a physical server, much like an OS is
loaded; this is referred to as native virtualization. The type 1 hypervisor can
directly control the physical resources of the host. Once it is installed and
configured, the server is then capable of supporting virtual machines as guests.
In mature environments, where virtualization hosts are clustered together for

                                 Page 693 of 1641

[Original PDF p. 693 — check-p0693 no Drive](https://drive.google.com/file/d/1fTL5DnL9FoYlmXNjODwtgnNwGUan8Cci/view?usp=drivesdk) `Imagens/computer-security/check-p0693.png`

<!-- PDF_PAGE: 694 -->

# PDF p. 694

increased availability and load balancing, a hypervisor can be staged on a new
host. Then, that new host is joined to an existing cluster, and VMs can be
moved to the new host without any interruption of service.
Figure 12.2 Comparison of Virtual Machines and Containers




Type 2 Hypervisor

A type 2 hypervisor exploits the resources and functions of a host OS and runs
as a software module on top of the OS (see Figure 12.2b); this is referred to as
hosted virtualization. It relies on the OS to handle all of the hardware
interactions on the hypervisor’s behalf.
Key differences between the two hypervisor types are as follows:
• Typically, type 1 hypervisors perform better than type 2 hypervisors. Because
      a type 1 hypervisor doesn’t compete for resources with an OS, there are
      more resources available on the host and, by extension, more virtual


                                Page 694 of 1641

### Visual source notes

The comparison shows type 1 and type 2 hypervisors and application container virtualization.

[Original PDF p. 694 — asset-p0694-01 no Drive](https://drive.google.com/file/d/126vSlQ7fb7TEs8Y5JyKlE-0vWmNFkfb7/view?usp=drivesdk) `Imagens/computer-security/asset-p0694-01.png` · [Original PDF p. 694 — check-p0694 no Drive](https://drive.google.com/file/d/1cxSeSI_n8ElhvmvEHqtzwk8beco5tRT1/view?usp=drivesdk) `Imagens/computer-security/check-p0694.png`

<!-- PDF_PAGE: 695 -->

# PDF p. 695

- machines can be hosted on a virtualization server using a type 1 hypervisor.
- Type 1 hypervisors are also considered to be more secure than the type 2 hypervisors. Virtual machines on a type 1 hypervisor make resource requests that are handled external to that guest, and they cannot affect other VMs or the hypervisor they are supported by. This is not necessarily true for VMs on a type 2 hypervisor and a malicious guest could potentially affect more than itself.
- Type 2 hypervisors allow a user to take advantage of virtualization without needing to dedicate a server to only that function. Developers who need to run multiple environments as part of their process, in addition to taking advantage of the personal productive workspace that a PC OS provides, can do both with a type 2 hypervisor installed as an application on their Linux, macOS, or Windows desktop. The virtual machines that are created and used can be migrated or copied from one hypervisor environment to another, reducing deployment time and increasing the accuracy of what is deployed and reducing the time to market a project.

Native virtualization systems are typically seen in servers, with the goal of improving the execution efficiency of the hardware. They are arguably also more secure, as they have fewer additional layers than the alternative hosted approach. Hosted virtualization systems are more common in clients, where they run alongside other applications on the host OS and are used to support applications for alternate operating system versions or types.

In virtualized systems, the available hardware resources must be appropriately shared among the various guest OSs. These include CPU, memory, disk, network, and other attached devices. CPU and memory are generally partitioned between these and scheduled as required. Disk storage may be partitioned, with each guest having exclusive use of some disk resources. Alternatively, a 'virtual disk' may be created for each guest, which appears to it as a physical disk with a full file-system but is viewed externally as a single 'disk image' file on the underlying file-system. Attached devices such as optical disks or USB devices are generally allocated to a single guest OS at a time.

Several alternatives exist for providing network access. The guest OS may have direct access to distinct network interface cards on the system, the hypervisor may mediate access to shared interfaces, or the hypervisor may implement virtual network interface cards for each guest, bridging or routing traffic between guests as required. This last approach uses one or more virtual network switches, which are implemented in the hypervisor kernel, and is quite common. It is arguably the most efficient approach since traffic between guests does not need to be relayed via external network links. It does have security consequences in that this traffic is not subject to monitoring by probes attached to physical networks, such as we discussed in Chapter 9.

<!-- PDF_PAGE: 696 -->

# PDF p. 696

When a number of virtualized systems and hypervisors are grouped together in a data center, or even between data centers, the various systems need to connect to appropriate network segments, with suitable routing and firewalls connecting them together, and to the Internet. The cloud computing solutions we will discuss in Chapter 13 use this structure, as do computing solutions for some large organizations. The network connections can be made with physical, external links using IDS and firewalls to link them together as we discussed in Chapters 8 and 9. However, this approach limits the flexibility of the virtualized solution, as virtual machines can only be migrated to other hosts with the required physical network connections already in place. VLANs can provide more flexibility in the network architecture but are still limited by the physical network connections and VLAN configuration. Greater flexibility still is provided by software-defined networks (SDNs), which enable network segments to logically span multiple servers within and between data centers while using the same underlying physical network. There are several possible approaches to providing SDNs, including the use of overlay networks . These abstract all layer 2 and 3 addresses from the underlying physical network into whatever logical network structure is required. And this structure can be easily changed and extended as needed. The IETF standard DOVE (Distributed Overlay Virtual Ethernet), which uses VXLAN (Virtual Extended Local Area Network) can be used to implement such an overlay network. With this flexible structure, it is possible to locate virtual servers, virtual IDSs, and virtual firewalls anywhere within the network as required. We further discuss the use of secure virtual networks and firewalls later in this section.

## Containers

A relatively recent approach to virtualization, known as container virtualization or application virtualization , is worth noting (see Figure 12.2c). In this approach, software known as a virtualization container runs on top of the host OS kernel and provides an isolated execution environment for applications. Unlike hypervisor-based VMs, containers do not aim to emulate physical servers. Instead, all containerized applications on a host share a common OS kernel. This eliminates the resources needed to run a separate OS for each application and can greatly reduce overhead.

For containers, only a small container engine is required as support. The container engine sets up each container as an isolated instance by requesting dedicated resources from the OS for each container. Each container app then directly uses the resources of the host OS. VM virtualization functions at the border of hardware and OS. It's able to provide strong performance isolation and security guarantees with the narrowed interface between VMs and hypervisors. Containerization, which sits between the OS and applications, incurs lower overhead but potentially introduces greater security vulnerabilities.

<!-- PDF_PAGE: 697 -->

# PDF p. 697

Page 697 of 1641

[Original PDF p. 697 — check-p0697 no Drive](https://drive.google.com/file/d/16318Up_6oNbAbox1zaLjPrt2kQzZiqUu/view?usp=drivesdk) `Imagens/computer-security/check-p0697.png`

<!-- PDF_PAGE: 698 -->

# PDF p. 698

Virtualization Security Issues
[CLEE09] and NIST SP 800-125 (Guide to Security for Full Virtualization
Technologies, January 2011) both detail a number of security concerns that
result from the use of virtualized systems, including:
• Guest OS isolation, ensuring that programs executing within a guest OS may
      access and use only the resources allocated to it and not covertly interact
      with programs or data in other guest OSs or in the hypervisor.
• Guest OS monitoring by the hypervisor, which has privileged access to the
      programs and data in each guest OS and must be trusted as secure from
      subversion and compromised use of this access.
• Virtualized environment security, particularly image and snapshot
      management, which attackers may attempt to view or modify.

These security concerns may be regarded as an extension of the concerns we
have already discussed with securing operating systems and applications. If a
particular operating system and application configuration is vulnerable when
running directly on hardware in some context, it will most likely also be
vulnerable when running in a virtualized environment. And should that system
actually be compromised, it would be at least as capable of attacking other
nearby systems, whether they are also executing directly on hardware or
running as other guests in a virtualized environment. The use of a virtualized
environment may improve security by further isolating network traffic between
guests than would be the case when such systems run natively; however, this
traffic is not visible to external IDS or firewall systems and may require the use
of virtual firewalls to manage. Furthermore, the ability of the hypervisor to
transparently monitor activity on all guest OSs may be used as a form of virtual
firewall or IDS to assist in securing these systems. However, the presence of the
virtualized environment and the hypervisor may reduce security if
vulnerabilities that attackers may exploit exist within it. Such vulnerabilities
could allow programs executing in a guest to covertly access the hypervisor
and, hence, other guest OS resources. This is known as VM escape and is of
concern, as we discussed in Section 6.8. Virtualized systems also often provide
support for suspending an executing guest OS in a snapshot, saving that image
and then restarting execution at a later time, possibly even on another system. If
an attacker can view or modify this image, they can compromise the security of
the data and programs contained within it. The use of infrastructure with many
virtualized systems within and between data centers, linked using software-
defined networks, raise further security concerns.
Thus, the use of virtualization adds additional layers of concern, as we have
previously noted. Securing virtualized systems means extending the security
process to secure and harden these additional layers. In addition to securing


                                 Page 698 of 1641

[Original PDF p. 698 — check-p0698 no Drive](https://drive.google.com/file/d/1NuMp3Cceo0bEOvQcnzBDwZfGTW4BOnLA/view?usp=drivesdk) `Imagens/computer-security/check-p0698.png`

<!-- PDF_PAGE: 699 -->

# PDF p. 699

each guest operating system and application, the virtualized environment and
the hypervisor must also be secured.




                                Page 699 of 1641

[Original PDF p. 699 — check-p0699 no Drive](https://drive.google.com/file/d/1RGmIaHUlvimLQ1SbYEuRUPXlvmpLNKk7/view?usp=drivesdk) `Imagens/computer-security/check-p0699.png`

<!-- PDF_PAGE: 700 -->

# PDF p. 700

## Securing Virtualization Systems

NIST SP 800-125 provides guidance for providing appropriate security in virtualized systems and states that organizations using virtualization should:

- Carefully plan the security of the virtualized system.
- Secure all elements of a full virtualization solution, including the hypervisor, guest OSs, and virtualized infrastructure, and maintain their security.
- Ensure that the hypervisor is properly secured.
- Restrict and protect administrator access to the virtualization solution.

This is clearly seen as an extension of the process of securing systems that we presented earlier in this chapter.

## Hypervisor Security

The hypervisor should be secured using a process similar to that of securing an operating system. That is, it should be installed in an isolated environment, from known clean media, and updated to the latest patch level in order to minimize the number of vulnerabilities that may be present. It should then be configured so that it is updated automatically, any unused services are disabled or removed, unused hardware is disconnected, appropriate introspection capabilities are used with the guest OSs, and the hypervisor is monitored for any signs of compromise.

Access to the hypervisor should be limited to authorized administrators only, since these users would be capable of accessing and monitoring activity in any of the guest OSs. The hypervisor may support both local and remote administration. This must be configured appropriately, with suitable authentication and encryption mechanisms used, particularly when using remote administration. Remote administration access should also be considered and secured in the design of any network firewall and IDS capability in use. Ideally, such administration traffic should use a separate network with very limited, if any, access provided from outside the organization.

<!-- PDF_PAGE: 701 -->

# PDF p. 701

## Virtualized Infrastructure Security

The wider virtualization infrastructure must be carefully managed and configured. Virtualized system hypervisors manage access to hardware resources such as disk storage and network interfaces. This access must be limited to just the appropriate guest OSs that use any resource, and network connections must be suitably arranged. Access to VM images and snapshots must also be carefully controlled, since these are another potential point of attack.

When multiple virtualized systems are used, NIST SP 800-125B ( Secure Virtual Network Configuration for Virtual Machine (VM) Protection , March 2016) notes three distinct categories of network traffic:

- Management traffic: used for hypervisor administration and configuration of the virtualized infrastructure.
- Infrastructure traffic: such as migration of VM images or connections to network storage technologies.
- Application traffic: between applications running VMs and to external networks. This traffic may be further separated into a number of segments, isolating traffic from applications with different sensitivity levels or from different organizations or departments.

Traffic in each of these should be suitably isolated and protected. This requires the use of a number of network segments, connected as needed by appropriate firewall systems. These may variously use a combination of distinct physical network connections, VLANs, or software-defined networks to provide a suitable network structure. For example, in larger installations, management and infrastructure traffic may use relatively static physical network connections, while the application traffic would use more flexible VLANs or softwaredefined networks layered over a separate base physical network structure.

<!-- PDF_PAGE: 702 -->

# PDF p. 702

Virtual Firewall
As we mentioned in Section 9.4, a virtual firewall provides firewall
capabilities for the network traffic flowing between systems hosted in a
virtualized or cloud environment that does not require this traffic to be routed
out to a physically separate network supporting traditional firewall services.
These capabilities may be provided by a combination of:
• VM Bastion Host: Where a separate VM is used as a bastion host supporting
     the same firewall systems and services that could be configured to run on
     a physically separate bastion, including possibly IDS and IPS services.
     The network connections used by other VMs are configured to connect
     them to suitable subnetworks. These are connected to distinct virtual
     network interfaces on the VM Bastion Host, which can monitor and route
     traffic between them in the same manner and with the same configuration
     possibilities as on a physically separate bastion host. Such systems may
     be provided as a virtual UTM installed into a suitably hardened VM that
     can be easily loaded, configured, and run as needed. A disadvantage of
     this approach is that these virtual bastions compete for the same
     hypervisor host resources as other VMs on that system.
• VM Host-Based Firewall: Where host-based firewall capabilities provided
     by the guest OS running on the VM are configured to secure that host in
     the same manner as used in physically separate systems.

• Hypervisor Firewall: Where firewall capabilities are provided directly by the
        hypervisor.
These capabilities range from stateless or stateful packet inspection in the
virtual network switches that forward network traffic between VMs, to a full
hypervisor firewall capable of monitoring all activity within its VMs. This latter
variant provides capabilities of both host-based and bastion host firewalls, but
from a location outside the traditional host and network structure. It can be more
secure than the other alternatives, as it is not part of the virtualized network, nor
is it visible as a separate VM. It may also be more efficient than the alternatives,
since the resource monitoring and filtering occur within the hypervisor kernel
running directly on the hardware. However, it requires a hypervisor that
supports these features, which also adds to its complexity.

When used in large-scale virtualized environments with many virtualized
systems linked with VLANs or software-defined networks across one or more
data centers, virtual firewall bastions can be provisioned and located as needed
where suitable resources are available. This provides a greater level of
flexibility and scalability than many traditional structures can support.
However, there may still be a need for some physical firewall systems,


                                  Page 702 of 1641

[Original PDF p. 702 — check-p0702 no Drive](https://drive.google.com/file/d/1JkgdvPmHM8qfSkZNWifznirtSDTzoVeU/view?usp=drivesdk) `Imagens/computer-security/check-p0702.png`

<!-- PDF_PAGE: 703 -->

# PDF p. 703

especially to support very high traffic volumes either between virtual servers or
on their connection to the wider Internet.
Hosted Virtualization Security

Hosted virtualized systems, as typically used on client systems, pose some
additional security concerns. These result from the presence of the host OS
under, and other host applications beside, the hypervisor and its guest OSs.
Hence, there are yet more layers to secure. Further, the users of such systems
often have full access to configure the hypervisor and to any VM images and
snapshots. In this case, the use of virtualization is more to provide additional
features and to support multiple operating systems and applications than to
isolate these systems and data from each other and from the users of these
systems.
It is possible to design a host system and virtualization solution that is more
protected from access and modification by the users. This approach may be
used to support well-secured guest OS images used to provide access to
enterprise networks and data and to support central administration and update of
these images. However, there will remain security concerns from possible
compromise of the underlying host OS unless it is adequately secured and
managed.




                                  Page 703 of 1641

[Original PDF p. 703 — check-p0703 no Drive](https://drive.google.com/file/d/15Sdtz70mU2_zpnbzXv9xoHfHoP1SzMJ9/view?usp=drivesdk) `Imagens/computer-security/check-p0703.png`

<!-- PDF_PAGE: 704 -->

# PDF p. 704

## 12.9 Trusted Computer Systems

To provide strong computer security involves both design and implementation. It is difficult, in designing any hardware or software module, to be assured that the design does in fact provide the level of security that was intended. This difficulty results in many unanticipated security vulnerabilities. Even if the design is in some sense correct, it is difficult, if not impossible, to implement the design without errors or bugs, providing yet another host of vulnerabilities. These problems have led to a desire to develop a method to prove, logically or mathematically, that a particular design does satisfy a stated set of security requirements and that the implementation of that design faithfully conforms to the design specification. Initially, research in this area was funded by the U.S. Department of Defense and considerable progress was made in developing models and in applying them to prototype systems. This work was based on the Bell-LaPadula (BLP) model that we introduced in Section 4.5. Because of cost and performance issues, trusted computer systems did not gain a serious foothold in the commercial market. More recently, the interest in trust has reemerged, with the work on trusted computer platforms, a topic we explore in the next section.

<!-- PDF_PAGE: 705 -->

# PDF p. 705

## Reference Monitors

Initial work on trusted computers and trusted operating systems was based on the reference monitor concept, depicted in Figure 12.3. The reference monitor is a controlling element in the hardware and operating system of a computer that regulates the access of subjects to objects on the basis of security parameters of the subject and object. The reference monitor has access to a file, known as the security kernel database, that lists the access privileges (security clearance) of each subject and the protection attributes (classification level) of each object. The reference monitor enforces the security rules from the Bell-LaPadula model (no read up, no write down) and has the following properties:

- Complete mediation: The security rules are enforced on every access, not just, for example, when a file is opened.
- Isolation: The reference monitor and database are protected from unauthorized modification.
- Verifiability: The reference monitor's correctness must be provable. That is, it must be possible to demonstrate mathematically that the reference monitor enforces the security rules and provides complete mediation and isolation.

Figure 12.3 Reference Monitor Concept

<!-- PDF_PAGE: 706 -->

# PDF p. 706

These are stiff requirements. The requirement for complete mediation means that every access to data within main memory and on disk and tape must be mediated. Pure software implementations impose too high a performance penalty to be practical; the solution must be at least partly in hardware. The requirement for isolation means it must not be possible for an attacker, no matter how clever, to change the logic of the reference monitor or the contents of the security kernel database. Finally, the requirement for mathematical proof is formidable for something as complex as a general-purpose computer. A system that can provide such verification is referred to as a trustworthy system. A final element illustrated in Figure 12.3 is an audit file. Important security events, such as detected security violations and authorized changes to the security kernel database, are stored in the audit file.

### Visual source notes

A reference monitor mediates subject-object requests and records audit data while using security policy.

[Original PDF p. 706 — asset-p0706-01 no Drive](https://drive.google.com/file/d/1fRxC7gLEZ0M7GbyC9vuphGgPRr9QsiUF/view?usp=drivesdk) `Imagens/computer-security/asset-p0706-01.png` · [Original PDF p. 706 — check-p0706 no Drive](https://drive.google.com/file/d/1JCcqZrk5HhaxYNXbGi_qjRv_QlYhz1PH/view?usp=drivesdk) `Imagens/computer-security/check-p0706.png`

<!-- PDF_PAGE: 707 -->

# PDF p. 707

TCSEC and Common Criteria
The work done by the National Security Agency and other U.S. government
agencies to develop requirements and evaluation criteria for trusted systems
resulted in the publication of the Trusted Computer System Evaluation Criteria
(TCSEC), informally known as the Orange Book, in the early 1980s. This
focused primarily on protecting information confidentiality. Subsequently, other
countries started work to develop criteria based on the TCSEC that were more
flexible and adaptable to the evolving nature of IT. The process of merging,
extending, and consolidating these various efforts eventually resulted in the
development of the Common Criteria in the late 1990s. The Common Criteria
(CC) for Information Technology and Security Evaluation are ISO standards for
specifying security requirements and defining evaluation criteria
[CCPS12a][CCPS12b]. The aim of these standards is to provide greater
confidence in the security of IT products as a result of formal actions taken
during the process of developing, evaluating, and operating these products. In
the development stage, the CC defines sets of IT requirements of known
validity that can be used to establish the security requirements of prospective
products and systems. Then the CC details how a specific product can be
evaluated against these known requirements, to provide confirmation that it
does indeed meet them, with an appropriate level of confidence. Lastly, when in
operation the evolving IT environment may reveal new vulnerabilities or
concerns. The CC details a process for responding to such changes, and possibly
re-evaluating the product. Following successful evaluation, a particular product
may be listed as CC certified or validated by the appropriate national agency,
such as NIST/NSA in the United States. That agency publishes lists of
evaluated products, which are used by government and industry purchasers who
need to use such products.
The CC defines a common set of potential security requirements for use in
evaluation. The term target of evaluation (TOE) refers to that part of the product
or system that is subject to evaluation. The requirements fall into two
categories:
   1. Functional requirements: Define desired security behavior. CC
      documents establish a set of security functional components that provide
      a standard way of expressing the security functional requirements for a
      TOE.
   2. Assurance requirements: The basis for gaining confidence that the
      claimed security measures are effective and implemented correctly. CC
      documents establish a set of assurance components that provide a
      standard way of expressing the assurance requirements for a TOE.
   Both functional requirements and assurance requirements are organized into
   Classes. A class is a collection of requirements that share a common focus or
   intent. Each of these classes contains a number of families. The requirements
                                 Page 707 of 1641

[Original PDF p. 707 — check-p0707 no Drive](https://drive.google.com/file/d/1aYKKCvG-ycl7qFzTDJr8PuTlUbKXqigm/view?usp=drivesdk) `Imagens/computer-security/check-p0707.png`

<!-- PDF_PAGE: 708 -->

# PDF p. 708

within each family share security objectives, but differ in emphasis or rigor.
   Each family, in turn, contains one or more components. A component
   describes a specific set of security requirements and is the smallest selectable
   set of security requirements for inclusion in the structures defined in the CC.
   We briefly describe the structure of the Privacy Class in Section 19.3. Sets of
   functional and assurance components may be grouped together into reusable
   packages, which are known to be useful in meeting identified objectives. An
   example of such a package would be functional components required for
   Discretionary Access Controls.
   During the evaluation process, a product is evaluated to a specific assurance
   level, defined as a measure of confidence that the security features and
   architecture of an information system (IS) accurately mediate and enforce
   security policy. If the security features of an IS are relied on to protect
   classified or sensitive information and restrict user access, the features must
   be tested to ensure that the security policy is enforced.
The CC defines a scale for rating assurance consisting of seven evaluation
assurance levels (EALs) ranging from the least rigor and scope for assurance
evidence (EAL 1) to the most (EAL 7). The levels are as follows:
• EAL 1: functionally tested
• EAL 2: structurally tested
• EAL 3: methodically tested and checked
• EAL 4: methodically designed, tested, and reviewed
• EAL 5: semiformally designed and tested
• EAL 6: semiformally verified design and tested
• EAL 7: formally verified design and tested
The first four levels reflect various levels of commercial design practice. Only
at the highest of these levels (EAL 4) is there a requirement for any source code
analysis and this only for a portion of the code. The top three levels provide
specific guidance for products developed using security specialists and security-
specific design and engineering approaches.
The evaluation process will relate the security target to one or more of the high-
level design, low-level design, functional specification, source code
implementation, and object code and hardware realization of the TOE. The
degree of rigor used and the depth of analysis are determined by the assurance
level desired for the evaluation. At the higher levels, semiformal or formal
models are used to confirm that the TOE does indeed implement the desired
security target. The evaluation process also involves careful testing of the TOE
to confirm its security features.
The evaluation process is normally monitored and regulated by a government
agency in each country. In the United States, the NIST and the NSA jointly
operate the Common Criteria Evaluation and Validation Scheme (CCEVS).
                                 Page 708 of 1641

[Original PDF p. 708 — check-p0708 no Drive](https://drive.google.com/file/d/1rZXzdU0v7iWhXZZfNWcEErokiCKOv3y1/view?usp=drivesdk) `Imagens/computer-security/check-p0708.png`

<!-- PDF_PAGE: 709 -->

# PDF p. 709

Many countries support a peering arrangement, which allows evaluations
performed in one country to be recognized and accepted in other countries.
Given the time and expense that an evaluation incurs, this is an important
benefit to vendors and consumers. The Common Criteria Portal 66 provides
further information on the relevant agencies and processes used by participating
countries.




                                Page 709 of 1641

[Original PDF p. 709 — check-p0709 no Drive](https://drive.google.com/file/d/1cVkhhalgKytZvtL5d29jCHydcYsqbsdl/view?usp=drivesdk) `Imagens/computer-security/check-p0709.png`

<!-- PDF_PAGE: 710 -->

# PDF p. 710

## 12.10 Trusted Platform Module

The trusted platform module (TPM) is a concept being standardized by an industry consortium, the Trusted Computing Group. The TPM is a hardware module that is at the heart of a hardware/software approach to trusted computing. Indeed, the term trusted computing (TC) is now used in the industry to refer to this type of hardware/software approach.

The TC approach employs a TPM chip on a personal computer motherboard, in a smart card or integrated into the main processor, together with hardware and software that in some sense has been approved or certified to work with the TPM. We can briefly describe the TC approach as follows.

The TPM generates keys that it shares with vulnerable components that pass data around the system, such as storage devices, memory components, and audio/visual hardware. The keys can be used to encrypt the data that flow throughout the machine. The TPM also works with TC-enabled software, including the OS and applications. The software can be assured that the data it receives are trustworthy, and the system can be assured that the software itself is trustworthy.

To achieve these features, TC provides three basic services: authenticated boot, certification, and encryption.

<!-- PDF_PAGE: 711 -->

# PDF p. 711

## Authenticated Boot Service

The authenticated boot service is responsible for booting the entire operating system in stages and assuring that each portion of the OS, as it is loaded, is a version that is approved for use. Typically, an OS boot begins with a small piece of code in the Boot ROM. This piece brings in more code from the Boot Block on the hard drive and transfers execution to that code. This process continues with more and larger blocks of the OS code being brought in until the entire OS boot procedure is complete and the resident OS is booted. At each stage, the TC hardware checks that valid software has been brought in. This may be done by verifying a digital signature associated with the software. The TPM keeps a tamper-evident log of the loading process, using a cryptographic hash function to detect any tampering with the log.

When the process is completed, the tamper-resistant log contains a record that establishes exactly which version of the OS and its various modules are running. It is now possible to expand the trust boundary to include additional hardware and application and utility software. The TC-enabled system maintains an approved list of hardware and software components. To configure a piece of hardware or load a piece of software, the system checks whether the component is on the approved list, whether it is digitally signed (where applicable), and whether its serial number has not been revoked. The result is a configuration of hardware, system software, and applications that is in a welldefined state with approved components.

<!-- PDF_PAGE: 712 -->

# PDF p. 712

## Certification Service

Once a configuration is achieved and logged by the TPM, the TPM can certify the configuration to other parties. The TPM can produce a digital certificate by signing a formatted description of the configuration information using the TPM's private key. Thus, another user, either a local user or a remote system, can have confidence that an unaltered configuration is in use because:

1. The TPM is considered trustworthy. We do not need a further certification of the TPM itself.
2. Only the TPM possesses this TPM's private key. A recipient of the configuration can use the TPM's public key to verify the signature (see Figure 2.7b).

To assure that the configuration is timely, a requester issues a 'challenge' in the form of a random number when requesting a signed certificate from the TPM. The TPM signs a block of data consisting of the configuration information with the random number appended to it. The requester therefore can verify the certificate is both valid and up to date.

The TC scheme provides for a hierarchical approach to certification. The TPM certifies the hardware/OS configuration. Then the OS can certify the presence and configuration of application programs. If a user trusts the TPM and trusts the certified version of the OS, then the user can have confidence in the application's configuration.

<!-- PDF_PAGE: 713 -->

# PDF p. 713

## Encryption Service

The encryption service enables the encryption of data in such a way that the data can be decrypted only by a certain machine, and only if that machine is in a certain configuration. There are several aspects of this service.

First, the TPM maintains a master secret key unique to this machine. From this key, the TPM generates a secret encryption key for every possible configuration of that machine. If data are encrypted while the machine is in one configuration, the data can only be decrypted using that same configuration. If a different configuration is created on the machine, the new configuration will not be able to decrypt the data encrypted by a different configuration.

This scheme can be extended upward, as is done with certification. Thus, it is possible to provide an encryption key to an application so that the application can encrypt data, and decryption can only be done by the desired version of the desired application running on the desired version of the desired OS. These encrypted data can be stored locally, only retrievable by the application that stored them, or transmitted to a peer application on a remote machine. The peer application would have to be in the identical configuration to decrypt the data.

<!-- PDF_PAGE: 714 -->

# PDF p. 714

## TPM Functions

Figure 12.4, based on the most recent TPM specification, is a block diagram of the functional components of the TPM. These are as follows:

- I/O: All commands enter and exit through the I/O component, which provides communication with the other TPM components.
- Cryptographic coprocessor: Includes a processor that is specialized for encryption and related processing. The specific cryptographic algorithms implemented by this component include RSA encryption/decryption, RSA-based digital signatures, and symmetric encryption.
- Key generation: Creates RSA public/private key pairs and symmetric keys.
- HMAC engine: This algorithm is used in various authentication protocols.
- Random number generator (RNG): This component produces random numbers used in a variety of cryptographic algorithms, including key generation, random values in digital signatures, and nonces. A nonce is a random number used once, as in a challenge protocol. The RNG uses a hardware source of randomness (manufacturer specific) and does not rely on a software algorithm that produces pseudo random numbers.
- SHA-1 engine: This component implements the SHA algorithm, which is used in digital signatures and the HMAC algorithm.
- Power detection: Manages the TPM power states in conjunction with the platform power states.
- Opt-in: Provides secure mechanisms to allow the TPM to be enabled or disabled at the customer/user's discretion.
- Execution engine: Runs program code to execute the TPM commands received from the I/O port.
- Nonvolatile memory: Used to store persistent identity and state parameters for this TPM.
- Volatile memory: Temporary storage for execution functions, plus storage of volatile parameters, such as current TPM state, cryptographic keys, and session information.

<!-- PDF_PAGE: 715 -->

# PDF p. 715

### Visual source notes

The TPM block diagram includes cryptographic engines, random generation, key generation, storage, and I/O.

[Original PDF p. 715 — asset-p0715-01 no Drive](https://drive.google.com/file/d/1z0RcmLbvgf38zW4Q3mayLwqRc0CJmtw7/view?usp=drivesdk) `Imagens/computer-security/asset-p0715-01.png` · [Original PDF p. 715 — check-p0715 no Drive](https://drive.google.com/file/d/1uGx3Ot18nE1BGyzgziLqCIyTo9wVSSWs/view?usp=drivesdk) `Imagens/computer-security/check-p0715.png`

<!-- PDF_PAGE: 716 -->

# PDF p. 716

## Protected Storage

To give some feeling for the operation of a TC/TPM system, we look at the protected storage function. The TPM generates and stores a number of encryption keys in a trust hierarchy. At the root of the hierarchy is a storage root key generated by the TPM and accessible only for the TPM's use. From this key, other keys can be generated and protected by encryption with keys closer to the root of the hierarchy.

An important feature of Trusted Platforms is that a TPM protected object can be 'sealed' to a particular software state in a platform. When the TPM protected object is created, the creator indicates the software state that must exist if the secret is to be revealed. When a TPM unwraps the TPM protected object (within the TPM and hidden from view), the TPM checks that the current software state matches the indicated software state. If they match, the TPM permits access to the secret. If they do not match, the TPM denies access to the secret.

Figure 12.5 provides an example of this protection. In this case, there is an encrypted file on local storage that a user application wishes to access. The following steps occur:

- The symmetric key that was used to encrypt the file is stored with the file. The key itself is encrypted with another key to which the TPM has access. The protected key is submitted to the TPM with a request to reveal the key to the application.
- Associated with the protected key is a specification of the hardware/software configuration that may have access to the key. The TPM verifies that the current configuration matches the configuration required for revealing the key. In addition, the requesting application must be specifically authorized to access the key. The TPM uses an authorization protocol to verify authorization.
- If the current configuration is permitted access to the protected key, then the TPM decrypts the key and passes it on to the application.
- The application uses the key to decrypt the file. The application is trusted to then securely discard the key.

<!-- PDF_PAGE: 717 -->

# PDF p. 717

Figure 12.5

Decrypting a File Using a Protected Key




The encryption of a file proceeds in an analogous matter. In this latter case, a
process requests a symmetric key to encrypt the file. The TPM then provides an
encrypted version of the key to be stored with the file.




                                  Page 717 of 1641

### Visual source notes

A TPM verifies the platform environment before making the protected key available to decrypt a file.

[Original PDF p. 717 — asset-p0717-01 no Drive](https://drive.google.com/file/d/1RZwZ9UpMrYU92xk5H5x-BLrmTCP4W9Fd/view?usp=drivesdk) `Imagens/computer-security/asset-p0717-01.png` · [Original PDF p. 717 — check-p0717 no Drive](https://drive.google.com/file/d/1t8PEkqeDynKnzVExk1AVkqzMW__hLw1m/view?usp=drivesdk) `Imagens/computer-security/check-p0717.png`

<!-- PDF_PAGE: 718 -->

# PDF p. 718

12.11 Key Terms, Review
Questions, and Problems
Key Terms
access controls
administrators
application virtualization
archive
backup
chroot
Common Criteria (CC)
container virtualization
full virtualization
guest OS
hardening
hosted virtualization
hypervisor
logging
native virtualization
overlay network
patches
patching
permissions
reference monitor
software-defined network
trusted computer systems
trusted platform module (TPM)
type 1 hypervisor
type 2 hypervisor
virtualization


                        Page 718 of 1641

[Original PDF p. 718 — check-p0718 no Drive](https://drive.google.com/file/d/1p68IhhxkfZrYUTwf7-btC04AMeUWfK-Y/view?usp=drivesdk) `Imagens/computer-security/check-p0718.png`

<!-- PDF_PAGE: 719 -->

# PDF p. 719

## Review Questions

- 12.1 What are the basic steps needed in the process of securing a system?
- 12.2 What is the aim of system security planning?
- 12.3 What are the basic steps needed to secure the base operating system?
- 12.4 Why is keeping all software as up to date as possible so important?
- 12.5 What are the pros and cons of automated patching?
- 12.6 What is the point of removing unnecessary services, applications, and protocols?
- 12.7 What types of additional security controls may be used to secure the base operating system?
- 12.8 What additional steps are used to secure key applications?
- 12.9 What steps are used to maintain system security?
- 12.10 Where is application and service configuration information stored on Unix and Linux systems?
- 12.11 What type of access control model do Unix and Linux systems implement?
- 12.12 What permissions may be specified, and for which subjects, on Unix and Linux systems?
- 12.13 What commands are used to manipulate extended file attributes access lists in Unix and Linux systems?
- 12.14 What effect do set user and set group permissions have when executing files on Unix and Linux systems?
- 12.15 What is the main host firewall program used on Linux systems?
- 12.16 Why is it important to rotate log files?
- 12.17 How is a chroot jail used to improve application security on Unix and Linux systems?
- 12.18 Where are two places user and group information may be stored on Windows systems?
- 12.19 What are the major differences between the implementations of the discretionary access control models on Unix and Linux systems and those on Windows systems?
- 12.20 What are mandatory integrity controls used for in Windows systems?
- 12.21 In Windows, which privilege overrides all ACL checks, and why?
- 12.22 Where is application and service configuration information stored on Windows systems?
- 12.23 What is virtualization?
- 12.24 What virtualization alternatives do we discuss securing?
- 12.25 What are the main security concerns with virtualized systems?
- 12.26 What are the basic steps to secure virtualized systems?

<!-- PDF_PAGE: 720 -->

# PDF p. 720

12.27 What are the two rules that a reference monitor enforces?
12.28 What properties are required of a reference monitor?
12.29 What are the two requirement categories in the Common Criteria?
12.30 Briefly describe the three basic services provided by a TPMs.




                               Page 720 of 1641

[Original PDF p. 720 — check-p0720 no Drive](https://drive.google.com/file/d/1wk73BFBG5tBsgiA4woN_bEvHrBjCOaYp/view?usp=drivesdk) `Imagens/computer-security/check-p0720.png`

<!-- PDF_PAGE: 721 -->

# PDF p. 721

## Problems

- 12.1 State some threats that result from a process running with administrator or root privileges on a system.
- 12.2 Set user (setuid) and set group (setgid) programs and scripts are a powerful mechanism provided by Unix to support 'controlled invocation' to manage access to sensitive resources. However, precisely because of this they are a potential security hole, and bugs in such programs have led to many compromises on Unix systems. Detail a command you could use to locate all set user or group scripts and programs on a Unix system, and how you might use this information.
- 12.3 Why are file system permissions so important in the Linux DAC model? How do they relate or map to the concept of 'subject-action-object' transactions?
- 12.4 User 'ahmed' owns a directory, 'stuff,' containing a text file called 'ourstuff.txt' that he shares with users belonging to the group 'staff.' Those users may read and change this file, but not delete it. They may not add other files to the directory. Others may not read, write, or execute anything in 'stuff.' What would appropriate ownerships and permissions for both the directory 'stuff' and the file 'ourstuff.txt' look like? (Write your answers in the form of 'long listing' output.)
- 12.5 Suppose you operate an Apache-based Linux Web server that hosts your company's e-commerce site. Also suppose that there is a worm called 'WorminatorX,' which exploits a (fictional) buffer overflow bug in the Apache Web server package that can result in a · remote root compromise. Construct a simple threat model that describes the risk this represents: attacker(s), attack-vector, vulnerability, assets, likelihood of occurrence, likely impact, and plausible mitigations.
- 12.6 Why is logging important? What are its limitations as a security control? What are the pros and cons of remote logging?

<!-- PDF_PAGE: 722 -->

# PDF p. 722

- 12.7 Consider an automated audit log analysis tool (e.g., swatch). Can you propose some rules that could be used to distinguish 'suspicious activities' from normal user behavior on a system for some organization?
- 12.8 What are the advantages and disadvantages of using a file integrity checking tool (e.g., tripwire)? This is a program that notifies the administrator of any changes to files on a regular basis. Consider issues such as which files you really only want to change rarely, which files may change more often, and which change often. Discuss how this influences the configuration of the tool, especially as to which parts of the file system are scanned and how much work monitoring its responses imposes on the administrator.
- 12.9 Some have argued that Unix/Linux systems reuse a small number of security features in many contexts across the system, while Windows systems provide a much larger number of more specifically targeted security features used in the appropriate contexts. This may be seen as a trade-off between simplicity and lack of flexibility in the Unix/Linux approach against a better targeted but more complex and harder to correctly configure approach in Windows. Discuss how this trade-off impacts the security of these respective systems and the load placed on administrators in managing their security.
- 12.10 It is recommended that when using BitLocker on a laptop, the laptop should not use standby mode; instead, it should use hibernate mode. Why?
- 12.11 When you review the list of products evaluated against the Common Criteria, such as that found on the Common Criteria Portal website, very few products are evaluated to the higher EAL 6 and EAL 7 assurance levels. Indicate why the requirements of these levels limit the type and complexity of products that can be evaluated to them. Do you believe that a generalpurpose operating system, or database management system, could be evaluated to these levels?
- 12.12 Investigate whether your country has a government agency that manages Common Criteria product evaluations. Locate the website for this function, and then find the list of Evaluated/Verified Products endorsed by this agency. Alternatively, locate the list on the Common Criteria Portal site.

<!-- PDF_PAGE: 723 -->

# PDF p. 723

- 12.13 Assume you work for a government agency and need to purchase smart cards to use for personnel identification that have been evaluated to CC assurance level EAL 5 or better. Using the list of evaluated products you identified in Problem 12.12, select some products that meet this requirement. Examine their certification reports. Then suggest some criteria that you could use to choose among these products.
