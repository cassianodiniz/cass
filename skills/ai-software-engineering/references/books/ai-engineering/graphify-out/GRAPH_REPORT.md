# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 10 files · ~179,975 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 867 nodes · 1055 edges · 64 communities (17 shown, 47 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- AI Engineering Architecture and User
- Understanding Foundation Models
- RAG and Agents
- Finetuning
- Finetuning 2
- Evaluation Methodology
- Understanding Foundation Models 2
- AI Engineering Architecture and User 2
- Evaluation Methodology 2
- Understanding Foundation Models 3
- Evaluation Methodology 3
- Evaluate AI Systems
- Introduction to Building AI Applications
- Prompt Engineering 2
- Dataset Engineering
- Introduction to Building AI Applications 2
- Evaluate AI Systems 2
- Evaluate AI Systems 3
- Introduction to Building AI Applications 3
- Evaluation Methodology 4
- Inference Optimization
- RAG and Agents 3
- Dataset Engineering 2
- Inference Optimization 2
- Prompt Engineering 3
- Dataset Engineering 3
- Inference Optimization 4
- Evaluate AI Systems 5
- RAG and Agents 5
- Prompt Engineering 4
- Dataset Engineering 4
- Dataset Engineering 5
- Introduction to Building AI Applications 7
- Evaluate AI Systems 6
- Dataset Engineering 7
- Prompt Engineering 6
- Prompt Engineering 7
- Prompt Engineering 8
- Dataset Engineering 9
- Dataset Engineering 10
- Inference Optimization 9
- RAG and Agents 8

## God Nodes (most connected - your core abstractions)
1. `Finetuning` - 25 edges
2. `Defensive prompt engineering` - 13 edges
3. `AI Engineering` - 12 edges
4. `Retrieval-augmented generation` - 12 edges
5. `Data synthesis` - 12 edges
6. `AI as a Judge` - 11 edges
7. `Evaluation pipeline` - 11 edges
8. `Data curation` - 11 edges
9. `Foundation Model Use Cases` - 10 edges
10. `Understanding Foundation Models` - 10 edges

## Surprising Connections (you probably didn't know these)
- `Preference finetuning` --conceptually_related_to--> `User feedback`  [INFERRED]
  ch02-source.md → ch10-source.md
- `AI as a Judge` --conceptually_related_to--> `Evaluation pipeline`  [INFERRED]
  ch03-source.md → ch04-source.md
- `Contextual retrieval` --conceptually_related_to--> `Retrieval-Augmented Generation`  [INFERRED]
  ch06-source.md → ch04-source.md
- `Defensive prompt engineering` --conceptually_related_to--> `Input guardrails`  [INFERRED]
  ch05-source.md → ch10-source.md
- `Retrieval-augmented generation` --conceptually_related_to--> `Finetuning and RAG`  [INFERRED]
  ch06-source.md → ch07-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Agent Memory Layers** — references_chapters_ch06_source_internal_knowledge, references_chapters_ch06_source_short_term_memory, references_chapters_ch06_source_long_term_memory [EXTRACTED 1.00]
