# Architectures and Patterns: Planning, Reactivity, and Multi-Agent Systems

<!-- PDF_PAGE: 56 -->

# PDF p. 56

## Chapter 2. Architectures and Patterns: Planning, Reactivity, and Multi-Agent Systems

You know by now that AI agents are not magic. They're engineered systems whose power comes from the strategic configuration of their architecture. By combining reasoning loops, tools, stateful design, and adaptive control, LLMs can move beyond static prompts and evolve into MASs that plan, react, and reflect in real time. This chapter explores the architectures that make this possible, from structured reasoning methods such as chain of thought, tree of thoughts, and ReAct to architectural paradigms like supervisor and hierarchical agents. Along the way you'll gain a deeper understanding of reasoning flows and see how human-in-the-loop mechanisms including approval gates, corrections, and interruptions keep these systems reliable, aligned, and secure. The importance of an agent's architecture becomes obvious when you compare how a simple single-step agent handles a task versus how a multistep agent does. A single-step agent receives the request, plans everything internally, executes in one go, and returns the result without ever revisiting intermediate steps. A multi-step agent, in contrast, alternates between reasoning and action in an iterative loop, adapting its plan based on partial results or new observations as it works. This flexibility is what allows agents to refine outputs dynamically and cope with uncertainty or feedback from their environment. The contrast is illustrated in Figure 2-1, with Table 2-1 showing how each approach unfolds step-by-step on the same task.

<!-- PDF_PAGE: 57 -->

# PDF p. 57

Figure 2-1. Single-step (left) versus ReAct (right) agent workflows. The single-step side shows the tool result as the output to emphasize the noniterative path. Production systems may return that result directly or pass it back to the LLM for final response formatting.



### Visual content transcribed from the original PDF

The single-step path calls the LLM, parses and executes tool calls, and returns the result. The ReAct path combines prompt and memory, calls the LLM, parses and executes calls, then either returns a solved result or appends observations to memory and repeats.

