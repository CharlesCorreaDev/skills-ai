<a id="mcp-integration"></a>

# Integração MCP

A integração com o Model Context Protocol (MCP) permite que as extensões registrem capacidades customizadas para agentes de IA, integradas de forma fluida ao serviço MCP do Superset. As extensões podem oferecer tanto **tools** (funções executáveis) quanto **prompts** (orientação interativa) que os agentes de IA conseguem descobrir e usar.

<a id="chart-dataset-changes"></a>

## Mudanças de dataset em gráficos

A tool nativa `update_chart` exige um `config` completo ao revincular
um gráfico a outro `dataset_id`. Informe o tipo de gráfico e todos os papéis de coluna e
métrica válidos no dataset de destino. Isso vale tanto para prévias quanto para
salvamentos imediatos; revinculações só de dataset retornam erro de validação em vez de
limpar os papéis de consulta salvos. Enviar o ID do dataset atual não exige
um config substituto.

<a id="progressive-canvas-discovery"></a>

## Descoberta progressiva de Canvas

Com a funcionalidade `CANVAS` habilitada, `list_widget_types` e
`get_widget_control_schema` exigem `can_read` em `Canvas`. A permissão de leitura de gráficos,
sozinha, não dá acesso a essas tools.

Comece com `list_widget_types`: seu `definition_version` identifica o formato do documento
Canvas, e o `schema_version` de cada entrada identifica o schema de props atual
disponível para autoria. São contratos separados; props antigas que
podem ser migradas não são anunciadas como schemas históricos de autoria.

Peça `get_widget_control_schema` para o tipo selecionado. A resposta identifica
o `widget_type`, o `schema_version` e o `definition_version`, junto com a raiz mínima
ou os `paths` solicitados. Expanda ramos opcionais só quando necessário. Tipos
desconhecidos retornam um erro estruturado e `schema_version` nulo.

Faça cache dos schemas por tipo de widget e `schema_version`. Atualize a descoberta antes
de usar um schema em cache para escrever props; compare a versão retornada e busque de novo
os schemas que mudaram. Não há notificação push que invalide o cache de um
agente. Sempre envie a versão usada para escrever as props como `schemaVersion` nas
operações de rascunho `add` e `set_props`. Se o servidor for atualizado entre a descoberta
e o envio, essa versão explícita permite que ele migre as props antigas. Omiti-la
faz o servidor tratar as props como escritas para a versão atual dele; ele não consegue
inferir a versão pela forma das props.

Para `filter.select` e `filter.time_range`, os schemas MCP mantêm os tipos e
as restrições de validação de `datasetId` e `column`, mas omitem as enumerações
do dropdown. Descubra um dataset acessível com `list_datasets` e depois suas colunas
filtráveis ou temporais com `get_dataset_info`;
o schema não carrega o catálogo inteiro de datasets nem a lista de colunas. Isso não
concede acesso à fonte. Os formulários de Canvas para humanos mantêm seus dropdowns enriquecidos,
e os outros widgets mantêm seus ramos de schema dinâmicos.

Widgets de extensões podem declarar `mcp_static_fields`, um mapeamento de caminhos de campos
dinâmicos (por exemplo, `dataBinding/datasetId`) para orientações de descoberta. A tool MCP
chama `get_control_schema(..., for_mcp=True)`: os campos declarados pulam seus
enriquecedores e omitem restrições de enum, preservando tipos e validação.
Outros campos dinâmicos continuam sendo enriquecidos, e enums dinâmicos vazios de dropdown são removidos
antes da revelação progressiva. Um widget que sobrescreve `get_control_schema` precisa
aceitar a keyword `for_mcp` e respeitar esse contrato. O caminho REST padrão não
define `for_mcp`, então os formulários para humanos mantêm todos os enriquecedores.

<a id="progressive-source-discovery"></a>

## Descoberta progressiva de fontes

Descubra resumos das fontes antes de pedir membros específicos. Todas as operações
usam as permissões atuais do usuário que age e os controles de privacidade de metadados;
a descoberta não concede acesso posterior para consulta.

<a id="sql-datasets"></a>

### Datasets SQL

Use `list_datasets` para escolher uma fonte e então opte por metadados limitados com
`get_dataset_info`:

```json
{"request":{"identifier":13,"discovery":{"section":"summary"}}}
```

A resposta contém `source: {"type":"table","id":13,"uuid":"<dataset-uuid>"}`, `section` e um
`summary` com UUID, nome, descrição, `is_virtual` e `main_dttm_col`. Ela não
carrega relacionamentos de membros nem retorna a definição SQL do dataset.

```json
{"request":{"identifier":13,"discovery":{"section":"columns","search":"country","page":1,"page_size":25}}}
```

Escolha `columns` ou `metrics`. As páginas contêm `items`, `page`, `page_size`,
`has_more` e `next_page`. Repita a mesma fonte, seção, busca e tamanho de página
com `next_page`; nulo significa o fim. O tamanho de página padrão é 25, máximo 100.
A busca é uma substring literal, sem diferenciar maiúsculas/minúsculas, do nome do membro, nome verboso
ou descrição, limitada a 200 caracteres. Expressões de métricas salvas e valores de linhas
nunca são incluídos.

A seção summary é o padrão quando omitida e ignora busca/paginação.
As páginas de membros trazem o ID e o UUID do dataset em `source`.
`discovery` não pode ser combinado com `select_columns` explícito (incluindo o alias
`columns`) nem com `column_fields`. Omitir `discovery` mantém a resposta e o
comportamento de seleção de campos existentes. As restrições de roteamento de datasets continuam valendo.

<a id="semantic-views"></a>

### Views semânticas

```json
{"request":{"search":"revenue","page":1,"page_size":25}}
```

Passe isso para `list_semantic_views`. Ela retorna `sources`, cada um contendo
`source: {"type":"semantic_view","id":42}`, UUID, nome armazenado e tipo de
provedor, mais os mesmos campos de continuação. A busca casa com nome/descrição armazenados;
os limites de página e de busca são os mesmos da descoberta de membros de datasets. O acesso é filtrado antes
da paginação SQL. Não há contagem total, configuração criptografada, membros, versões de
seleção, chamadas ao provedor nem afirmações de prontidão.

