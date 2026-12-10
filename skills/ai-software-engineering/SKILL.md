---
name: ai-software-engineering
description: Use quando o usuário chamar /ai-software-engineering ou quiser consultar livros e padrões técnicos locais sobre arquitetura de software, dados, segurança defensiva, RAG, agentes, evals, testes e UX.
---

# AI Software Engineering

Use as fontes da biblioteca abaixo. Os títulos dos capítulos e seções ajudam a navegar pelo acervo.

## Busca e verificação

1. Da raiz da skill, use Python 3.10 ou mais recente e execute `python3 scripts/search_library.py "<termo ou pergunta>"`. A busca consulta o SQLite e o Graphify das fontes. Use `--variant` para sinônimos, siglas e termos em inglês ou português. Use `--source` quando a pergunta indicar uma fonte específica. [Grafo do acervo](graphify-out/graph.html)
2. Abra o Markdown dos resultados relevantes e confira se o trecho sustenta a afirmação. Se a busca trouxer pouca evidência, tente termos mais específicos e consulte os índices dos livros ou do OWASP ASVS. Confira [o PDF ou o recorte no Drive](references/midia-no-drive.md) quando a edição ou um detalhe visual importar.
3. Cruze as fontes pertinentes e explique em que condições elas se complementam ou divergem. Cite livro, capítulo e página física. Para o OWASP ASVS, cite versão, ID e nível do requisito. Aponte os limites da evidência encontrada.

Para decisões com trade-offs e mais de uma fonte pertinente, siga o [método do Conselho](references/metodo-conselho.md). Use `python3 scripts/convocar.py --catalogo` para ver as fontes e `python3 scripts/convocar.py --mesa slug1,slug2` para conferir a mesa.

## Biblioteca

### [AI Engineering](references/books/ai-engineering/GUIA.md) — Chip Huyen

1. [Chapter 1, Introduction to Building AI Applications with Foundation Models](references/books/ai-engineering/chapters/ch01.md) · PDF p. 32
2. [Chapter 2, Understanding Foundation Models](references/books/ai-engineering/chapters/ch02.md) · PDF p. 119
3. [Chapter 3, Evaluation Methodology](references/books/ai-engineering/chapters/ch03.md) · PDF p. 232
4. [Chapter 4, Evaluate AI Systems](references/books/ai-engineering/chapters/ch04.md) · PDF p. 315
5. [Chapter 5, Prompt Engineering](references/books/ai-engineering/chapters/ch05.md) · PDF p. 416
6. [Chapter 6, RAG and Agents](references/books/ai-engineering/chapters/ch06.md) · PDF p. 494
7. [Chapter 7, Finetuning](references/books/ai-engineering/chapters/ch07.md) · PDF p. 594
8. [Chapter 8, Dataset Engineering](references/books/ai-engineering/chapters/ch08.md) · PDF p. 694
9. [Chapter 9, Inference Optimization](references/books/ai-engineering/chapters/ch09.md) · PDF p. 773
10. [Chapter 10, AI Engineering Architecture and User Feedback](references/books/ai-engineering/chapters/ch10.md) · PDF p. 852

### [Evals for AI Engineers](references/books/evals-for-ai-engineers/GUIA.md) — Shreya Shankar e Hamel Husain

1. [Chapter 1, Introduction](references/books/evals-for-ai-engineers/chapters/ch01.md) · PDF p. 18
2. [Chapter 2, LLMs and Evaluation Basics](references/books/evals-for-ai-engineers/chapters/ch02.md) · PDF p. 40
3. [Chapter 3, Error Analysis](references/books/evals-for-ai-engineers/chapters/ch03.md) · PDF p. 68
4. [Chapter 4, Collaborative Evaluation Practices](references/books/evals-for-ai-engineers/chapters/ch04.md) · PDF p. 97
5. [Chapter 5, Implementing Automated Evaluators](references/books/evals-for-ai-engineers/chapters/ch05.md) · PDF p. 129
6. [Chapter 6, Evaluating Multi-Turn Conversations](references/books/evals-for-ai-engineers/chapters/ch06.md) · PDF p. 162
7. [Chapter 7, Evaluating Retrieval-Augmented Generation](references/books/evals-for-ai-engineers/chapters/ch07.md) · PDF p. 178
8. [Chapter 8, Evaluating Tool Use and Complex Agents](references/books/evals-for-ai-engineers/chapters/ch08.md) · PDF p. 200
9. [Chapter 9, Continuous Integration and Deployment for LLM Agents](references/books/evals-for-ai-engineers/chapters/ch09.md) · PDF p. 225
10. [Chapter 10, Interfaces for Human Review](references/books/evals-for-ai-engineers/chapters/ch10.md) · PDF p. 248
11. [Chapter 11, Data Analysis for Traces](references/books/evals-for-ai-engineers/chapters/ch11.md) · PDF p. 277
12. [Chapter 12, Improving LLM Agents](references/books/evals-for-ai-engineers/chapters/ch12.md) · PDF p. 287

