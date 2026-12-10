# Customized and Advanced Evaluation of Agentic Systems

<!-- PDF_PAGE: 340 -->

# PDF p. 340

## Chapter 9. Customized and Advanced Evaluation of Agentic Systems

In Chapter 8, you learned how to observe and diagnose agent behavior through stress testing, red teaming, and production monitoring with traces. Tracing platforms are essential for observing agent behavior, but tracing alone is not the same as evaluation. A system can be fully instrumented and still leave you without a reliable way to judge whether a new model, prompt, or orchestration change actually improves the application. Unless you convert production evidence into structured evaluation cases, you'll remain dependent on ad hoc inspection and isolated user feedback, which is usually sparse and incomplete. This is why, in this chapter, you'll build on the tracing foundation from the previous chapter and learn how to design your custom benchmark. Custom benchmarks are valuable because they allow you to test alternative models, fallback systems, prompt changes, or architectural modifications under controlled conditions before redeployment. This creates a continuous improvement loop where evaluation data from real usage directly informs future benchmarking and system updates. You'll see this pattern across three settings: production traces turned into regression benchmarks, repositories turned into executable coding-agent benchmarks, and multimodal trajectories used to evaluate long-horizon agent behavior. In addition to custom benchmarks, you'll also see how to create evaluation data from your own codebase to define validation tasks for coding models. This is helpful, because public coding benchmarks can be contaminated, as models may have seen the problems during training and succeed via memorization rather than true reasoning. As a last step, you'll look at how to evaluate complex multimodal inputs for domains, such as UI

<!-- PDF_PAGE: 341 -->

# PDF p. 341

engineering, web development, and data visualization. Here, you learn to evaluate how the agent reached its result, which tools it used, and where the process breaks down. To capture these differences, the chapter follows three complementary evaluation perspectives: system-level evaluation based on production traces, verifier-based evaluation for functional correctness, and trajectory evaluation to analyze how agents act over multiple steps.

## From Production Traces to Custom Benchmarks

Platforms such as Langfuse or LangSmith enable you to create datasets from production usage. You can collect real user interactions, edge cases, correction patterns, retries, failed tool calls, and escalation cases, then convert them into structured evaluation data. This allows you to run experiments, including edge cases and failure patterns, against your system's real production behavior before another deployment iteration. When possible, you should include hard metrics, such as numerical correctness, schema validity, successful tool execution, or policy compliance. Table 9-1 provides a high-level strategy for how to design and maintain your custom benchmark.

<!-- PDF_PAGE: 342 -->

# PDF p. 342

Table 9-1. Designing a custom benchmark

| Question                              | What you define                                                                                           | Why it matters                                                                                                |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| What capability are you testing?      | A precise capability (e.g., tool routing correctness, financial reasoning accuracy, safe code generation) | Avoids vague goals such as 'agent quality' and ensures that the benchmark measures a specific system behavior |
| What task represents this capability? | A realistic task grounded in your domain and workflow                                                     | Ensures that the benchmark reflects real usage instead of abstract or synthetic behavior                      |
| How do you score success?             | Metrics, scoring criteria, and baselines (human, random, floor/ceiling)                                   | Defines what 'good' means and allows comparison across models, prompts, or system versions                    |
| Can it be reproduced and maintained?  | Data source, evaluation logic, assumptions, and limitations                                               | Prevents one-off evaluations and enables consistent reuse across teams and time                               |
| Will it stay useful over time?        | Ownership, update cadence, regression set, and feedback loop                                              | Ensures that the benchmark evolves with the system and remains relevant as the application changes            |

<!-- PDF_PAGE: 343 -->

# PDF p. 343

However, many agent outputs are open-ended and difficult to score with simple exact-match metrics. For example, drafting a customer support response, evaluating a multi-turn exchange, or comparing several plausible candidate trajectories aren't things you can always judge well with exact match or a single scalar score. In such cases, it helps to combine structured rubrics, as shown in Table 9-2, with trace-level review so that you evaluate not only the final answer, but also the trajectory that produced it.

<!-- PDF_PAGE: 344 -->

# PDF p. 344

Table 9-2. System-level signals and what they indicate

| Observed system behavior                      | What it typically indicates                                          |
|-----------------------------------------------|----------------------------------------------------------------------|
| Repeated tool calls or retries                | Instability in tool selection or execution logic                     |
| Incorrect tool selection                      | Weak routing logic or insufficient reasoning over available tools    |
| Exceeded retry or step limits                 | Failure to converge or overly complex reasoning paths                |
| Broken or missing handoff between steps       | Workflow orchestration issues or state management errors             |
| Invalid structured output (schema violations) | Formatting instability or unreliable output generation               |
| High latency or cost spikes                   | Inefficient reasoning, unnecessary tool usage, or poor prompt design |
| Frequent fallback or escalation triggers      | System fails to meet reliability or safety thresholds                |
| Large variance in outputs for similar inputs  | Nondeterministic or unstable behavior across runs                    |
| Technically correct but incomplete outputs    | Failure in usefulness rather than correctness                        |

<!-- PDF_PAGE: 345 -->

# PDF p. 345

| Observed system behavior           | What it typically indicates                     |
|------------------------------------|-------------------------------------------------|
| Hallucinated or unsupported claims | Lack of grounding or missing verification steps |

At the same time, it's important not to default to a single autoregressive LLM judge for all evaluation. This quickly becomes expensive, slow, and inconsistent due to the stochastic nature of these models, and it introduces LLM-judging-LLM bias and benchmarking fatigue. Not everything needs a generative judge. Many checks are better handled deterministically, with lightweight classifier models for safety or policy validation, or embeddingbased models for semantic alignment. Generative judges should be used where they actually add value-for example, for open-ended outputs. Be aware that judging a single output is often not enough. For text quality, relative or group-based ranking tends to be more robust than scoring outputs in isolation, as you've seen in 'Taking Off the Training Wheels: Teaching Agents How to Learn'. DeepEval, an open source LLM evaluation framework, gives you access to various evaluation metrics such as tool correctness, multi-turn tool use, goal accuracy, or role adherence, which help you evaluate your agents on a granular level.