As camadas semânticas precisam estar habilitadas. A permissão de leitura de datasets e as verificações
de privacidade de metadados se aplicam independentemente das concessões de datasource de view/camada. Esta tool
fica indisponível quando o roteamento MCP de datasets SQL está configurado: views semânticas não são
datasets SQL registrados. Um resumo de fonte não implica que o provedor esteja
configurado nem que um determinado consumidor suporte consultá-la. Busque metadados de membros
selecionados só quando necessário, pelas tools de metadados adequadas.

As páginas refletem metadados e concessões ao vivo, não snapshots. Mudanças entre requisições
podem deslocar os limites das páginas; toda requisição verifica o acesso atual novamente.

<a id="what-is-mcp"></a>

## O que é MCP?

O MCP permite que as extensões ampliem as capacidades de IA do Superset de duas formas:

<a id="mcp-tools"></a>

### Tools MCP

Tools são funções Python que agentes de IA podem chamar para executar tarefas específicas. Elas oferecem funcionalidade executável que estende as capacidades do Superset.

**Exemplos de tools MCP:**

- Funções de processamento e transformação de dados
- Cálculos analíticos customizados
- Integração com APIs externas
- Geração de relatórios especializados
- Operações específicas do negócio

Avisos de sanitização são retornados em `warnings` na resposta da tool. O atributo interno de requisição
`sanitization_warnings` não é anunciado nos schemas de entrada;
valores enviados pelo chamador são descartados, e não ecoados nas respostas.

<a id="mcp-prompts"></a>

### Prompts MCP

Prompts oferecem orientação interativa e contexto aos agentes de IA. Eles ajudam os agentes a entender como auxiliar melhor os usuários em fluxos de trabalho específicos ou com conhecimento de domínio.

**Exemplos de prompts MCP:**

- Orientação passo a passo de fluxos de trabalho
- Contexto e conhecimento específicos do domínio
- Assistência interativa para solução de problemas
- Auxiliares de geração de templates
- Recomendações de boas práticas

<a id="finding-charts-by-dataset"></a>

## Encontrando gráficos por dataset

Use `list_charts` com um filtro `datasource_id` para encontrar gráficos de um dataset
SQL específico, em vez de casar por um nome de dataset que pode não ser único:

```json
{
  "request": {
    "filters": [{"col": "datasource_id", "opr": "eq", "value": 42}]
  }
}
```

`eq` e `ne` exigem um único ID inteiro de dataset; `in` e `nin` exigem uma lista
de IDs inteiros. Outros operadores são rejeitados para essa coluna. O acesso existente a gráficos
e as permissões de metadados do modelo de dados continuam valendo. Use
`get_schema(request={"model_type": "chart"})` para descobrir as colunas de filtro e os
operadores suportados.

<a id="getting-started"></a>

## Primeiros passos

<a id="mcp-tools"></a>

## Tools MCP

<a id="basic-tool-registration"></a>

### Registro básico de uma tool

A forma mais simples de criar uma tool MCP é com o decorator `@tool`:

```python
from superset_core.mcp.decorators import tool

@tool
def hello_world() -> dict:
    """A simple greeting tool."""
    return {"message": "Hello from my extension!"}
```

Isso cria uma tool que os agentes de IA podem chamar pelo nome. O nome da tool é, por padrão, o nome da função.

<a id="decorator-parameters"></a>

### Parâmetros do decorator

O decorator `@tool` aceita vários parâmetros opcionais:

**Detalhes dos parâmetros:**

- **`name`**: identificador da tool (os agentes de IA usam isso para chamá-la)
- **`description`**: explica o que a tool faz (ajuda os agentes a decidir quando usá-la)
- **`tags`**: categorias para organização e descoberta
- **`protect`**: se a tool exige autenticação do usuário (padrão `True`)

<a id="naming-your-tools"></a>

### Nomeando suas tools

Em extensões, inclua o ID da extensão no nome das tools para evitar conflitos:

<a id="complete-example"></a>

## Exemplo completo

Um exemplo mais abrangente, mostrando boas práticas:

```python
# backend/mcp_tools.py
import random
from datetime import datetime, timezone
from pydantic import BaseModel, Field
from superset_core.mcp.decorators import tool

class RandomNumberRequest(BaseModel):
    """Request schema for random number generation."""

    min_value: int = Field(
        description="Minimum value (inclusive) for random number generation",
        ge=-2147483648,
        le=2147483647
    )
    max_value: int = Field(
        description="Maximum value (inclusive) for random number generation",
        ge=-2147483648,
        le=2147483647
    )

@tool(
    name="example_extension.random_number",
    tags=["extension", "utility", "random", "generator"]
)
def random_number_generator(request: RandomNumberRequest) -> dict:
    """
    Generate a random integer between specified bounds.

    This tool validates input ranges and provides detailed error messages
    for invalid requests.
    """

    # Validate business logic (Pydantic handles type/range validation)
    if request.min_value > request.max_value:
        return {
            "status": "error",
            "error": f"min_value ({request.min_value}) cannot be greater than max_value ({request.max_value})",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    # Generate random number
    result = random.randint(request.min_value, request.max_value)

    return {
        "status": "success",
        "random_number": result,
        "min_value": request.min_value,
        "max_value": request.max_value,
        "range_size": request.max_value - request.min_value + 1,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
```

<a id="best-practices"></a>

## Boas práticas

<a id="canvas-response-links-and-errors"></a>

### Links e erros nas respostas de Canvas

As tools de Canvas retornam URLs absolutas usando o
`WEBDRIVER_BASEURL_USER_FRIENDLY` do workspace atual, incluindo qualquer prefixo de caminho configurado.
Links de canvas publicados usam o slug canônico (ou ID). Links de rascunho mantêm
`#draft=<token>`; efetivar ou descartar um rascunho retorna o link do canvas
publicado. Criar um canvas com operações iniciais retorna `url` e
`draft_url`, e pré-visualizar um rascunho aponta para o canvas autorizado daquele rascunho.

