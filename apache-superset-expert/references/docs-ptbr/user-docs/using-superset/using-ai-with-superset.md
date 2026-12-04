<a id="using-ai-with-superset"></a>

# Usando IA com o Superset

O Superset suporta assistentes de IA pelo [Model Context Protocol (MCP)](https://modelcontextprotocol.io/). Conecte Claude, ChatGPT ou outros clientes compatíveis com MCP para explorar seus dados, criar gráficos e dashboards e rodar SQL — tudo em linguagem natural.

> **Informação:** requer Superset 5.0+. O administrador precisa habilitar e implantar o MCP server antes que você possa conectar.
> Veja o **[guia do administrador do MCP Server](../../admin-docs/configuration/mcp-server.md)** para as instruções de configuração.
>
> **Para desenvolvedores:** exemplos de uso do MCP em PHP, Python, Rust, Go e Node.js e a conexão com o n8n
> estão em [MCP server — integrações](../integracoes/mcp.md) e [n8n + MCP](../integracoes/n8n-mcp.md).

---

<a id="what-can-ai-do-with-superset"></a>

## O que a IA pode fazer com o Superset?

<a id="explore-your-data"></a>

### Explorar seus dados

Peça ao assistente para navegar pelo que está disponível na sua instância do Superset:

- **Listar datasets** — veja todos os datasets a que você tem acesso, com filtros e busca
- **Detalhes do dataset** — nomes e tipos de colunas, métricas e filtros disponíveis
- **Listar gráficos e dashboards** — encontre visualizações existentes por nome ou palavra-chave
- **Detalhes de gráficos e dashboards** — entenda o que um gráfico mostra, sua consulta e configuração

**Exemplos de prompts:**

> "Quais datasets estão disponíveis?"
> "Mostre as colunas do dataset sales_orders"
> "Encontre dashboards relacionados a receita"

<a id="build-charts"></a>

### Criar gráficos

Descreva a visualização que você quer e a IA a cria para você:

- **Fluxo com prévia primeiro** — por padrão, a IA gera um link do Explore para você revisar o gráfico antes de salvá-lo. Diga "salve" para gravá-lo de vez
- **Criar gráficos a partir de linguagem natural** — descreva o que quer ver e a IA escolhe o tipo de gráfico, as métricas e as dimensões adequadas
- **Prévia antes de salvar** — `generate_chart` usa `save_chart=False` por padrão, mostrando o gráfico no Explore antes de gravá-lo. Peça para a IA salvar quando estiver satisfeito.
- **Modificar gráficos existentes** — `update_chart` também suporta modo de prévia, para você revisar as mudanças antes de salvar (alterar filtros, mudar o tipo de gráfico, adicionar métricas)
- **Links do Explore** — abra qualquer gráfico na visualização Explore do Superset para refinar mais

**Exemplos de prompts:**

> "Crie um gráfico de barras com a receita mensal por região a partir do dataset de vendas"
> "Altere o gráfico 42 para um gráfico de linhas"
> "Me dê um link para explorar melhor esse gráfico"

> **Dica — fluxo com prévia primeiro:** os gráficos **não são salvos por padrão**. O fluxo é intencionalmente iterativo:
>
> 1. **Explorar** — a IA gera um link do Explore para você ver o gráfico antes que ele exista no Superset
> 2. **Iterar** — peça ajustes à IA; as mudanças aparecem em prévia sem mexer no banco
> 3. **Salvar** — quando estiver satisfeito, diga "salve" e o gráfico é gravado de vez
>
> Para pular a prévia e salvar imediatamente, inclua "e salve" no prompt.

> **Informação — tipos de gráfico específicos da implantação:** use `get_chart_type_schema` antes de gerar um gráfico para descobrir os tipos
> disponíveis na sua instância. Algumas implantações expõem visualizações adicionais
> atrás de feature flags. Por exemplo, uma implantação com uma extensão de tabela dinâmica AG Grid
> habilitada pode expor `interactive_pivot`, que suporta grupos de linhas interativos,
> colunas pivô, totais e comparações período a período. Combine
> `comparison_period` (por exemplo, `1 year ago`) com `comparison_type`
> (`values`, `difference`, `percentage` ou `ratio`). Ele é diferente do tipo
> nativo `pivot_table` e não é oferecido quando a visualização host
> não está disponível.

Em gráficos Bullet salvos, atualizações que omitem dimensões preservam a
hierarquia do Explore, incluindo expressões SQL, junto com metadados nativos da consulta, como
parâmetros de URL. Substituir uma métrica também atualiza a ordenação herdada baseada em expressão
para a saída dessa métrica. Dados brutos do gráfico e exportações CSV/Excel não
exigem que o formatador numérico selecionado seja suportado pelas prévias do MCP.
Prévias Vega-Lite do MCP de gráficos de séries temporais agrupadas mantêm cada série dos
dados pós-processados do gráfico, inclusive gráficos com várias dimensões de agrupamento.
Prévias de gráficos salvos de linha, barra, área e dispersão respeitam a largura e a altura pedidas
e incluem o nome do gráfico na descrição.
Legendas de pizza, rosca e treemap e nomes gerados automaticamente para gráficos salvos
colocam a métrica antes da dimensão, por exemplo `total_revenue by region`.
Nomes de gráficos explícitos e nomes existentes de gráficos salvos são preservados.
Filtros de gráfico na coluna temporal selecionada se aplicam independentemente do
intervalo de tempo do gráfico, inclusive em linhas de tendência do Big Number e em prévias geradas ou atualizadas.
Consultas de dataset com escopo de dashboard recusam uma troca de coluna de tempo que descartaria
um predicado do chamador ou do dashboard em outra coluna temporal. Use essa coluna filtrada
como `time_column`, ou consulte os gráficos do dashboard.
Ao reconstruir consultas de gráficos salvos sem query context, o MCP respeita
a reamostragem no intervalo de tempo pedido, comparações de tempo herdadas de tabelas
e referências a colunas temporais em views semânticas. Uma comparação de tabela herdada correspondente
preserva os demais deslocamentos selecionados, inclusive comparações customizadas.
Previsões usam a granularidade de tempo do eixo X, a granularidade resolvida da consulta ou a do painel, com
fallback diário.

Quando a compilação do gráfico falha, o MCP distingue falhas de conexão com o banco
de erros de validação da consulta. Em gráficos Mixed Timeseries, falhas de anotação em
qualquer uma das consultas usam os engines de banco dos gráficos de anotação para classificação.

<a id="create-dashboards"></a>

### Criar dashboards

Monte dashboards a partir de um conjunto de gráficos:

- **Gerar dashboards** — crie um novo dashboard com um conjunto de gráficos, com layout automático
- **Adicionar gráficos a dashboards existentes** — coloque um gráfico em um dashboard existente com posicionamento automático

**Exemplos de prompts:**

> "Crie um dashboard chamado 'Visão de Vendas Q4' com os gráficos 10, 15 e 22"
> "Adicione o gráfico de tendência de receita ao dashboard executivo"

<a id="browse-databases"></a>

### Navegar pelos bancos de dados

Descubra quais conexões de banco estão configuradas na sua instância:

- **Listar bancos** — veja todas as conexões a que você tem acesso
- **Detalhes do banco** — nome, tipo de backend (PostgreSQL, Snowflake etc.) e status da conexão

**Exemplos de prompts:**

> "Quais bancos estão conectados ao Superset?"
> "Mostre detalhes da conexão com o data warehouse"

<a id="create-virtual-datasets"></a>

### Criar datasets virtuais

Crie datasets SQL ad hoc que podem servir de base para gráficos:

- **Criar datasets virtuais** — escreva uma consulta SQL e salve-a como dataset reutilizável
- **Usar imediatamente em gráficos** — o ID de dataset retornado pode ser passado direto para a criação de gráficos

**Exemplos de prompts:**

> "Crie um dataset a partir de: SELECT region, SUM(revenue) as total_revenue FROM orders GROUP BY region"
> "Crie um dataset virtual chamado 'monthly_signups' a partir da tabela users, filtrado para os últimos 12 meses"

<a id="query-the-semantic-layer"></a>

### Consultar a camada semântica

Descubra e consulte métricas tanto em datasets nativos quanto em views semânticas
externas (quando a sua implantação tem views semânticas registradas), sem escrever SQL:

- **Descobrir métricas** — busque métricas por nome ou descrição em todos os datasets e views semânticas que você acessa, incluindo opcionalmente as dimensões compatíveis de cada métrica
- **Consultar por métrica e dimensão** — obtenha resultados tabulares nomeando métricas e dimensões em vez de escrever SQL, com filtros e intervalos de tempo opcionais
- **Refinar a consulta progressivamente** — dadas as métricas e/ou dimensões já escolhidas, veja quais dimensões e métricas são compatíveis com essa seleção

**Exemplos de prompts:**

> "Quais métricas relacionadas a receita estão disponíveis?"
> "Mostre a receita por região nos últimos 30 dias"
> "Escolhi a métrica de receita — por quais dimensões posso detalhá-la?"

> **Dica — fluxo recomendado:**
>
> 1. **`list_metrics`** — busque uma métrica; anote seu `dataset_id` (nativo) ou `view_id` (view semântica externa), além do `semantic_selection_version` quando não for nulo
> 2. **`get_table`** — passe esse `dataset_id`/`view_id` (e, para uma view externa versionada, seu `semantic_selection_version`) junto com os nomes de métricas e dimensões para obter os resultados
> 3. **`get_compatible_dimensions`** / **`get_compatible_metrics`** — conforme o usuário adiciona seleções, verifique o que pode ser combinado. `get_compatible_dimensions` retorna o conjunto compatível completo (incluindo dimensões já selecionadas), então filtre as escolhas atuais no cliente; `get_compatible_metrics` já exclui as métricas selecionadas em datasets nativos, mas não em views semânticas externas
>
> Datasets nativos aceitam qualquer combinação de métricas salvas e colunas habilitadas para group by,
> já que um `GROUP BY` SQL não tem restrições no nível das métricas. Views semânticas
> externas podem impor regras adicionais de compatibilidade, que essas ferramentas
> expõem em vez de simplesmente falhar a consulta.

<a id="run-sql-queries"></a>

### Rodar consultas SQL

Execute SQL diretamente pelo assistente:

- **Rodar consultas** — execute SQL com aplicação completa do RBAC do Superset (você só consulta os dados que seus papéis permitem)
- **Abrir o SQL Lab** — obtenha um link para o SQL Lab já preenchido com uma consulta, pronta para rodar e explorar
- **Salvar consultas** — salve uma consulta SQL nas Saved Queries do SQL Lab para reutilizar depois

**Exemplos de prompts:**

> "Rode esta consulta: SELECT region, SUM(revenue) FROM sales GROUP BY region"
> "Abra o SQL Lab com uma consulta dos 10 maiores clientes por número de pedidos"
> "Salve esta consulta como 'Relatório Semanal de Receita'"

<a id="analyze-chart-data"></a>

### Analisar dados de gráficos

Obtenha os dados brutos por trás de qualquer gráfico:

- **Dados do gráfico** — recupere os dados que um gráfico exibe, com suporte aos formatos de exportação JSON, CSV e Excel
- **Inspecionar resultados** — útil para conferir o que uma visualização mostra ou alimentar outras ferramentas com os dados

**Exemplos de prompts:**

> "Traga os dados por trás do gráfico 42"
> "Exporte os dados do gráfico 15 em CSV"

<a id="check-instance-status"></a>

### Verificar o status da instância

- **Health check** — verifique se a instância está no ar e se a conexão MCP funciona
- **Informações da instância** — estatísticas gerais da instância (número de datasets, gráficos, dashboards)

**Exemplos de prompts:**

> "O Superset está saudável?"
> "Quantos dashboards existem nesta instância?"

---

<a id="connecting-your-ai-client"></a>

## Conectando seu cliente de IA

Depois que o administrador implantar o MCP server, conecte seu cliente de IA seguindo as instruções abaixo.

### Claude Desktop

Edite o arquivo de configuração do Claude Desktop:

- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "superset": {
      "url": "http://localhost:5008/mcp"
    }
  }
}
```

Reinicie o Claude Desktop. O ícone de martelo na barra do chat confirma a conexão.

Se o administrador habilitou a autenticação JWT, talvez você precise incluir um token:

```json
{
  "mcpServers": {
    "superset": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@latest",
        "http://your-superset-host:5008/mcp",
        "--header",
        "Authorization: Bearer YOUR_TOKEN"
      ]
    }
  }
}
```

### Claude Code (CLI)

Adicione ao `.mcp.json` do seu projeto:

```json
{
  "mcpServers": {
    "superset": {
      "type": "url",
      "url": "http://localhost:5008/mcp"
    }
  }
}
```

### ChatGPT

1. Clique no ícone do seu perfil > **Settings** > **Apps and Connectors**
2. Habilite o **Developer Mode** em Advanced Settings
3. No campo de mensagem, pressione **+** > **Add sources** > **App** > **Connect more** > **Create app**
4. Informe um nome e a URL do seu MCP server
5. Clique em **I understand and continue**

> **Informação:** conectores MCP do ChatGPT exigem plano Pro, Team, Enterprise ou Edu.

Peça ao administrador a URL do MCP server e os tokens de autenticação de que você precisa.

---

<a id="tips-for-best-results"></a>

## Dicas para melhores resultados

- **Seja específico** — "Crie um gráfico de barras da receita mensal por região a partir do dataset de vendas" funciona melhor que "Faça um gráfico"
- **Comece explorando** — pergunte quais datasets e gráficos existem antes de criar novos
- **Revise o conteúdo gerado pela IA** — sempre confira a configuração dos gráficos e o SQL antes de salvar ou compartilhar
- **Use o Explore para refinar** — peça à IA um link do Explore e ajuste interativamente na interface do Superset
- **Verifique permissões se houver erros** — a IA respeita o RBAC do Superset, então você só acessa os dados que seus papéis permitem

---

<a id="available-tools-reference"></a>

## Referência das ferramentas disponíveis

<a id="exploration--discovery"></a>

### Exploração e descoberta

| Ferramenta          | Descrição                                                                 |
| ------------------- | ------------------------------------------------------------------------- |
| `health_check`      | Verifica se o MCP server está rodando e conectado                          |
| `get_instance_info` | Estatísticas da instância (contagem de datasets, gráficos, dashboards)     |
| `get_schema`        | Descobre gráficos, datasets e dashboards disponíveis, com informações de schema |
| `get_catalog`       | Página compacta e filtrada por permissão de bancos, datasets, gráficos ou dashboards (id, uuid, name, description, url) |

As páginas do catálogo são ordenadas da mais antiga para a mais nova (por id) e ficam dentro de 32 KiB. URLs com mais de 2.048 caracteres são retornadas como
`null` com `fields_shortened: true`, em vez de encurtadas em links inutilizáveis.
`truncated: true` significa que a paginação por bytes segurou entradas, e não que campos foram encurtados;
caso contrário, `truncated` é `false`. Use `next_cursor` como sinal de continuação: passe-o de volta como
`cursor` para buscar a próxima página, ou pare quando for `null`.
Escopos de leitura específicos de recurso (por exemplo, `superset:dataset:read`) autorizam apenas
o tipo de ativo correspondente no catálogo, sujeito às permissões de quem chama.

### Datasets

| Ferramenta               | Descrição |
| ------------------------ | --------- |
| `list_datasets`          | Lista datasets com filtros e busca |
| `get_dataset_info`       | Metadados do dataset (colunas, métricas, detalhes de schema) |
| `create_virtual_dataset` | Cria um dataset virtual a partir de uma consulta SQL |
| `create_dataset_metric`  | Adiciona uma métrica salva com nome único e expressão SQL; aceita as mesmas propriedades opcionais de `update_dataset_metric` (exige ser editor do dataset) |
| `delete_dataset_metric`  | Exclui apenas a métrica salva selecionada por ID, UUID ou nome, preservando métricas adicionadas concorrentemente, e informa os gráficos acessíveis que a referenciam; as definições dos gráficos não são alteradas (exige ser editor do dataset) |
| `update_dataset_metric`  | Atualiza a expressão, o nome, o verbose_name ou o formato de uma métrica salva (afeta todos os gráficos que a usam; exige ser dono do dataset) |
| `create_dataset_column`  | Adiciona uma coluna calculada (expressão SQL nomeada, no nível da linha) com nome único; as outras colunas são preservadas (exige ser editor do dataset) |
| `update_dataset_column`  | Atualiza rótulo, descrição, tipo, flags temporal/groupby/filterable ou formato de data de uma coluna, e a expressão ou o nome de uma coluna calculada (afeta todos os gráficos que a usam; exige ser dono do dataset) |
| `delete_dataset_column`  | Exclui uma coluna calculada por ID, UUID ou nome e informa os gráficos acessíveis que a referenciam; colunas físicas não podem ser excluídas e as definições dos gráficos não são alteradas (exige ser editor do dataset) |

Criar e excluir métricas salvas aceita ID ou UUID do dataset e exige a
mesma permissão de escrita no dataset e a mesma condição de editor que a atualização de métricas. Por exemplo,
chame `create_dataset_metric` com
`{"dataset_id": 123, "metric_name": "sum_revenue", "expression": "SUM(revenue)"}`.
Propriedades opcionais incluem `verbose_name`, `description`, `d3format`, `currency`,
`warning_text`, `metric_type` e `extra`, assim como em `update_dataset_metric`.
Nomes duplicados são rejeitados; a criação adiciona só a métrica pedida, sem
substituir nem reescrever as métricas existentes.

Chame `delete_dataset_metric` com
`{"dataset_id": 123, "metric": "sum_revenue"}` para remover essa métrica. A resposta
inclui a métrica excluída e `affected_charts`: gráficos acessíveis que referenciam
o nome dela em controles de métricas salvos, filtros HAVING ou query contexts. Avise os usuários
de que esses gráficos podem precisar de reparo; a exclusão não reescreve gráficos. Referências
embutidas em expressões SQL não são inferidas. Se um gráfico tiver JSON de query context malformado,
o relatório de impacto ainda verifica seu form data salvo e os demais gráficos acessíveis.

Colunas calculadas funcionam do mesmo jeito. Chame `create_dataset_column` com
`{"dataset_id": 123, "column_name": "order_size", "expression": "CASE WHEN amount > 100 THEN 'large' ELSE 'small' END"}`
para adicionar uma; as propriedades opcionais são `verbose_name`, `description`, `type`,
`is_dttm`, `groupby`, `filterable` e `python_date_format`. As expressões passam pela
mesma validação SQL do editor de datasets. `update_dataset_column` altera apenas
as propriedades que você passar. Ela também edita as configurações de exibição e comportamento
de colunas físicas, mas se recusa a renomear uma coluna física ou dar a ela uma expressão,
porque colunas físicas espelham a tabela de origem. `delete_dataset_column` remove
apenas colunas calculadas e informa `affected_charts`: gráficos acessíveis que
referenciam a coluna pelo nome como dimensão, em um filtro simples ou em uma métrica
adhoc simples. Passe `column_fields` incluindo `expression` para `get_dataset_info`
para ver quais colunas são calculadas.

<a id="semantic-layer"></a>

### Camada semântica

| Ferramenta                  | Descrição |
| --------------------------- | --------- |
| `list_metrics`              | Descobre métricas por nome/descrição em datasets nativos e views semânticas externas; passe `include_compatible_dimensions` para incluir as dimensões compatíveis de cada métrica (desligado por padrão) |
| `get_table`                 | Consulta um dataset ou view semântica por nomes de métricas e dimensões, com filtros, intervalo de tempo e ordenação opcionais |
| `get_compatible_dimensions` | Dadas as métricas/dimensões já selecionadas, retorna o conjunto completo de dimensões compatíveis (pode incluir as já selecionadas) |
| `get_compatible_metrics`    | Dadas as métricas/dimensões já selecionadas, retorna as métricas compatíveis; as já selecionadas são excluídas em datasets nativos, enquanto views semânticas externas retornam o que o conector informar e podem incluí-las |

<a id="charts"></a>

### Gráficos

| Ferramenta              | Descrição |
| ----------------------- | --------- |
| `list_charts`           | Lista gráficos com filtros e busca |
| `get_chart_info`        | Metadados e configuração do gráfico |
| `get_chart_data`        | Recupera os dados do gráfico (JSON, CSV ou Excel) |
| `get_chart_preview`     | Gera uma prévia do gráfico (URL, ASCII, tabela ou Vega-Lite) |
| `get_chart_type_schema` | Schema de configuração de um tipo de gráfico |
| `generate_chart`        | Cria um novo gráfico a partir de uma especificação (modo de prévia por padrão — revise antes de salvar) |
| `update_chart`          | Modifica a configuração de um gráfico existente (passe `generate_preview=False` para gravar imediatamente em vez de retornar uma URL de prévia) |
| `update_chart_preview`  | Atualiza uma prévia de gráfico em cache sem salvar |
| `generate_explore_link` | Gera uma URL do Explore para visualização interativa |
| `delete_chart`          | Exclui um gráfico por ID ou UUID (vai para a lixeira quando `SOFT_DELETE` está habilitado; falha se ainda houver alertas/relatórios vinculados, verificado antes da condição de editor; caso contrário, retorna `permission_denied` se quem chama não for editor do gráfico — donos, Admins e editores concedidos explicitamente se qualificam) |
| `restore_chart`         | Restaura da lixeira um gráfico excluído logicamente, por ID ou UUID; não depende de `SOFT_DELETE`, então itens enviados à lixeira enquanto estava habilitado continuam recuperáveis, mas só gráficos excluídos logicamente podem ser restaurados — gráficos excluídos permanentemente são irrecuperáveis; retorna `permission_denied` se quem chama vê o gráfico mas não é editor dele, ou `NotFound` se o gráfico está totalmente fora da visibilidade RBAC de quem chama |

### Dashboards

| Ferramenta                        | Descrição |
| --------------------------------- | --------- |
| `list_dashboards`                 | Lista dashboards com filtros e busca |
| `get_dashboard_info`              | Metadados e layout do dashboard |
| `get_dashboard_data`              | Dados limitados e sensíveis a filtros de todos os gráficos de um dashboard em uma chamada |
| `generate_dashboard`              | Cria um novo dashboard com os gráficos especificados |
| `add_chart_to_existing_dashboard` | Adiciona um gráfico a um dashboard existente |
| `delete_dashboard`                | Exclui um dashboard por ID, UUID ou slug; mantém seus gráficos (vai para a lixeira quando `SOFT_DELETE` está habilitado; falha se ainda houver alertas/relatórios vinculados, verificado antes da condição de editor; caso contrário, retorna `permission_denied` se quem chama não for editor do dashboard — donos, Admins e editores concedidos explicitamente se qualificam) |
| `restore_dashboard`               | Restaura da lixeira um dashboard excluído logicamente, por ID ou UUID (a busca por slug não cobre dashboards na lixeira); não depende de `SOFT_DELETE`, então itens enviados à lixeira enquanto estava habilitado continuam recuperáveis, mas só dashboards excluídos logicamente podem ser restaurados — dashboards excluídos permanentemente são irrecuperáveis; retorna `permission_denied` se quem chama vê o dashboard mas não é editor dele, ou `NotFound` se o dashboard está totalmente fora da visibilidade RBAC de quem chama |

<a id="dashboard-text-components"></a>

### Componentes de texto do dashboard

Use `manage_dashboard_markdown` para adicionar, atualizar ou remover blocos de markdown,
cabeçalhos de seção e divisores sem substituir o layout bruto do dashboard.
Quem chama precisa de permissão de escrita em Dashboard e ser editor do dashboard.

```json
{
  "request": {
    "dashboard_id": 42,
    "add": [
      {"component_type": "header", "text": "Sales overview"},
      {"component_type": "markdown", "code": "**Updated daily**", "width": 12},
      {"component_type": "divider"}
    ]
  }
}
```

Blocos de markdown são acrescentados em linhas próprias; cabeçalhos e divisores são acrescentados
diretamente na grade ou na aba. Cada adição pode especificar `target_tab` por nome ou
ID de componente (disponível em `get_dashboard_layout`), inclusive abas aninhadas.
Sem ele, as adições vão para a primeira aba de nível superior, ou para a grade em dashboards
sem abas de nível superior. A largura do markdown é de 1–12 colunas (padrão 4); a altura é em
unidades de grade de 8 pixels (padrão 50). Atualizações de largura
precisam caber no espaço restante ao lado dos outros componentes na mesma linha de 12 colunas;
caso contrário, o erro informa a largura disponível. Componentes removidos na mesma
requisição não contam para a largura da linha. Se qualquer operação for rejeitada, o
layout permanece inalterado.

A resposta inclui os `added_component_ids` gerados e um resumo `components`.
Reutilize esses IDs em `update`, por exemplo
`{"id": "MARKDOWN-…", "code": "Notas revisadas"}`, ou em `remove`, por exemplo
`["MARKDOWN-…"]`. Atualizações mesclam apenas os campos não nulos informados e não podem mudar o
tipo nem o posicionamento de um componente. Cada atualização exige pelo menos um campo não nulo
além de `id`; atualizações só com ID ou com tudo nulo são rejeitadas. O `HEADER_ID` reservado ao título do dashboard não é um
cabeçalho de seção e não pode ser alterado por esta ferramenta.

As operações de uma requisição são validadas antes de salvar. Gráficos existentes, filtros
nativos e propriedades não relacionadas do dashboard são preservados. Remover um bloco elimina
wrappers vazios de linha/coluna, mas mantém as abas. IDs de componente inválidos, campos
incompatíveis, layouts inválidos e operações conflitantes de atualização/remoção retornam erros
sem salvar mudanças parciais. O markdown usa o renderizador existente do dashboard
e a configuração de sanitização de HTML. Edições concorrentes de layout seguem "a última escrita vence";
evite edições simultâneas pela interface e por clientes MCP. Esta ferramenta não reordena
nem move componentes existentes; use o editor de dashboards para isso.

### SQL

| Ferramenta                  | Descrição                                          |
| --------------------------- | -------------------------------------------------- |
| `execute_sql`               | Roda uma consulta SQL com aplicação do RBAC        |
| `save_sql_query`            | Grava uma consulta SQL nas saved queries do SQL Lab |
| `open_sql_lab_with_context` | Abre o SQL Lab com uma consulta pré-preenchida     |

`execute_sql` retorna `rows`, `columns` e `row_count` da última instrução que traz dados,
no nível superior. Cada entrada de `statements` mantém os metadados de execução,
mas só as instruções anteriores que trazem dados incluem `data.rows` e
`data.columns`. O `data` da última instrução com dados é `null`, para que o resultado
não se repita, mesmo que instruções DML venham depois dela. Instruções sem dados de resultado
também têm `data: null`. Para cada instrução, `executed_sql` é `null` quando é igual a
`original_sql`; nesse caso, use `original_sql`.

<a id="databases"></a>

### Bancos de dados

| Ferramenta          | Descrição                                       |
| ------------------- | ----------------------------------------------- |
| `list_databases`    | Lista as conexões de banco configuradas         |
| `get_database_info` | Detalhes de uma conexão de banco específica     |

<a id="themes"></a>

### Temas

| Ferramenta       | Descrição                                                                  |
| ---------------- | -------------------------------------------------------------------------- |
| `list_themes`    | Descobre temas (configurações de design tokens do antd) com filtros         |
| `get_theme_info` | Tokens de um tema (`json_data`) por ID ou UUID                              |
| `create_theme`   | Cria um tema reutilizável a partir de design tokens do antd (exige acesso de escrita) |

---

<a id="troubleshooting"></a>

## Solução de problemas

<a id="connection-refused-or-cannot-connect"></a>

### "Connection refused" ou "Cannot connect"

- Confirme a URL do MCP server com o administrador
- No Claude Desktop: feche o app por completo (não só a janela) e reinicie após mudar a configuração
- Verifique se o caminho da URL termina em `/mcp` (ex.: `http://localhost:5008/mcp`)

