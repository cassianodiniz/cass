# From Compute to Cost: Designing Efficient Agentic Systems

<!-- PDF_PAGE: 421 -->

# PDF p. 421

## Chapter 11. From Compute to Cost: Designing Efficient Agentic Systems

About 40% of agentic AI projects may be canceled over the next few years. Not because the models aren't good enough, but because the systems become too expensive to run or never translate into real business value. Estimates from firms like Gartner already point in that direction. You learned throughout the book that agents operate through iterative reasoning, tool calls, and multi-step coordination. While this is their great strength, it's also their biggest weakness. Every additional step adds latency and cost. What looks trivial in a single interaction becomes a serious problem once the system runs at scale. To understand how this compounds, consider your weakest agent relying on retries to get things right. If that agent has a success rate of 60%, but you want to push it to near certainty, you need multiple retries. The following calculation assumes that each retry is an independent event. As you've seen in 'Instructor: Thinking at the Failure Level, Not the Tooling Level', frameworks like Instructor or LangGraph can condition each attempt on prior failures and improve the odds. However, that improvement is the result of explicit feedback loops and additional context, and still costs more tokens per step:

p = 0.60 1 p = 0.40 n = 5 p * = 1 - (1 - 0.60) 5 = 1 - (0.40) 5 = 1 - 0.01024 = 0.98976

<!-- PDF_PAGE: 422 -->

# PDF p. 422

This is where many systems break. Not in accuracy, but in economics. Because for a 99% success rate, it requires a 5x increase in your token cost budget. This is why cost isn't something you optimize later. It's a system constraint from the very beginning, and if you don't design for it, your system won't hold in production.

This chapter focuses on exactly that. It helps you build intuition for the main cost drivers of agentic systems: multi-step amplification, prompt caching, attention kernels, deployment topology, and output memoization. If you've tried to estimate this for a real system, you know how quickly it becomes intractable once you move beyond single-call assumptions. That's why you'll learn, in the following sections, how to break down cost at the level of reasoning steps and tool calls, and how to control it through caching and system design.

At the end of this chapter, you'll understand why hybrid attention is important for managing a growing KV cache, and why investing in more capable GPUs to leverage newer FlashAttention variants can reduce overall system cost despite higher upfront compute. You'll also revisit classic computer science techniques such as memoization of intermediate results and extend them into system-level decisions that hold under real workloads.

## Why Infrastructure Matters for Agentic Systems

If you've ever optimized matrix multiplication or parallelized a loop with OpenMP or AVX, you know the real constraint isn't compute, it's memory movement. It's a lesson you usually learn the hard way. The same applies when you start writing CUDA kernels or fusing operations. You're not fighting FLOPS; you're fighting bandwidth and cache locality. In agentic systems, these constraints show up differently. Your memory bandwidth becomes the context window, and your latency becomes the response time of your managed APIs or serverless GPUs.

<!-- PDF_PAGE: 423 -->

# PDF p. 423

## Calculating the Memory Footprint for a Specific Model

Managed APIs are excellent when you want to move fast, avoid infrastructure management, and use strong models for reasoning-heavy or variable workloads. But in iterative agent loops, token costs can turn into death by a thousand cuts. Even if you aren't constrained by compliance or data sovereignty, you'll eventually face the question of deploying your own models, either because of growing user demand, recurring inference costs, or because you want to leverage reinforcement learning loops to adapt the model more closely to your application and user behavior.

## PRICES WON'T BE 100% ACCURATE

The prices and estimates in this and the following sections won't be 100% accurate. These sections aim to provide you with an estimate of the costs you might pay for your agent system. Always monitor your token consumption with a tracing platform in addition to monitoring your managed API or GPU spending.

When you face that question, you typically choose between hyperscalers and neoclouds. Hyperscalers optimize for convenience and integration. Neoclouds optimize for raw GPU access and cost efficiency. Once your agent loops become token-heavy and repetitive, that trade-off starts to matter:

## Hyperscalers

Focus on managed infrastructure, tight ecosystem integration, and operational simplicity. You can deploy and optimize models with full control over memory, caching, and scaling, while seamlessly connecting services such as serverless compute, storage, vector databases, and GPU workloads within the same environment. This reduces operational friction and simplifies system design, but comes at a higher cost due to pricing layers, managed services, and cross-service data movement.

## Neoclouds

<!-- PDF_PAGE: 424 -->

# PDF p. 424

Focus on direct GPU access, flexible deployment, and cost efficiency. You operate closer to the hardware, often with better price performance for sustained workloads and full control over memory footprint, batching, and attention optimizations. The trade-off is that you must design and maintain the surrounding infrastructure yourself, including networking, storage integration, and service orchestration.

## MOVING DATA

In agentic loops, moving data between a neocloud GPU and a hyperscale vector database sometimes costs more than the inference step itself. Each retrieval step introduces network latency, serialization overhead, and potential cross-provider data transfer fees. When this happens repeatedly across multi-step reasoning or tool use, these costs accumulate quickly and can dominate both latency and spend, even if individual model calls are relatively cheap.

From Chapter 4 you know that at the core of modern LLMs lies the transformer architecture, and that you have different architecture types: encoder-decoder, encoder-only, and decoder-only. For the latter, you've seen in 'Decoder-Only Models' that KV cache matters at inference time. In this phase, execution can be understood in two distinct stages: prefill and autoregressive sampling. In the prefill phase, the model processes the input prompt tokens in parallel and populates the KV cache, which represents the model's state within the attention mechanism. No tokens are generated during this phase, but memory usage grows with the length of the input. In the autoregressive sampling phase, the model uses the KV cache to compute attention for the next step and decode the next token. By reusing this state, the model avoids recomputing previous tokens, reducing compute per step while shifting the bottleneck toward memory bandwidth and cache management.

<!-- PDF_PAGE: 425 -->

# PDF p. 425

## DEPLOYMENT SPECTRUM AND REGULATORY CONSTRAINTS

In regulated industries such as finance, healthcare, HR, and legal, data sovereignty requirements often dictate the deployment model, and cost optimization should happen within those constraints. Table 11-1 compares the different tier options.

## Table 11-1. Deployment tiers comparison

|   Tier | Model                                            | Data location              | GPU planning needed?   | R       |
|--------|--------------------------------------------------|----------------------------|------------------------|---------|
|      1 | Fully managed API (OpenAI, Anthropic)            | Provider infrastructure    | No                     | R o re  |
|      2 | Dedicated endpoints (Bedrock, Azure OpenAI)      | Provider, isolated tenancy | No                     | B a c   |
|      3 | Weights-on- your-storage (VPC + private weights) | Your VPC/storage           | Yes (compute sizing)   | D e s c |
|      4 | Fully self- hosted on- prem                      | Your data center           | Yes (full hardware)    | M re g  |

<!-- PDF_PAGE: 426 -->

# PDF p. 426

