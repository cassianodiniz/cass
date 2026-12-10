# Agent Memory: How Persistence Turns Agents into Evolving Systems

<!-- PDF_PAGE: 375 -->

# PDF p. 375

## Chapter 10. Agent Memory: How Persistence Turns Agents into Evolving Systems

At the beginning of this book, you learned that agents aren't magic, but rather carefully engineered state machines. This will become even more obvious throughout this chapter on agent memory. Because agents don't inherently remember anything, you need to intentionally add memory. Memory is the bridge between a clueless agent that won't even remember your name from the beginning of a conversation, and a strategic multi-step system that knows your preferences and builds on them. Let's start with a simple interaction to illustrate how amnesiac agents behave without memory. I created a LangGraph agent and started a conversation where I told it my first name and that I'm writing a chapter on agent memory. This was its response: Hi Nicole. Good luck writing your chapter on memory in AI agents. Then, right after this, I asked it: What is my name? , to which it answered: I don't know your name from this chat. If you tell me what you'd like me to call you, I'll use it. That might seem funny at first, but this truly shows how powerful memory is for agents. And depending on the memory type, your agent system will behave differently because memory isn't just about how your agents use their filesystem to store and retrieve information; it's about how they persist information across conversations and learn or forget about user preferences, instructions, or project context. This is what allows your agent system to evolve. Without memory, every interaction starts from zero. With memory, your system can accumulate context, update stored information over time, and adapt to users, workflows, and environments when memory is validated and maintained properly.

<!-- PDF_PAGE: 376 -->

# PDF p. 376

At the beginning of this book, you learned that agents aren't magic, but rather carefully engineered state machines. This will become even more obvious throughout this chapter on agent memory. Because agents don't inherently remember anything, you need to intentionally add memory. Memory is the bridge between a clueless agent that won't even remember your name from the beginning of a conversation, and a strategic multi-step system that knows your preferences and builds on them. Let's start with a simple interaction to illustrate how amnesiac agents behave without memory. I created a LangGraph agent and started a conversation where I told it my first name and that I'm writing a chapter on agent memory. This was its response: Hi Nicole. Good luck writing your chapter on memory in AI agents. Then, right after this, I asked it: What is my name? , to which it answered: I don't know your name from this chat. If you tell me what you'd like me to call you, I'll use it. That might seem funny at first, but this truly shows how powerful memory is for agents. And depending on the memory type, your agent system will behave differently because memory isn't just about how your agents use their filesystem to store and retrieve information; it's about how they persist information across conversations and learn or forget about user preferences, instructions, or project context. This is what allows your agent system to evolve. Without memory, every interaction starts from zero. With memory, your system can accumulate context, update stored information over time, and adapt to users, workflows, and environments when memory is validated and maintained properly.

## MEMORY POISONING IS NOT JUST PROMPT INJECTION

'From Untrusted Input to Trusted Memory' 1 shows why memory poisoning deserves its own threat model. The risk is not only that an agent sees a malicious instruction once, but the risk is also that untrusted content gets written into memory and later returns as trusted context. The paper introduces MPBench for testing memory poisoning attacks and shows an important pattern: agents that write and retrieve memory aggressively can become easier to exploit. Existing prompt-injection defenses also don't fully cover this problem, because the attack moves from the prompt into the agent's persistent state.

You already know by now that I'll be upfront with you. So, I want to be clear from the beginning that this chapter won't be about retrievalaugmented generation (RAG) to avoid misconceptions. Even though RAG can be treated as a way to add memory to agents, it's only one approach. RAG allows an agent to retrieve relevant information from an external store, but it doesn't inherently give the agent continuity or awareness of past interactions. Memory in agent systems is broader. It can include shortterm conversational state, long-term stored information, user preferences, intermediate results, and even learned behaviors. Whether this is implemented through vector databases, filesystems, checkpointers, or structured state, the underlying idea is the same: the agent must be able to persist and reuse information across steps. Table 10-1 shows an overview of the memory types covered in this chapter.

<!-- PDF_PAGE: 377 -->

# PDF p. 377

Table 10-1. Memory types in agent systems

| Memory type                        | What it stores                                                                                         | Why it matters                                                                                       |
|------------------------------------|--------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| Short-term memory (working memory) | Current conversation state, recent messages, intermediate steps                                        | Allows the agent to stay coherent within a single interaction and avoid losing context between steps |
| Long-term memory                   | Persisted information across sessions such as user preferences, past interactions, or stored knowledge | Enables continuity across conversations and personalization over time                                |
| Episodic memory                    | Specific past interactions or events (such as previous conversations, decisions, outcomes)             | Allows the agent to recall what happened before and use it as context for future reasoning           |
| Semantic memory                    | General knowledge, facts, documents, embeddings, or structured information about the world             | Provides factual grounding and domain knowledge, often accessed via retrieval mechanisms such as RAG |
| Procedural memory                  | Patterns, instructions, workflows, or learned behaviors                                                | Enables consistent execution of tasks and improvement over time                                      |

<!-- PDF_PAGE: 378 -->

# PDF p. 378

| Memory type   | What it stores   | Why it matters                     |
|---------------|------------------|------------------------------------|
|               |                  | without redefining logic each step |

In general, you can think of memory in two parts: short-term and long-term. Short-term memory is your conversation state, for example your messages , checkpointer , or thread\_id . This is what allows the agent to stay coherent within a single interaction. Long-term memory stores semantic facts, episodic examples, and procedural instructions in namespaced store keys. This is what allows the agent to persist knowledge and behavior across interactions. You usually want a 'three-legged stool' of agent state:

## Short-term

What's happening right now (messages, threads)

## Long-term

What the agent system knows (semantic facts) and remembers from experience (episodic events)

## Procedural

How your users told your agent system to behave (instructions)

If one of these is missing, the system becomes unstable, forgetting context, lacking knowledge, or behaving inconsistently. In the following sections you'll learn about each important memory type for your agent. For this, I prepared one notebook for you called ch10\_agent\_memory\_langgraph.ipynb in the book's repo. I'm usually against having one giant notebook to teach chapter concepts, but for the memory types this is beneficial so you can see each memory type in action and compared to each other. You'll also see how to set up a memory service layer, how to do proper memory hygiene (summarization and compaction), and how to use namespaces for multitenant apps. The final section of this chapter shows that memory is a deliberate design choice in multi-agent systems. Whether memory is local, shared, or hybrid directly shapes how agents coordinate, how much context they retain, and how reliably they can specialize without drifting apart. As a result, memory becomes an important design choice in agent engineering, influencing not only what the system knows, but also how it evolves over time.

<!-- PDF_PAGE: 379 -->

# PDF p. 379

If one of these is missing, the system becomes unstable, forgetting context, lacking knowledge, or behaving inconsistently. In the following sections you'll learn about each important memory type for your agent. For this, I prepared one notebook for you called ch10\_agent\_memory\_langgraph.ipynb in the book's repo. I'm usually against having one giant notebook to teach chapter concepts, but for the memory types this is beneficial so you can see each memory type in action and compared to each other. You'll also see how to set up a memory service layer, how to do proper memory hygiene (summarization and compaction), and how to use namespaces for multitenant apps. The final section of this chapter shows that memory is a deliberate design choice in multi-agent systems. Whether memory is local, shared, or hybrid directly shapes how agents coordinate, how much context they retain, and how reliably they can specialize without drifting apart. As a result, memory becomes an important design choice in agent engineering, influencing not only what the system knows, but also how it evolves over time.

