---
name: ai-software-engineering
description: Use quando o usuário chamar /ai-software-engineering ou quiser consultar livros e padrões técnicos locais sobre arquitetura de software, dados, segurança defensiva, RAG, agentes, evals e testes.
---

# AI Software Engineering

Use exclusivamente as fontes e os arquivos dentro desta pasta. Se a biblioteca não cobrir a pergunta, diga qual evidência falta.

Para uma consulta factual, siga o [guia de busca e verificação](references/acervo-tecnico.md). Para uma decisão com trade-offs e mais de uma fonte pertinente, use o [método do Conselho](references/metodo-conselho.md) e os [prompts das rodadas](references/prompts.md). O Conselho preserva as divergências entre as fontes e ancora cada posição no material da biblioteca.

A partir desta pasta, liste as fontes e confira a mesa:

```bash
python3 scripts/convocar.py --catalogo
python3 scripts/convocar.py --mesa slug1,slug2
```

## Biblioteca técnica

### [AI Agents: The Definitive Guide](references/books/ai-agents-definitive-guide/GUIA.md) — Nicole Koenigstein

1. [From LLMs to Agents: The Foundational Blueprint](references/books/ai-agents-definitive-guide/chapters/ch01.md) · PDF p. 22

   > Chapter 1, “From LLMs to Agents: The Foundational Blueprint”, introduces the transition from static language models to stateful agents, using finite and hierarchical state machines to establish the foundations of control flow and agent behavior.

2. [Architectures and Patterns: Planning, Reactivity, and Multi-Agent Systems](references/books/ai-agents-definitive-guide/chapters/ch02.md) · PDF p. 56

   > Chapter 2, “Architectures and Patterns: Planning, Reactivity, and Multi-Agent Systems”, explores common agent architectures and patterns, including structured reasoning, reflection, human-in-the-loop workflows, hierarchical systems, and swarms.

3. [Advanced Planning, Reasoning, and Scalable Execution in Agents](references/books/ai-agents-definitive-guide/chapters/ch03.md) · PDF p. 101

   > Chapter 3, “Advanced Planning, Reasoning, and Scalable Execution in Agents”, moves into more advanced reasoning and learning, covering rewards, relative and absolute evaluation, reinforcement learning, test-time compute, search, and adaptive Monte Carlo Tree Search.

4. [Models Behind the Agents: Capabilities and Optimization](references/books/ai-agents-definitive-guide/chapters/ch04.md) · PDF p. 147

   > Chapter 4, “Models Behind the Agents: Capabilities and Optimization”, examines the models behind agentic systems, including decoder-only, encoder-only, mixture-of-experts, and reasoning models, together with open and closed models, adapters, and quantization.

5. [From Prototypes to Production: Contracts, Tools, and Reliable Execution](references/books/ai-agents-definitive-guide/chapters/ch05.md) · PDF p. 185

   > Chapter 5, “From Prototypes to Production: Contracts, Tools, and Reliable Execution”, focuses on the move from prototypes to reliable execution through structured contracts, output validation, tool integration, the Model Context Protocol, server discovery, and planning-oriented deep agents.

6. [Secure Execution and Tool Governance](references/books/ai-agents-definitive-guide/chapters/ch06.md) · PDF p. 220

   > Chapter 6, “Secure Execution and Tool Governance”, addresses secure execution and tool governance, including sandboxing, runtime isolation, cloud coding environments, and safeguards for programmatic tool calling.

7. [Deploying Agents in Real Products](references/books/ai-agents-definitive-guide/chapters/ch07.md) · PDF p. 254

   > Chapter 7, “Deploying Agents in Real Products”, covers the transition from MVPs to production systems, with a focus on monitoring, resilience, fallbacks, inference backends, cold starts, and caching.

8. [Foundational Evaluation and Operational Observation of Agentic Systems](references/books/ai-agents-definitive-guide/chapters/ch08.md) · PDF p. 303

   > Chapter 8, “Foundational Evaluation and Operational Observation of Agentic Systems”, and Chapter 9, “Customized and Advanced Evaluation of Agentic Systems”, focus on evaluation across the agent lifecycle, from pre-deployment stress testing and post-deployment observation to custom benchmarks, production traces, and long-horizon reasoning across visual inputs.

9. [Customized and Advanced Evaluation of Agentic Systems](references/books/ai-agents-definitive-guide/chapters/ch09.md) · PDF p. 340

   Descrição conjunta com o capítulo 8, conforme o prefácio.

10. [Agent Memory: How Persistence Turns Agents into Evolving Systems](references/books/ai-agents-definitive-guide/chapters/ch10.md) · PDF p. 375

   > Chapter 10, “Agent Memory: How Persistence Turns Agents into Evolving Systems”, examines short-term, long-term, episodic, semantic, and procedural memory, together with memory hygiene and memory design in multi-agent systems.

11. [From Compute to Cost: Designing Efficient Agentic Systems](references/books/ai-agents-definitive-guide/chapters/ch11.md) · PDF p. 421

   > Chapter 11, “From Compute to Cost: Designing Efficient Agentic Systems”, turns to infrastructure and cost, including model memory, FlashAttention, inference economics, and the reuse of agentic state transitions.

12. [Threat Modeling for AI Agents](references/books/ai-agents-definitive-guide/chapters/ch12.md) · PDF p. 457

   > Chapter 12, “Threat Modeling for AI Agents”, concludes with threat modeling, layered defenses, red teaming, and system-level protection across the agent lifecycle.

### [Learning Test-Driven Development](references/books/learning-test-driven-development/GUIA.md) — Saleem Siddiqui

0. [Introduction and Setup](references/books/learning-test-driven-development/chapters/ch00.md) · PDF p. 33

   > Before we start our journey into the demanding and rewarding world of test-driven development, we need to ensure we have a working development environment. This chapter is all about preparing and setting things up.

1. [The Money Problem](references/books/learning-test-driven-development/chapters/ch01.md) · PDF p. 43

   > In this chapter, we’ll learn the three phases that support test-driven development. We’ll then write our first code feature using test-driven development.

2. [Multicurrency Money](references/books/learning-test-driven-development/chapters/ch02.md) · PDF p. 61

   > In this chapter, we’ll introduce additional currencies and the ability to multiply and divide money in any currency.

