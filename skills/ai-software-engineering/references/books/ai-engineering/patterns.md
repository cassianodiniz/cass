# Padrões para aplicação

## Avaliação antes de uma escolha de modelo

Defina o que precisa funcionar no produto e inclua os componentes da aplicação na avaliação. Use métricas, dados e critérios adequados ao usuário. Benchmarks públicos ajudam a reduzir a lista, e testes da própria tarefa dão evidência para a escolha final. [Model selection, PDF p. 355](references/pages/page-0355.md) · [Evaluation pipeline, PDF p. 393](references/pages/page-0393.md)

## Prompting, RAG e finetuning

Parta de um prompt com uma tarefa clara e teste exemplos representativos. Adicione recuperação quando falte informação de referência atual ou específica. Considere finetuning para problemas persistentes de comportamento ou aderência ao formato. Um modelo adaptado ainda pode consumir contexto recuperado. [Práticas de prompting, PDF p. 431](references/pages/page-0431.md) · [RAG, PDF p. 498](references/pages/page-0498.md) · [Finetuning and RAG, PDF p. 611](references/pages/page-0611.md) · [PDF p. 616](references/pages/page-0616.md)

## Diagnóstico de inferência

Separe prefill e decode e meça latência inicial, velocidade de geração e throughput sob carga. Considere caching, batching, quantização e outras otimizações à luz do gargalo observado no sistema e do impacto na avaliação. [Prefill e decode, PDF p. 781](references/pages/page-0781.md) · [Métricas, PDF p. 784](references/pages/page-0784.md) · [Batching, PDF p. 836](references/pages/page-0836.md)

## Governança no caminho da requisição

Delimite o que cada entrada e ferramenta pode influenciar. Use guardrails antes e depois da inferência, mantenha o controle de acesso no gateway e acompanhe chamadas e efeitos externos com traces. [Instruction hierarchy, PDF p. 485](references/pages/page-0485.md) · [Guardrails, PDF p. 856](references/pages/page-0856.md) · [Gateway, PDF p. 869](references/pages/page-0869.md) · [Traces, PDF p. 888](references/pages/page-0888.md)

## Feedback ligado a uma ação

Registre reformulações, edições e respostas preferidas com contexto suficiente para interpretar o sinal. Examine como o desenho da coleta muda o significado dos rótulos. [Feedback, PDF p. 895](references/pages/page-0895.md) · [Reformulação, PDF p. 899](references/pages/page-0899.md) · [Viés da interface, PDF p. 920](references/pages/page-0920.md)