### [Designing Data-Intensive Applications](references/books/designing-data-intensive-applications/GUIA.md) — Martin Kleppmann

1. [Chapter 1, Reliable, Scalable, and Maintainable Applications](references/books/designing-data-intensive-applications/chapters/ch01.md) · PDF p. 17
2. [Chapter 2, Data Models and Query Languages](references/books/designing-data-intensive-applications/chapters/ch02.md) · PDF p. 49
3. [Chapter 3, Storage and Retrieval](references/books/designing-data-intensive-applications/chapters/ch03.md) · PDF p. 102
4. [Chapter 4, Encoding and Evolution](references/books/designing-data-intensive-applications/chapters/ch04.md) · PDF p. 155
5. [Chapter 5, Replication](references/books/designing-data-intensive-applications/chapters/ch05.md) · PDF p. 203
6. [Chapter 6, Partitioning](references/books/designing-data-intensive-applications/chapters/ch06.md) · PDF p. 265
7. [Chapter 7, Transactions](references/books/designing-data-intensive-applications/chapters/ch07.md) · PDF p. 293
8. [Chapter 8, The Trouble with Distributed Systems](references/books/designing-data-intensive-applications/chapters/ch08.md) · PDF p. 361
9. [Chapter 9, Consistency and Consensus](references/books/designing-data-intensive-applications/chapters/ch09.md) · PDF p. 424
10. [Chapter 10, Batch Processing](references/books/designing-data-intensive-applications/chapters/ch10.md) · PDF p. 512
11. [Chapter 11, Stream Processing](references/books/designing-data-intensive-applications/chapters/ch11.md) · PDF p. 578
12. [Chapter 12, The Future of Data Systems](references/books/designing-data-intensive-applications/chapters/ch12.md) · PDF p. 643

### [Computer Security: Principles and Practice](references/books/computer-security/GUIA.md) — William Stallings e Lawrie Brown

