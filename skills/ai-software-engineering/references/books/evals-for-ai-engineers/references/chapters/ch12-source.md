# Improving LLM Agents

<!-- PDF_PAGE: 287 -->

# PDF p. 287

## Chapter 12. Improving LLM Agents

We have built evaluators, set up CI to catch regressions, and deployed monitoring to track production quality. We have also surfaced failure modes through error analysis (Chapter 3) and data analysis (Chapter 11). Now we use all of that to make the agent better.

In this chapter, you will learn:

- How to improve accuracy through prompt refinement, structural changes, and heavier interventions like finetuning
- How to reduce cost through model selection, token reduction, caching, and model cascades
- How to verify that each change actually helps using the evaluators and CI infrastructure from earlier chapters

Both accuracy and cost improvements depend on reliable measurement. Without evaluators (Chapter 5) and monitoring (Chapter 9), we cannot tell whether a change helps or hurts.

## Accuracy Optimization

When an agent fails evaluations or frustrates users, accuracy is usually the first thing to fix. We can organize the techniques by effort level: low, medium, and high.

<!-- PDF_PAGE: 288 -->

# PDF p. 288

## Low Effort: Prompt Refinement

The fastest way to improve accuracy is to refine the prompt. Prompt refinement includes clarifying instructions, adding few-shot examples, and steering the model with explicit personas. These are low-effort changes that can have a big impact. Fix specification errors first. As discussed in "Defining the Right Metrics (What to Measure)", many failures come from the Gulf of Specification: the prompt does not clearly say what we want, so the model makes a reasonable guess that happens to be wrong. These are the cheapest failures to fix because they only require editing the prompt, not improving the model's ability to generalize. For our real estate assistant from Example 3-1, suppose a user asks "Find me homes near downtown." The model returns a mix of houses, condos, and townhomes. The user only wanted single-family houses. This is a specification error: our prompt says Search for listings matching the user's preferences but never defines what "homes" means. The fix is to add a clarification: When the user says "homes," default to single-family houses unless they specify otherwise (e.g., "condos," "townhomes"). We want to fix specification errors before building evaluators, because there is no point measuring whether the model generalizes on a task we have not clearly defined yet.

### Original PDF monospaced lines

```text
says "homes," default to single-family houses
unless they specify otherwise (e.g., "condos,"
"townhomes").
```

<!-- PDF_PAGE: 289 -->

# PDF p. 289

TIP

Before writing any evaluator, skim your 10 worst traces and ask: "Did the prompt actually say what I wanted?" In our experience, half of early failures are specification errors that disappear with a one-line prompt edit, saving weeks of evaluator development on a problem that was never a model limitation.

Add a few examples. We can include two or three representative input/output pairs directly in the prompt. These examples should target failure cases we have observed during error analysis (Chapter 3), but they should be distinct from the test cases used in CI. Reusing CI test cases as few-shot examples inflates our evaluation scores without actually improving the agent's behavior on new inputs. If we have a library of many good examples, we can go further and select them dynamically. Instead of always including the same fixed examples, we can retrieve the most similar ones to the current query (using embedding similarity) and include those as few-shot examples. This gives the model more relevant guidance per query without bloating every prompt with every example we have. Use role-based guidance. Giving the model a persona (e.g., "You are a careful tax advisor") can help guide tone and reasoning style, especially for open-ended tasks. Ask for step-by-step reasoning. For tasks involving logic or multiple steps, explicitly asking the model to explain its reasoning can improve correctness and completeness. This technique is sometimes called chain-of-thought (CoT) prompting. Note that newer reasoning models (e.g., OpenAI's o-series, DeepSeek R1) generate chains of thought internally, so adding explicit "think step by step"

<!-- PDF_PAGE: 290 -->

# PDF p. 290

instructions can interfere with the model's own reasoning
process and may hurt performance. For reasoning models,
it's better to adjust the thinking budget parameter (if the
provider exposes one) rather than prompting for step-by-
step reasoning.
These changes are fast to try and easy to validate with the
golden test sets from our CI setup (Chapter 9).

Medium Effort: Changing How the Agent Works
When prompt edits are not enough, we can change how the
agent is put together.
First, we would break the task into smaller steps. Instead of
a single LLM call that does everything, we can decompose
the task into a sequence of focused steps. For example,
imagine we are building a research agent that looks for
relevant information in a corpus of external data and
synthesizes it into a report. Instead of one call to an LLM to
produce the full report from a query, we could break the
task down:

 1. Extract the user's preferences or constraints.
 2. Query a database or search tool.
 3. Filter or summarize the results.
 4. Generate a final answer or message.

