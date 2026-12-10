# Graph Report - chapters  (2026-12-09)

## Corpus Check
- 8 files · ~97,609 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 246 nodes · 263 edges · 21 communities (7 shown, 14 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Case Studies
- Frequently Asked Questions
- Using Agile Concepts for UX
- Common Success Factors
- Introduction to Agile
- Common Success Factors 2
- Introduction to Agile 2
- Agile Methods + UX =
- Agile Methods + UX = 2
- Agile Methods + UX = 3
- Case Studies 2
- Case Studies 3
- Using Agile Concepts for UX 3
- Front matter
- Introduction to Agile 4
- Index

## God Nodes (most connected - your core abstractions)
1. `Frequently Asked Questions` - 14 edges
2. `Case Studies` - 12 edges
3. `Agile Manifesto` - 9 edges
4. `Common Success Factors` - 8 edges
5. `Communication Framework` - 8 edges
6. `Scrum` - 7 edges
7. `User Research` - 7 edges
8. `ITHAKA Scrum Case Study` - 7 edges
9. `User Stories` - 6 edges
10. `Snagajob.com Kanban Case Study` - 6 edges

## Surprising Connections (you probably didn't know these)
- `Asynchronous Wiki Updates` --semantically_similar_to--> `Wiki-Based Asynchronous Collaboration`  [INFERRED] [semantically similar]
  ch05-source.md → ch03-source.md
- `Staggered UX Sprints` --semantically_similar_to--> `AgileFall`  [INFERRED] [semantically similar]
  ch05-source.md → ch03-source.md
- `Mental Models` --conceptually_related_to--> `Mental Models`  [INFERRED]
  ch01-source.md → ch02-source.md
- `Rapid Iterative Testing and Evaluation` --conceptually_related_to--> `Rapid Iterative Testing and Evaluation`  [INFERRED]
  ch01-source.md → ch02-source.md
- `Team Dynamics` --references--> `Snagajob.com Kanban Case Study`  [EXTRACTED]
  ch04-source.md → ch03-source.md

## Hyperedges (group relationships)
- **Recurring communication in the Agile delivery cycle** — ch04_source_backlog_grooming, ch04_source_sprint_planning, ch04_source_daily_standups, ch04_source_candid_retrospective [EXTRACTED 1.00]
- **Agile Manifesto Values** — ch01_source_individuals_and_interactions, ch01_source_working_software, ch01_source_customer_collaboration, ch01_source_responding_to_change [EXTRACTED 1.00]
- **Periodic collaborative design** — ch06_source_breaking_work_into_smaller_pieces, ch06_source_constant_feedback_and_iteration, ch06_source_recurring_events_and_rituals, ch06_source_team_members_as_design_partners [EXTRACTED 1.00]
- **ITHAKA’s shared ownership process** — ch03_source_cross_functional_product_owner_team, ch03_source_ithaka_scrum_case_study, ch03_source_christina_york [EXTRACTED 1.00]
- **Scrum Sprint Events** — ch01_source_sprint, ch01_source_sprint_review, ch01_source_retrospective, ch01_source_daily_scrum [EXTRACTED 1.00]
- **The UX Work** — ch02_source_user_research, ch02_source_usability_testing_reports, ch02_source_design_specifications, ch02_source_co_design [EXTRACTED 1.00]

## Communities (21 total, 14 thin omitted)

### Community 0 - "Case Studies"
Cohesion: 0.08
Nodes (10): Adrian Howard, Austin Govella, Carol Smith, Case Studies, Elisa Miller, Enterprise Software Embedded UX Case Study, Josh O’Connor, Kayla Block (+2 more)

### Community 2 - "Using Agile Concepts for UX"
Cohesion: 0.10
Nodes (8): Amsterdam Flight Booking Example, Refactoring, Release Criteria, Sprint Cycle, User Personas, User Stories, Using Agile Concepts for UX Teams, Waterfall Development

### Community 3 - "Common Success Factors"
Cohesion: 0.10
Nodes (6): Archie Miller, Ethnio, Snagajob.com Kanban Case Study, Adzerk Case Study, Agile Manifesto, Direct Marketing Products Case Study

### Community 5 - "Common Success Factors 2"
Cohesion: 0.11
Nodes (3): Christina York, ITHAKA Scrum Case Study, Common Success Factors

### Community 7 - "Agile Methods + UX ="
Cohesion: 0.12
Nodes (6): Mental Models (Young), Using the RITE Method to Improve Products, Getting Software RITE, Making Emotional Connections through Participatory Design, Pair Design Pays Dividends, Using the RITE Method to Improve Products

### Community 10 - "Case Studies 2"
Cohesion: 0.22
Nodes (3): AppNexus, Autotagger, Suzanne O’Kelly

### Community 17 - "Front matter"
Cohesion: 0.67
Nodes (3): Agile User Experience Design, Diana DeMarco Brown, Morgan Kaufmann

## Knowledge Gaps
- **26 isolated node(s):** `Crystal Clear`, `Scrum-ban`, `Beyond Staggered Sprints`, `The Lean Startup (Ries)`, `Mental Models (Young)` (+21 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 124 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Case Studies` connect `Case Studies` to `Case Studies 2`, `Common Success Factors`, `Case Studies 3`, `Common Success Factors 2`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **What connects `Crystal Clear`, `Scrum-ban`, `Beyond Staggered Sprints` to the rest of the system?**
  _26 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Case Studies` be split into smaller, more focused modules?**
  _Cohesion score 0.07671957671957672 - nodes in this community are weakly interconnected._
- **Why does `Frequently Asked Questions` connect `Frequently Asked Questions` to `Case Studies`, `Case Studies 3`, `Common Success Factors 2`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._
- **Should `Frequently Asked Questions` be split into smaller, more focused modules?**
  _Cohesion score 0.08695652173913043 - nodes in this community are weakly interconnected._
- **Why does `Agile Manifesto` connect `Introduction to Agile 2` to `Introduction to Agile`, `Agile Methods + UX =`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `Using Agile Concepts for UX` be split into smaller, more focused modules?**
  _Cohesion score 0.09956709956709957 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 2366 of 2366 lines reviewed.
- ch02-source.md: 2003 of 2003 lines reviewed.
- ch03-source.md: 2735 of 2735 lines reviewed.
- ch04-source.md: 2040 of 2040 lines reviewed.
- ch05-source.md: 733 of 733 lines reviewed.
- ch06-source.md: 433 of 433 lines reviewed.
- front-source.md: 358 of 358 lines reviewed.
- index-source.md: 147 of 147 lines reviewed.
