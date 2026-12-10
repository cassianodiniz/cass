# Designing Data-Intensive Applications — Original chapter and section index

- [Original English PDF no Drive](https://drive.google.com/file/d/1ugghp1-21-92qzRv4mE-N1ewn9kgHMc2/view?usp=drivesdk)
- [Full source by page](source/full-text.md)


## Front Matter

- [Complete original source](chapters/front-matter-source.md) · [PDF p. 1](pages/page-0001.md)–6

## Preface

- [Complete original source](chapters/preface-source.md) · [PDF p. 7](pages/page-0007.md)–15

## I. Foundations of Data Systems

- [Complete original source](chapters/i-foundations-of-data-systems-source.md) · [PDF p. 16](pages/page-0016.md)–16

## Reliable, Scalable, and Maintainable Applications

- [Complete original source](chapters/ch01-source.md) · [PDF p. 17](pages/page-0017.md)–48
- [Chapter study guide](../chapters/ch01.md)
- Thinking About Data Systems · [PDF p. 20](pages/page-0020.md)
- Reliability · [PDF p. 23](pages/page-0023.md)
- Hardware Faults · [PDF p. 24](pages/page-0024.md)
- Software Errors · [PDF p. 25](pages/page-0025.md)
- Human Errors · [PDF p. 26](pages/page-0026.md)
- How Important Is Reliability? · [PDF p. 28](pages/page-0028.md)
- Scalability · [PDF p. 28](pages/page-0028.md)
- Describing Load · [PDF p. 29](pages/page-0029.md)
- Describing Performance · [PDF p. 31](pages/page-0031.md)
- Approaches for Coping with Load · [PDF p. 37](pages/page-0037.md)
- Maintainability · [PDF p. 39](pages/page-0039.md)
- Operability: Making Life Easy for Operations · [PDF p. 40](pages/page-0040.md)
- Simplicity: Managing Complexity · [PDF p. 41](pages/page-0041.md)
- Evolvability: Making Change Easy · [PDF p. 43](pages/page-0043.md)
- Summary · [PDF p. 44](pages/page-0044.md)

## Data Models and Query Languages

- [Complete original source](chapters/ch02-source.md) · [PDF p. 49](pages/page-0049.md)–101
- [Chapter study guide](../chapters/ch02.md)
- Relational Model Versus Document Model · [PDF p. 51](pages/page-0051.md)
- The Birth of NoSQL · [PDF p. 52](pages/page-0052.md)
- The Object-Relational Mismatch · [PDF p. 53](pages/page-0053.md)
- Many-to-One and Many-to-Many Relationships · [PDF p. 57](pages/page-0057.md)
- Are Document Databases Repeating History? · [PDF p. 60](pages/page-0060.md)
- Relational Versus Document Databases Today · [PDF p. 63](pages/page-0063.md)
- Query Languages for Data · [PDF p. 68](pages/page-0068.md)
- Declarative Queries on the Web · [PDF p. 70](pages/page-0070.md)
- MapReduce Querying · [PDF p. 73](pages/page-0073.md)
- Graph-Like Data Models · [PDF p. 77](pages/page-0077.md)
- Property Graphs · [PDF p. 78](pages/page-0078.md)
- The Cypher Query Language · [PDF p. 81](pages/page-0081.md)
- Graph Queries in SQL · [PDF p. 83](pages/page-0083.md)
- Triple-Stores and SPARQL · [PDF p. 85](pages/page-0085.md)
- The Foundation: Datalog · [PDF p. 92](pages/page-0092.md)
- Summary · [PDF p. 94](pages/page-0094.md)

## Storage and Retrieval

- [Complete original source](chapters/ch03-source.md) · [PDF p. 102](pages/page-0102.md)–154
- [Chapter study guide](../chapters/ch03.md)
- Data Structures That Power Your Database · [PDF p. 103](pages/page-0103.md)
- Hash Indexes · [PDF p. 106](pages/page-0106.md)
- SSTables and LSM-Trees · [PDF p. 111](pages/page-0111.md)
- B-Trees · [PDF p. 116](pages/page-0116.md)
- Comparing B-Trees and LSM-Trees · [PDF p. 120](pages/page-0120.md)
- Other Indexing Structures · [PDF p. 123](pages/page-0123.md)
- Transaction Processing or Analytics? · [PDF p. 129](pages/page-0129.md)
- Data Warehousing · [PDF p. 131](pages/page-0131.md)
- Stars and Snowflakes: Schemas for Analytics · [PDF p. 134](pages/page-0134.md)
- Column-Oriented Storage · [PDF p. 136](pages/page-0136.md)
- Column Compression · [PDF p. 139](pages/page-0139.md)
- Sort Order in Column Storage · [PDF p. 141](pages/page-0141.md)
- Writing to Column-Oriented Storage · [PDF p. 143](pages/page-0143.md)
- Aggregation: Data Cubes and Materialized Views · [PDF p. 144](pages/page-0144.md)
- Summary · [PDF p. 146](pages/page-0146.md)

## Encoding and Evolution

- [Complete original source](chapters/ch04-source.md) · [PDF p. 155](pages/page-0155.md)–197
- [Chapter study guide](../chapters/ch04.md)
- Formats for Encoding Data · [PDF p. 157](pages/page-0157.md)
- Language-Specific Formats · [PDF p. 158](pages/page-0158.md)
- JSON, XML, and Binary Variants · [PDF p. 159](pages/page-0159.md)
- Thrift and Protocol Buffers · [PDF p. 163](pages/page-0163.md)
- Avro · [PDF p. 168](pages/page-0168.md)
- The Merits of Schemas · [PDF p. 175](pages/page-0175.md)
- Modes of Dataflow · [PDF p. 177](pages/page-0177.md)
- Dataflow Through Databases · [PDF p. 177](pages/page-0177.md)
- Dataflow Through Services: REST and RPC · [PDF p. 180](pages/page-0180.md)
- Message-Passing Dataflow · [PDF p. 187](pages/page-0187.md)
- Summary · [PDF p. 191](pages/page-0191.md)

## II. Distributed Data

- [Complete original source](chapters/ii-distributed-data-source.md) · [PDF p. 198](pages/page-0198.md)–202

## Replication

- [Complete original source](chapters/ch05-source.md) · [PDF p. 203](pages/page-0203.md)–264
- [Chapter study guide](../chapters/ch05.md)
- Leaders and Followers · [PDF p. 206](pages/page-0206.md)
- Synchronous Versus Asynchronous Replication · [PDF p. 207](pages/page-0207.md)
- Setting Up New Followers · [PDF p. 210](pages/page-0210.md)
- Handling Node Outages · [PDF p. 211](pages/page-0211.md)
- Implementation of Replication Logs · [PDF p. 213](pages/page-0213.md)
- Problems with Replication Lag · [PDF p. 217](pages/page-0217.md)
- Reading Your Own Writes · [PDF p. 218](pages/page-0218.md)
- Monotonic Reads · [PDF p. 221](pages/page-0221.md)
- Consistent Prefix Reads · [PDF p. 222](pages/page-0222.md)
- Solutions for Replication Lag · [PDF p. 224](pages/page-0224.md)
- Multi-Leader Replication · [PDF p. 225](pages/page-0225.md)
- Use Cases for Multi-Leader Replication · [PDF p. 225](pages/page-0225.md)
- Handling Write Conflicts · [PDF p. 229](pages/page-0229.md)
- Multi-Leader Replication Topologies · [PDF p. 234](pages/page-0234.md)
- Leaderless Replication · [PDF p. 237](pages/page-0237.md)
- Writing to the Database When a Node Is Down · [PDF p. 237](pages/page-0237.md)
- Limitations of Quorum Consistency · [PDF p. 241](pages/page-0241.md)
- Sloppy Quorums and Hinted Handoff · [PDF p. 244](pages/page-0244.md)
- Detecting Concurrent Writes · [PDF p. 246](pages/page-0246.md)
- Summary · [PDF p. 255](pages/page-0255.md)

## Partitioning

- [Complete original source](chapters/ch06-source.md) · [PDF p. 265](pages/page-0265.md)–292
- [Chapter study guide](../chapters/ch06.md)
- Partitioning and Replication · [PDF p. 267](pages/page-0267.md)
- Partitioning of Key-Value Data · [PDF p. 268](pages/page-0268.md)
- Partitioning by Key Range · [PDF p. 269](pages/page-0269.md)
- Partitioning by Hash of Key · [PDF p. 270](pages/page-0270.md)
- Skewed Workloads and Relieving Hot Spots · [PDF p. 273](pages/page-0273.md)
- Partitioning and Secondary Indexes · [PDF p. 274](pages/page-0274.md)
- Partitioning Secondary Indexes by Document · [PDF p. 274](pages/page-0274.md)
- Partitioning Secondary Indexes by Term · [PDF p. 276](pages/page-0276.md)
- Rebalancing Partitions · [PDF p. 278](pages/page-0278.md)
- Strategies for Rebalancing · [PDF p. 278](pages/page-0278.md)
- Operations: Automatic or Manual Rebalancing · [PDF p. 283](pages/page-0283.md)
- Request Routing · [PDF p. 284](pages/page-0284.md)
- Parallel Query Execution · [PDF p. 286](pages/page-0286.md)
- Summary · [PDF p. 287](pages/page-0287.md)

## Transactions

- [Complete original source](chapters/ch07-source.md) · [PDF p. 293](pages/page-0293.md)–360
- [Chapter study guide](../chapters/ch07.md)
- The Slippery Concept of a Transaction · [PDF p. 296](pages/page-0296.md)
- The Meaning of ACID · [PDF p. 297](pages/page-0297.md)
- Single-Object and Multi-Object Operations · [PDF p. 303](pages/page-0303.md)
- Weak Isolation Levels · [PDF p. 309](pages/page-0309.md)
- Read Committed · [PDF p. 310](pages/page-0310.md)
- Snapshot Isolation and Repeatable Read · [PDF p. 314](pages/page-0314.md)
- Preventing Lost Updates · [PDF p. 321](pages/page-0321.md)
- Write Skew and Phantoms · [PDF p. 326](pages/page-0326.md)
- Serializability · [PDF p. 333](pages/page-0333.md)
- Actual Serial Execution · [PDF p. 334](pages/page-0334.md)
- Two-Phase Locking (2PL) · [PDF p. 339](pages/page-0339.md)
- Serializable Snapshot Isolation (SSI) · [PDF p. 344](pages/page-0344.md)
- Summary · [PDF p. 351](pages/page-0351.md)

## The Trouble with Distributed Systems

- [Complete original source](chapters/ch08-source.md) · [PDF p. 361](pages/page-0361.md)–423
- [Chapter study guide](../chapters/ch08.md)
- Faults and Partial Failures · [PDF p. 362](pages/page-0362.md)
- Cloud Computing and Supercomputing · [PDF p. 364](pages/page-0364.md)
- Unreliable Networks · [PDF p. 368](pages/page-0368.md)
- Network Faults in Practice · [PDF p. 369](pages/page-0369.md)
- Detecting Faults · [PDF p. 371](pages/page-0371.md)
- Timeouts and Unbounded Delays · [PDF p. 372](pages/page-0372.md)
- Synchronous Versus Asynchronous Networks · [PDF p. 376](pages/page-0376.md)
- Unreliable Clocks · [PDF p. 380](pages/page-0380.md)
- Monotonic Versus Time-of-Day Clocks · [PDF p. 381](pages/page-0381.md)
- Clock Synchronization and Accuracy · [PDF p. 383](pages/page-0383.md)
- Relying on Synchronized Clocks · [PDF p. 385](pages/page-0385.md)
- Process Pauses · [PDF p. 391](pages/page-0391.md)
- Knowledge, Truth, and Lies · [PDF p. 397](pages/page-0397.md)
- The Truth Is Defined by the Majority · [PDF p. 398](pages/page-0398.md)
- Byzantine Faults · [PDF p. 402](pages/page-0402.md)
- System Model and Reality · [PDF p. 406](pages/page-0406.md)
- Summary · [PDF p. 411](pages/page-0411.md)

## Consistency and Consensus

- [Complete original source](chapters/ch09-source.md) · [PDF p. 424](pages/page-0424.md)–508
- [Chapter study guide](../chapters/ch09.md)
- Consistency Guarantees · [PDF p. 426](pages/page-0426.md)
- Linearizability · [PDF p. 428](pages/page-0428.md)
- What Makes a System Linearizable? · [PDF p. 430](pages/page-0430.md)
- Relying on Linearizability · [PDF p. 436](pages/page-0436.md)
- Implementing Linearizable Systems · [PDF p. 439](pages/page-0439.md)
- The Cost of Linearizability · [PDF p. 442](pages/page-0442.md)
- Ordering Guarantees · [PDF p. 447](pages/page-0447.md)
- Ordering and Causality · [PDF p. 448](pages/page-0448.md)
- Sequence Number Ordering · [PDF p. 453](pages/page-0453.md)
- Total Order Broadcast · [PDF p. 459](pages/page-0459.md)
- Distributed Transactions and Consensus · [PDF p. 464](pages/page-0464.md)
- Atomic Commit and Two-Phase Commit (2PC) · [PDF p. 466](pages/page-0466.md)
- Distributed Transactions in Practice · [PDF p. 474](pages/page-0474.md)
- Fault-Tolerant Consensus · [PDF p. 480](pages/page-0480.md)
- Membership and Coordination Services · [PDF p. 488](pages/page-0488.md)
- Summary · [PDF p. 492](pages/page-0492.md)

## III. Derived Data

- [Complete original source](chapters/iii-derived-data-source.md) · [PDF p. 509](pages/page-0509.md)–511

## Batch Processing

- [Complete original source](chapters/ch10-source.md) · [PDF p. 512](pages/page-0512.md)–577
- [Chapter study guide](../chapters/ch10.md)
- Batch Processing with Unix Tools · [PDF p. 516](pages/page-0516.md)
- Simple Log Analysis · [PDF p. 517](pages/page-0517.md)
- The Unix Philosophy · [PDF p. 520](pages/page-0520.md)
- MapReduce and Distributed Filesystems · [PDF p. 524](pages/page-0524.md)
- MapReduce Job Execution · [PDF p. 526](pages/page-0526.md)
- Reduce-Side Joins and Grouping · [PDF p. 531](pages/page-0531.md)
- Map-Side Joins · [PDF p. 538](pages/page-0538.md)
- The Output of Batch Workflows · [PDF p. 541](pages/page-0541.md)
- Comparing Hadoop to Distributed Databases · [PDF p. 546](pages/page-0546.md)
- Beyond MapReduce · [PDF p. 552](pages/page-0552.md)
- Materialization of Intermediate State · [PDF p. 553](pages/page-0553.md)
- Graphs and Iterative Processing · [PDF p. 559](pages/page-0559.md)
- High-Level APIs and Languages · [PDF p. 562](pages/page-0562.md)
- Summary · [PDF p. 566](pages/page-0566.md)

## Stream Processing

- [Complete original source](chapters/ch11-source.md) · [PDF p. 578](pages/page-0578.md)–642
- [Chapter study guide](../chapters/ch11.md)
- Transmitting Event Streams · [PDF p. 580](pages/page-0580.md)
- Messaging Systems · [PDF p. 581](pages/page-0581.md)
- Partitioned Logs · [PDF p. 588](pages/page-0588.md)
- Databases and Streams · [PDF p. 594](pages/page-0594.md)
- Keeping Systems in Sync · [PDF p. 595](pages/page-0595.md)
- Change Data Capture · [PDF p. 597](pages/page-0597.md)
- Event Sourcing · [PDF p. 601](pages/page-0601.md)
- State, Streams, and Immutability · [PDF p. 605](pages/page-0605.md)
- Processing Streams · [PDF p. 610](pages/page-0610.md)
- Uses of Stream Processing · [PDF p. 612](pages/page-0612.md)
- Reasoning About Time · [PDF p. 617](pages/page-0617.md)
- Stream Joins · [PDF p. 622](pages/page-0622.md)
- Fault Tolerance · [PDF p. 627](pages/page-0627.md)
- Summary · [PDF p. 631](pages/page-0631.md)

## The Future of Data Systems

- [Complete original source](chapters/ch12-source.md) · [PDF p. 643](pages/page-0643.md)–728
- [Chapter study guide](../chapters/ch12.md)
- Data Integration · [PDF p. 644](pages/page-0644.md)
- Combining Specialized Tools by Deriving Data · [PDF p. 645](pages/page-0645.md)
- Batch and Stream Processing · [PDF p. 651](pages/page-0651.md)
- Unbundling Databases · [PDF p. 656](pages/page-0656.md)
- Composing Data Storage Technologies · [PDF p. 657](pages/page-0657.md)
- Designing Applications Around Dataflow · [PDF p. 663](pages/page-0663.md)
- Observing Derived State · [PDF p. 670](pages/page-0670.md)
- Aiming for Correctness · [PDF p. 678](pages/page-0678.md)
- The End-to-End Argument for Databases · [PDF p. 679](pages/page-0679.md)
- Enforcing Constraints · [PDF p. 685](pages/page-0685.md)
- Timeliness and Integrity · [PDF p. 689](pages/page-0689.md)
- Trust, but Verify · [PDF p. 695](pages/page-0695.md)
- Doing the Right Thing · [PDF p. 701](pages/page-0701.md)
- Predictive Analytics · [PDF p. 702](pages/page-0702.md)
- Privacy and Tracking · [PDF p. 706](pages/page-0706.md)
- Summary · [PDF p. 716](pages/page-0716.md)

## Glossary

- [Complete original source](chapters/glossary-source.md) · [PDF p. 729](pages/page-0729.md)–739

## Index

- [Complete original source](chapters/index-source.md) · [PDF p. 740](pages/page-0740.md)–906
