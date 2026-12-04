<a id="dependencies"></a>

# Dependências

Este guia explica como gerenciar dependências nas suas extensões do Superset, incluindo a diferença entre APIs públicas e código interno, e boas práticas para manter extensões estáveis.

<a id="core-packages-vs-internal-code"></a>

## Pacotes centrais vs. código interno

As extensões rodam no mesmo contexto do Superset em tempo de execução. Isso significa que, tecnicamente, o desenvolvedor de extensões pode importar qualquer módulo do código do Superset, não apenas as APIs públicas. Entender a distinção entre código público e interno é fundamental para construir extensões fáceis de manter.

<a id="documented-apis"></a>

### APIs documentadas

Os pacotes centrais usam [versionamento semântico](https://semver.org/lang/pt-BR/). O nome de um pacote, por si só, não torna todo import dentro dele uma API suportada. Use os imports documentados para o seu público:

| Pacote                  | Público                         | Uso suportado                                                      |
| ----------------------- | ------------------------------- | ------------------------------------------------------------------ |
| `@apache-superset/core` | Extensões de frontend           | APIs, componentes e hooks de frontend documentados                 |
| `apache-superset-core`  | Provedores semânticos           | Contratos de provedor listados abaixo                              |
| `apache-superset-core`  | Extensões de backend do hospedeiro | APIs vinculadas ao hospedeiro documentadas, incluindo models e DAOs |

O contrato de provedor de `apache-superset-core` é importado destes módulos explícitos. A raiz do pacote `superset_core.semantic_layers` também reexporta `SemanticCredentialReadiness`, `SemanticBackendError` e os tipos de transporte; prefira os caminhos de módulo abaixo:

| Módulo | Símbolos de provedor suportados |
| ------ | ------------------------------- |
| `semantic_layers.decorators` | `semantic_layer` |
| `semantic_layers.layer` | `SemanticLayer`, `SemanticCacheResponsibility`, `SemanticCacheScope`, `SemanticCacheCapabilities`, `SemanticCacheExecutionContext`, `SemanticCacheIdentityMaterial` |
| `semantic_layers.view` | `SemanticView`, `SemanticViewFeature` |
| `semantic_layers.context` | `ExecutionOrigin`, `ExecutionMethod`, `SemanticExecutionContext`, `SemanticCredentials` |
| `semantic_layers.types` | `Grain`, `Grains`, `Dimension`, `Metric`, `AdhocExpression`, `AggregationType`, `Operator`, `PredicateType`, `FilterValues`, `Filter`, `OrFilter`, `FilterExpression`, `OrderDirection`, `OrderTuple`, `GroupLimit`, `SemanticRequest`, `SemanticResult`, `SemanticQuery` |
| `semantic_layers.config` | `build_configuration_schema`, `check_dependencies`, `SemanticCredentialReadiness` |
| `semantic_layers.errors` | `SemanticQueryErrorCode`, `SemanticQueryRejectedError`, `SemanticResultCompletenessError`, `SemanticResultCompletenessReason`, `SemanticBackendError` |
| `semantic_layers.transport` | `ProviderTransport`, `ProviderResponse`, `ProviderRequestError`, `ProviderRequestFailure`, `RequestBudget` |
| `semantic_layers.testing` | `SemanticProviderConformance` e as fixtures de pytest documentadas |

Prefixe cada módulo com `superset_core.` nos imports Python. A lista cobre os símbolos voltados a provedores; um tipo ser suportado não implica que toda funcionalidade ou valor de enum seja suportado por todas as versões do hospedeiro. Consulte o [guia de provedores de camada semântica](./extension-points/semantic-layers.md) para o uso e o [guia de testes de provedores](../semantic-layer-provider-testing.md) para o kit de testes.

`SemanticCredentials` é um canal reservado para futuras credenciais que não sejam de conexão; os provedores não devem tratá-lo como identidade de cache. O hospedeiro fornece `ExecutionOrigin.REQUEST` durante uma requisição e `ExecutionOrigin.BACKGROUND` fora de uma. Para usuários autenticados, consultas assíncronas de gráficos e chamadas MCP fora de um contexto de requisição Flask usam `BACKGROUND`, mantendo o principal do usuário. `MCP`, `ASYNC_QUERY` e `EXPORT` estão definidos, mas ainda não há binders explícitos instalados; `CONFIG` é reservado. Os provedores devem tratar as origens que o hospedeiro fornece e rejeitar as desconhecidas.

Os dois tipos de contexto são suportados e não são intercambiáveis. `SemanticLayer.from_configuration` recebe `SemanticExecutionContext`, a identidade de vinculação; `SemanticLayer.get_semantic_cache_context_identity` recebe `SemanticCacheExecutionContext`, a identidade de contenção do cache. Confie em cada um apenas no hook que o recebe. Uni-los seria uma mudança incompatível e seria anunciado no changelog do pacote.

Extensões do hospedeiro são um público à parte. `superset_core.semantic_layers.models.SemanticLayerModel` e `SemanticViewModel`, e `superset_core.semantic_layers.daos.AbstractSemanticLayerDAO` e `AbstractSemanticViewDAO`, são interfaces de persistência vinculadas ao hospedeiro. Elas dependem do hospedeiro Superset e do seu ambiente Flask-AppBuilder/SQLAlchemy; um provedor semântico autônomo não precisa importá-las. Outras APIs para extensões do hospedeiro são suportadas quando a documentação do respectivo ponto de extensão cita o caminho de import.

<a id="internal-code-unstable"></a>

### Código interno (instável)

Código fora da API documentada para o público em questão é interno. Isso inclui:

- Imports diretos de módulos de `superset-frontend/src/`
- Imports diretos de módulos Python de `superset/` (fora de `superset_core`)
- Funções, classes ou utilitários não documentados dentro de um pacote central

> ⚠️ **Use por sua conta e risco:** código interno pode mudar a qualquer momento, sem aviso. Se você depende de módulos internos, sua extensão pode quebrar quando o Superset for atualizado. Não há garantia de retrocompatibilidade para código interno.

**Exemplo de imports internos vs. públicos:**

```typescript
// ✅ Public API - stable
import { Button, sqlLab } from '@apache-superset/core';

// ❌ Internal code - may break without notice
import { someInternalFunction } from 'src/explore/components/SomeComponent';
```

```python
# ✅ Public API - stable
from superset_core.common.models import Database
from superset_core.common.daos import DatabaseDAO

# ❌ Internal code - may break without notice
from superset.views.core import SomeInternalClass
```

<a id="api-evolution"></a>

## Evolução das APIs

Os pacotes centrais ainda estão evoluindo. No `apache-superset-core`, releases minor `0.x` podem alterar contratos documentados; releases patch devem preservá-los, exceto por correções necessárias de corretude ou segurança. A partir da `1.0`, mudanças incompatíveis em APIs documentadas exigem um release major; adições compatíveis, um minor; e correções, um patch. A versão do pacote é a versão do contrato; não existe um número de contrato separado para a camada semântica.

Uma entrada de changelog ainda não lançada descreve o próximo release do pacote sem mudar a versão instalada. Os metadados de versão de `apache-superset-core`, `apache-superset-extensions-cli` e `@apache-superset/core` são incrementados juntos, como parte do processo de release.

Antes de remover ou alterar uma API Python documentada, normalmente a marcamos como obsoleta na documentação e no [changelog do pacote](https://github.com/apache/superset/blob/master/superset-core/CHANGELOG.md), oferecemos um caminho de migração e emitimos `DeprecationWarning` quando um aviso em tempo de execução é viável. Mantenha o caminho obsoleto por pelo menos um release minor, quando possível. Uma correção de segurança ou de corretude pode exigir uma transição mais curta; a nota de release deve descrever o impacto. O changelog registra adições, descontinuações, remoções e mudanças de comportamento a partir do próximo release do pacote. Uma entrada não lançada não é uma versão instalável.

**O que isso significa para desenvolvedores de extensões:**

- Leia as notas de release ao atualizar o Superset
- Teste suas extensões contra as novas versões do Superset antes do deploy
- Participe das discussões sobre mudanças de API para influenciar a direção
- Em alguns casos, usar dependências internas pode ser aceitável enquanto a API pública para o seu caso está sendo desenvolvida

<a id="when-internal-dependencies-may-be-acceptable"></a>

### Quando dependências internas podem ser aceitáveis

Embora APIs públicas sejam sempre preferíveis, há situações em que usar código interno pode ser razoável:

1. **Funcionalidade faltando**: a API pública ainda não expõe o que você precisa
2. **Extensões protótipo/experimentais**: você está explorando capacidades antes de se comprometer com uma implementação estável
3. **Período de transição**: você precisa de uma funcionalidade planejada para a API pública, mas ainda não lançada

Nesses casos, documente claramente suas dependências internas e planeje migrar para as APIs públicas quando estiverem disponíveis.

<a id="core-library-dependencies"></a>

## Dependências de bibliotecas centrais

Um princípio importante da arquitetura de extensões do Superset é que **não oferecemos abstrações sobre dependências centrais** como React (frontend) ou SQLAlchemy (backend).

<a id="why-we-dont-abstract-core-libraries"></a>

### Por que não abstraímos bibliotecas centrais

Abstrair bibliotecas como React ou SQLAlchemy iria:

- Gerar custo de manutenção para manter as abstrações sincronizadas com o upstream
- Limitar o acesso a todo o poder dessas bibliotecas
- Adicionar camadas de abstração desnecessárias
- Fragmentar o ecossistema com variantes específicas do Superset

<a id="depending-on-core-libraries-directly"></a>

### Dependendo diretamente das bibliotecas centrais

Os desenvolvedores de extensões devem depender e usar as bibliotecas centrais diretamente:

**Frontend (exemplos):**

- [React](https://react.dev/) — framework de UI
- [Ant Design](https://ant.design/) — biblioteca de componentes de UI (prefira os componentes do Superset de `@apache-superset/core/components` quando disponíveis, para preservar a consistência visual)
- [Emotion](https://emotion.sh/) — estilização CSS-in-JS
- ...

**Backend (exemplos):**

- [SQLAlchemy](https://www.sqlalchemy.org/) — toolkit de banco de dados
- [Flask](https://flask.palletsprojects.com/) — framework web
- [Flask-AppBuilder](https://flask-appbuilder.readthedocs.io/) — framework de aplicação
- ...

> **Info — compatibilidade de versões:** quando o Superset atualiza suas dependências centrais (ex.: uma nova versão major do Ant Design ou do SQLAlchemy), os desenvolvedores de extensões devem atualizar suas extensões de acordo. Isso garante compatibilidade e acesso às funcionalidades e correções de segurança mais recentes.

<a id="api-versioning-and-changelog"></a>

## Versionamento de APIs e changelog

O pacote Python tem seu próprio [changelog](https://github.com/apache/superset/blob/master/superset-core/CHANGELOG.md) antes da v1. Cada versão publicada registra as mudanças em APIs documentadas, incluindo:

- Novas APIs e funcionalidades
- Avisos de descontinuação
- Mudanças incompatíveis com guias de migração
- Correções de bugs que afetam o comportamento da API

Para as APIs de frontend, acompanhe as notas de release do Superset. Para qualquer um dos pacotes, teste sua extensão contra cada release do Superset de destino antes do deploy.

<a id="best-practices"></a>

## Boas práticas

<a id="do"></a>

### Faça

- **Prefira APIs públicas**: verifique sempre se a funcionalidade existe em `@apache-superset/core` ou `apache-superset-core` antes de usar código interno
- **Fixe versões**: especifique as versões compatíveis do Superset nos metadados da extensão
- **Teste atualizações**: verifique se sua extensão funciona com os novos releases do Superset antes do deploy
- **Reporte APIs faltantes**: se precisar de uma funcionalidade que não está na API pública, abra uma issue no GitHub pedindo-a
- **Use as bibliotecas centrais diretamente**: aproveite Ant Design, SQLAlchemy e outras bibliotecas centrais diretamente

<a id="dont"></a>

### Não faça

- **Supor estabilidade de código interno**: módulos internos podem mudar ou ser removidos em qualquer release
- **Depender de detalhes de implementação**: mesmo que algo funcione, pode não ser suportado
- **Pular testes de atualização**: sempre teste sua extensão contra as novas versões do Superset
- **Esperar abstrações**: use as dependências centrais diretamente, em vez de esperar abstrações específicas do Superset

<a id="next-steps"></a>

## Próximos passos

- **[Arquitetura](./architecture.md)** — entenda o design do sistema de extensões
- **[Desenvolvimento](./development.md)** — conheça as APIs e o fluxo de desenvolvimento
- **[Início rápido](./quick-start.md)** — construa sua primeira extensão
