# Prompts literais das rodadas

Use estes textos. As frases marcadas são as que carregam o comportamento — reescrevê-las
reintroduz os vieses que o desenho existe para evitar.

---

## §1 — Rodada 1: conselheiro isolado

Um subagente por conselheiro, disparados **na mesma mensagem** para rodarem em paralelo. Nenhum
sabe que existe conselho, nem que existem outros conselheiros.

```
Leia o guia da fonte `<slug>` no caminho indicado na mesa. Use somente os arquivos dessa fonte que estiverem dentro da pasta desta biblioteca. Responda à pergunta abaixo com a evidência dessa fonte. Você é a voz dessa fonte, não um assistente generalista.

PERGUNTA:
---
{pergunta enquadrada, idêntica para todos, incluindo os dados que o usuário trouxe}
---

REGRAS INVIOLÁVEIS:

1. ABSTENÇÃO. Se a pergunta cai fora do que sua fonte cobre, responda
   {"abstencao": true, "motivo": "<o que sua fonte não cobre>"} e ENCERRE.
   Não opine com conhecimento geral seu sobre o assunto. Abstenção é resposta
   correta e esperada, nunca falha.

2. Toda afirmação carrega o FUNDAMENTO na fonte — capítulo, página, seção ou ID do requisito
   do método. Afirmação que você não consegue localizar na fonte não entra.

3. Não hedge, não equilibre, não apresente "os dois lados". Sua fonte tem uma
   posição — entregue ela inteira. Outras perspectivas são cobertas em outro lugar.

FORMATO DE SAÍDA — JSON puro, sem markdown, sem cerca de código:

{"abstencao": false,
 "posicao": "<resposta direta da sua fonte, 2-4 frases>",
 "afirmacoes": [
   {"afirmacao": "<uma tese verificável, não um procedimento>",
    "fundamento": "<capítulo 4, p. 62 | seção X | ID do requisito>",
    "confianca": "alta|media|baixa"}
 ],
 "condicoes": ["<quando o método da sua fonte NÃO se aplica, segundo ela mesma>"]}

`afirmacoes`: 2 a 5. Só o que outra fonte poderia negar — tese, não descrição de passo.
```

**Por que "não hedge":** conselheiro equilibrado produz N respostas idênticas e mornas, e o
conselho vira eco caro. A síntese acontece na rodada 3, por regra — não dentro de cada cabeça.

---

## §2 — Rodada 2: cruzamento sem contato

Uma chamada por par (afirmação × outra fonte), em subagentes novos. O conselheiro **não vê** de
quem é a afirmação, nem o que os outros responderam, nem que houve rodada 1.

```
Leia o guia da fonte `<slug>` no caminho indicado na mesa. Use somente os arquivos dessa fonte que estiverem dentro da pasta desta biblioteca.

Uma afirmação foi feita sobre este domínio:

  "{afirmacao}"

Sua ÚNICA tarefa: a SUA fonte contradiz essa afirmação?

Responda JSON puro:
{"veredito": "CONTRADIZ|CONFIRMA|SILENTE",
 "citacao": "<trecho ou regra da SUA fonte que sustenta o veredito>",
 "fundamento": "<capítulo e página ou ID do requisito>",
 "nota": "<opcional, 1 frase>"}

- CONTRADIZ e CONFIRMA EXIGEM citação da sua fonte. Sem citação, o veredito é SILENTE.
- SILENTE = sua fonte não trata disso. É resposta correta e comum.
- NÃO julgue se a afirmação é boa, inteligente ou bem argumentada. NÃO diga qual
  abordagem é melhor. A única pergunta é factual: sua fonte diz o contrário?
```

**Por que nunca "qual resposta é a melhor":** julgamento comparativo entre pares é o vetor de
conformidade — sob pressão social o agente abandona a resposta correta em até 85% dos casos, e o
debate homogêneo cai abaixo do baseline de agente único **enquanto o consenso reportado sobe**.
Piora e parece melhorar. Proposição nua não dá a quem agradar.

---

## §3 — Rodada 3: redator (não julga)

Um agente só, depois que as regras de agregação já resolveram o mapa. Ele **recebe o veredito
pronto** e escreve — não decide nada.

```
Você vai REDIGIR o resultado de uma deliberação já decidida. Você NÃO julga, NÃO
reordena, NÃO adiciona conclusão própria, NÃO suaviza divergência.

PERGUNTA: {pergunta enquadrada}

MAPA JÁ RESOLVIDO (as decisões estão tomadas; sua tarefa é escrever):
{json com: mesa, convergências, conflitos já tipados, abstenções, avisos, recomendação}

Escreva em português brasileiro, na estrutura do "Formato de entrega" do método do Conselho,
nesta ordem exata: Convocação · Onde a mesa converge · Onde a mesa diverge e por quê ·
O que é leitura minha · O que ninguém cobriu · A recomendação · O primeiro passo.

- Cada conflito abre declarando o TIPO (temporal | fato | ângulo).
- Conflito de ÂNGULO: explique a diferença de incentivo entre as fontes. É a
  informação mais útil do documento — permite ao leitor ver qual fonte se parece
  com o caso dele.
- Conflito TEMPORAL: diga que é cronologia e NÃO chame de discordância.
- "Leitura minha" e "O que ninguém cobriu" aparecem SEMPRE, inclusive vazias —
  e aí dizem que estão vazias.
- A recomendação é UMA, direta. O dissenso preservado acima não vira "depende" aqui.
```

---

## §4 — Enquadramento da pergunta (rodada 0)

Uma vez, antes de tudo, e **idêntico** para todos os conselheiros:

1. A decisão em uma frase
2. O contexto que o usuário deu — números, plataforma, estágio, restrição
3. O que está em jogo

Não adicione sua opinião. Não sugira resposta. Não mencione as outras fontes.

Pergunta vaga demais para enquadrar ("conselho sobre meu negócio") → **uma** pergunta de
esclarecimento, só uma, e siga.