1. [Chapter 1, Overview](references/books/computer-security/chapters/ch01.md) · PDF p. 37
2. [Chapter 2, Cryptographic Tools](references/books/computer-security/chapters/ch02.md) · PDF p. 81
3. [Chapter 3, User Authentication](references/books/computer-security/chapters/ch03.md) · PDF p. 131
4. [Chapter 4, Access Control](references/books/computer-security/chapters/ch04.md) · PDF p. 188
5. [Chapter 5, Database and Data Center Security](references/books/computer-security/chapters/ch05.md) · PDF p. 246
6. [Chapter 6, Malicious Software](references/books/computer-security/chapters/ch06.md) · PDF p. 293
7. [Chapter 7, Denial-of-Service Attacks](references/books/computer-security/chapters/ch07.md) · PDF p. 372
8. [Chapter 8, Intrusion Detection](references/books/computer-security/chapters/ch08.md) · PDF p. 417
9. [Chapter 9, Firewalls and Intrusion Prevention Systems](references/books/computer-security/chapters/ch09.md) · PDF p. 481
10. [Chapter 10, Buffer Overflow](references/books/computer-security/chapters/ch10.md) · PDF p. 542
11. [Chapter 11, Software Security](references/books/computer-security/chapters/ch11.md) · PDF p. 598
12. [Chapter 12, Operating System Security](references/books/computer-security/chapters/ch12.md) · PDF p. 656
13. [Chapter 13, Cloud and IoT Security](references/books/computer-security/chapters/ch13.md) · PDF p. 724
14. [Chapter 14, IT Security Management and Risk Assessment](references/books/computer-security/chapters/ch14.md) · PDF p. 786
15. [Chapter 15, IT Security Controls, Plans, and Procedures](references/books/computer-security/chapters/ch15.md) · PDF p. 831
16. [Chapter 16, Physical and Infrastructure Security](references/books/computer-security/chapters/ch16.md) · PDF p. 867
17. [Chapter 17, Human Resources Security](references/books/computer-security/chapters/ch17.md) · PDF p. 903
18. [Chapter 18, Security Auditing](references/books/computer-security/chapters/ch18.md) · PDF p. 942
19. [Chapter 19, Legal and Ethical Aspects](references/books/computer-security/chapters/ch19.md) · PDF p. 994
20. [Chapter 20, Symmetric Encryption and Message Confidentiality](references/books/computer-security/chapters/ch20.md) · PDF p. 1044
21. [Chapter 21, Public-Key Cryptography and Message Authentication](references/books/computer-security/chapters/ch21.md) · PDF p. 1097
22. [Chapter 22, Internet Security Protocols and Standards](references/books/computer-security/chapters/ch22.md) · PDF p. 1148
23. [Chapter 23, Internet Authentication Applications](references/books/computer-security/chapters/ch23.md) · PDF p. 1198
24. [Chapter 24, Wireless Network Security](references/books/computer-security/chapters/ch24.md) · PDF p. 1225

### [Fundamentals of Software Architecture](references/books/fundamentals-of-software-architecture/GUIA.md) — Mark Richards e Neal Ford

1. [Chapter 1, Introduction](references/books/fundamentals-of-software-architecture/chapters/ch01.md) · PDF p. 19
2. [Chapter 2, Architectural Thinking](references/books/fundamentals-of-software-architecture/chapters/ch02.md) · PDF p. 40
3. [Chapter 3, Modularity](references/books/fundamentals-of-software-architecture/chapters/ch03.md) · PDF p. 75
4. [Chapter 4, Architectural Characteristics Defined](references/books/fundamentals-of-software-architecture/chapters/ch04.md) · PDF p. 109
5. [Chapter 5, Identifying Architectural Characteristics](references/books/fundamentals-of-software-architecture/chapters/ch05.md) · PDF p. 134
6. [Chapter 6, Measuring and Governing Architecture Characteristics](references/books/fundamentals-of-software-architecture/chapters/ch06.md) · PDF p. 159
7. [Chapter 7, The Scope of Architectural Characteristics](references/books/fundamentals-of-software-architecture/chapters/ch07.md) · PDF p. 185
8. [Chapter 8, Component-Based Thinking](references/books/fundamentals-of-software-architecture/chapters/ch08.md) · PDF p. 204
9. [Chapter 9, Foundations](references/books/fundamentals-of-software-architecture/chapters/ch09.md) · PDF p. 244
10. [Chapter 10, Layered Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch10.md) · PDF p. 284
11. [Chapter 11, The Modular Monolith Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch11.md) · PDF p. 305
12. [Chapter 12, Pipeline Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch12.md) · PDF p. 333
13. [Chapter 13, Microkernel Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch13.md) · PDF p. 356
14. [Chapter 14, Service-Based Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch14.md) · PDF p. 384
15. [Chapter 15, Event-Driven Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch15.md) · PDF p. 414
16. [Chapter 16, Space-Based Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch16.md) · PDF p. 515
17. [Chapter 17, Orchestration-Driven Service-Oriented Architecture](references/books/fundamentals-of-software-architecture/chapters/ch17.md) · PDF p. 571
18. [Chapter 18, Microservices Architecture](references/books/fundamentals-of-software-architecture/chapters/ch18.md) · PDF p. 598
19. [Chapter 19, Choosing the Appropriate Architecture Style](references/books/fundamentals-of-software-architecture/chapters/ch19.md) · PDF p. 647
20. [Chapter 20, Architectural Patterns](references/books/fundamentals-of-software-architecture/chapters/ch20.md) · PDF p. 670
21. [Chapter 21, Architectural Decisions](references/books/fundamentals-of-software-architecture/chapters/ch21.md) · PDF p. 692
22. [Chapter 22, Analyzing Architecture Risk](references/books/fundamentals-of-software-architecture/chapters/ch22.md) · PDF p. 726
23. [Chapter 23, Diagramming Architecture](references/books/fundamentals-of-software-architecture/chapters/ch23.md) · PDF p. 755
24. [Chapter 24, Making Teams Effective](references/books/fundamentals-of-software-architecture/chapters/ch24.md) · PDF p. 769
25. [Chapter 25, Negotiation and Leadership Skills](references/books/fundamentals-of-software-architecture/chapters/ch25.md) · PDF p. 806
26. [Chapter 26, Architectural Intersections](references/books/fundamentals-of-software-architecture/chapters/ch26.md) · PDF p. 837
27. [Chapter 27, The Laws of Software Architecture, Revisited](references/books/fundamentals-of-software-architecture/chapters/ch27.md) · PDF p. 868

