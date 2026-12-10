# The Domain Name System

<!-- PDF_PAGE: 1397 -->

# PDF p. 1397

## Appendix H: The Domain Name System

H.1 Domain Names H.2 The DNS Database H.3 DNS Operation

The Server Hierarchy Name Resolution DNS Messages

The Domain Name System (DNS) is a directory lookup service that provides a mapping between the name of a host on the Internet and its numerical address. DNS is essential to the functioning of the Internet. It is defined in RFC 1034 ( Domain names-concepts and facilities , 1987) and RFC 1035 ( Domain names-implementation and specification , 1987).

Four elements comprise the DNS:

- Domain name space: DNS uses a tree-structured name space to identify resources on the Internet.
- DNS database: Conceptually, each node and leaf in the name space tree structure names a set of information (e.g., IP address, type of resource) that is contained in a resource record (RR). The collection of all RRs is organized into a distributed database.
- Name servers: These are server programs that hold information about a portion of the domain name tree structure and the associated RRs.
- Resolvers: These are programs that extract information from name servers in response to client requests. A typical client request is for an IP address corresponding to a given domain name.

<!-- PDF_PAGE: 1398 -->

# PDF p. 1398

In the next two sections, we examine domain names and the DNS database,
respectively. We will then describe the operation of DNS, which includes a
discussion of name servers and resolvers.




                               Page 1398 of 1641

