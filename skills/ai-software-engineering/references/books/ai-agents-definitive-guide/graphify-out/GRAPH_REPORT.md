# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 12 files · ~110,223 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 531 nodes · 705 edges · 28 communities (18 shown, 10 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.82)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Custom Benchmarks
- Model Architecture
- Execution Governance
- Reasoning and Learning
- Tool Contracts
- Production Operations
- Defensive Threat Modeling
- Agent Evaluation
- Memory and Persistence
- Model Architecture 2
- Serving Efficiency
- Serving Efficiency 2
- Reasoning and Learning 2
- State Machines
- Defensive Threat Modeling 2
- Production Operations 2
- Serving Efficiency 3
- Agent Patterns
- State Machines 2
- State Machines 3
- Agent Patterns 2
- Memory and Persistence 2
- Agent Patterns 5
- Production Operations 4

## God Nodes (most connected - your core abstractions)
1. `Trace-Driven Regression Benchmarks` - 12 edges
2. `Group Relative Policy Optimization (GRPO)` - 11 edges
3. `OWASP Top 10 for Agentic Applications` - 11 edges
4. `Layered Asset-Centric Threat Model` - 11 edges
5. `Model Context Protocol` - 10 edges
6. `ReAct` - 9 edges
7. `Adaptive Branching Monte Carlo Tree Search (AB-MCTS)` - 9 edges
8. `LangChain Deep Agents` - 9 edges
9. `Threat Modeling for AI Agents` - 9 edges
10. `LLM agent` - 8 edges

## Surprising Connections (you probably didn't know these)
- `Per-thread checkpointing` --conceptually_related_to--> `Durable Checkpointing`  [INFERRED]
  ch01-source.md → ch10-source.md
- `Agent trajectory` --semantically_similar_to--> `Graph state snapshot`  [INFERRED] [semantically similar]
  ch03-source.md → ch01-source.md
- `Tree-of-thoughts prompting (ToT)` --semantically_similar_to--> `Adaptive Branching Monte Carlo Tree Search (AB-MCTS)`  [INFERRED] [semantically similar]
  ch02-source.md → ch03-source.md
- `ToT branch pruning` --semantically_similar_to--> `Relative rollout evaluation`  [INFERRED] [semantically similar]
  ch02-source.md → ch03-source.md
- `LangGraph Checkpointing` --semantically_similar_to--> `Serializable Interpreter State`  [INFERRED] [semantically similar]
  ch05-source.md → ch06-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Three-legged stool of agent state** — references_chapters_ch10_source_short_term_memory, references_chapters_ch10_source_long_term_memory, references_chapters_ch10_source_procedural_memory [EXTRACTED 1.00]
- **Tool request governance and privileged execution** — references_chapters_ch06_source_a2a_tool_governor, references_chapters_ch06_source_agent2agent_protocol, references_chapters_ch06_source_a2a_governance_artifacts, references_chapters_ch06_source_a2a_task_states, references_chapters_ch06_source_langgraph_approval_interrupt, references_chapters_ch06_source_governed_call, references_chapters_ch06_source_budgettracker [EXTRACTED 1.00]
- **Role and model specialization in the research team** — references_chapters_ch04_source_langgraph_research_team, references_chapters_ch04_source_hybrid_analyst, references_chapters_ch04_source_research_team_supervisor, references_chapters_ch04_source_qwen3_32b_fast, references_chapters_ch04_source_qwen3_235b_a22b_thinking, references_chapters_ch04_source_modernbert [EXTRACTED 1.00]
- **Threat propagation across agent layers** — references_chapters_ch12_source_model_layer, references_chapters_ch12_source_orchestration_layer, references_chapters_ch12_source_tool_layer, references_chapters_ch12_source_memory_layer, references_chapters_ch12_source_cross_layer_threat_propagation [EXTRACTED 1.00]
- **Nested correction loops for production agent outputs** — references_chapters_ch05_source_generation_and_orchestration_retry_loops, references_chapters_ch05_source_instructor, references_chapters_ch05_source_pydantic_validation_gate, references_chapters_ch05_source_langgraph_checkpointing, references_chapters_ch05_source_persistence_contracts [EXTRACTED 1.00]
- **Represent, match, validate, and reuse planner decisions** — references_chapters_ch11_source_factstore, references_chapters_ch11_source_worldview, references_chapters_ch11_source_plannercontext, references_chapters_ch11_source_tieredcache, references_chapters_ch11_source_planner_decision_validation [EXTRACTED 1.00]
- **Behavioral evaluation feedback loop** — references_chapters_ch08_source_evaluation_scenario_design, references_chapters_ch08_source_deterministic_rule_checks, references_chapters_ch08_source_llm_as_a_judge_triage, references_chapters_ch08_source_portable_evaluation_traces, references_chapters_ch08_source_subject_matter_expert_review [EXTRACTED 1.00]
- **Reliability controls in one support agent turn** — references_chapters_ch07_source_agentsession, references_chapters_ch07_source_context_pruning, references_chapters_ch07_source_circuit_breaker, references_chapters_ch07_source_checkpointing [EXTRACTED 1.00]
- **Relative evaluation-to-training cycle** — references_chapters_ch03_source_agent_policy, references_chapters_ch03_source_agent_rollout, references_chapters_ch03_source_agent_trajectory, references_chapters_ch03_source_relative_universal_llm_elicited_rewards_ruler, references_chapters_ch03_source_group_normalized_advantage, references_chapters_ch03_source_rllm_trainer [EXTRACTED 1.00]
- **Staged tree-of-thoughts workflow** — references_chapters_ch02_source_tot_candidate_generation, references_chapters_ch02_source_tot_branch_pruning, references_chapters_ch02_source_tot_execution_stages [EXTRACTED 1.00]
- **State machine transition contract** — references_chapters_ch01_source_agent_runtime_state, references_chapters_ch01_source_transition_event, references_chapters_ch01_source_transition_guard, references_chapters_ch01_source_transition_action, references_chapters_ch01_source_termination_condition [EXTRACTED 1.00]
- **Production evidence to release regression workflow** — references_chapters_ch09_source_representative_trace_selection, references_chapters_ch09_source_deterministic_trace_checks, references_chapters_ch09_source_llm_based_trace_checks, references_chapters_ch09_source_critical_failure_regression_case, references_chapters_ch09_source_benchmark_replay_and_rescoring, references_chapters_ch09_source_versioned_benchmark_snapshot [EXTRACTED 1.00]

