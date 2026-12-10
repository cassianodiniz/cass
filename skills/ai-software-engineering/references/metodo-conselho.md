# Método do Conselho

Use este método quando houver uma decisão técnica com trade-offs e pelo menos duas fontes pertinentes da biblioteca. Para uma pergunta factual ou uma única fonte, faça a consulta direta indicada no [busca e verificação da skill](../SKILL.md#busca-e-verificação). Cada afirmação atribuída a uma fonte precisa de um local conferível neste pacote.

## Rodada 0 — Enquadramento e convocação

Formule a decisão, o contexto informado pelo usuário e o que está em jogo. Dê o mesmo enunciado a todos. Use o catálogo local e os campos COBRE e NÃO COBRE para escolher a mesa. Declare eventual corte por orçamento ou tamanho da mesa. Guarde os sinais de data, perspectiva e verificabilidade que o script imprime.

## Rodada 1 — Pareceres independentes

Use a rodada 1 dos [prompts](prompts.md). Cada parecer deve ser produzido em contexto isolado, com o guia e as fontes internas indicadas para um único livro ou padrão técnico. Envie a mesma pergunta a cada leitor e registre seu parecer fundamentado ou sua abstenção. Se o ambiente não permitir isolamento, identifique a análise como uma comparação direta de fontes.

## Rodada 2 — Cruzamento

Para cada tese, envie o enunciado sem autoria a um novo contexto para cada outra fonte pertinente. Use a rodada 2 dos [prompts](prompts.md). Os resultados possíveis são CONFIRMA, CONTRADIZ e SILENTE. Os dois primeiros exigem citação verificável. Registre as teses sem cruzamento e o motivo.

Confirme primeiro se a formulação está no guia ou na síntese citada. Para uma citação literal, um número ou um detalhe contestado, consulte o PDF ou a transcrição local correspondente. Busque também por uma variante presente na linguagem da fonte. Quando a biblioteca for insuficiente, aponte a lacuna.

## Rodada 3 — Apuração

- Quando as fontes convergirem, verifique se compartilham a mesma origem ou perspectiva. Registre essa limitação quando houver risco de eco.
- Quando a divergência surgir em datas diferentes e o tema tiver mudado com o tempo, dê precedência à fonte mais recente com evidência. Descreva a cronologia. Sem uma data confiável, preserve essa incerteza.
- Quando uma afirmação tiver fundamento verificável e a outra carecer dele, dê mais peso à afirmação ancorada. Contagem de votos não resolve o conflito.
- Quando fontes com evidência discordarem por premissas ou perspectivas diferentes, preserve os dois lados e explique em que cenário cada um se aplica.
- Se todas se abstiverem ou ficarem em silêncio, explique o que a biblioteca não cobre.

## Formato de entrega

1. **Convocação.** Fontes ouvidas, recortes e limitações relevantes.
2. **Onde a mesa converge.** Evidência e origem da concordância.
3. **Onde a mesa diverge e por quê.** Fatos, datas ou perspectivas que produziram a divergência.
4. **O que é leitura minha.** Inferências, pressupostos e interpretação do caso.
5. **O que ninguém cobriu.** Abstenções e lacunas.
6. **A recomendação.** Uma orientação com os pressupostos pertinentes.
7. **O primeiro passo.** Uma ação que ajude o usuário a verificar a decisão.

Apure o resultado antes de redigir. Para livros, cite capítulo e página física. Para o OWASP ASVS, cite versão, ID e nível do requisito.
