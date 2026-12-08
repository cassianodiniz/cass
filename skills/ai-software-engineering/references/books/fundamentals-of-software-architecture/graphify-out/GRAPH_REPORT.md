# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 27 files · ~147,988 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 807 nodes · 1144 edges · 52 communities (23 shown, 29 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 25 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Space-Based Architecture Style
- Microservices Architecture
- Choosing the Appropriate Architecture Style
- Architectural Patterns
- Component-Based Thinking
- Architectural Decisions
- Pipeline Architecture Style
- The Modular Monolith Architecture Style
- Service-Based Architecture Style
- Microkernel Architecture Style
- Making Teams Effective
- Modularity
- Orchestration-Driven Service-Oriented Architecture
- Analyzing Architecture Risk
- The Laws of Software Architecture,
- Diagramming Architecture
- Foundations
- Foundations 2
- The Scope of Architectural Characteristics
- Architectural Characteristics Defined
- Introduction
- Layered Architecture Style
- Event-Driven Architecture Style
- Identifying Architectural Characteristics
- Measuring and Governing Architecture Characteristics
- Measuring and Governing Architecture Characteristics 2
- Event-Driven Architecture Style 2
- Identifying Architectural Characteristics 2
- Event-Driven Architecture Style 5
- Event-Driven Architecture Style 6
- Architectural Thinking
- Architectural Intersections 2
- The Scope of Architectural Characteristics 2
- Layered Architecture Style 2
- Negotiation and Leadership Skills 2
- Measuring and Governing Architecture Characteristics 3
- Architectural Thinking 2
- Orchestration-Driven Service-Oriented Architecture 2
- Space-Based Architecture Style 2
- Microservices Architecture 2

