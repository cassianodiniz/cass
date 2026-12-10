# Internet Security Protocols and Standards

<!-- PDF_PAGE: 1148 -->

# PDF p. 1148

## Chapter 22 Internet Security Protocols and Standards

- 22.1 Secure E-mail and S/MIME

MIME

S/MIME

- 22.2 DomainKeys Identified Mail

Internet Mail Architecture

DKIM Strategy

- 22.3 Secure Sockets Layer (SSL) and Transport Layer Security (TLS)

TLS Architecture

TLS Protocols

TLS Attacks

SSL/TLS Attacks

- 22.4 HTTPS

Connection Initiation

Connection Closure

- 22.5 IPv4 and IPv6 Security

IP Security Overview The Scope of IPsec Security Associations Encapsulating Security Payload Transport and Tunnel Modes

- 22.6 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Understand the functionality of S/MIME and the security threats it addresses.
- Explain the key components of TLS.
- Discuss the use of HTTPS.
- Provide an overview of IPsec.
- Discuss the format and functionality of the Encapsulating Security Payload.

This chapter looks at some of the most widely used and important Internet security protocols and standards.

<!-- PDF_PAGE: 1149 -->

# PDF p. 1149

22.1 Secure E-mail and S/MIME
S/MIME (Secure/Multipurpose Internet Mail Extension) is a security
enhancement to the MIME Internet e-mail format standard.




                              Page 1149 of 1641

