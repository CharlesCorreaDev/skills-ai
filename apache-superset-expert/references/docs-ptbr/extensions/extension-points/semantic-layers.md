<a id="semantic-layers"></a>

# Camadas semânticas

Veja [invalidação de cache](../../semantic-layer-cache-clear.md) para o argumento obrigatório
de token de cache na factory e os requisitos de cache do provedor.

Veja [Contexto de execução](#contexto-de-execução) para as garantias de construção do provedor e do modo de conexão, e [Expressões de filtro](#expressões-de-filtro) para o contrato de filtros que os provedores devem respeitar.

As extensões podem registrar implementações customizadas de camada semântica, que permitem ao Superset se conectar a frameworks externos de modelagem de dados. Cada camada semântica define como autenticar, descobrir views semânticas (tabelas/métricas/dimensões) e executar consultas no sistema externo.

```python
from typing import Any

from superset_core.semantic_layers.context import SemanticCredentials, SemanticExecutionContext
from superset_core.semantic_layers.config import SemanticCredentialReadiness
from superset_core.semantic_layers.decorators import semantic_layer
from superset_core.semantic_layers.layer import SemanticLayer
from superset_core.semantic_layers.transport import ProviderTransport

from my_extension.config import MyConfig
from my_extension.view import MySemanticView


@semantic_layer(
    id="my_platform",
    name="My Data Platform",
    description="Connect to My Data Platform's semantic layer",
)
class MySemanticLayer(SemanticLayer[MyConfig, MySemanticView]):
    configuration_class = MyConfig

    def __init__(
        self, configuration: MyConfig, *, cache_token: str,
        context: SemanticExecutionContext, transport: ProviderTransport,
    ) -> None:
        self.configuration: MyConfig = configuration
        self.cache_token: str = cache_token
        self.context: SemanticExecutionContext = context
        self.transport: ProviderTransport = transport

    @classmethod
    def from_configuration(
        cls, configuration: dict[str, Any], *, cache_token: str,
        context: SemanticExecutionContext, transport: ProviderTransport,
        credentials: SemanticCredentials | None = None,
    ) -> "MySemanticLayer":
        config: MyConfig = MyConfig.model_validate(configuration)
        return cls(config, cache_token=cache_token, context=context, transport=transport)

    @classmethod
    def get_configuration_schema(
        cls, configuration: MyConfig | None = None, *, transport: ProviderTransport,
        readiness: SemanticCredentialReadiness,
    ) -> dict[str, Any]:
        return MyConfig.model_json_schema()

    @classmethod
    def get_runtime_schema(
        cls, configuration: MyConfig, runtime_data: dict[str, Any] | None = None,
        *, transport: ProviderTransport, readiness: SemanticCredentialReadiness,
    ) -> dict[str, Any]:
        return {"type": "object", "properties": {}}

    def get_semantic_views(self, runtime_configuration: dict) -> set[MySemanticView]:
        # Return available views from the external platform
        ...

    def get_semantic_view(self, name: str, additional_configuration: dict) -> MySemanticView:
        # Return a specific view by name
        ...
```

**Nota**: o decorator `@semantic_layer` detecta automaticamente o contexto e aplica o prefixo de ID adequado:

- **Contexto de extensão**: ID prefixado como `extensions.{publisher}.{name}.{id}`
- **Contexto do hospedeiro**: ID original usado como está

O decorator registra a classe no registro de camadas semânticas, deixando-a disponível na UI para que os usuários criem conexões. O `configuration_class` deve ser um model Pydantic que define os campos necessários para conectar (credenciais, projeto, banco etc.). O Superset usa o JSON schema do model para renderizar dinamicamente o formulário de configuração.

<a id="api-permissions-and-runtime-availability"></a>

## Permissões de API e disponibilidade em tempo de execução

As APIs semânticas verificam as permissões do endpoint antes de avaliar `SEMANTIC_LAYERS` pelo gerenciador de feature flags. Veja [disponibilidade de camadas semânticas em runtime](../../admin-docs/configuration/feature-flags.md#runtime-semantic-layer-availability) para o comportamento de permissões, papel Public, `OPTIONS` e `IS_FEATURE_ENABLED_FUNC`.

As linhas de views semânticas na listagem combinada de fontes de dados incluem `can_modify`. A
listagem de datasets o usa para habilitar Edit, Delete e exclusão em lote. Ele exige
`can_write` em `SemanticView`, acesso à view e a regra de modificação compartilhada pelos commands de escrita:
administrador, editor concedido via `EXTRA_EDITORS_RESOLVER`,
ou criador. `can_modify` é um booleano e não lista editores; o `changed_by` existente
na linha continua nomeando o último editor, que é o criador até a
primeira edição da view. É um recurso de UI, não um token de autorização de escrita: os commands verificam o acesso de novo,
e ativos dependentes ainda podem impedir a exclusão. A ausência da flag não concede
permissão de modificação.

<a id="provider-obligations-and-isolated-tests"></a>

## Obrigações do provedor e testes isolados

Armazene a instância de configuração já processada no atributo gravável `self.configuration`,
usando o tipo de configuração do provedor. Atribuir um dicionário bruto é
erro de tipo por design; uma `@property` somente leitura não é suportada.
O hospedeiro lê esse atributo para pedir o schema de runtime.
Os dois hooks de schema exigem os argumentos nomeados `transport` e `readiness`.
`get_configuration_schema` com configuração ausente ou readiness diferente de
`SemanticCredentialReadiness.RESOLVED` deve retornar um schema estático, sem I/O
nem provedor construído. O hospedeiro usa essa forma antes de existirem credenciais e
ao identificar campos secretos. Veja [prontidão e falhas](../semantic-provider-boundary.md)
para o contrato de schema e os sinais de erro seguros.

`get_values(dimension, filters)` retorna sua coluna de valores Arrow sob
`dimension.name` em resultados não vazios. O `id` privado e o `verbose_name` de exibição
não são nomes de coluna do resultado. O tratamento legado de coluna única e de resultado vazio
não mudou. Aplique os filtros ou recuse a requisição; nunca os descarte
para tentar de novo. Veja as docstrings de `SemanticView` no SDK para identidade de membros, variantes de grain
e ordenação antes do limite, e o [guia de erros de consulta](../../semantic-query-errors.md)
para recusas tipadas vs. falhas operacionais. A proteção de versão de seleção é uma
fronteira separada e lança `ValueError`; ela não classifica falhas do provedor.

Vincule a construção do provedor ao contexto de execução e ao token de cache fornecidos.
Um provedor sem cache não precisa de cache compartilhado. Um provedor que faz cache precisa
particionar as **buscas de fato**, antes
da descoberta, pelo token e pelo escopo existente de endpoint/credencial/papel/view.
Apenas atribuir `self.cache_token` não é invalidação. O
[guia de cache](../../semantic-layer-cache-clear.md#provider-sdk-contract) descreve
a factory e o comportamento de cache exigidos do provedor. A evolução do transporte de schema
é separada dessas obrigações; use as assinaturas fornecidas pela
versão do SDK que seu provedor suporta.

Para testes sem uma aplicação Superset rodando, instale
`apache-superset-core[testing]` e habilite o plugin do SDK no `conftest.py` raiz:

```python
pytest_plugins = ["superset_core.semantic_layers.testing"]
```

Importe os módulos de provedor decorados **dentro** de um teste ou fixture que peça
`semantic_layer_registration`, depois que ela tiver sido ativada:

```python
def test_configuration(semantic_layer_registration: None) -> None:
    from unittest.mock import create_autospec, MagicMock

    from superset_core.semantic_layers.transport import ProviderTransport
    from superset_core.semantic_layers.config import SemanticCredentialReadiness

    from my_extension.layer import MySemanticLayer

    transport: MagicMock = create_autospec(ProviderTransport, instance=True)
    schema: dict[str, object] = MySemanticLayer.get_configuration_schema(
        transport=transport,
        readiness=SemanticCredentialReadiness.UNRESOLVED,
    )
    assert schema["type"] == "object"
    transport.request.assert_not_called()
```

A fixture substitui apenas o decorator de registro do SDK e o restaura depois
do teste. Ela mantém a classe do provedor intacta, sem registro nem inicialização do hospedeiro.
Ela não emula prefixo de ID, detecção de duplicados nem ciclo de vida de extensão;
mantenha essas verificações em uma trilha de integração com o hospedeiro. Imports no nível do módulo acontecem cedo
demais, e aliases do decorator importados anteriormente não são substituídos. Use processos
de teste de provedor isolados, não um hospedeiro ao vivo. Um exemplo executável, só com o SDK, está em
[`superset-core/tests/semantic_layers/example_provider.py`](https://github.com/apache/superset/blob/master/superset-core/tests/semantic_layers/example_provider.py).
Ele demonstra apenas descoberta e valores; consultas de tabela/contagem não suportadas são
explicitamente recusadas, e não apresentadas como implementação completa de provedor.

Veja [Testando provedores semânticos](../../semantic-layer-provider-testing.md) para a
suíte de conformidade reutilizável do SDK e as fixtures de responsabilidade do provedor.

<a id="http-transport"></a>

## Transporte HTTP

A construção do provedor e os dois pontos de entrada de descoberta de schema também recebem um
argumento obrigatório, apenas nomeado, `transport: ProviderTransport`. É uma capacidade separada do hospedeiro, não
um campo do contexto de execução nem um componente da identidade de vinculação. Veja o
[guia de transporte do provedor](../semantic-provider-transport.md) para orçamentos, política de destinos,
erros e um fake para testes.

<a id="execution-context"></a>

## Contexto de execução

O SDK ainda não lançado usa uma única factory `SemanticLayer.from_configuration` com
os argumentos obrigatórios, apenas nomeados, `cache_token: str` e `context: SemanticExecutionContext`,
e um canal reservado opcional `credentials: SemanticCredentials | None = None`.
Os provedores precisam migrar do hook opcional `from_configuration_with_cache_token`;
não há fallback para a factory legada. A validação de configuração usa o
`configuration_class` Pydantic do provedor, sem construir um provedor.

O contexto congelado contém o `principal_id` autenticado pelo servidor, os
`role_ids` ordenados (incluindo papéis de grupos), `origin`, `is_guest`, `namespace` e um
`identity_digest` opaco. Ele não contém tokens, senhas nem objetos Flask.
Para entradas de identidade inalteradas, o digest é estável dentro de uma instalação entre
processos e requisições, é irreversível e muda com o `SECRET_KEY` do hospedeiro.
Use-o apenas como token opaco de partição, não como identificador durável de usuário nem como
credencial upstream. Os provedores devem tratar uma origem não reconhecida como não suportada;
não devem substituí-la por `REQUEST` nem recair silenciosamente em uma origem suportada.
O digest exclui a RLS por view e a origem. O hospedeiro vincula uma camada e suas views
em um único memo de sessão, com vínculos distintos para contextos diferentes. Os provedores
devem manter o contexto e o token de metadados fornecidos junto com a instância vinculada.

O digest particiona instalação, principal, papéis e status de convidado, **e não
tokens de convidado individuais**. Convidados com os mesmos papéis e namespace compartilham um
digest, mesmo que o usuário, os recursos ou as regras de linha do token sejam diferentes. Ele não deve ser
usado como chave de partição de convidados. Views semânticas recusam regras de linha de convidados; o modo
de conexão usa a mesma conta upstream para todos os convidados. Qualquer suporte futuro a restrições
de convidados precisa incluí-las no material de restrição do cache de resultados, e não na
chave de catálogo do provedor. Métodos que não sejam de conexão continuam desabilitados; habilitá-los precisa
preservar a exigência de recusar convidados.

`ExecutionMethod.CONNECTION` é o único método habilitado. Os provedores declaram
`supported_execution_methods` (padrão: apenas conexão). Nesse método,
resultados e catálogos não devem variar com o contexto: descoberta e execução usam
as credenciais de conexão configuradas. O hospedeiro passa `credentials=None`.
Métodos não suportados e recusas explícitas de política falham antes da construção ou
reutilização do provedor. Esse contrato não substitui a autorização de rotas e objetos.

Inclua o `cache_token` nas chaves do cache de metadados antes de qualquer busca ou descoberta antecipada;
nunca use segredos como chave de cache. As views ecoam o token capturado em
`metadata_cache_token`. O namespace do contexto usa `SEMANTIC_LAYER_CACHE_NAMESPACE`
quando definido; caso contrário, um UUID da instalação lido ou criado na inicialização da app
quando `SEMANTIC_LAYERS` está habilitado, e mantido na memória da app. Uma inicialização com a flag desabilitada pula
o acesso ao banco para o namespace. Se a flag de runtime for habilitada depois, o primeiro acesso
semântico carrega ou cria a mesma identidade persistida nas apps web e worker.
Se a inicialização acontecer antes da criação do banco (por exemplo, no upgrade
pós-instalação do Helm), o acesso semântico tenta a inicialização novamente uma vez por acesso, até
conseguir. Tentativas com falha continuam fechadas (fail-closed); nenhuma identidade temporária é usada.
Após a inicialização bem-sucedida, a resolução do namespace não precisa de acesso ao banco.
Uma nova tentativa de inicialização usa uma conexão independente com o banco de metadados, além
de qualquer outra mantida pelo chamador. Durante falhas repetidas de inicialização ou
primeiro acesso concorrente, um pool saturado pode, portanto, dar timeout; ele nunca recai
em uma identidade temporária. Os operadores podem configurar um namespace estável para evitar
o fallback persistido, ou reiniciar os workers depois que o upgrade do banco terminar.
Namespaces de tenant chamáveis são avaliados no momento da vinculação e sobrescrevem o fallback
da inicialização. Isso é distinto do
namespace de geração de metadados existente; as chaves de cache de gráficos, de valores de coluna e de
membros compatíveis não mudam. Os namespaces de workspace do operador precisam coincidir entre processos.

Os hooks existentes de contenção `semantic_cache_scope`, de identidade de contexto e de
identidade do provedor continuam valendo. Os provedores precisam fornecer material de identidade
completo e sem segredos, ou ignorar a contenção. Um manifest dbt ou um catálogo compilado
continua sendo metadado do provedor e segue a mesma regra de particionamento por token.
Os dois contextos do hospedeiro derivam os IDs de papéis dos papéis efetivos, incluindo concessões via grupos.
A identidade de contexto de contenção do hospedeiro (`SemanticCacheExecutionContext.host_identity`)
inclui um marcador de derivação de papéis efetivos, então as chaves de contenção com escopo de contexto
mudam mesmo quando a lista de papéis está vazia. Isso
impede reutilizar identidades só com papéis diretos depois que concessões via grupo são revogadas e causa
um cache de contenção com escopo de contexto frio; as chaves com escopo de conexão não mudam.
O `identity_digest` do SDK não muda. Os dois tipos de contexto do SDK coexistem:
`from_configuration` recebe `SemanticExecutionContext`, e
`get_semantic_cache_context_identity` recebe `SemanticCacheExecutionContext`.
Uma futura fusão dos dois seria uma mudança incompatível anunciada no changelog
do pacote.
`get_configuration_schema` e `get_runtime_schema` continuam sendo métodos de classe, fora
desse contrato de vinculação de instância.

Nesta entrega só está instalada a inferência de origem requisição/segundo plano; binders explícitos
de MCP/exportação/assíncrono ficam para depois. Antes de habilitar qualquer método que não seja de conexão,
o hospedeiro precisa adicionar fixação de resolução assíncrona, chaves de identidade efetiva e verificações de
recusa em toda fronteira de cache, migração da identidade de contenção, validação do namespace na
inicialização e aplicação de TTL. O canal reservado de credenciais e o enum de origem
não habilitam esses métodos por si só.

<a id="filter-expressions"></a>

## Expressões de filtro

`SemanticQuery.filters` e `GroupLimit.filters` são conjuntos AND de
`FilterExpression = Filter | OrFilter`. `OrFilter` é um grupo congelado de pelo menos
duas folhas `Filter` distintas do mesmo estágio de predicado (WHERE ou HAVING).
Grupos aninhados não são suportados. Preserve os parênteses e parametrize cada folha.
Renderize as folhas em ordem determinística, mantendo os valores vinculados pareados com seus
predicados; a iteração de frozenset não é estável entre processos.

O hospedeiro normaliza os sentinelas `<NULL>` e `<empty string>` da UI antes de converter os
valores. Igualdade com NULL vira `IS_NULL` (desigualdade vira `IS_NOT_NULL`). Pertinência
positiva mista vira `OrFilter(IN(non_null_values), IS_NULL)`; pertinência negativa
mista vira duas folhas AND, `NOT_IN` e `IS_NOT_NULL`. Pertinência
vazia chega aos provedores como uma única folha `IN` ou `NOT_IN` com um `frozenset`
vazio: renderize `IN` vazio como FALSE e `NOT IN` vazio como TRUE (incluindo linhas
NULL), nunca como uma lista SQL vazia. Operandos NULL de comparação/LIKE são rejeitados
antes das chamadas ao provedor.
Exclusões do usuário com operandos não NULL viram
`OrFilter(NOT_EQUALS(value), IS_NULL)`, `OrFilter(NOT_LIKE(value), IS_NULL)` ou
`OrFilter(NOT_ILIKE(value), IS_NULL)`. Seleções `NOT_IN` não vazias sem NULL
também viram `OrFilter(NOT_IN(values), IS_NULL)`. Esses grupos mantêm as linhas
com valor ausente, como nos datasets comuns. Exclusão explícita de NULL e pertinência vazia
mantêm os formatos de folha acima. Essa normalização vale para os filtros de usuário do hospedeiro,
e não para predicados escritos com o SDK; operadores não suportados ainda devem ser recusados.
Comparações escalares usam o primeiro valor da coleção, ou NULL para uma coleção vazia,
como nas fontes de dados nativas.

O `superset_typing.FilterValues` do hospedeiro permite `None` dentro de seleções em lista
e tuplas de tamanho variável. O `FilterValues` do SDK também inclui `None`.

<a id="provider-compatibility"></a>

### Compatibilidade dos provedores

Views semânticas não definem um predicado SQL de fetch-values em nível de dataset. Definir
`apply_fetch_values_predicate: true` em uma consulta chart-data, portanto, não tem efeito para
views semânticas; filtros de consulta explícitos continuam valendo, inclusive filtros de group limit.

`OrFilter` é vocabulário central obrigatório, e não uma capacidade opcional. Todo
provedor precisa renderizar grupos em consultas principais, contagens de linhas e subconsultas
de group limit. Atualize os adaptadores antes do upgrade do hospedeiro/SDK, ou de forma atômica com ele;
adaptadores só de folhas não conseguem consumir seleções positivas mistas com NULL nem exclusões que preservam NULL,
mesmo que antes aceitassem a exclusão como folha. `get_values` mantém
`set[Filter] | None`; o chamador do hospedeiro fornece apenas uma folha LIKE ou nenhum filtro.

Leitores de consultas e de group limit precisam de estreitamento com `isinstance` antes de acessar atributos
de folha como `operator` ou `column`. Atualizar só o SDK não adiciona
suporte ao adaptador. Fixe e teste um hospedeiro/SDK compatível com o adaptador.
O hospedeiro não verifica uma capacidade antes de enviar grupos. Nunca pule silenciosamente
um `OrFilter`: isso descarta uma restrição da consulta. Um adaptador não atualizado pode falhar
durante a execução em vez de retornar um erro de validação do hospedeiro.

Adaptadores que suportam SDKs antigos precisam proteger o import do tipo, inclusive durante
rollback. Não importe `OrFilter` incondicionalmente no carregamento do módulo nesses hospedeiros:

```python
from superset_core.semantic_layers import types as semantic_types

or_filter_type: type | None = getattr(semantic_types, "OrFilter", None)
```

Use o tipo protegido no despacho em runtime (`or_filter_type is not None` seguido
de `isinstance(expression, or_filter_type)`). A renderização agrupada precisa estar implementada
antes de implantar contra um SDK que emite grupos. Mantenha as anotações
que referenciam os novos tipos de união atrás de `TYPE_CHECKING` ou em um módulo de adaptador
específico de versão, para que SDKs antigos ainda consigam carregar o caminho legado de folhas.

<a id="result-caches"></a>

### Caches de resultados

O hospedeiro inclui `semantic-null-filters-v2` nas chaves do cache de resultados semânticos. Isso
separa as respostas calculadas antes das exclusões que preservam NULL durante um deploy
gradual. O contexto do cache de anotações também inclui esse marcador para toda
fonte de dados, então gráficos de datasets comuns com camadas de anotação também reconstroem
seus resultados em cache. Mantenha esse marcador junto das chaves de cache de geração de metadados.

As identidades do cache de contenção usam o formato `v5`, separando predicados agrupados de
entradas antigas só de folhas durante upgrades graduais. Grupos OR exigem conjuntos de grupos
canônicos idênticos para reutilização; eles não são achatados nem usados em provas de subconjunto
ou filtragem de linhas remanescentes. Consultas com predicados agrupados não usam reutilização por rollup.

<a id="declaring-semantic-view-features"></a>

## Declarando funcionalidades de views semânticas

Uma `SemanticView` anuncia o que seu backend suporta pelo frozenset
`features`. A declaração é opcional (opt-in): uma view que não declara nada recebe o comportamento mais
conservador, então um provedor novo é seguro por padrão.

```python
from superset_core.semantic_layers.view import SemanticView, SemanticViewFeature


class MySemanticView(SemanticView):
    features = frozenset(
        {
            SemanticViewFeature.GROUP_LIMIT,
        }
    )
```

Só membros de enum do SDK reconhecidos e não reservados concedem capacidades. Strings brutas,
valores desconhecidos e declarações malformadas são ignorados, e não normalizados.
`ADHOC_COLUMN_EXPRESSIONS` continua importável, mas é reservado: o SDK não tem um
formato de consulta de coluna adhoc suportado, então declará-lo não concede nada.

Os membros suportados são serializados no payload de datasource do Explore como
`semantic_view_features` (seus valores string estáveis). A chave de registro do
provedor deliberadamente **não** é enviada: como o decorator `@semantic_layer`
prefixa os IDs de extensão, não existe uma chave simples estável para publicar, e um comportamento
baseado na identidade do provedor não sobreviveria a esse prefixo.

Para os seletores de colunas, o Explore traduz `semantic_view_features` exatamente uma vez, no
adaptador de datasource para capacidades do seletor
(`superset-frontend/src/explore/components/controls/DndColumnSelectControl/utils/pickerCapabilities.ts`),
em um valor `ColumnPickerCapabilities` neutro em relação ao provedor. Esse adaptador é a
fronteira anticorrupção entre os metadados do provedor e a UI genérica: os componentes de seletor
consomem capacidades e não devem ler `semantic_view_features`, uma chave de
registro ou um nome de exibição editável pelo usuário. Novos comportamentos específicos de provedor
pertencem a uma capacidade, não a uma comparação dentro de um componente de seletor.

Todas as views semânticas recebem seletores de coluna só com opções Saved: suas dimensões são listadas
como opções Saved, com Simple e Custom SQL desabilitados. Isso também vale para payloads
antigos sem `semantic_view_features` e payloads obsoletos contendo o membro
reservado. Expressões não suportadas existentes não são convertidas nem salvas
automaticamente; escolha uma dimensão salva. Datasets SQL comuns mantêm
seus modos de expressão.

<a id="server-pagination"></a>

## Paginação no servidor

Uma view pode declarar `SemanticViewFeature.ROW_OFFSET` quando suporta
offsets de linha não negativos junto com um limite positivo finito. Isso não
promete suporte a offset sem limite, ordenação estável sem sort nem consistência
de snapshot entre páginas. Os provedores continuam responsáveis por validar os formatos de consulta
e devem respeitar os offsets ou retornar um erro claro, nunca repetir silenciosamente
a primeira página.

Os gráficos Table e AG Grid Table leem essa capacidade de
`semantic_view_features`. Para uma view semântica com capacidades ausentes, vazias ou
só desconhecidas, **Server
pagination** continua visível, mas desabilitado, com uma explicação. Datasets SQL
comuns mantêm seus controles existentes. Configurações salvas existentes são preservadas:
uma consulta não suportada continua retornando o erro acionável do provedor até que
o autor desligue explicitamente a paginação no servidor e salve o gráfico. Abrir
um gráfico ou trocar de datasource não reescreve as configurações de paginação. Um controle
salvo como habilitado oferece a ação **Turn off server pagination** ao lado da
explicação assim que os metadados do datasource ficam disponíveis. Durante uma troca de tipo
de datasource, os controles seguem o tipo de datasource selecionado no form data, e não
metadados obsoletos; capacidades de um tipo de datasource diferente não habilitam a paginação.

Essa é uma capacidade opcional de UI, e não uma nova permissão nem um validador de consultas
para todo o hospedeiro. Chamadores diretos da API continuam dependendo da aplicação local do provedor.
Os provedores precisam ser implantados contra uma versão do core compatível antes de importar o
novo membro do enum. Provedores mais antigos continuam válidos com um conjunto de funcionalidades vazio; seus
controles de paginação de Table continuam desabilitados até que optem explicitamente.

<a id="semantic-result-containment-caching"></a>

## Cache de contenção de resultados semânticos

O cache de contenção do Superset é experimental e vem desligado. O provedor precisa
optar explicitamente; os padrões seguros deixam o cache com o provedor e restringem os
resultados a um contexto de execução:

```python
from superset_core.semantic_layers.layer import (
    SemanticCacheCapabilities,
    SemanticCacheExecutionContext,
    SemanticCacheIdentityMaterial,
    SemanticCacheResponsibility,
    SemanticCacheScope,
)

class MySemanticLayer(SemanticLayer[MyConfig, MySemanticView]):
    semantic_cache_responsibility = SemanticCacheResponsibility.SUPERSET
    semantic_cache_scope = SemanticCacheScope.EXECUTION_CONTEXT
    semantic_cache_capabilities = SemanticCacheCapabilities(
        comparisons=True,
        membership=True,
        nulls=True,
        pattern_escape="\\",
    )

    def get_semantic_cache_provider_identity(self) -> SemanticCacheIdentityMaterial:
        return SemanticCacheIdentityMaterial(
            {"provider_version": "v1", "catalog": self.configuration.catalog}
        )

    def get_semantic_cache_context_identity(
        self,
        context: SemanticCacheExecutionContext,
    ) -> SemanticCacheIdentityMaterial:
        return SemanticCacheIdentityMaterial({"tenant": self.tenant_id(context)})
```

O material de identidade precisa ser livre de segredos e incluir toda configuração do provedor que possa
mudar os resultados. No escopo de contexto de execução, o Superset também faz hash do principal,
dos papéis, das claims do guest token e da chave de cache de segurança em nível de linha. Retornar `None` de
qualquer um dos métodos de identidade ignora a contenção. Use `GLOBAL` apenas quando os resultados forem
comprovadamente idênticos entre principals e tenants; a contenção é ignorada em uma view
`GLOBAL` sempre que a segurança em nível de linha do Superset se aplica à requisição, já
que essa variação é invisível para o provedor. Declare apenas as capacidades de filtro
cuja semântica no provedor corresponda exatamente à semântica de pós-processamento do Superset.

`comparisons=True` pressupõe ordenação e igualdade de strings binárias (por code point);
`pattern_escape` pressupõe LIKE SQL sensível a maiúsculas/minúsculas. Provedores que usam collations
insensíveis a maiúsculas/minúsculas não devem optar por essas capacidades. Essas declarações valem para
toda dimensão string exposta pelo provedor, não só para o exemplo consultado.

Estreitar um intervalo de tempo em um eixo com grain sempre exige uma ida ao provedor:
filtros WHERE remanescentes não podem ser aplicados aos inícios de bucket em cache, inclusive quando
o filtro cita a coluna bruta desse eixo.

Os operadores habilitam tanto `SEMANTIC_LAYERS` quanto a feature flag de desenvolvimento
`SEMANTIC_LAYER_CONTAINMENT_CACHE` e configuram dois backends:

- `DATA_CACHE_CONFIG` guarda os resultados em cache e seus descritores. Precisa ser
  um cache persistente compartilhado por todos os processos web e worker, como `RedisCache`.
  O `NullCache` padrão descarta todo valor, então a contenção sempre erraria;
  o `RedisSentinelCache` lê de réplicas que podem ficar atrás do master. Ambos
  desabilitam a contenção na inicialização, em vez de rodá-la de forma ineficaz.
- `DISTRIBUTED_COORDINATION_CONFIG` precisa selecionar `RedisCache` ou
  `RedisSentinelCache`; a contenção exige suas operações atômicas de lease com
  token de dono.

```python
DATA_CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_DEFAULT_TIMEOUT": 86400,
    "CACHE_KEY_PREFIX": "superset_results",
    "CACHE_REDIS_URL": "redis://redis:6379/1",
}
DISTRIBUTED_COORDINATION_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_HOST": "redis",
    "CACHE_REDIS_PORT": 6379,
    "CACHE_REDIS_DB": 2,
}
```

A contenção segue o mesmo timeout de cache que o cache de resultados comum resolve para
uma requisição (customizado, depois do gráfico, depois do dataset); então um timeout de `-1` no gráfico
ignora a contenção totalmente. Ela também respeita `DATA_CACHE_MAX_VALUE_SIZE`: um resultado
maior que esse número de bytes é servido, mas não armazenado. Os padrões limitados são
`SEMANTIC_CACHE_COORDINATION_WAIT_SECONDS = 1.0` e
`SEMANTIC_CACHE_COORDINATION_LEASE_SECONDS = 30`. Um backend ausente ou inadequado
e uma coordenação ausente ou inválida desabilitam, cada um, apenas a contenção, registram um aviso
fixo sem configuração nem conteúdo de consulta e mantêm a execução no provedor
disponível.

O hospedeiro não corta um resultado de cache agregado (rollup) para atender a um limite: quando a
contagem de linhas agregadas excede o limite, ele pede a página ao provedor.
Reutilizar uma correspondência exata em cache ou projetar as colunas pedidas a partir de um
superconjunto em cache preserva a ordem de linhas armazenada pelo provedor. Consultas com offset
de linha diferente de zero ignoram a reutilização por contenção e rodam no provedor; uma ordenação local não consegue
preservar quais linhas iniciais o provedor pularia.

Faça o rollout para um grupo canário de workers depois de registrar a latência do provedor, a taxa de erros
e a saúde do backend de cache para uma linha de base comparável. Observe pelo menos um ciclo normal
de tráfego. A responsabilidade pelos alertas deve ficar com o operador da plataforma semântica.
Acompanhe `semantic_cache.containment.enabled`, `semantic_cache.containment.hit`,
`semantic_cache.containment.miss`, `semantic_cache.containment.bypass`,
`semantic_cache.containment.store_skipped`, `semantic_cache.containment.store_failure`,
`semantic_cache.containment.lookup_failure`, `semantic_cache.containment.transform_failure`,
`semantic_cache.containment.prune_failure`, `semantic_cache.containment.fence_reject`,
`semantic_cache.containment.rollup_refused`,
`semantic_cache.containment.coordination_failure`,
`semantic_cache.containment.unsupported` e `semantic_cache.containment.invalid_configuration`.
Alerte sobre os contadores `semantic_cache.containment.store_failure`,
`semantic_cache.containment.lookup_failure`, `semantic_cache.containment.transform_failure`,
`semantic_cache.containment.prune_failure` e `semantic_cache.containment.coordination_failure`,
e sobre `semantic_cache.containment.unsupported` ou
`semantic_cache.containment.invalid_configuration` inesperados na inicialização.
Os timeouts de socket/conexão da coordenação derivam de `SEMANTIC_CACHE_COORDINATION_WAIT_SECONDS`
(com mínimo de 1 ms para espera zero); eles limitam chamadas de I/O individuais, não a requisição inteira.
Clientes separados de lease/valor usam uma reverificação imediata, não atômica, da posse antes de gravar.
A barreira (fence) atômica em Lua é uma otimização para o mesmo cliente, em clientes injetados explicitamente.
A inicialização padrão da aplicação constrói um cliente de coordenação privado, então
instalações comuns não exercitam essa otimização, mesmo quando os dois caches
apontam para o mesmo servidor Redis. Uma barreira do lado do leitor protege esse caminho
de armazenamento dividido: cada escrita grava um nonce novo tanto no descritor quanto em um envelope
do resultado. Buscas por chave exata e de contenção aceitam apenas nonces não vazios que coincidam.
Um SET obsoleto depois da tomada do lease pode sobrescrever um payload, mas um par divergente
é rejeitado em vez de servido. A busca pode usar outro candidato válido ou
executar no provedor. `semantic_cache.containment.fence_reject` conta as buscas
que rejeitaram pelo menos uma publicação inválida (não valores comuns expirados).

A manutenção reverifica o descritor e o payload atuais sob o lease de mutação
antes de expurgar. Um par correspondente reparado concorrentemente é mantido. O expurgo por rejeição
nunca exclui payloads, que expiram conforme seu próprio TTL. Essa
barreira pode trocar acertos de cache por erros quando um escritor trava; não é uma
transação entre armazenamentos nem promessa de atualizações linearizáveis. A deduplicação de escrita
também exige um par correspondente, então um payload inválido não consegue suprimir seu reparo.
O formato de identidade do cache é `v4`; entradas `v3`, anteriores à barreira, não são reutilizadas.
Valide o caminho de armazenamento dividido sob refreshes forçados concorrentes, pausas de processo inteiro
maiores que o lease e intervalos de tempo estreitados.
Defina limites de rollback específicos da instalação antes do
canário; os gatilhos recomendados são qualquer divergência de resultado do provedor, regressão sustentada de
erros no provedor, falhas de coordenação acima de 1% das mutações de cache ou falhas de busca e
de escrita acima de 5% das requisições semânticas.

Faça rollback desabilitando `SEMANTIC_LAYER_CONTAINMENT_CACHE` e reiniciando todos os processos web
e worker. Confirme a convergência dos workers com o gauge `enabled` em zero em
cada processo e sucesso normal nas consultas ao provedor. Os dados de cache não precisam ser excluídos para o
rollback, porque processos desabilitados não os leem nem gravam.

<a id="choosing-a-default-time-dimension"></a>

## Escolhendo uma dimensão de tempo padrão

Uma view semântica pode definir `preferred_temporal_dimension: str | None = None` como o
`Dimension.name` temporal exposto exato, incluindo qualificação e caixa.
Use o nome de seleção, não um ID privado do provedor nem um rótulo de exibição. O Superset
publica o nome validado como `main_dttm_col`; `granularity_sqla` continua
listando as opções temporais disponíveis. O Explore usa o padrão ao inicializar
um filtro de tempo ausente. Declarações desconhecidas, não temporais ou malformadas são
ignoradas com um aviso ao operador. `None` preserva o fallback sem aviso.

```python
class MySemanticView(SemanticView):
    preferred_temporal_dimension: str | None = "metric_time"
```

O provedor é dono da política de seleção; o hospedeiro não infere significado de negócio
a partir dos nomes de dimensões nem dos sufixos de grain. Variantes de grain que compartilham um nome não são
padrões concorrentes. O kit de conformidade verifica se uma declaração não None nomeia
uma dimensão Arrow de data, timestamp ou hora exposta e permanece inalterada quando
o mesmo catálogo é recarregado. Para nomes com várias variantes, a variante selecionada
precisa ser temporal: primeiro a bruta, depois o grain conhecido mais fino, depois a representação
lexical do grain, como documentado em `Grains`. Uma irmã temporal não
torna elegível uma variante selecionada não temporal. Ele usa as fixtures existentes `semantic_view` e
`semantic_reloaded_view`; os provedores não precisam de novo método nem fixture.

Provedores que omitem a declaração mantêm o fallback existente do Explore para a primeira coluna
temporal. Vínculos de tempo salvos explicitamente continuam autoritativos. Porém,
gráficos salvos com vínculo omitido podem adotar o novo padrão de um provedor e
mudar os resultados **sem que o gráfico seja salvo**. Isso inclui uma consulta com um
filtro temporal explícito, mas granularidade omitida: o filtro continua explícito,
enquanto um intervalo de tempo fornecido independentemente pode adicionar limites na data preferida.
Não há migração de gráficos nem camada de compatibilidade. Um eixo deliberadamente diferente
ou uma divergência existente entre eixo e filtro ainda exige a decisão do autor; o
padrão não a corrige silenciosamente.

A paginação de gráficos em dashboards e resets de filtros vazios não contribuem com seleções de membros
semânticos para outros gráficos. Filtros cruzados que selecionam membros continuam carregando
sua view de origem e versão de seleção, e views incompatíveis continuam rejeitadas.

Table e Interactive Table omitem um grain de duração inativo das requisições semânticas
agregadas quando os metadados atuais provam que todas as colunas selecionadas são não temporais.
O grain salvo é mantido para seleções temporais posteriores. Metadados desconhecidos e
requisições temporais explícitas seguem pela validação semântica normal.