## God Nodes (most connected - your core abstractions)
1. `The Modular Monolith Architecture Style` - 16 edges
2. `Architectural Decision Record (ADR)` - 16 edges
3. `Architectural Characteristics` - 15 edges
4. `Microkernel Architecture Style` - 15 edges
5. `Fitness Functions` - 14 edges
6. `Service-Based Architecture Style` - 14 edges
7. `Layered Architecture` - 13 edges
8. `Modularity` - 12 edges
9. `Event-Driven Architecture Style` - 12 edges
10. `Bounded Context` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Service-Based Architecture Governance` --semantically_similar_to--> `Modular Monolith Governance`  [INFERRED] [semantically similar]
  ch14-source.md → ch11-source.md
- `Providing Guidance` --semantically_similar_to--> `Business Justification`  [INFERRED] [semantically similar]
  ch24-source.md → ch21-source.md
- `Business Drivers` --conceptually_related_to--> `Business Domain`  [EXTRACTED]
  ch02-source.md → ch01-source.md
- `Proof of Concept` --references--> `Performance`  [EXTRACTED]
  ch02-source.md → ch04-source.md
- `Coupling` --conceptually_related_to--> `Architecture Quantum`  [INFERRED]
  ch03-source.md → ch07-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Four dimensions in the structural definition of architecture** — references_chapters_ch04_source_architectural_characteristics, references_chapters_ch01_source_logical_components, references_chapters_ch01_source_architecture_style, references_chapters_ch01_source_architecture_decisions [EXTRACTED 1.00]
- **Core metrics used together to evaluate Distance from the Main Sequence** — references_chapters_ch03_source_afferent_coupling, references_chapters_ch03_source_efferent_coupling, references_chapters_ch03_source_abstractness, references_chapters_ch03_source_instability, references_chapters_ch03_source_distance_from_the_main_sequence [EXTRACTED 1.00]
- **Capabilities required together for timely end-of-day fund pricing** — references_chapters_ch05_source_end_of_day_fund_pricing, references_chapters_ch04_source_performance, references_chapters_ch04_source_availability, references_chapters_ch04_source_scalability, references_chapters_ch04_source_reliability, references_chapters_ch04_source_recoverability, references_chapters_ch05_source_auditability [EXTRACTED 1.00]
- **Kafka Telemetry Classification and Calculation** — references_chapters_ch12_source_service_info_capture_filter, references_chapters_ch12_source_duration_filter, references_chapters_ch12_source_uptime_filter, references_chapters_ch12_source_duration_calculator_filter, references_chapters_ch12_source_uptime_calculator_filter, references_chapters_ch12_source_database_output_filter [EXTRACTED 1.00]
- **Going Green Assessment Plug-In Boundary** — references_chapters_ch13_source_core_system, references_chapters_ch13_source_plug_in_registry, references_chapters_ch13_source_assessmentplugin, references_chapters_ch13_source_assessmentoutput [EXTRACTED 1.00]
- **Going Green Two-Quantum Topology** — references_chapters_ch14_source_customer_facing_quantum, references_chapters_ch14_source_internal_operations_quantum, references_chapters_ch14_source_one_way_customer_data_access, references_chapters_ch14_source_domain_services [EXTRACTED 1.00]
- **Participants in the broker event flow** — references_chapters_ch15_source_initiating_event, references_chapters_ch15_source_event_broker, references_chapters_ch15_source_event_channel, references_chapters_ch15_source_event_processor, references_chapters_ch15_source_derived_events [EXTRACTED 1.00]
- **Data-loss controls across an event handoff** — references_chapters_ch15_source_persistent_message_queues, references_chapters_ch15_source_synchronous_send, references_chapters_ch15_source_client_acknowledge_mode, references_chapters_ch15_source_acid_database_commit, references_chapters_ch15_source_last_participant_support_lps [EXTRACTED 1.00]
- **Mediated order steps, acknowledgement barrier, and recovery** — references_chapters_ch15_source_event_mediator, references_chapters_ch15_source_retail_order_mediation, references_chapters_ch15_source_parallel_work_within_ordered_steps, references_chapters_ch15_source_recoverability [EXTRACTED 1.00]
- **Operational Reuse Across Domain Services** — references_chapters_ch20_source_separating_domain_and_operational_coupling, references_chapters_ch20_source_sidecar, references_chapters_ch20_source_service_mesh, references_chapters_ch20_source_orthogonal_reuse, references_chapters_ch20_source_orthogonal_coupling [EXTRACTED 1.00]
- **ADR 76 Bid Dissemination** — references_chapters_ch21_source_bid_capture_service, references_chapters_ch21_source_bid_streamer_service, references_chapters_ch21_source_bidder_tracker_service, references_chapters_ch21_source_adr_76_separate_queues_for_bid_streamer_and_bidder_tracker_services [EXTRACTED 1.00]
- **Risk Storming Phases** — references_chapters_ch22_source_risk_identification, references_chapters_ch22_source_risk_consensus, references_chapters_ch22_source_risk_mitigation, references_chapters_ch22_source_risk_storming_facilitator [EXTRACTED 1.00]
- **The four Cs of architecture leadership** — references_chapters_ch25_source_communication, references_chapters_ch25_source_collaboration, references_chapters_ch25_source_clear_communication, references_chapters_ch25_source_concise_communication [EXTRACTED 1.00]
- **Three dimensions of implementation alignment** — references_chapters_ch26_source_architecture_and_implementation, references_chapters_ch26_source_operational_concerns, references_chapters_ch26_source_structural_integrity, references_chapters_ch26_source_architectural_constraints [EXTRACTED 1.00]
- **Abstraction, volatility and coupling in reuse** — references_chapters_ch27_source_code_reuse, references_chapters_ch27_source_abstraction, references_chapters_ch27_source_low_volatility, references_chapters_ch27_source_reuse_and_coupling [EXTRACTED 1.00]
- **Going Green allocation of operational scope** — references_chapters_ch07_source_kata_going_green, references_chapters_ch07_source_architecture_quantum, references_chapters_ch07_source_figure_7_6_going_green_architectural_characteristic_clusters, references_chapters_ch07_source_figure_7_7_going_green_architecture_quanta, references_chapters_ch07_source_persistence_mechanism, references_chapters_ch07_source_static_coupling [EXTRACTED 1.00]
- **Logical component design feedback loop** — references_chapters_ch08_source_component_identification_and_refactoring_cycle, references_chapters_ch08_source_the_workflow_approach, references_chapters_ch08_source_the_actor_action_approach, references_chapters_ch08_source_assigning_user_stories_to_components, references_chapters_ch08_source_cohesion, references_chapters_ch08_source_analyzing_architectural_characteristics, references_chapters_ch08_source_restructuring_components [EXTRACTED 1.00]
- **Governing access to the open Services layer** — references_chapters_ch10_source_closed_layers, references_chapters_ch10_source_open_layers, references_chapters_ch10_source_layers_of_isolation, references_chapters_ch10_source_services_layer, references_chapters_ch10_source_figure_10_5_adding_a_new_services_layer, references_chapters_ch10_source_example_10_1_archunit_fitness_function_to_govern_layers [EXTRACTED 1.00]
- **Space-based request processing and persistence** — references_chapters_ch16_source_processing_unit, references_chapters_ch16_source_virtualized_middleware, references_chapters_ch16_source_data_pumps, references_chapters_ch16_source_data_writers, references_chapters_ch16_source_data_readers, references_chapters_ch16_source_backing_database [EXTRACTED 1.00]
- **Service taxonomy coordinated through the ESB** — references_chapters_ch17_source_business_services, references_chapters_ch17_source_enterprise_services, references_chapters_ch17_source_application_services, references_chapters_ch17_source_infrastructure_services, references_chapters_ch17_source_orchestration_engine, references_chapters_ch17_source_integration_hub, references_chapters_ch17_source_enterprise_service_bus_esb [EXTRACTED 1.00]
- **Service mesh operational topology** — references_chapters_ch18_source_sidecar_pattern, references_chapters_ch18_source_service_plane, references_chapters_ch18_source_service_mesh, references_chapters_ch18_source_operational_reuse [EXTRACTED 1.00]

## Communities (52 total, 29 thin omitted)

### Community 0 - "Space-Based Architecture Style"
Cohesion: 0.05
Nodes (53): Backing database, Blue widgets inventory example, Cache size (S), Client-acknowledgment mode, CollisionRate, Concert Ticketing System, Data abstraction layer, Data Collisions (+45 more)

### Community 1 - "Microservices Architecture"
Cohesion: 0.06
Nodes (38): API Gateway, Big Ball of Distributed Mud, Bounded Context, Compensating transaction framework, Credit card wallet, Cross-service transactions, Customer profile, Data Isolation (+30 more)

### Community 2 - "Choosing the Appropriate Architecture Style"
Cohesion: 0.07
Nodes (36): Architectural Decision Records (ADRs), Architecture characteristics analysis, Architecture fitness functions, Architecture quantum, Architecture selection artifacts, Auction Session, Auctioneer Capture, Backends for Frontends (BFF) (+28 more)

### Community 3 - "Architectural Patterns"
Cohesion: 0.08
Nodes (16): Asynchronous communication, Choreography, CustomerDemographics, CustomerWishList, Figure 18-10. Using orchestration for a complex business process, Figure 18-7. Using choreography in microservices to manage coordination, Figure 18-8. Using orchestration in microservices, Figure 18-9. Using choreography for a complex business process (+8 more)

### Community 4 - "Component-Based Thinking"
Cohesion: 0.09
Nodes (13): Auctioneer Capture, Bid Capture, Bid Tracker, Component-Based Thinking, Customer Notification, Figure 8-15: Reducing Order Placement's knowledge, Figure 8-17: Revised components of the GGG case study, Figure 8-6: Component identification and refactoring cycle (+5 more)

### Community 5 - "Architectural Decisions"
Cohesion: 0.10
Nodes (4): ADR 42 and ADR 68, ADR 76. Separate Queues for Bid Streamer and Bidder Tracker Services, Michael Nygard, Shared Services Compliance Example

### Community 6 - "Pipeline Architecture Style"
Cohesion: 0.12
Nodes (3): Figure 12-3. Pipeline Architecture Characteristics, Kafka Telemetry Pipeline, Unix Word-Frequency Pipeline

### Community 9 - "Microkernel Architecture Style"
Cohesion: 0.13
Nodes (7): AssessmentOutput, AssessmentPlugin, Eclipse IDE, Figure 13-9. Microkernel Architecture Characteristics, Form 1040 Tax Preparation Example, Going Green Device Assessment, Insurance Claims Processing Example

### Community 10 - "Making Teams Effective"
Cohesion: 0.10
Nodes (3): Business Justification for Scala Example, Table 24-1. Scenario 1 example for amount of involvement, Table 24-2. Scenario 2 example for amount of involvement

### Community 12 - "Orchestration-Driven Service-Oriented Architecture"
Cohesion: 0.11
Nodes (23): Accidental SOA, Application services, Business services, CalculateQuote, Conway’s Law, CreateCustomer, CreateQuote, Declarative transactions (+15 more)

### Community 13 - "Analyzing Architecture Risk"
Cohesion: 0.12
Nodes (3): Figure 22-2. Standard Risk Assessment, Figure 22-7. Consensus of Risk Areas, Nursing-Hotline Diagnostics Risk-Storming Use Case

### Community 14 - "The Laws of Software Architecture,"
Cohesion: 0.14
Nodes (3): Table 27-1. Trade-offs between shared service and shared library, Table 27-2. Trade-offs when using a queue, Table 27-3. Trade-offs when using a topic

### Community 16 - "Foundations"
Cohesion: 0.15
Nodes (3): CatalogCheckout, Figure 9-5: Domain-partitioned Silicon Sandwiches, Figure 9-6: Technically partitioned Silicon Sandwiches

### Community 18 - "The Scope of Architectural Characteristics"
Cohesion: 0.15
Nodes (3): Auction and Payment services, Figure 7-6: Going Green architectural characteristic clusters, Figure 7-7: Going Green architecture quanta

### Community 19 - "Architectural Characteristics Defined"
Cohesion: 0.27
Nodes (3): End-of-Day Fund Pricing, Kata: Silicon Sandwiches, University Class Registration

### Community 21 - "Layered Architecture Style"
Cohesion: 0.19
Nodes (3): Figure 10-5: Adding a new Services layer, Figure 10-6: Layered architecture characteristics ratings, Layered Architecture Style

### Community 22 - "Event-Driven Architecture Style"
Cohesion: 0.19
Nodes (3): Bid Placed, Figure 15-39. EDA characteristics ratings, Table 15-2. Trade-offs of the event-driven model

### Community 24 - "Measuring and Governing Architecture Characteristics"
Cohesion: 0.19
Nodes (10): ArchUnit, Building Evolutionary Architectures, Chaos Monkey, Conformity Monkey, Example 6-4: ArchUnit fitness function to govern layers, Example 6-5: NetArchTest for layer dependencies, Janitor Monkey, NetArchTest (+2 more)

### Community 25 - "Measuring and Governing Architecture Characteristics 2"
Cohesion: 0.17
Nodes (5): Crap4J, Example 6-1: decision, Figure 6-1: Cyclomatic Complexity graph for the decision function, Measuring and Governing Architecture Characteristics, The Scope of Architectural Characteristics

### Community 30 - "Event-Driven Architecture Style 5"
Cohesion: 0.22
Nodes (3): Order Fulfilled, Order Placed, Payment Applied

### Community 41 - "Measuring and Governing Architecture Characteristics 3"
Cohesion: 0.33
Nodes (3): CycleTest, Figure 6-3: Cyclic dependencies between components, JDepend

### Community 46 - "Orchestration-Driven Service-Oriented Architecture 2"
Cohesion: 0.50
Nodes (4): Canonical Customer service, CatalogCheckout address-line change, Figure 17-4. Building canonical representations in service-oriented architecture, Reuse…and Coupling

### Community 49 - "Space-Based Architecture Style 2"
Cohesion: 1.00
Nodes (3): Front cache, Full backing cache, Near-cache

## Knowledge Gaps
- **99 isolated node(s):** `Thoughtworks Technology Radar`, `What Every Programmer Should Know about Object-Oriented Design`, `Case Study: The Vasa`, `Architectural Characteristics Worksheet`, `Figure 6-1: Cyclomatic Complexity graph for the decision function` (+94 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 237 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Architecture Quantum` connect `The Scope of Architectural Characteristics` to `Choosing the Appropriate Architecture Style`, `The Scope of Architectural Characteristics 2`, `Modularity`, `Layered Architecture Style`, `Measuring and Governing Architecture Characteristics 2`?**
  _High betweenness centrality (0.171) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `The Modular Monolith Architecture Style` (e.g. with `Domain partitioning` and `Layered Architecture`) actually correct?**
  _`The Modular Monolith Architecture Style` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Thoughtworks Technology Radar`, `What Every Programmer Should Know about Object-Oriented Design`, `Case Study: The Vasa` to the rest of the system?**
  _99 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Space-Based Architecture Style` be split into smaller, more focused modules?**
  _Cohesion score 0.050072568940493466 - nodes in this community are weakly interconnected._