3. [Portfolio](references/books/learning-test-driven-development/chapters/ch03.md) · PDF p. 75

   > In this chapter, we’ll deal with the mixed-mode addition of currencies.

4. [Separation of Concerns](references/books/learning-test-driven-development/chapters/ch04.md) · PDF p. 87

   > Before we get to the next feature, we’ll spend some time refactoring our code. That’s the subject of this and the next three chapters.

5. [Packages and Modules in Go](references/books/learning-test-driven-development/chapters/ch05.md) · PDF p. 95

   > In this chapter, we’ll do a few things that clean up our Go code. We’ll look at the Go module we created back in Chapter 0 and see its purpose in separating code. Then we’ll do the work to separate our test code from our production code using packages.

6. [Modules in JavaScript](references/books/learning-test-driven-development/chapters/ch06.md) · PDF p. 105

   > In this chapter, we’ll take several actions that clean up and improve our JavaScript code. We’ll separate our test code from our production code using JavaScript modules. There are several ways to write modules in JavaScript—we’ll look at four different styles and their applicability to our code.

7. [Modules in Python](references/books/learning-test-driven-development/chapters/ch07.md) · PDF p. 121

   > In this chapter, we’ll do a few things to improve the organization of our Python code. We’ll separate our test code from our production code using modules. We’ll see how the scoping and import rules in Python help us ensure the dependencies in our code are correct.

8. [Evaluating a Portfolio](references/books/learning-test-driven-development/chapters/ch08.md) · PDF p. 127

   > We’ve dallied around the question of how to convert the several Money entities in a Portfolio into a single currency. Let’s dally no longer!

9. [Currencies, Currencies, Everywhere](references/books/learning-test-driven-development/chapters/ch09.md) · PDF p. 137

   > In this chapter, we’ll introduce—at long last—the conversion of money from one currency into another using currency-specific exchange rates.

10. [Error Handling](references/books/learning-test-driven-development/chapters/ch10.md) · PDF p. 147

   > The way our code currently handles missing exchange rates is buggy. Let’s address this shortcoming. Table 10-1 shows our wish list for handling errors due to missing exchange rates.

11. [Banking on Redesign](references/books/learning-test-driven-development/chapters/ch11.md) · PDF p. 161

   > Our software program has grown along with our needs. It is worth improving our design and looking for a better abstraction than the shoved-in way conversion between currencies is currently implemented.

12. [Test Order](references/books/learning-test-driven-development/chapters/ch12.md) · PDF p. 187

   > In other words, what could a new test possibly drive, if the development has already been done?

13. [Continuous Integration](references/books/learning-test-driven-development/chapters/ch13.md) · PDF p. 199
14. [Retrospective](references/books/learning-test-driven-development/chapters/ch14.md) · PDF p. 225

### [Evals for AI Engineers](references/books/evals-for-ai-engineers/GUIA.md) — Shreya Shankar and Hamel Husain

1. [Introduction](references/books/evals-for-ai-engineers/chapters/ch01.md) · [PDF p. 18](references/books/evals-for-ai-engineers/references/pages/page-0018.md)

   > In this chapter, you will learn: What evaluation means for LLM applications The Three Gulfs framework for understanding where applications fail

   — [PDF p. 20](references/books/evals-for-ai-engineers/references/pages/page-0020.md)

2. [LLMs and Evaluation Basics](references/books/evals-for-ai-engineers/chapters/ch02.md) · [PDF p. 40](references/books/evals-for-ai-engineers/references/pages/page-0040.md)

   > This chapter walks through building a first application and understanding its moving parts.

   — [PDF p. 40](references/books/evals-for-ai-engineers/references/pages/page-0040.md)

3. [Error Analysis](references/books/evals-for-ai-engineers/chapters/ch03.md) · [PDF p. 68](references/books/evals-for-ai-engineers/references/pages/page-0068.md)

   > The Analyze step of the evaluation lifecycle is where we look at what the system is actually doing and figure out where it fails. This chapter covers the practical methods for doing that.

   — [PDF p. 68](references/books/evals-for-ai-engineers/references/pages/page-0068.md)

4. [Collaborative Evaluation Practices](references/books/evals-for-ai-engineers/chapters/ch04.md) · [PDF p. 97](references/books/evals-for-ai-engineers/references/pages/page-0097.md)

   > The next question is whether different people on the team agree on what qualifies as a failure. This chapter covers how to align human judgment.

   — [PDF p. 97](references/books/evals-for-ai-engineers/references/pages/page-0097.md)

5. [Implementing Automated Evaluators](references/books/evals-for-ai-engineers/chapters/ch05.md) · [PDF p. 129](references/books/evals-for-ai-engineers/references/pages/page-0129.md)

   > In this chapter, you will learn: How to translate failure modes into precise, automatable metrics When to use code-based checks versus LLM-as-judge evaluators How to build and validate an LLM-as-judge using training, dev, and test sets How to estimate the true success rate of your agent in production How to quantify uncertainty using bootstrapping and confidence intervals

   — [PDF p. 129](references/books/evals-for-ai-engineers/references/pages/page-0129.md)

6. [Evaluating Multi-Turn Conversations](references/books/evals-for-ai-engineers/chapters/ch06.md) · [PDF p. 162](references/books/evals-for-ai-engineers/references/pages/page-0162.md)

   > In this chapter, you will learn: How to evaluate at the session, turn, and coherence levels When to isolate failures as single-turn problems versus genuinely multi-turn issues How to use perturbation testing to probe robustness How to build session-level evaluators before investing in turn-level analysis

   — [PDF p. 162](references/books/evals-for-ai-engineers/references/pages/page-0162.md)

7. [Evaluating Retrieval-Augmented Generation](references/books/evals-for-ai-engineers/chapters/ch07.md) · [PDF p. 178](references/books/evals-for-ai-engineers/references/pages/page-0178.md)

   > This chapter narrows the focus to one architecture, namely RAG, where the retrieval stage brings evaluation questions of its own.

   — [PDF p. 178](references/books/evals-for-ai-engineers/references/pages/page-0178.md)

