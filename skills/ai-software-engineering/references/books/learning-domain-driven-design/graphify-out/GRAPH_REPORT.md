# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 16 files · ~74,312 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 360 nodes · 568 edges · 14 communities (8 shown, 6 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 11 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Evolving Design Decisions
- Tackling Complex Business Logic
- Analyzing Business Domains
- Architectural Patterns
- Data Mesh
- Event-Driven Architecture
- Design Heuristics
- Microservices
- Communication Patterns
- Modeling the Dimension of Time
- Communication Patterns 2

## God Nodes (most connected - your core abstractions)
1. `Domain Model` - 15 edges
2. `Event-Sourced Domain Model` - 15 edges
3. `Aggregate` - 14 edges
4. `Bounded Contexts` - 13 edges
5. `Ports & Adapters` - 13 edges
6. `CQRS` - 13 edges
7. `Core Subdomains` - 12 edges
8. `Value Objects` - 12 edges
9. `Generic Subdomains` - 11 edges
10. `EventStorming` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Bounded Contexts` --conceptually_related_to--> `Model of the Business Domain`  [EXTRACTED]
  ch03-source.md → ch02-source.md
- `Active Record` --conceptually_related_to--> `Testing Diamond`  [INFERRED]
  ch05-source.md → ch10-source.md
- `Communication Patterns` --references--> `Domain Events`  [EXTRACTED]
  ch09-source.md → ch06-source.md
- `Evolving the model` --references--> `CQRS`  [EXTRACTED]
  ch07-source.md → ch08-source.md
- `Method as a Service` --conceptually_related_to--> `Distributed Big Ball of Mud`  [INFERRED]
  ch14-source.md → ch15-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **CRM Event-Driven Integration Refactoring** — references_chapters_ch15_source_crm_bounded_context, references_chapters_ch15_source_marketing_bounded_context, references_chapters_ch15_source_adsoptimization_bounded_context, references_chapters_ch15_source_reporting_bounded_context, references_chapters_ch15_source_event_carried_state_transfer, references_chapters_ch15_source_event_notification, references_chapters_ch15_source_consumer_driven_contract [EXTRACTED 1.00]
- **Patterns for an asymmetric customer–supplier relationship** — references_chapters_ch04_source_customer_supplier, references_chapters_ch04_source_conformist, references_chapters_ch04_source_anticorruption_layer, references_chapters_ch04_source_open_host_service [EXTRACTED 1.00]
- **Data Mesh Core Principles** — references_chapters_ch16_source_decompose_data_around_domains, references_chapters_ch16_source_data_as_a_product, references_chapters_ch16_source_enable_autonomy, references_chapters_ch16_source_build_an_ecosystem [EXTRACTED 1.00]
- **EventStorming Order Decision Flow** — references_chapters_ch12_source_shopping_cart_read_model, references_chapters_ch12_source_submit_order, references_chapters_ch12_source_shipment_approved_policy, references_chapters_ch12_source_policies, references_chapters_ch12_source_commands [EXTRACTED 1.00]
- **LogVisit consistency failures across writes and acknowledgements** — references_chapters_ch05_source_logvisit, references_chapters_ch05_source_transactional_behavior, references_chapters_ch05_source_distributed_transactions, references_chapters_ch05_source_implicit_distributed_transactions [EXTRACTED 1.00]
- **Replaying and committing an event-sourced aggregate** — references_chapters_ch06_source_aggregate, references_chapters_ch07_source_event_sourced_domain_model, references_chapters_ch07_source_event_store, references_chapters_ch07_source_rehydration, references_chapters_ch07_source_snapshot, references_chapters_ch07_source_event_stream_version, references_chapters_ch06_source_optimistic_concurrency [EXTRACTED 1.00]
- **Atomic outbox commit and asynchronous delivery** — references_chapters_ch06_source_aggregate_transaction_boundary, references_chapters_ch06_source_domain_events, references_chapters_ch09_source_outbox, references_chapters_ch09_source_message_relay, references_chapters_ch09_source_at_least_once_delivery [EXTRACTED 1.00]
- **Selecting business logic, architecture, and testing together** — references_chapters_ch10_source_bounded_contexts, references_chapters_ch10_source_business_logic_implementation_patterns, references_chapters_ch10_source_architectural_pattern_heuristics, references_chapters_ch10_source_testing_strategy, references_chapters_ch10_source_tactical_design_decision_tree [EXTRACTED 1.00]
- **Subdomain types compared in Table 1-1** — references_chapters_ch01_source_core_subdomains, references_chapters_ch01_source_generic_subdomains, references_chapters_ch01_source_supporting_subdomains [EXTRACTED 1.00]

## Communities (14 total, 6 thin omitted)

### Community 0 - "Evolving Design Decisions"
Cohesion: 0.05
Nodes (5): Evolving Design Decisions, Table 11-1. A state-based representation of the aggregate’s data, Alberto Brandolini, EventStorming, Domain-Driven Design in the Real World

### Community 1 - "Tackling Complex Business Logic"
Cohesion: 0.06
Nodes (25): AcknowledgeMessage, Color, Domain-Driven Design: Tackling Complexity in the Heart of Software, EvaluateAutomaticActions, Figure 6-1: Redundant ColorId field, Figure 6-2: Explicit entity identification, Figure 6-3: Aggregate as a hierarchy of entities, Figure 6-4: Aggregate as consistency boundary (+17 more)

### Community 2 - "Analyzing Business Domains"
Cohesion: 0.07
Nodes (8): BusVNext, Gigmaster, Table 1-1. The differences between the three types of subdomains, Buying a Refrigerator, Lead, Context Mapper, Figure 4-8. Context map, Shared Authorization Model

### Community 3 - "Architectural Patterns"
Cohesion: 0.09
Nodes (10): AnalysisModelProjection, Lead 12: Casey Davis, LeadSearchModelProjection, Table 7-1: State-based model, Architectural Patterns, Figure 8-12: CQRS architecture, Figure 8-15: Auto-generated checkpoint column in a relational database, IMessaging (+2 more)

### Community 6 - "Design Heuristics"
Cohesion: 0.13
Nodes (8): UserController, UserService, Design Heuristics, Figure 10-3: Decision tree for business logic implementation pattern, Figure 10-4: Architectural pattern decision tree, Figure 10-5: Testing strategies, Figure 10-6: Testing strategy decision tree, Figure 10-7: Tactical design decision tree

### Community 7 - "Microservices"
Cohesion: 0.15
Nodes (3): Composite/Structured Design, Microservices, The Philosophy of Software Design

### Community 8 - "Communication Patterns"
Cohesion: 0.12
Nodes (11): BookingProcessManager, Campaign, CampaignActivated, CampaignPublishingSaga, CommandIssuedEvent, Figure 9-11: Outbox pattern, PublishingConfirmed, PublishingRejected (+3 more)

### Community 9 - "Modeling the Dimension of Time"
Cohesion: 0.15
Nodes (7): RequestEscalation, TicketEscalated, AppendEvent, Figure 7-1: Event-sourced aggregate, Figure 7-2: Snapshotting an aggregate's events, IEventStore, TicketState

## Knowledge Gaps
- **33 isolated node(s):** `Shared Authorization Model`, `Context Mapper`, `Tackling Complex Business Logic`, `Patterns of Enterprise Application Architecture`, `Domain-Driven Design: Tackling Complexity in the Heart of Software` (+28 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 97 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Testing Diamond` connect `Design Heuristics` to `Analyzing Business Domains`?**
  _High betweenness centrality (0.154) - this node is a cross-community bridge._
