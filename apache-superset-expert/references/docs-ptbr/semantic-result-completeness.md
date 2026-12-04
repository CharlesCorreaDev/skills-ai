<a id="semantic-result-completeness"></a>

# Completude de resultados semânticos

Os provedores rejeitam resultados incompletos ou não verificáveis de `get_table`,
`get_values` e `get_row_count` lançando a exceção pública
`superset_core.semantic_layers.errors.SemanticResultCompletenessError("incomplete")`
ou `SemanticResultCompletenessError("unverified")`, adicionada ao
`apache-superset-core` depois da 0.2.0 (veja a entrada Unreleased do changelog do
pacote). É uma exceção simples que carrega apenas o
código de motivo fechado, então os provedores não precisam importar `superset`. Importe-a de
`superset_core.semantic_layers.errors`, e não de `superset.exceptions`.

O hospedeiro a converte, na fronteira da chamada ao provedor, em
`superset.exceptions.SemanticResultCompletenessError`, uma classe do hospedeiro com o mesmo
nome cujas mensagens fixas traduzidas orientam novas tentativas sem aceitar
texto de diagnóstico do upstream. Durante um release, o hospedeiro também aceita a classe do hospedeiro
lançada diretamente por um provedor; provedores novos devem lançar o erro de
`superset_core`. O erro do hospedeiro é um `QueryObjectValidationError`; as APIs de gráficos e de valores
retornam um erro de cliente, e
a execução assíncrona falha antes de publicar uma chave de cache de resultado bem-sucedido. Consultas
de anotação obrigatórias propagam a mesma falha. Não substitua por um resultado vazio
nem tente de novo uma consulta filtrada que falhou sem o filtro.

Em tarefas assíncronas de chart-data, o worker também registra o código de motivo fechado em
`payload.semantic_result_error` (`incomplete` ou `unverified`) e relança a
exceção. Ele nunca publica uma chave de cache de sucesso para essa falha. O Explore
lê o motivo pelo endpoint existente de detalhes da tarefa, com autorização; as notificações de status
em tempo real e por polling não trazem texto de erro. O cliente usa orientação fixa
traduzida apenas quando todas as tarefas que falharam têm o mesmo motivo reconhecido.
Motivos de completude mistos, ou uma falha de completude combinada com outra
falha, mantêm a mensagem genérica. Quando nenhuma tarefa com falha tem um motivo de completude
reconhecido, o cliente pode usar o erro comum de consulta sanitizado vindo
do endpoint autorizado de status da tarefa; ele nunca exibe o texto bruto dos detalhes da tarefa.
Detalhes de status indisponíveis recaem na orientação genérica. A consulta de status e
a consulta de completude seguinte são limitadas a cinco segundos cada. Cancelamento
e reinicialização do cliente descartam orientações tardias. Workers antigos sem o marcador
usam a orientação comum de falha, então é necessário um rollout coordenado de hospedeiro, worker e frontend
para ter orientação estruturada de completude.

Ao mudar a garantia de resultado de um provedor, declare um
`result_cache_version: ClassVar[str | None]` estável no nível da classe. O padrão é `None`, preservando
o comportamento existente. O hospedeiro lê essa declaração da classe do provedor registrada
sem construí-la e coloca em namespace as chaves DATA de gráficos, as sugestões de valores
e as chaves de gráfico pai para anotações semânticas baseadas em gráficos. Uma nova versão
não vazia deve acompanhar uma garantia mais forte; nunca a anuncie antes que a proteção
esteja aplicada nas execuções de tabela, contagem e valores. As verificações de acesso e de RLS
existentes continuam valendo antes de dados em cache serem retornados.

Implante um hospedeiro e um provedor compatíveis em todos os processos web e worker. Esvazie
as entregas e ponteiros legados em andamento antes da ativação. O versionamento do cache
isola escritas legadas tardias; ele não consegue atualizar a execução de um worker antigo nem tornar
segura uma frota mista. Não é necessária exclusão global do cache. Um rollback precisa manter
a garantia validada ou desabilitar o provedor afetado enquanto ele é corrigido.