8. [Evaluating Tool Use and Complex Agents](references/books/evals-for-ai-engineers/chapters/ch08.md) · [PDF p. 200](references/books/evals-for-ai-engineers/references/pages/page-0200.md)

   > In this chapter, we focus on how to evaluate these systems systematically. We start by defining what tools are and how LLMs use them. We then discuss the spectrum of agency, which determines how much autonomy the system should have. From there, we walk through a four-stage framework for evaluating individual tool calls, a method for debugging multi-step traces, and considerations for handling complex input data like images, long documents, and PDFs.

   — [PDF p. 200](references/books/evals-for-ai-engineers/references/pages/page-0200.md)

9. [Continuous Integration and Deployment for LLM Agents](references/books/evals-for-ai-engineers/chapters/ch09.md) · [PDF p. 225](references/books/evals-for-ai-engineers/references/pages/page-0225.md)

   > In this chapter, we cover how to build that kind of safety net. We introduce two practices borrowed from software engineering: continuous integration (CI) and continuous deployment (CD).

   — [PDF p. 225](references/books/evals-for-ai-engineers/references/pages/page-0225.md)

10. [Interfaces for Human Review](references/books/evals-for-ai-engineers/chapters/ch10.md) · [PDF p. 248](references/books/evals-for-ai-engineers/references/pages/page-0248.md)

   > In this chapter, you will learn: Why custom review interfaces work better than spreadsheets and generic tools Key interface principles from human-computer interaction (HCI) that apply to reviewing LLM agent outputs Features that make reviewing faster and more reliable, organized by category Strategies for selecting the most informative traces to review

   — [PDF p. 248](references/books/evals-for-ai-engineers/references/pages/page-0248.md)

11. [Data Analysis for Traces](references/books/evals-for-ai-engineers/chapters/ch11.md) · [PDF p. 277](references/books/evals-for-ai-engineers/references/pages/page-0277.md)

   > This chapter is going to be about applying a broader data analysis mindset to reviewing traces. Error analysis tells us why something might look bad, and is actually a type of data analysis. We will cover other techniques you can use to spot patterns across many traces at once, and decide which ones to read closely.

   — [PDF p. 277](references/books/evals-for-ai-engineers/references/pages/page-0277.md)

12. [Improving LLM Agents](references/books/evals-for-ai-engineers/chapters/ch12.md) · [PDF p. 287](references/books/evals-for-ai-engineers/references/pages/page-0287.md)

   > In this chapter, you will learn: How to improve accuracy through prompt refinement, structural changes, and heavier interventions like fine-tuning How to reduce cost through model selection, token reduction, caching, and model cascades How to verify that each change actually helps using the evaluators and CI infrastructure from earlier chapters

   — [PDF p. 287](references/books/evals-for-ai-engineers/references/pages/page-0287.md)


### [AI Engineering](references/books/ai-engineering/GUIA.md) — Chip Huyen

1. [Introduction to Building AI Applications with Foundation Models](references/books/ai-engineering/chapters/ch01.md) · [PDF p. 32](references/books/ai-engineering/references/pages/page-0032.md)

   > Before deciding to build an AI application, it’s necessary to understand what this process involves and answer questions such as: Is this application necessary? Is AI needed? Do I have to build this application myself? The first chapter of the book helps you answer these questions. It also covers a range of successful use cases to give a sense of what foundation models can do.

   — [PDF p. 19](references/books/ai-engineering/references/pages/page-0019.md)

2. [Understanding Foundation Models](references/books/ai-engineering/chapters/ch02.md) · [PDF p. 119](references/books/ai-engineering/references/pages/page-0119.md)

   > Chapter 2 analyzes the making of a foundation model and the design decisions with significant impacts on downstream applications, including its training data recipe, model architectures and scales, and how the model is trained to align to human preference. It then discusses how a model generates a response, which helps explain the model’s seemingly baffling behaviors, like inconsistency and hallucinations. Changing the generation setting of a model is also often a cheap and easy way to significantly boost the model’s performance.

   — [PDF p. 20](references/books/ai-engineering/references/pages/page-0020.md)

3. [Evaluation Methodology](references/books/ai-engineering/chapters/ch03.md) · [PDF p. 232](references/books/ai-engineering/references/pages/page-0232.md)

   > Once you’ve committed to building an application with foundation models, evaluation will be an integral part of every step along the way. Evaluation is one of the hardest, if not the hardest, challenges of AI engineering. This book dedicates two chapters, Chapters 3 and 4, to explore different evaluation methods and how to use them to create a reliable and systematic evaluation pipeline for your application.

   — [PDF p. 20](references/books/ai-engineering/references/pages/page-0020.md)

4. [Evaluate AI Systems](references/books/ai-engineering/chapters/ch04.md) · [PDF p. 315](references/books/ai-engineering/references/pages/page-0315.md)

   > Once you’ve committed to building an application with foundation models, evaluation will be an integral part of every step along the way. Evaluation is one of the hardest, if not the hardest, challenges of AI engineering. This book dedicates two chapters, Chapters 3 and 4, to explore different evaluation methods and how to use them to create a reliable and systematic evaluation pipeline for your application.

   — [PDF p. 20](references/books/ai-engineering/references/pages/page-0020.md)

5. [Prompt Engineering](references/books/ai-engineering/chapters/ch05.md) · [PDF p. 416](references/books/ai-engineering/references/pages/page-0416.md)

   > Chapter 5 covers prompt engineering, starting with what a prompt is, why prompt engineering works, and prompt engineering best practices. It then discusses how bad actors can exploit your application with prompt attacks and how to defend your application against them.

   — [PDF p. 21](references/books/ai-engineering/references/pages/page-0021.md)

6. [RAG and Agents](references/books/ai-engineering/chapters/ch06.md) · [PDF p. 494](references/books/ai-engineering/references/pages/page-0494.md)

   > Chapter 6 explores why context is important for a model to generate accurate responses. It zooms into two major application patterns for context construction: RAG and agentic. The RAG pattern is better understood and has proven to work well in production. On the other hand, while the agentic pattern promises to be much more powerful, it’s also more complex and is still being explored.

   — [PDF p. 21](references/books/ai-engineering/references/pages/page-0021.md)

7. [Finetuning](references/books/ai-engineering/chapters/ch07.md) · [PDF p. 594](references/books/ai-engineering/references/pages/page-0594.md)

   > Chapter 7 is about how to adapt a model to an application by changing the model itself with finetuning. Due to the scale of foundation models, native model finetuning is memory-intensive, and many techniques are developed to allow finetuning better models with less memory. The chapter covers different finetuning approaches, supplemented by a more experimental approach: model merging. This chapter contains a more technical section that shows how to calculate the memory footprint of a model.

   — [PDF p. 21](references/books/ai-engineering/references/pages/page-0021.md)