<a id="permission-denied-or-missing-data"></a>

### "Permission denied" ou dados faltando

- O RBAC do Superset controla o que você acessa pela IA, como na interface do Superset
- Peça ao administrador para verificar seus papéis e permissões
- Tente acessar os mesmos dados pela interface web do Superset para confirmar seu acesso

### "Response too large"

- Peça conjuntos de resultados menores: use filtros, reduza `page_size` ou peça colunas específicas
- Exemplo: "Mostre as 10 primeiras linhas do dataset de vendas" em vez de "Mostre todos os dados de vendas"

<a id="chart-query-and-template-errors"></a>

### Erros de consulta e de template em gráficos

As ferramentas de gráfico do MCP aceitam granularidades de tempo ISO-8601, como `P1M` para buckets
mensais, inclusive em linhas de tendência do Big Number com métricas salvas. Falhas de validação
na renderização de templates e no processamento de consultas são informadas como `compile_error`, com
o erro subjacente em `details`, e não como falhas de conexão com o banco.
Verifique a configuração do gráfico ou as expressões do dataset antes de tentar de novo.
Falhas de conexão na consulta do gráfico de uma camada de anotação continuam sendo informadas como
`database_connection_error`, mesmo quando a camada de anotação embrulha a falha como
erro de validação. Exceções de banco tipadas são reconhecidas diretamente; outras
falhas são comparadas com os engines de banco candidatos dos gráficos de anotação. Se
houver vários engines candidatos ou um gráfico não puder ser localizado, só padrões específicos
de erro de conexão contam, e não o fallback de erro genérico de um engine. Se nenhum
engine de anotação puder ser determinado, o engine do dataset principal fornece esses
padrões. A mensagem de erro nomeia a camada de anotação como origem.