Tier 3 is often a good choice for regulated industries. You get the best of both worlds:

## Data sovereignty

Weights sit in your private S3/GCS bucket and inference runs in your VPC.

## Operational ease

You avoid the burden of physical hardware management while maintaining compliance.

Tiers 3 and 4 are the scenarios where you must proactively plan your provisioning strategy and hardware selection. In addition, not all agents need to see the same data. In a multi-agent system, different agents can handle varying levels of data sensitivity. A supervisor agent may only route tasks by category, while a retrieval agent queries raw PII (personally identifiable information) or financial records. Because of that, there's no reason to deploy all agents under the same (most restrictive) model or environment. By partitioning the agent graph by data sensitivity, you can minimize the self-hosted GPU footprint by using managed APIs for nonsensitive components, and also fine-tune smaller models for sensitive tasks.

This means that decode performance is often limited more by memory access bandwidth than by raw compute alone. Batching multiple prompts into the KV cache is the standard technique to improve throughput. Once you know the maximum number of KV cache tokens that fit on one or more GPUs, the number of concurrent requests follows. Hybrid attention and MoE change different parts of the inference economics. Hybrid attention changes the memory math because only a subset of layers may carry a traditional KV cache that grows with context. MoE changes the compute math because only a fraction of the total parameters is activated for each token. You should therefore account for both effects explicitly rather than estimating cost from total parameter count alone.

<!-- PDF_PAGE: 427 -->

# PDF p. 427

This means that decode performance is often limited more by memory access bandwidth than by raw compute alone. Batching multiple prompts into the KV cache is the standard technique to improve throughput. Once you know the maximum number of KV cache tokens that fit on one or more GPUs, the number of concurrent requests follows. Hybrid attention and MoE change different parts of the inference economics. Hybrid attention changes the memory math because only a subset of layers may carry a traditional KV cache that grows with context. MoE changes the compute math because only a fraction of the total parameters is activated for each token. You should therefore account for both effects explicitly rather than estimating cost from total parameter count alone.

| MODEL CONFIG INSPECTOR                                                                                                                                                                                                                                                                                                                                                       |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| You can retrieve the model config via Hugging Face to estimate the hardware requirements. Many multimodal/conditional generation configs store the actual LLM config inside text_config . For plain-text models, the fields are already top-level. You'll find a notebook called ch11_get_model_config.ipynb in the book's repo to retrieve this architecture configuration. |

Rather than hard-coding these calculations into the text, the accompanying notebook ( ch11\_memory\_footprint\_throughput\_and\_GPU\_requireme nts.ipynb ) implements an architecture-aware estimator that accounts for total parameters, active parameters, KV cache growth, concurrency, and GPU memory constraints across different hardware profiles. vLLM also provides a capacity calculator in a Colab Notebook. These calculations make one thing clear: once you move beyond small workloads, performance is no longer dictated by raw compute alone, but by how efficiently you move and reuse data. This is exactly where architectural optimizations come into play.

## FlashAttention: Designing for Asymmetric Hardware Scaling

FlashAttention 1 restructures how attention is computed to minimize memory movement. Instead of materializing the full N × N attention matrix in high-bandwidth memory, it processes the computation in tiles, streaming tiles of Q , K , and V through on-chip memory. This avoids storing large intermediate results and keeps data close to the compute units, turning attention from a memory-bound operation into a pipeline that keeps compute and memory in balance.

<!-- PDF_PAGE: 428 -->

# PDF p. 428

Figures 11-1 and 11-2 contrast how attention is computed in a naive implementation versus a tiled, IO-aware approach like FlashAttention, respectively. The underlying math is identical in both cases. What changes is how intermediate results are materialized and how data moves through the hardware. In the naive approach, the full N × N attention matrix is constructed in high-bandwidth memory. FlashAttention avoids this by computing attention in tiles, streaming data through on-chip memory and never materializing the full matrix. Figures 11-1 and 11-2 contrast how attention is computed in a naive



Figure 11-1. Naive attention computation. The full QK T matrix is materialized in high-bandwidth memory (HBM), followed by softmax and multiplication with V . Memory traffic scales with N 2 , making the operation bandwidth-bound at long context lengths.



Figure 11-2. FlashAttention (tiled attention). Attention is computed in tiles that are streamed through on-chip memory (SRAM). Intermediate results are accumulated online, avoiding materialization of the full N × N matrix and significantly reducing memory movement.



Later versions 2 , 3 , 4 extend this idea further by reducing nonmatrix operations and improving how work is distributed across GPU resources. The key point is that these optimizations aren't static. They evolve with the hardware, targeting the dominant bottlenecks of each hardware generation. On newer architectures, this imbalance becomes more pronounced. Compute throughput increases significantly, while resources like shared memory bandwidth and exponential units remain comparatively constrained. As a result, attention is no longer limited by matrix multiplication speed, but by how efficiently you handle these secondary operations. If you run attention naively on modern GPUs, you're paying for compute that you can't fully utilize. The Tensor Cores sit idle while the system waits on memory or exponential operations. Optimized kernels are what unlock that compute. Without them, a more powerful accelerator doesn't translate into proportional performance gains. As the imbalance between compute and other resources increases, the kernel design changes to compensate for exactly those bottlenecks. This is why hardware choice and kernel optimization can't be separated. The uncomfortable truth is that without the right kernel, a faster GPU doesn't make your system faster. It just makes it more expensive.

### Visual content transcribed from the original PDF

Conventional attention materializes the full QKᵀ matrix in HBM, applies softmax, then multiplies by V. The tiled design loads Q/K/V tiles into SRAM, computes attention with online softmax and accumulates the output before advancing.