Each step is easier to evaluate independently. If the
generated report contains errors, we can trace the failure to
a specific step (e.g., bad retrieval or incorrect filtering)
rather than debugging a single monolithic call.
Next, we would tune RAG retrieval. In many agents, retrieval
quality drives overall performance more than generation

<!-- PDF_PAGE: 291 -->

# PDF p. 291

quality does. We can improve retrieval by reworking the
query sent to the retriever, adjusting how source documents
are chunked, tuning the number of chunks retrieved, and
adding a lightweight reranking step before passing results to
the LLM. Chapter 7 covers how to measure retrieval quality
in detail.
DoorDash reported a concrete case of this in a recent
engineering review. Its customer support chatbot was
hallucinating answers to questions from dashers (the drivers
who deliver orders), for instance, inventing refund policies
or misinterpreting details about an order. The engineers
found that the chatbot was seeing too much raw information
at once: every event in a delivery's history (pickup time,
location pings, chat messages, status changes) was being
dumped into the prompt, and the model was getting
confused by the volume. Their fix was to add a layer that
summarized the relevant delivery history into a clean,
structured form before passing it to the chatbot. No model
change, no retraining, just a better way of organizing what
the model already had access to. They tested the change by
running thousands of simulated conversations against the
chatbot (each simulated conversation was generated by
another LLM playing the role of a dasher) and measured
hallucination rates in the results. The fix cut hallucinations
by roughly 90% in those simulations, and the improvement
held up in production.
If the model repeatedly calls a tool incorrectly (wrong
argument formats, missing parameters), we can revisit how
we describe the tool in the prompt (see the tool calling
evaluation stages in Chapter 8). For our real estate assistant
from Example 3-1, suppose the check_calendar tool
expects dates in YYYY-MM-DD format, but the model keeps
passing strings like "next Saturday" or "March 10th". The

<!-- PDF_PAGE: 292 -->

# PDF p. 292

tool description says date: string but does not specify the
format. Changing it to date: string in YYYY-MM-DD
format (e.g., "2025-03-10") fixes the argument
generation error for every query that involves scheduling.
For tasks that involve reasoning or judgment, we can run
the same prompt multiple times (with temperature > 0) and
compare the outputs. If most responses agree on an answer,
that answer is more likely to be correct. This is called self-
consistency. For example, if we ask our real estate assistant
to classify a user's intent, we can sample three responses. If
two out of three say "scheduling request" and one says
"listing question," we go with "scheduling request." Self-
consistency costs more per query (we pay for multiple LLM
calls), so it is best reserved for high-stakes decisions where
getting it right matters more than speed.
We can add a second LLM call that checks the first one's
output. For example, after the agent drafts an email, a
separate call can verify: "Does this email accurately reflect
the listing data? Does it match the client's persona?" This
catches errors that the first call missed. The trade-off is
latency and cost (two calls instead of one), so we typically
use verification on the most important outputs, not on every
request.
We can add synchronous checks that run before the output
reaches the user (see the guardrails discussion in
Chapter 9). For example, a regex can catch generated
emails that contain patterns resembling Social Security
numbers. A SQL parser can reject syntactically invalid
queries before they hit the database. These are cheap and
fast, and they prevent the most embarrassing failures even
when the model occasionally slips.

<!-- PDF_PAGE: 293 -->

# PDF p. 293

## High Effort: Model-Level Changes

If prompt and architecture changes have not solved the problem, we can consider model-level interventions. These take more effort and typically require high-quality labeled data. Fine-tuning means taking a pretrained model and continuing to train it on our own set of example inputs and outputs, so that the model learns to handle our specific task in a specific way. When we have hundreds of high-quality labeled examples and cannot fix the issue with prompting alone, fine-tuning is an option. In practice, most teams start with parameter-efficient finetuning (PEFT) methods like LoRA or QLoRA rather than full fine-tuning. LoRA updates a small set of low-rank adapter matrices instead of every parameter in the model, which means you can fine-tune on a single GPU (e.g., an A100 or H100) in a few hours rather than needing a multi-GPU cluster for days. QLoRA goes further by quantizing the base model to 4-bit precision during training, which lets you finetune a 70B-parameter model on a single GPU with 48 GB of memory. Often 50 to 200 high-quality examples are enough for a meaningful improvement on a narrow task. Beyond supervised fine-tuning on input-output pairs, preference fine-tuning methods like direct preference optimization (DPO), which trains on pairs of outputs where one is preferred over the other, and Kahneman-Tversky optimization (KTO), which needs only individual outputs labeled as desirable or undesirable, train the model on preference feedback. Preference fine-tuning is useful when the failure mode is about style or quality (e.g., "the model's answers are correct but too verbose") rather than about correctness.