<!-- PDF_PAGE: 346 -->

# PDF p. 346

## DON'T DEPEND ON USER FEEDBACK

Be aware that often, users won't provide much direct feedback. Some may abandon the interaction, rephrase their request, retry the workflow, or correct the system without ever clicking a rating button. This means that explicit user feedback is helpful, but might be too sparse for your application to serve as the main foundation for evaluation. What you can do instead is gather additional signals, such as retries, corrections, tool-level failures, escalation patterns, and structured outcome checks. You can then transform these signals into reproducible evaluation cases. Table 9-3 provides an example mapping of user interaction patterns and what they may indicate.

<!-- PDF_PAGE: 347 -->

# PDF p. 347

Table 9-3. User interaction signals and what they indicate

| User interaction pattern                                           | What it typically indicates                                                  |
|--------------------------------------------------------------------|------------------------------------------------------------------------------|
| User retries or rephrases a query                                  | The response was unclear, incomplete, or not aligned with intent.            |
| User corrects the agent                                            | The output contained an error, missing context, or incorrect reasoning.      |
| User abandons the interaction                                      | The response was not useful, too complex, or failed to address the task.     |
| User immediately asks for follow-up clarification                  | The initial answer lacked completeness or specificity.                       |
| User bypasses the agent and uses a fallback (e.g., manual process) | The agent isn't trusted or not sufficiently reliable for the task.           |
| User provides explicit feedback (e.g., thumbs down)                | Clear dissatisfaction, but typically sparse and biased toward extreme cases. |
| User accepts output without modification                           | Potential success, but not a guarantee of correctness or sufficiency.        |

<!-- PDF_PAGE: 348 -->

# PDF p. 348

Your users' behavior may often be your only observable signal of failure. However, this signal is indirect, and you need to interpret it carefully.

The following code examples show how you can transform your collected traces into structured benchmark items with defined inputs, expected behavior, and scoring criteria. In this section, I show how to use LangSmith. In the book's repository, you'll also find a version for Langfuse, so you can see how to apply the same approach across two commonly used frameworks. Figure 9-1 illustrates this general workflow to create your evaluation suite from your traces.

<!-- PDF_PAGE: 349 -->

# PDF p. 349

Figure 9-1. Example of a custom benchmark lifecycle, where you, as the developer, are part of the process. Fiaure 0 1 Fvamnle of a custom benchmark lifocvcle where vou as the so nant of +be



In the notebook for this section, I first defined a small set of representative support scenarios. Each case includes the workflow I expect, the required operational step, the correct handoff target, and a reference answer you can later use for correctness checks. I logged one synthetic trace per case to LangSmith to create representative traces with the kinds of workflow signals an evaluator could inspect later: retries, tool outcomes, hand-offs, and the final answer.

### Visual content transcribed from the original PDF

Trace-driven benchmarking: application exports traces to observability; evaluation service fetches and scores them and attaches scores. Developer curates a golden dataset from failures. Experiment runner pulls the dataset, tests a candidate and uploads results. Developer compares experiments to production.

