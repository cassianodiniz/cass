# Denial-of-Service Attacks

<!-- PDF_PAGE: 372 -->

# PDF p. 372

## Chapter 7 Denial-of-Service Attacks

## 7.1 Denial-of-Service Attacks

- The Nature of Denial-of-Service Attacks
- Classic Denial-of-Service Attacks
- Source Address Spoofing
- ·
- SYN Spoofing 7.2 Flooding Attacks
- 1 ICMP Flood
- 2 UDP Flood
- 3 TCP SYN Flood
- 7.3 Distributed Denial-of-Service Attacks 7.4 Application-Based Bandwidth Attacks
- 1 SIP Flood
- 2 HTTP-Based Attacks
- 7.5 Reflector and Amplifier Attacks
- 1 Reflection Attacks
- 2 Amplification Attacks
- 3 DNS Amplification Attacks
- 7.6 Defenses against Denial-of-Service Attacks
- 7.7 Responding to a Denial-of-Service Attack
- 7.8 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Explain the basic concept of a denial-of-service attack.
- Understand the nature of flooding attacks.
- Describe distributed denial-of-service attacks.
- Explain the concept of an application-based bandwidth attack and give some examples.
- Present an overview of reflector and amplifier attacks.
- Summarize some of the common defenses against denial-of-service attacks.
- ·
- Summarize common responses to denial-of-service attacks. Chapter 1 listed a number of fundamental security services, including availability . This service relates to a system being accessible and usable on demand by authorized users. A denial-of-service (DoS) attack is an attempt to compromise availability by hindering or blocking completely the provision of some service. The attack attempts to exhaust some critical resource associated with the service. An example is flooding a Web server with so many spurious requests that it is unable to respond to valid requests from users in a timely

<!-- PDF_PAGE: 373 -->

# PDF p. 373

manner. This chapter explores denial-of-service attacks, their definition, the various forms they take, and defenses against them.

<!-- PDF_PAGE: 374 -->

# PDF p. 374

7.1 Denial-of-Service Attacks
The temporary takedown in December 2010 of a handful of websites that cut
ties with controversial website WikiLeaks, including Visa and MasterCard,
made worldwide news. Similar attacks, motivated by a variety of reasons, occur
thousands of times each day, thanks in part to the ease with which website
disruptions can be accomplished.
Hackers have been carrying out distributed denial-of-service (DDoS) attacks for
many years, and their potency has steadily increased over time. Due to Internet
bandwidth growth, the largest such attacks have increased from a modest 400
Mbps in 2002, to 100 Gbps in 2010 [ARBO10], 600 Gbps in the BBC attack in
2015, 2.54 Tbps on Google in 2017, and 3.47 Tbps on a Microsoft Azure
customer in 2021. Massive flooding attacks in the 50 Gbps range are powerful
enough to exceed the bandwidth capacity of almost any intended target,
including perhaps the core Internet Exchanges or critical DNS name servers, but
even smaller attacks can be surprisingly effective. [SYMA16] notes that DDoS
attacks are growing in number and intensity but that most last for 30 minutes or
less, driven by the use of botnets-for-hire. The reasons for attacks include
financial extortion, hacktivism, and state-sponsored attacks on opponents. There
are also reports of criminals using DDoS attacks on bank systems as a diversion
from the real attack on their payment switches or ATM networks. These attacks
remain popular because they are simple to set up, difficult to stop, and very
effective.
A DDoS attack in October 2016 represents an ominous new trend in the threat.
This attack on Dyn, a major Domain Name System (DNS) service provider,
lasted for many hours and involved multiple waves of attacks from over
100,000 malicious endpoints in the Mirai botnet. The noteworthy feature of this
attack is that the attack source recruited IoT (Internet of Things) devices such as
webcams, home routers, and baby monitors. One estimate of the volume of
attack traffic is that it reached a peak as high as 1.2 Tbps [LOSH16].




The Nature of Denial-of-Service Attacks

                                 Page 374 of 1641

