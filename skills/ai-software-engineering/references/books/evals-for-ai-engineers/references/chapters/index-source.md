# Index

<!-- PDF_PAGE: 337 -->

# PDF p. 337

## Index

## A

absolute evaluation

- definition of, LLMs and Evaluation Basics
- reference-based versus reference-free, Absolute Evaluation, Defining the Right Metrics (What to Measure)

accuracy estimates, Data Splits for Designing and Validating LLM-as-Judge

accuracy optimization

- changing how agents work, Medium Effort: Changing How the Agent Works
- model-level changes, High Effort: Model-Level Changes
- prompt refinement, Low Effort: Prompt Refinement

active learning, Uncertainty Sampling

adversarial evaluation, Adversarial and Security Evaluation

agency, The Spectrum of Agency

agent loops, Agent Loops

agentic RAG, Overview

agentic systems, Error Analysis

<!-- PDF_PAGE: 338 -->

# PDF p. 338

- agents, definition of, T ools and Agents
- AI coding assistants, The Gulf of Generalization (Between the Data and the LLM Agent), Using AI Coding Assistants

Air Canada example, Introduction alignment sessions

- datasets and documentation, Save Everything
- escalation, Escalation
- preparing for, Preparing for the Session
- purpose of, Facilitating Alignment Sessions
- rubric improvement, Techniques for Improving the Rubric
- running, Running the Session
- things to avoid, What to Avoid

ambiguity, Tools and Agents Analyze phase

- about, Analyze, Error Analysis
- collaborative evaluation, Collaborative Evaluation Practices-Putting It T ogether
- end results of, Putting It T ogether
- error analysis, Error Analysis-Putting It T ogether
- Analyze-Measure-Improve lifecycle
- applying, Putting It T ogether

<!-- PDF_PAGE: 339 -->

# PDF p. 339

- benefits of, What This Book Covers
- bridging the gulfs with, The LLM Evaluation Lifecycle: Bridging the Gulfs with EvaluationImprove
- overview of, Closing: The Lifecycle Continues
- anchoring failures, Conversational Coherence and Memory

answer correctness, Common Pitfalls

- application stage, Application
- application-centric evaluation, What This Book Doesn't Cover

argument generation, Stage 2: Argument Generation Arize Phoenix, Observability, The Case for Custom Review Interfaces assistant role, Components of LLM Agents automated evaluators (see also evaluation)

- common pitfalls, Common Pitfalls
- data splits for design and validation, Data Splits for Designing and Validating LLM-as-Judge
- estimating true success rates, Estimating True Success Rates with Imperfect Judges-Python Code for Estimating Success Rates
- group-wise metrics for multiple outputs, Optional: Group-wise Metrics for Evaluating Multiple Outputs

<!-- PDF_PAGE: 340 -->

# PDF p. 340

- how to measure, Implementing Metrics (How to Measure)
- implementing, Implementing Automated Evaluators
- iterative prompt refinement for, Iterative Prompt Refinement for the LLM-as-Judge-If Alignment Stalls
- for multi-turn conversations, Automated Evaluation of Multi-Turn Traces
- prompts for, Writing LLM-as-Judge Prompts-Data Splits for Designing and Validating LLM-as-Judge
- Python code for success rates, Python Code for Estimating Success Rates-Optional: Group-wise Metrics for Evaluating Multiple Outputs
- running in production, Running Automated Evaluators in Production
- using without manual evaluation, Common Pitfalls
- what to measure, Defining the Right Metrics (What to Measure)-Implementing Metrics (How to Measure)
- workflow for, Putting It T ogether
- autonomy, Components of LLM Agents, Tools and Agents, The Spectrum of Agency
- axial coding, Open Coding: Reading and Labeling Traces, Axial Coding: Structuring Failure Modes

batching, Batching

<!-- PDF_PAGE: 341 -->

# PDF p. 341

- benchmarks, Post-training, Comparative Evaluation, Writing LLM-as-Judge Prompts
- benevolent dictator model, When a Single Expert Is Enough

bias, Writing LLM-as-Judge Prompts bimodal metrics, Beyond Clustering

- binary pass/fail judgements
- assigning to each trace, Open Coding: Reading and Labeling Traces
- benefits of, Common Pitfalls
- confidence scores and, Approach 1: Logprobs for classification tasks
- for feedback collection, Essential Interface Elements, Case Study: EvalGen
- LLM judges and, Defining the Right Metrics (What to Measure), Writing LLM-as-Judge Prompts
- model cascades and, Model Cascades
- percent agreement and, Cohen's Kappa: Adjusting for Chance
- recommendations for, Ordinal ratings, Filtering Synthetic Questions
- relevance and, Precision@k and Recall@k
- BM25 algorithm, Retrieval, Retrieval Fundamentals, Overview
- bootstrap confidence intervals, Putting It T ogether

<!-- PDF_PAGE: 342 -->

# PDF p. 342

C

- box plots, Beyond Clustering Braintrust, The Case for Custom Review Interfaces brittleness scores, Perturbation T esting

caching, Make Prompts Cache-Friendly calibration (see verbalized confidence calibrations) cascades, Model Cascades-Tuning the cascade threshold case studies (see also examples)

- DocWrangler interface, Case Study: DocWrangler for Prompt Refinement
- EvalGen interface, Case Study: EvalGen

chain-of-thought (CoT) prompting, Low Effort: Prompt Refinement

ChainForge, Case Study: EvalGen

challenges, of evaluation, Preface, Introduction,

Evaluation in Applications, Why LLM Agent Evaluation Is

Challenging (see also common pitfalls)

chapter overviews, How This Book Is Organized chunks

- contextual augmentation, Other Chunking Approaches
- evaluating and optimizing chunking strategies, Evaluating and Optimizing Chunking Strategies

<!-- PDF_PAGE: 343 -->

# PDF p. 343

- finding largest size for reliable output, Long Documents
- semantic or structural chunking, Other Chunking Approaches
- synthetically generating query-answer pairs, Synthetically Generating Query-Answer Pairs
- tuning chunk size and overlap, Tuning Chunk Size and Overlap
- variables introduced by, Common Pitfalls