## Communities (28 total, 10 thin omitted)

### Community 0 - "Custom Benchmarks"
Cohesion: 0.05
Nodes (16): Langfuse, LangSmith, OpenTelemetry, RTTurn, AgentVista, AgentVista: Evaluating Multimodal Agents in Ultra-Challenging Realistic Visual Scenarios, BetterBench: Assessing AI Benchmarks, Uncovering Issues, and Establishing Best Practices, Customized and Advanced Evaluation of Agentic Systems (+8 more)

### Community 1 - "Model Architecture"
Cohesion: 0.05
Nodes (16): BERT, BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding, Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer, GPT-4.1, LoRA: Low-Rank Adaptation of Large Language Models, Models Behind the Agents: Capabilities and Optimization, ModernBERT, NeoBERT (+8 more)

### Community 2 - "Execution Governance"
Cohesion: 0.06
Nodes (12): Agent2Agent Protocol, Anthropic Code Execution with MCP, Anthropic Programmatic Tool Calling, ch06_langgraph_E2B.ipynb, Daytona, E2B, FastAPI, Hugging Face smolagents (+4 more)

### Community 3 - "Reasoning and Learning"
Cohesion: 0.09
Nodes (6): 24-game solver–judge example, Chapter 3. Advanced Planning, Reasoning, and Scalable Execution, DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models, Examples 3-1 to 3-4. RULER poem ranking, Examples 3-5 to 3-13. ART countdown training, Group Sequence Policy Optimization

### Community 4 - "Tool Contracts"
Cohesion: 0.09
Nodes (10): ART, ch05_mcp_langgraph.ipynb, ch05_pydantic_agent_consistency.ipynb, Docker MCP, FastMCP, From Prototypes to Production: Contracts, Tools, and Reliable Execution, MCP File Manager Example, OmegaConf (+2 more)

### Community 5 - "Production Operations"
Cohesion: 0.07
Nodes (8): Deploying Agents in Real Products, Efficient Memory Management for Large Language Model Serving with PagedAttention, SGLang, SupportTicket, Text Generation Inference, Triage Consistency Matrix, vLLM, Foundational Evaluation and Operational Observation of Agentic Systems

### Community 6 - "Defensive Threat Modeling"
Cohesion: 0.10
Nodes (19): Adversarial and Security Risks, Agent Alignment Checks, Agent-Specific Failure Modes, ch12_LlamaFirewall.ipynb, CodeShield, Infrastructure Layer, LlamaFirewall, LlamaFirewall: An Open Source Guardrail System for Building Secure AI Agents (+11 more)

### Community 7 - "Agent Evaluation"
Cohesion: 0.07
Nodes (16): Agent Goal Hijacking, Agent Identity and Privilege Abuse, Agentic Supply Chain Compromise, Cascading Agent Failures, DeepTeam, Human-Agent Trust Exploitation, Insecure Inter-Agent Communication, Memory and Context Poisoning (+8 more)