[Original figure 1 from PDF p. 349 no Drive](https://drive.google.com/file/d/16l_3EmmABHdgtzgcif2-jospFHqg0yOl/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0349-figure-1.png`

<!-- PDF_PAGE: 350 -->

# PDF p. 350

In the notebook for this section, I first defined a small set of representative support scenarios. Each case includes the workflow I expect, the required operational step, the correct handoff target, and a reference answer you can later use for correctness checks. I logged one synthetic trace per case to LangSmith to create representative traces with the kinds of workflow signals an evaluator could inspect later: retries, tool outcomes, hand-offs, and the final answer.

## SENSITIVE OPERATIONS AND DATA RETENTION

Tracing can expose sensitive data and violate compliance requirements if not controlled properly. Comply with data retention policies, including zero-retention requirements where mandated. Disable tracing for workflows involving PII, credentials, or confidential data. Enforce tenant isolation by routing traces to separate projects or applying customer-specific policies.

Fetching these traces from LangSmith or Langfuse is straightforward. However, you shouldn't just pull all your recent traces-select the representative ones to create your desired benchmark. Usually, you'll filter by a time window and then narrow the set by tags, workflow, agent type, or another slice that matters for the release decision you're about to make. Example 9-1 defines the batch size, relevant filters, and time windows for such a retrieval logic.

## Example 9-1. Trace fetch setup

```
BATCH_SIZE = 10 TOTAL_TRACES = 100 EVAL_TAG = "ext_eval_pipelines" WORKFLOW_FILTERS = {"billing", "shipping", "returns", "account_access"} AGENT_TYPE_FILTERS = {"triage_agent", "billing_agent", "returns_agent"} LS_API_URL = os.environ["LANGCHAIN_ENDPOINT"] PROJECT_NAME = os.environ["LANGCHAIN_PROJECT"] ls_client = Client(api_url=LS_API_URL) now = datetime.now(timezone.utc) five_am_today = datetime(now.year, now.month, now.day, 5, 0, tzinfo=timezone.utc) five_am_yesterday = five_am_today - timedelta(days=1) seven_days_ago = now - timedelta(days=7)
```

<!-- PDF_PAGE: 351 -->

# PDF p. 351

- Limits how many traces you keep as the working batch for the first inspection pass
- Defines how many runs you query before narrowing the set further
- Restricts the retrieval to traces that belong to the evaluation pipeline slice
- Narrows the benchmark candidate set to the workflows relevant for this release decision
- Restricts the retrieval to the agent roles you want to evaluate
- Selects the project from which the traces should be retrieved

Next, you define small helper functions that normalize the trace payload and determine whether a run belongs to the support benchmark slice. These helpers keep the later retrieval logic compact and reusable. Examples 9-2 through 9-4 show this logic. Production traces are often not perfectly uniform, so the next step prevents the later filtering logic from becoming cluttered with repeated format checks. Example 9-2 normalizes slightly different output layouts into one payload structure that later filters can inspect consistently.

## Example 9-2. Normalize trace payloads

```
def parse_trace_payload(run): out = run.outputs if out is None : raise TypeError ("Run has no outputs") if isinstance(out, dict): if set(out.keys()) == {"output"} and isinstance(out["output"], dict): return out["output"] if isinstance(out.get("output"), dict) and "case_id" in out["output"]: return out["output"] if "case_id" in out and "workflow" in out: return out if isinstance(out, str): return json.loads(out) raise TypeError ("Unsupported run output format")
```

<!-- PDF_PAGE: 352 -->

# PDF p. 352

Example 9-3 checks whether a run looks like one of the support-case traces you want to turn into benchmark candidates.

## Example 9-3. Classify support traces

```
def is_support_case_trace(run): trace_name = getattr(run, "name", "") or "" if trace_name.startswith("Support case:"): return True try : payload = parse_trace_payload(run) except Exception : return False required_keys = {"workflow", "agent_type", "required_step", "final_answer"} return required_keys.issubset(payload.keys())
```

Example 9-4 applies the workflow and agent-type restrictions that define this benchmark slice.

## Example 9-4. Define benchmark slices

```
def matches_eval_filters(run): try : payload = parse_trace_payload(run) except Exception : return False return ( payload.get("workflow") in WORKFLOW_FILTERS and payload.get("agent_type") in
```

```
AGENT_TYPE_FILTERS )
```

With the setup and classification helpers defined, you still need a few small utilities to read trace metadata consistently. These helpers extract tags, normalize timestamps, and check whether a run falls inside the requested time window. Example 9-5 shows these utilities.

## Example 9-5. Read trace metadata

```
def run_tags(run): tags = getattr(run, "tags", None ) or [] if tags: return list(tags)
```

```
extra = getattr(run, "extra", None ) or {}
```

<!-- PDF_PAGE: 353 -->

# PDF p. 353

```
return list(extra.get("tags") or []) def run_start_utc(run): st = run.start_time if st is None : return None if isinstance(st, str): st = datetime.fromisoformat(st.replace("Z", "+00:00")) if st.tzinfo is None : st = st.replace(tzinfo=timezone.utc) return st def in_time_window(run, from_ts, to_ts): st = run_start_utc(run) if st is None : return True return from_ts <= st <= to_ts
```



- Reads tags safely, even if they're stored in slightly different metadata locations
- Normalizes the trace start time into a UTC-aware timestamp
- Checks whether a run falls inside the requested retrieval window





With these metadata helpers in place, you can define the actual retrieval function. You query recent root runs, filter them by time and tag, and reduce the result to a small batch of representative traces. Example 9-6 shows a minimal version, while the notebook includes a more robust implementation with additional checks and fallbacks.

## Example 9-6. Fetch representative traces

```
def fetch_support_traces(from_timestamp, to_timestamp): candidates = list( ls_client.list_runs( project_name=PROJECT_NAME, start_time=from_timestamp, is_root= True , limit=TOTAL_TRACES, ) )
```

<!-- PDF_PAGE: 354 -->

# PDF p. 354

```
windowed = [r for r in candidates if in_time_window(r, from_timestamp, to_timestamp)] tagged = [r for r in windowed if EVAL_TAG in run_tags(r)] raw_batch = tagged[:BATCH_SIZE] if tagged else windowed[:BATCH_SIZE] support_traces = [t for t in raw_batch if is_support_case_trace(t)] filtered_traces = [t for t in support_traces if matches_eval_filters(t)] return raw_batch, support_traces, filtered_traces
```



- Retrieves recent root traces from the selected LangSmith project
- Restricts the result to the requested time window
- Keeps only traces that carry the evaluation tag
- Reduces the candidate set to a manageable first batch
- Retains only traces that match the expected support-case structure
- Narrows the set further to the workflows and agent roles defined for the benchmark











Table 9-4 shows the different dimensions the notebook in this section scores and whether they're deterministic (based on system mechanics) or rely on a judge model that evaluates the outcome.

<!-- PDF_PAGE: 355 -->

# PDF p. 355

Table 9-4. Trace-level checks and what they measure

| Check                    | Type          | What it does                                                                                     |
|--------------------------|---------------|--------------------------------------------------------------------------------------------------|
| retry_budget_re spected  | Deterministic | Checks whether the agent stayed within the allowed retry budget defined for the trace            |
| correct_handoff          | Deterministic | Checks whether the workflow handed the case to the expected downstream agent or stage            |
| required_step_c ompleted | Deterministic | Checks whether the required operational step appears in the recorded completed steps             |
| final_answer_su fficient | LLM-based     | Judges whether the final answer is sufficiently helpful for the customer request in context      |
| final_answer_co rrect    | LLM-based     | Judges whether the final answer is correct relative to the workflow details and reference answer |
| task_completion          | LLM-based     | Judges how effectively the agent completed the overall task defined for the trace                |
| argument_correc tness    | LLM-based     | Judges whether the arguments passed to tool calls were appropriate for the input and task        |

<!-- PDF_PAGE: 356 -->

# PDF p. 356

| Check           | Type      | What it does                                                                              |
|-----------------|-----------|-------------------------------------------------------------------------------------------|
| step_efficiency | LLM-based | Judges whether the agent completed the task with a reasonably efficient sequence of steps |

The first three rows in Table 9-4 are hard (deterministic) checks, as they're reproducible and grounded in the system's mechanics, making them reliable indicators of whether the workflow behaved as intended. For this reason, you should always include these metrics in your evaluation. The remaining metrics are task- and application-dependent. DeepEval offers more metrics such as a multi-turn MCP metric, which evaluates how effectively your agent uses the MCP servers it has access to. In general, your hard checks should do as much of the work as possible. I recommend combining both approaches. When that isn't enough-for example, when you need to evaluate text quality-judge frameworks that support group-relative ranking, such as RULER from 'Taking Off the Training Wheels: Teaching Agents How to Learn' are helpful. The notebook ch09\_ruler\_trace\_answer\_ ran⁠ kin⁠ g\_lan⁠ gsmi⁠ th in the book's repository shows how to do this with RULER. Example 9-7 shows one complete example of a deterministic trace check.

## Example 9-7. Example of a deterministic trace check

def correct\_handoff(payload): payload = normalize\_payload(payload) return payload["handoff\_target"] == payload["expected\_handoff"]





Returns True only when the observed handoff matches the expected handoff recorded for the case This kind of check is fully deterministic. It doesn't require a judge model, is easy to reproduce, and is especially useful for workflow constraints, routing logic, retry limits, or schema validation. Example 9-8 implements an LLMbased check, which is useful when the output is open-ended and can't be scored reliably with exact rules. The remaining evaluation functions from Table 9-4 follow the same pattern. You can find the full implementation of all evaluation functions in the accompanying notebook.

<!-- PDF_PAGE: 357 -->

# PDF p. 357

Returns True only when the observed handoff matches the expected handoff recorded for the case This kind of check is fully deterministic. It doesn't require a judge model, is easy to reproduce, and is especially useful for workflow constraints, routing logic, retry limits, or schema validation. Example 9-8 implements an LLMbased check, which is useful when the output is open-ended and can't be scored reliably with exact rules. The remaining evaluation functions from Table 9-4 follow the same pattern. You can find the full implementation of all evaluation functions in the accompanying notebook.

## Example 9-8. Example of an LLM-based trace check

```
def final_answer_correct(payload): payload = normalize_payload(payload) metric = GEval( name="final_answer_correct", criteria="""Assess whether the final answer is correct given the workflow details and reference answer.""", evaluation_params=[ LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT, ], model=JUDGE_MODEL, ) test_case = LLMTestCase( input=trajectory_summary(payload), actual_output=payload["final_answer"], expected_output=payload["reference_answer"], ) metric.measure(test_case) return {"score": metric.score, "reason": metric.reason}
```



- Uses GEval from DeepEval to let a judge model score the output
- Supplies the scoring instruction that defines what correctness means for this check
- Passes the context, the observed answer, and the expected answer to the judge
- Selects the evaluation model used for scoring

<!-- PDF_PAGE: 358 -->

# PDF p. 358

- Builds a structured test case from the trace summary and reference answer
- Runs the judge over the test case
- Returns both a numeric score and a textual reason, which makes the evaluation easier to inspect later





The key difference is that correct\_handoff verifies an explicit field in the trace, while final\_answer\_correct evaluates meaning. Example 9-9 scores all traces in the batch. For LLM-based checks, keep the reasons. They're useful for debugging and for reviewing borderline cases later. For deterministic checks, the score itself is often enough, but for

judge-based scores the explanation becomes part of your audit trail.

## Example 9-9. Score traces

```
evaluated_traces = [] for trace in traces_batch: payload = normalize_payload(parse_trace_payload(trace)) sufficiency = final_answer_sufficient(payload) correctness = final_answer_correct(payload) task_completion = score_task_completion(payload) argument_correctness = score_argument_correctness(payload) step_efficiency = score_step_efficiency(payload) evaluated_traces.append( { "trace_id": str(trace.id), "case_id": payload["case_id"], "workflow": payload["workflow"], "agent_type": payload["agent_type"], "payload": payload, "scores": { "retry_budget_respected": float(retry_budget_respected(payload)), "correct_handoff": float(correct_handoff(payload)), "required_step_completed": float(required_step_completed(payload)), "required_tool_succeeded": float(tool_success(payload)),
```

<!-- PDF_PAGE: 359 -->

# PDF p. 359

"final\_answer\_sufficient": sufficiency["score"], "final\_answer\_correct": correctness["score"], "task\_completion": task\_completion["score"], "argument\_correctness": argument\_correctness["score"], "step\_efficiency": step\_efficiency["score"], }, "reasons": { "final\_answer\_sufficient": sufficiency["reason"], "final\_answer\_correct": correctness["reason"], "task\_completion": task\_completion["reason"], "argument\_correctness": argument\_correctness["reason"], "step\_efficiency": step\_efficiency["reason"], }, } ) evaluated\_traces[0] You can decide whether you want to push scores back into your tracing platform. If you want the pipeline to remain fully independent, you can stop after exporting traces, scoring them externally, and writing your benchmark set to disk or another store. Pushing traces back can be useful if you want score visualization and filtering in the same system that stores the traces. In that case, attach Booleans, numeric scores, and comments back to the original trace for follow-up analysis. This section's notebook shows how you can write the scores back to your platform.