<!-- PDF_PAGE: 294 -->

# PDF p. 294

Fine-tuning also means you need to serve the resulting model, which is a separate infrastructure cost. You can run it on your own GPUs (e.g., through vLLM or TGI), or use an inference provider like T ogether AI, Fireworks, or Modal that hosts fine-tuned models for you. Before committing to finetuning, make sure the cost economics work out: the savings from using a smaller fine-tuned model instead of a larger general-purpose one need to exceed the cost of training, serving, and maintaining the fine-tuned model over time. For tasks with high stakes or hard-to-detect failure modes, we can build a lightweight interface (Chapter 10) for human reviewers to check and annotate a small sample of outputs regularly. Annotations can feed back into fine-tuning datasets and can also reveal failure modes that automated evaluators miss. For agents where prompts are reused across thousands of requests, even small wording changes can have a large aggregate impact. We can treat the prompt as a tunable artifact: try variations, test them against held-out golden sets, and keep what improves accuracy. Automated prompt optimization frameworks like DSPy (Khattab et al. 2024), TextGrad (Yuksekgonul et al. 2025), and OPRO (Yang et al. 2024) take this further by systematically searching over prompt variations, using the evaluation metrics from Chapter 5 as the optimization objective. These tools can find prompt wordings that a human would not think to try, but they require a well-defined evaluation function and enough labeled examples to measure improvement reliably. Some teams formalize this process using grid search over template variations or automated optimization frameworks. 1

<!-- PDF_PAGE: 295 -->

# PDF p. 295

Cost Optimization
Once accuracy meets requirements, we can start reducing
cost. The approach is the same as with accuracy: find the
biggest cost drivers, make targeted changes, and verify with
evaluators that quality stays intact.

Match Model Size to Task Complexity
Not every step in an agent needs the most powerful (and
most expensive) LLM. We can map each task to the smallest
model that meets its accuracy requirements.
Lightweight models work well for simple, high-volume tasks:
sentiment classification, extracting fields from structured
text, or recognizing basic user intent. We can reserve the
largest models for subtasks that require advanced
reasoning, follow complex instructions, or where accuracy
stakes are high.
For example, in our real estate assistant (see Example 3-1),
a small model could classify incoming messages into
categories like "listing question," "scheduling request," or
"general inquiry." Only complex queries, like those requiring
a customized explanation of how a property compares to
recent sales, would be routed to a more capable model.

Cut Token Usage
Since most LLM providers charge based on the number of
tokens processed (both input and output), reducing token
count directly reduces cost.
Make sure instructions are concise. For RAG-based agents,
tune the number of documents retrieved and placed in the
prompt. If the agent makes multiple LLM calls that analyze
the same long document, consider adding an initial step

<!-- PDF_PAGE: 296 -->

# PDF p. 296

where a cheaper model summarizes the document first.
Subsequent calls then operate on the shorter summary,
which reduces input tokens for each downstream call. For
instance, when analyzing a lengthy legal contract to extract
various clauses and obligations, summarizing the contract
once upfront can be much cheaper than feeding the full text
to multiple specialized extraction prompts.
Explicitly instruct the LLM to be concise when appropriate.
For tasks where the output follows a known structure,
requesting output in a compact format like YAML (rather
than natural language prose or JSON, which includes many
braces and brackets) can reduce the number of generated
tokens.

Make Prompts Cache-Friendly
Many teams overlook caching as a cost reduction technique.
Many LLM API providers (including OpenAI, Google, and
Anthropic) use caching mechanisms that reduce both
latency and cost for repeated requests. When Anthropic
introduced prompt caching for Claude in 2024 (Anthropic
2024b), it reported that cache hits cost 10% of the base
input token price (a 90% reduction) and that latency on long
prompts dropped by up to 85%. These numbers only apply
when the prefix of the prompt matches byte for byte across
requests, which is why the way we structure our prompts
matters.
Modern LLMs are based on the Transformer architecture. At
each step, a Transformer computes a set of "key" and
"value" vectors for every token processed so far. Keys serve
as lookup signals to decide which past tokens matter most.
Values carry the actual information those tokens contribute.
When generating long sequences or handling many similar