<a id="ai-doesnt-see-superset-tools"></a>

### A IA não vê as ferramentas do Superset

- Verifique a conexão no seu cliente de IA (ex.: o ícone de martelo no Claude Desktop)
- Pergunte à IA "Quais ferramentas do Superset estão disponíveis?" para confirmar a conexão
- Reinicie o cliente de IA se você mudou a configuração recentemente

<a id="sunburst-chart-data"></a>

### Dados de gráficos Sunburst

As ferramentas de gráfico do MCP suportam hierarquias Sunburst ordenadas com uma métrica primária e
uma secundária opcional. Quando informada, a razão secundária/primária
define uma escala de cores sequencial (por exemplo, lucro dividido por receita mostra
a margem); quando omitida, as cores dos arcos são categóricas. Use `chart_type: "sunburst"`
em requisições tipadas; o gráfico nativo usa `viz_type: "sunburst_v2"`.

Valores agregados NULL do SQL são renderizados como zero, igual ao frontend do Sunburst,
inclusive em verificações de compilação, prévias e exportações de dados. Valores de métrica em ponto flutuante
não finitos (incluindo infinitos e NaN) são normalizados para null e depois para
zero nesses mesmos caminhos; um agregado que transborda pode, portanto, aparecer como zero,
e não como erro de validação. Colunas de resultado ausentes, strings numéricas e booleanos
continuam inválidos.
As consultas de gráficos também aceitam a configuração `cache_timeout = -1` do Superset para desabilitar o cache.