CI/CD (see continuous integration and deployment) classification tasks, Model Cascades clustering, Clustering, EDA and Clustering to Surface Hypotheses, Common Pitfalls code generation assistants, The Gulf of Generalization (Between the Data and the LLM Agent), Using AI Coding Assistants code-based evaluators, Implementing Metrics (How to Measure) coding, open and axial, Open Coding: Reading and Labeling Traces, Axial Coding: Structuring Failure Modes, Case Study: DocWrangler for Prompt Refinement Cohen's Kappa, Cohen's Kappa: Adjusting for ChanceMissing data coherence failures, Conversational Coherence and Memory-Conversational Coherence and Memory ColBERT model, Overview

<!-- PDF_PAGE: 344 -->

# PDF p. 344

- collaborative evaluation
- alignment sessions, Facilitating Alignment Sessions
- common pitfalls, Common Pitfalls
- defined, Collaborative Evaluation Practices
- end results of, Putting It T ogether
- inter-annotator agreement (IAA), Measuring InterAnnotator Agreement-Missing data
- interfaces for, Case Study: EvalGen
- versus single experts, When a Single Expert Is Enough
- workflow for, A Collaborative Annotation Workflow-A Collaborative Annotation Workflow
- column-prune agent, Why Evaluate Each Stage Separately

common pitfalls

- automated evaluators, Common Pitfalls
- collaborative evaluation, Common Pitfalls
- continuous integration (CI), Common Mistakes with CI
- continuous integration and deployment, Common Pitfalls
- data analysis for traces, Common Pitfalls
- error analysis, Common Pitfalls
- human review interfaces, Common Pitfalls

<!-- PDF_PAGE: 345 -->

# PDF p. 345

- multi-turn conversations, Common Pitfalls
- retrieval-augmented generation (RAG), Common Pitfalls
- tool use evaluation, Common Pitfalls

comparative evaluation, LLMs and Evaluation Basics, Comparative Evaluation component-level evaluations, Traceability components, evaluating individual, Traceability comprehension, The Gulf of Comprehension (Between the Developer and Data) confidence intervals, Estimating True Success Rates with Imperfect Judges-Python Code for Estimating Success Rates confidence scores, Model Cascades, Approach 1: Logprobs for classification tasks confidence, estimating, Model Cascades confirmatory analysis, EDA and Clustering to Surface Hypotheses confounders, controlling for, Common Pitfalls constant output tasks, Long Documents context swapping, Evaluating Generation Quality context truncation, Conversational Coherence and Memory context windows, Normalized Discounted Cumulative Gain (NDCG@k), Long Documents

<!-- PDF_PAGE: 346 -->

# PDF p. 346

- continuous integration and deployment (CI/CD)
- applying to LLM agents, Putting It T ogether
- building safety nets against regression, CI: Building a Safety Net Against Regressions-Revisiting Prompts When Models Improve
- challenges of, for LLM agents, Continuous Integration and Deployment for LLM Agents
- CI flywheel, The Continuous Improvement Flywheel
- common pitfalls, Common Pitfalls
- key concepts for LLM agents, Continuous Integration and Deployment for LLM Agents
- key differences from traditional ML, Continuous Integration and Deployment for LLM Agents
- online monitoring and, CD and Online MonitoringJudge Drift
- pipeline for LLM agents, Continuous Integration and Deployment for LLM Agents

conversation length

- failures correlating with, Common Pitfalls
- stratifying by, Stratifying by Conversation Length
- conversational coherence, Conversational Coherence and Memory
- conversations, Conversations
- cost optimization
- batching, Batching

<!-- PDF_PAGE: 347 -->

# PDF p. 347

## D

- caching, Make Prompts Cache-Friendly
- distillation, Distillation
- model cascades, Model Cascades-Tuning the cascade threshold
- model size matched to task complexity, Match Model Size to Task Complexity
- routing, Routing
- token usage, Cut T oken Usage

CoT (chain-of-thought) prompting, Low Effort: Prompt Refinement

counting, incorrect, Images

course work, Common Pitfalls, Next Steps

criteria drift, Case Study: EvalGen

CSV format, The Case for Custom Review Interfaces

custom review interfaces, The Case for Custom Review Interfaces-Features That Improve Review Speed and Quality, A Simple Custom UI-An Advanced Review Interface, Common Pitfalls

- customer support chatbots, The Gulf of Generalization (Between the Data and the LLM Agent)

## data

- data analysis for traces, Data Analysis for TracesPutting It T ogether

<!-- PDF_PAGE: 348 -->

# PDF p. 348

- data analysis versus error analysis, Putting It Together
- data leakage, Data Splits for Designing and Validating LLM-as-Judge, Common Mistakes with CI
- data splits, Data Splits for Designing and Validating LLM-as-Judge
- handling complex input data, Handling Complex Input Data-PDF Documents
- missing data, Missing data
- overfitting to synthetic evaluation data, Common Pitfalls

datasets

- and documentation for alignment sessions, Save Everything
- creating starting datasets of traces, Creating a Starting Dataset of Traces-Generating Tuples and Queries
- golden datasets, Continuous Integration and Deployment for LLM Agents-Putting It Together, Integrating Human Review into Engineering Workflows
- DCG@k, Normalized Discounted Cumulative Gain (NDCG@k)
- details, ignoring, Stage 4: Output Handling
- development (dev) sets, Data Splits for Designing and Validating LLM-as-Judge

<!-- PDF_PAGE: 349 -->

# PDF p. 349

E

dimensions, defining, Defining Dimensions

direct preference optimization (DPO), Post-training, High Effort: Model-Level Changes

distillation, Distillation

diversity, Optional: Group-wise Metrics for Evaluating Multiple Outputs

document chunks (see chunks)

document-level outputs, Case Study: DocWrangler for Prompt Refinement

documents

- handling long, Long Documents
- PDF documents, PDF Documents

DocWrangler interface (for prompt refinement), Case Study: DocWrangler for Prompt Refinement domain experts, When a Single Expert Is Enough DoorDash example, Medium Effort: Changing How the

Agent Works

DPO (see direct preference optimization)

EDA (exploratory data analysis), EDA and Clustering to Surface Hypotheses-Beyond Clustering email processing example, The Gulf of Comprehension (Between the Developer and Data)

email summarizer example, Components of LLM Agents

<!-- PDF_PAGE: 350 -->

# PDF p. 350

