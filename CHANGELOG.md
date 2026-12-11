# Changelog — cass (antigo Titan)

## 4.12.0 — 2026-12-11

- Remove a AI Software Engineering do plugin.

## 4.11.0 — 2026-12-10

- Atualiza `ai-software-engineering` com cinco livros de UX, totalizando 13 livros e o OWASP ASVS. A busca textual usa os índices SQLite e os grafos incluídos na skill. Os PDFs e recortes dos novos livros ficam no Google Drive.

## 4.10.0 — 2026-12-08

- Adiciona `ai-software-engineering`, com oito livros técnicos em inglês, OWASP ASVS e busca local por SQLite e Graphify.

- Sincroniza com as versões de 02/12/2026 do repositório skills-cassiano: `spec-plan` passa a percorrer os controles de cada tela (teclado, falha antes de salvar, resposta perdida, gesto duplo, outra conta e dado velho) e registra isso na linha `Controls` do plano; `oq` fica com o texto curto; `aprender-com-a-sessao` ganha o padrão de pedido ao agente (escopo, objetivo, limites e saída esperada). `search` continua na versão anterior.

- Sincroniza `spec-plan` e `implementar` com as versões de 30/11/2026 do repositório skills-cassiano: o registro de decisões volta a ter o filtro de três condições (difícil de desfazer, surpreende sem contexto, fruto de escolha real) e a seção `## Superseded`; o valor que o dono aprova para uma tela e que sai do manual de design é escrito no critério daquela tela no plano, nunca no manual, e o revisor confere a tela contra esse critério; o plano de consertos ganha a coluna `Breaks`.

- Sincroniza `spec-plan`, `implementar`, `build-review`, `gpt-implementar`, `ask-me`, `auto-think`, `gpt-optimizer`, `writin-skills`, `otimizar-arquitetura` e `aprender-com-a-sessao` com as versões de 26/11/2026 do repositório skills-cassiano. Na `spec-plan`: protótipo HTML com fotos a 375, 768 e 1280 px antes do 1º sim (sem protótipo para troca de texto ou cor, esconder algo ou conserto visual); tarefas (`tasks.md`) com 2º sim; regras de segurança pela OWASP ASVS 5.0; novo script `validate_tasks.py`.
- Adiciona `issue` (salva trabalho para depois como issue e quebra planos em tarefas) e `oq` (reformula a última resposta em palavras simples). O plugin passa a ter 15 skills.
- README refeito do zero, com o fluxograma da `spec-plan` e o da construção e revisão (Mermaid, que o GitHub desenha) e a tabela do que cada script confere. Os desenhos antigos de `docs/*.svg` saem.
- `INSTALL.md`: o Codex CLI mínimo passa a 0.169 (o 0.165 recusa o `gpt-6.2-sol`).
- `search` fica na versão anterior: a versão local usa chaves e pastas pessoais. Ver `docs/auditoria-plugin.md`.

- `auto-think`, `gpt-optimizer`, `gpt-implementar` e o confronto compartilhado passam a usar o GPT Sol 6.2 (`gpt-6.2-sol`) no lugar do `gpt-6.1-sol`. Exige Codex CLI 0.169 ou mais novo (o 0.165 recusa o modelo).
- `spec-plan`: o desenho do plano sai de cima para baixo, com caixa de até quatro palavras, a ação escrita na seta e quatro cores fixas no modelo (começo, resultado, serviço de fora, passo comum); com mais de cinco caixas, elas são agrupadas em um bloco por lugar. `build-review`: o modelo do texto da PR deixa de sugerir cor para as setas, porque o desenho já chega pronto do plano.
- `ask-me`: quando o pedido é construir, mudar ou estudar algo num repositório de código, explora a área antes da primeira pergunta, pelo passo de exploração que a `spec-plan` já usa (`spec-plan/references/skills/improve-codebase-architecture`). A `ask-me` passa a depender desse arquivo da `spec-plan`.
- `ask-me`: o modelo do pedido final ganha ícones em seis campos (Objetivo, Pronto quando, Fazer, NÃO fazer, A seu critério, Suposições) e o bloco passa a ser descrito como "um único bloco no chat".
- `spec-plan`: antes de perguntar, olha as pull requests e issues abertas que tocam a área do pedido e avisa o usuário quando acha uma, para não planejar de novo o que já foi planejado.
- `writin-skills`: voltam, como referência interna da skill, o TDD de código (`references/tdd.md`, sem cabeçalho de skill, com `writing-good-tests.md`) e os guias de Codex e Gemini da writing-skills original (superpowers); as menções a skills que o plugin não tem foram retiradas. Os arquivos ficam só dentro da `writin-skills` e não são usados pelas outras skills.
- `writin-skills`: o botão "Abrir arquivo" fica sempre na página de mudança; o aplicativo que faz o botão funcionar é opcional (instalar e remover em `tools/abrir-projeto/README.md`) e o usuário escolhe em que pastas ele abre arquivos, listando-as em `pastas.txt`.
- Sincroniza `spec-plan`, `implementar`, `build-review` e `writin-skills` com as versões de 15/11/2026 do repositório skills-cassiano.
- `spec-plan`: o plano traz um desenho só, nas palavras do usuário (telas, pessoas, antes → depois), mostrado no pedido de sim e na PR; deixa de criar issue, e a PR em rascunho passa a ser o único item da feature (fecha a issue de origem, quando existe).
- `spec-plan`: quando o plano mexe em tela e o projeto tem manual de design, cada tela alterada ganha um critério citando as regras do manual com os valores; peça ou medida que o manual não tem vira pergunta ao usuário, com recomendação.
- `build-review`: modelo do texto da PR (`references/PR.md`), guardado em `pr.md` na pasta da feature e atualizado a cada fatia e a cada rodada de revisão; o GitHub só recebe no envio final.
- `implementar`: no passo das fotos, o revisor mede a tela (espaço entre linhas, alturas, textos, controles) e compara com o manual de design; medida errada em parte que a feature não criou nem alterou é anotada como já existente e não reprova a revisão.
- `writin-skills`: a página de trocas mostra a tradução por um ícone, dentro das caixas do que sai e do que entra; ganha ícone de copiar na linha de referência e botão "Abrir arquivo", que abre o arquivo da skill no aplicativo padrão por um aplicativo auxiliar (`tools/abrir-projeto`, instalado uma vez por máquina); depois de publicar, a página abre no navegador padrão.
- Sincroniza `spec-plan`, `implementar`, `gpt-implementar` e `build-review` com as versões de 12/11/2026 do repositório skills-cassiano.
- Sai o caminho antigo (`spec.md`/`tasks.md`, os `LEGACY.md` e os arquivos usados só por eles): a feature fica só com `plan.md` e `checks.md`. Créditos de licença passam para `CREDITS.md` em cada skill.
- `spec-plan`: antes da primeira pergunta, explora o código em volta do pedido com um agente auxiliar, quando a sessão ainda não leu aquele código. Três guias de arquitetura de Matt Pocock entram em `references/skills/` (desenho de módulos, exploração e vocabulário do domínio). O plano nomeia cada regra de outra área de que depende e onde ela mora; regra escrita em vários lugares vira pergunta ao usuário.
- `implementar`: quem constrói roda só os testes de cada fatia; a bateria completa roda na revisão, pelo Verifier da `build-review`, que vai até o fim mesmo com um teste falhando.
- `writin-skills`: roteiro para ajustar skill existente, com escada de testes em dois níveis (leitura; trabalho num repositório de mentira), sempre começando pela leitura. Sai o modelo de teste fixo. Nova referência da página de mudança de skill, para quando o usuário aplica a mudança à mão. A revisão independente passa a rodar no GPT pelo script da `gpt-optimizer`, que vai no plugin, e cai para um subagente do Claude quando o script falha.

