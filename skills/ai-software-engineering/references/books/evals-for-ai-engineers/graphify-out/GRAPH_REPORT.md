# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 12 files · ~83,526 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 353 nodes · 435 edges · 15 communities (6 shown, 9 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 10 edges (avg confidence: 0.84)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Improving LLM Agents
- LLMs and Evaluation Basics
- Introduction
- Data Analysis for Traces
- Collaborative Evaluation Practices
- Implementing Automated Evaluators
- Evaluating Retrieval-Augmented Generation
- Continuous Integration and Deployment for
- Interfaces for Human Review
- Evaluating Multi-Turn Conversations
- Evaluating Tool Use and Complex
- Implementing Automated Evaluators 2
- Evaluating Retrieval-Augmented Generation 3

## God Nodes (most connected - your core abstractions)
1. `Error Analysis` - 12 edges
2. `LLM-as-judge` - 12 edges
3. `Custom Trace Review Interface` - 12 edges
4. `Email Processing Agent` - 10 edges
5. `Exploratory Data Analysis` - 10 edges
6. `Failure Mode Taxonomy` - 9 edges
7. `Open Coding` - 9 edges
8. `Conversational coherence and memory` - 9 edges
9. `Model Cascades` - 9 edges
10. `LLM Evaluation` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Open Coding` --conceptually_related_to--> `Open Coding in Review Interfaces`  [INFERRED]
  ch03-source.md → ch10-source.md
- `LLM-as-judge` --conceptually_related_to--> `LLM-as-judge Calibration by Human Review`  [INFERRED]
  ch05-source.md → ch10-source.md
- `Error Analysis` --conceptually_related_to--> `Continuous Improvement Flywheel`  [INFERRED]
  ch03-source.md → ch09-source.md
- `Failure Mode Taxonomy` --conceptually_related_to--> `Golden Dataset`  [INFERRED]
  ch03-source.md → ch09-source.md
- `Session-level success rubric` --references--> `Collaborative annotation workflow`  [EXTRACTED]
  ch06-source.md → ch04-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Iterative Analyze-Measure-Improve lifecycle** — references_chapters_ch01_source_analyze, references_chapters_ch01_source_measure, references_chapters_ch01_source_improve [EXTRACTED 1.00]
- **Calibrated production pass-rate estimation** — references_chapters_ch05_source_held_out_test_set, references_chapters_ch05_source_true_positive_rate_tpr, references_chapters_ch05_source_true_negative_rate_tnr, references_chapters_ch05_source_raw_observed_success_rate, references_chapters_ch05_source_corrected_success_rate, references_chapters_ch05_source_bootstrap_confidence_interval [EXTRACTED 1.00]
- **Calibrate proxy confidence against oracle agreement and use the result for fallback** — references_chapters_ch12_source_model_cascades, references_chapters_ch12_source_proxy_model, references_chapters_ch12_source_oracle_model, references_chapters_ch12_source_confidence_estimation, references_chapters_ch12_source_offline_calibration_for_a_model_cascade [EXTRACTED 1.00]
- **Continuous Evaluation Feedback Cycle** — references_chapters_ch09_source_golden_dataset, references_chapters_ch09_source_deploy_gate, references_chapters_ch09_source_production_monitoring, references_chapters_ch09_source_continuous_improvement_flywheel [EXTRACTED 1.00]
- **Prompt prefix equality permits KV reuse and lowers repeated inference cost** — references_chapters_ch12_source_prompt_caching, references_chapters_ch12_source_kv_cache, references_chapters_ch12_source_cost_optimization [EXTRACTED 1.00]
- **Human Review Sampling Mix** — references_chapters_ch10_source_random_sampling, references_chapters_ch10_source_uncertainty_sampling, references_chapters_ch10_source_failure_driven_sampling [EXTRACTED 1.00]
- **Independent labeling and rubric alignment cycle** — references_chapters_ch04_source_evaluation_rubric, references_chapters_ch04_source_shared_annotation_set, references_chapters_ch04_source_independent_annotation, references_chapters_ch04_source_inter_annotator_agreement_iaa, references_chapters_ch04_source_alignment_sessions, references_chapters_ch04_source_gold_standard_labeled_dataset [EXTRACTED 1.00]
- **Multi-turn evaluation drill-down** — references_chapters_ch06_source_session_level_evaluation, references_chapters_ch06_source_turn_level_evaluation, references_chapters_ch06_source_conversational_coherence_and_memory [EXTRACTED 1.00]
- **Comprehension, specification and generalization** — references_chapters_ch01_source_gulf_of_comprehension, references_chapters_ch01_source_gulf_of_specification, references_chapters_ch01_source_gulf_of_generalization [EXTRACTED 1.00]
- **Four Stages of Tool-call Evaluation** — references_chapters_ch08_source_tool_selection, references_chapters_ch08_source_argument_generation, references_chapters_ch08_source_tool_execution, references_chapters_ch08_source_output_handling [EXTRACTED 1.00]
- **Trace annotation, taxonomy development and reannotation** — references_chapters_ch03_source_trace, references_chapters_ch03_source_open_coding, references_chapters_ch03_source_axial_coding, references_chapters_ch03_source_structured_failure_mode_labels, references_chapters_ch03_source_taxonomy_refinement [EXTRACTED 1.00]
- **Find a candidate slice, read traces and validate a testable failure criterion** — references_chapters_ch11_source_exploratory_data_analysis, references_chapters_ch11_source_trace_clustering, references_chapters_ch11_source_trace_slicing, references_chapters_ch11_source_cluster_hypothesis_confirmation, references_chapters_ch11_source_failure_mode_taxonomy [EXTRACTED 1.00]

## Communities (15 total, 9 thin omitted)

### Community 0 - "Improving LLM Agents"
Cohesion: 0.05
Nodes (5): DSPy, FrugalGPT, OPRO, RouteLLM, TextGrad

### Community 1 - "LLMs and Evaluation Basics"
Cohesion: 0.08
Nodes (4): Norman (1988), Shankar et al. (2025), normalize_phone, Yao et al. (2023)

### Community 2 - "Introduction"
Cohesion: 0.07
Nodes (4): Introduction, Moffatt v. Air Canada, LiteLLM, LLMs and Evaluation Basics

### Community 4 - "Collaborative Evaluation Practices"
Cohesion: 0.08
Nodes (7): Cohen (1960), cohens_kappa, Collaborative Evaluation Practices, Landis and Koch (1977), Notion evaluation team, Real estate CRM Trace #23, Shankar et al. (2024d) criteria drift study

### Community 5 - "Implementing Automated Evaluators"
Cohesion: 0.11
Nodes (6): DSPy, estimate_success_rate, judgy, Rogan and Gladen (1978), Tone appropriateness example (Example 5-1), Zheng et al. (2023) LLM-as-judge study

### Community 10 - "Evaluating Multi-Turn Conversations"
Cohesion: 0.11
Nodes (7): AgentInstruct (Mitra et al., 2024), Chatbot Arena (Chiang et al., 2024), Conversation turn, Evaluating Multi-Turn Conversations, Forgotten sci-fi preference (Example 6-2), Laban et al. (2025) multi-turn study, Multi-turn session

## Knowledge Gaps
- **28 isolated node(s):** `Moffatt v. Air Canada`, `Shankar et al. (2025)`, `Norman (1988)`, `normalize_phone`, `Yao et al. (2023)` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 165 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Error Analysis` connect `LLMs and Evaluation Basics` to `Error Analysis`, `Introduction`, `Continuous Integration and Deployment for`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **What connects `Moffatt v. Air Canada`, `Shankar et al. (2025)`, `Norman (1988)` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Improving LLM Agents` be split into smaller, more focused modules?**
  _Cohesion score 0.05319148936170213 - nodes in this community are weakly interconnected._
- **Why does `LLM-as-judge` connect `Implementing Automated Evaluators` to `Collaborative Evaluation Practices`, `Implementing Automated Evaluators 2`, `Continuous Integration and Deployment for`?**
  _High betweenness centrality (0.248) - this node is a cross-community bridge._
- **Should `LLMs and Evaluation Basics` be split into smaller, more focused modules?**
  _Cohesion score 0.08408408408408409 - nodes in this community are weakly interconnected._
- **Should `Introduction` be split into smaller, more focused modules?**
  _Cohesion score 0.06896551724137931 - nodes in this community are weakly interconnected._
- **Should `Data Analysis for Traces` be split into smaller, more focused modules?**
  _Cohesion score 0.07977207977207977 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 557 of 557 lines reviewed.
- ch02-source.md: 1114 of 1114 lines reviewed.
- ch03-source.md: 775 of 775 lines reviewed.
- ch04-source.md: 938 of 938 lines reviewed.
- ch05-source.md: 1164 of 1164 lines reviewed.
- ch06-source.md: 497 of 497 lines reviewed.
- ch07-source.md: 720 of 720 lines reviewed.
- ch08-source.md: 703 of 703 lines reviewed.
- ch09-source.md: 658 of 658 lines reviewed.
- ch10-source.md: 627 of 627 lines reviewed.
- ch11-source.md: 323 of 323 lines reviewed.
- ch12-source.md: 798 of 798 lines reviewed.