### [Learning Domain-Driven Design](references/books/learning-domain-driven-design/GUIA.md) — Vlad Khononov

1. [Chapter 1, Analyzing Business Domains](references/books/learning-domain-driven-design/chapters/ch01.md) · PDF p. 29
2. [Chapter 2, Discovering Domain Knowledge](references/books/learning-domain-driven-design/chapters/ch02.md) · PDF p. 56
3. [Chapter 3, Managing Domain Complexity](references/books/learning-domain-driven-design/chapters/ch03.md) · PDF p. 79
4. [Chapter 4, Integrating Bounded Contexts](references/books/learning-domain-driven-design/chapters/ch04.md) · PDF p. 109
5. [Chapter 5, Implementing Simple Business Logic](references/books/learning-domain-driven-design/chapters/ch05.md) · PDF p. 136
6. [Chapter 6, Tackling Complex Business Logic](references/books/learning-domain-driven-design/chapters/ch06.md) · PDF p. 155
7. [Chapter 7, Modeling the Dimension of Time](references/books/learning-domain-driven-design/chapters/ch07.md) · PDF p. 190
8. [Chapter 8, Architectural Patterns](references/books/learning-domain-driven-design/chapters/ch08.md) · PDF p. 219
9. [Chapter 9, Communication Patterns](references/books/learning-domain-driven-design/chapters/ch09.md) · PDF p. 258
10. [Chapter 10, Design Heuristics](references/books/learning-domain-driven-design/chapters/ch10.md) · PDF p. 288
11. [Chapter 11, Evolving Design Decisions](references/books/learning-domain-driven-design/chapters/ch11.md) · PDF p. 306
12. [Chapter 12, EventStorming](references/books/learning-domain-driven-design/chapters/ch12.md) · PDF p. 340
13. [Chapter 13, Domain-Driven Design in the Real World](references/books/learning-domain-driven-design/chapters/ch13.md) · PDF p. 368
14. [Chapter 14, Microservices](references/books/learning-domain-driven-design/chapters/ch14.md) · PDF p. 396
15. [Chapter 15, Event-Driven Architecture](references/books/learning-domain-driven-design/chapters/ch15.md) · PDF p. 425
16. [Chapter 16, Data Mesh](references/books/learning-domain-driven-design/chapters/ch16.md) · PDF p. 453

### [Learning Test-Driven Development](references/books/learning-test-driven-development/GUIA.md) — Saleem Siddiqui

