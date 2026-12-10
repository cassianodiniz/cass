# Introduction

<!-- PDF_PAGE: 18 -->

# PDF p. 18

Chapter 1. Introduction

The past several years have seen rapid advances in the
development and deployment of large language models
(LLMs). Organizations are embedding LLMs into software
products for customer service, content creation, decision
support, and information extraction, among many others
(Bommasani et al. 2021; Zaharia et al. 2024). We call these
software products LLM applications, and the LLM-driven
component inside each one (the part that makes decisions,
calls tools, and produces output) the LLM agent.


                   WHAT IS AN AGENT?
 We use "agent" broadly throughout the book. It covers
 the full range from a single LLM call with no tools (the
 simplest case) to a system that runs in a loop, calls many
 tools, and makes many decisions per request. Chapter 2
 walks through this range with concrete examples.
 The distinction between agent and application is useful
 for evaluation. The agent is the LLM-driven component
 that reasons, calls tools, and produces output. The
 application is everything around it: the user interface,
 the database, the API layer, the deployment
 infrastructure. Some failures come from the agent itself
 (e.g., wrong tool call, incorrect reasoning, bad output
 format). Others come from the application around it
 (e.g., broken user interface, missing data, slow response
 times). This book focuses on agent-level evaluation.

Adoption is outpacing our ability to systematically evaluate
these LLM applications (Ward and Feldstein 2024). The

<!-- PDF_PAGE: 19 -->

# PDF p. 19

consequences of shipping an unevaluated agent can be
significant. In one illustrative story, in late 2022, a
passenger named Jake Moffatt visited the Air Canada
website to book a last-minute flight after his grandmother
died. He asked the airline's customer support chatbot
whether he could get a bereavement fare (a discounted
ticket that many airlines offer to people traveling for a
funeral or death in the family). The chatbot incorrectly told
him he could book the regular fare and apply for the
bereavement discount as a refund within 90 days of the
flight. Air Canada's actual policy was that bereavement
discounts could only be requested before the flight, not
after. Later, when Moffatt applied for the refund, the airline
refused. He took the case to the British Columbia Civil
Resolution Tribunal, which ruled in his favor in February
2024 (Moffatt v. Air Canada 2024). The tribunal rejected the
airline's argument that the chatbot was a "separate legal
entity" and held Air Canada liable for the hallucinated policy.
The airline was ordered to pay damages, and removed the
chatbot from its website soon after.
No one knows exactly why the chatbot produced the wrong
answer. It could have been trained or prompted on policy
text that it then paraphrased incorrectly. It could have
incorrectly referenced language from other airlines' policies
that do allow retroactive bereavement claims. What we do
know is that nobody caught the failure before a customer
relied on it. This is the kind of issue that evaluation is
designed to surface: a systematic check of the chatbot's
answers on common policy questions could have flagged
the discrepancy before the chatbot went live. Cases like this
illustrate why evaluation is necessary. Agents that give
wrong answers in production can lead to serious legal and
reputational costs.

<!-- PDF_PAGE: 20 -->

# PDF p. 20

Evaluation doesn't stop at launch. Prelaunch evaluation tests a system before users see it; production monitoring checks the system continuously once it's live. Both are part of the evaluation process, but they catch different problems. Prelaunch evaluation finds failures before they reach users, while production monitoring finds failures that only appear in the real world, where input distributions shift and user behavior is unpredictable. Chapter 9 covers production monitoring in depth. Unlike traditional software, LLM applications do not produce consistent, repeatable responses the way traditional software does, and they have no formal specifications for the logic they should and should not perform. The same input can produce different outputs on different runs, and the outputs can be wrong in ways that are hard to anticipate. Sometimes, as in the airline story, they are obviously incorrect. Other times, the issue is harder to describe. An output can be factually right but inappropriate (the "vibes are off"), or sound convincing while being totally wrong. These ambiguities make evaluation fundamentally different from conventional software testing and even from traditional machine learning (ML). 1 The core challenge of evaluation is this: how do we assess whether an LLM agent is performing adequately, and how do we diagnose where it is failing? This book builds a practical foundation for answering those questions, with methods you can apply to your own projects. In this chapter, you will learn:

- What evaluation means for LLM applications
- The Three Gulfs framework for understanding where applications fail

<!-- PDF_PAGE: 21 -->

# PDF p. 21

- The Analyze-Measure-Improve lifecycle that structures the rest of this book

## What Is Evaluation?

Evaluation is the systematic process of understanding and measuring quality in an LLM application. It includes both qualitative analysis of failure patterns and quantitative measurement of their frequency. A good evaluation produces results that are interpretable and actionable. In some cases evaluation produces a quantitative metric. For example, if you are building a travel planning assistant, you might measure how often the system returns valid flight and hotel options within budget, or whether itineraries satisfy the user's constraints. In other cases, the "metric" is generated with more judgment involved. A set of experts, or sometimes the product team itself, may review outputs and rate them for qualities such as clarity, tone, or usefulness. Both approaches fall on a spectrum of rigor: from quick, informal checks that guide early iteration, to carefully defined rubrics and systematic sampling that support production systems. A single application will usually require multiple evaluations, each designed to capture a different dimension of performance. Evaluations can then be integrated into the application in several ways:

## Monitoring

Continuous checks that run in the background to detect drift or degradation over time

## Guardrails

<!-- PDF_PAGE: 22 -->

# PDF p. 22

Evaluations placed in the critical path, allowing the system to block, retry, or fall back when outputs fail predefined criteria

## Improvement mechanisms

Evaluations used to generate feedback, such as labeled examples for training the model further, curated example inputs and outputs included directly in the prompt (known as few-shot examples), or systematic identification of failure cases that motivate architectural changes

## Model migration

Evaluations allowing you to compare the performance of different model versions, and to make informed decisions about when to migrate to a new model

We rely on evaluations to detect errors, maintain user trust, enforce safety constraints, monitor ongoing behavior, and guide systematic improvement.

## Evaluation Throughout the Lifecycle of an LLM

Evaluation appears at every stage of the LLM lifecycle. At each stage (pretraining, post-training, and then any applications we build on top) the role of evaluation is different, reflecting distinct goals and constraints. Understanding these stages helps clarify the spectrum of capabilities being tested, and why there can be no single evaluation framework that applies everywhere.

<!-- PDF_PAGE: 23 -->

# PDF p. 23

## Pretraining

Pretraining is the first stage in the lifecycle, where a foundation model is built from scratch. A large neural network is exposed to massive text (and sometimes code) collections with a single objective, predicting the next token in a sequence. A token is the smallest unit of text the model reads or writes at a time. It is usually a short sequence of characters, roughly corresponding to a word or part of a word. For example, the sentence "The chatbot answered the question" might be broken up into tokens like The , chat , bot , answered , the , question . Models read and generate one token at a time, and the cost of an API call is usually measured in the number of tokens in and out. During pretraining, the model learns broad linguistic knowledge and some capacity for reasoning and world knowledge by doing this next-token prediction over billions of examples. Pretraining is carried out by large research labs and commercial model providers. The process requires substantial computational resources, often costing hundreds of millions of dollars. Evaluation at this stage is intrinsic, meaning we measure whether the model predicts the next token correctly on text it wasn't trained on. One common metric is perplexity, the average negative log-likelihood per token on held-out text. Lower perplexity means the model is less surprised by unseen data. Pretraining evaluation also includes scaling-law analysis, which tracks how loss decreases as compute and training data increase. These metrics tell us whether the model has absorbed the statistical patterns of language, but they do not tell us whether the model is useful for the downstream tasks that people actually build with LLMs.

<!-- PDF_PAGE: 24 -->

# PDF p. 24