## 4.9.0 — 2026-11-05

- Adiciona `design-critique`, preservada integralmente da pasta Design-1.2.0-v1 fornecida pelo autor.
- Sincroniza `spec-plan`, `implementar`, `gpt-implementar` e `build-review` com as versões instaladas do repositório skills-cassiano: núcleo Lean, compatibilidade LEGACY, delegação, referências, scripts e licenças.
- Atualiza apresentação das quatro entradas e inclui a nova skill no catálogo e na instalação. Desenhos anteriores continuam em docs como material histórico; as seções atualizadas apontam para as instruções atuais.


- `spec-plan`: um sim só, no fim do planejamento, em vez de um sim por documento. Mensagem de aprovação curta, com fluxograma Mermaid na spec, no pedido de sim e na PR. Cada frase do pedido vira critério, fora de escopo ou pergunta. As ferramentas de cada tarefa entram na mesma mensagem. Só para antes por custo, segurança ou comportamento.
- `implementar` e `gpt-implementar`: quem constrói conserta o próprio erro de teste e só para depois de 3 tentativas; falha de ambiente roda de novo uma vez; peça não listada pode ser estendida, só acrescentando e sem mudar os outros usos, com anotação em `tasks.md` e no commit; teste antigo que a spec aprovada mudou é atualizado no mesmo commit. O pedido de cada lote leva as notas de ambiente.
- `build-review` e `spec-plan`: conferidores com trechos da `tlc-spec-lean`. O `validate_state` lê só a linha `**Verdict**:`, confere as tabelas do relatório e responde 2 quando não há o que conferir; o `validate_spec` confere de fato os critérios de aceite e ignora blocos de código.
- README e desenhos da `spec-plan` e do fluxo principal refletem o sim único.

- `ask-me`: fechamento em uma única mensagem com o combinado, o prompt em caixa de código e uma só confirmação para executar, ajustar ou acionar outra skill. Removida a autorização separada para gerar o prompt; entrevista e modelo do pedido preservados.
- README: fluxograma inicial aprovado com `gpt-implementar` no caminho principal, interação lateral com GPT Sol e detalhamento de `spec-plan`, `build-review` e `aprender-com-a-sessao`; cartões complementares retirados desse mapa.
- Fluxogramas individuais de `gpt-implementar` e `writin-skills` incluídos no corpo do README. As 12 skills passam a ter um desenho na própria seção; instruções e scripts permanecem iguais.

- `handoff` enxuta: commit opcional das mudanças deste trabalho, respeito à recusa, branch/HEAD conferidos e pendências locais explícitas. Preserva trabalho alheio staged; falha de commit é registrada sem impedir a entrega. A frase de retomada contém o caminho completo do documento. README e desenho acompanham o fluxo.

- `spec-plan`, `implementar` e `build-review` sincronizadas integralmente com a fonte local: uma feature em `.specs/`, uma branch, uma issue e uma PR; tarefas em sequência e revisão final automática.
- Entrevista da `spec-plan` em `investigate.md`, com preferência pela solução mais simples que atende aos requisitos e verificação dos nove requisitos esquecidos.
- Validadores Python, aprendizados, licenças e referências acompanham as skills; `writin-skills` também recebe a versão local atual.
- README, cinco desenhos, descrição do plugin e dependências refletem aprovações por documento, push e PR pronta; correções passam por aprovação item a item e até três rodadas de revisão.
- **`gpt-implementar` adaptada ao fluxo por feature:** segue a `implementar` e troca só quem constrói; cada lote (~7 tarefas) vai ao Codex `gpt-6.1-sol` · `medium` · `service_tier="default"` (sem modo rápido), que faz o commit de cada tarefa; o Claude confere pelo git e pelos testes e inicia a `build-review`. Testada antes e depois (46 ensaios).
- `spec-plan`: o sim final diz quem constrói — "sim" chama a `implementar`, "sim, codex" chama a `gpt-implementar`.

- `writin-skills` incluída com todas as referências e ferramentas da versão local.
- `implementar` sincronizada: decisões e restrições aprovadas no chat passam a ser registradas em `Sources`.
- Primeiro infográfico: cartões laterais de `handoff` e `otimizar-arquitetura`; `aprender-com-a-sessao` abaixo de “pode publicar”, ligada por seta, mantendo o restante do fluxo.
- Catálogo, README e instalação alinhados às 12 skills e ao comportamento atual das dependências.
- Guia auxiliar de redução de consumo removido, junto de suas menções.
- Auditoria documentada em `docs/auditoria-plugin.md`; sugestões de funcionamento ficam pendentes.

## 4.8.0 — 2026-11-02

- `ask-me`: atualizada para a versão pessoal revisada, com investigação aberta, alternativas A/B/C como formato principal e escolha entre até duas skills instaladas para executar o prompt, outra skill ou ajuste.
- Demais skills preservadas.

## 4.7.1 — 2026-10-07

- **`gpt-implementar` sai do fiscal próprio.** Depois dos testes verdes, a skill entrega pronto; quem abre o código e confere cada asserção é o Fiscal da `build-review`. `implementar/references/fiscal.md` removido e `contrato.md` alinhado. Modelo segue `gpt-6.1-sol` · `medium`.

## 4.7.0 — 2026-10-05

- **O plano mora no GitHub quando o projeto está lá.** A `spec-plan` decide o destino pela ficha `docs/agents/issue-tracker.md` ou, sem ficha, pelo remoto do git. No GitHub, um sim só publica uma issue do plano e uma issue por parte, como sub-issues, com o bloqueio nativo e as etiquetas `ready-for-agent`/`ready-for-human` (cria as que faltam). A mensagem de aprovação diz o destino e traz as três perguntas de tamanho das partes, com recomendação. Sem GitHub, tudo em arquivo como antes. Os comandos ficam em `spec-plan/references/github.md`.
- **O plano inteiro numa sessão, uma PR por plano.** No fim, a `spec-plan` oferece `/cass:implementar #<plano>` (ou `/cass:gpt-implementar #<plano>`) em vez de pedir pra escolher uma parte. Com um sim, a sessão cria o ramo `plano/<n>-<nome>` e, parte por parte, em ordem: marca dono na issue, constrói, roda a `build-review` e sobe a parte aprovada pra PR do plano em rascunho, sem perguntar de novo. Para numa parte `ready-for-human`, depois de 2 consertos falhos ou numa decisão fora do plano. No fim, uma revisão do plano inteiro (desde onde o ramo saiu da main); se reprova, devolve a quem construiu a parte, até 2 rodadas; se aprova, tira a PR do rascunho. O merge continua seu.
- **`gpt-implementar`: no plano inteiro, vistoria reprovada volta ao Codex sem perguntar**, até 2 rodadas.
- **`build-review`: quando a issue mora no GitHub**, a PR leva `Closes #` do plano e de cada parte, e a parte aprovada ganha o comentário "Construída e aprovada na vistoria: ramo, commit". A issue só fecha no merge.
- **Retomar outro dia:** os donos e bilhetes nas issues são pista; quem decide o que está feito é o git.
- **Skill nova: `aprender-com-a-sessao`.** Revê como a IA trabalhou numa sessão de código e sugere, do mais grave ao menos grave, ajustes no projeto e nas instruções. É a `retro` de Matt Pocock (MIT), com o guia `writing-for-agents` dele nas referências; mudam só o nome e as duas frases que chamavam o guia como skill. Cada revisão fica guardada em `docs/aprendizados/` do repositório da sessão, e `revisar` retoma as sugestões pendentes. Licença e `CREDITOS.md` na pasta.
- `build-review/references/PR.md` (modelo de texto de PR, da skill `pr` de Matt Pocock) vai junto como está; nenhuma skill o lê ainda.
- README: desenho novo do plano inteiro (`docs/skill-plano-inteiro.svg`) e da skill nova (`docs/skill-aprender-com-a-sessao.svg`); `spec-plan` e mapa do topo atualizados; GitHub CLI na lista de dependências.

