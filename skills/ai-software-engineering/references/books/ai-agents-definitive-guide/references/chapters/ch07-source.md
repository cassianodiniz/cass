# Deploying Agents in Real Products

<!-- PDF_PAGE: 254 -->

# PDF p. 254

## Chapter 7. Deploying Agents in Real Products

In Chapters 5 and 6, you learned how to give your agents clear boundaries and guidelines for how they should perform their work. Those chapters already prepared you for systems-level thinking. This chapter takes that one step further into deployment thinking. You'll also notice that much of what you've learned so far comes together here. Agent roles, context management, validation boundaries, feedback loops, and model behavior all start to intersect once you move toward production. This is where architectural choices stop being abstract and begin to show up as latency, cost, reliability, and failure modes. You know by now that I am always upfront with you about what to expect from each chapter. That doesn't change here. In fact, it becomes even more important: because this chapter isn't another cloud tutorial, cloud vendor trivia, or full deployment walkthrough. That approach only promotes provider lock-in, which I am strongly against. Vendors today already give you platform-agnostic 'deploy to endpoint' buttons or guided tutorials. They make serving a model feel like the finish line. However, in real production, it isn't. In the real world, models flake, latencies spike, and agents make seemingly logical decisions that can wreck your data integrity or burn your API or token budget. Vendors won't tell you how to build the circuit breaker that stops an agent from infinite-looping your API spend away. I will. That's why this chapter focuses on fallback paths, inference abstraction, feedback loops, operational failure modes, and organizational integration. Because this is what actually matters when you deploy your agent systems. I'll also introduce a deployment maturity model . Figure 7-1 provides a visual view of the loop-oriented shipping of AI agents.

<!-- PDF_PAGE: 255 -->

# PDF p. 255

Figure 7-1. The agent deployment lifecycle: from MVP to production through continuous evaluation.



### Visual content transcribed from the original PDF

Fast MVP → alpha testing → observe and evaluate behavior, UI, failures → decide readiness. If not ready, iterate on MVP. If ready, test in production-like conditions with logging/monitoring, then integrate and scale.

