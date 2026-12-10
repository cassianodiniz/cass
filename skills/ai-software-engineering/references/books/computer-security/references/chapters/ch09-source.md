# Firewalls and Intrusion Prevention Systems

<!-- PDF_PAGE: 481 -->

# PDF p. 481

## Chapter 9

## Firewalls and Intrusion Prevention Systems

- 9.1 The Need for Firewalls
- 9.2 Firewall Characteristics and Access Policy
- 9.3 Types of Firewalls

Packet Filtering Firewall Stateful Inspection Firewalls Application-Level Gateway Circuit-Level Gateway

- 9.4 Firewall Basing

Bastion Host Host-Based Firewalls Network Device Firewall Virtual Firewall Personal Firewall

- 9.5 Firewall Location and Configurations

DMZ Networks Virtual Private Networks Distributed Firewalls Summary of Firewall Locations and Topologies

- 9.6 Intrusion Prevention Systems

Host-Based IPS Network-Based IPS Distributed or Hybrid IPS Snort Inline

- 9.7 Example: Unified Threat Management Products
- 9.8 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Explain the role of firewalls as part of a computer and network security strategy.
- List the key characteristics and types of firewalls.
- Discuss the various basing options for firewalls.
- Understand the relative merits of various choices for firewall location and configurations.
- Distinguish between firewalls and intrusion prevention systems.

<!-- PDF_PAGE: 482 -->

# PDF p. 482

Firewalls, also known as Gateways, can be an effective means of protecting a
local system or network of systems from network-based security threats while at
the same time affording access to the outside world via wide area networks and
the Internet.




                                Page 482 of 1641