Prévias ASCII de Sunburst reservam espaço para a contagem de linhas omitidas e marcam linhas
cortadas com pontos. A largura da prévia é limitada em colunas de terminal, inclusive com rótulos
Unicode largos. Timestamps pandas padrão usando pytz UTC ou fusos horários nomeados
mantêm seus deslocamentos e a precisão de nanossegundos nos resultados do MCP.

<a id="gantt-charts-through-mcp"></a>

## Gráficos de Gantt pelo MCP

Use `chart_type: "gantt"` com referências às colunas temporais `start_time` e `end_time`
e uma coluna de tarefa `category`. `series` (opcional) colore os intervalos;
`subcategories: true` separa as tarefas dentro de cada série. Peça a
`get_chart_type_schema` a configuração completa de Gantt e exemplos.

Prévias Vega-Lite de Gantt pulam linhas com limites nulos ou inválidos, intervalos invertidos
ou categoria ausente. Um resultado de consulta vazio produz uma prévia vazia;
um resultado não vazio sem intervalos renderizáveis retorna erro. Campos de resultado ausentes
e estruturas de resultado malformadas continuam retornando erros. As especificações de prévia
contêm no máximo 1.000 linhas renderizáveis e só os campos usados pela visualização.

Ao atualizar um gráfico de Gantt salvo ou em cache, omitir `filters` preserva os filtros
adhoc existentes que não foram gerados. Informar `filters`, inclusive `[]`, os substitui.
O vínculo temporal controlado pelo mapeador é regenerado a partir da configuração informada;
um placeholder nativo inativo `No filter` é substituído por esse vínculo. Estado de filtros
mesclado não suportado é rejeitado, em vez de descartado silenciosamente. Entradas nativas de ordenação
precisam continuar sendo pares válidos `[column, ascending_boolean]`.

