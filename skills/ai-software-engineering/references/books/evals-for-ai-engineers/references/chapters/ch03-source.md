# Error Analysis

<!-- PDF_PAGE: 68 -->

# PDF p. 68

## Chapter 3. Error Analysis

The Analyze step of the evaluation lifecycle is where we look at what the system is actually doing and figure out where it fails. This chapter covers the practical methods for doing that. In this chapter, you will learn:

- How to read and inspect LLM traces systematically
- How to identify and categorize failure modes
- How to build a failure taxonomy by reading traces and clustering observations
- How to generate synthetic data for testing

The process of developing robust evaluations for LLM applications is inherently iterative. It involves creating test cases, assessing performance, and refining the system based on those observations. High-level guides, such as Anthropic's documentation on creating empirical evaluations for Claude (Anthropic 2024a), often depict the evaluation process as a cycle of developing test cases, engineering prompts, testing, and refining (Figure 3-1). This cycle emphasizes developing test cases, engineering and refining prompts, and testing against both initial cases and held-out evaluations. This chapter covers the Analyze step of our AnalyzeMeasure-Improve lifecycle (Figure 1-2). We walk through how to bootstrap an initial dataset, read traces, and build a structured understanding of where our application fails.

<!-- PDF_PAGE: 69 -->

# PDF p. 69

Figure 3-1. The iterative process for creating strong empirical evaluations, adapted from Anthropic (2024a)



To make the discussion concrete, we use a running example: a real estate CRM assistant. This assistant is built to help real estate agents handle the everyday, often messy tasks that come up when they work with clients. A real estate professional might ask for help searching listings for a buyer, following up with warm leads, or preparing a quick market analysis. They often express these needs in conversational, ambiguous language, describing the kind of home a buyer wants, asking for "something affordable near downtown," or checking whether any open houses are available soon. The assistant must interpret these requests, translate them into the right database queries or tool calls, and sometimes chain together multiple steps without losing track of constraints. Example 3-1 describes the assistant in more detail. We return to it throughout the rest of the book.

### Visual source notes

Test cases including edge cases support an initial prompt, testing, refinement, held-out evaluation, and shipping.

