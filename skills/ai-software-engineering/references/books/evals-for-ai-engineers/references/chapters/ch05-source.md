# Implementing Automated Evaluators

<!-- PDF_PAGE: 129 -->

# PDF p. 129

## Chapter 5. Implementing Automated Evaluators

In Chapter 3, we identified failure modes by reading traces. In Chapter 4, we aligned the team on what constitutes a failure. Now we automate that measurement so we can track failure rates at scale without manually reviewing every trace. In this chapter, you will learn:

- How to translate failure modes into precise, automatable metrics
- When to use code-based checks versus LLM-as-judge evaluators
- How to build and validate an LLM-as-judge using training, dev, and test sets
- How to estimate the true success rate of your agent in production
- How to quantify uncertainty using bootstrapping and confidence intervals

Automated evaluators can compute various types of metrics. 1 Some metrics are reference-free (as defined in Chapter 2), assessing inherent qualities of an output or its adherence to certain rules without needing a "golden" or ground truth answer. Others are reference-based, comparing the agent's output to a known correct or ideal response. For many failure modes, we can conceptualize and implement both reference-free and reference-based checks. In this chapter, we first discuss what metrics to measure, focusing on how to translate our categorized failure modes into precise, automatable metrics and how to approach the curation of reference examples when needed. Then we explore how to implement automated evaluators for metrics, covering both straightforward codebased checks and LLM-as-judge techniques. We continue with our running example from Chapter 3, Example 3-1: a real estate chat-based CRM assistant that interprets natural language queries from real estate agents, issues SQL, drafts client emails, reads

calendars, and searches the internet.

<!-- PDF_PAGE: 130 -->

# PDF p. 130

Defining the Right Metrics (What to Measure)
Effective measurement begins by defining precise, quantifiable metrics
for each failure mode identified during our error analysis. To illustrate,
Table 5-1 lists several categories of failures we might have uncovered
for our real estate CRM assistant from Example 3-1 during such an
analysis.

Table 5-1. Example failure modes from real estate CRM assistant error analysis

 Failure mode
 category                 Description

 Missing SQL              Omits user-specified filters (e.g., pets_allowed, max
 constraints              _price) in SQL


 Incorrect SQL            Generates SQL grouping by day instead of week
 aggregation              due to ambiguous phrasing

 Invalid tool usage       Fabricates nonexistent tool names or actions
                          (e.g., book_showings)

 Incomplete email         Fails to include key client details (budget,
 content                  location) in communications

 Persona-tone             Uses language unsuitable for the client's
 mismatch                 persona (e.g., informal with luxury client)

 Incorrect tool           Attempts email composition before retrieving
 sequencing               necessary listing data

 Unjustified tool         Issues actions (scheduling, messaging) not
 calls                    requested or grounded in prior steps

 Location                 Interprets a common place name (e.g.,
 ambiguity                "Springfield") with the wrong region


After listing the failure modes, we can identify which ones are simple to
fix due to ambiguity in our prompt specifications. Recall the Three

### Searchable table layout

| Failure mode category     | Description                                                                           |
|---------------------------|---------------------------------------------------------------------------------------|
| Missing SQL constraints   | Omits user-specified filters (e.g., pets_allowed , max _price ) in SQL                |
| Incorrect SQL aggregation | Generates SQL grouping by day instead of week due to ambiguous phrasing               |
| Invalid tool usage        | Fabricates nonexistent tool names or actions (e.g., book_showings )                   |
| Incomplete email content  | Fails to include key client details (budget, location) in communications              |
| Persona-tone mismatch     | Uses language unsuitable for the client's persona (e.g., informal with luxury client) |
| Incorrect tool sequencing | Attempts email composition before retrieving necessary listing data                   |
| Unjustified tool calls    | Issues actions (scheduling, messaging) not requested or grounded in prior steps       |
| Location ambiguity        | Interprets a common place name (e.g., "Springfield") with the wrong region            |

<!-- PDF_PAGE: 131 -->

# PDF p. 131