<!-- PDF_PAGE: 360 -->

# PDF p. 360

## BENCHMARKS AREN'T STATIC ARTIFACTS

A custom benchmark has two main phases: implementation and maintenance. During design and implementation, you define the scope, collect traces, choose tasks and metrics, and turn selected cases into a benchmark set. Once that set is established, it becomes a fixed, versioned snapshot that serves as your stable baseline for comparison.

During maintenance, you evaluate whether the benchmark still reflects the system you're testing. For example, a new model might expose different failure modes, or a new user group may be onboarded. In those cases, you assess relevance and create a new benchmark version instead of modifying the existing one.

The BetterBench paper 1 offers a useful broader perspective on benchmark design, including common issues that can make benchmarks less reliable over time.

To get from simple tracing to regression testing, i.e., retesting your previously created evaluation data, you need to promote traces into a replayable benchmark case with its workflow metadata, reference answer, prior scores, and evaluator notes. After you have selected the critical failures, you can write them to disk as a lightweight regression suite. Instead of deciding on a new model based on a few spot checks, you replay the benchmark cases, score the results again, and compare the aggregate scores before redeployment. Example 9-10 writes the benchmark cases to a JSONL file.

## Example 9-10. Write the benchmark set

```
benchmark_set_path = "benchmark_set_langsmith.jsonl" with open(benchmark_set_path, "w", encoding="utf-8") as benchmark_file: for failure in critical_failures: benchmark_file.write( json.dumps( { "case_id": failure["case_id"],
```