<!-- PDF_PAGE: 297 -->

# PDF p. 297

prompts, recomputing all KV states from scratch is
expensive.
LLM inference engines mitigate this redundant computation
by storing intermediate KV states in a cache. When a new
prompt begins with the exact same token sequence (the
prefix), the engine reuses the cached KV states for that
prefix and computes only the states for the new suffix. This
reuse reduces both latency and compute cost.
Caching applies only when the prefix matches exactly. A
single-token change invalidates the cache from that point
forward and forces full recomputation. Consider a simple
task: "Think of a friendlier way to say: X," where X is any
piece of text. If we place the instruction before the varying
data, then every request shares the same long prefix (the
instruction), and the provider can cache and reuse it. If
instead the instruction comes after the data, only the first
few tokens of the data (which may happen to overlap
between requests) remain in the shared prefix, so there is
minimal cache reuse.
Figure 12-1 illustrates this. Requests that share a constant
prefix (A) get a cache hit on the second request. Putting
varying data first (B) prevents caching. In panel A, Request
1 computes everything from scratch. Request 2 starts with
the same system instruction, so the provider can reuse the
cached KV states from Request 1 and only compute the new
user query. In panel B, each request puts the user query
first, which changes the prefix, so there is no cache hit and
everything is recomputed.

<!-- PDF_PAGE: 298 -->

# PDF p. 298

Figure 12-1. KV cache prefix reuse



                                   NOTE
   Even whitespace differences break the cache prefix. If your prompt
   templates insert variable-length content (e.g., a username) before the
   main instructions, every request computes from scratch. Move all
   static instructions to the top and all variable data to the bottom.




To take advantage of caching:
   Put constant instructions before any user-provided or
   changing data.
   Keep formatting and phrasing consistent across
   requests.
   Consult your LLM provider's documentation for the
   associated cost savings, as pricing for cached versus
   noncached tokens varies between providers.

### Visual source notes

Shared constant prefix across requests permits a prompt cache hit; changing the beginning of each request makes the complete prefix differ.