8. [Dataset Engineering](references/books/ai-engineering/chapters/ch08.md) · [PDF p. 694](references/books/ai-engineering/references/pages/page-0694.md)

   > The next chapter is all about data, including data acquisition, data annotations, data synthesis, and data processing. Many of the topics discussed in Chapter 8 are relevant beyond finetuning, including the question of what data quality means and how to evaluate the quality of your data.

   — [PDF p. 21](references/books/ai-engineering/references/pages/page-0021.md) · [PDF p. 22](references/books/ai-engineering/references/pages/page-0022.md)

9. [Inference Optimization](references/books/ai-engineering/chapters/ch09.md) · [PDF p. 773](references/books/ai-engineering/references/pages/page-0773.md)

   > If Chapters 5 to 8 are about improving a model’s quality, Chapter 9 is about making its inference cheaper and faster. It discusses optimization both at the model level and inference service level. If you’re using a model API—i.e., someone else hosts your model for you—this API will likely take care of inference optimization for you. However, if you host the model yourself— either an open source model or a model developed in-house—you’ll need to implement many of the techniques discussed in this chapter.

   — [PDF p. 22](references/books/ai-engineering/references/pages/page-0022.md)

10. [AI Engineering Architecture and User Feedback](references/books/ai-engineering/chapters/ch10.md) · [PDF p. 852](references/books/ai-engineering/references/pages/page-0852.md)

   > The last chapter in the book brings together the different concepts from this book to build an application end-to-end. The second part of the chapter is more product-focused, with discussions on how to design a user feedback system that helps you collect useful feedback while maintaining a good user experience.

   — [PDF p. 22](references/books/ai-engineering/references/pages/page-0022.md)


### [Designing Data-Intensive Applications](references/books/designing-data-intensive-applications/GUIA.md) — Martin Kleppmann

1. [Reliable, Scalable, and Maintainable Applications](references/books/designing-data-intensive-applications/chapters/ch01.md) · [PDF p. 17](references/books/designing-data-intensive-applications/references/pages/page-0017.md)

   > We start in Chapter 1 by discussing what we’re actually trying to achieve: reliability, scalability, and maintainability; how we need to think about them; and how we can achieve them.

   — [PDF p. 11](references/books/designing-data-intensive-applications/references/pages/page-0011.md) · [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

2. [Data Models and Query Languages](references/books/designing-data-intensive-applications/chapters/ch02.md) · [PDF p. 49](references/books/designing-data-intensive-applications/references/pages/page-0049.md)

   > In Chapter 2 we compare several different data models and query languages, and see how they are appropriate to different situations.

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

3. [Storage and Retrieval](references/books/designing-data-intensive-applications/chapters/ch03.md) · [PDF p. 102](references/books/designing-data-intensive-applications/references/pages/page-0102.md)

   > In Chapter 3 we talk about storage engines: how databases arrange data on disk so that we can find it again efficiently.

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

4. [Encoding and Evolution](references/books/designing-data-intensive-applications/chapters/ch04.md) · [PDF p. 155](references/books/designing-data-intensive-applications/references/pages/page-0155.md)

   > Chapter 4 turns to formats for data encoding (serialization) and evolution of schemas over time.

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

5. [Replication](references/books/designing-data-intensive-applications/chapters/ch05.md) · [PDF p. 203](references/books/designing-data-intensive-applications/references/pages/page-0203.md)

   > We will discuss three popular algorithms for replicating changes between nodes: single-leader, multi-leader, and leaderless replication.

   — [PDF p. 205](references/books/designing-data-intensive-applications/references/pages/page-0205.md)

6. [Partitioning](references/books/designing-data-intensive-applications/chapters/ch06.md) · [PDF p. 265](references/books/designing-data-intensive-applications/references/pages/page-0265.md)

   > In this chapter we will first look at different approaches for partitioning large datasets and observe how the indexing of data interacts with partitioning. We’ll then talk about rebalancing, which is necessary if you want to add or remove nodes in your cluster. Finally, we’ll get an overview of how databases route requests to the right partitions and execute queries.

   — [PDF p. 267](references/books/designing-data-intensive-applications/references/pages/page-0267.md)

7. [Transactions](references/books/designing-data-intensive-applications/chapters/ch07.md) · [PDF p. 293](references/books/designing-data-intensive-applications/references/pages/page-0293.md)

   > In this chapter, we will examine many examples of things that can go wrong, and explore the algorithms that databases use to guard against those issues. We will go especially deep in the area of concurrency control, discussing various kinds of race conditions that can occur and how databases implement isolation levels such as read committed, snapshot isolation, and serializability.

   — [PDF p. 296](references/books/designing-data-intensive-applications/references/pages/page-0296.md)

8. [The Trouble with Distributed Systems](references/books/designing-data-intensive-applications/chapters/ch08.md) · [PDF p. 361](references/books/designing-data-intensive-applications/references/pages/page-0361.md)

   > We then go into more detail on the problems with distributed systems (Chapter 8) and what it means to achieve consistency and consensus in a distributed system (Chapter 9).

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

9. [Consistency and Consensus](references/books/designing-data-intensive-applications/chapters/ch09.md) · [PDF p. 424](references/books/designing-data-intensive-applications/references/pages/page-0424.md)

   > We then go into more detail on the problems with distributed systems (Chapter 8) and what it means to achieve consistency and consensus in a distributed system (Chapter 9).

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

10. [Batch Processing](references/books/designing-data-intensive-applications/chapters/ch10.md) · [PDF p. 512](references/books/designing-data-intensive-applications/references/pages/page-0512.md)

   > In Chapter 10 we start with a batch processing approach to derived data, and we build upon it with stream processing in Chapter 11.

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

11. [Stream Processing](references/books/designing-data-intensive-applications/chapters/ch11.md) · [PDF p. 578](references/books/designing-data-intensive-applications/references/pages/page-0578.md)

   > In Chapter 10 we start with a batch processing approach to derived data, and we build upon it with stream processing in Chapter 11.

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)

