# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 12 files · ~212,765 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 911 nodes · 1453 edges · 70 communities (22 shown, 48 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 15 edges (avg confidence: 0.81)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Transactions
- Data Models and Query Languages
- Reliable, Scalable, and Maintainable Applications
- Storage and Retrieval
- Replication
- Partitioning
- The Trouble with Distributed Systems
- Batch Processing
- Stream Processing
- Replication 2
- Replication 3
- The Trouble with Distributed Systems 2
- Batch Processing 2
- Encoding and Evolution
- Consistency and Consensus
- Stream Processing 2
- Stream Processing 3
- The Future of Data Systems
- The Trouble with Distributed Systems 3
- The Trouble with Distributed Systems 4
- Storage and Retrieval 2
- Encoding and Evolution 2
- Encoding and Evolution 3
- Encoding and Evolution 4
- Consistency and Consensus 4
- Stream Processing 4
- The Future of Data Systems 2
- The Trouble with Distributed Systems 5
- The Trouble with Distributed Systems 6
- Stream Processing 5
- Stream Processing 6
- Storage and Retrieval 3
- The Trouble with Distributed Systems 7
- Batch Processing 5
- Batch Processing 6
- Storage and Retrieval 4
- Storage and Retrieval 5
- Batch Processing 7
- The Future of Data Systems 4
- Encoding and Evolution 7
- Partitioning 3
- Stream Processing 7
- Encoding and Evolution 8
- Stream Processing 8
- Stream Processing 9
- Storage and Retrieval 6
- Storage and Retrieval 7
- Replication 5
- The Trouble with Distributed Systems 8
- Storage and Retrieval 8
- The Trouble with Distributed Systems 9

