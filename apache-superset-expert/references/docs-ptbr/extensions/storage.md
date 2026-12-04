<a id="storage"></a>

# Armazenamento

As extensões do Superset têm acesso a uma API de armazenamento gerenciado para persistir dados. O sistema de armazenamento oferece várias camadas (tiers) com características de persistência diferentes, permitindo que cada extensão escolha o armazenamento certo para suas necessidades.

Cada extensão recebe seu próprio namespace de armazenamento isolado. Quando o Superset carrega sua extensão, ele vincula o armazenamento ao identificador único da extensão, garantindo a privacidade dos dados — duas extensões usando a mesma chave nunca colidem, e uma extensão não consegue acessar os dados de outra.

O armazenamento é sempre acessado pelo contexto da extensão, via `getContext()`. Esse vínculo com o contexto é o que amarra cada operação ao namespace da extensão atual.

<a id="storage-tiers"></a>

## Camadas de armazenamento

| Camada | Tipo de armazenamento | Propriedade do contexto                    | Caso de uso                                    |
| ------ | --------------------- | ------------------------------------------ | ---------------------------------------------- |
| 1      | Armazenamento do navegador | `ctx.storage.local`, `ctx.storage.session` | Estado de UI, progresso de wizard, rascunhos de formulário |
| 2      | Cache no servidor     | `ctx.storage.ephemeral`                    | Progresso de jobs, resultados temporários      |
| 3      | Banco de dados        | `ctx.storage.persistent`                   | Artefatos salvos, configuração durável         |

<a id="tier-1-local-state"></a>

## Camada 1: estado local

Armazenamento no navegador, que persiste no dispositivo do usuário. Use-o para estado de UI e configurações que não precisam sincronizar entre dispositivos.

<a id="why-use-the-api-instead-of-localstorage-directly"></a>

### Por que usar a API em vez de localStorage diretamente?

Você pode se perguntar por que as extensões devem usar `ctx.storage.local` em vez de acessar `window.localStorage` diretamente. A API gerenciada oferece vários benefícios:

- **Namespace automático**: os dados de cada extensão ficam isolados. Duas extensões usando o mesmo nome de chave não colidem.
- **Isolamento por usuário**: por padrão, os dados ficam restritos ao usuário atual, evitando vazamento entre usuários em dispositivos compartilhados.
- **Desinstalação limpa**: quando uma extensão é desinstalada, todos os seus dados podem ser removidos de forma limpa com exclusão por prefixo.
- **Sandbox no futuro**: a API assíncrona foi pensada para um futuro modelo de execução em sandbox, em que as extensões rodam em contextos isolados, sem acesso direto ao DOM.
- **Padrões consistentes**: a mesma forma de API funciona em todas as camadas, facilitando a troca entre elas.

### localState

Os dados persistem entre sessões do navegador até serem excluídos explicitamente ou até o usuário limpar o armazenamento do navegador.

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

// Save sidebar state
await ctx.storage.local.set('sidebar_collapsed', true);

// Retrieve it later
const isCollapsed = await ctx.storage.local.get('sidebar_collapsed');

// Remove it
await ctx.storage.local.remove('sidebar_collapsed');
```

### sessionState

Os dados são apagados quando a aba do navegador é fechada. Use para estado transitório dentro de uma única sessão.

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

// Save wizard progress (lost when tab closes)
await ctx.storage.session.set('wizard_step', 3);
await ctx.storage.session.set('unsaved_form', { name: 'Draft' });

// Retrieve on page reload within same tab
const step = await ctx.storage.session.get('wizard_step');
```