- embedding-based retrieval, Retrieval, Retrieval Fundamentals, Optional: Group-wise Metrics for Evaluating Multiple Outputs, Semantic Search to Find Related Traces

end-to-end evaluations, Traceability

- error analysis (see also traces)
- about, Error Analysis-Error Analysis
- common pitfalls, Common Pitfalls
- creating a starting dataset of traces, Creating a Starting Dataset of Traces-Generating Tuples and Queries
- versus data analysis, Putting It T ogether
- as exploratory data analysis, EDA and Clustering to Surface Hypotheses
- human review and, Collaborative Evaluation Practices
- iteration and refinement, Iteration and Refinement
- labeling traces with structured failure modes, Labeling Traces with Structured Failure Modes
- reading and labeling traces, Open Coding: Reading and Labeling Traces-Open Coding: Reading and Labeling Traces
- structuring failure modes, Axial Coding: Structuring Failure Modes
- terminology used in, Establishing T erminology

<!-- PDF_PAGE: 351 -->

# PDF p. 351

EvalGen interface (for human evaluation of LLM outputs), Case Study: EvalGen

- evaluation (see also automated evaluators)
- adversarial and security evaluation, Adversarial and Security Evaluation
- Analyze-Measure-Improve lifecycle, The LLM Evaluation Lifecycle: Bridging the Gulfs with Evaluation-Putting It T ogether
- application-centric, What This Book Doesn't Cover
- challenges of, Preface, Introduction, Evaluation in Applications, Why LLM Agent Evaluation Is Challenging
- definition of, What Is Evaluation?
- developing robust processes for, Error Analysis
- evaluating and optimizing chunking strategies, Evaluating and Optimizing Chunking StrategiesOther Chunking Approaches
- evaluating tool calls, Evaluating T ool Calls-Why Evaluate Each Stage Separately
- of generation quality in RAG, Evaluating Generation Quality
- of individual agent components, Traceability
- integration of, What Is Evaluation?
- memory evaluation, Conversational Coherence and Memory
- modes of, LLMs and Evaluation Basics

<!-- PDF_PAGE: 352 -->

# PDF p. 352

- of multi-turn conversations, Practical Strategies for Multi-Turn Evaluation-Stratifying by Conversation Length, Common Pitfalls
- next steps, Next Steps
- online monitoring/evaluation, CD and Online Monitoring-Judge Drift
- overrelying on evaluator disagreement, Common Pitfalls
- pre- and post-launch, Introduction
- roles of, Evaluation Throughout the Lifecycle of an LLM
- setups for, Evaluation Setups-Comparative Evaluation
- stage-by-stage evaluation, Why Evaluate Each Stage Separately
- Three Gulfs model, The Three Gulfs of LLM Application Development-Why LLM Agent Evaluation Is Challenging
- at turn level, T urn Level
- workflow for RAG, Putting It T ogether
- examples
- Air Canada chatbot malfunction, Introduction
- code generation assistants, The Gulf of Generalization (Between the Data and the LLM Agent)

<!-- PDF_PAGE: 353 -->

# PDF p. 353

- customer support chatbots, The Gulf of Generalization (Between the Data and the LLM Agent)
- DocWrangler case study, Case Study: DocWrangler for Prompt Refinement
- DoorDash, Medium Effort: Changing How the Agent Works
- email processing, The Gulf of Comprehension (Between the Developer and Data)
- email summarizer, Components of LLM Agents
- EvalGen case study, Case Study: EvalGen
- human review interface, Example Walkthrough: Reviewing Real Estate Assistant Emails
- real estate assistant, Error Analysis, Defining the Right Metrics (What to Measure), What Are Tools and Why Do LLMs Use Them?, CI: Building a Safety Net Against Regressions, The Case for Custom Review Interfaces, Medium Effort: Changing How the Agent Works, Match Model Size to Task Complexity
- Uber, Why Evaluate Each Stage Separately
- executability checks, Defining the Right Metrics (What to Measure)
- execution success, Why Evaluate Each Stage Separately exploratory data analysis (EDA), EDA and Clustering to Surface Hypotheses-Beyond Clustering

<!-- PDF_PAGE: 354 -->

# PDF p. 354

## F1 score, Continuous Integration and Deployment for LLM Agents

## failure modes

- building taxonomy of, Creating a Starting Dataset of Traces, Putting It T ogether
- clusters and, EDA and Clustering to Surface Hypotheses
- dedicated evaluators for, Implementing Metrics (How to Measure)
- defining the right metrics, Defining the Right Metrics (What to Measure)-Implementing Metrics (How to Measure)
- hard-to-detect, High Effort: Model-Level Changes
- initial frequency count, Putting It T ogether
- isolating failures in multi-turn conversations, Isolating Failures
- labeling traces with structured failure modes, Labeling Traces with Structured Failure Modes
- missing subtle, Common Pitfalls
- multi-turn versus single-turn, Common Pitfalls
- structuring, Axial Coding: Structuring Failure Modes failure-driven sampling, Failure-Driven Sampling faithfulness, Evaluating Generation Quality

<!-- PDF_PAGE: 355 -->

# PDF p. 355

- false passes and false fails (see TPR/TNR)
- feedback collection, Essential Interface Elements, Integrating Human Review into Engineering Workflows

few-shot examples

- data leakage and, Common Pitfalls, Common Mistakes with CI
- data split and, Data Splits for Designing and Validating LLM-as-Judge
- definition of term, What Is Evaluation?
- filtering synthetic questions, Filtering Synthetic Questions
- LLM-as-judge prompts, Writing LLM-as-Judge Prompts-Data Splits for Designing and Validating LLM-as-Judge
- prompt refinement and, Iterative Prompt Refinement for the LLM-as-Judge-Iterative Prompt Refinement for the LLM-as-Judge, Low Effort: Prompt Refinement
- revalidation and, Judge Drift
- fine-tuning, High Effort: Model-Level Changes
- first state/first failure, From T races to Systemic Patterns
- first-pass retrieval, Overview
- fixed-size chunking, Evaluating and Optimizing Chunking Strategies
- flaky tests, CI: Building a Safety Net Against Regressions
- Fleiss' Kappa, More than two annotators

<!-- PDF_PAGE: 356 -->

# PDF p. 356