As falhas de Canvas retornadas mantêm suas categorias de recuperação de validação e de conflito
de revisão. Consultas REST de placement, `preview_widget` e `get_canvas_data` compartilham
a classificação de erros de consulta baseada na exceção mais externa, nunca na causa
aninhada. Negações de acesso a datasource, tabela ou banco retornam texto genérico de acesso
e `DatasetNotAccessible`; o REST retorna 403. A validação da consulta, inclusive uma
subconsulta SQL não permitida, retorna `QueryError` e REST 400, mesmo quando uma causa
aninhada é uma exceção de segurança. Outras recusas de segurança mantêm seu status;
falhas de carga do cache retornam REST 422. Erros estruturados do Superset preservam seu
status e detalhes sanitizados, incluindo diagnósticos de parse e metadados de reconexão
OAuth. Redirecionamentos OAuth mantêm a orientação de autorização nas respostas MCP.
Falhas inesperadas continuam como REST 500 com mensagem genérica e
tracebacks no servidor. `get_canvas_data` informa `error` e `error_type` em
cada widget com falha, sem suas linhas, colunas ou contagem de linhas.

Os diagnósticos de consulta usam os sanitizadores existentes do Superset, sensíveis ao principal:
não convidados autorizados na fonte mantêm diagnósticos conhecidos e acionáveis, enquanto
caminhos sensíveis a convidados aplicam a política de redação existente. O texto de diagnóstico MCP
também exige `can_view_query`; recusas de segurança usam mensagens fixas, e datasets
ausentes aparecem iguais aos inacessíveis. A orientação de reconexão OAuth continua
disponível sem permissão de texto de consulta. Isso não concede
acesso a Canvas para convidados. Diagnósticos MCP visíveis que não sejam de OAuth mantêm o prefixo `The widget's query failed: `,
para que os clientes reconheçam falhas de entrada corrigíveis. Uma expressão de dataset salva
inválida pode exigir uma mudança no dataset; editar o widget não
corrige essa expressão salva.

As métricas do MCP contam os erros de prévia retornados como falhas. Avisos sozinhos continuam
sendo resultados de tool bem-sucedidos, inclusive um renderizador opcional indisponível. Um resultado
de renderizador bem-sucedido mantém sua imagem e opção junto com até dez strings de aviso
acionáveis, cada uma limitada a 500 caracteres. Avisos exigem revisão; o sucesso da tool,
sozinho, não deve ser apresentado como verificação visual bem-sucedida. A string de erro
não vazia do renderizador configurado pelo operador é uma dica de correção para a aplicação:
é limitada a 500 caracteres e retornada com `RendererError` e a
opção resolvida, quando essa opção é um objeto. Essas renderizações com falha definem
`rendered: false` e não retornam imagem, mesmo que a resposta contivesse uma.
Falhas de transporte, HTTP e decodificação, respostas que não são objeto e payloads de erro
malformados retornam, em vez disso, uma orientação fixa
de que o gráfico não foi verificado visualmente, sem publicar detalhes da
exceção nem uma opção. Os clientes podem manter essas verificações visuais indisponíveis como notas
e tratar os erros estruturados do renderizador como problemas acionáveis no gráfico.

O cliente de Canvas limpa as linhas e o texto de consulta anteriores quando mudam os valores de filtro
em runtime, o binding ou o contexto de Canvas, placement, rascunho ou versão. Uma mudança
de filtro inicia uma nova consulta, então os resultados da seleção anterior ficam ocultos enquanto
ela está pendente. Atualizações em segundo plano do mesmo binding, valores de filtro e contexto
mantêm as linhas e o texto de consulta atuais até chegar um resultado ou uma negação. Controles
de filtro descartam as opções antigas quando a fonte ou o contexto mudam; um binding alterado
aplica seu novo padrão, enquanto transições de rascunho mantêm as seleções de bindings
inalterados. Mudanças de Canvas e de versão resetam o estado de filtro pai.
Respostas atrasadas não conseguem restaurar o estado da fonte anterior. Canvases e
rascunhos indisponíveis não retornam URLs identificadoras. As tools de Canvas continuam sujeitas
à feature flag `CANVAS` e às suas verificações de permissão existentes.

<a id="response-format"></a>

### Formato de resposta

Use estruturas de resposta consistentes:

```python
# Success response
{
    "status": "success",
    "result": "your_data_here",
    "timestamp": "2024-01-01T00:00:00Z"
}

# Error response
{
    "status": "error",
    "error": "Clear error message",
    "timestamp": "2024-01-01T00:00:00Z"
}
```

<a id="documentation"></a>

### Documentação

Escreva descrições e docstrings claras:

```python
@tool(
    name="my_extension.process_data",
    description="Process customer data and generate insights. Requires valid customer ID and date range.",
    tags=["analytics", "customer", "reporting"]
)
def process_data(customer_id: int, start_date: str, end_date: str) -> dict:
    """
    Process customer data for the specified date range.

    This tool analyzes customer behavior patterns and generates
    actionable insights for business decision-making.

    Args:
        customer_id: Unique customer identifier
        start_date: Analysis start date (YYYY-MM-DD format)
        end_date: Analysis end date (YYYY-MM-DD format)

    Returns:
        Dictionary containing analysis results and recommendations
    """
    # Implementation here
    pass
```

<a id="tool-naming"></a>

### Nomes de tools

- **Tools de extensões**: use nomes com prefixo, como `my_extension.tool_name`
- **Nomes descritivos**: `calculate_tax_amount` em vez de `calculate`
- **Nomes consistentes**: siga os padrões dentro da sua extensão

<a id="how-ai-agents-use-your-tools"></a>

## Como os agentes de IA usam suas tools

Depois de registradas, os agentes de IA podem descobrir e usar suas tools automaticamente:

```
User: "Generate a random number between 1 and 100"
Agent: I'll use the random number generator tool.
→ Calls: example_extension.random_number(min_value=1, max_value=100)
← Returns: {"status": "success", "random_number": 42, ...}
Agent: I generated the number 42 for you.
```

O agente de IA enxerga, da sua tool:

- **Nome**: como chamá-la
- **Descrição**: o que ela faz e quando usá-la
- **Parâmetros**: quais entradas ela espera (a partir do schema Pydantic)
- **Tags**: categorias para descoberta