12. [The Future of Data Systems](references/books/designing-data-intensive-applications/chapters/ch12.md) · [PDF p. 643](references/books/designing-data-intensive-applications/references/pages/page-0643.md)

   > Finally, in Chapter 12 we put everything together and discuss approaches for building reliable, scalable, and maintainable applications in the future.

   — [PDF p. 12](references/books/designing-data-intensive-applications/references/pages/page-0012.md)


### [Learning Domain-Driven Design](references/books/learning-domain-driven-design/GUIA.md) — Vlad Khononov

1. [Analyzing Business Domains](references/books/learning-domain-driven-design/chapters/ch01.md) · [PDF p. 29](references/books/learning-domain-driven-design/references/pages/page-0029.md)

   > Chapter 1 establishes the context of a software engineering project: the business domain, its goals, and how the software is intended to support them.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md)

2. [Discovering Domain Knowledge](references/books/learning-domain-driven-design/chapters/ch02.md) · [PDF p. 56](references/books/learning-domain-driven-design/references/pages/page-0056.md)

   > Chapter 2 introduces the notion of a “ubiquitous language”: domain-driven design’s practice for effective communication and knowledge sharing.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md)

3. [Managing Domain Complexity](references/books/learning-domain-driven-design/chapters/ch03.md) · [PDF p. 79](references/books/learning-domain-driven-design/references/pages/page-0079.md)

   > Chapter 3 discusses how to tackle the complexity of business domains and design the system’s high-level architectural components: bounded contexts.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md)

4. [Integrating Bounded Contexts](references/books/learning-domain-driven-design/chapters/ch04.md) · [PDF p. 109](references/books/learning-domain-driven-design/references/pages/page-0109.md)

   > Chapter 4 explores the different patterns of organizing the communication and integration between the bounded contexts.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md)

5. [Implementing Simple Business Logic](references/books/learning-domain-driven-design/chapters/ch05.md) · [PDF p. 136](references/books/learning-domain-driven-design/references/pages/page-0136.md)

   > Chapter 5 starts the discussion of business logic implementation patterns with two patterns addressing the cases of simple business logic.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md)

6. [Tackling Complex Business Logic](references/books/learning-domain-driven-design/chapters/ch06.md) · [PDF p. 155](references/books/learning-domain-driven-design/references/pages/page-0155.md)

   > Chapter 6 advances from simple to complex business logic and introduces the domain model pattern for tackling its complexity.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md)

7. [Modeling the Dimension of Time](references/books/learning-domain-driven-design/chapters/ch07.md) · [PDF p. 190](references/books/learning-domain-driven-design/references/pages/page-0190.md)

   > Chapter 7 adds the perspective of time and introduces an even more advanced way to model and implement business logic: the event-sourced domain model.

   — [PDF p. 12](references/books/learning-domain-driven-design/references/pages/page-0012.md) · [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

8. [Architectural Patterns](references/books/learning-domain-driven-design/chapters/ch08.md) · [PDF p. 219](references/books/learning-domain-driven-design/references/pages/page-0219.md)

   > Chapter 8 shifts the focus to a higher level and describes three architectural patterns for structuring components.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

9. [Communication Patterns](references/books/learning-domain-driven-design/chapters/ch09.md) · [PDF p. 258](references/books/learning-domain-driven-design/references/pages/page-0258.md)

   > Chapter 9 provides the patterns needed to orchestrate the work of the system’s components.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

10. [Design Heuristics](references/books/learning-domain-driven-design/chapters/ch10.md) · [PDF p. 288](references/books/learning-domain-driven-design/references/pages/page-0288.md)

   > Chapter 10 ties together the patterns discussed in the earlier chapters into a number of simple rules of thumb that streamline the process of making design decisions.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

11. [Evolving Design Decisions](references/books/learning-domain-driven-design/chapters/ch11.md) · [PDF p. 306](references/books/learning-domain-driven-design/references/pages/page-0306.md)

   > Chapter 11 explores software design from the perspective of time and how it is supposed to change and evolve through its lifespan.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

12. [EventStorming](references/books/learning-domain-driven-design/chapters/ch12.md) · [PDF p. 340](references/books/learning-domain-driven-design/references/pages/page-0340.md)

   > Chapter 12 introduces EventStorming: a low-tech workshop for effectively sharing knowledge, building shared understanding, and designing software.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

13. [Domain-Driven Design in the Real World](references/books/learning-domain-driven-design/chapters/ch13.md) · [PDF p. 368](references/books/learning-domain-driven-design/references/pages/page-0368.md)

   > Chapter 13 addresses the difficulties you may face when introducing domain-driven design to brownfield projects.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

14. [Microservices](references/books/learning-domain-driven-design/chapters/ch14.md) · [PDF p. 396](references/books/learning-domain-driven-design/references/pages/page-0396.md)

   > Chapter 14 discusses the relationship between the microservices architectural style and domain-driven design: where they differ and where they complement each other.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

15. [Event-Driven Architecture](references/books/learning-domain-driven-design/chapters/ch15.md) · [PDF p. 425](references/books/learning-domain-driven-design/references/pages/page-0425.md)

   > Chapter 15 explores domain-driven design patterns and tools in the context of the event-driven architecture.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)

16. [Data Mesh](references/books/learning-domain-driven-design/chapters/ch16.md) · [PDF p. 453](references/books/learning-domain-driven-design/references/pages/page-0453.md)

   > Chapter 16 shifts the discussion from operational systems to analytical data management systems and discusses the interplay between domain-driven design and the data mesh architecture.

   — [PDF p. 13](references/books/learning-domain-driven-design/references/pages/page-0013.md)


### [Fundamentals of Software Architecture](references/books/fundamentals-of-software-architecture/GUIA.md) — Mark Richards e Neal Ford

1. [Introduction](references/books/fundamentals-of-software-architecture/chapters/ch01.md) · [PDF p. 19](references/books/fundamentals-of-software-architecture/references/pages/page-0019.md)
2. [Architectural Thinking](references/books/fundamentals-of-software-architecture/chapters/ch02.md) · [PDF p. 40](references/books/fundamentals-of-software-architecture/references/pages/page-0040.md)

   > Being able to think like an architect first involves understanding what software architecture is and the differences between architecture and design. It then involves having a wide breadth of knowledge to see solutions and possibilities that others do not see; understanding the importance of business drivers and how they translate to architectural concerns; and understanding, analyzing, and reconciling trade-offs between various solutions and technologies. In this chapter, we explore these aspects of thinking like an architect.

   — [PDF p. 40](references/books/fundamentals-of-software-architecture/references/pages/page-0040.md)

