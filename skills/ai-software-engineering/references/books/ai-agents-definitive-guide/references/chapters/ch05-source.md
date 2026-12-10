# From Prototypes to Production: Contracts, Tools, and Reliable Execution

<!-- PDF_PAGE: 185 -->

# PDF p. 185

## Chapter 5. From Prototypes to Production: Contracts, Tools, and Reliable Execution

In the previous chapters, I emphasized that you should think about your agents as if you were hiring team members. You learned how to design agents, how to decompose problems, and how to orchestrate collaboration across a system by choosing the right 'hire' for the job to be done. With this knowledge, you're already ready to build impressive prototypes. But to put your AI agents into production, you need the right setup so your agentic system actually holds up. This chapter is about crossing that line. Up to this point, you learned how to structure the team, define responsibilities, and coordinate collaboration. Now you'll go one level deeper. In any real organization, hiring alone isn't enough. People need contracts, and they usually also need an employee handbook: clear guidelines that define how work is performed and how systems interact. This is what this chapter will focus on: clear interfaces, well-defined expectations, and data pipelines that allow your agents to perform their work. Without them, even the most talented team produces chaos. In simple terms, you already know how to make an agent talk. In this chapter you learn how to make agents work reliably at scale without you having to babysit your system. This is a hard truth, but in production model intelligence isn't the limiting factor-unconstrained execution is. What determines whether your system survives isn't model quality alone, but whether communication, data flow, and tool execution are strictly constrained and validated. When you deploy multi-agent systems, an agent's output is consumed by another agent. Every missing schema, every loose interface, and every unvalidated tool call becomes a liability that propagates through the system.

<!-- PDF_PAGE: 186 -->

# PDF p. 186

Figure 5-1 visualizes this end-to-end execution workflow of a productionstable agent system. It makes explicit where governance lives in the stack: contracts and policy are loaded before any action is taken, tool execution is routed through a standardized interface, and outputs are blocked by a validation gate before they can propagate downstream. The goal isn't to make the system smarter, but to make the system reliable.

Figure 5-1. AI agent lifecycle with explicit control points.



### Visual content transcribed from the original PDF

Production lifecycle sequence: setup supplies task specification, criteria, policies, and constraints. Onboarding loads logic and handbook. Execution requests tools from the MCP server and receives results/artifacts. Validation checks outputs/artifacts and returns pass/fail reasons before delivery or controlled failure.