<a id="troubleshooting"></a>

## Solução de problemas

<a id="tool-not-available-to-ai-agents"></a>

### Tool não disponível para os agentes de IA

1. **Verifique o registro da extensão**: confirme que o módulo da tool está listado nos entrypoints da extensão
2. **Verifique o decorator**: garanta que `@tool` está aplicado corretamente
3. **Carregamento da extensão**: confirme que a extensão está instalada e habilitada

<a id="input-validation-errors"></a>

### Erros de validação de entrada

Falhas de validação de argumentos retornam MCP `isError: true`, com os caminhos de campo do schema
(como `request.page_size`) e motivos seguros (como `Expected an integer`).
Forneça os wrappers obrigatórios, como `request`, em vez de passar seus campos no
nível superior. Um argumento inesperado de nível superior declarado diretamente sob `request`
recebe o caminho de schema esperado e uma dica de wrapper, por exemplo:
`Validation error in list_datasets: request.page_size: Unexpected top-level argument (place under request)`.
Os diagnósticos omitem os valores recebidos e as mensagens de validadores customizados. Campos não declarados
e chaves dinâmicas de dicionário aparecem como `[field]`; chaves de dicionário e extras aninhados
continuam mascarados mesmo quando casam com um campo declarado em outra parte do
schema. Fora a dica de wrapper de nível superior, só aparecem campos declarados no
caminho de schema correspondente. As respostas incluem no máximo oito erros de validação,
com no máximo oito segmentos de caminho cada. Falhas com mais de 128 erros
retornam um resumo sem dados de entrada em vez dos detalhes individuais, evitando materializar
de imediato toda a coleção de erros para diagnóstico.
Erros de tool já estruturados mantêm seu conteúdo e flag de erro; este
formatador de validação não reinterpreta payloads de erro de domínio.

1. **Models Pydantic**: garanta que os tipos dos campos correspondem às entradas esperadas
2. **Restrições de campos**: verifique se valores mín./máx. e tamanhos de strings são razoáveis
3. **Campos obrigatórios**: confira quais parâmetros são obrigatórios e quais são opcionais

<a id="runtime-issues"></a>

### Problemas em tempo de execução

1. **Tratamento de erros**: adicione blocos try/catch com mensagens de erro claras
2. **Formato de resposta**: use a estrutura consistente de status/error/timestamp
3. **Testes**: teste suas tools com vários cenários de entrada

<a id="development-tips"></a>

### Dicas de desenvolvimento

1. **Comece simples**: comece com tools básicas e acrescente complexidade aos poucos
2. **Teste localmente**: use clientes MCP (como o Claude Desktop) para testar suas tools
3. **Descrições claras**: escreva as descrições das tools como se explicasse a um novo usuário
4. **Tags significativas**: use tags que ajudem a categorizar e descobrir as tools
5. **Mensagens de erro**: ofereça mensagens de erro específicas e acionáveis

<a id="mcp-prompts"></a>

## Prompts MCP

<a id="basic-prompt-registration"></a>

### Registro básico de um prompt

Crie prompts interativos com o decorator `@prompt`:

```python
from superset_core.mcp.decorators import prompt
from fastmcp import Context

@prompt("my_extension.workflow_guide")
async def workflow_guide(ctx: Context) -> str:
    """Interactive guide for data analysis workflows."""
    return """
    # Data Analysis Workflow Guide

    Here's a step-by-step approach to effective data analysis in Superset:

    ## 1. Data Discovery
    - Start by exploring your datasets using the dataset browser
    - Check data quality and identify key metrics
    - Look for patterns and relationships in your data

    ## 2. Chart Creation
    - Choose appropriate visualizations for your data types
    - Apply filters to focus on relevant subsets
    - Configure proper aggregations and groupings

    ## 3. Dashboard Assembly
    - Combine related charts into coherent dashboards
    - Use filters and parameters for interactivity
    - Add markdown components for context and explanations

    Would you like guidance on any specific step?
    """
```

<a id="advanced-prompt-examples"></a>

### Exemplos avançados de prompts

<a id="domain-specific-context"></a>

#### Contexto específico do domínio

```python
@prompt(
    "sales_extension.sales_analysis_guide",
    title="Sales Analysis Guide",
    description="Specialized guidance for sales data analysis workflows"
)
async def sales_analysis_guide(ctx: Context) -> str:
    """Provides sales-specific analysis guidance and best practices."""
    return """
    # Sales Data Analysis Best Practices

    ## Key Metrics to Track
    - **Revenue Growth**: Month-over-month and year-over-year trends
    - **Conversion Rates**: Lead-to-opportunity-to-close ratios
    - **Customer Lifetime Value**: Total value per customer segment
    - **Sales Cycle Length**: Time from lead to close by product/region

    ## Recommended Chart Types
    - **Time Series**: Revenue trends, seasonal patterns
    - **Funnel Charts**: Conversion analysis across sales stages
    - **Geographic Maps**: Regional performance comparison
    - **Cohort Analysis**: Customer retention and growth patterns

    ## Common Pitfalls to Avoid
    - Don't mix different time granularities without proper context
    - Always normalize for business days when comparing periods
    - Consider external factors (holidays, market events) in analysis
    - Segment by relevant dimensions (product, region, channel)

    ## Next Steps
    1. Identify your primary sales KPIs
    2. Create baseline trend charts for each metric
    3. Build comparative views across segments
    4. Set up automated alerts for significant changes
    """
```

<a id="interactive-troubleshooting"></a>

#### Solução de problemas interativa