### Community 8 - "Memory and Persistence"
Cohesion: 0.10
Nodes (8): Agent Memory: How Persistence Turns Agents into Evolving Systems, ch10_agent_memory_langgraph.ipynb, From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents, Long-Term Memory Store, MPBench, Thread ID, Unified Memory Agent, UserMemoryService

### Community 9 - "Model Architecture 2"
Cohesion: 0.10
Nodes (4): Qwen2.5-7B-Instruct-1M, vLLM, Deep Agents Content-Writing Example, OpenRouter

### Community 10 - "Serving Efficiency"
Cohesion: 0.14
Nodes (4): AgenticCache: Cache-Driven Asynchronous Planning for Embodied AI Agents, ch11_memoizing_swarm_research_engine.ipynb, From Compute to Cost: Designing Efficient Agentic Systems, SemanticALLI: Caching Reasoning, Not Just Responses, in Agentic Systems

### Community 11 - "Serving Efficiency 2"
Cohesion: 0.12
Nodes (10): Autoregressive Sampling, FlashAttention-2, FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning, FlashAttention-3, FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision, FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling, FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness, Hugging Face Model Configuration (+2 more)

### Community 14 - "Defensive Threat Modeling 2"
Cohesion: 0.15
Nodes (8): AdvancedPromptSecurityScanner, Allow, Review, or Block, Audit-Only Scanning, CyberSecEval, LLM Semantic Judge, OWASP Top 10 for Agentic Applications, Scanner Outcomes Across Trust Contexts, TrustContext

### Community 16 - "Serving Efficiency 3"
Cohesion: 0.18
Nodes (7): Exact Cache Key, FactStore, Normalized Cache Key, PlannerContext, SwarmPlanner, TieredCache, WorldView

### Community 17 - "Agent Patterns"
Cohesion: 0.24
Nodes (3): Example 1-4. Stateless single run with tool loop, Example 2-12. Zurich weather ReAct graph, ReAct: Synergizing Reasoning and Acting in Language Models

### Community 18 - "State Machines 2"
Cohesion: 0.22
Nodes (3): Chain-of-Thought Prompting Elicits Reasoning in Large Language Models, The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search, Tree of Thoughts: Deliberate Problem Solving with Large Language Models

### Community 19 - "State Machines 3"
Cohesion: 0.31
Nodes (5): add_messages, Example 1-5. Build a minimal LangGraph with state, nodes, and routing, Examples 1-10 to 1-13. NYC weather and thread snapshots, MemorySaver, ToolNode

### Community 21 - "Memory and Persistence 2"
Cohesion: 0.31
Nodes (4): Nested Billing Specialist, Per-Invocation Persistence, Per-Thread Persistence, Stateless Execution

## Knowledge Gaps
- **94 isolated node(s):** `MemorySaver`, `The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search`, `Tree of Thoughts: Deliberate Problem Solving with Large Language Models`, `ReAct: Synergizing Reasoning and Acting in Language Models`, `Examples 3-1 to 3-4. RULER poem ranking` (+89 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 190 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Layered Defenses Across the Lifecycle` connect `Defensive Threat Modeling` to `Execution Governance`?**
  _High betweenness centrality (0.498) - this node is a cross-community bridge._
- **What connects `MemorySaver`, `The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search`, `Tree of Thoughts: Deliberate Problem Solving with Large Language Models` to the rest of the system?**
  _94 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Custom Benchmarks` be split into smaller, more focused modules?**
  _Cohesion score 0.04698581560283688 - nodes in this community are weakly interconnected._
- **Why does `Cumulative Execution Isolation Layers` connect `Execution Governance` to `Defensive Threat Modeling`?**
  _High betweenness centrality (0.487) - this node is a cross-community bridge._
- **Should `Model Architecture` be split into smaller, more focused modules?**
  _Cohesion score 0.05179704016913319 - nodes in this community are weakly interconnected._
- **Why does `Threat Modeling for AI Agents` connect `Defensive Threat Modeling` to `Memory and Persistence`, `Serving Efficiency`?**
  _High betweenness centrality (0.486) - this node is a cross-community bridge._
- **Should `Execution Governance` be split into smaller, more focused modules?**
  _Cohesion score 0.06387921022067364 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 608 of 608 lines reviewed.
- ch02-source.md: 954 of 954 lines reviewed.
- ch03-source.md: 862 of 862 lines reviewed.
- ch04-source.md: 570 of 570 lines reviewed.
- ch05-source.md: 718 of 718 lines reviewed.
- ch06-source.md: 592 of 592 lines reviewed.
- ch07-source.md: 853 of 853 lines reviewed.
- ch08-source.md: 581 of 581 lines reviewed.
- ch09-source.md: 615 of 615 lines reviewed.
- ch10-source.md: 880 of 880 lines reviewed.
- ch11-source.md: 690 of 690 lines reviewed.
- ch12-source.md: 646 of 646 lines reviewed.