[Original PDF p. 298 — figure-p0298-01 no Drive](https://drive.google.com/file/d/1vke0_2C5R54ejsgPJ4FFfqUv1oX-RFYk/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0298-01.png`

<!-- PDF_PAGE: 299 -->

# PDF p. 299

Batching
If some of our LLM calls are not time-sensitive, we can batch
them. Instead of sending one request at a time, we group
multiple requests into a single API call and process them
together. This reduces per-request overhead. Some
providers offer explicit discounts for batched workloads. For
example, OpenAI's Batch API processes requests within a
24-hour window at half the cost of synchronous calls.
Batching works well for offline tasks: running evaluators on
a day's worth of production traces, generating summaries
for a backlog of documents, or scoring a dataset for CI. It
does not work for real-time user-facing requests where
latency matters.

Distillation
If we have a large model that performs well on a task but
costs too much to run at scale, we can try distillation. The
idea is to use the large model (the "teacher") to generate
labeled outputs on a set of examples, then fine-tune a
smaller model (the "student") on those outputs. The student
learns to mimic the teacher's behavior at a fraction of the
inference cost.
Distillation is different from standard fine-tuning. In standard
fine-tuning, we train on human-labeled data. In distillation,
we train on the teacher model's outputs. This means we can
generate training data cheaply by running the teacher on
unlabeled inputs, which makes it easier to scale up the
training set.
The catch is that the student will not exceed the teacher's
quality. If the teacher hallucinates on certain inputs, the
student will learn those same mistakes. Students also tend
to show worse calibration on rare or distribution-shifted

<!-- PDF_PAGE: 300 -->

# PDF p. 300

inputs, because those cases are underrepresented in the
teacher's output and the student doesn't learn them well.
We evaluate the distilled model with the same rigor we
apply to any other change (golden dataset checks, online
monitoring), and we compare its error profile to the
teacher's to make sure it has not picked up new failure
modes.
Distillation also requires the same serving infrastructure as
fine-tuning (dedicated GPUs or an inference provider), so it's
most practical for high-volume tasks where the per-query
cost savings justify the setup cost. For teams with lower
query volumes, the economics may not work out, and a
model cascade (described next) may be a better fit because
it doesn't require training or hosting a custom model.

Model Cascades
Suppose we are running an LLM-as-judge evaluator in
production and it costs $0.02 per trace. On 10,000 traces a
day, that is $200/day. We want to keep the same accuracy
but spend less.
A model cascade does this by setting a target accuracy: the
minimum agreement rate between the cascade's output and
the expensive model's output (e.g., 95% agreement). We
then route each query through a cheap model first. If the
cheap model is confident in its answer, we accept it. If it is
not confident, we escalate to the expensive model. The goal
is to meet the target accuracy while sending as few queries
as possible to the expensive model.
Cascades require two things from the proxy: a binary verdict
(pass/fail, true/false) and a confidence score we can
threshold on. That is why an LLM-as-judge is a natural
example: in Chapter 5, we define judges as binary

<!-- PDF_PAGE: 301 -->

# PDF p. 301

classifiers. If the underlying task is open-ended, ask for structured output that includes both the verdict and a score - not a free-form paragraph alone.

We call the expensive model the oracle (the best system we currently have) and the cheap model the proxy. Figure 12-2 shows the flow.

Figure 12-2. A model cascade



The oracle does not need to be perfect. It is simply our best current system. The cascade tries to reproduce the oracle's answers at closer to the proxy's cost.

### Visual source notes

Model cascade routes confident answers from a cheaper proxy to the response and routes low-confidence cases to a more expensive oracle.

[Original PDF p. 301 — figure-p0301-01 no Drive](https://drive.google.com/file/d/1Z4zrsWQQNYd6RI_wK_uHrYiCq78tD4QQ/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0301-01.png`

<!-- PDF_PAGE: 302 -->

# PDF p. 302

ESTIMATING CONFIDENCE
 Do not take model confidence at face value. Whether we
 read it from log probabilities or ask the model to
 verbalize it (discussed later in this section), it is easy —
 even tempting — to treat confidence as a reliable
 measure of correctness. It is not. Confidence is just
 another signal the model produces, and it is often noisy.
 The goal here is not to validate confidence against
 human labels. We run the proxy and the oracle on the
 same held-out examples and ask a simpler question:
 when the proxy reports high confidence, does its answer
 usually match the oracle's? When they match, does the
 proxy usually report high confidence? That correlation
 tells us where to set the threshold — the cutoff above
 which we can trust the proxy to replicate the oracle's
 output without calling it. A smaller proxy may look
 confident far more often than it deserves. Fortunately,
 the threshold-finding process is robust to poor
 calibration: if the confidence scores don't separate
 correct from incorrect answers, the calibration step will
 simply fail to find a valid threshold, and the cascade will
 route everything to the oracle, which is the safe default.
 Figure 12-2 shows the decision we are calibrating; we
 walk through how to find that threshold later in this
 section.

The cascade depends on knowing how confident the proxy is
in each answer. To understand how we can get this, recall
from Chapter 1 that LLMs generate text one token at a time,
assigning a probability to every token in the vocabulary at
each step. When the model generates true for a
classification task, it has internally computed a probability

<!-- PDF_PAGE: 303 -->

# PDF p. 303

for true and a probability for every other token (false,
maybe, yes, etc.). If the probability of true is 0.90 and the
probability of false is 0.10, the model is very confident. If
true is 0.55 and false is 0.45, it is close to a coin flip.
This is why classification tasks (where the answer is a single
token like true or false) are the best case for cascades. We
can use the probabilities of the valid answers as confidence
estimates for the cascade.

Approach 1: Logprobs for classification tasks
Most LLM APIs do not return probabilities directly. They
return log probabilities (logprobs), which are the natural
logarithm of the probabilities.2 A probability of 0.90
becomes a logprob of about –0.10. A probability of 0.01
becomes a logprob of about –4.60. Logprobs are always
negative or zero, and closer to zero means higher
probability.
When we request logprobs from the API, most providers
return the logprobs for the top 5 to 20 most likely tokens.
For a prompt that ends with "Answer true or false," both
true and false almost always appear in that top list. We
convert both logprobs back to probabilities with exp(),
normalize so they sum to 1, and use the higher one as the
confidence score. Figure 12-3 walks through an example
where the model is about 90% confident in true.

<!-- PDF_PAGE: 304 -->

# PDF p. 304

### Visual source notes

Log probability confidence example: True −0.10 and False −2.30; exponentiation gives 0.905 and 0.100; normalization rounds to 90% True and 10% False.

[Original PDF p. 304 — figure-p0304-01 no Drive](https://drive.google.com/file/d/1ikeSYf5E9WWrzNHWpkp3fO3zo7RsyhMx/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0304-01.png`

<!-- PDF_PAGE: 305 -->

# PDF p. 305

Figure 12-3. Turning logprobs into a confidence score for a binary classification task

For open-ended tasks where the answer is a full sentence or paragraph, this approach does not work. The answer is many tokens long, and the top-token logprobs only tell us about one token at a time. There is no way to compare "the probability of this full answer" against "the probability of a different full answer" because the API does not give us that.

Approach 2: Verbalized confidence for open-ended tasks (use with caution)

In practice, LLMs are rarely used as pure classifiers. When LLMs produce open-ended text, Approach 1 leaves us missing two things:

1. We cannot easily tell whether the proxy's output agrees with the oracle's. A string match fails when two valid answers use different words.
2. We cannot use logprobs as a confidence estimate. The answer spans many tokens, and the API does not expose one probability for the entire response.

Instead, we ask the proxy to return structured output: the open-ended answer in one field, and a separate verbalized confidence score in another. We can add this to the prompt (e.g., "On a scale from 0 to 10, how confident are you in your answer?"), or enforce it with JSON schema through the provider's structured output API. 3 Example 12-1 shows an OpenAI Chat Completions request that requires both fields.

Example 12-1. Requesting structured output with an open-ended answer and a confidence score (OpenAI Chat Completions API)

```
response   = client . chat. completions  .create (
     model ="gpt-4o-2024-08-06"    ,
     messages = [
        {
```

<!-- PDF_PAGE: 306 -->

# PDF p. 306

```
              "role"  : "system"  ,
              "content"  : (
                   "Evaluate the trace. Return JSON with 'answer' "
                   "(your evaluation) and 'confidence' (0-10, how "
                   "confident you are in your answer)."
            ),
        },
        {  "role" : "user"  , "content"  : trace_text  },
    ],
     response_format   ={
          "type" : "json_schema"   ,
          "json_schema"  : {
              "name"  : "evaluator_response"    ,
              "strict"  : True ,
              "schema"  : {
                   "type" :  "object" ,
                   "properties"   : {
                        "answer"  : {"type" :  "string" },
                        "confidence"  : {
                             "type" : "integer"  ,
                             "minimum"  : 0,
                             "maximum"  : 10,
                    },
                },
                   "required"  : [ "answer" ,  "confidence"  ],
                   "additionalProperties"     : False ,
            },
        },
    },
)
```

## The response format looks roughly like this:

```
{
  "answer"  : "The email tone is professional and appropriate for a
luxury buyer."   ,
  "confidence"   : 8
}
```

<!-- PDF_PAGE: 307 -->

# PDF p. 307

| WARNING                                                                                                                                                                                                                                                                                                                                                                                                                              |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Verbalized confidence calibration is improving (Tian et al. 2023), and in our experiments it works reasonably well for classification tasks. For open-ended outputs, however, verbalized scores are much less reliable. Base models also tend to be better calibrated than instruction-tuned or fine-tuned models (Tian et al. 2023), because RLHF training biases models toward expressing confidence even when it isn't warranted. |

To learn whether the verbalized confidence score is useful at

all, we still need to know when the proxy's output agrees with the oracle's. If we have a high-quality LLM-as-judge we already trust (Chapter 5), we can use it offline to score agreement between proxy and oracle outputs. If we do not have such a judge, we fall back to human labels. Just as in Approach 1, we then look for confidence thresholds where proxy-oracle agreement is high enough to meet our target. The exact tuning procedure is described in

"Offline Calibration for a Model Cascade".

| NOTE                                                                                                                                                                                                                                                                                                                                                                                                               |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| If the proxy's confidence scores (whether from logprobs or verbalized) do not correlate with whether its answers match the oracle, we will not find a threshold that meets the target accuracy. The cascade then defaults to sending everything to the oracle. We have not saved any money, but nothing has broken. Better-calibrated proxies save more because we can trust them on a larger fraction of queries. |

Tuning the cascade threshold Before deploying the cascade, we calibrate it offline to find

the confidence threshold.

<!-- PDF_PAGE: 308 -->

# PDF p. 308

We take a held-out evaluation set of N examples and run both the proxy and the oracle on all of them. For each example, we record the proxy's answer, its confidence score, and the oracle's answer (which we treat as ground truth). We then find the lowest confidence threshold where the proxy's answers agree with the oracle at least as often as our target accuracy requires (e.g., 95% of the time). The following sidebar shows the procedure.

<!-- PDF_PAGE: 309 -->

# PDF p. 309

OFFLINE CALIBRATION FOR A MODEL CASCADE
 We find the confidence threshold where the proxy agrees
 with the oracle at the target rate:
 Inputs
    Held-out evaluation set of N examples. Target
    agreement rate r (e.g., 0.95).

 Procedure
      1. Run the proxy on all N examples. Record each
         answer and confidence score.

      2. Run the oracle on all N examples. Record each
         answer.

      3. Mark whether the proxy answer matches the
         oracle answer for each example.

      4. Sort examples by proxy confidence, highest first.

      5. Walk down the sorted list. At each position i,
         compute the match rate among examples 1
         through i.

      6. Set the threshold t to the confidence score at the
         last position where the match rate is at least r.

 Output
    Threshold t.



At runtime, every production query goes to the proxy first. If
the proxy's confidence is at or above t, we return the proxy's

<!-- PDF_PAGE: 310 -->

# PDF p. 310

answer. If it is below t, we escalate to the oracle.
One consequence of this two-step routing is that escalated
queries are slower than if we had called the oracle directly,
because they pass through both the proxy and the oracle.
This is acceptable when most queries (70%–80%) are
handled by the proxy alone, since the average latency
across all queries still drops.
If we have more than two models at different cost levels, we
can chain them: try the cheapest model first, escalate to the
next one if confidence is low, and so on until one is
confident enough or we reach the oracle. Each model gets
its own threshold, calibrated the same way.
For more on model cascades, see the FrugalGPT paper
(Chen et al. 2023), which introduced LLM cascades and
showed they can match GPT-4 quality at a fraction of the
cost. Task cascades (Shankar et al. 2026) extend this idea
by varying what the model is asked to do at each stage, not
just which model is used. For example, a cheap model might
answer a simplified version of the question, and only
queries it cannot handle get passed to a more expensive
model with the full, detailed prompt.

Routing
Routing is different from cascading. In a cascade, every
query starts at the cheap model and escalates if confidence
is low. In routing, a classifier decides up front which model
to send each query to, without trying the cheap model first.
For example, a router might send simple queries ("what's
the listing price?") directly to a fast, cheap model, and send
complex queries ("compare these three properties across
school districts, commute times, and price trends") directly
to a more capable and expensive one.

<!-- PDF_PAGE: 311 -->

# PDF p. 311

Routing avoids the latency penalty of cascading (where escalated queries pass through two models), but it requires a reliable classifier, and misrouted queries get no second chance. In practice, some teams combine both: a router handles the obvious cases, and a cascade handles the ambiguous middle. Several off-the-shelf routing solutions are available. RouteLLM (Ong et al. 2024) is an open source router trained on human preference data from Chatbot Arena, which achieved 85% cost reduction on MT-Bench while maintaining 95% of GPT-4 quality. Microsoft Foundry's Model Router provides managed routing as a service, dynamically selecting models per query based on complexity and cost. Martian offers a similar managed routing product that adapts to your traffic over time. These tools let you add routing without building a classifier from scratch.

## Closing: The Lifecycle Continues

This book followed the Analyze-Measure-Improve lifecycle introduced in Chapter 1. We started by reading traces and identifying failure modes (Chapter 3). We built evaluators that quantify those failures at scale (Chapter 5). We integrated those evaluators into CI so that regressions are caught before they reach users (Chapter 9). In this chapter, we used the evidence from those earlier phases to make concrete improvements in both accuracy and cost. Every improvement can change the failure distribution. A prompt change that fixes one class of errors may introduce another. A cost optimization that routes queries to a cheaper model may degrade accuracy in subtle ways. The response is to keep the loop running: analyze the new behavior, measure the impact, and improve again.

<!-- PDF_PAGE: 312 -->

# PDF p. 312

Evaluation datasets go stale as products evolve and user behavior shifts. Error taxonomies need periodic revisiting. New evaluators appear when new failure modes surface. Improvements go through CI so they persist across model updates and code changes. Even an informal version of this loop (review some traces each week, update the golden set, fix the worst prompt) compounds over time.

## Choosing an Improvement Strategy

With many improvement options available, it can be hard to know where to start. Table 12-1 maps each strategy to its typical effort, data requirements, and best-suited failure type.

<!-- PDF_PAGE: 313 -->

# PDF p. 313

Table 12-1. Decision framework for choosing an improvement strategy

| Strategy                                                     | Effort   | Data needed                                | Best for                                                          |
|--------------------------------------------------------------|----------|--------------------------------------------|-------------------------------------------------------------------|
| Prompt refinement                                            | Low      | A few failing examples                     | Specificat failures, formatting issues, missing constraint        |
| Architectural changes (task decomposition, retrieval, tools) | Medium   | Understanding of failure patterns          | Multi-step reasoning errors, missing informatio complex workflows |
| Automated prompt optimization (DSPy, TextGrad)               | Medium   | 50+ labeled examples + evaluation function | Systemat quality improvem when ma prompt iteration plateaus       |
| Parameter- efficient fine- tuning (LoRA/QLoRA)               | High     | 50 to 200+ labeled examples                | Narrow, defined where prompting alone can generaliza failures     |

> Source layout: The rightmost “Best for” column of Table 12-1 is clipped horizontally in the supplied PDF. The visible text is retained as fragments; the first three columns are complete.

[Original PDF p. 313 — page-p0313 no Drive](https://drive.google.com/file/d/1ku47uvelkViC1URJOvb7sZxdeRuKZG8W/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0313.png`

<!-- PDF_PAGE: 314 -->

# PDF p. 314

Strategy            Effort        Data needed       Best for

 Full fine-          High          500+ labeled      Style, ton
 tuning/preference                 examples or       format iss
 tuning (DPO)                      preference        across ma
                                   pairs             tasks; wh
                                                     PEFT isn't
                                                     enough

 Distillation +      High          Large labeled     Cost
 cascade                           dataset +         reduction
                                   oracle model      while
                                                     maintaini
                                                     accuracy
                                                     high-volu
                                                     well-
                                                     understoo
                                                     tasks


Start at the top of the table and work down. Each row
requires more effort and data than the one above it, so
exhaust the cheaper options first before investing in heavier
interventions.


Next Steps
This book covers what we consider the durable core of
evaluation practice. The specific models, APIs, and tools will
keep changing; by the time you read this, some of the
examples may already reference older model versions, and
new evaluation platforms and techniques will have
appeared. But the practice of systematically understanding

### Searchable table layout

| Strategy                                  | Effort   | Data needed                               | Best for                                                                |
|-------------------------------------------|----------|-------------------------------------------|-------------------------------------------------------------------------|
| Full fine- tuning/preference tuning (DPO) | High     | 500+ labeled examples or preference pairs | Style, ton format iss across ma tasks; wh PEFT isn't enough             |
| Distillation + cascade                    | High     | Large labeled dataset + oracle model      | Cost reduction while maintaini accuracy high-volu well- understoo tasks |


> Source layout: Table 12-1 continues here. The “Best for” column is still clipped at the right margin in the supplied PDF.

[Original PDF p. 314 — page-p0314 no Drive](https://drive.google.com/file/d/1MayR34X7d4G9OSi_uXOuXGgjPwzssw53/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0314.png`

<!-- PDF_PAGE: 315 -->

# PDF p. 315

how your system fails, measuring those failures, and fixing
them is not going away. The Analyze-Measure-Improve
lifecycle is a framework for thinking, not a set of frozen
instructions, and it adapts to whatever the next generation
of models and tools looks like.
Several areas are evolving quickly and are likely to change
how evaluation works in the coming years. Reasoning
models that produce long internal chains of thought raise
new questions about how to evaluate intermediate
reasoning steps, not just final answers. Multi-agent systems,
where several agents coordinate to complete a task,
introduce evaluation challenges around inter-agent
communication and collective behavior that single-agent
evaluation doesn't cover. Process reward models, which
score each step of a solution rather than just the final
output, may change how we build automated evaluators.
And as agents take on longer-running, more autonomous
workloads, the line between evaluation and monitoring will
continue to blur.
We don't cover these topics in depth here because the
community is still working out the practical guidance. But
the foundations in this book, namely reading traces, building
taxonomies, calibrating judges, running CI, and reviewing
outputs, will apply to all of them.
You can follow our ongoing work as the field moves. Hamel
writes practical notes on his blog, Shreya writes about
research and systems on her site, and Hamel posts video
walkthroughs on YouTube.
The live course based on this book is for teams actively
shipping AI features who want to apply the framework
faster: you bring your own evals and get direct feedback on
them, see how others adapt the same framework to

<!-- PDF_PAGE: 316 -->

# PDF p. 316

systems unlike yours, and work through hard cases
together.


  1 We recommend waiting to try prompt optimization or fine-tuning until you
   have exhausted the quicker methods described earlier in this chapter.
   These heavier techniques are harder to debug and maintain.
  2 For OpenAI, see the logprobs parameter in the Chat Completions API.

  3 For OpenAI, see Structured Outputs.


                           OceanofPDF.com