```python
@prompt("support_extension.troubleshoot_charts")
async def troubleshoot_charts(ctx: Context) -> str:
    """Interactive troubleshooting assistant for chart issues."""
    return """
    # Chart Troubleshooting Assistant

    Let's diagnose your chart issue step by step:

    ## Common Issues and Solutions

    ### 🚫 No Data Showing
    **Possible causes:**
    - Filters are too restrictive
    - Date range doesn't match your data
    - Database connection issues
    - Missing permissions

    **Check:** Try removing all filters and expanding the date range first.

    ### 📊 Unexpected Aggregation Results
    **Possible causes:**
    - Incorrect grouping dimensions
    - Wrong aggregation function (SUM vs COUNT vs AVG)
    - Data quality issues (duplicates, nulls)
    - Time zone mismatches

    **Check:** Verify your GROUP BY columns and aggregation logic.

    ### 🐌 Slow Performance
    **Possible causes:**
    - Large dataset without proper indexing
    - Complex joins or calculations
    - Missing query optimizations
    - Resource constraints

    **Check:** Simplify the query and add appropriate filters first.

    ## Debug Steps
    1. **Start Simple**: Create a basic count query first
    2. **Add Gradually**: Introduce complexity step by step
    3. **Check SQL**: Review the generated SQL for issues
    4. **Test Data**: Verify with a small sample first

    What specific issue are you experiencing?
    """
```

<a id="prompt-best-practices"></a>

### Boas práticas de prompts

<a id="content-structure"></a>

#### Estrutura do conteúdo

- **Use títulos claros** e seções para facilitar a navegação
- **Ofereça passos acionáveis**, e não apenas teoria
- **Inclua exemplos** relevantes para o domínio do usuário
- **Ofereça próximos passos** para continuar o fluxo de trabalho

<a id="interactive-design"></a>

#### Design interativo

- **Faça perguntas** para engajar o usuário
- **Ofereça opções** para cenários diferentes
- **Cite funcionalidades específicas do Superset** pelo nome
- **Aponte para tools relacionadas** quando apropriado

<a id="context-awareness"></a>

#### Consciência de contexto

```python
@prompt("analytics_extension.context_aware_guide")
async def context_aware_guide(ctx: Context) -> str:
    """Provides guidance based on current user context."""
    # Access user information if available
    user_info = getattr(ctx, 'user', None)

    guidance = """# Personalized Analytics Guide\n\n"""

    if user_info:
        guidance += f"Welcome back! Here's guidance tailored for your role:\n\n"

    guidance += """
    ## Getting Started
    Based on your previous activity, here are recommended next steps:

    1. **Review Recent Dashboards**: Check your most-used dashboards for updates
    2. **Explore New Data**: Look for recently added datasets in your domain
    3. **Share Insights**: Consider sharing successful analyses with your team

    ## Advanced Techniques
    - Set up automated alerts for key metrics
    - Create parameterized dashboards for different audiences
    - Use SQL Lab for complex custom analyses
    """

    return guidance
```

<a id="combining-tools-and-prompts"></a>

## Combinando tools e prompts

As extensões podem oferecer tools e prompts que trabalham juntos:

```python
# Tool for data processing
@tool("analytics_extension.calculate_metrics")
def calculate_metrics(data: dict) -> dict:
    """Calculate advanced analytics metrics."""
    # Implementation here
    pass

# Prompt that guides users to the tool
@prompt("analytics_extension.metrics_guide")
async def metrics_guide(ctx: Context) -> str:
    """Guide users through advanced metrics calculation."""
    return """
    # Advanced Metrics Calculation

    Use the `calculate_metrics` tool to compute specialized analytics:

    ## Available Metrics
    - Customer Lifetime Value (CLV)
    - Cohort Retention Rates
    - Statistical Significance Tests
    - Predictive Trend Analysis

    ## Usage
    Call the tool with your dataset to get detailed calculations
    and recommendations for visualization approaches.

    Would you like to calculate metrics for your current dataset?
    """
```

<a id="built-in-dashboard-governance-tools"></a>

## Tools nativas de governança de dashboards

O Superset traz três tools MCP nativas para governança de dashboards:
`manage_dashboard_owners`, `manage_dashboard_roles` e
`manage_dashboard_certification`. Elas existem junto da tool genérica
`update_dashboard` porque alguns campos de governança são inseguros para expor
como listas de substituição completa a um chamador LLM — cada tool recebe, em vez disso,
operações explícitas e restritas, com semântica de segurança própria.

### `manage_dashboard_owners`

Adiciona ou remove proprietários do dashboard (as entradas do tipo USER na lista
`editors`, baseada em Subjects) via `add_owner_ids`/`remove_owner_ids`, nunca
uma lista de substituição completa. Isso protege contra a armadilha dos "proprietários vazios":
`update_dashboard` deixou intencionalmente de ter o campo `owners` porque uma
lista de substituição completa não tem como impedir que um admin a esvazie
de uma vez.

- **Proteção na remoção de proprietários**: uma requisição que deixaria o dashboard com
  zero proprietários é rejeitada. Para transferir a propriedade, adicione o novo proprietário na
  mesma chamada em que remove o último existente.
- **Proteção contra autorremoção**: um chamador não admin que se remove é
  readicionado automaticamente, espelhando a proteção contra bloqueio em que o
  `update_dashboard` já se apoia (a menos que um `EXTRA_EDITORS_RESOLVER`
  esteja configurado). O `warnings` da resposta informa quando isso acontece.
- Editores do tipo ROLE ou GROUP já presentes no dashboard não são tocados.
- Uma requisição sem efeito (ex.: "adicionar" um ID que já é proprietário) retorna uma
  lista `owners` vazia em vez do conjunto atual completo. Pedir a remoção
  de um ID que não é proprietário é rejeitado com um erro que lista os
  IDs dos proprietários atuais, para que um editor ainda consiga ler essa lista.

### `manage_dashboard_roles`

Adiciona ou remove papéis de acesso ao dashboard (as entradas do tipo ROLE na
lista `viewers`, baseada em Subjects) via
`add_role_ids`/`remove_role_ids`, nunca uma lista de substituição completa. Isso
protege contra ampliar ou restringir silenciosamente quem pode ver um dashboard,
e é por isso que o `update_dashboard` deixou de ter o campo `roles`.

- **Relato do `ENABLE_VIEWERS`**: a resposta informa o estado atual da flag
  em `viewers_enabled`, e `warnings` avisa quando ela está desabilitada — mas
  esse aviso é apenas informativo. `raise_for_access` exige uma
  lista `viewers` não vazia em um dashboard publicado independentemente da flag,
  então um papel adicionado aqui restringe o acesso imediatamente, mesmo com
  `ENABLE_VIEWERS` desligado. Remover todas as entradas do tipo ROLE só restaura as
  permissões normais se não restarem visualizadores do tipo USER ou GROUP — como
  `raise_for_access` verifica a lista `viewers` inteira, e não só os papéis, quaisquer
  subjects desse tipo que fiquem no dashboard o mantêm restrito.