[Original PDF p. 1149 — check-p1149 no Drive](https://drive.google.com/file/d/1b0E06Tq5WwW_LefnsZd2cHtjj07NBnQs/view?usp=drivesdk) `Imagens/computer-security/check-p1149.png`

<!-- PDF_PAGE: 1150 -->

# PDF p. 1150

## MIME

The Multipurpose Internet Mail Extension (MIME) is an extension to the old RFC 822 ( Standard for the Format of ARPA Internet Text Messages , 1982): specification of an Internet mail format. RFC 822 defines a simple header with To, From, Subject, and other fields that can be used to route an email message through the Internet and that provides basic information about the e-mail content. RFC 822 assumes a simple ASCII text format for the content.

MIME provides a number of new header fields that define information about the body of the message, including the format of the body and any encoding that is done to facilitate transfer. Most important, MIME defines a number of content formats, which standardize representations for the support of multimedia e-mail. Examples include text, image, audio, and video.

<!-- PDF_PAGE: 1151 -->

# PDF p. 1151

## S/MIME

S/MIME is a complex capability that is defined in a number of documents. The most important documents relevant to S/MIME include the following:

- RFC 8550 (S/MIME Version 4.0 Certificate Handling, 2019): Specifies conventions for X.509 certificate usage by (S/MIME) v4.0 agents.
- RFC 8551 (S/MIME Version 4.0 Message Specification, 2019): The principal defining document for S/MIME message creation and processing.
- RFC 4134 (Examples of S/MIME Messages, 2005): Gives examples of message bodies formatted using S/MIME.
- RFC 2634 (Enhanced Security Services for S/MIME, 1999): Describes four optional security service extensions for S/MIME, with updates in RFC 5035.
- RFC 5652 (Cryptographic Message Syntax (CMS), 2009): The Cryptographic Message Syntax is used to digitally sign, digest, authenticate, or encrypt arbitrary message content, with updates in RFC 8933.
- RFC 3370 (CMS Algorithms, 2002): Describes the conventions for using several cryptographic algorithms with the CMS, with updates in RFCs 5754 and 8702.
- RFC 5752 (Multiple Signatures in CMS, 2010): Describes the use of multiple, parallel signatures for a message.
- RFC 1847 (Security Multiparts for MIME -Multipart/Signed and Multipart/Encrypted, 1995): Defines a framework within which security services may be applied to MIME body parts. The use of a digital signature is relevant to S/MIME as explained subsequently.

<!-- PDF_PAGE: 1152 -->

# PDF p. 1152

S/MIME functionality is built into the majority of modern e-mail software and interoperates between them. S/MIME is defined as a set of additional MIME content types (see Table 22.1) and provides the ability to sign and/or encrypt e-mail messages. In essence, these content types support four new functions:

- Enveloped data: Consists of encrypted content of any type and encrypted-content encryption keys for one or more recipients.
- Signed data: A digital signature is formed by taking the message digest of the content to be signed then encrypting that with the private key of the signer. The content plus signature are then encoded using base64 encoding. A signed data message can only be viewed by a recipient with S/MIME capability.
- Clear-signed data: As with signed data, a digital signature of the content is formed. However, in this case, only the digital signature is encoded using base64. As a result, recipients without S/MIME capability can view the message content, although they cannot verify the signature.
- Signed and enveloped data: Signed-only and encrypted-only entities may be nested, so encrypted data may be signed, and signed data or clear-signed data may be encrypted.

Table 22.1 S/MIME Content Types

| Type        | Subtype    | S/MIME Parameter   | Description                                                                              |
|-------------|------------|--------------------|------------------------------------------------------------------------------------------|
| Multipart   | Signed     |                    | A clear-signed message in two parts: one is the message, and the other is the signature. |
| Application | pkcs7-mime | signedData         | A signed S/MIME entity                                                                   |
|             | pkcs7-mime | envelopedData      | An encrypted S/MIME entity                                                               |

[Original PDF p. 1152 — check-p1152 no Drive](https://drive.google.com/file/d/134-_6bUnG0TACxIDDFeAoEm6EmXmTSUC/view?usp=drivesdk) `Imagens/computer-security/check-p1152.png`

<!-- PDF_PAGE: 1153 -->

# PDF p. 1153

| pkcs7-mime      | degenerate signedData   | An entity containing only public-key certificates                       |
|-----------------|-------------------------|-------------------------------------------------------------------------|
| pkcs7-mime      | CompressedData          | A compressed S/MIME entity                                              |
| pkcs7-signature | signedData              | The content type of the signature subpart of a multipart/signed message |

Scroll right to view entire table Receiver's

Figure 22.1 provides a general overview of S/MIME functional flow.

Figure 22.1 Simplified S/MIME Functional Flow



Part (a): Sender signs, and then encrypts message . The sign function, such as R S A or S H A - 256, receives the message and the sender's private key. The function creates the signature and attaches it to the end of the message. The signed message then enters an encrypted function, such as A E S - 128 or C B

### Visual source notes

The S/MIME example signs and wraps a message and then verifies it after decryption.

[Original PDF p. 1153 — asset-p1153-01 no Drive](https://drive.google.com/file/d/1ZoG8wh5H-a5EMMkIa5ZJVVV429MVSvGJ/view?usp=drivesdk) `Imagens/computer-security/asset-p1153-01.png` · [Original PDF p. 1153 — check-p1153 no Drive](https://drive.google.com/file/d/16OD4trgvfMyhc1rOw96QkFnc1z6icG4G/view?usp=drivesdk) `Imagens/computer-security/check-p1153.png`

<!-- PDF_PAGE: 1154 -->

# PDF p. 1154

C. This encrypt function and the encrypt function, such as the R S A that
receives the receiver’s public key, both encrypt functions receive an additional
one-time secret key. The outputs of the two encrypt functions are combined to
form the encrypted signed message along with the receiver’s public key.

Part (b): Receiver decrypts the message, and then verifies the sender’s
signature. The decrypt function, such as R S A, receives the encrypted
receiver’s public key and the receiver’s private key, producing the secret key
generated by the sender. A second decrypt function, such as A E S - 128 or C B
C receives the secret key generated by the sender as well as the encrypted
signed message, restoring the original message and attached signature. The
signed message then passes through a verify signature function, such as R S A
or S H A - 256, which also uses the sender’s public key.

Signed and Clear-Signed Data

The common algorithms used for signing S/MIME messages use either an
RSA or a Digital Signature Algorithm (DSA) signature of an SHA-256
message hash; however, there are a range of other supported algorithms. The
process works as follows: Take the message you want to send and map it into
a fixed-length code of 256 bits using SHA-256. The 256-bit message digest is,
for all practical purposes, unique for this message. It would be virtually
impossible for someone to alter this message or substitute another message
and still come up with the same digest. Then, S/MIME encrypts the digest
using RSA and the sender’s private RSA key. The result is the digital
signature, which is attached to the message as we discuss in Chapter 2. Now,
anyone who gets this message can recompute the message digest then decrypt
the signature using RSA and the sender’s public RSA key. If the message
digest in the signature matches the message digest that was calculated, then the
signature is valid. Since this operation only involves encrypting and
decrypting a 256-bit block, it takes up little time. The DSA can be used instead
of RSA as the signature algorithm.

The signature is a binary string, and sending it in that form through the
Internet e-mail system could result in unintended alteration of the contents
because some e-mail software will attempt to interpret the message content
looking for control characters, such as line feeds. To protect the data, either
the signature alone or the signature plus the message are mapped into printable

                                Page 1154 of 1641

[Original PDF p. 1154 — check-p1154 no Drive](https://drive.google.com/file/d/1Go9Pk-o2v0daBsrWFuWJ_LfOG_1uRdAq/view?usp=drivesdk) `Imagens/computer-security/check-p1154.png`

<!-- PDF_PAGE: 1155 -->

# PDF p. 1155

ASCII characters using a scheme known as radix-64 or base64
mapping. Radix-64 maps each input group of three octets of binary data into
four ASCII characters (see Appendix G).

Enveloped Data

The default algorithms used for encrypting S/MIME messages are AES and
RSA. To begin, S/MIME generates a pseudorandom secret key; this is used to
encrypt the message using AES or some other conventional encryption
scheme, such as 3DES. In any conventional encryption application, the
problem of key distribution must be addressed. In S/MIME, each conventional
key is used only once. That is, a new pseudorandom key is generated for each
new message encryption. This session key is bound to the message and
transmitted with it. The secret key is used as input to the public-key encryption
algorithm, RSA, which encrypts the key with the recipient’s public RSA key.
On the receiving end, S/MIME uses the receiver’s private RSA key to recover
the secret key then uses the secret key and AES to recover the plaintext
message.

If encryption is used alone, radix-64 is used to convert the ciphertext to ASCII
format.

Public-Key Certificates

As can be seen from the discussion so far, S/MIME contains a clever, efficient,
interlocking set of functions and formats to provide an effective encryption
and signature service. To complete the system, one final area needs to be
addressed, that of public-key management.

The basic tool that permits widespread use of S/MIME is the public-key
certificate. S/MIME uses certificates that conform to the international standard
X.509v3 that we discuss in Chapter 23.




                                Page 1155 of 1641

[Original PDF p. 1155 — check-p1155 no Drive](https://drive.google.com/file/d/1iSx75CDiRSsOPIINXDy0QtUGXpwXsnH3/view?usp=drivesdk) `Imagens/computer-security/check-p1155.png`

<!-- PDF_PAGE: 1156 -->

# PDF p. 1156

## 22.2 Domainkeys Identified Mail

DomainKeys Identified Mail (DKIM) is a specification for cryptographically signing e-mail messages, permitting a signing domain to claim responsibility for a message in the mail stream. Message recipients (or agents acting in their behalf) can verify the signature by querying the signer's domain directly to retrieve the appropriate public key and thereby can confirm that the message was attested to by a party in possession of the private key for the signing domain. DKIM is specified in Internet Standard RFC 6376 ( DomainKeys Identified Mail (DKIM) Signatures , 2011). DKIM has been widely adopted by a range of e-mail providers, including corporations, government agencies, gmail, yahoo, and many Internet service providers (ISPs).

<!-- PDF_PAGE: 1157 -->

# PDF p. 1157

## Internet Mail Architecture

To understand the operation of DKIM, it is useful to have a basic grasp of the Internet mail architecture, which is currently defined in RFC 5598 ( Internet Mail Architecture , 2009). This subsection provides an overview of the basic concepts.

At its most fundamental level, the Internet mail architecture consists of a user world in the form of Message User Agents (MUA) and the transfer world in the form of the Message Handling Service (MHS), which is composed of Message Transfer Agents (MTA). The MHS accepts a message from one user and delivers it to one or more other users, creating a virtual MUA-to-MUA exchange environment. This architecture involves three types of interoperability. One is directly between users: messages must be formatted by the MUA on behalf of the message author so the message can be displayed to the message recipient by the destination MUA. There are also interoperability requirements between the MUA and the MHS-first when a message is posted from an MUA to the MHS and later when it is delivered from the MHS to the destination MUA. Interoperability is required among the MTA components along the transfer path through the MHS.

Figure 22.2 illustrates the key components of the Internet mail architecture, which include the following:

- Message User Agent (MUA): Works on behalf of user actors and user applications. It is their representative within the e-mail service. Typically, this function is housed in the user's computer and is referred to as a client e-mail program or a local network email server. The author MUA formats a message and performs initial submission into the MHS via an MSA. The recipient MUA processes received mail for storage and/or display to the recipient user.
- Mail submission agent (MSA): Accepts the message submitted by an MUA and enforces the policies of the hosting domain and

<!-- PDF_PAGE: 1158 -->

# PDF p. 1158

the requirements of Internet standards. This function may be located together with the MUA or as a separate functional model. In the latter case, the Simple Mail Transfer Protocol (SMTP) is used between the MUA and the MSA.

- Message transfer agent (MTA): Relays mail for one applicationlevel hop. It is like a packet switch or IP router in that its job is to make routing assessments and to move the message closer to the recipients. Relaying is performed by a sequence of MTAs until the message reaches a destination MDA. An MTA also adds trace information to the message header. SMTP is used between MTAs and between an MTA and an MSA or MDA.
- Mail delivery agent (MDA): Responsible for transferring the message from the MHS to the MS.
- Message store (MS): An MUA can employ a long-term MS. An MS can be located on a remote server or on the same machine as the MUA. Typically, an MUA retrieves messages from a remote server using POP (Post Office Protocol) or IMAP (Internet Message Access Protocol).

<!-- PDF_PAGE: 1159 -->

# PDF p. 1159

Figure 22.2 Function Modules and Standardized Protocols Used Between Them in the Internet Mail Architecture



Initially, the message user agent (M U A), sends an E S M T P submission to the mail submission agent, or M S A. The M S A forwards the S M T P to a series of message transfer agents, or M T A s. The S M T P finally arrives at the mail delivery agent (M D A) which submits the E S M T P to the message store, or M S. The M S sends the message via I MAP, I POP, or local means to the M U A who receives the message.

Two other concepts need to be defined. An administrative management domain (ADMD) is an Internet e-mail provider. Examples include a department that operates a local mail relay (MTA), an IT department that operates an enterprise mail relay, and an ISP that operates a public shared email service. Each ADMD can have different operating policies and trustbased decision making. One obvious example is the distinction between mail that is exchanged within an organization and mail that is exchanged between independent organizations. The rules for handling the two types of traffic tend to be quite different.

### Visual source notes

The mail architecture distinguishes user, submission, transfer, delivery, and store functions.

[Original PDF p. 1159 — asset-p1159-01 no Drive](https://drive.google.com/file/d/1kmA3IC8X7v1EWuhCLYY2_ac0MM8pXMW7/view?usp=drivesdk) `Imagens/computer-security/asset-p1159-01.png` · [Original PDF p. 1159 — check-p1159 no Drive](https://drive.google.com/file/d/1x7uFZg-pYP4esBvq_SppTNqv7vT6Ewk3/view?usp=drivesdk) `Imagens/computer-security/check-p1159.png`

<!-- PDF_PAGE: 1160 -->

# PDF p. 1160

The Domain name system (DNS) is a directory lookup service that provides a
mapping between the name of a host on the Internet and its numerical address.




                              Page 1160 of 1641

[Original PDF p. 1160 — check-p1160 no Drive](https://drive.google.com/file/d/1X0qiwHCYtEvkEM4t0zewWr46L14ud5FQ/view?usp=drivesdk) `Imagens/computer-security/check-p1160.png`

<!-- PDF_PAGE: 1161 -->

# PDF p. 1161

DKIM Strategy
DKIM is designed to provide an e-mail authentication technique that is
transparent to the end user. In essence, a user’s e-mail message is signed by a
private key of the administrative domain from which the e-mail originates. The
signature covers all of the content of the message and some of the RFC 5322
(Internet Message Format, 2008) message headers. At the receiving end, the
MDA can access the corresponding public key via a DNS and verify the
signature, thus authenticating that the message comes from the claimed
administrative domain. Thus, mail that originates from somewhere else but
claims to come from a given domain will not pass the authentication test and
can be rejected. This approach differs from that of S/MIME, which uses the
originator’s private key to sign the content of the message. The motivation for
DKIM is based on the following reasoning:

          1. S/MIME depends on both the sending and receiving users
          employing S/MIME. For almost all users, the bulk of incoming mail
          does not use S/MIME, and the bulk of the mail the user wants to
          send is to recipients not using S/MIME.
          2. S/MIME signs only the message content. Thus, RFC 5322 header
          information concerning origin can be compromised.
          3. DKIM is not implemented in client programs (MUAs) and is
          therefore transparent to the user; the user need take no action.
          4. DKIM applies to all mail from cooperating domains.
          5. DKIM allows good senders to prove that they did send a
          particular message and to prevent forgers from masquerading as
          good senders.
Figure 22.3 is a simple example of the operation of DKIM. We begin with a
message generated by a user and transmitted into the MHS to an MSA that is
within the user’s administrative domain. An e-mail message is generated by an
e-mail client program. The content of the message, plus selected RFC 5322
headers, is signed by the e-mail provider using the provider’s private key. The

                               Page 1161 of 1641

[Original PDF p. 1161 — check-p1161 no Drive](https://drive.google.com/file/d/1_Ea4jWubR_JLJ_CmisFxN-KUQ5wwV9BN/view?usp=drivesdk) `Imagens/computer-security/check-p1161.png`

<!-- PDF_PAGE: 1162 -->

# PDF p. 1162

signer is associated with a domain, which could be a corporate local network,
an ISP, or a public e-mail facility such as gmail. The signed message then
passes through the Internet via a sequence of MTAs. At the destination, the
MDA retrieves the public key for the incoming signature and verifies the
signature before passing the message on to the destination e-mail client. The
default signing algorithm is RSA with SHA-256. RSA with SHA-1 also may
be used.

Figure 22.3 Simple Example of DKIM Deployment




The diagram consists of two parts namely the mail origination network and the
mail delivery network. The mail origination network includes the sending
message user agent (M U A), the mail submission agent (M S A), a message
transfer agent (M T A), and the domain name system (D N S). The mail
delivery network includes a message transfer agent, a mail delivery agent (M D
A), and a receiving message user agent. Initially, the message user agent, or M

                                Page 1162 of 1641

### Visual source notes

DKIM signing occurs at the originating network and verification uses the sender’s published DNS public key.

[Original PDF p. 1162 — asset-p1162-01 no Drive](https://drive.google.com/file/d/1S_3--2PkLzC4w242P1EimBkZ4SnNdebx/view?usp=drivesdk) `Imagens/computer-security/asset-p1162-01.png` · [Original PDF p. 1162 — check-p1162 no Drive](https://drive.google.com/file/d/15UC9MAv1tgO0DI5OevmoN6dUP1kbnPX-/view?usp=drivesdk) `Imagens/computer-security/check-p1162.png`

<!-- PDF_PAGE: 1163 -->

# PDF p. 1163

U A, sends the S M T P to the mail submission agent, or M S A, which acts as the signer. The S M T P then proceeds to pass along a series of message transfer agents, or M T A s, before reaching the mail delivery system, or M D A, which acts as the verifier. The M D A also receives D N S public query and response from the domain name system, or D N S. The M D A finally sends the message to the receiving M U A.

<!-- PDF_PAGE: 1164 -->

# PDF p. 1164

## 22.3 Secure Sockets Layer (SSL) and Transport Layer Security (TLS)

One of the most widely used security services is the Secure Sockets Layer (SSL) and the follow-on Internet standard for Transport Layer Security (TLS) defined in RFC 8446 ( The Transport Layer Security (TLS) Protocol Version 1.3 , 2018). TLS has largely supplanted earlier SSL implementations. TLS is a general-purpose service implemented as a set of protocols that rely on TCP. At this level, there are two implementation choices. For full generality, TLS could be provided as part of the underlying protocol suite and, therefore, be transparent to applications. Alternatively, TLS can be embedded in specific packages. For example, most browsers come equipped with TLS, and most Web servers have implemented the protocol.

<!-- PDF_PAGE: 1165 -->

# PDF p. 1165

## TLS Architecture

TLS is designed to make use of TCP to provide a reliable end-to-end secure service. TLS is not a single protocol but rather two layers of protocols as illustrated in Figure 22.4.

Figure 22.4 SSL/TLS Protocol Stack

| Handshake Protocol   | Change Cipher Spec Protocol   | Alert Protocol   | HTTP            | Heartbeat Protocol   |
|----------------------|-------------------------------|------------------|-----------------|----------------------|
| Record Protocol      | Record Protocol               | Record Protocol  | Record Protocol | Record Protocol      |
| TCP                  | TCP                           | TCP              | TCP             | TCP                  |
| IP                   | IP                            | IP               | IP              | IP                   |

The S S L or T L S stack consists of 4 layers of equal lengths, described from bottom to top as follows. Layer 1, I P. Layer 2, T C P. Layer 3, record protocol. Layer 4, Handshake protocol, change cipher spec protocol, alert protocol, H T T P, and heartbeat protocol.

The Record Protocol provides basic security services to various higher-layer protocols. In particular, the Hypertext Transfer Protocol (HTTP), which provides the transfer service for Web client/server interaction, can operate on top of TLS. Three higher-layer protocols are defined as part of TLS: the Handshake Protocol, the Change Cipher Spec Protocol, and the Alert Protocol. These TLS-specific protocols are used in the management of TLS exchanges and are examined later in this section.

Two important TLS concepts are the TLS session and the TLS connection, which are defined in the specification as follows:

### Visual source notes

The TLS stack diagram positions handshake, record, and application protocols over TCP/IP.

[Original PDF p. 1165 — asset-p1165-01 no Drive](https://drive.google.com/file/d/1LzusChfBYYq-ZNH9LDlEnHmYeNcMbJ6l/view?usp=drivesdk) `Imagens/computer-security/asset-p1165-01.png` · [Original PDF p. 1165 — check-p1165 no Drive](https://drive.google.com/file/d/1SMFFK9IjhZJCZ55yj1GEPQShHFmUZaG3/view?usp=drivesdk) `Imagens/computer-security/check-p1165.png`

<!-- PDF_PAGE: 1166 -->

# PDF p. 1166

- Connection: A connection is a transport (in the OSI layering model definition) that provides a suitable type of service. For TLS, such connections are peer-to-peer relationships. The connections are transient. Every connection is associated with one session.
- Session: A TLS session is an association between a client and a server. Sessions are created by the Handshake Protocol. Sessions define a set of cryptographic security parameters, which can be shared among multiple connections. Sessions are used to avoid the expensive negotiation of new security parameters for each connection.

Between any pair of parties (applications such as HTTP on client and server), there may be multiple secure connections. In theory, there may also be multiple simultaneous sessions between parties, but this feature is not used in practice.

<!-- PDF_PAGE: 1167 -->

# PDF p. 1167

## TLS Protocols

## Record Protocol

The SSL Record Protocol provides two services for SSL connections:

- Confidentiality: The Handshake Protocol defines a shared secret key that is used for symmetric encryption of SSL payloads.
- Message integrity: The Handshake Protocol also defines a shared secret key that is used to form a message authentication code (MAC).

Figure 22.5 indicates the overall operation of the SSL Record Protocol. The first step is fragmentation. Each upper-layer message is fragmented into blocks of 2 14  bytes (16,384 bytes) or less. Next, compression is optionally applied. The next step in processing is to compute a message authentication code over the compressed data. Next, the compressed message plus the MAC are encrypted using symmetric encryption.

Figure 22.5 TLS Record Protocol Operation



The operation involves the following six components mentioned in the diagram from top to bottom as follows: application data, fragment, compress, add M A

### Visual source notes

The original TLS record diagram shows the transformation and header sequence for the configuration described in the chapter.

[Original PDF p. 1167 — asset-p1167-01 no Drive](https://drive.google.com/file/d/1tXETlUedSnEsQ7-dl7mrxt5stANQDGY0/view?usp=drivesdk) `Imagens/computer-security/asset-p1167-01.png` · [Original PDF p. 1167 — check-p1167 no Drive](https://drive.google.com/file/d/1j9VMYWSKDRfKgp3yue-jJVqG1iyGoflM/view?usp=drivesdk) `Imagens/computer-security/check-p1167.png`

<!-- PDF_PAGE: 1168 -->

# PDF p. 1168

C, encrypt, and prepend T L S record header. Initially, the application data is divided into equal-length fragments. Each fragment is compressed, and an M A C is added to the end of each compressed fragment. This new sequence is encrypted, and the T L S record header is prepended to it.

The final step of SSL Record Protocol processing is to prepend a header, which includes version and length fields.

The content types that have been defined are change\_cipher\_spec, alert, handshake, and application\_data. The first three are the TLS-specific protocols discussed next. Note that no distinction is made among the various applications (e.g., HTTP) that might use TLS; the content of the data created by such applications is opaque to TLS.

The Record Protocol then transmits the resulting unit in a TCP segment. Received data are decrypted, verified, decompressed, and reassembled, then delivered to higher-level users.

## Change Cipher Spec Protocol

The Change Cipher Spec Protocol is one of the four TLS-specific protocols that use the TLS Record Protocol, and it is the simplest. This protocol consists of a single message, which consists of a single byte with the value 1. The sole purpose of this message is to cause the pending state to be copied into the current state, which updates the cipher suite to be used on this connection.

## Alert Protocol

The Alert Protocol is used to convey TLS-related alerts to the peer entity. As with other applications that use TLS, alert messages are compressed and encrypted as specified by the current state.

Each message in this protocol consists of two bytes. The first byte takes the value warning(1) or fatal(2) to convey the severity of the message. If the level is fatal, TLS immediately terminates the connection. Other connections on the same session may continue, but no new connections on this session may be established. The second byte contains a code that indicates the specific alert.

<!-- PDF_PAGE: 1169 -->

# PDF p. 1169

An example of a fatal alert is an incorrect MAC. An example of a nonfatal alert is a close\_notify message, which notifies the recipient that the sender will not send any more messages on this connection.

## Handshake Protocol

The most complex part of TLS is the Handshake Protocol. This protocol allows the server and client to authenticate each other and to negotiate an encryption and MAC algorithm and cryptographic keys to be used to protect data sent in an TLS record. The Handshake Protocol is used before any application data are transmitted.

The Handshake Protocol consists of a series of messages exchanged by client and server. Figure 22.6 shows the initial exchange needed to establish a logical connection between client and server. The exchange can be viewed as having four phases.

<!-- PDF_PAGE: 1170 -->

# PDF p. 1170

Figure 22.6 Handshake Protocol Action




Phase 1 is used to initiate a logical connection and to establish the security
capabilities that will be associated with it. The exchange is initiated by the
client, which sends a client_hello message with the following parameters:



                                 Page 1170 of 1641

### Visual source notes

The source shows the message phases of the illustrated TLS handshake version.

[Original PDF p. 1170 — asset-p1170-01 no Drive](https://drive.google.com/file/d/1fhSybd4DKZwW5ulCD6yU601svjOdEum1/view?usp=drivesdk) `Imagens/computer-security/asset-p1170-01.png` · [Original PDF p. 1170 — check-p1170 no Drive](https://drive.google.com/file/d/1pruiV6kh_x42u7fC-rZpwWQRoPSLpUnQ/view?usp=drivesdk) `Imagens/computer-security/check-p1170.png`

<!-- PDF_PAGE: 1171 -->

# PDF p. 1171

•   Version: The highest TLS version understood by the client.
         •   Random: A client-generated random structure, consisting of a 32-
             bit timestamp and 28 bytes generated by a secure random number
             generator. These values are used during key exchange to prevent
             replay attacks.
         •   Session ID: A variable-length session identifier. A nonzero value
             indicates that the client wishes to update the parameters of an
             existing connection or create a new connection on this session. A
             zero value indicates that the client wishes to establish a new
             connection on a new session.
         •   CipherSuite: This is a list that contains the combinations of
             cryptographic algorithms supported by the client, in decreasing
             order of preference. Each element of the list (each cipher suite)
             defines both a key exchange algorithm and a CipherSpec.
         •   Compression method: This is a list of the compression methods
             the client supports.
After sending the client_hello message, the client waits for the server_hello
message, which contains the same parameters as the client_hello message.

The details of phase 2 depend on the underlying public-key encryption scheme
that is used. In some cases, the server passes a certificate to the client, possibly
additional key information, and a request for a certificate from the client.

The final message in phase 2, and one that is always required, is the
server_done message, which is sent by the server to indicate the end of the
server hello and associated messages. After sending this message, the server
will wait for a client response.

In phase 3, upon receipt of the server_done message, the client should verify
that the server provided a valid certificate if required and check that the
server_hello parameters are acceptable. If all is satisfactory, the client sends



                                 Page 1171 of 1641

[Original PDF p. 1171 — check-p1171 no Drive](https://drive.google.com/file/d/1E1Jh4w3lhmuoKuOXQ0jxmxJMo22ze4YB/view?usp=drivesdk) `Imagens/computer-security/check-p1171.png`

<!-- PDF_PAGE: 1172 -->

# PDF p. 1172

one or more messages back to the server, depending on the underlying public-
key scheme.

Phase 4 completes the setting up of a secure connection. The client sends a
change_cipher_spec message and copies the pending CipherSpec into the
current CipherSpec. Note this message is not considered part of the Handshake
Protocol but is sent using the Change Cipher Spec Protocol. The client then
immediately sends the finished message under the new algorithms, keys, and
secrets. The finished message verifies that the key exchange and
authentication processes were successful.

In response to these two messages, the server sends its own
change_cipher_spec message, transfers the pending to the current CipherSpec,
and sends its finished message. At this point, the handshake is complete, and
the client and server may begin to exchange application layer data.

Heartbeat Protocol

In the context of computer networks, a heartbeat is a periodic signal generated
by hardware or software to indicate normal operation or to synchronize other
parts of a system. A Heartbeat Protocol is typically used to monitor the
availability of a protocol entity. In the specific case of SSL/TLS, a Heartbeat
protocol was defined in 2012 in RFC 6520 (Transport Layer Security (TLS)
and Datagram Transport Layer Security (DTLS) Heartbeat Extension, 2012),
with updates in RFC 8447.

The Heartbeat Protocol runs on the top of the TLS Record Protocol and
consists of two message types: heartbeat_request and heartbeat_response. The
use of the Heartbeat Protocol is established during Phase 1 of the Handshake
Protocol (see Figure 22.6). Each peer indicates whether it supports heartbeats.
If heartbeats are supported, the peer indicates whether it is willing to receive
heartbeat_request messages and respond with heartbeat_response messages or
only willing to send heartbeat_request messages.



                                Page 1172 of 1641

[Original PDF p. 1172 — check-p1172 no Drive](https://drive.google.com/file/d/1XkAUbthVzfECbKMcIdrdUhrzF3pJcyRs/view?usp=drivesdk) `Imagens/computer-security/check-p1172.png`

<!-- PDF_PAGE: 1173 -->

# PDF p. 1173

A heartbeat\_request message can be sent at any time. Whenever a request message is received, it should be answered promptly with a corresponding heartbeat\_response message. The heartbeat\_request message includes payload length, payload, and padding fields. The payload is a random content between 16 bytes and 64 Kbytes in length. The corresponding heartbeat\_response message must include an exact copy of the received payload. The padding is also a random content. The padding enables the sender to perform a path maximum transfer unit (MTU) discovery operation by sending requests with increasing padding until there is no answer anymore because one of the hosts on the path cannot handle the message.

The heartbeat serves two purposes. First, it assures the sender that the recipient is still alive even though there may not have been any activity over the underlying TCP connection for a while. Second, the heartbeat generates activity across the connection during idle periods, which avoids closure by a firewall that does not tolerate idle connections.

The requirement for the exchange of a payload was designed into the Heartbeat Protocol to support its use in a connectionless version of TLS known as DTLS. Because a connectionless service is subject to packet loss, the payload enables the requestor to match response messages to request messages. For simplicity, the same version of the Heartbeat Protocol is used with both TLS and DTLS. Thus, the payload is required for both TLS and DTLS.

<!-- PDF_PAGE: 1174 -->

# PDF p. 1174

## TLS vulnerability classes and defensive maintenance

Use supported TLS settings, patch affected implementations, validate certificates, and follow incident response guidance for affected secrets. Use safe configuration checks and authorized service health tests.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 1175 -->

# PDF p. 1175

## TLS vulnerability classes and defensive maintenance

Use supported TLS settings, patch affected implementations, validate certificates, and follow incident response guidance for affected secrets. Use safe configuration checks and authorized service health tests.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 1176 -->

# PDF p. 1176

## TLS vulnerability classes and defensive maintenance

Use supported TLS settings, patch affected implementations, validate certificates, and follow incident response guidance for affected secrets. Use safe configuration checks and authorized service health tests.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 1177 -->

# PDF p. 1177

## TLS vulnerability classes and defensive maintenance

Use supported TLS settings, patch affected implementations, validate certificates, and follow incident response guidance for affected secrets. Use safe configuration checks and authorized service health tests.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 1178 -->

# PDF p. 1178

## TLS vulnerability classes and defensive maintenance

Use supported TLS settings, patch affected implementations, validate certificates, and follow incident response guidance for affected secrets. Use safe configuration checks and authorized service health tests.

> Defensive reference note for this physical page.

<!-- PDF_PAGE: 1179 -->

# PDF p. 1179

## 22.4 HTTPS

HTTPS (HTTP over SSL) refers to the combination of HTTP and SSL to implement secure communication between a Web browser and a Web server. The HTTPS capability is built into all modern Web browsers. Its use depends on the Web server supporting HTTPS communication.

The principal difference seen by a user of a Web browser is that URL (uniform resource locator) addresses begin with https:// rather than http://. A normal HTTP connection uses port 80. If HTTPS is specified, port 443 is used, which invokes SSL.

When HTTPS is used, the following elements of the communication are encrypted:

- URL of the requested document
- Contents of the document
- Contents of browser forms (filled in by browser user)
- Cookies sent from browser to server and from server to browser
- Contents of HTTP header

HTTPS is documented in RFC 2818 ( HTTP Over TLS , 2000). There is no fundamental change in using HTTP over either SSL or TLS, and both implementations are referred to as HTTPS.

<!-- PDF_PAGE: 1180 -->

# PDF p. 1180

## Connection Initiation

For HTTPS, the agent acting as the HTTP client also acts as the TLS client. The client initiates a connection to the server on the appropriate port then sends the TLS ClientHello to begin the TLS handshake. When the TLS handshake has finished, the client may then initiate the first HTTP request. All HTTP data is to be sent as TLS application data. Normal HTTP behavior, including retained connections, should be followed.

We need to be clear that there are three levels of awareness of a connection in HTTPS. At the HTTP level, an HTTP client requests a connection to an HTTP server by sending a connection request to the next lowest layer. Typically, the next lowest layer is TCP, but it also may be TLS/SSL. At the level of TLS, a session is established between a TLS client and a TLS server. This session can support one or more connections at any time. As we have seen, a TLS request to establish a connection begins with the establishment of a TCP connection between the TCP entity on the client side and the TCP entity on the server side.

<!-- PDF_PAGE: 1181 -->

# PDF p. 1181

## Connection Closure

An HTTP client or server can indicate the closing of a connection by including the following line in an HTTP record: Connection: close. This indicates that the connection will be closed after this record is delivered.

The closure of an HTTPS connection requires that TLS close the connection with the peer TLS entity on the remote side, which will involve closing the underlying TCP connection. At the TLS level, the proper way to close a connection is for each side to use the TLS alert protocol to send a close\_notify alert. TLS implementations must initiate an exchange of closure alerts before closing a connection. A TLS implementation may, after sending a closure alert, close the connection without waiting for the peer to send its closure alert, generating an 'incomplete close.' Note an implementation that does this may choose to reuse the session. This should only be done when the application knows (typically through detecting HTTP message boundaries) that it has received all the message data that it cares about.

HTTP clients also must be able to cope with a situation in which the underlying TCP connection is terminated without a prior close\_notify alert and without a Connection: close indicator. Such a situation could be due to a programming error on the server or a communication error that causes the TCP connection to drop. However, the unannounced TCP closure could be evidence of some sort of attack. So the HTTPS client should issue some sort of security warning when this occurs.

<!-- PDF_PAGE: 1182 -->

# PDF p. 1182

## 22.5 IPv4 and IPv6 Security

## IP Security Overview

The Internet community has developed application-specific security mechanisms in a number of areas, including electronic mail (S/MIME), client/server (Kerberos), Web access (SSL), and others. However, users have some security concerns that cut across protocol layers. For example, an enterprise can run a secure, private TCP/IP network by disallowing links to untrusted sites, encrypting packets that leave the premises, and authenticating packets that enter the premises. By implementing security at the IP level, an organization can ensure secure networking not only for applications that have security mechanisms but also for the many security-ignorant applications.

In response to these issues, the Internet Architecture Board (IAB) included authentication and encryption as necessary security features in the nextgeneration IP, which has been issued as IPv6. Fortunately, these security capabilities, known as IPsec , were designed to be usable both with the current IPv4 and the future IPv6. This means that vendors can begin offering these features now, and many vendors do now have some IPsec capability in their products.

IP-level security with IPsec encompasses three functional areas: authentication, confidentiality, and key management. The authentication mechanism assures that a received packet was, in fact, transmitted by the party identified as the source in the packet header. In addition, this mechanism assures that the packet has not been altered in transit. The confidentiality facility enables communicating nodes to encrypt messages to prevent eavesdropping by third parties. The key management facility is concerned with the secure exchange of keys. The current version of IPsec, known as IPsecv3, encompasses authentication and confidentiality. Key management is provided by the Internet Key Exchange standard, IKEv2.

<!-- PDF_PAGE: 1183 -->

# PDF p. 1183

We begin this section with an overview of IP security (IPsec) and an introduction to the IPsec architecture. We then look at some of the technical details. Appendix F reviews Internet protocols.

## Applications of IPsec

IPsec provides the capability to secure communications across a LAN, across private and public WANs, and across the Internet. Examples of its use include the following:

- Secure branch office connectivity over the Internet: A company can build a secure virtual private network over the Internet or over a public WAN. This enables a business to rely heavily on the Internet and reduce its need for private networks, saving costs and network management overhead.
- Secure remote access over the Internet: An end user whose system is equipped with IP security protocols can make a local call to an Internet service provider and gain secure access to a company network. This reduces the cost of toll charges for traveling employees and telecommuters.
- Establishing extranet and intranet connectivity with partners: IPsec can be used to secure communication with other organizations, ensuring authentication and confidentiality and providing a key exchange mechanism.
- Enhancing electronic commerce security: Even though some Web and electronic commerce applications have built-in security protocols, the use of IPsec enhances that security.

The principal feature of IPsec that enables it to support these varied applications is that it can encrypt and/or authenticate all traffic at the IP level. Thus, all distributed applications, including remote logon, client/server, email, file transfer, Web access, and so on, can be secured. Figure 9.3 is a typical scenario of IPsec usage.

<!-- PDF_PAGE: 1184 -->

# PDF p. 1184

## Benefits of IPsec

The benefits of IPsec include the following:

- When IPsec is implemented in a firewall or router, it provides strong security that can be applied to all traffic crossing the perimeter. Traffic within a company or workgroup does not incur the overhead of security-related processing.
- IPsec in a firewall is resistant to bypass if all traffic from the outside must use IP and the firewall is the only means of entrance from the Internet into the organization.
- IPsec is below the transport layer (TCP, UDP) and so is transparent to applications. There is no need to change software on a user or server system when IPsec is implemented in the firewall or router. Even if IPsec is implemented in end systems, upperlayer software, including applications, is not affected.
- IPsec can be transparent to end users. There is no need to train users on security mechanisms, issue keying material on a per-user basis or revoke keying material when users leave the organization.
- IPsec can provide security for individual users if needed. This is useful for off-site workers and for setting up a secure virtual subnetwork within an organization for sensitive applications.

## Routing Applications

In addition to supporting end users and protecting premises systems and networks, IPsec can play a vital role in the routing architecture required for internetworking. [HUIT98] lists the following examples of the use of IPsec. IPsec can assure that:

- A router advertisement (a new router advertises its presence) comes from an authorized router.

<!-- PDF_PAGE: 1185 -->

# PDF p. 1185

- A neighbor advertisement (a router seeks to establish or maintain a neighbor relationship with a router in another routing domain) comes from an authorized router.
- A redirect message comes from the router to which the initial packet was sent.
- A routing update is not forged.

Without such security measures, an opponent can disrupt communications or divert some traffic. Routing protocols such as Open Shortest Path First (OSPF) should be run on top of security associations between routers that are defined by IPsec.

<!-- PDF_PAGE: 1186 -->

# PDF p. 1186

## The Scope of IPsec

IPsec provides two main functions: a combined authentication/encryption function called Encapsulating Security Payload (ESP) and a key exchange function. For virtual private networks, both authentication and encryption are generally desired because it is important both to (1) assure that unauthorized users do not penetrate the virtual private network and (2) assure that eavesdroppers on the Internet cannot read messages sent over the virtual private network. There is also an authentication-only function, implemented using an Authentication Header (AH). Because message authentication is provided by ESP, the use of AH is deprecated. It is included in IPsecv3 for backward compatibility but should not be used in new applications. We do not discuss AH in this chapter.

The key exchange function allows for manual exchange of keys as well as an automated scheme.

The IPsec specification is quite complex and covers numerous documents. The most important of these are:

- RFC 4301 ( Security Architecture for the Internet Protocol , 2005)
- RFC 4302 ( IP Authentication Header , 2005)
- RFC 4303 ( IP Encapsulating Security Payload (ESP) , 2005)
- RFC 4306 ( Internet Key Exchange (IKEv2) Protocol , 2005)

In this section, we provide an overview of some of the most important elements of IPsec.

<!-- PDF_PAGE: 1187 -->

# PDF p. 1187

## Security Associations

A key concept that appears in both the authentication and confidentiality mechanisms for IP is the security association (SA). An association is a oneway relationship between a sender and a receiver that affords security services to the traffic carried on it. If a peer relationship is needed for two-way secure exchange, then two security associations are required. Security services are afforded to an SA for the use of ESP.

An SA is uniquely identified by three parameters:

- Security parameter index (SPI): A bit string assigned to this SA and having local significance only. The SPI is carried in an ESP header to enable the receiving system to select the SA under which a received packet will be processed.
- IP destination address: This is the address of the destination endpoint of the SA, which may be an end-user system or a network system such as a firewall or router.
- Protocol identifier: This field in the outer IP header indicates whether the association is an AH or ESP security association.

Hence, in any IP packet, the security association is uniquely identified by the Destination Address in the IPv4 or IPv6 header and the SPI in the enclosed extension header (AH or ESP).

An IPsec implementation includes a security association database that defines the parameters associated with each SA. An SA is characterized by the following parameters:

- Sequence number counter: A 32-bit value used to generate the Sequence Number field in AH or ESP headers.
- Sequence counter overflow: A flag indicating whether overflow of the sequence number counter should generate an auditable event and prevent further transmission of packets on this SA.

<!-- PDF_PAGE: 1188 -->

# PDF p. 1188

- Antireplay window: Used to determine whether an inbound AH or ESP packet is a replay by defining a sliding window within which the sequence number must fall.
- AH information: Authentication algorithm, keys, key lifetimes, and related parameters being used with AH.
- ESP information: Encryption and authentication algorithm, keys, initialization values, key lifetimes, and related parameters being used with ESP.
- Lifetime of this security association: A time interval or byte count after which an SA must be replaced with a new SA (and new SPI) or terminated plus an indication of which of these actions should occur.
- IPsec protocol mode: Tunnel, transport, or wildcard (required for all implementations). These modes will be discussed later in this section.
- Path MTU: Any observed path maximum transmission unit (maximum size of a packet that can be transmitted without fragmentation) and aging variables (required for all implementations).

The key management mechanism that is used to distribute keys is coupled to the authentication and privacy mechanisms only by way of the security parameters index. Hence, authentication and privacy have been specified independent of any specific key management mechanism.

<!-- PDF_PAGE: 1189 -->

# PDF p. 1189

## Encapsulating Security Payload

The Encapsulating Security Payload (ESP) provides confidentiality services, including confidentiality of message contents and limited traffic flow confidentiality. As an optional feature, ESP can also provide an authentication service.

Figure 22.8 shows the format of an ESP packet. It contains the following fields:

- Security Parameters Index (32 bits): Identifies a security association.
- Sequence Number (32 bits): A monotonically increasing counter value.
- Payload Data (variable): This is a transport-level segment (transport mode) or IP packet (tunnel mode) that is protected by encryption.
- Padding (0-255 bytes): May be required if the encryption algorithm requires the plaintext to be a multiple of some number of octets.
- Pad Length (8 bits): Indicates the number of pad bytes immediately preceding this field.
- Next Header (8 bits): Identifies the type of data contained in the Payload Data field by identifying the first header in that payload (e.g., an extension header in IPv6, or an upper-layer protocol such as TCP).
- Integrity Check Value (variable): A variable-length field (must be an integral number of 32-bit words) that contains the integrity check value computed over the ESP packet minus the Authentication Data field.

<!-- PDF_PAGE: 1190 -->

# PDF p. 1190

Figure 22.8 IPsec ESP Format

31



### Visual source notes

The IPsec ESP header and trailer diagram marks fields and distinguishes confidentiality from authentication coverage.

[Original PDF p. 1190 — asset-p1190-01 no Drive](https://drive.google.com/file/d/1ZOS7aODuzpf9SA4rvx4RDuUFwuNejHve/view?usp=drivesdk) `Imagens/computer-security/asset-p1190-01.png` · [Original PDF p. 1190 — check-p1190 no Drive](https://drive.google.com/file/d/1rBFerbyBG4GwRAZIdkMqFq_-8G6SHwpT/view?usp=drivesdk) `Imagens/computer-security/check-p1190.png`

<!-- PDF_PAGE: 1191 -->

# PDF p. 1191

Transport and Tunnel Modes
ESP supports two modes of use: transport and tunnel modes. We begin this
section with a brief overview.

Transport Mode
Transport mode provides protection primarily for upper-layer protocols. That
is, transport mode protection extends to the payload of an IP packet. Examples
include a TCP or UDP segment, both of which operate directly above IP in a
host protocol stack. Typically, transport mode is used for end-to-end
communication between two hosts (e.g., a client and a server, or two
workstations). When a host runs ESP over IPv4, the payload is the data that
normally follow the IP header. For IPv6, the payload is the data that normally
follow both the IP header and any IPv6 extension headers that are present with
the possible exception of the destination options header, which may be
included in the protection.

ESP in transport mode encrypts and optionally authenticates the IP payload
but not the IP header.

Tunnel Mode
Tunnel mode provides protection to the entire IP packet. To achieve this, after
the ESP fields are added to the IP packet, the entire packet plus security fields
are treated as the payload of new outer IP packet with a new outer IP header.
The entire original inner packet travels through a tunnel from one point of an
IP network to another; no routers along the way are able to examine the inner
IP header. Because the original packet is encapsulated, the new, larger packet
may have totally different source and destination addresses, adding to the
security. Tunnel mode is used when one or both ends of a security association
are a security gateway, such as a firewall or router that implements IPsec.
With tunnel mode, a number of hosts on networks behind firewalls may
engage in secure communications without implementing IPsec. The
unprotected packets generated by such hosts are tunneled through external


                                Page 1191 of 1641

[Original PDF p. 1191 — check-p1191 no Drive](https://drive.google.com/file/d/1P9QJz-f7KnINodH3vDLQQm_FDqyvOx3j/view?usp=drivesdk) `Imagens/computer-security/check-p1191.png`

<!-- PDF_PAGE: 1192 -->

# PDF p. 1192

networks by tunnel mode SAs set up by the IPsec software in the firewall or
secure router at the boundary of the local network.

Here is an example of how tunnel mode IPsec operates. Host A on a network
generates an IP packet with the destination address of host B on another
network, similar to that shown in Figure 9.3. This packet is routed from the
originating host to a firewall or secure router at the boundary of A’s network.
The firewall filters all outgoing packets to determine the need for IPsec
processing. If this packet from A to B requires IPsec, the firewall performs
IPsec processing and encapsulates the packet with an outer IP header. The
source IP address of this outer IP packet is this firewall, and the destination
address may be a firewall that forms the boundary to B’s local network. This
packet is now routed to B’s firewall with intermediate routers examining only
the outer IP header. At B’s firewall, the outer IP header is stripped off, and the
inner packet is delivered to B.

ESP in tunnel mode encrypts and optionally authenticates the entire inner
IP packet, including the inner IP header.




                                 Page 1192 of 1641

[Original PDF p. 1192 — check-p1192 no Drive](https://drive.google.com/file/d/14O79_GN6mHxPk35TrlpCBNcqjT9HPM4F/view?usp=drivesdk) `Imagens/computer-security/check-p1192.png`

<!-- PDF_PAGE: 1193 -->

# PDF p. 1193

22.6 Key Terms, Review
Questions, and Problems
Key Terms
administrative management domain (ADMD)
Domain Name System (DNS)
DomainKeys Identified Mail (DKIM)
Encapsulating Security Payload (ESP)
HTTPS (HTTP over SSL)
IPsec
Multipurpose Internet Mail Extension (MIME)
radix-64
Secure Sockets Layer (SSL)
S/MIME
Transport Layer Security (TLS)
transport mode
tunnel mode




                          Page 1193 of 1641

[Original PDF p. 1193 — check-p1193 no Drive](https://drive.google.com/file/d/1B2Gy_W8iqYjRSkKbB-tCqAORYUB2UUzl/view?usp=drivesdk) `Imagens/computer-security/check-p1193.png`

<!-- PDF_PAGE: 1194 -->

# PDF p. 1194

## Review Questions

- 22.1 List four functions supported by S/MIME.
- 22.2 What is radix-64 conversion?
- 22.3 Why is radix-64 conversion useful for an e-mail application?
- 22.4 What is DKIM?
- 22.5 What protocols comprise SSL?
- 22.6 What is the difference between an SSL connection and an SSL session?
- 22.7 What services are provided by the SSL Record Protocol?
- 22.8 What is the purpose of HTTPS?
- 22.9 What services are provided by IPsec?
- 22.10 What is an IPsec security association?
- 22.11 What are the two ways of providing authentication in IPsec?

<!-- PDF_PAGE: 1195 -->

# PDF p. 1195

## Problems

- 22.1 In SSL and TLS, why is there a separate Change Cipher Spec Protocol rather than including a change\_cipher\_spec message in the Handshake Protocol?
- 22.2 Consider the following threats to Web security and describe how each is countered by a particular feature of SSL:
- a. Man-in-the-middle attack: An attacker interposes during key exchange, acting as the client to the server and as the server to the client.
- b. Password sniffing: Passwords in HTTP or other application traffic are eavesdropped.
- c. IP spoofing: Uses forged IP addresses to fool a host into accepting bogus data.
- d. IP hijacking: An active, authenticated connection between two hosts is disrupted, and the attacker takes the place of one of the hosts. e. SYN flooding: An attacker sends TCP SYN messages to request a connection but does not respond to the final message to establish the connection fully. The attacked TCP module typically leaves the 'halfopen connection' around for a few minutes. Repeated SYN messages can clog the TCP module.
- 22.3 Based on what you have learned in this chapter, is it possible in SSL for the receiver to reorder SSL record blocks that arrive out of order? If so, explain how it can be done. If not, why not?
- 22.4 A replay attack is one in which an attacker obtains a copy of an authenticated packet and later transmits it to the intended destination. The receipt of duplicate, authenticated IP packets may disrupt service in some way or may have some other undesired consequence. The Sequence Number field in the IPsec authentication header is designed to thwart such attacks. Because IP is a connectionless, unreliable service, the protocol does not guarantee that packets will be delivered in order and does not guarantee that all packets will be delivered. Therefore, the IPsec authentication document dictates that the receiver should implement a window of size W with a default of The right edge of the window represents the highest sequence number, N , so far received for a valid packet. For any packet with a sequence number in the range from to N that has been correctly received (i.e., properly authenticated), the corresponding slot in the window is marked (see Figure 22.9). Deduce from the figure how processing proceeds when a packet is received and explain how this counters the replay attack.

<!-- PDF_PAGE: 1196 -->

# PDF p. 1196

Figure 22.9 Antireplay Mechanism




The diagram consists of a sequence of slots aligned in a row. A fixed window of
size W extends between the slots from N minus W position to N plus 1 position
of the sequence. Note that the window advances if the valid packet to the right is
received. The slots of the sequence are only marked if the corresponding valid
packet has been received, and the slots remain unmarked if the valid packet has
not yet been received.

   22.5 IPsec ESP can be used in two different modes of operation. In
   the first mode, ESP is used to encrypt and optionally authenticate the
   data carried by IP (e.g., a TCP segment). For this mode using IPv4,
   the ESP header is inserted into the IP packet immediately prior to the
   transport-layer header (e.g., TCP, UDP, ICMP) and an ESP trailer
   (Padding, Pad Length, and Next Header fields) is placed after the IP
   packet; if authentication is selected, the ESP Authentication Data
   field is added after the ESP trailer. The entire transport-level segment
   plus the ESP trailer are encrypted. Authentication covers all of the
   ciphertext plus the ESP header. In the second mode, ESP is used to
   encrypt an entire IP packet. For this mode, the ESP header is prefixed
   to the packet, and then the packet plus the ESP trailer are encrypted.
   This method can be used to counter traffic analysis. Because the IP
   header contains the destination address and possibly source routing
   directives and hop-by-hop option information, it is not possible
   simply to transmit the encrypted IP packet prefixed by the ESP
   header. Intermediate routers would be unable to process such a

                                Page 1196 of 1641

### Visual source notes

The replay-defense example checks a received sequence number against a sliding window.

[Original PDF p. 1196 — asset-p1196-01 no Drive](https://drive.google.com/file/d/1LkwEl7XwRjhWR16LiMG_HOuf6TI2LUGl/view?usp=drivesdk) `Imagens/computer-security/asset-p1196-01.png` · [Original PDF p. 1196 — check-p1196 no Drive](https://drive.google.com/file/d/1fzq9ck6LT9v1coxRlOJs6NjAXjxN6DwI/view?usp=drivesdk) `Imagens/computer-security/check-p1196.png`

<!-- PDF_PAGE: 1197 -->

# PDF p. 1197

packet. Therefore, it is necessary to encapsulate the entire block (ESP
header plus ciphertext plus authentication data if present) with a
new IP header that will contain sufficient information for routing.
Suggest applications for the two modes.
22.6 Consider radix-64 conversion as a form of encryption. In this
case, there is no key. But suppose that an opponent knew only that
some form of substitution algorithm was being used to encrypt
English text and did not guess that it was R64. How effective would
this algorithm be against cryptanalysis?
22.7 An alternative to the radix-64 conversion in S/MIME is the
quoted-printable transfer encoding. The first two encoding rules are
as follows:
     1. General 8-bit representation: This rule is to be used when
     none of the other rules apply. Any character is represented by
     an equal sign followed by a two-digit hexadecimal
     representation of the octet’s value. For example, the ASCII form
     feed, which has an 8-bit value of decimal 12, is represented
     by “=0C”“= 0C”.
     2. Literal representation: Any character in the range decimal
     33 (“!”)“!” through decimal 126 (“~”)“~”, except decimal
     61 (“=”)“=”, is represented as that ASCII character. The
     remaining rules deal with spaces and line feeds. Explain the
     differences between the intended use for the quoted-printable
     and base 64 encodings.




                          Page 1197 of 1641

[Original PDF p. 1197 — check-p1197 no Drive](https://drive.google.com/file/d/1cpPks5np593sTVvVhsHRO10UF3U53VPb/view?usp=drivesdk) `Imagens/computer-security/check-p1197.png`