3. [Modularity](references/books/fundamentals-of-software-architecture/chapters/ch03.md) · [PDF p. 75](references/books/fundamentals-of-software-architecture/references/pages/page-0075.md)
4. [Architectural Characteristics Defined](references/books/fundamentals-of-software-architecture/chapters/ch04.md) · [PDF p. 109](references/books/fundamentals-of-software-architecture/references/pages/page-0109.md)

   > In this chapter we’ll dive deeper into defining that term, as well as specific architectural characteristics.

   — [PDF p. 109](references/books/fundamentals-of-software-architecture/references/pages/page-0109.md)

5. [Identifying Architectural Characteristics](references/books/fundamentals-of-software-architecture/chapters/ch05.md) · [PDF p. 134](references/books/fundamentals-of-software-architecture/references/pages/page-0134.md)
6. [Measuring and Governing Architecture Characteristics](references/books/fundamentals-of-software-architecture/chapters/ch06.md) · [PDF p. 159](references/books/fundamentals-of-software-architecture/references/pages/page-0159.md)

   > This chapter focuses on concretely defining some of the more common architecture characteristics and discusses how to build governance mechanisms for them.

   — [PDF p. 159](references/books/fundamentals-of-software-architecture/references/pages/page-0159.md)

7. [The Scope of Architectural Characteristics](references/books/fundamentals-of-software-architecture/chapters/ch07.md) · [PDF p. 185](references/books/fundamentals-of-software-architecture/references/pages/page-0185.md)
8. [Component-Based Thinking](references/books/fundamentals-of-software-architecture/chapters/ch08.md) · [PDF p. 204](references/books/fundamentals-of-software-architecture/references/pages/page-0204.md)

   > In this chapter, we define logical components within software architecture, how to identify them, and how to arrive at an appropriate level of granularity through analyzing what’s known as cohesion (we define what that means a little later on in this chapter).

   — [PDF p. 204](references/books/fundamentals-of-software-architecture/references/pages/page-0204.md)

9. [Foundations](references/books/fundamentals-of-software-architecture/chapters/ch09.md) · [PDF p. 244](references/books/fundamentals-of-software-architecture/references/pages/page-0244.md)

   > We know you are anxious to get to the details of architecture styles and patterns, but first we must cover some fundamental and definitional material to set the proper context for later chapters.

   — [PDF p. 244](references/books/fundamentals-of-software-architecture/references/pages/page-0244.md)

10. [Layered Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch10.md) · [PDF p. 284](references/books/fundamentals-of-software-architecture/references/pages/page-0284.md)
11. [The Modular Monolith Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch11.md) · [PDF p. 305](references/books/fundamentals-of-software-architecture/references/pages/page-0305.md)

   > Thanks to the widespread adoption of domain-driven design (DDD), as well as increased focus on domain partitioning, the modular monolith architectural style has gained so much popularity since we wrote the first edition of this book in 2020 that we decided to add a chapter to the second edition describing (and rating) it.

   — [PDF p. 305](references/books/fundamentals-of-software-architecture/references/pages/page-0305.md)

12. [Pipeline Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch12.md) · [PDF p. 333](references/books/fundamentals-of-software-architecture/references/pages/page-0333.md)

   > While the examples in this chapter show low-level implementations of the pipeline architecture style, it can also be used for higher-level business applications.

   — [PDF p. 333](references/books/fundamentals-of-software-architecture/references/pages/page-0333.md)

13. [Microkernel Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch13.md) · [PDF p. 356](references/books/fundamentals-of-software-architecture/references/pages/page-0356.md)
14. [Service-Based Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch14.md) · [PDF p. 384](references/books/fundamentals-of-software-architecture/references/pages/page-0384.md)

   > Although Figure 14-1 illustrates the basic topology of this style, it can vary greatly, including using separate UIs and separate databases. This chapter will describe these topology variants in detail.

   — [PDF p. 384](references/books/fundamentals-of-software-architecture/references/pages/page-0384.md)

15. [Event-Driven Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch15.md) · [PDF p. 414](references/books/fundamentals-of-software-architecture/references/pages/page-0414.md)
16. [Space-Based Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch16.md) · [PDF p. 515](references/books/fundamentals-of-software-architecture/references/pages/page-0515.md)
17. [Orchestration-Driven Service-Oriented Architecture](references/books/fundamentals-of-software-architecture/chapters/ch17.md) · [PDF p. 571](references/books/fundamentals-of-software-architecture/references/pages/page-0571.md)
18. [Microservices Architecture](references/books/fundamentals-of-software-architecture/chapters/ch18.md) · [PDF p. 598](references/books/fundamentals-of-software-architecture/references/pages/page-0598.md)

   > In this chapter, we provide an overview of the important characteristics that set this architecture apart, both topologically and philosophically.

   — [PDF p. 598](references/books/fundamentals-of-software-architecture/references/pages/page-0598.md)

19. [Choosing the Appropriate Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch19.md) · [PDF p. 647](references/books/fundamentals-of-software-architecture/references/pages/page-0647.md)

   > However contextual the decision is, this chapter offers some general advice around choosing an appropriate architecture style.

   — [PDF p. 647](references/books/fundamentals-of-software-architecture/references/pages/page-0647.md)

20. [Architectural Patterns](references/books/fundamentals-of-software-architecture/chapters/ch20.md) · [PDF p. 670](references/books/fundamentals-of-software-architecture/references/pages/page-0670.md)

   > We provide a smattering of representative patterns in this chapter to contrast and provide context for the styles we’ve introduced in Part II of this book.

   — [PDF p. 671](references/books/fundamentals-of-software-architecture/references/pages/page-0671.md)

21. [Architectural Decisions](references/books/fundamentals-of-software-architecture/chapters/ch21.md) · [PDF p. 692](references/books/fundamentals-of-software-architecture/references/pages/page-0692.md)
22. [Analyzing Architecture Risk](references/books/fundamentals-of-software-architecture/chapters/ch22.md) · [PDF p. 726](references/books/fundamentals-of-software-architecture/references/pages/page-0726.md)

   > In this chapter, we show you some key techniques and practices for quantifying, assessing, and identifying risk, and introduce an activity called risk storming.

   — [PDF p. 726](references/books/fundamentals-of-software-architecture/references/pages/page-0726.md)