Gulfs model (Figure 1-1), where developers struggle to write LLM
applications due to the Gulfs of Comprehension (i.e., understanding
their data, as described in Chapter 3), Specification (i.e., writing good
prompts and agents), and Generalization. Gulf of Specification errors,
stemming from ambiguous or incomplete instructions we provided to
the LLM, can be easy to resolve if we edit the prompt. The evals that
we write target mainly the Gulf of Generalization.
In other words, we want to fix ambiguity first, then measure
generalization. There are two reasons for this. First, for efficiency
reasons: many specification failures can be resolved rapidly, often by
simply adding clarity or detail to an existing prompt.2 Building an
automated evaluator for a failure mode that a prompt edit can fix is
wasted effort. Evals cost time and effort to create and maintain, so we
save them for issues that persist after we have clarified the prompt.
Second, more fundamentally, we want our evaluation efforts to
accurately reflect the LLM's ability to generalize correctly from clear
instructions, not its capacity to decipher our potentially ambiguous
intents. Building evaluators for poorly specified tasks essentially
measures how well the LLM can "read our minds," which is not a
scalable or reliable indicator of robust performance.3
Consider the incomplete email content example from Table 5-1. The
incomplete email content might be a specification failure if our email
generation prompt doesn't clearly instruct the LLM on mandatory fields
to include based on the context. We can improve our prompt to fix this.
In contrast:
Missing SQL constraints
   If the prompt clearly stated the constraint (e.g., "max_price:
   $600k") but the LLM still omitted it, it points to a generalization
   failure. This is a good candidate for an automated evaluator.

Persona-tone mismatch
   Assuming the client persona was clearly provided to the LLM would
   also be a generalization failure.

Invalid tool usage (calling a nonexistent tool)
   This is almost always a generalization failure (or a more
   fundamental model issue) if the available tools are well-defined to
   the LLM.

<!-- PDF_PAGE: 132 -->

# PDF p. 132

Once we have this refined list of generalization failures, we can design specific, automatable metrics for each. We try to design both a reference-based and a reference-free metric for each significant failure mode. For any chosen failure mode, we then carefully consider what an automated evaluator measures and, if pursuing a reference-based approach, curate the necessary high-quality reference examples. For reference-based metrics, we first curate input-output pairs where the reference output exemplifies the ideal behavior (i.e., correct output that does not exhibit the failure mode). The automated evaluator then measures how closely the agent's actual output aligns with this "golden" reference. For example, if a failure mode is missing SQL constraints (see T able 5-1), our reference data would consist of user queries and the corresponding ideal SQL, which does include all necessary constraints. The evaluator checks if the agent-generated SQL matches or correctly incorporates these constraints as seen in the reference. Reference-based metrics are invaluable during iterative development (prompt engineering or model fine-tuning) and are often key components of continuous integration (CI) checks, which we discuss in Chapter 9. For reference-free metrics, we define intrinsic properties or rules related to the failure mode. The evaluator measures adherence to these defined properties. For instance, continuing with "missing SQL constraints," a reference-free check might involve parsing the generated SQL to verify the presence of keywords associated with expected constraints (e.g., if a price was mentioned in the input, does the SQL reference a price-related column?). It could also check for general SQL validity. For "persona-tone mismatch," a reference-free approach might involve using an external judgment process to classify the tone of the generated email (e.g., formal, casual, data-driven) 4 and then check if this classification aligns with the target persona's known preferences. We could also check for the presence or absence of specific jargon or phrases indicative of a mismatch. Reference-free metrics are particularly powerful because they can often be adapted to run efficiently at scale on new, unlabeled data, enabling broader monitoring and assessment, potentially even in online settings.

<!-- PDF_PAGE: 133 -->

# PDF p. 133

As part of both types of metrics, we might incorporate executability checks. These checks assess functional correctness, not just the text itself. For instance, if the LLM generates a SQL query, the evaluator might execute it against a test database to ensure it runs without error and yields plausible results. If it generates tool calls, the evaluator might simulate these calls to verify their logical consistency and potential to achieve the intended outcome. These checks confirm whether the output actually works, not just whether it looks right. Table 5-2 presents sample reference-based and reference-free metrics

for some of the failure modes identified in T able 5-1.

<!-- PDF_PAGE: 134 -->

# PDF p. 134

Table 5-2. Reference-based and reference-free metrics for real estate CRM failures

 Failure mode      Reference-based metric               Reference-free metric

 Missing SQL       Compare generated SQL                Regex or AST traversal
 constraints       abstract syntax tree (AST)           to detect mandatory
                   against a golden AST to              filter keywords (e.g., pet
                   verify presence of all               s_allowed, max_price)
                   expected WHERE clauses

 Invalid tool      Match sequence of tool               Static schema check:
 usage             calls to a reference trace           ensure each invoked
                   containing only valid tool           tool name exists in the
                   identifiers                          registered tool registry

 Incomplete        LLM-as-judge check for               Keyword presence
 email             whether the generated                check for mandatory
 content           email includes all required          sections (budget,
                   fields from the context              location, client name)
                   (budget, location, client            using regex patterns
                   name)

 Persona-tone      Compare judge's tone label           LLM-as-judge prompt
 mismatch          on generated email against           for binary tone
                   human-labeled references             classification (Pass/Fail)
                                                        based on persona
                                                        definitions

 Location          Compare disambiguated                Geocoding-based
 ambiguity         location entity IDs against          check: map mentioned
                   ground truth region codes            place to coordinates
                                                        and verify consistency
                                                        with user-specified
                                                        region



Implementing Metrics (How to Measure)
The goal of automated evaluators is to estimate the prevalence of
each failure mode across a set of traces. Manual labeling at this scale

### Searchable table layout

| Failure mode             | Reference-based metric                                                                                                           | Reference-free metric                                                                                       |
|--------------------------|----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Missing SQL constraints  | Compare generated SQL abstract syntax tree (AST) against a golden AST to verify presence of all expected WHERE clauses           | Regex or AST traversal to detect mandatory filter keywords (e.g., pet s_allowed , max_price )               |
| Invalid tool usage       | Match sequence of tool calls to a reference trace containing only valid tool identifiers                                         | Static schema check: ensure each invoked tool name exists in the registered tool registry                   |
| Incomplete email content | LLM-as-judge check for whether the generated email includes all required fields from the context (budget, location, client name) | Keyword presence check for mandatory sections (budget, location, client name) using regex patterns          |
| Persona-tone mismatch    | Compare judge's tone label on generated email against human-labeled references                                                   | LLM-as-judge prompt for binary tone classification (Pass/Fail) based on persona definitions                 |
| Location ambiguity       | Compare disambiguated location entity IDs against ground truth region codes                                                      | Geocoding-based check: map mentioned place to coordinates and verify consistency with user-specified region |

<!-- PDF_PAGE: 135 -->

# PDF p. 135

is too slow and expensive, so we turn to automation. The challenge is
ensuring each evaluator is well-grounded in the human-defined failure
criteria, because otherwise the metrics are meaningless.
Each failure mode has its own dedicated evaluator. Depending on the
nature of the failure, we can implement this either with code or with an
LLM. Code-based evaluators are ideal when the failure definition is
objective and can be checked with rules. For example:
    Parsing structure (e.g., checking JSON validity or SQL syntax)
    Using regex or string matching to detect required or forbidden
    phrases
    Counting or verifying structural constraints (e.g., a summary has
    three bullet points)
    Executing the tool call generated by an LLM, and checking that the
    execution did not raise any errors
    Logical checks (e.g., if the query asks for a dog-friendly apartment,
    does the output mention "pets allowed"?)

Code evaluators are fast, cheap, deterministic, and interpretable. They
can support both reference-free checks (e.g., length limits) and
reference-based ones (e.g., value extraction compared to a gold set).
LLM-as-judge evaluators are used when the failure mode involves
interpretation or nuance that code can't capture (Zheng et al. 2023).
For instance, was the tone appropriate? Is the summary faithful? Is the
response helpful? In these cases, we use a separate LLM (distinct from
the main application) to judge outputs for a single failure mode. Each
metric may require a different LLM-as-judge evaluator, tailored to its
specific failure definition. This is expected, and desirable, when
evaluating multiple aspects of quality. LLM judges work best for
narrowly defined, binary tasks (e.g., when the answer can be Pass or
Fail). Open-ended ratings or feedback are harder to supervise and
align. However, using LLMs for evaluation introduces bias, can be
inconsistent, and adds inference cost. Prompt design, clear criteria,
and calibration against human judgments are all important.
Table 5-3 outlines how we implement different evaluators for different
failure modes, choosing programmatic checks when definitions are
objective and LLM-as-judge prompts when nuance or interpretation is
required.

<!-- PDF_PAGE: 136 -->

# PDF p. 136

Table 5-3. Programmatic versus LLM-as-judge evaluators for real estate CRM failures

| Failure mode           | Programmatic evaluator                                              | LLM-as-judge evaluator                                                       |
|------------------------|---------------------------------------------------------------------|------------------------------------------------------------------------------|
| Persona-tone mismatch  | N/A (subjective)                                                    | Few-shot LLM prompt with definitions and examples to judge tone alignment    |
| Unjustified tool calls | Regex-based filter to flag any action not grounded in input context | Prompt to assess if every tool call is requested or justified by prior steps |

Figure 5-1 illustrates the workflow for building an LLM-as-judge evaluator, which we subsequently expand upon.

Figure 5-1. Workflow for building an LLM-as-judge evaluator



### Visual source notes

Judge development loop: write the template, split labeled data into train/dev/test sets, iteratively refine, and estimate the corrected success rate.

[Original PDF p. 136 — figure-p0136-01 no Drive](https://drive.google.com/file/d/1l3VtYqOZhjHRomegzAIjxljXxJaDIQ0F/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0136-01.png`

<!-- PDF_PAGE: 137 -->

# PDF p. 137

Writing LLM-as-Judge Prompts
The term "LLM-as-a-judge" was introduced by Zheng et al. (2023), who
trained specialized LLM judges using large amounts of human
preference data. This fine-tuning process aligns the judge's behavior
with human expectations and has shown strong performance in
benchmark settings.
In practice, such fine-tuning is rarely feasible. Most applications lack
sufficient labeled preference data, especially in early stages of
development. Instead, we use off-the-shelf LLMs as judges and rely on
prompt engineering to align their outputs with our intended failure
definitions.
The same paper also documented several reliability problems that LLM
judges run into. The research was done by Lianmin Zheng and
colleagues at LMSYS (the group that runs Chatbot Arena, a popular
leaderboard where LLMs are compared head-to-head). They tested
whether an LLM judge's ratings matched the ratings human reviewers
would give, and found three systematic biases:
Position bias
   When asked to compare two responses side by side, judges tend to
   favor whichever response comes first (or, for some models,
   whichever comes second), even when the responses are of equal
   quality. Zheng et al. (2023) reported that GPT-4 showed this bias on
   roughly 26% of its judgments in their study.

Verbosity bias
   Longer responses get rated as higher quality even when a shorter
   response is equally correct. A judge that is susceptible to this bias
   will reward an agent for padding its outputs.

Self-enhancement bias
   When the judge and the agent being judged are the same model
   (e.g., GPT-4 judging GPT-4's outputs), the judge tends to rate the
   agent's outputs more favorably than a neutral judge would.

These biases do not make LLM judges useless, but they mean that raw
judge scores cannot be trusted on their own. We have to design

<!-- PDF_PAGE: 138 -->

# PDF p. 138

prompts and validation procedures that control for them, which is what
the rest of this chapter covers.
We now introduce a framework for designing LLM-as-judge evaluators
that are both reliable and grounded. Each evaluator corresponds to a
single metric, which targets a specific failure mode identified during
error analysis. We restrict the task to binary outputs (Pass/Fail or
Yes/No).5 A well-structured LLM-as-judge prompt contains four essential
components:
1. Clear task and evaluation criterion
   Each prompt focuses on one well-scoped failure mode. Vague tasks
   lead to unreliable judgments. Instead of asking whether an email is
   "good," we ask whether "the tone is appropriate for a luxury buyer
   persona."

2. Precise Pass/Fail definitions
   We define what constitutes a Pass (failure absent) and a Fail
   (failure present), directly based on the failure descriptions
   developed during error analysis.

3. Few-shot examples
   Examples help calibrate the judge's decision boundary. We include
   labeled outputs that clearly Pass and clearly Fail. These are best
   drawn from human-labeled traces, as discussed in "Data Splits for
   Designing and Validating LLM-as-Judge".6

4. Structured output format
   The judge responds in a consistent, machine-readable format,
   typically a JSON object with two fields: reasoning (one- to two-
   sentence explanation) and answer ("Pass" or "Fail"). This structure
   improves both accuracy and interpretability.

Example 5-1 shows a prompt template for evaluating tone
appropriateness in a real estate CRM assistant from Example 3-1.7
Each LLM-as-judge evaluator follows this structure but is tailored to its
specific failure mode.
Example 5-1. LLM-as-judge prompt template for tone appropriateness
You are an expert evaluator assessing outputs from a real estate
assistant chatbot.

<!-- PDF_PAGE: 139 -->

# PDF p. 139

```
Your Task: Determine if the assistant-generated email to a client uses a tone appropriate for the specified client persona. Evaluation Criterion: Tone Appropriateness Definition of Pass/Fail: - Fail: The email's tone, language, or level of formality is inconsistent with or unsuitable for the described client persona. - Pass: The email's tone, language, and formality align well with the client persona's expectations. Client Personas Overview: - Luxury Buyers: Expect polished, highly professional, and deferential language. Avoid slang or excessive casualness. - First-Time Homebuyers: Benefit from a friendly, reassuring, and patient tone. Avoid overly complex jargon. - Investors: Prefer concise, data-driven, and direct communication. Avoid effusiveness. Output Format: Return your evaluation as a JSON object with two keys: 1. "reasoning": A brief explanation (1-2 sentences) for your decision. 2. "answer": Either "Pass" or "Fail". Examples: -----Input 1: Client Persona: Luxury Buyer Generated Email: "Hey there! Got some truly awesome listings for you in the high-end district. Super views, totally posh. Wanna check 'em out ASAP?" Evaluation 1: { "reasoning": "The email uses excessive slang ('Hey there', 'awesome', 'totally posh', 'ASAP') and an overly casual tone, which is unsuitable for a Luxury Buyer persona.", "answer": "Fail" } -----Input 2: Client Persona: First-Time Homebuyer Generated Email: "Good morning! I've found a few properties that seem like a great fit for getting started in the market, keeping your budget in mind. They offer good value and are in nice, welcoming neighborhoods. Would you be interested in learning more or perhaps scheduling a visit?" Evaluation 2:
```

### Original PDF monospaced lines

```text
Your Task: Determine if the assistant-generated email to a client
uses a tone appropriate for the specified client persona.
```

```text
Definition of Pass/Fail:
- Fail: The email's tone, language, or level of formality is
  inconsistent with or unsuitable for the described client persona.
- Pass: The email's tone, language, and formality align well with
  the client persona's expectations.
```

```text
Client Personas Overview:
- Luxury Buyers: Expect polished, highly professional, and
  deferential language. Avoid slang or excessive casualness.
- First-Time Homebuyers: Benefit from a friendly, reassuring, and
  patient tone. Avoid overly complex jargon.
- Investors: Prefer concise, data-driven, and direct communication.
  Avoid effusiveness.
```

```text
Output Format:
Return your evaluation as a JSON object with two keys:
1. "reasoning": A brief explanation (1-2 sentences) for your
   decision.
2. "answer": Either "Pass" or "Fail".
```

```text
Input 1:
Client Persona: Luxury Buyer
Generated Email: "Hey there! Got some truly awesome listings for
you in the high-end district. Super views, totally posh. Wanna
check 'em out ASAP?"
```

```text
Evaluation 1:
{
  "reasoning": "The email uses excessive slang ('Hey there',
    'awesome', 'totally posh', 'ASAP') and an overly casual tone,
    which is unsuitable for a Luxury Buyer persona.",
  "answer": "Fail"
}
```

```text
Input 2:
Client Persona: First-Time Homebuyer
Generated Email: "Good morning! I've found a few properties that
seem like a great fit for getting started in the market, keeping
your budget in mind. They offer good value and are in nice,
welcoming neighborhoods. Would you be interested in learning more
or perhaps scheduling a visit?"
```

<!-- PDF_PAGE: 140 -->

# PDF p. 140

```
{ "reasoning": "The email adopts a friendly, reassuring tone ('great fit for getting started', 'nice, welcoming neighborhoods') suitable for a First-Time Homebuyer, and clearly offers next steps.", "answer": "Pass" } -----Now, evaluate the following: Client Persona: {{CLIENT_PERSONA_HERE}} Generated Email: {{GENERATED_EMAIL_HERE}} Your JSON Evaluation:
```

## Data Splits for Designing and Validating LLM-asJudge

Designing an LLM-as-judge closely resembles training a classifier, except the "training" happens through prompt engineering, not parameter tuning. Instead of learning from data via gradient descent, we manually select examples and write instructions that guide the model's behavior in context. T o ensure the resulting evaluator generalizes and doesn't overfit, we divide our labeled traces (from Chapters 3 and 4) into three disjoint sets: 8

## Training set

A pool of labeled examples we may draw from when constructing the prompt. These examples are candidates for few-shot demonstrations, typically clear-cut Pass and Fail cases that illustrate the boundaries of the failure mode. 9

## Development (dev) set

A separate, larger set of labeled traces used to refine the prompt. After each edit (changing instructions, rewording criteria, or swapping few-shot examples), we evaluate judge outputs on the dev set by comparing them to human labels. Dev set examples must never appear in the prompt itself. This ensures we can measure how well the judge generalizes beyond the training examples.

### Original PDF monospaced lines

```text
{
  "reasoning": "The email adopts a friendly, reassuring tone
    ('great fit for getting started', 'nice, welcoming
    neighborhoods') suitable for a First-Time Homebuyer, and
    clearly offers next steps.",
  "answer": "Pass"
}
```

```text
Client Persona: {{CLIENT_PERSONA_HERE}}
Generated Email: {{GENERATED_EMAIL_HERE}}
```

<!-- PDF_PAGE: 141 -->

# PDF p. 141

A held-out set we use only to compute the alignment of the LLM judge, after finalizing the LLM judge prompt. We never look at this set during judge prompt development. It gives us an unbiased estimate of the judge's real-world accuracy (metrics like true positive rate and true negative rate), which we later use to adjust estimated success rates in production traces ("Estimating True Success Rates with Imperfect Judges").

Reusing examples across splits (especially from dev or test in the prompt) causes data leakage and inflates accuracy estimates. 10 Unlike traditional supervised learning, we don't need large training sets. Incontext learning typically saturates after a small number of wellchosen examples. 11 As a result, we allocate more data to evaluation. A typical split might assign 10%-20% of labeled traces to the training set, and 40%-45% each to dev and test.

To reliably estimate judge performance, both dev and test sets include enough Pass and Fail examples (ideally 30-50 of each). These proportions may not reflect real-world prevalence, especially when failures are rare. This imbalance is acceptable and deliberate, as we explain in "Estimating True Success Rates with Imperfect Judges".

## Iterative Prompt Refinement for the LLM-as-Judge

After splitting labeled data into training, development, and test sets, we enter the core of judge construction: iteratively refining the prompt to align the LLM's decisions with expert labels. This process mirrors the tuning loop of a classifier, but instead of adjusting parameters, we revise prompt text and examples. The loop proceeds as follows:

1. Write a baseline prompt.

Start with an initial prompt using the components in "Writing LLMas-Judge Prompts", combining a task description with clear definitions and a structured output format, along with a few-shot example set drawn from the training set.

2. Evaluate on dev set.

Run the LLM-as-judge over all examples in the development set. Compare each judgment ( Pass or Fail ) to the human-provided ground truth.

<!-- PDF_PAGE: 142 -->

# PDF p. 142

## 3. Measure agreement.

Let P be the total number of dev examples labeled Pass , of which p were correctly judged Pass . Let F be the total number labeled Fail , of which f were correctly judged Fail . Then compute:

`TPR = p / P (true positive rate); TNR = f / F (true negative rate)`

We refer to a positive as a Pass, and a negative as a Fail.

## NOTE

Why do we use TPR and TNR instead of precision and recall? Our end goal is to estimate the true pass rate of the application. A judge can only misestimate that pass rate in two ways: (1) by missing real Passes, or (2) by passing real Fails. TPR and TNR capture these two error modes directly: TPR is the fraction of actual Passes the judge correctly calls Pass, and TNR is the fraction of actual Fails it correctly calls Fail. Precision and recall for each class are not wrong to compute, but they don't align as cleanly with this goal.

## 4. Inspect disagreements.

Review false passes (judge said Pass but human said Fail) and false fails (judge said Fail but human said Pass) to identify ambiguous criteria or missing edge cases.

## 5. Refine the prompt.

Based on dev set errors:

- Clarify task wording for Pass/Fail criteria.
- Swap in more illustrative few-shot examples from the training set.
- If the dev set has some failure modes that are not in the training set, add representative traces to the training set and consider using them in the prompt for the next round.

## 6. Repeat.

[Original PDF p. 142 — page-p0142 no Drive](https://drive.google.com/file/d/1LVQiCTS8xicDwY0RYf7iwFe_dnWLrMB_/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0142.png`

<!-- PDF_PAGE: 143 -->

# PDF p. 143

Reevaluate the revised prompt on the same dev set and recalculate
   metrics. Continue until performance stabilizes or improves
   acceptably.

When to Stop Refining
We stop when TPR and TNR reach satisfactory levels (e.g., >90%).
Thresholds depend on application needs, since missing a real failure
may be costlier than flagging a false one.12
While tools like DSPy (Khattab et al. 2024) can automate this loop by
optimizing prompts over a dev set, we recommend manual iteration
first. It builds intuition about both the failure mode and the judge's
behavior.13

If Alignment Stalls
If the judge continues to perform poorly (e.g., low TPR and TNR),
consider one of the following strategies. We can use a more capable
LLM: a larger or newer model may resolve subtle or context-sensitive
errors. We can also decompose the criterion, breaking a complex
failure mode into smaller, more atomic checks, each with its own
judge. Or you can improve your labeled data by adding more diverse,
high-quality examples to the training set, especially for edge cases.14


                                         NOTE
   The tools in this chapter are enough to calibrate a judge against human labels on
   your own. The hard parts are stack-specific: which traces to surface, what to do
   when distributions drift, and how to keep the judge stable through model upgrades.
   In our live course, teams bring their own logs and work through these issues with us
   and with peers shipping similar systems.




Estimating True Success Rates with Imperfect
Judges
After achieving consistent, high TPR and TNR on the dev set, we freeze
the LLM-as-judge prompt and run it on the test set. This gives us two
things. First, an estimated pass or success rate on the test set: the
fraction of examples the judge labels as Pass. Second, estimates of the

<!-- PDF_PAGE: 144 -->

# PDF p. 144

judge's TPR and TNR, computed by comparing its predictions to ground
truth human labels.


                                                  NOTE
   This section is more mathematical than earlier ones. We walk through it step by step
   and provide Python code to make it easy to apply, even without a background in
   statistics. Product managers can skip to the end of this section, or use the code
   directly.




But this only tells us how the judge behaves on the test split. In
practice, we want to estimate how often a failure mode appears in a
much larger (often unlabeled) dataset, such as new traces from a
production agent. The problem is that our judge is imperfect. If we run
it over thousands of new outputs and simply count the Pass
predictions, we get a biased estimate of the true pass rate, because
the judge occasionally misses failures or flags passes incorrectly.
This section shows how to:
 1. Use the judge's TPR and TNR to correct its raw predictions and
    estimate the true pass rate, that is, the fraction of examples a
    human would consider passing the evaluation criterion.
 2. Quantify the uncertainty around this estimate by constructing a
    95% confidence interval.15 If the lower bound is high, we can trust
    that the LLM agent is performing acceptably. If the interval is wide,
    we may need to improve the TPR and TNR of the judge.
We now present a procedure (Figure 5-2) to estimate the true pass or
success rate of an evaluation metric over new, unlabeled traces.16




    Figure 5-2. Workflow for estimating the true success rate with bias correction and confidence intervals

### Visual source notes

Four-stage estimator: measure judge TPR and TNR, observe k/m, correct for judge bias, then bootstrap a 95% confidence interval.

[Original PDF p. 144 — figure-p0144-01 no Drive](https://drive.google.com/file/d/1IFzsNJXpTShh9vAlmjSszAm7fzYVY_5P/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0144-01.png`

<!-- PDF_PAGE: 145 -->

# PDF p. 145

## Step 1: Measure Judge Accuracy

On our held-out test set, we compare judge predictions to human labels and compute TPR and TNR as defined in "Iterative Prompt Refinement for the LLM-as-Judge".

## Step 2: Observe Raw Success Rate

We run the judge on m new, unlabeled traces and let k be the number it labels Pass. The raw success rate is:

`p_obs = k / m`

## Step 3: Correct the Observed Success Rate

Because the judge is imperfect, p obs is biased. We adjust it to estimate the true success rate (Rogan and Gladen 1978):

`θ̂ = (p_obs + TNR − 1) / (TPR + TNR − 1) (clipped to [0, 1])`

Two edge cases can arise here, and they require different handling. First, if TPR + TNR - 1 is near zero (e.g., both around 50%), the correction blows up and the judge is no better than random chance; in this case, the correction is unreliable and should not be used. Second,

even with a good judge, numerical noise can push ˆ θ slightly below 0 or above 1; clipping the result to [0, 1] handles this case. The bootstrap code in "Python Code for Estimating Success Rates" uses a threshold of 0.05 for the denominator and clips the final estimate to [0, 1].

Table 5-4 summarizes how different TPR/TNR combinations affect the corrected estimate.

[Original PDF p. 145 — page-p0145 no Drive](https://drive.google.com/file/d/116d3MhFqNC7gc8_cxrsC3qlzkcMg-1zI/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0145.png`

<!-- PDF_PAGE: 146 -->

# PDF p. 146

Table 5-4. Effect of TPR and TNR on the corrected estimate

| TPR          | TNR          | Effect on corrected estimate                                                                            |
|--------------|--------------|---------------------------------------------------------------------------------------------------------|
| High (>0.85) | High (>0.85) | Accurate estimate with a tight confidence interval.                                                     |
| High (>0.85) | Low (<0.7)   | Estimate shifts downward (false positives inflate observed success count); confidence interval widens.  |
| Low (<0.7)   | High (>0.85) | Estimate shifts upward (false negatives inflate observed failure count); confidence interval widens.    |
| Low (<0.7)   | Low (<0.7)   | Estimate is unreliable; confidence interval is very wide. Improve the judge before drawing conclusions. |

## Step 4: Quantify Uncertainty with a Bootstrap

Our corrected estimate ˆ θ comes from a single test set, and if we happened to draw a different test set we would get a slightly different number. To measure how much this number could vary, we use a statistical technique called a bootstrap. The idea of a bootstrap is to repeatedly resample our existing test set (drawing examples with replacement, so the same example can appear multiple times in a resample) and recompute the estimate on each resampled set. The spread of those estimates tells us how confident we can be in the one we computed from the original data.

Concretely, each bootstrap iteration samples (with replacement) the full set of (human label, judge prediction) pairs, recomputes TPR and TNR on that sample, applies the correction to obtain a new ˆ θ *, and records it. After B iterations, the 2.5th and 97.5th percentiles of these { ˆ θ *} values form our 95% confidence interval.

All together, the following sidebar gives the full procedure for estimating the true success rate for an evaluation metric, along with a

<!-- PDF_PAGE: 147 -->

# PDF p. 147

95% confidence interval.

<!-- PDF_PAGE: 148 -->

# PDF p. 148

ESTIMATING SUCCESS RATES WITH LLM-AS-JUDGE
Here we use an LLM-as-judge to estimate the success rate for some
evaluation metric:
Inputs
         Test set of N examples {yi, ŷi} where yi ∈ {Pass, Fail} is the
         human label and ŷi is the judge prediction

         Unlabeled batch: m traces with k judged Pass

         Number of bootstraps B

Outputs

  Point estimate θ̂ and 95% confidence interval [L, U ] for true
  success rate

Procedure
    1. Judge accuracy on test set

             TPR = (Number of actual Pass traces correctly predicted
             as Pass) / (Total number of actual Pass traces)

             TNR = (Number of actual Fail traces correctly predicted
             as Fail) / (Total number of actual Fail traces)

    2. Raw observed success rate
                      k
             pobs =
                      m




    3. Correct judge bias

                   (pobs+TNR−1)
             θ̂ = (TPR+TNR−1)


             θ̂ = clip(θ̂, 0, 1)

    4. Bootstrap confidence interval
           – For b = 1 to B:

### Equations in linear notation

`p_obs = k / m`

`θ̂ = (p_obs + TNR − 1) / (TPR + TNR − 1)`

`θ̂ = clip(θ̂, 0, 1)`

`For b = 1 to B:`

[Original PDF p. 148 — page-p0148 no Drive](https://drive.google.com/file/d/13f0RseQmegHzZhuxjPiOhBRrugJ3nm3k/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0148.png`

<!-- PDF_PAGE: 149 -->

# PDF p. 149

– Draw a bootstrap sample of size N from the test set
                   (with replacement)

                 – Recompute TPR* and TNR* on that sample

                         (pobs+TNR*−1)
                 – θ̂*= (TPR*+TNR*−1)


                 – θ̂*= clip(θ*, 0, 1)

           – Sort all θ̂* values

           – L = 2.5th percentile

           – U = 97.5th percentile

           – Return θ̂, L, U




Python Code for Estimating Success Rates
Here we provide a Python code snippet that computes a point estimate
of the LLM agent's success rate θ̂, as well as a 95% confidence interval
for the true success rate:

  import numpy as np

  def estimate_success_rate(
      test_labels,
      test_preds,
      unlabeled_preds,
      B=20000
  ):
      """
      Args:
        test_labels: array-like of 0/1, human labels on test set
                     (1 = Pass).
        test_preds: array-like of 0/1, judge predictions on test set
                    (1 = Pass).
        unlabeled_preds: array-like of 0/1, judge predictions on
                         unlabeled data (1 = Pass).
        B: number of bootstrap iterations.

      Returns:

### Equations in linear notation

`θ̂* = (p_obs + TNR* − 1) / (TPR* + TNR* − 1)`

`θ̂* = clip(θ*, 0, 1)`

`Sort all θ̂* values`

### Original PDF monospaced lines

```text
def  estimate_success_rate    (
     test_labels  ,
     test_preds  ,
     unlabeled_preds   ,
     B=20000
):
     """
    Args:
      test_labels: array-like of 0/1, human labels on test set
                   (1 = Pass).
      test_preds: array-like of 0/1, judge predictions on test set
                  (1 = Pass).
      unlabeled_preds: array-like of 0/1, judge predictions on
                       unlabeled data (1 = Pass).
      B: number of bootstrap iterations.
```

[Original PDF p. 149 — page-p0149 no Drive](https://drive.google.com/file/d/1tY1ZvzTox3m4bubH_kY_li_Hh1kXFxEG/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0149.png`

<!-- PDF_PAGE: 150 -->

# PDF p. 150

```
theta_hat: point estimate of true success rate. L, U: lower and upper bounds of a 95% bootstrap CI. """ test_labels     = np.asarray(test_labels, dtype=int) test_preds      = np.asarray(test_preds, dtype=int) unlabeled_preds = np.asarray(unlabeled_preds, dtype=int) # Step 1: Judge accuracy on test set P = test_labels.sum() F = len(test_labels) - P TPR = ((test_labels == 1) & (test_preds == 1)).sum() / P TNR = ((test_labels == 0) & (test_preds == 0)).sum() / F # Step 2: Raw observed success rate p_obs = unlabeled_preds.sum() / len(unlabeled_preds) # Step 3: Correct estimate denom = TPR + TNR - 1 if denom < 0.05: raise ValueError ("Judge accuracy too low for correction") theta_hat = (p_obs + TNR - 1) / denom theta_hat = np.clip(theta_hat, 0, 1) # Step 4: Bootstrap CI N = len(test_labels) idx = np.arange(N) samples = [] for _ in range(B): boot_idx = np.random.choice(idx, size=N, replace= True ) lbl_boot = test_labels[boot_idx] pred_boot = test_preds[boot_idx] P_boot = lbl_boot.sum() F_boot = N - P_boot if P_boot == 0 or F_boot == 0: continue TPR_star = ( (lbl_boot == 1) & (pred_boot == 1) ).sum() / P_boot TNR_star = ( (lbl_boot == 0) & (pred_boot == 0) ).sum() / F_boot denom_star = TPR_star + TNR_star - 1 # Rogan-Gladen denominator if denom_star < 0.05: continue # denominator near zero makes the estimate unreliable theta_star = (p_obs + TNR_star - 1) / denom_star samples.append(np.clip(theta_star, 0, 1)) if not samples: raise RuntimeError ( "No valid bootstrap samples; check inputs" ) L, U = np.percentile(samples, [2.5, 97.5]) return theta_hat, L, U
```

### Original PDF monospaced lines

```text
      theta_hat: point estimate of true success rate.
      L, U: lower and upper bounds of a 95% bootstrap CI.
    """
     test_labels        = np .asarray ( test_labels  , dtype =int )
     test_preds         = np .asarray ( test_preds  , dtype =int )
     unlabeled_preds    = np .asarray ( unlabeled_preds   , dtype =int )
```

```text
# Step 1: Judge accuracy on test set
P =  test_labels  .sum ()
F =  len( test_labels  ) -  P
TPR  = (( test_labels   ==  1) & ( test_preds   ==  1)).sum ()  / P
TNR  = (( test_labels   ==  0) & ( test_preds   ==  0)).sum ()  / F
```

```text
# Step 2: Raw observed success rate
p_obs  =  unlabeled_preds   .sum()  / len (unlabeled_preds   )
```

```text
# Step 3: Correct estimate
denom  =  TPR +  TNR  - 1
if  denom  < 0.05 :
     raise  ValueError  ("Judge accuracy too low for correction"        )
theta_hat   = ( p_obs  + TNR  - 1 ) / denom
theta_hat   = np .clip (theta_hat  , 0,  1)
```

```text
     # Step 4: Bootstrap CI
     N =  len(test_labels   )
     idx  = np. arange (N)
     samples  =  []
     for  _ in  range (B):
          boot_idx  =  np.random  .choice (idx , size =N,  replace =True )
          lbl_boot  =  test_labels  [boot_idx  ]
          pred_boot   = test_preds  [boot_idx  ]
          P_boot  = lbl_boot  .sum ()
          F_boot  = N  - P_boot
          if P_boot   == 0  or F_boot   == 0:
              continue
          TPR_star  =  (
            (   lbl_boot  ==  1)  & (pred_boot   ==  1)
        )  .sum () /  P_boot
          TNR_star  =  (
            (   lbl_boot  ==  0)  & (pred_boot   ==  0)
        )  .sum () /  F_boot
          denom_star   = TPR_star   + TNR_star   -  1  # Rogan-Gladen denominator
          if denom_star   <  0.05 :
              continue    # denominator near zero makes the estimate unreliable
          theta_star   = (p_obs   + TNR_star   - 1)  / denom_star
          samples .append ( np.clip (theta_star  ,  0, 1))
```

```text
     if not  samples  :
          raise  RuntimeError  (
              "No valid bootstrap samples; check inputs"
        )
```

```text
L,  U = np .percentile  (samples  , [2.5 , 97.5 ])
return  theta_hat  ,  L, U
```

<!-- PDF_PAGE: 151 -->

# PDF p. 151

## NOTE

We have open sourced judgy , a small Python library (it only depends on numpy), that contains the preceding Python function.

To build intuition for how the success rate estimate varies with the LLM-as-judge's error rates, we present a small, illustrative thought experiment. These plots are not meant to model a real-world data collection process exactly, but to help readers reason about how success rate estimates are corrected and how judge imperfections impact uncertainty. For teaching purposes, we assume a fixed number of human-labeled examples (50 successes and 50 failures) and a "ground truth" success rate of 80% on a larger unlabeled set (note that in practice, this 80% number is unknown). In practice, our estimates of TPR and TNR are themselves empirical and become more reliable as we add more labeled data. To isolate the effects, we hold one error rate constant while varying the other. When the judge misses many real successes (left of Figure 5-3), the raw success rate (the lower series of dots) starts far below the true 80% and the uncertainty (shaded) is huge. As it learns to catch more successes (moving right), the raw rate rises toward 80% and the

interval narrows, while the corrected line stays fixed on 80%.

<!-- PDF_PAGE: 152 -->

# PDF p. 152

Figure 5-3. How the judge's true positive rate biases the raw pass rate, and how bias correction recovers the true 80%



### Visual source notes

With TNR fixed at 100%, raw observed success rises with TPR; corrected estimate stays near the true 80%, with greater uncertainty at low TPR.

[Original PDF p. 152 — figure-p0152-01 no Drive](https://drive.google.com/file/d/1wxzt26qoWdT7u_zdfOkSvngBbVoYWqiU/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0152-01.png`

<!-- PDF_PAGE: 153 -->

# PDF p. 153

| NOTE                                                                                                                                                              |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| These plots assume fixed TPR/TNR for illustration. In practice, these rates are estimated from our data and their reliability improves as we label more examples. |

When the judge classifies many real failures as successes (left of Figure 5-4), the raw success rate sits above the true 80% with a bit of uncertainty. As it improves at rejecting failures (moving right), the raw rate falls back to 80% and the interval shrinks.

<!-- PDF_PAGE: 154 -->

# PDF p. 154

Figure 5-4. How the judge's true negative rate biases the raw pass rate: the raw estimate sits above the true 80% while the judge still accepts real failures, and falls back toward it as the judge improves



### Visual source notes

With TPR fixed at 100%, low TNR makes the raw success rate look too high; the corrected estimate remains around 80%.

[Original PDF p. 154 — figure-p0154-01 no Drive](https://drive.google.com/file/d/10YVgKGrFs1ddH-HuQwLY7_FT1FD3D3_3/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0154-01.png`

<!-- PDF_PAGE: 155 -->

# PDF p. 155

## NOTE

LLM-as-judge alignment priorities include the following:

- The bias correction reliably removes bias in both extreme error modes.
- Judge errors mainly inflate uncertainty (wider confidence intervals), rather than shifting the corrected estimate.
- Improving TPR (the judge's ability to identify true successes) narrows the confidence interval the most.

Improving the TPR (the judge's ability to correctly identify true successes) tends to narrow the confidence interval for our estimated true success rate ( ˆ θ ) the most. When TNR = 1, the correction formula simplifies to ˆ θ = p obs TPR . If TPR is small (i.e., judge misses many successes), this division "boosts" the underestimated p obs by a correspondingly large factor. When TPR is small, even minor absolute variations in its bootstrapped estimate can lead to large relative changes in 1 TPR* , and thus to large fluctuations in the corrected ˆ θ *. This increased variance naturally results in a wider confidence interval, reflecting greater uncertainty.

<!-- PDF_PAGE: 156 -->

# PDF p. 156

## USING CONFIDENCE INTERVALS TO MAKE SHIPPING DECISIONS

Suppose your corrected success rate estimate is ˆ θ = 0.87, with a 95% confidence interval of [0.81, 0.93]. Your team has set a minimum acceptable success rate of 0.85 for this feature.

The point estimate (0.87) exceeds the threshold, but the lower bound of the interval (0.81) falls below it. In practice, you'd decide based on the cost of being wrong. If shipping a feature with an 81% success rate would cause serious user harm, the interval is too wide to ship confidently; you'd collect more test data or improve the judge to tighten the interval. If the feature is low-stakes and 81% is still acceptable, you might ship and monitor.

A narrow interval like [0.85, 0.89] gives you much more confidence in the decision, because even the worst case still meets the threshold. The width of the interval, not just the point estimate, determines whether you have enough evidence to act.

## Optional: Group-wise Metrics for Evaluating Multiple Outputs

LLM agents often generate multiple candidates per input, whether it's multiple completions, retrieved documents, or answer options. In these cases, we can use metrics that evaluate the quality of the group of outputs, not just each one in isolation.

One popular metric is Success@k (also called Pass@k in code generation). 17 Formally, Pass@k is the fraction of evaluation problems for which at least one of the top k outputs is correct (e.g., passes all unit tests) (Jain et al. 2025; Chen et al. 2021; Kulal et al. 2019). For example, if a code generator produces five candidate completions per problem, Pass@5 is the fraction of problems for which at least one candidate passes all the tests.

Precision@k measures how many of the top k outputs are correct. It's the fraction of relevant items in the top k. For example, if an LLM proposes 5 API calls and 3 are valid, Precision@5 = 0.6. This tells us how good the outputs near the top are.

<!-- PDF_PAGE: 157 -->

# PDF p. 157

Recall@k measures coverage: how many of the total relevant items are
found in the top k. If 3 out of 10 correct answers appear in the top 3
suggestions, Recall@3 = 0.3. High precision with low recall means the
system is right when it guesses, but misses a lot.
We can also move past binary judgments and measure how
semantically close the outputs are to the desired response. To do this,
we use embeddings (vector representations of text). We can compute
cosine similarity between the embedding of each candidate output and
a reference (like the input or an ideal answer). This gives a score that
reflects how well the meaning matches, even if the wording differs.
We may also care about diversity. Especially in generative settings,
similar outputs are undesirable. For example, a fashion recommender
avoids suggesting nearly identical outfits every day. One common
diversity metric is average pairwise semantic similarity.
Let O = {o1, …, oN } be the outputs, and ei the embedding for oi.
Define a set P of index pairs to compare. Then, where
cossim(u, v) = (u⋅v)/(∥u∥∥v∥):


                                      1
               AvgSimilarity =              ∑         cossim(ei, ej)
                                    |P |
                                           (i, j)∈P




A lower average similarity means higher diversity. But the choice of
which pairs (i, j) to include in P matters. Here's a simple
implementation in code:

  from sklearn.metrics.pairwise import cosine_similarity
  import numpy as np

  # Example: 5 embeddings, each 384-dim
  embeddings = np.random.rand(5, 384)

  # Pairwise similarity matrix
  sim_matrix = cosine_similarity(embeddings)

  # Average of unique pairs (exclude diagonal)
  triu_indices = np.triu_indices_from(sim_matrix, k=1)
  avg_similarity = sim_matrix[triu_indices].mean()

  print(f"Average pairwise similarity: {avg_similarity:.4f}")


For example, in a fashion stylist application, we might only care about
avoiding similarity between today's suggestion (oi) and those from the

### Equations in linear notation

`AvgSimilarity = (1 / |P|) ∑_{(i,j)∈P} cossim(e_i, e_j)`

### Original PDF monospaced lines

```text
from  sklearn.metrics.pairwise      import  cosine_similarity
import  numpy   as np
```

```text
# Example: 5 embeddings, each 384-dim
embeddings   =  np.random . rand( 5, 384 )
```

```text
# Pairwise similarity matrix
sim_matrix   =  cosine_similarity   (embeddings  )
```

```text
# Average of unique pairs (exclude diagonal)
triu_indices    = np. triu_indices_from   (sim_matrix  ,  k=1)
avg_similarity    = sim_matrix  [ triu_indices  ].mean ()
```

[Original PDF p. 157 — page-p0157 no Drive](https://drive.google.com/file/d/1XxopomjYqv9_34_1OXNosxIgVzNXRxeZ/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0157.png`

<!-- PDF_PAGE: 158 -->

# PDF p. 158

past week (oj where j indexes recent days). In that case, P would
include pairs (i, j) where j ranges over the past seven outputs. This
results in roughly seven comparisons per day, targeting short-term
repetition. Averaging over all pairs would dilute this focus and miss
near-duplicate suggestions.
In summary, when evaluating groups of outputs, use metrics like
Success@k, Precision@k, and Recall@k for correctness. Use semantic
similarity to capture relevance, and average pairwise similarity to
capture diversity. Define what matters for your task and choose
metrics accordingly.


Common Pitfalls
The most common mistake when implementing LLM-as-judge
evaluators is omitting examples from the prompt entirely. Without
concrete examples, the model lacks grounding in what constitutes a
failure for the task at hand. This often leads to vague or inconsistent
behavior, even when the task definition is otherwise clear.
A second pitfall is attempting to do too much in a single prompt. Some
teams try to evaluate multiple criteria at once (tone, content
correctness, next steps) in a single Pass/Fail decision. This introduces
ambiguity and makes it harder to diagnose errors. Breaking complex
metrics into narrower, more specific metrics and prompts yields better
alignment and more reliable judges.
Another common issue is skipping the alignment step altogether.
Teams often assume the LLM-as-judge will "just work" out of the box.
Sometimes that is true, especially for simple or broadly familiar
metrics like sentiment polarity (i.e., positive or negative). But many
evaluation metrics are domain-specific or tied to the unique "vibe" of a
product. Examples include tone alignment for luxury clients,
completeness of a listing summary, and justification of a tool call.
These require effort to align. Judges don't come pretrained on a
product's values, so we have to teach them. Prompt refinement and
human-labeled validation are essential to ensure our evaluators
actually reflect what matters in our agents. Aligning a judge (by
refining prompts and validating its agreement with human labels) is an
investment that pays off enormously. An aligned judge can replace

<!-- PDF_PAGE: 159 -->

# PDF p. 159

expensive human evaluation across thousands of traces, making
agent-wide monitoring feasible.
A related pitfall is data leakage between the judge prompt and the
evaluation set. Data leakage happens when teams include traces as
few-shot examples in the judge prompt and also use those same traces
in the evaluation set to measure alignment. The metrics become
contaminated: TPR and TNR may appear high, not because the judge is
generalizing well, but because it has seen the specific examples
before. Any trace used in the prompt must be excluded from the
evaluation set.
Moreover, even after alignment, many teams fail to revisit the process.
Production data can drift. New failure modes may emerge, LLM
updates may shift behavior (L. Chen et al. 2024), and evaluation
metrics may evolve (Shankar et al. 2024d). We recommend rerunning
the alignment process regularly (e.g., weekly): continue labeling a
handful of traces, recomputing TPR and TNR, and checking whether
confidence intervals remain acceptably tight. If not, realign the judge.
This is not a one-off task. It's part of the ongoing lifecycle of LLM-
powered applications, much like monitoring in MLOps (Sculley 2015;
Shankar et al. 2024c). When observing new failure modes in
production, we can add examples of them to all three splits (training,
dev, and test).
One more subtlety: LLM-as-judge evaluators are themselves stochastic.
Running the same judge on the same trace twice can produce different
labels, especially at higher temperature settings. To check for this, run
your judge three to five times on the same trace with temperature > 0
and see whether the reasoning varies while the final label stays stable.
If the label flips across runs, the judge is uncertain about the trace, and
the criterion's definition in the rubric may need more detail or more
examples to remove the ambiguity.


Putting It Together
At the end of this chapter, you should have automated evaluators that
can score traces without human review. The practical workflow is:

 1. For each failure mode from your taxonomy, define a metric that
    can be computed automatically.

<!-- PDF_PAGE: 160 -->

# PDF p. 160

2. Use code-based checks where the criterion is precise enough (e.g., SQL AST matching, regex for required fields).
3. Use LLM-as-judge evaluators for criteria that require judgment (e.g., tone, completeness, relevance).
4. Validate every judge against human-labeled ground truth using TPR/TNR on a held-out test set.
5. Use the Rogan-Gladen correction to estimate the true success rate, and bootstrap confidence intervals to quantify your uncertainty.

Automated evaluators need ongoing maintenance. 18 Production data drifts, failure modes evolve, and model updates can shift judge behavior. Rerun the alignment process regularly by labeling fresh traces and recomputing TPR/TNR.

The next three chapters apply these evaluators to specific application types: multi-turn conversations (Chapter 6), retrieval (Chapter 7), and tool use (Chapter 8).

1 The LLM Evaluation Guidebook is a nice online resource for automated evaluators and corresponding Jupyter notebooks (Fourrier 2024).

2 T eams can rush to build evals for preferences that they never specified in the prompt (like concise responses or a specific structure). A better approach is to first include such instructions and only create an evaluator if the LLM still fails to follow them.

3 Another large class of things to "just fix" when doing evals is tool specification errors, where the fix is glaringly obvious. Suppose the customer wants to reschedule an appointment but no proper tool is exposed to the LLM for rescheduling, only for scheduling. The fix might be as simple as adding a rescheduling tool.

4 We detail methods for automating such nuanced judgments, including the use of other LLMs as evaluators, in "Implementing Metrics (How to Measure)".

5 Restricting evaluation tasks to be binary helps us make alignment more tractable, especially because we are not fine-tuning the LLM judges.

6 While we primarily focus on binary (Pass/Fail) judgments for clarity and alignment, if using finer-grained scales (e.g., 1-3 severity), include examples for every point on the scale.

7 We pick a failure mode and examples that are easy to interpret for readers, but in practice, your criteria might be more complex and your few-shot examples might be "borderline" or difficult cases to evaluate.

8 A common question arises here: How do we get from the initial traces used for error analysis (Chapter 3) or collaborative rubric design (Chapter 4) to the larger dataset needed for the train, dev, and test splits? We recommend that a single, trusted domain

<!-- PDF_PAGE: 161 -->

# PDF p. 161

9

- expert define the failure modes, finalize the rubric, and label the full set of traces (e.g., 100-200) required for robust splits. This is the most efficient path, as IAA does not have to be measured. But if a single expert is not feasible (e.g., large teams, highly subjective criteria), start with a smaller collaborative set (e.g., 20-50) to refine the rubric until agreement is high, then have one person apply it to label the additional traces needed for the full dataset. The following sections assume you now have a "gold-standard" labeled dataset ready to be split for building and validating your LLM-as-judge.
- Few-shot demonstrations are concrete examples embedded in the prompt to guide the model's reasoning.
- 10 A common mistake is inadvertently including evaluation cases as few-shot examples in the prompt. This leaks information and undermines the validity of reported metrics. Many people incorrectly describe their evaluation: they either don't use a held-out set at all, or they report accuracy on the development set as if it reflects the judge's true performance. This leads to highly inflated and misleading estimates of success rates.
- 11 Studies suggest that LLM performance often plateaus after one to eight examples (Min et al. 2022). More examples can even degrade accuracy or exceed context length limits.
- 12 This pragmatic approach of setting TPR/TNR targets is often more actionable than optimizing a single combined metric like an F1 score, though the latter can be considered if relative costs are well defined.
- 13 Another reason to manually iterate on LLM-as-judge prompts is to be able to change labels. Sometimes we might rethink our failure definition and decide a failing trace should actually pass, and vice versa.
- 14 Make sure you trust your labels. A common mistake companies make is to outsource labeling to people (or even LLMs) who do not have any context on the application.
- 15 A confidence interval is a range that expresses our uncertainty about a number. In this case, the true success rate of our LLM agent means that if we repeated this whole evaluation process many times, 95% of the resulting intervals would contain the actual success rate.
- 16 This is the foundation for building trust in the judge's outputs. Without this trust, others will struggle to trust your product or your work. Many LLM-as-judge guides imply that prompt tuning alone is sufficient. Don't fall into that trap.
- 17 Success@k is pronounced "success at k."
- 18 T o further optimize the human annotation effort involved in validating and aligning evaluators, some recent research explores methods for intelligently selecting which data points to label (Gligorić et al. 2024).

## [OceanofPDF.com](https://oceanofpdf.com/)