Post-training
Post-training takes a pretrained model and adapts it for
practical use. It turns out that models trained only on next-
token prediction can already generalize to many unseen
tasks, or tasks that LLMs weren't explicitly pretrained on.
Post-training builds on this ability by steering the model
toward behaviors that users care about, e.g., following
instructions, staying on topic, and avoiding unsafe
responses.
Post-training usually has two parts. First, the model provider
fine-tunes the model on curated examples of prompts
paired with good responses, so the model learns to produce
answers in the format people want. Second, the provider
uses preference data (pairs of responses where a human
picked which one was better) to further nudge the model
toward the preferred style.
More recent post-training methods include direct preference
optimization (DPO) and process reward models, which
change how the model reasons internally. Some models also
use reinforcement learning with verifiable rewards (RLVR) to
train long chains of thought with step-by-step reasoning
(DeepSeek-AI 2025). The post-training method affects what
kinds of errors the model makes in applications; it's useful
to know which method was used even if you don't run the
training yourself.
We do not cover these techniques in detail in this book
because most engineers interact with the model after these
steps are done. Evaluation at this stage shifts from
measuring raw next-token accuracy to running the model on
benchmarks that approximate user-facing tasks like
question-answering, reasoning challenges, safety and bias
tests, and coding. These evaluations are designed and run

<!-- PDF_PAGE: 25 -->

# PDF p. 25

by the model providers themselves, and their results are
often reported as headline benchmarks.

Application
The application stage is where most engineers and product
managers engage with LLMs. At this point the model has
already been trained and aligned by a model provider, and
the task is to integrate it into a concrete workflow, e.g.,
triaging emails, assisting customer support, or analyzing
documents. Evaluation at this stage must be tailored to the
goals and data of the specific application. In some cases,
existing post-training evaluations overlap directly with the
task. For example, a coding assistant can draw on
established programming benchmarks. In most cases,
however, the application is not represented in public
leaderboards. A system for reviewing contracts,
summarizing medical notes, or checking compliance will
require its own evaluation methods.
Responsibility therefore falls to the application development
team to define what success means, design appropriate
metrics, and implement monitoring to verify that the system
behaves reliably for its intended use.


Evaluation in Applications
At the application stage, the model has already been
trained. The work is in building around it. You have to decide
what the product should achieve, translate that goal into
prompts and agent logic, and then verify that the model's
outputs are acceptable. Each of these steps introduces its
own difficulties:
Objectives are vague at first.

<!-- PDF_PAGE: 26 -->

# PDF p. 26

A goal like "summarize emails" sounds simple, but only when you inspect outputs do the ambiguities appear: how detailed, in what format, and with what exclusions?

## Instructions might have gaps.

Prompts and agent logic expressed in natural language rarely capture the full intent, which leads to inconsistent or incomplete behavior.

## Behavior changes on new data.

A setup that works on a handful of test cases may fail once it encounters the variability of real inputs.

In practice, these issues show up again and again when building LLM applications. T o reason about these challenges more systematically, we use the Three Gulfs framework, which names three places where development tends to break down - comprehension, specification, and generalization. Each gulf highlights a different point where development typically goes wrong, and each requires a different strategy to address, a theme we will return to throughout this book.

## The Three Gulfs of LLM Application Development

As mentioned, a useful way to understand the challenges of building with LLMs is the Three Gulfs model (Figure 1-1), adapted from Shankar et al. (2025) and inspired by Norman (1988). The model highlights three common gaps that developers face when building and evaluating applications. We call these gaps comprehension, specification, and generalization.

<!-- PDF_PAGE: 27 -->

# PDF p. 27

Throughout this book, we will use this framework to diagnose why an application is failing, and select the most appropriate strategy to fix it. Consider an agent that processes incoming emails sent to an organization. The goal is to extract the sender's name, summarize the key requests, and categorize the email. At first glance, this seems straightforward. But each stage of development exposes different challenges across the Three Gulfs.

<!-- PDF_PAGE: 28 -->

# PDF p. 28

## Gulf of Specifiication

Figure 1-1. Three Gulfs model of challenges in LLM agent development, adapted from Shankar et al. (2025)



### Visual source notes

Three Gulfs: specification between developer and agent, generalization between agent and data, comprehension between data and developer. Prompt details, generalizing across inputs, and finding outliers at scale illustrate each gulf.