## 4.6.0 — 2026-10-05

- **Skill nova: `otimizar-arquitetura`.** Vocabulário e regras pra desenhar ou reorganizar código em módulos fundos: muito comportamento atrás de uma interface pequena, numa costura limpa, testável pela própria interface. Traz o teste da deleção, as 4 categorias de dependência e o "Design It Twice" (3+ subagentes desenham a interface de jeitos diferentes e ela recomenda um). Conteúdo da `codebase-design` de Matt Pocock (MIT), só com o nome trocado; a licença original e um `CREDITOS.md` vão junto na pasta da skill, e o README ganhou uma seção de Créditos no fim.
- README com a seção e o desenho do passo a passo da skill nova (`docs/skill-otimizar-arquitetura.svg`).

## 4.5.0 — 2026-10-04

- **`spec-plan`: ao dividir o plano em partes, confere se cada parte consegue ser testada sozinha.** Antes de editar o rascunho, monta um mapa critério por critério: o que cada um precisa, quem fornece e se isso já existe quando a parte termina. Se uma parte depende de algo que só chega depois, o pedaço muda de lugar ou a peça vem antes. Nenhuma ação, resultado ou prova se perde na reorganização; o que ficar em aberto continua escrito como obrigação, não vira nota solta.
- **`spec-plan`: perguntas da entrevista com as opções uma por linha** (a, b, c), seguindo um exemplo de rodada no lugar do molde em branco.
- **`spec-plan`: a mensagem de aprovação abre dizendo em quantas partes o plano foi dividido** (ou que é uma entrega só), e explica que uma parte não é automaticamente uma PR ou um deploy separado.
- **`implementar`: prévia na tela.** Quando a mudança mexe em tela, a skill sobe o servidor local já na tela alterada, confere o critério visual ali antes de entregar e deixa a aba aberta pra você olhar. Dado de teste só no banco local, com nome começando por `TESTE`. Se não conseguiu abrir ou conferir, diz o que ficou sem verificação.
- **`implementar`: contrato substituído.** Quando o pedido muda um comportamento que já tinha teste, a lista de provas nomeia cada teste afetado, o que mudou nele e o que continua garantido, antes de construir. Listar o teste não autoriza alterá-lo.
- **`build-review`: durante a vistoria, só avisos curtos** (disparei os três, terminou tal revisor, travou por ambiente); o resultado vem uma vez, no fim.
- **`build-review`: prova que não rodou por falta de acesso ou ambiente ganha linha própria** em "O que trava", e a próxima ação pede o recurso que falta em vez de oferecer conserto do que não foi demonstrado.
- **`build-review`: depois do conserto, um Fiscal novo confere de novo** no código consertado antes de oferecer a PR. O relatório completo do Fiscal é copiado inteiro do arquivo dele, não do resumo no chat.

## 4.4.0 — 2026-10-03

- **`ask-me`: antes de fechar, mostra um exemplo de como o resultado vai ficar e pergunta o que você mudaria.** Vale quando você vai julgar o resultado olhando: conteúdo, design, um texto reescrito. "Nada" é uma resposta válida. É a única pergunta aberta da entrevista; quando não há exemplo possível e não dá para montar opções sem chutar, ela vira a pergunta sobre o que faz o resultado ficar bom.
- **Nota curta de entendimento antes do fechamento:** o objetivo, os limites e o que conta como sucesso, separando o que você disse do que foi suposto, para você corrigir.
- **"Pronto quando" passa a levar os critérios de sucesso da nota**, e não só "o arquivo existe".
- **Releitura do pedido antes de entregar:** algo vago, contraditório ou com duas leituras é corrigido; se a resposta não estiver nas suas respostas, ela pergunta antes de entregar.
- Trechos copiados quase literais da skill `brainstorming` (obra/superpowers). Motivo: no uso real, execuções eram reprovadas por um critério de qualidade que a entrevista não perguntava. Teste de ponta a ponta em 4 situações (entrevista → pedido → execução → juiz): 15 de 20 contra 13 de 20 da versão anterior, com o mesmo número de perguntas na média.

## 4.3.1 — 2026-10-03

- **Sai o nome velho do modelo nos últimos três lugares.** O título do motor de confronto (`_shared/confronto-codex.md`) e a nota sobre a opção `flex` na `gpt-optimizer` (`SKILL.md` e `run-gpt.sh`) ainda falavam do `gpt-6-sol`. A nota foi testada de novo: o `gpt-6.1-sol` também recusa `flex` com erro 400 (Codex CLI 0.159.0). Os comandos não mudam; continuam sem `service_tier`.

## 4.3.0 — 2026-10-02

- **Cada skill ganhou um desenho do passo a passo no README**, na ordem em que entram no trabalho: `ask-me`, `spec-plan`, `gpt-optimizer`, `implementar` e `gpt-implementar` lado a lado, `build-review`, e depois `auto-think`, `search` e `handoff`. Em verde, os pontos em que a skill para e espera você. Os desenhos ficam em `docs/skill-*.svg` e seguem o tema claro ou escuro.
- **Mapa do topo: revisão opcional do plano.** A `gpt-optimizer` aparece tracejada entre a `spec-plan` e as construtoras, com a nota "só pra plano grande e complexo; em mudança simples, pule".
- **README da `gpt-implementar`:** dizia que, depois de 2 rodadas de correção, o Claude assumia o conserto. A skill manda o contrário, e agora o README também: depois de 2 rodadas, o Claude para e pergunta a você.
- **`auto-think`:** o texto ainda chamava o modelo do confronto de `GPT-6-sol`; agora diz `GPT-6.1-sol`, o mesmo que o comando já usava desde a 3.5.0.

## 4.2.0 — 2026-10-01

- **`ask-me`: toda pergunta com opções tem número, inclusive a de conflito (⚠️).** A numeração é uma só por rodada, com as ⚠️ primeiro. Antes, a pergunta de conflito vinha sem número e uma resposta curta como "a" podia ser de qualquer pergunta.
- **Fechamento mais simples.** A pergunta final passa a ter duas opções: gerar o pedido ou alterar/adicionar algo. Sai a linha de recomendação, porque ali não há mais o que recomendar.
- **Ajuste no fechamento reabre a entrevista.** Se a resposta for uma mudança, ela conta como resposta nova: a skill refaz a conferência com os limites já combinados e pergunta quantas rodadas forem necessárias antes de fechar de novo, em vez de deduzir sozinha o que a mudança implica.

## 4.1.0 — 2026-10-01

- **`build-review`: resposta final curta e com a decisão no fim.** Os três relatórios (Standards, Spec, Fiscal) passam a ir inteiros para `.checks/<feature>.review.md`. No chat vêm quatro partes: *Veredito*, *O que não trava*, *O que trava* e *O que preciso de você*. Cada defeito aparece uma vez, em palavras, com quem achou; o que ficou sem proteção vai junto numa linha "Sem teste que avise se parar de funcionar"; códigos de item e nomes de arquivo ficam só no arquivo.
- **A pergunta final diz quem faz o conserto.** Passou: "posso subir e abrir a PR?". Reprovou: consertar na própria sessão (`implementar`) ou devolver ao Codex num pedido novo (`gpt-implementar`), mesmo com as rodadas dele gastas. Sem saber quem construiu, ela pergunta. Numa segunda vistoria que reprova depois do conserto, ela para e dá três saídas com recomendação.
- Testada de ponta a ponta em cinco cenários, com sessão real e os três revisores rodando. O que os revisores conferem e quando a vistoria reprova não mudou.