0. [Chapter 0, Introduction and Setup](references/books/learning-test-driven-development/chapters/ch00.md) · PDF p. 33
1. [Chapter 1, The Money Problem](references/books/learning-test-driven-development/chapters/ch01.md) · PDF p. 43
2. [Chapter 2, Multicurrency Money](references/books/learning-test-driven-development/chapters/ch02.md) · PDF p. 61
3. [Chapter 3, Portfolio](references/books/learning-test-driven-development/chapters/ch03.md) · PDF p. 75
4. [Chapter 4, Separation of Concerns](references/books/learning-test-driven-development/chapters/ch04.md) · PDF p. 87
5. [Chapter 5, Packages and Modules in Go](references/books/learning-test-driven-development/chapters/ch05.md) · PDF p. 95
6. [Chapter 6, Modules in JavaScript](references/books/learning-test-driven-development/chapters/ch06.md) · PDF p. 105
7. [Chapter 7, Modules in Python](references/books/learning-test-driven-development/chapters/ch07.md) · PDF p. 121
8. [Chapter 8, Evaluating a Portfolio](references/books/learning-test-driven-development/chapters/ch08.md) · PDF p. 127
9. [Chapter 9, Currencies, Currencies, Everywhere](references/books/learning-test-driven-development/chapters/ch09.md) · PDF p. 137
10. [Chapter 10, Error Handling](references/books/learning-test-driven-development/chapters/ch10.md) · PDF p. 147
11. [Chapter 11, Banking on Redesign](references/books/learning-test-driven-development/chapters/ch11.md) · PDF p. 161
12. [Chapter 12, Test Order](references/books/learning-test-driven-development/chapters/ch12.md) · PDF p. 187
13. [Chapter 13, Continuous Integration](references/books/learning-test-driven-development/chapters/ch13.md) · PDF p. 199
14. [Chapter 14, Retrospective](references/books/learning-test-driven-development/chapters/ch14.md) · PDF p. 225

### [AI Agents: The Definitive Guide](references/books/ai-agents-definitive-guide/GUIA.md) — Nicole Koenigstein

1. [Chapter 1, From LLMs to Agents: The Foundational Blueprint](references/books/ai-agents-definitive-guide/chapters/ch01.md) · PDF p. 22
2. [Chapter 2, Architectures and Patterns: Planning, Reactivity, and Multi-Agent Systems](references/books/ai-agents-definitive-guide/chapters/ch02.md) · PDF p. 56
3. [Chapter 3, Advanced Planning, Reasoning, and Scalable Execution in Agents](references/books/ai-agents-definitive-guide/chapters/ch03.md) · PDF p. 101
4. [Chapter 4, Models Behind the Agents: Capabilities and Optimization](references/books/ai-agents-definitive-guide/chapters/ch04.md) · PDF p. 147
5. [Chapter 5, From Prototypes to Production: Contracts, Tools, and Reliable Execution](references/books/ai-agents-definitive-guide/chapters/ch05.md) · PDF p. 185
6. [Chapter 6, Secure Execution and Tool Governance](references/books/ai-agents-definitive-guide/chapters/ch06.md) · PDF p. 220
7. [Chapter 7, Deploying Agents in Real Products](references/books/ai-agents-definitive-guide/chapters/ch07.md) · PDF p. 254
8. [Chapter 8, Foundational Evaluation and Operational Observation of Agentic Systems](references/books/ai-agents-definitive-guide/chapters/ch08.md) · PDF p. 303
9. [Chapter 9, Customized and Advanced Evaluation of Agentic Systems](references/books/ai-agents-definitive-guide/chapters/ch09.md) · PDF p. 340
10. [Chapter 10, Agent Memory: How Persistence Turns Agents into Evolving Systems](references/books/ai-agents-definitive-guide/chapters/ch10.md) · PDF p. 375
11. [Chapter 11, From Compute to Cost: Designing Efficient Agentic Systems](references/books/ai-agents-definitive-guide/chapters/ch11.md) · PDF p. 421
12. [Chapter 12, Threat Modeling for AI Agents](references/books/ai-agents-definitive-guide/chapters/ch12.md) · PDF p. 457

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

### [Agile User Experience Design: A Practitioner’s Guide to Making It Work](references/books/agile-user-experience-design/GUIA.md) — Diana DeMarco Brown

1. [Chapter 1, Introduction to Agile](references/books/agile-user-experience-design/chapters/ch01.md) · PDF p. 14
2. [Chapter 2, Agile Methods + UX = Agile UX](references/books/agile-user-experience-design/chapters/ch02.md) · PDF p. 80
3. [Chapter 3, Case Studies](references/books/agile-user-experience-design/chapters/ch03.md) · PDF p. 134
4. [Chapter 4, Common Success Factors](references/books/agile-user-experience-design/chapters/ch04.md) · PDF p. 217
5. [Chapter 5, Frequently Asked Questions](references/books/agile-user-experience-design/chapters/ch05.md) · PDF p. 263
6. [Chapter 6, Using Agile Concepts for UX Teams](references/books/agile-user-experience-design/chapters/ch06.md) · PDF p. 288