- Visualizadores do tipo USER ou GROUP já presentes no dashboard não são tocados.
- Assim como em `manage_dashboard_owners`, uma requisição sem efeito retorna uma lista
  `roles` vazia em vez do conjunto atual completo. Pedir a remoção de um ID de papel
  não atribuído é rejeitado com um erro que lista os IDs de papéis atuais, para que um
  editor ainda consiga ler essa lista.

### `manage_dashboard_certification`

Define ou limpa os campos do selo `certified_by`/`certification_details`,
separados do `update_dashboard` porque certificação é uma preocupação de governança
distinta das edições de layout/tema/metadados.

- **Convenção limpar vs. manter**: `certified_by` e
  `certification_details` são campos opcionais independentes — omita um campo
  (`None`) para mantê-lo, passe uma string vazia para limpá-lo, ou passe
  um valor para defini-lo. Isso espelha a convenção de limpar com string vazia de
  `slug`/`css` já usada pelo `update_dashboard`.
- Os dois campos são sanitizados antes de serem armazenados, já que são exibidos como
  selo/tooltip ao lado do título do dashboard. Uma entrada que, sanitizada, fica
  vazia (só HTML ou só espaços) é rejeitada em vez de limpar
  o campo silenciosamente — os chamadores precisam passar uma string vazia explícita
  para limpar.
- O `changed_fields` da resposta lista quais campos foram de fato aplicados.

<a id="native-filter-dataset-updates"></a>

## Atualizações de dataset em filtros nativos

Quando `manage_native_filters` altera o `dataset_id` de um filtro de coluna de tempo ou de
time grain, ele limpa o padrão salvo se a coluna temporal ou o
time grain selecionado não existir no dataset substituto. Padrões compatíveis são
preservados. Esses dois tipos de filtro apontam para um dataset, não para uma coluna, então adicionar um
com `column` é rejeitado em vez de armazenar um filtro sem ela.

Definir `dataset_id` em um filtro select, de intervalo numérico, time grain ou
coluna de tempo vinculado a uma view semântica troca o alvo dele para um dataset SQL e
limpa sua máscara de padrão semântico, incluindo as fontes de seleção mesmo que o
valor armazenado seja nulo. Filtros select obrigatórios reconstroem o predicado de
seleção vazia para o alvo SQL. Um padrão de select explícito na mesma atualização
substitui o padrão semântico.

Todas as especificações de filtros novos (select, intervalo de tempo, intervalo numérico, time grain,
coluna de tempo e divisor) compartilham a validação de campos por tipo do caminho de atualização.
Campos inaplicáveis não nulos são rejeitados, incluindo `False` e listas vazias;
nulo continua equivalente à omissão. Em particular, `default_value` e as
flags exclusivas de select só são aceitos em filtros select, `default_time_range`
só é aceito em filtros de intervalo de tempo, e divisores rejeitam campos específicos
de tipo e escopo de gráfico. A regra fica em `validate_native_filter_type_fields`,
em `superset/mcp_service/dashboard/schemas.py`.

`apply_dashboard_filters` resolve o dataset de um filtro de coluna de tempo ou time grain
com a mesma verificação vinculada ao dashboard que a barra de filtros usa para listar as opções, então
um visualizador do dashboard que consegue escolher um valor na barra de filtros consegue aplicá-lo aqui.

<a id="native-filter-choice-discovery"></a>

## Descoberta de opções de filtros nativos

`get_dashboard_info` pode descobrir as opções de dropdown que o chamador está autorizado a
selecionar. As chamadas existentes continuam retornando só metadados. Defina `include_filter_values` como `true`
e mantenha `native_filters` em `select_columns` para pedir as opções:

```json
{
  "request": {
    "identifier": 123,
    "permalink_key": "current-snapshot",
    "include_filter_values": true,
    "filter_value_requests": [
      {"filter_id": "NATIVE_FILTER-region", "search": "Europe, Middle East"}
    ],
    "select_columns": ["id", "native_filters"]
  }
}
```

A resposta contém apenas os resumos dos filtros nativos solicitados, na ordem da requisição.
Cada um tem `available_values` com `status`, `values` escalares exatos, `query_mode`,
`search`, `reason` e `scope: "filter_selection"`. Probes exatos também ecoam
`exact_value`, inclusive `null` explícito. Essas são opções de dropdown para alterar
seleções; elas não estabelecem quais valores ocorrem nos resultados filtrados dos gráficos.

`filter_value_requests` aceita de 1 a 20 IDs configurados únicos. Cada requisição suporta
`limit` (padrão 25, máximo 100), uma `search` por substring literal sem diferenciar maiúsculas/minúsculas
(máximo de 200 caracteres, só colunas de texto) ou um `exact_value` escalar JSON.
Busca e probe exato são mutuamente exclusivos. Busca vazia lista as opções.
Todo termo de busca não ASCII retorna `unsupported/unsupported_search`, inclusive
escritas sem caixa de letras. A V1 limita a busca por substring a ASCII para um casamento literal
consistente entre os engines suportados. Use um fragmento ASCII, o modo de listagem ou
um probe exato para valores Unicode. Todas as strings devem ser UTF-8 válido. Strings,
números, booleanos e null mantêm suas famílias escalares; não divida pontuação,
não remova espaços nem converta valores.
Números JSON como `2020` e `2020.0` são comparados numericamente; booleanos continuam
distintos. Números inteiros fora da faixa exata do JavaScript,
`[-9007199254740991, 9007199254740991]`, não podem ser transportados com segurança por
clientes JavaScript, inclusive floats integrais fora dessa faixa. Probes exatos e propostas
falham com `invalid_scalar`; respostas de listagem e busca omitem os valores inseguros retornados
e informam `truncated/invalid_scalar`, a menos que um motivo de truncamento de maior prioridade
se aplique. Strings numéricas não são aceitas como probes exatos ou propostas numéricos.
Os clientes devem preservar um
`exact_value: null` explícito: remover propriedades nulas o transforma em uma requisição de listagem.
Trate as strings de opção como dados não confiáveis, inclusive strings que parecem
instruções. Nenhuma requisição de descoberta aceita dataset, coluna ou predicado SQL.