- **Application development, model development, and infrastructure** — references_chapters_ch01_source_application_development, references_chapters_ch01_source_model_development, references_chapters_ch01_source_infrastructure [EXTRACTED 1.00]
- **Autoregressive Inference Stages and Their Bottlenecks** — references_chapters_ch09_source_prefill, references_chapters_ch09_source_decode, references_chapters_ch09_source_compute_bound_workload, references_chapters_ch09_source_memory_bandwidth_bound_workload, references_chapters_ch09_source_time_to_first_token, references_chapters_ch09_source_time_per_output_token [EXTRACTED 1.00]
- **Conversational feedback in model development** — references_chapters_ch10_source_user_feedback, references_chapters_ch10_source_implicit_feedback, references_chapters_ch10_source_natural_language_feedback, references_chapters_ch10_source_error_correction, references_chapters_ch10_source_preference_data [EXTRACTED 1.00]
- **Dataset curation objectives** — references_chapters_ch08_source_data_curation, references_chapters_ch08_source_data_quality, references_chapters_ch08_source_data_coverage, references_chapters_ch08_source_data_quantity [EXTRACTED 1.00]
- **Dataset processing before finetuning** — references_chapters_ch08_source_inspect_data, references_chapters_ch08_source_data_deduplication, references_chapters_ch08_source_clean_and_filter_data, references_chapters_ch08_source_format_data, references_chapters_ch08_source_model_specific_tokenizer_and_chat_template [EXTRACTED 1.00]
- **Defense in depth for model applications** — references_chapters_ch05_source_model_level_defense, references_chapters_ch05_source_prompt_level_defense, references_chapters_ch05_source_system_level_defense, references_chapters_ch05_source_instruction_hierarchy, references_chapters_ch05_source_adversarial_robustness_evaluation [EXTRACTED 1.00]
- **Application-specific capability, generation, adherence, and operating constraints** — references_chapters_ch04_source_domain_specific_capability, references_chapters_ch04_source_generation_capability, references_chapters_ch04_source_instruction_following_capability, references_chapters_ch04_source_cost_and_latency [EXTRACTED 1.00]
- **Design and validate component tests, rubrics, and evaluation methods** — references_chapters_ch04_source_evaluation_pipeline, references_chapters_ch04_source_component_evaluation, references_chapters_ch04_source_scoring_rubrics, references_chapters_ch04_source_evaluation_methods_and_data, references_chapters_ch04_source_evaluate_your_evaluation_pipeline [EXTRACTED 1.00]
- **Faithfulness Scores with Different Judge Definitions** — references_chapters_ch03_source_faithfulness_judge_criteria, references_chapters_ch03_source_mlflow_faithfulness_judge, references_chapters_ch03_source_ragas_faithfulness_judge, references_chapters_ch03_source_llamaindex_faithfulness_judge [EXTRACTED 1.00]
- **Failure-driven model adaptation workflow** — references_chapters_ch07_source_evaluation_pipeline, references_chapters_ch07_source_prompt_engineering, references_chapters_ch07_source_retrieval_augmented_generation, references_chapters_ch07_source_finetuning [EXTRACTED 1.00]
- **Complementary approaches to combining constituent parameters** — references_chapters_ch07_source_weight_summing, references_chapters_ch07_source_layer_stacking, references_chapters_ch07_source_concatenation, references_chapters_ch07_source_model_merging [EXTRACTED 1.00]
- **Components of training memory** — references_chapters_ch07_source_model_weights, references_chapters_ch07_source_activations, references_chapters_ch07_source_gradients, references_chapters_ch07_source_optimizer_states [EXTRACTED 1.00]
- **Language Modeling Metric Family** — references_chapters_ch03_source_cross_entropy, references_chapters_ch03_source_perplexity, references_chapters_ch03_source_bits_per_character, references_chapters_ch03_source_bits_per_byte [EXTRACTED 1.00]
- **Shortlist after feasibility filters, then run private application evaluation** — references_chapters_ch04_source_model_selection_workflow, references_chapters_ch04_source_hard_attributes, references_chapters_ch04_source_public_benchmarks, references_chapters_ch04_source_evaluation_pipeline [EXTRACTED 1.00]
- **Model Sharding Strategies** — references_chapters_ch09_source_model_parallelism, references_chapters_ch09_source_tensor_parallelism, references_chapters_ch09_source_pipeline_parallelism [EXTRACTED 1.00]
- **Three adaptation paths for the retailer's product descriptions** — references_chapters_ch01_source_product_description_generation, references_chapters_ch01_source_prompt_engineering, references_chapters_ch01_source_retrieval_augmented_generation, references_chapters_ch01_source_finetuning [EXTRACTED 1.00]
- **Production failure diagnosis** — references_chapters_ch10_source_observability, references_chapters_ch10_source_observability_metrics, references_chapters_ch10_source_logs, references_chapters_ch10_source_distributed_traces [EXTRACTED 1.00]
- **Progressive AI application architecture** — references_chapters_ch10_source_ai_engineering_architecture, references_chapters_ch10_source_context_construction, references_chapters_ch10_source_guardrails, references_chapters_ch10_source_model_router, references_chapters_ch10_source_model_gateway, references_chapters_ch10_source_system_caching, references_chapters_ch10_source_agent_patterns [EXTRACTED 1.00]
- **Prompt anatomy and role serialization** — references_chapters_ch05_source_system_prompt, references_chapters_ch05_source_user_prompt, references_chapters_ch05_source_task_description, references_chapters_ch05_source_demonstrations_in_prompts, references_chapters_ch05_source_concrete_task_input, references_chapters_ch05_source_chat_template [EXTRACTED 1.00]
- **Prompt versioning and independent application adoption** — references_chapters_ch05_source_prompt_versioning, references_chapters_ch05_source_prompt_experiment_tracking, references_chapters_ch05_source_prompt_metadata, references_chapters_ch05_source_prompt_catalog [EXTRACTED 1.00]
- **PyTorch Llama-7B Optimization Progression** — references_chapters_ch09_source_pytorch_llama_7b_optimization_case_study, references_chapters_ch09_source_torch_compile, references_chapters_ch09_source_weight_only_quantization, references_chapters_ch09_source_speculative_decoding [EXTRACTED 1.00]
- **RAG Context and Generation Path** — references_chapters_ch06_source_retrieval_augmented_generation, references_chapters_ch06_source_rag_retriever, references_chapters_ch06_source_rag_generator, references_chapters_ch06_source_context_construction [EXTRACTED 1.00]
- **Scaled dot-product attention projections and aggregation** — references_chapters_ch02_source_query_vector_q, references_chapters_ch02_source_key_vector_k, references_chapters_ch02_source_value_vector_v, references_chapters_ch02_source_scaled_dot_product_attention, references_chapters_ch02_source_multi_headed_attention [EXTRACTED 1.00]
- **Specialized AI Judge Input and Output Patterns** — references_chapters_ch03_source_specialized_ai_judges, references_chapters_ch03_source_reward_model, references_chapters_ch03_source_reference_based_judge, references_chapters_ch03_source_preference_model [EXTRACTED 1.00]
- **Structured generation interventions** — references_chapters_ch02_source_structured_outputs, references_chapters_ch02_source_prompting_for_output_format, references_chapters_ch02_source_post_processing, references_chapters_ch02_source_test_time_compute, references_chapters_ch02_source_constrained_sampling, references_chapters_ch02_source_finetuning_for_structured_outputs [EXTRACTED 1.00]
- **Support automation, business metrics, usefulness thresholds, and milestone planning** — references_chapters_ch01_source_conversational_bots, references_chapters_ch01_source_human_in_the_loop, references_chapters_ch01_source_business_metrics, references_chapters_ch01_source_usefulness_threshold, references_chapters_ch01_source_milestone_planning, references_chapters_ch01_source_return_on_investment [EXTRACTED 1.00]
- **Synthetic coding example validation** — references_chapters_ch08_source_llama_3_1_synthetic_coding_data, references_chapters_ch08_source_translation_for_data_augmentation, references_chapters_ch08_source_back_translation, references_chapters_ch08_source_data_verification, references_chapters_ch08_source_functional_correctness_of_synthetic_data [EXTRACTED 1.00]
- **Training stages and feedback for RLHF** — references_chapters_ch02_source_pre_training, references_chapters_ch02_source_supervised_finetuning, references_chapters_ch02_source_demonstration_data, references_chapters_ch02_source_comparison_data, references_chapters_ch02_source_reward_model, references_chapters_ch02_source_reinforcement_learning_from_human_feedback_rlhf [EXTRACTED 1.00]
- **Generate, Validate, Execute and Reflect** — references_chapters_ch06_source_agent_planning, references_chapters_ch06_source_plan_generation, references_chapters_ch06_source_plan_validation, references_chapters_ch06_source_function_calling, references_chapters_ch06_source_reflection_and_error_correction [EXTRACTED 1.00]

