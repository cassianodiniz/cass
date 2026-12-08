# Padrões para aplicação

## Analisar, medir e melhorar

Leia traces reais para identificar o que falha, agrupe observações em categorias, meça as categorias prioritárias e reavalie depois de mudar a aplicação. Inclua casos limítrofes e recodifique com a taxonomia refinada até que as categorias se estabilizem. [Ciclo de avaliação, PDF p. 34](references/pages/page-0034.md) · [Análise, PDF p. 72](references/pages/page-0072.md) · [Refinamento, PDF p. 91](references/pages/page-0091.md)

## Avaliar um avaliador

Alinhe os casos de Pass e Fail com rótulos humanos. Separe exemplos para escrever, ajustar e testar o judge. Use TPR e TNR de um conjunto de teste reservado para estimar o sucesso em produção e bootstrap para quantificar a incerteza. [Divisão dos dados, PDF p. 140](references/pages/page-0140.md) · [Estimativa, PDF p. 143](references/pages/page-0143.md) · [Bootstrap, PDF p. 148](references/pages/page-0148.md)

## Diagnosticar por estágio

Em conversas, identifique primeiro se a sessão cumpriu o objetivo e use os turnos para localizar a falha. Em RAG, verifique recuperação inicial, reranking e geração. Em ferramentas, acompanhe seleção, argumentos, execução e tratamento da saída. [Conversas, PDF p. 164](references/pages/page-0164.md) · [RAG, PDF p. 181](references/pages/page-0181.md) · [Ferramentas, PDF p. 205](references/pages/page-0205.md)

## Fazer a produção realimentar a avaliação

Use casos conhecidos no golden dataset para impedir regressões. Revise traces de produção para encontrar falhas novas, refine a rubrica ou avaliador e acrescente casos ao ciclo de CI. [Deploy gate, PDF p. 228](references/pages/page-0228.md) · [Ciclo, PDF p. 244](references/pages/page-0244.md)