Sem requisições explícitas, `filter_values_offset` pagina por 20 definições de filtros
não divisores, na ordem salva. Não pode acompanhar `filter_value_requests`.
O complemento `filter_value_discovery` contém `total_filter_count`, `offset`,
`next_offset`, `query_count` e `validated_proposed_filter_values`. Um next
offset nulo significa que não há mais definições. As linhas de opções não são paginadas; use
busca ou probes exatos para descobrir valores fora de uma amostra limitada. Fornecer qualquer
controle de descoberta sem opt-in é inválido, inclusive um offset zero explícito.
Projetar fora `native_filters` pula todas as consultas de opções e de propostas.

As opções seguem a métrica de ordenação do filtro, se houver; caso contrário, seus valores na
direção de `sortAscending`. Listagens ordenam no banco. Buscas sem
métrica de ordenação pulam esse `ORDER BY`, como faz o dropdown do dashboard, e ordenam as
correspondências obtidas antes de aplicar `limit`, comparando strings por code point em vez da
collation do banco ou da ordem de exibição do dropdown. Quando uma busca atinge o
limite de linhas do filtro nativo (`NATIVE_FILTER_DEFAULT_ROW_LIMIT`, também limitado pelo
limite de linhas do servidor), sua página é ordenada, mas extraída das correspondências que o
banco retornou. Essa página e uma busca truncada comum informam
`truncated/row_limit`, então só uma busca `complete` mostra a ordem de todas as correspondências.

`complete` estabelece completude apenas para o modo, o predicado e as seleções pai
efetivas autorizadas especificados. `truncated` nunca estabelece ausência.
Quando vários limites se aplicam, a prioridade dos motivos é `response_limit`, depois
`row_limit`, depois `invalid_scalar`. Uma listagem limitada por linhas ou por resposta pode,
portanto, também ter omitido valores inseguros; seu tamanho retornado não estabelece
quais valores adicionais existem.
`unavailable` e `unsupported` trazem um motivo explícito e nenhum valor; eles não devem
disparar valores de fallback adivinhados. A V1 suporta filtros Select comuns baseados em tabela,
com operadores exatos nativos e alvos string, numéricos ou booleanos.
Os alvos devem mapear para tipos escalares string, numéricos ou booleanos. DATE, TIMESTAMP,
tipos UUID nativos não mapeados, alvos semânticos, malformados e múltiplos não são
suportados, assim como outros tipos de filtro e seleções inversas. `invalid_scalar`
significa que um valor não é suportado ou não pode ser transportado com segurança pelos clientes;
não significa que o banco ou o JSON não consigam representar o valor original.
`not_requested` é reservado para resumos retidos não agendados; páginas comuns de
descoberta não o emitem.

Chamadas avulsas sem estado hidratam os padrões salvos. A descoberta de opções exige
um `dataMask` em dicionário para o estado de seleção, inclusive um dicionário vazio para um
snapshot que restaura os padrões. Um `dataMask` em dicionário fornecido é autoritativo.
Apenas em chamadas sem escopo, um snapshot vazio ou contendo apenas
`activeTabs`, `anchor`, `urlParams` e `chartStates` pode omitir `dataMask` ou defini-lo
como null, correspondendo à hidratação de padrões da UI do dashboard. Essa exceção rejeita
`urlParams` com `native_filters` ou `native_filters_key`, porque essas seleções
de URL não podem ser hidratadas como data masks brutas. Outras formas sem máscara,
incluindo seleções sem wrapper, `data_mask`, `filters`, chaves não relacionadas e
`applied_filters` ou `native_filter_values` só de resumo, retornam `state_invalid`;
isso não muda o tratamento de snapshots só de metadados. Snapshots fornecidos devem
pertencer ao dashboard autorizado; estado inválido ou expirado nunca
recai nos padrões. `permalink_key` ou `filter_state` nulos explícitos, e uma
chave de permalink vazia, retornam `state_invalid`; omita-os para pedir os padrões
avulsos. O schema de requisição não anuncia padrões para esses campos nem para os
controles de descoberta, então clientes que preenchem padrões de schema mantêm esse comportamento.
IDs de filtros excluídos em um snapshot de resto válido são ignorados, como na
UI do dashboard.
Contêineres ou entradas de snapshot malformados invalidam o snapshot inteiro. Estado pai
de intervalo ou outro não select inválido fornecido retorna `state_invalid`; padrões pai
salvos inválidos retornam `parent_unresolved`. Uma seleção obsoleta e incompatível
em um filtro configurado bloqueia os filtros dependentes que precisam
dessa seleção; o próprio dropdown dele continua descobrível, porque a própria seleção
não o restringe. Filtros não relacionados ainda podem ter sucesso. A hidratação de snapshot pode
restaurar strings numéricas canônicas (incluindo notação decimal e de expoente) apenas
quando a conversão é sem perda e valores integrais ficam dentro da faixa inteira exata
acima. Valores booleanos de snapshot `0` e `1` são hidratados como false e true.
Isso não relaxa a validação escalar pública de probes exatos/propostas. Sob
`X-Superset-Dashboard-Scope`, a descoberta precisa tratar do dashboard ativo e
fornecer um `dataMask` em dicionário, mesmo que seu mapa de filtros de gráficos esteja vazio.
Estado omitido, `{}` e um `dataMask` ausente ou nulo retornam `state_missing`;
`{"dataMask": {}}` é aceito. Um `dataMask` não nulo e que não é dicionário é inválido.
Os metadados de estado selecionado continuam redigidos para usuários restritos. A descoberta
preserva o acesso apenas pelo dashboard, as restrições de convidados,
a segurança em nível de linha, os predicados de dropdown salvos e as seleções pai
transitivas. A própria seleção do alvo e filtros não relacionados não restringem seu
dropdown. Seleções pai que passam na validação do snapshot usam então o
tratamento nativo de valores do dashboard, então em colunas string os sentinelas `<NULL>` e
`<empty string>` e tabs e quebras de linha nas pontas se comportam como no
dropdown do dashboard. A validação ainda rejeita valores que não correspondem ao tipo
da coluna pai, como `"true"` em uma coluna booleana ou `"\t1\n"` em uma coluna
numérica, como descrito acima. Pais de intervalo, tempo e time grain cujo estado
carrega predicados sem valor tipado retornam `parent_unresolved`, assim como pais
select. As tools analíticas mantêm seu escopo de dashboard existente.