## Short-Term Memory and Time Travel

Short-term memory is the execution state that allows an agent to remain coherent within one thread. In LangGraph, this is typically handled through a checkpointer that stores intermediate state between steps. This prevents loops and maintains coherence within a reasoning chain.

## NOTE

In the following sections of this chapter, I'll show you only the important code snippets for each relevant concept, while hiding the helpers and other utility functions.

Implementing short-term memory is straightforward. Example 10-1 shows the minimal setup for a checkpointer and a store. The checkpointer keeps thread state such as messages and intermediate graph values, while the store is used for long-term memory.

## Example 10-1. Set up checkpointer and store

```
def build_checkpointer(*, serde= None ): return InMemorySaver(serde=serde) if serde is not None else InMemorySaver() def build_store() -> InMemoryStore: def embed_texts(texts: list[str]) -> list[list[float]]: return safe_embed_documents(list(texts))
```

```
return InMemoryStore(
```

<!-- PDF_PAGE: 380 -->

# PDF p. 380

```
index={ "embed": embed_texts, "dims": EMBEDDING_DIMS, "fields": ["mem_ix"], } ) CHECKPOINTER = build_checkpointer() STORE = build_store()
```

- Creates a checkpointer instance and optionally passes in a serializer
- Creates an in-memory store with an embedding-based search index
- Sets the embedding dimensionality used by the store index
- Instantiates the checkpointer used by the graph

In production, you should swap this for durable infrastructure rather than keeping it in memory. Example 10-2 shows two production variants.

## Example 10-2. Checkpointer in production

```
conn = sqlite3.connect("checkpoints.db", check_same_thread= False ) CHECKPOINTER_PROD = SqliteSaver(conn) CHECKPOINTER_PROD = PostgresSaver.from_conn_string(os.environ["DATABASE_URL"]) CHECKPOINTER_PROD.setup()
```

Example 10-3 implements a minimal graph that uses a checkpointer to persist state across steps in one thread. This is the simplest way to see shortterm memory in action.

```
class PS (TypedDict): foo: str bar: Annotated[list[str], add] def node_a(state: PS): return def node_b(state: PS):
```

Example 10-3. Persist graph state within one thread

```
{"foo": "a", "bar": ["a"]} return {"foo": "b", "bar": ["b"]}
```

<!-- PDF_PAGE: 381 -->

# PDF p. 381

```
ps_wf = StateGraph(PS) ps_wf.add_node(node_a) ps_wf.add_node(node_b) ps_wf.add_edge(START, "node_a") ps_wf.add_edge("node_a", "node_b") ps_wf.add_edge("node_b", END) persist_demo = ps_wf.compile(checkpointer=InMemorySaver()) ps_cfg: RunnableConfig = {"configurable": {"thread_id": "persistence-mini-demo"}} persist_demo.invoke({"foo": "", "bar": []}, ps_cfg) print("Checkpoint count:", len(list(persist_demo.get_state_history(ps_cfg)))) ps_wf = StateGraph(PS)1
```



Builds a state graph for the minimal persistence example







- Compiles the graph with an in-memory checkpointer
- Supplies the thread ID used to isolate checkpoint history for this run
- Reads the stored state history back from the checkpointer

Checkpointed graph execution allows you to rewind, modify, and branch your system. This is called time travel. Time travel is one of the most useful debugging features built on top of checkpointed short-term state. Figure 101 illustrates this concept.

<!-- PDF_PAGE: 382 -->

# PDF p. 382

Figure 10-1. Checkpointed execution allows rewind, modification, and branching.



Example 10-4 shows how to inspect prior checkpoints, fork from an earlier state, and replay execution from that point.

## Example 10-4. Fork and replay from an earlier checkpoint

```
tt_graph = tt_wf.compile(checkpointer=InMemorySaver()) tt_cfg: RunnableConfig = {"configurable": {"thread_id": "timetravel-mini"}} tt_graph.invoke({"foo": "", "bar": []}, tt_cfg) before_b = next(s for s in tt_graph.get_state_history( tt_cfg) if s.next == ("node_b",)) forked = tt_graph.update_state(before_b.config,
```

### Visual content transcribed from the original PDF

Checkpointed execution runs State 1 → State 2 → State 3. A fork from State 2 can use a modified state 2a and reach a new outcome.