23. [Diagramming Architecture](references/books/fundamentals-of-software-architecture/chapters/ch23.md) · [PDF p. 755](references/books/fundamentals-of-software-architecture/references/pages/page-0755.md)
24. [Making Teams Effective](references/books/fundamentals-of-software-architecture/chapters/ch24.md) · [PDF p. 769](references/books/fundamentals-of-software-architecture/references/pages/page-0769.md)

   > In this chapter, we introduce some basic techniques for improving development teams’ effectiveness.

   — [PDF p. 769](references/books/fundamentals-of-software-architecture/references/pages/page-0769.md)

25. [Negotiation and Leadership Skills](references/books/fundamentals-of-software-architecture/chapters/ch25.md) · [PDF p. 806](references/books/fundamentals-of-software-architecture/references/pages/page-0806.md)

   > This book can’t make anyone an expert in negotiation and leadership overnight, but the techniques we introduce in this chapter are a good starting point.

   — [PDF p. 806](references/books/fundamentals-of-software-architecture/references/pages/page-0806.md)

26. [Architectural Intersections](references/books/fundamentals-of-software-architecture/chapters/ch26.md) · [PDF p. 837](references/books/fundamentals-of-software-architecture/references/pages/page-0837.md)

   > So far in this book, we’ve shown how to identify the critical characteristics an architecture must support, how to select the most appropriate architectural style for those characteristics and for the business problem, how to make effective architecture decisions, and how to lead and guide development teams through implementing the architecture. However, for an architecture to work, it must also be aligned with other facets of the technical and business environment. We call these alignments the intersections of architecture.

   — [PDF p. 837](references/books/fundamentals-of-software-architecture/references/pages/page-0837.md)

27. [The Laws of Software Architecture, Revisited](references/books/fundamentals-of-software-architecture/chapters/ch27.md) · [PDF p. 868](references/books/fundamentals-of-software-architecture/references/pages/page-0868.md)

   > In this brief chapter, we’ll revisit these laws in light of the examples we’ve shown and point out some nuances about trade-off analysis.

   — [PDF p. 868](references/books/fundamentals-of-software-architecture/references/pages/page-0868.md)


### [Computer Security: Principles and Practice](references/books/computer-security/GUIA.md) — William Stallings e Lawrie Brown

1. [Overview](references/books/computer-security/chapters/ch01.md) · [PDF p. 37](references/books/computer-security/references/pages/page-0037.md)

   > This chapter provides an overview of computer security. We begin with a discussion of what we mean by computer security.

   — [PDF p. 37](references/books/computer-security/references/pages/page-0037.md)

2. [Cryptographic Tools](references/books/computer-security/chapters/ch02.md) · [PDF p. 81](references/books/computer-security/references/pages/page-0081.md)
3. [User Authentication](references/books/computer-security/chapters/ch03.md) · [PDF p. 131](references/books/computer-security/references/pages/page-0131.md)
4. [Access Control](references/books/computer-security/chapters/ch04.md) · [PDF p. 188](references/books/computer-security/references/pages/page-0188.md)

   > We begin this chapter with an overview of some important concepts. Next we look at four widely used techniques for implementing access control policies. We then turn to a broader perspective of the overall management of access control using identity, credentials, and attributes. Finally, the concept of a trust framework is introduced.

   — [PDF p. 191](references/books/computer-security/references/pages/page-0191.md)

5. [Database and Data Center Security](references/books/computer-security/chapters/ch05.md) · [PDF p. 246](references/books/computer-security/references/pages/page-0246.md)

   > This chapter looks at the unique security issues that relate to databases. The focus of this chapter is on relational databases.

   — [PDF p. 246](references/books/computer-security/references/pages/page-0246.md)

6. [Malicious Software](references/books/computer-security/chapters/ch06.md) · [PDF p. 293](references/books/computer-security/references/pages/page-0293.md)

   > This chapter examines the wide spectrum of malware threats and countermeasures.

   — [PDF p. 298](references/books/computer-security/references/pages/page-0298.md)

7. [Denial-of-Service Attacks](references/books/computer-security/chapters/ch07.md) · [PDF p. 372](references/books/computer-security/references/pages/page-0372.md)

   > This chapter explores denial-of-service attacks, their definition, the various forms they take, and defenses against them.

   — [PDF p. 373](references/books/computer-security/references/pages/page-0373.md)

8. [Intrusion Detection](references/books/computer-security/chapters/ch08.md) · [PDF p. 417](references/books/computer-security/references/pages/page-0417.md)

   > This chapter covers the subject of intrusions. First, we examine the nature of intruders and how they attack; then we look at strategies for detecting intrusions.

   — [PDF p. 418](references/books/computer-security/references/pages/page-0418.md)

9. [Firewalls and Intrusion Prevention Systems](references/books/computer-security/chapters/ch09.md) · [PDF p. 481](references/books/computer-security/references/pages/page-0481.md)
10. [Buffer Overflow](references/books/computer-security/chapters/ch10.md) · [PDF p. 542](references/books/computer-security/references/pages/page-0542.md)

   > This chapter focuses on how a buffer overflow occurs and what methods can be used to prevent or detect its occurrence.

   — [PDF p. 543](references/books/computer-security/references/pages/page-0543.md)

11. [Software Security](references/books/computer-security/chapters/ch11.md) · [PDF p. 598](references/books/computer-security/references/pages/page-0598.md)

   > This chapter explores the general topic of software security. We introduce a simple model of a computer program that helps identify where security concerns may occur.

   — [PDF p. 599](references/books/computer-security/references/pages/page-0599.md)

12. [Operating System Security](references/books/computer-security/chapters/ch12.md) · [PDF p. 656](references/books/computer-security/references/pages/page-0656.md)
13. [Cloud and IoT Security](references/books/computer-security/chapters/ch13.md) · [PDF p. 724](references/books/computer-security/references/pages/page-0724.md)

   > This chapter begins with an overview of the concepts of cloud computing followed by a discussion of cloud security. Then, the chapter examines the concepts of IoT and closes with a discussion of IoT security.

   — [PDF p. 725](references/books/computer-security/references/pages/page-0725.md)

