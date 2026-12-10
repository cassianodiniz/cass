# Designing Data-Intensive Applications

Martin Kleppmann. *The Big Ideas Behind Reliable, Scalable, and Maintainable Systems*. O’Reilly Media · 906 physical pages · 12 numbered chapters.

Execute `python3 scripts/search_book.py "<pergunta>" --json --comprehensive --graph` para localizar passagens e relações. Abra a página indicada e cite título, capítulo e página física. Use o PDF em inglês para verificar detalhes de fórmulas, tabelas e exemplos.

Consulte o [original em inglês no Drive](https://drive.google.com/file/d/1ugghp1-21-92qzRv4mE-N1ewn9kgHMc2/view?usp=drivesdk), o [índice de seções](references/INDEX.md), o [grafo](graphify-out/graph.html) e a [revisão de cobertura](reports/source-coverage.md).

## Chapter Index

1. [Reliable, Scalable, and Maintainable Applications](chapters/ch01.md) · [PDF p. 17](references/pages/page-0017.md)

   > We start in Chapter 1 by discussing what we’re actually trying to achieve: reliability, scalability, and maintainability; how we need to think about them; and how we can achieve them.

   — Martin Kleppmann, [PDF p. 11](references/pages/page-0011.md) · [PDF p. 12](references/pages/page-0012.md)

2. [Data Models and Query Languages](chapters/ch02.md) · [PDF p. 49](references/pages/page-0049.md)

   > In Chapter 2 we compare several different data models and query languages, and see how they are appropriate to different situations.

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

3. [Storage and Retrieval](chapters/ch03.md) · [PDF p. 102](references/pages/page-0102.md)

   > In Chapter 3 we talk about storage engines: how databases arrange data on disk so that we can find it again efficiently.

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

4. [Encoding and Evolution](chapters/ch04.md) · [PDF p. 155](references/pages/page-0155.md)

   > Chapter 4 turns to formats for data encoding (serialization) and evolution of schemas over time.

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

5. [Replication](chapters/ch05.md) · [PDF p. 203](references/pages/page-0203.md)

   > We will discuss three popular algorithms for replicating changes between nodes: single-leader, multi-leader, and leaderless replication.

   — Martin Kleppmann, [PDF p. 205](references/pages/page-0205.md)

6. [Partitioning](chapters/ch06.md) · [PDF p. 265](references/pages/page-0265.md)

   > In this chapter we will first look at different approaches for partitioning large datasets and observe how the indexing of data interacts with partitioning. We’ll then talk about rebalancing, which is necessary if you want to add or remove nodes in your cluster. Finally, we’ll get an overview of how databases route requests to the right partitions and execute queries.

   — Martin Kleppmann, [PDF p. 267](references/pages/page-0267.md)

7. [Transactions](chapters/ch07.md) · [PDF p. 293](references/pages/page-0293.md)

   > In this chapter, we will examine many examples of things that can go wrong, and explore the algorithms that databases use to guard against those issues. We will go especially deep in the area of concurrency control, discussing various kinds of race conditions that can occur and how databases implement isolation levels such as read committed, snapshot isolation, and serializability.

   — Martin Kleppmann, [PDF p. 296](references/pages/page-0296.md)

8. [The Trouble with Distributed Systems](chapters/ch08.md) · [PDF p. 361](references/pages/page-0361.md)

   > We then go into more detail on the problems with distributed systems (Chapter 8) and what it means to achieve consistency and consensus in a distributed system (Chapter 9).

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

9. [Consistency and Consensus](chapters/ch09.md) · [PDF p. 424](references/pages/page-0424.md)

   > We then go into more detail on the problems with distributed systems (Chapter 8) and what it means to achieve consistency and consensus in a distributed system (Chapter 9).

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

10. [Batch Processing](chapters/ch10.md) · [PDF p. 512](references/pages/page-0512.md)

   > In Chapter 10 we start with a batch processing approach to derived data, and we build upon it with stream processing in Chapter 11.

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

11. [Stream Processing](chapters/ch11.md) · [PDF p. 578](references/pages/page-0578.md)

   > In Chapter 10 we start with a batch processing approach to derived data, and we build upon it with stream processing in Chapter 11.

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

12. [The Future of Data Systems](chapters/ch12.md) · [PDF p. 643](references/pages/page-0643.md)

   > Finally, in Chapter 12 we put everything together and discuss approaches for building reliable, scalable, and maintainable applications in the future.

   — Martin Kleppmann, [PDF p. 12](references/pages/page-0012.md)

## Referências por assunto

[Glossário](glossary.md) · [Decisões](patterns.md) · [Consultas rápidas](cheatsheet.md) · [Tabelas e figuras](facts/tabelas.md)
