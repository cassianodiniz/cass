# Access Control

<!-- PDF_PAGE: 188 -->

# PDF p. 188

9. 3.9 Assuming you have successfully answered the preceding problem and understand the significance of the salt, here is another question. Wouldn't it be possible to thwart completely all password crackers by dramatically increasing the salt size to, say, 24 or 48 bits?
10. 3.10 For the biometric authentication protocols illustrated in Figure 3.12, note that the biometric capture device is authenticated in the case of a static biometric but not authenticated for a dynamic biometric. Explain why authentication is useful in the case of a stable biometric but not needed in the case of a dynamic biometric.
11. 3.11 A relatively new authentication proposal is the Secure Quick Reliable Login (SQRL) described here: https://www.grc.com/sqrl/sqrl.htm. Write a brief summary of how SQRL works and indicate how it fits into the categories of types of user authentication listed in this chapter.

## Chapter 4 Access Control

1. 4.1 Access Control Principles
1. Access Control Context
2. Access Control Policies
2. 4.2 Subjects, Objects, and Access Rights
3. 4.3 Discretionary Access Control
1. An Access Control Model

<!-- PDF_PAGE: 189 -->

# PDF p. 189

2. Protection Domains
4. 4.4 Example: Unix File Access Control
1. Traditional UNIX File Access Control
2. Access Control Lists in UNIX
5. 4.5 Mandatory Access Control
1. Bell-LaPadula (BLP) Model
6. 4.6 Role-Based Access Control
1. RBAC Reference Models
7. 4.7 Attribute-Based Access Control
1. Attributes
2. ABAC Logical Architecture
3. ABAC Policies
8. 4.8 Identity, Credential, and Access Management
1. Identity Management
2. Credential Management
3. Access Management
4. Identity Federation
9. 4.9 Trust Frameworks
1. Traditional Identity Exchange Approach
2. Open Identity Trust Framework
10. 4.10 Case Study: RBAC System for a Bank
11. 4.11 Key Terms, Review Questions, and Problems

## Learning Objectives

## After studying this chapter, you should be able to:

- Explain how access control fits into the broader context that includes authentication, authorization, and audit.
- Define four major categories of access control policies.
- Distinguish among subjects, objects, and access rights.
- Describe the UNIX file access control model.
- Discuss the principal concepts of role-based access control.
- Discuss the principal concepts of mandatory access control.
- Summarize the RBAC model.
- Discuss the principal concepts of attribute-based access control.
- Explain the identity, credential, and access management model.
- Understand the concept of identity federation and its relationship to a trust framework.

Two definitions of access control are useful in understanding its scope.

1. NISTIR 7298 ( Glossary of Key Information Security Terms , July 2019) defines access control as the process of granting or denying specific requests to (1) obtain and use

<!-- PDF_PAGE: 190 -->

# PDF p. 190

information and related information processing services and (2) enter specific
      physical facilities.
   2. RFC 4949, Internet Security Glossary, defines access control as a process by which
      use of system resources is regulated according to a security policy and is permitted
      only by authorized entities (users, programs, processes, or other systems) according to
      that policy.

We can view access control as a central element of computer security. The principal
objectives of computer security are to prevent unauthorized users from gaining access to
resources, to prevent legitimate users from accessing resources in an unauthorized manner,
and to enable legitimate users to access resources in an authorized manner. The Open Web
Application Security Project’s 2021 report [OWAS21] on the 10 most critical Web
application security risks listed broken access control in first place, indicating that much
greater care is needed in its correct implementation. Table 4.1, from NIST SP 800-171
(Protecting Controlled Unclassified Information in Nonfederal Information Systems and
Organizations, February 2020), provides a useful list of security requirements for access
control ser

                                Basic Security Requirements
 1 Limit system access to authorized users, processes acting on behalf of authorized users,
   and devices (including other systems).
 2 Limit system access to the types of transactions and functions that authorized users are
   permitted to execute.
                               Derived Security Requirements
 3 Control the flow of CUI in accordance with approved authorizations.
 4 Separate the duties of individuals to reduce the risk of malevolent activity without
   collusion.
 5 Employ the principle of least privilege, including for specific security functions and
   privileged accounts.
 6 Use non-privileged accounts or roles when accessing nonsecurity functions.
 7 Prevent non-privileged users from executing privileged functions and capture the
   execution of such functions in audit logs.
 8 Limit unsuccessful logon attempts.
 9 Provide privacy and security notices consistent with applicable CUI rules.
10 Use session lock with pattern-hiding displays to prevent access and viewing of data after
   period of inactivity.
11 Terminate (automatically) a user session after a defined condition.
12 Monitor and control remote access sessions.
13 Employ cryptographic mechanisms to protect the confidentiality of remote access
   sessions.
14 Route remote access via managed access control points.
15 Authorize remote execution of privileged commands and remote access to security-
   relevant information.
16 Authorize wireless access prior to allowing such connections.
17 Protect wireless access using authentication and encryption.
18 Control connection o

CUI = controlled unclassified information

                                      Page 190 of 1641

