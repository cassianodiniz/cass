# Internet Authentication Applications

<!-- PDF_PAGE: 1198 -->

# PDF p. 1198

Chapter 23

Internet Authentication

## AChapter 23 Internet Authentication Applicationsications

## 23.1 Kerberos

The Kerberos Protocol Kerberos Realms and Multiple Kerberi Version 4 and Version 5 Performance Issues

23.2 X.509

23.3 Public-Key Infrastructure

Public Key Infrastructure X.509 (PKIX)

23.4 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Summarize the basic operation of Kerberos.
- Compare the functionality of Kerberos version 4 and version 5.
- Understand the format and function of X.509 certificates.
- Explain the public-key infrastructure concept.

This chapter examines some of the authentication functions that have been developed to support network-based authentication and digital signatures.

We begin by looking at one of the earliest and one of the most widely used services: Kerberos. Next, we examine the X.509 public-key certificates. Then, we examine the concept of a public-key infrastructure (PKI).

<!-- PDF_PAGE: 1199 -->

# PDF p. 1199

## 23.1 Kerberos

There are a number of approaches that organizations can use to secure networked servers and hosts. Systems that use one-time passwords thwart any attempt to guess or capture a user's password. These systems require special equipment such as smart cards or synchronized password generators to operate, and have been slow to gain acceptance for general networking use. Another approach is the use of biometric systems. These are automated methods of verifying or recognizing identity on the basis of some physiological characteristic, such as a fingerprint or iris pattern, or a behavioral characteristic, such as handwriting or keystroke patterns. These systems also require specialized equipment.

Another way to tackle the problem is to use authentication software tied to a secure authentication server. This is the approach taken by Kerberos. Kerberos, initially developed at MIT, is a software utility available both in the public domain and in commercially-supported versions. Kerberos has been issued as an Internet standard and is the de facto standard for remote authentication, including being part of Microsoft's Active Directory service.

The overall scheme of Kerberos is that of a trusted third-party authentication service. It is trusted in the sense that clients and servers trust Kerberos to mediate their mutual authentication. In essence, Kerberos requires that a user prove their identity for each service invoked and, optionally, requires servers to prove their identity to clients.

<!-- PDF_PAGE: 1200 -->

# PDF p. 1200

## The Kerberos Protocol

Kerberos makes use of a protocol that involves clients, application servers, and a Kerberos server. The complexity of the protocol reflects the fact that there are many ways for an opponent to penetrate security. Kerberos is designed to counter a variety of threats to the security of a client/server dialogue.

The basic idea is simple. In an unprotected network environment, any client can apply to any server for service. The obvious security risk is that of impersonation. An opponent can pretend to be another client and obtain unauthorized privileges on server machines. To counter this threat, servers must be able to confirm the identities of clients who request service. Each server can be required to undertake this task for each client/server interaction, but in an open environment, this places a substantial burden on each server. An alternative is to use an authentication server (AS) that knows the passwords of all clients and stores these in a centralized database. Then the user can log onto the AS for identity verification. Once the AS has verified the user's identity, it can pass this information on to an application server, which will then accept service requests from the client.

The trick is how to do all this in a secure way. It simply will not do to have the client send the user's password to the AS over the network: an opponent could observe the password on the network and later reuse it. It also will not do for Kerberos to send a plain message to a server validating a client: an opponent could impersonate the AS and send a false validation.

The way around this problem is to use encryption and a set of messages that accomplish the task (see Figure 23.1). The original version of Kerberos used DES as its encryption algorithm; however, current versions can use AES for greater security.

<!-- PDF_PAGE: 1201 -->

# PDF p. 1201

Figure 23.1 Overview of Kerberos



2. AS verifies user's access right in database, creates ticket-granting ticket and session key. Results are encrypted using key derived from user's password.

The Kerberos process has 6 steps. Step 1. It is shown in the upper left. The user logs on to a workstation and requests service on the host. An image of a man using a laptop is shown.

Step 2. It is shown at the upper right. A-S verifies the user's access right in the database and creates a ticket-granting ticket and session key. Results are encrypted using a key derived from the user's password.

Step 3. This step is given below the image of Step 1. The workstation prompts the user for a password to decrypt the incoming message, then sends a ticket and authenticator that contains the user's name, network, address, and time to T G S.

### Visual source notes

The Kerberos diagram distinguishes the authentication server, ticket granting server, client, and application server.