freedom, Tools and Agents
future concerns, Next Steps
## G
generalization, The Gulf of Generalization (Between the
Data and the LLM Agent), Putting It Together
golden datasets, Continuous Integration and
Deployment for LLM Agents-Putting It Together,
Integrating Human Review into Engineering Workflows
graded relevance, Normalized Discounted Cumulative
Gain (NDCG@k)
Gradio, The Case for Custom Review Interfaces
grid search, Tuning Chunk Size and Overlap
ground truth, Absolute Evaluation
grounding, Common Pitfalls
guardrails, Guardrails, Medium Effort: Changing How the
Agent Works
Gulf of Comprehension, The Gulf of Comprehension
(Between the Developer and Data), Putting It Together
Gulf of Generalization, The Gulf of Generalization
(Between the Data and the LLM Agent), Putting It
Together
Gulf of Specification, The Gulf of Specification (Between
the Developer and the LLM Agent), Putting It Together

[Original PDF p. 356 — page-p0356 no Drive](https://drive.google.com/file/d/1glt5dTVK5qp_9FEi1YeBh5xo_0KTfyf-/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/page-p0356.png`

<!-- PDF_PAGE: 357 -->

# PDF p. 357

## hallucinations

- Air Canada incident, Introduction
- of objects or details not actually present, Images
- RAG evaluation, Evaluating Generation Quality
- reading and labeling traces, Open Coding: Reading and Labeling Traces, Common Pitfalls
- real estate assistant example, Axial Coding: Structuring Failure Modes

held-out sets (see test sets)

Helicone, The Case for Custom Review Interfaces

high-agency, The Spectrum of Agency

histograms, Beyond Clustering

hit rate@k, Mean Reciprocal Rank

hotkeys, Features That Improve Review Speed and Quality

hotspots, investigating, Investigating Hotspots

human review

- common pitfalls, Common Pitfalls
- custom review interfaces, The Case for Custom Review Interfaces-Features That Improve Review Speed and Quality, A Simple Custom UI-An Advanced Review Interface, Common Pitfalls

<!-- PDF_PAGE: 358 -->

# PDF p. 358

- DocWrangler case study, Case Study: DocWrangler for Prompt Refinement
- in error analysis, Collaborative Evaluation Practices
- essential nature of, Putting It T ogether
- hard-to-detect failure modes, High Effort: ModelLevel Changes
- integrating into engineering workflows, Integrating Human Review into Engineering Workflows
- interfaces for, Interfaces for Human Review
- measuring agreement with, Missing data
- navigating trace groups and discovering patterns, Navigating Trace Groups and Discovering Patterns
- real estate assistant walkthrough, Example Walkthrough: Reviewing Real Estate Assistant Emails
- selecting traces for, Selecting Traces for Human Review
- hybrid search/retrieval, Retrieval Fundamentals, Overview

hypotheses

- versus conclusions, Common Pitfalls
- confirming, From Clusters to Confirmed Hypotheses
- generating, Clustering

<!-- PDF_PAGE: 359 -->

# PDF p. 359

I

IAA (see inter-annotator agreement)

Ideal DCG (IDCG@k), Normalized Discounted Cumulative Gain (NDCG@k)

## images

- evaluating image generation, Images
- vision-language models and, Images

## Improve phase

- about, Improve
- accuracy optimization, Accuracy Optimization-High Effort: Model-Level Changes
- continuous integration and deployment (CI/CD), Continuous Integration and Deployment for LLM Agents-Putting It T ogether
- cost optimization, Cost Optimization-Routing
- data analysis for traces, Data Analysis for TracesPutting It T ogether
- human review, Interfaces for Human Review-Putting It T ogether

improvement strategies, selecting, Choosing an Improvement Strategy

incorrect values, Stage 2: Argument Generation indirect injections, Adversarial and Security Evaluation individual components, evaluating, Traceability

<!-- PDF_PAGE: 360 -->

# PDF p. 360

J

input data, handling complex, Handling Complex Input Data-PDF Documents instruction drift, Conversational Coherence and Memory intent agent, Why Evaluate Each Stage Separately intent classifiers, Revisiting Prompts When Models Improve

inter-annotator agreement (IAA)

- Cohen's Kappa, Cohen's Kappa: Adjusting for Chance
- Kappa scores interpretation, Interpreting Kappa Scores
- missing data, Missing data
- with more than two annotators, More than two annotators
- ordinal ratings, Ordinal ratings
- percent agreement, Percent Agreement: Simple but Misleading
- Python implementation of Cohen's Kappa, Python Implementation

intrinsic evaluation, Pretraining

JSON schema, Tools and Agents, Guardrails, Approach 2: Verbalized confidence for open-ended tasks (use with caution) judge drift, Judge Drift

<!-- PDF_PAGE: 361 -->

# PDF p. 361

## K

L

judges (see LLM-as-judge evaluators)

Kahneman-Tversky optimization (KTO), High Effort: Model-Level Changes

kappa (see Cohen's Kappa)

keyboard shortcuts, Features That Improve Review Speed and Quality

keyword search, Overview

keyword-based retrieval, Retrieval, Search and Similarity Tools

Krippendorff's Alpha, Missing data

KTO (Kahneman-Tversky optimization), High Effort: Model-Level Changes

KV cache, Make Prompts Cache-Friendly

- Langfuse, The Case for Custom Review Interfaces LangSmith, Observability latency - batching and, Batching - cascade threshold and, Tuning the cascade threshold - due to accuracy optimization, Medium Effort:
- Changing How the Agent Works

<!-- PDF_PAGE: 362 -->

# PDF p. 362

- in exploratory data analysis, Beyond Clustering
- reducing with cache-friendly prompts, Make Prompts Cache-Friendly
- review interfaces and, An Advanced Review Interface
- routing and, Routing
- when using LLM-as-judges for guardrails, Guardrails

leaderboards, Comparative Evaluation Likert scales, Common Pitfalls LiteLLM library, Components of LLM Agents live course, Common Pitfalls, Next Steps

- LLM agents
- applying CI/CD to, Putting It T ogether
- building blocks for, Putting It T ogether
- changing how agents work, Medium Effort: Changing How the Agent Works
- components of, Components of LLM Agents-Agent Loops
- definition of, Components of LLM Agents
- improving, Improving LLM Agents-Choosing an Improvement Strategy
- interacting with programmatically, Components of LLM Agents

<!-- PDF_PAGE: 363 -->

# PDF p. 363

- key differences from traditional ML, Continuous Integration and Deployment for LLM Agents
- lifecycle of an LLM, Evaluation Throughout the Lifecycle of an LLM
- versus LLM applications, Introduction
- model-level interventions, High Effort: Model-Level Changes
- pace of change, A Note on the Pace of Change
- rapid adoption of, Preface, Introduction
- Three Gulfs model, The Three Gulfs of LLM Application Development-Why LLM Agent Evaluation Is Challenging
- tool use and complex agents, Evaluating Tool Use and Complex Agents-Putting It Together
- LLM-as-judge evaluators
- agreement with ground truth, Missing data
- calibrating, Integrating Human Review into Engineering Workflows
- characteristics of, Running Automated Evaluators in Production
- data splits for design and validation, Data Splits for Designing and Validating LLM-as-Judge
- estimating true success rates, Estimating True Success Rates with Imperfect Judges-Python Code for Estimating Success Rates

<!-- PDF_PAGE: 364 -->

# PDF p. 364

- iterative prompt refinement for, Iterative Prompt Refinement for the LLM-as-Judge-If Alignment Stalls
- prompts for, Writing LLM-as-Judge Prompts-Data Splits for Designing and Validating LLM-as-Judge
- Python code for success rates, Python Code for Estimating Success Rates-Optional: Group-wise Metrics for Evaluating Multiple Outputs
- subtle failures missed by, Common Pitfalls
- when to use, Implementing Metrics (How to Measure)
- workflow for, Putting It T ogether

location ambiguity errors, Iteration and Refinement log probabilities (logprobs), Approach 1: Logprobs for classification tasks logs

- exporting into spreadsheets, The Case for Custom Review Interfaces, Starting with a Spreadsheet
- of intermediate tool-use steps, Traceability
- online evaluations using, Observability
- sampling traces from production logs, Creating a Starting Dataset of Traces, Common Pitfalls

long document handling, Long Documents LoRA (low-rank adaptation), High Effort: Model-Level Changes

lost in the middle effect, Mean Reciprocal Rank

<!-- PDF_PAGE: 365 -->

# PDF p. 365

## M

MCP (see Model Context Protocol) mean reciprocal rank (MRR), Mean Reciprocal Rank Measure phase

- about, Measure
- automated evaluators, Implementing Automated Evaluators-Putting It T ogether
- multi-turn conversations, Evaluating Multi-Turn Conversations-Putting It T ogether
- retrieval-augmented generation, Evaluating Retrieval-Augmented Generation-Putting It Together
- tool use and complex agents, Evaluating Tool Use and Complex Agents-Putting It Together

memory evaluation, Conversational Coherence and Memory

metadata search, Search and Similarity Tools metrics

- choosing incorrect, Common Pitfalls
- conflicting, Common Pitfalls
- defining the right metrics, Defining the Right Metrics (What to Measure)-Implementing Metrics (How to Measure)

<!-- PDF_PAGE: 366 -->

# PDF p. 366

- group-wise metrics for multiple outputs, Optional: Group-wise Metrics for Evaluating Multiple Outputs
- implementing, Implementing Metrics (How to Measure)
- per-trace metrics, Beyond Clustering
- perplexity, Pretraining
- relying solely on end-to-end, Common Pitfalls
- for retrieval quality, Metrics for Retrieval QualityNormalized Discounted Cumulative Gain (NDCG@k)
- misinterpretations, Evaluating Generation Quality, Stage
- 4: Output Handling model cascades, Model Cascades-Tuning the cascade threshold Model Context Protocol (MCP), Tools, Why Evaluate Each Stage Separately model versions, pinning, CI: Building a Safety Net Against Regressions-Revisiting Prompts When Models Improve MRR (mean reciprocal rank), Mean Reciprocal Rank multi-hop questions, Mean Reciprocal Rank multi-step reasoning, Components of LLM Agents multi-step traces, debugging, Debugging Multi-Step Traces-Evolving the Heatmap over Time multi-turn conversations
- about, Evaluating Multi-Turn Conversations

<!-- PDF_PAGE: 367 -->

# PDF p. 367

– automated evaluation of, Automated Evaluation of
        Multi-Turn Traces
      – common pitfalls, Common Pitfalls
      – defined, Evaluating Multi-Turn Conversations
      – evaluating at different levels, Evaluating at Different
        Levels-Conversational Coherence and Memory
      – evaluation strategies, Practical Strategies for Multi-
        Turn Evaluation-Perturbation Testing
      – workflow for evaluating, Putting It Together

N

    NDCG@k, Normalized Discounted Cumulative Gain
    (NDCG@k)-Normalized Discounted Cumulative Gain
    (NDCG@k)
    needle-in-a-haystack tasks, Long Documents
    next steps, Next Steps
    next-token prediction, Pretraining
    Nielsen, Jakob, The Case for Custom Review Interfaces
    nondeterminism, Single LLM Call, Establishing
    Terminology
    normalization, of phone numbers, Tools and Agents
    Notion, Collaborative Evaluation Practices

O

    observability, Observability

<!-- PDF_PAGE: 368 -->

# PDF p. 368

observability, Observability OCR (optical character recognition), PDF Documents omissions, Evaluating Generation Quality online monitoring/evaluation, CD and Online MonitoringJudge Drift open coding, Open Coding: Reading and Labeling Traces, Axial Coding: Structuring Failure Modes, Case Study: DocWrangler for Prompt Refinement open-ended tasks, Approach 2: Verbalized confidence for open-ended tasks (use with caution) OpenTelemetry, Observability optical character recognition (OCR), PDF Documents oracles, Model Cascades outliers, hunting for, Beyond Clustering outputs

- comparing, Medium Effort: Changing How the Agent Works
- constant output tasks, Long Documents
- evaluating solely the final, Common Pitfalls
- structured, Approach 2: Verbalized confidence for open-ended tasks (use with caution)
- variable-size output tasks, Long Documents overconfidence, Common Pitfalls

overfitting, Common Pitfalls

<!-- PDF_PAGE: 369 -->

# PDF p. 369

P

- overlap strategies, Evaluating and Optimizing Chunking Strategies

pairwise comparisons, Comparative Evaluation parameter-efficient fine-tuning (PEFT), High Effort: Model-Level Changes parametric knowledge, Evaluating Generation Quality pass rates (see success rates) Pass@k, Optional: Group-wise Metrics for Evaluating Multiple Outputs patterns, discovering, From Traces to Systemic Patterns, Navigating Trace Groups and Discovering Patterns PDF documents, PDF Documents PEFT (parameter-efficient fine-tuning), High Effort: Model-Level Changes per-trace metrics, Beyond Clustering percent agreement, Percent Agreement: Simple but Misleading, Using Only Percent Agreement perplexity, Pretraining persistent state, Conversational Coherence and Memory persona - tone mismatch, Writing LLM-as-Judge Prompts

- personas

<!-- PDF_PAGE: 370 -->

# PDF p. 370

- accuracy optimization and, Low Effort: Prompt Refinement
- collecting traces with, Collecting Traces
- generating test conversations, User Simulators for Generating Test Conversations
- misidentifying client personas, Common Pitfalls
- tone mismatch, Defining the Right Metrics (What to Measure)

perturbation testing, Perturbation T esting phone numbers, normalizing, Tools and Agents position bias, Writing LLM-as-Judge Prompts post-training stage, Post-training Precision@k, Optional: Group-wise Metrics for Evaluating Multiple Outputs, Precision@k and Recall@k predictability, T ools and Agents preference fine-tuning, High Effort: Model-Level Changes prelaunch evaluation, Introduction prerequisite knowledge, Who Should Read This Book pretraining stage, Pretraining prevalence, of failure modes, Putting It T ogether principles, A Note on the Pace of Change privilege escalation, Adversarial and Security Evaluation process reward models, Post-training product metrics, Common Pitfalls production and improvement

<!-- PDF_PAGE: 371 -->

# PDF p. 371

product metrics, Common Pitfalls
production and improvement
  – continuous integration and deployment (CI/CD),
    Continuous Integration and Deployment for LLM
    Agents-Putting It Together
  – data analysis for traces, Data Analysis for Traces-
    Putting It Together
  – human review, Interfaces for Human Review-Putting
    It Together
  – improving LLM agents, Improving LLM Agents-
    Choosing an Improvement Strategy

production logs, sampling traces from, Creating a
Starting Dataset of Traces, Common Pitfalls
production quality, Common Mistakes with CI
prompt caching, Make Prompts Cache-Friendly
prompt injection attacks, Adversarial and Security
Evaluation
prompts
  – agent loops, Agent Loops
  – chain-of-thought prompting, Low Effort: Prompt
    Refinement
  – conversational, Conversations
  – DocWrangler for refining, Case Study: DocWrangler
    for Prompt Refinement

<!-- PDF_PAGE: 372 -->

# PDF p. 372

Q

- essential components of, Writing LLM-as-Judge Prompts
- fundamentals of, Fundamentals of Prompting
- iterative prompt refinement, Iterative Prompt Refinement for the LLM-as-Judge
- for LLM-as-judge evaluators, Writing LLM-as-Judge Prompts-Data Splits for Designing and Validating LLM-as-Judge
- optimizing, High Effort: Model-Level Changes
- refining, Low Effort: Prompt Refinement
- retrieval, Retrieval, Retrieval Fundamentals
- revisiting when models improve, Revisiting Prompts When Models Improve
- single LLM calls, Single LLM Call, Prompts for Single LLM Calls
- templates for, Prompts for Single LLM Calls
- tool descriptions as, Why Evaluate Each Stage Separately
- tool-calling, T ools, T ools and Agents-T ools and Agents
- proxies, Model Cascades
- Pydantic, Stage 2: Argument Generation

QLoRA technique, High Effort: Model-Level Changes queries

<!-- PDF_PAGE: 373 -->

# PDF p. 373

## R

- defined, Establishing T erminology
- generating, Generating Tuples and Queries
- similarity of, Why Evaluate Each Stage Separately
- synthetic queries, Creating a Starting Dataset of Traces, Synthetically Generating Query-Answer Pairs-Filtering Synthetic Questions

QueryGPT, Why Evaluate Each Stage Separately quick overall ratings, Essential Interface Elements

RAG (see retrieval-augmented generation) random sampling, Random Sampling ranking, Comparative Evaluation ratings, quick overall, Essential Interface Elements ReAct loop, T ools and Agents real estate assistant example, Error Analysis, Defining the Right Metrics (What to Measure), What Are Tools and Why Do LLMs Use Them?, CI: Building a Safety Net Against Regressions, The Case for Custom Review Interfaces, Medium Effort: Changing How the Agent Works, Match Model Size to Task Complexity reasoning models (see chain-of-thought prompting) recall, Overview Recall@k, Optional: Group-wise Metrics for Evaluating Multiple Outputs, Precision@k and Recall@k

<!-- PDF_PAGE: 374 -->

# PDF p. 374

- reciprocal rank fusion (RRF), Retrieval Fundamentals, Overview
- reference-based versus reference-free evaluation, Absolute Evaluation, Defining the Right Metrics (What to Measure)
- regressions, building safety net against, CI: Building a Safety Net Against Regressions-Revisiting Prompts When Models Improve
- regular expressions (regex), Defining the Right Metrics (What to Measure), Putting It T ogether, Using AI Coding Assistants, Medium Effort: Changing How the Agent Works (see also code-based evaluators)
- reinforcement learning with verifiable rewards (RLVR), Post-training

relevance, Evaluating Generation Quality reranking strategies, Overview retrieval correctness, Common Pitfalls retrieval-augmented generation (RAG)

- agentic RAG, Overview
- approaches to retrieval, Retrieval
- common pitfalls, Common Pitfalls
- evaluating, Evaluating Retrieval-Augmented Generation-Overview
- evaluating and optimizing chunking strategies, Evaluating and Optimizing Chunking StrategiesOther Chunking Approaches

<!-- PDF_PAGE: 375 -->

# PDF p. 375

- evaluating generation quality, Evaluating Generation Quality
- hybrid retrieval, Overview
- metrics for retrieval quality, Metrics for Retrieval Quality-Normalized Discounted Cumulative Gain (NDCG@k)
- retrieval fundamentals, Retrieval Fundamentals
- synthetically generating query-answer pairs, Synthetically Generating Query-Answer PairsFiltering Synthetic Questions
- tuning, Medium Effort: Changing How the Agent Works, Cut Token Usage
- two-stage retrieval, Overview
- workflow for evaluating, Putting It T ogether

review interfaces, custom, The Case for Custom Review Interfaces-Features That Improve Review Speed and Quality, A Simple Custom UI-An Advanced Review Interface, Common Pitfalls (see also human review) RLVR (reinforcement learning with verifiable rewards), Post-training Rogan-Gladen correction, Putting It T ogether role field, Components of LLM Agents role-based guidance, Low Effort: Prompt Refinement routing, Routing RRF (reciprocal rank fusion), Retrieval Fundamentals, Overview

<!-- PDF_PAGE: 376 -->

# PDF p. 376

- rubrics
- alignment sessions and, Facilitating Alignment Sessions-Save Everything
- and human review interfaces, Case Study: EvalGen
- benefits of clear, Percent Agreement: Simple but Misleading, Images
- consistent application of, Measuring Inter-Annotator Agreement
- developing, Missing data
- effects of underspecified, Common Pitfalls, Interpreting Kappa Scores
- and human review interfaces, The Case for Custom Review Interfaces
- pinpointing application of, Interpreting Kappa Scores
- rubric iteration, Interpreting Kappa Scores
- updating, Case Study: EvalGen
- used for evaluation, What Is Evaluation?, Collaborative Evaluation Practices
- used in data analysis, Using AI Coding Assistants
- workflow for applying, A Collaborative Annotation Workflow-A Collaborative Annotation Workflow
- rule-based evaluators, Common Pitfalls runtime errors, Stage 3: T ool Execution

<!-- PDF_PAGE: 377 -->

# PDF p. 377

## sampling

- failure-driven, Failure-Driven Sampling
- overrelying on evaluator disagreement for, Common Pitfalls
- random versus uncertainty, Random Sampling
- traces from production logs, Creating a Starting Dataset of Traces

saturation, Creating a Starting Dataset of Traces schema violations, Stage 2: Argument Generation search

- hybrid search, Retrieval Fundamentals
- tools for search and similarity, Search and Similarity Tools, Semantic Search to Find Related Traces

security evaluation, Adversarial and Security Evaluation self-consistency, Medium Effort: Changing How the Agent Works

self-enhancement bias, Writing LLM-as-Judge Prompts

semantic closeness/similarity, Optional: Group-wise Metrics for Evaluating Multiple Outputs, Search and Similarity T ools, Semantic Search to Find Related Traces

semantic consistency, Stage 4: Output Handling sessions

- defined, Evaluating Multi-Turn Conversations

<!-- PDF_PAGE: 378 -->

# PDF p. 378

- evaluating at session level, Session Level
- in online monitoring, Observability
- operationalizing session-level success, Operationalizing Session-Level Success

similarity

- semantic closeness/similarity, Optional: Group-wise Metrics for Evaluating Multiple Outputs, Semantic Search to Find Related Traces
- tools to discover, Search and Similarity T ools
- single-turn interactions, Evaluating Multi-Turn Conversations, Common Pitfalls
- smoke tests, Common Mistakes with CI
- spans, in online monitoring, Observability
- spatial reasoning, Images
- specialized subagents, Why Evaluate Each Stage Separately
- specification, The Gulf of Specification (Between the Developer and the LLM Agent), Putting It T ogether
- spectrum of agency, The Spectrum of Agency
- spreadsheets, The Case for Custom Review Interfaces, Starting with a Spreadsheet
- stage-by-stage evaluation, Why Evaluate Each Stage Separately
- staleness, Conversational Coherence and Memory, Common Pitfalls

<!-- PDF_PAGE: 379 -->

# PDF p. 379

- states, From Traces to Systemic Patterns step-by-step reasoning, Post-training, Low Effort: Prompt
- Refinement Streamlit, The Case for Custom Review Interfaces structured output, Approach 2: Verbalized confidence for open-ended tasks (use with caution) subagents, Why Evaluate Each Stage Separately success rates, estimating, Estimating True Success Rates with Imperfect Judges-Python Code for Estimating Success Rates Success@k, Optional: Group-wise Metrics for Evaluating Multiple Outputs, Mean Reciprocal Rank supplemental material, obtaining, Common Pitfalls, Next Steps synthetic queries, Creating a Starting Dataset of Traces synthetic question-answer-context triples, Synthetically Generating Query-Answer Pairs synthetic-annotator collusion, Synthetic-Annotator Collusion system role, Components of LLM Agents systematic bias, Writing LLM-as-Judge Prompts systemic patterns, discovering, From Traces to Systemic Patterns, Navigating Trace Groups and Discovering Patterns

<!-- PDF_PAGE: 380 -->

# PDF p. 380

table agent, Why Evaluate Each Stage Separately target accuracy, Model Cascades target audiences, Who Should Read This Book

tasks

- breaking into smaller steps, Medium Effort: Changing How the Agent Works
- classification tasks, Model Cascades
- completion rates, Common Pitfalls
- constant output tasks, Long Documents
- model size matched to complexity of, Match Model Size to T ask Complexity
- open-ended tasks, Approach 2: Verbalized confidence for open-ended tasks (use with caution)

techniques, A Note on the Pace of Change

temperature parameter, Single LLM Call

templates, for prompting, Prompts for Single LLM Calls

temporal drift, Ignoring T emporal Drift

test conversations, User Simulators for Generating T est Conversations

test sets, Data Splits for Designing and Validating LLMas-Judge

text, failure or difficulty recognizing, Images

<!-- PDF_PAGE: 381 -->

# PDF p. 381

- threat categories, for tool-using agents, Adversarial and Security Evaluation
- Three Gulfs model, The Three Gulfs of LLM Application Development-Why LLM Agent Evaluation Is Challenging tokens
- decreasing usage of, Cut T oken Usage
- definition of, Pretraining

tool role, Components of LLM Agents tool selection errors, Evaluating T ool Calls

- tools
- adversarial and security evaluation, Adversarial and Security Evaluation
- agency and, The Spectrum of Agency
- common evaluation pitfalls, Common Pitfalls
- debugging multi-step traces, Debugging Multi-Step Traces-Evolving the Heatmap over Time
- definition of, T ools, What Are T ools and Why Do LLMs Use Them?
- effect of names, descriptions, and parameter specifications, Why Evaluate Each Stage Separately
- evaluating tool calls, Evaluating T ool Calls-Why Evaluate Each Stage Separately
- evaluating tool use, Evaluating T ool Use and Complex Agents

<!-- PDF_PAGE: 382 -->

# PDF p. 382

- fixing incorrect calls for, Medium Effort: Changing How the Agent Works
- four stages of tool calls, Evaluating T ool Calls
- handling complex input data, Handling Complex Input Data-PDF Documents
- Model Context Protocol (MCP), T ools, Why Evaluate Each Stage Separately
- search and similarity tools, Search and Similarity Tools
- threat categories for tool-using agents, Adversarial and Security Evaluation
- tool calling cycle, What Are T ools and Why Do LLMs Use Them?
- tool sequencing, Common Pitfalls
- use by LLMs, What Are Tools and Why Do LLMs Use Them?
- workflow for tool-using agent evaluation, Putting It Together

topics covered, What This Book Covers TPR/TNR (true positive/true negative rates)

- correcting raw predictions with, Estimating True Success Rates with Imperfect Judges
- iterative prompt refinement, Iterative Prompt Refinement for the LLM-as-Judge
- versus precision and recall, Iterative Prompt Refinement for the LLM-as-Judge

<!-- PDF_PAGE: 383 -->

# PDF p. 383

- traceability, Traceability traces
- collecting for multi-turn evaluation, Collecting Traces
- creating a starting dataset of, Creating a Starting Dataset of Traces-Generating Tuples and Queries, Putting It T ogether
- custom review interfaces for, The Case for Custom Review Interfaces-Features That Improve Review Speed and Quality, Common Pitfalls
- data analysis for, Data Analysis for Traces-Putting It Together
- debugging multi-step, Debugging Multi-Step TracesEvolving the Heatmap over Time
- defined, Establishing T erminology
- failure to examine closely, Common Pitfalls
- labeling with structured failure modes, Labeling Traces with Structured Failure Modes
- navigating trace groups and discovering patterns, Navigating Trace Groups and Discovering Patterns
- in online monitoring, Observability
- reading and labeling, Open Coding: Reading and Labeling Traces-Open Coding: Reading and Labeling Traces
- selecting for human review, Selecting Traces for Human Review

<!-- PDF_PAGE: 384 -->

# PDF p. 384

U

- structuring failure modes, Axial Coding: Structuring Failure Modes

training sets, Data Splits for Designing and Validating

LLM-as-Judge Transformer architecture, Make Prompts Cache-Friendly transition failure heatmaps, The Transition Failure Heatmap true success rates, estimating, Estimating True Success Rates with Imperfect Judges-Python Code for Estimating Success Rates tuples, generating, Generating Tuples and Queries turns - defined, Evaluating Multi-Turn Conversations - evaluating at turn-level, Turn Level two-stage retrieval, Overview type violations, Stage 2: Argument Generation

Uber, Why Evaluate Each Stage Separately uncertainty sampling, Uncertainty Sampling, Common Pitfalls uncertainty, quantifying, Step 4: Quantify Uncertainty with a Bootstrap

- unimodal metrics, Beyond Clustering

<!-- PDF_PAGE: 385 -->

# PDF p. 385

V

W

- usability heuristics, The Case for Custom Review Interfaces
- user simulators, User Simulators for Generating T est

user role, Components of LLM Agents user satisfaction, Common Pitfalls Conversations

- values, incorrect, Stage 2: Argument Generation variable-size output tasks, Long Documents verbalized confidence calibrations, Approach 2: Verbalized confidence for open-ended tasks (use with caution)-Tuning the cascade threshold verbosity bias, Writing LLM-as-Judge Prompts verification, Medium Effort: Changing How the Agent Works vision-language models (VLMs), Images Voiceflow, Revisiting Prompts When Models Improve

W&amp;B Weave, Observability, The Case for Custom Review Interfaces whitespace, Make Prompts Cache-Friendly

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 386 -->

# PDF p. 386

## About the Authors

Shreya Shankar is an incoming assistant professor in the computer science department at Carnegie Mellon. Her research focuses on effectively integrating LLMs into database systems and business intelligence tools. Some of the open source systems she built include DocETL, a system for LLM-powered document processing, and Quail, an execution engine for AI functions in SQL. Her work has received paper awards at multiple conferences (SIGMOD, CHI, UIST) and runs in production environments. Hamel Husain is an ML engineer with 20 years of experience, including roles at innovative companies like Airbnb and GitHub where he contributed to early LLM research used by OpenAI and led popular open source ML tools. Currently an independent consultant, Hamel has extensive hands-on experience helping numerous companies (35+ implementations cited) build and evaluate real-world AI products using the techniques described in this book. Shreya and Hamel teach a live course based on the material in this book.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 387 -->

# PDF p. 387

## Colophon

The animals on the cover of Evals for AI Engineers are coppery brushtail possums (Trichosurus johnstonii), a species of possum named for the color of its fur and native to the rainforests of northeastern Australia. Though common within their small range, coppery brushtails are solitary, nocturnal creatures; males maintain nonoverlapping territories. Coppery brushtail possums have large eyes and ears. They weigh 2.5-4 lbs and measure 16-19 in long, on average, with males being larger than females. Their tails average 12-15 in long. They live in dens in tree hollows and spend half their lives resting, conserving energy for foraging leaves, fruits, and flowers, and reproducing. The lifespan of this species is unknown, but closely related species live an average of 7 years in the wild or 16 in captivity. The conservation status of the coppery brushtail possum has not been evaluated by the IUCN. Many of the animals on O'Reilly covers are endangered; all of them are important to the world. The cover illustration is by José Marzan Jr., based on an antique line engraving from Lydekker's Royal Natural History. The series design is by Edie Freedman, Ellie Volckhausen, and Karen Montgomery. The cover fonts are Gilroy Semibold and Guardian Sans. The text font is Adobe Minion Pro; the heading font is Adobe Myriad Condensed; and the code font is Dalton Maag's Ubuntu Mono.

## [OceanofPDF.com](https://oceanofpdf.com/)