O construtor de consultas compartilhado do MCP preserva valores `orderby` salvos explícitos. Em
`mixed_timeseries`, a ordenação primária se aplica só à consulta primária; a ordenação
secundária usa `orderby_b` quando informado. O `order_by` tipado do Gantt continua mapeado
via `order_by_cols` nativo, independentemente dessas chaves de consulta salvas.

O fluxo padrão de prévia primeiro do `update_chart` valida o estado completo da prévia do Gantt,
incluindo o envelope do gráfico salvo. O nome do gráfico (`slice_name`) é
metadado de transporte, não um controle do Gantt; controles de visualização desconhecidos ainda falham
na validação.

Em atualizações de Gantt no mesmo dataset, `tooltip_columns`, `tooltip_metrics`,
`order_by` e `row_limit` omitidos mantêm os valores salvos. Listas vazias explícitas limpam
esses controles, e um limite de linhas informado explicitamente substitui o limite salvo.
Uma troca de dataset não herda as séries, tooltips, ordenação ou filtros antigos.

Um único filtro temporal criado no Explore é mantido quando as configurações temporais são
omitidas, sem acrescentar um segundo vínculo gerado. `temporal_column` ou
`time_range` explícitos substituem esse predicado de tempo nativo; `filters` explícito, inclusive
`[]`, mantém sua semântica de substituição. Vários predicados temporais não suportados
continuam sendo erros de validação. Strings vazias em `x_axis_time_bounds` salvos são tratadas
como limites não definidos, inclusive um intervalo totalmente limpo.