[Original PDF p. 28 — figure-p0028-01 no Drive](https://drive.google.com/file/d/1MS3LB7pR42VVQ6_DgeJpFRaMruhsHoxM/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0028-01.png`

<!-- PDF_PAGE: 29 -->

# PDF p. 29

## The Gulf of Comprehension (Between the Developer and Data)

The first gulf is between the developer and the data. T o build effective prompts and agents, you need a solid grasp of what your inputs actually look like. Without that, you will design against an imagined version of the task, not the real one. Consider the email processing example. If you only look at a handful of clean, well-written emails when drafting your prompt, you might write instructions that work fine on those cases. But the production data will also include forwards, replies with long quoted threads, messages with signatures in multiple languages, and poorly formatted text copied from PDFs. A prompt that ignores these realities might lead the LLM to, for example, summarize an entire quoted thread instead of the new message, or mistake a signature block for the main request. The Gulf of Comprehension applies to outputs too, not just inputs. We also need a clear sense of how the LLM behaves on those inputs. You cannot read every output it generates, but you still need to recognize the common ways it succeeds and the common ways it fails. Otherwise, it's easy to be misled by a few good examples and miss the patterns that only show up at scale. In the email agent, for example, the LLM might usually extract the sender and write a decent summary. But when you look closer, you may notice recurring mistakes. The LLM might pull the wrong name when several are mentioned, drop key details in longer messages, or copy boilerplate like confidentiality notices into the summary. These failures may only happen occasionally, but if they occur, the system will feel unreliable to users.

<!-- PDF_PAGE: 30 -->

# PDF p. 30

Bridging the Gulf of Comprehension means developing
strategies to characterize both your inputs and your outputs
at scale, so you know what the data really looks like, and
how the system actually behaves, without having to inspect
everything by hand.

The Gulf of Specification (Between the Developer and
the LLM Agent)
The second gulf is between what we want and what we
actually tell the LLM to do. Our intent (the task we have in
mind) is often only loosely captured by the prompts or agent
logic we write. Natural language is imprecise, and small
gaps in how we phrase things can lead to large differences
in behavior.
Take the instruction:

  Extract the sender's name and summarize the key requests in this
  email.


At first glance it looks specific, but important details are left
unstated. Should the summary be a paragraph or a bulleted
list? Should the sender be the display name, the full email
address, or both? Should implicit requests be included, or
only explicit ones? How concise should the summary be?
The LLM cannot fill in these choices for you. If you don't
make them explicit, the system will guess, and those
guesses will not always line up with what you expect. That's
why two runs of the same agent might produce outputs in
different formats, with varying levels of detail, or with
inconsistent handling of edge cases.
The Gulf of Specification is this gap between our intent and
our instructions. Closing it requires making expectations

### Original PDF monospaced lines

```text
Extract the sender's name and summarize the key requests in this
email.
```

<!-- PDF_PAGE: 31 -->

# PDF p. 31

explicit and aligning them closely with the data the agent
will actually see.

The Gulf of Generalization (Between the Data and the
LLM Agent)
The third gulf is between the data your system sees and
how the LLM generalizes to it. Even if you have a solid grasp
of your inputs and have written a clear, well-scoped prompt,
the LLM is still prone to errors. LLMs are not perfect, and
they will make mistakes.
For example, imagine you've clearly specified that the
system should extract the sender's name from the email
header. Most of the time the LLM follows this instruction. But
occasionally, when the body of the email mentions another
person (say, a public figure), the LLM will incorrectly return
that name instead. Nothing about your understanding of the
data or your prompt was wrong. The LLM simply failed to
apply the instructions consistently. Maybe the LLM is too
biased in favor of names it has seen in its training data.
This is the Gulf of Generalization: the fact that LLMs can
behave unpredictably even when comprehension and
specification are handled well. These errors usually become
visible only when the system is exposed to the full variety of
real-world data. And they are unavoidable: no matter how
advanced the models become, there will always be cases
where they produce the wrong output.

<!-- PDF_PAGE: 32 -->

# PDF p. 32

APPLYING THE THREE GULFS TO OTHER DOMAINS
 The Three Gulfs apply beyond email processing. For
 example, in a customer support chatbot, the Gulf of
 Comprehension is about the full variety of customer
 queries, including multilingual messages, typos, and
 multi-part questions. The Gulf of Specification is about
 defining what a "good" response looks like; a bot that
 apologizes when it should escalate to a human is
 following the wrong instructions, and without explicit
 rules the bot will guess. The Gulf of Generalization shows
 up when the bot handles billing questions well but fails
 on product-specific questions it has seen fewer examples
 of.
 In a code generation assistant, the Gulf of
 Comprehension is about how developers actually
 describe what they want, which often includes vague
 requests, incomplete context, and references to
 undocumented internal APIs. The Gulf of Specification is
 about defining output format, error handling, and style
 conventions. The Gulf of Generalization shows up when
 the model produces correct Python but fails on less
 common languages or complex multi-file changes.
 The evaluation strategy for each application depends on
 which gulf is the primary source of failure.



Why LLM Agent Evaluation Is Challenging
Evaluating LLM applications is challenging because every
application requires bridging all Three Gulfs
(Comprehension, Specification, and Generalization) again in
its own context. Evaluation is not a one-time check. It is an

<!-- PDF_PAGE: 33 -->

# PDF p. 33

iterative process where requirements become clear only
after you interact with real outputs.


                                    NOTE
    The Three Gulfs framework provides a shared vocabulary for
    discussing LLM application failures. When debugging with your team,
    you can quickly identify whether a problem is a "specification failure"
    (the prompt didn't make requirements clear enough) or a
    "generalization failure" (the LLM isn't applying instructions
    consistently). This common language helps teams diagnose issues
    faster and choose the right fixes, rather than debating vague notions
    of the model "not working."



When you start examining outputs (closing the Gulf of
Comprehension), you will inevitably find mistakes. The next
question is whether these mistakes are due to incomplete
specification or to failures of generalization. If the prompt
does not make the requirement explicit, you may fix it with
better instructions or agent design. If the prompt is already
well specified and the LLM still fails, then the issue lies in
generalization, and automated evaluations can help
measure how often that failure occurs.
Applications also differ in how much they can rely on users
to bridge the gulfs on their own. In a coding assistant,
maybe we can assume programmers have high agency.
They know how to specify requirements precisely, they can
read and debug generated code (comprehension), and they
can run tests that expose when the LLM has failed to
generalize (e.g., generating a working React app in some
cases but not others).
In contrast, consider an LLM-powered personal stylist. A
user asking for an outfit may not know how to specify
requirements clearly. The application itself may need to ask

<!-- PDF_PAGE: 34 -->

# PDF p. 34

clarifying questions, such as about weather or formality, to
reduce specification gaps. Users also cannot easily detect
generalization failures: if the LLM produces good
suggestions for casual winter wear, they may assume it will
also perform well for winter weddings, an assumption that
may not hold.
Effective evaluation requires thinking about the stakes in
each gulf for your application. Where the stakes are higher,
because users cannot easily catch mistakes themselves or
because the cost of errors is significant, you will need to
design more rigorous processes to close the gaps.


The LLM Evaluation Lifecycle: Bridging the
Gulfs with Evaluation
The Three Gulfs (Comprehension, Specification, and
Generalization) capture the main ways LLM applications go
wrong. In this book, we approach evaluation through the
Analyze-Measure-Improve lifecycle (Figure 1-2).

<!-- PDF_PAGE: 35 -->

# PDF p. 35

Figure 1-2. The Analyze-Measure-Improve evaluation lifecycle



This iterative framework bridges the Three Gulfs by using evaluation to systematically understand failures (Analyze), quantify them (Measure), and fix them (Improve). This lifecycle is the framework we will use to show how evaluation can make these gulfs visible and help you decide how to address them.

## Analyze

The cycle begins with Analyze. At this stage you look at real inputs and outputs to understand how the system actually behaves. The goal is to identify failure modes, not to quantify them yet. While Analyze connects most directly to the Gulf of Comprehension (understanding your data and your system's behavior), it also surfaces specification gaps and generalization issues; you often discover all three types of problems during the same trace-reading sessions.

### Visual source notes

Analyze reads traces and finds failure modes; Measure builds evaluators and quantifies failure rates; Improve changes prompts, architecture, or models. The stages repeat.

[Original PDF p. 35 — figure-p0035-01 no Drive](https://drive.google.com/file/d/1JBhw3h0Nlf2f7hqOJ_HD7bV_jm_0ItFk/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0035-01.png`

<!-- PDF_PAGE: 36 -->

# PDF p. 36

In practice, this means reading traces (the full record of
what the agent did for each request), talking to users or
domain experts about what "correct" looks like, and building
up a list of the ways the system fails. Chapter 3 covers this
in detail.
Imagine you review a batch of email summaries and notice
two recurring problems: the LLM sometimes includes
irrelevant text from signatures, and sometimes omits the
most important request. These observations tell you where
things break down and offer clues about whether the issue
is poor specification or a generalization failure.

Measure
After Analyze, you will know the kinds of mistakes the
system makes. Some will clearly be specification problems:
the prompt did not say enough, so the fix is obvious. Others
will look like generalization errors: the prompt was clear, but
the LLM still misbehaves.
The Measure step is about quantifying those generalization
issues. The key question during Measure is: how often does
each failure mode actually occur, and is the rate low enough
that the system is usable? Without measurement, you're
relying on impressions from a handful of traces, which can
be misleading in either direction (a few bad examples can
make a good system look broken, and a few good examples
can make a broken system look fine). To measure at scale,
you design evaluators (automated checks) that can score
traces without human review. These can be code-based
rules, or they can use another LLM as a judge (a pattern we
cover in Chapter 5).
Imagine you are working with an LLM that sometimes pulls
signature blocks into summaries even after you clarified the

<!-- PDF_PAGE: 37 -->

# PDF p. 37

prompt. You build a rule-based check that flags boilerplate
phrases across thousands of outputs and find it happens in
8% of cases. Measurement tells you whether a failure is an
occasional annoyance or a systematic problem.

Improve
The final step is Improve: decide how to adjust the system
based on what Analyze and Measure have uncovered. The
path you follow depends on the source of the errors:
    If they stem from specification gaps, the fix is usually to
    tighten the prompt or adjust agent logic.
    If they stem from generalization failures, you may need
    stronger interventions such as adding more examples,
    refining retrieval, or fine-tuning on labeled data.
Chapter 12 covers these improvement strategies in detail,
organized by effort level from quick prompt edits to model-
level changes.
Imagine your measurements show that missing key
requests happens because the prompt never specified the
level of detail. This is a specification fix: you revise the
instruction to say, "Summarize the sender's requests in
three concise bullet points." But the name confusion issue
persists even after a clear prompt. That is a generalization
problem, and fixing it may require adding labeled training
data, or redesigning the application to extract the sender
from email metadata instead of relying on the LLM to parse
the body.
Each pass through this cycle helps you understand the gulfs
you are facing and choose the right level of evaluation rigor
for your application.

<!-- PDF_PAGE: 38 -->

# PDF p. 38

## Putting It Together

When you encounter a failing LLM application, ask which gulf the failure falls into:

## Comprehension

You don't yet understand what your inputs look like or how the system actually behaves on them; look at more traces before changing anything.

## Specification

Your requirements aren't explicit enough for the LLM to follow; revise the prompt or agent logic to close the gap.

## Generalization

The requirements are clear, but the LLM still fails on some inputs. Measure how often the failure occurs, and consider stronger interventions like more examples, better retrieval, or fine-tuning.

The Analyze-Measure-Improve lifecycle structures this diagnosis into a repeatable process. You analyze traces to surface the failure modes, measure how common they are, and then apply a fix and feed the results back into the next round of analysis.

In the next chapter, we turn to the first practical step: building a prototype application and writing initial prompts. You need something concrete in place, even a rough version, before you can analyze how it behaves.

1 In traditional ML, outputs are well defined (numbers, classes, or structured predictions), and we often have ground truth labels. We can use standard

<!-- PDF_PAGE: 39 -->

# PDF p. 39

metrics like accuracy or F1 score. In contrast, LLM output can be openended, unstructured, and often subjective.

## [OceanofPDF.com](https://oceanofpdf.com/)
