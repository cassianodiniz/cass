# Decisões recorrentes

- **Separar leitura analítica de operações de aplicação.** Use as características de latência, cardinalidade e escrita da Tabela 3-1 para decidir se a mesma carga deve compartilhar infraestrutura. [PDF pp. 130–132](references/pages/page-0130.md)
- **Preservar a percepção de atualização do usuário.** Antes de enviar buscas a réplicas assíncronas indistintamente, identifique sessões que exigem read-your-writes e monotonic reads. [PDF pp. 219–223](references/pages/page-0219.md)
- **Preservar um invariante sob concorrência.** Mapeie o conjunto efetivamente lido por quem decide a escrita. As soluções discutidas incluem materializar conflitos e usar isolation serializável. [PDF pp. 326–335](references/pages/page-0326.md)
- **Derivar índices e outros estados de um log.** Compare dual writes com captura ordenada das mudanças da fonte de registro. Planeje como reconstruir derivados quando consumidores caírem ou forem adicionados. [PDF pp. 596–602](references/pages/page-0596.md)
- **Lidar com retry fora da fronteira do stream.** Defina identidade e deduplicação, porque o destino externo também participa da garantia de ponta a ponta. [PDF p. 630](references/pages/page-0630.md) · [PDF pp. 679–684](references/pages/page-0679.md)