- **What connects `Shared Authorization Model`, `Context Mapper`, `Tackling Complex Business Logic` to the rest of the system?**
  _33 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Evolving Design Decisions` be split into smaller, more focused modules?**
  _Cohesion score 0.053109713487071976 - nodes in this community are weakly interconnected._
- **Why does `Active Record` connect `Analyzing Business Domains` to `Design Heuristics`?**
  _High betweenness centrality (0.154) - this node is a cross-community bridge._
- **Should `Tackling Complex Business Logic` be split into smaller, more focused modules?**
  _Cohesion score 0.05580693815987934 - nodes in this community are weakly interconnected._
- **Why does `Event-Sourced Domain Model` connect `Tackling Complex Business Logic` to `Modeling the Dimension of Time`, `Architectural Patterns`, `Design Heuristics`?**
  _High betweenness centrality (0.118) - this node is a cross-community bridge._
- **Should `Analyzing Business Domains` be split into smaller, more focused modules?**
  _Cohesion score 0.07346938775510205 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 602 of 602 lines reviewed.
- ch02-source.md: 353 of 353 lines reviewed.
- ch03-source.md: 447 of 447 lines reviewed.
- ch04-source.md: 436 of 436 lines reviewed.
- ch05-source.md: 552 of 552 lines reviewed.
- ch06-source.md: 1287 of 1287 lines reviewed.
- ch07-source.md: 850 of 850 lines reviewed.
- ch08-source.md: 824 of 824 lines reviewed.
- ch09-source.md: 837 of 837 lines reviewed.
- ch10-source.md: 261 of 261 lines reviewed.
- ch11-source.md: 617 of 617 lines reviewed.
- ch12-source.md: 448 of 448 lines reviewed.
- ch13-source.md: 510 of 510 lines reviewed.
- ch14-source.md: 500 of 500 lines reviewed.
- ch15-source.md: 502 of 502 lines reviewed.
- ch16-source.md: 485 of 485 lines reviewed.