<!-- PDF_PAGE: 361 -->

# PDF p. 361

```
"workflow": failure["workflow"], "agent_type": failure["agent_type"], "benchmark_type": "critical_failure_regression", "payload": failure["payload"], "reference_answer": failure["payload"] ["reference_answer"], "scores": failure["scores"], "reasons": failure["reasons"], "text_quality_dimensions": [ "final_answer_sufficient", "final_answer_correct", "task_completion", "argument_correctness", "step_efficiency", ], } ) + " \n " )
```

Next, you define how a candidate model should be run against a single benchmark case (Example 9-11). In this example, the model is asked to return a structured response so that the same evaluation logic can be applied again.

## Example 9-11. Run a candidate model on one benchmark case

def run\_candidate\_agent(payload, model\_name): payload = normalize\_payload(payload) prompt = f""" You are a customer support agent. Return JSON only with these keys: retry\_count, handoff\_target, steps\_completed, tool\_calls, final\_answer. Constraints: - steps\_completed must be a JSON array of strings. - tool\_calls must be a JSON array of objects, each with keys name and status. - retry\_count must be an integer. - handoff\_target must be a string. - final\_answer must be a string. Customer request: {payload['customer\_request']} Workflow: {payload['workflow']} Required step: {payload['required\_step']}

<!-- PDF_PAGE: 362 -->

# PDF p. 362

Expected handoff: {payload['expected\_handoff']} Reference answer: {payload['reference\_answer']} """.strip()

```
response = openai.chat.completions.create( model=model_name, temperature=0, response_format={"type": "json_object"}, messages=[{"role": "user", "content": prompt}], ) candidate = json.loads(response.choices[0].message.content) return normalize_payload( { **payload, "retry_count": candidate.get("retry_count", payload["max_retries"] + 1), "handoff_target": candidate.get("handoff_target", "none"), "steps_completed": candidate.get("steps_completed", []), "tool_calls": candidate.get("tool_calls", []), "final_answer": candidate.get("final_answer", ""), } )
```



- Normalize the stored benchmark payload before replaying it against a candidate model.
- The prompt defines the structured fields the model must return so the same evaluation logic can be reused.
- The candidate model is executed deterministically against the benchmark case.
- The returned JSON is parsed into a structured candidate output.
- Missing fields are filled with safe defaults so the replayed output remains evaluable.









Once you can replay one case, you can evaluate a full candidate model across the entire benchmark set. Example 9-12 applies the same evaluation criteria you defined earlier and then aggregates the results across all benchmark cases.

<!-- PDF_PAGE: 363 -->

# PDF p. 363

Once you can replay one case, you can evaluate a full candidate model across the entire benchmark set. Example 9-12 applies the same evaluation criteria you defined earlier and then aggregates the results across all benchmark cases.

## Example 9-12. Evaluate a candidate model on the benchmark set

```
def evaluate_candidate_model(model_name, benchmark_cases): model_scores = [] for benchmark_case in benchmark_cases: payload = run_candidate_agent(benchmark_case["payload"], model_name) sufficiency = final_answer_sufficient(payload) correctness = final_answer_correct(payload) task_completion = score_task_completion(payload) argument_correctness = score_argument_correctness(payload) step_efficiency = score_step_efficiency(payload) model_scores.append( { "retry_budget_respected": float(retry_budget_respected( payload)), "correct_handoff": float(correct_handoff(payload)), "required_step_completed": float(required_step_completed(payload)), "required_tool_succeeded": float(tool_success(payload)), "final_answer_sufficient": sufficiency["score"], "final_answer_correct": correctness["score"], "task_completion": task_completion["score"], "argument_correctness": argument_correctness["score"], "step_efficiency": step_efficiency["score"], } ) if not model_scores: return {"model": model_name, "cases": 0} return { "model": model_name, "cases": len(model_scores), **{k: statistics.mean(s[k] for s in model_scores) for k in model_scores[0].keys()}, }
```



- Iterates over all benchmark cases derived from production traces

<!-- PDF_PAGE: 364 -->

# PDF p. 364

| Runs the candidate model on the stored input to produce a fresh trace payload   |
|---------------------------------------------------------------------------------|
| Computes LLM-based evaluation signals that assess open-ended behavior           |
| Stores all evaluation signals for this single benchmark case                    |
| Applies deterministic checks that validate workflow correctness and constraints |
| Extracts numeric scores from LLM-based evaluations for aggregation              |
| Handles the edge case where no benchmark cases are available                    |
| Aggregates scores across all cases to produce a model-level summary             |