## God Nodes (most connected - your core abstractions)
1. `Linearizability` - 24 edges
2. `Fault-Tolerant Consensus` - 17 edges
3. `MapReduce` - 17 edges
4. `Total Order Broadcast` - 16 edges
5. `Change Data Capture` - 16 edges
6. `Snapshot Isolation` - 15 edges
7. `Remote procedure call` - 14 edges
8. `HDFS` - 14 edges
9. `Backward compatibility` - 13 edges
10. `LSM-Trees` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Automatic or manual rebalancing` --conceptually_related_to--> `Failover`  [INFERRED]
  ch06-source.md → ch05-source.md
- `Scatter/gather` --conceptually_related_to--> `Tail latency amplification`  [INFERRED]
  ch06-source.md → ch01-source.md
- `Logical replication log` --conceptually_related_to--> `Change Data Capture`  [INFERRED]
  ch05-source.md → ch11-source.md
- `Replication lag` --conceptually_related_to--> `Linearizability`  [INFERRED]
  ch05-source.md → ch09-source.md
- `Asynchronous global index updates` --conceptually_related_to--> `Read-after-write consistency`  [INFERRED]
  ch06-source.md → ch05-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Avro reader and writer schema resolution** — references_chapters_ch04_source_avro, references_chapters_ch04_source_writer_s_schema, references_chapters_ch04_source_reader_s_schema, references_chapters_ch04_source_avro_schema_resolution, references_chapters_ch04_source_avro_default_values [EXTRACTED 1.00]
- **Compatibility across modes of dataflow** — references_chapters_ch04_source_modes_of_dataflow, references_chapters_ch04_source_dataflow_through_databases, references_chapters_ch04_source_dataflow_through_services_rest_and_rpc, references_chapters_ch04_source_asynchronous_message_passing, references_chapters_ch04_source_backward_compatibility, references_chapters_ch04_source_forward_compatibility [EXTRACTED 1.00]
- **Safety and liveness properties of consensus** — references_chapters_ch09_source_uniform_agreement, references_chapters_ch09_source_integrity, references_chapters_ch09_source_validity, references_chapters_ch09_source_termination, references_chapters_ch09_source_fault_tolerant_consensus [EXTRACTED 1.00]
- **Design concerns for data-intensive applications** — references_chapters_ch01_source_reliability, references_chapters_ch01_source_scalability, references_chapters_ch01_source_maintainability [EXTRACTED 1.00]
- **Mechanisms supporting integrity in asynchronous dataflow** — references_chapters_ch12_source_correctness_of_dataflow_systems, references_chapters_ch12_source_operation_identifiers, references_chapters_ch12_source_deterministic_derivation, references_chapters_ch12_source_immutable_events, references_chapters_ch12_source_exactly_once_semantics [EXTRACTED 1.00]
- **Participant and coordinator promises in two-phase commit** — references_chapters_ch09_source_transaction_coordinator, references_chapters_ch09_source_2pc_participants, references_chapters_ch09_source_prepare_phase, references_chapters_ch09_source_commit_point, references_chapters_ch09_source_two_phase_commit_2pc [EXTRACTED 1.00]
- **Distributed MapReduce execution** — references_chapters_ch10_source_mapreduce, references_chapters_ch10_source_hdfs, references_chapters_ch10_source_mapper, references_chapters_ch10_source_reducer_partitioning, references_chapters_ch10_source_shuffle, references_chapters_ch10_source_reducer [EXTRACTED 1.00]
- **Encoding size comparison for the Person record** — references_chapters_ch04_source_example_4_1_person_record, references_chapters_ch04_source_json, references_chapters_ch04_source_messagepack, references_chapters_ch04_source_thrift_binaryprotocol, references_chapters_ch04_source_thrift_compactprotocol, references_chapters_ch04_source_protocol_buffers, references_chapters_ch04_source_avro [EXTRACTED 1.00]
- **Inputs, derivation and outputs in end-to-end auditability** — references_chapters_ch12_source_auditing, references_chapters_ch12_source_data_provenance, references_chapters_ch12_source_immutable_events, references_chapters_ch12_source_reprocessing_data_for_application_evolution, references_chapters_ch12_source_the_end_to_end_argument_for_databases [EXTRACTED 1.00]
- **Leaderless quorum and repair** — references_chapters_ch05_source_leaderless_replication, references_chapters_ch05_source_quorum_reads_and_writes, references_chapters_ch05_source_quorum_overlap, references_chapters_ch05_source_read_repair, references_chapters_ch05_source_sloppy_quorum, references_chapters_ch05_source_hinted_handoff [EXTRACTED 1.00]
- **Design principles for ongoing maintenance** — references_chapters_ch01_source_operability, references_chapters_ch01_source_simplicity, references_chapters_ch01_source_evolvability [EXTRACTED 1.00]
- **Equivalent problems through broadcast and atomic register operations** — references_chapters_ch09_source_compare_and_set, references_chapters_ch09_source_linearizable_increment_and_get, references_chapters_ch09_source_total_order_broadcast, references_chapters_ch09_source_fault_tolerant_consensus [EXTRACTED 1.00]
- **A derived dataset joins eager and on-demand processing** — references_chapters_ch12_source_observing_derived_state, references_chapters_ch12_source_derived_data, references_chapters_ch12_source_write_path, references_chapters_ch12_source_read_path [EXTRACTED 1.00]
- **Read consistency under replication lag** — references_chapters_ch05_source_replication_lag, references_chapters_ch05_source_read_after_write_consistency, references_chapters_ch05_source_monotonic_reads, references_chapters_ch05_source_consistent_prefix_reads [EXTRACTED 1.00]
- **Snapshot read, separate writes and violated invariant in the on-call schedule** — references_chapters_ch07_source_snapshot_isolation, references_chapters_ch07_source_write_skew, references_chapters_ch07_source_application_invariants, references_chapters_ch07_source_doctors_on_call [EXTRACTED 1.00]
- **Bitmap filtering across aligned column positions** — references_chapters_ch03_source_column_oriented_storage, references_chapters_ch03_source_bitmap_index, references_chapters_ch03_source_run_length_encoding, references_chapters_ch03_source_figure_3_11_compressed_bitmap_indexed_storage_of_a_single_column [EXTRACTED 1.00]
- **Figure 3-9 sales star schema** — references_chapters_ch03_source_fact_sales, references_chapters_ch03_source_dim_product, references_chapters_ch03_source_dim_store, references_chapters_ch03_source_dim_date, references_chapters_ch03_source_dim_promotion, references_chapters_ch03_source_dim_customer [EXTRACTED 1.00]
- **Memtable flush, compaction, and crash recovery** — references_chapters_ch03_source_memtable, references_chapters_ch03_source_memtable_recovery_log, references_chapters_ch03_source_sstables, references_chapters_ch03_source_compaction, references_chapters_ch03_source_lsm_trees [EXTRACTED 1.00]
- **Failure suspicion under ambiguous request outcomes** — references_chapters_ch08_source_unreliable_networks, references_chapters_ch08_source_timeout, references_chapters_ch08_source_unbounded_delays, references_chapters_ch08_source_failure_detection, references_chapters_ch08_source_false_failure_suspicion, references_chapters_ch08_source_figure_8_1_three_explanations_for_no_response [EXTRACTED 1.00]
- **Fencing token correctness under partial synchrony** — references_chapters_ch08_source_fencing_tokens, references_chapters_ch08_source_correctness_of_an_algorithm, references_chapters_ch08_source_safety, references_chapters_ch08_source_liveness, references_chapters_ch08_source_partially_synchronous_model [EXTRACTED 1.00]
- **Storage fencing across a lease handover** — references_chapters_ch08_source_lock_service, references_chapters_ch08_source_lease, references_chapters_ch08_source_process_pauses, references_chapters_ch08_source_fencing_tokens, references_chapters_ch08_source_storage_service, references_chapters_ch08_source_figure_8_5_ordering_writes_with_fencing_tokens [EXTRACTED 1.00]
- **Exactly-once effects during stream recovery** — references_chapters_ch11_source_exactly_once_semantics, references_chapters_ch11_source_checkpointing, references_chapters_ch11_source_atomic_commit_revisited, references_chapters_ch11_source_idempotence, references_chapters_ch11_source_consumer_offsets, references_chapters_ch11_source_external_side_effects, references_chapters_ch11_source_rebuilding_state_after_a_failure [EXTRACTED 1.00]
- **Ordered change data capture and downstream rebuild** — references_chapters_ch11_source_system_of_record, references_chapters_ch11_source_change_data_capture, references_chapters_ch11_source_log_based_message_broker, references_chapters_ch11_source_consumer_offsets, references_chapters_ch11_source_initial_snapshot, references_chapters_ch11_source_log_compaction, references_chapters_ch11_source_derived_data_systems, references_chapters_ch11_source_figure_11_5_applying_changes_in_the_original_write_order, references_chapters_ch11_source_rebuilding_state_after_a_failure [EXTRACTED 1.00]
- **Stateful stream joins and temporal semantics** — references_chapters_ch11_source_stream_stream_join_window_join, references_chapters_ch11_source_stream_table_join_stream_enrichment, references_chapters_ch11_source_table_table_join_materialized_view_maintenance, references_chapters_ch11_source_time_dependence_of_joins, references_chapters_ch11_source_slowly_changing_dimension_scd [EXTRACTED 1.00]
- **Secondary index partitioning trade-offs** — references_chapters_ch06_source_secondary_index, references_chapters_ch06_source_local_index, references_chapters_ch06_source_global_index, references_chapters_ch06_source_scatter_gather, references_chapters_ch06_source_asynchronous_global_index_updates [EXTRACTED 1.00]
- **Detecting invalidated premises under serializable snapshot isolation** — references_chapters_ch07_source_decisions_based_on_an_outdated_premise, references_chapters_ch07_source_detecting_stale_mvcc_reads, references_chapters_ch07_source_detecting_writes_that_affect_prior_reads, references_chapters_ch07_source_serializable_snapshot_isolation_ssi [EXTRACTED 1.00]
- **Implementations of serializable isolation** — references_chapters_ch07_source_serializability, references_chapters_ch07_source_actual_serial_execution, references_chapters_ch07_source_two_phase_locking_2pl, references_chapters_ch07_source_serializable_snapshot_isolation_ssi [EXTRACTED 1.00]
- **Unix top five access log pipeline** — references_chapters_ch10_source_simple_log_analysis, references_chapters_ch10_source_awk, references_chapters_ch10_source_sort, references_chapters_ch10_source_uniq_c, references_chapters_ch10_source_head_n_5 [EXTRACTED 1.00]
- **User activity sort-merge join** — references_chapters_ch10_source_user_activity_events, references_chapters_ch10_source_user_profile_snapshot, references_chapters_ch10_source_sort_merge_joins, references_chapters_ch10_source_secondary_sort, references_chapters_ch10_source_reducer [EXTRACTED 1.00]
- **Equivalent implementations of a variable-depth graph query** — references_chapters_ch02_source_cypher, references_chapters_ch02_source_recursive_common_table_expressions, references_chapters_ch02_source_sparql, references_chapters_ch02_source_datalog, references_chapters_ch02_source_us_to_europe_migration_query [EXTRACTED 1.00]

## Communities (70 total, 48 thin omitted)

### Community 0 - "Transactions"
Cohesion: 0.05
Nodes (4): A Critique of ANSI SQL Isolation Levels, Serializable Isolation for Snapshot Databases, Serializable Snapshot Isolation in PostgreSQL, Transactions

### Community 1 - "Data Models and Query Languages"
Cohesion: 0.06
Nodes (3): A Relational Model of Data for Large Shared Data Banks, Data Models and Query Languages, MapReduce: Simplified Data Processing on Large Clusters

### Community 2 - "Reliable, Scalable, and Maintainable Applications"
Cohesion: 0.06
Nodes (3): Reliable, Scalable, and Maintainable Applications, The Tail at Scale, Timelines at Scale

### Community 3 - "Storage and Retrieval"
Cohesion: 0.09
Nodes (19): Aggregation: Data Cubes and Materialized Views, dim_customer, dim_date, dim_product, dim_promotion, dim_store, Dremel: Interactive Analysis of Web-Scale Datasets, Example 3-1: Fresh fruit or candy by day of the week (+11 more)

### Community 6 - "The Trouble with Distributed Systems"
Cohesion: 0.12
Nodes (8): CLOCK_MONOTONIC, CLOCK_REALTIME, Figure 8-3: Clock skew reverses causally ordered writes, Monotonic Versus Time-of-Day Clocks, Network Time Protocol (NTP), System.currentTimeMillis(), Time, Clocks, and the Ordering of Events in a Distributed System, Weak forms of lying

### Community 8 - "Stream Processing"
Cohesion: 0.13
Nodes (3): Event Store, Figure 11-6: The relationship between the current application state and an event stream, Immutability Changes Everything

### Community 9 - "Replication 2"
Cohesion: 0.18
Nodes (4): Dynamo, Dynamo: Amazon's Highly Available Key-Value Store, Quantifying Eventual Consistency with PBS, Weighted Voting for Replicated Data

### Community 11 - "The Trouble with Distributed Systems 2"
Cohesion: 0.15
Nodes (4): Mapping system models to the real world, System Model and Reality, The Byzantine Generals Problem, The leader and the lock

### Community 13 - "Encoding and Evolution"
Cohesion: 0.21
Nodes (3): Example 4-1: Person record, Protocol Buffers Developer Guide, Thrift: Scalable Cross-Language Services Implementation

### Community 18 - "Stream Processing 2"
Cohesion: 0.19
Nodes (6): Amazon Kinesis Streams, Apache Kafka, DistributedLog, Figure 11-1: Load balancing and fan-out, Figure 11-2: Redelivery after a consumer crash, Kafka Connect

### Community 19 - "Stream Processing 3"
Cohesion: 0.22
Nodes (4): Apache Flink, Apache Samza, Idempotence Is Not a Medical Condition, Kafka Streams

### Community 21 - "The Trouble with Distributed Systems 3"
Cohesion: 0.18
Nodes (7): Akka, Cassandra, Figure 8-2: Network switch queue, Internet Protocol (IP), TCP, The ϕ Accrual Failure Detector, UDP

### Community 24 - "Storage and Retrieval 2"
Cohesion: 0.21
Nodes (5): Figure 3-4: Merging SSTable segments, Figure 3-5: SSTable with an in-memory index, LevelDB, RocksDB, The Log-Structured Merge-Tree (LSM-Tree)

### Community 29 - "Stream Processing 4"
Cohesion: 0.20
Nodes (4): Consumer, Figure 11-3: Append-only topic partitions, Producer, Topic

### Community 34 - "The Trouble with Distributed Systems 6"
Cohesion: 0.31
Nodes (8): cversion, Figure 8-4: Incorrect implementation of a distributed lock, Figure 8-5: Ordering writes with fencing tokens, Leases: An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency, Lock service, Storage service, ZooKeeper, zxid

### Community 36 - "Stream Processing 5"
Cohesion: 0.24
Nodes (5): Debezium, Figure 11-4: Dual writes in different orders, Figure 11-5: Applying changes in the original write order, Keeping Systems in Sync, System of record

### Community 39 - "Storage and Retrieval 3"
Cohesion: 0.20
Nodes (4): Bitcask, db_get, db_set, Figure 3-1: In-memory hash index

### Community 40 - "The Trouble with Distributed Systems 7"
Cohesion: 0.24
Nodes (3): Figure 8-1: Three explanations for no response, Synchronous Versus Asynchronous Networks, Timeouts and Unbounded Delays

### Community 43 - "Storage and Retrieval 4"
Cohesion: 0.25
Nodes (3): Comparing B-Trees and LSM-Trees, Figure 3-6: Looking up a key using a B-tree index, Figure 3-7: Growing a B-tree by splitting a page

### Community 53 - "Stream Processing 7"
Cohesion: 0.32
Nodes (3): Figure 11-7: Windowing by processing time, Reasoning About Time, The Dataflow Model

### Community 57 - "Stream Processing 8"
Cohesion: 0.38
Nodes (3): Databases and Streams, Fault Tolerance, Stream Processing

### Community 65 - "Storage and Retrieval 8"
Cohesion: 0.60
Nodes (3): Bigtable: A Distributed Storage System for Structured Data, Cassandra, HBase

## Knowledge Gaps
- **69 isolated node(s):** `Timelines at Scale`, `The Tail at Scale`, `A Relational Model of Data for Large Shared Data Banks`, `MapReduce: Simplified Data Processing on Large Clusters`, `db_get` (+64 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 233 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **48 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Linearizability` connect `Consistency and Consensus` to `Transactions`, `Consistency and Consensus 7`, `Consistency and Consensus 8`, `Consistency and Consensus 6`, `Consistency and Consensus 3`, `Consistency and Consensus 4`, `Replication 5`?**
  _High betweenness centrality (0.122) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Linearizability` (e.g. with `Replication lag` and `Snapshot Isolation`) actually correct?**
  _`Linearizability` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Timelines at Scale`, `The Tail at Scale`, `A Relational Model of Data for Large Shared Data Banks` to the rest of the system?**
  _69 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Transactions` be split into smaller, more focused modules?**
  _Cohesion score 0.05096153846153846 - nodes in this community are weakly interconnected._
- **Why does `Replication lag` connect `Replication 5` to `Replication 3`, `Replication`, `Consistency and Consensus`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **Should `Data Models and Query Languages` be split into smaller, more focused modules?**
  _Cohesion score 0.055152394775036286 - nodes in this community are weakly interconnected._
- **Why does `Replication log` connect `Replication 4` to `Replication 2`, `Replication`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 880 of 880 lines reviewed.
- ch02-source.md: 1581 of 1581 lines reviewed.
- ch03-source.md: 1519 of 1519 lines reviewed.
- ch04-source.md: 1213 of 1213 lines reviewed.
- ch05-source.md: 1487 of 1487 lines reviewed.
- ch06-source.md: 756 of 756 lines reviewed.
- ch07-source.md: 1995 of 1995 lines reviewed.
- ch08-source.md: 1723 of 1723 lines reviewed.
- ch09-source.md: 2268 of 2268 lines reviewed.
- ch10-source.md: 1816 of 1816 lines reviewed.
- ch11-source.md: 1655 of 1655 lines reviewed.
- ch12-source.md: 2076 of 2076 lines reviewed.