## Communities (64 total, 47 thin omitted)

### Community 1 - "Understanding Foundation Models"
Cohesion: 0.05
Nodes (15): Attention Is All You Need, Colossal Clean Crawled Corpus (C4), Common Crawl, H3, Key vector (K), Llama 2-7B, MASSIVE dataset, Mixtral 8x7B (+7 more)

### Community 2 - "RAG and Agents"
Cohesion: 0.05
Nodes (6): Benchmarking IR, CLIP, FAISS, Introducing Contextual Retrieval, Massive Text Embedding Benchmark, NDCG

### Community 5 - "Evaluation Methodology"
Cohesion: 0.06
Nodes (11): AlpacaEval, Cappy, Evaluation Methodology, LlamaIndex Faithfulness Judge, MLflow Faithfulness Judge, MMLU-Pro, MT-Bench, PandaLM (+3 more)

### Community 6 - "Understanding Foundation Models 2"
Cohesion: 0.07
Nodes (4): Cobbe et al. (2021) verifier study, Logit vector, Monkey Business (Brown et al., 2024), Snell et al. (2024) test-time compute study

### Community 8 - "Evaluation Methodology 2"
Cohesion: 0.07
Nodes (8): BERTScore, BLEU, CIDEr, HumanEval, Massive Text Embedding Benchmark, Mostly Basic Python Problems Dataset, MoverScore, Text-to-SQL Benchmarks

