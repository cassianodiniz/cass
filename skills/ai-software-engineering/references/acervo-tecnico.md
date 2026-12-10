# Consulta ao acervo técnico

## Escolha as fontes pelo problema

Abra o guia de cada fonte escolhida. Os livros têm `GUIA.md` em `references/books/`. O sumário e o índice dão o nome do capítulo ou requisito, os assuntos e o caminho para ler. Confirme no Markdown da fonte. Para conferir a edição ou um detalhe visual, consulte o [PDF ou recorte disponível](midia-no-drive.md). Busque siglas, termos em inglês e traduções usuais.

| Pergunta | Onde buscar primeiro | Onde complementar |
|---|---|---|
| Onde separar domínios, por que modularizar e quando dividir o serviço? | **Learning Domain-Driven Design**, capítulos 1–4 e 14, e **Fundamentals of Software Architecture**, capítulos 3–7, 11, 18 e 19. | **DDIA**, capítulos 5–9 e 11, se a separação mudar garantias de dados. |
| Como publicar evento sem perder consistência com a gravação? | **DDIA**, capítulos 7, 9, 11 e 12. | **Learning Domain-Driven Design**, comunicação entre componentes e integração de contextos. |
| Vale usar agente, fluxo explícito ou equipe hierárquica? | **AI Engineering**, capítulos 6 e 10, e **AI Agents: The Definitive Guide**, capítulos 1–3 para controle, planejamento e coordenação, e 5–7 para contratos, execução e implantação. | **AI Agents: The Definitive Guide**, capítulo 11, para custo e eficiência. |
| Como avaliar RAG, ações, custo e risco em produção? | **AI Engineering**, capítulos 3–6 e 9–10. | **Computer Security**, capítulos 3–4, 11, 13–15 e 18, para permissões, isolamento, riscos e auditoria. |
| Como transformar traces ruins em evals confiáveis? | **Evals for AI Engineers**, capítulos 3–5 para taxonomia, rubrica e juiz, 7–8 para RAG e ferramentas, e 9–11 para regressão e monitoramento. | **AI Engineering**, capítulos 3–4 para métodos de avaliação e vieses, 6 para diagnóstico de RAG e 10 para feedback de produção. |
| Como praticar TDD, refatorar com segurança ou estabilizar a suíte de CI? | **Learning Test-Driven Development**, capítulos 1–3 para red-green-refactor, 4–7 para modularização, 10–12 para erros, redesign e independência dos testes, 13 para matriz de CI e 14 para acoplamento. | **Fundamentals of Software Architecture** quando o acoplamento afeta fronteiras e atributos de qualidade. **Evals for AI Engineers** se parte do comportamento for probabilística. |
| Que controle de uma aplicação web preciso verificar e como comprovar seu atendimento? | [OWASP ASVS 5.0.0](books/owasp-asvs/GUIA.md), pelo ID e nível do requisito. | **Computer Security**, para entender o mecanismo e os limites do controle. |

Essas rotas são pontos de partida. Para um termo novo ou uma pergunta aberta, busque em todo o acervo disponível e examine os candidatos por fonte. Se o tema for estrito, comece pela fonte escolhida e amplie quando a primeira resposta deixar uma lacuna importante.

Para encontrar um livro pelo título ou pelo autor, consulte o [catálogo da biblioteca](library.json).

## Busque e confira

Da raiz de `ai-software-engineering`, rode a busca local. As variantes cobrem o vocabulário de cada fonte. Sem `--source`, o script consulta os livros da área e o OWASP ASVS.

```bash
python3 scripts/search_library.py "outbox transacional" --variant "transactional outbox" \
  --variant "consumidor idempotente" --variant "exactly-once" \
  --source designing-data-intensive-applications
```

Use `--list` para checar disponibilidade. Se o SQLite estiver indisponível, consulte diretamente o capítulo ou requisito pelo [catálogo da biblioteca](library.json) e identifique a edição usada. A edição em inglês de Nicole Koenigstein contém 12 capítulos. Confira as páginas físicas no guia do livro.

`results` são candidatos do SQLite, agrupados por fonte. Quando há Graphify, `graph.connections` lista relações e `graph.pages` aponta para arquivos de origem conferíveis. O estado `graph_candidates` indica que a consulta encontrou apenas pistas no grafo. Abra os trechos úteis e compare o texto, a edição, os pressupostos e a unidade de análise. Se o índice falhar, tente os termos separadamente e use o sumário ou o conteúdo local da fonte.

## Junte a evidência

1. Dê primeiro a orientação que responde à pergunta. Quando o usuário descrever um caso, ligue a orientação ao requisito ou ao modo de falha que ele informou. Para estudo, explique o mecanismo e dê um exemplo ou um contraexemplo que dê para conferir.
2. Diga como as fontes se complementam ou divergem. Um livro pode definir a garantia e outro descrever como aplicá-la. Se houver tensão, mostre o cenário, a premissa e a consequência de seguir cada orientação. Quando duas fontes usarem definições diferentes, explicite a diferença antes de compará-las.
3. Cite título, capítulo e página física do PDF. Para o OWASP ASVS, cite versão, ID e nível do requisito, como `v5.0.0-1.2.4` (L1), com a linha do Markdown indicado. Separe o que consta de cada fonte da aplicação que você está propondo. Se faltar evidência ou uma edição estiver incompleta, diga qual ponto ficou aberto. Se a pergunta depender de informação recente que a biblioteca não traz, explicite a lacuna.