[Original PDF p. 1201 — asset-p1201-01 no Drive](https://drive.google.com/file/d/1vExqQYPKqrf5bo-40MoF_d3AojoNL3E4/view?usp=drivesdk) `Imagens/computer-security/asset-p1201-01.png` · [Original PDF p. 1201 — check-p1201 no Drive](https://drive.google.com/file/d/1B7_OXY7E22AC-5yP4KPulmiU42QM2idZ/view?usp=drivesdk) `Imagens/computer-security/check-p1201.png`

<!-- PDF_PAGE: 1202 -->

# PDF p. 1202

Step 4. Between steps 2 and 4, the following image is shown. Two C
P U servers are shown inside a dashed rectangle labeled Kerberos.
The first server is labeled Authentication server (A-S). To the right of
the first server, a cylindrical block is shown. The second server is
labeled Ticket-granting server (T G S). The T G S decrypts the ticket
and authenticator, verifies the request, and then creates a ticket for the
requested application server.
Step 5. Below Step 3, step 5 is shown. The workstation sends the
ticket and authenticator to the host.
Step 6. Below Step 4, step 6 is shown. The host verifies that the ticket
and authenticator match, and then grants access to the service. If
mutual authentication is required, the server returns an authenticator.
An image of a computer with C P U, mouse, and keyboard is shown.
An arrow labeled request ticket-granting ticket from the image in Step
1 points to the first server in the rectangular box. From the first server
in the rectangular box, an arrow labeled Ticket plus session key points
toward the image in Step 1. These two arrows are enclosed in a circle
labeled Once per user logon session.
An arrow labeled request ticket-granting ticket from the image in Step
1 points to the second server in the rectangular box. From the second
server in the rectangular box, an arrow labeled Ticket plus session key
points toward the image in Step 1. These two arrows are enclosed in a
circle labeled Once per type of session.
An arrow labeled request service from the image in Step 1 points to
the image in Step 6. From the image in Step 6, an arrow labeled
provider server authenticator points toward Step 3. These two arrows
are enclosed in a circle labeled Once per service session.

The AS shares a unique secret key with each server. These keys have
been distributed physically or in some other secure manner. This will
enable the AS to send messages to application servers in a secure
fashion. To begin, the user logs on to a workstation and requests
access to a particular server. The client process representing the user
sends a message to the AS that includes the user’s ID and a request

                             Page 1202 of 1641

[Original PDF p. 1202 — check-p1202 no Drive](https://drive.google.com/file/d/19Sh00-Et1u16Hq2XGhOrbzivuoO4fGB4/view?usp=drivesdk) `Imagens/computer-security/check-p1202.png`

<!-- PDF_PAGE: 1203 -->

# PDF p. 1203

for what is known as a ticket-granting ticket (TGT). The AS
checks its database to find the password of this user. Then the AS
responds with a TGT and a one-time encryption key, known as a
session key, both of which are encrypted using the user’s password
as the encryption key. When this message comes back to the client,
the client prompts the user for their password, generates the key, and
attempts to decrypt the incoming message. If the correct password
has been supplied, the ticket and session key are successfully
recovered.

Notice what has happened. The AS has been able to verify the user’s
identity because this user knows the correct password, but it has
been done in such a way that the password is never passed over the
network. In addition, the AS has passed information to the client that
will be used later on to apply to a server for service, and that
information is secure since it is encrypted with the user’s password.

The ticket constitutes a set of credentials that can be used by the
client to apply for service. The ticket indicates that the AS has
accepted this client and its user. The ticket contains the user’s ID, the
server’s ID, a timestamp, a lifetime after which the ticket is invalid,
and a copy of the same session key sent in the outer message to the
client. The entire ticket is encrypted using a secret key shared by the
AS and the server. Thus, no one can tamper with the ticket.

Now, Kerberos could have been set up so the AS would send back a
ticket granting access to a particular application server. This would
require the client to request a new ticket from the AS for each
service the user wants to use during a logon session, which would in
turn require that the AS query the user for their password for each
service request, or else to store the password in memory for the
duration of the logon session. The first course is inconvenient for the
user and the second course is a security risk. Therefore, the AS
supplies a ticket good not for a specific application service, but for a
                             Page 1203 of 1641

[Original PDF p. 1203 — check-p1203 no Drive](https://drive.google.com/file/d/1ysOMJ1EOmdm7HJt5yedA5jbrkOv71jSe/view?usp=drivesdk) `Imagens/computer-security/check-p1203.png`

<!-- PDF_PAGE: 1204 -->

# PDF p. 1204

special ticket-granting server (TGS). The AS gives the client a
ticket that can be used to get more tickets!

The idea is that this ticket can be used by the client to request
multiple service-granting tickets. So the ticket-granting ticket is to be
reusable. However, we do not wish an opponent to be able to capture
the ticket and use it. Consider the following scenario: an opponent
captures the ticket and waits until the user has logged off the
workstation. Then the opponent either gains access to that
workstation or configures their workstation with the same network
address as that of the victim. Then the opponent would be able to
reuse the ticket to spoof the TGS. To counter this, the ticket includes
a timestamp, indicating the date and time at which the ticket was
issued and a lifetime, indicating the length of time for which the
ticket is valid (e.g., 8 hours). Thus, the client now has a reusable
ticket and need not bother the user for a password for each new
service request. Finally, note the ticket-granting ticket is encrypted
with a secret key known only to the AS and the TGS. This prevents
alteration of the ticket. The ticket is reencrypted with a key based on
the user’s password. This assures that the ticket can be recovered
only by the correct user providing the correct authentication.

Let us see how this works. The user has requested access to server V.
The client process representing the user (C) has obtained a ticket-
granting ticket and a temporary session key. The client then sends a
message to the TGS requesting a ticket for user X that will grant
service to server V. The message includes the ID of server V and the
ticket-granting ticket. The TGS decrypts the incoming ticket
(remember, the ticket is encrypted by a key known only to the AS
and the TGS) and verifies the success of the decryption by the
presence of its own ID. It checks to make sure that the lifetime has
not expired. Then it compares the user ID and network address with
the incoming information to authenticate the user.


                             Page 1204 of 1641

[Original PDF p. 1204 — check-p1204 no Drive](https://drive.google.com/file/d/1KuOo1Rwh_jU4b4wvGWh-Y_SE0RtA7Lok/view?usp=drivesdk) `Imagens/computer-security/check-p1204.png`

<!-- PDF_PAGE: 1205 -->

# PDF p. 1205

At this point, the TGS is almost ready to grant a service-granting
ticket to the client. But there is one more threat to overcome. The
heart of the problem is the lifetime associated with the ticket-
granting ticket. If this lifetime is very short (e.g., minutes), then the
user will be repeatedly asked for a password. If the lifetime is long
(e.g., hours), then an opponent has a greater opportunity for replay.
An opponent could eavesdrop on the network and capture a copy of
the ticket-granting ticket, then wait for the legitimate user to log out.
Then the opponent could forge the legitimate user’s network address
and send a message to the TGS. This would give the opponent
unlimited access to the resources and files available to the legitimate
user.

To get around this problem, the AS has provided both the client and
the TGS with a secret session key that they now share. The session
key, recall, was in the message from the AS to the client, encrypted
with the user’s password. It was also buried in the ticket-granting
ticket, encrypted with the key shared by the AS and TGS. In the
message to the TGS requesting a service-granting ticket, the client
includes an authenticator encrypted with the session key, which
contains the ID and address of the user and a timestamp. Unlike the
ticket, which is reusable, the authenticator is intended for use only
once and has a very short lifetime. Now, TGS can decrypt the ticket
with the key that it shares with the AS. This ticket indicates that user
X has been provided with the session key. In effect, the ticket says,
“anyone who uses this session key must be X.” TGS uses the session
key to decrypt the authenticator. The TGS can then check the name
and address from the authenticator with that of the ticket and with
the network address of the incoming message. If all match, then the
TGS is assured that the sender of the ticket is indeed the ticket’s real
owner. In effect, the authenticator says, “at the time of this
authenticator, I hereby use this session key.” Note the ticket does not
prove anyone’s identity, but is a way to distribute keys securely. It is
the authenticator that proves the client’s identity. Because the
                             Page 1205 of 1641

[Original PDF p. 1205 — check-p1205 no Drive](https://drive.google.com/file/d/1SopJ20jpCZzFcNovZw1gpHM-mujsC3fd/view?usp=drivesdk) `Imagens/computer-security/check-p1205.png`

<!-- PDF_PAGE: 1206 -->

# PDF p. 1206

authenticator can be used only once and has a short lifetime, the
threat of an opponent stealing both the ticket and the authenticator
for presentation later is countered. Later, if the client wants to apply
to the TGS for a new service-granting ticket, it sends the reusable
ticket-granting ticket plus a fresh authenticator.

The next two steps in the protocol repeat the last two. The TGS
sends a service-granting ticket and a new session key to the client.
The entire message is encrypted with the old session key, so only the
client can recover the message. The ticket is encrypted with a secret
key shared only by the TGS and server V. The client now has a
reusable service-granting ticket for V.

Each time user X wishes to use service V, the client can then send
this ticket plus an authenticator to server V. The authenticator is
encrypted with the new session key.

If mutual authentication is required, the server can reply with the
value of the timestamp from the authenticator, incremented by 1, and
encrypted in the session key. The client can decrypt this message to
recover the incremented timestamp. Because the message was
encrypted by the session key, the client is assured that it could have
been created only by V. The contents of the message assures C that
this is not a replay of an old reply.

Finally, at the conclusion of this process, the client and server share
a secret key. This key can be used to encrypt future messages
between the two or to exchange a new session key for that purpose.




                             Page 1206 of 1641

[Original PDF p. 1206 — check-p1206 no Drive](https://drive.google.com/file/d/1aqntDcNnlUiTtg4QQ5e9-n-yzteqGvHN/view?usp=drivesdk) `Imagens/computer-security/check-p1206.png`

<!-- PDF_PAGE: 1207 -->

# PDF p. 1207

## Kerberos Realms and Multiple Kerberi

A full-service Kerberos environment consisting of a Kerberos server, a number of clients, and a number of application servers, requires the following:

1. The Kerberos server must have the user ID and password of all participating users in its database. All users are registered with the Kerberos server.
2. The Kerberos server must share a secret key with each server. All servers are registered with the Kerberos server.

Such an environment is referred to as a Kerberos realm. Networks of clients and servers under different administrative organizations generally constitute different realms (see Figure 23.2). That is, it is generally not practical, or does not conform to administrative policy, to have users and servers in one administrative domain registered with a Kerberos server elsewhere. However, users in one realm may need access to servers in other realms, and some servers may be willing to provide service to users from other realms, provided that those users are authenticated.

<!-- PDF_PAGE: 1208 -->

# PDF p. 1208

Figure 23.2 Request for Service in Another Realm




Kerberos provides a mechanism for supporting such interrealm authentication.
For two realms to support interrealm authentication, the Kerberos server in
each interoperating realm shares a secret key with the server in the other realm.
The two Kerberos servers are registered with each other.



                                Page 1208 of 1641

### Visual source notes

The two-realm Kerberos example illustrates ticket requests across trusted realms.

[Original PDF p. 1208 — asset-p1208-01 no Drive](https://drive.google.com/file/d/1cq-jwLADEdTPe3gEEzfE-XJ-255jtRFv/view?usp=drivesdk) `Imagens/computer-security/asset-p1208-01.png` · [Original PDF p. 1208 — check-p1208 no Drive](https://drive.google.com/file/d/1V0rgRGFLglB7ZboOMt67ChM31pFK-uEm/view?usp=drivesdk) `Imagens/computer-security/check-p1208.png`

<!-- PDF_PAGE: 1209 -->

# PDF p. 1209

The scheme requires that the Kerberos server in one realm trust the Kerberos server in the other realm to authenticate its users. Furthermore, the participating servers in the second realm must also be willing to trust the Kerberos server in the first realm.

With these ground rules in place, we can describe the mechanism as follows (see Figure 23.2): A user wishing service on a server in another realm needs a ticket for that server. The user's client follows the usual procedures to gain access to the local TGS and then requests a ticket-granting ticket for a remote TGS (TGS in another realm). The client can then apply to the remote TGS for a service-granting ticket for the desired server in the realm of the remote TGS.

The ticket presented to the remote server indicates the realm in which the user was originally authenticated. The server chooses whether to honor the remote request.

One problem presented by the foregoing approach is that it does not scale well to many realms. If there are N realms, then there must be secure key exchanges so that each realm can interoperate with all other Kerberos realms.

<!-- PDF_PAGE: 1210 -->

# PDF p. 1210

## Version 4 and Version 5

The first version of Kerberos that was widely used was version 4, published in the late 1980s. An improved and extended version 5 was introduced in 1993, and updated in 2005. Kerberos version 5 is now widely implemented, including as part of Microsoft's Active Directory service, in most current UNIX and Linux systems, and in Apple's macOS. It includes a number of improvements over version 4. First, in version 5, an encrypted message is tagged with an encryption algorithm identifier. This enables users to configure Kerberos to use an algorithm other than DES, with the Advanced Encryption Standard (AES) now the default choice.

Version 5 also supports a technique known as 'authentication forwarding.' Version 4 does not allow credentials issued to one client to be forwarded to some other host and used by some other client. Authentication forwarding enables a client to access a server and have that server access another server on behalf of the client. For example, a client issues a request to a print server that then accesses the client's file from a file server, using the client's credentials for access. Version 5 provides this capability.

Finally, version 5 supports a method for interrealm authentication that requires fewer secure key exchanges than in version 4.

<!-- PDF_PAGE: 1211 -->

# PDF p. 1211

## Performance Issues

As client/server applications become more popular, larger client/server installations are appearing. A case can be made that the larger the scale of the networking environment, the more important it is to have logon authentication. But the question arises: what impact does Kerberos have on performance in a large-scale environment?

Fortunately, the answer is that there is very little performance impact if the system is properly configured. Keep in mind that tickets are reusable. Therefore, the amount of traffic needed for the granting ticket requests is modest. With respect to the transfer of a ticket for logon authentication, the logon exchange must take place anyway, so again, the extra overhead is modest.

A related issue is whether the Kerberos server application requires a dedicated platform or can share a computer with other applications. It probably is not wise to run the Kerberos server on the same machine as a resource-intensive application such as a database server. Moreover, the security of Kerberos is best assured by placing the Kerberos server on a separate, isolated machine.

Finally, in a large system, is it necessary to go to multiple realms in order to maintain performance? Probably not. Rather, the motivation for multiple realms is administrative. If you have geographically separate clusters of machines, each with its own network administrator, then one realm per administrator may be convenient. However, this is not always the case.

<!-- PDF_PAGE: 1212 -->

# PDF p. 1212

## 23.2 X.509

Public-key certificates are mentioned briefly in Section 2.4. Recall that a certificate links a public key with the identity of the key's owner, with the whole block signed by a trusted third party. Typically, the third party is a certificate authority (CA) that is trusted by the user community, such as a government agency, financial institution, telecommunications company, or other trusted peak organization. A user can present their public key to the authority in a secure manner and obtain a certificate. The user can then publish the certificate, or send it to others. Anyone needing this user's public key can obtain the certificate and verify that it is valid by way of the attached trusted signature, provided they can verify the CA's public key. Figure 2.8 illustrates this process.

The X.509 ITU-T standard, also specified in RFC 5280 ( Internet X.509 Public Key Infrastructure Certificate and Certificate Revocation List (CRL) Profile , 2008), is the most widely accepted format for public-key certificates. X.509 certificates are used in most network security applications, including IP security (IPSEC), secure sockets layer (SSL), transport layer security (TLS), secure electronic transactions (SET), and S/MIME, as well as in eBusiness applications.

An X.509 certificate includes the elements shown in Figure 23.3a. Key elements include the key owning Subject's X.500 name and public-key information, the Period of validity dates, the CA's Issuer name, and their Signature that binds all this information together. Current X.509 certificates use the version 3 format that includes a general extension mechanism to provide more flexibility and to convey information needed in special circumstances. See [STAL20a] for further information on the X.509 certificate format and elements.

<!-- PDF_PAGE: 1213 -->

# PDF p. 1213

Figure 23.3 X.509 Formats



Part (a): X 5 0 9 Certificate. The certificate is represented by a stack with the following layers from top to bottom. Version. Certificate serial number. Signature algorithm identifier, consisting of an algorithm and parameters. Issuer name. Period of validity, consisting of not before and not after entries. Subject name. The subject's Public Key Info consists of Algorithms, Parameters, and Key. Issuer unique identifier. Extensions. Signature consisting of algorithms, parameters, and encrypted. Version 1 contains the layers from the version segment through the subject's public key info layer. Version 2 contains the layers from the version segment through the subject unique identifier layer. Version 3 contains the layers from the version segment through the extensions layer. All versions contain the signature layer.

Part (b) Certificate revocation list: The list is represented as a stack with the following layers from top to bottom. Signature Algorithm consisting of algorithm and parameters. Issuer name. This update date. Next update date. Revoked certificates consisting of user certificate serial number and revocation date. Vertical ellipsis. Revoked certificates consisting of user certificate serial number and revocation date. Signature consisting of algorithms, parameters, and encrypted hash.

### Visual source notes

The X.509 figure shows certificate and revocation-list fields, including the certificate validity interval and signature.

[Original PDF p. 1213 — asset-p1213-01 no Drive](https://drive.google.com/file/d/18V_LzLiuyFWhdvkB00c_ACZyIUjl7Wsi/view?usp=drivesdk) `Imagens/computer-security/asset-p1213-01.png` · [Original PDF p. 1213 — check-p1213 no Drive](https://drive.google.com/file/d/1QNZhXpvRRkggxA8bAz9Id_ovKavLgADw/view?usp=drivesdk) `Imagens/computer-security/check-p1213.png`

<!-- PDF_PAGE: 1214 -->

# PDF p. 1214

One important extension, in the 'Basic Constraints' set, specifies whether the certificate is that of a CA or not. A CA certificate is used only to sign other certificates. Otherwise, the certificate belongs to an 'end-user' (or 'endentity'), and may be used for verifying server or client identities, signing or encrypting e-mail or other content, signing executable code, or other uses in applications like those we listed above. The usage of any certificate's key can be restricted by including the 'Key Usage' and 'Extended Key Usage' extensions that specify a set of approved uses. 'End-user' certificates are not permitted to sign other certificates apart from the special case of proxycertificates that we mention below.

The CA and 'end user' certificates discussed above are the most common form of X.509 certificates. However, a number of specialized variants also exist, distinguished by particular element values or the presence of certain extensions. Variants include:

- Conventional (long-lived) certificates are the CA and 'end user' certificates discussed above. They are typically issued for validity periods of months to years.
- Short-lived certificates are used to provide authentication for applications such as grid computing while avoiding some of the overheads and limitations of conventional certificates [HSU98]. They have validity periods of hours to days, which limits the period of misuse if compromised. Because they are usually not issued by recognized CAs, there are issues with verifying them outside of their issuing organization.
- Proxy certificates are now widely used to provide authentication for applications such as grid computing while addressing some of the limitations of short-lived certificates. RFC 3820 ( Internet X.509 Public Key Infrastructure (PKI) Proxy Certificate Profile , 2004) defines proxy certificates, which are identified by the presence of the 'proxy certificate' extension. They allow an 'end user' certificate to sign another certificate, which must be an

<!-- PDF_PAGE: 1215 -->

# PDF p. 1215

extension of the existing certificate with a sub-set of their identity,
            validity period, and authorizations. They allow a user to easily
            create a credential to access resources in some environment
            without needing to provide their full certificate and rights. There
            are other proposals to use proxy certificates as network access
            capability tickets, which authorize a user to access specific
            services with specific rights.
        •   Attribute certificates use a different certificate format, defined in
            RFC 5755 (An Internet Attribute Certificate Profile for
            Authorization, 2010), to link a user’s identity to a set of attributes
            that are typically used for authorization and access control. A user
            may have a number of different attribute certificates, with different
            sets of attributes for different purposes, associated with their main
            conventional certificate. These attributes are defined in an
            “Attributes” extension. These extensions could also be included in
            a conventional certificate, but this is discouraged as being too
            inflexible. They may also be included in a proxy certificate, further
            restricting its use, and this is appropriate for some applications.
Before using any certificate, an application must check its validity and ensure
that it was not revoked before it expires. This may occur if the user wishes to
cancel a key because it has been compromised, or because an upgrade in the
user’s software requires the generation of a new key.

The X.509 standard defines a certificate revocation list (CRL), signed by the
issuer, that includes the elements shown in Figure 23.3b. Each revoked
certificate entry contains a serial number of a certificate and the revocation
date for that certificate. Because serial numbers are unique within a CA, the
serial number is sufficient to identify the certificate. When an application
receives a certificate, the X.509 standard states that it should determine
whether it has been revoked by checking the current CRL for its issuing CA.
However, due to the overheads in retrieving and storing these lists, very few
applications actually do this. The recent Heartbleed Open SSL bug, which has



                                 Page 1215 of 1641

[Original PDF p. 1215 — check-p1215 no Drive](https://drive.google.com/file/d/1Dam1X6radjkWuTVXa0kxPjThuNeoXK-J/view?usp=drivesdk) `Imagens/computer-security/check-p1215.png`

<!-- PDF_PAGE: 1216 -->

# PDF p. 1216

forced the revocation and replacement of very large numbers of server
certificates, has dramatically highlighted deficiencies with the use of CRLs.

A more practical alternative is to use the RFC 6960 (X.509 Internet Public Key
Infrastructure Online Certificate Status Protocol - OCSP 2013) to query the
CA as to whether a specific certificate is valid. This lightweight protocol is
increasingly used, including in recent versions of most common Web
browsers. The “Authority Information Access” extension in a certificate can
specify the address of the OCSP server to use if the signing CA supports this
protocol.

Originally, most X.509 certificates signed an MD5 hash of their contents.
Unfortunately, research advances in creating MD5 collisions has led to the
development of several techniques for forging new certificates for different
identities that have the same hash, and hence can reuse the same signature, as
an existing valid certificate [STEV07]. The Flame malware authors used this
approach to forge what appeared to be a valid Microsoft code-signing
certificate. This allowed the malware to remain undetected for more than 2
years before being identified in 2012. In the 2000s, the use of MD5 declined
and the SHA-1 hash algorithm was recommended instead. However, the
creation of SHA-1 collisions in 2017 means that, in turn, this algorithm is no
longer considered secure. As of early 2017, most browsers now reject
certificates using SHA-1 or MD5. The current requirement is to use one of the
SHA-2 hash algorithms in certificates, with support for SHA-3 as an
alternative likely soon.




                                Page 1216 of 1641

[Original PDF p. 1216 — check-p1216 no Drive](https://drive.google.com/file/d/1qPfK6JoUkP5FH8CUupqvDBvaFjvxqFmX/view?usp=drivesdk) `Imagens/computer-security/check-p1216.png`

<!-- PDF_PAGE: 1217 -->

# PDF p. 1217

## Public Key Infrastructure X.509 (PKIX)

The Internet Engineering Task Force (IETF) Public Key Infrastructure X.509 (PKIX) working group has been the driving force behind setting up a formal (and generic) model based on X.509 that is suitable for deploying a certificatebased architecture on the Internet. This section briefly describes the PKIX model. For more details, see [STAL20a].

Figure 23.4 shows the interrelationship among the key elements of the PKIX model. These elements include the End entity (e.g., user or server) for which the certificate is made, and the Certificate authority that issues the certificates. The CA's management functions may be further divided to include the Registration authority (RA) that handles end entity registration and the CRL issuer and Repository that manage CRLs.

<!-- PDF_PAGE: 1218 -->

# PDF p. 1218

Figure 23.4 PKIX Architectural Model




A rectangular block is divided into two horizontal sections. At the left end of
the rectangular block, a vertical rectangular block is shown and is labeled
Certificate or C R L Repository. The upper left end of the block is extended and
labeled P K I users. The upper section has a block labeled End entity. From the
End entity block, a left arrow points to the Certificate or C R L Repository
block.

The lower left end of the main block is extended and labeled P K I management
entities. The lower section has 4 blocks. An arrow from the End entity block
points to the first block, which is labeled registration authority. A left arrow
labeled Certificate publication from the first block points to the Certificate or C
R L Repository block. From the End entity block, an arrow points to the second
block labeled Certificate Authority. This arrow is labeled Registration,
initialization, Certification, key pair Recovery, and Revocation Request. A left
arrow labeled Certificate or C R L publication from the second block points to
the Certificate or C R L Repository block. From the second block, a down arrow
labeled Cross-Certification points to the third block labeled Certificate
                                 Page 1218 of 1641

### Visual source notes

The PKIX figure connects end entities, registration authority, certificate authority, repository, and CRL issuer.

[Original PDF p. 1218 — asset-p1218-01 no Drive](https://drive.google.com/file/d/1yzT0CagiTgVc1c94bRXtzQcI0dDbl9Sa/view?usp=drivesdk) `Imagens/computer-security/asset-p1218-01.png` · [Original PDF p. 1218 — check-p1218 no Drive](https://drive.google.com/file/d/1sPfsz4I8UuM7f8KbpE36TwGMr_3EbIVJ/view?usp=drivesdk) `Imagens/computer-security/check-p1218.png`

<!-- PDF_PAGE: 1219 -->

# PDF p. 1219

Authority. An arrow from the second block points to the fourth block labeled C
R L issuer. From the fourth block, a left arrow labeled C R L publication from
the fourth block points to the Certificate or C R L Repository block.

PKIX identifies a number of management functions that potentially need to be
supported by management protocols. These are indicated in Figure 23.4 and
include user Registration, Initialization of key material, Certification in which
a CA issues a certificate, Key pair recovery and update, Revocation request for
a certificate, and Cross certification between CAs.




                                Page 1219 of 1641

[Original PDF p. 1219 — check-p1219 no Drive](https://drive.google.com/file/d/1DauoXfohMhOc2F9-P-NJjx1YMVbwTYLQ/view?usp=drivesdk) `Imagens/computer-security/check-p1219.png`

<!-- PDF_PAGE: 1220 -->

# PDF p. 1220

23.4 Key Terms, Review Questions,
and Problems
Key Terms
     authentication server (AS)
     Certificate Authority (CA)
     End entity
     interrealm authentication
     Kerberos
     Kerberos realm
     public-key certificates
     Public-Key Infrastructure (PKI)
     Registration authority (RA)
     ticket-granting ticket (TGT)
     ticket-granting server (TGS)
     X.509
     X.509 certificate




                         Page 1220 of 1641

[Original PDF p. 1220 — check-p1220 no Drive](https://drive.google.com/file/d/1NuSZcMevX9BZCLg2XIXSvyvhwoZz4kWc/view?usp=drivesdk) `Imagens/computer-security/check-p1220.png`

<!-- PDF_PAGE: 1221 -->

# PDF p. 1221

## Review Questions

- 23.1 What are the principal elements of a Kerberos system?
- 23.2 What is Kerberos realm?
- 23.3 What are the differences between versions 4 and 5 of Kerberos?
- 23.4 What is X.509?
- 23.5 What key elements are included in a X.509 certificate?
- 23.6 What is the role of a CA in X.509?
- 23.7 What different types of X.509 certificates exist?
- 23.8 What alternatives exist to check that a X.509 certificate has not been revoked?
- 23.9 What is a public key infrastructure?
- 23.10 How do most current X.509 implementations check the validity of signatures on a certificate?

23.11 What are some key problems with current public key infrastructure implementations?

- 23.12 List the key elements of the PKIX model.

<!-- PDF_PAGE: 1222 -->

# PDF p. 1222

Problems
23.1 CBC (cipher block chaining) has the property that if an error occurs in
transmission of ciphertext block CI, then this error propagates to the recovered
plaintext blocks PI and        Version 4 of Kerberos uses an extension to CBC
called the propagating CBC (PCBC) mode. This mode has the property that an
error in one ciphertext block is propagated to all subsequent decrypted blocks of
the message, rendering each block useless. Thus, data encryption and integrity
are combined in one operation. For PCBC, the input to the encryption algorithm
is the XOR of the current plaintext block, the preceding cipher text block, and
the preceding plaintext block:

                       C𝑛 = E(𝐾, [𝐶𝑛−1 ⊕ 𝑃𝑛−1 ⊕ 𝑃𝑛 ])




On decryption, each ciphertext block is passed through the decryption
algorithm. Then the output is XORed with the preceding ciphertext block and
the preceding plaintext block.
         a. Draw a diagram similar to those used in Chapter 20 to illustrate
            PCBC.
         b. Use a Boolean equation to demonstrate that PCBC works.
         c. Show that a random error in one block of ciphertext is propagated
            to all subsequent blocks of plaintext.
23.2 Suppose in PCBC mode, blocks Ci and Ci + 1 are interchanged during
transmission. Show that this affects only the decrypted blocks Pi and Pi +1, but
not subsequent blocks.
23.3 Consider the details of the X.509 certificate shown below.
        a. Identify the key elements in this certificate, including the owner’s
             name and public key, its validity dates, the name of the CA that
             signed it, and the type and value of signature.
        b. State whether this is a CA or end-user certificate, and why.
        c. Indicate whether the certificate is valid or not, and why.
        d. State whether there are any other obvious problems with the
             algorithms used in this certificate.



Certificate:
 Data:
  Version: 3 (0x2)


                                Page 1222 of 1641

[Original PDF p. 1222 — check-p1222 no Drive](https://drive.google.com/file/d/1TdVgvGnzablRWb_9_TpCXuaOmGEYfbiZ/view?usp=drivesdk) `Imagens/computer-security/check-p1222.png`

<!-- PDF_PAGE: 1223 -->

# PDF p. 1223

```
Serial Number: 3c:50:33:c2:f8:e7:5c:ca:07:c2:4e:83:f2:e8:0e:4f Signature Algorithm: md5WithRSAEncryption Issuer: O=VeriSign, Inc., OU=VeriSign Trust Network, CN=VeriSign Class 1 CA Individual Persona Not Validated Validity Not Before: Jan 13 00:00:00 2000 GMT Not After : Mar 13 23:59:59 2000 GMT Subject: O=VeriSign, Inc., OU=VeriSign Trust Network, OU=Persona Not Validated, OU=Digital ID Class 1 - Netscape CN=John Doe/Email=john.doe@adfa.edu.au Subject Public Key Info: Public Key Algorithm: rsaEncryption RSA Public Key: (512 bit) Modulus (512 bit): 00:98:f2:89:c4:48:e1:3b:2c:c5:d1:48:67:80:53: d8:eb:4d:4f:ac:31:a9:fd:11:68:94:ba:44:d8:48: 46:0d:fc:5c:6d:89:47:3f:9f:d0:c0:6d:3e:9a:8e: ec:82:21:48:9b:b9:78:cf:aa:09:61:92:f6:d1:cf: 45:ca:ea:8f:df Exponent: 65537 (0x10001) X509v3 extensions: X509v3 Basic Constraints: CA:FALSE X509v3 Certificate Policies: Policy: 2.16.840.1.113733.1.7.1.1 CPS: https: //www.verisign.com/CPS X509v3 CRL Distribution Points: URI:http: //crl.verisign.com/class1.crl Signature Algorithm: md5WithRSAEncryption 5a:71:77:c2:ce:82:26:02:45:41:a5:11:68:d6:99:f0:4c:ce: 7a:ce:80:44:f4:a3:1a:72:43:e9:dc:e1:1a:9b:ec:64:f7:ff:
```

<!-- PDF_PAGE: 1224 -->

# PDF p. 1224

```
21:f2:29:89:d6:61:e5:39:bd:04:e7:e5:3d:7b:14:46:d6:eb: 8e:37:b0:cb:ed:38:35:81:1f:40:57:57:58:a5:c0:64:ef:55: 59:c0:79:75:7a:54:47:6a:37:b2:6c:23:6b:57:4d:62:2f:94: d3:aa:69:9d:3d:64:43:61:a7:a3:e0:b8:09:ac:94:9b:23:38: e8:1b:0f:e5:1b:6e:e2:fa:32:86:f0:c4:0b:ed:89:d9:16:e4: a7:77
```

- 23.4 Using your Web browser, visit any secure Web site (i.e., one whose URL starts with 'https'). Examine the details of the X.509 certificate used by that site. This is usually accessible by selecting the padlock symbol. Answer the same questions as for Problem 23.3 .
- 23.5 Now access the 'Trust Store' (list of certificates) used by your Web browser. This is usually accessed via its Preference settings. Access the list of Certificate Authority certificates used by the browser. Pick one, examine the details of its X.509 certificate, and answer the same questions as for Problem 23.3 .