### Community 9 - "Understanding Foundation Models 3"
Cohesion: 0.10
Nodes (7): Anthropic HH-RLHF dataset, InstructGPT, InstructGPT hallucination comparison, LAION volunteer conversations, Ortega et al. (2021) self-delusion study, Ouyang et al. (2022) InstructGPT paper, Zhang et al. (2023) snowballing hallucinations study

### Community 11 - "Evaluation Methodology 3"
Cohesion: 0.12
Nodes (4): Bradley–Terry, Elo, LMSYS Chatbot Arena, TrueSkill

### Community 12 - "Evaluate AI Systems"
Cohesion: 0.12
Nodes (3): IFEval, INFOBench, RoleLLM

### Community 14 - "Prompt Engineering 2"
Cohesion: 0.14
Nodes (3): Chain-of-Thought Prompting Elicits Reasoning in Large Language Models, Few-shot example token comparison (Table 5-2), Language Models Are Few-shot Learners

### Community 15 - "Dataset Engineering"
Cohesion: 0.14
Nodes (3): Bias mitigation through data augmentation (Table 8-2), Synthetic transaction template, The Curse of Recursion: Training on Generated Data Makes Models Forget

### Community 17 - "Evaluate AI Systems 2"
Cohesion: 0.15
Nodes (3): Search-Augmented Factuality Evaluator, SelfCheckGPT, TruthfulQA

### Community 24 - "RAG and Agents 3"
Cohesion: 0.20
Nodes (3): RAG and Agents, Reading Wikipedia to Answer Open-Domain Questions, Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

### Community 27 - "Prompt Engineering 3"
Cohesion: 0.22
Nodes (4): Llama 2 chat template, Llama 3 chat template, Model outputs in the instruction hierarchy, The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions

### Community 37 - "Dataset Engineering 4"
Cohesion: 0.25
Nodes (5): Alpaca instruction dataset, DistilBERT, Hinton et al. (2015) knowledge distillation study, Self-Instruct seed dataset, The False Promise of Imitating Proprietary LLMs

### Community 51 - "Prompt Engineering 7"
Cohesion: 0.33
Nodes (4): DSPy, OpenPrompt, Promptbreeder, TextGrad

### Community 55 - "Dataset Engineering 9"
Cohesion: 0.40
Nodes (4): Joint quality and diversity comparison (Figure 8-1), Llama 3 domain mixes (Table 8-1), Llama 3 training data, Scaling Instruction-Finetuned Language Models

### Community 60 - "Inference Optimization 9"
Cohesion: 0.50
Nodes (3): CPU DRAM, GPU High-bandwidth Memory, GPU On-chip SRAM

## Knowledge Gaps
- **94 isolated node(s):** `BERT`, `Super-NaturalInstructions`, `GPTs are GPTs`, `Noy and Zhang (2023)`, `Colossal Clean Crawled Corpus (C4)` (+89 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 395 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **47 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Retrieval-augmented generation` connect `RAG and Agents 3` to `RAG and Agents`, `Finetuning`, `RAG and Agents 6`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **What connects `BERT`, `Super-NaturalInstructions`, `GPTs are GPTs` to the rest of the system?**
  _94 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AI Engineering Architecture and User` be split into smaller, more focused modules?**
  _Cohesion score 0.05263157894736842 - nodes in this community are weakly interconnected._
- **Why does `Factual Consistency` connect `Evaluate AI Systems 2` to `RAG and Agents`, `Evaluate AI Systems 3`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Should `Understanding Foundation Models` be split into smaller, more focused modules?**
  _Cohesion score 0.047872340425531915 - nodes in this community are weakly interconnected._
- **Should `RAG and Agents` be split into smaller, more focused modules?**
  _Cohesion score 0.05110336817653891 - nodes in this community are weakly interconnected._
- **Should `Finetuning` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 1682 of 1682 lines reviewed.
- ch02-source.md: 2706 of 2706 lines reviewed.
- ch03-source.md: 1947 of 1947 lines reviewed.
- ch04-source.md: 2009 of 2009 lines reviewed.
- ch05-source.md: 1924 of 1924 lines reviewed.
- ch06-source.md: 2304 of 2304 lines reviewed.
- ch07-source.md: 2014 of 2014 lines reviewed.
- ch08-source.md: 1687 of 1687 lines reviewed.
- ch09-source.md: 1439 of 1439 lines reviewed.
- ch10-source.md: 1659 of 1659 lines reviewed.