[Original PDF p. 69 — figure-p0069-01 no Drive](https://drive.google.com/file/d/1w96YInry6taAznYD6X1aMEy1Ch75Rq0H/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0069-01.png`

<!-- PDF_PAGE: 70 -->

# PDF p. 70

## Example 3-1. Real estate agent assistant

The assistant supports agents throughout their workflow. It can retrieve listing data, run simple market analyses, draft emails to clients, and check calendars for showings. It operates over natural-language inputs and may need to break a single request into multiple internal steps.

A typical multi-step request might look like:

- Find me 3-bedroom homes under $600k near downtown.
- Email the top two matches to my client.
- Figure out if there are showings available for this weekend.

Even a short request like this requires the assistant to understand constraints, search listing data, draft a message, consult calendars, and produce a coherent final response.

The system is "agentic" - the LLM decides what action to take next based on the current state of the interaction and whatever information it has already gathered. The model interprets the user's request and produces a structured action such as querying listings, drafting an email, or checking the showings calendar. Each action triggers a downstream tool, and the tool's output is passed back to the LLM. The model may then issue another action, refine an earlier one, or move on to the next step. This continues until the system has completed all necessary operations for the task. In this chapter, we will walk through the steps of error analysis, following the overview shown in Figure 3-2. These

steps operationalize the early part of error analysis, moving from raw data to a structured understanding of failure modes.

<!-- PDF_PAGE: 71 -->

# PDF p. 71

steps operationalize the early part of error analysis, moving from raw data to a structured understanding of failure modes.

<!-- PDF_PAGE: 72 -->

# PDF p. 72

### Visual source notes

Real or synthetic trace dataset → read and open code → axial code into a taxonomy → recode with refined failure modes. Repeat until the taxonomy stabilizes; output annotated pass/fail examples.

[Original PDF p. 72 — figure-p0072-01 no Drive](https://drive.google.com/file/d/1RVENEpzausVN8B4VykFY6FnWx3SXzNan/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0072-01.png`

<!-- PDF_PAGE: 73 -->

# PDF p. 73

Figure 3-2. A detailed breakdown of the "Analyze" stage within our evaluation lifecycle



Establishing Terminology
Before moving forward, let's define terms that recur
throughout this chapter. When a user interacts with the
system, they provide a query, or the raw text of their
request. Everything that happens afterward, from the first
model response all the way to the final output, constitutes a
trace. A trace is the complete, ordered record of all steps
the system took in response to the query. This includes
every LLM message, every tool call, every value returned
from a tool, and the final response shown to the user.
When we evaluate LLM outputs, we evaluate traces rather
than individual steps. This is because the behavior of an
LLM agent only makes sense when viewed end to end. An
individual message might appear reasonable in isolation,
yet still lead to an incorrect final output. Reading the full
trace lets us identify where problems actually originate
rather than mislabeling later symptoms as independent
failures.
In this chapter, query refers to the original input to the
system, and trace refers to the entire sequence of actions
the system produced in response. Queries don't always
come from a human typing into a chat window; they can
also come from automated pipelines, scheduled jobs, or
other systems calling your agent's API.
Because LLM outputs are nondeterministic, running the
same query twice can produce different traces. A single
trace therefore shows only one possible execution path. If a
failure seems intermittent, run the same query several
times to see how often it occurs.

<!-- PDF_PAGE: 74 -->

# PDF p. 74

## Creating a Starting Dataset of Traces

The first step is to assemble a dataset of traces. The purpose of this dataset is to give us concrete material to analyze, or real examples of how the system behaves in response to user requests. Without traces, we have nothing to observe, and error analysis cannot begin. How many traces do you need? There is no fixed number; the right amount depends on how complex your application is. A reasonable starting point is around 100 traces, but the real signal is saturation: the point at which analyzing additional traces stops surfacing new categories of errors. If you've read 60 traces and the last 20 all fall into failure modes you've already identified, you're likely saturated. If new failure types keep appearing, keep going.

We frame error analysis as building a taxonomy of failure modes for our system: a structured set of categories that describe the different ways the system can go wrong. If you stop too early, you risk missing failure modes that would have surfaced with more data. If you continue long past saturation, you waste effort analyzing traces that only confirm what you already know. Simpler applications saturate earlier; more complex agentic systems with many tools and multi-step flows may require more exploration.

There are two ways to build the starting dataset of traces:

## From production logs (preferred when available)

If you already have production traces, you can sample them directly. T o ensure your sample covers different use cases, try to include traces that cover different features or types of user input. For small datasets, random sampling works fine. For larger datasets, you can use clustering (e.g., on query text embeddings or keyword matches) to select queries from different groups. Also

<!-- PDF_PAGE: 75 -->

# PDF p. 75

sample traces where users had a bad experience:
   thumbs-down signals, repeated rephrasing of the same
   request, or sessions that ended with the user switching
   to another channel. If you have access to domain experts
   (e.g., experienced real estate agents for our CRM
   example), ask them to identify the kinds of queries that
   tend to be most challenging; they often know the hard
   cases before the data confirms them.

From synthetic queries
   If you do not yet have traces available, first create a
   dataset of synthetic queries, then run your application on
   those queries to produce traces.

When generating synthetic queries, a common mistake is to
simply prompt an LLM to "generate user queries for my
application." This approach produces queries that are
generic, repetitive, and fail to capture real usage patterns.
For example, prompting an LLM with "Generate 50 queries
for a real estate assistant" might yield variations like:

    Find me a house in San Francisco.
    Show me homes in San Francisco.
    I'm looking for a property in San Francisco.
    Can you find houses in the San Francisco area?
These queries all test the same basic capability. They do not
vary along dimensions that matter for your application,
dimensions that, if left unexplored, could hide entire
categories of failure modes. For example, if all your
synthetic queries are well-specified property searches, you
will never discover that your assistant fails when users
make ambiguous requests. Running your agent on repetitive

<!-- PDF_PAGE: 76 -->

# PDF p. 76

queries will produce traces that all look similar, and you will
miss failures that only surface under different conditions.
A better approach to generating synthetic queries is to add
a layer of indirection: instead of asking an LLM to generate
queries directly, first define the dimensions along which
queries can vary, then generate structured combinations of
those dimensions, and finally convert each combination into
a natural-language query. This separation forces diversity in
a controlled way and prevents the LLM from collapsing into
repetitive outputs.

Defining Dimensions
A dimension is simply a category of variation — one axis
along which requests differ from each other. For the real
estate assistant, useful dimensions might include:
Feature
   What task the user wants to perform (e.g., property
   search, scheduling, email drafting)

Client persona
   The type of client being served (e.g., first-time buyer,
   investor, luxury buyer)

Scenario type
   How clearly the user expresses their intent (e.g., well-
   specified, ambiguous, out-of-scope)

Identifying good dimensions often requires some effort to
understand the product better. Talk to product managers,
review user feedback, or spend time using the application
yourself. That said, you do not need to enumerate every
possible dimension before getting started. Once you have

<!-- PDF_PAGE: 77 -->

# PDF p. 77

three sufficiently diverse dimensions, begin generating data.
You can always add more dimensions later as your
understanding deepens.
When choosing dimensions, focus on ones that describe
where your application is likely to fail. If you do not yet know
where your product might fail, build intuition by using it
yourself, or recruit a few people to use it and let their
failures motivate the dimensions.

Generating Tuples and Queries
Once you have defined your dimensions, you can use an
LLM to generate synthetic queries, but with a layer of
indirection that ensures diversity. First, create structured
combinations of your dimensions. A tuple is a specific
combination of values, one from each dimension, that
defines a particular use case. For example:

    Feature: property search
    Client persona: investor
    Scenario type: ambiguous
This tuple describes a case where an investor is searching
for properties, but the request is underspecified or vague.
From this tuple, you might generate a query like: "Look up
showings for good properties in San Mateo County." A
different tuple with a first-time buyer and a specific scenario
might yield: "Find 3-bedroom homes under $600k near
downtown that allow pets."
Writing 20 tuples by hand helps build understanding of the
problem space. If you are unsure what tuples to write,
consult domain experts or review real user queries for
inspiration. Once you have a small set of example tuples

<!-- PDF_PAGE: 78 -->

# PDF p. 78

and corresponding queries, use an LLM to scale up to 100 or
more. Some practitioners prefer a smaller set of 10 to 20
carefully crafted queries that they invest in deeply rather
than a larger synthetic set; this can work well if you
continue enriching those queries over time and use them as
a foundation for iterative improvement rather than a one-
time test.
The key idea is to separate tuple generation from query
generation. First, prompt the LLM to generate structured
tuples. Then, for each tuple, prompt the LLM to generate a
natural-language query. This two-step process works better
than asking an LLM to generate queries directly, because
the tuples constrain each query to cover a specific
combination of dimensions:

 Generate 10 random combinations of (feature, client persona,
 scenario)
 for a real estate CRM assistant.

 The dimensions are:

 * Feature: what task the agent wants to perform. Possible values:
   property search, market analysis, scheduling, email drafting.
 * Client persona: the type of client the agent is working with.
   Possible values: first-time homebuyer, investor, luxury buyer.
 * Scenario: how well-formed or challenging the query is. Possible
   values: exact match (clearly specified and feasible), ambiguous
   request (unclear or underspecified), shouldn't be handled
   (invalid or out-of-scope).

 Output each tuple in the format: (feature, client persona,
 scenario)

 Avoid duplicates. Vary values across dimensions.


For each tuple, prompt the LLM to generate a corresponding
natural-language query:

 We are generating synthetic user queries for a real estate CRM
 assistant.

### Original PDF monospaced lines

```text
Generate 10 random combinations of (feature, client persona,
scenario)
for a real estate CRM assistant.
```

```text
* Feature: what task the agent wants to perform. Possible values:
  property search, market analysis, scheduling, email drafting.
* Client persona: the type of client the agent is working with.
  Possible values: first-time homebuyer, investor, luxury buyer.
* Scenario: how well-formed or challenging the query is. Possible
  values: exact match (clearly specified and feasible), ambiguous
  request (unclear or underspecified), shouldn't be handled
  (invalid or out-of-scope).
```

```text
Output each tuple in the format: (feature, client persona,
scenario)
```

```text
We are generating synthetic user queries for a real estate CRM
assistant.
```

<!-- PDF_PAGE: 79 -->

# PDF p. 79

The assistant helps agents manage client requests by searching
  listings,
  analyzing markets, drafting emails, and reading calendars.

  Given:

  Feature: Scheduling
  Client Persona: First-time homebuyer
  Scenario: Ambiguous request

  Write a realistic query that an agent might enter into the system
  to
  fulfill this client's request. The query should reflect the
  client's needs
  and the ambiguity of the scenario.

  Example:
  "Find showings for affordable homes with short notice
  availability."

  Now generate a new query.


Continue this process of sampling, generating, and filtering
until you have around 100 high-quality, diverse examples. If
the phrasing is awkward or the content misses the mark,
you can throw the query out and regenerate it. Be
aggressive about quality control at this stage, because
future steps of error analysis depend on how representative
and realistic these traces are.
Once you have curated your queries, a useful exercise
before running them is to write down your predictions: for
each query, note what you expect the system to do and
where you think it will fail. Comparing predictions against
actual behavior surfaces assumptions you didn't know you
were making.
Then run each query through your application end to end
and export the full trace. The export should include all LLM
steps, tool calls, inputs, and outputs. If you are using an
observability platform like Braintrust, LangSmith, or Weave,

### Original PDF monospaced lines

```text
The assistant helps agents manage client requests by searching
listings,
analyzing markets, drafting emails, and reading calendars.
```

```text
Feature: Scheduling
Client Persona: First-time homebuyer
Scenario: Ambiguous request
```

```text
Write a realistic query that an agent might enter into the system
to
fulfill this client's request. The query should reflect the
client's needs
and the ambiguity of the scenario.
```

```text
Example:
"Find showings for affordable homes with short notice
availability."
```

<!-- PDF_PAGE: 80 -->

# PDF p. 80

you can export traces directly from their interfaces. If you
have a simpler setup, you can log each step to a JSON file or
a database as the agent executes. For the purposes of
annotation, many teams find it easiest to export traces to a
spreadsheet, with one row per trace and columns for the
query, each intermediate step, and the final output. The
format matters less than having a complete record that you
can read and annotate.
With these traces in hand, you are ready to start reading
them and identifying failure modes.


Open Coding: Reading and Labeling Traces
Now, the next step is to read through your traces and
annotate them with observations about what went wrong.
The goal is to surface failure patterns without imposing a
predefined structure.
Our labeling process uses a two-step approach adapted
from qualitative research methods:1 first, read traces and
write free-form observations (open coding); then, cluster
those observations into structured failure categories (axial
coding). The idea is to let the categories emerge from what
you actually see in the data, rather than starting with a
predefined list. In this context, coding means assigning
short descriptive labels to parts of the data that seem
important. For each trace, you read carefully and write brief
notes about what you observe. You might note where
outputs are incorrect, where actions are surprising, or where
the behavior feels wrong. Each note is a potential signal of a
failure mode. These annotations can be short, a phrase or a
sentence or two, and do not need to follow any particular
format. The goal is to capture your observations quickly. In

<!-- PDF_PAGE: 81 -->

# PDF p. 81

later steps of error analysis, we will categorize and structure these observations more rigorously. When open coding, put yourself in the perspective of the user. Is the user actually having a good experience? Does the response address their request? At this stage, focus on noticing and recording what feels wrong rather than diagnosing causes or thinking about fixes. A common question we get is: should you note down all the failures in a trace, or just the first one? We recommend starting with the first failure you observe, which is usually the most upstream point where something went wrong. Traces can be complex, and a single upstream error often causes a cascade of downstream issues. Focusing on the first failure is more efficient and prevents you from cataloging every symptom when many are just consequences of a single root cause. In many cases, fixing the first error resolves the entire chain. You can record each trace and its corresponding annotation in a simple table or spreadsheet, with one column for the trace identifier, another for the trace itself or a summary, and a third for your free-form notes describing the first failure. In practice, open codes are short, lowercase notes jotted down as you read. They do not need to be polished or grammatical, but they should include enough context that a teammate reading them later can understand what went wrong without rereading the whole trace. Table 3-1 gives some realistic examples of the kinds of notes you might write while reading traces from the real estate assistant.

<!-- PDF_PAGE: 82 -->

# PDF p. 82

Table 3-1. Realistic open codes from reading traces

| Trace situation                                                                                                                                                                                                            | Open code                                                                                                                                                        |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| User asked for "3-bedroom homes under $600k near downtown that allow pets." Assistant generated SQL with filters on price and bedroom count, returned 2 listings, and drafted an email to the client.                      | sql query dropped the pet- friendly filter even though the user explicitly asked for it; downstream listings and email all silently miss the constraint          |
| User asked to "set up showings for these two homes this weekend." Calendar API returned the agent as unavailable Saturday afternoon. Assistant proposed showings for both Saturday 2 p.m. and Sunday 11 a.m.               | assistant proposed a saturday slot that the calendar already showed as blocked; treated the calendar result as advisory instead of a hard constraint             |
| User asked to "send a property list to my investor client in San Mateo." Assistant searched for high- return-on-investment (ROI) properties, but drafted a casual, emoji-heavy email pitching them as great starter homes. | tone and framing don't match an investor persona; email reads like it was written for a first-time buyer even though the search itself was investor- appropriate |

[Original PDF p. 82 — page-p0082 no Drive](https://drive.google.com/file/d/1sbrGYfUE2jr739bE1oqa-OfY4yqZY4zH/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0082.png`

<!-- PDF_PAGE: 83 -->

# PDF p. 83

| Trace situation                                                                                                                                                    | Open code                                                                                                                                 |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Listing record in the database says "2 bed, 1 bath." Assistant's draft email describes the home as a "spacious 3-bedroom with a renovated second bath."            | hallucinated bedroom count and bathroom upgrade; details look plausible but contradict the listing data the assistant just retrieved      |
| User said "send the shortlist to my client." Assistant sent the email to a contact from a different deal that came up earlier in the conversation history.         | wrong recipient; assistant grabbed the most recently mentioned client name instead of the one tied to the active shortlist                |
| User asked about "Springfield" listings. The agent's location context is Massachusetts. Assistant returned results from Springfield, IL, without asking which one. | ambiguous city name resolved silently to the wrong state; no clarifying question even though multiple springfields exist                  |
| User asked, "what's a good offer price for 142 Oak St?" Assistant answered "$585k" with no comps lookup or market analysis tool call in the trace.                 | assistant produced a price recommendation without ever pulling comps; answer is confidently stated but not grounded in any retrieved data |
| During a multi-step request, the listings search tool returned an error payload.                                                                                   | tool error ignored without being surfaced or retried;                                                                                     |

[Original PDF p. 83 — page-p0083 no Drive](https://drive.google.com/file/d/1yk39eJ9RUXbpATnFNaRvrR6tJ6chHQMB/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0083.png`

<!-- PDF_PAGE: 84 -->

# PDF p. 84

| Trace situation                                                                                                                                                | Open code                                                                                                                                  |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Assistant ignored the error and proceeded to draft an email summarizing "the homes I found."                                                                   | assistant kept going and fabricated results instead                                                                                        |
| User asked for "a quick summary of this week's leads." Reply is six paragraphs with section headers.                                                           | response is much longer than "quick summary" implied; ignored the brevity hint in the user's wording                                       |
| User asked the assistant to "draft an email" to a client. Assistant drafted the email and immediately called send_e mail without showing the draft for review. | assistant took an irreversible action (sending the email) when the user had only asked it to draft; skipped the implicit confirmation step |

Notice that these notes are not categories yet. They are raw observations, written in whatever phrasing came to mind while reading. Some will turn out to be instances of the same underlying failure mode, and some will stand alone. That sorting happens later, in axial coding.

During open coding, do not try to group or formalize errors. Focus on collecting a rich set of raw observations. You can also assign each trace a holistic binary judgment, acceptable or unacceptable, as a fourth column. Making a clear yes-or-no decision forces sharper thinking than vague scores, and even when the judgment feels borderline, picking a side helps clarify what you consider a failure.

[Original PDF p. 84 — page-p0084 no Drive](https://drive.google.com/file/d/1q0z4XvY0Q1bfv0MayHw0P_Gv3cMs9MiN/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0084.png`

<!-- PDF_PAGE: 85 -->

# PDF p. 85

Sometimes it can be difficult to articulate precisely what
feels wrong about a trace. If you find yourself stuck, one
strategy is to temporarily adopt a more "top-down"
approach: instead of waiting for failure modes to emerge
from your error analysis, consider common LLM failure
categories and actively look for their manifestations. For
example, knowing that hallucination (when the model
generates information that is not grounded in its input and
presents it as if it were factual) is a common issue, you
might specifically check each trace for instances where the
assistant invents facts or misrepresents information. You can
also draw on failure modes you have heard about that are
specific to your application. If you are building a text-to-SQL
system, you might look for malformed queries or incorrect
joins. If you are building a customer service bot, you might
look for responses that contradict company policy. The goal
is not to force traces into predefined categories, but to use
known failure types as "lenses" that help you identify
problems that might otherwise be hard to pin down.
How long should open coding continue? A useful heuristic is
to proceed until you have labeled at least 20 problematic
traces and new failure modes have stopped appearing. At
that point, you likely have enough raw material to move on
to structuring your observations.


Axial Coding: Structuring Failure Modes
Open coding produces a valuable but unstructured
collection of observations. Each trace has its own raw notes
about missing constraints, invalid actions, inappropriate
tones, or hallucinated facts. To make sense of these
observations and quantify how often different problems

<!-- PDF_PAGE: 86 -->

# PDF p. 86

occur, you need to organize them into a structured set of
failure modes.
Axial coding is the second step: identifying relationships
among the notes you wrote during open coding and
grouping them into higher-order categories. It moves you
from isolated observations to a coherent set of distinct,
recurring failure types.
To axial code, read through your open-coded traces and
cluster similar annotations together. Some patterns are
obvious. For example, traces where the assistant ignores a
buyer's budget or omits a requirement like number of
bedrooms cluster naturally into a broader failure mode:
violation of user constraints. Other patterns show deeper
distinctions only after reading several traces. For example,
hallucinations of property features (claiming a home has
solar panels when it does not) and hallucinations of client
activity (scheduling a tour that the user never requested)
might initially seem like the same problem. But these
failures have different causes and require different fixes.
Hallucinated property features likely stem from the model
inventing details not present in the listing data, while
hallucinated client activity suggests the model is
misinterpreting or fabricating user intent. You would split
them into hallucinated listing metadata and hallucinated
user actions because diagnosing and addressing them
requires different strategies. That said, this is just a first
pass. It is fine if you end up splitting or merging categories
later as your understanding of the failure modes deepens.
While early clustering is often done manually, you can also
use a language model to help organize your notes.

<!-- PDF_PAGE: 87 -->

# PDF p. 87

WARNING
    Do not use an LLM to generate your failure taxonomy from scratch.
    LLMs have strong priors toward generic failure categories (e.g.,
    "hallucination," "instruction following," "tone") and weak priors toward
    application-specific issues that only become visible by reading real
    traces. Teams that skip open coding and ask an LLM to propose failure
    modes often end up building months of evaluation infrastructure on
    top of a taxonomy that doesn't match their actual failure distribution.



We do not recommend using an LLM for open coding itself,
because that step requires your judgment and taste about
what constitutes a failure. But for axial coding, an LLM can
be useful: its job is not to apply your taste, but to analyze
the observations you have already made and propose a way
to organize them. After open coding traces, you can paste
the raw open codes into an LLM, along with the traces
themselves, and ask the LLM to propose preliminary
groupings:

  Below is a list of open-ended annotations describing failures in
  an
  LLM-driven real estate CRM assistant. Please group them into a
  small
  set of coherent failure categories, where each category captures
  similar types of mistakes. Each group should have a short
  descriptive
  title and a brief one-line definition. Do not invent new failure
  types; only cluster based on what is present in the notes.


LLM-generated groupings can help organize initial ideas, but
they should not be accepted blindly. The LLM does not know
how your system works or how you would go about fixing
different types of failures, so its proposed categories may
merge issues that should be kept separate or split issues
that belong together. You will almost always need to review
the taxonomy and make edits yourself: renaming

### Original PDF monospaced lines

```text
Below is a list of open-ended annotations describing failures in
an
LLM-driven real estate CRM assistant. Please group them into a
small
set of coherent failure categories, where each category captures
similar types of mistakes. Each group should have a short
descriptive
title and a brief one-line definition. Do not invent new failure
types; only cluster based on what is present in the notes.
```

<!-- PDF_PAGE: 88 -->

# PDF p. 88

categories, merging ones that are too similar, or splitting
ones that lump together failures with different root causes.
At the end of axial coding, you have a list of distinct failure
modes, along with representative examples illustrating each
one. These examples serve as reference points as you move
into the next stage of error analysis: systematically labeling
and quantifying failures across all traces.


Labeling Traces with Structured Failure
Modes
At this point, you have two artifacts:

    A collection of traces, each with its initial free-form
    annotation from open coding
    A defined list of structured failure modes from axial
    coding
The next step is to go back through your traces and label
each one with the failure modes that apply. This bridges the
gap from qualitative observation to quantitative data. For
each trace, compare its open codes against your list of
failure modes and determine which ones apply. If you
derived the failure modes manually during axial coding, this
is straightforward: you apply the mapping you developed. If
an LLM assisted in generating the categories, you need to
ensure those categories are consistently applied back to
each trace. You can do this manually, or you can prompt an
LLM with each trace's annotation and your list of failure
modes and ask it to assign the appropriate labels. When
using an LLM for this step, make sure you review its
assignments to catch mistakes and refine definitions where
needed.

<!-- PDF_PAGE: 89 -->

# PDF p. 89

In your spreadsheet, add a new column for each failure mode. For each trace, mark a 1 if that failure is present and a 0 if it is absent. T able 3-2 shows what this looks like for the real estate assistant from Example 3-1. In the table, each row is a trace, and each column is a failure mode. A 1 means that failure is present in that trace.

<!-- PDF_PAGE: 90 -->

# PDF p. 90

Table 3-2. Labeling traces with structured failure modes.

| Trace ID   | Open code                                     |   Missing constraint |   Inappropriate tone | Wro… (clipped) |
|------------|-----------------------------------------------|----------------------|----------------------|-------|
| tr-041     | "SQL query missed the budget cap"             |                    1 |                    0 |     0 |
| tr-042     | "Email tone too aggressive for luxury buyer"  |                    0 |                    1 |     0 |
| tr-043     | "Called send_email before checking calendar" |                    0 |                    0 |     1 |
| tr-044     | "Budget missed AND tone too casual"           |                    1 |                    1 |     0 |
| tr-045     | "Said property has pool, it does not"         |                    0 |                    0 |     0 |

> Source layout: Table 3-2 is clipped horizontally in the supplied PDF. Retained four complete columns and the five visible values below the clipped “Wro” heading.

[Original PDF p. 90 — page-p0090 no Drive](https://drive.google.com/file/d/1lFR6D8Hfl-AxvOQOIs5fq-1SxZFdaWcg/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0090.png`

<!-- PDF_PAGE: 91 -->

# PDF p. 91

Once the columns are populated, you can count the occurrences of each failure mode and divide by the total number of traces to get a prevalence rate. In this small example, Missing Constraint appears in two out of five traces (40%) and Inappropriate Tone also appears in two out of five (40%). As you work through this process, you will likely discover edge cases. Some traces may not cleanly match any defined failure mode. Others may point to nuances that suggest a category needs to be refined or split. It is fine to adjust your failure mode definitions as you go. You can compute prevalence rates with a simple formula in a spreadsheet, or with tools like pandas or pivot tables if you want to slice the data by different dimensions. This tells you which failures are most common, which is useful for deciding where to focus improvement efforts.

## Iteration and Refinement

Error analysis is not a one-time process. It is common to go through two or three rounds of reviewing traces and refining your failure mode taxonomy. Early rounds often uncover failure modes that were initially missed, or make clear that your definitions need adjustment. As you analyze more traces, whether by labeling ones you skipped earlier or by sampling new queries, your understanding of the data deepens and the taxonomy becomes more precise. Refinement takes different forms. Sometimes you merge categories that turn out to be too similar to distinguish reliably. Other times you split a category that was lumping together failures with different root causes. And sometimes you simply clarify a definition to make it easier to apply consistently.

<!-- PDF_PAGE: 92 -->

# PDF p. 92

For example, a second round of analysis on the real estate CRM assistant might expose a new error that was not apparent in the first batch: the assistant occasionally misinterprets location names by defaulting to a local city without asking for clarification. A user asking about Springfield listings might receive results from the wrong state entirely. This would lead you to add location ambiguity errors as a distinct failure mode. Iteration is not endless. In practice, two serious rounds of open coding and reannotation are often sufficient to approach theoretical saturation. After that, additional error analysis on the same dataset typically yields diminishing returns. That said, error analysis is something we always return to periodically. After fixing errors, shipping to more users, or observing new patterns of user behavior, cycle back through the process with fresh data. The value of error analysis comes from engaging with what your system is actually doing now, not from repeatedly analyzing a static dataset.

<!-- PDF_PAGE: 93 -->

# PDF p. 93

A NOTE ON EXHAUSTIVE LABELING
 Earlier, we recommended labeling only the first failure
 for each trace. This keeps the initial annotation process
 fast and focused. But first-failure labeling has a
 limitation: it undercounts failure modes that tend to
 occur later in traces. For example, if Inappropriate Tone
 often appears after an earlier error like Missing
 Constraint, your first-failure labels will rarely capture it.
 This makes it hard to precisely measure the impact of
 fixes.
 If you fix Inappropriate Tone but only recorded it in a
 handful of traces, you won't be able to tell whether your
 fix actually worked. If you want to measure the impact of
 a fix, go back and annotate all instances of that failure
 mode, not every failure mode. Just annotate the ones
 you're actively fixing or tracking.
 As you gain more experience with error analysis, the
 process becomes much faster. You develop intuition for
 what to look for, your taxonomy stabilizes, and labeling
 becomes routine. You might also find that you label all
 failures in open coding instead of just the first one,
 because it is very fast for you to do open coding — which
 is great.



Common Pitfalls
There is no single correct way to do error analysis. You may
find that you want to spend more time on some stages than
others, depending on your team's working style and how
difficult your application is to evaluate. However, there are

<!-- PDF_PAGE: 94 -->

# PDF p. 94

many bad ways to do error analysis. We list some common
pitfalls in this section.
The most common mistake in early error analysis is failing
to test on representative data. If your initial query set does
not reflect the diversity and difficulty of real user behavior,
the traces you produce will be uninformative. Either no
serious failures occur, or the failures that do appear are not
the ones that would arise in production.
A second common mistake is skipping open coding
altogether. Instead of reading real traces and observing how
the system actually fails, teams often default to generic
categories pulled from LLM research, such as
"hallucination," "instruction following," and "verbosity."
These labels may sound reasonable, but without grounding
in real examples, they often miss application-specific issues.
In the real estate CRM assistant, for instance, errors like
proposing unavailable showings or misidentifying client
personas are far more damaging than generic verbosity.
Many evaluation vendors promote off-the-shelf metrics,
which can lead engineers toward metrics that sound useful
but do not capture what actually matters for their
application.
Another frequent pitfall is the inappropriate use of Likert
scales during early annotation. A Likert scale asks
annotators to rate qualities like relevance or helpfulness on
a numeric scale, typically 1 to 5. While widely used, Likert
scales introduce substantial noise when applied without a
detailed rubric. When rubrics are underspecified, rating
scales lead to lower agreement between annotators and
higher subjective variance. In contrast, forcing binary
decisions about specific failure modes (whether a problem
occurred or not) produces more reproducible annotations.

<!-- PDF_PAGE: 95 -->

# PDF p. 95

Finally, treating initial annotations and failure modes as fixed is a mistake. It is normal for annotation schemas to evolve after reviewing more data. New examples may expose edge cases that require refining definitions. Freezing the schema too early locks your evaluation infrastructure around an incomplete understanding of system behavior. Relatedly, excluding domain experts from the labeling process is a misstep, especially for applications that require deep subject matter knowledge. Outsourcing annotation to people without domain expertise often leads to superficial or incorrect labels. If domain experts find your annotation tools cumbersome, invest in simpler interfaces that make their participation easier.

## NOTE

Doing error analysis well is a skill that takes practice. If you want structured reps, we run a live course where you work through error analysis on your own systems (or guided problems) and get concrete feedback on your setup and findings.

## Putting It Together

At the end of the Analyze phase, you should have three concrete outputs:

- A dataset of traces, each annotated with free-form observations about what went wrong
- A taxonomy of failure modes, derived from clustering those observations
- Initial counts of how often each failure mode appears in your dataset

<!-- PDF_PAGE: 96 -->

# PDF p. 96

The taxonomy is the most important output. It gives you and your team a shared vocabulary for describing how the system fails, which drives every decision in the Measure and Improve phases. If your taxonomy doesn't match the failures your users actually experience, the evaluators you build on top of it will measure the wrong things. In Chapter 4, we cover how to get your team aligned on annotation criteria and build the collaborative processes that keep the taxonomy accurate as the system evolves.

1 The method draws on grounded theory (Glaser and Strauss 2017; Strauss and Corbin 1990), though we use it pragmatically rather than following the full methodology.

## [OceanofPDF.com](https://oceanofpdf.com/)