[Original PDF p. 190 — check-p0190 no Drive](https://drive.google.com/file/d/1719YbEMHilV1YHi3bgDI7ZaLyN41FvsP/view?usp=drivesdk) `Imagens/computer-security/check-p0190.png`

<!-- PDF_PAGE: 191 -->

# PDF p. 191

CUI = controlled unclassified information Source : From NIST SP 800-171 Protecting Controlled Unclassified Information in Nonfederal Information Systems and Organizations, February 2020 National Institute of Standards and Technology (NIST), United States Department of Commerce.

We begin this chapter with an overview of some important concepts. Next we look at four widely used techniques for implementing access control policies. We then turn to a broader perspective of the overall management of access control using identity, credentials, and attributes. Finally, the concept of a trust framework is introduced.

## 4.1 Access Control Principles

In a broad sense, all of computer security is concerned with access control. Indeed, RFC 4949 defines computer security as follows: measures that implement and assure security services in a computer system, particularly those that assure access control service. This chapter deals with a narrower, more specific concept of access control: Access control implements a security policy that specifies who or what (e.g., in the case of a process) may have access to each specific system resource and the type of access that is permitted in each instance.

<!-- PDF_PAGE: 192 -->

# PDF p. 192

## Access Control Context

Figure 4.1 shows a broader context of access control. In addition to access control, this context involves the following entities and functions:

- Authentication: Verification that the credentials of a user or other system entity are valid.
- Authorization: The granting of a right or permission to a system entity to access a system resource. This function determines who is trusted for a given purpose.
- Audit: An independent review and examination of system records and activities in order to test for adequacy of system controls, to ensure compliance with established policy and operational procedures, to detect breaches in security, and to recommend any indicated changes in control, policy, and procedures.

Figure 4.1 Relationship among Access Control and Other Security Functions



An access control mechanism mediates between a user (or a process executing on behalf of a user) and system resources, such as applications, operating systems, firewalls, routers, files, and databases. The system must first authenticate an entity seeking access. Typically, the authentication function determines whether the user is permitted to access the system at all. Then the access control function determines if the specific requested access by this user is permitted. A security administrator maintains an authorization database that specifies what type of access to which resources is allowed for this user. The access control function consults this database to determine whether to grant access. An auditing function monitors and keeps a record of user accesses to system resources.

### Visual source notes

The access-control context separates authentication, authorization, resource access, administration, and auditing.

[Original PDF p. 192 — asset-p0192-01 no Drive](https://drive.google.com/file/d/1kHr6f7TI3VIUHuzIwPgHUz8XhEnRO4pQ/view?usp=drivesdk) `Imagens/computer-security/asset-p0192-01.png` · [Original PDF p. 192 — check-p0192 no Drive](https://drive.google.com/file/d/1obpbMzybiQe8WWq6YE1GwW7p7HuG9nxn/view?usp=drivesdk) `Imagens/computer-security/check-p0192.png`

<!-- PDF_PAGE: 193 -->

# PDF p. 193

In the simple model of Figure 4.1, the access control function is shown as a single logical module. In practice, a number of components may cooperatively share the access control function. All operating systems have at least a rudimentary, and in many cases a quite robust, access control component. Add-on security packages can supplement the native access control capabilities of the operating system. Particular applications or utilities, such as a database management system, also incorporate access control functions. External devices, such as firewalls, can also provide access control services.

<!-- PDF_PAGE: 194 -->

# PDF p. 194

## Access Control Policies

An access control policy, which can be embodied in an authorization database, dictates what types of access are permitted, under what circumstances, and by whom. Access control policies are generally grouped into the following categories:

- Discretionary access control (DAC): Controls access based on the identity of the requestor and on access rules (authorizations) stating what requestors are (or are not) allowed to do. This policy is termed discretionary because an entity might have access rights that permit the entity, by its own volition, to enable another entity to access some resource.
- Mandatory access control (MAC): Controls access based on comparing security labels (which indicate how sensitive or critical system resources are) with security clearances (which indicate that system entities are eligible to access certain resources). This policy is termed mandatory because an entity that has clearance to access a resource may not, just by its own volition, enable another entity to access that resource.
- Role-based access control (RBAC): Controls access based on the roles that users have within the system and on rules stating what accesses are allowed to users in given roles.
- Attribute-based access control (ABAC): Controls access based on attributes of the user, the resource to be accessed, and current environmental conditions.

DAC is the traditional method of implementing access control and is examined in Sections 4.3 and 4.4. MAC evolved out of requirements for military information security as we introduce in Section 4.5. Both RBAC and ABAC have become increasingly popular and are examined in Sections 4.6 and 4.7 respectively.

These four policies are not mutually exclusive. An access control mechanism can employ two or even all three of these policies to cover different classes of system resources.

<!-- PDF_PAGE: 195 -->

# PDF p. 195

## 4.2 Subjects, Objects, and Access Rights

The basic elements of access control are subject, object, and access right.

A subject is an entity capable of accessing objects. Generally, the concept of subject equates with that of process. Any user or application actually gains access to an object by means of a process that represents that user or application. The process takes on the attributes of the user, such as access rights.

A subject is typically held accountable for the actions they have initiated, and an audit trail may be used to record the association of a subject with security-relevant actions performed on an object by the subject.

Basic access control systems typically define three classes of subject, with different access rights for each class:

- Owner: This may be the creator of a resource, such as a file. For system resources, ownership may belong to a system administrator. For project resources, a project administrator or leader may be assigned ownership.
- Group: In addition to the privileges assigned to an owner, a named group of users may also be granted access rights, such that membership in the group is sufficient to exercise these access rights. In most schemes, a user may belong to multiple groups.
- World: The least amount of access is granted to users who are able to access the system but are not included in the categories owner and group for this resource.

An object is a resource to which access is controlled. In general, an object is an entity used to contain and/or receive information. Examples include records, blocks, pages, segments, files, portions of files, directories, directory trees, mailboxes, messages, and programs. Some access control systems also encompass, bits, bytes, words, processors, communication ports, clocks, and network nodes.

The number and types of objects to be protected by an access control system depend on the environment in which access control operates and the desired tradeoff between security on the one hand, and complexity, processing burden, and ease of use on the other hand.

An access right describes the way in which a subject may access an object. Access rights could include the following:

- Read: User may view information in a system resource (e.g., a file, selected records in a file, selected fields within a record, or some combination). Read access includes the ability to copy or print.
- Write: User may add, modify, or delete data in a system resource (e.g., files, records, programs). Write access includes read access.
- Execute: User may execute specified programs.
- Delete: User may delete certain system resources, such as files or records.
- Create: User may create new files, records, or fields.
- Search: User may list the files in a directory or otherwise search the directory.

<!-- PDF_PAGE: 196 -->

# PDF p. 196

## 4.3 Discretionary Access Control

As was previously stated, a discretionary access control (DAC) scheme is one in which an entity may be granted access rights that permit the entity, by its own volition, to enable another entity to access some resource. A general approach to DAC, as exercised by an operating system or a database management system, is that of an access matrix. The access matrix concept was formulated by Lampson [LAMP69, LAMP71] and subsequently refined by Graham and Denning [GRAH72, DENN71] and by Harrison et al. [HARR76].

One dimension of the matrix consists of identified subjects that may attempt data access to the resources. Typically, this list will consist of individual users or user groups, although access could be controlled for terminals, network equipment, hosts, or applications instead of or in addition to users. The other dimension lists the objects that may be accessed. At the greatest level of detail, objects may be individual data fields. More aggregate groupings, such as records, files, or even the entire database, may also be objects in the matrix. Each entry in the matrix indicates the access rights of a particular subject for a particular object.

Figure 4.2a, based on a figure in [SAND94], is a simple example of an access matrix. Thus, user A owns files 1 and 3 and has read and write access rights to those files. User B has read access rights to file 1, and so on.

Figure 4.2 Example of Access Control Structures

<!-- PDF_PAGE: 197 -->

# PDF p. 197

(a) Access matrix



File 1

File 2

File 3

File 4

A

Own

W

R

B

Own

W

R

A

Own

W

R

B

R

B

R

C

R

B

W

C

Own

R

W

(b) Access control lists for files of part (a)

In practice, an access matrix is usually sparse and is implemented by decomposition in one of two ways. The matrix may be decomposed by columns, yielding access control lists (ACLs) (see Figure 4.2b). For each object, an ACL lists users and their permitted access rights. The ACL may contain a default, or public, entry. This allows users who are not explicitly listed as having special rights to have a default set of rights. The default set of rights should always follow the rule of least privilege or read-only access, whichever is applicable. Elements of the list may include individual users as well as groups of users.

When it is desired to determine which subjects have which access rights to a particular resource, ACLs are convenient because each ACL provides the information for a given resource. However, this data structure is not convenient for determining the access rights available to a specific user.

Decomposition by rows yields capability tickets (see Figure 4.2c). A capability ticket specifies authorized objects and operations for a particular user. Each user has a number of

C

R

W

### Visual source notes

The figure represents the same permissions as an access matrix, access-control lists, and capability lists.

[Original PDF p. 197 — asset-p0197-01 no Drive](https://drive.google.com/file/d/1xTh03bHgx7xz3-m9mjc3xfuDWPcsEZv3/view?usp=drivesdk) `Imagens/computer-security/asset-p0197-01.png` · [Original PDF p. 197 — check-p0197 no Drive](https://drive.google.com/file/d/1a5tnVxUNSU22T1nmBwv372Cowr9yckt3/view?usp=drivesdk) `Imagens/computer-security/check-p0197.png`

<!-- PDF_PAGE: 198 -->

# PDF p. 198

tickets and may be authorized to loan or give them to others. Because tickets may be dispersed around the system, they present a greater security problem than access control lists. The integrity of the ticket must be protected and guaranteed (usually by the operating system). In particular, the ticket must be unforgeable. One way to accomplish this is to have the operating system hold all tickets on behalf of users. These tickets would have to be held in a region of memory inaccessible to users. Another alternative is to include an unforgeable token in the capability. This could be a large random password or a cryptographic message authentication code. This value is verified by the relevant resource whenever access is requested. This form of capability ticket is appropriate for use in a distributed environment, when the security of its contents cannot be guaranteed.

The convenient and inconvenient aspects of capability tickets are the opposite of those for ACLs. It is easy to determine the set of access rights that a given user has but more difficult to determine the list of users with specific access rights for a specific resource.

[SAND94] proposes a data structure that is not sparse, like the access matrix, but is more convenient than either ACLs or capability lists (see Table 4.2). An authorization table contains one row for one access right of one subject to one resource. Sorting or accessing the table by subject is equivalent to a capability list. Sorting or accessing the table by object is equivalent to an ACL. A relational database can easily implement an authorization table of this type.

Table 4.2 Authorization Table for Files in Figure 4.2

| Subject   | Access Mode   | Object   |
|-----------|---------------|----------|
| A         | Own           | File 1   |
| A         | Read          | File 1   |
| A         | Write         | File 1   |
| A         | Own           | File 3   |
| A         | Read          | File 3   |
| A         | Write         | File 3   |
| B         | Read          | File 1   |
| B         | Own           | File 2   |
| B         | Read          | File 2   |
| B         | Write         | File 2   |
| B         | Write         | File 3   |
| B         | Read          | File 4   |
| C         | Read          | File 1   |
| C         | Write         | File 1   |
| C         | Read          | File 2   |
| C         | Own           | File 4   |
| C         | Read          | File 4   |
| C         | Write         | File 4   |

[Original PDF p. 198 — check-p0198 no Drive](https://drive.google.com/file/d/1pkVlgp2AF7G1Jo9NwON7WlL0VGzZbYHj/view?usp=drivesdk) `Imagens/computer-security/check-p0198.png`

<!-- PDF_PAGE: 199 -->

# PDF p. 199

An Access Control Model
This section introduces a general model for DAC developed by Lampson, Graham, and
Denning [LAMP71, GRAH72, DENN71]. The model assumes a set of subjects, a set of
objects, and a set of rules that govern the access of subjects to objects. Let us define the
protection state of a system to be the set of information at a given point in time that specifies
the access rights for each subject with respect to each object. We can identify three
requirements: representing the protection state, enforcing access rights, and allowing subjects
to alter the protection state in certain ways. The model addresses all three requirements,
giving a general, logical description of a DAC system.

To represent the protection state, we extend the universe of objects in the access control
matrix to include the following:

   •   Processes: Access rights include the ability to delete a process, stop (block), and
       wake up a process.
   •   Devices: Access rights include the ability to read/write the device, to control its
       operation (e.g., a disk seek), and to block/unblock the device for use.
   •   Memory locations or regions: Access rights include the ability to read/write certain
       regions of memory that are protected such that the default is to disallow access.
   •   Subjects: Access rights with respect to a subject have to do with the ability to grant or
       delete that subject’s access rights to other objects, as explained subsequently.

Figure 4.3 is an example. For an access control matrix A, each entry           contains

Figure 4.3 Extended Access Control Matrix




From a logical or functional point of view, a separate access control module is associated
with each type of object (see Figure 4.4). The module evaluates each request by a subject to
access an object to determine if the access right exists. An access attempt triggers the
following steps:

   1. A subject      issues a request of type for object X.

                                       Page 199 of 1641

### Verified original source excerpt

**Figure 4.3. Extended Access Control Matrix**

| Subject | S₁ | S₂ | S₃ | File F₁ | File F₂ | Process P₁ | Process P₂ | Disk drive D₁ | Disk drive D₂ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S₁ | control | owner | owner, control | read* | read, owner | wakeup | wakeup | seek | owner |
| S₂ | | control | | write* | execute | | | owner | seek* |
| S₃ | | | control | | write | stop | | | |

The asterisk denotes that the copy flag is set.

### Visual source notes

An access control matrix assigns rights for subjects, files, processes, and disks.

[Original PDF p. 199 — asset-p0199-01 no Drive](https://drive.google.com/file/d/1JM8D-z_9BUEuSjgPbBHQDa4abBicUpOe/view?usp=drivesdk) `Imagens/computer-security/asset-p0199-01.png` · [Original PDF p. 199 — check-p0199 no Drive](https://drive.google.com/file/d/19W8Mejc-f-XXuuwY3psIvy-lgdRjuwf2/view?usp=drivesdk) `Imagens/computer-security/check-p0199.png`

<!-- PDF_PAGE: 200 -->

# PDF p. 200

2. The request causes the system (the operating system or an access control interface module of some sort) to generate a message of the form to the controller for X .
2. If so,
3. The controller interrogates the access matrix A to determine if is in the access is allowed; if not, the access is denied and a protection violation occurs. The violation should trigger a warning and appropriate action.

Figure 4.4 An Organization of the Access Control Function



Figure 4.4 suggests that every access by a subject to an object is mediated by the controller for that object and that the controller's decision is based on the current contents of the matrix. In addition, certain subjects have the authority to make specific changes to the access matrix. A request to modify the access matrix is treated as an access to the matrix, with the individual entries in the matrix treated as objects. Such accesses are mediated by an access matrix controller, which controls updates to the matrix.

### Visual source notes

System mechanisms apply permission checks before granting access to file, process, memory, or device objects.

[Original PDF p. 200 — asset-p0200-01 no Drive](https://drive.google.com/file/d/16qNY2mU4kuDGXwCNNBPWVDZlxiATfTGi/view?usp=drivesdk) `Imagens/computer-security/asset-p0200-01.png` · [Original PDF p. 200 — check-p0200 no Drive](https://drive.google.com/file/d/1KJpOA9AoqVHPk-d6bJV-CSeousxCSBOT/view?usp=drivesdk) `Imagens/computer-security/check-p0200.png`

<!-- PDF_PAGE: 201 -->

# PDF p. 201

The model also includes a set of rules that govern modifications to the access matrix, as shown in Table 4.3. For this purpose, we introduce the access rights 'owner' and 'control' and the concept of a copy flag, as explained in the subsequent paragraphs.

Table 4.3 Access Control System Commands

| Rule   | Command (by )     | Authorization   | Operation                                                         |
|--------|-------------------|-----------------|-------------------------------------------------------------------|
| R1     | transfer to S , X |                 | store in                                                          |
| R2     | grant to S , X    | 'owner' in å    | store in                                                          |
| R3     | delete from S , X |                 | delete from                                                       |
| R4     | read S, X         |                 | copy into w                                                       |
| R5     | create object X   | None            | add column for X to A ; store 'owner' in                          |
| R6     | destroy object X  | 'owner' in      | delete column for X from A                                        |
| R7     | create subject S  | none            | add row for S to A ; execute create object S ; store 'control' in |
| R8     | destroy subject S | 'owner' in      | delete row for S from A ; execute destroy object S                |

The first three rules deal with transferring, granting, and deleting access rights. Suppose the entry exists in This means has access right to subject X and, because of the presence of the copy flag, can transfer this right, with or without copy flag, to another subject. Rule R1 expresses this capability. A subject would transfer the access right without the copy flag if there were a concern that the new subject would maliciously transfer the right to another subject that should not have that access right. For example, may place 'read' or 'read*' in any matrix entry in the column. Rule R2 states that if is designated as the owner of object X , then can grant an access right to that object for any other subject. Rule R2 states that can add any access right to for any S , if has 'owner' access to X . Rule R3 permits to delete any access right from any matrix entry in a row for which controls the subject and for any matrix entry in a column for which owns the object. Rule R4 permits a subject to read that portion of the matrix that it owns or controls. 8

### Visual source notes

The table inset shows alternative right symbols for the copy flag and ordinary right.

The table inset shows the access-matrix precondition using the control or owner right.

[Original PDF p. 201 — asset-p0201-01 no Drive](https://drive.google.com/file/d/1-T8QqBGsyCNdloc4q7etwIUxVB9Wh3U2/view?usp=drivesdk) `Imagens/computer-security/asset-p0201-01.png` · [Original PDF p. 201 — asset-p0201-05 no Drive](https://drive.google.com/file/d/1O3oNq0mC0SUpC-wELcrG6SKPuM6z03KW/view?usp=drivesdk) `Imagens/computer-security/asset-p0201-05.png` · [Original PDF p. 201 — check-p0201 no Drive](https://drive.google.com/file/d/1rS8U414bVioO507iOlQoGO9dYlpnBItp/view?usp=drivesdk) `Imagens/computer-security/check-p0201.png`

<!-- PDF_PAGE: 202 -->

# PDF p. 202

The remaining rules in Table 4.3 govern the creation and deletion of subjects and objects. Rule R5 states that any subject can create a new object, which it owns, and can then grant and delete access to the object. Under Rule R6, the owner of an object can destroy the object, resulting in the deletion of the corresponding column of the access matrix. Rule R7 enables any subject to create a new subject; the creator owns the new subject and the new subject has control access to itself. Rule R8 permits the owner of a subject to delete the row and column (if there are subject columns) of the access matrix designated by that subject.

The set of rules in Table 4.3 is an example of the rule set that could be defined for an access control system. The following are examples of additional or alternative rules that could be included. A transfer-only right could be defined, which results in the transferred right being added to the target subject and deleted from the transferring subject. The number of owners of an object or a subject could be limited to one by not allowing the copy flag to accompany the owner right.

The ability of one subject to create another subject and to have 'owner' access right to that subject can be used to define a hierarchy of subjects. For example, in Figure 4.3, owns and so and are subordinate to By the rules of Table 4.3, can grant and delete to access rights that already has. Thus, a subject can create another subject with a subset of its own access rights. This might be useful, for example, if a subject is invoking an application that is not fully trusted and does not want that application to be able to transfer access rights to other subjects.

<!-- PDF_PAGE: 203 -->

# PDF p. 203

## Protection Domains

The access control matrix model that we have discussed so far associates a set of capabilities with a user. A more general and more flexible approach, proposed in [LAMP71], is to associate capabilities with protection domains. A protection domain is a set of objects together with access rights to those objects. In terms of the access matrix, a row defines a protection domain. So far, we have equated each row with a specific user. So, in this limited model, each user has a protection domain, and any processes spawned by the user have access rights defined by the same protection domain.

A more general concept of protection domain provides more flexibility. For example, a user can spawn processes with a subset of the access rights of the user, defined as a new protection domain. This limits the capability of the process. Such a scheme could be used by a server process to spawn processes for different classes of users. Also, a user could define a protection domain for a program that is not fully trusted so that its access is limited to a safe subset of the user's access rights.

The association between a process and a domain can be static or dynamic. For example, a process may execute a sequence of procedures and require different access rights for each procedure, such as read file and write file. In general, we would like to minimize the access rights that any user or process has at any one time; the use of protection domains provides a simple means to satisfy this requirement.

One form of protection domain has to do with the distinction made in many operating systems, such as UNIX, between user and kernel mode. A user program executes in a user mode , in which certain areas of memory are protected from the user's use and in which certain instructions may not be executed. When the user process calls a system routine, that routine executes in a system mode, or what has come to be called kernel mode , in which privileged instructions may be executed and in which protected areas of memory may be accessed.

<!-- PDF_PAGE: 204 -->

# PDF p. 204

## 4.4 Example: UNIX File Access Control

For our discussion of UNIX file access control, we first introduce several basic concepts concerning UNIX files and directories.

All types of UNIX files are administered by the operating system by means of inodes. An inode (index node) is a control structure that contains the key information needed by the operating system for a particular file. Several file names may be associated with a single inode, but an active inode is associated with exactly one file, and each file is controlled by exactly one inode. The attributes of the file as well as its permissions and other control information are stored in the inode. On the disk, there is an inode table, or inode list, that contains the inodes of all the files in the file system. When a file is opened, its inode is brought into main memory and stored in a memory-resident inode table.

Directories are structured in a hierarchical tree. Each directory can contain files and/or other directories. A directory that is inside another directory is referred to as a subdirectory. A directory is simply a file that contains a list of file names plus pointers to associated inodes. Thus, associated with each directory is its own inode.

<!-- PDF_PAGE: 205 -->

# PDF p. 205

## Traditional UNIX File Access Control

Most UNIX systems depend on, or at least are based on, the file access control scheme introduced with the early versions of UNIX. Each UNIX user is assigned a unique user identification number (user ID). A user is also a member of a primary group, and possibly a number of other groups, each identified by a group ID. When a file is created, it is designated as owned by a particular user and marked with that user's ID. It also belongs to a specific group, which initially is either its creator's primary group or the group of its parent directory if that directory has SetGID permission set. Associated with each file is a set of 12 protection bits. The owner ID, group ID, and protection bits are part of the file's inode.

Nine of the protection bits specify read, write, and execute permission for the owner of the file, other members of the group to which this file belongs, and all other users. These form a hierarchy of owner, group, and all others, with the highest relevant set of permissions being used. Figure 4.5a shows an example in which the file owner has read and write access, all other members of the file's group have read access, and users outside the group have no access rights to the file. When applied to a directory, the read and write bits grant the right to list and to create/rename/delete files in the directory. 14 The execute bit grants the right to descend into the directory or search it for a filename.

Figure 4.5 UNIX File Access Control



### Visual source notes

The figure compares traditional UNIX permission classes with an extended access-control list and mask.

[Original PDF p. 205 — asset-p0205-01 no Drive](https://drive.google.com/file/d/1LhLEw2ZQ64P9LqNeK7y4YPxe8dwGhA_p/view?usp=drivesdk) `Imagens/computer-security/asset-p0205-01.png` · [Original PDF p. 205 — check-p0205 no Drive](https://drive.google.com/file/d/1AkKddlzSI_im5eBcSJu-16jTGKx5El-S/view?usp=drivesdk) `Imagens/computer-security/check-p0205.png`

<!-- PDF_PAGE: 206 -->

# PDF p. 206

The remaining three bits define special additional behavior for files or directories. Two of these are the 'set user ID' (SetUID) and 'set group ID' (SetGID) permissions. If these are set on an executable file, the operating system functions as follows. When a user (with execute privileges for this file) executes the file, the system temporarily allocates the rights of the user's ID of the file creator or the file's group, respectively, to those of the user executing the file. These are known as the 'effective user ID' and 'effective group ID' and are used in addition to the 'real user ID' and 'real group ID' of the executing user when making access control decisions for this program. This change is only effective while the program is being executed. This feature enables the creation and use of privileged programs that may use files normally inaccessible to other users. It enables users to access certain files in a controlled fashion. Alternatively, when applied to a directory, the SetGID permission indicates that newly created files will inherit the group of this directory. The SetUID permission is ignored.

The final permission bit is the 'sticky' bit. When set on a file, this originally indicated that the system should retain the file contents in memory following execution. This is no longer used. When applied to a directory, though, it specifies that only the owner of any file in the directory can rename, move, or delete that file. This is useful for managing files in shared temporary directories.

One particular user ID is designated as 'superuser.' The superuser is exempt from the usual file access control constraints and has systemwide access. Any program that is owned by, and SetUID to, the 'superuser' potentially grants unrestricted access to the system to any user executing that program. Hence, great care is needed when writing such programs.

This access scheme is adequate when file access requirements align with users and a modest number of groups of users. For example, suppose a user wants to give read access for file X to users A and B and read access for file Y to users B and C. We would need at least two user groups, and user B would need to belong to both groups in order to access the two files. However, if there are a large number of different groupings of users requiring a range of access rights to different files, then a very large number of groups may be needed to provide this. This rapidly becomes unwieldy and difficult to manage, if even possible at all. 15  One way to overcome this problem is to use access control lists, which are provided in most modern UNIX systems.

A final point to note is that the traditional UNIX file access control scheme implements a simple protection domain structure. A domain is associated with the user, and switching the domain corresponds to changing the user ID temporarily.

<!-- PDF_PAGE: 207 -->

# PDF p. 207

## Access Control Lists in UNIX

Many modern UNIX and UNIX-based operating systems support access control lists, including FreeBSD, OpenBSD, Linux, and Solaris. In this section, we describe FreeBSD, but other implementations have essentially the same features and interface. The feature is referred to as extended access control list, while the traditional UNIX approach is referred to as minimal access control list.

FreeBSD allows the administrator to assign a list of UNIX user IDs and groups to a file by using the setfacl command. Any number of users and groups can be associated with a file, each with three protection bits (read, write, execute), offering a flexible mechanism for assigning access rights. A file need not have an ACL but may be protected solely by the traditional UNIX file access mechanism. FreeBSD files include an additional protection bit that indicates whether the file has an extended ACL.

FreeBSD and most UNIX implementations that support extended ACLs use the following strategy (e.g., Figure 4.5b):

1. The owner class and other class entries in the 9-bit permission field have the same meaning as in the minimal ACL case.
2. The group class entry specifies the permissions for the owner group for this file. These permissions represent the maximum permissions that can be assigned to named users or named groups, other than the owning user. In this latter role, the group class entry functions as a mask.
3. Additional named users and named groups may be associated with the file, each with a 3-bit permission field. The permissions listed for a named user or named group are compared to the mask field. Any permission for the named user or named group that is not present in the mask field is disallowed.

When a process requests access to a file system object, two steps are performed. Step 1 selects the ACL entry that most closely matches the requesting process. The ACL entries are looked at in the following order: owner, named users, (owning or named) groups, others. Only a single entry determines access. Step 2 checks if the matching entry contains sufficient permissions. A process can be a member in more than one group, so more than one group entry can match. If any of these matching group entries contain the requested permissions, one that contains the requested permissions is picked (the result is the same no matter which entry is picked). If none of the matching group entries contains the requested permissions, access will be denied no matter which entry is picked.

<!-- PDF_PAGE: 208 -->

# PDF p. 208

## 4.5 Mandatory Access Control

As we stated previously, mandatory access control (MAC) is a concept that evolved out of requirements for military information security, as seen in the context of trusted systems that we briefly introduce in Chapter 12. It controls access based on comparing security labels (which indicate how sensitive or critical system resources are) with security clearances (which indicate system entities are eligible to access certain resources). This policy is termed mandatory because an entity that has clearance to access a resource may not, just by its own volition, enable another entity to access that resource. Early MAC systems were based on the Bell-LaPadula (BLP) model that we introduce next.

<!-- PDF_PAGE: 209 -->

# PDF p. 209

## Bell-LaPadula (BLP) Model

The Bell-LaPadula (BLP) model [BELL73, BELL75] was developed in the 1970s as a formal model for access control. A formal model aims to prove, logically or mathematically, that a particular design does satisfy a stated set of security requirements and that the implementation of that design faithfully conforms to the design specification. Initially, research in this area was funded by the U.S. Department of Defense and considerable early progress was made in developing models and in applying them to prototype systems, though this later slowed. In the BLP model, each subject and each object is assigned a security class. In the simplest formulation, security classes form a strict hierarchy and are referred to as security levels. One example is the U.S. military classification scheme:

top secret &gt; secret &gt; confidential &gt; restricted &gt; unclassified

It is possible to also add a set of compartments, or categories, to each security level, so that a subject must be assigned both the appropriate level and compartment to access an object. We will ignore this refinement in the following discussion.

This concept is equally applicable in other areas, where information can be organized into gross levels and compartments, and users can be granted clearances to access certain compartments of data. For example, the highest level of security might be for strategic corporate planning documents and data, accessible by only corporate officers and their staff; next might come sensitive financial and personnel data, accessible only by administration personnel, corporate officers, and so on. This suggests a classification scheme such as:

strategic &gt; sensitive 7 confidential &gt;

A subject is said to have a security clearance of a given level; an object is said to have a security classification of a given level. The security classes control the manner by which a subject may access an object. The model defined four access modes, although the authors pointed out that in specific implementation environments, a different set of modes might be used. The modes are as follows:

- read: The subject is allowed only read access to the object.
- append: The subject is allowed only write access to the object.
- write: The subject is allowed both read and write access to the object.
- execute: The subject is allowed neither read nor write access to the object but may invoke the object for execution.

When multiple categories or levels of data are defined, the requirement is referred to as multilevel security (MLS) . The general statement of the requirement for confidentialitycentered multilevel security is that a subject at a high level may not convey information to a subject at a lower level unless that flow accurately reflects the will of an authorized user as revealed by an authorized declassification. For implementation purposes, this requirement is in two parts and is simply stated. A multilevel secure system for confidentiality must enforce the following:

- No read up: A subject can only read an object of less or equal security level. This is referred to in the literature as the simple security property (ss-property) .
- No write down: A subject can only write into an object of greater or equal security level. This is referred to in the literature as the * -property 16  (pronounced star property ).

<!-- PDF_PAGE: 210 -->

# PDF p. 210

The *-property is required to prevent a malicious subject from passing classified information along by placing it into an information container labelled at a lower security classification than the information itself. This will allow a subsequent read access to this information by a subject at the lower clearance level. These two properties provide the confidentiality form of mandatory access control (MAC) . Under MAC, no access is allowed that does not satisfy these two properties. In addition, the BLP model makes a provision for discretionary access control (DAC) using a further rule:

- ds-property: An individual (or role) may grant to another individual (or role) access to a document based on the owner's discretion, constrained by the MAC rules. Thus, a subject can exercise only accesses for which it has the necessary authorization, and which satisfy the MAC rules. The basic idea is that site policy overrides any discretionary access controls. That is, a user cannot give away data to unauthorized persons.

Although influential, the BLP model has some critical practical limitations. The BLP model has no provision to manage the 'downgrade' of objects, even though the requirements for multilevel security recognize that such a flow of information from a higher to a lower level may be required, provided it reflects the will of an authorized user. Hence, any practical implementation of a multilevel system has to support such a process in a controlled and monitored manner. Related to this is another concern. A subject constrained by the BLP model can only be 'editing' (reading and writing) a file at one security level while also viewing files at the same or lower levels. If the new document consolidates information from a range of sources and levels, some of that information is now classified at a higher level than it was originally. This is known as classification creep and is a well-known concern when managing multilevel information. Again, some process of managed downgrading of information is needed to restore reasonable classification levels.

An early implementation of MLS was in the Multics operating system [BELL75]. Multics was not just years but decades ahead of its time. Even by the mid-1980s, almost 20 years after it became operational, Multics had superior security features and greater sophistication in the user interface and other areas than other contemporary mainframe operating systems.

More recently, these features were incorporated into SELinux, the NSA's powerful implementation of MAC for Linux. This power, however, comes at a cost. It is a complicated technology, and can be time-consuming to configure and troubleshoot. Linux packagers Novell and Red Hat have addressed this MAC complexity in similar ways. Novell's SuSE Linux includes AppArmor, a partial MAC implementation that restricts specific processes but leaves everything else subject to the conventional Linux DAC. In Fedora and Red Hat Enterprise Linux, SELinux has been implemented with a policy that, like AppArmor, restricts key network daemons, but relies on the Linux DAC to secure everything else. Recent versions of macOS also include similar, limited scope, MAC features. Windows systems from Vista and Server 2008 on incorporate Mandatory Integrity Control (MIC) , which adds Integrity Levels to processes running in a login session. MIC restricts the access permissions of applications that are running under the same user account and which may be less trustworthy. MIC focusses on the integrity of information, rather than confidentiality. This is another variant of the MAC concept, though based on a different model to BLP.

## 4.6 Role-Based Access Control

<!-- PDF_PAGE: 211 -->

# PDF p. 211

Traditional DAC systems define the access rights of individual users and groups of users. In
contrast, role-based access control (RBAC) is based on the roles that users assume in a
system rather than the user’s identity. Typically, RBAC models define a role as a job function
within an organization. RBAC systems assign access rights to roles instead of individual
users. In turn, users are assigned to different roles, either statically or dynamically, according
to their responsibilities.

RBAC now enjoys widespread commercial use and remains an area of active research. The
National Institute of Standards and Technology (NIST) has issued a standard, FIPS PUB 140-
3 (Security Requirements for Cryptographic Modules, March 2019), that requires support for
access control and administration through roles.

The relationship of users to roles is many to many, as is the relationship of roles to resources,
or system objects (see Figure 4.6). The set of users changes, in some environments
frequently, and the assignment of a user to one or more roles may also be dynamic. The set of
roles in the system in most environments is relatively static, with only occasional additions or
deletions. Each role will have specific access rights to one or more resources. The set of
resources and the specific access rights associated with a particular role are also likely to
change infrequently.

Figure 4.6 Users, Roles, and Resources




We can use the access matrix representation to depict the key elements of an RBAC system
in simple terms, as shown in Figure 4.7. The upper matrix relates individual users to roles.
Typically there are many more users than roles. Each matrix entry is either blank or marked,
the latter indicating that this user is assigned to this role. Note that a single user may be
assigned multiple roles (more than one mark in a row) and multiple users may be assigned to
a single role (more than one mark in a column). The lower matrix has the same structure as
the DAC access control matrix, with roles as subjects. Typically, there are few roles and

                                       Page 211 of 1641

### Visual source notes

RBAC assigns users to roles and roles to resources instead of assigning every permission individually.

[Original PDF p. 211 — asset-p0211-01 no Drive](https://drive.google.com/file/d/1iytfWSiaP3-RRKUDFGatC0h73ozRbO0N/view?usp=drivesdk) `Imagens/computer-security/asset-p0211-01.png` · [Original PDF p. 211 — check-p0211 no Drive](https://drive.google.com/file/d/1JGflOVv1Cqi1A7MUYrNW48MGc68MsP_n/view?usp=drivesdk) `Imagens/computer-security/check-p0211.png`

<!-- PDF_PAGE: 212 -->

# PDF p. 212

many objects, or resources. In this matrix, the entries are the specific access rights enjoyed by
the roles. Note that a role can be treated as an object, allowing the definition of role
hierarchies.

Figure 4.7 Access Control Matrix Representation of RBAC




RBAC lends itself to an effective implementation of the principle of least privilege, referred
to in Chapter 1. Each role should contain the minimum set of access rights needed for that
role. A user is assigned to a role that enables them to perform only what is required for that
role. Multiple users assigned to the same role enjoy the same minimal set of access rights.

4.6 Role Base Access Control

RBAC Reference Models


                                       Page 212 of 1641

### Visual source notes

One matrix maps users to roles and a second applies roles to objects.

[Original PDF p. 212 — asset-p0212-01 no Drive](https://drive.google.com/file/d/1o40b9eeUrPT4O9v2s8fq4EiyBtECAfNq/view?usp=drivesdk) `Imagens/computer-security/asset-p0212-01.png` · [Original PDF p. 212 — check-p0212 no Drive](https://drive.google.com/file/d/1gwb2vE7Irgen8FmZrEX2qJa6HyqMVXNJ/view?usp=drivesdk) `Imagens/computer-security/check-p0212.png`

<!-- PDF_PAGE: 213 -->

# PDF p. 213

A variety of functions and services can be included under the general RBAC approach. To
clarify the various aspects of RBAC, it is useful to define a set of abstract models of RBAC
functionality.

[SAND96] defines a family of reference models that has served as the basis for ongoing
standardization efforts. This family consists of four models that are related to each other, as
shown in Figure 4.8a and Table 4.4.           contains the minimum functionality for an
RBAC system.              includes the         functionality and adds role hierarchies, which
enable one role to inherit permissions from another role.          includes          and adds
role constraints, which restrict the ways in which the components of an RBAC system may
be configured.          contains the functionality of                    and

Figure 4.8 A Family of Role-Based Access Control Models




Table 4.4 Scope RBAC Models

Models                      Hierarchies              Constraints
                                No                      No
                                Yes                     No
                                No                      Yes
                                Yes                     Yes


Base Model—

                                       Page 213 of 1641

### Verified original source excerpt

**Table 4.4. Scope RBAC Models**

| Models | Hierarchies | Constraints |
| --- | --- | --- |
| RBAC₀ | No | No |
| RBAC₁ | Yes | No |
| RBAC₂ | No | Yes |
| RBAC₃ | Yes | Yes |

### Visual source notes

The RBAC model separates base, hierarchy, constraints, and consolidated models and shows user, role, session, and permission relationships.

[Original PDF p. 213 — asset-p0213-01 no Drive](https://drive.google.com/file/d/1WWqWOVjgwTnsl3psSV_Zo36HrhA0AG6L/view?usp=drivesdk) `Imagens/computer-security/asset-p0213-01.png` · [Original PDF p. 213 — verified-table-0213 no Drive](https://drive.google.com/file/d/1hRfW6Q05ntU6fyKoa0VKEfO31hMuPszW/view?usp=drivesdk) `Imagens/computer-security/verified-table-0213.png` · [Original PDF p. 213 — check-p0213 no Drive](https://drive.google.com/file/d/1rAww8xKbocBjtPmLQDLWXsU_sUVolWoS/view?usp=drivesdk) `Imagens/computer-security/check-p0213.png`

<!-- PDF_PAGE: 214 -->

# PDF p. 214

(b) RBAC models Figure 4.8b, without the role hierarchy and constraints, contains the four types of entities in an system:

- User: An individual who has access to this computer system. Each individual has an associated user ID.
- Role: A named job function within the organization that controls this computer system. Typically, associated with each role is a description of the authority and responsibility conferred on this role and on any user who assumes this role.
- Permission: An approval of a particular mode of access to one or more objects. Equivalent terms are access right , privilege , and authorization .
- Session: A mapping between a user and an activated subset of the set of roles to which the user is assigned.

The arrowed lines in Figure 4.8b indicate relationships, or mappings, with a single arrowhead indicating one and a double arrowhead indicating many. Thus, there is a many-to-many relationship between users and roles: One user may have multiple roles, and multiple users may be assigned to a single role. Similarly, there is a many-to-many relationship between roles and permissions. A session is used to define a temporary one-to-many relationship between a user and one or more of the roles to which the user has been assigned. The user establishes a session with only the roles needed for a particular task; this is an example of the concept of least privilege.

The many-to-many relationships between users and roles and between roles and permissions provide a flexibility and granularity of assignment not found in conventional DAC schemes. Without this flexibility and granularity, there is a greater risk that a user may be granted more access to resources than is needed because of the limited control over the types of access that can be allowed. The NIST RBAC document gives the following examples: Users may need to list directories and modify existing files without creating new files, or they may need to append records to a file without modifying existing records.

## Role Hierarchies-

Role hierarchies provide a means of reflecting the hierarchical structure of roles in an organization. Typically, job functions with greater responsibility have greater authority to access resources. A subordinate job function may have a subset of the access rights of the superior job function. Role hierarchies make use of the concept of inheritance to enable one role to implicitly include access rights associated with a subordinate role.

Figure 4.9 is an example of a diagram of a role hierarchy. By convention, subordinate roles are lower in the diagram. A line between two roles implies that the upper role includes all of the access rights of the lower role, as well as other access rights not available to the lower role. One role can inherit access rights from multiple subordinate roles. For example, in Figure 4.9, the Project Lead role includes all of the access rights of the Production Engineer role and of the Quality Engineer role. More than one role can inherit from the same subordinate role. For example, both the Production Engineer role and the Quality Engineer role include all of the access rights of the Engineer role. Additional access rights are also assigned to the Production Engineer Role, and a different set of additional access rights are assigned to the Quality Engineer role. Thus, these two roles have overlapping access rights, namely the access rights they share with the Engineer role.

Figure 4.9 Example of Role Hierarchy

<!-- PDF_PAGE: 215 -->

# PDF p. 215

Constraints—

Constraints provide a means of adapting RBAC to the specifics of administrative and security
policies in an organization. A role constraint is a defined relationship among roles or a
condition related to roles. [SAND96] lists the following types of constraints: mutually
exclusive roles, cardinality, and prerequisite roles.

Mutually exclusive roles are roles such that a user can be assigned to only one role in the
set. This limitation could be a static one or it could be dynamic in the sense that a user could
be assigned only one of the roles in the set for a session. The mutually exclusive constraint
supports a separation of duties and capabilities within an organization. This separation can be
reinforced or enhanced by use of mutually exclusive permission assignments. With this
additional constraint, a mutually exclusive set of roles has the following properties:

   1. A user can be assigned to only one role in the set (either during a session or
      statically).
   2. Any permission (access right) can be granted to only one role in the set.

Thus, the mutually exclusive roles in the set have non overlapping permissions. If two users
are assigned to different roles in the set, then the users have non-overlapping permissions
while assuming those roles. The purpose of mutually exclusive roles is to increase the
difficulty of collusion among individuals of different skills or divergent job functions to
thwart security policies.

Cardinality refers to setting a maximum number with respect to roles. One such constraint is
to set a maximum number of users who can be assigned to a given role. For example, a
project leader role or a department head role might be limited to a single user. The system
could also impose a constraint on the number of roles that a user is assigned to or the number
of roles a user can activate for a single session. Another form of constraint is to set a

                                       Page 215 of 1641

### Visual source notes

The role hierarchy for the engineering department includes a director, project leads, engineering specializations, and engineer roles.

[Original PDF p. 215 — asset-p0215-01 no Drive](https://drive.google.com/file/d/19gtWW3DIXb9ye6NoHOqJMaqpFuaGA32b/view?usp=drivesdk) `Imagens/computer-security/asset-p0215-01.png` · [Original PDF p. 215 — check-p0215 no Drive](https://drive.google.com/file/d/1Y4iTAA7mfd0bomdBdPBRXAvWkJKBsiD_/view?usp=drivesdk) `Imagens/computer-security/check-p0215.png`

<!-- PDF_PAGE: 216 -->

# PDF p. 216

maximum number of roles that can be granted a particular permission; this might be a
desirable risk mitigation technique for a sensitive or powerful permission.

A system might be able to specify a prerequisite role, which dictates that a user can only be
assigned to a particular role if it is already assigned to some other specified role. A
prerequisite can be used to structure the implementation of the least privilege concept. In a
hierarchy, it might be required that a user can be assigned to a senior (higher) role only if the
user is already assigned an immediately junior (lower) role. For example, in Figure 4.9 a user
assigned to a Project Lead role must also be assigned to the subordinate Production Engineer
and Quality Engineer roles. Then, if the user does not need all of the permissions of the
Project Lead role for a given task, the user can invoke a session using only the required
subordinate role. Note that the use of prerequisites tied to the concept of hierarchy requires
the          model.




                                       Page 216 of 1641

[Original PDF p. 216 — check-p0216 no Drive](https://drive.google.com/file/d/1BQd1KFCjYQC94AfaNcaW8_mV0H9vkPiY/view?usp=drivesdk) `Imagens/computer-security/check-p0216.png`

<!-- PDF_PAGE: 217 -->

# PDF p. 217

## 4.7 Attribute-Based Access Control

A relatively recent development in access control technology is the attribute-based access control (ABAC) model. An ABAC model can define authorizations that express conditions on properties of both the resource and the subject. For example, consider a configuration in which each resource has an attribute that identifies the subject that created the resource. Then, a single access rule can specify the ownership privilege for all the creators of every resource. The strength of the ABAC approach is its flexibility and expressive power. [PLAT13] points out that the main obstacle to its adoption in real systems has been concern about the performance impact of evaluating predicates on both resource and user properties for each access. However, for applications such as cooperating Web services and cloud computing, this increased performance cost is less noticeable because there is already a relatively high performance cost for each access. Thus, Web services have been pioneering technologies for implementing ABAC models, especially through the introduction of the eXtensible Access Control Markup Language (XACML) [BEUC13], and there is considerable interest in applying the ABAC model to cloud services [IQBA12, YANG12].

There are three key elements to an ABAC model: attributes, which are defined for entities in a configuration; a policy model, which defines the ABAC policies; and the architecture model, which applies to policies that enforce access co

<!-- PDF_PAGE: 218 -->

# PDF p. 218

## Attributes

Attributes are characteristics that define specific aspects of the subject, object, environment conditions, and/or requested operations that are predefined and preassigned by an authority. Attributes contain information that indicates the class of information given by the attribute, a name, and a value (e.g., ).

The following are the three types of attributes in the ABAC model:

- Subject attributes: A subject is an active entity (e.g., a user, an application, a process, or a device) that causes information to flow among objects or changes the system state. Each subject has associated attributes that define the identity and characteristics of the subject. Such attributes may include the subject's identifier, name, organization, job title, and so on. A subject's role can also be viewed as an attribute.
- Object attributes: An object, also referred to as a resource , is a passive (in the context of the given request) information system-related entity (e.g., devices, files, records, tables, processes, programs, networks, domains) containing or receiving information. As with subjects, objects have attributes that can be leveraged to make access control decisions. A Microsoft Word document, for example, may have attributes such as title, subject, date, and author. Object attributes can often be extracted from the metadata of the object. In particular, a variety of Web service metadata attributes may be relevant for access control purposes, such as ownership, service taxonomy, or even Quality of Service (QoS) attributes.
- Environment attributes: These attributes have so far been largely ignored in most access control policies. They describe the operational, technical, and even situational environment or context in which the information access occurs. For example, attributes, such as current date and time, the current virus/hacker activities, and the network's security level (e.g., Internet vs. intranet), are not associated with a particular subject nor a resource but may nonetheless be relevant in applying an access control policy.

ABAC is a logical access control model that is distinguishable because it controls access to objects by evaluating rules against the attributes of entities (subject and object), operations, and the environment relevant to a request. ABAC relies upon the evaluation of attributes of the subject, attributes of the object, and a formal relationship or access control rule defining the allowable operations for subject-object attribute combinations in a given environment. All ABAC solutions contain these basic core capabilities to evaluate attributes and enforce rules or relationships between those attributes. ABAC systems are capable of enforcing DAC, RBAC, and MAC concepts. ABAC enables fine-grained access control, which allows for a higher number of discrete inputs into an access control decision, providing a bigger set of possible combinations of those variables to reflect a larger and more definitive set of possible rules, policies, or restrictions on access. Thus, ABAC allows an unlimited number of attributes to be combined to satisfy any access control rule. Moreover, ABAC systems can be implemented to satisfy a wide array of requirements from basic access control lists through advanced expressive policy models that fully leverage the flexibility of ABAC.

<!-- PDF_PAGE: 219 -->

# PDF p. 219

ABAC Logical Architecture
Figure 4.10 illustrates in a logical architecture the essential components of an ABAC system.
An access by a subject to an object proceeds according to the following steps:

   1. A subject requests access to an object. This request is routed to an access control
      mechanism.
   2. The access control mechanism is governed by a set of rules (2a) that are defined by a
      preconfigured access control policy. Based on these rules, the access control
      mechanism assesses the attributes of the subject (2b), object (2c), and current
      environmental conditions (2d) to determine authorization.
   3. The access control mechanism grants the subject access to the object if access is
      authorized and denies access if it is not authorized.

Figure 4.10 ABAC Scenario




It is clear from the logical architecture that there are four independent sources of information
used for the access control decision. The system designer can decide which attributes are
important for access control with respect to subjects, objects, and environmental conditions.
The system designer or other authority can then define access control policies, in the form of

                                       Page 219 of 1641

### Visual source notes

ABAC reaches permit or deny by evaluating subject, object, and environmental attributes against policy.

[Original PDF p. 219 — asset-p0219-01 no Drive](https://drive.google.com/file/d/1kaU8lroWqK-l7sBnUjuNt66GYA1Ls1VT/view?usp=drivesdk) `Imagens/computer-security/asset-p0219-01.png` · [Original PDF p. 219 — check-p0219 no Drive](https://drive.google.com/file/d/1cw4PpbY1vidrNZeKoPBNsi4oHm3qvlV1/view?usp=drivesdk) `Imagens/computer-security/check-p0219.png`

<!-- PDF_PAGE: 220 -->

# PDF p. 220

rules, for any desired combination of attributes of subject, object, and environmental
conditions. It should be evident that this approach is very powerful and flexible. However,
the cost, both in terms of the complexity of the design and implementation and in terms of the
performance impact, is likely to exceed that of other access control approaches. This is a
trade-off that the system authority must make.

Figure 4.11, taken from NIST SP 800-162 [Guide to Attribute Based Access Control (ABAC)
Definition and Considerations, January 2014], provides a useful way of grasping the scope of
an ABAC model compared to a DAC model using access control lists (ACLs). This figure
not only illustrates the relative complexity of the two models, but also clarifies the trust
requirements of the two models. A comparison of representative trust relationships (indicated
by arrowed lines) for ACL use and ABAC use shows that there are many more complex trust
relationships required for ABAC to work properly. Ignoring the commonalities in both parts
of Figure 4.11, one can observe that with ACLs the root of trust is with the object owner, who
ultimately enforces the object access rules by provisioning access to the object through
addition of a user to an ACL. In ABAC, the root of trust is derived from many sources of
which the object owner has no control, such as Subject Attribute Authorities, Policy
Developers, and Credential Issuers. Accordingly, SP 800-162 recommended that an
enterprise governance body be formed to manage all identity, credential, and access
management capability deployment and operation and that each subordinate organization
maintain a similar body to ensure consistency in managing the deployment and paradigm
shift associated with enterprise ABAC implementation. Additionally, it is recommended that
an enterprise develop a trust model that can be used to illustrate the trust relationships and
help determine ownership and liability of information and services, needs for additional
policy and governance, and requirements for technical solutions to validate or enforce trust
relationships. The trust model can be used to help influence organizations to share their
information with clear expectations of how that information will be used and protected and to
be able to trust the information and attribute and authorization assertions coming from other
organizations.
Figure 4.11 ACL and ABAC Trust Relationships




                                      Page 220 of 1641

[Original PDF p. 220 — check-p0220 no Drive](https://drive.google.com/file/d/1U-fXBGEJNQUcOvXiEb-QkrYI-psCPK3b/view?usp=drivesdk) `Imagens/computer-security/check-p0220.png`

<!-- PDF_PAGE: 221 -->

# PDF p. 221

### Visual source notes

The trust chains separate identity, authentication, authorization decisions, and enforcement, with ABAC adding attributes beyond ACLs.

[Original PDF p. 221 — asset-p0221-01 no Drive](https://drive.google.com/file/d/1Asv5QRSoqo0vbrU3uUpPJs5irgZajX3_/view?usp=drivesdk) `Imagens/computer-security/asset-p0221-01.png` · [Original PDF p. 221 — check-p0221 no Drive](https://drive.google.com/file/d/1rkRFRpTSlvTr4MDEJYfpEheXzME5XQ5p/view?usp=drivesdk) `Imagens/computer-security/check-p0221.png`

<!-- PDF_PAGE: 222 -->

# PDF p. 222

## ABAC Policies

A policy is a set of rules and relationships that govern allowable behavior within an organization, based on the privileges of subjects and how resources or objects are to be protected under which environment conditions. In turn, privileges represent the authorized behavior of a subject; they are defined by an authority and embodied in a policy. Other terms that are commonly used instead of privileges are rights , authorizations , and entitlements . Policy is typically written from the perspective of the object that needs protecting and the privileges available to subjects.

We now define an ABAC policy model based on the model presented in [YUAN05]. The following conventions are used:

1. S, O, and E are subjects, objects, and environments, respectively.
2. and are the predefined attributes for subjects, objects, and environments, respectively.
3. , , and are attribute assignment relations for subject s , object o , and environment e , respectively:
1. ATTR( s ) ⊆ SA 1 × SA 2 × ... × SA K 2. ATTR( o ) ⊆ OA 1 × OA 2 × ... × OA M 3. ATTR( e ) ⊆ EA 1 × EA 2 × ... × EA N

We also use the function notation for the value assignment of individual attributes. For example:

```
Role( s ) = 'Service Consumer'ServiceOwner( o ) = 'XYZ, Inc.'CurrentDate( e ) = ' 01-232005'
```

4. In the most general form, a Policy Rule, which decides on whether a subject s can access an object o in a particular environment e , is a Boolean function of the attributes of s , o , and e :

```
Rule: can_access ( s , o , e ) ← f (ATTR( s ), ATTR( o ), ATTR( e ))
```

Given all the attribute assignments of s , o , and e , if the function's evaluation is true, then the access to the resource is granted; otherwise, the access is denied.

5. A policy rule base or policy store may consist of a number of policy rules covering many subjects and objects within a security domain. The access control decision process in essence amounts to the evaluation of applicable policy rules in the policy store.

Now consider the example of an online entertainment store that streams movies to users for a flat monthly fee. We will use this example to contrast RBAC and ABAC approaches. The store must enforce the following access control policy based on the user's age and the movie's content rating:

| Movie Rating   | Users Allowed Access   |
|----------------|------------------------|
| R              | Age 17 and older       |

### Original PDF monospaced lines

```text
01-23-2005”
```

<!-- PDF_PAGE: 223 -->

# PDF p. 223

PG-13                             Age 13 and older
             G                                  Everyone



In an RBAC model, every user would be assigned one of three roles: Adult, Juvenile, or
Child, possibly during registration. There would be three permissions created: Can view R-
rated movies, Can view PG-13-rated movies, and Can view G-rated movies. The Adult role
gets assigned with all three permissions, the Juvenile role gets Can view PG-13-rated movies
and Can view G-rated movies permissions, and the Child role gets the Can view G-rated
movies permission only. Both the user-to-role and permission-to-role assignments are manual
administrative tasks.

The ABAC approach to this application does not need to explicitly define roles. Instead,
whether a user u can access or view a movie m (in a security environment e, which is ignored
here) would be resolved by evaluating a policy rule such as the following:

R1:can_access(u, m, e) ←   (Age(u) ≥ 17 ∧ Rating(m)∈{R, PG-
13, G}) ∨   (Age(u) ≥ 13 ∧ Age(u) < 17 ∧ Rating(m) ∈ {PG-
13, G}) ∨   (Age(u) < 13 ∧ Rating(m) ∈ {G})

where Age and Rating are the subject attribute and the object attribute, respectively. The
advantage of the ABAC model shown here is that it eliminates the definition and
management of static roles, hence eliminating the need for the administrative tasks for user-
to-role assignment and permission-to-role assignment.

The advantage of ABAC is more clearly seen when we impose finer-grained policies. For
example, suppose movies are classified as either New Release or Old Release, based on
release date compared to the current date, and users are classified as Premium User and
Regular User, based on the fee they pay. We would like to enforce a policy that only
premium users can view new movies. For the RBAC model, we would have to double the
number of roles, distinguish each user by age and fee, and double the number of separate
permissions.

In general, if there are K subject attributes and M object attributes, and if for each attribute
Range( ) denotes the range of possible values it can take, then the respective number of roles
and permissions required for an RBAC model are:
                           𝐾                         𝑀

                          ∏ Range (𝑆𝐴𝑘 ) and ∏ Range (𝑆𝐴𝑚 )
                          𝑘=1                      𝑚=1

Thus, we can see that as the number of attributes increases to accommodate finer-grained
policies, the number of roles and permissions grows exponentially. In contrast, the ABAC
model deals with additional attributes in an efficient way. For this example, the policy R1
defined previously still applies. We need two new rules:

R2:can_access(u, m, e) ←   (MembershipType(u) = Premium) ∨   (MembershipTyp
e(u) = Regular ∧ MovieType(m) = OldRelease)R3:can_access(u, m, e) ← R1 ∧ R2




                                       Page 223 of 1641

### Structured original table

| PG-13   | Age 13 and older   |
|---------|--------------------|
| G       | Everyone           |

[Original PDF p. 223 — check-p0223 no Drive](https://drive.google.com/file/d/1PBF4Z5cDU1qMEKNf1RnRZpQ0c8qvj11c/view?usp=drivesdk) `Imagens/computer-security/check-p0223.png`

<!-- PDF_PAGE: 224 -->

# PDF p. 224

With the ABAC model, it is also easy to add environmental attributes. Suppose we wish to add a new policy rule that is expressed in words as follows: Regular users are allowed to view new releases in promotional periods . This would be difficult to express in an RBAC model. In an ABAC model, we only need to add a conjunctive (AND) rule that checks to see if the environmental attribute today's date falls in a promotional period.

<!-- PDF_PAGE: 225 -->

# PDF p. 225

## 4.8 Identity, Credential, and Access Management

We now examine some concepts that are relevant to an access control approach centered on attributes. This section provides an overview of the concept of identity, credential, and access management (ICAM) . Section 4.9 will discuss the use of a trust framework for exchanging attributes.

ICAM is a comprehensive approach to managing and implementing digital identities (and associated attributes), credentials, and access control. ICAM has been developed by the U.S. government but is not only applicable to government agencies, but also may be deployed by enterprises looking for a unified approach to access control. ICAM is designed to:

- Create trusted digital identity representations of individuals and what the ICAM documents refer to as nonperson entities (NPEs). The latter include processes, applications, and automated devices seeking access to a resource.
- Bind those identities to credentials that may serve as a proxy for the individual or NPE in access transactions. A credential is an object or data structure that authoritatively binds an identity (and optionally, additional attributes) to a token possessed and controlled by a subscriber.
- Use the credentials to provide authorized access to an agency's resources.

Figure 4.12 provides an overview of the logical components of an ICAM architecture. We will examine each of the main components in the following subsections.

Figure 4.12 Identity, Credential, and Access Management (ICAM)



### Visual source notes

Identity, Credential, and Access Management (ICAM) connects credential issuance, identity lifecycle, access management, and federation.

[Original PDF p. 225 — asset-p0225-01 no Drive](https://drive.google.com/file/d/1AEHlQmEO8jW1i_tiLT7sNF0tYjMTVwSb/view?usp=drivesdk) `Imagens/computer-security/asset-p0225-01.png` · [Original PDF p. 225 — check-p0225 no Drive](https://drive.google.com/file/d/1RkZ0_SAxuJ4fxax8xRD3FMotJoQZb473/view?usp=drivesdk) `Imagens/computer-security/check-p0225.png`

<!-- PDF_PAGE: 226 -->

# PDF p. 226

## Identity Management

Identity management is concerned with assigning attributes to a digital identity and connecting that digital identity to an individual or NPE. The goal is to establish a trustworthy digital identity that is independent of a specific application or context. The traditional, and still most common, approach to access control for applications and programs is to create a digital representation of an identity for the specific use of the application or program. As a result, maintenance and protection of the identity itself is treated as secondary to the mission associated with the application. Further, there is considerable overlap in effort in establishing these application-specific identities.

Unlike accounts used to log on to networks, systems, or applications, enterprise identity records are not tied to job title, job duties, location, or whether access is needed to a specific system. Those items may become attributes tied to an enterprise identity record and may also become part of what uniquely identifies an individual in a specific application. Access control decisions will be based on the context and relevant attributes of a user-not solely their identity. The concept of an enterprise identity is that individuals will have a single digital representation of themselves that can be leveraged across departments and agencies for multiple purposes, including access control.

Figure 4.12 depicts the key functions involved in identity management. Establishment of a digital identity typically begins with collecting identity data as part of an enrollment process. A digital identity is often composed of a set of attributes that when aggregated uniquely identify a user within a system or an enterprise. In order to establish trust in the individual represented by a digital identity, an agency may also conduct a background investigation. Attributes about an individual may be stored in various authoritative sources within an agency and linked to form an enterprise view of the digital identity. This digital identity may then be provisioned into applications in order to support physical and logical access (part of Access Management) and de-provisioned when access is no longer required.

A final element of identity management is lifecycle management, which includes the following:

- Mechanisms, policies, and procedures for protecting personal identity information
- Controlling access to identity data
- Techniques for sharing authoritative identity data with applications that need it
- Revocation of an enterprise identity

<!-- PDF_PAGE: 227 -->

# PDF p. 227

## Credential Management

As mentioned, a credential is an object or data structure that authoritatively binds an identity (and optionally, additional attributes) to a token possessed and controlled by a subscriber. Examples of credentials are smart cards, private/public cryptographic keys, and digital certificates. Credential management is the management of the life cycle of the credential. Credential management encompasses the following five logical components:

1. An authorized individual sponsors an individual or entity for a credential to establish the need for the credential. For example, a department supervisor sponsors a department employee.
2. The sponsored individual enrolls for the credential, a process which typically consists of identity proofing and the capture of biographic and biometric data. This step may also involve incorporating authoritative attribute data, maintained by the identity management component.
3. A credential is produced. Depending on the credential type, production may involve encryption, the use of a digital signature, the production of a smartcard, or other functions.
4. The credential is issued to the individual or NPE.
5. Finally, a credential must be maintained over its life cycle, which might include revocation, reissuance/replacement, reenrollment, expiration, personal identification number (PIN) reset, suspension, or reinstatement.

<!-- PDF_PAGE: 228 -->

# PDF p. 228

## Access Management

The access management component deals with the management and control of the ways entities are granted access to resources. It covers both logical and physical access and may be internal to a system or an external element. The purpose of access management is to ensure that the proper identity verification is made when an individual attempts to access securitysensitive buildings, computer systems, or data. The access control function makes use of credentials presented by those requesting access and the digital identity of the requestor. Three support elements are needed for an enterprise-wide access control facility:

- Resource management: This element is concerned with defining rules for a resource that requires access control. The rules would include credential requirements and what user attributes, resource attributes, and environmental conditions are required for access of a given resource for a given function.
- Privilege management: This element is concerned with establishing and maintaining the entitlement or privilege attributes that comprise an individual's access profile. These attributes represent features of an individual that can be used as the basis for determining access decisions to both physical and logical resources. Privileges are considered attributes that can be linked to a digital identity.
- Policy management: This element governs what is allowable and unallowable in an access transaction. That is, given the identity and attributes of the requestor, the attributes of the resource or object, and environmental conditions, a policy specifies what actions this user can perform on this object.

<!-- PDF_PAGE: 229 -->

# PDF p. 229

## Identity Federation

Identity federation addresses two questions:

1. How do you trust identities of individuals from external organizations who need access to your systems?
2. How do you vouch for identities of individuals in your organization when they need to collaborate with external organizations?

Identity federation is a term used to describe the technology, standards, policies, and processes that allow an organization to trust digital identities, identity attributes, and credentials created and issued by another organization. We will discuss identity federation in the following section.

<!-- PDF_PAGE: 230 -->

# PDF p. 230

## 4.9 Trust Frameworks

The interrelated concepts of trust, identity, and attributes have become core concerns of Internet businesses, network service providers, and large enterprises. These concerns can clearly be seen in the e-commerce setting. For efficiency, privacy, and legal simplicity, parties to transactions generally apply the need-to-know principle: What do you need to know about someone in order to deal with them? The answer varies from case to case and includes such attributes as professional registration or license number, organization and department, staff ID, security clearance, customer reference number, credit card number, unique health identifier, allergies, blood type, Social Security number, address, citizenship status, social networking handle, pseudonym, and so on. The attributes of an individual that must be known and verified to permit a transaction depend on context.

The same concern for attributes is increasingly important for all types of access control situations, not just the e-business context. For example, an enterprise may need to provide access to resources for customers, users, suppliers, and partners. Depending on context, access will be determined not just by identity, but by the attributes of the requestor and the resource.

<!-- PDF_PAGE: 231 -->

# PDF p. 231

## Traditional Identity Exchange Approach

Online or network transactions involving parties from different organizations, or between an organization and an individual user such as an online customer, generally require the sharing of identity information. This information may include a host of associated attributes in addition to a simple name or numerical identifier. Both the party disclosing the information and the party receiving the information need to have a level of trust about security and privacy issues related to that information.

Figure 4.13a shows the traditional technique for the exchange of identity information. This involves users developing arrangements with an identity service provider to procure digital identity and credentials and arrangements with parties that provide end-user services and applications and that are willing to rely on the identity and credential information generated by the identity service provider.

Figure 4.13 Identity Information Exchange Approaches

<!-- PDF_PAGE: 232 -->

# PDF p. 232

The arrangement of Figure 4.13a must meet a number of requirements. The relying party
requires that the user has been authenticated to some degree of assurance, that the attributes
imputed to the user by the identity service provider are accurate, and that the identity service
provider is authoritative for those attributes. The identity service provider requires assurance
that it has accurate information about the user and that, if it shares information, the relying
party will use it in accordance with contractual terms and conditions and the law. The user
requires assurance that the identity service provider and relying party can be entrusted with
sensitive information and that they will abide by the user’s preferences and respect the user’s


                                       Page 232 of 1641

### Visual source notes

Identity trust frameworks add providers, accreditation, and dispute handling to the identity information exchange.

[Original PDF p. 232 — asset-p0232-01 no Drive](https://drive.google.com/file/d/11h3fjpSgP7iOyq1ek_rj_Y7H5lkveqoG/view?usp=drivesdk) `Imagens/computer-security/asset-p0232-01.png` · [Original PDF p. 232 — check-p0232 no Drive](https://drive.google.com/file/d/1bj4qbOuU64GBO8e0qNsHYTlIwrFlRaht/view?usp=drivesdk) `Imagens/computer-security/check-p0232.png`

<!-- PDF_PAGE: 233 -->

# PDF p. 233

privacy. Most importantly, all the parties want to know if the practices described by the other
parties are actually those implemented by the parties, and how reliable those parties are.




                                       Page 233 of 1641

[Original PDF p. 233 — check-p0233 no Drive](https://drive.google.com/file/d/1wBgoZf1fFlSbWr5zo9L0Q2FjGFRjvvhp/view?usp=drivesdk) `Imagens/computer-security/check-p0233.png`

<!-- PDF_PAGE: 234 -->

# PDF p. 234

Open Identity Trust Framework
Without some universal standard and framework, the arrangement of Figure 4.13a must be
replicated in multiple contexts. A far preferable approach is to develop an open, standardized
approach to trustworthy identity and attribute exchange. In the remainder of this section, we
examine such an approach that is gaining increasing acceptance.

Unfortunately, this topic is burdened with numerous acronyms, so it is best to begin with a
definition of the most important of these:

   •   OpenID: This is an open standard that allows users to be authenticated by certain
       cooperating sites (known as Relying Parties) using a third-party service, eliminating
       the need for Webmasters to provide their own ad hoc systems and allowing users to
       consolidate their digital identities. Users may create accounts with their preferred
       OpenID identity providers and then use those accounts as the basis for signing on to
       any website that accepts OpenID authentication.
   •   OIDF: The OpenID Foundation is an international nonprofit organization of
       individuals and companies committed to enabling, promoting, and protecting OpenID
       technologies. OIDF assists the community by providing needed infrastructure and
       help in promoting and supporting expanded adoption of OpenID.
   •   ICF: The Information Card Foundation is a nonprofit community of companies and
       individuals working together to evolve the Information Card ecosystem. Information
       Cards are personal digital identities people can use online and are the key component
       of identity metasystems. Visually, each Information Card has a card-shaped picture
       and a card name associated with it that enable people to organize their digital
       identities and to easily select one they want to use for any given interaction.
   •   OITF: The Open Identity Trust Framework is a standardized, open specification of a
       trust framework for identity and attribute exchange, developed jointly by OIDF and
       ICF.
   •   OIX: The Open Identity Exchange Corporation is an independent, neutral,
       international provider of certification trust frameworks conforming to the Open
       Identity Trust Frameworks model.
   •   AXN: An Attribute Exchange Network (AXN) is an online Internet-scale gateway for
       identity service providers and relying parties to efficiently access user-asserted,
       permissioned, and verified online identity attributes in high volumes at affordable
       costs.

System managers need to be able to trust that the attributes associated with a subject or an
object are authoritative and are exchanged securely. One approach to providing that trust
within an organization is the ICAM model, specifically the ICAM components (see Figure
4.12). Combined with an identity federation functionality that is shared with other
organizations, attributes can be exchanged in a trustworthy fashion, supporting secure access
control.

In digital identity systems, a trust framework functions as a certification program. It enables
a party who accepts a digital identity credential (called the relying party) to trust the identity,
security, and privacy policies of the party who issues the credential (called the identity
service provider) and vice versa. More formally, OIX defines a trust framework as a set of
verifiable commitments from each of the various parties in a transaction to their counter-
parties. These commitments include (1) controls (including regulatory and contractual
obligations) to help ensure that commitments are delivered and (2) remedies for failure to

                                        Page 234 of 1641

[Original PDF p. 234 — check-p0234 no Drive](https://drive.google.com/file/d/1UMVe6Uw4G4_aP3DmQ-ccyfiMpzM0S5e3/view?usp=drivesdk) `Imagens/computer-security/check-p0234.png`

<!-- PDF_PAGE: 235 -->

# PDF p. 235

meet such commitments. A trust framework is developed by a community whose members
have similar goals and perspectives. It defines the rights and responsibilities of that
community’s participants, specifies the policies and standards specific to the community, and
defines the community-specific processes and procedures that provide assurance. Different
trust frameworks can exist, and sets of participants can tailor trust frameworks to meet their
particular needs.

Figure 4.13b shows the elements involved in the OITF. Within any given organization or
agency, the following roles are part of the overall framework:

   •   Relying parties (RPs): Also called service providers, these are entities delivering
       services to specific users. RPs must have confidence in the identities and/or attributes
       of their intended users and must rely upon the various credentials presented to evince
       those attributes and identities.
   •   Subjects: These are users of an RP’s services, including customers, employees,
       trading partners, and subscribers.
   •   Attribute providers (APs): APs are entities acknowledged by the community of
       interest as being able to verify given attributes as presented by subjects and which are
       equipped through the AXN to create conformant attribute credentials according to the
       rules and agreements of the AXN. Some APs will be sources of authority for certain
       information; more commonly APs will be brokers of derived attributes.
   •   Identity providers (IDPs): Also called identity service providers, these are entities
       able to authenticate user credentials and to vouch for the names (or pseudonyms or
       handles) of subjects, and which are equipped through the AXN or some other
       compatible Identity and Access Management (IDAM) system to create digital
       identities that may be used to index user attributes.

There are also the following important support elements as part on an AXN:

   •   Assessors: Assessors evaluate identity service providers and RPs and certify that they
       are capable of following the OITF provider’s blueprint.
   •   Auditors: These entities may be called on to check that parties’ practices have been
       in line with what was agreed for the OITF.
   •   Dispute resolvers: These entities provide arbitration and dispute resolution under
       OIX guidelines.
   •   Trust framework providers: A trust framework provider is an organization that
       translates the requirements of policymakers into a blueprint for a trust framework that
       it then proceeds to build, doing so in a way that is consistent with the minimum
       requirements set out in the OITF specification. In almost all cases, there will be a
       reasonably obvious candidate organization to take on this role for each industry sector
       or large organization that decides it is appropriate to interoperate with an AXN.

The solid arrowed lines in Figure 4.13b indicate agreements with the trust framework
provider for implementing technical, operations and legal requirements. The dashed arrowed
lines indicate other agreements potentially affected by these requirements. In general terms,
the model illustrated in Figure 4.13b would operate in the following way. Responsible
persons within participating organizations determine the technical, operational, and legal
requirements for exchanges of identity information that fall under their authority. They then
select OITF providers to implement these requirements. These OITF providers translate the
requirements into a blueprint for a trust framework that may include additional conditions of
the OITF provider. The OITF provider vets identity service providers and RPs and contracts
with them to follow its trust framework requirements when conducting exchanges of identity

                                      Page 235 of 1641

[Original PDF p. 235 — check-p0235 no Drive](https://drive.google.com/file/d/1dexf8FCqzrFGLHUtb7eAtNYfVHeu_9VL/view?usp=drivesdk) `Imagens/computer-security/check-p0235.png`

<!-- PDF_PAGE: 236 -->

# PDF p. 236

information. The contracts carry provisions relating to dispute resolvers and auditors for
contract interpretation and enforcement.




                                       Page 236 of 1641

[Original PDF p. 236 — check-p0236 no Drive](https://drive.google.com/file/d/10Bgu2ys34BKsjIo2iWm-IaZ1R7bHl8Rd/view?usp=drivesdk) `Imagens/computer-security/check-p0236.png`

<!-- PDF_PAGE: 237 -->

# PDF p. 237

## 4.10 Case Study: RBAC System for a Bank

The Dresdner Bank has implemented an RBAC system that serves as a useful practical example [SCHA01]. The bank uses a variety of computer applications. Many of these were initially developed for a mainframe environment; some of these older applications are now supported on a client-server network, while others remain on mainframes. There are also newer applications on servers. Prior to 1990, a simple DAC system was used on each server and mainframe. Administrators maintained a local access control file on each host and defined the access rights for each employee on each application on each host. This system was cumbersome, time-consuming, and error-prone. To improve the system, the bank introduced an RBAC scheme, which is systemwide and in which the determination of access rights is compartmentalized into three different administrative units for greater security.

Roles within the organization are defined by a combination of official position and job function. Table 4.5a provides examples. This differs somewhat from the concept of role in the NIST standard, in which a role is defined by a job function. To some extent, the difference is a matter of terminology. In any case, the bank's role structuring leads to a natural means of developing an inheritance hierarchy based on official position. Within the bank, there is a strict partial ordering of official positions within each organization, reflecting a hierarchy of responsibility and power. For example, the positions Head of Division, Group Manager, and Clerk are in descending order. When the official position is combined with job function, there is a resulting ordering of access rights, as indicated in Table 4.5b. Thus, the financial analyst/Group Manager role (role B) has more access rights than the financial analyst/Clerk role (role A). The table indicates that role B has as many or more access rights than role A in three applications and has access rights to a fourth application. On the other hand, there is no hierarchical relationship between office banking/Group Manager and financial analyst/Clerk because they work in different functional areas. We can therefore define a role hierarchy in which one role is superior to another if its position is superior and their functions are identical. The role hierarchy makes it possible to economize on access rights definitions, as suggested in Table 4.5c.

Table 4.5 Functions and Roles for Banking Example

| Role   | Function           | Official Position   |
|--------|--------------------|---------------------|
| A      | financial analyst  | Clerk               |
| B      | financial analyst  | Group Manager       |
| C      | financial analyst  | Head of Division    |
| D      | financial analyst  | Junior              |
| E      | financial analyst  | Senior              |
| F      | financial analyst  | Specialist          |
| G      | financial analyst  | Assistant           |
| …      | …                  | …                   |
| X      | share technician   | Clerk               |
| Y      | support e-commerce | Junior              |

[Original PDF p. 237 — check-p0237 no Drive](https://drive.google.com/file/d/134MQn8fpWQ8wFBTkNvZvi7VsBFznXgow/view?usp=drivesdk) `Imagens/computer-security/check-p0237.png`

<!-- PDF_PAGE: 238 -->

# PDF p. 238

| Z   | office banking   | Head of Division   |
|-----|------------------|--------------------|

## a) Functions and Official Positions

| Role   | Application                  | Access Right           |
|--------|------------------------------|------------------------|
| A      | money market instruments     | 1, 2, 3, 4             |
| A      | derivatives trading          | 1, 2, 3, 7, 10, 12     |
| A      | interest instruments         | 1, 4, 8, 12, 14, 16    |
| B      | money market instruments     | 1, 2, 3, 4, 7          |
| B      | derivatives trading          | 1, 2, 3, 7, 10, 12, 14 |
| B      | interest instruments         | 1, 4, 8, 12, 14, 16    |
| B      | private consumer instruments | 1, 2, 4, 7             |
| …      | …                            | …                      |

## (b) Permission Assignments

| Role   | Application                  | Access Right        |
|--------|------------------------------|---------------------|
| A      | money market instruments     | 1, 2, 3, 4          |
| A      | derivatives trading interest | 1, 2, 3, 7, 10, 12  |
| A      | instruments                  | 1, 4, 8, 12, 14, 16 |
| B      | money market instruments     | 7                   |
| B      | derivatives trading          | 14                  |
| B      | private consumer instruments | 1, 2, 4, 7          |
| …      | …                            | …                   |

## (c) Permission Assignment with Inheritance

In the original scheme, the direct assignment of access rights to the individual user occurred at the application level and was associated with the individual application. In the new scheme, an application administration determines the set of access rights associated with each individual application. However, a given user performing a given task may not be permitted all of the access rights associated with the application. When a user invokes an application, the application grants access on the basis of a centrally provided security profile. A separate authorization administration associates access rights with roles, and creates the security profile for use on the basis of the user's role.

A user is statically assigned a role. In principle (in this example), each user may be statically assigned up to four roles and select a given role for use in invoking a particular application. This corresponds to the NIST concept of session. In practice, most users are statically assigned a single role based on the user's position and job function.

All of these ingredients are depicted in Figure 4.14. The Human Resource Department assigns a unique User ID to each employee who will be using the system. Based on the user's position and job function, the department also assigns one or more roles to the user. The user/role information is provided to the Authorization Administration, which creates a security profile for each user that associates the User ID and role with a set of access rights. When a user invokes an application, the application consults the security profile for that user to determine what subset of the application's access rights are in force for this user in this role.

<!-- PDF_PAGE: 239 -->

# PDF p. 239

Figure 4.14 Example of Access Control Administration



A role may be used to access several applications. Thus, the set of access rights associated with a role may include access rights that are not associated with one of the applications the user invokes. This is illustrated in Table 4.5b. Role A has numerous access rights, but only a subset of those rights are applicable to each of the three applications that role A may invoke.

Some figures about this system are of interest. Within the bank, there are 65 official positions, ranging from a Clerk in a branch, to the Branch Manager, to a Member of the Board. These positions are combined with 368 different job functions provided by the human resources database. Potentially, there are 23,920 different roles, but the number of roles in current use is about 1,300. This is in line with the experience of other RBAC implementations. On average, 42,000 security profiles are distributed to applications each day by the Authorization Administration module.

### Visual source notes

The banking example separates HR user-role membership, application rights, and role-to-application authorization.

[Original PDF p. 239 — asset-p0239-01 no Drive](https://drive.google.com/file/d/1-_2gsvqMP6po6CQDAxhfhBinlNa-cFL-/view?usp=drivesdk) `Imagens/computer-security/asset-p0239-01.png` · [Original PDF p. 239 — check-p0239 no Drive](https://drive.google.com/file/d/1oOXaJV_iEOMp3sCtSOfy9EKyVe1k0dFd/view?usp=drivesdk) `Imagens/computer-security/check-p0239.png`

<!-- PDF_PAGE: 240 -->

# PDF p. 240

## 4.11 Key Terms, Review Questions, and Problems

## Key Terms

1. access control
2. access control list
3. access management
4. access matrix
5. access right
6. attribute
7. attribute-based access control (ABAC)
8. attribute provider
9. auditor
10. authorizations
11. assessor
12. Bell-LaPadula (BLP) model
13. capability ticket
14. cardinality
15. credential
16. credential management
17. discretionary access control (DAC)
18. dispute resolver
19. entitlements
20. environment attribute
21. group
22. identity
23. identity, credential, and access management (ICAM)
24. identity federation
25. identity management
26. identity service provider
27. kernel mode
28. least privilege
29. mandatory access control (MAC)
30. Mandatory Integrity Control (MIC)
31. multilevel security (MLS)
32. mutually exclusive roles
33. object
34. object attribute
35. OpenID
36. owner
37. permission
38. policy
39. prerequisite role
40. privilege
41. protection domain
42. relying party
43. resource
44. rights

<!-- PDF_PAGE: 241 -->

# PDF p. 241

45. role-based access control (RBAC)
46. role constraints
47. role hierarchies
48. session
49. subject
50. subject attribute
51. trust framework
52. trust framework provider
53. user mode




                               Page 241 of 1641

[Original PDF p. 241 — check-p0241 no Drive](https://drive.google.com/file/d/1rW9stWLtC4OidxAB90c5FnJJOlwgyTxO/view?usp=drivesdk) `Imagens/computer-security/check-p0241.png`

<!-- PDF_PAGE: 242 -->

# PDF p. 242

## Review Questions

1. 4.1 Briefly define the difference between DAC and MAC.
2. 4.2 How does RBAC relate to DAC and MAC?
3. 4.3 List and define the three classes of subject in an access control system.
4. 4.4 In the context of access control, what is the difference between a subject and an object?
5. 4.5 What is an access right?
6. 4.6 What is the difference between an access control list and a capability ticket?
7. 4.7 What is a protection domain?
8. 4.8 Briefly define the four RBAC models of Figure 4.8a.
9. 4.9 List and define the four types of entities in a base model RBAC system.
10. 4.10 Describe three types of role hierarchy constraints.
11. 4.11 Briefly define the three types of attributes in the ABAC model.

<!-- PDF_PAGE: 243 -->

# PDF p. 243

## Problems

1. 4.1 For the DAC model discussed in Section 4.3, an alternative representation of the protection state is a directed graph. Each subject and each object in the protection state is represented by a node (a single node is used for an entity that is both subject and object). A directed line from a subject to an object indicates an access right, and the label on the link defines the access right.
1. a. Draw a directed graph that corresponds to the access matrix of Figure 4.2a.
2. b. Draw a directed graph that corresponds to the access matrix of Figure 4.3.
3. c. Is there a one-to-one correspondence between the directed graph representation and the access matrix representation? Explain.
1. a. Suggest a way of implementing protection domains using access control lists.
2. b. Suggest a way of implementing protection domains using capability tickets.
3. Hint: In both cases, a level of indirection is required.
3. The VAX/VMS operating system makes use of four processor access modes to facilitate the protection and sharing of system resources among processes. The access mode determines:
- a) Instruction execution privileges: What instructions the processor may execute
- b) Memory access privileges: Which locations in virtual memory the current instruction may access

## The four modes are as follows:

- a) Kernel: Executes the kernel of the VMS operating system, which includes memory management, interrupt handling, and I/O operations
- b) Executive: Executes many of the operating system service calls, including file and record (disk and tape) management routines
- c) Supervisor: Executes other operating system services, such as responses to user commands
- d) User: Executes user programs, plus utilities such as compilers, editors, linkers, and debuggers

A process executing in a less-privileged mode often needs to call a procedure that executes in a more-privileged mode; for example, a user program requires an operating system service. This call is achieved by using a change-mode (CHM) instruction, which causes an interrupt that transfers control to a routine at the new access mode. A return is made by executing the REI (return from exception or interrupt) instruction.

- a) A number of operating systems have two modes: kernel and user. What are the advantages and disadvantages of providing four modes instead of two?
- b) Can you make a case for even more than four modes?
4. 4.4 The VMS scheme discussed in the preceding problem is often referred to as a ring protection structure, as illustrated in Figure 4.15. Indeed, the simple kernel/user scheme is a two-ring structure. A disadvantage of a ring-structured access control system is that it violates the principle of least privilege. For example, if we wish to

## 2. 4.2

<!-- PDF_PAGE: 244 -->

# PDF p. 244

have an object accessible in ring X but not ring Y , this requires that Under this arrangement all objects accessible in ring X are also accessible in ring Y .

1. a. Explain in more detail what the problem is and why least privilege is violated.
2. b. Suggest a way that a ring-structured operating system can deal with this problem.
3. 4.5 UNIX treats file directories in the same fashion as files; that is, both are defined by the same type of data structure, called an inode. As with files, directories include a nine-bit protection string. If care is not taken, this can create access control problems. For example, consider a file with protection mode 644 (octal) contained in a directory with protection mode 730. How might the file be compromised in this case?
4. 4.6 In the traditional UNIX file access model, which we describe in Section 4.4, UNIX systems provide a default setting for newly created files and directories, which the owner may later change. The default is typically full access for the owner combined with one of the following: no access for group and other, read/execute access for group and none for other, or read/execute access for both group and other. Briefly discuss the advantages and disadvantages of each of these cases, including an example of a type of organization in which each would be appropriate.
- 4.7 Consider user accounts on a system with a Web server configured to provide access to user Web areas. In general, this uses a standard directory name, such as 'public\_html,' in a user's home directory. This acts as the user's user Web area if it exists. However, to allow the Web server to access the pages in this directory, it must have at least search (execute) access

Figure 4.15 VAX/VMS Access Modes



### Visual source notes

The protection rings place the kernel at the center and user programs in the outer ring.

[Original PDF p. 244 — asset-p0244-01 no Drive](https://drive.google.com/file/d/1UEsDGtSr1SNxGilPjA9d9FLgXkaZX8mI/view?usp=drivesdk) `Imagens/computer-security/asset-p0244-01.png` · [Original PDF p. 244 — check-p0244 no Drive](https://drive.google.com/file/d/1xtym61TU36loLmbVshUHDXn0dDwB1qp4/view?usp=drivesdk) `Imagens/computer-security/check-p0244.png`

<!-- PDF_PAGE: 245 -->

# PDF p. 245

to the user's home directory, read/execute access to the Web directory, and read access to any webpages in it. Consider the interaction of this requirement with the cases you discussed for the preceding problem. What consequences does this requirement have? Note that a Web server typically executes as a special user and in a group that is not shared with most users on the system. Are there some circumstances when running such a Web service is simply not appropriate? Explain.

- 4.8 Assume a system with N job positions. For job position i , the number of individual users in that position is and the number of permissions required for the job position is
1. a. For a traditional DAC scheme, how many relationships between users and permissions must be defined?
2. b. For a RBAC scheme, how many relationships between users and permissions must be defined?
- 4.9 The NIST RBAC standard defines a limited role hierarchy as one in which a role may have one or more immediate ascendants but is restricted to a single immediate descendant. What inheritance relationships in Figure 4.9 are prohibited by the NIST standard for a limited role hierarchy?
- 4.10 For the NIST RBAC standard, we can define the general role hierarchy as follows:
- is a partial order on ROLES called the inheritance relation, written as where only if all permissions of are also permissions of and all users of are also users of Define the set authorized\_permissions to be the set of all permissions associated with role Define the set authorized\_users to be the set of all users assigned to role Finally, node is represented as an immediate descendant of by if but no role in the role hierarchy lies between and
1. · a. Using the preceding definitions as needed, provide a formal definition of the general role hierarchy.
2. b. Provide a formal definition of a limited role hierarchy.
- 4.11 In the example in Section 4.10, use the notation Role(x). Position to denote the position associated with role x and Role(x). Function to denote the function associated with role x .
1. a. We defined the role hierarchy (for this example) as one in which one role is superior to another if its position is superior and their functions are identical. Express this relationship formally.
2. b. An alternative role hierarchy is one in which a role is superior to another if its function is superior, regardless of position. Express this relationship formally.
- 4.12 In the example of the online entertainment store in Section 4.7, with the finer-grained policy that includes premium and regular users, list all of the roles and all of the privileges that need to be defined for the RBAC model.
