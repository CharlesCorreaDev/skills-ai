<a id="semantic-provider-query-errors"></a>

# Erros de consulta de provedores semânticos

Os provedores podem distinguir uma entrada de consulta rejeitada deliberadamente de falhas operacionais
lançando `superset_core.semantic_layers.errors.SemanticQueryRejectedError`.
Seu `SemanticQueryErrorCode` aceita `UNSUPPORTED_QUERY`, `UNSUPPORTED_OFFSET`,
`UNSUPPORTED_GROUP_OTHERS_METRIC`, `INVALID_FILTER`, `INVALID_QUERY` e `UNRELATED_FIELDS`. Strings de código desconhecidas são normalizadas para
`INVALID_QUERY`. Não passe diagnósticos do provedor, SQL ou credenciais como códigos.

Use `UNSUPPORTED_GROUP_OTHERS_METRIC` quando um provedor não consegue combinar uma métrica
selecionada no bucket de séries restantes, como uma média ou contagem distinta
calculada a partir de resultados agrupados. A orientação dele cita o controle `Group remaining as "Others"`
e sugere desligá-lo ou escolher uma métrica de soma, contagem, mínimo ou máximo.
Isso não muda quais agregações o provedor suporta. Provedores compatíveis
com SDKs antigos devem recair em `UNSUPPORTED_QUERY` quando esse membro do enum
não existir; a orientação específica exige tanto o SDK quanto o hospedeiro atualizados.

Use `UNRELATED_FIELDS` quando o provedor identifica positivamente que as métricas,
dimensões ou filtros selecionados não podem ser combinados em uma consulta porque o
modelo semântico não os relaciona — por exemplo, membros de tabelas lógicas sem
caminho de relacionamento, ou métricas que chegam a uma dimensão por caminhos de join diferentes.
A orientação dele diz para remover um campo ou filtro, ou para fazer gráficos das métricas
separadamente. Não o use quando a causa puder ser algo que o usuário consegue mudar no
próprio lugar, como um time grain ambíguo. Provedores compatíveis com SDKs antigos
devem detectar a existência do membro do enum e manter a própria recusa quando ele
não existir. O hospedeiro compara esse código por valor, então um hospedeiro pareado com um SDK antigo
nunca falha por causa dele.

O hospedeiro seleciona mensagens localizadas para esses códigos. A execução chart-data retorna
HTTP 400 para rejeições tipadas, inclusive em consultas de contagem de linhas e de comparação obrigatória.
Convidados embedded recebem a mensagem de erro genérica existente. Uma falha não classificada
na execução do provedor retorna HTTP 500 com texto genérico; um `ValueError` simples
não é evidência de entrada de consulta inválida. Exceções de controle de autenticação, autorização, cancelamento
e timeout de worker mantêm seu comportamento existente.

`SemanticView.validate_selection_version` é uma verificação separada, na fronteira da seleção:
ela lança `ValueError` quando a versão de uma seleção salva não corresponde.
Trate essa chamada específica na fronteira da seleção. Isso não transforma exceções
`ValueError` arbitrárias da execução do provedor em recusas deliberadas de consulta.

Durante a execução de `get_table` e `get_row_count`, as exceções lançadas pelo provedor
`SupersetTimeoutException` (antes HTTP 408),
`SupersetGenericDBErrorException` (antes HTTP 400) e
`SupersetTemplateParamsErrorException` (antes HTTP 400) agora retornam respostas
HTTP 500 genéricas. São falhas de provedor não classificadas, e não rejeições deliberadas
de entrada. Isso não muda o repasse de timeouts de controle do worker
(`SoftTimeLimitExceeded`) nem de subclasses de `QueryObjectValidationError` do hospedeiro.

Use essa exceção apenas para falhas de validação de entrada identificadas positivamente em
`get_table`, `get_row_count` e `get_values`. Não traduza falhas de conversão, transporte, configuração
ou inesperadas para ela. Códigos desconhecidos são registrados em log no nível warning antes de
serem normalizados, para que erros de digitação nos adaptadores fiquem visíveis. Provedores existentes continuam compatíveis no import, mas
precisam adotar o novo contrato do core para receber mensagens de validação acionáveis.
Implante versões compatíveis do core/hospedeiro antes dos adaptadores que importam a nova exceção.
Métodos de descoberta e de compatibilidade estão fora desse contrato de execução.

O mapeador do hospedeiro converte seleções de consulta inválidas e valores de filtro rejeitados durante
suas etapas de validação e tradução em `QueryObjectValidationError`, para que
requisições chart-data recebam HTTP 400 em vez de HTTP 500. Essa conversão não
envolve a descoberta de metadados do provedor nem a execução da consulta. Metadados de fuso horário
malformados continuam sendo erro do servidor, e não recusa de validação da consulta.
Essa fronteira do mapeador não rege o carregamento de schema anterior: a descoberta de dimensões
pode falhar ali com HTTP 400, enquanto falhas na descoberta de métricas no mapeador continuam
HTTP 500.

Uma consulta assíncrona de pré-requisito de totais cujo payload está marcado como FAILED faz
sua tarefa falhar com o erro desse payload. Ela não publica uma chave de cache para que consultas
de contribuição dependentes a leiam como se os totais tivessem sido armazenados com sucesso.
Falhas tipadas de validação de consulta também fazem falhar as tarefas assíncronas comuns de gráficos,
sem publicar chave de cache nem tentar a consulta rejeitada de forma síncrona.
Erros comuns de engine SQL mantêm seu comportamento de leitura de erro estruturado.

Erros de cliente classificados pelo hospedeiro (`QueryObjectValidationError` e subclasses) mantêm
seu status. O módulo compartilhado do SDK também define `SemanticResultCompletenessError`,
com os motivos `incomplete` e `unverified`; o hospedeiro os traduz em seu
erro de validação de completude, com orientação fixa. Esses erros continuam HTTP 400
e sanitizados para convidados, quer o provedor lance o tipo de completude do core ou do
hospedeiro. Exceções de provedor não classificadas continuam sendo falhas do servidor.

As sugestões de valores usam a mesma tradução e classificação HTTP para `get_values`,
com o envelope de erro documentado da rota, `{"message": string}`. O hospedeiro aplica
filtros de busca `LIKE` a dimensões de texto string, large-string, string-view e com codificação de dicionário;
sugestões numéricas e temporais
usam a página ordenada e limitada, sem esse filtro. Rejeições tipadas registram em log
a view, a dimensão e o código de rejeição fechado, sem registrar o texto da busca.
Uma busca que falha não é tentada de novo sem o filtro: rejeições tipadas retornam HTTP 400
com orientação do hospedeiro, e falhas não classificadas retornam HTTP 500 com texto genérico.
O seletor semântico exibe a orientação HTTP 400 sanitizada e continua aceitando valores
manuais. Sugestões não textuais ficam limitadas à página limitada.
Nenhum resultado com falha vai para o cache. Falhas de completude mantêm seu HTTP 400
e orientação sanitizada para convidados existentes.

A execução assíncrona de chart-data preserva a mesma classificação rejeição/falha
e as mensagens do hospedeiro nas falhas do worker. A rota de status de tarefa autorizada por assinante
retorna HTTP 200 em uma leitura de status e inclui a mensagem de falha sanitizada;
esse status de polling não é a classificação HTTP do erro do provedor. O cliente usa
essa mensagem para falhas de consulta comuns, sem outro mapeamento de código de rejeição.
Falhas de completude mantêm seu tratamento separado de motivos fechados e orientação fixa.
