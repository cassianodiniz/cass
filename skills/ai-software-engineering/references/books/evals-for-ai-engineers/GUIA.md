# Evals for AI Engineers

Shreya Shankar and Hamel Husain. *Systematically Measuring and Improving AI Applications*. O’Reilly · 387 physical pages · 12 numbered chapters.

Execute `python3 scripts/search_book.py "<pergunta>" --json --comprehensive --graph` para localizar passagens e relações. Abra a página indicada e cite título, capítulo e página física. Use o PDF em inglês para verificar detalhes de fórmulas, tabelas e exemplos.

Consulte o [original em inglês no Drive](https://drive.google.com/file/d/1lrQtWQYQbnYSNNPmuL6XgHxCqvkaf9Kf/view?usp=drivesdk), o [índice de seções](references/INDEX.md), o [grafo](graphify-out/graph.html) e a [revisão de cobertura](reports/source-coverage.md).

## Chapter Index

1. [Introduction](chapters/ch01.md) · [PDF p. 18](references/pages/page-0018.md)

   > In this chapter, you will learn: What evaluation means for LLM applications The Three Gulfs framework for understanding where applications fail

   — Shreya Shankar and Hamel Husain, [PDF p. 20](references/pages/page-0020.md)

2. [LLMs and Evaluation Basics](chapters/ch02.md) · [PDF p. 40](references/pages/page-0040.md)

   > This chapter walks through building a first application and understanding its moving parts.

   — Shreya Shankar and Hamel Husain, [PDF p. 40](references/pages/page-0040.md)

3. [Error Analysis](chapters/ch03.md) · [PDF p. 68](references/pages/page-0068.md)

   > The Analyze step of the evaluation lifecycle is where we look at what the system is actually doing and figure out where it fails. This chapter covers the practical methods for doing that.

   — Shreya Shankar and Hamel Husain, [PDF p. 68](references/pages/page-0068.md)

4. [Collaborative Evaluation Practices](chapters/ch04.md) · [PDF p. 97](references/pages/page-0097.md)

   > The next question is whether different people on the team agree on what qualifies as a failure. This chapter covers how to align human judgment.

   — Shreya Shankar and Hamel Husain, [PDF p. 97](references/pages/page-0097.md)

5. [Implementing Automated Evaluators](chapters/ch05.md) · [PDF p. 129](references/pages/page-0129.md)

   > In this chapter, you will learn: How to translate failure modes into precise, automatable metrics When to use code-based checks versus LLM-as-judge evaluators How to build and validate an LLM-as-judge using training, dev, and test sets How to estimate the true success rate of your agent in production How to quantify uncertainty using bootstrapping and confidence intervals

   — Shreya Shankar and Hamel Husain, [PDF p. 129](references/pages/page-0129.md)

6. [Evaluating Multi-Turn Conversations](chapters/ch06.md) · [PDF p. 162](references/pages/page-0162.md)

   > In this chapter, you will learn: How to evaluate at the session, turn, and coherence levels When to isolate failures as single-turn problems versus genuinely multi-turn issues How to use perturbation testing to probe robustness How to build session-level evaluators before investing in turn-level analysis

   — Shreya Shankar and Hamel Husain, [PDF p. 162](references/pages/page-0162.md)

7. [Evaluating Retrieval-Augmented Generation](chapters/ch07.md) · [PDF p. 178](references/pages/page-0178.md)

   > This chapter narrows the focus to one architecture, namely RAG, where the retrieval stage brings evaluation questions of its own.

   — Shreya Shankar and Hamel Husain, [PDF p. 178](references/pages/page-0178.md)

8. [Evaluating Tool Use and Complex Agents](chapters/ch08.md) · [PDF p. 200](references/pages/page-0200.md)

   > In this chapter, we focus on how to evaluate these systems systematically. We start by defining what tools are and how LLMs use them. We then discuss the spectrum of agency, which determines how much autonomy the system should have. From there, we walk through a four-stage framework for evaluating individual tool calls, a method for debugging multi-step traces, and considerations for handling complex input data like images, long documents, and PDFs.

   — Shreya Shankar and Hamel Husain, [PDF p. 200](references/pages/page-0200.md)

9. [Continuous Integration and Deployment for LLM Agents](chapters/ch09.md) · [PDF p. 225](references/pages/page-0225.md)

   > In this chapter, we cover how to build that kind of safety net. We introduce two practices borrowed from software engineering: continuous integration (CI) and continuous deployment (CD).

   — Shreya Shankar and Hamel Husain, [PDF p. 225](references/pages/page-0225.md)

10. [Interfaces for Human Review](chapters/ch10.md) · [PDF p. 248](references/pages/page-0248.md)

   > In this chapter, you will learn: Why custom review interfaces work better than spreadsheets and generic tools Key interface principles from human-computer interaction (HCI) that apply to reviewing LLM agent outputs Features that make reviewing faster and more reliable, organized by category Strategies for selecting the most informative traces to review

   — Shreya Shankar and Hamel Husain, [PDF p. 248](references/pages/page-0248.md)

11. [Data Analysis for Traces](chapters/ch11.md) · [PDF p. 277](references/pages/page-0277.md)

   > This chapter is going to be about applying a broader data analysis mindset to reviewing traces. Error analysis tells us why something might look bad, and is actually a type of data analysis. We will cover other techniques you can use to spot patterns across many traces at once, and decide which ones to read closely.

   — Shreya Shankar and Hamel Husain, [PDF p. 277](references/pages/page-0277.md)

12. [Improving LLM Agents](chapters/ch12.md) · [PDF p. 287](references/pages/page-0287.md)

   > In this chapter, you will learn: How to improve accuracy through prompt refinement, structural changes, and heavier interventions like fine-tuning How to reduce cost through model selection, token reduction, caching, and model cascades How to verify that each change actually helps using the evaluators and CI infrastructure from earlier chapters

   — Shreya Shankar and Hamel Husain, [PDF p. 287](references/pages/page-0287.md)

## Consultar por assunto

[Glossário](glossary.md) · [Padrões](patterns.md) · [Consulta rápida](cheatsheet.md) · [Tabelas e valores](facts/tabelas.md)

- Absolute evaluation · [Chapter 2](chapters/ch02.md)
- Accuracy optimization · [Chapter 12](chapters/ch12.md)
- Alignment sessions · [Chapter 4](chapters/ch04.md)
- Analyze-Measure-Improve · [Chapter 1](chapters/ch01.md)
- Argument generation · [Chapter 8](chapters/ch08.md)
- Axial coding · [Chapter 3](chapters/ch03.md)
- Bootstrap confidence interval · [Chapter 5](chapters/ch05.md)
- Chunking strategies · [Chapter 7](chapters/ch07.md)
- Cohen's Kappa · [Chapter 4](chapters/ch04.md)
- Collaborative annotation · [Chapter 4](chapters/ch04.md)
- Comparative evaluation · [Chapter 2](chapters/ch02.md)
- Continuous integration and deployment · [Chapter 9](chapters/ch09.md)
- Corrected success rate · [Chapter 5](chapters/ch05.md)
- Cost optimization · [Chapter 12](chapters/ch12.md)
- DocWrangler · [Chapter 10](chapters/ch10.md)
- Error analysis · [Chapter 3](chapters/ch03.md)
- EvalGen · [Chapter 10](chapters/ch10.md)
- Exploratory data analysis · [Chapter 11](chapters/ch11.md)
- Failure mode taxonomy · [Chapter 3](chapters/ch03.md)
- Faithfulness · [Chapter 7](chapters/ch07.md)
- Fleiss's Kappa · [Chapter 4](chapters/ch04.md)
- Golden dataset · [Chapter 9](chapters/ch09.md)
- Guardrails · [Chapter 9](chapters/ch09.md)
- Gulf of Comprehension · [Chapter 1](chapters/ch01.md)
- Gulf of Generalization · [Chapter 1](chapters/ch01.md)
- Gulf of Specification · [Chapter 1](chapters/ch01.md)
- Human review interfaces · [Chapter 10](chapters/ch10.md)
- Inter-annotator agreement · [Chapter 4](chapters/ch04.md)
- Labeling traces with structured failure modes · [Chapter 3](chapters/ch03.md)
- LLM-as-judge · [Chapter 5](chapters/ch05.md)
- Maintaining online monitoring · [Chapter 9](chapters/ch09.md)
- Mean reciprocal rank · [Chapter 7](chapters/ch07.md)
- Model cascades · [Chapter 12](chapters/ch12.md)
- Multi-turn evaluation · [Chapter 6](chapters/ch06.md)
- NDCG@k · [Chapter 7](chapters/ch07.md)
- Open coding · [Chapter 3](chapters/ch03.md)
- Output handling · [Chapter 8](chapters/ch08.md)
- Perturbation testing · [Chapter 6](chapters/ch06.md)
- Precision@k · [Chapter 7](chapters/ch07.md)
- Prompt caching · [Chapter 12](chapters/ch12.md)
- Recall@k · [Chapter 7](chapters/ch07.md)
- Reference-based and reference-free metrics · [Chapter 5](chapters/ch05.md)
- Retrieval-augmented generation · [Chapter 7](chapters/ch07.md)
- Semantic search for traces · [Chapter 11](chapters/ch11.md)
- Session-level evaluation · [Chapter 6](chapters/ch06.md)
- Three Gulfs · [Chapter 1](chapters/ch01.md)
- Evaluating Tool Calls · [Chapter 8](chapters/ch08.md)
- Tool selection · [Chapter 8](chapters/ch08.md)
- Transition failure heatmap · [Chapter 8](chapters/ch08.md)
- True negative rate · [Chapter 5](chapters/ch05.md)
- True positive rate · [Chapter 5](chapters/ch05.md)
- Weighted Kappa · [Chapter 4](chapters/ch04.md)