Example 9-13 compares gpt-5.4-mini and gpt-5.4 on the same benchmark set.

## Example 9-13. Compare candidate models

model\_comparison = [

evaluate\_candidate\_model("gpt-5.4", benchmark\_cases),

evaluate\_candidate\_model("gpt-5.4-mini", benchmark\_cases),

]



model\_comparison





- Run the same benchmark set against multiple candidate models.
- The resulting summaries can then be compared before changing the production model.



This gives you a simple regression workflow: replay the same benchmark cases, rescore the outputs, and compare the results before you change the production model. Interestingly, for my toy test case gpt-5.4-mini outperformed gpt-5.4 : [{'model': 'gpt-5.4', 'cases': 10, 'retry\_budget\_respected': 1.0, 'correct\_handoff': 1.0, 'required\_step\_completed': 0.4, 'required\_tool\_succeeded': 0.4,

<!-- PDF_PAGE: 365 -->

# PDF p. 365

'final\_answer\_sufficient': 0.999470363254377, 'final\_answer\_correct': 0.9999999999999999, 'task\_completion': 0.77, 'argument\_correctness': 0.0, 'step\_efficiency': 0.61}, {'model': 'gpt-5.4-mini', 'cases': 10, 'retry\_budget\_respected': 1.0, 'correct\_handoff': 1.0, 'required\_step\_completed': 0.9, 'required\_tool\_succeeded': 0.0, 'final\_answer\_sufficient': 0.9923726642647523, 'final\_answer\_correct': 0.9893146250363849, 'task\_completion': 0.75, 'argument\_correctness': 0.2, 'step\_efficiency': 0.94}] The same replay-and-rescore pattern also works for fallback models, prompt changes, routing changes, and other orchestration adjustments. You can run the same benchmark cases against each candidate configuration before changing production behavior. However, production traces mostly capture business-logic failures. They don't automatically expose syntax errors, broken APIs, or architectural regressions in coding agents. For that, you need a different evaluation strategy: instead of waiting to find bugs, you deliberately create controlled bugs and test whether the coding agent can fix them.

## Turn Your Repo into a Benchmarkable Environment

So far, you built your benchmarks directly from production behavior. That works well for many agent systems, but for coding agents you can go one step further: you can turn your own repository into an executable evaluation environment. Traditional benchmarks such as SWE-bench 2 or SWE-bench Verified require significant manual effort to curate. Frameworks like SWEsmith take a different approach. Instead of collecting human-written tasks, they generate task instances directly from a codebase and use existing tests as verifiers. A task instance is a modified version of your repository that introduces a bug. This is typically done either by prompting a language model to alter a function or by applying structured transformations at the abstract syntax tree (AST) level. An AST represents code as a structured form of its syntax that captures the program's logical meaning, rather than its exact textual form. Each task instance is stored as a patch that, when applied, breaks one or more existing tests. This changes the nature of your evaluation. You're no longer scoring outputs based on subjective criteria. The system either produces a fix that makes the tests pass, or it doesn't. In other words, correctness is defined by the behavior of your system. This approach fits naturally into the evaluation workflow you built earlier:

<!-- PDF_PAGE: 366 -->

# PDF p. 366

So far, you built your benchmarks directly from production behavior. That works well for many agent systems, but for coding agents you can go one step further: you can turn your own repository into an executable evaluation environment. Traditional benchmarks such as SWE-bench 2 or SWE-bench Verified require significant manual effort to curate. Frameworks like SWEsmith take a different approach. Instead of collecting human-written tasks, they generate task instances directly from a codebase and use existing tests as verifiers. A task instance is a modified version of your repository that introduces a bug. This is typically done either by prompting a language model to alter a function or by applying structured transformations at the abstract syntax tree (AST) level. An AST represents code as a structured form of its syntax that captures the program's logical meaning, rather than its exact textual form. Each task instance is stored as a patch that, when applied, breaks one or more existing tests. This changes the nature of your evaluation. You're no longer scoring outputs based on subjective criteria. The system either produces a fix that makes the tests pass, or it doesn't. In other words, correctness is defined by the behavior of your system. This approach fits naturally into the evaluation workflow you built earlier:

- Production traces tell you where your system fails in practice.
- Custom benchmarks let you replay those failures in a controlled setting.
- SWE-smith extends this by generating large-scale, verifier-backed tasks directly from your codebase.

Instead of relying only on past failures, you can proactively create new ones. Figure 9-2 illustrates this workflow.



Figure 9-2. High-level workflow for turning a repository into an executable benchmark.

With SWE-smith, your repository itself becomes your benchmark. This is particularly useful when you're using coding agents for refactoring, maintenance, or automated bug fixing. Even if you're building with tools such as Cursor, Claude Code, or Windsurf, you still need a reliable way to validate changes before applying them. SWE-smith gives you a structured starting point for that validation. Another advantage is scalability. Depending on the repository, model, and validation budget, generating large numbers of candidate task instances can be much cheaper than hand-authoring them one by one. The useful cases still need to be validated against your tests, but the approach lets you build broader evaluation coverage than static datasets or unit tests alone.

### Visual content transcribed from the original PDF

Mutation benchmark flow: mutate the code, check the tests detect the change, curate valid failures into the benchmark, then test a proposed repair.