[Original PDF p. 482 — check-p0482 no Drive](https://drive.google.com/file/d/1NZ__zGlW__eIIMnyMs0N_dunrPDM8elk/view?usp=drivesdk) `Imagens/computer-security/check-p0482.png`

<!-- PDF_PAGE: 483 -->

# PDF p. 483

## 9.1 The Need for Firewalls

Information systems in corporations, government agencies, and other organizations have undergone a steady evolution. The following are notable developments:

- Centralized data processing system, with a central mainframe supporting a number of directly connected terminals.
- Local area networks (LANs) interconnecting PCs and terminals to each other and the mainframe.
- Premises network, consisting of a number of LANs, interconnecting PCs, servers, and perhaps a mainframe or two.
- Enterprise-wide network, consisting of multiple geographically distributed premises networks interconnected by a private wide area network (WAN).
- Internet connectivity, in which the various premises networks all hook into the Internet and may or may not also be connected by a private WAN.
- Enterprise cloud computing, which we will describe further in Chapter 13, with virtualized servers located in one or more data centers that can provide both internal organizational and external Internet accessible services.

Internet connectivity is no longer optional for most organizations. The information and services available are essential to the organization. Moreover, individual users within the organization want and need Internet access, and if this is not provided via their LAN, they can use a wireless broadband capability from their PC to an Internet service provider (ISP). However, while Internet access provides benefits to the organization, it enables the outside world to reach and interact with local network assets. This creates a threat to the organization. While it is possible to equip each workstation and server on the premises network with strong security features, such as intrusion protection, this may not be sufficient and in some cases is not cost effective. Consider a network with hundreds or even thousands of systems running various operating systems, such as different versions of Windows, macOS, and Linux. When a security flaw is discovered, each potentially affected system must be upgraded to fix that flaw. This requires scalable configuration management and aggressive patching to function effectively. While difficult, this is possible and is necessary if only host-based security is used. A widely accepted alternative, or at least complement, to host-based security services is the firewall. The firewall is inserted between the premises network and the Internet to establish a controlled link and to erect an outer security wall or perimeter. More generally, a firewall is a boundary system that separates different security domains within and between organizations. The aim of this system is to protect the internal network from attacks and to provide a single choke point where security and auditing can be imposed. The firewall may be a single computer system or a set of two or more systems that cooperate to perform the firewall function.

<!-- PDF_PAGE: 484 -->

# PDF p. 484

The firewall, then, provides an additional layer of defense, insulating the
internal systems from external networks. This follows the classic military
doctrine of “defense in depth,” which is just as applicable to IT security.




                                 Page 484 of 1641

[Original PDF p. 484 — check-p0484 no Drive](https://drive.google.com/file/d/1-eK_jzJgaCNOTgDzdJ54mdJtoJVRyJ59/view?usp=drivesdk) `Imagens/computer-security/check-p0484.png`

<!-- PDF_PAGE: 485 -->

# PDF p. 485

## 9.2 Firewall Characteristics and Access Policy

[BELL94] lists the following design goals for a firewall:

1. All traffic from inside to outside, and vice versa, must pass through the firewall.  This  is  achieved  by  physically  blocking  all  access  to  the  local network except via the firewall. Various configurations are possible, as explained later in this chapter.
2. Only authorized  traffic,  as  defined  by  the  local  security  policy,  will  be allowed to pass. Various types of firewalls, which implement various types of security policies, are used, as explained later in this chapter.
3. The  firewall  itself  is  immune  to  penetration.  This  implies  the  use  of  a hardened system with a secured operating system, as we will describe in Chapter 12.

A  critical  component  in  the  planning  and  implementation  of  a  firewall  is specifying a suitable access policy. This lists the types of traffic authorized to pass through the firewall, including address ranges, protocols, applications, and content types. This policy should be developed  from  the organization's information  security  risk  assessment  and  policy,  which  we  will  discuss  in Chapters 14 and 15. This policy should be developed from a broad specification of which traffic types the organization needs to support. It is then refined to detail the filter elements we will discuss next, which can then be implemented within an appropriate firewall topology.

NIST SP 800-41 ( Guidelines on Firewalls and Firewall Policy , September 2009) lists  a  range  of  characteristics  that  a  firewall  access  policy  could  use  to  filter traffic, including:

- IP Address and Protocol Values: Controls access based on the source or destination addresses and port numbers, direction of flow being inbound or outbound, and other network and transport layer characteristics. This type of filtering is used by packet filter and stateful inspection firewalls. It is typically used to limit access to specific services.
- Application Protocol: Controls access on the basis of authorized application protocol data. This type of filtering is used by an applicationlevel gateway that relays and monitors the exchange of information for specific application protocols, for example, checking Simple Mail Transfer Protocol (SMTP) e-mail for spam, or HTTP Web requests to authorized sites only.

<!-- PDF_PAGE: 486 -->

# PDF p. 486

- User Identity: Controls access based on the user's identity, typically for inside users who identify themselves using some form of secure authentication technology, such as IPSec (see Chapter 22).
- Network Activity: Controls access based on considerations such as the time of request (e.g., only in business hours), rate of requests (e.g., to detect scanning attempts), or other activity patterns.

Before proceeding to the details of firewall types and configurations, it is best to summarize what one can expect from a firewall. The following capabilities are within the scope of a firewall:

1. A firewall defines a single choke point that attempts to keep unauthorized users out of the protected network, prohibit potentially vulnerable services from entering or leaving the network, and provide protection from various kinds of IP spoofing and routing attacks. The use of a single choke point simplifies security management because security capabilities are consolidated on a single system or set of systems.
2. A firewall provides a location for monitoring security-related events. Audits and alarms can be implemented on the firewall system.
3. A firewall is a convenient platform for several Internet functions that are not security related. These include a network address translator, which maps local addresses to Internet addresses, and a network management function, which audits or logs Internet usage.
4. A firewall can serve as the platform for IPSec. Using the tunnel mode capability described in Chapter 22, the firewall can be used to implement virtual private networks.

## Firewalls have their limitations, including the following:

1. The firewall cannot protect against attacks that bypass the firewall. Internal systems may have wired or mobile broadband capability to connect to an ISP. An internal LAN may have direct connections to peer organizations that bypass the firewall.
2. The firewall may not protect fully against internal threats, such as a disgruntled employee or an employee who unwittingly cooperates with an external attacker.
3. An improperly secured wireless LAN may be accessed from outside the organization. An internal firewall that separates portions of an enterprise network cannot guard against wireless communications between local systems on different sides of the internal firewall.
4. A laptop, PDA, or portable storage device may be used and infected outside the corporate network and then attached and used internally.

## 9.3 Types of Firewalls

<!-- PDF_PAGE: 487 -->

# PDF p. 487

A firewall can monitor network traffic at a number of levels, from lowlevel network packets, either individually or as part of a flow, to all traffic within a transport connection, up to inspecting details of application protocols. The choice of which level is appropriate is determined by the desired firewall access policy. It can operate as a positive filter, allowing the passing of only packets that meet specific criteria, or as a negative filter, rejecting any packet that meets certain criteria. The criteria implement the access policy for the firewall that we discussed in the previous section. Depending on the type of firewall, it may examine one or more protocol headers in each packet, the payload of each packet, or the pattern generated by a sequence of packets. In this section, we look at the principal types of firewalls.

<!-- PDF_PAGE: 488 -->

# PDF p. 488

## Packet Filtering Firewall

A packet filtering firewall applies a set of rules to each incoming and outgoing IP packet and then forwards or discards the packet (see Figure 9.1b). The firewall is typically configured to filter packets going in both directions (from and to the internal network). Filtering rules are based on information contained in a network packet:

- Source IP address: The IP address of the system that originated the IP packet (e.g., 192.178.1.1).
- Destination IP address: The IP address of the system the IP packet is trying to reach (e.g., 192.168.1.2).
- Source and destination transport-level address: The transport-level (e.g., TCP or UDP) port number, which defines applications such as SNMP or HTTP.
- IP protocol field: Defines the transport protocol.
- Interface: For a firewall with three or more ports, which interface of the firewall the packet came from or for which interface of the firewall the packet is destined.

<!-- PDF_PAGE: 489 -->

# PDF p. 489

## Types of Firewalls



The packet filter is typically set up as a list of rules based on matches to fields in the IP or TCP header. If there is a match to one of the rules, that rule is invoked to determine whether to forward or discard the packet. If there is no match to any rule, then a default action is taken. Two default policies are possible:

- Default = discard: That which is not expressly permitted is prohibited.
- Default = forward: That which is not expressly prohibited is permitted.

### Visual source notes

Firewall diagram comparing packet filtering, stateful inspection, application-proxy, and circuit-level proxy placement.

[Original PDF p. 489 — asset-p0489-01 no Drive](https://drive.google.com/file/d/1RNAUS4pWp4k5H7QWwrhr-JtPjI-YgDXV/view?usp=drivesdk) `Imagens/computer-security/asset-p0489-01.png` · [Original PDF p. 489 — check-p0489 no Drive](https://drive.google.com/file/d/1cTiBycAJ_K9DlvgziLOXwVJv_WHmjVCx/view?usp=drivesdk) `Imagens/computer-security/check-p0489.png`

<!-- PDF_PAGE: 490 -->

# PDF p. 490

The default discard policy is more conservative. Initially, everything is blocked,
  and services must be added on a case-by-case basis. This policy is more visible
  to users, who are more likely to see the firewall as a hindrance. However, this is
  the policy likely to be preferred by businesses and government organizations.
  Further, visibility to users diminishes as rules are created. The default forward
  policy increases ease of use for end users but provides reduced security; the
  security administrator must, in essence, react to each new security threat as it
  becomes known. This policy may be used by generally more open
  organizations, though with the growth in network attacks, its use is not
  recommended.

  Table 9.1 is a simplified example of a rule set for SMTP traffic. The goal is to
  allow inbound and outbound e-mail traffic but to block all other traffic. The
  rules are applied top to bottom to each packet. The intent of each rule is:
       1. Inbound mail from an external source is allowed (port 25 is for SMTP
          incoming).
       2. This rule is intended to allow a response to an inbound SMTP connection.
       3. Outbound mail to an external source is allowed.
       4. This rule is intended to allow a response to an outbound SMTP
          connection.
       5. This is an explicit statement of the default policy. All rule sets include
          this rule implicitly as the last rule.

  Table 9.1

  Packet-Filtering Examples

Rule       Direction     Src address       Dest address   Protocol    Dest port      Action

 1            In           External           Internal      TCP          25          Permit

 2            Out          Internal           External      TCP      >1023>1023      Permit

 3            Out          Internal           External      TCP          25          Permit

 4            In           External           Internal      TCP      >1023>1023      Permit

 5            Either       Any                Any           Any         Any          Deny
> Defensive note. Treat this historical stateless SMTP example as a comparison. Confirm that filtering checks actual authorized connection state and fails closed for unrelated inbound traffic.

<!-- PDF_PAGE: 491 -->

# PDF p. 491

## Stateless filtering limitations

A rule that relies on TCP flags and port fields has limited context. Verify that inbound responses belong to a permitted established flow by using stateful inspection and testing under the organization’s authorized security procedure. Preserve the default-deny policy and review the order of permit rules.

<!-- PDF_PAGE: 492 -->

# PDF p. 492

•    Most packet filter firewalls do not support advanced user authentication
      schemes. Once again, this limitation is mostly due to the lack of upper-layer
      functionality by the firewall.

•    Packet filter firewalls are generally vulnerable to attacks and exploits that take
      advantage of problems within the TCP/IP specification and protocol stack,
      such as network layer address spoofing. Many packet filter firewalls cannot
      detect a network packet in which the OSI Layer 3 addressing information has
      been altered. Spoofing attacks are generally employed by intruders to bypass
      the security controls implemented in a firewall platform.
•    Finally, due to the small number of variables used in access control decisions,
      packet filter firewalls are susceptible to security breaches caused by
      improper configurations. In other words, it is easy to accidentally configure a
      packet filter firewall to allow traffic types, sources, and destinations that
      should be denied based on an organization’s information security policy.
## Countermeasures for weak packet filtering

Apply source validation at network boundaries. Reject unexpected source-routing options where organizational policy requires it. Use consistent fragment handling and connection-aware filtering, and review minimum logging and alerting requirements.

<!-- PDF_PAGE: 493 -->

# PDF p. 493

fragment is rejected, the filter can remember the packet and discard all subsequent fragments.

<!-- PDF_PAGE: 494 -->

# PDF p. 494

## Stateful Inspection Firewalls

Stateful inspection evaluates packet headers along with the state of existing connections. A state table records connection information and helps distinguish authorized traffic from packets that do not belong to an established flow. The adjacent physical page includes the connection-state table.

<!-- PDF_PAGE: 495 -->

# PDF p. 495

Table 9.2

## Example Stateful Firewall Connection State Table

| Source Address   |   Source Port | Destination Address   |   Destination Port | Connection State   |
|------------------|---------------|-----------------------|--------------------|--------------------|
| 192.168.1.100    |          1030 | 210.9.88.29           |                 80 | Established        |
| 192.168.1.102    |          1031 | 216.32.42.123         |                 80 | Established        |
| 192.168.1.101    |          1033 | 173.66.32.122         |                 25 | Established        |
| 192.168.1.106    |          1035 | 177 . 231.32.12       |                 79 | Established        |
| 223.43.21.231    |          1990 | 192.168.1.6           |                 80 | Established        |
| 219.22.123.32    |          2112 | 192.168.1.6           |                 80 | Established        |
| 210.99.212.18    |          3321 | 192.168.1.6           |                 80 | Established        |
| 24.102.32.23     |          1025 | 192.168.1.6           |                 80 | Established        |
| 223.21.22.12     |          1046 | 192.168.1.6           |                 80 | Established        |

A stateful packet inspection firewall reviews the same packet information as a packet filtering firewall but also records information about TCP connections (see Figure 9.1c). Some stateful firewalls also keep track of TCP sequence numbers to prevent attacks that depend on the sequence number, such as session hijacking. Some even  inspect  limited  amounts  of  application  data  for  some  well-known protocols such as FTP, HTTP, IM, and SIPS commands, in order to identify and track related connections.

[Original PDF p. 495 — check-p0495 no Drive](https://drive.google.com/file/d/14J7BtPUvCAnQT4G9LncT1kNyRWr_KcIy/view?usp=drivesdk) `Imagens/computer-security/check-p0495.png`

<!-- PDF_PAGE: 496 -->

# PDF p. 496

## Application-Level Gateway

An application-level gateway , also called an application proxy, acts as a relay of application-level traffic (see Figure 9.1d). The user contacts the gateway using a TCP/IP application, such as a Web browser or FTP, and the gateway asks the user for the name of the remote host to be accessed. When the user responds and provides a valid user ID and authentication information, the gateway contacts the application on the remote host and relays TCP segments containing the application data between the two endpoints. If the gateway does not implement the proxy code for a specific application, the service is not supported and cannot be forwarded across the firewall. Further, the gateway can be configured to support only specific features of an application that the network administrator considers acceptable while denying all other features.

Application-level gateways tend to be more secure than packet filters. Rather than trying to deal with the numerous possible combinations that are to be allowed and forbidden at the TCP and IP level, the application-level gateway need only scrutinize a few allowable applications. In addition, it is easy to log and audit all incoming traffic at the application level.

A prime disadvantage of this type of gateway is the additional processing overhead on each connection. In effect, there are two spliced connections between the end users, with the gateway at the splice point, and the gateway must examine and forward all traffic in both directions.

<!-- PDF_PAGE: 497 -->

# PDF p. 497

## Circuit-Level Gateway

A fourth type of firewall is the circuit-level gateway or circuit-level proxy (see Figure 9.1e). This can be a stand-alone system or it can be a specialized function performed by an application-level gateway for certain applications. As with an application gateway, a circuit-level gateway does not permit an end-toend TCP connection; rather, the gateway sets up two TCP connections, one between itself and a TCP user on an inner host and one between itself and a TCP user on an outside host. Once the two connections are established, the gateway typically relays TCP segments from one connection to the other without examining the contents. The security function consists of determining which connections will be allowed.

A typical use of circuit-level gateways is a situation in which the system administrator trusts the internal users. The gateway can be configured to support application-level or proxy service on inbound connections and circuit-level functions for outbound connections. In this configuration, the gateway can incur the processing overhead of examining incoming application data for forbidden functions but does not incur that overhead on outgoing data.

An example of a circuit-level gateway implementation is the SOCKS package [KOBL92]; version 5 of SOCKS is specified in RFC 1928. The RFC defines SOCKS in the following fashion:

The protocol described here is designed to provide a framework for clientserver applications in both the TCP and UDP domains to conveniently and securely use the services of a network firewall. The protocol is conceptually a 'shim-layer' between the application layer and the transport layer and as such does not provide network-layer gateway services, such as forwarding of ICMP messages.

SOCKS consists of the following components:

- The SOCKS server, which typically runs on the firewall.
- The SOCKS client library, which runs on internal hosts protected by the firewall.
- SOCKS-ified versions of several standard client programs such as FTP and Web browsers. The implementation of the SOCKS protocol typically involves either the recompilation or relinking of TCP-based client

<!-- PDF_PAGE: 498 -->

# PDF p. 498

applications or the use of alternate dynamically loaded libraries to use the appropriate encapsulation routines in the SOCKS library.

When a TCP-based client wishes to establish a connection to an object that is reachable only via a firewall (such determination is left up to the implementation), it must open a TCP connection to the appropriate SOCKS port on the SOCKS server system. The SOCKS service is located on TCP port 1080. If the connection request succeeds, the client enters a negotiation for the authentication method to be used, authenticates with the chosen method, and then sends a relay request. The SOCKS server evaluates the request and either establishes the appropriate connection or denies it. UDP exchanges are handled in a similar fashion. In essence, a TCP connection is opened to authenticate a user to send and receive UDP segments, and the UDP segments are forwarded as long as the TCP connection is open.

<!-- PDF_PAGE: 499 -->

# PDF p. 499

## 9.4 Firewall Basing

It is common to base a firewall on a stand-alone machine running a common operating system, such as UNIX or Linux, that may be supplied as a preconfigured security appliance. Firewall functionality can also be implemented as a software module in a router or LAN switch, or in a server. In this section, we look at some additional firewall basing considerations.

<!-- PDF_PAGE: 500 -->

# PDF p. 500

## Bastion Host

A bastion host is a system identified by the firewall administrator as a critical strong point in the network's security. Typically, the bastion host serves as a platform for application-level or circuit-level gateways or to support other services such as IPSec. Common characteristics of a bastion host are as follows:

- The bastion host hardware platform executes a secure version of its operating system, making it a hardened system.
- Only the services that the network administrator considers essential are installed on the bastion host. These can include proxy applications for DNS, FTP, HTTP, and SMTP.
- The bastion host may require additional authentication before a user is allowed access to the proxy services. In addition, each proxy service may require its own authentication before granting user access.
- Each proxy is configured to support only a subset of the standard application's command set.
- Each proxy is configured to allow access only to specific host systems. This means that the limited command/feature set may be applied only to a subset of systems on the protected network.
- Each proxy maintains detailed audit information by logging all traffic, each connection, and the duration of each connection. The audit log is an essential tool for discovering and terminating intruder attacks.
- Each proxy module is a very small software package specifically designed for network security. Because of its relative simplicity, it is easier to check such modules for security flaws. For example, a typical UNIX mail application may contain over 20,000 lines of code, while a mail proxy may contain fewer than 1,000.
- Each proxy is independent of other proxies on the bastion host. If there is a problem with the operation of any proxy, or if a future vulnerability is discovered, the proxy can be uninstalled without affecting the operation of the other proxy applications. In addition, if the user population requires support for a new service, the network administrator can easily install the required proxy on the bastion host.
- A proxy generally performs no disk access other than to read its initial configuration file. Hence, the portions of the file system containing executable code can be made read-only. This makes it difficult for an intruder to install Trojan horse sniffers or other dangerous files on the bastion host.
- Each proxy runs as a nonprivileged user in a private and secured directory on the bastion host.

<!-- PDF_PAGE: 501 -->

# PDF p. 501

## Host-Based Firewalls

A host-based firewall is a software module used to secure an individual host. Such modules are available in many operating systems or can be provided as an add-on package. Like conventional stand-alone firewalls, host-resident firewalls filter and restrict the flow of packets. A common location for such firewalls is on a server. There are several advantages to the use of a server-based or workstation-based firewall:

- Filtering rules can be tailored to the host environment. Specific corporate security policies for servers can be implemented with different filters for servers used for different application.
- Protection is provided independent of topology. Thus, both internal and external attacks must pass through the firewall.
- Used in conjunction with stand-alone firewalls, the host-based firewall provides an additional layer of protection. A new type of server can be added to the network, with its own firewall, without the necessity of altering the network firewall configuration.

<!-- PDF_PAGE: 502 -->

# PDF p. 502

Network Device Firewall
Firewall functions, especially packet filtering and stateful inspection
capabilities, are commonly provided in network devices such as routers and
switches to monitor and filter packet flows through the device. They are used to
provide additional layers of protection in conjunction with bastion hosts and
host-based firewalls.




                                Page 502 of 1641

[Original PDF p. 502 — check-p0502 no Drive](https://drive.google.com/file/d/1xWDKvbhM5togs2Ox_Ny8H1Q7smq_CGvQ/view?usp=drivesdk) `Imagens/computer-security/check-p0502.png`

<!-- PDF_PAGE: 503 -->

# PDF p. 503

Virtual Firewall
In a virtualized environment, rather than using physically separate devices as
servers, switches, routers, or firewall bastion hosts, there may be virtualized
versions of these sharing common physical hardware. Firewall capabilities may
also be provided in the hypervisor that manages the virtual machines in this
environment. We will discuss these alternatives further in Section 12.8.




                                Page 503 of 1641

[Original PDF p. 503 — check-p0503 no Drive](https://drive.google.com/file/d/1uK2YozVGguq6uqpqWfbJDKK0ytvMYs-R/view?usp=drivesdk) `Imagens/computer-security/check-p0503.png`

<!-- PDF_PAGE: 504 -->

# PDF p. 504

## Personal Firewall

A personal firewall controls the traffic between a personal computer or workstation on one side and the Internet or enterprise network on the other side. Personal firewall functionality can be used in the home environment and on corporate intranets. Typically, the personal firewall is a software module on the personal computer. In a home environment with multiple computers connected to the Internet, firewall functionality can also be housed in a router that connects all of the home computers to a DSL, cable modem, or other Internet interface.

Personal firewalls are typically much less complex than either server-based firewalls or stand-alone firewalls. The primary role of the personal firewall is to deny unauthorized remote access to the computer. The firewall can also monitor outgoing activity in an attempt to detect and block worms and other malware.

Personal firewall capabilities are provided by the netfilter package on Linux systems, the pf package on BSD and macOS systems, or the Windows Firewall. These packages may be configured on the command-line or with a GUI frontend. When such a personal firewall is enabled, all inbound connections are usually denied except for those the user explicitly permits. Outbound connections are usually allowed. The list of inbound services that can be selectively re-enabled, with their port numbers, may include the following common services:

- Personal file sharing (548, 427)
- Windows sharing (139)
- Personal Web sharing (80, 427)
- Remote login-SSH (22)
- FTP access (20-21, 1024-65535 from 20-21)
- Printer sharing (631, 515)
- IChat Rendezvous (5297, 5298)
- iTunes Music Sharing (3869)
- CVS (2401)
- Gnutella/Limewire (6346)
- ICQ (4000)
- IRC (194)
- MSN Messenger (6891-6900)
- Network Time (123)
- Retrospect (497)
- SMB (without netbios-445)
- VNC (5900-5902)
- WebSTAR Admin (1080, 1443)

When FTP access is enabled, ports 20 and 21 on the local machine are opened for FTP; if others connect to this computer from ports 20 or 21, the ports 1024 through 65535 are open.

<!-- PDF_PAGE: 505 -->

# PDF p. 505

For increased protection, advanced firewall features may be configured. For example, stealth mode hides the system on the Internet by dropping unsolicited communication packets, making it appear as though the system is not present. UDP packets can be blocked, restricting network traffic to TCP packets only for open ports. The firewall also supports logging, an important tool for checking on unwanted activity. Other types of personal firewall allow the user to specify that only selected applications, or applications signed by a valid certificate authority, may provide services accessed from the network.

<!-- PDF_PAGE: 506 -->

# PDF p. 506

## 9.5 Firewall Location and Configurations

As Figure 9.1a indicates, a firewall is positioned to provide a protective barrier between an external (less trusted) source of traffic and an internal (more trusted) network. With that general principle in mind, a security administrator must decide on the location and the number of firewalls needed. In this section, we look at some common options.

<!-- PDF_PAGE: 507 -->

# PDF p. 507

## DMZ Networks

Figure 9.2 illustrates a common firewall configuration that includes an additional network segment between an internal and an external firewall (see also Figure 8.5). An external firewall is placed at the edge of a local or enterprise network, just inside the boundary router that connects to the Internet or some wide area network (WAN). One or more internal firewalls protect the bulk of the enterprise network. Between these two types of firewalls are one or more networked devices in a region referred to as a demilitarized zone (DMZ) network. Systems that are externally accessible but need some protections are usually located on DMZ networks. Typically, the systems in the DMZ require or foster external connectivity, such as a corporate website, an e-mail server, or a DNS (domain name system) server.

<!-- PDF_PAGE: 508 -->

# PDF p. 508

Figure 9.2 Example Firewall Configuration



### Visual source notes

The topology separates external and internal firewalls, service hosts in the DMZ, and the protected LAN.

[Original PDF p. 508 — asset-p0508-01 no Drive](https://drive.google.com/file/d/1KJ1srku5Y2lbnTRvzourpX_UNnjpfgGB/view?usp=drivesdk) `Imagens/computer-security/asset-p0508-01.png` · [Original PDF p. 508 — check-p0508 no Drive](https://drive.google.com/file/d/1dNUDMwvt9gXFteFfrYtZKno2ffXq2NAC/view?usp=drivesdk) `Imagens/computer-security/check-p0508.png`

<!-- PDF_PAGE: 509 -->

# PDF p. 509

The external firewall provides a measure of access control and protection for the DMZ systems consistent with their need for external connectivity. The external firewall also provides a basic level of protection for the remainder of the enterprise network. In this type of configuration, internal firewalls serve three purposes:

1. The internal firewall adds more stringent filtering capability compared to the external firewall in order to protect enterprise servers and workstations from external attack.
2. The internal firewall provides two-way protection with respect to the DMZ. First, the internal firewall protects the remainder of the network from attacks launched from DMZ systems. Such attacks might originate from worms, rootkits, bots, or other malware lodged in a DMZ system. Second, an internal firewall can protect the DMZ systems from attack from the internal protected network.
3. Multiple internal firewalls can be used to protect portions of the internal network from each other. Figure 8.5 (Example of NIDS Sensor Deployment) shows a configuration in which the internal servers are protected from internal workstations and vice versa. It also illustrates the common practice of placing the DMZ on a different network interface on the external firewall than that used to access the internal networks.

## Virtual Private Networks

<!-- PDF_PAGE: 510 -->

# PDF p. 510

In today’s distributed computing environment, the virtual private network
(VPN) offers an attractive solution to network managers. In essence, a VPN
consists of a set of computers that interconnect by means of a relatively
unsecure network and that make use of encryption and special protocols to
provide security. At each corporate site, workstations, servers, and databases are
linked by one or more LANs. The Internet or some other public network can be
used to interconnect sites, providing a cost savings over the use of a private
network and offloading the WAN management task to the public network
provider. That same public network provides an access path for telecommuters
and other mobile employees to log on to corporate systems from remote sites.
But the manager faces a fundamental requirement: security. Use of a public
network exposes corporate traffic to eavesdropping and provides an entry point
for unauthorized users. To counter this problem, a VPN is needed. In essence, a
VPN uses encryption and authentication in the lower protocol layers to provide
a secure connection through an otherwise insecure network, typically the
Internet. VPNs are generally cheaper than real private networks using private
lines but rely on having the same encryption and authentication system at both
ends. The encryption may be performed by firewall software or possibly by
routers. The most common protocol mechanism used for this purpose is at the
IP level and is known as IP security (IPSec).
Figure 9.3 is a typical scenario of IPSec usage.40 An organization maintains
LANs at dispersed locations. Nonsecure IP traffic is used on each LAN. For
traffic off site, through some sort of private or public WAN, IPSec protocols are
used. These protocols operate in networking devices, such as a router or
firewall, that connect each LAN to the outside world. The IPSec networking
device will typically encrypt and compress all traffic going into the WAN and
decrypt and uncompress traffic coming from the WAN; authentication may also
be provided. These operations are transparent to workstations and servers on the
LAN. Secure transmission is also possible with individual users who dial into
the WAN. Such user workstations must implement the IPSec protocols to
provide security. They must also implement high levels of host security, as they
are directly connected to the wider Internet. This makes them an attractive
target for attackers attempting to access the corporate network.




Figure 9.3

A VPN Security Scenario

                                 Page 510 of 1641

[Original PDF p. 510 — check-p0510 no Drive](https://drive.google.com/file/d/15xtU1QoJHQy3StQRTMJSRR0xajeJARE6/view?usp=drivesdk) `Imagens/computer-security/check-p0510.png`

<!-- PDF_PAGE: 511 -->

# PDF p. 511

A VPN Security Scenario A logical means of implementing an IPSec is in a firewall, as shown in Figure 9.3. If IPSec is implemented in a separate box behind (internal to) the firewall, then VPN traffic passing through the firewall in both directions is encrypted. In this case, the firewall is unable to perform its filtering function or other security functions, such as access control, logging, or scanning for viruses. IPSec could be implemented in the boundary router, outside the firewall. However, this device is likely to be less secure than the firewall and thus less desirable as an IPSec platform.



### Visual source notes

The topology uses IPsec policy at firewalls and clients to distinguish protected traffic across networks.

[Original PDF p. 511 — asset-p0511-01 no Drive](https://drive.google.com/file/d/1Mm16iX9YzDvITpV2Cf14xOwyFN1XeXs0/view?usp=drivesdk) `Imagens/computer-security/asset-p0511-01.png` · [Original PDF p. 511 — check-p0511 no Drive](https://drive.google.com/file/d/1ZfKxGCG0XVQz8OUIJP5PmmOtgmCH689t/view?usp=drivesdk) `Imagens/computer-security/check-p0511.png`

<!-- PDF_PAGE: 512 -->

# PDF p. 512

Distributed Firewalls
A distributed firewall configuration involves stand-alone firewall devices plus
hostbased firewalls working together under a central administrative control.
Figure 9.4 suggests a distributed firewall configuration. Administrators can
configure host-resident firewalls on hundreds of servers and workstations as
well as configure personal firewalls on local and remote user systems. Tools let
the network administrator set policies and monitor security across the entire
network. These firewalls protect against internal attacks and provide protection
tailored to specific machines and applications. Stand-alone firewalls provide
global protection, including internal firewalls and an external firewall, as
discussed previously.




Figure 9.4 Example Distributed Firewall Configuration


                                  Page 512 of 1641

[Original PDF p. 512 — check-p0512 no Drive](https://drive.google.com/file/d/1l5FehPQYNqUFngQ4vrQBN4YM5_RoeNhg/view?usp=drivesdk) `Imagens/computer-security/check-p0512.png`

<!-- PDF_PAGE: 513 -->

# PDF p. 513

### Visual source notes

The defense-in-depth diagram shows an external DMZ, internal DMZ, a protected network, and host-resident firewalls.

[Original PDF p. 513 — asset-p0513-01 no Drive](https://drive.google.com/file/d/1agcCtMLKiAb7vaXn-X0yJFKrKeSNhgni/view?usp=drivesdk) `Imagens/computer-security/asset-p0513-01.png` · [Original PDF p. 513 — check-p0513 no Drive](https://drive.google.com/file/d/1PpzPTEkkHWy6QoIp81NCrsw9Pf9E8q1F/view?usp=drivesdk) `Imagens/computer-security/check-p0513.png`

<!-- PDF_PAGE: 514 -->

# PDF p. 514

With distributed firewalls, it may make sense to establish both an internal and an external DMZ. Web servers that need less protection because they have less critical information on them could be placed in an external DMZ, outside the external firewall. What protection is needed is provided by host-based firewalls on these servers.

An important aspect of a distributed firewall configuration is security monitoring. Such monitoring typically includes log aggregation and analysis, firewall statistics, and fine-grained remote monitoring of individual hosts if needed.

<!-- PDF_PAGE: 515 -->

# PDF p. 515

## Summary of Firewall Locations and Topologies

We can now summarize the discussion from Sections 9.4 and 9.5 to define a spectrum of firewall locations and topologies. The following alternatives can be identified:

- Host-resident firewall: This category includes personal firewall software and firewall software on servers, both physical and virtual. Such firewalls can be used alone or as part of an in-depth firewall deployment.
- Screening router: A single router between internal and external networks with stateless or full packet filtering. This arrangement is typical for small office/home office (SOHO) applications.
- Single bastion inline: A single firewall physical or virtual device located between an internal and external router (e.g., Figure 9.1a). The firewall may implement stateful filters and/or application proxies. This is the typical firewall appliance configuration for small to medium-sized organizations.
- Single bastion T: Similar to single bastion inline but has a third network interface on bastion to a DMZ where externally visible servers are placed. This is a common appliance configuration for medium to large organizations.
- Double bastion inline: Figure 9.2 illustrates this configuration, where the DMZ is sandwiched between bastion firewalls. This configuration is common for large businesses and government organizations.
- Double bastion T: Figure 8.5 illustrates this configuration. The DMZ is on a separate network interface on the bastion firewall. This configuration is also common for large businesses and government organizations and may be required.
- Distributed firewall configuration: Illustrated in Figure 9.4. This configuration is used by some large businesses and government organizations.

<!-- PDF_PAGE: 516 -->

# PDF p. 516

## 9.6 Intrusion Prevention Systems

A further addition to the range of security products is the intrusion prevention system (IPS) , also known as intrusion detection and prevention system (IDPS). It is an extension of an IDS that includes the capability to attempt to block or prevent detected malicious activity. Like an IDS, an IPS can be host-based, network-based, or distributed/hybrid, as we discussed in Chapter 8. Similarly, it can use anomaly detection to identify behavior that is not that of legitimate users or signature/heuristic detection to identify known malicious behavior.

Once an IDS has detected malicious activity, it can respond by modifying or blocking network packets across a perimeter or into a host or by modifying or blocking system calls by programs running on a host. Thus, a network IPS can block traffic, as a firewall does, but makes use of the types of algorithms developed for IDSs to determine when to do so. It is a matter of terminology whether a network IPS is considered a separate, new type of product or simply another form of firewall.

<!-- PDF_PAGE: 517 -->

# PDF p. 517

## Host-Based IPS

A host-based IPS (HIPS) can make use of either signature/heuristic or anomaly detection techniques to identify attacks. In the former case, the focus is on the specific content of application network traffic, or of sequences of system calls, looking for patterns that have been identified as malicious. In the case of anomaly detection, the IPS is looking for behavior patterns that indicate malware. Examples of the types of malicious behavior addressed by a HIPS include the following:

- Modification of system resources: Rootkits, Trojan horses, and backdoors operate by changing system resources, such as libraries, directories, registry settings, and user accounts.
- Privilege-escalation exploits: These attacks attempt to give ordinary users root access.
- Buffer-overflow exploits: These attacks will be described in Chapter 10.
- Access to e-mail contact list: Many worms spread by mailing a copy of themselves to addresses in the local system's e-mail address book.
- Directory traversal: A directory traversal vulnerability in a Web server allows the hacker to access files outside the range of what a server application user would normally need to access.

Attacks such as these result in behaviors that can be analyzed by a HIPS. The HIPS capability can be tailored to the specific platform. A set of generalpurpose tools may be used for a desktop or server system. Some HIPS packages are designed to protect specific types of servers, such as Web servers and database servers. In this case, the HIPS looks for particular application attacks.

In addition to signature and anomaly-detection techniques, a HIPS can use a sandbox approach. Sandboxes are especially suited to mobile code, such as Java applets and scripting languages. The HIPS quarantines such code in an isolated system area and then runs the code and monitors its behavior. If the code violates predefined policies or matches predefined behavior signatures, it is halted and prevented from executing in the normal system environment.

[ROBB06a] lists the following as areas for which a HIPS typically offers desktop protection:

- System calls: The kernel controls access to system resources such as memory, I/O devices, and processor. To use these resources, user applications invoke system calls to the kernel. Any exploit code will execute at least one system call. The HIPS can be configured to examine each system call for malicious characteristics.

<!-- PDF_PAGE: 518 -->

# PDF p. 518

- File system access: The HIPS can ensure that file access system calls are not malicious and meet established policy.
- System registry settings: The registry maintains persistent configuration information about programs and is often maliciously modified to extend the life of an exploit. The HIPS can ensure that the system registry maintains its integrity.
- Host input/output: I/O communications, whether local or network-based, can propagate exploit code and malware. The HIPS can examine and enforce proper client interaction with the network and its interaction with other devices.

## The Role of Hips

Many industry observers now see the enterprise endpoint, including desktop and laptop systems, as the main target for hackers and criminals, more so than network devices [ROBB06b]. Thus, security vendors are focusing more on developing endpoint security products. Traditionally, endpoint security has been provided by a collection of distinct products, such as antivirus, antispyware, antispam, and personal firewalls. The HIPS approach is an effort to provide an integrated, single-product suite of functions. The advantages of the integrated HIPS approach are that the various tools work closely together, threat prevention is more comprehensive, and management is easier.It may be tempting to think that endpoint security products such as an HIPS, if sophisticated enough, eliminate or at least reduce the need for network-level devices. For example, the San Diego Supercomputer Center reports that over a four-year period, there were no intrusions on any of its managed machines in a configuration with no firewalls and just endpoint security protection [SING03]. Nevertheless, a more prudent approach is to use an HIPS as one element in a defense-in-depth strategy that involves network-level devices, such as either firewalls or network-based IPSs.

<!-- PDF_PAGE: 519 -->

# PDF p. 519

## Network-Based IPS

A network-based IPS (NIPS) is in essence an inline NIDS with the authority to modify or discard packets and tear down TCP connections. As with a NIDS, a NIPS makes use of techniques such as signature/heuristic detection and anomaly detection.

Among the techniques used in a NIPS but not commonly found in a firewall is flow data protection. This requires that the application payload in a sequence of packets be reassembled. The IPS device applies filters to the full content of the flow every time a new packet for the flow arrives. When a flow is determined to be malicious, the latest and all subsequent packets belonging to the suspect flow are dropped.

In terms of the general methods used by a NIPS device to identify malicious packets, the following are typical:

- Pattern matching: Scans incoming packets for specific byte sequences (the signature) stored in a database of known attacks.
- Stateful matching: Scans for attack signatures in the context of a traffic stream rather than individual packets.
- Protocol anomaly: Looks for deviation from standards set forth in RFCs.
- Traffic anomaly: Watches for unusual traffic activities, such as a flood of UDP packets or a new service appearing on the network.
- Statistical anomaly: Develops baselines of normal traffic activity and throughput and alerts on deviations from those baselines.

<!-- PDF_PAGE: 520 -->

# PDF p. 520

## Distributed or Hybrid IPS

The final category of IPS is a distributed or hybrid approach. This gathers data from a large number of host and network-based sensors and relays this intelligence to a central analysis system able to correlate and analyze the data and then return updated signatures and behavior patterns to enable all of the coordinated systems to respond and defend against malicious behavior. A number of such systems have been proposed.

## Digital Immune System

The digital immune system is a comprehensive defense against malicious behavior caused by malware, developed by IBM [KEPH97a, KEPH97b, WHIT99] and subsequently refined by Symantec [SYMA01] and incorporated into its Central Quarantine product [SYMA05]. The motivation for this development includes the rising threat of Internet-based malware, the increasing speed of its propagation provided by the Internet, and the need to acquire a global view of the situation.

In response to the threat posed by these Internet-based capabilities, IBM developed the original prototype digital immune system. This system expands on the use of sandbox analysis discussed in Section 6.10 and provides a generalpurpose emulation and malware detection system. The objective of this system is to provide rapid response time so malware can be stamped out almost as soon as it is introduced. When new malware enters an organization, the immune system automatically captures it, analyzes it, adds detection and shielding for it, removes it, and passes information about it to client systems so the malware can be detected before it is allowed to run elsewhere.

The success of the digital immune system depends on the ability of the malware analysis system to detect new and innovative malware strains. By constantly analyzing and monitoring malware found in the wild, it should be possible to continually update the digital immune software to keep up with the threat.

Figure 9.5 shows an example of a hybrid architecture designed originally to detect worms [SIDI05]. The system works as follows (the numbers in the figure refer to numbers in the following list):

1. Sensors deployed at various network and host locations detect potential malware scanning, infection, or execution. The sensor logic can also be incorporated in IDS sensors.
2. The sensors send alerts and copies of detected malware to a central server, which correlates and analyzes this information. The correlation server determines the likelihood that malware is being observed and its key characteristics.

<!-- PDF_PAGE: 521 -->

# PDF p. 521

3. The server forwards its information to a protected environment, where the potential malware may be sandboxed for analysis and testing.
4. The protected system tests the suspicious software against an appropriately instrumented version of the targeted application to identify the vulnerability.
5. The protected system generates one or more software patches and tests these.
6. If the patch is not susceptible to the infection and does not compromise the application's functionality, the system sends the patch to the application host to update the targeted application.

Figure 9.5

## Placement of Malware Monitors



### Visual source notes

The defensive pipeline correlates sensors and uses isolated analysis to test hypotheses and validate a possible fix.

[Original PDF p. 521 — asset-p0521-01 no Drive](https://drive.google.com/file/d/17GIkEuy7jZbm40YqrW780vfS4FooYoV5/view?usp=drivesdk) `Imagens/computer-security/asset-p0521-01.png` · [Original PDF p. 521 — check-p0521 no Drive](https://drive.google.com/file/d/1TUNzhyagED8gJ3fsz7VjEVRyJWDJKlwi/view?usp=drivesdk) `Imagens/computer-security/check-p0521.png`

<!-- PDF_PAGE: 522 -->

# PDF p. 522

## Snort Inline

We introduced Snort in Section 8.9 as a lightweight intrusion detection system. A modified version of Snort, known as Snort Inline [KURU12], enhances Snort to function as an intrusion prevention system. Snort Inline adds three new rule types that provide intrusion prevention features:

- Drop: Snort rejects a packet based on the options defined in the rule and logs the result.
- Reject: Snort rejects a packet and logs the result. In addition, an error message is returned. In the case of TCP, this is a TCP reset message, which resets the TCP connection. In the case of UDP, an ICMP port unreachable message is sent to the originator of the UDP packet.
- Sdrop: Snort rejects a packet but does not log the packet.

Snort Inline also includes a replace option, which allows the Snort user to modify packets rather than drop them. This feature is useful for a honeypot implementation [SPIT03]. Instead of blocking detected attacks, the honeypot modifies and disables them by modifying packet content. Attackers launch their exploits, which travel the Internet and hit their intended targets, but Snort Inline disables the attacks, which ultimately fail. The attackers see the failure but cannot figure out why it occurred. The honeypot can continue to monitor the attackers while reducing the risk of harming remote systems.

<!-- PDF_PAGE: 523 -->

# PDF p. 523

## 9.7 Example: Unified Threat Management Products

In the past few chapters, we have reviewed a number of approaches to countering malicious software and network-based attacks, including antivirus and antiworm products, IPS and IDS, and firewalls. The implementation of all of these systems can provide an organization with a defense in depth using multiple layers of filters and defense mechanisms to thwart attacks. The downside of such a piecemeal implementation is the need to configure, deploy, and manage a range of devices and software packages. In addition, deploying a number of devices in sequence can reduce performance.

One approach to reducing the administrative and performance burden is to replace all inline network products (firewall, IPS, IDS, VPN, antispam, antisypware, and so on) with a single device that integrates a variety of approaches to dealing with network-based attacks. The market analyst firm IDC refers to such a device as a unified threat management (UTM) system and defines UTM as follows: 'Products that include multiple security features integrated into one box. To be included in this category, [an appliance] must be able to perform network firewalling, network intrusion detection and prevention and gateway anti-virus. All of the capabilities in the appliance need not be used concurrently, but the functions must exist inherently in the appliance.'

A significant issue with a UTM device is performance, both throughput and latency. [MESS06] reports that typical throughput losses for current commercial devices is 50%. Thus, customers are advised to get very high-performance, high-throughput devices to minimize the apparent performance degradation.

Figure 9.6 is a typical UTM appliance architecture. The following functions are noteworthy:

1. Inbound traffic is decrypted if necessary before its initial inspection. If the device functions as a VPN boundary node, then IPSec decryption would take place here.
2. An initial firewall module filters traffic, discarding packets that violate rules and/or passing packets that conform to rules set in the firewall policy.
3. Beyond this point, a number of modules process individual packets and flows of packets at various protocol levels. In this particular configuration, a data analysis engine is responsible for keeping track of packet flows and coordinating the work of antivirus, IDS, and IPS engines.
4. The data analysis engine also reassembles multipacket payloads for content analysis by the antivirus engine and the Web filtering and antispam modules.

<!-- PDF_PAGE: 524 -->

# PDF p. 524

5. Some incoming traffic may need to be reencrypted to maintain security of the flow within the enterprise network.

6. All detected threats are reported to the logging and reporting module, which is used to issue alerts for specified conditions and for forensic analysis.

7. The bandwidth-shaping module can use various priority and quality-of- service (QoS) algorithms to optimize performance.

Figure 9.6 Unified Threat Management Appliance

<!-- PDF_PAGE: 525 -->

# PDF p. 525

Page 525 of 1641

### Visual source notes

Unified threat management layers routing, VPN, firewall, antimalware, IDS, IPS, filtering, and traffic shaping.

[Original PDF p. 525 — asset-p0525-01 no Drive](https://drive.google.com/file/d/1aMJ-sE8o7IokEpcbd72CM9fEZ-XcFdal/view?usp=drivesdk) `Imagens/computer-security/asset-p0525-01.png` · [Original PDF p. 525 — check-p0525 no Drive](https://drive.google.com/file/d/1RRUdxMRLhbVy1nq1K-V9tNiFpQzlrLAG/view?usp=drivesdk) `Imagens/computer-security/check-p0525.png`

<!-- PDF_PAGE: 526 -->

# PDF p. 526

As an example of the scope of a UTM appliance, Tables 9.3 and 9.4 list some of the attacks
that the UTM device marketed by Secure Computing is designed to counter.




                                     Page 526 of 1641

[Original PDF p. 526 — check-p0526 no Drive](https://drive.google.com/file/d/16WYWTvPnUi5g6XI5EPYuThrG9IVK1nj5/view?usp=drivesdk) `Imagens/computer-security/check-p0526.png`

<!-- PDF_PAGE: 527 -->

# PDF p. 527

Table 9.3 Sidewinder G2 Security Appliance Attack Protections Summary-TransportLevel Examples

| Attacks and Internet Threats                                                                                                                        | Attacks and Internet Threats                                                                                                                        | Protections                                                                                                                                                                                                                                                              | Protections                                                                                                                                                                                                                                     |
|-----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TCP                                                                                                                                                 | TCP                                                                                                                                                 | TCP                                                                                                                                                                                                                                                                      | TCP                                                                                                                                                                                                                                             |
| • Invalid port numbers • Invalid sequence numbers • SYN floods • XMAS tree attacks • Invalid CRC values • Zero length • Random data as TCP • Header | • TCP hijack attempts • TCP spoofing attacks • Small PMTU attacks • SYN attack • Script Kiddie attacks • Packet crafting: different TCP options set | • Enforce correct TCP flags • Enforce TCP header length • Ensures a proper three-way handshake • Closes TCP session correctly • 2 sessions: one on the inside and one of the outside • Enforce correct TCP flag usage • Manages TCP session timeouts • Blocks SYN attack | • Reassembly of packets ensuring correctness • Properly handles TCP timeouts and retransmits timers • All TCP proxies are protected • Traffic Control through access lists • Drop TCP packets on ports not open • Proxies block packet crafting |

[Original PDF p. 527 — check-p0527 no Drive](https://drive.google.com/file/d/1cAkBvzwHvzDrVT6NoAYifuiBTEFNLgxB/view?usp=drivesdk) `Imagens/computer-security/check-p0527.png`

<!-- PDF_PAGE: 528 -->

# PDF p. 528

| UDP                                                     | UDP                                         | UDP                                                              |
|---------------------------------------------------------|---------------------------------------------|------------------------------------------------------------------|
| • Invalid UDP packets • Random UDP data to bypass rules | • Connection prediction • UDP port scanning | • Verify correct UDP packet • Drop UDP packets on ports not open |

Table 9.4 Sidewinder G2 Security Appliance Attack Protections SummaryApplication-Level Examples

| Attacks and Internet Threats                                                                                                                                                                                                                                                  | Protections                                                                                                                                                        |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DNS                                                                                                                                                                                                                                                                           | DNS                                                                                                                                                                |
| Incorrect NXDOMAIN responses from AAAA queries could cause denial-of-service conditions.                                                                                                                                                                                      | • Does not allow negative caching • Prevents DNS cache poisoning                                                                                                   |
| ISC BIND 9 before 9.2.1 allows remote attackers to cause a denial of service (shutdown) via a malformed DNS packet that triggers an error condition that is not properly handled when the rdataset parameter to the dns_message_findtype() function in message.c is not NULL. | • Sidewinder G2 prevents malicious use of improperly formed DNS messages to affect firewall operations. • Prevents DNS query attacks • Prevents DNS answer attacks |
| DNS information prevention and other DNS abuses.                                                                                                                                                                                                                              | • Prevent zone transfers and queries • True split DNS protect by Type Enforcement technology to allow public and private DNS zones.                                |

[Original PDF p. 528 — check-p0528 no Drive](https://drive.google.com/file/d/1L_A2Nf9id8vwiak3dRkdarlF4mR90L84/view?usp=drivesdk) `Imagens/computer-security/check-p0528.png`

<!-- PDF_PAGE: 529 -->

# PDF p. 529

•    Ability to turn off recursion




                                                FTP

        •    FTP bounce attack                               •    Sidewinder G2 has the ability to
        •    PASS attack                                     filter FTP commands to prevent these
        •    FTP Port injection attacks                      attacks.
        •    TCP segmentation attack                         •    True network separation prevents
                                                             segmentation attacks.


                                                SQL

SQL Net man in the middle attacks                            •    Smart proxy protected by Type
                                                             Enforcement technology
                                                             •    Hide Internal DB through
                                                             nontransparent connections.




                                          Page 529 of 1641

[Original PDF p. 529 — check-p0529 no Drive](https://drive.google.com/file/d/1QJc6qo3HssUbtXWFHeDvwxfKoQCi-bbY/view?usp=drivesdk) `Imagens/computer-security/check-p0529.png`

<!-- PDF_PAGE: 530 -->

# PDF p. 530

| Real-Time Streaming Protocol (RTSP)                                                    | Real-Time Streaming Protocol (RTSP)                                                                                                                                                                                              |
|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| • Buffer overflow • Denial of service                                                  | • Smart proxy protected by Type Enforcement technology • Protocol validation • Denies multicast traffic • Checks setup and teardown methods • Verifies PNG and RTSP protocol and discards all others • Auxiliary port monitoring |
| SNMP                                                                                   | SNMP                                                                                                                                                                                                                             |
| • SNMP flood attacks • Default community attack • Brute force attack • SNMP put attack | • Filter SNMP version traffic 1, 2c • Filter Read, Write, and Notify messages • Filter OIDS • Filter PDU (Protocol Data Unit)                                                                                                    |

<!-- PDF_PAGE: 531 -->

# PDF p. 531

| SSH                                                                                                                                                                                                                             | SSH                                                                                                                                                                                                                 |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| • Challenge Response buffer overflows • SSHD allows users to override 'Allowed Authentications' • OpenSSH buffer_append_space buffer overflow • OpenSSH/PAM challenge Response buffer overflow • OpenSSH channel code offer-by- | Sidewinder G2 v6.x's embedded Type Enforcement technology strictly limits the capabilities of Secure Computing's m odified versions of the OpenSSH daemon code.                                                     |
| SMTP                                                                                                                                                                                                                            | SMTP                                                                                                                                                                                                                |
| • Sendmail buffer overflows • Sendmail denial of service attacks • Remote buffer overflow in sendmail • Sendmail address parsing buffer overflow • SMTP protocol anomalies                                                      | • Split Sendmail architecture protected by Type Enforcement technology • Sendmail customized for controls • Prevents buffer overflows through Type Enforcement technology • Sendmail checks SMTP protocol anomalies |
| • SMTP worm attacks • SMTP mail flooding • Relay attacks • Viruses, Trojans, worms • E-mail addressing spoofing • MIME attacks • Phishing e-mails                                                                               | • Protocol validation • Antispam filter • Mail filters - size, keyword • Signature antivirus • Antirelay • MIME/Antivirus filter • Firewall antivirus • Antiphishing through virus scanning                         |

<!-- PDF_PAGE: 532 -->

# PDF p. 532

Spyware Applications

•    Adware used for collecting                      •    SmartFilter® URL filtering
information for marketing purposes                   capability built in with Sidewinder G2
•    Stalking horses                                 can be configured to filter Spyware
•    Trojan horses                                   URLs, preventing downloads.
•    Malware
•    Backdoor Santas




                                  Page 532 of 1641

[Original PDF p. 532 — check-p0532 no Drive](https://drive.google.com/file/d/1f8xbeGNltQW5Y_UdBrApHsj36apM-UEM/view?usp=drivesdk) `Imagens/computer-security/check-p0532.png`

<!-- PDF_PAGE: 533 -->

# PDF p. 533

## 9.8 Key Terms, Review Questions, and Problems

## Key Terms

application-level gateway bastion host circuit-level gateway demilitarized zone (DMZ) distributed firewall firewall host-based firewall host-based IPS (HIPS) intrusion prevention system (IPS) IP address spoofing IP security (IPSec) network-based IPS (NIPS) packet filtering firewall personal firewall proxy stateful packet inspection firewall tiny fragment attack unified threat management (UTM) virtual private network (VPN)

<!-- PDF_PAGE: 534 -->

# PDF p. 534

## Review Questions

- 9.1 List three design goals for a firewall.
- 9.2 List four characteristics used by firewalls to control access and enforce a security policy.
- 9.3 What information is used by a typical packet filtering firewall?
- 9.4 What are some weaknesses of a packet filtering firewall?
- 9.5 What is the difference between a packet filtering firewall and a stateful inspection firewall?
- 9.6 What is an application-level gateway?
- 9.7 What is a circuit-level gateway?
- 9.8 What are the differences among the firewalls of Figure 9.1?
- 9.9 What are the common characteristics of a bastion host?
- 9.10 Why is it useful to have host-based firewalls?
- 9.11 What is a DMZ network and what types of systems would you expect to find on such networks?
- 9.12 What is the difference between an internal and an external firewall?
- 9.13 How does an IPS differ from a firewall?
- 9.14 What are the different places an IPS can be based?
- 9.15 How can an IPS attempt to block malicious activity?
- 9.16 How does a UTM system differ from a firewall?

<!-- PDF_PAGE: 535 -->

# PDF p. 535

## Problems

- 9.1 As was mentioned in Section 9.3, one approach to defeating the tiny fragment attack is to enforce a minimum length of the transport header that must be contained in the first fragment of an IP packet. If the first fragment is rejected, all subsequent fragments can be rejected. However, the nature of IP is such that fragments may arrive out of order. Thus, an intermediate fragment may pass through the filter before the initial fragment is rejected. How can this situation be handled?

9.2 In an IPv4 packet, the size of the payload in the first fragment, in octets, is equal to . If this value is less than the required minimum (8 octets for TCP), then this fragment and the entire packet are rejected. Suggest an alternative method of achieving the same result using only the Fragment Offset field.

9.3 RFC 791, the IPv4 protocol specification, describes a reassembly algorithm that results in new fragments overwriting any overlapped portions of previously received fragments. Given such a reassembly implementation, an attacker could construct a series of packets in which the lowest (zero-offset) fragment would contain innocuous data (and thereby be passed by administrative packet filters) and in which some subsequent packet having a nonzero offset would overlap TCP header information (destination port, for instance) and cause it to be modified. The second packet would be passed through most filter implementations because it does not have a zero fragment offset. Suggest a method that could be used by a packet filter to counter this attack.

9.4 Table 9.5 shows a sample of a packet filter firewall ruleset for an imaginary network of IP addresses that range from 192.168.1.0 to 192.168.1.254. Describe the effect of each rule.

Table 9.5

## Sample Packet Filter Firewall Ruleset

|    | Source Address   | Source Port   | Dest Address   | Dest Port   | Action   |
|----|------------------|---------------|----------------|-------------|----------|
|  1 | Any              | Any           | 192.168.1.0    | >1023 >1023 | Allow    |

[Original PDF p. 535 — check-p0535 no Drive](https://drive.google.com/file/d/1BVxN10goStl2Cd8uhtdFLFCXXAIbhrKW/view?usp=drivesdk) `Imagens/computer-security/check-p0535.png`

<!-- PDF_PAGE: 536 -->

# PDF p. 536

|   2 | 192.168.1.1   | Any   | Any         | Any   | Deny   |
|-----|---------------|-------|-------------|-------|--------|
|   3 | Any           | Any   | 192.168.1.1 | Any   | Deny   |
|   4 | 192.168.1.0   | Any   | Any         | Any   | Allow  |
|   5 | Any           | Any   | 192.168.1.2 | SMTP  | Allow  |
|   6 | Any           | Any   | 192.168.1.3 | HTTP  | Allow  |
|   7 | Any           | Any   | Any         | Any   | Deny   |

- 9.5 SMTP (Simple Mail Transfer Protocol) is the standard protocol for transferring mail between hosts over TCP. A TCP connection is set up between a user agent and a server program. The server listens on TCP port 25 for incoming connection requests. The user end of the connection is on a TCP port number above 1023. Suppose you wish to build a packet filter rule set allowing inbound and outbound SMTP traffic. You generate the following rule set:
- a. Describe the effect of each rule.
- b. Your host in this example has IP address 172.16.1.1. Someone tries to send email from a remote host with IP address 192.168.3.4. If successful, this generates an SMTP dialogue between the remote user and the SMTP server on

| Rule   | Direction   | Src Addr   | Dest Addr   | Protocol   | Dest Port   | Action   |
|--------|-------------|------------|-------------|------------|-------------|----------|
| A      | In          | External   | Internal    | TCP        | 25          | Permit   |
| B      | Out         | Internal   | External    | TCP        | >1023 >1023 | Permit   |
| C      | Out         | Internal   | External    | TCP        | 25          | Permit   |
| D      | In          | External   | Internal    | TCP        | >1023 >1023 | Permit   |
| E      | Either      | Any        | Any         | Any        | Any         | Deny     |

<!-- PDF_PAGE: 537 -->

# PDF p. 537

your host consisting of SMTP commands and mail. Additionally, assume a user on your host tries to send e-mail to the SMTP server on the remote system. Four typical packets for this scenario are as shown:

|   Packet | Direction   | Src Addr    | Dest Addr   | Protocol   |   Dest Port | Action   |
|----------|-------------|-------------|-------------|------------|-------------|----------|
|        1 | In          | 192.168.3.4 | 172.16.1.1  | TCP        |          25 | ?        |
|        2 | Out         | 172.16.1.1  | 192.168.3.4 | TCP        |        1234 | ?        |
|        3 | Out         | 172.16.1.1  | 192.168.3.4 | TCP        |          25 | ?        |
|        4 | In          | 192.168.3.4 | 172.16.1.1  | TCP        |        1357 | ?        |

Indicate which packets are permitted or denied and which rule is used in each case.

- c. Someone from the outside world (10.1.2.3) attempts to open a connection from port 5150 on a remote host to the Web proxy server on port 8080 on one of your local hosts (172.16.3.4) in order to carry out an attack. Typical packets are as follows:

|   Packet | Direction   | Src Addr   | Dest Addr   | Protocol   |   Dest Port | Action   |
|----------|-------------|------------|-------------|------------|-------------|----------|
|        5 | In          | 10.1.2.3   | 172.16.3.4  | TCP        |        8080 | ?        |
|        6 | Out         | 172.16.3.4 | 10.1.2.3    | TCP        |        5150 | ?        |

Will the attack succeed? Give details.

9.6 To provide more protection, the rule set from the preceding problem is modified as follows:

| Rule   | Direction   | Src Addr   | Dest Addr   | Protocol   | Src Port    |   Dest Port | Action   |
|--------|-------------|------------|-------------|------------|-------------|-------------|----------|
| A      | In          | External   | Internal    | TCP        | >1023 >1023 |          25 | Permit   |

<!-- PDF_PAGE: 538 -->

# PDF p. 538

| B   | Out    | Internal   | External   | TCP   | 25          | >1023 >1023   | Permit   |
|-----|--------|------------|------------|-------|-------------|---------------|----------|
| C   | Out    | Internal   | External   | TCP   | >1023 >1023 | 25            | Permit   |
| D   | In     | External   | Internal   | TCP   | 25          | >1023 >1023   | Permit   |
| E   | Either | Any        | Any        | Any   | Any         | Any           | Deny     |

- a. Describe the change.
- b. Apply this new rule set to the same six packets of the preceding problem. Indicate which packets are permitted or denied and which rule is used in each case.
3. 9.7 A hacker uses port 25 as the client port on their end to attempt to open a connection to your Web proxy server.
- a. The following packets might be generated:

|   Packet | Direction   | Src Addr   | Dest Addr   | Protocol   |   Src Port |   Dest Port | Action   |
|----------|-------------|------------|-------------|------------|------------|-------------|----------|
|        7 | In          | 10.1.2.3   | 172.16.3.4  | TCP        |         25 |        8080 | ?        |
|        8 | Out         | 172.16.3.4 | 10.1.2.3    | TCP        |       8080 |          25 | ?        |

Explain why this attack will succeed, using the rule set of the preceding problem.

- b. When a TCP connection is initiated, the ACK bit in the TCP header is not set. Subsequently, all TCP headers sent over the TCP connection have the ACK bit set. Use this information to modify the rule set of the preceding problem to prevent the attack just described.
2. 9.8 Section 9.6 lists five general methods used by a NIPS device to detect an attack. List some of the pros and cons of each method.
3. 9.9 A common management requirement is that 'all external Web traffic must flow via the organization's Web proxy.' However, that requirement is easier stated than implemented. Discuss the various problems and issues, possible solutions, and limitations with supporting this requirement. In particular,

<!-- PDF_PAGE: 539 -->

# PDF p. 539

consider issues such as identifying exactly what constitutes 'Web traffic' and how it may be monitored, given the large range of ports and various protocols used by Web browsers and servers.

- 9.10 Consider the threat of 'theft/breach of proprietary or confidential information held in key data files on the system.' One method by which such a breach might occur is the accidental/deliberate e-mailing of information to a user outside of the organization. A possible countermeasure to this is to require all external e-mail to be given a sensitivity tag (classification, if you like) in its subject and for external e-mail to have the lowest sensitivity tag. Discuss how this measure could be implemented in a firewall and what components and architecture would be needed to do this.
- 9.11 You are given the following 'informal firewall policy' details to be implemented using a firewall such as that in Figure 9.2:
1. E-mail may be sent using SMTP in both directions through the firewall, but it must be relayed via the DMZ mail gateway that provides header sanitization and content filtering. External e-mail must be destined for the DMZ mail server.
2. Users inside may retrieve their e-mail from the DMZ mail gateway, using either POP3 or POP3S, and authenticate themselves.
3. Users outside may retrieve their e-mail from the DMZ mail gateway, but only if they use the secure POP3 protocol and authenticate themselves.
4. Web requests (both insecure and secure) are allowed from any internal user out through the firewall but must be relayed via the DMZ Web proxy, which provides content filtering (noting this is not possible for secure requests), and users must authenticate with the proxy for logging.
5. Web requests (both insecure and secure) are allowed from anywhere on the Internet to the DMZ Web server.
6. DNS lookup requests by internal users are allowed via the DMZ DNS server, which queries to the Internet.
7. External DNS requests are provided by the DMZ DNS server.
8. Management and update of information on the DMZ servers is allowed using secure shell connections from relevant authorized internal users (may have different sets of users on each system as appropriate).
9. SNMP management requests are permitted from the internal management hosts to the firewalls, with the firewalls also allowed to send management traps (i.e., notification of some event occurring) to the management hosts.

<!-- PDF_PAGE: 540 -->

# PDF p. 540

Design suitable packet filter rule sets (similar to those shown in Table 9.1) to be implemented on the 'External Firewall' and the 'Internal Firewall' to satisfy the aforementioned policy requirements.

- 9.12 We have an internal Web server, used only for testing purposes, at IP address 5.6.7.8 on our internal corporate network. The packet filter is situated at a chokepoint between our internal network and the rest of the Internet. Can such a packet filter block all attempts by outside hosts to initiate a direct TCP connection to this internal Web server? If yes, design suitable packet filter rule sets (similar to those shown in Table 9.1) that provide this functionality; if no, explain why a (stateless) packet filter cannot do it.
- 9.13 Explain the strengths and weaknesses of each of the following firewall deployment scenarios in defending servers, desktop machines, and laptops against network threats.
- a. A firewall at the network perimeter
- b. Firewalls on every end host machine
- c. A network perimeter firewall and firewalls on every end host machine 9.14 Consider the example Snort rule given in Chapter 8 to detect a SYN-FIN attack. Assuming this rule is used on a Snort Inline IPS, how would you modify the rule to block such packets entering the home network?

<!-- PDF_PAGE: 541 -->

# PDF p. 541

## Part 2 Software and System Security