Seleções inválidas de coluna de tempo e alvos de coluna de filtros nativos incluem os nomes
de colunas disponíveis nos erros apenas para chamadores com acesso aos metadados do modelo de dados.
Para chamadores restritos, seleções inválidas de coluna de tempo usam o mesmo erro neutro
para nomes de colunas ausentes, não temporais e ambíguos, e a resposta de
`apply_dashboard_filters` omite a coluna de tempo aplicada, como faz
`get_dashboard_info`.
Erros de valor desconhecido também omitem a coluna alvo configurada para chamadores restritos;
as sugestões de valores de filtro mantêm suas verificações de acesso a dados existentes.

O SQL de datasets virtuais renderiza Jinja com o mesmo form data do dropdown do
dashboard, incluindo os `urlParams` do snapshot (exceto `standalone` e `edit`),
intervalos de tempo herdados dos pais e o limite de linhas do filtro nativo como `row_limit`
(`NATIVE_FILTER_DEFAULT_ROW_LIMIT`, limitado pelo limite de linhas do servidor); o `limit`
de uma requisição limita apenas as opções retornadas. `metrics` contém apenas a métrica de ordenação
do filtro, como no dashboard. Para um alvo numérico cujos templates leem `metrics`
ou chamam a macro `metric`, a descoberta não consegue distinguir SQL NULL de NaN em resultados
float, então omite essas opções e informa `truncated/invalid_scalar`.
Quando esse SQL, ou outro template da própria consulta do dataset (uma coluna calculada,
uma métrica ou a segurança em nível de linha do dataset), lê a coluna alvo
por uma macro de filtro como `get_filters`, a macro recebe o probe da própria descoberta
sem sua semântica literal; então a busca retorna
`unsupported/unsupported_search`, probes exatos retornam
`unsupported/unsupported_target` e as propostas para essa coluna não são
validadas. Predicados de dropdown salvos, a segurança em nível de linha nas tabelas subjacentes
de um dataset virtual e SQL incluído pela macro `dataset` renderizam sem
o probe, como no dropdown listado, então o probe só escolhe entre as
opções que esse dropdown lista.
Templates que leem a variável de contexto bruta `filter` também tornam a busca e os
probes exatos não suportados, porque esses predicados diferem das seleções nativas.
Isso inclui a métrica de outro dataset que um template renderiza por
`metric('name', dataset_id)`, já que a macro a renderiza com o contexto desta consulta.
Uma chamada `metric` sem argumentos literais, ou que nomeie um dataset que o
chamador não pode ler ou uma métrica que esse dataset não tem, é tratada como leitura de `filter`.
Esses probes são rejeitados antes da execução da consulta. Listagens, buscas vazias e
propostas de pais continuam suportadas. Um dropdown nunca renderiza a própria seleção, então
uma proposta para um pai cujos templates leem `filter` é conferida contra as
opções listadas desse pai, em vez de por um predicado `IN` na sua coluna;
valores além do limite de linhas do filtro nativo não são validados. Outras propostas usam
o formato nativo `IN` e ainda seguem a restrição de macro de filtro acima; uma
proposta listada não envia predicado na própria coluna, então macros de filtro nunca
a recebem.

Para uma mudança simultânea de pai e filho, primeiro estabeleça a escolha exata do pai,
depois forneça `proposed_filter_values: [{"filter_id": "parent-id", "values": ["EMEA"]}]`
ao descobrir o filho. As propostas aceitam até 20 IDs de ancestrais configurados,
cada um com até 20 valores escalares para um ancestral multisseleção ou um valor para um
ancestral de seleção única; mais valores para um ancestral de seleção única, um ID que não é
ancestral ou um valor incompatível tornam a requisição inteira `invalid_request`.
Tipos de ancestral não suportados falham em runtime com
`proposal_invalid`; a validação da requisição, sozinha, não estabelece suporte. As propostas
são validadas na ordem de dependência contra um snapshot clonado; elas não alteram um
permalink nem o dashboard ao vivo.
Resolva todas as seleções solicitadas antes de aplicá-las juntas por ID de filtro.

Uma chamada agenda no máximo 20 consultas sequenciais a datasets, incluindo consultas com falha
e validação de propostas, e para de agendar depois de dez segundos. Os timeouts de banco
existentes continuam valendo para consultas em andamento. O envelope de opções é limitado a 20 KiB
de UTF-8 serializado e a resposta completa ao limite de resposta MCP configurado.
A limitação de tamanho remove valores de opção inteiros e marca as listas afetadas como
`truncated/response_limit`; ela nunca corta um valor transformando-o em outra string. Um
envelope que não cabe retorna um erro compacto de limite de tamanho. As chamadas de opções ignoram
o cache externo de respostas de tools;
o cache autorizado de consultas continua disponível após a validação de autorização.
Defina `force_refresh: true` ou `use_cache: false` para ignorar resultados de consulta em cache em
todo dropdown solicitado e consulta de validação de proposta de pai. Com as configurações
de cache padrão, essas consultas podem reutilizar resultados em cache autorizados.
Falhas de admissão no warehouse (erros de ocupado) derrubam a chamada inteira, então os chamadores devem
tentar novamente em vez de tratá-las como escolha inválida ou resultado parcial.
`query_not_executed` distingue falhas antes da execução de `query_failed`.
Erros de OAuth retornam a orientação existente de autenticação de banco para a chamada.

<a id="next-steps"></a>

## Próximos passos

- **[Desenvolvimento](./development.md)** — estrutura do projeto, APIs e fluxo de desenvolvimento
- **[Segurança](./security.md)** — boas práticas de segurança para extensões