- **Why does `Layered Architecture` connect `Layered Architecture Style` to `The Scope of Architectural Characteristics 2`, `Layered Architecture Style 2`, `The Modular Monolith Architecture Style`, `Foundations`, `The Scope of Architectural Characteristics`, `Measuring and Governing Architecture Characteristics`?**
  _High betweenness centrality (0.147) - this node is a cross-community bridge._
- **Should `Microservices Architecture` be split into smaller, more focused modules?**
  _Cohesion score 0.06401137980085349 - nodes in this community are weakly interconnected._
- **Why does `The Modular Monolith Architecture Style` connect `The Modular Monolith Architecture Style` to `Foundations`, `Service-Based Architecture Style`, `Layered Architecture Style`, `Microkernel Architecture Style`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 400 of 400 lines reviewed.
- ch02-source.md: 704 of 704 lines reviewed.
- ch03-source.md: 889 of 889 lines reviewed.
- ch04-source.md: 687 of 687 lines reviewed.
- ch05-source.md: 527 of 527 lines reviewed.
- ch06-source.md: 579 of 579 lines reviewed.
- ch07-source.md: 422 of 422 lines reviewed.
- ch08-source.md: 892 of 892 lines reviewed.
- ch09-source.md: 818 of 818 lines reviewed.
- ch10-source.md: 626 of 626 lines reviewed.
- ch11-source.md: 876 of 876 lines reviewed.
- ch12-source.md: 646 of 646 lines reviewed.
- ch13-source.md: 740 of 740 lines reviewed.
- ch14-source.md: 594 of 594 lines reviewed.
- ch15-source.md: 2399 of 2399 lines reviewed.
- ch16-source.md: 1483 of 1483 lines reviewed.
- ch17-source.md: 678 of 678 lines reviewed.
- ch18-source.md: 1138 of 1138 lines reviewed.
- ch19-source.md: 435 of 435 lines reviewed.
- ch20-source.md: 458 of 458 lines reviewed.
- ch21-source.md: 791 of 791 lines reviewed.
- ch22-source.md: 717 of 717 lines reviewed.
- ch23-source.md: 279 of 279 lines reviewed.
- ch24-source.md: 881 of 881 lines reviewed.
- ch25-source.md: 726 of 726 lines reviewed.
- ch26-source.md: 646 of 646 lines reviewed.
- ch27-source.md: 503 of 503 lines reviewed.