[Original figure 1 from PDF p. 186 no Drive](https://drive.google.com/file/d/17TWyq8AEND4y2hRDCODCigYtYHFOhv5N/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0186-figure-1.png`

<!-- PDF_PAGE: 187 -->

# PDF p. 187

Table 5-1 gives you a high-level overview of how these components fit together and why this setup is critical if you want to avoid debugging parsing errors at 2:00 a.m. We'll dig into what these libraries are and what they do in the coming sections.

Table 5-1. Corporate framing of core agent infrastructure

| Library    | Primary use case             | The 'corporate' benefit                                                                                                                                                                            |
|------------|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pydantic   | Data modeling and validation | The technical spec: defines the exact shape of data. Prevents silent failures where a model sends a string when your database expects an integer.                                                  |
| Instructor | Strict output enforcement    | The quality assurance lead: forces the LLM to follow the Pydantic spec. Instructor catches schema violations (or constrained parsing failures) and sends it back for a bug fix through auto retry. |
| MCP        | Universal tool interface     | The standard protocol: like a universal USB-C for AI. Allows agents to talk to Slack, GitHub, or a local database using the exact same handshake every time.                                       |

Once you see the full execution path in a multi-agent system, it becomes clear where most systems fail: at the interactions between agents and at the boundaries introduced by tool calling. Models don't fail because they're unintelligent, but because their tasks, outputs, and tool handoffs are underspecified. Managing skills, data flow, agent output, and tool invocation is therefore a contractual problem, not a prompting problem. This holds regardless of the underlying multi-agent architecture. The next section focuses on how to define, enforce, and validate those contracts so errors stop at the interface level instead of cascading through your system.

<!-- PDF_PAGE: 188 -->

# PDF p. 188

Once you see the full execution path in a multi-agent system, it becomes clear where most systems fail: at the interactions between agents and at the boundaries introduced by tool calling. Models don't fail because they're unintelligent, but because their tasks, outputs, and tool handoffs are underspecified. Managing skills, data flow, agent output, and tool invocation is therefore a contractual problem, not a prompting problem. This holds regardless of the underlying multi-agent architecture. The next section focuses on how to define, enforce, and validate those contracts so errors stop at the interface level instead of cascading through your system.

## Giving Your Agents the Right Contract: Managing Data Flow and LLM Output

We all know this scenario: the system performs perfectly in staging, but as soon as you hit the deployment phase, failures start to show up. In terms of AI agents this can mean that outputs become inconsistent, JSON breaks under minor variation, and every provider introduces a slightly different interface, making it a nightmare to switch from one provider to another after deployment.

<!-- PDF_PAGE: 189 -->

# PDF p. 189

## THE BRITTLE JSON TRAP

Without validation, a multi-agent system behaves like a sequential reliability chain. If each agent succeeds with probability p , overall success decays multiplicatively. You probably already know this from systems engineering, where this effect is formalized by Lusser's law, which states that when independent components are executed in sequence, overall system success is the product of their individual success probabilities. This is a simplified reliability model: it assumes independent agent failures, sequential execution, and validation gates that can detect and recover or block invalid outputs before they become downstream state. Applied to a multi-agent pipeline, this gives you:



$$
P(\mathrm{system\ success})=\prod_{i=1}^{N}p_i
$$



Even strong agents compound failure once they're chained. With p = 0.98 , a ten-agent pipeline already drops below 82% system reliability.

Validation gates change this behavior. If schema violations are caught with probability v , each hop becomes:



$$
p_{\mathrm{effective}}=p+(1-p)\cdot v
$$



For p = 0.98 and v = 0.9 , this gives p effective = 0.998 under the simplified recovery assumption, showing how validation can reduce multiplicative decay by catching failures at the boundary. Table 5-2 shows how validation can reduce multiplicative decay by catching failures at the boundary.

<!-- PDF_PAGE: 190 -->

# PDF p. 190

## Table 5-2. System reliability assuming 98% per-agent accuracy

|   # of agents | System accuracy (no validation)   | System accuracy (with validation)   |
|---------------|-----------------------------------|-------------------------------------|
|             1 | 98.0%                             | 99.8%                               |
|             3 | ~94.1%                            | ~99.4%                              |
|             5 | ~90.4%                            | ~99.0%                              |
|            10 | ~81.7%                            | ~98.0%                              |

Validation doesn’t make models perfect, but it helps you to prevent local failures from becoming global system state.

What starts as a small annoyance turns into hours of debugging to keep brittle parsing from spreading across your agentic system. In reality, each new agent, tool, or provider adds another special case. In addition, switching providers after deployment becomes risky, not only because the model quality can change, but because the output data shape can too. To make your system stable and maintainable, you should think about enforcing a 'contract' from the start.

## Keeping Costs in Check: Validating Data and Handoffs with Pydantic

I'm sure you used Pydantic before, but if not, it's the most widely used data validation library for Python. By using Pydantic instead of just trusting that an agent will return the 'right' structure, you're able to define exactly what data is allowed to enter your system. Validation happens immediately at the boundary, before incorrect types, missing fields, or malformed values can propagate further through your MAS.

<!-- PDF_PAGE: 191 -->

# PDF p. 191

In the following examples, you see first what happens without validation, and then you go through an implementation example how Pydantic can help you turn these failures into explicit, manageable errors.

The problem is that these failures can happen silently in your system, as a contract failure usually looks trivial. For instance, a string instead of an integer. A missing field. A slightly different shape from a different provider. If you're not thinking about edge cases, it passes in staging because your test cases were clean, but then it can break your system after deployment. Example 5-1 illustrates the string instead of an integer failure.

## Example 5-1. String instead of an integer example

```
def process_user_data_brittle(data: dict): user_id = data.get("user_id") age = data.get("age") result = user_id * 2 query = f"SELECT * FROM users WHERE age > {age}" return {"processed_id": result, "query": query} 123 or '123' 25 or '25' Breaks if user_id is '123'
```

Example 5-2 demonstrates how Pydantic enforces the shape before it can propagate through your MAS.

## Example 5-2. The boundary fix

```
class UserData (BaseModel): user_id: int age: int = Field(ge=0, le=150) def process_user_data_safe(data: dict): user = UserData(**data) return
```

```
{"processed_id": user.user_id * 2} Fails fast or normalizes (converts to correct data type)
```

<!-- PDF_PAGE: 192 -->

# PDF p. 192

This is just a simple example. In reality, you'd want to enforce your production multi-agent workflow with contracts that are policy-driven, pinned per run, and validated at every handoff. In the following example, I'll highlight the most important concepts in this section, while the notebook ch05\_pydantic\_agent\_consistency.ipynb in the book's repository provides a more granular view of the implementation details. The key thought behind this is to show you how you can set up your system to stop errors at the boundary instead of letting them propagate downstream. Once you enforce that boundary, you gain control over execution: you can change your system's settings on the fly, resume from the last stable checkpoint, and avoid rerunning upstream agents. This directly reduces cost and latency and makes the system more maintainable and predictable in production. Instead of hardcoding safety rules or validation logic, you can use a central configuration via OmegaConf. OmegaConf is a YAML-based hierarchical configuration system designed for runtime merging of constraints and system settings. It allows you to update your production configurations on the fly while preserving type safety via structured configurations. This allows you to switch the entire system's behavior-for example, moving from a 'strict' (hard failures) to a more 'lenient' (controlled feedback) mode without redeploying any code. Example 5-3 shows an excerpt of that YAML and how to set it with OmegaConf.

## Example 5-3. Defining the governance modes

GOVERNANCE\_CONFIG = """ mode: "strict" policies: strict: max\_retries: 3 prompt: min\_length: 50 required\_keywords: ["pydantic", "validation", "contract"] forbid\_markdown: true require\_style\_tag: true size\_px\_min: 512

<!-- PDF_PAGE: 193 -->

# PDF p. 193

```
size_px_max: 1536 image_output: allowed_mime: ["image/png"] max_bytes: 2000000 db: serialize_mode: "json" schema_version: 1 # rest of the file omitted
```





```
cfg: DictConfig = OmegaConf.create(GOVERNANCE_CONFIG) Mode-specific policies Constraint: no code blocks in prompts Must include style descriptor
```

Example 5-4 shows how you can use factory functions to create Pydantic models on the fly. This way, the validation logic an agent uses always reflects the current corporate policy. Think of it as a factory pattern for AI contracts. If you're not familiar with design patterns, a factory pattern is simply a creational pattern that lets you create objects without hard-coding their concrete classes. This dynamic approach is what allows your system to be model-agnostic. Different models have different failure modes, and the factory pattern lets you tailor the 'contract' to the specific strengths or weaknesses of the model you're calling at runtime.

```
def build_image_prompt_model(policy_dict: dict[str, Any], mode: str, policy_hash: str): prompt_cfg = policy_dict["prompt"] min_len = int(prompt_cfg["min_length"]) required = [str(x).lower() for x in prompt_cfg.get( "required_keywords", [])] size_min = int(prompt_cfg["size_px_min"]) size_max = int(prompt_cfg["size_px_max"]) forbid_md = bool(prompt_cfg.get("forbid_markdown", False )) require_style = bool(prompt_cfg.get("require_style_tag", False )) class ImagePrompt (BaseModel):
```

Example 5-4. Building the Pydantic contract from active policy

<!-- PDF_PAGE: 194 -->

# PDF p. 194

```
model_config = {"title": f"ImagePrompt_{mode}_{policy_hash}"} prompt: str = Field(..., min_length=min_len) size_px: int = Field(default=1024, ge=size_min, le=size_max) @field_validator("prompt") @classmethod def forbid_markdown_blocks(cls, v: str) -> str: if forbid_md and "```" in v: raise ValueError ("Prompt must not contain markdown code blocks") return v # rest of the class omitted
```

## return ImagePrompt

- Dynamic naming ensures that your schemas are versioned in memory.
- The Pydantic validator enforces the policy's specific constraints.





The hard truth of production is that environments can change. Example 5-5 shows how to prevent mid-run drift by pinning the policy at the start and by creating a unique hash of your specifications.

```
def node_initialize_policy(state: GraphState): policy = get_active_policy(cfg) policy_dict = OmegaConf.to_container(policy, resolve= True ) mode = str(cfg.mode) policy_hash = hash_policy(policy_dict) ImagePrompt, GeneratedImageToolResult, GeneratedImageRecord = get_models_for_policy(policy_dict, mode, policy_hash) prompt_cfg = policy_dict["prompt"] policy_semantics = { "required_keywords": sorted([str(x).lower() for x in prompt_cfg.get("required_keywords", [])]), "forbid_markdown": bool(prompt_cfg.get("forbid_markdown", False )),
```

Example 5-5. Pinning and hashing the system state at START

<!-- PDF_PAGE: 195 -->

# PDF p. 195

"require\_style\_tag": bool(prompt\_cfg.get("require\_style\_tag", False )), "max\_retries": int(policy\_dict["max\_retries"]), } schema\_hash = sha256\_text( json.dumps(combined, sort\_keys= True ":"),

```
, separators=(",", ensure_ascii= False ))[:16] # some details are omitted here return { "active_policy": policy_dict, "active_mode": mode, "policy_hash": policy_hash, "schema_hash": schema_hash, "max_retries": int(policy_dict["max_retries"]), "run_id": run_id, "prompt_ok": False , "image_ok": False , "execution_log": [f"Initialized: mode={mode}, policy_hash= {policy_hash}, schema_hash={schema_hash}, run_id={run_id}"], }
```





- Compute policy hash for caching and audit. change, the schema\_hash changes.
- Pre-build and cache models for this policy. If the validation rules
- Extract policy semantics that affect validation but aren't in JSON Schema (such as required\_keywords , forbid\_markdown , require\_style\_tag ).
- Normalize for hash stability.
- A fingerprint of the current governance rules.
- Store for routing to avoid repeated lookups.
- Run identifier for DB record and checkpoint tracing.
- Ties the database record directly to the LangGraph checkpoint thread.

<!-- PDF_PAGE: 196 -->

# PDF p. 196

Example 5-6 catches the error and provides the agent with specific feedback to try again. When feeding errors back into an LLM, prefer semantic feedback over raw traces. Pydantic already provides readable validation messages, but API errors, tool failures, and stack traces should usually be translated into one clear sentence the model can act on.

```
def node_prompt_validation_gate(state: GraphState): ImagePrompt, _, _ = get_models_for_policy( state["active_policy"], state["active_mode"], state["policy_hash"], ) try : valid_prompt = ImagePrompt( **state.get("image_prompt", {}) ) return { "image_prompt": valid_prompt.model_dump(), "prompt_ok": True , "retry_count": 0, } except ValidationError as e: retries = state.get("retry_count", 0) + 1 return { "prompt_ok": False , "retry_count": retries, "last_error": e.errors()[0]["msg"], }
```

Example 5-6. The validation gate with explicit routing

- Load the pinned contract for this run. The schema is derived from the active policy and can't drift mid-execution.
- Validates the agent output at the boundary before it can propagate to downstream nodes.
- Emits an explicit success signal. Routing decisions should never rely on implicit assumptions.

<!-- PDF_PAGE: 197 -->

# PDF p. 197

- Retry count is incremented centrally, making retries bounded and observable.
- Returns structured, actionable feedback that the agent can use for a targeted retry.





6

I'm sure you remember checkpointing and MemorySaver from 'Mapping FSM/HSM to Agent Frameworks', which gives you a way of resuming a thread from the last completed node. You can leverage this to further stabilize your system. Think of this scenario: you have a complex multiagent system where you're calling a reasoning model (like o1 or o3). If your system crashes during a later image-generation step, you shouldn't have to pay for that draft again, because rerunning previous agents can be expensive. A checkpoint should preserve more than the message history. It should capture the working state of the run, including intermediate tool results, the node or step where execution paused, pending routing information, and the configuration needed to resume with the same model, prompt, tools, and policy. Example 5-7 illustrates how you can use checkpointing as fault tolerance.

## Example 5-7. Compiling the graph with persistence





- Initialize the memory saver. In production, you would swap this for a Post⁠ gres Sav⁠ er or similar for permanent storage.
- Compile with the checkpointer.
- The thread\_id is the key that allows you to resume or 'time travel' back to a specific run.





Example 5-8 implements the logic that your system doesn't need to rerun the writer node if a validation gate triggers a retry, or if the process is interrupted. Your system can now inspect the checkpoint and resume exactly where it left off.

<!-- PDF_PAGE: 198 -->

# PDF p. 198

Example 5-8 implements the logic that your system doesn't need to rerun the writer node if a validation gate triggers a retry, or if the process is interrupted. Your system can now inspect the checkpoint and resume exactly where it left off.

## Example 5-8. Inspecting the time travel state

```
print(" \n --- Fault Tolerance: Checkpoint Inspection ---") snapshot = app.get_state(config) print(f"  Last node: {snapshot.next if hasattr(snapshot, 'next') else 'N/A'}") print(f"  Policy pinned: {bool(snapshot.values.get('active_policy'))}") print(f"  Run ID: {snapshot.values.get('run_id', 'N/A')}") print(f"  Policy hash: {snapshot.values.get('policy_hash', 'N/A')}") print(f"  Schema hash: {snapshot.values.get('schema_hash', 'N/A')}")
```





- get\_state allows you to peek into the 'brain' of the agent at any
- moment.
- Ties DB record to checkpoint and tells you where the system is currently paused or waiting.

By combining these blocks, you achieve the three core pillars of a more stable production agent system:

## Fault tolerance

If your agent fails a validation check, the Checkpointer ensures that you only rerun the failed node. You save tokens by not reexecuting previous nodes like the content writer.

## Auditability

Every record in your database now carries a policy\_hash and schema\_hash , proving exactly which rules were in play when the data was created.

## Scalability

The decoupling of tool result contracts (external world) and persistence contracts (internal database) prevents external API changes from breaking our long-term storage logic.

<!-- PDF_PAGE: 199 -->

# PDF p. 199

The decoupling of tool result contracts (external world) and persistence contracts (internal database) prevents external API changes from breaking our long-term storage logic.

This helps you to ensure that errors stop at the interface level, protecting your system from the 'chaos' of unconstrained agent execution.

## Instructor: Thinking at the Failure Level, Not the Tooling Level

In your LangGraph workflow, Pydantic acts as a boundary gate. It prevents invalid data from propagating, but recovery logic still lives in the orchestration layer-for example, a separate refine node and explicit retry routing. Instructor is useful when you want to move that recovery closer to the source. Instructor is a library that enforces structured output by coupling Pydantic validation directly to model generation. The model is repeatedly asked to produce an output that satisfies the same pinned Pydantic contract, using the validation error as feedback. This reduces graph branching, removes the need for specific 'fixer' nodes, and makes structured output behavior more consistent across different models and providers. In other words, Pydantic protects the system boundary. Instructor reduces the work required to consistently hit that boundary. Example 5-9 creates an Instructor client using an OpenAI client, which is also compatible with OpenRouter. OpenRouter is a unified interface for LLMs and multimodal models, where you can switch between hundreds of

models. This includes proprietary models like GPT or Anthropic models, or open source models such as the Qwen or Llama families.

## Example 5-9. Create OpenAI-compatible Instructor client

```
model_slug = os.environ.get("OPENROUTER_MODEL", "anthropic/claude3.5-haiku") client = instructor.from_provider( f"openrouter/{model_slug}", base_url="https://openrouter.ai/api/v1", mode=instructor.Mode.TOOLS, )
```

<!-- PDF_PAGE: 200 -->

# PDF p. 200

Instructor handles validation internally; no manual retry logic is needed. Example 5-10 shows how your patched client's chat.completions.create() now supports response\_model and max\_retries , so when your validation fails, Instructor's handle\_reask\_kwargs() appends error feedback.

## Example 5-10. Using patched client

```
result = client.create( messages=[ {"role": "user", "content": """Generate an image prompt for a blog cover about Pydantic validation in multi-agent systems."""} ], response_model=ImagePrompt, max_retries=policy.max_retries, temperature=0.2, )
```

- Triggers schema/tool wiring and parsing
- Tenacity-backed validation retries

Table 5-3 compares the previous Pydantic validation layers with the Instructor enforcement, and illustrates that different failure modes belong to different layers of the system. Treating all retries as the same problem leads either to overengineering the graph or to underconstraining the agent.

## USING OPENROUTER

OpenRouter routes requests to the best available providers for a given model. The default strategy is price based. If latency matters, you can switch to a latency-based strategy instead. For me, this reduced latency to roughly one-quarter to one-fifth compared to prioritizing lower prices. More details on the available routing strategies can be found in OpenRouter's documentation.

<!-- PDF_PAGE: 201 -->

# PDF p. 201

Table 5-3. Retry semantics: boundary validation versus generation-time enforcement

| Retry dimension                    | Pydantic validation gates                      | Instructor enforcement                                 |
|------------------------------------|------------------------------------------------|--------------------------------------------------------|
| Retry scope                        | System boundary (after generation)             | Model generation (before boundary)                     |
| What triggers a retry              | Contract violations detected at the gate       | Contract violations detected during generation         |
| Retry granularity                  | Node-level or subgraph-level                   | Single generation call                                 |
| Typical retry cause                | Malformed JSON, missing fields, invalid values | Same, but handled before the output leaves the model   |
| Interaction with time travel       | Checkpointer resumes from last stable node     | Still compatible with checkpointing for infra failures |
| Handling timeouts and infra errors | Required at orchestration level                | Not handled (delegated to graph or runtime)            |
| Cost profile                       | May require rerunning generation nodes         | Minimizes reexecution of upstream nodes                |
| When this layer is essential       | Tool outputs, persistence, cross-              | Structured outputs produced by the model               |

<!-- PDF_PAGE: 202 -->

# PDF p. 202

| Retry dimension   | Pydantic validation gates   | Instructor enforcement   |
|-------------------|-----------------------------|--------------------------|
|                   | agent handoffs              |                          |

Figure 5-2 shows a 'bird's-eye' overview where Pydantic validation gates and Instructor enforcement operates. Your inner loop (Instructor) is high-frequency and low-latency. It handles the model-specific failures, such as hallucinated JSON keys or missing fields. It addresses what happens before the data ever touches your application logic. Your outer loop (Pydantic/Orchestration) is lowerfrequency and potentially higher-latency. It handles your system-level failures, such as policy changes, database constraints, or logic errors. And by using the Checkpointer , you ensure that if a process fails here, you don't lose the progress made in the inner loop.

<!-- PDF_PAGE: 203 -->

# PDF p. 203

Figure 5-2. In a production-grade agentic system, you're essentially running two distinct types of 'correction loops.' One happens inside the model's generation window (Instructor), and one happens inside the system's workflow (LangGraph + Pydantic). Figure 5-2. In a production-grade agentic system, you're essentially running two distinct types of

| DON'T OVERGENERALIZE YOUR ARCHITECTURE Instructor does not eliminate retries as a system concern. Instructor optimizes retries caused by schema violations, while LangGraph retries and checkpointing remain essential for timeouts, infrastructure failures, and irreversible side effects.   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

If you implement these layers, you end up with a system that fails deliberately instead of accidentally. Contracts are explicit, retries are bounded, and recovery is aligned with the source of failure rather than scattered across the workflow. This is the point where it becomes reasonable to let your agents interact with the outside world. Once agent outputs are constrained, validated, and recoverable, you can start exposing agents to tools, external APIs, interpreters, and execution environments without turning every failure into a night- or weekend-long debugging session. Your agentic system no longer relies on 'good behavior' from agents. It enforces it.

### Visual content transcribed from the original PDF

The Instructor inner loop validates schema and retries with error feedback, then passes a structured object. The outer LangGraph/Pydantic loop advances graph state to node execution and a typed boundary gate; a violation can retry or time travel, and validated data can be persisted.

[Original figure 1 from PDF p. 203 no Drive](https://drive.google.com/file/d/115m14HP7lRlULVFaY6erA4I9gyjfOIRK/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0203-figure-1.png`

<!-- PDF_PAGE: 204 -->

# PDF p. 204

If you implement these layers, you end up with a system that fails deliberately instead of accidentally. Contracts are explicit, retries are bounded, and recovery is aligned with the source of failure rather than scattered across the workflow. This is the point where it becomes reasonable to let your agents interact with the outside world. Once agent outputs are constrained, validated, and recoverable, you can start exposing agents to tools, external APIs, interpreters, and execution environments without turning every failure into a night- or weekend-long debugging session. Your agentic system no longer relies on 'good behavior' from agents. It enforces it.

## MCP: Your Agents' Universal Remote Control

In December 2025, the Linux Foundation announced the formation of the Agentic AI Foundation (AAIF) with founding contributions of Anthropic's Model Context Protocol (MCP) and OpenAI's AGENTS.md , among others. While Pydantic and Instructor together make individual agent outputs reliable by enforcing explicit contracts and bounded recovery at generation time, MCP is the universal protocol for connecting AI models to tools, data, and applications. AGENTS.md is a simple, universal convention that provides AI coding agents with consistent, project-specific guidance, so they can operate reliably across different repositories and toolchains. It documents expectations, but doesn't enforce behavior. You'll see how to use this in 'Deep Agents: Planning Before Execution' for deep agents, which operate similarly to Claude Code and Manus.

## MCP AS A THIN ADAPTER LAYER

MCP works because the client surface stays small and stable. An agent can ask which tools are available and then call one of them without knowing how the underlying system is implemented. In practice, this means you usually don't rewrite your billing API, Slack integration, database, or file system. You wrap the existing system with a thin MCP server, expose the tools through a standard interface, and let the agent consume that interface consistently.

In this section, you'll first build a simple MCP server to make tool integration explicit and reusable rather than hard-coded. You'll then use LangChain MCP adapters in combination with LangGraph, while still retaining the standardized low-level power of MCP tools. Before you start to implement the MCP server, I want to cover some best practices:

## Transport selection

<!-- PDF_PAGE: 205 -->

# PDF p. 205

stdio is best for local development and single-user scenarios, while HTTP/Streamable HTTP is better for web servers and multiuser scenarios.

## Concurrency safety

Use per-call connections (not global connections) for concurrent tool calls. Enable SQLite WAL mode for better concurrency, and use atomic updates to prevent race conditions. SQLite WAL mode stores changes in a separate write-ahead log instead of modifying the database file directly, allowing concurrent reads during writes and improving performance and reliability in multiprocess or concurrent workloads.

## Governance

Don't rely on the model alone to enforce policy. MCP servers are an important governance boundary because they mediate tool access, but production systems should enforce policy across multiple layers, including the graph, middleware, approval services, and audit infrastructure.

## Typed IO

Use Pydantic models for both input and output to ensure explicit contracts. This prevents silent failures and makes tool behavior predictable.

Let's start with a simple file manager MCP server to establish the basic MCP patterns.

## Building a Simple MCP Server

This example focuses on the core mechanics: defining tools with Pydantic models and exposing them via FastMCP. FastMCP is the Pythonic way to build MCP servers and clients. Once you understand this pattern, everything else in MCP builds on it. The server demonstrates typed IO using Pydantic models, basic tool definitions with FastMCP, and the standard structure of an MCP server. Example 5-11 implements Pydantic models for typed IO.

<!-- PDF_PAGE: 206 -->

# PDF p. 206

This example focuses on the core mechanics: defining tools with Pydantic models and exposing them via FastMCP. FastMCP is the Pythonic way to build MCP servers and clients. Once you understand this pattern, everything else in MCP builds on it. The server demonstrates typed IO using Pydantic models, basic tool definitions with FastMCP, and the standard structure of an MCP server. Example 5-11 implements Pydantic models for typed IO.

## Example 5-11. Pydantic models for typed IO

```
class ReadFileRequest (BaseModel): """Read a file.""" file_path: str = Field(..., description="Path to file to read") class WriteFileRequest (BaseModel): """Write content to a file.""" file_path: str = Field(..., description="Path to file to write") content: str = Field(..., description="Content to write") class ListFilesRequest (BaseModel): """List files in a directory.""" directory: str = Field(..., description="Directory path") pattern: Optional[str] = Field( None , description="Optional glob pattern (e.g., '*.py')")
```

After that you can create your MCP server with FastMCP with: mcp = FastMCP("FileManager") . After initializing the server, you build your tools. Example 5-12 shows how you can create tools for your simple file manager.

## GRPC FOR ENTERPRISE MCP DEPLOYMENTS

For enterprise deployments, gRPC is also becoming relevant as a transport option for MCP because many production environments already standardize on gRPC for serviceto-service communication. It can reduce the need for translation layers when MCP tools wrap existing microservices, while still preserving MCP's tool-discovery and tool-call abstraction. Treat it as an enterprise deployment option, not as something you need for local development.

## Example 5-12. MCP tool implementation

```
@mcp.tool() def read_file(request: ReadFileRequest) -> str: """Read the contents of a file.""" path = Path(request.file_path) if not path.exists():
```

<!-- PDF_PAGE: 207 -->

# PDF p. 207

```
raise FileNotFoundError (f"File not found: {request.file_path}") return path.read_text(encoding="utf-8") @mcp.tool() def write_file(request: WriteFileRequest) -> dict: """Write content to a file. Creates file if it doesn't exist.""" path = Path(request.file_path) path.parent.mkdir(parents= True , exist_ok= True ) path.write_text(request.content, encoding="utf-8") return {"status": "success", "file_path": str(path), "bytes_written": len(request.content)} @mcp.tool() def list_files(request: ListFilesRequest) -> list[str]: """List files in a directory.""" dir_path = Path(request.directory) if not dir_path.exists(): raise FileNotFoundError (f"Directory not found: {request.directory}") if request.pattern: files = list(dir_path.glob(request.pattern)) else : files = list(dir_path.iterdir()) return [str(f.relative_to(dir_path)) for f in files if f.is_file()] if __name__ == "__main__": mcp.run(transport="stdio")
```

- Use stdio for local development. For deployment, switch to another transport (HTTP or WebSocket) depending on your deployment setup.

With this minimal file manager in place, you now have a concrete reference for how MCP servers are structured and exposed, which makes it easy to move from isolated tools to fully integrated agent workflows in 'Connect MCP Server with LangGraph'.

<!-- PDF_PAGE: 208 -->

# PDF p. 208

## Connect MCP Server with LangGraph

Now let's connect your newly created MCP server and integrate it with LangGraph. This is where the real power of MCP shines: your agent can use external tools without knowing their implementation. Example 5-13 creates the MCP client and connects to your file manager server. By default, MultiServerMCPClient is stateless: each tool invocation creates a fresh MCP session, runs the tool, and then cleans up. If your MCP server needs to preserve session state across calls, use a stateful session instead.

## Example 5-13. Create MCP client

```
client = MultiServerMCPClient( { "file_manager": { "command": "python", "args": [os.path.abspath("file_manager_server.py")], "transport": "stdio", } } )
```

Now, you just load your tools from your MCP server with: tools = await cli⁠ ent .get\_to⁠ ols() . After that, you can bind your tools to your agent and build the graph (Example 5-14).

## Example 5-14. Define the agent node and build the graph

```
def call_model(state: MessagesState): response = model.bind_tools(tools).invoke(state["messages"]) return {"messages": [response]} builder = StateGraph(MessagesState) builder.add_node("call_model", call_model) builder.add_node("tools", ToolNode(tools)) builder.add_edge(START, "call_model") builder.add_conditional_edges("call_model", tools_condition) builder.add_edge("tools", "call_model") graph = builder.compile()
```

Example 5-15 shows how to test the MCP server by tasking the agent to create a .txt file.

<!-- PDF_PAGE: 209 -->

# PDF p. 209

## Example 5-15. Invoke graph

```
response = await graph.ainvoke({ "messages": [("user", """Create a file called 'test.txt' with content 'Hello from MCP!', then read it back.""")] })
```

Example 5-16 shows how you can display the result of this test.

## Example 5-16. Display the response

```
for message in response["messages"]: if isinstance(message, AIMessage): print("Agent Response:") print(message.content) if message.tool_calls: print(" \n Tool Calls:") for tool_call in message.tool_calls: print(f"  - {tool_call['name']} ({tool_call['args']})")
```

When you run this, you should see the following response:

```
Tool Calls: - write_file({'request': {'file_path': 'test.txt', 'content': 'Hello from MCP!'}}) - read_file({'request': {'file_path': 'test.txt'}}) The file 'test.txt' has been created with the content 'Hello from MCP!'. When read back, the content is: **Hello from MCP!**
```

You'll also find an example with a SQLite-based inventory manager demonstrating real-world patterns for MCP servers in production in ch05\_mcp\_langgraph.ipynb . This notebook is more productionready because it shows how MCP servers can provide persistent state, safety guarantees, and policy enforcement at the system boundary. In this setup, departments own their systems and expose them through MCP servers, while agent systems consume those capabilities through stable, typed tool contracts. Here, MCP acts as an interoperability layer, allowing multiple multi-agent systems to integrate without sharing code. Governance lives at the boundary, with policies enforced by the server rather than the model.

<!-- PDF_PAGE: 210 -->

# PDF p. 210

You'll also find an example with a SQLite-based inventory manager demonstrating real-world patterns for MCP servers in production in ch05\_mcp\_langgraph.ipynb . This notebook is more productionready because it shows how MCP servers can provide persistent state, safety guarantees, and policy enforcement at the system boundary. In this setup, departments own their systems and expose them through MCP servers, while agent systems consume those capabilities through stable, typed tool contracts. Here, MCP acts as an interoperability layer, allowing multiple multi-agent systems to integrate without sharing code. Governance lives at the boundary, with policies enforced by the server rather than the model.

## Letting Your Agents Discover MCP Servers

While building custom MCP servers is important for internal data and proprietary systems, the real leverage of MCP emerges when your agent can act as a universal USB-C adapter to the digital world. The key benefit comes from letting agents discover the tools they need to accomplish a task, rather than hard-coding a fixed set of integrations. Platforms such as Composio expose hundreds of third-party application integrations, including Slack, GitHub, Gmail, and Jira, through a standardized gateway. As an alternative, Docker MCP offers access to containerized MCP servers. The ecosystem for reaching many servers through one hub is still developing, but these two provide a good variety. In this section, you use the Composio SDK. Instead of manually translating discovered tools into the format expected by the model, Composio returns OpenAI-compatible tool definitions. This lets you move from tool discovery to tool calling with less code. Figure 5-3 connects this example to the custom server from the previous section and shows how Composio extends the same idea to manage external integrations.



Figure 5-3. Moving from hardcoded tools to tool discovery.

In a traditional setup, you might give an agent a send\_email tool. In an MCP-based ecosystem your agent can treat these integrations the same way it treats your internal tools: discover them, plan with them, and compose workflows across them. The key point is that the client does not need to know anything about the tools ahead of time. You set a COMPOSIO\_API\_KEY for access and an OPENROUTER\_API\_KEY for the model, then initialize a single client. Example 5-17 shows the setup.

### Visual content transcribed from the original PDF

Tool discovery: MCP servers expose file-management and Composio tools over stdio or streamable HTTP. MultiServerMCPClient and ClientSession connect to a LangChain MCP adapter with typed Pydantic I/O, and the agent binds tools.

[Original figure 1 from PDF p. 210 no Drive](https://drive.google.com/file/d/1YxVVNToDfIJoHHf5V43QOnDHq_RZvmeC/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0210-figure-1.png`

<!-- PDF_PAGE: 211 -->

# PDF p. 211

In a traditional setup, you might give an agent a send\_email tool. In an MCP-based ecosystem your agent can treat these integrations the same way it treats your internal tools: discover them, plan with them, and compose workflows across them. The key point is that the client does not need to know anything about the tools ahead of time. You set a COMPOSIO\_API\_KEY for access and an OPENROUTER\_API\_KEY for the model, then initialize a single client. Example 5-17 shows the setup.

## Example 5-17. Initialize the Composio client

```
COMPOSIO_USER_ID = os.getenv("COMPOSIO_USER_ID",
```

```
"user@example.com") composio = Composio(api_key=COMPOSIO_API_KEY, provider=OpenAIProvider())
```

With the client ready, the discovery primitive is a single call. You pass a natural language description of what you want to do, and Composio runs a semantic search across the available integrations and returns the matching tools. Example 5-18 wraps this in a small helper.

## Example 5-18. Discover relevant tools based on intent

```
def get_composio_tools_for_use_case(use_case: str, limit: int = 10): return composio.tools.get( user_id=COMPOSIO_USER_ID, search=use_case, limit=limit, )
```

- Semantic search returns the most relevant tools for the intent. The notebook adds fallback lookups by toolkit and by exact tool slug for when the search comes back empty.

At this point the agent has executed nothing. It has only pulled the available capabilities into its world model at runtime, rather than having them hardcoded. To make the result readable, you can group the discovered tools by their toolkit. Example 5-19 does this.

## Example 5-19. List tools exposed by Composio



```
def list_composio_tools(tools): by_toolkit = {} for tool in tools: name = tool["function"]["name"]
```

<!-- PDF_PAGE: 212 -->

# PDF p. 212

```
by_toolkit.setdefault(name.split("_")[0], []).append(name) for toolkit, names in sorted(by_toolkit.items()): print(toolkit.title()) for name in names: print(f"  - {name}")
```



- Tools arrive in the OpenAI shape, so the name lives under function . The notebook keeps a small accessor that also handles SDK model objects.

0

Now you can run discovery with a simple natural language intent (Example 5-20).

## Example 5-20. Dynamic tool discovery

```
tools = get_composio_tools_for_use_case(use_case)
```

```
use_case = "I want to send an email" list_composio_tools(tools)
```



- You can change this prompt to fit your use case.

This returns the inventory the agent now has to work with:

```
Gmail - GMAIL_SEND_EMAIL - GMAIL_CREATE_EMAIL_DRAFT - GMAIL_SEND_DRAFT Outlook - OUTLOOK_SEND_EMAIL Sendgrid - SENDGRID_SEND_EMAIL_WITH_TWILIO_SEND_GRID
```

Now your agent knows which tools are available and can decide how to use them. Running the full workflow in the notebook takes the next step: it passes these tools into an OpenAI-compatible tool-calling loop over OpenRouter, lets the model pick and call them, and executes the selected calls through Composio. The notebook for this section revisits the ART and RULER frameworks from 'Taking Off the Training Wheels: Teaching Agents How to Learn', but now to help your tool discovery agent improve how it chooses a tool. This ensures that the agent selects the most capable tool for the current intent, rather than just picking the first keyword match. While MCP provides a standardized bridge to APIs and databases, some tasks might need more thinking and planning. 'Deep Agents: Planning Before Execution' shows how to go a level deeper, by leveraging the recently introduced idea of agent skills by Anthropic. Agent skills bundle competence: it's not just an action, it's the logic of when and how your agents perform a sequence of actions.

<!-- PDF_PAGE: 213 -->

# PDF p. 213

Now your agent knows which tools are available and can decide how to use them. Running the full workflow in the notebook takes the next step: it passes these tools into an OpenAI-compatible tool-calling loop over OpenRouter, lets the model pick and call them, and executes the selected calls through Composio. The notebook for this section revisits the ART and RULER frameworks from 'Taking Off the Training Wheels: Teaching Agents How to Learn', but now to help your tool discovery agent improve how it chooses a tool. This ensures that the agent selects the most capable tool for the current intent, rather than just picking the first keyword match. While MCP provides a standardized bridge to APIs and databases, some tasks might need more thinking and planning. 'Deep Agents: Planning Before Execution' shows how to go a level deeper, by leveraging the recently introduced idea of agent skills by Anthropic. Agent skills bundle competence: it's not just an action, it's the logic of when and how your agents perform a sequence of actions.

## Deep Agents: Planning Before Execution

In 'Letting Your Agents Discover MCP Servers', you saw how MCP makes it possible to give your agents access to a wide range of tools. In practice, however, unrestricted tool access quickly leads to higher costs, brittle execution paths, and cascading failures. This is why many modern agentic systems introduce an explicit planning layer before any action is taken. Popular systems such as Claude Code and Manus address this by applying a shared set of principles: agents plan before they act. Execution happens in controlled environments such as a shell or filesystem, and complex work is delegated to subagents with isolated contexts. The open source project Deep Agents from LangChain brings these principles together in a lightweight agent harness that you can extend with your own tools, policies, and choice of models.

| OPEN SOURCE AND EASY TO EXTEND                                                                                                                                                                                                                                                                                           |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| deepagents is fully open source under the MIT License. If you need Deep Agents for your own use case, building on top of this framework and adapting the code to your specific needs can save a significant amount of time. This approach can be more efficient than stitching together custom deep agents from scratch. |

You can also define custom subagents to tailor the workflow to your own system requirements. Table 5-4 summarizes the core benefits.

<!-- PDF_PAGE: 214 -->

# PDF p. 214

Table 5-4. Overview of core benefits of deepagents

| Benefit                     | What it gives you                                        |
|-----------------------------|----------------------------------------------------------|
| Planning before execution   | Reduces cost, prevents tool sprawl, improves reliability |
| Isolated execution contexts | Avoids context bloat and reasoning contamination         |
| Governed tool usage         | Enables approval gates and execution boundaries          |
| Reproducible agent behavior | Enables debugging, auditing, and compliance              |
| Composable agent workflows  | Supports complex systems without prompt explosion        |

Deep agents can delegate work to subagents. You define custom subagents via the subagents parameter. Subagents are primarily used to isolate context and to apply specialized instructions, so the main agent stays focused on high-level planning rather than implementation details. Figure 5-4 gives you a high-level overview of the components.

<!-- PDF_PAGE: 215 -->

# PDF p. 215

Fiqure 5-4. Overview of deen aaent components.

Figure 5-4. Overview of deep agent components.

Subagents address the context bloat problem directly. Tool-heavy operations such as web search, file access, or database queries can quickly fill the context window with intermediate artifacts. By offloading this work to subagents, only the final result is passed back to the main agent instead of dozens of intermediate tool calls. Figure 5-5 provides a bird's-eye view of this task delegation.

### Visual content transcribed from the original PDF

A deep agent uses filesystem tools backed by state, filesystem, or store, plus a to-do list and subagents. Subagents do isolated work and return the final result.

[Original figure 1 from PDF p. 215 no Drive](https://drive.google.com/file/d/1COv_hlevFgTGKKVQsId5bsQ9aJ_EEfAu/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0215-figure-1.png`

<!-- PDF_PAGE: 216 -->

# PDF p. 216

Figure 5-5. Example of subagent setup. Fiqure 5-5. Example of subagent setup



Each of the elements that follow corresponds directly to the benefits and implementation details of the deepagents framework:

## LLM model

The agent model is explicitly configurable and replaceable. You can swap providers or models without changing the planning logic or execution workflow, which is critical when optimizing for latency, cost, or reasoning quality.

## System prompt

The system prompt complements built-in middleware instructions and defines domain-specific workflows, execution patterns, and stopping criteria. It acts as a workflow contract rather than a tool manual.

### Visual content transcribed from the original PDF

The main agent uses the Task tool to delegate to a subagent. Research, image, and general jobs work in isolation and return a final result to the main agent.

[Original figure 1 from PDF p. 216 no Drive](https://drive.google.com/file/d/15NFQCgAf6Iou2k4w4x9Lij3v_dYrSxOL/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0216-figure-1.png`

<!-- PDF_PAGE: 217 -->

# PDF p. 217

The system prompt complements built-in middleware instructions and defines domain-specific workflows, execution patterns, and stopping criteria. It acts as a workflow contract rather than a tool manual.

## Tools

Deep agents support custom tools, MCP tools, and entire MCP servers. Tool availability is decoupled from tool policy, allowing you to expose capabilities without giving up control over when and how they're used.

## Middleware

Middleware forms the control plane of a deep agent. It injects tools, enforces planning rules, manages execution lifecycle hooks, handles interruptions, and applies safety and governance guarantees outside the prompt.

## Subagents

Subagents provide isolated context windows with their own models, tools, and instructions. This enables parallel execution and prevents long-running systems from degrading due to accumulated context.

## Execution contracts

SKILL.md defines capability boundaries and operational constraints. AGENTS.md defines role, tone, quality standards, and workflow expectations. Together, they act as enforceable contracts between planning, execution, and output quality.

## Filesystem and memory

Pluggable backends allow explicit control over ephemeral state versus persistent state. Ephemeral state is a temporary state that exists only for the lifetime of a single execution and is discarded once the run completes. This enables long-term memory, durable artifacts, and reproducible execution without polluting the prompt.

## Human-in-the-loop controls

<!-- PDF_PAGE: 218 -->

# PDF p. 218

You can plug in HITL if you're using sensitive tools to trigger execution interrupts, to require explicit human approval before proceeding. This allows automation with accountability instead of blind execution.

I cloned the original LangChain repository and worked from its provided content-writing agent. The underlying deep agents architecture and workflow come from LangChain. I adjusted this content-writing example to make it more practical, including simplified provider switching and integration with OpenRouter for both the LLM and image-generation models. I also added human-in-the-loop interrupts so you can approve, edit, or reject individual steps. The resulting setup demonstrates how deep agents can be used for tasks such as writing blog posts or social media content for platforms like LinkedIn or X. The agents perform structured research first, then draft the content, and finally generate a matching image. You can find the adjusted repository under my GitHub user, while the notebook to run the full example can be found in the book's repository.

## Conclusion

The core takeaway of this chapter is that model intelligence is rarely what breaks first. What breaks is everything around it: underspecified contracts, loose schemas, ungoverned tool calls, and brittle handoffs between agents, tools, and downstream systems. Once you start chaining agents together, every weak boundary becomes a failure amplifier. In this chapter you treated integration as a contractual problem. Pydantic gave you the technical specification that defines what is allowed to enter the system, and validation gates ensured that failures stop at the boundary rather than propagating downstream. Policy-driven contracts, pinned per run, made your system resistant to mid-run drift, while hashing and schema fingerprints turned 'what rules were active' into something you can actually audit. With checkpointing, you added fault tolerance that is practical: you resume from the last stable node instead of repaying for expensive upstream reasoning. Instructor moved schema enforcement into the generation step, turning many failure cases into fast, bounded retries before the output ever touched application logic. The important idea isn't the library choice. It's the separation of retry semantics by failure mode: generation-time schema violations belong in the inner loop, while infrastructure failures, timeouts, and irreversible side effects remain a system concern in the outer loop. Finally, you expanded the scope from single tool calls to a tool ecosystem. MCP gave your agents a standardized way to talk to tools, data, and applications with typed contracts, and it made governance a boundary responsibility rather than a prompting hope. With tool discovery, you saw the next step: instead of hard-coding tools, agents can import a tool surface at runtime, narrow it based on intent, and only then plan execution. Deep agents then pulled these ideas into an execution model that is closer to real operations: plan before act, isolate context through subagents, govern tool usage through middleware, and define expectations through SKILL.md and AGENTS.md so behavior stays reproducible. Taken together, this chapter gives you a practical guideline on how to make your agents more stable for production. Your system becomes predictable because contracts are explicit, recoverable because retries are bounded and checkpointed, and governable because tools are mediated through standardized interfaces. In Chapter 6, you'll go one level deeper. You'll learn how to secure execution and how to govern tools. You'll also keep building with deep agents, but now CLI-driven and with secure execution.

<!-- PDF_PAGE: 219 -->

# PDF p. 219

The core takeaway of this chapter is that model intelligence is rarely what breaks first. What breaks is everything around it: underspecified contracts, loose schemas, ungoverned tool calls, and brittle handoffs between agents, tools, and downstream systems. Once you start chaining agents together, every weak boundary becomes a failure amplifier. In this chapter you treated integration as a contractual problem. Pydantic gave you the technical specification that defines what is allowed to enter the system, and validation gates ensured that failures stop at the boundary rather than propagating downstream. Policy-driven contracts, pinned per run, made your system resistant to mid-run drift, while hashing and schema fingerprints turned 'what rules were active' into something you can actually audit. With checkpointing, you added fault tolerance that is practical: you resume from the last stable node instead of repaying for expensive upstream reasoning. Instructor moved schema enforcement into the generation step, turning many failure cases into fast, bounded retries before the output ever touched application logic. The important idea isn't the library choice. It's the separation of retry semantics by failure mode: generation-time schema violations belong in the inner loop, while infrastructure failures, timeouts, and irreversible side effects remain a system concern in the outer loop. Finally, you expanded the scope from single tool calls to a tool ecosystem. MCP gave your agents a standardized way to talk to tools, data, and applications with typed contracts, and it made governance a boundary responsibility rather than a prompting hope. With tool discovery, you saw the next step: instead of hard-coding tools, agents can import a tool surface at runtime, narrow it based on intent, and only then plan execution. Deep agents then pulled these ideas into an execution model that is closer to real operations: plan before act, isolate context through subagents, govern tool usage through middleware, and define expectations through SKILL.md and AGENTS.md so behavior stays reproducible. Taken together, this chapter gives you a practical guideline on how to make your agents more stable for production. Your system becomes predictable because contracts are explicit, recoverable because retries are bounded and checkpointed, and governable because tools are mediated through standardized interfaces. In Chapter 6, you'll go one level deeper. You'll learn how to secure execution and how to govern tools. You'll also keep building with deep agents, but now CLI-driven and with secure execution.