## 4.0.0 — 2026-10-01

- **Instalação mais leve.** O plugin fica com nove skills. O `install.sh` instala só o plugin e o Codex CLI, e o `INSTALL.md` lista só Codex, Exa e context7.
- **Mapa de entrada com três jornadas** (`docs/qual-sua-situacao.svg` e README): *Sei onde ajustar* vai direto na `spec-plan`; *Pesquisar ideias* passa por `ask-me` e `search`; *Feature nova* passa por `ask-me` e `auto-think`. As três terminam na `spec-plan`. Dali em diante nada muda: `implementar` ou `gpt-implementar`, depois `build-review`.

## 3.5.0 — 2026-09-29

- **O GPT passa a ser o `gpt-6.1-sol`.** `gpt-optimizer` (esforço `high`), `gpt-implementar` (`medium`), `auto-think` e o motor `_shared/confronto-codex.md` (`xhigh` + tier `fast`) trocam `gpt-6-sol` por `gpt-6.1-sol`. Nada mais muda: esforços, tempos-limite e fluxos seguem iguais. Testado no Codex CLI 0.159.0 com `high`, `medium` e `xhigh` + `fast`, em rodada nova e retomada só-leitura.
- **`auto-think`: confronto com esforço `high` fixo.** O comando não dizia o esforço e ignorava a configuração do usuário, então o Codex caía no padrão de fábrica do modelo (`low`).

## 3.4.0 — 2026-09-29

- **`gpt-implementar` enxuta (de ~2.600 para ~750 palavras).** Ela deixa de repetir as boas práticas da `implementar` e passa a mandar o Codex segui-las; fica só o manual de chamar o Codex (modelo e esforço fixos, conversa retomada pelo número exato, pedido por arquivo) e a disciplina de conferir. Testada com subagentes isolados numa tarefa de 590 linhas: cerca de 10% menos tokens do Claude e 23% menos tempo que a versão anterior, cumprindo as mesmas regras. O Claude confere pelo resultado dos testes e deixa a leitura do código para o fiscal. Depois de 2 rodadas de correção sem resolver, ela para e devolve a decisão ao usuário, em vez de o Claude terminar sozinho.
- **`implementar`: sai a frase "a sessão não delega a outros agentes".** Nos testes de pressão, o Claude a citava para ignorar um pedido de delegar ao Codex. O relatório final passa a ser mais objetivo e a pergunta "posso rodar a vistoria?" vai para o fim, junto do resto do que depende do usuário.
- **`gpt-optimizer`: a regra da segunda rodada fica uma só.** A rodada 2 roda sempre que o Claude descartou ao menos um ponto da rodada 1, e não roda quando aceitou tudo. Furo menor em código já gravado vira proposta de correção; só rascunho da conversa é ajustado na hora.
- **Créditos.** O Tech Club passa a constar como co-autor: forneceu insumos para as skills de revisão e de implementação.

## 3.3.2 — 2026-09-28

- **`build-review` sincronizada com `skills-cassiano`.** Defeitos graves demonstrados por Standards ou Spec passam a bloquear; uma prova entre camadas que detecta a regressão pode satisfazer o requisito. A versão do plugin sobe para que instalações em cache recebam a atualização.

## 3.3.1 — 2026-09-25

- **Fica claro quem constrói em cada uma.** `implementar`: o agente da própria conversa constrói, e ele pode ser o Claude, o Codex, o Grok ou outro. `gpt-implementar`: o Claude orquestra e subagentes GPT (no Codex) constroem. Antes os textos diziam "o Claude constrói" e "o GPT constrói", o que dava a entender que a `implementar` só roda no Claude. Mudou no mapa `docs/qual-sua-situacao.svg` (caixas mais largas, com duas linhas), no README, no manifesto e na passagem de bastão da `spec-plan`.

## 3.3.0 — 2026-09-25

- **`gpt-builder` passa a se chamar `gpt-implementar`.** Ela faz o mesmo trabalho da `implementar`; só muda quem digita o código (o GPT, e o Claude confere). O nome novo deixa o par visível: `/cass:implementar` e `/cass:gpt-implementar`. Quem digitar o nome antigo ainda cai nela, porque a descrição cita `/gpt-builder`. Citações atualizadas em todas as skills, no README, no INSTALL, no instalador e no mapa `docs/qual-sua-situacao.svg`.
- **Descrições reescritas em 5 skills** (`auto-think`, `gpt-implementar`, `build-review`, `gpt-optimizer`, `search`). A descrição passa a dizer só **quando** usar a skill, não o passo a passo de como ela trabalha: quando resume o método, o agente tende a seguir o resumo e pular a skill. A `build-review` também passa a citar o convite do `/gpt-implementar`, não só o do `/implementar`. Teste cego com 10 agentes Sonnet (22 pedidos, 5 rodadas por versão): as descrições antigas acertaram 109 de 110, as novas 110 de 110.

## 3.2.0 — 2026-09-24

- **`handoff` enxuta (de ~2.500 pra ~900 palavras).** Sai o leitor cego via Codex (`references/leitor-cego.md` e `scripts/cold-read.sh`): nos testes ele não evitou nada. Entram três coisas medidas:
  - **Trava do git.** Arquivo que a conversa criou ou alterou e está sem commit: a skill para, lista os arquivos, propõe a mensagem de commit e espera o sim. Arquivo que a conversa nunca tocou não trava e aparece como "fora deste trabalho".
  - **Trabalho novo.** Quando o trabalho atual acabou (PR mergeada, "do zero"), a âncora passa a ser o ramo principal e o documento manda abrir ramo novo a partir dele. Antes, ancorava no ramo encerrado e a sessão nova dava falso alarme.
  - **Segredo nunca entra no documento**; ele aponta onde o segredo mora.
  Teste com 26 agentes isolados, comparando sem skill, a versão antiga e a nova: a trava parou 4 de 4 (a antiga, 0 de 2); token fora do documento em 4 de 4 (a antiga, 1 de 4); âncora certa ao começar do zero em 3 de 3 (a antiga, 0 de 3).
