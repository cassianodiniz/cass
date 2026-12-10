# Transactions

<!-- PDF_PAGE: 293 -->

# PDF p. 293

## Chapter 7. Transactions

Some authors have claimed that general two-phase commit is too expensive to support, because of the performance or availability problems that it brings. We believe it is better to have application programmers deal with performance problems due to overuse of

transactions as bottlenecks arise, rather than always coding around the lack of transactions. Spanner: Google's Globally-

## -James Corbett et al., Distributed Database (2012)

<!-- PDF_PAGE: 294 -->

# PDF p. 294

### Visual source notes

Illustrated transactions map moves from SQL isolation levels toward serial execution and serializable snapshot isolation.

[Original PDF p. 294 — asset-p0294-01 no Drive](https://drive.google.com/file/d/13oxnGFF_0cfMvsA1gpIZRQ5E41EcuXu2/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0294-01.png`

<!-- PDF_PAGE: 295 -->

# PDF p. 295

In the harsh reality of data systems, many things can go wrong:

   The database software or hardware may fail at any time (including in the
   middle of a write operation).
   The application may crash at any time (including halfway through a
   series of operations).
   Interruptions in the network can unexpectedly cut off the application
   from the database, or one database node from another.
   Several clients may write to the database at the same time, overwriting
   each other’s changes.
   A client may read data that doesn’t make sense because it has only
   partially been updated.
   Race conditions between clients can cause surprising bugs.

In order to be reliable, a system has to deal with these faults and ensure that
they don’t cause catastrophic failure of the entire system. However,
implementing fault-tolerance mechanisms is a lot of work. It requires a lot
of careful thinking about all the things that can go wrong, and a lot of
testing to ensure that the solution actually works.
For decades, transactions have been the mechanism of choice for
simplifying these issues. A transaction is a way for an application to group
several reads and writes together into a logical unit. Conceptually, all the
reads and writes in a transaction are executed as one operation: either the
entire transaction succeeds (commit) or it fails (abort, rollback). If it fails,
the application can safely retry. With transactions, error handling becomes
much simpler for an application, because it doesn’t need to worry about
partial failure—i.e., the case where some operations succeed and some fail
(for whatever reason).
If you have spent years working with transactions, they may seem obvious,
but we shouldn’t take them for granted. Transactions are not a law of
nature; they were created with a purpose, namely to simplify the

<!-- PDF_PAGE: 296 -->

# PDF p. 296

programming model for applications accessing a database. By using
transactions, the application is free to ignore certain potential error
scenarios and concurrency issues, because the database takes care of them
instead (we call these safety guarantees).
Not every application needs transactions, and sometimes there are
advantages to weakening transactional guarantees or abandoning them
entirely (for example, to achieve higher performance or higher availability).
Some safety properties can be achieved without transactions.
How do you figure out whether you need transactions? In order to answer
that question, we first need to understand exactly what safety guarantees
transactions can provide, and what costs are associated with them. Although
transactions seem straightforward at first glance, there are actually many
subtle but important details that come into play.
In this chapter, we will examine many examples of things that can go
wrong, and explore the algorithms that databases use to guard against those
issues. We will go especially deep in the area of concurrency control,
discussing various kinds of race conditions that can occur and how
databases implement isolation levels such as read committed, snapshot
isolation, and serializability.
This chapter applies to both single-node and distributed databases; in
Chapter 8 we will focus the discussion on the particular challenges that
arise only in distributed systems.


The Slippery Concept of a Transaction
Almost all relational databases today, and some nonrelational databases,
support transactions. Most of them follow the style that was introduced in
1975 by IBM System R, the first SQL database [1, 2, 3]. Although some
implementation details have changed, the general idea has remained
virtually the same for 40 years: the transaction support in MySQL,
PostgreSQL, Oracle, SQL Server, etc., is uncannily similar to that of
System R.

<!-- PDF_PAGE: 297 -->

# PDF p. 297

In the late 2000s, nonrelational (NoSQL) databases started gaining popularity. They aimed to improve upon the relational status quo by offering a choice of new data models (see Chapter 2), and by including replication (Chapter 5) and partitioning (Chapter 6) by default. Transactions were the main casualty of this movement: many of this new generation of databases abandoned transactions entirely, or redefined the word to describe a much weaker set of guarantees than had previously been understood [4]. With the hype around this new crop of distributed databases, there emerged a popular belief that transactions were the antithesis of scalability, and that any large-scale system would have to abandon transactions in order to maintain good performance and high availability [5, 6]. On the other hand, transactional guarantees are sometimes presented by database vendors as an essential requirement for 'serious applications' with 'valuable data.' Both viewpoints are pure hyperbole. The truth is not that simple: like every other technical design choice, transactions have advantages and limitations. In order to understand those trade-offs, let's go into the details of the guarantees that transactions can provide-both in normal operation and in various extreme (but realistic) circumstances.

## The Meaning of ACID

The safety guarantees provided by transactions are often described by the well-known acronym ACID , which stands for Atomicity , Consistency , Isolation , and Durability . It was coined in 1983 by Theo Härder and Andreas Reuter [7] in an effort to establish precise terminology for faulttolerance mechanisms in databases. However, in practice, one database's implementation of ACID does not equal another's implementation. For example, as we shall see, there is a lot of ambiguity around the meaning of isolation [8]. The high-level idea is sound, but the devil is in the details. Today, when a system claims to be 'ACID compliant,' it's unclear what guarantees you can actually expect. ACID has unfortunately become mostly a marketing term.

<!-- PDF_PAGE: 298 -->

# PDF p. 298

(Systems that do not meet the ACID criteria are sometimes called BASE,
which stands for Basically Available, Soft state, and Eventual consistency
[9]. This is even more vague than the definition of ACID. It seems that the
only sensible definition of BASE is “not ACID”; i.e., it can mean almost
anything you want.)
Let’s dig into the definitions of atomicity, consistency, isolation, and
durability, as this will let us refine our idea of transactions.

Atomicity
In general, atomic refers to something that cannot be broken down into
smaller parts. The word means similar but subtly different things in
different branches of computing. For example, in multi-threaded
programming, if one thread executes an atomic operation, that means there
is no way that another thread could see the half-finished result of the
operation. The system can only be in the state it was before the operation or
after the operation, not something in between.
By contrast, in the context of ACID, atomicity is not about concurrency. It
does not describe what happens if several processes try to access the same
data at the same time, because that is covered under the letter I, for isolation
(see “Isolation”).
Rather, ACID atomicity describes what happens if a client wants to make
several writes, but a fault occurs after some of the writes have been
processed—for example, a process crashes, a network connection is
interrupted, a disk becomes full, or some integrity constraint is violated. If
the writes are grouped together into an atomic transaction, and the
transaction cannot be completed (committed) due to a fault, then the
transaction is aborted and the database must discard or undo any writes it
has made so far in that transaction.
Without atomicity, if an error occurs partway through making multiple
changes, it’s difficult to know which changes have taken effect and which
haven’t. The application could try again, but that risks making the same
change twice, leading to duplicate or incorrect data. Atomicity simplifies

<!-- PDF_PAGE: 299 -->

# PDF p. 299

this problem: if a transaction was aborted, the application can be sure that it
didn’t change anything, so it can safely be retried.
The ability to abort a transaction on error and have all writes from that
transaction discarded is the defining feature of ACID atomicity. Perhaps
abortability would have been a better term than atomicity, but we will stick
with atomicity since that’s the usual word.

Consistency
The word consistency is terribly overloaded:

   In Chapter 5 we discussed replica consistency and the issue of eventual
   consistency that arises in asynchronously replicated systems (see
   “Problems with Replication Lag”).
   Consistent hashing is an approach to partitioning that some systems use
   for rebalancing (see “Consistent Hashing”).
   In the CAP theorem (see Chapter 9), the word consistency is used to
   mean linearizability (see “Linearizability”).
   In the context of ACID, consistency refers to an application-specific
   notion of the database being in a “good state.”

It’s unfortunate that the same word is used with at least four different
meanings.
The idea of ACID consistency is that you have certain statements about
your data (invariants) that must always be true—for example, in an
accounting system, credits and debits across all accounts must always be
balanced. If a transaction starts with a database that is valid according to
these invariants, and any writes during the transaction preserve the validity,
then you can be sure that the invariants are always satisfied.
However, this idea of consistency depends on the application’s notion of
invariants, and it’s the application’s responsibility to define its transactions
correctly so that they preserve consistency. This is not something that the
database can guarantee: if you write bad data that violates your invariants,

<!-- PDF_PAGE: 300 -->

# PDF p. 300

the database can’t stop you. (Some specific kinds of invariants can be
checked by the database, for example using foreign key constraints or
uniqueness constraints. However, in general, the application defines what
data is valid or invalid—the database only stores it.)
Atomicity, isolation, and durability are properties of the database, whereas
consistency (in the ACID sense) is a property of the application. The
application may rely on the database’s atomicity and isolation properties in
order to achieve consistency, but it’s not up to the database alone. Thus, the
letter C doesn’t really belong in ACID.i

Isolation
Most databases are accessed by several clients at the same time. That is no
problem if they are reading and writing different parts of the database, but if
they are accessing the same database records, you can run into concurrency
problems (race conditions).
Figure 7-1 is a simple example of this kind of problem. Say you have two
clients simultaneously incrementing a counter that is stored in a database.
Each client needs to read the current value, add 1, and write the new value
back (assuming there is no increment operation built into the database). In
Figure 7-1 the counter should have increased from 42 to 44, because two
increments happened, but it actually only went to 43 because of the race
condition.
Isolation in the sense of ACID means that concurrently executing
transactions are isolated from each other: they cannot step on each other’s
toes. The classic database textbooks formalize isolation as serializability,
which means that each transaction can pretend that it is the only transaction
running on the entire database. The database ensures that when the
transactions have committed, the result is the same as if they had run
serially (one after another), even though in reality they may have run
concurrently [10].

<!-- PDF_PAGE: 301 -->

# PDF p. 301

Figure 7-1. A race condition between two clients concurrently incrementing a counter.

However, in practice, serializable isolation is rarely used, because it carries a performance penalty. Some popular databases, such as Oracle 11g, don't but it actually implements something called snapshot isolation , which is a weaker guarantee than serializability [8, 11]. We will explore snapshot

even implement it. In Oracle there is an isolation level called 'serializable,' isolation and other forms of isolation in 'Weak Isolation Levels'. Durability The purpose of a database system is to provide a safe place where data can be stored without fear of losing it. Durability is the promise that once a transaction has committed successfully, any data it has written will not be forgotten, even if there is a hardware fault or the database crashes. In a single-node database, durability typically means that the data has been written to nonvolatile storage such as a hard drive or SSD. It usually also involves a write-ahead log or similar (see 'Making B-trees reliable'), which allows recovery in the event that the data structures on disk are corrupted. In a replicated database, durability may mean that the data has been successfully copied to some number of nodes. In order to provide a durability guarantee, a database must wait until these writes or replications are complete before reporting a transaction as successfully committed. As discussed in 'Reliability', perfect durability does not exist: if all your hard disks and all your backups are destroyed at the same time, there's obviously nothing your database can do to save you.

### Visual source notes

Two increments in a read-modify-write sequence both read 42 and both write 43, losing one increment.

[Original PDF p. 301 — asset-p0301-01 no Drive](https://drive.google.com/file/d/1wn1o2EUmUR1wHOn5kDbzj4dhTNNwLHfT/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0301-01.png`

<!-- PDF_PAGE: 302 -->

# PDF p. 302

## REPLICATION AND DURABILITY

Historically, durability meant writing to an archive tape. Then it was understood as writing to a disk or SSD. More recently, it has been adapted to mean replication. Which implementation is better?

## The truth is, nothing is perfect:

- If you write to disk and the machine dies, even though your data isn't lost, it is inaccessible until you either fix the machine or transfer the disk to another machine. Replicated systems can remain available.
- A correlated fault-a power outage or a bug that crashes every node on a particular input-can knock out all replicas at once (see 'Reliability'), losing any data that is only in memory. Writing to disk is therefore still relevant for in-memory databases.
- In an asynchronously replicated system, recent writes may be lost when the leader becomes unavailable (see 'Handling Node Outages').
- When the power is suddenly cut, SSDs in particular have been shown to sometimes violate the guarantees they are supposed to provide: even fsync isn't guaranteed to work correctly [12]. Disk firmware can have bugs, just like any other kind of software [13, 14].
- Subtle interactions between the storage engine and the filesystem implementation can lead to bugs that are hard to track down, and may cause files on disk to be corrupted after a crash [15, 16].
- Data on disk can gradually become corrupted without this being detected [17]. If data has been corrupted for some time, replicas and recent backups may also be corrupted. In this case, you will need to try to restore the data from a historical backup.

<!-- PDF_PAGE: 303 -->

# PDF p. 303

- One study of SSDs found that between 30% and 80% of drives develop at least one bad block during the first four years of operation [18]. Magnetic hard drives have a lower rate of bad sectors, but a higher rate of complete failure than SSDs.
- If an SSD is disconnected from power, it can start losing data within a few weeks, depending on the temperature [19].

In practice, there is no one technique that can provide absolute guarantees. There are only various risk-reduction techniques, including writing to disk, replicating to remote machines, and backups-and they can and should be used together. As always, it's wise to take any theoretical 'guarantees' with a healthy grain of salt.

## Single-Object and Multi-Object Operations

To recap, in ACID, atomicity and isolation describe what the database should do if a client makes several writes within the same transaction: Atomicity If an error occurs halfway through a sequence of writes, the transaction should be aborted, and the writes made up to that point should be discarded. In other words, the database saves you from having to worry about partial failure, by giving an all-or-nothing guarantee. Isolation Concurrently running transactions shouldn't interfere with each other. For example, if one transaction makes several writes, then another transaction should see either all or none of those writes, but not some subset. These definitions assume that you want to modify several objects (rows, documents, records) at once. Such multi-object transactions are often needed if several pieces of data need to be kept in sync. Figure 7-2 shows an example from an email application. To display the number of unread messages for a user, you could query something like:

<!-- PDF_PAGE: 304 -->

# PDF p. 304

SELECT COUNT(*) FROM emails WHERE recipient\_id = 2 AND unread\_flag = true However, you might find this query to be too slow if there are many emails, and decide to store the number of unread messages in a separate field (a kind of denormalization). Now, whenever a new message comes in, you have to increment the unread counter as well, and whenever a message is marked as read, you also have to decrement the unread counter. In Figure 7-2, user 2 experiences an anomaly: the mailbox listing shows an unread message, but the counter shows zero unread messages because the counter increment has not yet happened. Isolation would have prevented this issue by ensuring that user 2 sees either both the inserted email and the updated counter, or neither, but not an inconsistent halfway point. ii SELECT COUNT(*) FROM emails WHERE recipient\_id = 2 AND unread\_flag = true



## Figure 7-2. Violating isolation: one transaction reads another transaction's uncommitted writes (a 'dirty read').

Figure 7-3 illustrates the need for atomicity: if an error occurs somewhere over the course of the transaction, the contents of the mailbox and the unread counter might become out of sync. In an atomic transaction, if the update to the counter fails, the transaction is aborted and the inserted email is rolled back.

### Original PDF monospaced lines

```text
SELECT COUNT(*) FROM emails WHERE recipient_id = 2 AND unread_flag = true
```

### Visual source notes

Reading email and unread-count records during a partial update returns mutually inconsistent state.

[Original PDF p. 304 — asset-p0304-01 no Drive](https://drive.google.com/file/d/1HnltqMLn9-itdu6yGxbaGEGUd0UhAGSU/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0304-01.png`

<!-- PDF_PAGE: 305 -->

# PDF p. 305

Figure 7-3. Atomicity ensures that if an error occurs any prior writes from that transaction are undone, to avoid an inconsistent state.

Multi-object transactions require some way of determining which read and write operations belong to the same transaction. In relational databases, that is typically done based on the client's TCP connection to the database server: on any particular connection, everything between a BEGIN TRANSACTION and a COMMIT statement is considered to be part of the same transaction. On the other hand, many nonrelational databases don't have such a way of grouping operations together. Even if there is a multi-object API (for example, a key-value store may have a multi-put operation that updates several keys in one operation), that doesn't necessarily mean it has transaction semantics: the command may succeed for some keys and fail for others, leaving the database in a partially updated state. iii

## Single-object writes

Atomicity and isolation also apply when a single object is being changed. For example, imagine you are writing a 20 KB JSON document to a database:

- If the network connection is interrupted after the first 10 KB have been sent, does the database store that unparseable 10 KB fragment of JSON?
- If the power fails while the database is in the middle of overwriting the previous value on disk, do you end up with the old and new values spliced together?
- If another client reads that document while the write is in progress, will it see a partially updated value?

### Visual source notes

A failure between writing the email and updating the unread counter leaves a partial multi-object write unless atomicity applies.

[Original PDF p. 305 — asset-p0305-01 no Drive](https://drive.google.com/file/d/1AQ0x92VDThoJudh-UukaoITjSxu0wZbS/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0305-01.png`

<!-- PDF_PAGE: 306 -->

# PDF p. 306

Those issues would be incredibly confusing, so storage engines almost universally aim to provide atomicity and isolation on the level of a single object (such as a key-value pair) on one node. Atomicity can be implemented using a log for crash recovery (see 'Making B-trees reliable'), and isolation can be implemented using a lock on each object (allowing only one thread to access an object at any one time). Some databases also provide more complex atomic operations, such as an increment operation, which removes the need for a read-modify-write cycle like that in Figure 7-1. Similarly popular is a compare-and-set operation, which allows a write to happen only if the value has not been concurrently changed by someone else (see 'Compare-and-set'). These single-object operations are useful, as they can prevent lost updates when several clients try to write to the same object concurrently (see 'Preventing Lost Updates'). However, they are not transactions in the usual sense of the word. Compare-and-set and other single-object operations have been dubbed 'lightweight transactions' or even 'ACID' for marketing purposes [20, 21, 22], but that terminology is misleading. A transaction is usually understood as a mechanism for grouping multiple operations on multiple objects into one unit of execution. The need for multi-object transactions Many distributed datastores have abandoned multi-object transactions because they are difficult to implement across partitions, and they can get in the way in some scenarios where very high availability or performance is required. However, there is nothing that fundamentally prevents transactions in a distributed database, and we will discuss implementations of distributed transactions in Chapter 9. But do we need multi-object transactions at all? Would it be possible to implement any application with only a key-value data model and singleobject operations? There are some use cases in which single-object inserts, updates, and deletes are sufficient. However, in many other cases writes to several iv different objects need to be coordinated:

<!-- PDF_PAGE: 307 -->

# PDF p. 307

different objects need to be coordinated:
   In a relational data model, a row in one table often has a foreign key
   reference to a row in another table. (Similarly, in a graph-like data
   model, a vertex has edges to other vertices.) Multi-object transactions
   allow you to ensure that these references remain valid: when inserting
   several records that refer to one another, the foreign keys have to be
   correct and up to date, or the data becomes nonsensical.
   In a document data model, the fields that need to be updated together are
   often within the same document, which is treated as a single object—no
   multi-object transactions are needed when updating a single document.
   However, document databases lacking join functionality also encourage
   denormalization (see “Relational Versus Document Databases Today”).
   When denormalized information needs to be updated, like in the
   example of Figure 7-2, you need to update several documents in one go.
   Transactions are very useful in this situation to prevent denormalized
   data from going out of sync.
   In databases with secondary indexes (almost everything except pure key-
   value stores), the indexes also need to be updated every time you change
   a value. These indexes are different database objects from a transaction
   point of view: for example, without transaction isolation, it’s possible for
   a record to appear in one index but not another, because the update to the
   second index hasn’t happened yet.
Such applications can still be implemented without transactions. However,
error handling becomes much more complicated without atomicity, and the
lack of isolation can cause concurrency problems. We will discuss those in
“Weak Isolation Levels”, and explore alternative approaches in Chapter 12.

Handling errors and aborts
A key feature of a transaction is that it can be aborted and safely retried if
an error occurred. ACID databases are based on this philosophy: if the
database is in danger of violating its guarantee of atomicity, isolation, or

<!-- PDF_PAGE: 308 -->

# PDF p. 308

durability, it would rather abandon the transaction entirely than allow it to
remain half-finished.
Not all systems follow that philosophy, though. In particular, datastores
with leaderless replication (see “Leaderless Replication”) work much more
on a “best effort” basis, which could be summarized as “the database will
do as much as it can, and if it runs into an error, it won’t undo something it
has already done”—so it’s the application’s responsibility to recover from
errors.
Errors will inevitably happen, but many software developers prefer to think
only about the happy path rather than the intricacies of error handling. For
example, popular object-relational mapping (ORM) frameworks such as
Rails’s ActiveRecord and Django don’t retry aborted transactions—the
error usually results in an exception bubbling up the stack, so any user input
is thrown away and the user gets an error message. This is a shame, because
the whole point of aborts is to enable safe retries.
Although retrying an aborted transaction is a simple and effective error
handling mechanism, it isn’t perfect:
   If the transaction actually succeeded, but the network failed while the
   server tried to acknowledge the successful commit to the client (so the
   client thinks it failed), then retrying the transaction causes it to be
   performed twice—unless you have an additional application-level
   deduplication mechanism in place.
   If the error is due to overload, retrying the transaction will make the
   problem worse, not better. To avoid such feedback cycles, you can limit
   the number of retries, use exponential backoff, and handle overload-
   related errors differently from other errors (if possible).
   It is only worth retrying after transient errors (for example due to
   deadlock, isolation violation, temporary network interruptions, and
   failover); after a permanent error (e.g., constraint violation) a retry
   would be pointless.

<!-- PDF_PAGE: 309 -->

# PDF p. 309

- If the transaction also has side effects outside of the database, those side effects may happen even if the transaction is aborted. For example, if you're sending an email, you wouldn't want to send the email again every time you retry the transaction. If you want to make sure that several different systems either commit or abort together, two-phase commit can help (we will discuss this in 'Atomic Commit and TwoPhase Commit (2PC)').
- If the client process fails while retrying, any data it was trying to write to the database is lost.

## Weak Isolation Levels

If two transactions don't touch the same data, they can safely be run in parallel, because neither depends on the other. Concurrency issues (race conditions) only come into play when one transaction reads data that is concurrently modified by another transaction, or when two transactions try to simultaneously modify the same data. Concurrency bugs are hard to find by testing, because such bugs are only triggered when you get unlucky with the timing. Such timing issues might occur very rarely, and are usually difficult to reproduce. Concurrency is also very difficult to reason about, especially in a large application where you don't necessarily know which other pieces of code are accessing the database. Application development is difficult enough if you just have one user at a time; having many concurrent users makes it much harder still, because any piece of data could unexpectedly change at any time. For that reason, databases have long tried to hide concurrency issues from application developers by providing transaction isolation . In theory, isolation should make your life easier by letting you pretend that no concurrency is happening: serializable isolation means that the database guarantees that transactions have the same effect as if they ran serially (i.e., one at a time, without any concurrency).

<!-- PDF_PAGE: 310 -->

# PDF p. 310

In practice, isolation is unfortunately not that simple. Serializable isolation has a performance cost, and many databases don't want to pay that price [8]. It's therefore common for systems to use weaker levels of isolation, which protect against some concurrency issues, but not all. Those levels of isolation are much harder to understand, and they can lead to subtle bugs, but they are nevertheless used in practice [23]. Concurrency bugs caused by weak transaction isolation are not just a theoretical problem. They have caused substantial loss of money [24, 25], led to investigation by financial auditors [26], and caused customer data to be corrupted [27]. A popular comment on revelations of such problems is 'Use an ACID database if you're handling financial data!'-but that misses the point. Even many popular relational database systems (which are usually considered 'ACID') use weak isolation, so they wouldn't necessarily have prevented these bugs from occurring. Rather than blindly relying on tools, we need to develop a good understanding of the kinds of concurrency problems that exist, and how to prevent them. Then we can build applications that are reliable and correct, using the tools at our disposal. In this section we will look at several weak (nonserializable) isolation levels that are used in practice, and discuss in detail what kinds of race conditions can and cannot occur, so that you can decide what level is appropriate to your application. Once we've done that, we will discuss serializability in detail (see 'Serializability'). Our discussion of isolation levels will be informal, using examples. If you want rigorous definitions and analyses of their properties, you can find them in the academic literature [28, 29, 30].

## Read Committed

The most basic level of transaction isolation is read committed .  It makes two guarantees: v

1. When reading from the database, you will only see data that has been committed (no dirty reads ).

<!-- PDF_PAGE: 311 -->

# PDF p. 311

2. When writing to the database, you will only overwrite data that has been committed (no dirty writes ).

Let's discuss these two guarantees in more detail.

## No dirty reads

Imagine a transaction has written some data to the database, but the transaction has not yet committed or aborted. Can another transaction see that uncommitted data? If yes, that is called a dirty read [2]. Transactions running at the read committed isolation level must prevent dirty reads. This means that any writes by a transaction only become visible to others when that transaction commits (and then all of its writes become visible at once). This is illustrated in Figure 7-4, where user 1 has set x = 3, but user 2's get x still returns the old value, 2, while user 1 has not yet committed.

Figure 7-4. No dirty reads: user 2 sees the new value for x only after user 1's transaction has committed.



There are a few reasons why it's useful to prevent dirty reads:

- If a transaction needs to update several objects, a dirty read means that another transaction may see some of the updates but not others. For example, in Figure 7-2, the user sees the new unread email but not the updated counter. This is a dirty read of the email. Seeing the database in a partially updated state is confusing to users and may cause other transactions to take incorrect decisions.
- If a transaction aborts, any writes it has made need to be rolled back (like in Figure 7-3). If the database allows dirty reads, that means a

### Visual source notes

Read committed prevents visibility of uncommitted writes; a reader sees old committed values until the other transaction commits.

[Original PDF p. 311 — asset-p0311-01 no Drive](https://drive.google.com/file/d/1G3f2kMVGj9PIGueJDimMCd5Ug6KFJOPk/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0311-01.png`

<!-- PDF_PAGE: 312 -->

# PDF p. 312

- transaction may see data that is later rolled back-i.e., which is never actually committed to the database. Reasoning about the consequences quickly becomes mind-bending.

## No dirty writes

What happens if two transactions concurrently try to update the same object in a database? We don't know in which order the writes will happen, but we normally assume that the later write overwrites the earlier write. However, what happens if the earlier write is part of a transaction that has not yet committed, so the later write overwrites an uncommitted value? This is called a dirty write [28]. Transactions running at the read committed isolation level must prevent dirty writes, usually by delaying the second write until the first write's transaction has committed or aborted. By preventing dirty writes, this isolation level avoids some kinds of

## concurrency problems:

- If transactions update multiple objects, dirty writes can lead to a bad outcome. For example, consider Figure 7-5, which illustrates a used car sales website on which two people, Alice and Bob, are simultaneously trying to buy the same car. Buying a car requires two database writes: the listing on the website needs to be updated to reflect the buyer, and the sales invoice needs to be sent to the buyer. In the case of Figure 7-5, the sale is awarded to Bob (because he performs the winning update to the listings table), but the invoice is sent to Alice (because she performs the winning update to the invoices table). Read committed prevents such mishaps.
- However, read committed does not prevent the race condition between two counter increments in Figure 7-1. In this case, the second write happens after the first transaction has committed, so it's not a dirty write. It's still incorrect, but for a different reason-in 'Preventing Lost Updates' we will discuss how to make such counter increments safe.

<!-- PDF_PAGE: 313 -->

# PDF p. 313

Figure 7-5. With dirty writes, conflicting writes from different transactions can be mixed up.

Implementing read committed
Read committed is a very popular isolation level. It is the default setting in
Oracle 11g, PostgreSQL, SQL Server 2012, MemSQL, and many other
databases [8].
Most commonly, databases prevent dirty writes by using row-level locks:
when a transaction wants to modify a particular object (row or document), it
must first acquire a lock on that object. It must then hold that lock until the
transaction is committed or aborted. Only one transaction can hold the lock
for any given object; if another transaction wants to write to the same
object, it must wait until the first transaction is committed or aborted before
it can acquire the lock and continue. This locking is done automatically by
databases in read committed mode (or stronger isolation levels).
How do we prevent dirty reads? One option would be to use the same lock,
and to require any transaction that wants to read an object to briefly acquire
the lock and then release it again immediately after reading. This would
ensure that a read couldn’t happen while an object has a dirty, uncommitted
value (because during that time the lock would be held by the transaction
that has made the write).
However, the approach of requiring read locks does not work well in
practice, because one long-running write transaction can force many read-
only transactions to wait until the long-running transaction has completed.
This harms the response time of read-only transactions and is bad for

### Visual source notes

Two concurrent buyers update the same listing and related invoice, causing cross-object inconsistency if dirty writes are allowed.

[Original PDF p. 313 — asset-p0313-01 no Drive](https://drive.google.com/file/d/1OqTa6VLf53Kg_ulFATnMT-5yMHgHaDac/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0313-01.png`

<!-- PDF_PAGE: 314 -->

# PDF p. 314

operability: a slowdown in one part of an application can have a knock-on
effect in a completely different part of the application, due to waiting for
locks.
For that reason, most databasesvi prevent dirty reads using the approach
illustrated in Figure 7-4: for every object that is written, the database
remembers both the old committed value and the new value set by the
transaction that currently holds the write lock. While the transaction is
ongoing, any other transactions that read the object are simply given the old
value. Only when the new value is committed do transactions switch over to
reading the new value.

Snapshot Isolation and Repeatable Read
If you look superficially at read committed isolation, you could be forgiven
for thinking that it does everything that a transaction needs to do: it allows
aborts (required for atomicity), it prevents reading the incomplete results of
transactions, and it prevents concurrent writes from getting intermingled.
Indeed, those are useful features, and much stronger guarantees than you
can get from a system that has no transactions.
However, there are still plenty of ways in which you can have concurrency
bugs when using this isolation level. For example, Figure 7-6 illustrates a
problem that can occur with read committed.




         Figure 7-6. Read skew: Alice observes the database in an inconsistent state.

### Visual source notes

Alice reads 500 before a transfer and 400 after it and mistakenly observes only 900 total, illustrating read skew.

[Original PDF p. 314 — asset-p0314-01 no Drive](https://drive.google.com/file/d/1SEBEYL83BBsre3PBlQ-wBUqUBoTgt6qS/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0314-01.png`

<!-- PDF_PAGE: 315 -->

# PDF p. 315

Say Alice has $1,000 of savings at a bank, split across two accounts with
$500 each. Now a transaction transfers $100 from one of her accounts to
the other. If she is unlucky enough to look at her list of account balances in
the same moment as that transaction is being processed, she may see one
account balance at a time before the incoming payment has arrived (with a
balance of $500), and the other account after the outgoing transfer has been
made (the new balance being $400). To Alice it now appears as though she
only has a total of $900 in her accounts—it seems that $100 has vanished
into thin air.
This anomaly is called a nonrepeatable read or read skew: if Alice were to
read the balance of account 1 again at the end of the transaction, she would
see a different value ($600) than she saw in her previous query. Read skew
is considered acceptable under read committed isolation: the account
balances that Alice saw were indeed committed at the time when she read
them.


                                            NOTE
     The term skew is unfortunately overloaded: we previously used it in the sense of an
     unbalanced workload with hot spots (see “Skewed Workloads and Relieving Hot
     Spots”), whereas here it means timing anomaly.



In Alice’s case, this is not a lasting problem, because she will most likely
see consistent account balances if she reloads the online banking website a
few seconds later. However, some situations cannot tolerate such temporary
inconsistency:
Backups
   Taking a backup requires making a copy of the entire database, which
   may take hours on a large database. During the time that the backup
   process is running, writes will continue to be made to the database.
   Thus, you could end up with some parts of the backup containing an
   older version of the data, and other parts containing a newer version. If

### Searchable table layout

| NOTE                                                                                                                                                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The term skew is unfortunately overloaded: we previously used it in the sense of an unbalanced workload with hot spots (see 'Skewed Workloads and Relieving Hot Spots'), whereas here it means timing anomaly . |

<!-- PDF_PAGE: 316 -->

# PDF p. 316

you need to restore from such a backup, the inconsistencies (such as
   disappearing money) become permanent.

Analytic queries and integrity checks
   Sometimes, you may want to run a query that scans over large parts of
   the database. Such queries are common in analytics (see “Transaction
   Processing or Analytics?”), or may be part of a periodic integrity check
   that everything is in order (monitoring for data corruption). These
   queries are likely to return nonsensical results if they observe parts of
   the database at different points in time.
Snapshot isolation [28] is the most common solution to this problem. The
idea is that each transaction reads from a consistent snapshot of the
database—that is, the transaction sees all the data that was committed in the
database at the start of the transaction. Even if the data is subsequently
changed by another transaction, each transaction sees only the old data from
that particular point in time.
Snapshot isolation is a boon for long-running, read-only queries such as
backups and analytics. It is very hard to reason about the meaning of a
query if the data on which it operates is changing at the same time as the
query is executing. When a transaction can see a consistent snapshot of the
database, frozen at a particular point in time, it is much easier to
understand.
Snapshot isolation is a popular feature: it is supported by PostgreSQL,
MySQL with the InnoDB storage engine, Oracle, SQL Server, and others
[23, 31, 32].

Implementing snapshot isolation
Like read committed isolation, implementations of snapshot isolation
typically use write locks to prevent dirty writes (see “Implementing read
committed”), which means that a transaction that makes a write can block
the progress of another transaction that writes to the same object. However,
reads do not require any locks. From a performance point of view, a key
principle of snapshot isolation is readers never block writers, and writers

<!-- PDF_PAGE: 317 -->

# PDF p. 317

never block readers. This allows a database to handle long-running read
queries on a consistent snapshot at the same time as processing writes
normally, without any lock contention between the two.
To implement snapshot isolation, databases use a generalization of the
mechanism we saw for preventing dirty reads in Figure 7-4. The database
must potentially keep several different committed versions of an object,
because various in-progress transactions may need to see the state of the
database at different points in time. Because it maintains several versions of
an object side by side, this technique is known as multi-version concurrency
control (MVCC).
If a database only needed to provide read committed isolation, but not
snapshot isolation, it would be sufficient to keep two versions of an object:
the committed version and the overwritten-but-not-yet-committed version.
However, storage engines that support snapshot isolation typically use
MVCC for their read committed isolation level as well. A typical approach
is that read committed uses a separate snapshot for each query, while
snapshot isolation uses the same snapshot for an entire transaction.
Figure 7-7 illustrates how MVCC-based snapshot isolation is implemented
in PostgreSQL [31] (other implementations are similar). When a transaction
is started, it is given a unique, always-increasingvii transaction ID (txid).
Whenever a transaction writes anything to the database, the data it writes is
tagged with the transaction ID of the writer.

<!-- PDF_PAGE: 318 -->

# PDF p. 318

Figure 7-7. Implementing snapshot isolation using multi-version objects.

Each row in a table has a created_by field, containing the ID of the
transaction that inserted this row into the table. Moreover, each row has a
deleted_by field, which is initially empty. If a transaction deletes a row,
the row isn’t actually deleted from the database, but it is marked for
deletion by setting the deleted_by field to the ID of the transaction that
requested the deletion. At some later time, when it is certain that no
transaction can any longer access the deleted data, a garbage collection
process in the database removes any rows marked for deletion and frees
their space.
An update is internally translated into a delete and a create. For example, in
Figure 7-7, transaction 13 deducts $100 from account 2, changing the
balance from $500 to $400. The accounts table now actually contains two
rows for account 2: a row with a balance of $500 which was marked as
deleted by transaction 13, and a row with a balance of $400 which was
created by transaction 13.

Visibility rules for observing a consistent snapshot

### Visual source notes

MVCC snapshot chooses visible account versions by creation and deletion transaction IDs, keeping both observed balances at 500.

[Original PDF p. 318 — asset-p0318-01 no Drive](https://drive.google.com/file/d/1FJ5sffIi96hSF3nlxP-F51vSrZvT68AA/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0318-01.png`

<!-- PDF_PAGE: 319 -->

# PDF p. 319

When a transaction reads from the database, transaction IDs are used to
decide which objects it can see and which are invisible. By carefully
defining visibility rules, the database can present a consistent snapshot of
the database to the application. This works as follows:
1. At the start of each transaction, the database makes a list of all the other
   transactions that are in progress (not yet committed or aborted) at that
   time. Any writes that those transactions have made are ignored, even if
   the transactions subsequently commit.
2. Any writes made by aborted transactions are ignored.
3. Any writes made by transactions with a later transaction ID (i.e., which
   started after the current transaction started) are ignored, regardless of
   whether those transactions have committed.
4. All other writes are visible to the application’s queries.

These rules apply to both creation and deletion of objects. In Figure 7-7,
when transaction 12 reads from account 2, it sees a balance of $500 because
the deletion of the $500 balance was made by transaction 13 (according to
rule 3, transaction 12 cannot see a deletion made by transaction 13), and the
creation of the $400 balance is not yet visible (by the same rule).
Put another way, an object is visible if both of the following conditions are
true:

   At the time when the reader’s transaction started, the transaction that
   created the object had already committed.
   The object is not marked for deletion, or if it is, the transaction that
   requested deletion had not yet committed at the time when the reader’s
   transaction started.

A long-running transaction may continue using a snapshot for a long time,
continuing to read values that (from other transactions’ point of view) have
long been overwritten or deleted. By never updating values in place but

<!-- PDF_PAGE: 320 -->

# PDF p. 320

instead creating a new version every time a value is changed, the database
can provide a consistent snapshot while incurring only a small overhead.

Indexes and snapshot isolation
How do indexes work in a multi-version database? One option is to have
the index simply point to all versions of an object and require an index
query to filter out any object versions that are not visible to the current
transaction. When garbage collection removes old object versions that are
no longer visible to any transaction, the corresponding index entries can
also be removed.
In practice, many implementation details determine the performance of
multi-version concurrency control. For example, PostgreSQL has
optimizations for avoiding index updates if different versions of the same
object can fit on the same page [31].
Another approach is used in CouchDB, Datomic, and LMDB. Although
they also use B-trees (see “B-Trees”), they use an append-only/copy-on-
write variant that does not overwrite pages of the tree when they are
updated, but instead creates a new copy of each modified page. Parent
pages, up to the root of the tree, are copied and updated to point to the new
versions of their child pages. Any pages that are not affected by a write do
not need to be copied, and remain immutable [33, 34, 35].
With append-only B-trees, every write transaction (or batch of transactions)
creates a new B-tree root, and a particular root is a consistent snapshot of
the database at the point in time when it was created. There is no need to
filter out objects based on transaction IDs because subsequent writes cannot
modify an existing B-tree; they can only create new tree roots. However,
this approach also requires a background process for compaction and
garbage collection.

Repeatable read and naming confusion
Snapshot isolation is a useful isolation level, especially for read-only
transactions. However, many databases that implement it call it by different

<!-- PDF_PAGE: 321 -->

# PDF p. 321

names. In Oracle it is called serializable , and in PostgreSQL and MySQL it is called repeatable read [23]. The reason for this naming confusion is that the SQL standard doesn't have the concept of snapshot isolation, because the standard is based on System R's 1975 definition of isolation levels [2] and snapshot isolation hadn't yet been invented then. Instead, it defines repeatable read, which looks superficially similar to snapshot isolation. PostgreSQL and MySQL call their snapshot isolation level repeatable read because it meets the requirements of the standard, and so they can claim standards compliance. Unfortunately, the SQL standard's definition of isolation levels is flawedit is ambiguous, imprecise, and not as implementation-independent as a standard should be [28]. Even though several databases implement repeatable read, there are big differences in the guarantees they actually provide, despite being ostensibly standardized [23]. There has been a formal definition of repeatable read in the research literature [29, 30], but most implementations don't satisfy that formal definition. And to top it off, IBM DB2 uses 'repeatable read' to refer to serializability [8]. As a result, nobody really knows what repeatable read means.

## Preventing Lost Updates

The read committed and snapshot isolation levels we've discussed so far have been primarily about the guarantees of what a read-only transaction can see in the presence of concurrent writes. We have mostly ignored the issue of two transactions writing concurrently-we have only discussed dirty writes (see 'No dirty writes'), one particular type of write-write conflict that can occur. There are several other interesting kinds of conflicts that can occur between concurrently writing transactions. The best known of these is the lost update problem, illustrated in Figure 7-1 with the example of two concurrent counter increments.

<!-- PDF_PAGE: 322 -->

# PDF p. 322

The lost update problem can occur if an application reads some value from
the database, modifies it, and writes back the modified value (a read-
modify-write cycle). If two transactions do this concurrently, one of the
modifications can be lost, because the second write does not include the
first modification. (We sometimes say that the later write clobbers the
earlier write.) This pattern occurs in various different scenarios:
   Incrementing a counter or updating an account balance (requires reading
   the current value, calculating the new value, and writing back the
   updated value)
   Making a local change to a complex value, e.g., adding an element to a
   list within a JSON document (requires parsing the document, making the
   change, and writing back the modified document)
   Two users editing a wiki page at the same time, where each user saves
   their changes by sending the entire page contents to the server,
   overwriting whatever is currently in the database

Because this is such a common problem, a variety of solutions have been
developed.

Atomic write operations
Many databases provide atomic update operations, which remove the need
to implement read-modify-write cycles in application code. They are
usually the best solution if your code can be expressed in terms of those
operations. For example, the following instruction is concurrency-safe in
most relational databases:

  UPDATE counters SET value = value + 1 WHERE key = 'foo';


Similarly, document databases such as MongoDB provide atomic
operations for making local modifications to a part of a JSON document,
and Redis provides atomic operations for modifying data structures such as
priority queues. Not all writes can easily be expressed in terms of atomic
operations—for example, updates to a wiki page involve arbitrary text

<!-- PDF_PAGE: 323 -->

# PDF p. 323

editingviii—but in situations where atomic operations can be used, they are
usually the best choice.
Atomic operations are usually implemented by taking an exclusive lock on
the object when it is read so that no other transaction can read it until the
update has been applied. This technique is sometimes known as cursor
stability [36, 37]. Another option is to simply force all atomic operations to
be executed on a single thread.
Unfortunately, object-relational mapping frameworks make it easy to
accidentally write code that performs unsafe read-modify-write cycles
instead of using atomic operations provided by the database [38]. That’s not
a problem if you know what you are doing, but it is potentially a source of
subtle bugs that are difficult to find by testing.

Explicit locking
Another option for preventing lost updates, if the database’s built-in atomic
operations don’t provide the necessary functionality, is for the application to
explicitly lock objects that are going to be updated. Then the application
can perform a read-modify-write cycle, and if any other transaction tries to
concurrently read the same object, it is forced to wait until the first read-
modify-write cycle has completed.
For example, consider a multiplayer game in which several players can
move the same figure concurrently. In this case, an atomic operation may
not be sufficient, because the application also needs to ensure that a player’s
move abides by the rules of the game, which involves some logic that you
cannot sensibly implement as a database query. Instead, you may use a lock
to prevent two players from concurrently moving the same piece, as
illustrated in Example 7-1.
Example 7-1. Explicitly locking rows to prevent lost updates
BEGIN TRANSACTION;

SELECT * FROM figures
  WHERE name = 'robot' AND game_id = 222
  FOR UPDATE;

<!-- PDF_PAGE: 324 -->

# PDF p. 324

-- Check whether move is valid, then update the position
-- of the piece that was returned by the previous SELECT.
UPDATE figures SET position = 'c4' WHERE id = 1234;

COMMIT;
   The FOR UPDATE clause indicates that the database should take a lock on
   all rows returned by this query.

This works, but to get it right, you need to carefully think about your
application logic. It’s easy to forget to add a necessary lock somewhere in
the code, and thus introduce a race condition.

Automatically detecting lost updates
Atomic operations and locks are ways of preventing lost updates by forcing
the read-modify-write cycles to happen sequentially. An alternative is to
allow them to execute in parallel and, if the transaction manager detects a
lost update, abort the transaction and force it to retry its read-modify-write
cycle.
An advantage of this approach is that databases can perform this check
efficiently in conjunction with snapshot isolation. Indeed, PostgreSQL’s
repeatable read, Oracle’s serializable, and SQL Server’s snapshot isolation
levels automatically detect when a lost update has occurred and abort the
offending transaction. However, MySQL/InnoDB’s repeatable read does not
detect lost updates [23]. Some authors [28, 30] argue that a database must
prevent lost updates in order to qualify as providing snapshot isolation, so
MySQL does not provide snapshot isolation under this definition.
Lost update detection is a great feature, because it doesn’t require
application code to use any special database features—you may forget to
use a lock or an atomic operation and thus introduce a bug, but lost update
detection happens automatically and is thus less error-prone.

Compare-and-set
In databases that don’t provide transactions, you sometimes find an atomic
compare-and-set operation (previously mentioned in “Single-object
writes”). The purpose of this operation is to avoid lost updates by allowing

<!-- PDF_PAGE: 325 -->

# PDF p. 325

an update to happen only if the value has not changed since you last read it.
If the current value does not match what you previously read, the update
has no effect, and the read-modify-write cycle must be retried.
For example, to prevent two users concurrently updating the same wiki
page, you might try something like this, expecting the update to occur only
if the content of the page hasn’t changed since the user started editing it:

  -- This may or may not be safe, depending on the database implementation
  UPDATE wiki_pages SET content = 'new content'
    WHERE id = 1234 AND content = 'old content';


If the content has changed and no longer matches 'old content', this
update will have no effect, so you need to check whether the update took
effect and retry if necessary. However, if the database allows the WHERE
clause to read from an old snapshot, this statement may not prevent lost
updates, because the condition may be true even though another concurrent
write is occurring. Check whether your database’s compare-and-set
operation is safe before relying on it.

Conflict resolution and replication
In replicated databases (see Chapter 5), preventing lost updates takes on
another dimension: since they have copies of the data on multiple nodes,
and the data can potentially be modified concurrently on different nodes,
some additional steps need to be taken to prevent lost updates.
Locks and compare-and-set operations assume that there is a single up-to-
date copy of the data. However, databases with multi-leader or leaderless
replication usually allow several writes to happen concurrently and replicate
them asynchronously, so they cannot guarantee that there is a single up-to-
date copy of the data. Thus, techniques based on locks or compare-and-set
do not apply in this context. (We will revisit this issue in more detail in
“Linearizability”.)
Instead, as discussed in “Detecting Concurrent Writes”, a common
approach in such replicated databases is to allow concurrent writes to create

### Original PDF monospaced lines

```text
-- This may or may not be safe, depending on the database implementation
UPDATE wiki_pages SET content = 'new content'
  WHERE id = 1234 AND content = 'old content';
```

<!-- PDF_PAGE: 326 -->

# PDF p. 326

approach in such replicated databases is to allow concurrent writes to create several conflicting versions of a value (also known as siblings ), and to use application code or special data structures to resolve and merge these versions after the fact. Atomic operations can work well in a replicated context, especially if they are commutative (i.e., you can apply them in a different order on different replicas, and still get the same result). For example, incrementing a counter or adding an element to a set are commutative operations. That is the idea behind Riak 2.0 datatypes, which prevent lost updates across replicas. When a value is concurrently updated by different clients, Riak automatically merges together the updates in such a way that no updates are lost [39]. On the other hand, the last write wins (LWW) conflict resolution method is prone to lost updates, as discussed in 'Last write wins (discarding concurrent writes)'. Unfortunately, LWW is the default in many replicated databases.

## Write Skew and Phantoms

In the previous sections we saw dirty writes and lost updates , two kinds of race conditions that can occur when different transactions concurrently try to write to the same objects. In order to avoid data corruption, those race conditions need to be prevented-either automatically by the database, or by manual safeguards such as using locks or atomic write operations. However, that is not the end of the list of potential race conditions that can occur between concurrent writes. In this section we will see some subtler examples of conflicts. To begin, imagine this example: you are writing an application for doctors to manage their on-call shifts at a hospital. The hospital usually tries to have several doctors on call at any one time, but it absolutely must have at least one doctor on call. Doctors can give up their shifts (e.g., if they are sick themselves), provided that at least one colleague remains on call in that shift [40, 41].

<!-- PDF_PAGE: 327 -->

# PDF p. 327

Now imagine that Alice and Bob are the two on-call doctors for a particular
shift. Both are feeling unwell, so they both decide to request leave.
Unfortunately, they happen to click the button to go off call at
approximately the same time. What happens next is illustrated in Figure 7-
8.




               Figure 7-8. Example of write skew causing an application bug.

In each transaction, your application first checks that two or more doctors
are currently on call; if yes, it assumes it’s safe for one doctor to go off call.
Since the database is using snapshot isolation, both checks return 2, so both
transactions proceed to the next stage. Alice updates her own record to take
herself off call, and Bob updates his own record likewise. Both transactions
commit, and now no doctor is on call. Your requirement of having at least
one doctor on call has been violated.

Characterizing write skew
This anomaly is called write skew [28]. It is neither a dirty write nor a lost
update, because the two transactions are updating two different objects
(Alice’s and Bob’s on-call records, respectively). It is less obvious that a
conflict occurred here, but it’s definitely a race condition: if the two

### Visual source notes

Two doctors read an invariant separately, both go off call and together violate the minimum-staffing rule despite writing separate records.

[Original PDF p. 327 — asset-p0327-01 no Drive](https://drive.google.com/file/d/13Vc5dh_FYzJO_JHw-xG_PdewktTUanjc/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0327-01.png`

<!-- PDF_PAGE: 328 -->

# PDF p. 328

transactions had run one after another, the second doctor would have been
prevented from going off call. The anomalous behavior was only possible
because the transactions ran concurrently.
You can think of write skew as a generalization of the lost update problem.
Write skew can occur if two transactions read the same objects, and then
update some of those objects (different transactions may update different
objects). In the special case where different transactions update the same
object, you get a dirty write or lost update anomaly (depending on the
timing).
We saw that there are various different ways of preventing lost updates.
With write skew, our options are more restricted:

   Atomic single-object operations don’t help, as multiple objects are
   involved.
   The automatic detection of lost updates that you find in some
   implementations of snapshot isolation unfortunately doesn’t help either:
   write skew is not automatically detected in PostgreSQL’s repeatable
   read, MySQL/InnoDB’s repeatable read, Oracle’s serializable, or SQL
   Server’s snapshot isolation level [23]. Automatically preventing write
   skew requires true serializable isolation (see “Serializability”).
   Some databases allow you to configure constraints, which are then
   enforced by the database (e.g., uniqueness, foreign key constraints, or
   restrictions on a particular value). However, in order to specify that at
   least one doctor must be on call, you would need a constraint that
   involves multiple objects. Most databases do not have built-in support
   for such constraints, but you may be able to implement them with
   triggers or materialized views, depending on the database [42].
   If you can’t use a serializable isolation level, the second-best option in
   this case is probably to explicitly lock the rows that the transaction
   depends on. In the doctors example, you could write something like the
   following:

<!-- PDF_PAGE: 329 -->

# PDF p. 329

- As before, FOR UPDATE tells the database to lock all rows returned by this query. 0

```
BEGIN TRANSACTION; SELECT * FROM doctors WHERE on_call = true AND shift_id = 1234 FOR UPDATE; UPDATE doctors SET on_call = false WHERE name = 'Alice' AND shift_id = 1234; COMMIT;
```

## More examples of write skew

Write skew may seem like an esoteric issue at first, but once you're aware of it, you may notice more situations in which it can occur. Here are some more examples:

## Meeting room booking system

Say you want to enforce that there cannot be two bookings for the same meeting room at the same time [43]. When someone wants to make a booking, you first check for any conflicting bookings (i.e., bookings for the same room with an overlapping time range), and if none are found, you create the meeting (see Example 7-2). ix

```
BEGIN TRANSACTION; -- Check for any existing bookings that overlap with the period of noon-1pm SELECT COUNT(*) FROM bookings WHERE room_id = 123 AND end_time > '2015-01-01 12:00' AND start_time < '2015-01-01 13:00';
```

Example 7-2. A meeting room booking system tries to avoid doublebooking (not safe under snapshot isolation)

### Original PDF monospaced lines

```text
SELECT * FROM doctors
  WHERE on_call = true
  AND shift_id = 1234 FOR UPDATE;
```

```text
UPDATE doctors
  SET on_call = false
  WHERE name = 'Alice'
  AND shift_id = 1234;
```

```text
-- Check for any existing bookings that overlap with the period of noon-1pm
SELECT COUNT(*) FROM bookings
  WHERE room_id = 123 AND
    end_time > '2015-01-01 12:00' AND start_time < '2015-01-01 13:00';
```

<!-- PDF_PAGE: 330 -->

# PDF p. 330

```
-- If the previous query returned zero: INSERT INTO bookings (room_id, start_time, end_time, user_id) VALUES (123, '2015-01-01 12:00', '2015-01-01 13:00', 666); COMMIT;
```

Unfortunately, snapshot isolation does not prevent another user from concurrently inserting a conflicting meeting. In order to guarantee you won't get scheduling conflicts, you once again need serializable isolation.

## Multiplayer game

In Example 7-1, we used a lock to prevent lost updates (that is, making sure that two players can't move the same figure at the same time). However, the lock doesn't prevent players from moving two different figures to the same position on the board or potentially making some other move that violates the rules of the game. Depending on the kind of rule you are enforcing, you might be able to use a unique constraint, but otherwise you're vulnerable to write skew.

## Claiming a username

On a website where each user has a unique username, two users may try to create accounts with the same username at the same time. You may use a transaction to check whether a name is taken and, if not, create an account with that name. However, like in the previous examples, that is not safe under snapshot isolation. Fortunately, a unique constraint is a simple solution here (the second transaction that tries to register the username will be aborted due to violating the constraint).

## Preventing double-spending

A service that allows users to spend money or points needs to check that a user doesn't spend more than they have. You might implement this by inserting a tentative spending item into a user's account, listing all the items in the account, and checking that the sum is positive [44]. With write skew, it could happen that two spending items are inserted

### Original PDF monospaced lines

```text
-- If the previous query returned zero:
INSERT INTO bookings
  (room_id, start_time, end_time, user_id)
  VALUES (123, '2015-01-01 12:00', '2015-01-01 13:00', 666);
```

<!-- PDF_PAGE: 331 -->

# PDF p. 331

concurrently that together cause the balance to go negative, but that
   neither transaction notices the other.

Phantoms causing write skew
All of these examples follow a similar pattern:

1. A SELECT query checks whether some requirement is satisfied by
   searching for rows that match some search condition (there are at least
   two doctors on call, there are no existing bookings for that room at that
   time, the position on the board doesn’t already have another figure on it,
   the username isn’t already taken, there is still money in the account).
2. Depending on the result of the first query, the application code decides
   how to continue (perhaps to go ahead with the operation, or perhaps to
   report an error to the user and abort).

3. If the application decides to go ahead, it makes a write (INSERT, UPDATE,
   or DELETE) to the database and commits the transaction.
   The effect of this write changes the precondition of the decision of step
   2. In other words, if you were to repeat the SELECT query from step 1
   after commiting the write, you would get a different result, because the
   write changed the set of rows matching the search condition (there is
   now one fewer doctor on call, the meeting room is now booked for that
   time, the position on the board is now taken by the figure that was
   moved, the username is now taken, there is now less money in the
   account).
The steps may occur in a different order. For example, you could first make
the write, then the SELECT query, and finally decide whether to abort or
commit based on the result of the query.
In the case of the doctor on call example, the row being modified in step 3
was one of the rows returned in step 1, so we could make the transaction
safe and avoid write skew by locking the rows in step 1 (SELECT FOR
UPDATE). However, the other four examples are different: they check for the

<!-- PDF_PAGE: 332 -->

# PDF p. 332

absence of rows matching some search condition, and the write adds a row
matching the same condition. If the query in step 1 doesn’t return any rows,
SELECT FOR UPDATE can’t attach locks to anything.
This effect, where a write in one transaction changes the result of a search
query in another transaction, is called a phantom [3]. Snapshot isolation
avoids phantoms in read-only queries, but in read-write transactions like the
examples we discussed, phantoms can lead to particularly tricky cases of
write skew.

Materializing conflicts
If the problem of phantoms is that there is no object to which we can attach
the locks, perhaps we can artificially introduce a lock object into the
database?
For example, in the meeting room booking case you could imagine creating
a table of time slots and rooms. Each row in this table corresponds to a
particular room for a particular time period (say, 15 minutes). You create
rows for all possible combinations of rooms and time periods ahead of time,
e.g. for the next six months.
Now a transaction that wants to create a booking can lock (SELECT FOR
UPDATE) the rows in the table that correspond to the desired room and time
period. After it has acquired the locks, it can check for overlapping
bookings and insert a new booking as before. Note that the additional table
isn’t used to store information about the booking—it’s purely a collection of
locks which is used to prevent bookings on the same room and time range
from being modified concurrently.
This approach is called materializing conflicts, because it takes a phantom
and turns it into a lock conflict on a concrete set of rows that exist in the
database [11]. Unfortunately, it can be hard and error-prone to figure out
how to materialize conflicts, and it’s ugly to let a concurrency control
mechanism leak into the application data model. For those reasons,
materializing conflicts should be considered a last resort if no alternative is
possible. A serializable isolation level is much preferable in most cases.

<!-- PDF_PAGE: 333 -->

# PDF p. 333

Serializability
In this chapter we have seen several examples of transactions that are prone
to race conditions. Some race conditions are prevented by the read
committed and snapshot isolation levels, but others are not. We encountered
some particularly tricky examples with write skew and phantoms. It’s a sad
situation:

   Isolation levels are hard to understand, and inconsistently implemented
   in different databases (e.g., the meaning of “repeatable read” varies
   significantly).
   If you look at your application code, it’s difficult to tell whether it is safe
   to run at a particular isolation level—especially in a large application,
   where you might not be aware of all the things that may be happening
   concurrently.
   There are no good tools to help us detect race conditions. In principle,
   static analysis may help [26], but research techniques have not yet found
   their way into practical use. Testing for concurrency issues is hard,
   because they are usually nondeterministic—problems only occur if you
   get unlucky with the timing.

This is not a new problem—it has been like this since the 1970s, when
weak isolation levels were first introduced [2]. All along, the answer from
researchers has been simple: use serializable isolation!
Serializable isolation is usually regarded as the strongest isolation level. It
guarantees that even though transactions may execute in parallel, the end
result is the same as if they had executed one at a time, serially, without any
concurrency. Thus, the database guarantees that if the transactions behave
correctly when run individually, they continue to be correct when run
concurrently—in other words, the database prevents all possible race
conditions.
But if serializable isolation is so much better than the mess of weak
isolation levels, then why isn’t everyone using it? To answer this question,

<!-- PDF_PAGE: 334 -->

# PDF p. 334

we need to look at the options for implementing serializability, and how
they perform. Most databases that provide serializability today use one of
three techniques, which we will explore in the rest of this chapter:

   Literally executing transactions in a serial order (see “Actual Serial
   Execution”)
   Two-phase locking (see “Two-Phase Locking (2PL)”), which for several
   decades was the only viable option
   Optimistic concurrency control techniques such as serializable snapshot
   isolation (see “Serializable Snapshot Isolation (SSI)”)

For now, we will discuss these techniques primarily in the context of single-
node databases; in Chapter 9 we will examine how they can be generalized
to transactions that involve multiple nodes in a distributed system.

Actual Serial Execution
The simplest way of avoiding concurrency problems is to remove the
concurrency entirely: to execute only one transaction at a time, in serial
order, on a single thread. By doing so, we completely sidestep the problem
of detecting and preventing conflicts between transactions: the resulting
isolation is by definition serializable.
Even though this seems like an obvious idea, database designers only fairly
recently—around 2007—decided that a single-threaded loop for executing
transactions was feasible [45]. If multi-threaded concurrency was
considered essential for getting good performance during the previous 30
years, what changed to make single-threaded execution possible?
Two developments caused this rethink:

   RAM became cheap enough that for many use cases is now feasible to
   keep the entire active dataset in memory (see “Keeping everything in
   memory”). When all data that a transaction needs to access is in
   memory, transactions can execute much faster than if they have to wait
   for data to be loaded from disk.

<!-- PDF_PAGE: 335 -->

# PDF p. 335

- Database designers realized that OLTP transactions are usually short and only make a small number of reads and writes (see 'Transaction Processing or Analytics?'). By contrast, long-running analytic queries are typically read-only, so they can be run on a consistent snapshot (using snapshot isolation) outside of the serial execution loop.

The approach of executing transactions serially is implemented in VoltDB/H-Store, Redis, and Datomic [46, 47, 48]. A system designed for single-threaded execution can sometimes perform better than a system that supports concurrency, because it can avoid the coordination overhead of locking. However, its throughput is limited to that of a single CPU core. In order to make the most of that single thread, transactions need to be

structured differently from their traditional form. Encapsulating transactions in stored procedures In the early days of databases, the intention was that a database transaction could encompass an entire flow of user activity. For example, booking an airline ticket is a multi-stage process (searching for routes, fares, and available seats; deciding on an itinerary; booking seats on each of the flights of the itinerary; entering passenger details; making payment). Database designers thought that it would be neat if that entire process was one transaction so that it could be committed atomically. Unfortunately, humans are very slow to make up their minds and respond. If a database transaction needs to wait for input from a user, the database needs to support a potentially huge number of concurrent transactions, most of them idle. Most databases cannot do that efficiently, and so almost all OLTP applications keep transactions short by avoiding interactively waiting for a user within a transaction. On the web, this means that a transaction is committed within the same HTTP request-a transaction does not span multiple requests. A new HTTP request starts a new transaction. Even though the human has been taken out of the critical path, transactions have continued to be executed in an interactive client/server style, one statement at a time. An application makes a query, reads the result, perhaps makes another query depending on the result of the first query, and so on.

<!-- PDF_PAGE: 336 -->

# PDF p. 336

The queries and results are sent back and forth between the application code (running on one machine) and the database server (on another machine). In this interactive style of transaction, a lot of time is spent in network communication between the application and the database. If you were to disallow concurrency in the database and only process one transaction at a time, the throughput would be dreadful because the database would spend most of its time waiting for the application to issue the next query for the current transaction. In this kind of database, it's necessary to process multiple transactions concurrently in order to get reasonable performance. For this reason, systems with single-threaded serial transaction processing don't allow interactive multi-statement transactions. Instead, the application must submit the entire transaction code to the database ahead of time, as a stored procedure . The differences between these approaches is illustrated in Figure 7-9. Provided that all data required by a transaction is in memory, the stored procedure can execute very fast, without waiting for any network or disk I/O.



Figure 7-9. The difference between an interactive transaction and a stored procedure (using the example transaction of Figure 7-8).

## Pros and cons of stored procedures

Stored procedures have existed for some time in relational databases, and they have been part of the SQL standard (SQL/PSM) since 1999. They have gained a somewhat bad reputation, for various reasons:

### Visual source notes

Interactive transactions incur multiple round trips, while submitting a stored procedure moves the whole transaction to the database.

[Original PDF p. 336 — asset-p0336-01 no Drive](https://drive.google.com/file/d/17frdLk3RljZf_goDTc8TBNFXfdJ_bR9j/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0336-01.png`

<!-- PDF_PAGE: 337 -->

# PDF p. 337

gained a somewhat bad reputation, for various reasons:
   Each database vendor has its own language for stored procedures
   (Oracle has PL/SQL, SQL Server has T-SQL, PostgreSQL has
   PL/pgSQL, etc.). These languages haven’t kept up with developments in
   general-purpose programming languages, so they look quite ugly and
   archaic from today’s point of view, and they lack the ecosystem of
   libraries that you find with most programming languages.
   Code running in a database is difficult to manage: compared to an
   application server, it’s harder to debug, more awkward to keep in version
   control and deploy, trickier to test, and difficult to integrate with a
   metrics collection system for monitoring.
   A database is often much more performance-sensitive than an
   application server, because a single database instance is often shared by
   many application servers. A badly written stored procedure (e.g., using a
   lot of memory or CPU time) in a database can cause much more trouble
   than equivalent badly written code in an application server.

However, those issues can be overcome. Modern implementations of stored
procedures have abandoned PL/SQL and use existing general-purpose
programming languages instead: VoltDB uses Java or Groovy, Datomic
uses Java or Clojure, and Redis uses Lua.
With stored procedures and in-memory data, executing all transactions on a
single thread becomes feasible. As they don’t need to wait for I/O and they
avoid the overhead of other concurrency control mechanisms, they can
achieve quite good throughput on a single thread.
VoltDB also uses stored procedures for replication: instead of copying a
transaction’s writes from one node to another, it executes the same stored
procedure on each replica. VoltDB therefore requires that stored procedures
are deterministic (when run on different nodes, they must produce the same
result). If a transaction needs to use the current date and time, for example,
it must do so through special deterministic APIs.

<!-- PDF_PAGE: 338 -->

# PDF p. 338

## Partitioning

Executing all transactions serially makes concurrency control much simpler, but limits the transaction throughput of the database to the speed of a single CPU core on a single machine. Read-only transactions may execute elsewhere, using snapshot isolation, but for applications with high write throughput, the single-threaded transaction processor can become a serious bottleneck. In order to scale to multiple CPU cores, and multiple nodes, you can potentially partition your data (see Chapter 6), which is supported in VoltDB. If you can find a way of partitioning your dataset so that each transaction only needs to read and write data within a single partition, then each partition can have its own transaction processing thread running independently from the others. In this case, you can give each CPU core its own partition, which allows your transaction throughput to scale linearly with the number of CPU cores [47]. However, for any transaction that needs to access multiple partitions, the database must coordinate the transaction across all the partitions that it touches. The stored procedure needs to be performed in lock-step across all partitions to ensure serializability across the whole system. Since cross-partition transactions have additional coordination overhead, they are vastly slower than single-partition transactions. V oltDB reports a throughput of about 1,000 cross-partition writes per second, which is orders of magnitude below its single-partition throughput and cannot be increased by adding more machines [49]. Whether transactions can be single-partition depends very much on the structure of the data used by the application. Simple key-value data can often be partitioned very easily, but data with multiple secondary indexes is likely to require a lot of cross-partition coordination (see 'Partitioning and Secondary Indexes').

## Summary of serial execution

<!-- PDF_PAGE: 339 -->

# PDF p. 339

Serial execution of transactions has become a viable way of achieving
serializable isolation within certain constraints:
   Every transaction must be small and fast, because it takes only one slow
   transaction to stall all transaction processing.
   It is limited to use cases where the active dataset can fit in memory.
   Rarely accessed data could potentially be moved to disk, but if it needed
   to be accessed in a single-threaded transaction, the system would get
   very slow.x
   Write throughput must be low enough to be handled on a single CPU
   core, or else transactions need to be partitioned without requiring cross-
   partition coordination.
   Cross-partition transactions are possible, but there is a hard limit to the
   extent to which they can be used.

Two-Phase Locking (2PL)
For around 30 years, there was only one widely used algorithm for
serializability in databases: two-phase locking (2PL).xi


                                 2PL IS NOT 2PC
    Note that while two-phase locking (2PL) sounds very similar to two-phase commit
    (2PC), they are completely different things. We will discuss 2PC in Chapter 9.



We saw previously that locks are often used to prevent dirty writes (see “No
dirty writes”): if two transactions concurrently try to write to the same
object, the lock ensures that the second writer must wait until the first one
has finished its transaction (aborted or committed) before it may continue.
Two-phase locking is similar, but makes the lock requirements much
stronger. Several transactions are allowed to concurrently read the same

<!-- PDF_PAGE: 340 -->

# PDF p. 340

object as long as nobody is writing to it. But as soon as anyone wants to
write (modify or delete) an object, exclusive access is required:

   If transaction A has read an object and transaction B wants to write to
   that object, B must wait until A commits or aborts before it can continue.
   (This ensures that B can’t change the object unexpectedly behind A’s
   back.)
   If transaction A has written an object and transaction B wants to read
   that object, B must wait until A commits or aborts before it can continue.
   (Reading an old version of the object, like in Figure 7-1, is not
   acceptable under 2PL.)

In 2PL, writers don’t just block other writers; they also block readers and
vice versa. Snapshot isolation has the mantra readers never block writers,
and writers never block readers (see “Implementing snapshot isolation”),
which captures this key difference between snapshot isolation and two-
phase locking. On the other hand, because 2PL provides serializability, it
protects against all the race conditions discussed earlier, including lost
updates and write skew.

Implementation of two-phase locking
2PL is used by the serializable isolation level in MySQL (InnoDB) and
SQL Server, and the repeatable read isolation level in DB2 [23, 36].
The blocking of readers and writers is implemented by a having a lock on
each object in the database. The lock can either be in shared mode or in
exclusive mode. The lock is used as follows:
   If a transaction wants to read an object, it must first acquire the lock in
   shared mode. Several transactions are allowed to hold the lock in shared
   mode simultaneously, but if another transaction already has an exclusive
   lock on the object, these transactions must wait.
   If a transaction wants to write to an object, it must first acquire the lock
   in exclusive mode. No other transaction may hold the lock at the same

<!-- PDF_PAGE: 341 -->

# PDF p. 341

time (either in shared or in exclusive mode), so if there is any existing
   lock on the object, the transaction must wait.
   If a transaction first reads and then writes an object, it may upgrade its
   shared lock to an exclusive lock. The upgrade works the same as getting
   an exclusive lock directly.
   After a transaction has acquired the lock, it must continue to hold the
   lock until the end of the transaction (commit or abort). This is where the
   name “two-phase” comes from: the first phase (while the transaction is
   executing) is when the locks are acquired, and the second phase (at the
   end of the transaction) is when all the locks are released.

Since so many locks are in use, it can happen quite easily that transaction A
is stuck waiting for transaction B to release its lock, and vice versa. This
situation is called deadlock. The database automatically detects deadlocks
between transactions and aborts one of them so that the others can make
progress. The aborted transaction needs to be retried by the application.

Performance of two-phase locking
The big downside of two-phase locking, and the reason why it hasn’t been
used by everybody since the 1970s, is performance: transaction throughput
and response times of queries are significantly worse under two-phase
locking than under weak isolation.
This is partly due to the overhead of acquiring and releasing all those locks,
but more importantly due to reduced concurrency. By design, if two
concurrent transactions try to do anything that may in any way result in a
race condition, one has to wait for the other to complete.
Traditional relational databases don’t limit the duration of a transaction,
because they are designed for interactive applications that wait for human
input. Consequently, when one transaction has to wait on another, there is
no limit on how long it may have to wait. Even if you make sure that you
keep all your transactions short, a queue may form if several transactions

<!-- PDF_PAGE: 342 -->

# PDF p. 342

want to access the same object, so a transaction may have to wait for
several others to complete before it can do anything.
For this reason, databases running 2PL can have quite unstable latencies,
and they can be very slow at high percentiles (see “Describing
Performance”) if there is contention in the workload. It may take just one
slow transaction, or one transaction that accesses a lot of data and acquires
many locks, to cause the rest of the system to grind to a halt. This instability
is problematic when robust operation is required.
Although deadlocks can happen with the lock-based read committed
isolation level, they occur much more frequently under 2PL serializable
isolation (depending on the access patterns of your transaction). This can be
an additional performance problem: when a transaction is aborted due to
deadlock and is retried, it needs to do its work all over again. If deadlocks
are frequent, this can mean significant wasted effort.

Predicate locks
In the preceding description of locks, we glossed over a subtle but
important detail. In “Phantoms causing write skew” we discussed the
problem of phantoms—that is, one transaction changing the results of
another transaction’s search query. A database with serializable isolation
must prevent phantoms.
In the meeting room booking example this means that if one transaction has
searched for existing bookings for a room within a certain time window
(see Example 7-2), another transaction is not allowed to concurrently insert
or update another booking for the same room and time range. (It’s okay to
concurrently insert bookings for other rooms, or for the same room at a
different time that doesn’t affect the proposed booking.)
How do we implement this? Conceptually, we need a predicate lock [3]. It
works similarly to the shared/exclusive lock described earlier, but rather
than belonging to a particular object (e.g., one row in a table), it belongs to
all objects that match some search condition, such as:

<!-- PDF_PAGE: 343 -->

# PDF p. 343

SELECT * FROM bookings
    WHERE room_id = 123 AND
      end_time > '2018-01-01 12:00' AND
      start_time < '2018-01-01 13:00';


A predicate lock restricts access as follows:

   If transaction A wants to read objects matching some condition, like in
   that SELECT query, it must acquire a shared-mode predicate lock on the
   conditions of the query. If another transaction B currently has an
   exclusive lock on any object matching those conditions, A must wait
   until B releases its lock before it is allowed to make its query.
   If transaction A wants to insert, update, or delete any object, it must first
   check whether either the old or the new value matches any existing
   predicate lock. If there is a matching predicate lock held by transaction
   B, then A must wait until B has committed or aborted before it can
   continue.
The key idea here is that a predicate lock applies even to objects that do not
yet exist in the database, but which might be added in the future
(phantoms). If two-phase locking includes predicate locks, the database
prevents all forms of write skew and other race conditions, and so its
isolation becomes serializable.

Index-range locks
Unfortunately, predicate locks do not perform well: if there are many locks
by active transactions, checking for matching locks becomes time-
consuming. For that reason, most databases with 2PL actually implement
index-range locking (also known as next-key locking), which is a simplified
approximation of predicate locking [41, 50].
It’s safe to simplify a predicate by making it match a greater set of objects.
For example, if you have a predicate lock for bookings of room 123
between noon and 1 p.m., you can approximate it by locking bookings for
room 123 at any time, or you can approximate it by locking all rooms (not
just room 123) between noon and 1 p.m. This is safe, because any write that

### Original PDF monospaced lines

```text
SELECT * FROM bookings
  WHERE room_id = 123 AND
    end_time   > '2018-01-01 12:00' AND
    start_time < '2018-01-01 13:00';
```

<!-- PDF_PAGE: 344 -->

# PDF p. 344

matches the original predicate will definitely also match the
approximations.
In the room bookings database you would probably have an index on the
room_id column, and/or indexes on start_time and end_time (otherwise
the preceding query would be very slow on a large database):

   Say your index is on room_id, and the database uses this index to find
   existing bookings for room 123. Now the database can simply attach a
   shared lock to this index entry, indicating that a transaction has searched
   for bookings of room 123.
   Alternatively, if the database uses a time-based index to find existing
   bookings, it can attach a shared lock to a range of values in that index,
   indicating that a transaction has searched for bookings that overlap with
   the time period of noon to 1 p.m. on January 1, 2018.
Either way, an approximation of the search condition is attached to one of
the indexes. Now, if another transaction wants to insert, update, or delete a
booking for the same room and/or an overlapping time period, it will have
to update the same part of the index. In the process of doing so, it will
encounter the shared lock, and it will be forced to wait until the lock is
released.
This provides effective protection against phantoms and write skew. Index-
range locks are not as precise as predicate locks would be (they may lock a
bigger range of objects than is strictly necessary to maintain serializability),
but since they have much lower overheads, they are a good compromise.
If there is no suitable index where a range lock can be attached, the
database can fall back to a shared lock on the entire table. This will not be
good for performance, since it will stop all other transactions writing to the
table, but it’s a safe fallback position.

Serializable Snapshot Isolation (SSI)

<!-- PDF_PAGE: 345 -->

# PDF p. 345

This chapter has painted a bleak picture of concurrency control in databases. On the one hand, we have implementations of serializability that don't perform well (two-phase locking) or don't scale well (serial execution). On the other hand, we have weak isolation levels that have good performance, but are prone to various race conditions (lost updates, write skew, phantoms, etc.). Are serializable isolation and good performance fundamentally at odds with each other? Perhaps not: an algorithm called serializable snapshot isolation (SSI) is very promising. It provides full serializability, but has only a small performance penalty compared to snapshot isolation. SSI is fairly new: it was first described in 2008 [40] and is the subject of Michael Cahill's PhD thesis [51]. Today SSI is used both in single-node databases (the serializable isolation level in PostgreSQL since version 9.1 [41]) and distributed databases (FoundationDB uses a similar algorithm). As SSI is so young compared to other concurrency control mechanisms, it is still proving its performance in practice, but it has the possibility of being fast enough to become the new

default in the future. Pessimistic versus optimistic concurrency control Two-phase locking is a so-called pessimistic concurrency control mechanism: it is based on the principle that if anything might possibly go wrong (as indicated by a lock held by another transaction), it's better to wait until the situation is safe again before doing anything. It is like mutual exclusion , which is used to protect data structures in multi-threaded programming. Serial execution is, in a sense, pessimistic to the extreme: it is essentially equivalent to each transaction having an exclusive lock on the entire database (or one partition of the database) for the duration of the transaction. We compensate for the pessimism by making each transaction very fast to execute, so it only needs to hold the 'lock' for a short time.

<!-- PDF_PAGE: 346 -->

# PDF p. 346

By contrast, serializable snapshot isolation is an optimistic concurrency
control technique. Optimistic in this context means that instead of blocking
if something potentially dangerous happens, transactions continue anyway,
in the hope that everything will turn out all right. When a transaction wants
to commit, the database checks whether anything bad happened (i.e.,
whether isolation was violated); if so, the transaction is aborted and has to
be retried. Only transactions that executed serializably are allowed to
commit.
Optimistic concurrency control is an old idea [52], and its advantages and
disadvantages have been debated for a long time [53]. It performs badly if
there is high contention (many transactions trying to access the same
objects), as this leads to a high proportion of transactions needing to abort.
If the system is already close to its maximum throughput, the additional
transaction load from retried transactions can make performance worse.
However, if there is enough spare capacity, and if contention between
transactions is not too high, optimistic concurrency control techniques tend
to perform better than pessimistic ones. Contention can be reduced with
commutative atomic operations: for example, if several transactions
concurrently want to increment a counter, it doesn’t matter in which order
the increments are applied (as long as the counter isn’t read in the same
transaction), so the concurrent increments can all be applied without
conflicting.
As the name suggests, SSI is based on snapshot isolation—that is, all reads
within a transaction are made from a consistent snapshot of the database
(see “Snapshot Isolation and Repeatable Read”). This is the main difference
compared to earlier optimistic concurrency control techniques. On top of
snapshot isolation, SSI adds an algorithm for detecting serialization
conflicts among writes and determining which transactions to abort.

Decisions based on an outdated premise
When we previously discussed write skew in snapshot isolation (see “Write
Skew and Phantoms”), we observed a recurring pattern: a transaction reads
some data from the database, examines the result of the query, and decides

<!-- PDF_PAGE: 347 -->

# PDF p. 347

to take some action (write to the database) based on the result that it saw.
However, under snapshot isolation, the result from the original query may
no longer be up-to-date by the time the transaction commits, because the
data may have been modified in the meantime.
Put another way, the transaction is taking an action based on a premise (a
fact that was true at the beginning of the transaction, e.g., “There are
currently two doctors on call”). Later, when the transaction wants to
commit, the original data may have changed—the premise may no longer
be true.
When the application makes a query (e.g., “How many doctors are currently
on call?”), the database doesn’t know how the application logic uses the
result of that query. To be safe, the database needs to assume that any
change in the query result (the premise) means that writes in that
transaction may be invalid. In other words, there may be a causal
dependency between the queries and the writes in the transaction. In order
to provide serializable isolation, the database must detect situations in
which a transaction may have acted on an outdated premise and abort the
transaction in that case.
How does the database know if a query result might have changed? There
are two cases to consider:

   Detecting reads of a stale MVCC object version (uncommitted write
   occurred before the read)
   Detecting writes that affect prior reads (the write occurs after the read)

Detecting stale MVCC reads
Recall that snapshot isolation is usually implemented by multi-version
concurrency control (MVCC; see Figure 7-10). When a transaction reads
from a consistent snapshot in an MVCC database, it ignores writes that
were made by any other transactions that hadn’t yet committed at the time
when the snapshot was taken. In Figure 7-10, transaction 43 sees Alice as
having on_call = true, because transaction 42 (which modified Alice’s
on-call status) is uncommitted. However, by the time transaction 43 wants

<!-- PDF_PAGE: 348 -->

# PDF p. 348

to commit, transaction 42 has already committed. This means that the write
that was ignored when reading from the consistent snapshot has now taken
effect, and transaction 43’s premise is no longer true.




    Figure 7-10. Detecting when a transaction reads outdated values from an MVCC snapshot.

In order to prevent this anomaly, the database needs to track when a
transaction ignores another transaction’s writes due to MVCC visibility
rules. When the transaction wants to commit, the database checks whether
any of the ignored writes have now been committed. If so, the transaction
must be aborted.
Why wait until committing? Why not abort transaction 43 immediately
when the stale read is detected? Well, if transaction 43 was a read-only
transaction, it wouldn’t need to be aborted, because there is no risk of write
skew. At the time when transaction 43 makes its read, the database doesn’t
yet know whether that transaction is going to later perform a write.
Moreover, transaction 42 may yet abort or may still be uncommitted at the
time when transaction 43 is committed, and so the read may turn out not to
have been stale after all. By avoiding unnecessary aborts, SSI preserves
snapshot isolation’s support for long-running reads from a consistent
snapshot.

Detecting writes that affect prior reads

### Verified original source excerpt

**Figure 7-10.** Transaction versions in the serializable snapshot isolation example.

| shift_id | name | on_call | created_by | deleted_by |
| --- | --- | --- | --- | --- |
| 1234 | Alice | true | 1 | 42 |
| 1234 | Alice | false | 42 | — |
| 1234 | Bob | true | 1 | — |
| 1234 | Carol | false | 1 | — |

### Visual source notes

Serializable snapshot isolation can detect a read based on an obsolete version and abort the second transaction.

[Original PDF p. 348 — asset-p0348-01 no Drive](https://drive.google.com/file/d/1rWv24TETQoTFBTap4Ahz3Y3ULpC4WIm8/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0348-01.png`

<!-- PDF_PAGE: 349 -->

# PDF p. 349

The second case to consider is when another transaction modifies data after
it has been read. This case is illustrated in Figure 7-11.




  Figure 7-11. In serializable snapshot isolation, detecting when one transaction modifies another
                                         transaction’s reads.

In the context of two-phase locking we discussed index-range locks (see
“Index-range locks”), which allow the database to lock access to all rows
matching some search query, such as WHERE shift_id = 1234. We can
use a similar technique here, except that SSI locks don’t block other
transactions.
In Figure 7-11, transactions 42 and 43 both search for on-call doctors
during shift 1234. If there is an index on shift_id, the database can use the
index entry 1234 to record the fact that transactions 42 and 43 read this
data. (If there is no index, this information can be tracked at the table level.)
This information only needs to be kept for a while: after a transaction has
finished (committed or aborted), and all concurrent transactions have
finished, the database can forget what data it read.
When a transaction writes to the database, it must look in the indexes for
any other transactions that have recently read the affected data. This process
is similar to acquiring a write lock on the affected key range, but rather than
blocking until the readers have committed, the lock acts as a tripwire: it

### Verified original source excerpt

**Figure 7-11.** Index-range locks on doctors.shift_id index.

| key range | information |
| --- | --- |
| 1234 | read by transaction 42 |
| 1234 | read by transaction 43 |

| version | shift_id | name | on_call |
| --- | --- | --- | --- |
| old | 1234 | Alice | true |
| new | 1234 | Alice | false |

### Visual source notes

An index-range read boundary allows SSI to detect a concurrent write after a read and reject the unsafe schedule.

[Original PDF p. 349 — asset-p0349-01 no Drive](https://drive.google.com/file/d/1giTaYS5FO5hQxyqr3YwIASShdylssMEP/view?usp=drivesdk) `Imagens/designing-data-intensive-applications/asset-p0349-01.png`

<!-- PDF_PAGE: 350 -->

# PDF p. 350

simply notifies the transactions that the data they read may no longer be up
to date.
In Figure 7-11, transaction 43 notifies transaction 42 that its prior read is
outdated, and vice versa. Transaction 42 is first to commit, and it is
successful: although transaction 43’s write affected 42, 43 hasn’t yet
committed, so the write has not yet taken effect. However, when transaction
43 wants to commit, the conflicting write from 42 has already been
committed, so 43 must abort.

Performance of serializable snapshot isolation
As always, many engineering details affect how well an algorithm works in
practice. For example, one trade-off is the granularity at which transactions’
reads and writes are tracked. If the database keeps track of each
transaction’s activity in great detail, it can be precise about which
transactions need to abort, but the bookkeeping overhead can become
significant. Less detailed tracking is faster, but may lead to more
transactions being aborted than strictly necessary.
In some cases, it’s okay for a transaction to read information that was
overwritten by another transaction: depending on what else happened, it’s
sometimes possible to prove that the result of the execution is nevertheless
serializable. PostgreSQL uses this theory to reduce the number of
unnecessary aborts [11, 41].
Compared to two-phase locking, the big advantage of serializable snapshot
isolation is that one transaction doesn’t need to block waiting for locks held
by another transaction. Like under snapshot isolation, writers don’t block
readers, and vice versa. This design principle makes query latency much
more predictable and less variable. In particular, read-only queries can run
on a consistent snapshot without requiring any locks, which is very
appealing for read-heavy workloads.
Compared to serial execution, serializable snapshot isolation is not limited
to the throughput of a single CPU core: FoundationDB distributes the
detection of serialization conflicts across multiple machines, allowing it to

<!-- PDF_PAGE: 351 -->

# PDF p. 351

scale to very high throughput. Even though data may be partitioned across
multiple machines, transactions can read and write data in multiple
partitions while ensuring serializable isolation [54].
The rate of aborts significantly affects the overall performance of SSI. For
example, a transaction that reads and writes data over a long period of time
is likely to run into conflicts and abort, so SSI requires that read-write
transactions be fairly short (long-running read-only transactions may be
okay). However, SSI is probably less sensitive to slow transactions than
two-phase locking or serial execution.


Summary
Transactions are an abstraction layer that allows an application to pretend
that certain concurrency problems and certain kinds of hardware and
software faults don’t exist. A large class of errors is reduced down to a
simple transaction abort, and the application just needs to try again.
In this chapter we saw many examples of problems that transactions help
prevent. Not all applications are susceptible to all those problems: an
application with very simple access patterns, such as reading and writing
only a single record, can probably manage without transactions. However,
for more complex access patterns, transactions can hugely reduce the
number of potential error cases you need to think about.
Without transactions, various error scenarios (processes crashing, network
interruptions, power outages, disk full, unexpected concurrency, etc.) mean
that data can become inconsistent in various ways. For example,
denormalized data can easily go out of sync with the source data. Without
transactions, it becomes very difficult to reason about the effects that
complex interacting accesses can have on the database.
In this chapter, we went particularly deep into the topic of concurrency
control. We discussed several widely used isolation levels, in particular
read committed, snapshot isolation (sometimes called repeatable read), and

<!-- PDF_PAGE: 352 -->

# PDF p. 352

serializable. We characterized those isolation levels by discussing various
examples of race conditions:
Dirty reads
   One client reads another client’s writes before they have been
   committed. The read committed isolation level and stronger levels
   prevent dirty reads.
Dirty writes
   One client overwrites data that another client has written, but not yet
   committed. Almost all transaction implementations prevent dirty writes.
Read skew (nonrepeatable reads)
   A client sees different parts of the database at different points in time.
   This issue is most commonly prevented with snapshot isolation, which
   allows a transaction to read from a consistent snapshot at one point in
   time. It is usually implemented with multi-version concurrency control
   (MVCC).
Lost updates
   Two clients concurrently perform a read-modify-write cycle. One
   overwrites the other’s write without incorporating its changes, so data is
   lost. Some implementations of snapshot isolation prevent this anomaly
   automatically, while others require a manual lock (SELECT FOR
   UPDATE).
Write skew
   A transaction reads something, makes a decision based on the value it
   saw, and writes the decision to the database. However, by the time the
   write is made, the premise of the decision is no longer true. Only
   serializable isolation prevents this anomaly.

Phantom reads

<!-- PDF_PAGE: 353 -->

# PDF p. 353

A transaction reads objects that match some search condition. Another
   client makes a write that affects the results of that search. Snapshot
   isolation prevents straightforward phantom reads, but phantoms in the
   context of write skew require special treatment, such as index-range
   locks.
Weak isolation levels protect against some of those anomalies but leave
you, the application developer, to handle others manually (e.g., using
explicit locking). Only serializable isolation protects against all of these
issues. We discussed three different approaches to implementing
serializable transactions:
Literally executing transactions in a serial order
   If you can make each transaction very fast to execute, and the
   transaction throughput is low enough to process on a single CPU core,
   this is a simple and effective option.
Two-phase locking
   For decades this has been the standard way of implementing
   serializability, but many applications avoid using it because of its
   performance characteristics.
Serializable snapshot isolation (SSI)
   A fairly new algorithm that avoids most of the downsides of the
   previous approaches. It uses an optimistic approach, allowing
   transactions to proceed without blocking. When a transaction wants to
   commit, it is checked, and it is aborted if the execution was not
   serializable.
The examples in this chapter used a relational data model. However, as
discussed in “The need for multi-object transactions”, transactions are a
valuable database feature, no matter which data model is used.
In this chapter, we explored ideas and algorithms mostly in the context of a
database running on a single machine. Transactions in distributed databases

<!-- PDF_PAGE: 354 -->

# PDF p. 354

open a new set of difficult challenges, which we’ll discuss in the next two
chapters.

Footnotes
i Joe Hellerstein has remarked that the C in ACID was “tossed in to make

the acronym work” in Härder and Reuter’s paper [7], and that it wasn’t
considered important at the time.
ii Arguably, an incorrect counter in an email application is not a particularly

critical problem. Alternatively, think of a customer account balance instead
of an unread counter, and a payment transaction instead of an email.
iii This is not ideal. If the TCP connection is interrupted, the transaction

must be aborted. If the interruption happens after the client has requested a
commit but before the server acknowledges that the commit happened, the
client doesn’t know whether the transaction was committed or not. To solve
this issue, a transaction manager can group operations by a unique
transaction identifier that is not bound to a particular TCP connection. We
will return to this topic in “The End-to-End Argument for Databases”.
iv Strictly speaking, the term atomic increment uses the word atomic in the

sense of multi-threaded programming. In the context of ACID, it should
actually be called isolated or serializable increment. But that’s getting
nitpicky.
v Some databases support an even weaker isolation level called read

uncommitted. It prevents dirty writes, but does not prevent dirty reads.
vi At the time of writing, the only mainstream databases that use locks for

read committed isolation are IBM DB2 and Microsoft SQL Server in the
read_committed_snapshot=off configuration [23, 36].
vii To be precise, transaction IDs are 32-bit integers, so they overflow after

approximately 4 billion transactions. PostgreSQL’s vacuum process
performs cleanup which ensures that overflow does not affect the data.
viii It is possible, albeit fairly complicated, to express the editing of a text

document as a stream of atomic mutations. See “Automatic Conflict

<!-- PDF_PAGE: 355 -->

# PDF p. 355

Resolution” for some pointers.
ix In PostgreSQL you can do this more elegantly using range types, but they

are not widely supported in other databases.
x If a transaction needs to access data that’s not in memory, the best solution

may be to abort the transaction, asynchronously fetch the data into memory
while continuing to process other transactions, and then restart the
transaction when the data has been loaded. This approach is known as anti-
caching, as previously mentioned in “Keeping everything in memory”.
xi Sometimes called strong strict two-phase locking (SS2PL) to distinguish

it from other variants of 2PL.

References
[1] Donald D. Chamberlin, Morton M. Astrahan, Michael W. Blasgen, et
al.: “A History and Evaluation of System R,” Communications of the ACM,
volume 24, number 10, pages 632–646, October 1981.
doi:10.1145/358769.358784
[2] Jim N. Gray, Raymond A. Lorie, Gianfranco R. Putzolu, and Irving L.
Traiger: “Granularity of Locks and Degrees of Consistency in a Shared
Data Base,” in Modelling in Data Base Management Systems: Proceedings
of the IFIP Working Conference on Modelling in Data Base Management
Systems, edited by G. M. Nijssen, pages 364–394, Elsevier/North Holland
Publishing, 1976. Also in Readings in Database Systems, 4th edition, edited
by Joseph M. Hellerstein and Michael Stonebraker, MIT Press, 2005. ISBN:
978-0-262-69314-1
[3] Kapali P. Eswaran, Jim N. Gray, Raymond A. Lorie, and Irving L.
Traiger: “The Notions of Consistency and Predicate Locks in a Database
System,” Communications of the ACM, volume 19, number 11, pages 624–
633, November 1976.
[4] “ACID Transactions Are Incredibly Helpful,” FoundationDB, LLC,
2013.

<!-- PDF_PAGE: 356 -->

# PDF p. 356

[5] John D. Cook: 'ACID Versus BASE for Database Transactions,' johndcook.com , July 6, 2009. [6] Gavin Clarke: 'NoSQL's CAP Theorem Busters: We Don't Drop ACID,' theregister.co.uk , November 22, 2012. [7] Theo Härder and Andreas Reuter: 'Principles of Transaction-Oriented Database Recovery,' ACM Computing Surveys , volume 15, number 4, pages 287-317, December 1983. doi:10.1145/289.291 [8] Peter Bailis, Alan Fekete, Ali Ghodsi, et al.: 'HAT, not CAP: Towards Highly Available Transactions,' at 14th USENIX Workshop on Hot Topics in Operating Systems (HotOS), May 2013. [9] Armando Fox, Steven D. Gribble, Yatin Chawathe, et al.: 'ClusterBased Scalable Network Services,' at 16th ACM Symposium on Operating Systems Principles (SOSP), October 1997. [10] Philip A. Bernstein, Vassos Hadzilacos, and Nathan Goodman: Concurrency Control and Recovery in Database Systems . Addison-Wesley, 1987. ISBN: 978-0-201-10715-9, available online at research.microsoft.com . [11] Alan Fekete, Dimitrios Liarokapis, Elizabeth O'Neil, et al.: 'Making Snapshot Isolation Serializable,' ACM Transactions on Database Systems , volume 30, number 2, pages 492-528, June 2005. doi:10.1145/1071610.1071615 [12] Mai Zheng, Joseph Tucek, Feng Qin, and Mark Lillibridge: 'Understanding the Robustness of SSDs Under Power Fault,' at 11th USENIX Conference on File and Storage Technologies (FAST), February 2013. [13] Laurie Denness: 'SSDs: A Gift and a Curse,' laur.ie , June 2, 2015. [14] Adam Surak: 'When Solid State Drives Are Not That Solid,' blog.algolia.com , June 15, 2015. [15] Thanumalayan Sankaranarayana Pillai, Vijay Chidambaram, Ramnatthan Alagappan, et al.: 'All File Systems Are Not Created Equal:

<!-- PDF_PAGE: 357 -->

# PDF p. 357

On the Complexity of Crafting Crash-Consistent Applications,' at 11th USENIX Symposium on Operating Systems Design and Implementation (OSDI), October 2014. [16] Chris Siebenmann: 'Unix's File Durability Problem,' utcc.utoronto.ca , April 14, 2016. [17] Lakshmi N. Bairavasundaram, Garth R. Goodson, Bianca Schroeder, et al.: 'An Analysis of Data Corruption in the Storage Stack,' at 6th USENIX Conference on File and Storage Technologies (FAST), February 2008. [18] Bianca Schroeder, Raghav Lagisetty, and Arif Merchant: 'Flash Reliability in Production: The Expected and the Unexpected,' at 14th USENIX Conference on File and Storage Technologies (FAST), February 2016. [19] Don Allison: 'SSD Storage - Ignorance of Technology Is No Excuse,' blog.korelogic.com , March 24, 2015. [20] Dave Scherer: 'Those Are Not Transactions (Cassandra 2.0),' blog.foundationdb.com , September 6, 2013. [21] Kyle Kingsbury: 'Call Me Maybe: Cassandra,' aphyr.com , September 24, 2013. [22] 'ACID Support in Aerospike,' Aerospike, Inc., June 2014. [23] Martin Kleppmann: 'Hermitage: Testing the 'I' in ACID,' martin.kleppmann.com , November 25, 2014. [24] Tristan D'Agosta: 'BTC Stolen from Poloniex,' bitcointalk.org , March 4, 2014. [25] bitcointhief2: 'How I Stole Roughly 100 BTC from an Exchange and How I Could Have Stolen More!,' reddit.com , February 2, 2014. [26] Sudhir Jorwekar, Alan Fekete, Krithi Ramamritham, and S. Sudarshan: 'Automating the Detection of Snapshot Isolation Anomalies,' at 33rd International Conference on Very Large Data Bases (VLDB), September 2007.

<!-- PDF_PAGE: 358 -->

# PDF p. 358

[27] Michael Melanson: 'Transactions: The Limits of Isolation,' michaelmelanson.net , March 20, 2014. [28] Hal Berenson, Philip A. Bernstein, Jim N. Gray, et al.: 'A Critique of ANSI SQL Isolation Levels,' at ACM International Conference on Management of Data (SIGMOD), May 1995. [29] Atul Adya: 'Weak Consistency: A Generalized Theory and Optimistic Implementations for Distributed Transactions,' PhD Thesis, Massachusetts Institute of Technology, March 1999. [30] Peter Bailis, Aaron Davidson, Alan Fekete, et al.: 'Highly Available Transactions: Virtues and Limitations (Extended Version),' at 40th International Conference on Very Large Data Bases (VLDB), September 2014. [31] Bruce Momjian: 'MVCC Unmasked,' momjian.us , July 2014. [32] Annamalai Gurusami: 'Repeatable Read Isolation Level in InnoDB How Consistent Read View Works,' blogs.oracle.com , January 15, 2013. [33] Nikita Prokopov: 'Unofficial Guide to Datomic Internals,' tonsky.me , May 6, 2014. [34] Baron Schwartz: 'Immutability, MVCC, and Garbage Collection,' xaprb.com , December 28, 2013. [35] J. Chris Anderson, Jan Lehnardt, and Noah Slater: CouchDB: The Definitive Guide . O'Reilly Media, 2010. ISBN: 978-0-596-15589-6 [36] Rikdeb Mukherjee: 'Isolation in DB2 (Repeatable Read, Read Stability, Cursor Stability, Uncommitted Read) with Examples,' mframes.blogspot.co.uk , July 4, 2013. [37] Steve Hilker: 'Cursor Stability (CS) - IBM DB2 Community,' toadworld.com , March 14, 2013. [38] Nate Wiger: 'An Atomic Rant,' nateware.com , February 18, 2010. [39] Joel Jacobson: 'Riak 2.0: Data Types,' blog.joeljacobson.com , March 23, 2014.

<!-- PDF_PAGE: 359 -->

# PDF p. 359

[40] Michael J. Cahill, Uwe Röhm, and Alan Fekete: “Serializable Isolation
for Snapshot Databases,” at ACM International Conference on Management
of Data (SIGMOD), June 2008. doi:10.1145/1376616.1376690
[41] Dan R. K. Ports and Kevin Grittner: “Serializable Snapshot Isolation in
PostgreSQL,” at 38th International Conference on Very Large Databases
(VLDB), August 2012.
[42] Tony Andrews: “Enforcing Complex Constraints in Oracle,”
tonyandrews.blogspot.co.uk, October 15, 2004.
[43] Douglas B. Terry, Marvin M. Theimer, Karin Petersen, et al.:
“Managing Update Conflicts in Bayou, a Weakly Connected Replicated
Storage System,” at 15th ACM Symposium on Operating Systems Principles
(SOSP), December 1995. doi:10.1145/224056.224070
[44] Gary Fredericks: “Postgres Serializability Bug,” github.com,
September 2015.
[45] Michael Stonebraker, Samuel Madden, Daniel J. Abadi, et al.: “The
End of an Architectural Era (It’s Time for a Complete Rewrite),” at 33rd
International Conference on Very Large Data Bases (VLDB), September
2007.
[46] John Hugg: “H-Store/VoltDB Architecture vs. CEP Systems and
Newer Streaming Architectures,” at Data @Scale Boston, November 2014.
[47] Robert Kallman, Hideaki Kimura, Jonathan Natkins, et al.: “H-Store:
A High-Performance, Distributed Main Memory Transaction Processing
System,” Proceedings of the VLDB Endowment, volume 1, number 2, pages
1496–1499, August 2008.
[48] Rich Hickey: “The Architecture of Datomic,” infoq.com, November 2,
2012.
[49] John Hugg: “Debunking Myths About the VoltDB In-Memory
Database,” voltdb.com, May 12, 2014.
[50] Joseph M. Hellerstein, Michael Stonebraker, and James Hamilton:
“Architecture of a Database System,” Foundations and Trends in

<!-- PDF_PAGE: 360 -->

# PDF p. 360

Databases, volume 1, number 2, pages 141–259, November 2007.
doi:10.1561/1900000002
[51] Michael J. Cahill: “Serializable Isolation for Snapshot Databases,”
PhD Thesis, University of Sydney, July 2009.
[52] D. Z. Badal: “Correctness of Concurrency Control and Implications in
Distributed Databases,” at 3rd International IEEE Computer Software and
Applications Conference (COMPSAC), November 1979.
[53] Rakesh Agrawal, Michael J. Carey, and Miron Livny: “Concurrency
Control Performance Modeling: Alternatives and Implications,” ACM
Transactions on Database Systems (TODS), volume 12, number 4, pages
609–654, December 1987. doi:10.1145/32204.32220
[54] Dave Rosenthal: “Databases at 14.4MHz,” blog.foundationdb.com,
December 10, 2014.