14. [IT Security Management and Risk Assessment](references/books/computer-security/chapters/ch14.md) · [PDF p. 786](references/books/computer-security/references/pages/page-0786.md)

   > In this chapter and the next, we will look at the process of how to best select and implement these measures to effectively address an organization’s security requirements.

   — [PDF p. 786](references/books/computer-security/references/pages/page-0786.md)

15. [IT Security Controls, Plans, and Procedures](references/books/computer-security/chapters/ch15.md) · [PDF p. 831](references/books/computer-security/references/pages/page-0831.md)

   > This chapter continues the examination of IT security management. We survey the range of management, operational, and technical controls or safeguards available that can be used to improve security of IT systems and processes.

   — [PDF p. 831](references/books/computer-security/references/pages/page-0831.md)

16. [Physical and Infrastructure Security](references/books/computer-security/chapters/ch16.md) · [PDF p. 867](references/books/computer-security/references/pages/page-0867.md)

   > This chapter is concerned with physical security and with some overlapping areas of premises security. We survey a number of threats to physical security and a number of approaches to prevention, mitigation, and recovery.

   — [PDF p. 868](references/books/computer-security/references/pages/page-0868.md)

17. [Human Resources Security](references/books/computer-security/chapters/ch17.md) · [PDF p. 903](references/books/computer-security/references/pages/page-0903.md)

   > This chapter covers a number of topics that, for want of a better term, we categorize as human resources security.

   — [PDF p. 903](references/books/computer-security/references/pages/page-0903.md)

18. [Security Auditing](references/books/computer-security/chapters/ch18.md) · [PDF p. 942](references/books/computer-security/references/pages/page-0942.md)

   > We begin with an overall look at the security auditing architecture and how this relates to the companion activity of intrusion detection. Next, we discuss the various aspects of audit trails, also known as audit logs. We then discuss the analysis of audit data.

   — [PDF p. 943](references/books/computer-security/references/pages/page-0943.md)

19. [Legal and Ethical Aspects](references/books/computer-security/chapters/ch19.md) · [PDF p. 994](references/books/computer-security/references/pages/page-0994.md)
20. [Symmetric Encryption and Message Confidentiality](references/books/computer-security/chapters/ch20.md) · [PDF p. 1044](references/books/computer-security/references/pages/page-1044.md)

   > This chapter begins with a look at a general model for the symmetric encryption process; this will enable us to understand the context within which the algorithms are used.

   — [PDF p. 1045](references/books/computer-security/references/pages/page-1045.md)

21. [Public-Key Cryptography and Message Authentication](references/books/computer-security/chapters/ch21.md) · [PDF p. 1097](references/books/computer-security/references/pages/page-1097.md)

   > This chapter provides technical detail on the topics introduced in Sections 2.2 through 2.4.

   — [PDF p. 1098](references/books/computer-security/references/pages/page-1098.md)

22. [Internet Security Protocols and Standards](references/books/computer-security/chapters/ch22.md) · [PDF p. 1148](references/books/computer-security/references/pages/page-1148.md)

   > This chapter looks at some of the most widely used and important Internet security protocols and standards.

   — [PDF p. 1148](references/books/computer-security/references/pages/page-1148.md)

23. [Internet Authentication Applications](references/books/computer-security/chapters/ch23.md) · [PDF p. 1198](references/books/computer-security/references/pages/page-1198.md)

   > This chapter examines some of the authentication functions that have been developed to support network-based authentication and digital signatures.

   — [PDF p. 1198](references/books/computer-security/references/pages/page-1198.md)

24. [Wireless Network Security](references/books/computer-security/chapters/ch24.md) · [PDF p. 1225](references/books/computer-security/references/pages/page-1225.md)

   > This chapter begins with a general overview of wireless security issues. We then focus on the relatively new area of mobile device security, examining threats and countermeasures for mobile devices used in the enterprise.

   — [PDF p. 1226](references/books/computer-security/references/pages/page-1226.md)


### [OWASP Application Security Verification Standard 5.0.0](references/books/owasp-asvs/GUIA.md) — OWASP Foundation

[Índice das 80 seções](references/books/owasp-asvs/references/INDEX.md)

- [V1 Encoding and Sanitization](references/books/owasp-asvs/references/source/ASVS/V1.1.md)
- [V2 Validation and Business Logic](references/books/owasp-asvs/references/source/ASVS/V2.1.md)
- [V3 Web Frontend Security](references/books/owasp-asvs/references/source/ASVS/V3.1.md)
- [V4 API and Web Service](references/books/owasp-asvs/references/source/ASVS/V4.1.md)
- [V5 File Handling](references/books/owasp-asvs/references/source/ASVS/V5.1.md)
- [V6 Authentication](references/books/owasp-asvs/references/source/ASVS/V6.1.md)
- [V7 Session Management](references/books/owasp-asvs/references/source/ASVS/V7.1.md)
- [V8 Authorization](references/books/owasp-asvs/references/source/ASVS/V8.1.md)
- [V9 Self-contained Tokens](references/books/owasp-asvs/references/source/ASVS/V9.1.md)
- [V10 OAuth and OIDC](references/books/owasp-asvs/references/source/ASVS/V10.1.md)
- [V11 Cryptography](references/books/owasp-asvs/references/source/ASVS/V11.1.md)
- [V12 Secure Communication](references/books/owasp-asvs/references/source/ASVS/V12.1.md)
- [V13 Configuration](references/books/owasp-asvs/references/source/ASVS/V13.1.md)
- [V14 Data Protection](references/books/owasp-asvs/references/source/ASVS/V14.1.md)
- [V15 Secure Coding and Architecture](references/books/owasp-asvs/references/source/ASVS/V15.1.md)
- [V16 Security Logging and Error Handling](references/books/owasp-asvs/references/source/ASVS/V16.1.md)
- [V17 WebRTC](references/books/owasp-asvs/references/source/ASVS/V17.1.md)

Abra os guias das fontes escolhidas. Os livros trazem capítulos, PDFs, busca e grafo nas próprias pastas. Para localizar evidência, use a [busca técnica em SQLite e Graphify](references/acervo-tecnico.md) ou navegue pelo [grafo do acervo técnico](graphify-out/graph.html). Para os livros, cite título, capítulo e página física. Para o OWASP ASVS, cite a versão, o ID e o nível do requisito e confira a linha do Markdown.