[Original figure 1 from PDF p. 428 no Drive](https://drive.google.com/file/d/11Ig2VoVY8UYtmq4ZpE_1ksuYoD3KSmQk/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0428-figure-1.png` · [Original figure 2 from PDF p. 428 no Drive](https://drive.google.com/file/d/1w-W93f2yY8q5iE9YscV7DTiN8ZZpFByg/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0428-figure-2.png`

<!-- PDF_PAGE: 429 -->

# PDF p. 429

Later versions 2 , 3 , 4 extend this idea further by reducing nonmatrix operations and improving how work is distributed across GPU resources. The key point is that these optimizations aren't static. They evolve with the hardware, targeting the dominant bottlenecks of each hardware generation. On newer architectures, this imbalance becomes more pronounced. Compute throughput increases significantly, while resources like shared memory bandwidth and exponential units remain comparatively constrained. As a result, attention is no longer limited by matrix multiplication speed, but by how efficiently you handle these secondary operations. If you run attention naively on modern GPUs, you're paying for compute that you can't fully utilize. The Tensor Cores sit idle while the system waits on memory or exponential operations. Optimized kernels are what unlock that compute. Without them, a more powerful accelerator doesn't translate into proportional performance gains. As the imbalance between compute and other resources increases, the kernel design changes to compensate for exactly those bottlenecks. This is why hardware choice and kernel optimization can't be separated. The uncomfortable truth is that without the right kernel, a faster GPU doesn't make your system faster. It just makes it more expensive.

<!-- PDF_PAGE: 430 -->

# PDF p. 430

## THE IMPORTANCE OF FLASHATTENTION-4 IN DEEP RESEARCH LOOPS

When your agent ingests thousands of pages of documentation or analyzes a massive codebase, you aren't just processing tokens, you're managing the KV cache. In a naive implementation, the memory required for the KV cache scales linearly with the context length L , but the latency and energy cost of moving that memory across the chip can become the dominant bottleneck. At the 1M+ token mark, the KV cache isn't just large, it can force the GPU's high-performance Tensor Cores to wait on memory movement rather than spend most of their time on matrix computation. On NVIDIA Blackwell GPUs such as the B200, FlashAttention-4, the fourth generation of the FlashAttention kernel family, introduces asymmetric tiling. This allows the system to:

- Use the SFU, or special function unit, for nonmatrix operations such as softmax and exponentials in parallel with the main matrix computation.
- Reduce HBM, or high-bandwidth memory, traffic by keeping key and value blocks closer to the compute units for longer.

The economic point is that long-context agents are often limited by memory movement, not raw FLOPS. Optimized attention kernels such as FlashAttention-4 can therefore improve effective utilization substantially, but the exact gain depends on model architecture, batch size, sequence length, precision, runtime, and hardware configuration.

However, a more capable architecture paired with optimized attention can reduce total system cost, even if its hourly price is higher. Table 11-2 provides a mapping of FlashAttention versions to GPU architectures.

<!-- PDF_PAGE: 431 -->

# PDF p. 431

Table 11-2. FlashAttention comparison

| Version           | Hardware focus      | Bottleneck addressed              | Practical impact              |
|-------------------|---------------------|-----------------------------------|-------------------------------|
| FlashAttention- 1 | Pre-Hopper (A100)   | HBM memory traffic                | Enables long context          |
| FlashAttention- 2 | A100 / early Hopper | Non-matmul ops, work partitioning | Better utilization            |
| FlashAttention- 3 | H100/H200           | Asynchrony, warp specialization   | Higher throughput             |
| FlashAttention- 4 | Blackwell (B200)    | SFU + memory bottlenecks          | Required for full utilization |

In long-running, multi-step agent systems, this inefficiency compounds. Every step processes long contexts, and every inefficiency is multiplied across iterations.

## Agentic Cost Multiplier: Why Single-Call Estimates Aren't Enough

The agentic cost multiplier describes how a single user request expands into multiple model calls, tool calls, retrieval steps, guardrail checks, reflection passes, and final synthesis steps. In a nonagentic application, one request may correspond to one model invocation. In an agentic system, one request often unfolds into a conditional workflow where each step adds tokens, latency, and infrastructure cost.

<!-- PDF_PAGE: 432 -->

# PDF p. 432

Prompt caching reduces one part of this multiplier by avoiding repeated processing of shared prefixes such as the system prompt, tool definitions, and few-shot examples. However, it does not remove the multiplier itself. Your agent still has to route, retrieve, reason, reflect, call tools, run guardrails, or synthesize outputs whenever the workflow requires those steps. If each step repeats a 5,000-token shared prefix, a single user query doesn't cost you 500 tokens. It can easily cost you 30,000 prefix tokens before you even account for the actual generation. The following figures use simplified, illustrative cost models to make the multiplier effect visible. The exact numbers will vary by model, provider, caching policy, latency budget, and infrastructure setup, but the pattern is the important point: agentic workflows amplify cost through repeated conditional calls, shared prefixes, and deployment choices. Figure 11-3 illustrates how token usage is affected by the chosen architecture.

Figure 11-3. Estimated token usage multiplier by architecture.



Because different steps in an agentic workflow have different cost curves, the most efficient systems are rarely all on managed APIs or fully on selfhosted GPUs. In addition, a single user request doesn't translate to a single model call. Instead, each step in the agentic workflow is conditionally executed based on the current state of the system. Table 11-3 illustrates this.

### Visual content transcribed from the original PDF

Relative tokens versus single shot: Single shot 1.00×; Supervisor multi-agent 3.14×; ReAct 3.30×. The comparison is the illustrative architecture estimate in Figure 11-3.

[Original figure 1 from PDF p. 432 no Drive](https://drive.google.com/file/d/1r4SuW8BExMeub3YASSvYtSg1N1nDtO7E/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0432-figure-1.png`

<!-- PDF_PAGE: 433 -->

# PDF p. 433

Because different steps in an agentic workflow have different cost curves, the most efficient systems are rarely all on managed APIs or fully on selfhosted GPUs. In addition, a single user request doesn't translate to a single model call. Instead, each step in the agentic workflow is conditionally executed based on the current state of the system. Table 11-3 illustrates this.

## Table 11-3. Expected LLM calls per request by step

| Step       | Trigger condition   | Calls when triggered   |   Expected calls per request |
|------------|---------------------|------------------------|------------------------------|
| Router     | 100%                | 1                      |                          1.0 |
| Retrieval  | 80% (memoized 25%)  | 1                      |                          0.6 |
| Reasoning  | 70%                 | 1                      |                          0.7 |
| Reflection | 25%                 | 2                      |                          0.5 |
| Guardrails | 100%                | 2 total                |                          2.0 |

The trigger condition defines how often a step is executed. For example, routing and guardrails run on every request, while retrieval and reasoning are only triggered when needed. Reflection is even more selective, acting as a fallback for difficult cases. The calls when triggered define how many model invocations happen once a step is active. Most steps involve a single call, but reflection often performs multiple passes, such as critique and revision, which increases its cost disproportionately. The key column in Table 11-3 is the expected calls per request. This is the average number of times a step contributes to the total cost across many requests. It's computed from the execution probability, multiplied by the number of calls when the step is triggered, and then adjusted for optimizations such as memoization.

<!-- PDF_PAGE: 434 -->

# PDF p. 434

This is why retrieval contributes 0.6 calls per request instead of 0.8. While it is triggered 80% of the time, 25% of those cases are served from cache, eliminating the need for a model call. This distinction matters because production cost is driven less by worst-case execution than by expected workload over time. When you sum these expected calls across all steps, you get the multiplier of your system. Table 11-3 showed that a single request expands into multiple expected model calls across routing, retrieval, reasoning, reflection, and guardrails. Once those expected calls are scaled to production traffic, the deployment topology begins to dominate the cost curve. Figure 11-4 applies the same illustrative workflow assumptions to three deployment policies: fully selfhosted, hybrid, and mostly API-based. The chart is not meant to predict a universal break-even point. Instead, it shows why deployment topology can change the cost curve once agentic call multipliers are scaled to production traffic.



Figure 11-4. Topology breakeven for the same agentic workflow under three deployment policies. Self-hosted and hybrid costs rise in steps because GPUs are provisioned discretely, while API-heavy deployment scales more continuously with request volume.

The self-hosted and hybrid curves rise in steps because capacity is provisioned in discrete GPU units. In contrast, the API-heavy curve grows more smoothly because token billing scales more continuously with usage. This is why single-call estimates are misleading. Cost is shaped not only by how many calls your workflow makes, but also by how those calls are distributed across infrastructure that scales in fundamentally different ways. You already know how to eliminate redundant memory movement from 'FlashAttention: Designing for Asymmetric Hardware Scaling'. You have also seen that multi-step reasoning multiplies serving cost compared to a single-shot model. At this point, faster execution is no longer the main lever. The dominant lever is eliminating repeated decisions altogether.

### Visual content transcribed from the original PDF

Log-scale cost-versus-volume graph: horizontal axis monthly requests (1K to 10M), vertical axis total monthly cost in USD. Curves compare full self-hosted, hybrid (sensitive self-hosted/frontier API), and full OpenRouter plus self-hosted ModernBERT. Read precise assumptions from the surrounding table and prose.

[Original figure 1 from PDF p. 434 no Drive](https://drive.google.com/file/d/1STLQkmNLPUu-7fL8OzJnWrNyBW8Woppq/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0434-figure-1.png`

<!-- PDF_PAGE: 435 -->

# PDF p. 435

The self-hosted and hybrid curves rise in steps because capacity is provisioned in discrete GPU units. In contrast, the API-heavy curve grows more smoothly because token billing scales more continuously with usage. This is why single-call estimates are misleading. Cost is shaped not only by how many calls your workflow makes, but also by how those calls are distributed across infrastructure that scales in fundamentally different ways. You already know how to eliminate redundant memory movement from 'FlashAttention: Designing for Asymmetric Hardware Scaling'. You have also seen that multi-step reasoning multiplies serving cost compared to a single-shot model. At this point, faster execution is no longer the main lever. The dominant lever is eliminating repeated decisions altogether.

## Memoizing Agentic State Transitions: Progress-Aware Synthesis

Memoization is a technique where the results of previous computations are stored and reused, so the same work doesn't need to be performed again. It's commonly used in recursive or repeated computations to avoid redundant processing and improve efficiency. In the context of agentic systems, you can extend this idea from caching intermediate values to caching planner decisions. Instead of remembering only intermediate results, your agent records how it acted given a specific state. This allows your system to reuse that decision whenever the same or an equivalent factdefined state is encountered again. This turns repeated reasoning into decision retrieval, reducing your system's planner calls, lowering latency and cost, and improving behavioral consistency across your agents. Figure 11-5 illustrates this concept at a high level.

Yes



Figure 11-5. High-level control flow for memoized planner decisions in a progress-aware agent swarm. Previously computed planner decisions can be reused when the same or an equivalent factdefined state is encountered, replacing repeated thinking modes with direct retrieval.

### Visual content transcribed from the original PDF

A cached decision maps state S to X for constant-time reuse. On a miss, the LLM reasons to infer X, then stores the mapping S → X.

[Original figure 1 from PDF p. 435 no Drive](https://drive.google.com/file/d/1c7TpyHhKqwFmH5TIoEv_UKVw_5TURB_L/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0435-figure-1.png`

<!-- PDF_PAGE: 436 -->

# PDF p. 436

By treating the agent's decision making as a function of its gathered facts, you can apply classic memoization to collapse the cost of redundant reasoning. This is especially useful for swarms and deep research approaches.

## RELATED WORK ON AGENT CACHING

SemanticALLI 5 studies pipeline-aware caching of intermediate reasoning states in agentic workflows, focusing on repeated intermediate artifacts rather than only final responses.

AgenticCache 6 explores asynchronous plan-locality optimization, where similar agent states can reuse cached planning decisions instead of invoking the LLM for every planning step.

To make this more explicit, let's revisit state machines from 'Finite State Machines'. What you're doing now is viewing your system as a state machine over facts, meaning your agent's current state is simply the set of facts it has gathered so far:



$$
S_t\subseteq F
$$



Here, F is the global fact space, and St is your agent's current subset of known facts at step t . Your planner is then a function that maps this state to the next action:



$$
\pi_{\mathrm{LLM}}(S_t)\to a_{t+1}
$$



Simply put, without memoization, given the current facts St , your planner πLLM ( St ) selects the next action at +1 , typically by calling an LLM, this function is evaluated every time. With memoization, you introduce a lookup layer over a canonical representation of the state:



$$
\operatorname{Decision}(S)=\begin{cases}M[H(S)]&\text{if the state has been seen before},\\\pi_{\mathrm{LLM}}(S)&\text{otherwise}.\end{cases}
$$

<!-- PDF_PAGE: 437 -->

# PDF p. 437

Now, H ( S ) is a stable representation of the state (for example, a normalized or hashed version of your facts), and M is your cache of previously observed state-action mappings. In other words, instead of recomputing the next action, your system can directly retrieve it. This is where the efficiency gain comes from. A planner call scales with the size of the context and the model, while a cache lookup is constant time. You're strict. Your system can relax this by treating semantically similar states as equivalent. If the current state is 'close enough' to a previously seen one, it

replacing repeated reasoning with retrieval. However, exact matches are too can reuse the same decision: d ( S current , S cached) ≥ τ ⇒reuse a cached Here, d (⋅) measures similarity between states (for example, via embeddings), and τ is your similarity threshold. This effectively collapses nearby regions of the state space, preventing your agents from rereasoning through the same problem in slightly different forms.

## CODE EXAMPLE SCOPE

The following snippets focus only on the core mechanics. Helper functions and utilities are omitted for clarity. The full implementation is available in the book's repository in the notebook named ch11\_mem⁠ oiz⁠ ing\_swa⁠ rm\_res⁠ earch\_ eng⁠ ine.ipy⁠ nb . The code is designed to illustrate the core concept, not to serve as a drop-in production system, and will require adaptation to be stable in your specific application.

While the implementation is straightforward, applying it correctly requires careful handling of state representation, equivalence, and reuse. The code examples are organized around these three concerns: Examples 11-1 through 11-3 define the state representation, Examples 11-4 through 11-5 define how equivalent states are encoded for cache matching, and Examples 11-6 through 11-10 define when a cached decision can safely be reused. Together, these examples make the constraints explicit so the optimization remains both effective and safe.

<!-- PDF_PAGE: 438 -->

# PDF p. 438

Example 11-1 acts as a shared blackboard with per-key history, where each write is classified as added , reinforced , conflict , or duplicate . Only the first three advance the internal version counter, marking meaningful state transitions. These version changes define when the planner should reconsider its decision, rather than reacting to every write indiscriminately.

## Example 11-1. Create FactStore class

```
class FactStore : def __init__(self): self._history: dict[str, list[Fact]] = {} self._version: int = 0 self.stats = {"added": 0, "reinforced": 0, "conflict": 0, "duplicate": 0} def add(self, fact: Fact) -> str: ck = fact.canonical_key() if ck not in self._history: self._history[ck] = [fact] self._version += 1 self.stats["added"] += 1 return "added" history = self._history[ck] new_val = fact.canonical_value() existing_pairs = {(f.canonical_value(), f.source) for f in history} if (new_val, fact.source) in existing_pairs: self.stats["duplicate"] += 1 return "duplicate" history.append(fact) existing_vals = {f.canonical_value() for f in history[:-1]} if new_val in existing_vals: self._version += 1 self.stats["reinforced"] += 1 return "reinforced" self._version += 1 self.stats["conflict"] += 1 return "conflict" def add_many(self, facts: list[Fact]) -> dict[str, int]: counts = {"added": 0, "reinforced": 0, "conflict": 0, "duplicate": 0} for f in facts: counts[self.add(f)] += 1
```

<!-- PDF_PAGE: 439 -->

# PDF p. 439

## return counts

@staticmethod def \_current\_for(history: list[Fact]) -&gt; Fact: # Policy: freshest timestamp wins, tiebreak by confidence. return max(history, key= lambda f: (f.timestamp, f.confidence))

# Rest of methods omitted for brevity

- Initializes the shared blackboard that stores facts grouped by canonical key and tracks a version counter representing state changes
- Normalizes the fact key so semantically equivalent observations map to the same state dimension
- Increments the version only when a new key is introduced, marking a true expansion of the known state
- Uses a canonical value representation to compare facts independent of formatting differences
- Detects pure duplicates, which introduce no new information and therefore don't trigger a state change
- Marks reinforcement when the same value is observed from another source, increasing evidence without altering the state itself
- Detects conflicting values for the same key, explicitly capturing disagreement in the world model and triggering a state update
- Batches updates so tool outputs can be integrated as a single step while still preserving per-fact semantics
- Defines the current state view by selecting the most recent and most confident observation for each key

You'll also need a snapshot of FactStore that captures both the current values and a per-key evidence summary, as shown in Example 11-2. evidence is a tuple of ( cano⁠ nical\_ key , sorted source tuple , distinct value count ). A distinct\_values &gt; 1 indicates that the store has observed conflicting values for that key, meaning the current world state is not internally consistent.

<!-- PDF_PAGE: 440 -->

# PDF p. 440

You'll also need a snapshot of FactStore that captures both the current values and a per-key evidence summary, as shown in Example 11-2. evidence is a tuple of ( cano⁠ nical\_ key , sorted source tuple , distinct value count ). A distinct\_values &gt; 1 indicates that the store has observed conflicting values for that key, meaning the current world state is not internally consistent.

## Example 11-2. Create WorldView class

```
@dataclass(frozen= True ) class WorldView : current: frozenset[Fact] evidence: tuple[tuple[str, tuple[str, ...], int], ...] @classmethod def from_history(cls, history: dict[str, list[Fact]]) -> "WorldView": current, evidence = [], [] for ck in sorted(history): h = history[ck] current.append(max(h, key= lambda f: (f.timestamp, f.confidence))) sources = tuple(sorted({f.source for f in h})) n_distinct = len({f.canonical_value() for f in h}) evidence.append((ck, sources, n_distinct)) return cls(frozenset(current), tuple(evidence)) @classmethod def from_facts(cls, facts: frozenset[Fact]) -> "WorldView": groups: dict[str, list[Fact]] = {} for f in facts: groups.setdefault(f.canonical_key(), []).append(f)
```











```
return cls.from_history(groups) Freezes the structure so the state is immutable and safely hashable Holds the current 'best' fact per key as an order-independent set Stores per-key evidence (key, sources, number of distinct values) Builds a snapshot from the full fact history Ensures deterministic ordering for stable state construction Selects the current value using timestamp and confidence
```



- Tracks which sources contributed evidence for this key

<!-- PDF_PAGE: 441 -->

# PDF p. 441

- Counts distinct values to detect disagreements
- Encodes evidence into a compact, comparable structure
- Converts to immutable types for hashing and cache use
- Convenience constructor when only a flat fact set is available
- Groups facts by canonical key to reconstruct per-key history
- Reuses the same logic to ensure consistent state construction

Because current is represented as a frozenset[Fact] , the state becomes hashable and order-independent. This gives you a stable representation of the agent's state that can be used directly as a cache key or input to a hashing function H ( S ) .

Example 11-3 defines the full conditioning context for the planner and, therefore, for the cache key. The key must cover all four components. If you only key on ( task, facts ), a cached DONE decision made under staletool pressure can be replayed in a different context where no tools are actually stale, effectively bypassing the anti-looping signal. This step is important, because memoization is only safe if the state is fully conditioned.

## Example 11-3. Create PlannerContext class

```
@dataclass(frozen= True ) class PlannerContext : task: str view: WorldView tools_available: tuple[str, ...] stale_tools: tuple[str, ...] @classmethod def make(cls, task: str, view: WorldView, tools_available: list[str], stale_tools: list[str] | None ) -> "PlannerContext": return cls( task=task, view=view, tools_available=tuple(sorted(tools_available)),
```

<!-- PDF_PAGE: 442 -->

# PDF p. 442

stale\_tools=tuple(sorted(stale\_tools or ())),

)



- Immutable so the full context can be safely used for hashing and caching.

0















- The task defines the objective the planner is optimizing for.
- The current world state, including facts and evidence summary.
- The set of tools the planner is allowed to choose from.
- Tracks tools that recently produced no new information, shaping planner behavior.
- Factory method to enforce consistent construction of the context.
- Sorting ensures a stable, order-independent representation for hashing.
- Normalizes missing values to an empty tuple for deterministic keys.

To make memoization practical, you need a cache that can reuse planner decisions across different levels of strictness. Instead of relying on a single key, the cache operates in three tiers: exact matching, normalized matching, and semantic similarity. All three are derived from the full PlannerContext , ensuring that reuse only happens when the planner is conditioned on an equivalent state. Example 11-4 defines how planner decisions are stored. Each entry keeps multiple representations of the same state, allowing reuse across exact, normalized, and semantic matches while preserving the full planner conditioning context.

## Example 11-4. Create cache entry and cache skeleton



@dataclass class \_CacheEntry : fact\_hash: str normalized\_hash: str full\_vec: np.ndarray fact\_count: int decision: dict[str, Any]

<!-- PDF_PAGE: 443 -->

# PDF p. 443

```
fact_keys: frozenset[str] tools_available: tuple[str, ...] # context guard stale_tools: tuple[str, ...] # context guard class TieredCache : def __init__(self, embeddings: OpenAIEmbeddings, threshold: float = 0.90): self.embeddings = embeddings self.threshold = threshold self._entries: list[_CacheEntry] = [] self.stats = { "exact_hits": 0, "normalized_hits": 0, "semantic_hits": 0, "misses": 0, "comparisons": 0, # entries that were semantically close enough but rejected # because their planner context (tools/stale) didn't match "semantic_context_skips": 0, }
```

- Stores the different state representations needed for exact, normalized, and semantic reuse, together with the cached planner decision
- Initializes the cache with an embedding model and a semantic similarity threshold τ

Example 11-5 constructs the cache keys from the full PlannerContext . It separates strict matching from canonicalized matching, ensuring that equivalent states can still be reused even when their raw representation differs.

```
@staticmethod def _evidence_parts(view: WorldView) -> list[str]: return [f"{ck}|{','.join(srcs)}|{n}" for ck, srcs, n in view.evidence] @staticmethod def _context_parts(ctx: "PlannerContext") -> list[str]: return [
```

Example 11-5. Build exact and normalized cache keys

<!-- PDF_PAGE: 444 -->

# PDF p. 444

```
f"TASK:{ctx.task}", f"TOOLS:{','.join(ctx.tools_available)}", f"STALE:{','.join(ctx.stale_tools)}", ] @staticmethod def _exact_hash(ctx: "PlannerContext") -> str: parts_facts = sorted(f"{f.key}={f.value}" for f in ctx.view.current) raw = "||PCTX||".join([ *TieredCache._context_parts(ctx), "FACTS", *parts_facts, "EV", *TieredCache._evidence_parts(ctx.view), ]) return hashlib.sha256(raw.encode()).hexdigest()[:24] @staticmethod def _normalized_hash(ctx: "PlannerContext") -> str: parts_facts = sorted( f"{f.canonical_key()}={f.canonical_value()}" for f in ctx.view.current ) raw = "||PCTX||".join([ *TieredCache._context_parts(ctx), "FACTS", *parts_facts, "EV", *TieredCache._evidence_parts(ctx.view), ]) return hashlib.sha256(raw.encode()).hexdigest()[:24]
```

- Encodes the evidence summary so the key reflects not only current facts, but also source support and disagreement
- Includes the full planner conditioning context rather than only the task and facts
- Builds the strictest cache key from the raw current fact view
- Builds a more tolerant key from canonicalized facts so equivalent states can still match despite formatting differences

Using the first 24 hex characters of SHA-256 (last code line in Example 115) gives a 96-bit key space, which is more than sufficient for typical cache sizes. In very large-scale or long-lived deployments, however, truncating the digest does slightly increase the theoretical collision risk, so retaining a longer prefix may be preferable when cache correctness is critical.

<!-- PDF_PAGE: 445 -->

# PDF p. 445

Using the first 24 hex characters of SHA-256 (last code line in Example 115) gives a 96-bit key space, which is more than sufficient for typical cache sizes. In very large-scale or long-lived deployments, however, truncating the digest does slightly increase the theoretical collision risk, so retaining a longer prefix may be preferable when cache correctness is critical.

## A HIGH CACHE HIT RATE ISN'T ALWAYS GOOD

If you have 90% hits, but they're all stale hits, your agent is stuck in a logic loop. You're not saving money, you're just failing faster. Track whether cached decisions lead to new state changes, and force a live planner call, alternative tool choice, or DONE decision when repeated cache hits stop producing progress.

Example 11-6 implements the tiered retrieval strategy. It first checks exact and normalized matches, then falls back to semantic similarity, while enforcing strict context guards to prevent unsafe reuse.

Example 11-6. Look up planner decisions across exact, normalized, and semantic tiers

```
@staticmethod def _facts_to_text(ctx: "PlannerContext") -> str: parts = sorted(f.to_text() for f in ctx.view.current) ev_str = "; ".join( f"{ck}: {len(srcs)} source(s)" + (f", {n} distinct values" if n > 1 else "") for ck, srcs, n in ctx.view.evidence ) tools = ",".join(ctx.tools_available) or "none" stale = ",".join(ctx.stale_tools) or "none" return ( f"TASK: {ctx.task} | TOOLS_AVAILABLE: {tools} | " f"STALE_TOOLS: {stale} | FACTS: {' ; '.join(parts)} | EVIDENCE: {ev_str}" ) @staticmethod def _cosine(a: np.ndarray, b: np.ndarray) -> float: d = np.linalg.norm(a) * np.linalg.norm(b) return float(np.dot(a, b) / d) if d > 0 else 0.0 def lookup(self, ctx: "PlannerContext") -> tuple[dict[str, Any] | None , str]: e_hash = self._exact_hash(ctx) n_hash = self._normalized_hash(ctx)
```

<!-- PDF_PAGE: 446 -->

# PDF p. 446

```
for entry in self._entries: if entry.fact_hash == e_hash: return entry.decision, "exact" for entry in self._entries: if entry.normalized_hash == n_hash: return entry.decision, "normalized" query_vec = np.array( self.embeddings.embed_query( self._facts_to_text(ctx)), dtype=np.float32) best_sim, best_idx = -1.0, -1 for i, entry in enumerate(self._entries): if entry.stale_tools != ctx.stale_tools or entry.tools_available != ctx.tools_available: continue sim = self._cosine(query_vec, entry.full_vec) if sim > best_sim: best_sim, best_idx = sim, i if best_idx >= 0 and best_sim >= self.threshold: return self._entries[best_idx].decision, "semantic" return None , "miss"
```

- Converts structured state into a comparable embedding input
- Measures similarity between planner states
- Exact reuse of identical states
- Reuse across canonicalized but equivalent states
- Prevents reuse across different planner constraints
- Allows reuse only if similarity exceeds τ
- Falls back to live reasoning when no safe match exists

Example 11-7 persists planner decisions together with all state representations, enabling reuse across all three tiers.

<!-- PDF_PAGE: 447 -->

# PDF p. 447

## Example 11-7. Store a planner decision in all cache tiers

```python
def store(self, ctx: "PlannerContext", decision: dict[str, Any]) -> None:
    text = self._facts_to_text(ctx)
    vec = np.array(self.embeddings.embed_query(text), dtype=np.float32)
    self._entries.append(_CacheEntry(
        fact_hash=self._exact_hash(ctx),
        normalized_hash=self._normalized_hash(ctx),
        full_vec=vec,
        fact_count=len(ctx.view.current),
        decision=decision,
        fact_keys=frozenset(f.canonical_key() for f in ctx.view.current),
        tools_available=ctx.tools_available,
        stale_tools=ctx.stale_tools,
    ))
```

1. Stores the planner decision after execution
2. Saves the exact-match key
3. Saves the normalized key
4. Saves the semantic representation for similarity search

A tiered cache like this gives you a useful trade-off surface. Exact matching is safest but strict. Normalized matching tolerates superficial variation. Semantic matching expands reuse further, but only when the full planner context remains compatible.

### Semantic threshold τ

The TieredCache threshold is a hyperparameter for cost versus safety. If τ is too low, the agent might reuse a search decision for a task just because the embeddings were vaguely similar, leading to hallucinated logic.

Example 11-8 sets up the planner with its configuration, cache, and a persistent HTTP session. The planner is the only component allowed to make reasoning decisions, so this is where caching and LLM access are wired together.

<!-- PDF_PAGE: 448 -->

# PDF p. 448

Example 11-8 sets up the planner with its configuration, cache, and a persistent HTTP session. The planner is the only component allowed to make reasoning decisions, so this is where caching and LLM access are wired together.

```
class SwarmPlanner : def __init__(self, config: SwarmConfig, cache: TieredCache): self.config = config self.cache = cache self._session = requests.Session() self._session.headers.update({ "Authorization": f"Bearer {config.openrouter_api_key}", "Content-Type": "application/json", }) self.stats = {"calls": 0, "errors": 0, "invalid_decisions": 0}
```

Example 11-8. Initialize planner and runtime dependencies

- Injects configuration and cache so planning and memoization are tightly coupled
- Reuses a persistent session to avoid connection overhead on repeated calls
- Tracks planner behavior for observability and debugging

Example 11-9 encapsulates the raw LLM interaction. It fully conditions the prompt on task, facts, available tools, and stale tools, ensuring that the decision space matches the PlannerContext used for caching.

```
@retry( stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=15), retry=retry_if_exception_type((requests.ConnectionError, requests.Timeout)), before_sleep=before_sleep_log(log, logging.WARNING), ) def _call_llm(self, task: str, facts: frozenset[Fact], tools_available: list[str], stale_tools: list[str] | None = None ) -> dict[str, Any]: self.stats["calls"] += 1
```

Example 11-9. Call LLM with fully conditioned planner context

<!-- PDF_PAGE: 449 -->

# PDF p. 449

```
stale_warning = "" if stale_tools: stale_warning = ( f" \n\n These tools were recently called and produced NO new information:" f"{stale_tools}. DON'T choose them again unless you have a substantially" f"different query. If no tool will produce new information, choose DONE." ) # system_prompt is omitted for brevity fact_dicts = [f.to_dict() for f in sorted(facts, key= lambda f: f.key)] user_prompt = json.dumps({"task": task, "known_facts": fact_dicts, "fact_count": len(fact_dicts)}) payload = { "model": self.config.model, "messages": [ {"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}, ], "response_format": {"type": "json_object"}, "temperature": 0.0, } resp = self._session.post( self.config.openrouter_base_url, json=payload, timeout=self.config.llm_timeout, ) resp.raise_for_status() return json.loads(resp.json()["choices"][0]["message"] ["content"]) Retries transient failures to avoid unnecessary planner degradation Injects anti-looping constraints directly into the prompt Normalizes facts into a deterministic ordering Enforces structured output to avoid parsing ambiguity Extracts the planner decision as JSON
```

<!-- PDF_PAGE: 450 -->

# PDF p. 450

Example 11-10 is the main decision entry point. It first checks the cache, then falls back to the LLM only if needed. Invalid or failed outputs are never cached, preventing the system from learning incorrect behavior.

## Example 11-10. Decide next action with cache-first execution

```
def decide(self, task: str, view: WorldView, tools_available: list[str], stale_tools: list[str] | None = None ) -> PlannerDecision: ctx = PlannerContext.make(task, view, tools_available, stale_tools) cached, tier = self.cache.lookup(ctx) if cached is not None : return PlannerDecision( chosen_tool=cached.get("chosen_tool", "DONE"), tool_kwargs=cached.get("tool_kwargs", {}), reasoning=cached.get("reasoning", ""), confidence=float(cached.get("confidence", 0.0)), cached= True , cache_tier=tier, cache_similarity=cached.get("_cache_similarity", 1.0), ) try : result = self._call_llm(task, view.current, tools_available, stale_tools) except Exception as exc: self.stats["errors"] += 1 log.error("LLM call failed (NOT cached): %s", exc) return PlannerDecision( chosen_tool="DONE", tool_kwargs={}, reasoning=f"Fallback - error: {exc}", confidence=0.0, ) valid, reason = _validate_planner_decision(result, tools_available) if not valid: self.stats["invalid_decisions"] += 1 log.warning("INVALID LLM decision (NOT cached): %s - got %r", reason, result) return PlannerDecision( chosen_tool="DONE", tool_kwargs={}, reasoning=f"Coerced to DONE - invalid LLM output: {reason}", confidence=0.0,
```

<!-- PDF_PAGE: 451 -->

# PDF p. 451

)

```
self.cache.store(ctx, result) return PlannerDecision( chosen_tool=result["chosen_tool"], tool_kwargs=result.get("tool_kwargs", {}), reasoning=result.get("reasoning", ""), confidence=float(result.get("confidence", 0.0)),
```

)



- Builds the fully conditioned planner state used for caching
- Returns cached decisions without recomputation
- Falls back to live reasoning only on cache miss
- Handles transient failures without polluting the cache
- Validates structure and tool consistency before accepting output
- Stores only valid decisions for future reuse











## THE SYNTHESIZE STEP

If the planning was cached (retrieval), the synthesis is often where you want to spend your saved tokens to ensure that the final output is high quality.

Example 11-11 produces the final output once enough information is gathered. Unlike planning, this step aggregates all facts and explicitly accounts for conflicting evidence.

## Example 11-11. Synthesize final output from accumulated facts

```
@retry( stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=15), retry=retry_if_exception_type((requests.ConnectionError, requests.Timeout)), before_sleep=before_sleep_log(log, logging.WARNING), ) def synthesize(self, task: str, view: WorldView) -> dict[str, Any]: self.stats["calls"] += 1
```

<!-- PDF_PAGE: 452 -->

# PDF p. 452

```
# system_prompt omitted for brevity fact_dicts = [f.to_dict() for f in sorted( view.current, key= lambda f: f.key)] evidence_conflicts = [ {"key": ck, "sources": list(srcs), "distinct_values": n} for ck, srcs, n in view.evidence if n > 1 ] user_prompt = json.dumps({ "task": task, "known_facts": fact_dicts, "evidence_conflicts": evidence_conflicts, }) payload = { "model": self.config.model, "messages": [ {"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}, ], "response_format": {"type": "json_object"}, "temperature": 0.0, } resp = self._session.post( self.config.openrouter_base_url, json=payload, timeout=self.config.llm_timeout, ) resp.raise_for_status() return json.loads(resp.json()["choices"][0]["message"] ["content"])
```

```
Provides the final fact set Surfaces inconsistencies explicitly to influence confidence Returns the final structured assessment
```

Figure 11-6 shows the savings curve from this illustrative run. The exact number of avoided calls depends on the task distribution, cache policy, similarity threshold, and state representation, but the figure makes the core effect visible: repeated planner decisions can be replaced by cache lookups.

<!-- PDF_PAGE: 453 -->

# PDF p. 453

Figure 11-6. Cumulative LLM calls versus cumulative steps; 47% of LLM calls were avoided.



This is where the impact becomes tangible. Without caching, the planner scales linearly with every step, and you're repeatedly paying for the same reasoning. With the tiered cache, identical and near-identical states collapse into constant-time lookups, flattening your cost curve.

| CACHE TIME TO LIVE (TTL)                                                                                                                                                                                                                     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| In a dynamic environment, like a live codebase or a stock market agent, a cached decision from five minutes ago might be factually correct based on the store but temporally hallucinated. You need to account for this in your application. |

The key point is that it's not just cost reduction, but also eliminating redundant cognition. Once a decision was made for a fully conditioned state, the system no longer needs to 'think' again. That shift turns the planner from a purely reactive component into a system that accumulates experience. Over time, this compounds. The more the agent explores, the more of its decision space becomes cached, and the less it relies on expensive LLM calls. What starts as a small optimization can quickly become a structural advantage, especially in multi-step or multi-agent systems where repeated states are common. Memoization, when done correctly, doesn't just make agents cheaper-it makes your agents progressively more efficient with every run. Optimizing these paths isn't just about protecting your margins-by collapsing redundant reasoning steps into cached retrievals, you're also reducing the latency that usually makes agentic loops feel sluggish to your users. In the eyes of the user, a system that responds faster is usually perceived as more intelligent and better than one that spends five minutes to create an output.

### Visual content transcribed from the original PDF

Cumulative LLM calls versus cumulative planner steps. At step 15 the no-cache trajectory shows 15 calls and the tiered-cache trajectory shows 8. The caption reports 47% avoided.

[Original figure 1 from PDF p. 453 no Drive](https://drive.google.com/file/d/1JYv3IsXgfMkzp3EQvdTVRzRR9QYUu8sg/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0453-figure-1.png`

<!-- PDF_PAGE: 454 -->

# PDF p. 454

The key point is that it's not just cost reduction, but also eliminating redundant cognition. Once a decision was made for a fully conditioned state, the system no longer needs to 'think' again. That shift turns the planner from a purely reactive component into a system that accumulates experience. Over time, this compounds. The more the agent explores, the more of its decision space becomes cached, and the less it relies on expensive LLM calls. What starts as a small optimization can quickly become a structural advantage, especially in multi-step or multi-agent systems where repeated states are common. Memoization, when done correctly, doesn't just make agents cheaper-it makes your agents progressively more efficient with every run. Optimizing these paths isn't just about protecting your margins-by collapsing redundant reasoning steps into cached retrievals, you're also reducing the latency that usually makes agentic loops feel sluggish to your users. In the eyes of the user, a system that responds faster is usually perceived as more intelligent and better than one that spends five minutes to create an output.

## Conclusion

In this chapter, you learned that agent systems aren't just reasoning systems. They're computational pipelines whose cost grows with every additional step, retry, tool call, and context expansion. What appears manageable in a single interaction can become economically unsustainable once deployed at scale. This is why cost can't be treated as an afterthought. It has to be treated as a first-class design constraint from the beginning. To build that understanding, you examined the main cost drivers of agentic systems across both software and infrastructure. You saw how multi-step workflows amplify token usage, why retries and reflection loops can quietly multiply spend, and why single-call estimates fail to capture the true economics of production systems. You also explored how deployment topology changes the cost curve, from managed APIs to self-hosted GPUs, and why the right choice depends not only on price, but also on compliance, data movement, and provisioning strategy. You also saw that efficient agent design is deeply tied to systems and hardware thinking. KV cache growth, memory bandwidth, batching, and attention kernels all shape what throughput is actually possible in practice. This is why hardware choice and kernel optimization can't be separated. A

more expensive GPU can still reduce total system cost if it enables better utilization, higher throughput, and more efficient attention. In agentic systems, efficiency is rarely about one isolated optimization. It comes from aligning architecture, workload, and infrastructure. Finally, you saw that some of the biggest gains don't come from making reasoning faster, but from avoiding redundant reasoning altogether. Memoization turns repeated planner calls into retrieval over previously solved states, flattening your cost curve while also improving latency and behavioral consistency. When done correctly, this shifts your system from repeatedly recomputing decisions to accumulating experience over time. That makes efficiency not just a matter of cost control, but a structural property of your system. In Chapter 12, you'll build on this foundation by looking at the agentic threat landscape. Once you know how to prevent your system from being shut down by its own cost structure, the next question is how to prevent it from being compromised. Agents that can reason, remember, use tools, and communicate across components are powerful, but those same capabilities also create new attack surfaces. You'll learn how to think about securing these systems against reasoning manipulation, memory poisoning, tool misuse, and corrupted communication, so your agents aren't only costefficient and capable, but also robust and trustworthy in production.

<!-- PDF_PAGE: 455 -->

# PDF p. 455

more expensive GPU can still reduce total system cost if it enables better utilization, higher throughput, and more efficient attention. In agentic systems, efficiency is rarely about one isolated optimization. It comes from aligning architecture, workload, and infrastructure. Finally, you saw that some of the biggest gains don't come from making reasoning faster, but from avoiding redundant reasoning altogether. Memoization turns repeated planner calls into retrieval over previously solved states, flattening your cost curve while also improving latency and behavioral consistency. When done correctly, this shifts your system from repeatedly recomputing decisions to accumulating experience over time. That makes efficiency not just a matter of cost control, but a structural property of your system. In Chapter 12, you'll build on this foundation by looking at the agentic threat landscape. Once you know how to prevent your system from being shut down by its own cost structure, the next question is how to prevent it from being compromised. Agents that can reason, remember, use tools, and communicate across components are powerful, but those same capabilities also create new attack surfaces. You'll learn how to think about securing these systems against reasoning manipulation, memory poisoning, tool misuse, and corrupted communication, so your agents aren't only costefficient and capable, but also robust and trustworthy in production.

|   1 | Tri Dao et al. 'FlashAttention: Fast and Memory-Efficient Exact Attention with IO- Awareness' (2022).                    |
|-----|--------------------------------------------------------------------------------------------------------------------------|
|   2 | Tri Dao. 'FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning' (2023).                      |
|   3 | Jay Shah et al. 'FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low- precision' (2024).               |
|   4 | Ted Zadouri et al. 'FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling' (2026). |
|   5 | Varun Chillara et al. 'SemanticALLI: Caching Reasoning, Not Just Responses, in Agentic Systems' (2026).                  |

<!-- PDF_PAGE: 456 -->

# PDF p. 456

- Hojoon Kim et al. 'AgenticCache: Cache-Driven Asynchronous Planning for Embodied AI Agents' (2026).