### [Eye Tracking in User Experience Design](references/books/eye-tracking-in-user-experience-design/GUIA.md) — Jennifer Romano Bergstrom e Andrew Jonathan Schall (eds.)

1. [Chapter 1, Introduction to Eye Tracking](references/books/eye-tracking-in-user-experience-design/chapters/ch01.md) · PDF p. 22
2. [Chapter 2, Visual Search](references/books/eye-tracking-in-user-experience-design/chapters/ch02.md) · PDF p. 54
3. [Chapter 3, Usability Testing](references/books/eye-tracking-in-user-experience-design/chapters/ch03.md) · PDF p. 78
4. [Chapter 4, Physiological Response Measurements](references/books/eye-tracking-in-user-experience-design/chapters/ch04.md) · PDF p. 119
5. [Chapter 5, Forms and Surveys](references/books/eye-tracking-in-user-experience-design/chapters/ch05.md) · PDF p. 156
6. [Chapter 6, Information Architecture and Web Navigation](references/books/eye-tracking-in-user-experience-design/chapters/ch06.md) · PDF p. 192
7. [Chapter 7, Web Content](references/books/eye-tracking-in-user-experience-design/chapters/ch07.md) · PDF p. 223
8. [Chapter 8, E-commerce Websites](references/books/eye-tracking-in-user-experience-design/chapters/ch08.md) · PDF p. 253
9. [Chapter 9, Social Media](references/books/eye-tracking-in-user-experience-design/chapters/ch09.md) · PDF p. 291
10. [Chapter 10, Mobile](references/books/eye-tracking-in-user-experience-design/chapters/ch10.md) · PDF p. 343
11. [Chapter 11, Gaming](references/books/eye-tracking-in-user-experience-design/chapters/ch11.md) · PDF p. 385
12. [Chapter 12, Older Adults](references/books/eye-tracking-in-user-experience-design/chapters/ch12.md) · PDF p. 410
13. [Chapter 13, Low Literacy Users](references/books/eye-tracking-in-user-experience-design/chapters/ch13.md) · PDF p. 432
14. [Chapter 14, The Future of Eye Tracking and User Experience](references/books/eye-tracking-in-user-experience-design/chapters/ch14.md) · PDF p. 456

### [Effective UI](references/books/effective-ui/GUIA.md) — Jonathan Anderson, John McRee, Robb Wilson e equipe EffectiveUI

1. [Chapter 1, Building an Effective UI](references/books/effective-ui/chapters/ch01.md) · PDF p. 19
2. [Chapter 2, Building the Case for Better UX](references/books/effective-ui/chapters/ch02.md) · PDF p. 55
3. [Chapter 3, Effective Planning and Requirements](references/books/effective-ui/chapters/ch03.md) · PDF p. 93
4. [Chapter 4, Bringing Together a Team](references/books/effective-ui/chapters/ch04.md) · PDF p. 131
5. [Chapter 5, Getting the Business Perspective](references/books/effective-ui/chapters/ch05.md) · PDF p. 157
6. [Chapter 6, Getting to Know the User](references/books/effective-ui/chapters/ch06.md) · PDF p. 189
7. [Chapter 7, Initial Product Architecture](references/books/effective-ui/chapters/ch07.md) · PDF p. 223
8. [Chapter 8, The Iterative Development Process](references/books/effective-ui/chapters/ch08.md) · PDF p. 253
9. [Chapter 9, Release and Post-Release](references/books/effective-ui/chapters/ch09.md) · PDF p. 281

### [Design for How People Think: Using Brain Science to Build Better Products](references/books/design-for-how-people-think/GUIA.md) — John Whalen