- **`implementar` e `gpt-builder`: cada issue começa com o seu próprio sim** (PR #6). "Merge feito" ou "ok" fecha a issue atual; não autoriza a próxima.

## 3.1.0 — 2026-09-24

- **Nova skill `ask-me`.** Te entrevista em rodadas curtas (até 4 perguntas, cada uma com a resposta recomendada) antes de mandar uma tarefa pro agente, confere a cada rodada se uma resposta nova contradiz um limite já dado, e fecha com o pedido pronto pra colar. README, FLUXOGRAMA, INSTALL e manifestos passam a contar dez skills.
- **Desenho novo no topo do README** (`docs/como-se-encaixam.svg`): linha de montagem pensar → construir → conferir, com a volta quando reprova e as avulsas numa faixa à parte; acompanha o modo escuro do GitHub. O diagrama antigo (mermaid) de "Como elas se encaixam" saiu.

## 3.0.0 — 2026-09-23

O plugin passa a se chamar **`cass`** (antes `Titan`) e o repositório passa a ser o próprio catálogo de instalação. **Quebra:** quem instalou o `Titan` pelo catálogo `cassiano.diniz` precisa reinstalar (o catálogo antigo saiu do ar).

- **Instalação consertada.** O README mandava usar o catálogo `cassianodiniz/cassiano.diniz`, que não existe mais. Agora o repositório traz `.claude-plugin/marketplace.json`: `/plugin marketplace add cassianodiniz/cass` + `/plugin install cass@cass`. `install.sh` e `INSTALL.md` acompanham.
- **Um modelo só pra falar com o GPT: `gpt-6-sol`.** `gpt-optimizer` (esforço `high`), `auto-think` e o motor `_shared/confronto-codex.md` (antes `gpt-5.6-sol`/`gpt-5.6-terra`) e o leitor cego do `handoff` (antes `gpt-5.6-terra`). O `gpt-6-sol` recusa `service_tier="flex"` (HTTP 400), então o `gpt-optimizer` e o `handoff` deixaram de pedir essa via. Testado com chamada real, rodada 1 e rodada 2.
- **Sincronizadas com as versões locais:** `spec-plan` (oferece os dois construtores no fim), `implementar` (relatório abre pelo que precisa do usuário), `build-review` (relatório abre pelo veredito), `gpt-builder` (passa a usar as referências do `implementar`; a pasta `references/` própria saiu), `gpt-optimizer` e `handoff` (ganha `references/leitor-cego.md` e o aviso de árvore suja).
- **Auditoria de funcionamento:** removidas as citações a skills que não vêm no plugin (`/revisar`, `/gpt-review`, `/codex-build`, `/setup-matt-pocock-skills`); corrigidos dois links quebrados em `build-review/references/checklist-format.md`; tirados trechos que se dirigiam ao autor como se fosse o usuário; `auto-think` passa a citar `spec-plan` na fronteira.
- **README reescrito** pra quem está começando: guia "Qual eu uso?", seção sobre as skills parecidas, detalhe técnico de cada uma, link pros estudos de IA do autor.

## 2.4.0 — 2026-09-20

Re-sincroniza `spec-plan`, `build-review` e `implementar` com as versões locais evoluídas. Espelho completo (a versão local é a verdade): o conteúdo novo entra e o que a versão local não tem é removido. Aditivo no todo, com uma remoção de referência cruzada anotada abaixo.

- **`implementar` ganha TDD embutido.** Nova pasta `references/tdd/` (`tdd.md`, `tests.md`, `mocking.md`) com o laço vermelho → verde: o que é um bom teste, onde os testes moram e as regras do loop. O SKILL.md manda lê-la antes do primeiro teste e agora trabalha a checklist **um item por vez** (escreve o teste, vê falhar, implementa o mínimo, roda a prova), com stage por nome (`git add <caminho>`) pra cada commit conter só o que aquela peça mudou.
- **`implementar`: árvore limpa + marca de início.** Antes de tudo, `git status --porcelain` tem que estar limpo (só caminhos do plano ou de `.checks/`); qualquer outra coisa é trabalho inacabado de alguém e a skill para e pergunta. Com a árvore limpa, cria o **commit-marco** `chore(checks): start <nome do checklist>` **antes** de escrever a checklist — é a estaca que diz onde o trabalho começou. Logo após, roda a suíte inteira uma vez e registra o resultado na linha `Suite before start` (teste já vermelho ali vira pré-existente no relatório).
- **`build-review` acha a base pela marca, não deduzindo.** O ponto fixo `<base>..HEAD` agora é o commit-marco que a construção deixou (`git log --grep="^chore(checks): start …"`), não mais uma leitura do `git log` (três leituras davam três bases). Sem marco, ou mais de um → para e pergunta. Novo sinal de alerta na lista de "nunca".
- **`implementar/checklist.md` enxuto.** O formato longo saiu; agora delega ao formato canônico único que o `$build-review` lê (`build-review/references/checklist-format.md`) e parte da `Varredura (decidida na entrevista)` da issue quando ela existe.
- **`spec-plan` limpa resíduo.** Removido o `references/rules-phase-2-spec.md` (versão antiga em inglês; o conteúdo já vive no `phase-2-spec.md`). `phase-1-investigate.md` expandido.
- **`agents/openai.yaml`** adicionado em `spec-plan` e `implementar` (política do Codex: sem invocação implícita, casando com o `disable-model-invocation` do cabeçalho).
- **Consequência do espelho:** as referências cruzadas ao `/gpt-builder` que o 2.3.0 tinha adicionado no rodapé de fluxo de `spec-plan` e `implementar` **saíram** (a versão local não as tem) e esse rodapé de `implementar` voltou ao inglês. `/gpt-builder` segue no plugin; só deixou de ser citado no rodapé dessas duas skills.

## 2.3.0 — 2026-09-17

Sincroniza `spec-plan` e `implementar` com as versões locais evoluídas, remove o legado "grelhar" e corrige a documentação. Aditivo, sem quebra.

- **`spec-plan` atualizada.** Adota o fluxo de **issues fatiadas** (cada issue é um arquivo autocontido em `docs/plans/<plano>/issues/`, pronta para uma sessão separada de construção) no lugar do antigo `PLAN.md` na raiz. Descrição reescrita em PT (dispara só por invocação explícita) e `disable-model-invocation` reposto.
- **`implementar` atualizada.** Ganha o **contrato de origem do `spec-plan`** (implementa uma issue por vez, com checklist exclusivo por issue) e `disable-model-invocation` reposto. Corrigido resíduo que ainda citava `.checks/<feature>.md`.
- **Handoff aponta para os dois construtores.** `spec-plan` e `implementar` deixam explícito: construir é escolha do usuário — `/implementar` (o próprio Claude) ou `/gpt-builder` (um subagente GPT/Codex constrói e o Claude revisa o diff).
- **Legado "grelhar" removido** de `plugin.json`, README, FLUXOGRAMA, da descrição do `spec-plan` e do corpo do `gpt-builder` (resquício da skill de origem). No lugar: "sabatina até o entendimento comum".
- **Documentação corrigida:** README e FLUXOGRAMA diziam "sete skills" — são **nove**. Descrição do `auto-think` passa a apontar os dois executores.
- Removido resíduo `/setup-matt-pocock-skills` em `spec-plan/references/rules-phase-2-spec.md`.

## 2.2.0 — 2026-09-15

Adiciona a `implementar` como executor alternativo. Aditivo, sem quebra.

- **`implementar` — skill nova.** Constrói uma spec já decidida com o **próprio Claude** (TDD nas junções pré-combinadas, checklist com prova por item, commits em pedaços coerentes na branch atual) — a alternativa à `gpt-builder`, que delega a construção ao Codex. O fluxo público passa a ser `spec-plan` → **`/implementar` ou `/gpt-builder`** → `build-review`.
- Ponteiros alinhados: `spec-plan` oferece as duas; `build-review` entra depois de qualquer uma das duas.

## 2.1.0 — 2026-09-15

Adiciona a `build-review` e liga o fluxo entre as skills. Aditivo, sem quebra.

- **`build-review` — skill nova.** Maestro que dispara três revisores independentes sobre o mesmo diff — Standards (padrões da casa) + Spec (aderência ao pedido) + Fiscal (prova cada item da checklist rodando os testes e injetando defeito). Consome a checklist `.checks/<feature>.md` e o diff que a `gpt-builder` já deixa.
- **Fluxo wired (ponteiro de "próximo passo", edição mínima):** `spec-plan` → `gpt-builder` → `build-review`. A `gpt-builder` passa a oferecer `/build-review` como pente-fino após a construção (complementar ao fiscal interno dela, que só prova aderência à spec).

## 2.0.0 — 2026-09-15

Troca do executor e duas skills novas de especificação e pesquisa. **Quebra** (mudança de nome de skill): quem instalou a `auto-gptworker` precisa passar a chamar a `gpt-builder`.

- **Executor trocado: `auto-gptworker` removida, `gpt-builder` no lugar.** A `gpt-builder` é a versão white-label da `codex-build` local: recebe uma **spec congelada** (ex.: `PLAN.md`), entrega pro Codex construir com acesso total (`--yolo`), o **Claude revisa o diff inteiro** como um PR, um **fiscal independente** prova cada item do checklist no HEAD, fix-loop limitado (2 rodadas) e **portão humano** antes de qualquer commit. É spec-driven — difere do protocolo graduado por risco da antiga `auto-gptworker`. Traz suas próprias referências em `references/` (`checklist.md`, `contrato.md`, `fiscal.md`, `relatorio.md`); não usa o `_shared`.
- **`spec-plan` — skill nova.** Grelha um plano/decisão/ideia até o entendimento comum e produz uma **spec congelada** pra construir com IA. Fecha o ciclo com a `gpt-builder`: no fim da spec, oferece encaminhar pra `/gpt-builder` construir; e a `gpt-builder`, sem spec, aponta de volta pra `/spec-plan`.
- **`search` — skill nova.** Pesquisa profunda via **Exa** com procedência: cada número volta com a página, a frase e a data em que foi lido. Requer conta Exa (OAuth ou `EXA_API_KEY`). O destino de arquivamento é uma pasta local `search-findings/` na pasta de trabalho.
- **`auto-think` — confronto de volta pro Codex/GPT.** A v1.8.0 tinha trocado o confronto pra Opus (portabilidade); volta pro **Codex/GPT** (mecânica da fonte local), mantendo a trava de mascarar dado real antes de qualquer coisa sair pra fora.
- **`gpt-optimizer`** — sem mudança de modelo (segue `gpt-5.6-sol`).
- **`handoff`** — inalterada, exceto a referência ao executor, que passou de `auto-gptworker` pra `gpt-builder`.
- **Limpeza:** `_shared/codex-constroi.md` removido (só a `auto-gptworker` usava); referências cruzadas religadas.

## 1.9.0 — 2026-07-15

Remove a skill `auto-worker` (Claude executa sozinho) — o plugin passa a ter **uma única skill executora**, a `auto-gptworker` (Codex constrói, Claude revisa o diff).

- **`auto-worker` removida.** O contrato de segurança/verificação que ela trazia (`references/protocolo.md`) e o verificador de selo (`scripts/verify-selo.sh`) foram movidos pra `_shared/` — continuam usados por `auto-gptworker` e `auto-think`, agora como propriedade compartilhada do plugin, não de uma skill específica.
- **Referências reescritas** em `auto-gptworker`, `auto-think`, `_shared/confronto-codex.md` e `gpt-optimizer` (a "ponte de execução" do fim do plano agora oferece `/auto-gptworker`, com a linguagem ajustada pro modelo invertido: Codex constrói, Claude audita o diff — não é mais "Claude executa sozinho").
- **README.md e FLUXOGRAMA.md atualizados** (tabela de comandos, texto e os dois diagramas Mermaid) pra refletir `auto-gptworker` como a skill executora.
- **Limite honesto:** os dois diagramas Mermaid (README e FLUXOGRAMA) já divergiam um pouco um do outro antes desta mudança (drift pré-existente, não introduzido aqui); ambos foram corrigidos de forma independente, mas não foram reconciliados entre si.

## 1.8.0 — 2026-07-15

Sincroniza mecânica que estava só na fonte local desde a publicação da 1.7.0, e inclui uma skill nova (branch pública de uma skill interna, adaptada e renomeada).

- **auto-gptworker — skill nova.** Modo largar-e-esquecer invertido: o Claude planeja/orquestra/revisa e o **Codex constrói** (mão na massa, acesso total de escrita); Codex só é solto no trabalho reversível/local, a borda sensível fica com o Claude. Traz o motor compartilhado `_shared/codex-constroi.md` (contrato GOAL/SPEC/KEY PATHS/CONSTRAINTS/NON-GOALS/PROOF/OUTPUT, classificação de risco, fix-loop de 2 rodadas).
- **auto-think — confrontador trocado de Codex pra Opus** nas 2 rodadas de confronto (os ângulos/síntese continuam via GPT-5.6); documenta uma decisão de risco aceito sobre o Codex ler o diretório de trabalho real nos ângulos/síntese; ajustado onde o `.md` de detalhe da entrega é salvo.
- **gpt-optimizer — modelo bump pra GPT-5.6** (`gpt-5.6-sol`, era GPT-5.5); revisor ganhou memória de sessão (`THREAD_FILE`/`thread_id`) — a rodada 2 retoma a MESMA sessão do Codex em vez de simular histórico.
- **auto-worker — esforço do revisor Codex ajustado** (herda o `medium` global em vez de forçar `high`, já que é revisão de trabalho rotineiro, não estudo de vários ângulos).
- **handoff — script `cold-read.sh` também no modelo GPT-5.6.**

## 1.7.0 — 2026-07-01

Versiona melhorias que já estavam na fonte local (pós-25/06) mas sem número de versão, e publica no repo público `cassianodiniz/Titan` (lá em versão neutralizada/white-label).

- **handoff — teste do "leitor cego" (Codex)** + script `skills/handoff/scripts/cold-read.sh`, âncora de validade/HEAD, ficha de decisão (ADR) pra decisão de chat, primeira ação obrigatória de conferência, e entrega como prompt colável.
- **auto-worker — carimbo de versão (sha256)** do pacote revisado, ligado ao motor compartilhado.
- **auto-think — trava de entrada** (espelha o pedido, confirma o alvo antes de cavar).
- **_shared — motor do Codex com variantes por skill** (fonte única).

> Nota: a versão local mantém as menções pessoais (nome, `/zaprepair`); no repo público esses trechos foram neutralizados. Local e público ficam no mesmo número (1.7.0), conteúdo idêntico exceto pela personalização.

## 1.6.1 — 2026-06-24

### Mudado (auditoria do `gpt-optimizer`)
- **Passo 5 (Apresentar) reescrito — a dor real do Cassiano.** O passo mandava "apresente curto / veredito numa linha / traduzido", o que fabricava a saída abstrata que ele não conseguia decidir. Agora o contrato é **decisão primeiro, concreto sempre**: a decisão em jogo + veredito com efeito prático + cada furo com a evidência específica e o "na prática" + decisão A/B quando é dele. Tamanho passa a servir o entendimento, não o aperto. Reforçado também no prompt do GPT: cada ponto exige QUAL premissa/linha/valor, proibido "premissa frágil" solto.
- **Selo (impressão digital sha256) removido.** Era trava contra "GPT leu versão velha", mas o manifesto é escrito e enviado no mesmo fôlego — não há versão velha; o selo só pedia o GPT devolver uma string que a gente entregou. Removidos os passos de selar/conferir e o `scripts/verify-selo.sh`. (auto-worker mantém o selo no fluxo dele, com cópia própria.)
- **Revisor agora é só-leitura.** `run-gpt.sh` trocou `--sandbox workspace-write` por `--sandbox read-only` — uma revisão recebe o alvo via stdin, não precisa nem pode escrever no workspace. Smoke-testado com codex real (read-only, exit 0).
- **Erro do Codex não é mais escondido.** `run-gpt.sh` parou de mandar stderr pra `/dev/null`; agora **tenta 2x** (1ª falha costuma ser transitória) e, se falhar de vez, devolve `CODEX_FAILED` com o motivo real — pra avisar o usuário em vez de cair calado pro fallback fingindo que o GPT rodou.
- **Gatilhos enxugados.** A descrição tinha ~17 frases-gatilho (várias genéricas como "reflete isso"/"contraponto" que disparavam em conversa normal e pisavam no `auto-think`). Agora a skill é **só sob invocação explícita** (comando `/gpt-optimizer` ou chamar pelo nome) — pedido do Cassiano: "essa skill não precisa de gatilhos, eu só uso pela barra".
- **Fricção de setup limpa.** Tirada a cerimônia de `export TMP/GPT` e os caminhos de exemplo que nem existiam no Mac (`~/.claude/skills/Titan/...` minúsculo→maiúsculo).
- **`_shared/confronto-codex.md`:** corrigido o ponteiro "reusa os scripts do gpt-optimizer" — agora avisa que o `run-gpt.sh` de lá é read-only/sem selo, e que o helper de selo vive em `auto-worker/scripts/`.
- **NÃO mexido (decisão do Cassiano):** lentidão `xhigh + flex + 2 rodadas` fica como está.
- **Item aberto:** `gpt-workspace/skill-snapshot/` na raiz do repo é artefato de uma rodada antiga de skill-creator — pode ser limpo numa passada futura.

## 1.6.0 — 2026-06-19

### Mudado
- **Skill `gpt-refletir` renomeada para `gpt-optimizer`.** Acionamento agora `/Titan:gpt-optimizer` (gatilhos novos: "chama o optimizer", "roda o optimizer") — os de função seguem iguais ("reflete isso", "advogado do diabo", "contraponto", "acha o furo", "/gpt"). A função não mudou (o GPT continua tentando derrubar a decisão); só o nome mudou.
- **Skill `auto-prompt` renomeada para `auto-worker`.** Acionamento agora `/Titan:auto-worker` (gatilhos novos: "liga o worker", "chama o worker", "manda o worker") — os de função seguem ("modo largar", "larga isso pros agentes", "roda isso sozinho"). Comportamento idêntico; só o nome mudou.
- **Referências cruzadas atualizadas:** `auto-think` agora aponta pra `/Titan:auto-worker`; `gpt-optimizer` oferece execução via `/Titan:auto-worker`; `auto-think` cita `/Titan:gpt-optimizer` como a porta de parecer rápido. Manifesto (`plugin.json`), README, FLUXOGRAMA, INSTALL e install.sh refletem os nomes novos.

## 1.5.0 — 2026-06-18

### Mudado
- **Skill `gpt-blindagem` renomeada para `gpt-refletir`.** Acionamento agora `/Titan:gpt-refletir` (gatilhos novos: "reflete sobre isso", "reflete essa decisão") — os de função seguem ("advogado do diabo", "contraponto", "acha o furo", "/gpt"). A função não mudou (o GPT continua tentando derrubar a decisão); só o nome/enquadramento passou de "blindar" para "refletir".
- **Veredito SEGUIR agora oferece execução.** Quando o confronto fecha em SEGUIR, a skill oferece levar a decisão pra `/Titan:auto-prompt` executar (opcional, só com OK). Antes parava no veredito.
- **`auto-think` perdeu o "modo rápido/leve".** Agora é sempre fundo — parecer rápido sobre uma decisão pronta é papel da `gpt-refletir`. Isso deixa as duas distintas: auto-think parte de um problema SEM resposta (gera opções); gpt-refletir parte de uma decisão que você JÁ tem (testa ela).
- **Fluxograma:** gpt-refletir como 5ª porta com cor própria; flecha do veredito SEGUIR → auto-prompt; as 5 portas alinhadas lado a lado no topo, cada uma definindo a intenção (construir / estudar / executar / retomar / testar uma decisão). Embutido no README (no fim).
- **Autoinstall de verdade:** `install.sh` agora instala tudo via CLI `claude plugin install` + `npx` + `npm` (o próprio Titan, superpowers, cloudflare, as skills npx e o Codex CLI), com bootstrap por `curl ... | bash`. Antes só lembrava de colar os `/plugin` na mão.

## 1.4.0 — 2026-06-18

### Mudado
- **Plugin renomeado de `dev` para `Titan`.** Acionamento agora é `Titan:auto-prompt`, `Titan:auto-think`, `Titan:handoff`, `Titan:gpt-blindagem`. Caminho do `$GPT` no `gpt-blindagem` passou a resolver pela própria pasta da skill (não mais cravado em `dev/`), pra funcionar em qualquer instalação.

## 1.3.0 — 2026-06-16

### Adicionado
- **5ª skill: `gpt-blindagem`** — o revisor adversarial via Codex GPT-5.5, que era skill standalone na raiz (`~/.claude/skills/gpt-blindagem`), passou a viver **dentro do plugin** (`Titan/skills/gpt-blindagem`). Acionamento por barra agora é `/Titan:gpt-blindagem`; os gatilhos falados ("blinda isso", "chama o gpt", "advogado do diabo") seguem iguais. Manifesto: descrição atualizada (quatro → cinco skills).

### Mudado
- **Reapontado o `$GPT`** no `gpt-blindagem/SKILL.md` pro novo caminho (`~/.claude/skills/Titan/skills/gpt-blindagem` no Mac, `D:/skills/Titan/skills/gpt-blindagem` no Windows) — senão a skill não acha os próprios `run-gpt.sh`/`verify-selo.sh`.
- **Ponteiros pro nome novo:** `auto-think/SKILL.md` ("mesmo mecanismo do `/Titan:gpt-blindagem`") e `_shared/confronto-codex.md` (atalho de reusar os scripts da skill irmã) passaram a citar `/Titan:gpt-blindagem`.

## 1.2.4 — 2026-06-16

### Mudado
- **Ponteiros pro revisor adversarial:** `/gpt` → `/gpt-blindagem` (a skill standalone foi renomeada — nome mais claro e tranquilizador pra quem é novo em IA: "blinda sua decisão" em vez de "inimigo"). Atualizado em `auto-think/SKILL.md` (o "mesmo mecanismo do /gpt-blindagem") e `_shared/confronto-codex.md` (o atalho de reusar `run-gpt.sh`/`verify-selo.sh`).

## 1.2.3 — 2026-06-16

### Mudado
- **auto-think (confronto):** passou a rodar **sempre em `gpt-5.5` · `xhigh` · `service_tier="fast"`** — esforço máximo de raciocínio na via rápida do gpt-5.5. O `fast` vai explícito no comando porque o confronto roda com `--ignore-user-config` (ignora o tier do config global do Codex). Antes era `high` "salvo quando pesado"; agora é xhigh fixo. Sincronizado no motor `_shared/confronto-codex.md`, no `auto-think/SKILL.md` e no `auto-think/references/confronto.md`.
- **_shared/confronto-codex.md:** `--full-auto` (deprecado pelo Codex 0.130) trocado por `--sandbox workspace-write` equivalente.

## 1.2.2 — 2026-06-16

### Mudado
- **auto-think:** o "modo freado" (escondido numa frase) virou **modo LEVE de primeira classe** — o usuário liga dizendo "rápido/leve/só o essencial" ou `/auto-think rápido <problema>`, e a skill encolhe de propósito (≥2 ângulos, 1 confronto, sem re-cavar). É seguro porque a escolha é do **usuário**, não um chute do modelo (o modelo decidir sozinho "isso é pequeno" continua proibido). Adicionada a **trava de impacto**: mesmo no leve, decisão **sem-volta / de produto / alto impacto / com incerteza que muda a decisão** puxa fundo automático (ou pergunta antes) — o eixo é reversível/baixo impacto vs sem-volta/alto impacto, nunca "pequeno vs grande". A trava está fiada no passo 1 (enquadramento), não só declarada.
- **auto-think (gatilho):** descrição afinada pra não disparar sozinha em coisa pequena — removido o gatilho largo "qual o melhor jeito de" (virou "qual o melhor caminho pra <algo que exige estudo>") e adicionado o anti-gatilho "decisão pequena e reversível que dá pra responder direto". Fecha o vazamento de abrir o canhão em decisão trivial.
- **auto-think (reforço da cura):** em **decisão de produto/estratégica**, dois ângulos que eram opcionais viraram **obrigatórios** — o **Contrário** (confrontar a premissa e o PLANO QUE O USUÁRIO TROUXE em vez de assumir que está certo) e o **Precedente** (pesquisar o que **outras empresas** já fazem, a visão de fora). Ataca direto o problema que originou a skill: estudar de menos e aceitar o plano do usuário sem questionar.

## 1.2.1 — 2026-06-16

### Corrigido
- **auto-think:** removidos os dois blocos de comando do Codex que estavam **copiados inline** no `SKILL.md` (passo 3 e trava #4). Eles divergiam do motor: usavam três nomes de arquivo temporário diferentes (`/tmp/autothink-confronto.md`, `/tmp/autothink-input.md`) contra o `/tmp/confronto-input.md` que o motor sela com hash, e estavam sem as flags `--ignore-user-config --full-auto`. Seguindo o inline ao pé da letra, o selo (hash) podia nunca bater. Agora o comando mora num lugar só (`_shared/confronto-codex.md`) e o `SKILL.md` só aponta pra ele. Também: typo "régra"→"regra" e corte da repetição da regra de mascarar dado.
- **auto-prompt:** o comando do crítico (Codex) ganhou o **teto de 15 min** (`perl -e 'alarm 900'`) que faltava — era o único da família rodando `codex exec` cru, sem nada que matasse um Codex travado. Alinha com auto-think/_shared.
- **_shared/confronto-codex.md:** o cálculo do selo usava `sha256sum` cru, que **não existe no Mac de fábrica** (só `shasum -a 256`) — o passo do selo do auto-think quebraria numa máquina sem ele. Agora testa e cai pro `shasum`, igual o `verify-selo.sh` já fazia.

## 1.2.0 — 2026-06-15

### Adicionado
- **auto-think:** o ângulo **Precedente** agora prioriza a **fonte oficial do domínio** antes da web aberta. Quando o problema é claramente de uma tecnologia com dono (Cloudflare, Supabase, React, Postgres…), o agente do ângulo puxa a **documentação oficial via `context7`** (sempre disponível, independente do Perplexity — segura o estudo mesmo se a busca web tropeçar) e, se houver, consulta uma **skill de boas práticas instalada** daquele domínio (match FORTE por fornecedor/framework + tarefa, no máx. 1 por domínio, rodando em subagente isolado pra não inchar a thread). É **condicional** ao enquadramento (passo 1) marcar o problema como "domínio técnico com dono claro" — não vira survey de skill em todo problema. Skill útil **não instalada → nunca para o ciclo**: segue com doc oficial + boas práticas gerais (a falta vira *achado*, não parada). **Aviso de skill faltante graduado:** se só poliria → nota `🅿️ opcional` com oferta de instalar+refazer; se mudaria a resposta → recomendação cai pra 🟡 Hipótese, diagnóstico não fecha como certeza e o aviso sobe pro topo da entrega (na dúvida, rebaixa por criticidade do domínio). Refazer declara o custo (ciclo inteiro de novo), lista todas as faltantes de uma vez, teto de 1 refação. Desenhado e confrontado pelo próprio `/auto-think` (4 ângulos paralelos + 2 rodadas de Codex).

### Mudado
- **auto-think:** o mecanismo de **confronto com o Codex** foi extraído pra um motor compartilhado único — `skills/_shared/confronto-codex.md` (espelha o padrão de "uma fonte da verdade só"). Some a duplicação: como invocar sem travar, mascarar dado antes, **selo de versão** (hash anti-versão-velha), regra de ouro de filtrar com prova e o fallback se o Codex cair moram num lugar só. A `auto-think` mantém apenas o que é dela (o manifesto e os prompts adversariais das 2 rodadas) e aponta pro motor. Comportamento idêntico; só a fiação mudou.
- **docs (FLUXOGRAMA + README):** sincronizados pra refletir as **4 skills**. O `auto-think` (adicionado na 1.1.0) não aparecia no fluxograma nem no README, que ainda diziam "três skills". Agora o `auto-think` é a 4ª porta do fluxograma, com o ciclo dele (enquadra → ângulos em paralelo → 2 rodadas de Codex → soluções com veredito → oferece executar). Estilo/cores do mermaid preservados. README passou a listar as 4 skills, a relação pensadores→executor e o motor de confronto compartilhado.

## 1.1.0 — 2026-06-14

### Adicionado
- **auto-think:** nova skill — modo larga-e-some pra **estudar um problema difícil até o fim** (não pra executar nem pra desenhar produto). Pesquisa (web via `/pesquisa`/`deep-research` e/ou o próprio sistema do usuário), estuda de vários ângulos em paralelo, **confronta os próprios achados com o Codex** (mesmo mecanismo do `/gpt`), verifica o que se sustenta, re-cava só o que ficou aberto (loop com teto), e entrega **uma ou mais soluções com veredito** — a recomendada + alternativas viáveis + "o que o confronto matou". Para na recomendação; quem executa a escolhida é o `/auto-prompt`. Reusa o `protocolo.md` do `auto-prompt` (prova ou silêncio, fato se confere/intenção se pergunta, PROVEI vs ASSUMI). **Trava própria:** antes de qualquer coisa sair pro Codex (OpenAI) ou pra web, mascara dado real de pessoa e credencial — vai o raciocínio, não a identidade. Detalhe do confronto + selo de versão em `references/confronto.md`. Esforço (fundura/rodadas) é do usuário, a skill nunca escala sozinha.

## 1.0.3 — 2026-06-14

### Mudado
- **Titan:** plugin **neutralizado (white-label)** — qualquer pessoa instala e adota como próprio. Removidas as menções ao Praxios e ao claudex (manifesto, README, `auto-prompt`); o nome do marketplace `cassiano-local` virou instrução genérica no README e no `INSTALL.md`; referência a `smart-claudex:findbugs` virou exemplo genérico. **Autoria preservada:** Cassiano Diniz (autor) + Thales Laray (co-autor, novo campo `contributors` no manifesto e crédito no README). Nenhum caminho de máquina, credencial ou dado pessoal embutido — confirmado por varredura.

## 1.0.2 — 2026-06-14

### Adicionado
- **Titan:** novo **`INSTALL.md`** — arquivo de auto-instalação que reúne todas as dependências externas do plugin (superpowers, taste-skill, find-skills, cloudflare, `/pesquisa`+Perplexity, gemini-api-dev, Stitch MCP, context7, firecrawl, Codex CLI) com os comandos exatos, agrupadas por crítica/com-fallback. Confirmado por investigação: tudo que o professor listou está instalado e em uso — a `/pesquisa` era a única peça parada.
- **Titan:** novo **`install.sh`** — instalador guiado pra quem não curte terminal. Roda sozinho a parte automatizável (skills via `npx` + MCP do Stitch se a chave for passada) e, no fim, lista o pouco que só o usuário pode fazer (colar as linhas de `/plugin` e dar as chaves). O `INSTALL.md` ganhou uma seção "Jeito rápido" no topo separando "o script instala" × "só você faz".

## 1.0.1 — 2026-06-14

### Corrigido
- **auto-prompt:** removidas todas as menções ao "ultracode". A descrição do plugin (vitrine do `/plugin`) dizia que a skill "liga o ultracode sozinha e calibra o esforço pelo tamanho da tarefa" — o oposto da regra interna, que deixa o esforço inteiramente na mão do usuário. Texto realinhado no manifesto, README, frontmatter, corpo da skill e `protocolo.md`. Keyword `ultracode`/`multi-agente` saiu do manifesto.

### Mudado
- **handoff:** em vez de despejar o documento inteiro no chat, agora **salva o `.md`**, **abre na tela** (`open` no Mac / `start` no Windows Git Bash) e **avisa o caminho** em uma linha. Só cai pro despejo no chat se não houver nenhum local gravável.

## 1.0.0

- Versão inicial: `auto-prompt` (executor Claude + crítico Codex com protocolo de segurança) e `handoff` (passagem de bastão entre sessões).