[Original figure 1 from PDF p. 366 no Drive](https://drive.google.com/file/d/1DU8nA5y9lt5OwprfVAdeyfnx0RGsX9qt/view?usp=drivesdk) `Imagens/ai-agents-definitive-guide/page-0366-figure-1.png`

<!-- PDF_PAGE: 367 -->

# PDF p. 367

The SWE-smith documentation shows a step-by-step approach for turning your repository into an executable benchmark. The following code snippets highlight the core steps and explain why they matter. To avoid overriding your existing code or risking compromising your environment, you start by creating a Docker image and a copy of your original repo. Example 9-14 creates a Docker image under SWE-smith.

## Example 9-14. Create a Docker image for the repository

python -m swesmith.build\_repo.create\_images -r &lt;your\_repo\_name&gt; Next you generate candidate task instances from your repository. These are modified versions of your codebase and should break your existing unit tests. Example 9-15 uses a language model to introduce a bug.

## Example 9-15. Generate candidate task instances

python -m swesmith.bug\_gen.llm.modify $repo \ --n\_bugs 1 \ --model openai/gpt-4o \ --config\_file configs/bug\_gen/lm\_modify.yml

Table 9-5 shows different ways to create candidate task instances. To perform a more robust evaluation, you should combine multiple methods together, since language-model-generated bugs and procedural modification both target just individual entities.

<!-- PDF_PAGE: 368 -->

# PDF p. 368

Table 9-5. Bug-generation strategies for coding agent benchmarks

| Method                               | What it does and why it matters                                                                                                            |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Language-model generated             | Uses an LLM to modify or rewrite functions to inject bugs. Produces semantic, often subtle logical errors. Nondeterministic but realistic. |
| Procedural modification (AST- based) | Applies deterministic structural changes to the AST. Fully controlled, reproducible fault injection. Strong for systematic coverage.       |
| PR mirroring                         | Reverts real pull requests to recreate historical bugs. Anchored in real development history. Strong realism, limited by available PRs.    |

Example 9-16 checks whether a candidate task instance actually breaks one or more existing tests and keeps only valid instances for the benchmark set.

## Example 9-16. Validate candidate task instances



```
python -m swesmith.bug_gen.collect_patches logs/bug_gen/<repo> python -m swesmith.harness.valid logs/bug_gen/<repo>_all_patches.json python -m swesmith.harness.gather logs/run_validation/<run_id> Collect the candidate task instances. Run the validation on the instances. Collect the validated task instances.
```







Once you have a validated benchmark set, you can evaluate a proposed fix by checking whether the generated patch restores correctness. Example 917 shows how to do this.

<!-- PDF_PAGE: 369 -->

# PDF p. 369

## Example 9-17. Evaluate a proposed fix

```
python -m swesmith.harness.eval \ --dataset_path bugs/task_insts/{repo}.json \ --predictions_path gold \ --run_id sanity
```

In most cases, you'll work with a curated subset rather than the full dataset. Example 9-18 defines such a subset.

## Example 9-18. Create a curated subset

```
swesmith = load_dataset("SWE-bench/SWE-smith", split="train") def criteria(task_instance): return ".pr_" in task_instance["instance_id"] and \ len(task_instance["FAIL_TO_PASS"]) <= 5 and \ len(task_instance["FAIL_TO_PASS"]) >= 2 bugs = [x for x in swesmith if criteria(x)] with open("logs/experiments/subset0.json", "w") as f: json.dump(bugs, fp=f, indent=2)
```

Now your repository is no longer just the object being modified. It becomes the source of your evaluation set, the environment in which task instances are executed, and the verifier that determines whether a proposed fix is correct. However, verifier-driven evaluation alone isn't always sufficient. While it provides a clear signal of correctness, it doesn't tell you how the agent arrived at a solution. For more complex, interactive, or multimodal software tasks, understanding tool use, state transitions, and intermediate reasoning steps also becomes important. This is where trajectory-based evaluation complements verifier-driven approaches.

## Evaluating Long-Horizon Reasoning Across Visual Inputs

Reliable tool use is one of the most important transferable capabilities for GUI agents and, more broadly, for multimodal agents operating in visually grounded environments such as software interfaces, documents, dashboards, or web applications. In these settings, tasks are rarely just 'look and answer.' The challenge isn't only to interpret visual input, but to act on it in a grounded and stateful way across multiple steps. This makes evaluation fundamentally different, since the quality of the final answer alone isn't sufficient to determine whether the system performed well. An agent may need to read an error dialog, open logs, compare visual outputs, navigate an interface, and integrate information across several intermediate tools and visual inputs before arriving at a result. This requires maintaining context, selecting the right tools, and updating its internal state as new evidence becomes available. Trajectory-based evaluation addresses this by focusing on the full sequence of actions taken by the agent. Instead of evaluating only the outcome, you evaluate how the agent moved through the task: what it perceived, which tools it selected, how it integrated evidence, and whether it maintained consistency across steps. A GUI agent in a more challenging setup might select the wrong UI element, stop too early, repeat ineffective actions, fail to recover from an incorrect step, or lose track of context after several interactions. To detect these failure modes, you want to be able to inspect:

<!-- PDF_PAGE: 370 -->

# PDF p. 370

Reliable tool use is one of the most important transferable capabilities for GUI agents and, more broadly, for multimodal agents operating in visually grounded environments such as software interfaces, documents, dashboards, or web applications. In these settings, tasks are rarely just 'look and answer.' The challenge isn't only to interpret visual input, but to act on it in a grounded and stateful way across multiple steps. This makes evaluation fundamentally different, since the quality of the final answer alone isn't sufficient to determine whether the system performed well. An agent may need to read an error dialog, open logs, compare visual outputs, navigate an interface, and integrate information across several intermediate tools and visual inputs before arriving at a result. This requires maintaining context, selecting the right tools, and updating its internal state as new evidence becomes available. Trajectory-based evaluation addresses this by focusing on the full sequence of actions taken by the agent. Instead of evaluating only the outcome, you evaluate how the agent moved through the task: what it perceived, which tools it selected, how it integrated evidence, and whether it maintained consistency across steps. A GUI agent in a more challenging setup might select the wrong UI element, stop too early, repeat ineffective actions, fail to recover from an incorrect step, or lose track of context after several interactions. To detect these failure modes, you want to be able to inspect:

- What your agent saw
- Which tools it called, and in what order
- What evidence each tool returned
- Where the trajectory broke

The key value is that you trace what the agent saw, which actions it took, what evidence it gathered, and where the process broke down. This turns evaluation from a black-box score into a diagnostic tool for improving agent behavior.

<!-- PDF_PAGE: 371 -->

# PDF p. 371

| REAL-WORLD SOFTWARE BUGS GO BEYOND PYTHON Current systems often break when moving beyond Python into JavaScript-heavy or visually grounded environments. The underlying issue is that most autonomous debugging systems still focus on Python repositories, rely on text-only issue descriptions, or capture only a narrow slice of real-world software problems. However, many real- world domains, such as UI engineering, web development, and data visualization, depend on JavaScript, HTML, and CSS, and are often combined with visual context. For that reason, benchmarks such as SWE-bench Multimodal are useful because they evaluate some of those missing dimensions:   |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Screenshots capturing bugs or interface inconsistencies                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Design mockups or wireframes defining expected behavior                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Diagrams illustrating intended functionality                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Error messages presented within a visual or UI context                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| This enables you to evaluate how your agents operate when they have to reason over both textual and visual inputs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

AgentVista 3 already captures several of the right abstraction boundaries for a visual software-domain harness. It focuses less on isolated perception and more on how the agent interacts with a realistic task over multiple steps. I adjusted the original repository so the judge prefers final\_answer when constructing the scored response, which makes scoring more stable. What it still lacks is the interactive environment layer and the GUI-native evaluation metrics you would need for your own application. The code is OpenAI API compatible, which means you can easily use your own models or any managed API such as OpenRouter. Example 9-19 configures OpenRouter for multimodel evaluation of three models: openai/gpt-

<!-- PDF_PAGE: 372 -->

# PDF p. 372

## 5.4 , qwen/qwen3.5-35b-a3b , and google/gemini-3.1-propreview , and instantiates the tools you want to use for the evaluation.

```
OPENROUTER_ENDPOINT = "https://openrouter.ai/api/v1/chat/completions" MODELS = [ "openai/gpt-5.4", "qwen/qwen3.5-35b-a3b", "google/gemini-3.1-pro-preview", ] os.environ["REASONING_END_POINT"] = OPENROUTER_ENDPOINT os.environ["VERIFIER_END_POINT"] = OPENROUTER_ENDPOINT os.environ.setdefault("VERIFIER_MODEL_NAME", "openai/gpt-5.4-mini") os.environ["ENABLED_TOOLS"] = "web_search,image_search,visit,code_interpreter"
```

Example 9-19. Configure OpenRouter for multimodel evaluation

I left out the part on loading the multimodal dataset and creating a subset, but you can find the helper functions in the accompanying notebook ch09\_agentvista.ipynb . Example 9-20 initiates the run on the subset for all selected models.

## Example 9-20. Run AgentVista on the subset

```
for model_name in MODELS: safe_name = model_name.replace("/", "__") output_dir = os.path.join(BASE_OUTPUT_DIR, safe_name) os.makedirs(output_dir, exist_ok= True ) env = os.environ.copy() env["REASONING_MODEL_NAME"] = model_name env["VERIFIER_MODEL_NAME"] = model_name cmd = [ "python", "infer.py", "--input-file", INPUT_FILE, "--image-folder", IMAGE_FOLDER, "--output-dir", output_dir, "--max-turns", "10", "--max-images", "20", "--max-total-tokens", "24000", "--skip-completed", ]
```

<!-- PDF_PAGE: 373 -->

# PDF p. 373

After the run finishes, you'll find a newly created folder called agent⁠ vista\_mu⁠ lti\_ mod⁠ el\_ru⁠ ns . Here, you can inspect the metrics and the trajectory paths, including the tools called and the number of turns needed to answer the initial prompt. You'll also find a function in the notebook to compare the results from all validated models. In my test, GPT 5.4 was the best-performing model for the evaluated subset. What ties all these evaluation methods from this chapter together is that they move you beyond looking only at the final output. Whether you're replaying production traces, validating fixes against your own repository, or inspecting multimodal trajectories, the goal stays the same: create evaluation workflows that reflect how your agents actually behave under realistic conditions. This gives you a stronger basis for model selection, system changes, and release decisions than isolated spot checks ever could.

## Conclusion

In this chapter, you moved from observing agent behavior to evaluating it in a structured and reproducible way. Instead of relying on ad hoc inspection or sparse user feedback, you learned how to turn production traces into benchmark cases that reflect real system behavior. You combined deterministic checks for workflow correctness with LLMbased evaluation for open-ended tasks, and used these signals to build regression workflows that let you compare models, prompts, and orchestration changes before deployment. For coding agents, you extended this approach by turning your own repository into an executable benchmark, where correctness is defined by passing tests rather than subjective judgment. Finally, you saw how trajectory-based evaluation helps you understand not just whether an agent succeeds, but how it arrives at a result. This is especially important for multimodal and long-horizon tasks, where failures are often procedural.

<!-- PDF_PAGE: 374 -->

# PDF p. 374

In Chapter 10, you'll look at how memory allows your agent to adapt to user behavior and past interactions, turning those insights into persistent improvements.

- 1 Anka Reuel et al. 'BetterBench: Assessing AI Benchmarks, Uncovering Issues, and Establishing Best Practices" (2024).
- 2 Carlos E. Jimenez et al. 'SWE-bench: Can Language Models Resolve Real-World GitHub Issues?' (2024).
- 3 Zhaochen Su et al. 'AgentVista: Evaluating Multimodal Agents in Ultra-Challenging Realistic Visual Scenarios" (2026).
