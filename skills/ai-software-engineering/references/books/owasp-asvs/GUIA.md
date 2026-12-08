# OWASP Application Security Verification Standard 5.0.0

Use esta referência para escolher requisitos de segurança de aplicações e APIs, conferir o nível de cada controle e planejar a evidência de verificação. A edição de referência é a 5.0.0, de maio de 2025, conforme o guia que acompanha a cópia local.

Abra o [índice com 17 capítulos e 80 seções](references/INDEX.md). Os links levam diretamente aos Markdown em inglês. Para encontrar um requisito, use o ID curto, como `1.2.4`, ou o ID com versão, como `v5.0.0-1.2.4`.

```bash
python3 scripts/search_book.py "injeção SQL" --graph
python3 scripts/search_book.py "v5.0.0-8.2.2" --graph
```

A busca local cruza o índice SQLite FTS5 com o [grafo Graphify](graphify-out/graph.html). Confira o texto do requisito na linha indicada e cite a versão, o ID e o nível. Ao avaliar um sistema, registre qual evidência mostra o atendimento ao controle no escopo examinado.

[Conferência das fontes](reports/source-coverage.md) · [Relatório do grafo](graphify-out/GRAPH_REPORT.md)