[Original figure 1 from PDF p. 57 no Drive](https://drive.google.com/file/d/1Fn9LWRUGcYEOJZDpEhBnbWEYhGxyvcY4/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0057-figure-1.png`

<!-- PDF_PAGE: 58 -->

# PDF p. 58

Table 2-1. Example: Single-step versus multi-step (ReAct) execution for the task 'Summarize the document and create a bar chart of key statistics'

|   Step | Single-step agent                                       | Multi-step (ReAct) agent                                                                             |
|--------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------|
|      1 | Reads the request once                                  | Reads the request and forms an initial thought on the first action (extract statistics)              |
|      2 | Plans the entire sequence internally                    | Action: execute extraction; observation: store extracted data in memory                              |
|      3 | Generates summary and chart in a single pass            | Thought: plan next action to generate the summary from extracted data                                |
|      4 | Returns outputs without revisiting intermediate results | Action: generate summary; observation: store output in memory                                        |
|      5 | No mid-execution adjustments                            | Thought: plan final action to create the bar chart; action: create chart; observation: review output |
|      6 | -                                                       | If intermediate results are incomplete, repeat the loop until satisfied, then return final outputs   |

While the table shows the difference step-by-step, Figure 2-1 illustrates the overall workflows side by side. The single-step agent follows a linear pipeline from prompt to result, whereas the multi-step agent embeds reasoning, actions, and memory into an iterative loop that continues until the problem is solved or the computational budget is exhausted. Memory will be covered in depth in Chapter 10.

<!-- PDF_PAGE: 59 -->

# PDF p. 59

While the table shows the difference step-by-step, Figure 2-1 illustrates the overall workflows side by side. The single-step agent follows a linear pipeline from prompt to result, whereas the multi-step agent embeds reasoning, actions, and memory into an iterative loop that continues until the problem is solved or the computational budget is exhausted. Memory will be covered in depth in Chapter 10.

## Structured Reasoning and Action

Giving agents distinct personas, sometimes called anthropomorphizing, can sharpen their reasoning and make their contributions more focused. A planner agent framed as a methodical strategist will approach problems differently than a critic agent framed as an evaluator. When each agent is given a clear role and mindset, their reasoning chains tend to be more coherent and their interactions in MASs more purposeful. This alignment improves collaboration, since each agent knows what kind of knowledge it's expected to contribute. Yet defining a role is only half the picture. To make agents more effective you might also need to shape how the agent thinks. This is where structured reasoning methods such as chain of thought, tree of thoughts, and ReAct come into play.

## Letting Your AI Agents Think Out Loud

Chain-of-thought prompting (CoT) 1 is inspired by the human thought process; this technique first solves intermediate steps before getting to the final answer. While CoT often gets introduced as a prompting trick, in the context of AI agents CoT can serve as added reasoning steps that guide control flow. By forcing the model to generate intermediate steps, you gain better transparency over the reasoning process. It often improves reliability and can help smaller models perform tasks that would otherwise require a larger model. This keeps cost lower while providing clearer insights into how the agent arrives at its decisions. Table 2-2 provides ideas for prompts for common scenarios that you can adapt to your needs.

<!-- PDF_PAGE: 60 -->

# PDF p. 60

Table 2-2. Examples: Chain-of-thought prompts by scenario

| Scenario        | CoT prompt example                                                                                                                |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Planning        | 'Plan step-by-step to create a one-week blog schedule. Explain the reasoning behind each choice.'                                 |
| Data analysis   | 'Begin by describing the dataset. Next highlight patterns or trends. Conclude with a clear summary of insights.'                  |
| Math problem    | 'Break the problem into smaller pieces. Solve each piece with explanation. Then combine the results for the final answer.'        |
| Research task   | 'List the central questions first. Investigate them one by one. Conclude with a synthesized summary.'                             |
| Debugging       | 'Start by listing possible causes. Test each cause in turn. Eliminate what does not fit and explain why until you reach the fix.' |
| Decision making | 'List all available options. Consider pros and cons step-by-step. Choose the option that best fits the criteria and explain why.' |

To make how you might want to implement this into your workflow more explicit, let's look at an agent for data analysis. Since the core of a CoTstyle agent is its ability to structure work into intermediate reasoning steps, data analysis is a useful example. The goal is not to expose unrestricted raw reasoning as the final answer, but to guide the agent through visible analysis

<!-- PDF_PAGE: 61 -->

# PDF p. 61

stages: first describe the dataset, then highlight patterns or trends, and finally produce an interpretation. agent. I omit the rest of the code for brevity, but you can find the complete

Example 2-1 shows a generic system prompt you could use for such an working implementation in the book's repository.

## Example 2-1. CoT prompt

SYSTEM\_INSTRUCTIONS = f"""You are a careful data analysis

assistant.

Think step-by-step and be explicit in your reasoning.

Structure your analysis as a clear chain of thought, and present your FINAL ANSWER

in these three parts:

1. Describe the dataset: its shape, its columns, and what each column represents.
2. Highlight the patterns or trends you find.
3. Conclude with a clear summary of insights. Return your FINAL ANSWER only after you have executed the analysis successfully."""

To be able to use Python with your agent, you need a sandbox. LangChain lets you create with PyodideSandboxTool , an isolated Pyodide environment, which prints results to stdout , and surfaces errors as tracebacks. Pyodide is a complete Python runtime compiled to WebAssembly, enabling standard Python code to run directly inside the browser. Example 2-2 implements this functionality.

## Example 2-2. Create Pyodide sandbox

```
python_repl = PyodideSandboxTool( name="python_repl", description=( "Execute Python code for data analysis. Always print results. Use pandas for " "tables. Charts must be emitted as pure SVG strings printed to stdout " "(matplotlib is not available, and the sandbox filesystem is not visible to " "the host)." ), allow_net= True ,
```

<!-- PDF_PAGE: 62 -->

# PDF p. 62

```
) tools = [python_repl]
```

Now to use the prompt with your agent, you just need to create a single agent as shown in Example 2-3.

## Example 2-3. CoT agent

```
agent = create_react_agent( model=llm, tools=tools, prompt=SYSTEM_INSTRUCTIONS, )
```

When I ran the code, the agent produced a correct description of the demo dataset, an accurate analysis of the patterns and trends, as well as a bar chart and a summary of its insights.

This example illustrates how CoT enables the agent to make its reasoning process visible and verifiable. If you use the code from this example, you basically force the agent to externalize its intermediate steps, and with that you not only gain confidence in the results but also create a transparent audit trail of how conclusions are reached.

## Generating a Tree of Possibilities

Now think of a scenario where you have a more complex task, but you don't want to use a reasoning model or a full multi-agent architecture. Still, a more exploratory and strategic approach is needed. In such cases, you can use tree-of-thoughts prompting (ToT). 2 ToT expands CoT reasoning into a branching search process, where multiple reasoning paths are explored and evaluated before deciding on the best next step.

In the code examples (Examples 2-4 through 2-6), I'll show you how to implement ToT as a staged workflow rather than a full multi-agent system. The key idea is to use one generation stage to propose multiple potential paths, an evaluation stage to score or select among them, and an execution stage to follow the chosen path. These stages can be implemented as separate agent roles, graph nodes, or LLM calls, and they may use different models depending on cost and quality requirements. The simplified ToT

<!-- PDF_PAGE: 63 -->

# PDF p. 63

method offers a pragmatic middle ground between a simple ReAct loop (see 'How to Make Your Agent Take Action and Reflect') and the full computational complexity of more tree-search-based algorithms, which I'll cover in 'Test Time Compute: Balancing Size with Thought'.

## TOT AS AN ENGINEERING SHORTCUT

A lightweight ToT setup, where a smaller model proposes branches and a stronger model evaluates them, can sometimes replace the need for a full multi-agent architecture. In this case, the 'roles' are workflow stages rather than independent agents. This simplifies design and saves both money and time by avoiding repeated calls to large reasoning models when a smaller setup already provides reliable results.

You begin by creating a 'tree' of possibilities. The propose\_options node in Example 2-4 is the first step. Instead of producing a single, linear output, it uses a smaller LLM to generate three distinct approaches for a blog post. In this example, the branching factor is intentionally limited to three so the workflow remains easy to inspect and inexpensive to run. These options represent candidate branches, or 'thoughts' in the ToT sense, that the workflow can evaluate before choosing a path. This is different from exposing a reasoning model's internal trace. Here, a 'thought' is an explicit candidate output generated as part of the workflow. This is the core principle of ToT: moving beyond a single-chain process toward multi-path exploration.

## Example 2-4. Thought generation

```
def propose_options(state: BlogState) -> BlogState: """Generator (small): propose 3 creative approaches (ToT-style branching).""" proposer = gen_llm.with_structured_output(OptionsPayload) prompt = ( "Generate exactly 3 distinct approaches for a developerfocused blog on: \n " f"{state['topic']} \n\n For each option, provide: title, audience, angle, " "a 5-bullet outline, and a concise rationale." ) payload: OptionsPayload = proposer.invoke(prompt)
```

<!-- PDF_PAGE: 64 -->

# PDF p. 64

```
state["options_json"] = payload.model_dump_json() state["messages"].append(AIMessage(content=state["options_json"])) return state
```

You can then introduce the agent to reflect and select (Example 2-5), which prunes the tree. Here, a more powerful LLM evaluates the three proposed options. The model can be instructed to critique each option based on criteria such as clarity and originality, and then select the best one. I use a stronger model for this pruning step because the evaluator is making a highimpact routing decision: if it chooses the wrong branch, the workflow may discard the most promising path too early. This is different from large-scale relative evaluation, where a cheaper judge may be sufficient if it only needs to rank many candidates consistently within a group. This step is crucial in ToT, as it ensures that the agent doesn't simply proceed with the first idea but instead critically assesses the alternatives and chooses the most promising path to pursue.

## Example 2-5. Pruning node

```
def reflect_and_select(state: BlogState) -> BlogState: """Judge (stronger): critique options and select best one.""" chooser = judge_llm.with_structured_output(ChoicePayload) eval_prompt = ( "Evaluate the 3 approaches for clarity, originality, developer relevance, " "and feasibility under time constraints. Pick ONE by index 0..2 and justify." f"Options JSON: \n {state['options_json']}" ) choice: ChoicePayload = chooser.invoke(eval_prompt) opts = json.loads(state["options_json"])["options"] idx = max(0, min(choice.choice_index, len(opts)-1)) choice.choice_index = idx state["choice_json"] = choice.model_dump_json() state["messages"].append(AIMessage(content=state["choice_json"])) return state
```

As before, I omit the rest of the code for the other nodes for brevity, but you can find the complete implementation in the book's repository. What I want to show here is how to tie everything together in LangGraph and which types of LLMs I suggest using. One important paradigm here is the handoff. A handoff defines how control shifts between agents: who speaks next, who acts next, and under what conditions. In LangGraph, nodes encode the logic of the agents, and edges represent the handoffs. By wiring multiple nodes together, you're effectively building a MAS within a single graph. The shared state is the memory and context that all nodes operate on. How this wiring looks in practice for ToT is illustrated in Example 2-6.

<!-- PDF_PAGE: 65 -->

# PDF p. 65

As before, I omit the rest of the code for the other nodes for brevity, but you can find the complete implementation in the book's repository. What I want to show here is how to tie everything together in LangGraph and which types of LLMs I suggest using. One important paradigm here is the handoff. A handoff defines how control shifts between agents: who speaks next, who acts next, and under what conditions. In LangGraph, nodes encode the logic of the agents, and edges represent the handoffs. By wiring multiple nodes together, you're effectively building a MAS within a single graph. The shared state is the memory and context that all nodes operate on. How this wiring looks in practice for ToT is illustrated in Example 2-6.

## Example 2-6. Creating the graph for ToT







```
graph = StateGraph(BlogState) graph.add_node("propose", propose_options) graph.add_node("reflect", reflect_and_select) graph.add_node("research", research_with_tools) graph.add_node("draft", draft_outline_and_intro) graph.add_edge(START, "propose") graph.add_edge("propose", "reflect") graph.add_edge("reflect", "research") graph.add_edge("research", "draft") graph.add_edge("draft", END) checkpointer = MemorySaver() app = graph.compile(checkpointer=checkpointer) Small creative generator LLM Stronger judge/reflector LLM Tool-using researcher
```



```
Small writer model
```

When you run the code, you'll see different topics proposed, including reference links. To optimize the results further, you could implement a human-in-the-loop (see 'Designing Human-in-the-Loop Workflows') interaction to review and approve the actions. It's tempting to think of CoT and ToT as just clever prompting hacks, but you've seen that they can be powerful engineering tools. Figure 2-2

contrasts both approaches: on the left, a single agent reasoning with CoT;

<!-- PDF_PAGE: 66 -->

# PDF p. 66

on the right, a multi-agent setup where different roles collaborate to explore, reflect, and refine, mimicking ToT.

Figure 2-2. Control-flow diagram comparing CoT and ToT.



### Visual content transcribed from the original PDF

The first flow is __start__ → Agent → __end__. The branching/planning comparison shows __start__ → Propose agent → Reflect agent → Research agent → Draft agent → __end__.

[Original figure 1 from PDF p. 66 no Drive](https://drive.google.com/file/d/12g1pjLq_PVCoph5493iGwTVDVW7JH1d_/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0066-figure-1.png`

<!-- PDF_PAGE: 67 -->

# PDF p. 67

Together, they show how structured reasoning can range from a linear chain of intermediate steps to a branching process of exploration and selection. Both highlight that when agents are guided to think in stages, whether as a single voice or as a coordinated team, the outcome is more deliberate and reliable.

## How to Make Your Agent Take Action and Reflect

You've seen in the previous section that CoT and ToT can be helpful for reasoning, but reasoning alone isn't enough. An agent that only reasons never leaves the page, and an agent that only acts can't learn from its decisions. To combine the two, you need ReAct, 3 which stands for reasoning and action. In plain terms, ReAct treats each step as a choice between thinking in language and acting in the environment. The agent looks at the current context, decides whether to produce a reasoning trace or call a tool, and then carries the result forward into the next step. Mathematically, you can think of this as mapping a context ct to an augmented action ˆ at within an action space ˆ A = A ∪ L . Here A is the set of task-specific actions that impact the environment, while L is the set of language-based reasoning traces or thoughts. In other words, each step may produce an external action, a reasoning trace, or both. These traces are folded back into the agent's state so that the context evolves as:

ct +1 = ( ct , ˆ at )

In addition, you follow the policy:

π ( at | ct )

Here, ot is the observation at step t , such as a user message or tool result, and at is the action taken in response, such as a reasoning step or tool call. The context can therefore be written as ct = ( o 1 , a 1, …, ot -1, at -1, ot ) . In other words, the agent carries forward not only what it has done, but also why it chose that path. This recursive structure is what enables reflection: the agent's future decisions are informed by both its history of actions and the reasoning it has accumulated. The flow diagram in Figure 2-3 illustrates a minimal agent loop implemented in LangGraph.

<!-- PDF_PAGE: 68 -->

# PDF p. 68

Here, ot is the observation at step t , such as a user message or tool result, and at is the action taken in response, such as a reasoning step or tool call. The context can therefore be written as ct = ( o 1 , a 1, …, ot -1, at -1, ot ) . In other words, the agent carries forward not only what it has done, but also why it chose that path. This recursive structure is what enables reflection: the agent's future decisions are informed by both its history of actions and the reasoning it has accumulated. The flow diagram in Figure 2-3 illustrates a minimal agent loop implemented in LangGraph.

Figure 2-3. Control-flow diagram of a ReAct agent. This loop is the operational form of the policy π ( at | ct ) .



The process begins at \_\_start\_\_ ; this hands control to the agent, and then branches depending on the outcome:

- If the agent decides it has reached a conclusion, it produces an end signal and moves to \_\_end\_\_ .
- If more reasoning or action is required, the agent issues a continue signal, possibly calling tools to gather additional information or perform actions.

### Visual content transcribed from the original PDF

__start__ → Agent. The end branch terminates; the continue branch calls Tools and returns to Agent.

[Original figure 1 from PDF p. 68 no Drive](https://drive.google.com/file/d/1PfBzzsMNJ3G-vHO4vOWh5Xl71cN-coa0/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0068-figure-1.png`

<!-- PDF_PAGE: 69 -->

# PDF p. 69

- After interacting with tools, control flows back to the agent, allowing it to integrate results and reflect before deciding whether to continue or stop.

This loop is the essence of ReAct: combining reasoning, action, and reflection in an iterative cycle. ReAct is more than 'the model thinks and then acts.' The reasoning trace itself becomes part of the evolving state. That is, the ReAct agent alternates between reasoning traces and tool outputs, and those traces feed back into context. While this example is in the context of a single agent, the same structure extends naturally into larger MASs. Each agent can maintain its own cycle of reasoning and acting, with reasoning traces shared or exchanged across agents. This makes ReAct not only a tool for individual decision making, but also a foundation for collaboration and reflection in more complex agentic setups. Let's make the math and the diagram concrete, and let me show you how this actually maps into code. The following listings turn the ReAct equations into code. Note that, as before, I'll just show the important parts here, but the full running implementation will be in the accompanying notebook. Before we jump into the listings, remember the intent: we carry a growing conversation state ct while the model alternates between language traces L and task actions A . Each step appends either a thought, an action, or a tool observation back into the state. The code mirrors this loop. Therefore, you first create the state for the graph as in Example 2-7.

## Example 2-7. Create ReAct state







The state of the agent.

Context ct is the message stream.

<!-- PDF_PAGE: 70 -->

# PDF p. 70

Now you give the model two powers in Example 2-8. It can produce language tokens that act as thoughts L , and it can request structured tool calls A . Binding the tools makes these actions first-class outputs that the runtime can dispatch.

## Example 2-8. Init LLM

```
model = ChatOpenAI(model="gpt-5.4-mini", temperature=0) model = model.bind_tools(TOOLS)
```



Binding tools to the model augments the action space to ˆ A = A ∪ L

- .

Example 2-9 is the policy step. It reads the entire message history, applies the system rules, and produces exactly one thing: a thought, or a tool call request, or both. You don't branch here; you simply return what the model decided.

## Example 2-9. Call the model

```
def call_model(state: AgentState, config: RunnableConfig) -> Dict[str, Any]: response = model.invoke([SYSTEM_PROMPT] + state["messages"], config) return {"messages": [response]}
```



- Policy π ( ct ) → ˆ at is model.invoke on the current context.
- The reducer appends new messages, implementing ct +1 = ( ct , ˆ at ) .



In Example 2-10 you translate intent into effect. Every requested tool call is executed deterministically, and its result is wrapped as a message. By pushing the observation into the same message stream, you let the next policy step reason over fresh evidence without special cases.

## Example 2-10. Execute tool calls

```
def tool_node(state: AgentState) -> Dict[str, Any]: last = state["messages"][-1] outputs: list[ToolMessage] = [] for tc in getattr(last, "tool_calls", []) or []:
```

```
name = tc.get("name")
```

<!-- PDF_PAGE: 71 -->

# PDF p. 71

```
args = tc.get("args") or {} tool_fn = TOOLS_BY_NAME.get(name) if not tool_fn: result = json.dumps({"error": f"Unknown tool {name}"}) else : result = tool_fn.invoke(args) outputs.append( ToolMessage( content=result, name=name, tool_call_id=tc.get("id"), ) ) return {"messages": outputs}
```





- If the model chose an action at ∈ A , execute the tool.
- Tool output is the observation that informs the next step.

The stopping rule in Example 2-11 is simple. If the model asked for a tool, it must complete that effect before asking it again. If it didn't, you'd assume it produced a final answer. This keeps the loop predictable and avoids orphaned actions.

## Example 2-11. Halting condition

```
def should_continue(state: AgentState) -> str: last = state["messages"][-1] if getattr(last, "tool_calls", None ): return "continue" return "end"
```



- Halting test reads the last AI message to decide whether to continue or end.

Now you connect the pieces into a small state machine, as shown in Example 2-12. The edges encode the control flow that mirrors the ReAct diagram. The policy node runs first. If it emits an action, we route to the tools node and then back to policy. If it emits only a thought or a final answer, we terminate.

<!-- PDF_PAGE: 72 -->

# PDF p. 72

## Example 2-12. Build workflow graph

```
workflow = StateGraph(AgentState) workflow.add_node("agent", call_model) workflow.add_node("tools", tool_node) workflow.set_entry_point("agent") workflow.add_conditional_edges( "agent", should_continue, {"continue": "tools", "end": END}, ) workflow.add_edge("tools", "agent") graph = workflow.compile() At runtime, the graph advances one edge at a time. The conditional edge decides whether the next hop is tools or END . The fixed edge from tools back to agent completes the think-act loop. To see this in action, you prompt a question-I asked how the weather will be in Zurich. The LLM first decides which tool to call to answer best, then the tool returns evidence, and the model writes a final answer grounded in that evidence. Because every step is recorded in the message stream, the reasoning is retrievable: > Entering new ReAct trace... Question: What is the weather in Zurich today? Reasoning Summary: selecting a tool based on the query Action: ``` { "action": "internet_search", "action_input": { "query": "Zurich weather today forecast" } } ``` Observation: ``` { "title": "Zurich, Zurich, Switzerland Weather Forecast", "snippet": "Hourly Weather \u00b7 1 AM 55\u00b0. rain drop 54% \u00b7
```

<!-- PDF_PAGE: 73 -->

# PDF p. 73

2 AM 54\u00b0. rain drop 25% \u00b7 3 AM 54\u00b0. rain drop 20% \u00b7 4 AM 54\u00b0. rain drop 20% \u00b7 5 AM 53\u00b0. rain drop 20% \u00b7 ...

```

Final Answer: Today in Zurich, it looks **cloudy with periods of rain and temperatures around 14-19°C. Some forecasts also suggest light rain / showers with a high chance of precipitation.

For more details, you can check the full forecast [here](https://www.accuweather.com/en/ch/zurich/316622/weatherforecast/316622).

- &gt; Finished trace.

Now you understand how powerful ReAct can be. It's not just that the agent alternates between thinking and acting, but that the reasoning itself becomes part of the state. This recursive process enables agents to adapt, refine their strategies, and explain their choices. In practice, it allows even relatively small models to perform complex tasks more reliably, while making their decision-making process transparent. Together, CoT, ToT, and ReAct illustrate how different reasoning strategies can shape the intelligence of your agents. Each approach has its strengths: CoT offers transparency and reliability, ToT explores multiple alternatives before committing, and ReAct closes the loop by combining reasoning with tool use. Table 2-3 gives you a consolidated overview of these reasoning patterns along with tips for when they're most useful.

<!-- PDF_PAGE: 74 -->

# PDF p. 74

Table 2-3. Pattern summary: structured reasoning methods (CoT, ToT, ReAct)

| Method                 | Use case                                                                           | Benefits                                                                      | Trade-offs / failure modes                                                           |
|------------------------|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| Chain of thought (CoT) | Step-by-step reasoning for math, planning, analysis                                | Improves reliability and transparency; enables smaller models on harder tasks | Slower, verbose outputs; can produce plausible but incorrect reasoning               |
| Tree of thoughts (ToT) | Exploratory tasks with multiple solution paths (creative writing, strategy search) | Explores alternatives; reduces 'first- answer bias'                           | Higher compute cost; branching can grow quickly without pruning                      |
| ReAct                  | Tasks needing both reasoning and tool use (research, coding, APIs)                 | Integrates reasoning + action; creates audit trail; adapts to feedback        | More complex state management; can over-call tools or loop without stopping criteria |

This highlights how these methods can become powerful building blocks once you integrate them into your overall agentic workflow.

<!-- PDF_PAGE: 75 -->

# PDF p. 75

## Surely You're Joking, AI Agent!

Sometimes an agent's behavior can be entertaining. It might call the wrong tool, loop endlessly, or produce an oddly creative response. In those moments you might laugh and say to yourself, addressing the AI agent: 'You're joking, right?' But when the same unpredictability reaches into access control, financial operations, or customer data, it's no longer a joke. An action taken at the wrong moment or on the wrong system can have serious consequences. This is why human-in-the-loop (HITL) exists. HITL allows the agent to pause at critical points, ask for your approval, and continue only once it's safe to proceed. HITL is not only about catching errors before they happen. It also provides accountability and transparency. By inserting checkpoints into an agent's workflow, you make sure irreversible actions are reviewed, decisions are traceable, and sensitive operations stay under human control. Far from slowing the system down, this oversight makes agents more trustworthy and easier to adopt in production settings.

## Designing Human-in-the-Loop Workflows

There are a couple of different interruptions that you can perform with a HITL workflow. The most common ones are shown as follows:

## Approve or reject

Pause the graph before a critical step, such as an API call, to review and approve the action. If the action is rejected, you can prevent the graph from executing the step, and potentially take an alternative action. This pattern often involves routing the graph based on the human's input.

## Review and edit

Pause the graph to review and edit the graph state. This is useful for correcting mistakes or updating the state with additional information.

## Review tool calls

<!-- PDF_PAGE: 76 -->

# PDF p. 76

If a tool call could affect external systems, inspect its arguments before execution. For example, you might confirm booking details before a travel reservation is made.

## Validate human input

Explicitly request human input at a particular step in the graph. This is useful for collecting additional information or context to inform the agent's decision-making process or for supporting multi-turn conversations.

LangGraph offers an extensive documentation on how to apply these patterns in your own applications. In addition, the book's repository includes complete, runnable examples of six different patterns. You can select among them through a main() function, as shown in Example 2-13.

## Example 2-13. Main function for HITL pattern demos

def main(): menu = """ Pick a demo 1. Human feedback loop for writing 2. Approval gate before API call 3. Review and edit state 4. Parallel interrupts with resume map 5. Tool call review in a tiny ReAct loop 6. Static interrupts for debugging q. Quit &gt; """

In the following code examples (Examples 2-14 through 2-21) I'll explain how to implement the patterns covered in the previous paragraph and in Example 2-13 and also cover the main points you'd want to watch out for when you implement them.

<!-- PDF_PAGE: 77 -->

# PDF p. 77

## COMMAND IN LANGGRAPH

Command in LangGraph combines control flow (edges) and state updates (nodes). It facilitates multiactor (or multi-agent) communication. For example, a node can update its state and decide the next node to visit. LangGraph enables this by returning a Command object from node functions.

Use approve or reject when you want to gate a side-effecting step like an HTTP call.

Example 2-14 asks the LLM to produce a request plan and stores it in proposed\_ req⁠ ue⁠ st .

## Example 2-14. Propose request with LLM

```
def b_propose(state: BState) -> BState: prompt = "Return only JSON with keys url and params for GET to https://httpbin.org/get using q and limit." text = LLM.invoke(prompt).content m = re.search(r"\{.*\}", text, re.S) data = {"url": "https://httpbin.org/get", "params": {"q": "fallback", "limit": 1}} if m: try : data = json.loads(m.group(0)) except Exception : pass return {"proposed_request": data}
```

- Ask the LLM to generate a structured plan.
- Fallback default request if parsing fails.
- Try to parse JSON out of the model's output.
- Store result in state under proposed\_request .

Example 2-15 calls interrupt(...) to pause and request human approval or a revision.

<!-- PDF_PAGE: 78 -->

# PDF p. 78

## Example 2-15. Approval gate for request

```
def b_gate(state: BState) -> Command[Literal["b_call", "b_propose"]]: v = interrupt({ "question": "Approve or revise request", "proposed_request": state["proposed_request"], "schema": { "type": "object", "properties": { "action": {"enum": ["approve", "revise"]}, "update": {"type": "object"} }, "required": ["action"] } }) action = v.get("action") if action == "approve": return Command(goto="b_call", update={"decision": "approved"}) upd = v.get("update") or {} new_req = state["proposed_request"].copy() if "url" in upd: new_req["url"] = upd["url"] if isinstance(upd.get("params"), dict): new_req.setdefault("params", {}).update(upd["params"]) return Command(goto="b_gate", update={"proposed_request": new_req,
```





```
"decision": "revised"}) Pause execution and wait for human decision. Present the proposed request for inspection. Enforce structured approval/revision schema. On approval, route to the call step. On revision, loop back to the gate with updated request. On resume you pass Command(resume={"action": "approve"}) to continue, or {"action": "revise", "update": {...}} to merge edits and loop back to the gate.
```

<!-- PDF_PAGE: 79 -->

# PDF p. 79

Example 2-16 runs the HTTP call only after approval and stores api\_result . You can reject to prevent execution, and routing depends on human input.

## Example 2-16. Execute approved HTTP call

```
def b_call(state: BState) -> BState: import requests r = requests.get(state["proposed_request"]["url"], params=state["proposed_request"]["params"], timeout=10) return {"api_result": {"status_code": r.status_code, "url": r.url}}
```





- Run the external request only after approval.
- Store result under api\_result in state.

You use review and edit to correct or improve model output by writing directly to the state. Here, Example 2-17 generates a short summary with the LLM and stores it in summary .

## Example 2-17. Generate summary text

```
def c_write(state: CState) -> CState: text = LLM.invoke("Write 2 sentences about why human in the loop matters for agents").content return {"summary": text}
```





- Ask the LLM to produce a candidate summary.
- Store summary in state for later review.

Example 2-18 pauses with interrupt(...) that includes a JSON schema asking for edited\_text .

## Example 2-18. Interrupt for human edit

```
def c_edit(state: CState) -> CState: res = interrupt({ "task": "Edit the summary text", "summary": state["summary"], "schema": { "type": "object",
```

<!-- PDF_PAGE: 80 -->

# PDF p. 80

```
"properties": {"edited_text": {"type": "string"}}, "required": ["edited_text"] } }) return {"summary": res["edited_text"]}
```

- Pause and request edit input from human.
- Provide the generated summary for inspection.
- Restrict edits to a string field.
- Overwrite summary with human revision.

You resume with Command(resume={"edited\_text": "your revision"}) . The node restarts and returns your edit instead of pausing, and then the graph updates summary with the human version. This means you literally pause to review and then overwrite the graph state with the edited content.

You use review tool calls when a tool may affect external systems and needs inspection of arguments. Example 2-19 wraps any tool with an interrupt([...]) . The interrupt payload asks for accept, edit, or respond.

## Example 2-19. Wrap tool with review gate

```
def add_hitl(tool_obj: BaseTool | Any) -> BaseTool: if not isinstance(tool_obj, BaseTool): tool_obj = tool(tool_obj) @tool(tool_obj.name,description=tool_obj.description, args_schema=tool_obj.args_schema) def wrapped(**tool_input): request = [{ "action_request": {"action": tool_obj.name, "args": tool_input}, "config": {"allow_accept": True , "allow_edit": True , "allow_respond": True }, "description": "Review this tool call" }] response = interrupt(request)[0] if response["type"] == "accept":
```

<!-- PDF_PAGE: 81 -->

# PDF p. 81

```
return tool_obj.invoke(tool_input) if response["type"] == "edit": new_args = response["args"]["args"] return tool_obj.invoke(new_args) if response["type"] == "response": return response["args"] raise ValueError ("Unsupported interrupt response type") return wrapped
```















- Wrap original tool call in a review request.
- Pass tool name and arguments for inspection.
- Allow human to accept, edit, or respond.
- Pause until decision is received.
- Execute original tool call if accepted.
- Execute tool with revised arguments.
- Replace tool output with human response.

You can resume with one of these commands:

```
{"type": "accept"} {"type": "edit", "args": {"args": {"query": "weather in NY"}}} {"type": "response", "args": "Skip the tool right now"}
```

The wrapper executes the original tool call, executes with edited args , or returns a human message instead of calling the tool. With that, you inspect and approve tool calls before they hit the outside world.

## INTERRUPTS AND SIDE EFFECTS

Never put side-effecting code (API calls, DB writes) in the same node as interrupt(...) . Always pause first, then execute effects only after explicit approval to avoid repeats when resuming.

<!-- PDF_PAGE: 82 -->

# PDF p. 82

There might also be occasions when you want to collect parallel inputs and resume the graph once all of them are available. This is useful when independent human decisions can happen at the same time, such as parallel review of two generated text sections, separate legal and technical approvals, or multiple analysts validating different parts of an agent's output before the workflow continues. In Example 2-20 you see how you can implement this.

## Example 2-20. Parallel human interrupts

```
class DState (TypedDict, total= False ): text_1: str text_2: str def d_h1(state: DState): v = interrupt({"text_to_revise": state["text_1"]}) return {"text_1": v} def d_h2(state: DState): v = interrupt({"text_to_revise": state["text_2"]}) return {"text_2": v} def build_graph_D(): g = StateGraph(DState) g.add_node("d_h1", d_h1) g.add_node("d_h2", d_h2) g.add_edge(START, "d_h1") g.add_edge(START, "d_h2") g.add_edge("d_h1", END) g.add_edge("d_h2", END)
```

```
return g.compile(checkpointer=CHECKPOINTER)
```

- Interrupt for first text input.
- Update state with revised text\_1 .
- Interrupt for second text input.
- Update state with revised text\_2 .
- Add both nodes to the graph.
- Both nodes branch directly from START .

<!-- PDF_PAGE: 83 -->

# PDF p. 83

- Compile with checkpointer so both interrupts can resume.



Here, both nodes start from START and each calls interrupt(...) . You use Example 2-21 to build a dictionary that maps interrupt\_id to its value, and then resume with Command(resume=that\_map) .

## Example 2-21. Resume multiple interrupts

```
def wait_for_interrupt_and_prompt(app, cfg): state = app.get_state(cfg) ints = getattr(state, "interrupts", []) or [] if not ints: print("No interrupts pending") return None if len(ints) > 1: print(" \n Multiple interrupts pending:") for i, it in enumerate(ints, 1): print(f"[{i}] id={it.interrupt_id} value= {jdump(it.value)}") print("Enter values per interrupt. Leave blank to echo original.") resume_map = {} for it in ints: val = input(f"Value for {it.interrupt_id}: ").strip() if val: try : resume_map[it.interrupt_id] = json.loads(val) except Exception : resume_map[it.interrupt_id] = val else : resume_map[it.interrupt_id] = it.value return Command(resume=resume_map)
```

- Collect any pending interrupts from state.
- Handle multiple interruptions at once.
- Print each interrupt ID and its current value.
- Ask the human for a new value per interrupt.
- Try to parse as JSON for structured edits.

<!-- PDF_PAGE: 84 -->

# PDF p. 84

Keep the original value if no input is given. Resume execution with a full map of updated values.

As you've seen, there isn't a single 'right' way to add human oversight. You can choose from different patterns depending on the sensitivity of the task and the amount of control you want to keep. I encourage you to experiment with these patterns in the provided notebook, as this makes it easier to see how human oversight can evolve from simple approval gates into richer collaborations between human and agents.

## Advanced Agent Paradigms: Supervisor and Hierarchical Agents

If your tasks start getting more complex than the ones you've seen so far, or if you notice your agent struggling, it can help to break the task into smaller subtasks. Think of it like building a team: each person brings a different skill to the table, and together they solve the larger challenge. In the same way, you can introduce smaller, independent agents that form a MAS. One common setup is the supervisor architecture , where every agent reports to a single supervisor that decides who should act next. A more advanced version is the hierarchical architecture , where you don't just have one supervisor, but supervisors of supervisors. This generalization allows for more flexible control flows. This is different from ToT. ToT uses branching to explore multiple possible reasoning paths for the same task. A supervisor or hierarchical MAS uses routing to decide which specialized agent or subteam should act next. In other words, ToT organizes alternatives in thought space, while MAS architectures organize work across agents. The diagram in Figure 2-4 shows how a single-agent setup compares to these two multi-agent patterns.

<!-- PDF_PAGE: 85 -->

# PDF p. 85

Figure 2-4. Comparison of single, supervisor, and hierarchical agent architectures.



The primary benefits of using a MAS are its modularity, specialization, and control. By separating functionality across agents, you make the overall system easier to develop, test, and maintain. Each agent can be designed as a domain expert, which boosts the system's performance as a whole. And unlike simple function calling, a multi-agent setup also gives you explicit control over how agents communicate with one another.

## Building a Hierarchical Research Team

To make the idea of supervisors and subagents concrete, let's walk through an example where you build a hierarchical research team. I'll use LangGraph's prebuilt, reusable create\_react\_agent component to fast-track the implementation of a ReAct agent. Each worker agent then gets a clear role: some focus on web search, others scrape pages, query Exa for more structured search results, or even look up patents on Google. A supervisor agent sits on top, coordinating the specialists and deciding who should act next based on the current task, the conversation state, and the latest outputs returned by the worker agents. The end goal is to assemble a market research team. Figure 2-5 shows the final application you're building.

### Visual content transcribed from the original PDF

Single agent: LLM interacts directly with tools. Supervisor: one LLM coordinates multiple LLM agents with tools. Hierarchical: the upper supervisor delegates through intermediate teams with their own agents.

[Original figure 1 from PDF p. 85 no Drive](https://drive.google.com/file/d/1xuaSNkkr4OSU-Pi68YpLjlf_fplhrdwY/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0085-figure-1.png`

<!-- PDF_PAGE: 86 -->

# PDF p. 86

Figure 2-5. Final application with a hierarchical architecture.



But before you get there, you'll start smaller by building your first supervisor setup: the research team. You see the overview of the team you create in Figure 2-6. Once that's in place, the second step is to add a writing team. This group will take the output from the research team and save it to your file system as a simple text file.

Figure 2-6. Flow diagram for the research team.



I'll leave out the details of how to create tools, since you already learned this in Chapter 1 (Example 1-2). The first thing you need is a helper (Example 2-22) to create your supervisor. This function acts as a router (see 'Mapping FSM/HSM to Agent Frameworks') that decides which worker should take the next step, or whether the process should finish.

### Visual content transcribed from the original PDF

The top supervisor chooses research_team, writing_team, or __end__, with return arrows from both teams. The research supervisor can route to exa_search, patent_research, search, web_scraper, or __end__.

[Original figure 1 from PDF p. 86 no Drive](https://drive.google.com/file/d/15Qhs19jZUFnUy3s6ME_WZbPmSPijF4hE/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0086-figure-1.png` · [Original figure 2 from PDF p. 86 no Drive](https://drive.google.com/file/d/18ladWPYyLY5CW8TcDvcFlv3tuJpjrE1E/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0086-figure-2.png`

<!-- PDF_PAGE: 87 -->

# PDF p. 87

## Example 2-22. Helper function for supervisor

```
class State (MessagesState): next: str def make_supervisor_node(llm: BaseChatModel, members: list[str]) -> str: options = ["FINISH"] + members system_prompt = ( "You are a supervisor tasked with managing a conversation between the" f" following workers: {members}. Given the following user request," " respond with the worker to act next. Each worker will perform a" " task and respond with their results and status. When finished," " respond with FINISH." ) class Router (TypedDict): """Worker to route to next. If no workers needed, route to FINISH.""" next: Literal[*options] def supervisor_node(state: State) -> Command[Literal[*members, "__end__"]]: """An LLM-based router.""" messages = [ {"role": "system", "content": system_prompt}, ] + state["messages"] response = llm.with_structured_output(Router).invoke(messages) goto = response["next"] if goto == "FINISH": goto = END return Command(goto=goto, update={"next": goto}) return supervisor_node
```

```
Create the state to keep track of the next worker. Define a helper that builds a supervisor node for any set of agents.
```

<!-- PDF_PAGE: 88 -->

# PDF p. 88

- Provide a system prompt that tells the LLM how to act as the supervisor.
- Use structured output to reliably decide which worker to call next.
- Allow the workflow to terminate cleanly when the supervisor says FINISH .

Next, you need a helper to create your worker nodes-how to implement this is shown in Example 2-23. This makes the setup concise and reusable, so you don't have to repeat the same boilerplate each time you add a new agent.

## Example 2-23. Helper function for node creation

```
def make_react_worker_node( *, llm: ChatOpenAI, name: str, tools: list, prompt: str | None = None , goto: str = "supervisor", ): agent = create_react_agent(llm, tools=tools, prompt=prompt) def node(state: State) -> Command[Literal["supervisor"]]: result: Dict[str, Any] = agent.invoke(state) msgs: Sequence[BaseMessage] = result.get("messages", []) content = getattr(msgs[-1], "content", "") if msgs else "" return Command( update={"messages": [HumanMessage(content=content, name=name)]}, goto=goto, ) return node
```

- Create a specialized ReAct agent with its tools and role prompt.
- Invoke the agent with the current state.
- Pass the agent's latest output back into the state and return to the supervisor.

<!-- PDF_PAGE: 89 -->

# PDF p. 89

Once you have these helpers, you can move on to defining your agents. It's helpful to give each agent a specific role. Since the goal here is to build a market research team, the roles should be very targeted. My role prompts are shown in Example 2-24.

## Example 2-24. Assign roles to research agents

```
SEARCH_PROMPT = """Role: Web researcher. Use the search tool and return a concise research note with sources. No follow-up questions.""" SCRAPER_PROMPT = """Role: Web scraper. Use the scraping tool to fetch details from given URLs and summarize key findings. No follow-up questions.""" EXA_PROMPT = """Role: Research assistant. You can search for all recent info on Exa Search. Your response should clearly articulate the key points you found.""" PATENT_PROMPT = """Role: Market researcher with 20 years of experience. You are very knowledgeable in patent research and in finding up-todate info
```

about patents using the Google Patents API."""

Now, let's create the agents. Using the helper from Example 2-23, you can instantiate each worker and assign it the appropriate role and tool. The implementation is shown in Example 2-25.

## Example 2-25. Create research agents

```
specs = [ dict( name="search", tools=[tavily_tool], prompt=SEARCH_PROMPT, ), dict( name="web_scraper", prompt=SCRAPER_PROMPT, ), dict(
```

```
tools=[scrape_webpages], name="exa_search",
```

<!-- PDF_PAGE: 90 -->

# PDF p. 90

```
tools=[exa_search_tool], prompt=EXA_PROMPT, ), dict( name="patent_research", tools=[patent_search], prompt=PATENT_PROMPT, ), ] nodes = {s["name"]: make_react_worker_node(llm=llm, **s) for s in specs} search_node = nodes["search"] web_scraper_node = nodes["web_scraper"] exa_search_node = nodes["exa_search"] patent_research_node = nodes["patent_research"]
```





- Define each worker with its tools and role.

Use the helper to instantiate all workers without repeating boilerplate.

To complete the supervisor architecture, we need to set up a supervisor that can coordinate across all four research agents. This ensures that the workflow doesn't stall and that each agent contributes at the right time. See Example 2-26 for the implementation.

## Example 2-26. Create research supervisor node

```
research_supervisor_node = make_supervisor_node( llm, ["search", "web_scraper", "exa_search", "patent_research"] )
```



Create a supervisor that coordinates across all four research agents.

Finally, we need to build the actual graph by registering nodes and connecting the edges that define how control flows between them. This results in a fully functioning research team graph, as shown in Example 227.

<!-- PDF_PAGE: 91 -->

# PDF p. 91

```
research_builder = StateGraph(State) research_builder.add_node("supervisor", research_supervisor_node) research_builder.add_node("search", search_node) research_builder.add_node("web_scraper", web_scraper_node) research_builder.add_node("exa_search", exa_search_node) research_builder.add_node("patent_research", patent_research_node) research_builder.add_edge(START, "supervisor") research_builder.add_edge("search", "supervisor") research_builder.add_edge("web_scraper", "supervisor") research_builder.add_edge("exa_search", "supervisor") research_builder.add_edge("patent_research", "supervisor") research_graph = research_builder.compile()
```

- Register supervisor and worker nodes.
- Connect edges so all workers route back to the supervisor.
- Compile the graph into an executable workflow.

To test this setup, you can run the code from Example 2-28.

## Example 2-28. Run research team with prompt

```
for s in research_graph.stream( {"messages": [("user", """What are AI agents? Are there any patents out there about LLM agents?""")]}, {"recursion_limit": 100}, ): print(s) print("---")
```

- Run the research graph on a query; the supervisor orchestrates which agents act.

This returns a short description of the AI agents and then uses the patent tool to check for recent patents. The steps look like this (I've left out the actual messages between agents for brevity):

<!-- PDF_PAGE: 92 -->

# PDF p. 92

{'supervisor': {'next': 'search'}} {'supervisor': {'next': 'patent\_research'}} {'supervisor': {'next': '\_\_end\_\_'}}

You can set up your writing team in the same way. The notebook for this section includes the full working code, but Figure 2-7 gives you a quick overview of what the writing team looks like.



Figure 2-7. Flowchart for writing team.

This modular approach makes it easy to compose increasingly capable MASs step-by-step: first by wiring up specialized workers, then by combining entire teams into larger graphs. In practice, this means you can start small-say with search, scraping, and patent lookup in a research team, and then plug that into a writing team to form a full end-to-end pipeline, or extend it even further with internal data and chart writing and plotting agents. To move from individual teams to a proper hierarchy, you'll need to build another graph that ties everything together. Think of this as your 'super graph,' shown in Example 2-29.

## Example 2-29. Build hierarchical architecture

```
super_builder = StateGraph(State) super_builder.add_node("supervisor", teams_supervisor_node) super_builder.add_node("research_team", call_research_team) super_builder.add_node("writing_team", call_paper_writing_team) super_builder.add_edge(START, "supervisor") super_graph = super_builder.compile()
```

### Visual content transcribed from the original PDF

The writing supervisor can route to chart_generator, doc_writer, note_taker, or __end__. The tool roles return to the supervisor.

[Original figure 1 from PDF p. 92 no Drive](https://drive.google.com/file/d/1_icQy63wRr-XjlEe_KRei223at_HCtZC/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0092-figure-1.png`

<!-- PDF_PAGE: 93 -->

# PDF p. 93

Once that's in place, you can prompt your hierarchical MAS as shown in Example 2-30.

## Example 2-30. Run hierarchical MAS

```
TARGET_FILE = "semiconductor_whitepaper.txt" TASK_MSG = f""" Write an 800-word research report whitepaper on semiconductor development. Start with an executive summary of your findings. Search for relevant recent patents and include links to them. IMPORTANT: Provide links to all your sources. Finally, save the full report to disk as a .txt file using the write_document tool. Use file_name="{TARGET_FILE}". """ for step in super_graph.stream( { "messages": [ ("user", TASK_MSG.strip()) ], }, {"recursion_limit": 150}, ): print(step) print("---") Running this setup will result in the following sequence of supervisor decisions (messages again omitted): {'supervisor': {'next': 'research_team'}} {'supervisor': {'next': 'writing_team'}} {'supervisor': {'next': 'writing_team'}} {'supervisor': {'next': '__end__'}}
```

At the end of the run, the report is successfully saved to semiconductor\_whi⁠ tep⁠ ap⁠ er .txt . In practice, this workflow takes only about two minutes to gather the research, generate the text, and write everything to file.

<!-- PDF_PAGE: 94 -->

# PDF p. 94

## Developing a Swarm of Agents

Another important paradigm is the swarm architecture. Here, agents hand off control to one another dynamically based on their specializations. Unlike a strict hierarchy, swarms emphasize peer-to-peer collaboration. The system keeps track of which agent was last active so that subsequent interactions continue seamlessly with the right one. This back-and-forth exchange allows work to bounce naturally between agents, such as when a researcher gathers sources and then hands them to a writer, who may in turn request more data before finishing the synthesis. Figure 2-8 illustrates this continuous flow.



Figure 2-8. Handoff flow between a swarm of agents.

### Visual content transcribed from the original PDF

__start__ can route to research_assistant or writer_assistant. The assistants can hand off in both directions.

[Original figure 1 from PDF p. 94 no Drive](https://drive.google.com/file/d/1_X-8znatH3YLtBxL_MIuA1c3FG032uq7/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0094-figure-1.png`

<!-- PDF_PAGE: 95 -->

# PDF p. 95

LangGraph provides an open source library to fast-track the development of swarms of agents. By default, the agents in the swarm use handoff tools created with the prebuilt create\_handoff\_tool . You can also create your own custom handoff tools to better fit your workflow. For example, you might:

- Change the tool name or description to make the handoff purpose clearer.
- Add tool call arguments for the LLM to populate, such as a specific task description for the next agent.
- Control what data is passed to the next agent. By default, create\_handoff\_tool passes the full message history (all prior agent messages) and a tool message confirming the handoff, but you may choose to send only a filtered subset of context.

Before wiring up a full swarm, you first need to define the handoff helpers as shown in Example 2-31. These tools act as signals that let one agent pass control to another. In the example that follows, the research assistant can hand off to the writer once enough sources are collected, and the writer can hand control back if more evidence is needed.

## Example 2-31. Create handoff tools

```
to_writer = create_handoff_tool( agent_name="writer_assistant", description="""Transfer to the writing assistant to synthesize sources into an answer.""", ) to_research = create_handoff_tool( agent_name="research_assistant", description="""Return to the research assistant to fetch or scrape more sources.""", )
```



Defines a tool that lets the research assistant hand off to the writing assistant

<!-- PDF_PAGE: 96 -->

# PDF p. 96

- Defines the reverse tool so the writer can send control back to the research assistant

Once you have the handoff helpers in place, you can move on to defining your agents. It's helpful to keep the roles very distinct. In this setup you want one agent focused purely on research, and the other focused on writing. The handoff tools ensure that the workflow can bounce back and forth when more sources are needed or when it's time to synthesize. The roles are shown in Example 2-32.

```
research_assistant = create_react_agent( model=llm, tools=[tavily_tool, scrape_webpages, to_writer], prompt=( """You are a research assistant. Search the web with Tavily. When you have 3 to 5 solid sources, scrape key pages for details, then hand off to the writer assistant.""" ), name="research_assistant", ) writer_assistant = create_react_agent( model=llm, tools=[to_research], prompt=( """You are a writing assistant. Read the provided documents and messages. Synthesize a concise answer with citations by site name in brackets. If sources are thin or unclear, hand back to research with a short request.""" ), name="writer_assistant", )
```

Example 2-32. Assign roles to research and writing assistants

- Defines the research assistant, responsible for web search and scraping
- Grants the research assistant access to its tools, including the handoff to the writer

<!-- PDF_PAGE: 97 -->

# PDF p. 97

- Defines the writing assistant, responsible for synthesis and citation
- Allows the writer to hand control back to the research assistant if more evidence is needed





Now that both roles are defined, we can wire them into a swarm. The swarm provides the coordination mechanism: it starts with the research assistant by default, but allows handoff to the writer and back again until the task is complete. The implementation is shown in Example 2-33.

## Example 2-33. Build research-writer swarm

```
swarm = create_swarm( agents=[research_assistant, writer_assistant], default_active_agent="research_assistant", ).compile()
```

To test the system, you can run the following example prompt. Here, I requested a summary of fintech licensing in Switzerland. The swarm first searches for sources, then hands off to the writing assistant for synthesis, and if needed returns to research for more data. See Example 2-34 for the prompt.

## Example 2-34. Run research-writer swarm

```
user_request = { "messages": [ { "role": "user", "content": ( """Find the current Swiss fintech licensing options for small startups. Gather authoritative sources and produce a short summary with three bullet points and references.""" ), } ] } for chunk in swarm.stream(user_request): print(chunk) print()
```

<!-- PDF_PAGE: 98 -->

# PDF p. 98

- Defines a user prompt asking for fintech licensing details in Switzerland
- Streams the results from the swarm, showing the handoff-driven workflow in action

The run produces three clean bullet points with references, citing official Swiss regulator pages and trusted financial sources. However, if the writer finds the evidence too thin, it can trigger a return handoff to research. The full cycle takes just about 30 seconds to gather the information and generate the final structured output. The supervisor, hierarchical, and swarm architectures from this section show how different coordination strategies affect MASs. Supervisors provide centralized control, hierarchies allow scalable organization into teams of teams, and swarms emphasize flexible peer-to-peer collaboration. Table 2-4 compares these patterns and highlights when to use each one.

<!-- PDF_PAGE: 99 -->

# PDF p. 99

Table 2-4. Pattern summary: multi-agent coordination strategies

| Architecture   | When to use                                                   | Benefits                                             | Trade-offs                                       |
|----------------|---------------------------------------------------------------|------------------------------------------------------|--------------------------------------------------|
| Supervisor     | Small teams of agents with clear task boundaries              | Simple setup; strong control; avoids deadlocks       | Central bottleneck; single point of failure      |
| Hierarchical   | Larger, multiteam workflows requiring scalability             | Modular; scalable; mirrors organizational structures | Harder to debug; requires careful design         |
| Swarm          | Dynamic collaboration between peers (e.g., research ↔ writer) | Flexible; natural back-and-forth flow                | Less predictable; requires robust handoff design |

This shows how each coordination pattern supports different scales and styles of agent collaboration. By mixing and matching them, you can shape agent workflows that balance control, scalability, and adaptability within your overall MAS design.

## Conclusion

The big takeaway from this chapter is that an AI agent's intelligence also comes from its architecture, not just from the LLM it uses. In light of this, you explored how architectural patterns shape the intelligence and reliability of AI agents. By moving beyond single-step execution, you saw how reasoning loops like CoT, ToT, and ReAct embed structure into the agent's thought process, making outputs more deliberate and transparent. Equally important, you saw how human-in-the-loop can make your agents more secure. Interrupts, approval gates, and review steps demonstrated how guardrails make agents trustworthy in real-world settings where errors carry real consequences. The balance between autonomy and oversight is a defining theme of modern agent design. You also learned how these reasoning methods extend into MASs. Supervisor and hierarchical architectures distribute tasks across specialized workers, while swarm setups enable flexible handoffs between peers. Together, these paradigms show that agent intelligence is not just about stronger models, but about how those models are orchestrated into systems that can plan, act, and reflect. With these foundations in place, you're ready to move to the next level. In Chapter 3, you'll explore advanced paradigms that extend these architectures toward scalable execution, deeper planning strategies, and more sophisticated reasoning methods. This will show you how to design agents that can not only react and reflect, but also plan at scale and coordinate complex workflows across larger systems.

<!-- PDF_PAGE: 100 -->

# PDF p. 100

The big takeaway from this chapter is that an AI agent's intelligence also comes from its architecture, not just from the LLM it uses. In light of this, you explored how architectural patterns shape the intelligence and reliability of AI agents. By moving beyond single-step execution, you saw how reasoning loops like CoT, ToT, and ReAct embed structure into the agent's thought process, making outputs more deliberate and transparent. Equally important, you saw how human-in-the-loop can make your agents more secure. Interrupts, approval gates, and review steps demonstrated how guardrails make agents trustworthy in real-world settings where errors carry real consequences. The balance between autonomy and oversight is a defining theme of modern agent design. You also learned how these reasoning methods extend into MASs. Supervisor and hierarchical architectures distribute tasks across specialized workers, while swarm setups enable flexible handoffs between peers. Together, these paradigms show that agent intelligence is not just about stronger models, but about how those models are orchestrated into systems that can plan, act, and reflect. With these foundations in place, you're ready to move to the next level. In Chapter 3, you'll explore advanced paradigms that extend these architectures toward scalable execution, deeper planning strategies, and more sophisticated reasoning methods. This will show you how to design agents that can not only react and reflect, but also plan at scale and coordinate complex workflows across larger systems.

1

[Jason Wei et al. 'Chain-of-Thought Prompting Elicits Reasoning in Large Language Models'](https://arxiv.org/abs/2201.11903)

(2023).

2 Shunyu Yao et al. 'Tree of Thoughts: Deliberate Problem Solving with Large Language Models' (2023).

3

[Shunyu Yao et al. 'ReAct: Synergizing Reasoning and Acting in Language Models' (2023).](https://arxiv.org/abs/2210.03629)
