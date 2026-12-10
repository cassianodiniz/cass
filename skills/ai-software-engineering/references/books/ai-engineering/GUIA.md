# AI Engineering

Chip Huyen. *Building Applications with Foundation Models*. O’Reilly · 991 physical pages · 10 numbered chapters.

Execute `python3 scripts/search_book.py "<pergunta>" --json --comprehensive --graph` para localizar passagens e relações. Abra a página indicada e cite título, capítulo e página física. Use o PDF em inglês para verificar detalhes de fórmulas, tabelas e exemplos.

Consulte o [original em inglês no Drive](https://drive.google.com/file/d/1sMkJlHhTL4B82snygYrALHaX5ePiIhkg/view?usp=drivesdk), o [índice de seções](references/INDEX.md), o [grafo](graphify-out/graph.html) e a [revisão de cobertura](reports/source-coverage.md).

## Chapter Index

1. [Introduction to Building AI Applications with Foundation Models](chapters/ch01.md) · [PDF p. 32](references/pages/page-0032.md)

   > Before deciding to build an AI application, it’s necessary to understand what this process involves and answer questions such as: Is this application necessary? Is AI needed? Do I have to build this application myself? The first chapter of the book helps you answer these questions. It also covers a range of successful use cases to give a sense of what foundation models can do.

   — Chip Huyen, [PDF p. 19](references/pages/page-0019.md)

2. [Understanding Foundation Models](chapters/ch02.md) · [PDF p. 119](references/pages/page-0119.md)

   > Chapter 2 analyzes the making of a foundation model and the design decisions with significant impacts on downstream applications, including its training data recipe, model architectures and scales, and how the model is trained to align to human preference. It then discusses how a model generates a response, which helps explain the model’s seemingly baffling behaviors, like inconsistency and hallucinations. Changing the generation setting of a model is also often a cheap and easy way to significantly boost the model’s performance.

   — Chip Huyen, [PDF p. 20](references/pages/page-0020.md)

3. [Evaluation Methodology](chapters/ch03.md) · [PDF p. 232](references/pages/page-0232.md)

   > Once you’ve committed to building an application with foundation models, evaluation will be an integral part of every step along the way. Evaluation is one of the hardest, if not the hardest, challenges of AI engineering. This book dedicates two chapters, Chapters 3 and 4, to explore different evaluation methods and how to use them to create a reliable and systematic evaluation pipeline for your application.

   — Chip Huyen, [PDF p. 20](references/pages/page-0020.md)

4. [Evaluate AI Systems](chapters/ch04.md) · [PDF p. 315](references/pages/page-0315.md)

   > Once you’ve committed to building an application with foundation models, evaluation will be an integral part of every step along the way. Evaluation is one of the hardest, if not the hardest, challenges of AI engineering. This book dedicates two chapters, Chapters 3 and 4, to explore different evaluation methods and how to use them to create a reliable and systematic evaluation pipeline for your application.

   — Chip Huyen, [PDF p. 20](references/pages/page-0020.md)

5. [Prompt Engineering](chapters/ch05.md) · [PDF p. 416](references/pages/page-0416.md)

   > Chapter 5 covers prompt engineering, starting with what a prompt is, why prompt engineering works, and prompt engineering best practices. It then discusses how bad actors can exploit your application with prompt attacks and how to defend your application against them.

   — Chip Huyen, [PDF p. 21](references/pages/page-0021.md)

6. [RAG and Agents](chapters/ch06.md) · [PDF p. 494](references/pages/page-0494.md)

   > Chapter 6 explores why context is important for a model to generate accurate responses. It zooms into two major application patterns for context construction: RAG and agentic. The RAG pattern is better understood and has proven to work well in production. On the other hand, while the agentic pattern promises to be much more powerful, it’s also more complex and is still being explored.

   — Chip Huyen, [PDF p. 21](references/pages/page-0021.md)

7. [Finetuning](chapters/ch07.md) · [PDF p. 594](references/pages/page-0594.md)

   > Chapter 7 is about how to adapt a model to an application by changing the model itself with finetuning. Due to the scale of foundation models, native model finetuning is memory-intensive, and many techniques are developed to allow finetuning better models with less memory. The chapter covers different finetuning approaches, supplemented by a more experimental approach: model merging. This chapter contains a more technical section that shows how to calculate the memory footprint of a model.

   — Chip Huyen, [PDF p. 21](references/pages/page-0021.md)

8. [Dataset Engineering](chapters/ch08.md) · [PDF p. 694](references/pages/page-0694.md)

   > The next chapter is all about data, including data acquisition, data annotations, data synthesis, and data processing. Many of the topics discussed in Chapter 8 are relevant beyond finetuning, including the question of what data quality means and how to evaluate the quality of your data.

   — Chip Huyen, [PDF p. 21](references/pages/page-0021.md) · [PDF p. 22](references/pages/page-0022.md)

9. [Inference Optimization](chapters/ch09.md) · [PDF p. 773](references/pages/page-0773.md)

   > If Chapters 5 to 8 are about improving a model’s quality, Chapter 9 is about making its inference cheaper and faster. It discusses optimization both at the model level and inference service level. If you’re using a model API—i.e., someone else hosts your model for you—this API will likely take care of inference optimization for you. However, if you host the model yourself— either an open source model or a model developed in-house—you’ll need to implement many of the techniques discussed in this chapter.

   — Chip Huyen, [PDF p. 22](references/pages/page-0022.md)

10. [AI Engineering Architecture and User Feedback](chapters/ch10.md) · [PDF p. 852](references/pages/page-0852.md)

   > The last chapter in the book brings together the different concepts from this book to build an application end-to-end. The second part of the chapter is more product-focused, with discussions on how to design a user feedback system that helps you collect useful feedback while maintaining a good user experience.

   — Chip Huyen, [PDF p. 22](references/pages/page-0022.md)

## Consulta por assunto

[Glossário](glossary.md) · [Padrões](patterns.md) · [Consulta rápida](cheatsheet.md) · [Tabelas e valores](facts/tabelas.md)

- [Chapter 1](chapters/ch01.md) · Foundation models, AI engineering stack, Planning AI applications, Multimodal models
- [Chapter 2](chapters/ch02.md) · Transformer architecture, Scaled dot-product attention, Mixture of experts, Supervised finetuning, Preference finetuning, Reinforcement learning from human feedback, Temperature, Structured outputs, Test time compute
- [Chapter 3](chapters/ch03.md) · Evaluation methodology, Perplexity, Functional correctness, Semantic similarity, AI as a judge, Comparative evaluation
- [Chapter 4](chapters/ch04.md) · Model selection, Evaluation criteria, Evaluation pipeline, Benchmark contamination, Instruction-following capability
- [Chapter 5](chapters/ch05.md) · Prompt engineering, Few-shot prompting, Context length, Prompt versioning, Defensive prompt engineering, Instruction hierarchy
- [Chapter 6](chapters/ch06.md) · Retrieval-augmented generation, Retrieval algorithms, Chunking, Reranking, Query rewriting, Contextual retrieval, Structured-data RAG, Agent planning, ReAct, Reflexion, Agent memory
- [Chapter 7](chapters/ch07.md) · Finetuning, Parameter-efficient finetuning, LoRA, Model merging, Quantization
- [Chapter 8](chapters/ch08.md) · Dataset engineering, Data quality, Data coverage, Data synthesis, Data deduplication, Model distillation
- [Chapter 9](chapters/ch09.md) · Inference optimization, Time to first token, Time per output token, Model bandwidth utilization, Prefill and decode, Speculative decoding, KV cache, FlashAttention, Continuous batching, Prompt caching, Tensor parallelism, Pipeline parallelism
- [Chapter 10](chapters/ch10.md) · Model gateway, Guardrails, Monitoring and observability, User feedback, Implicit feedback, Feedback design