[Original figure 1 from PDF p. 255 no Drive](https://drive.google.com/file/d/1XFNAw7JVFdSM9ENDaUYLMrUJ5eoG_qk6/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0255-figure-1.png`

<!-- PDF_PAGE: 256 -->

# PDF p. 256

Table 7-1 provides a granular overview of the maturity model. You basically follow a build → observe → harden → integrate → optimize loop. Because production is when ownership transfers to real systems, beta testing is still a learning phase.

<!-- PDF_PAGE: 257 -->

# PDF p. 257

Table 7-1. Deployment maturity model for agent systems

| Stage                    | Focus                     | The stack                                        | The why + what                                        | Integ                                |
|--------------------------|---------------------------|--------------------------------------------------|-------------------------------------------------------|--------------------------------------|
| Fast MVP                 | Feasibility and vibes     | Streamlit or Gradio + OpenRouter + LiteLLM       | Does this actually solve the core problem?            | First agent mana infere              |
| Alpha testing            | Edge cases and UX         | Dockerized app + MCP + FastAPI + tracing         | Where does the agent break when someone else uses it? | Conta early obser eval latenc stress |
| Hardening + beta testing | Reliability and safety    | Fallback models + human-in-the- loop             | Can we trust this with real users?                    | Failu logge reliab beta partn truste |
| Production               | Stability and integration | Product APIs + auth + tracing + logging + alerts | Can this run safely inside the real product?          | Back fronte integ incid opera owne   |
| Scale                    | Performance and cost      | Kubernetes or Ray + vLLM or TGI +                | Is the latency acceptable and the cost                | Selec hostin orche                   |

<!-- PDF_PAGE: 258 -->

# PDF p. 258

| Stage   | Focus   | The stack                                      | The why + what         | Integ            |
|---------|---------|------------------------------------------------|------------------------|------------------|
|         |         | cache invalidation + checkpoints + autoscaling | sustainable at volume? | optim throu unit |

All of this matters because you're not just shipping code, you're managing a workforce of nondeterministic actors inside your system. You can think of the model in Table 7-1 as a management playbook for your agents. Just like actors in real life, you rehearse, test, eliminate errors, and prepare fallbacks before production, so opening night doesn't become your first debugging session. The sections that follow focus on what changes once agents leave your notebook and enter real infrastructure, where latency spikes, models fail, costs compound, and small design decisions turn into operational risks.

## From MVP Vibes to Production Setup

There is a deceptive 'honeymoon phase' in agent development, when your minimal viable product (MVP) first successfully solves a task. But as you move toward deploying your agentic system for production those honeymoon-phase vibes start to vanish. You'll realize that your agents are nondeterministic employees with your credit card, and each has its own failure modes in different situations. To test and account for those situations, you need to be systematic. You need to test your system to understand its behavior, and you need to harden your infrastructural setup to move from MVP to production.

<!-- PDF_PAGE: 259 -->

# PDF p. 259

## Building a Diagnostic Lab

Usually, building an MVP means creating a feature-thin version of your final application. In agentic systems, the MVP serves a very different, and much more critical, purpose. It becomes your diagnostic lab. Once you step out of the deterministic world and into the nondeterministic world of agents, your primary goal shifts. You're no longer just validating whether the code runs. You're creating a high-fidelity feedback loop between your system prompts, tool orchestration, and agent behavior. At this stage, you're actively probing how your agents reason under real conditions: ambiguous user input, fluctuating model latency, partial tool responses, and unexpected outputs. To build this lab, you need an environment that favors visibility and iteration speed over architectural purity. During this phase, fast feedback matters more than clean abstractions. In practice, this usually means starting with a lightweight UI layer using frameworks such as Streamlit or Gradio. These allow you to rapidly prototype interfaces and approximate the look and feel of the product your agentic system will eventually integrate into, without slowing yourself down with frontend complexity. For deployment, favor a fully managed platform as a service (PaaS) for web applications. This abstracts away infrastructure management and keeps your focus on agent behavior rather than DevOps. Platforms such as DigitalOcean App Platform, Heroku, or Render allow you to simply connect your GitHub or GitLab repository. Every commit triggers an automatic redeploy, and your changes typically become available within roughly 5 to 15 minutes. This tight deploy loop is intentional. It lets you make small prompt adjustments, routing changes, or tool fixes, then immediately observe how those changes affect real interactions. Figure 7-2 illustrates this iterative diagnostic loop.

<!-- PDF_PAGE: 260 -->

# PDF p. 260

## Figure 7-2. Iterative diagnostic loop showing how observation feeds back into continuous system refinement.

At this point, your MVP isn't just a minimal viable product. It's an experiment harness. You collect evidence of where agents hesitate, where reasoning breaks down, where costs spike, and where workflows collapse under real user behavior. Over time, patterns emerge. You start seeing recurring failure modes, hidden coupling between components, and early signs of behavioral drift. This is typically the point where teams realize something important: you can't improve what you can't observe. This leads directly to the need for monitoring your agentic system.

## Monitoring Your Agents

Let me be very frank with you: monitoring isn't optional in production. It's how you close the feedback loop between cost, latency, behavior, and reliability. In fact, when I build my MVP for any multi-agent application, I actually use monitoring from the start. This gives me a way of backtracking errors. I can see how my system latency behaves, how architectural changes (for instance, introducing an LLM-as-a-judge) influence latency, cost, or agent traces, and what alpha and beta testers put into the system. This also helps me understand why the current behavior might not satisfy their needs yet. But I don't just monitor whether requests succeed. I also track how my system behaves at the agent level, verifying whether individual agents actually do what they're supposed to do. Table 7-2 highlights how monitoring spans both agent behavior and system signals.

### Visual content transcribed from the original PDF

Diagnostic lab MVP → real interactions (users, models, tools) → observed behavior (latency, cost, drift) → refine prompts, routing, architecture → diagnostic lab.

[Original figure 1 from PDF p. 260 no Drive](https://drive.google.com/file/d/1eOx6jU79iUkc-4CDMTKNejNjboRL4i-x/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0260-figure-1.png`

<!-- PDF_PAGE: 261 -->

# PDF p. 261

Table 7-2. Monitoring agent behavior and system signals

| Dimension      | What you observe                                               | Why it matters                                                                 |
|----------------|----------------------------------------------------------------|--------------------------------------------------------------------------------|
| Agent behavior | Role adherence, style constraints, schema validity, tool usage | Detects reasoning drift and silent failures before they surface as hard errors |
| Cost           | Token usage, API spend, infrastructure overhead                | Reveals runaway loops, inefficient routing, and budget regressions             |
| Latency        | Model response times, tool execution delays                    | Surfaces bottlenecks and architectural coupling                                |
| Tracing        | Decision paths and tool call sequences                         | Makes agent reasoning inspectable and debuggable                               |
| Logging        | Failures, retries, edge cases, intermediate artifacts          | Provides forensic visibility when things go wrong                              |

This often means logging internal agent states, structured outputs, and intermediate artifacts. I might track whether an agent adheres to a defined style profile, whether it respects 'do and don't' rules, or whether it produces the fields my downstream system expects. This gives me early signals when agent behavior drifts, even if the system still appears to be working. That's critical, because silent behavioral drift is often more dangerous than hard failures. Once you move to production, you're not just observing metrics. You're learning how your multi-agent system actually behaves under pressure. Figure 7-3 illustrates this loop.

<!-- PDF_PAGE: 262 -->

# PDF p. 262

Figure 7-3. Illustrative loop showing how you can monitor behavior and system improvements. Figure 7-3. Illustrative loop showing how you can monitor behavior and system improvements.

### Visual content transcribed from the original PDF

Live system → monitor cost, latency, traces and logs → collect user prompts, agent outputs and feedback → adjust prompts, routing, fallbacks and budgets → redeploy.

[Original figure 1 from PDF p. 262 no Drive](https://drive.google.com/file/d/1stTBCDZAVnE8DU65EWwYaV_Nfn9XX7Ev/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0262-figure-1.png`

<!-- PDF_PAGE: 263 -->

# PDF p. 263

Together, these signals tell you when to iterate on prompts, adjust routing, or redesign parts of your architecture. This is how you evolve your system from a working prototype into a reliable product.

## MONITORING GRANULARITY

Tracing itself has a cost (latency and storage), so when you move to the scale phase, you'll need to think about sampling traces rather than logging every single heartbeat of your system. As a rule of thumb:

- Before enabling tracing, define redaction rules so sensitive data such as PII, PCI, credentials, secrets, access tokens, and customer content is removed, masked, or never captured in the first place.
- During development and testing, log 100% of your traces.
- In production, log 100% of your errors, but only a subset of successful traces (depending on your application, usually 10%-25%), so you can still spot reasoning drift.

During incidents or major architectural changes, temporarily increase sampling back to 100% to regain full visibility. This gives you visibility where it matters, without burning budget on noise.

Monitoring alone, however, doesn't make your system resilient. It only tells you when something goes wrong. The next step is acting on those signals in real time. That means building fault tolerance directly into your architecture: retries, fallbacks, graceful degradation, and circuit breakers. This is where you move from observing failures to actively containing them.

## Hardening the Backbone

Moving from a diagnostic lab to a production API, typically using FastAPI, is where you move from 'agent vibes' to 'system physics.' I already recommended in 'Runtime Isolation with Docker' to use FastAPI to isolate your agents from the UI. This is also where reliability engineering begins. Once you're operating a live system with real users, real latency expectations, and real budgets you need to design for time, failure, and recovery. One of the first practical changes you'll notice at this stage is how requests behave under load and latency. Agentic workflows rarely fit into traditional request-response patterns, which is why streaming becomes important early on.

<!-- PDF_PAGE: 264 -->

# PDF p. 264

Moving from a diagnostic lab to a production API, typically using FastAPI, is where you move from 'agent vibes' to 'system physics.' I already recommended in 'Runtime Isolation with Docker' to use FastAPI to isolate your agents from the UI. This is also where reliability engineering begins. Once you're operating a live system with real users, real latency expectations, and real budgets you need to design for time, failure, and recovery. One of the first practical changes you'll notice at this stage is how requests behave under load and latency. Agentic workflows rarely fit into traditional request-response patterns, which is why streaming becomes important early on.

| STREAMING VERSUS POLLING                                                                                                                                                                                                                                                                   |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| In a FastAPI production setup, avoid standard REST POST requests for long-running agent tasks. Agents take time to think, and a 30-second timeout is common. Use WebSockets or Server-Sent Events (SSE) to stream progress, execution state, or user- safe intermediate results to the UI. |

Hardening an agentic system means putting guardrails around execution. You need mechanisms that let your system recover from crashes, prevent unbounded context growth, and stop runaway loops before they burn your budget. Table 7-3 summarizes the minimal core infrastructure patterns I rely on in practice.

<!-- PDF_PAGE: 265 -->

# PDF p. 265

Table 7-3. Production infrastructure strategies for agents

| Pattern         | Focus       | Mechanism                           | The 'why'                                                                                    |
|-----------------|-------------|-------------------------------------|----------------------------------------------------------------------------------------------|
| Checkpointing   | Reliability | Periodic state snapshots to disk/DB | If the process crashes at step 4 of 10, the agent resumes from step 4 instead of restarting. |
| Context pruning | Performance | Token-aware history truncation      | Prevents context bloat where old, irrelevant messages degrade reasoning and spike costs.     |
| Circuit breaker | Safety      | Turn-based and cost-based fuses     | Stops the agent if it enters an infinite loop of tool-call failures or exceeds a budget.     |

Remember, when you integrate an agent into a production backend, you're giving a nondeterministic actor access to your infrastructure and your wallet. You need a way to interfere if it gets stuck. For this section example you harden a customer support agent for an online shopping platform. Your customer has a delayed order, asks about return policy, and follows up. As in previous chapters, I'll show you the important parts of this in the book, and the full implementation can be found in the accompanying notebook in the book's repository.

You've learned about states and checkpoints in 'Mapping FSM/HSM to Agent Frameworks'; now this will be put in even more meaningful context.

<!-- PDF_PAGE: 266 -->

# PDF p. 266

Every field that matters for recovery is in your serializable state. Your conversation history, your turn counter, your running cost, and your session status. If the process dies, you reload this object and pick up exactly where you left off. Example 7-1 shows an example implementation for this serializable agent state.

## Example 7-1. Initialize agent session

```
class AgentSession (BaseModel): """Serializable agent state - the brain you checkpoint.""" session_id: str model: str = MODEL system_prompt: str = "You are a customer support triage agent." history: List[Dict[str, Any]] = Field(default_factory=list) turn_count: int = 0 total_tokens: int = 0 total_usd: float = 0.0 status: Literal["running", "halted", "completed"] = "running" halt_reason: Optional[str] = None checkpoints_saved: int = 0 def add_message(self, role: str, content: str, **extra): """Append a message to the conversation history.""" msg = {"role": role, "content": content, **extra} self.history.append(msg) def summary(self) -> str: return ( f"Session {self.session_id} | status={self.status} | " f"turns={self.turn_count} | tokens={self.total_tokens} | " f"cost=${self.total_usd:.4f} | messages= {len(self.history)} | " f"checkpoints={self.checkpoints_saved}" )
```

- Unique session identifier used for logging, tracing, and checkpoint recovery
- Rolling conversation buffer that feeds the next model call
- Turn counter for loop detection and circuit breakers
- Running cost estimate for budget enforcement

<!-- PDF_PAGE: 267 -->

# PDF p. 267

- Simple lifecycle state for controlled shutdowns
- Central write path for all agent messages (user, assistant, tools)
- Compact operational snapshot for dashboards and logs







High-end models have massive context windows, but filling them entirely is a mistake. It increases your agent's latency and 'smears' your agent's attention. To keep things clean, you can use a 'context janitor,' which keeps your history lean by keeping the system prompt and the last N turns while discarding the middle and injecting a summary of the pruned content. Example 7-2 implements the pruning of context history.

## Example 7-2. Prune context history

```
def prune_history( history: List[Dict], max_tokens: int = 4000, keep_recent: int = 6, ) -> List[Dict]: if count_tokens(history) <= max_tokens: return history system_msg = ( history[0] if history and history[0].get("role") == "system" else None ) recent = history[-keep_recent:] middle = ( history[1:-keep_recent] if system_msg and len(history) > keep_recent + 1 else history[:-keep_recent] ) roles = [m.get("role", "?") for m in middle] counts = {r: roles.count(r) for r in set(roles)} role_summary = ", ".join( f"{c} {r}" for r, c in counts.items() ) summary_msg = {
```

<!-- PDF_PAGE: 268 -->

# PDF p. 268

```
"role": "system", "content": ( f"[Context Janitor] Pruned {len(middle)} messages " f"({role_summary}). Recent context preserved." ), } return ( ([system_msg] if system_msg else []) + [summary_msg] + recent
```

)















- Exit early if the conversation already fits within the token budget.
- Capture the original system prompt so it's never pruned.
- Always retain the most recent turns for immediate reasoning.
- Remove only the middle section, preserving both instructions and recency.
- Generate a compact role-based summary of removed messages.
- Inject pruning metadata as a system message.
- Rebuild history: system prompt → summary → recent messages.

Conceptually, this behaves like conversation compaction: the middle portion of the history is summarized while the system prompt and the most recent turns are preserved. Figure 7-4 visualizes this concept.

Figure 7-4. Flow of conversation compaction: summarize the middle, preserve instructions and recent turns.



### Visual content transcribed from the original PDF

History compaction: keep the system prompt and recent turns, summarize pruned older content, and combine them into rebuilt history.

[Original figure 1 from PDF p. 268 no Drive](https://drive.google.com/file/d/1Qmzi961_B4O_sft8Z-E_dOT5Y0b9qLEK/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0268-figure-1.png`

<!-- PDF_PAGE: 269 -->

# PDF p. 269

You can set spending caps for your API provider, but this is not granular enough. To safeguard you from excessive spending, you need to hard-code a budget cap per session; this is your primary defense against spending from infinite loops. Your circuit breaker (Example 7-3) has two fuses:

## Budget fuse

If the session's cumulative cost exceeds BUDGET\_CAP , halt immediately.

## Turn fuse

If the agent has taken more than MAX\_TURNS reasoning steps, halt. When the breaker trips, it raises a CircuitBreakerTripped exception that your FastAPI layer can catch and turn into a user-friendly 'I'm stuck' message. Or ideally, you even escalate this to a ticket in a human queue (HITL, as covered in 'Designing Human-in-the-Loop Workflows').

## Example 7-3. Create circuit breaker

```
class CircuitBreakerTripped ( RuntimeError ): def __init__(self, reason: str, session: AgentSession): self.reason = reason self.session = session super().__init__(reason) def check_circuit_breaker( session: AgentSession, budget_cap: float = 0.50, max_turns: int = 12, ): if session.total_usd >= budget_cap: session.status = "halted" session.halt_reason = ( f"Budget exceeded: ${session.total_usd:.4f} >= ${budget_cap:.2f}" ) raise CircuitBreakerTripped(session.halt_reason, session)
```

```
if session.turn_count >= max_turns:
```

<!-- PDF_PAGE: 270 -->

# PDF p. 270

```
session.status = "halted" session.halt_reason = ( f"Max turns exceeded: {session.turn_count} >= {max_turns}" ) raise CircuitBreakerTripped(session.halt_reason, session)
```

- Attach the full session state to the exception so the caller can log, persist, or gracefully recover.
- Budget fuse: stops runaway token or API spend before it escalates.
- Raise a domain-specific exception so the FastAPI layer can translate this into a controlled user-facing response.
- Turn fuse: prevents infinite reasoning or tool-call loops even when cost is still low.

Checkpointing after every turn ensures that a 502 error or a container restart doesn't force the user to start over. In production this goes to your database, such as Redis or Postgres. For this example you use a JSON file, which makes the checkpoint inspectable. Example 7-4 implements three functions to handle your save and restore functionality.

## Example 7-4. Checkpointing implementation

```
CHECKPOINT_DIR = Path(tempfile.mkdtemp(prefix="agent_checkpoints_")) print(f"Checkpoint directory: {CHECKPOINT_DIR}") def save_checkpoint(session: AgentSession) -> Path: path = CHECKPOINT_DIR / f"{session.session_id}.json" session.checkpoints_saved += 1 try : path.write_text(session.model_dump_json(indent=2)) except Exception : session.checkpoints_saved -= 1 raise return path def load_checkpoint(session_id: str) -> Optional[AgentSession]: path = CHECKPOINT_DIR / f"{session_id}.json" if not path.exists():
```

<!-- PDF_PAGE: 271 -->

# PDF p. 271

```
return None data = json.loads(path.read_text()) return AgentSession.model_validate(data) def list_checkpoints() -> List[str]: return [p.stem for p in CHECKPOINT_DIR.glob("*.json")]
```







- Persists the full session state to disk

Restores a session from its last checkpoint, returns

Lists all saved session IDs

In the accompanying notebook you'll find a function that runs the agent loop. If any step fails, the last checkpoint allows the session to recover instead of restarting. On every iteration it:

- Prunes the context before calling the model (context janitor)
- Calls the LLM and executes any tool calls
- Updates metrics (tokens, cost, turn count)
- Checks the circuit breaker (budget + turns)
- Saves a checkpoint (state persistence)

Table 7-4 summarizes diagnostic runs across four scenarios: steady multiturn operation, aggressive context pruning, circuit breaker intervention, and crash recovery from checkpoint. Together they demonstrate state persistence, performance control, safety boundaries, and resilience in a production agent loop.

None if not found Together, these runs illustrate what it means to harden an agentic system in practice. You're no longer hoping your agents behave. You're enforcing execution boundaries, controlling context growth, protecting budgets, and ensuring that the system can recover when something inevitably goes wrong. This is the point where agent development starts to look less like prompt engineering and more like systems engineering. But even with checkpointing, context management, and circuit breakers in place, failures still happen. Models time out. Providers go down. Tool calls fail. No amount of internal hardening changes the fact that your agent ultimately depends on external systems you don't control, which is why production agents need one more layer of protection: they need a fallback.

<!-- PDF_PAGE: 272 -->

# PDF p. 272

None if not found Together, these runs illustrate what it means to harden an agentic system in practice. You're no longer hoping your agents behave. You're enforcing execution boundaries, controlling context growth, protecting budgets, and ensuring that the system can recover when something inevitably goes wrong. This is the point where agent development starts to look less like prompt engineering and more like systems engineering. But even with checkpointing, context management, and circuit breakers in place, failures still happen. Models time out. Providers go down. Tool calls fail. No amount of internal hardening changes the fact that your agent ultimately depends on external systems you don't control, which is why production agents need one more layer of protection: they need a fallback.

Table 7-4. Agent hardening diagnostic runs

| Scenario                                    | Operational insight                                                                                                                                                                                                                                              |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Normal multi-turn operation                 | Full agent loop executed across multiple turns, including tool calls, metric updates, checkpoint persistence, and response generation. Demonstrates baseline system behavior under typical customer interaction.                                                 |
| Context pruning in action (41 → 8 messages) | Context janitor reduced history from 2,917 to 432 tokens before the model call, preventing latency and cost escalation caused by bloated conversational state.                                                                                                   |
| Circuit breaker trip ( max_turns = 3 )      | Turn-based fuse halted execution after repeated policy lookups, forcing a safe handoff instead of allowing an infinite loop or uncontrolled spend.                                                                                                               |
| Crash recovery from checkpoint              | Session state was restored after a simulated crash using the last saved checkpoint, allowing the agent to resume from turn 2 instead of restarting the conversation. Demonstrates why checkpointing is essential for resilience in long-running agent workflows. |

<!-- PDF_PAGE: 273 -->

# PDF p. 273

None if not found Together, these runs illustrate what it means to harden an agentic system in practice. You're no longer hoping your agents behave. You're enforcing execution boundaries, controlling context growth, protecting budgets, and ensuring that the system can recover when something inevitably goes wrong. This is the point where agent development starts to look less like prompt engineering and more like systems engineering. But even with checkpointing, context management, and circuit breakers in place, failures still happen. Models time out. Providers go down. Tool calls fail. No amount of internal hardening changes the fact that your agent ultimately depends on external systems you don't control, which is why production agents need one more layer of protection: they need a fallback.

## The Need for a Fallback Guy

No matter how good your primary model is, it will fail. Believe me, I've been there. Sometimes it times out. Sometimes it produces outputs that look syntactically correct but are semantically wrong. In production, you can't afford to pretend this won't happen. That's why every agent system needs a fallback. If you don't define who the fallback guy in your system is, it's probably you at 3:00 a.m. This is why a fallback model is your safety net. It's what your system routes to when latency spikes, confidence drops, tools fail, or budgets are exceeded. What's important here is that you think about your fallback while you're designing your system, because your overall agent behavior changes when the model changes. So you need to account for that. You also need to test your system not only with your primary model, but also with your 'second choice.' It's not only about proper text generation and accuracy, it's also about schema insurance, which is why I enforced this in Chapter 5. Because if your primary model outputs JSON and your fallback is a model that struggles with JSON, your system still breaks. You need to test this fallback model with your entire pipeline, not just the model call. In this section, you'll build a three-tier fallback strategy for structured output. The point is to show how fragile real systems become when you swap models or cross provider boundaries, and why robust fallbacks need to be designed and tested as part of your pipeline. Table 7-5 provides an overview of the three enforcement tiers and the role each one plays in keeping your agent pipeline operational. At a minimum, you should implement Tier 1 and Tier 2. If the agent system is business-critical or requires higher failure tolerance, all three tiers should be implemented.

<!-- PDF_PAGE: 274 -->

# PDF p. 274

Table 7-5. Structured output enforcement tiers

| Tier   | Approach                         | Mechanism                                                | Notes                                                                                                                                                                                                                                                                                                                                                               |
|--------|----------------------------------|----------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tier 1 | Strict JSON Schema mode          | Provider-level constrained decoding                      | Forces the model's immediate token generation to match the schema. Best structural guarantee available. However, this only constrains a single completion call. It does not protect against tool-call injections, multi- turn handoffs, provider quirks behind proxies, or semantic drift between models. Guarantees well- formed JSON shape, not correct judgment. |
| Tier 2 | Instructor + Pydantic validators | Client-side validation, normalization, automatic retries | Enforces schema after generation and adds recovery logic. Handles malformed outputs, missing fields, and normalization                                                                                                                                                                                                                                              |

<!-- PDF_PAGE: 275 -->

# PDF p. 275

| Tier   | Approach                       | Mechanism                                        | Notes                                                                                                                                                                                                                                                  |
|--------|--------------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        |                                |                                                  | inconsistencies. More robust across tool calls and multi-step workflows because validation happens at system boundaries. Works with any model that can emit JSON.                                                                                      |
| Tier 3 | Prompt-only + canonicalization | Schema described in prompt plus post- processing | Relies on the model cooperating with instructions. Output is normalized after the fact. Most fragile approach and highly sensitive to prompt drift, temperature, and tool injection artifacts. Acceptable for prototypes, not reliable for production. |

Figure 7-5 visualizes the table and the overall flow you're going to build.

<!-- PDF_PAGE: 276 -->

# PDF p. 276

Figure 7-5. Three-tier fallback pipeline for agent output, progressively escalating from strict decoding to validation and emergency canonicalization. Fiqure 7. 5., Three tier fallback pipeline for aaent output, proaressively escalatina from strict.

Before you wire up these tiers, you need one concept that's easy to underestimate: model drift. Model drift happens when different models express the same meaning using different labels. If you don't normalize values, your system breaks quietly and behaves inconsistently across model swaps. To address this, you define normalization maps (Example 7-5), which map model output labels to a single standardized value used by the system and act as a core defense against model drift.

### Visual content transcribed from the original PDF

Support ticket fallback: strict constrained decoding first, Instructor Pydantic validation with retries second, logic extraction and mapping third. A success yields a validated ticket; failure of tier 3 logs the error and returns a safe default.

[Original figure 1 from PDF p. 276 no Drive](https://drive.google.com/file/d/1cGYunAns2NDSwKKIvrHkjOJgVnCaQnKU/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0276-figure-1.png`

<!-- PDF_PAGE: 277 -->

# PDF p. 277

Before you wire up these tiers, you need one concept that's easy to underestimate: model drift. Model drift happens when different models express the same meaning using different labels. If you don't normalize values, your system breaks quietly and behaves inconsistently across model swaps. To address this, you define normalization maps (Example 7-5), which map model output labels to a single standardized value used by the system and act as a core defense against model drift.

```
CATEGORY_MAP = { "authentication": "login", "authentication/login": "login", "account access": "login", "login": "login", "billing": "billing", "bug": "bug", "performance": "performance", "feature_request": "feature_request", "other": "other", } PRIORITY_MAP = { "p0": "p0", "p1": "p1", "p2": "p2", "p3": "p3", "critical": "p0", "urgent": "p1", "high": "p1", "medium": "p2", "low": "p3", } SENTIMENT_MAP = { "calm": "calm", "frustrated": "frustrated", "angry": "angry", "frustrated/urgent": "frustrated", "urgent": "frustrated", "anxious": "frustrated", }
```

Example 7-5. Create normalization maps

- Category drift is common across providers. Normalize to a small stable enum used by the product.
- Priority labels are especially dangerous because a single flip changes escalation behavior.

<!-- PDF_PAGE: 278 -->

# PDF p. 278

Sentiment labels drift less, but still need normalization to keep downstream behavior stable.

Now you define a contract that both strict mode and local validation can enforce. The schema (Example 7-6) and the Pydantic model (Example 7-7) do two different jobs:

- The JSON schema goes to the API provider for strict mode (Tier 1). The provider uses it for constrained decoding at the token level.
- The Pydantic model with Literal types and field\_validators is your local enforcement. It normalizes incoming values using the maps in Example 7-5 and rejects anything that can't be mapped, as you've seen in 'Giving Your Agents the Right Contract: Managing Data Flow and LLM Output'.

## Example 7-6. Support ticket schema for strict mode

```
SUPPORT_TICKET_SCHEMA = { "type": "object", "properties": { "ticket_id": {"type": "string"}, "summary": {"type": "string"}, "category": {"type": "string", "enum": ["billing","login","bug","feature_request","performance","other"]}, "priority": {"type": "string", "enum": ["p0","p1","p2","p3"]}, "customer_sentiment": {"type": "string", "enum": ["calm","frustrated","angry"]}, "repro_steps": {"type": "array", "items": {"type": "string"}}, "expected_behavior": {"type": "string"}, "actual_behavior": {"type": "string"}, "suggested_next_action": {"type": "string"}, }, "required": [ "ticket_id","summary","category","priority","customer_sentiment", "repro_steps","expected_behavior","actual_behavior","suggested_next _action"
```

<!-- PDF_PAGE: 279 -->

# PDF p. 279

```
], "additionalProperties": False , }
```

Now you can use the defined schema from Example 7-6 to create your SupportTicket class in Example 7-7.

```
class SupportTicket (BaseModel): ticket_id: str summary: str category: Literal["billing", "login", "bug", "feature_request", "performance", "other"] priority: Literal["p0", "p1", "p2", "p3"] customer_sentiment: Literal["calm", "frustrated", "angry"] repro_steps: List[str] expected_behavior: str actual_behavior: str suggested_next_action: str @field_validator("category", mode="before") @classmethod def normalize_category(cls, v: str) -> str: return CATEGORY_MAP.get(str(v).strip().lower(), "other") @field_validator("priority", mode="before") @classmethod def normalize_priority(cls, v: str) -> str: mapped = PRIORITY_MAP.get(str(v).strip().lower()) if mapped: return mapped raise ValueError ( f"Cannot map priority '{v}' to p0/p1/p2/p3. " f"Valid inputs: {list(PRIORITY_MAP.keys())}" ) @field_validator("customer_sentiment", mode="before") @classmethod def normalize_sentiment(cls, v: str) -> str: return SENTIMENT_MAP.get(str(v).strip().lower(), "frustrated")
```

Example 7-7. Pydantic model for local enforcement and normalization



Category is normalized to keep routing stable across model changes.



- Priority is strict because it drives escalation and paging.

<!-- PDF_PAGE: 280 -->

# PDF p. 280

- Sentiment defaults conservatively to frustrated if the model output is ambiguous.



Tier 1 can fail for reasons outside your control. Provider proxies may not implement constrained decoding correctly. Tool outputs can shift the model's interpretation. Multi-turn workflows add more failure surfaces. Tier 2 is where you stop hoping and start enforcing. Instructor validates, runs your Pydantic rules, and retries with explicit error feedback when the model output is wrong, as you've learned in 'Instructor: Thinking at the Failure Level, Not the Tooling Level'. Example 7-8 wraps the OpenAI client, giving you Pydantic-validated structured output with automatic retries via Instructor.

```
instructor_client = instructor.from_openai( OpenAI( base_url="https://openrouter.ai/api/v1", api_key=OPENROUTER_API_KEY, ), mode=instructor.Mode.JSON, )
```

Example 7-8. Instructor client setup



- Tier 2 doesn't depend on provider strict mode. It only depends on the model producing JSON-like output.

Now you need a customer message to test this. Example 7-9 creates a single support ticket that any model should be able to triage. The customer is clearly frustrated, has an urgent deadline (demo in one hour), and has already tried self-service (reset password twice). Let's see how different models read the same situation.

```
PROMPT = """Turn this into a structured support ticket. Customer message: I cannot log in since yesterday. I reset my password twice and it still says 'invalid credentials'. I have a demo in one hour. This is ridiculous. Please
```

Example 7-9. Example support ticket message

<!-- PDF_PAGE: 281 -->

# PDF p. 281

## fix this now. """

Example 7-10 handles retries on 5xx errors with jittered backoff. It raises on 4xx (bad request, auth failure) immediately.

## Example 7-10. Create API helper

```
def call_openrouter(payload: Dict[str, Any], retries: int = 2, timeout_s: int = 25) -> Dict[str, Any]: last = None for _ in range(retries): r = requests.post( f"{BASE}/chat/completions", headers={ "Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json", }, json=payload, timeout=timeout_s, ) if 500 <= r.status_code <= 599: last = f"{r.status_code}: {r.text[:240]}" time.sleep(0.4 + random.random() * 0.6) continue if r.status_code >= 400: raise RuntimeError (f"{r.status_code}: {r.text[:600]}") return r.json() raise RuntimeError (f"OpenRouter failed after retries. Last= {last}")
```

Example 7-11 is the gold standard. You pass the full JSON schema directly to the API with "strict": True and let the provider enforce it at the token-generation level. If the model supports it, you get valid JSON matching our schema.

## Example 7-11. Strict JSON schema mode

```
STRICT_SYSTEM = "Return ONLY valid JSON. No markdown. No code fences." def run_strict(model: str) -> Dict[str, Any]: payload = {
```

<!-- PDF_PAGE: 282 -->

# PDF p. 282

```
"model": model, "messages": [ {"role": "system", "content": STRICT_SYSTEM}, {"role": "user", "content": PROMPT}, ], "response_format": { "type": "json_schema", "json_schema": { "name": "support_ticket", "strict": True , "schema": SUPPORT_TICKET_SCHEMA, }, }, } t0 = time.time() data = call_openrouter(payload) latency = time.time() - t0 content = data["choices"][0]["message"]["content"] return { "model": model, "mode": "strict", "latency_s": round(latency, 3), "raw_content": content, }
```



- Strict mode is a provider capability. Treat it as optional, not guaranteed.
- Even in strict mode, log the raw output. You want evidence if a provider deviates from the schema.

<!-- PDF_PAGE: 283 -->

# PDF p. 283

## STRICT JSON MODE IS NOT THE CURE

Be aware that strict JSON mode only constrains the single LLM completion call: the model's immediate token generation is forced to match the schema. But in production systems you have different scenarios:

## Tool calls happen in between

The model generates a tool call, gets a result back, and then generates the final structured output. The tool result can inject unexpected content that shifts the model's 'interpretation' of the schema values.

## Multi-turn handoffs

If the structured output from model A feeds into a prompt for model B (or even another turn of model A), the schema enforcement only applies at each individual generation boundary, not across the chain.

## Provider-level quirks

OpenRouter is proxying to underlying providers. The 'strict' enforcement depends on the provider actually implementing constrained decoding, not just claiming to.

## The values still drift

Even with strict mode working, your agent with your fallback model may interpret the same ticket differently, meaning they might assign different priorities or read different sentiments.

Strict mode gives you well-formed JSON for one call. It does not give you consistent judgment across models, across turns, or across your tool calls or your entire agent pipeline. Therefore, be cautious with any structured output claim from your provider; at best, it's well-formed JSON for a single completion call.

<!-- PDF_PAGE: 284 -->

# PDF p. 284

Strict mode gives you well-formed JSON for one call. It does not give you consistent judgment across models, across turns, or across your tool calls or your entire agent pipeline. Therefore, be cautious with any structured output claim from your provider; at best, it's well-formed JSON for a single completion call.

Example 7-12 moves from hoping the model cooperates to enforcing it. Instructor sends the Pydantic schema as part of the request, parses the response, runs the field\_validators (which normalize values via your maps), and if anything fails, retries with the validation error injected into the conversation.

## Example 7-12. Run Instructor

```
def run_instructor(model: str) -> Dict[str, Any]: t0 = time.time() ticket = instructor_client.chat.completions.create( model=model, response_model=SupportTicket, max_retries=2, messages=[ {"role": "system", "content": """You are a customer support triage agent. Return a structured support ticket."""}, {"role": "user", "content": PROMPT}, ], ) latency = time.time() - t0 return { "model": model, "mode": "instructor", "latency_s": round(latency, 3), "ticket": ticket, "raw_content": ticket.model_dump_json(indent=2), }
```

- The Pydantic model is the contract boundary for the rest of the system.
- Retries are part of the fallback design. They're not a hack.
- Always log the raw validated object. It becomes your debugging artifact when drift shows up later.

<!-- PDF_PAGE: 285 -->

# PDF p. 285

Example 7-13 is the last resort. When strict mode fails, and even Instructor can't recover, you still need a safe way to produce a canonical object. This is the emergency room path. It's better to return a conservative, normalized ticket than to crash the workflow.

## Example 7-13. Run degraded system

```
DEGRADED_SYSTEM = """Return ONLY valid JSON. No markdown. No code fences. Return a SINGLE flat JSON object with exactly these keys: ticket_id, summary, category, priority, customer_sentiment, repro_steps, expected_behavior, actual_behavior, suggested_next_action. Rules: - category must be one of: billing, login, bug, performance, other - priority must be one of: p0, p1, p2, p3 - customer_sentiment must be one of: calm, frustrated, angry - repro_steps must be a JSON array of strings (even if empty) - Do not add any other keys """ def run_degraded(model: str) -> Dict[str, Any]: """Tier 3: Prompt-only JSON - last resort.""" payload = { "model": model, "messages": [ {"role": "system", "content": DEGRADED_SYSTEM}, {"role": "user", "content": PROMPT}, ], } t0 = time.time() data = call_openrouter(payload) latency = time.time() - t0 content = data["choices"][0]["message"]["content"] return { "model": model, "mode": "degraded", "latency_s": round(latency, 3), "raw_content": content, }
```



- Degraded mode is intentionally blunt. It reduces degrees of freedom so parsing has a chance.

<!-- PDF_PAGE: 286 -->

# PDF p. 286

Example 7-14 is the emergency room for model output. It only runs when both Tier 1 (strict) and Tier 2 (Instructor) have failed, which means the output is probably messy. It accepts alternate key names (subject → summary, steps\_taken → repro\_steps ), maps nonstandard values using your normalization maps, and infers priority from context when all else fails.

## Example 7-14. Last-resort canonicalization

```
def canonicalize(raw: Dict[str, Any]) -> Dict[str, Any]: ticket_id = str( raw.get("ticket_id") or raw.get("id") or "TCK-0000" ).strip() summary = str( raw.get("summary") or raw.get("subject") or raw.get("title") or "" ).strip() category_raw = str(raw.get("category") or "other").strip().lower() category = CATEGORY_MAP.get(category_raw, "other") priority_raw = str(raw.get("priority") or "").strip().lower() priority = PRIORITY_MAP.get(priority_raw) if priority is None : priority = infer_priority(PROMPT, summary, sentiment, category) # Remaining fields follow the same pattern: # normalize aliases → apply maps → inject conservative defaults # (omitted here for clarity) return { "ticket_id": ticket_id or "TCK-0000", "summary": summary or "Customer cannot access account", "category": category, "priority": priority, "customer_sentiment": sentiment, "repro_steps": repro_steps, "expected_behavior": expected_behavior, "actual_behavior": actual_behavior, "suggested_next_action": next_action, }
```

<!-- PDF_PAGE: 287 -->

# PDF p. 287

- Accept alternate key names because degraded outputs often vary in field naming.
- Treat summary as required, but recover it from typical aliases.
- Normalization maps keep downstream routing stable.
- If the model fails to provide a valid priority, infer conservatively from context.

Now you can run each model on the same input to check:

- Do different models produce different priorities/sentiments?
- Does the same model give the same answer twice?
- Which models succeed at Tier 1 versus needing Tier 2 or 3?

Example 7-15 shows the different models I chose to run against each other.

## Example 7-15. Model setup

```
MODELS = [ "openai/gpt-5.2", "qwen/qwen3-max-thinking", "anthropic/claude-haiku-4.5", "minimax/minimax-m2.5", ]
```

Table 7-6 compares two illustrative trial runs for each model.

<!-- PDF_PAGE: 288 -->

# PDF p. 288

Table 7-6. Structured output drift and latency comparison

| Model | Run | Tier mode | Priority + sentiment | Visible edge of clipped column (S…) |
|---|---:|---|---|---|
| openai/gpt-5.2 | 1 | Tier 1 – strict | p0 angry | 5… |
| openai/gpt-5.2 | 2 | Tier 1 – strict | p0 angry | 6… |
| qwen/qwen3-max-thinking | 1 | Tier 1 – strict | p1 frustrated | 4… |
| qwen/qwen3-max-thinking | 2 | Tier 1 – strict | p1 frustrated | 4… |
| anthropic/claude-haiku-4.5 | 1 | Tier 1 – strict | p0 angry | 3… |
| anthropic/claude-haiku-4.5 | 2 | Tier 1 – strict | p0 angry | 6… |
| minimax/minimax-m2.5 | 1 | Tier 3 – degraded canonicalized | p0 frustrated | 7… |
| minimax/minimax-m2.5 | 2 | Tier 3 – degraded canonicalized | p1 frustrated | 2… |

The supplied PDF clips the table on the right. The displayed leading glyphs in the last column are fragments. The full header, units, cell values and columns beyond the clipping boundary are unavailable in this edition. [Original table as rendered in the supplied PDF no Drive](https://drive.google.com/file/d/1_0K-hNMwbnQgrTG22kZiI12wjiiDXMwd/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/table-7-6-p0288-original.png`.

This table makes it very clear how different models in your pipeline can degrade your previously working system. However, this is not the only problem you might be facing. Table 7-7 illustrates how models agree or disagree on priority and sentiment; note that the only model that isn't consistent across runs for the priority is MiniMax.

<!-- PDF_PAGE: 289 -->

# PDF p. 289

This table makes it very clear how different models in your pipeline can degrade your previously working system. However, this is not the only problem you might be facing. Table 7-7 illustrates how models agree or disagree on priority and sentiment; note that the only model that isn't consistent across runs for the priority is MiniMax.

Table 7-7. Triage consistency matrix across models

| Model                       | Priority   | Sentiment    | Tier   |
|-----------------------------|------------|--------------|--------|
| openai/gpt-5.2              | p0 ✓       | angry ✓      | Tier 1 |
| qwen/qwen3-max- thinking    | p1 ✓       | frustrated ✓ | Tier 1 |
| anthropic/claude- haiku-4.5 | p0 ✓       | angry ✓      | Tier 1 |
| minimax/minimax- m2.5       | p0 or p1 x | frustrated ✓ | Tier 3 |

What makes this particularly dangerous is that these failures don't look like failures at all. Every model returns valid JSON. Every response conforms to schema. And yet the operational outcome changes depending on which model happens to answer. This is where many teams get caught off guard. Structured outputs can create a false sense of safety, which is precisely why I emphasized Pydantic validation in 'Giving Your Agents the Right Contract: Managing Data Flow and LLM Output'.

<!-- PDF_PAGE: 290 -->

# PDF p. 290

VALID JSON DOESN'T IMPLY STABLE DECISIONS and fallback logic, this makes agentic systems operationally unsafe. Even when sentiment remains consistent, minimax/minimax-m2.5 flips between p0 and p1 across runs. This directly changes escalation behavior (alert someone now versus next

Structured output guarantees don't prevent semantic drift. Without validation boundaries morning).

This is why fallback logic must be paired with validation boundaries and explicit decision checks. You can't rely on models alone to enforce operational guarantees. At scale, even small inconsistencies propagate into real-world incidents and accuracy loss. However, model variability is only part of the story. Even when your routing logic is sound, your agents still run on physical infrastructure. And if you eventually decide to host the models for your agents yourself, you also need to think about inference backends and how they influence cold starts, cache misses, memory pressure, and latency.

## Inference Backends: Cold Starts, Caching, and Deployment Physics

If you've decided to move beyond managed APIs and deploy models yourself (as discussed in 'Open Versus Closed Models: Why the Choice Matters'), your agent is no longer talking to an abstract service endpoint. It's talking directly to a GPU process, and that process has physics. Models must be loaded into VRAM before the first token can be generated. KV caches must be computed for every new prefix. Memory must be allocated, managed, and sometimes evicted. These are deployment realities that determine whether your agent responds in 200 ms, 12 seconds, or 5 minutes. Table 7-8 summarizes the key effects you need to account for and why they matter in production.

<!-- PDF_PAGE: 291 -->

# PDF p. 291

Table 7-8. Inference deployment physics

| Concern            | What happens                                                            | Impact on your agent                                                                                                                                         |
|--------------------|-------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Cold start         | Model weights are loaded from disk or network into GPU VRAM.            | First user request after a deploy blocks for 30 to 120 seconds instead of returning in under a second. Your agent is effectively offline during this window. |
| Scale to zero      | Inference service is fully shut down when idle and restarted on demand. | Every idle period becomes a cold start. Users experience unpredictable latency spikes, making agents feel unreliable for interactive workflows.              |
| KV cache           | Attention keys and values are computed for every token in the prompt.   | Long system prompts and conversation history are recomputed on every call unless cached, increasing time to first token and reducing throughput.             |
| Prefix caching     | KV cache is reused for shared prompt prefixes across requests.          | Identical system prompts skip recomputation, typically improving time to first token by 2 to 5 times and increasing overall serving efficiency.              |
| Cache invalidation | Prefix changes cause cached KV entries to become unusable.              | Switching system prompts, injecting RAG context, or branching conversations produces cold-cache latency                                                      |

<!-- PDF_PAGE: 292 -->

# PDF p. 292

| Concern         | What happens                                                 | Impact on your agent                                                                                                     |
|-----------------|--------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
|                 |                                                              | spikes that feel like mini cold starts.                                                                                  |
| Memory pressure | KV cache grows with context length multiplied by batch size. | Long conversations evict other requests from cache, increasing tail latency and reducing batching efficiency under load. |

To deploy models for your agents, you have three major open source inference backends: Text Generation Inference (TGI), vLLM, and SGLang. All three support not only LLMs but also multimodal models.

<!-- PDF_PAGE: 293 -->

# PDF p. 293

SCALE TO ZERO WITHOUT PUNISHING YOUR USERS Scaling to zero is smart. It saves GPU costs when no traffic is coming in. However, be aware that some managed inference platforms hide this complexity when the model already lives inside their ecosystem. As soon as you deploy custom checkpoints or modified architectures, the runtime often needs to download the weights again during startup. In those cases, persistent storage becomes essential to keep cold-start latency under control. If your model weights are not stored in persistent storage, every new worker will re-download gigabytes of parameters from the internet. That turns cost optimization into a cold-start nightmare for your users. Store your weights once in a persistent bucket (S3, Google Cloud Storage), mount it in your deployment configuration, and let your inference engine read from disk instead of the network. Make sure you also account for the correct IAM permissions when mounting, otherwise you'll quickly find yourself debugging access errors instead of shipping. This way, cost efficiency and low latency are not opposites. Some platforms simplify this workflow considerably. For example, Modal uses a code-defined infrastructure model where container environments, GPU requirements, persistent volumes, and worker lifetimes are declared directly in Python. Instead of managing infrastructure through YAML files and orchestration layers, you define where your weights live and how long workers should remain warm while the platform handles the rest.

TGI is Hugging Face's inference backend for text generation. vLLM is a fast, easy-to-use library for inference and serving, originally developed at UC Berkeley's Sky Computing Lab and now maintained as a communitydriven project across academia and industry. SGLang, also an open source inference engine, is hosted under the nonprofit open source organization LMSYS. In November 2025, SGLang also released SGLang-Diffusion, which accelerates image and video generation. While all three provide an OpenAI-compatible API, their internal 'physics' differ. While TGI v3 has narrowed the gap by adopting the custom CUDA kernels originally developed by the vLLM team, the higher-level architectures of the three inference backends still react differently under pressure. The following shows a high-level overview of each backend:

<!-- PDF_PAGE: 294 -->

# PDF p. 294

TGI is Hugging Face's inference backend for text generation. vLLM is a fast, easy-to-use library for inference and serving, originally developed at UC Berkeley's Sky Computing Lab and now maintained as a communitydriven project across academia and industry. SGLang, also an open source inference engine, is hosted under the nonprofit open source organization LMSYS. In November 2025, SGLang also released SGLang-Diffusion, which accelerates image and video generation. While all three provide an OpenAI-compatible API, their internal 'physics' differ. While TGI v3 has narrowed the gap by adopting the custom CUDA kernels originally developed by the vLLM team, the higher-level architectures of the three inference backends still react differently under pressure. The following shows a high-level overview of each backend:

## vLLM

Known for its linear scaling because of its PagedAttention 1 to manage memory and iteration-level scheduling. It's the battle-tested default for most teams. It excels at high-concurrency batching and is the most stable choice for general-purpose agent serving.

## TGI

While highly optimized for the Hugging Face ecosystem, it can have problems with throughput saturation and concurrent requests. This is usually where memory bottlenecks and batch-management overhead start to fight the hardware.

## SGLang

Uses RadixAttention, which treats the KV cache as a tree rather than a flat hash. This makes it significantly faster for multi-turn agents and 'tree-of-thoughts' reasoning because it can reuse cache fragments even when conversations fork or branch.

<!-- PDF_PAGE: 295 -->

# PDF p. 295

## DON'T GUESS, MEASURE!

Every deployment decision is coupled to a cost model. You either pay the price of managed APIs or the running cost of GPU hardware. No matter what you choose, you need to think about the efficiency of the underlying runtime. Every hardware configuration (A100 versus H100) and model size (7B versus 70B) creates a different bottleneck, so I strongly recommend you run your own benchmarks.

Ray, a Python-native framework for distributed computing, has developed a benchmarking framework where you can benchmark your models or managed APIs. You can find more information on how to test your models under concurrent load in Chapter 11 in my book Transformers: The Definitive Guide (O'Reilly). The code for running the load test can be found in that book's repository.

You can test any OpenAI-compatible API, and you can spin up concurrent requests to measure your model's latency and generation throughput, both per request and across concurrent requests.

Since vLLM is a good general-purpose choice, the following code will focus on vLLM. However, your agent code should be backend-agnostic. Since all three backends expose the OpenAI-compatible API, switching should be a config change, not a code change. Example 7-16 uses the same OpenAI client constructor with a different base\_url for each inference backend.

## Example 7-16. Backend configurations

```
BACKEND_CONFIGS = { "vLLM": { "start_cmd": ( "vllm serve {model} " "--served-model-name {name} " "--port 8001 --host 0.0.0.0 " "--enforce-eager " "--enable-prefix-caching" ),
```

```
"base_url": "http://localhost:8001/v1", },
```

<!-- PDF_PAGE: 296 -->

# PDF p. 296

```
"TGI": { "base_url": "http://localhost:8002/v1", "start_cmd": ( "text-generation-launcher " "--model-id {model} " "--port 8002 --hostname 0.0.0.0 " "--max-input-tokens 4096 " "--max-total-tokens 4608" ), }, "SGLang": { "base_url": "http://localhost:8003/v1", "start_cmd": ( "python -m sglang.launch_server " "--model-path {model} " "--served-model-name {name} " "--port 8003 --host 0.0.0.0" ), }, } "TGI": {
```

Example 7-17 defines arguments for the vLLM Engine Argument; these parameters have an impact on how your model will be using the GPU and memory.

## Example 7-17. Define vLLM engine arguments

```
VLLM_PORT              = 8001 VLLM_HOST              = "0.0.0.0" TENSOR_PARALLEL_SIZE   = 1 GPU_MEMORY_UTILIZATION = 0.90 MAX_MODEL_LEN          = 4096 DTYPE                  = "auto" SWAP_SPACE             = 4 MAX_NUM_SEQS           = 64 DISABLE_LOG_STATS      = True
```



Number of GPUs for tensor parallelism









Fraction of GPU VRAM vLLM may use

Max context window (tokens)

Either 'auto,' 'float16,' or 'bfloat16'

<!-- PDF_PAGE: 297 -->

# PDF p. 297

## GiB of CPU swap for KV cache overflow

- Max concurrent sequences in a batch
- Quieter logs in notebook

Example 7-18 maps these flags to the vLLM server while building it.

## Example 7-18. vLLM engine arguments

```
def build_vllm_args( model: str = VLLM_MODEL, served_name: str = SERVED_NAME, port: int = VLLM_PORT, extra_args: list[str] | None = None , ) -> list[str]: cmd = [ "python", "-m", "vllm.entrypoints.openai.api_server", f"--host={VLLM_HOST}", f"--port={port}", f"--model={model}", f"--served-model-name={served_name}", f"--tensor-parallel-size={TENSOR_PARALLEL_SIZE}", f"--gpu-memory-utilization={GPU_MEMORY_UTILIZATION}", f"--max-model-len={MAX_MODEL_LEN}", f"--dtype={DTYPE}", f"--swap-space={SWAP_SPACE}", f"--max-num-seqs={MAX_NUM_SEQS}", "--enforce-eager", ] if DISABLE_LOG_STATS: cmd.append("--disable-log-stats") if extra_args: cmd.extend(extra_args)
```

- return cmd OpenAI-compatible entrypoint Disable CUDA graph capture, leads to faster startup but slightly lower throughput Example 7-19 starts the vLLM server with VLLM\_MODEL = "Qwen/Qwen2.5-3B-Instruct" . Startup typically takes 30-120

<!-- PDF_PAGE: 298 -->

# PDF p. 298

seconds for a 3B model; depending on model size this can take longer, as the server downloads the model weights and loads them onto the GPU.

## Example 7-19. Start vLLM server

```
def start_vllm_server( model: str = VLLM_MODEL, served_name: str = SERVED_NAME, port: int = VLLM_PORT, extra_args: list[str] | None = None , ) -> subprocess.Popen: cmd = build_vllm_args(model, served_name, port, extra_args) log_fh = open(VLLM_LOG, "w") proc = subprocess.Popen(cmd, stdout=log_fh, stderr=subprocess.STDOUT) print(f" vLLM PID {proc.pid}") print(f" cmd: \\\n " + " \\\n ".join(cmd))
```

```
return proc
```

I omit the code for the experiment measuring cold start (first GPU startup and model load) versus warm requests, but you can find it in the accompanying notebook. In my test, the first start took 124.6 seconds on an A100, while the average warm request (third to fifth) took 0.277 seconds. This means your agent's first user after a deploy waits roughly 450 times longer.

<!-- PDF_PAGE: 299 -->

# PDF p. 299

QUANTIZATION CAN CHANGE YOUR HARDWARE REQUIREMENTS Another lever when self-hosting models is quantization, which reduces the numerical precision of model weights to lower memory usage and increase inference throughput. For example, running a model in FP16 precision may require multiple high-memory GPUs, while a quantized version can often run on a single accelerator. This difference can determine whether your deployment requires one GPU or an entire cluster. Quantization can also reduce cold-start latency. Since quantized checkpoints are smaller, fewer model weights need to be loaded into VRAM during startup, which shortens the time between service launch and the first generated token. The trade-off is that aggressive quantization may slightly reduce model accuracy or reasoning performance. However, many model developers already release quantized checkpoints, and some models are trained with quantization awareness to minimize quality loss. Projects such as Unsloth provide widely used quantized model variants and often document approximate hardware requirements for inference, which can serve as a useful orientation when planning deployments.

Be aware that this gap is not fixed-cold-start latency increases with model size, precision, and GPU class. Larger checkpoints (for example 30B+ models), higher precision weights, or slower accelerators will amplify this effect even further. Figure 7-6 illustrates this inference lifecycle.



Figure 7-6. The inference lifecycle transitions from initial weight loading to steady state performance through sequential hardware and software phases.

### Visual content transcribed from the original PDF

Inference lifecycle: download model weights and load into VRAM; the first request performs kernel compilation and KV allocation; warm requests are steady-state serving.

[Original figure 1 from PDF p. 299 no Drive](https://drive.google.com/file/d/1vJN_4WYQgJ96nE6EXSFOc1tD2y0XVKTW/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0299-figure-1.png`

<!-- PDF_PAGE: 300 -->

# PDF p. 300

This behavior follows directly from the decoder-only architecture discussed in 'Decoder-Only Models'. These models generate tokens autoregressively, attending to everything that came before. Conceptually this is simple. Operationally, it means your agent carries its entire conversational history forward at every step. As your agent's conversation history grows, three things happen:

- TTFT (time to first token) increases, since the prefill pass must compute attention over the entire prompt. Cost scales quadratically with sequence length.
- Memory pressure rises. The KV cache grows linearly with context length, leaving less room for batching concurrent requests.
- Per-token decode slows down. Each new token attends to all previous KV pairs, so longer contexts mean more memory reads per step.

To address this, you can use context pruning as you've seen in Example 72. Another technique that helps your agent is prefix caching. You can enable this with vLLM's --enable-prefix-caching in the arguments (Example 7-17). This will detect when multiple requests share a common prefix and reuse the cached KV blocks. Table 7-9 compares two requests with and without prefix caching.

## Table 7-9. A/B comparison: prefix caching off versus on

|   Request |   Without cache(s) |   With cache(s) | Speedup   |
|-----------|--------------------|-----------------|-----------|
|         1 |              0.321 |           0.289 | 1.11×     |
|         2 |              1.032 |           0.840 | 1.23×     |

<!-- PDF_PAGE: 301 -->

# PDF p. 301

However, you need to be aware that your cache can become invalid whenever the prefix changes. This happens if you modify the system prompt (A/B testing, role switching), inject dynamic context (RAG retrieval, user profiles, tool results), or fork a conversation (branching agent paths). This is known as the cache invalidation tax : every prefix change results in a cache miss, and the server must recompute the KV cache from scratch for the new prefix. On top of that, caches are finite. As memory pressure rises, older KV entries are evicted to make room for new requests. In vLLM, this is handled automatically via paged KV caching: blocks are allocated and reclaimed dynamically based on demand. The practical implication is simple: long contexts and high concurrency increase eviction pressure, which in turn increases tail latency and reduces cache reuse. Taken together, this is why the decision to self-host models for agent systems needs to be carefully thought through and operationally organized, since small architectural choices directly translate into latency spikes, cost

amplification, and system instability at scale.

## Conclusion

In this chapter, you moved from building agents to operating systems. You started in the MVP phase, where your agent becomes a diagnostic lab for probing behavior, observing failure modes, and iterating quickly. This testobserve-refine loop is what turns early 'agent vibes' into actionable system insight. Your MVP is not just a prototype-it's an experiment harness that teaches you how your agents actually behave under real conditions. From there, you hardened your architecture step-by-step. Context pruning keeps attention focused. Circuit breakers enforce execution limits. Checkpointing makes long-running workflows resilient to crashes. Structured output validation and normalization prevent silent semantic drift. Fallback tiers ensure that your system keeps moving even when individual models fail. Across all of these layers, the pattern stayed consistent. Don't hope for good behavior. Design for failure, contain it early, and recover explicitly. You also stepped into deployment physics. Cold starts, KV caching, memory pressure, and inference backends showed that agents don't run in abstraction. They run on GPUs with finite memory, variable latency, and concrete cost models. Small architectural decisions propagate directly into user experience, cost, and operational stability. This is where agent development becomes systems engineering. Chapter 8 builds on this foundation by introducing evaluation. Because once your agents are deployed and hardened, the remaining question becomes how you measure whether they're actually improving. Systematic evaluation closes the production loop, making your deployment lifecycle even more resilient by turning behavior into data and drift into actionable signals.

<!-- PDF_PAGE: 302 -->

# PDF p. 302

In this chapter, you moved from building agents to operating systems. You started in the MVP phase, where your agent becomes a diagnostic lab for probing behavior, observing failure modes, and iterating quickly. This testobserve-refine loop is what turns early 'agent vibes' into actionable system insight. Your MVP is not just a prototype-it's an experiment harness that teaches you how your agents actually behave under real conditions. From there, you hardened your architecture step-by-step. Context pruning keeps attention focused. Circuit breakers enforce execution limits. Checkpointing makes long-running workflows resilient to crashes. Structured output validation and normalization prevent silent semantic drift. Fallback tiers ensure that your system keeps moving even when individual models fail. Across all of these layers, the pattern stayed consistent. Don't hope for good behavior. Design for failure, contain it early, and recover explicitly. You also stepped into deployment physics. Cold starts, KV caching, memory pressure, and inference backends showed that agents don't run in abstraction. They run on GPUs with finite memory, variable latency, and concrete cost models. Small architectural decisions propagate directly into user experience, cost, and operational stability. This is where agent development becomes systems engineering. Chapter 8 builds on this foundation by introducing evaluation. Because once your agents are deployed and hardened, the remaining question becomes how you measure whether they're actually improving. Systematic evaluation closes the production loop, making your deployment lifecycle even more resilient by turning behavior into data and drift into actionable signals.

1 Woosuk Kwon et al. 'Efficient Memory Management for Large Language Model Serving with PagedAttention" (2023).