<a id="temporal-simple-filter-values"></a>

### Valores de filtros SIMPLE temporais

Em configurações de gráfico do MCP e em `query_dataset`, comparações pontuais em colunas nativas
DATE/TIMESTAMP exigem uma data ISO estendida (`2000-01-01`) ou datetime
(`2000-01-01T12:30:00`, opcionalmente com `Z` ou deslocamento numérico de fuso), ou um
número finito de milissegundos epoch dentro do intervalo de datetime suportado. Strings só de
dígitos, como `"2000"`, são rejeitadas porque o caminho SQL compartilhado as lê como
milissegundos epoch, e não como anos. Separadores que não sejam de data e deslocamentos de fuso
malformados são rejeitados, em vez de repassados inalterados ao SQL. Filtros de configuração de gráfico
removem espaços ao redor antes da validação; `query_dataset` preserva os espaços
e rejeita strings de data que os contenham.

Para colunas temporais armazenadas como texto com um `python_date_format`, use o formato
armazenado: uma coluna VARCHAR formatada como `%Y%m%d` aceita `"20000101"`
sem reescrevê-lo para `"2000-01-01"`. Os valores precisam corresponder exatamente à
grafia do formato: `%Y-%m-%d` aceita `"2000-01-01"`, não `"2000-1-1"`.
Nomes de meses e dias da semana e AM/PM também precisam seguir a caixa de letras do formato:
`%d-%b-%Y` aceita `"01-Jan-2000"`, não `"01-JAN-2000"` nem `"01-jan-2000"`.
Frações de segundo e deslocamentos de fuso mantêm as grafias aceitas pelo
formato armazenado: `%f` aceita precisão de milissegundos, e `%z` aceita `Z` ou
`+00:00` sem exigir reformatação. Para armazenamento `epoch_s` e `epoch_ms`,
use valores numéricos nas unidades declaradas da coluna, em vez de strings ISO.
Um formato anexado a uma coluna nativa
DATE/TIMESTAMP não muda suas regras de comparação. Uma coluna VARCHAR marcada como
temporal, mas sem formato de armazenamento, mantém a semântica comum de comparação de strings;
a flag temporal sozinha não exige valores de filtro ISO. Membros null suportados em `IN` / `NOT IN`
são preservados. Filtros de configuração de gráfico, filtros salvos do Explore e `query_dataset` aceitam
os sentinelas `<NULL>` e `<empty string>` do handler de consultas compartilhado, inclusive em
listas `IN` / `NOT IN`; eles mantêm a semântica de null e de string vazia, em vez de
serem interpretados como datas. Atualizações de gráficos validam os valores de filtro SIMPLE recém-informados, inclusive nas duas
consultas do Mixed Timeseries. Valores salvos não tocados não bloqueiam atualizações de
configuração não relacionadas; as referências de colunas dos filtros salvos continuam sendo verificadas.
Filtros `TEMPORAL_RANGE` continuam usando a sintaxe separada de intervalo de tempo.

As ferramentas de leitura (`get_chart_data`, `get_chart_preview` e `get_dashboard_data`)
repassam `extra_form_data` pelo caminho de filtros do dashboard, sem a validação de
comparadores descrita acima. Isso preserva strings epoch geradas pelo dashboard,
mas também faz com que anos simples escritos por quem chama, como `"2000"`, sejam interpretados como
milissegundos epoch em colunas temporais nativas. Ao escrever filtros para ferramentas de leitura,
use datas ISO para anos (por exemplo, `"2000-01-01"`) ou milissegundos epoch numéricos;
não passe strings só com o ano.