[Original PDF p. 374 — check-p0374 no Drive](https://drive.google.com/file/d/1wiUWMVkvoZGl-JihE28whNaIid-Z-hxm/view?usp=drivesdk) `Imagens/computer-security/check-p0374.png`

<!-- PDF_PAGE: 375 -->

# PDF p. 375

The Nature of Denial-of-Service Attacks Denial of service is a form of attack on the availability of some service. In the context of computer and communications security, the focus is generally on network services that are attacked over their network connection. We distinguish this form of attack on availability from other attacks, such as the classic acts of God, that cause damage or destruction of IT infrastructure and consequent loss of service.

NIST SP 800-61 ( Computer Security Incident Handling Guide , August 2012) defines denial-of-service (DoS) attack as follows:

A denial of service (DoS) is an action that prevents or impairs the authorized use of networks, systems, or applications by exhausting resources such as central processing units (CPU), memory, bandwidth, and disk space.

From this definition, you can see there are several categories of resources that could be attacked:

- Network bandwidth
- System resources
- Application resources

Network bandwidth relates to the capacity of the network links connecting a server to the wider Internet. For most organizations, this is their connection to their Internet service provider (ISP), as shown in the example network in Figure 7.1. Usually this connection will have a lower capacity than the links within and between ISP routers. This means that it is possible for more traffic to arrive at the ISP's routers over these higher-capacity links than to be carried over the link to the organization. In this circumstance, the router must discard some packets, delivering only as many as can be handled by the link. In normal network operation, such high loads might occur to a popular server experiencing traffic from a large number of legitimate users. A random portion of these users will experience a degraded or nonexistent service as a consequence. This is expected behavior for an overloaded TCP/IP network link. In a DoS attack, the vast majority of traffic directed at the target server is malicious, generated either directly or indirectly by the attacker. This traffic overwhelms any legitimate traffic, effectively denying legitimate users access to the server. Some highvolume attacks have even been directed at the ISP network supporting the target organization, aiming to disrupt its connections to other networks. A number of DDoS attacks are listed in [AROR11] with comments on their growth in volume and impact.

<!-- PDF_PAGE: 376 -->

# PDF p. 376

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 377 -->

# PDF p. 377

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 378 -->

# PDF p. 378

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 379 -->

# PDF p. 379

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 380 -->

# PDF p. 380

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 381 -->

# PDF p. 381

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 382 -->

# PDF p. 382

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 383 -->

# PDF p. 383

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 384 -->

# PDF p. 384

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 385 -->

# PDF p. 385

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 386 -->

# PDF p. 386

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 387 -->

# PDF p. 387

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 388 -->

# PDF p. 388

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 389 -->

# PDF p. 389

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 390 -->

# PDF p. 390

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 391 -->

# PDF p. 391

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 392 -->

# PDF p. 392

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 393 -->

# PDF p. 393

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 394 -->

# PDF p. 394

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 395 -->

# PDF p. 395

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 396 -->

# PDF p. 396

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 397 -->

# PDF p. 397

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 398 -->

# PDF p. 398

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 399 -->

# PDF p. 399

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 400 -->

# PDF p. 400

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 401 -->

# PDF p. 401

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 402 -->

# PDF p. 402

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 403 -->

# PDF p. 403

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 404 -->

# PDF p. 404

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 405 -->

# PDF p. 405

## Denial-of-service traffic patterns

Identify which resources are exhausted and monitor normal load baselines. Use ingress validation, rate limits, capacity controls, and upstream coordination according to the pattern observed. The original defense and response sections begin on physical pages 406 and 411.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 406 -->

# PDF p. 406

## 7.6 Defenses Against Denial-of-Service Attacks

There are a number of steps that can be taken both to limit the consequences of being the target of a DoS attack and to limit the chance of your systems being compromised and then used to launch DoS attacks. It is important to recognize that these attacks cannot be prevented entirely. In particular, if an attacker can direct a large enough volume of legitimate traffic to your system, then there is a high chance this will overwhelm your system's network connection and thus limit legitimate traffic requests from other users. Indeed, this sometimes occurs by accident as a result of high publicity about a specific site. Classically, a posting to the well-known Slashdot news aggregation site often results in overload of the referenced server system. Similarly, when popular sporting events such as the Olympics or Soccer World Cup occur, sites reporting on them experience very high traffic levels. This has led to the terms slashdotted , flash crowd , or flash event being used to describe such occurrences. There is very little that can be done to prevent this type of either accidental or deliberate overload without compromising network performance also. The provision of significant excess network bandwidth and replicated distributed servers is the usual response, particularly when the overload is anticipated. This is regularly done for popular sporting sites. However, this response does have a significant implementation cost.

In general, there are four lines of defense against DDoS attacks [PENG07, CHAN02]:

- Attack prevention and preemption (before the attack): These mechanisms enable the victim to endure attack attempts without denying service to legitimate clients. Techniques include enforcing policies for resource consumption and providing backup resources available on demand. In addition, prevention mechanisms modify systems and protocols on the Internet to reduce the possibility of DDoS attacks.
- Attack detection and filtering (during the attack): These mechanisms attempt to detect the attack as it begins and respond immediately. This minimizes the impact of the attack on the target. Detection involves looking for suspicious patterns of behavior. Response involves filtering out packets likely to be part of the attack.
- Attack source traceback and identification (during and after the attack): This is an attempt to identify the source of the attack as a first step in preventing future attacks. However, this method typically does not yield results fast enough, if at all, to mitigate an ongoing attack.
- Attack reaction (after the attack): This is an attempt to eliminate or curtail the effects of an attack.

<!-- PDF_PAGE: 407 -->

# PDF p. 407

We discuss the first of these lines of defense in this section and then consider
the remaining three in Section 7.7.
A critical component of many DoS attacks is the use of spoofed source
addresses. These either obscure the originating system of direct and distributed
DoS attacks or are used to direct reflected or amplified traffic to the target
system. Hence, one of the fundamental, and longest standing, recommendations
for defense against these attacks is to limit the ability of systems to send packets
with spoofed source addresses. RFC 2827, Network Ingress Filtering: Defeating
Denial-of-service attacks which employ IP Source Address Spoofing,31 directly
makes this recommendation, as do SANS, CERT, and many other organizations
concerned with network security.
This filtering needs to be done as close to the source as possible by routers or
gateways knowing the valid address ranges of incoming packets. Typically, this
is the ISP providing the network connection for an organization or home user.
An ISP knows which addresses are allocated to all its customers and hence is
best placed to ensure that valid source addresses are used in all packets from its
customers. This type of filtering can be implemented using explicit access
control rules in a router to ensure that the source address on any customer
packet is one allocated to the ISP. Alternatively, filters may be used to ensure
that the path back to the claimed source address is the one being used by the
current packet. For example, this may be done on Cisco routers using the “ip
verify unicast reverse-path” command. This latter approach may not be possible
for some ISPs that use a complex, redundant routing infrastructure.
Implementing some form of such a filter ensures that the ISP’s customers
cannot be the source of spoofed packets. Regrettably, despite this being a well-
known recommendation, many ISPs still do not perform this type of filtering. In
particular, those with large numbers of broadband-connected home users are of
major concern. Such systems are often targeted for attack, as they are often less
well secured than corporate systems. Once compromised, they are then used as
intermediaries in other attacks, such as DoS attacks. By not implementing
antispoofing filters, ISPs are clearly contributing to this problem. One argument
often advanced for not doing so is the performance impact on their routers.
While filtering does incur a small penalty, so does having to process volumes of
attack traffic. Given the high prevalence of DoS attacks, there is simply no
justification for any ISP or organization not to implement such a basic security
recommendation.
Any defenses against flooding attacks need to be located back in the Internet
cloud, not at a target organization’s boundary router, since this is usually
located after the resource being attacked. The filters must be applied to traffic
before it leaves the ISP’s network, or even at the point of entry to the network.
While it is not possible, in general, to identify packets with spoofed source
addresses, the use of a reverse path filter can help identify some such packets

                                  Page 407 of 1641

[Original PDF p. 407 — check-p0407 no Drive](https://drive.google.com/file/d/1HAFOVeLtDTqqIVKwaoLHD1hVAUsr2b1D/view?usp=drivesdk) `Imagens/computer-security/check-p0407.png`

<!-- PDF_PAGE: 408 -->

# PDF p. 408

where the path from the ISP to the spoofed address differs to that used by the
packet to reach the ISP. In addition, attacks using particular packet types, such
as ICMP floods or UDP floods to diagnostic services, can be throttled by
imposing limits on the rate at which these packets will be accepted. In normal
network operation, these should comprise a relatively small fraction of the
overall volume of network traffic. Many routers, particularly the high-end
routers used by ISPs, have the ability to limit packet rates. Setting appropriate
rate limits on these types of packets can help mitigate the effect of packet floods
using them, allowing other types of traffic to flow to the targeted organization
even if an attack occurs.
It is possible to specifically defend against the SYN spoofing attack by using a
modified version of the TCP connection handling code. Instead of saving the
connection details on the server, critical information about the requested
connection is cryptographically encoded in a cookie that is sent as the server’s
initial sequence number. This is sent in the SYN-ACK packet from the server
back to the client. When a legitimate client responds with an ACK packet
containing the incremented sequence number cookie, the server is then able to
reconstruct the information about the connection that it normally would have
saved in the known TCP connections table. Typically, this technique is only
used when the table overflows. It has the advantage of not consuming any
memory resources on the server until the three-way TCP connection handshake
is completed. The server then has greater confidence that the source address
does indeed correspond with a real client that is interacting with the server.


There are some disadvantages of this technique. It does take computation
resources on the server to calculate the cookie. It also blocks the use of certain
TCP extensions, such as large windows. The request for such an extension is
normally saved by the server, along with other details of the requested
connection. However, this connection information cannot be encoded in the
cookie, as there is not enough room to do so. Since the alternative is for the
server to reject the connection entirely because it has no resources left to
manage the request, this is still an improvement in the system’s ability to handle
high connection-request loads. This approach was independently invented by a
number of people. The best-known variant is SYN cookies, whose principal
originator is Daniel Bernstein. It is available in recent FreeBSD and Linux
systems, though it is not enabled by default. A variant of this technique is also
included in Windows 2000, XP, and later. This is used whenever their TCP
connections table overflows.
Alternatively, the system’s TCP/IP network code can be modified to selectively
drop an entry for an incomplete connection from the TCP connections table
when it overflows, allowing a new connection attempt to proceed. This is

                                 Page 408 of 1641

[Original PDF p. 408 — check-p0408 no Drive](https://drive.google.com/file/d/1GzUGHHeYDz7RS8uJ3RqIJ9R5FnPWAA9v/view?usp=drivesdk) `Imagens/computer-security/check-p0408.png`

<!-- PDF_PAGE: 409 -->

# PDF p. 409

known as selective drop or random drop. On the assumption that the majority
of the entries in an overflowing table result from the attack, it is more likely that
the dropped entry will correspond to an attack packet. Hence, its removal will
have no consequence. If not, then a legitimate connection attempt will fail and
will have to retry. However, this approach does give new connection attempts a
chance of succeeding rather than being dropped immediately when the table
overflows.
Another defense against SYN spoofing attacks includes modifying parameters
used in a system’s TCP/IP network code. These include the size of the TCP
connections table and the timeout period used to remove entries from this table
when no response is received. These can be combined with suitable rate limits
on the organization’s network link to manage the maximum allowable rate of
connection requests. None of these changes can prevent these attacks, though
they do make the attacker’s task harder.
The best defense against broadcast amplification attacks is to block the use of
IP-directed broadcasts. This can be done either by the ISP or by any
organization whose systems could be used as an intermediary. As we noted
earlier in this chapter, this and antispoofing filters are long-standing security
recommendations that all organizations should implement. More generally,
limiting or blocking traffic to suspicious services, or combinations of source and
destination ports, can restrict the types of reflection attacks that can be used
against an organization.
Defending against attacks on application resources generally requires
modification to the applications targeted, such as Web servers. Defenses may
involve attempts to identify legitimate, generally human initiated, interactions
from automated DoS attacks. These often take the form of a graphical puzzle, a
captcha, which is easy for most humans to solve but difficult to automate. This
approach is used by many of the large portal sites such as Hotmail and Yahoo.
Alternatively, applications may limit the rate of some types of interactions in
order to continue to provide some form of service. Some of these alternatives
are explored in [KAND05].
Beyond these direct defenses against DoS attack mechanisms, overall good
system security practices should be maintained. The aim is to ensure that your
systems are not compromised and used as zombie systems. Suitable
configuration and monitoring of high-performance, well-connected servers is
also needed to help ensure that they do not contribute to the problem as
potential intermediary servers.
Lastly, if an organization is dependent on network services, it should consider
mirroring and replicating these servers over multiple sites with multiple network
connections. This is good general practice for high-performance servers and

                                  Page 409 of 1641

[Original PDF p. 409 — check-p0409 no Drive](https://drive.google.com/file/d/1NSvOjfX-RA_wxzIZZPuVFNBSIZJ_u9Aq/view?usp=drivesdk) `Imagens/computer-security/check-p0409.png`

<!-- PDF_PAGE: 410 -->

# PDF p. 410

provides greater levels of reliability and fault tolerance in general and not just a
response to these types of attack.




                                  Page 410 of 1641

[Original PDF p. 410 — check-p0410 no Drive](https://drive.google.com/file/d/1aDDdmvMhce6sN1xgKWxOCjeGqs-N0WV2/view?usp=drivesdk) `Imagens/computer-security/check-p0410.png`

<!-- PDF_PAGE: 411 -->

# PDF p. 411

7.7 Responding to a Denial-of-Service
Attack
To respond successfully to a DoS attack, a good incident response plan is
needed. This must include details of how to contact technical personnel for your
Internet service provider(s). This contact must be possible using nonnetworked
means because, when under attack, your network connection may well not be
usable. DoS attacks, particularly flooding attacks, can only be filtered upstream
of your network connection. The plan should also contain details of how to
respond to the attack. The division of responsibilities between organizational
personnel and the ISP will depend on the resources available and technical
capabilities of the organization.
Within an organization, you should implement the standard antispoofing,
directed broadcast, and rate-limiting filters we discussed earlier in this chapter.
Ideally, you should also have some form of automated network monitoring and
intrusion detection system running so that personnel will be notified should
abnormal traffic be detected. We will discuss such systems in Chapter 8.
Research continues as to how to best identify abnormal traffic. It may be on the
basis of changes in patterns of flow information, source addresses, or other
traffic characteristics, as [CARL06] discusses. It is important that an
organization knows its normal traffic patterns so it has a baseline with which to
compare abnormal traffic flows. Without such systems and knowledge, the
earliest indication is likely to be a report from users inside or outside the
organization that its network connection has failed. Identifying the reason for
this failure, whether attack, misconfiguration, or hardware or software failure,
can take valuable additional time.
When a DoS attack is detected, the first step is to identify the type of attack and,
hence, the best approach to defend against it. Typically, this involves capturing
packets flowing into the organization and analyzing them, looking for common
attack packet types. This may be done by organizational personnel using
suitable network analysis tools. If the organization lacks the resources and skill
to do this, it will need to have its ISP perform this capture and analysis. From
this analysis, the type of attack is identified and suitable filters are designed to
block the flow of attack packets. These have to be installed by the ISP on its
routers. If the attack targets a bug on a system or application, rather than high
traffic volumes, then this must be identified and steps taken to correct it and
prevent future attacks.
The organization may also wish to ask its ISP to trace the flow of packets back
in an attempt to identify their source. However, if spoofed source addresses are
used, this can be difficult and time consuming. Whether this is attempted may
well depend on whether the organization intends to report the attack to the
                                  Page 411 of 1641

[Original PDF p. 411 — check-p0411 no Drive](https://drive.google.com/file/d/1p0DuvW1DnEIKRV3qkl0nClU27szHFLMK/view?usp=drivesdk) `Imagens/computer-security/check-p0411.png`

<!-- PDF_PAGE: 412 -->

# PDF p. 412

relevant law enforcement agencies. In such a case, additional evidence must be
collected and actions documented to support any subsequent legal action.
In the case of an extended, concerted, flooding attack from a large number of
distributed or reflected systems, it may not be possible to successfully filter
enough of the attack packets to restore network connectivity. In such cases, the
organization needs a contingency strategy either to switch to alternate backup
servers or to rapidly commission new servers at a new site with new addresses
in order to restore service. Without forward planning to achieve this, the
consequence of such an attack will be extended loss of network connectivity. If
the organization depends on this connection for its function, the consequences
may be significant.
Following the immediate response to this specific type of attack, the
organization’s incident response policy may specify further steps that are taken
to respond to contingencies like this. This should certainly include analyzing the
attack and response in order to gain benefit from the experience and to improve
future handling. Ideally, the organization’s security can be improved as a result.
We will discuss all these aspects of incident response further in Chapter 17.




                                 Page 412 of 1641

[Original PDF p. 412 — check-p0412 no Drive](https://drive.google.com/file/d/1OI7X6aAdYEerd_gqveDv0RWQdrY06kCq/view?usp=drivesdk) `Imagens/computer-security/check-p0412.png`

<!-- PDF_PAGE: 413 -->

# PDF p. 413

## 7.8 Key Terms, Review Questions, and Problems

Key Terms

amplification attack

availability

backscatter traffic botnet

denial of service (DoS)

directed broadcast

distributed denial of service (DDoS)

DNS amplification attack

flash crowd

flooding attack

Internet Control Message Protocol (ICMP)

ICMP flood

poison packet

random drop

reflection attack

slashdotted

source address spoofing

SYN cookie

SYN flood

SYN spoofing

three-way TCP handshake

UDP flood

zombie

<!-- PDF_PAGE: 414 -->

# PDF p. 414

## Review Questions

- 7.1 Define a denial-of-service (DoS) attack.
- 7.2 What types of resources are targeted by such DoS attacks?
- 7.3 What is the goal of a flooding attack?
- 7.4 What types of packets are commonly used for flooding attacks?
- 7.5 Why do many DoS attacks use packets with spoofed source addresses?
- 7.6 What is 'backscatter traffic?' Which types of DoS attacks can it provide information on? Which types of attacks does it not provide any information on?
- 7.7 Define a distributed denial-of-service (DDoS) attack.
- 7.8 What architecture does a DDoS attack typically use?
- 7.9 Define a reflection attack.
- 7.10 Define an amplification attack.
- 7.11 What is the primary defense against many DoS attacks, and where is it implemented?
- 7.12 What defenses are possible against nonspoofed flooding attacks? Can such attacks be entirely prevented?
- 7.13 What defenses are possible against TCP SYN spoofing attacks?
- 7.14 What defenses are possible against a DNS amplification attack? Where must these be implemented? Which are unique to this form of attack?
- 7.15 What defenses are possible to prevent an organization's systems being used as intermediaries in a broadcast amplification attack?
- 7.16 To what do the terms slashdotted and flash crowd refer to? What is the relation between these instances of legitimate network overload and the consequences of a DoS attack?
- 7.17 What steps should be taken when a DoS attack is detected?
- 7.18 What measures are needed to trace the source of various types of packets used in a DoS attack? Are some types of packets easier to trace back to their source than others?

<!-- PDF_PAGE: 415 -->

# PDF p. 415

## Denial-of-service review exercises

Use controlled resilience measurements on owned infrastructure. Evaluate detection, capacity, fallback behavior, and the provider escalation procedure.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 416 -->

# PDF p. 416

## Denial-of-service review exercises

Use controlled resilience measurements on owned infrastructure. Evaluate detection, capacity, fallback behavior, and the provider escalation procedure.

> Defensive reference note for this physical page.