A Camada 1 não tem acessor `shared`. O armazenamento do navegador é por dispositivo, então um valor "compartilhado" só seria visível a outros usuários daquele mesmo navegador, e não aos usuários da extensão em geral — veja `.shared` na [Camada 2](#camada-2-estado-efêmero) ou na [Camada 3](#camada-3-estado-persistente) para armazenamento realmente compartilhado entre usuários.

<a id="when-to-use-tier-1"></a>

### Quando usar a Camada 1

- Estado de UI (barra lateral recolhida, tamanhos de painéis)
- Itens usados recentemente
- Valores de formulário em rascunho
- Qualquer dado cuja perda seja aceitável se o usuário limpar o navegador

<a id="limitations"></a>

### Limitações

- Por navegador e por dispositivo (não compartilhado entre dispositivos)
- Sujeito às cotas de armazenamento do navegador (~5–10 MB)
- Não acessível pelo código de backend

<a id="tier-2-ephemeral-state"></a>

## Camada 2: estado efêmero

Armazenamento em cache no servidor, com expiração automática por TTL. Use para dados temporários que precisam ser compartilhados entre frontend e backend, ou persistir entre recarregamentos de página.

O TTL é obrigatório em toda chamada `set`. O TTL máximo permitido é controlado por `MAX_TTL` na configuração do servidor.

<a id="frontend-usage"></a>

### Uso no frontend

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

// Store with a 5-minute TTL
await ctx.storage.ephemeral.set(
  'job_progress',
  { pct: 42, status: 'running' },
  { ttl: 300 },
);

// Retrieve
const progress = await ctx.storage.ephemeral.get('job_progress');

// Remove
await ctx.storage.ephemeral.remove('job_progress');
```

<a id="backend-usage"></a>

### Uso no backend

```python
from superset_core.extensions.context import get_context
from superset_core.extensions.storage.ephemeral import EphemeralSetOptions

ctx = get_context()

# Store job progress with a 5-minute TTL
ctx.storage.ephemeral.set(
    'job_progress', {'pct': 42, 'status': 'running'}, EphemeralSetOptions(ttl=300)
)

# Retrieve
progress = ctx.storage.ephemeral.get('job_progress')

# Remove
ctx.storage.ephemeral.remove('job_progress')
```

<a id="shared-state"></a>

### Estado compartilhado

Para dados que precisam ser visíveis a todos os usuários:

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

await ctx.storage.ephemeral.shared.set(
  'shared_result',
  { data: [1, 2, 3] },
  { ttl: 3600 },
);
const result = await ctx.storage.ephemeral.shared.get('shared_result');
```

```python
from superset_core.extensions.context import get_context
from superset_core.extensions.storage.ephemeral import EphemeralSetOptions

ctx = get_context()

ctx.storage.ephemeral.shared.set(
    'shared_result', {'data': [1, 2, 3]}, EphemeralSetOptions(ttl=3600)
)
result = ctx.storage.ephemeral.shared.get('shared_result')
```

<a id="when-to-use-tier-2"></a>

### Quando usar a Camada 2

- Indicadores de progresso de jobs em segundo plano
- Estado intermediário entre requisições
- Prévias de resultados de consultas
- Resultados temporários de cálculos
- Qualquer dado que possa ser recalculado se perdido

<a id="limitations"></a>

### Limitações

- Não há garantia de sobreviver a reinícios do servidor
- Sujeito a remoção do cache sob pressão de memória
- Expiração por TTL (os dados somem após o tempo limite)
- TTL obrigatório em toda chamada `set`

<a id="tier-3-persistent-state"></a>

## Camada 3: estado persistente

Armazenamento em banco de dados, que sobrevive a reinícios do servidor, remoções do cache e limpezas do navegador. Use para qualquer dado que não pode ser perdido.

<a id="frontend-usage"></a>

### Uso no frontend

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

// Store a saved SQL snippet
await ctx.storage.persistent.set('snippet:top_customers', {
  sql: 'SELECT ...',
});

// Retrieve
const snippet = await ctx.storage.persistent.get('snippet:top_customers');

// Remove
await ctx.storage.persistent.remove('snippet:top_customers');
```

<a id="backend-usage"></a>

### Uso no backend

```python
from superset_core.extensions.context import get_context

ctx = get_context()

# Store a saved SQL snippet
ctx.storage.persistent.set('snippet:top_customers', {'sql': 'SELECT ...'})

# Retrieve
snippet = ctx.storage.persistent.get('snippet:top_customers')

# Remove
ctx.storage.persistent.remove('snippet:top_customers')
```

<a id="shared-state"></a>

### Estado compartilhado

Para dados que devem ser visíveis a todos os usuários da extensão:

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

await ctx.storage.persistent.shared.set('global_config', { version: 2 });
const config = await ctx.storage.persistent.shared.get('global_config');
```

```python
from superset_core.extensions.context import get_context

ctx = get_context()

ctx.storage.persistent.shared.set('global_config', {'version': 2})
config = ctx.storage.persistent.shared.get('global_config')
```

<a id="listing-entries"></a>

### Listando entradas

Os acessores de frontend e de backend permitem listar as entradas no escopo do chamador, sem precisar conhecer todas as chaves de antemão. `page` e `pageSize`/`page_size` são obrigatórios em toda chamada — `list()` sempre retorna uma página de resultados, nunca o conjunto inteiro, então não há padrão que faça esse fato passar despercebido. Compare o `count` retornado (total de entradas que casam com o escopo/filtros, em todas as páginas) com `pageSize`/`page_size` para saber se há mais páginas.

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

// Filter by resource
const result = await ctx.storage.persistent.list({
  resourceType: 'dashboard',
  resourceUuid: '1234-uuid',
  page: 0,
  pageSize: 25,
});
result.entries.forEach(entry => {
  console.log(entry.key, entry.value, entry.codec);
});
console.log(result.count); // total matching entries across all pages

// Shared (global) scope
const shared = await ctx.storage.persistent.shared.list({
  page: 0,
  pageSize: 10,
});
```

```python
from superset_core.extensions.context import get_context
from superset_core.extensions.storage.persistent import PersistentListOptions

ctx = get_context()

# Filter by resource
result = ctx.storage.persistent.list(
    PersistentListOptions(
        resource_type="dashboard",
        resource_uuid="1234-uuid",
        page=0,
        page_size=25,
    )
)
for entry in result.entries:
    print(entry.key, entry.value, entry.codec)
print(result.count)  # total matching entries across all pages

# Shared (global) scope
shared = ctx.storage.persistent.shared.list(PersistentListOptions(page=0, page_size=10))
```

`resource_type`/`resource_uuid` filtram as entradas vinculadas a um recurso — como um único recurso pode ter várias entradas com chaves diferentes (ex.: `"layout"`, `"notes"`), é assim que uma extensão enumera todas elas sem rastrear os nomes das chaves.

Não há limite fixo para `page_size`, mas o tamanho somado dos valores de uma página solicitada é verificado contra `MAX_LIST_PAYLOAD_SIZE` (veja [Cotas](#cotas)) antes de qualquer valor ser lido do banco — uma página que excederia o limite é rejeitada, e não truncada silenciosamente; nesse caso, reduza `page_size` e tente de novo.

O `list()` do backend decodifica incondicionalmente o valor de toda entrada. A API REST por trás do `list()` do frontend é mais restritiva: uma entrada gravada com um codec que não é seguro decodificar pela rede (ex.: `pickle`) volta com `value: null` (o `codec` continua sendo informado), em vez de ser decodificada.

<a id="enumerating-and-managing-storage-from-the-backend"></a>

### Enumerando e gerenciando o armazenamento pelo backend

`ctx.storage.persistent.list()` cobre o caso comum de listar as próprias entradas de uma extensão. Código de backend que precisa de operações em lote de nível mais baixo — por exemplo, uma rotina de limpeza que remove armazenamento vinculado a recursos que não existem mais, usando filtros que `list()` não expõe — pode usar `superset_core.extensions.storage.dao.ExtensionStorageDAO`:

```python
from superset_core.extensions.storage.dao import ExtensionStorageDAO

# All entries this extension has linked to a given resource type
entries = ExtensionStorageDAO.filter_by(resource_type="my-resource-type")

# Bulk-delete rows for resources that no longer exist
orphaned = [e for e in entries if e.resource_uuid not in my_extension_live_resource_ids()]
ExtensionStorageDAO.delete(orphaned)
```

O `ExtensionStorageDAO` fica automaticamente restrito às linhas da própria extensão chamadora — `extension_id` nunca é um parâmetro que você passa, então não há como alcançar o armazenamento de outra extensão por essa API. Ele suporta as operações padrão de DAO `find_all`, `find_one_or_none`, `filter_by`, `query`, `update` e `delete`. `create()` não é suportado — seria um insert bruto, sem deduplicação de upsert, verificação de cota ou lock na chave em que `.set()` grava; então use `ctx.storage.persistent.set()` para gravar um valor.

<a id="when-to-use-tier-3"></a>

### Quando usar a Camada 3

- Configuração da extensão que precisa sobreviver a reinícios
- Artefatos salvos por usuário que precisam acompanhá-lo entre dispositivos e navegadores (ex.: snippets SQL salvos, anotações)
- Qualquer dado cuja perda seja inaceitável

<a id="limitations"></a>

### Limitações

- Latência maior que as Camadas 1–2 (uma ida ao banco por operação)
- Sujeito ao limite de tamanho por valor configurado em `EXTENSIONS_PERSISTENT_STORAGE.MAX_VALUE_SIZE` (veja [Cotas](#cotas))
- Sujeito à cota por extensão configurada em `EXTENSIONS_PERSISTENT_STORAGE.QUOTA_PER_EXTENSION` (veja [Cotas](#cotas))
- Exige uma migração de banco no primeiro deploy

<a id="working-with-binary-data"></a>

## Trabalhando com dados binários

As Camadas 2 e 3 aceitam uma opção `codec` que descreve como o `value` é codificado — `"json"` (o padrão) para valores nativos de JSON, ou `"binary"` para bytes brutos. `list()` e `get()` informam com qual codec uma entrada foi gravada em `entry.codec`.

### Backend

O código de backend fala diretamente com o DAO de armazenamento e trabalha com `bytes` reais do Python — nenhuma flag extra é necessária:

```python
from superset_core.extensions.context import get_context
from superset_core.extensions.storage.persistent import PersistentSetOptions

ctx = get_context()

with open('logo.png', 'rb') as f:
    png_bytes = f.read()

ctx.storage.persistent.set('logo', png_bytes, PersistentSetOptions(codec='binary'))

stored = ctx.storage.persistent.get('logo')  # raw bytes back, unchanged
```

### Frontend

O SDK de frontend fala com o backend por uma API REST em JSON, que não tem tipo para bytes — um valor binário precisa ser codificado em base64 para trafegar no corpo JSON da requisição. O SDK não tem como inferir isso pelo tipo de um valor JS, então nunca é detectado automaticamente: defina `isBinary: true` explicitamente sempre que `value` for binário.

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

const pngBytes = new Uint8Array([0x89, 0x50, 0x4e, 0x47 /* ... */]);
await ctx.storage.persistent.set('logo', pngBytes, { isBinary: true });
```

`get()` retorna o valor de uma entrada binária exatamente como armazenado na rede — uma string base64, não um `Uint8Array` —, então decodifique-o você mesmo:

```typescript
const base64 = await ctx.storage.persistent.get<string>('logo');
const bytes = Uint8Array.from(atob(base64), c => c.charCodeAt(0));
```

As entradas de `list()` informam `isBinary` junto com `codec`, para você saber quais precisam ser decodificadas antes de ler `value`:

```typescript
const result = await ctx.storage.persistent.list({ page: 0, pageSize: 10 });
result.entries.forEach(entry => {
  const value = entry.isBinary
    ? Uint8Array.from(atob(entry.value as string), c => c.charCodeAt(0))
    : entry.value;
});
```

<a id="key-patterns"></a>

## Padrões de chave

Todas as chaves de armazenamento recebem namespace automaticamente:

| Escopo                       | Padrão de chave                                    |
| ---------------------------- | -------------------------------------------------- |
| Por usuário                  | `superset-ext:{extension_id}:user:{user_id}:{key}` |
| Compartilhado (Camadas 2 e 3) | `superset-ext:{extension_id}:shared:{key}`        |

Isso garante que:

- Uma extensão não acesse por acidente os dados de outra
- Usuários não vejam os dados de outros usuários (por padrão)
- A exclusão por prefixo na desinstalação seja limpa

<a id="configuration"></a>

## Configuração

<a id="tier-2-ephemeral-storage"></a>

### Camada 2: armazenamento efêmero

Os administradores podem configurar o backend de cache do servidor no `superset_config.py`:

```python
EXTENSIONS_EPHEMERAL_STORAGE = {
    # Use Redis for better performance in production
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_URL": "redis://localhost:6379/2",
    "MAX_TTL": 604800,  # 7 days maximum TTL
    "MAX_VALUE_SIZE": 100 * 1024,  # 100 KB maximum per stored value
}
```

Para desenvolvimento, o `SupersetMetastoreCache` padrão armazena os dados no banco de metadados.

<a id="tier-3-persistent-storage"></a>

### Camada 3: armazenamento persistente

Os valores da Camada 3 ficam na tabela `extension_storage` do banco. Por padrão, são armazenados sem criptografia; a criptografia é opcional por escrita, disponível pela opção `encrypt` (no formato de `PersistentSetOptions`):

```typescript
import { extensions } from '@apache-superset/core';

const ctx = extensions.getContext();

await ctx.storage.persistent.set('api_token', 'sk-...', { encrypt: true });
const token = await ctx.storage.persistent.get('api_token');
```

```python
from superset_core.extensions.context import get_context
from superset_core.extensions.storage.persistent import PersistentSetOptions

ctx = get_context()

ctx.storage.persistent.set('api_token', 'sk-...', PersistentSetOptions(encrypt=True))
token = ctx.storage.persistent.get('api_token')
```

A criptografia reutiliza o `EncryptedType` já existente no Superset (do `sqlalchemy-utils`), e não um mecanismo separado — a mesma infraestrutura usada para as credenciais de conexão de banco. A chave não é configurada diretamente: valores por usuário são criptografados com uma chave derivada por usuário via HMAC-SHA256 a partir do `SECRET_KEY` da instalação, então o texto cifrado de um usuário não pode ser decifrado como se fosse de outro; valores compartilhados/globais (gravados via `.shared`) usam o `SECRET_KEY` diretamente. O engine de criptografia (AES-CBC por padrão) pode ser alterado para toda a instalação pela configuração existente `SQLALCHEMY_ENCRYPTED_FIELD_ENGINE`, a mesma que controla a criptografia das credenciais de banco em outras partes do Superset — não há lista de chaves nem mecanismo de rotação específico para o armazenamento de extensões. Quando o `SECRET_KEY` é rotacionado, as linhas de armazenamento das extensões são recriptografadas pela ferramenta existente `SecretsMigrator`, junto com as credenciais de banco, sem passos específicos para extensões.

<a id="quotas"></a>

### Cotas

O armazenamento persistente está sujeito a limites de tamanho por valor, por página de listagem e por extensão, configurados no `superset_config.py`:

```python
EXTENSIONS_PERSISTENT_STORAGE = {
    # Maximum total bytes an extension may store across all of its rows
    # (global, every user's, and shared). Defaults to 100 MB.
    "QUOTA_PER_EXTENSION": 100 * 1024 * 1024,
    # Maximum size (in bytes) of a single stored value. Defaults to 1 MB.
    "MAX_VALUE_SIZE": 1024 * 1024,
    # Maximum combined value size (in bytes) that a single list() page may
    # return. Defaults to 10 MB.
    "MAX_LIST_PAYLOAD_SIZE": 10 * 1024 * 1024,
}
```

Uma escrita que faria o tamanho total armazenado da extensão ultrapassar `QUOTA_PER_EXTENSION` é rejeitada — o `set()` do SDK de frontend é rejeitado com uma resposta HTTP 413, e o código de backend que chama `ctx.storage.persistent.set()` recebe a exceção correspondente. Sobrescrever uma chave existente desconta primeiro o tamanho atual dessa chave do uso, então substituir um valor por outro do mesmo tamanho ou menor nunca falha indevidamente, mesmo que a extensão já esteja perto da cota.

Uma escrita cujo valor codificado excede `MAX_VALUE_SIZE` é rejeitada de imediato, independentemente da cota total.

Uma chamada `list()` cuja página solicitada retornaria mais de `MAX_LIST_PAYLOAD_SIZE` bytes somados de valores é rejeitada — reduza `page`/`pageSize` e tente de novo. Essa verificação roda sobre os tamanhos armazenados da página antes de qualquer valor ser lido do banco, então uma requisição grande demais falha rápido. Como a resposta de `list()` é consumida como JSON no navegador, aumentar `MAX_LIST_PAYLOAD_SIZE` muito acima do padrão traz riscos de memória e de tempo de parse no cliente — trate o padrão como já generoso, e não como um piso a partir do qual crescer.