[Original PDF p. 1398 — check-p1398 no Drive](https://drive.google.com/file/d/1n_eekJA8BkT0XmDf1Xv1G9RaczAQCAcv/view?usp=drivesdk) `Imagens/computer-security/check-p1398.png`

<!-- PDF_PAGE: 1399 -->

# PDF p. 1399

## H.1 Domain Names

The IP address provides a way of uniquely identifying devices attached to the Internet. This address is interpreted as having two components: a network number that identifies a network on the Internet and a host address that identifies a unique host on that network. The practical use of IP addresses presents two problems:

1. Routers devise a path through the Internet on the basis of the network number. If each router needed to keep a single table that listed every network and the preferred path to that network, the management of the tables would be cumbersome and timeconsuming. It would be better to group the networks in such a way as to simplify the routing function.

2. The 32-bit IPv4 address is usually written as four decimal numbers corresponding to the four octets of the address. This number scheme is effective for computer processing but is not convenient for users, who can more easily remember names than numerical addresses.

These problems are addressed by the concept of domain . In general terms, a domain refers to a group of hosts that are under the administrative control of a single entity, such as a company or government agency. Domains are organized hierarchically, so a given domain may consist of a number of subordinate domains. Names are assigned to domains and reflect this hierarchical organization.

Figure H.1 shows a portion of the domain-naming tree. At the very top level

are a small number of domains that encompass the entire Internet.

Additionally, at the top level are various country codes, such as us (United States), cn (People's Republic of China), and br (Brazil). Table H.1 lists some noncountry top-level domains. Each subordinate level is named by prefixing a subordinate name to the name at the next highest level. For example:

- edu is the domain of college-level U.S. educational institutions

<!-- PDF_PAGE: 1400 -->

# PDF p. 1400

- mit.edu is the domain for MIT (Massachusetts Institute of Technology)
- csail.mit.edu is the domain for the MIT Computer Science and Artificial Intelligence Laboratory

Figure H.1 Portion of Internet Domain Tree



The root node branches to the following domains written in the blocks from left to right as follows: c o m, m i l, e d u, g o v, n e t, o r g, u s, c n, b r, and so on. Each domain then branches to different company or organization names, for example, c o m branches to i b m and apple, e d u branches to m i t, g o v branches to treas, n e t branches to shore, o r g branches to i e e e and a c m. Further, each company or organization name branches to more specific individual, departmental, or topic names, for example, i b m branches to Raleigh which further branches to i t s o, apple branches to info, m i t branches to c sail and l c s.

Table H.1 Top-Level Internet Domains

| Domain   | Contents                                                                                     |
|----------|----------------------------------------------------------------------------------------------|
| com      | Commercial organizations                                                                     |
| edu      | Educational institutions                                                                     |
| gov      | U.S. federal, state, and local government agencies                                           |
| mil      | U.S. military                                                                                |
| net      | Network support centers, Internet service providers, and other network-related organizations |
| org      | Nonprofit organizations                                                                      |

### Visual source notes

The DNS tree illustrates top-level domains and the hierarchy under organizational domains.

[Original PDF p. 1400 — asset-p1400-01 no Drive](https://drive.google.com/file/d/1_aR5XzFhtYrVcCeaMKQE4-zCocLLACVr/view?usp=drivesdk) `Imagens/computer-security/asset-p1400-01.png` · [Original PDF p. 1400 — check-p1400 no Drive](https://drive.google.com/file/d/1JlNSwcwPU-9ddvQN3PUFTd4a4jGR0Gi8/view?usp=drivesdk) `Imagens/computer-security/check-p1400.png`

<!-- PDF_PAGE: 1401 -->

# PDF p. 1401

| us           | U.S. state and local government agencies, schools, libraries, and museums                                              |
|--------------|------------------------------------------------------------------------------------------------------------------------|
| country code | ISO standard 2-letter identifier for country-specific domains (e.g., au, ca, and uk)                                   |
| biz          | Dedicated exclusively for private businesses                                                                           |
| info         | Unrestricted use                                                                                                       |
| name         | Individuals, for e-mail addresses and personalized domain names                                                        |
| museum       | restricted to museums, museum organizations, and individual members of the museum profession                           |
| coop         | Member-owned cooperative organizations, such as credit unions                                                          |
| aero         | Aviation community                                                                                                     |
| pro          | Medical, legal, and accounting professions                                                                             |
| arpa         | Address and routing parameter area; used for technical infrastructure purposes, such as reverse domain name resolution |
| int          | International organizations                                                                                            |

Scroll right to view entire table

As you move down the naming tree, you eventually get to leaf nodes that identify specific hosts on the Internet. These hosts are assigned Internet addresses. Domain names are assigned hierarchically in such a way that every domain name is unique. At a top level, the creation of new top-level names and the assignment of names and addresses are administered by the Internet Corporation for Assigned Names and Numbers (ICANN). The actual assignment of addresses is delegated down the hierarchy. Thus, the mil domain is assigned a large group of addresses. The U.S. Department of Defense (DoD) then allocates portions of this address space to various DoD organizations for eventual assignment to hosts.

For example, the main host at MIT, with a domain name of mit.edu, has the IP address 23.77.46.250. The subordinate domain csail.mit.edu has the IP address 128.30.2.109. 100

<!-- PDF_PAGE: 1402 -->

# PDF p. 1402

Page 1402 of 1641

[Original PDF p. 1402 — check-p1402 no Drive](https://drive.google.com/file/d/1pQ7RGcTku0pOVtFCsoRpClrQrw--mUfY/view?usp=drivesdk) `Imagens/computer-security/check-p1402.png`

<!-- PDF_PAGE: 1403 -->

# PDF p. 1403

## H.2 The DNS Database

DNS is based on a hierarchical database containing resource records (RRs) that include the name, IP address, and other information about hosts. The key features of the database are as follows:

- Variable-depth hierarchy for names: DNS allows essentially unlimited levels and uses the period (.) as the level delimiter in printed names, as described earlier
- Distributed database: The database resides in DNS servers scattered throughout the Internet and private intranets
- Distribution controlled by the database: The DNS database is divided into thousands of separately managed zones, which are managed by separate administrators. The database software controls distribution and update of records

Using this database, DNS servers provide a name-to-address directory service for network applications that need to locate specific servers. For example, every time an e-mail message is sent or a webpage is accessed, there must be a DNS name lookup to determine the IP address of the e-mail server or Web server.

Figure H.2 shows the structure of a RR. It consists of the following elements:

- Domain Name: Although the syntax of domain names in messages, described subsequently, is precisely defined, the form of the domain name in a RR is described in general terms. In essence, the domain name in a RR must correspond to the human-readable form, which consists of a series of labels of alphanumeric

<!-- PDF_PAGE: 1404 -->

# PDF p. 1404

- characters or hyphens, with each pair of labels separated by a period
- Type: Identifies the type of resource in this RR. The various types are listed in Table H.2
- Class: Identifies the protocol family. The only commonly used value is IN, for the Internet
- Time to Live: Typically, when a RR is retrieved from a name server, the retriever will cache the RR so it need not query the name server repeatedly. This field specifies the time interval that the RR may be cached before the source of the information should again be consulted. A zero value is interpreted to mean that the RR can only be used for the transaction in progress and should not be cached
- Rdata Field Length: Length of the Rdata field in octets
- Rdata: A variable length string of octets that describes the resource. The format of this information varies according to the type of the RR. For example, for the A type, the Rdata is a 32-bit IPv4 address, and for the CNAME type, the Rdata is a domain name

Figure H.2 DNS Resource Record Format

The D N S resource record is divided into 32-bit segments from 0 to 31 by the following elements. The following list provides each element in order, followed by its length and bit locations from top to bottom. A domain name (variable length), from 0 to 31 bits. Type, 16 bits from 0 to 15. Class, 16 bits from 16 to 31. Time to live, 32 bits from 0 to 31. R data field length, 16 bits from 0 to 15. R data variable starts with 16 bits, then goes from bit 0 to 31.



### Visual source notes

The DNS resource record identifies name, type, class, TTL, and record data.

[Original PDF p. 1404 — asset-p1404-01 no Drive](https://drive.google.com/file/d/11hMByrzi6GfjiXwZEiYCtjUNJUw1GzmZ/view?usp=drivesdk) `Imagens/computer-security/asset-p1404-01.png` · [Original PDF p. 1404 — check-p1404 no Drive](https://drive.google.com/file/d/1mxlE7D6yqK-LmXCGAbQQGl8SPJFb2glW/view?usp=drivesdk) `Imagens/computer-security/check-p1404.png`

<!-- PDF_PAGE: 1405 -->

# PDF p. 1405

Table H.2 Resource Record Types

| Type   | Description                                                                                                                                                            |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A      | A host address. This RR type maps the name of a system to its IPv4 address. Some systems (e.g., routers) have multiple addresses, and there is a separate RR for each. |
| AAAA   | Similar to A type, but for IPv6 addresses.                                                                                                                             |
| CNAME  | Canonical name. Specifies an alias name for a host and maps this to the canonical (true) name.                                                                         |
| HINFO  | Host information. Designates the processor and operating system used by the host.                                                                                      |
| MINFO  | Mailbox or mail list information. Maps a mailbox or mail list name to a host name.                                                                                     |
| MX     | Mail exchange. Identifies the system(s) via which mail to the queried domain name should be relayed.                                                                   |
| NS     | Authoritative name server for this domain.                                                                                                                             |
| PTR    | Domain name pointer. Points to another part of the domain name space.                                                                                                  |
| SOA    | Start of a zone of authority (in which part of the naming hierarchy is implemented). Includes parameters related to this zone.                                         |
| SRV    | For a given service, provides name of server or servers in domain that provide that service.                                                                           |
| TXT    | Arbitrary text. Provides a way to add text comments to the database.                                                                                                   |
| WKS    | Well-known services. May list the application services available at this host.                                                                                         |

Scroll right to view entire table

Note:

The SRV RR type is defined in RFC 2782

[Original PDF p. 1405 — check-p1405 no Drive](https://drive.google.com/file/d/1yalRffHhkgMd0OTcRcNoAWQA4HQ4xyaa/view?usp=drivesdk) `Imagens/computer-security/check-p1405.png`

<!-- PDF_PAGE: 1406 -->

# PDF p. 1406

## H.3 DNS Operation

DNS operation typically includes the following steps (see Figure H.3):

1. A user program requests an IP address for a domain name.
2. A resolver module in the local host or local ISP queries a local name server in the same domain as the resolver.
3. The local name server checks to see if the name is in its local database or cache, and if so, returns the IP address to the requestor. Otherwise, the name server queries other available name servers, if necessary going to the root server, as explained subsequently.
4. When a response is received at the local name server, it stores the name/address mapping in its local cache and may maintain this entry for the amount of time specified in the time to live field of the retrieved RR.
5. The user program is given the IP address or an error message.

Figure H.3 DNS Name Resolution



Page 1406 of 1641

### Visual source notes

DNS resolver and name-server relationships include caching and an upstream query.

[Original PDF p. 1406 — asset-p1406-01 no Drive](https://drive.google.com/file/d/1m1S75Gjf49cn6qsqHQ9TKkcRiBL7vngu/view?usp=drivesdk) `Imagens/computer-security/asset-p1406-01.png` · [Original PDF p. 1406 — check-p1406 no Drive](https://drive.google.com/file/d/1JDQXJCaInAuzychDX3wMVhPOgtA9aUgT/view?usp=drivesdk) `Imagens/computer-security/check-p1406.png`

<!-- PDF_PAGE: 1407 -->

# PDF p. 1407

The results of these behind-the-scenes activities are seen by the user in a way illustrated in Figure H.4. Here, a user issues a Telnet connection request to locis.loc.gov. At this time, it was resolved by DNS to the IP address of 140.147.254.3.

## Figure H.4 A Telnet Session

telnet locis.loc.gov Trying 140.147.254.3... Connected to locis.loc.gov. Escape character is '^]'.

L O C I S: LIBRARY OF CONGRESS INFORMATION SYSTEM

The distributed DNS database that supports the DNS functionality must be updated frequently because of the rapid and continued growth of the Internet. Further, the DNS must cope with dynamic assignment of IP addresses, as is done for home DSL users by their ISP. Accordingly, dynamic updating functions for DNS have been defined. In essence, DNS name servers automatically send out updates to other relevant name servers as conditions warrant.

<!-- PDF_PAGE: 1408 -->

# PDF p. 1408

The Server Hierarchy
The DNS database is distributed hierarchically, residing in DNS name servers
scattered throughout the Internet. Name servers can be operated by any
organization that owns a domain or subdomain; that is, any organization that
has responsibility for a subtree of the hierarchical domain name space. Each
name server is configured with a subset of the domain name space, known as
a zone, which is a collection of one or more (or all) subdomains within a
domain, along with the associated RRs. This set of data is called authoritative
because this name server is responsible for maintaining an accurate set or RRs
for this portion of the domain name hierarchy. The hierarchical structure can
extend to any depth. Thus, a portion of the name space assigned to an
authoritative name server can be delegated to a subordinate name server in a
way that corresponds to the structure of the domain name tree. For example, a
name server corresponds to the domain ibm.com. A portion of that domain is
defined by the name watson.ibm.com, which corresponds to the node
watson.ibm.com and all of the branches and leaf nodes underneath the node
watson.ibm.com.

At the top of the server hierarchy are 13 root name servers that share
responsibility for the top-level zones (see Table H.3). This replication is to
prevent the root server from becoming a bottleneck, and for reliability. Even
so, each individual root server is quite busy. For example, the Internet
Software Consortium reports that its server (F) answers almost 300 million
DNS requests daily (www.isc.org/f-root/). Note that some of the root servers
exist as multiple servers that are geographically distributed. When there are
multiple root servers with the same name, each has an identical copy of the
database for that server and the same IP address. When a query is made to that
root server, the IP routing protocol and algorithm directs the query to the most
convenient server, which is generally the nearest server physically.

Table H.3 Internet Root Servers
 Server      Operator               Cities              IP Addr




                                  Page 1408 of 1641

[Original PDF p. 1408 — check-p1408 no Drive](https://drive.google.com/file/d/1NjMtXH_0MCOmXoFFLyOdxCNUuBSfNezl/view?usp=drivesdk) `Imagens/computer-security/check-p1408.png`

<!-- PDF_PAGE: 1409 -->

# PDF p. 1409

A   VeriSign Global            Herndon VA, US           198.41.0.4
    Registry Services

B   Information Sciences       Marina Del Rey CA,       199.9.14.201
    Institute                  US

C   Cogent                     Herndon VA, US           192.33.4.12
    Communications

D   University of Maryland     College Park MD, US      199.7.91.13

E   NASA Ames Research         Mountain View CA,        192.203.230.10
    Center                     US

F   Internet Systems           Palo Alto CA, US; San    IPv4: 192.5.5.241
    Consortium                 Francisco CA, US         IPv6: 2001:500::1035

G   U.S. DOD Network           Vienna VA, US            192.112.36.4
    Information Center

H   U.S. Army Research         Aberdeen MD, US          198.97.190.53
    Lab

I   Netnod                     Stockholm, SE            192.36.148.17

J   VeriSign Global            Herndon VA, US           192.58.128.30
    Registry Services

K   Reseaux IP Europeens -     London, UK               193.0.14.129
    Network Coordination
    Centre

L   Internet Corporation for   Los Angeles CA, US       199.7.83.42
    Assigned Names and
    Numbers

M   WIDE Project               Tokyo, JP                202.12.27.33
                    Scroll right to view entire table




                             Page 1409 of 1641

[Original PDF p. 1409 — check-p1409 no Drive](https://drive.google.com/file/d/1BLBdIOcmUcKuJhkWqIwxIeIbnLw1FtWc/view?usp=drivesdk) `Imagens/computer-security/check-p1409.png`

<!-- PDF_PAGE: 1410 -->

# PDF p. 1410

Server Operator Cities IP Addr Scroll right to view entire table Consider a query by a program on a user host for watson.ibm.com. This query is sent to the local server and the following steps occur:

1. If the local server already has the IP address for watson.ibm.com in its local cache, it returns the IP address.
2. If the name is not in the local name server's cache, it sends the query to a root server. The root server in turn forwards the request to a server with an NS record for ibm.com. If this server has the information for watson.ibm.com, it returns the IP address.
3. If there is a delegated name server just for watson.ibm.com, then the ibm.com name server forwards the request to the watson.ibm.com name server, which returns the IP address.

Typically, single queries are carried over UDP. Queries for a group of names are carried over TCP.

<!-- PDF_PAGE: 1411 -->

# PDF p. 1411

## Name Resolution

As Figure H.3 indicates, each query begins at a name resolver located in the user host system (e.g., gethostbyname in UNIX). Each resolver is configured to know the name and address of a local DNS name server. If the resolver does not have the requested name in its cache, it sends a DNS query to the local DNS server, which either returns an address immediately or does so after querying one or more other servers. Again, resolvers use UDP for single queries and TCP for group queries.

There are two methods by which queries are forwarded and results returned. Suppose a resolver issues a request to local name server (A). If A has the name/address in its local cache or local database, it can return the IP address to the resolver. If not, then A can do either of the following:

1. Query another name server for the desired result and then send the result back to A. This is known as a recursive technique .
2. Return to A the address of the next server (C) to whom the request should be sent. A then sends out a new DNS request to C. This is known as the iterative technique .

In exchanges between name servers, either the iterative or recursive technique may be used. For requests sent by a name resolver, the recursive technique is used.

<!-- PDF_PAGE: 1412 -->

# PDF p. 1412

DNS Messages
DNS messages use a single format shown in Figure H.5. There are five
possible sections to a DNS message: header, question, answer, authority, and
additional records.

Figure H.5 DNS Message Format




The format consists of five sections and they are listed from top to bottom as follows:
Header, Question, Answer, Authority, and Additional Records. The Header section consists
of the following fields with their respective lengths: Identifier (16 bits); Q R (1 bit); opcode
(4 bits); A A (1 bit); T C (1 bit); R D (1 bit); R A (1 bit); reserved (3 bits); R CODE (4 bits);
Q D count (16 bits); A N count (16 bits); N S count (16 bits); A R count (16 bits). The
question section consists of the following fields: length (8 bits); label 1… till label n (10
bytes); 00 (8 bits); Query type (16 bits); Query Class (16 bits). The length, labels, and 00
comprise the domain name. The other three sections consist of 32 bytes each. The legends
used in the format are listed as follows: Q R refers to Query or responsive bit, R CODE refers
to response code, A A refers to authoritative answer, Q D count refers to the number of
entries in the question section, T C refers to the truncated, A N count refers to the number of
resource records in the answer section, R D refers to the recursion desired, N S count refers to
the number of resource records in additional records section, R A refers to recursion

                                      Page 1412 of 1641

### Visual source notes

The DNS message layout separates the header, question, answer, authority, and additional record sections.

[Original PDF p. 1412 — asset-p1412-01 no Drive](https://drive.google.com/file/d/1UC6br2PealTIiAhz6nFYHrEmMKfIKLJU/view?usp=drivesdk) `Imagens/computer-security/asset-p1412-01.png` · [Original PDF p. 1412 — check-p1412 no Drive](https://drive.google.com/file/d/13i_dwCmOxfEpLBqLHtT2jFAhBuQwHSth/view?usp=drivesdk) `Imagens/computer-security/check-p1412.png`

<!-- PDF_PAGE: 1413 -->

# PDF p. 1413

available, and A R count refers to the number of resource records in the additional records
section.

The header section is always present and consists of the following fields:

          •   Identifier: Assigned by the program that generates any kind of
              query. The same identifier is used in any response, enabling the
              sender to match queries and responses.
          •   Query Response: Indicates whether this message is a query or
              response.
          •   Opcode: Indicates whether this is a standard query, an inverse
              query (address to name), or a server status request. This value is
              set by the originator and copied into the response.
          •   Authoritative Answer: Valid in a response and indicates whether
              the responding name server is an authority for the domain name in
              question.
          •   Truncated: Indicates whether the response message was truncated
              due to length greater than permitted on the transmission channel. If
              so, the requestor will use a TCP connection to resend the query.
          •   Recursion Desired: If set, directs the server to pursue the query
              recursively.
          •   Recursion Available: Set or cleared in a response to denote
              whether recursive query support is available in the name server.
          •   Response Code: Possible values are no error, format error (server
              unable to interpret query), server failure, name error (domain name
              does not exist), not implemented (this kind of query is not
              supported), and refused (for policy reasons).
          •   QDcount: Number of entries in question section (zero or more).
          •   ANcount: Number of RRs in answer section (zero or more).
          •   NScount: Number of RRs in authority section (zero or more).



                                     Page 1413 of 1641

[Original PDF p. 1413 — check-p1413 no Drive](https://drive.google.com/file/d/1N9976hPVTdNr9RPYoEtdngQeAuz9EN8V/view?usp=drivesdk) `Imagens/computer-security/check-p1413.png`

<!-- PDF_PAGE: 1414 -->

# PDF p. 1414

- ARcount: Number of RRs in additional records section (zero or more).

The question section contains the queries for the name server. If present, it typically contains only one entry. Each entry contains the following:

- Domain Name: A domain name represented as a sequence of labels, where each label consists of a length octet followed by that number of octets. The domain name terminates with the zerolength octet for the null label of the root.
- Query Type: Indicates type of query. The values for this field include all values valid for the Type field in the RR format (see Figure H.2), together with some more general codes that match more than one type of RR.
- Query Class: Specifies the class of query, typically the Internet.

The answer section contains RRs that answer the preceding question; the authority section contains RRs that point toward an authoritative name server; the additional records section contains RRs that relate to the query but are not strictly answers for the question.