1. [Chapter 1, The Six Minds of Experience](references/books/design-for-how-people-think/chapters/ch01.md) · PDF p. 25
2. [Chapter 2, In the Blink of an Eye: Vision, Attention, and Automaticity](references/books/design-for-how-people-think/chapters/ch02.md) · PDF p. 31
3. [Chapter 3, Wayfinding: Where Am I?](references/books/design-for-how-people-think/chapters/ch03.md) · PDF p. 41
4. [Chapter 4, Memory/Semantics](references/books/design-for-how-people-think/chapters/ch04.md) · PDF p. 53
5. [Chapter 5, Language: I Told You So](references/books/design-for-how-people-think/chapters/ch05.md) · PDF p. 63
6. [Chapter 6, Decision Making and Problem Solving: Enter Consciousness, Stage Left](references/books/design-for-how-people-think/chapters/ch06.md) · PDF p. 69
7. [Chapter 7, Emotion: Logical Decision Making Meets Its Match](references/books/design-for-how-people-think/chapters/ch07.md) · PDF p. 77
8. [Chapter 8, User Research: Contextual Interviews](references/books/design-for-how-people-think/chapters/ch08.md) · PDF p. 85
9. [Chapter 9, Vision: Are You Looking at Me?](references/books/design-for-how-people-think/chapters/ch09.md) · PDF p. 105
10. [Chapter 10, Language: Did They Just Say That?](references/books/design-for-how-people-think/chapters/ch10.md) · PDF p. 117
11. [Chapter 11, Wayfinding: How Do You Get There?](references/books/design-for-how-people-think/chapters/ch11.md) · PDF p. 125
12. [Chapter 12, Memory: Expectations and Filling in Gaps](references/books/design-for-how-people-think/chapters/ch12.md) · PDF p. 133
13. [Chapter 13, Decision Making: Following the Breadcrumbs](references/books/design-for-how-people-think/chapters/ch13.md) · PDF p. 143
14. [Chapter 14, Emotion: The Unspoken Reality](references/books/design-for-how-people-think/chapters/ch14.md) · PDF p. 151
15. [Chapter 15, Sense-Making](references/books/design-for-how-people-think/chapters/ch15.md) · PDF p. 163
16. [Chapter 16, Putting the Six Minds to Work: Appeal, Enhance, Awaken](references/books/design-for-how-people-think/chapters/ch16.md) · PDF p. 183
17. [Chapter 17, Succeed Fast, Succeed Often](references/books/design-for-how-people-think/chapters/ch17.md) · PDF p. 195
18. [Chapter 18, Now See What You’ve Done?](references/books/design-for-how-people-think/chapters/ch18.md) · PDF p. 207
19. [Chapter 19, How to Make a Better Human](references/books/design-for-how-people-think/chapters/ch19.md) · PDF p. 217

### [Designing Interfaces: Patterns for Effective Interaction Design](references/books/designing-interfaces/GUIA.md) — Jenifer Tidwell, Charles Brewer e Aynne Valencia

1. [Chapter 1, Designing for People](references/books/designing-interfaces/chapters/ch01.md) · PDF p. 21
2. [Chapter 2, Organizing the Content: Information Architecture and Application Structure](references/books/designing-interfaces/chapters/ch02.md) · PDF p. 47
3. [Chapter 3, Getting Around: Navigation, Signposts, and Wayfinding](references/books/designing-interfaces/chapters/ch03.md) · PDF p. 149
4. [Chapter 4, Layout of Screen Elements](references/books/designing-interfaces/chapters/ch04.md) · PDF p. 229
5. [Chapter 5, Visual Style and Aesthetics](references/books/designing-interfaces/chapters/ch05.md) · PDF p. 275
6. [Chapter 6, Mobile Interfaces](references/books/designing-interfaces/chapters/ch06.md) · PDF p. 315
7. [Chapter 7, Lists of Things](references/books/designing-interfaces/chapters/ch07.md) · PDF p. 355
8. [Chapter 8, Doing Things: Actions and Commands](references/books/designing-interfaces/chapters/ch08.md) · PDF p. 395
9. [Chapter 9, Showing Complex Data](references/books/designing-interfaces/chapters/ch09.md) · PDF p. 453
10. [Chapter 10, Getting Input from Users: Forms and Controls](references/books/designing-interfaces/chapters/ch10.md) · PDF p. 491
11. [Chapter 11, User Interface Systems and Atomic Design](references/books/designing-interfaces/chapters/ch11.md) · PDF p. 553
12. [Chapter 12, Beyond and Behind the Screen](references/books/designing-interfaces/chapters/ch12.md) · PDF p. 577