[Original figure 1 from PDF p. 382 no Drive](https://drive.google.com/file/d/1bt5eexhQPgzRVxLto8QmqBViv8zBgJNw/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0382-figure-1.png`

<!-- PDF_PAGE: 383 -->

# PDF p. 383

```
{"foo": "forked"}, as_node="node_a") continued = tt_graph.invoke( None , forked) replay_cfg = { "configurable": { "thread_id": "time-travel-mini", "checkpoint_id": before_b.config["configurable"] ["checkpoint_id"], } } print("Replay:", tt_graph.invoke( None , replay_cfg))
```

- Compiles the graph with checkpointing enabled
- Selects an earlier checkpoint from the recorded state history
- Creates a forked state update starting from that earlier checkpoint
- Continues execution from the forked checkpoint state
- Replays execution from a specific checkpoint ID

When you run the code, it will result in the following output, where you can clearly see that your graph was forked and replayed:

```
Example checkpoint step: 17 next: ('persist',) Fork continue: {'foo': 'b', 'bar': ['a', 'b']} Replay: {'foo': 'b', 'bar': ['a', 'b']}
```

This helps you transform linear execution into a versioned state graph where you can debug reasoning paths, explore alternative decisions, or reproduce prior outputs. You can also use this to audit your decision flow.

## MEMORY GHOST FROM THE PAST

Time travel only rewinds the conversation state, not the long-term memory store. You must explicitly design whether memory should be versioned, rolled back, or left as is.

<!-- PDF_PAGE: 384 -->

# PDF p. 384

You've seen in this section that checkpointing creates recoverability and auditability. However, you'll want your agents to also have cross-session continuity, so they can retain relevant information over time, adapt to users and workflows, and effectively learn from prior interactions instead of starting from scratch each time.

## Long-Term Memory: Turning Your Agent into an Experienced Professional

Without long-term memory, your agent starts every interaction from zero. With it, it behaves like someone who has done this before. Long-term memory gives your agent cross-session continuity by transforming stateless agents into evolving systems. Table 10-2 compares short- and long-term memory.

<!-- PDF_PAGE: 385 -->

# PDF p. 385

Table 10-2. Short-term versus long-term memory

| Aspect            | Short-term memory                                                                                | Long-term memory                                                                                          |
|-------------------|--------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| Definition        | Context within a single execution or session, including reasoning state                          | Persistent memory across sessions, capturing historical knowledge                                         |
| Core components   | Current state object, active plan, recent tool outputs, loop counters, temporary reasoning chain | Past decisions, historical outputs, learned preferences, audit logs, past interactions                    |
| Scope             | Single run or session                                                                            | Cross-session                                                                                             |
| Purpose           | Maintain coherence and prevent loops during execution                                            | Enable continuity, adaptation, and learning over time                                                     |
| Persistence       | Ephemeral, lost after execution unless explicitly stored                                         | Requires persistent storage layer                                                                         |
| Typical use cases | React loops, tool execution tracking, multi-step reasoning, planner transitions                  | User preference tracking, long-running workflows, personal assistants, organizational knowledge retention |
| Failure modes     | No cross-session continuity, limited auditability, breakdown                                     | Invalid or unvalidated storage, memory bloat,                                                             |

<!-- PDF_PAGE: 386 -->

# PDF p. 386

| Aspect   | Short-term memory         | Long-term memory              |
|----------|---------------------------|-------------------------------|
|          | in long-running workflows | outdated or noisy information |

Procedural and episodic memory are especially important because they drive agent improvement. Episodic memory allows an agent to perform post-mortem analysis, while procedural memory is giving the instructions on how to do things better from now on. Figure 10-2 compares the three different memory types side by side for a coding agent application: procedural, episodic, and semantic.

Figure 10-2. While episodic memory is 'what happened,' procedural memory is 'how we do things better now,' and semantic memory is 'what we know.'



### Visual content transcribed from the original PDF

Memory taxonomy: procedural covers agent code and LLM; semantic holds documentation and project information; episodic contains relevant code, examples and history.

[Original figure 1 from PDF p. 386 no Drive](https://drive.google.com/file/d/1U-TnxPKu5-sgdSiibNuljts_XNF5uGIB/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0386-figure-1.png`

<!-- PDF_PAGE: 387 -->

# PDF p. 387

Table 10-3 compares each of the three memory types against each other on a more granular layer.

<!-- PDF_PAGE: 388 -->

# PDF p. 388

Table 10-3. Episodic versus procedural versus semantic memory

| Aspect          | Episodic memory                                         | Procedural memory                                             | Semantic memory                                                |
|-----------------|---------------------------------------------------------|---------------------------------------------------------------|----------------------------------------------------------------|
| Definition      | Records of past interactions and events                 | Learned strategies, behaviors, and improvements               | Generalized knowledge and facts about the world                |
| Focus           | What happened                                           | How to act or improve                                         | What is true or known                                          |
| Core components | Past interactions, conversation traces, task executions | Refined plans, updated policies, improved tool usage patterns | Facts, concepts, structured knowledge, extracted insights      |
| Purpose         | Enable recall and traceability of prior events          | Enable adaptation and performance improvement                 | Enable reasoning grounded in accumulated knowledge             |
| Persistence     | Stored as interaction history or logs                   | Stored as updated policies, rules, or system behavior         | Stored in knowledge bases, vector stores, or structured memory |

<!-- PDF_PAGE: 389 -->

# PDF p. 389

| Aspect            | Episodic memory                                              | Procedural memory                                                       | Semantic memory                                                |
|-------------------|--------------------------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------|
| Typical use cases | Conversation history, audit trails, debugging agent behavior | Strategy refinement, reinforcement learning, tool selection improvement | Retrieval augmentation, knowledge grounding, factual reasoning |
| Failure modes     | Overfitting to past interactions, irrelevant recall          | Reinforcing suboptimal behaviors, lack of validation                    | Stale or incorrect knowledge, hallucinated or noisy facts      |

But these different memory types require storage discipline and governance, which is why I cover in 'Memory Hygiene: Keeping Your Agent Memory Relevant and Smart', later in this chapter, how you can keep your agent's memory relevant and concise. Another important concept is namespaces. Once you move beyond a single thread, memory becomes an application concern. You need a way to scope memory to the right user, separate different memory types, and expose operations for reading, writing, or deleting stored information. This is where you should introduce namespaces for managing your agent memory. Example 10-5 implements the namespace helpers used to separate memory by user, organization, and memory type.

## Example 10-5. Scope long-term memory by user, organization, and type

NS\_SEMANTIC = "semantic" NS\_EPISODIC = "episodic" NS\_PROCEDURAL = "procedural" NS\_PROFILE = "profile" SHARED\_SEGMENT = "\_shared"

<!-- PDF_PAGE: 390 -->

# PDF p. 390

```
@dataclass(frozen= True ) class AppContext : org_id: str user_id: str is_admin: bool = False def ns_user(ctx: AppContext, kind: str) -> tuple[str, str, str]: return (_safe_segment(ctx.org_id), _safe_segment(ctx.user_id), kind) def ns_org_shared(org_id: str, kind: str) -> tuple[str, str, str]: return (_safe_segment(org_id), SHARED_SEGMENT, kind) def ns_profile_user(ctx: AppContext) -> tuple[str, str, str]: return ns_user(ctx, NS_PROFILE) Defines the namespace labels used throughout the store Declares the application context used for memory scoping Builds a namespace tuple for user private memory 0
```



- Builds a namespace tuple for organization shared memory

In a multiuser system, memory shouldn't only be separated by user but also by type. That way, user facts, prior episodes, and procedural instructions don't become one undifferentiated blob.

## VERIFY YOUR USER ID

Make sure your user\_id comes from a verified JWT/Auth session and not just a client-side string. Because if user\_id comes from the client, then memory becomes writable by anyone who can spoof that string.

Once your agent's memory is namespaced, you should wrap store access in a small service layer. This keeps the rest of the application from scattering raw store reads and writes throughout the graph. It also makes it easier for you to expose the same memory operations through an application UI or API later. Example 10-6 shows a thin service layer that wraps semantic, episodic, and procedural operations behind one stable interface.

<!-- PDF_PAGE: 391 -->

# PDF p. 391

Once your agent's memory is namespaced, you should wrap store access in a small service layer. This keeps the rest of the application from scattering raw store reads and writes throughout the graph. It also makes it easier for you to expose the same memory operations through an application UI or API later. Example 10-6 shows a thin service layer that wraps semantic, episodic, and procedural operations behind one stable interface.













```
class UserMemoryService : def __init__(self, store: BaseStore): self.store = store def list_semantic(self, ctx: AppContext, limit: int = 50): return semantic_list_items(self.store, ctx, limit=limit) def list_episodic(self, ctx: AppContext, limit: int = 50): return episodic_list_items(self.store, ctx, limit=limit) def upsert_semantic(self, ctx: AppContext, key: str, fact: str, extra: dict | None = None ) -> None : semantic_upsert_fact(self.store, ctx, key, fact, extra) def set_procedural(self, ctx: AppContext, instructions: str) -> None : procedural_set_instructions(self.store, ctx, instructions) MEMORY = UserMemoryService(STORE) Stores the shared store instance on the service object Delegates semantic listing to the semantic helper functions Delegates episodic listing to the episodic helper functions Delegates semantic writes to the semantic helper functions Delegates procedural updates to the procedural helper functions
```

Example 10-6. Wrap memory access in a service layer

For your app-layer API you should expose these methods from your FastAPI/Next.js so users can manage memory. The agent nodes call the same helpers; this way you have one implementation and no drift.

<!-- PDF_PAGE: 392 -->

# PDF p. 392

## SKIP DUPLICATES

Skip duplicates in your agent's stored facts at write time, otherwise repeated preferences and context will accumulate endlessly across sessions.

With the storage layers in place, the graph can now combine short-term state from the checkpointer with long-term memory from the store. The result is one application that can remain coherent inside a thread while also carrying forward relevant user knowledge across threads.

## Episodic Memory

The magic of episodic memory is that it turns your agent from a static tool into a knowledgeable operator. Without episodic memory, the agent guesses based on generalities. But by retrieving an episode of a similar past success, the agent moves into few-shot territory, where it can use its own history as its training data. Episodic memory stores concrete past events such as tasks and their outcomes. Example 10-7 implements the isolated episodic operations for retrieval and event recording.

## Example 10-7. Isolated episodic memory operations

```
def episodic_search(store: BaseStore, ctx: AppContext, query: str, *, limit: int = 3): return list( store.search(ns_user(ctx, NS_EPISODIC), query=query, limit=limit) ) def episodic_record_event( store: BaseStore, ctx: AppContext, task: str, outcome: str, *, memory_key: str | None = None ) -> str: key = memory_key or str(uuid.uuid4()) ts, oc = task.strip(), outcome.strip() zw = " \u200c " store.put( ns_user(ctx, NS_EPISODIC), key, { "task": ts,
```

<!-- PDF_PAGE: 393 -->

# PDF p. 393

```
"outcome": oc, "mem_ix": f"{ts} \n {oc}{zw}key:{key}", "created_at": _utc_now_z(), }, ) return key
```



- Searches the episodic namespace for similar past events
- Reuses a provided key or generates a new UUID for the episode
- Builds the indexed episode text from the task, outcome, and key
- Returns the key used to store the episode







Episodic memory helps the agent remember what happened before, but not every important memory is an event. Some information is not a past episode, but a stable fact about the user, environment, or task domain. That's where semantic memory comes in.

## Semantic Memory

Semantic memory is different from episodic memory because it stores facts rather than experiences. A user's language preference, preferred units, or product settings are not episodes. They're durable facts that the agent should be able to recall across future conversations. Example 10-8 implements the isolated semantic operations for listing, searching, deleting, and writing semantic memory entries.

## Example 10-8. Isolated semantic memory operations

```
def semantic_search( store: BaseStore, ctx: AppContext, query: str, *, limit: int = 6 ): return list( store.search(ns_user(ctx, NS_SEMANTIC), query=query, limit=limit) ) def semantic_upsert_fact( store: BaseStore,
```

<!-- PDF_PAGE: 394 -->

# PDF p. 394

```
ctx: AppContext, key: str, fact: str, extra: dict | None = None , *, transient: bool = False , projection_of: str | None = None , ) -> None : text = validate_durable_memory_text(fact) ex = dict(extra or {}) if projection_of: ex.setdefault("source_type", "profile_projection") ex["projection_of"] = projection_of elif transient or key.startswith(SEMANTIC_TRANSIENT_PREFIX): ex.setdefault("source_type", "transient_capture") zw = " \u200c " payload = { "fact": text, "mem_ix": f"{text}{zw}key:{key}", "updated_at": _utc_now_z(), **ex, } store.put(ns_user(ctx, NS_SEMANTIC), key, payload)
```

- Searches the semantic namespace with a query string and result limit
- Validates the fact text before storing it
- Marks the row as a transient capture when it isn't tied to a projected profile fact
- Builds a unique index string for the store row
- Writes the semantic payload into the user-scoped semantic namespace

Semantic retrieval should only load the facts most relevant to the current query. This gives the agent continuity across sessions without replaying the full prior conversation. Semantic memory tells the agent what's true, but facts alone don't tell it how to behave. If the system should follow a specific workflow, formatting rule, or safety practice in the future, that belongs in procedural memory.

<!-- PDF_PAGE: 395 -->

# PDF p. 395

## Procedural Memory

You can think of procedural memory as the living manual of your agent, except that in this case the agent actually uses the manual-unlike many people tend to do with manuals. In traditional software, if you want to change how a system behaves, you push a code update. In a memoryaugmented agent, the user can say: 'Actually, follow the XYZ formatting guide from now on,' and the system's procedural state updates. The agent hasn't just been told what to do, it has learned a new workflow. Procedural memory helps turn instructions from something optional into something consistently retrieved and applied during execution. Procedural memory stores behavioral instructions that shape how the agent should operate. Example 10-9 implements the structured procedural memory helpers for reading, writing, and default initialization.

## Example 10-9. Isolated procedural memory operations

```
def procedural_get_item(store: BaseStore, ctx: AppContext): return store.get(ns_user(ctx, NS_PROCEDURAL), PROFILE_AGENT_INSTRUCTIONS) def procedural_put_structured(store: BaseStore, ctx: AppContext, fields: dict[str, str]) -> None : now = _utc_now_z() cur = procedural_read_structured(store, ctx) for k in ("style", "workflow", "safety", "task_policies"): if k in fields and fields[k] is not None : cur[k] = str(fields[k]).strip() cur["updated_at"] = now store.put(ns_user(ctx, NS_PROCEDURAL), PROFILE_AGENT_INSTRUCTIONS, cur) def procedural_ensure_default(store: BaseStore, ctx: AppContext) -> None : if procedural_get_item(store, ctx) is None : procedural_set_instructions( store, ctx, "Be concise and helpful. Prefer bullet points for comparisons.",
```

)

<!-- PDF_PAGE: 396 -->

# PDF p. 396

- Reads the procedural record from the user-scoped procedural
- namespace
- Loads the current structured procedural state before updating it
- Replaces only the provided structured fields
- Writes the updated procedural record back to the store
- Seeds the procedural record when no prior instructions exist

After seeing semantic, episodic, and procedural memory in isolation, it helps to look at one integrated example. Example 10-10 shows a small run helper and a sequence of interactions across users, threads, and scopes. This example ties together short-term state, semantic facts, episodic events, organization-wide memory, command-based inspection, summarization, and semantic compaction.

```
def run_turn(thread: str, org: str, user: str, text: str, *, is_admin: bool = False ): cfg: RunnableConfig = {"configurable": {"thread_id": thread}} return agent_app.invoke( {"messages": [HumanMessage(content=text, id=str(uuid.uuid4()))]}, cfg, context=AppContext(org_id=org, user_id=user, is_admin=is_admin), ) ORG = "acme" USER_A = "alice" USER_B = "bob" THREAD = "demo-thread-1" run_turn(THREAD, ORG, USER_A, "remember: I use dark mode and prefer US English") run_turn(THREAD, ORG, USER_A, "episode: billing dispute | issued pro-rata credit after tier mismatch") out = run_turn(THREAD, ORG, USER_A, "What preferences should the UI use?")
```

Example 10-10. Run the unified memory agent across threads and users

<!-- PDF_PAGE: 397 -->

# PDF p. 397

```
print(out["messages"][-1].content[:600]) run_turn( THREAD, ORG, USER_A, """Company policy: customer-facing answers must include the disclaimer 'Prices may change.'""" , is_admin= True , ) out2 = run_turn("demo-thread-2", ORG, USER_B, "What is our customer-facing disclaimer rule?") print("--- new thread (Bob) ---") print(out2["messages"][-1].content[:600]) print(run_turn(THREAD, ORG, USER_A, "/memory list")["messages"][-1].content[:1200]) run_turn(THREAD, ORG, USER_A, "/thread summarize") run_turn(THREAD, ORG, USER_A, "remember: I want metric units everywhere") run_turn(THREAD, ORG, USER_A, "/memory compact") print(run_turn(THREAD, ORG, USER_A, "/memory list")["messages"] [-1].content[:1200])
```

- Creates the runnable configuration with a thread ID for checkpointed execution
- Wraps the user input as a HumanMessage with a generated message ID
- Passes the application context used for namespace and authorization decisions
- Sends a semantic memory write through the unified agent flow
- Sends an episodic memory write through the unified agent flow
- Marks the turn as admin authorized so organization-wide memory can be persisted
- Starts a different thread for another user in the same organization
- Calls the slash command that lists the current memory state

<!-- PDF_PAGE: 398 -->

# PDF p. 398

Replaces the active thread transcript with a summarized version Compacts semantic memory entries into a consolidated representation

Running the code demonstrates different actions. It sets system preferences, such as using a dark UI mode and displaying content in US English. For the episodic memory, it stores that there was a billing dispute and that a pro rata credit was issued after a tier mismatch. In procedural memory, the system remembers that it should be concise and helpful and that it should use bullet points for comparisons.

<!-- PDF_PAGE: 399 -->

# PDF p. 399

## SERIALIZATION, ENCRYPTION, AND MEMORY POISONING

Persisted memory shouldn't only be validated before it's written, but also protected. This especially matters when checkpoints may contain sensitive user context, intermediate state, or tool outputs. Example 1011 shows how to attach an encrypted serializer to a checkpointer. This keeps the checkpoint persistence mechanism extensible while allowing you to swap in an encryption-backed serializer when a valid key is available.

## Example 10-11. Use an encrypted serializer for checkpoint persistence

```
from langgraph.checkpoint.serde.base import CipherProtocol from langgraph.checkpoint.serde.encrypted import EncryptedSerializer print("Extensibility:", CipherProtocol, "->", EncryptedSerializer) key_hex = os.getenv("LANGGRAPH_AES_KEY", "") if len(key_hex) == 64 and re.fullmatch(r"[0-9a-fA-F]+", key_hex): try : serde = EncryptedSerializer.from_pycryptodome_aes() enc_cp = InMemorySaver(serde=serde) g = StateGraph(PS) g.add_node(node_a) g.add_node(node_b) g.add_edge(START, "node_a") g.add_edge("node_a", "node_b") g.add_edge("node_b", END) enc_graph = g.compile(checkpointer=enc_cp) enc_graph.invoke({"foo": "", "bar": []}, {"configurable": {"thread_id": "encrypted-demo"}}) print("Encrypted checkpointer round-trip: OK") except Exception as exc: print("Encrypted demo skipped:", exc) else :
```

<!-- PDF_PAGE: 400 -->

# PDF p. 400

| print("""Set LANGGRAPH_AES_KEY (64 hex chars) to exercise EncryptedSerializer.from_pycryptodome_aes().""")   | print("""Set LANGGRAPH_AES_KEY (64 hex chars) to exercise EncryptedSerializer.from_pycryptodome_aes().""")   |
|--------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
|                                                                                                              | Reads the encryption key from the environment                                                                |
|                                                                                                              | Verifies that the key is present and matches the expected hex format                                         |
|                                                                                                              | Creates an encrypted serializer backed by AES                                                                |
|                                                                                                              | Passes the serializer into the checkpointer                                                                  |
|                                                                                                              | Compiles the graph with the encrypted checkpointer                                                           |
|                                                                                                              | Executes one round trip through the encrypted checkpoint path                                                |

Once an agent can persist facts, episodes, and instructions across threads, the next challenge is not how to remember more, but how to remember selectively. Memory that grows without discipline becomes noisy, contradictory, and increasingly expensive to inject back into the model.

## Memory Hygiene: Keeping Your Agent Memory Relevant and Smart

Once an agent can remember, the next problem is deciding what it should keep. Memory that grows without discipline becomes noisy, stale, and eventually harmful. Some hygiene concerns apply to short-term state, such as transcript growth inside one thread. Others apply to long-term memory, such as duplicate facts, contradictions, or outdated preferences. Figure 10-3 illustrates the high-level concept of a memory retention policy, while Table 10-4 explains each concept in a more granular way.

<!-- PDF_PAGE: 401 -->

# PDF p. 401

Table 10-4. Memory retention policies

| Mechanism                   | Description                                         | Examples                                                           |
|-----------------------------|-----------------------------------------------------|--------------------------------------------------------------------|
| Time-based pruning          | Remove memory based on age                          | Keep last N days                                                   |
| Importance- based retention | Retain only high-value memory entries               | Keep errors, violations, high-confidence events, drop trivial logs |
| Compression                 | Reduce memory size while preserving key information | Summarize episodes                                                 |

<!-- PDF_PAGE: 402 -->

# PDF p. 402

Figure 10-3. Memory governance prevents bloat and bias accumulation.



Example 10-12 implements a short-term memory hygiene pattern that replaces a long transcript with a compact summary message. This reduces state growth inside one thread while preserving the user decisions and preferences that still matter for future turns.

## Example 10-12. Summarize and compact the active thread

```
def summarize_thread_messages( messages: list[BaseMessage], *, drop_command: HumanMessage | None = None ) -> dict: msgs = _ensure_msg_ids(list(messages))
```

```
,
```

### Visual content transcribed from the original PDF

Memory retention policy routes each item to keep/retained, compress/summarized, or delete/removed.

[Original figure 1 from PDF p. 402 no Drive](https://drive.google.com/file/d/1EQSUXr8XgP8iURFZd3CNwPyOQ3ZupsWj/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0402-figure-1.png`

<!-- PDF_PAGE: 403 -->

# PDF p. 403

```
body = [m for m in msgs if m is not drop_command] transcript = (chr(10)).join( f"{m.type}: {m.content}" for m in body if isinstance( getattr(m, "content", None ), str) ) summary = memory_llm.invoke( [ SystemMessage( content=( """Summarize the conversation for future context in <=8 bullet points. Preserve user preferences and decisions. No preamble.""" ) ), HumanMessage(content=transcript), ] ).content removes = [RemoveMessage(id=m.id) for m in msgs if m.id] new_human = HumanMessage( id=str(uuid.uuid4()), content="Prior conversation (summarized):" + chr(10) + str(summary), ) return {"messages": removes + [new_human]}
```



- Ensures that all messages have IDs before constructing removal commands
- Excludes the summarization command itself from the content being summarized
- Serializes the remaining thread messages into one transcript string
- Calls the memory model to produce a compact summary of the transcript
- Creates RemoveMessage operations for the existing thread messages
- Wraps the summary in a replacement HumanMessage

<!-- PDF_PAGE: 404 -->

# PDF p. 404

Returns the update that removes the old messages and inserts the summary message

## MEMORY FAILURE PROPAGATION

Memory is not neutral. It can amplify bias and error. If incorrect information is stored as truth, future reasoning compounds the error. This is why memory requires validation before persistence.

Example 10-13 implements long-term memory compaction by merging many small semantic entries into one consolidated representation. This is useful when semantic memory becomes noisy, repetitive, or too fragmented to inject efficiently.

```
def semantic_compact_consolidated( store: BaseStore, ctx: AppContext, llm, *, list_limit: int = 200 ) -> tuple[str, int]: items = semantic_list_items(store, ctx, limit=list_limit) if not items: return "No semantic memories to compact.", 0 nl = chr(10) facts = nl.join(f"- ({it.key}) { it.value.get('fact', it.value)}" for it in items) merged = llm.invoke( [ SystemMessage( content=( """Merge these user-specific facts into one structured profile (markdown bullets). De-duplicate aggressively. Drop stale contradictions keeping the newest updated_at if present.""" ) ), HumanMessage(content=facts),
```

Example 10-13. Compact semantic memory into one consolidated record

<!-- PDF_PAGE: 405 -->

# PDF p. 405

```
] ).content zw = " \u200c " m = str(merged) store.put( ns_user(ctx, NS_SEMANTIC), CONSOLIDATED_KEY, { "fact": merged, "mem_ix": f"{m[:6000]}{zw}key:{CONSOLIDATED_KEY}", "updated_at": _utc_now_z(), "source": "compact", }, ) deleted = 0 for it in items: if it.key == CONSOLIDATED_KEY: continue store.delete(tuple(it.namespace), it.key) deleted += 1 return str(merged), deleted
```





- Loads the semantic memory entries that are candidates for compaction
- Serializes the current semantic items into one text block for consolidation
- Calls the model to merge and de-duplicate the semantic entries
- Stores the merged result under the consolidated semantic key
- Deletes the prior semantic entries after the consolidated record is written
- Returns the merged text together with the number of deleted entries

Example 10-14 implements validation before durable memory is written, which helps prevent obviously sensitive or malformed content from being persisted into long-term storage.

<!-- PDF_PAGE: 406 -->

# PDF p. 406

## Example 10-14. Validate durable memory content before persistence

```
def validate_durable_memory_text( text: str, *, max_chars: int = MEMORY_CONTENT_MAX_CHARS) -> str: t = (text or "").strip() if len(t) > max_chars: raise ValueError (f"Memory content exceeds max length ({max_chars}).") if re.search(r"\b\d{3}-\d{2}-\d{4}\b", t): raise ValueError ("Refusing possible SSN-like pattern in durable memory.") if re.search(r"\b(?:\d[ -]*?){13,19}\b", re.sub(r"\s+", " ", t)): raise ValueError ("""Refusing possible payment-card-like digit run in durable memory.""") low = t.lower() if "-----begin" in low and "private key" in low: raise ValueError ("Refusing possible PEM private key material.") if re.search(r"\bAKIA[0-9A-Z]{16}\b", t): raise ValueError ("Refusing possible AWS access key ID in durable memory.") if re.search(r"\bsk-[A-Za-z0-9]{20,}\b", t): raise ValueError ("Refusing possible API secret pattern in durable memory.") return t
```



- Normalizes the incoming memory text before validation checks
- Rejects memory entries that exceed the configured size limit
- Rejects content that matches known sensitive data patterns
- Returns the validated text when all checks pass







Example 10-15 implements several long-term memory hygiene rules during update application, including contradiction removal, category-based replacement, duplicate suppression, confidence thresholding, and fact count limits.

Example 10-15. Apply structured updates with contradiction and duplicate

<!-- PDF_PAGE: 407 -->

# PDF p. 407

## control

```
def apply_updates( current_memory: dict[str, Any], update: MemoryUpdateOutput, *, fact_confidence_threshold: float = 0.7, max_facts: int = 100, thread_id: str | None = None , ) -> dict[str, Any]: mem = copy.deepcopy(current_memory) mem.setdefault("facts", []) remove = set(update.factsToRemove) for nf in update.newFacts: remove.update(x for x in (nf.supersedes_fact_ids or []) if x) if remove: mem["facts"] = [f for f in mem.get("facts", []) if f.get("id") not in remove] replace_cats: set[str] = set() for nf in update.newFacts: c = (nf.category or "context").strip().lower() or "context" if CATEGORY_COMBINE_MODE.get(c, "accumulate") == "replace": replace_cats.add(c) if replace_cats: mem["facts"] = [ f for f in mem.get("facts", []) if str(f.get("category", "context") or "context").strip().lower() not in replace_cats ] existing_keys = { k for k in (_fact_key(str( f.get("content", ""))) for f in mem.get("facts", [])) if k } for fact in update.newFacts: conf = _coerce_confidence(fact.confidence, 0.5) if conf < fact_confidence_threshold: continue content = fact.content.strip() if not content: continue
```

<!-- PDF_PAGE: 408 -->

# PDF p. 408

```
fk = _fact_key(content) if fk and fk in existing_keys: continue mem.setdefault("facts", []).append( { "id": f"fact_{uuid.uuid4().hex[:10]}", "content": content, "confidence": conf, } ) facts = mem.get("facts", []) if len(facts) > max_facts: mem["facts"] = sorted( facts, key= lambda f: _coerce_confidence( f.get("confidence"), 0.0), reverse= True )[:max_facts]
```

return mem

- Initializes the fact list when it isn't already present
- Starts with the fact IDs explicitly marked for removal
- Removes superseded facts before adding new ones
- Removes older facts from categories configured in replace mode
- Builds normalized content keys to detect duplicates
- Skips new facts that don't meet the confidence threshold
- Skips new facts whose normalized content is already present
- Appends the accepted new fact to memory
- Truncates the fact list to the configured maximum size

## ID COLLISION RISKS

In high-scale systems, using truncated hexes, such as uu⁠ id.uu⁠ id4() .he⁠ x[:10] , makes collisions theoretically possible. While typically a nonissue for individual memory stores, it's a trade-off to monitor if you're scaling to millions of entries.

<!-- PDF_PAGE: 409 -->

# PDF p. 409

## THE MEMORY STORAGE DECISION IS A PARALLEL TAX

If you use an LLM to judge 'should this be stored in memory,' that's a parallel LLM call on every agent step. In a simple five-step ReAct loop alone, that's five shadow calls just for memory management. You've doubled your LLM call count and nobody sees it because it's infrastructure, not reasoning. The regex/rule-based approach avoids that cost entirely; scan for patterns like named entities, explicit user preferences, structured outputs, and store those deterministically. It's brittle for edge cases, but it's zero additional LLM cost, zero additional latency, and it's predictable. You know exactly what gets stored and why. Table 10-5 gives you a high-level overview over the trade-off between precision and cost for different memory-storing approaches.

## Table 10-5. Memory trade-off overview

| Approach                        | Extra calls           | Precision   | Cost              |
|---------------------------------|-----------------------|-------------|-------------------|
| Regex/rules                     | 0                     | ~70%        | Free              |
| Embedding sim                   | 0 (but GPU inference) | ~85%        | Low               |
| Small classifier (encoder-only) | 0 (but GPU inference) | ~90%        | Low-medium        |
| Full LLM judge                  | 1 LLM call per step   | ~95%        | Doubles your bill |

<!-- PDF_PAGE: 410 -->

# PDF p. 410

| The instinct to throw an LLM at 'what should I remember' is the same instinct that makes agents expensive everywhere else. However, BERT scale models for memory relevance scoring can be cheap, fast, and useful for many cases. A full LLM can look like the simpler next step after regex, because the middle tier requires slightly more infrastructure work. Still, a tiered approach, regex for structured data, embedding   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| lightweight memory decisions, and an LLM judge only for ambiguous high-stakes cases, often gives you most of the practical value at a fraction of the cost.                                                                                                                                                                                                                                                                        |

Example 10-16 implements a deterministic reconciliation pass that removes older contradictory profile facts for known conflict patterns.

## Example 10-16. Remove older contradictory facts with deterministic rules

```
def deterministic_reconcile_profile_facts(memory: dict) -> dict: mem = copy.deepcopy(memory) facts = [f for f in (mem.get("facts") or []) if isinstance(f, dict)] to_remove: set[str] = set() pairs = [ ( re.compile(r"\b(dark mode|dark theme|dark ui)\b", re.I), re.compile(r"\b(light mode|light theme|light ui)\b", re.I), ), ] for i, fa in enumerate(facts): for j, fb in enumerate(facts): if j <= i: continue for pa, pb in pairs: if pa.search(str(fa.get( "content", ""))) and pb.search(str(fb.get("content", ""))): ia = _parse_iso_utc(fa.get( "updatedAt")) or _parse_iso_utc(fa.get("createdAt")) ib = _parse_iso_utc(fb.get(
```

<!-- PDF_PAGE: 411 -->

# PDF p. 411

```
"updatedAt")) or _parse_iso_utc(fb.get("createdAt")) older = fb if ia and ib and ib < ia else fa oid = older.get("id") if oid: to_remove.add(str(oid)) if to_remove: mem["facts"] = [f for f in facts if str(f.get("id")) not to_remove] return mem Creates the set that will collect IDs marked for removal Defines the contradiction patterns checked by the reconciliation pass Selects the older fact based on the available timestamps Adds the older fact ID to the removal set
```



- Rebuilds the fact list without the marked entries

So far, you've looked at memory types and how they're stored, retrieved, and maintained. But in multi-agent systems, an equally important question is where memory lives and which agents have access to it. Because memory isn't just a storage concern, it's also an architectural decision.

## Memory Topology: Designing Memory in Multi-Agent Systems

In a single-agent system, memory design is already important, but in a multi-agent system, it becomes critical. The way you distribute memory across agents determines whether your system behaves like a coordinated organization or a set of loosely connected components. If all agents share the same memory blindly, the context window quickly fills with irrelevant information from other agents. If all agents operate on completely isolated memory, they lose shared understanding and drift apart. This trade-off leads to three common memory topologies. Figure 10-4 compares local versus

```
in
```

<!-- PDF_PAGE: 412 -->

# PDF p. 412

shared memory, while Figure 10-5 combines both memory types into one hybrid architecture.



Figure 10-4. On the left, both agents have a separate memory; on the right, all three agents write

their data into one shared memory pool.



Figure 10-5. Hybrid memory combines local autonomy and a shared consistency layer, which is most

scalable in production systems.

Each topology comes with different implications for coordination, efficiency, and system behavior. The following are the most important trade-offs and benefits explained:

## Per-agent local memory

In a local memory setup, each agent maintains its own memory independently. This is often implemented by scoping memory to the agent itself-for example, through agent-specific namespaces or isolated stores. The advantage of this approach is modularity. Each agent operates with a clean and focused context, without being affected by unrelated state from other agents. This reduces noise and keeps the context window efficient. However, this isolation comes at a cost.

### Visual content transcribed from the original PDF

Separate stores give agents individual memory. A shared pool supports read/write from agents A, B and C. The hybrid diagram shows local memory for A and B plus synchronization with a global store.

[Original figure 1 from PDF p. 412 no Drive](https://drive.google.com/file/d/1y1BLGFQPqvO-fuM9-OzgtqwZcb2TAGDu/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0412-figure-1.png` · [Original figure 2 from PDF p. 412 no Drive](https://drive.google.com/file/d/1QgFgqY3WG3e87QPiI5wR8FghHfH7vIzz/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0412-figure-2.png`

<!-- PDF_PAGE: 413 -->

# PDF p. 413

Agents can drift over time, forming inconsistent internal representations of the same system or task. Knowledge is duplicated, and coordination becomes harder.

## Shared global memory

In a shared memory setup, all agents read from and write to a common memory store. This creates a single source of truth across the system. Agents can access shared facts, prior decisions, and global state, enabling consistent reasoning and coordination. This approach also introduces new challenges. Shared memory can quickly become noisy, as multiple agents contribute different types of information. Without strict filtering, agents receive more context than necessary, which reduces signal quality and increases token usage via context window explosion. In addition, synchronization becomes more complex. Concurrent reads and writes require careful handling to avoid conflicts and inconsistent state. Global memory optimizes for consistency, but often at the cost of efficiency and clarity.

## Hybrid memory architecture

Most production systems use a hybrid approach that combines local and shared memory. Each agent maintains its own local memory for reasoning, intermediate state, and task-specific context, while a shared memory layer provides access to system-level knowledge, durable facts, and coordination artifacts. This is useful across different multi-agent patterns. In supervisor-based systems, a coordinating agent may need summarized outputs from specialized subagents. In peer-to-peer teams, agents may exchange selected findings or partial results with each other. In swarm-style systems, a separate aggregation or compression step is often needed to consolidate many local outcomes into a form that the rest of the system can actually use.

<!-- PDF_PAGE: 414 -->

# PDF p. 414

## FRAMEWORK-AGNOSTIC AGENT CONCEPTS

These concepts are not specific to LangGraph. Any agent framework or custom orchestrator implements the same ideas under different abstractions, such as state persistence, memory scoping, and coordination layers.

In multi-agent systems, one of the most important design decisions is whether a specialist remembers anything across calls. This is independent of what memory is stored. It determines whether the specialist behaves like a fresh tool invocation or like a persistent agent with its own continuity over time. Table 10-6 compares the three fundamental persistence modes.

Table 10-6. Persistence modes and agent behavior

| Mode                     | Memory behavior                 | Agent behavior                            |
|--------------------------|---------------------------------|-------------------------------------------|
| Per-invocation ( N one ) | No memory across calls          | Acts like a stateless function            |
| Per-thread ( True )      | Memory accumulates across calls | Acts like a persistent agent with history |
| Stateless ( False )      | No persistence or recovery      | Pure execution, no interrupts or state    |

Examples 10-17 through 10-19 show a minimal hybrid setup with an orchestrator and a nested billing specialist. The orchestrator passes only the current turn to the worker. This keeps the worker context isolated, which is important in multi-agent systems where forwarding the full parent history would introduce unnecessary noise. The only difference across the three runs is the worker's persistence mode.

<!-- PDF_PAGE: 415 -->

# PDF p. 415

## NESTED SUBGRAPHS

This is a general concept, not specific to LangGraph. LangGraph exposes it through the checkpointer parameter. You can decide here if your subgraph (subagent) handles requests independently. This is important if you have, for instance, a multi-turn conversation in your coding agents, and they need to understand what files they already checked or edited. However, be aware that checkpointer=True is only valid for nested subgraphs. It can't be used on a root graph, and will throw an error.

Example 10-17 represents the user-facing agent. Notice that it only passes the current turn to the worker. It doesn't forward the full conversation history.

## Example 10-17. Create parent state

```
class ParentState (TypedDict): current_input: str answer: str def make_parent_app(worker_app): def call_worker(state: ParentState, config: RunnableConfig): out = worker_app.invoke( {"messages": [HumanMessage( content=state["current_input"])]}, config=config, ) return {"answer": out["messages"][-1].content} builder = StateGraph(ParentState) builder.add_node("call_worker", call_worker) builder.add_edge(START, "call_worker") return builder.compile(checkpointer=InMemorySaver())
```







- Defines the minimal orchestrator state with only the current input and
- the returned answer
- Builds the parent graph that wraps the worker invocation

<!-- PDF_PAGE: 416 -->

# PDF p. 416

Declares the node that forwards the current turn to the worker

- Passes only the current input to the worker, which enforces context isolation
- Reuses the runnable configuration so the worker call stays tied to the active thread
- Extracts the worker's final message and stores it as the parent answer
- Creates the parent graph from the orchestrator state schema
- Compiles the parent with a checkpointer so the outer graph has threadscoped persistence

## MEMORY REQUIRES VERIFICATION

Memory systems often appear to work until they're tested under realistic conditions. Without explicit validation, agents may fail to retrieve relevant facts, lose information during summarization or compaction, or surface stale or contradictory data. Always test memory behavior across multiple turns and realistic interaction patterns to ensure that stored information remains accessible and correct.

This enforces context isolation. The worker only sees what the orchestrator explicitly passes. Next, you define the specialist agent. This agent tries to reconstruct context from its own message history. Example 10-18 defines this setup.

## Example 10-18. Define worker state

```
class WorkerState (TypedDict): messages: Annotated[list, add_messages] def billing_worker_node(state: WorkerState): human_texts = [ m.content.lower() for m in state["messages"] if isinstance(m, HumanMessage) ] issue = "duplicate" if any(
```

<!-- PDF_PAGE: 417 -->

# PDF p. 417

```
"charged twice" in t for t in human_texts) else None tier = "pro" if any("pro plan" in t for t in human_texts) else None action = "refund" if any("refund" in t for t in human_texts) else None msg_count = len(state["messages"]) answer = f"Msgs: {msg_count} | Known: {issue}, {tier}, {action}" return {"messages": [AIMessage(content=answer)]}
```

- Defines the worker state as a message history that grows over time
- Implements the specialist node that reconstructs context from its own internal history
- Selects only human messages so the worker reasons over prior user inputs rather than its own replies
- Extracts simple billing facts from the worker's message history
- Counts how many messages are visible inside the worker's own state
- Formats the output so you can inspect both visible history and retained knowledge
- Appends the worker's response back into its own message state

The worker doesn't receive global context. It only knows what is present in its own messages state. The only thing you change now is how long the worker remembers its own state. Example 10-19 shows how to do this.

## Example 10-19. Build worker

```
def build_worker(mode: str): builder = StateGraph(WorkerState) builder.add_node("billing_worker", billing_worker_node) builder.add_edge(START, "billing_worker") if mode == "per_invocation": return builder.compile() if mode == "per_thread":
```

<!-- PDF_PAGE: 418 -->

# PDF p. 418

```
return builder.compile(checkpointer= True ) if mode == "stateless": return builder.compile(checkpointer= False ) raise ValueError (f"Unknown mode: {mode}")
```





- Builds the same worker graph and varies only the persistence mode
- Compiles the worker with fresh state on every call
- Compiles the worker as a nested subgraph that retains its own state across calls on the same thread
- Compiles the worker without checkpointing support
- Guards against invalid persistence mode names

This doesn't change what the worker does. It only changes whether the worker remembers previous calls. When you run the code from this section, focus on two things in the output in the notebook:

- Msgs shows how many messages the subagent sees in its own internal history.
- Known shows which facts the subagent was able to retain across turns.

Table 10-7 shows and compares the code outputs. Only the per-thread subagent accumulates its own internal history across turns. Per-invocation and stateless modes start fresh each time, so they only know what was present in the current input. In simple examples, stateless and perinvocation can look similar from the outside, but stateless also removes checkpoint-based capabilities such as interrupts (for example, waiting for user input mid-run) and durable recovery.

<!-- PDF_PAGE: 419 -->

# PDF p. 419

Table 10-7. Code output comparison

| Mode           | Turn 1           | Turn 2                           | Turn 3                                   |
|----------------|------------------|----------------------------------|------------------------------------------|
| Per-invocation | Knows duplic ate | Knows pro and forgets duplicat e | Knows refund and forgets earlier details |
| Per-thread     | Knows duplic ate | Knows duplicat e and pro         | Knows duplicat e , pro , and refund      |
| Stateless      | Knows duplic ate | Knows pro                        | Knows refund                             |

In this hybrid memory example, the orchestrator keeps a narrow, controlled context, while the worker can optionally maintain its own local continuity. In your multi-agent systems, this design choice determines whether a subagent behaves like a stateless tool or like a persistent specialist.

## Conclusion

In this chapter, you saw that memory is what turns an agent from a reactive tool into something that can maintain continuity across steps, sessions, and workflows.

To build this foundation, you explored the major memory types that matter in agent systems: short-term and long-term memory. Short-term memory keeps an agent coherent within one thread through state and checkpointing. Long-term memory extends that continuity across sessions through stored facts, prior episodes, and behavioral instructions. Within that broader space, semantic memory captures what is known, episodic memory records what happened, and procedural memory defines how the system should behave going forward.

<!-- PDF_PAGE: 420 -->

# PDF p. 420

You also saw that adding memory is not only a storage problem, but also an architectural and operational one. Checkpointers enable persistence, replay, and time travel inside a thread; the latter helps you debug your agent system. Namespaces and service layers make long-term memory usable in multiuser systems. Memory hygiene keeps stored information relevant through summarization, compaction, validation, and contradiction control. Without these safeguards, memory quickly becomes noisy, stale, and harmful instead of useful. Finally, you learned that memory is a design choice in multi-agent systems. Whether memory is local, shared, or hybrid determines how agents coordinate, how much context they carry, and how reliably they can specialize without drifting apart. This makes memory one of the central design levers in agent engineering, because it shapes not only what the system knows, but also how it evolves. In Chapter 11, you'll build on this foundation by looking at cost estimation and efficiency optimization, so you can design agent systems that are not only capable and evolve with your users, but also practical and costefficient to operate at scale.

1 Pritam Dash et al. 'From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents' (2026).
