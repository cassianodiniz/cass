# Glossário de Designing Data-Intensive Applications

- **Linearizability**. Uma cópia lógica torna cada operação visível como se fosse instantânea em algum ponto entre sua invocação e sua resposta. [PDF pp. 428–433](references/pages/page-0428.md)
- **Serializability**. O resultado de transações concorrentes equivale ao de alguma ordem serial. Para relacionar esse isolamento com ordenação em tempo real, consulte a passagem sobre strict serializability. [PDF p. 435](references/pages/page-0435.md)
- **Write skew**. Transações leem informações que sustentam a mesma decisão, gravam objetos diferentes e juntas violam um invariante. [PDF pp. 326–328](references/pages/page-0326.md)
- **Fencing token**. O recurso rejeita operações de um holder antigo quando recebe um token inferior ao que já aceitou. [PDF p. 401](references/pages/page-0401.md)
- **Change data capture**. As mudanças no banco de origem alimentam derivados como índice de busca e data warehouse. [PDF pp. 597–600](references/pages/page-0597.md)
- **Event time / processing time**. Tempo associado ao evento e tempo do seu processamento, que podem se afastar sob filas, falhas e replay. [PDF pp. 617–621](references/pages/page-0617.md)
