<a id="development"></a>

# Desenvolvimento

Este guia cobre tudo o que você precisa saber para desenvolver extensões para o Superset, da estrutura do projeto ao fluxo de desenvolvimento.

<a id="project-structure"></a>

## Estrutura do projeto

O pacote [apache-superset-extensions-cli](https://github.com/apache/superset/tree/master/superset-extensions-cli) oferece uma interface de linha de comando (CLI) que simplifica o fluxo de desenvolvimento de extensões. Ela oferece os seguintes comandos:

```
superset-extensions init: Generates the initial folder structure and scaffolds a new extension project.

superset-extensions build: Builds extension assets.

superset-extensions bundle: Packages the extension into a .supx file.

superset-extensions dev: Automatically rebuilds the extension as files change.

superset-extensions validate: Validates the extension structure and metadata consistency.

superset-extensions update: Updates derived and generated files in the extension project.
  Use --version [<version>] to update the version (prompts if no value given).
  Use --license [<license>] to update the license (prompts if no value given).
```

(`init` gera a estrutura inicial de um novo projeto; `build` constrói os assets; `bundle` empacota a extensão em um `.supx`; `dev` reconstrói automaticamente quando os arquivos mudam; `validate` valida a estrutura e a consistência dos metadados; `update` atualiza arquivos derivados/gerados — `--version` e `--license` atualizam versão e licença.)

Ao criar uma extensão com `superset-extensions init`, a CLI gera uma estrutura de pastas padronizada:

```
dataset-references/
├── extension.json
├── frontend/
│   ├── src/
│   ├── webpack.config.js
│   ├── tsconfig.json
│   └── package.json
├── backend/
│   ├── src/
│   │    └── my_org/
│   │         └── dataset_references/
│   │              ├── api.py
│   │              └── entrypoint.py
│   ├── pyproject.toml
│   └── requirements.txt
├── dist/
│   ├── manifest.json
│   ├── frontend
│   │    └── dist/
│   │         ├── remoteEntry.d7a9225d042e4ccb6354.js
│   │         └── 900.038b20cdff6d49cfa8d9.js
│   └── backend
│        └── my_org/
│             └── dataset_references/
│                  ├── api.py
│                  └── entrypoint.py
├── my-org.dataset-references-1.0.0.supx
└── README.md
```

**Nota**: com publisher `my-org` e nome `dataset-references`, os nomes técnicos são:

- Nome do diretório: `dataset-references` (kebab-case)
- Namespace Python do backend: `my_org.dataset_references`
- Pacote de distribuição do backend: `my_org-dataset_references`
- Nome do pacote de frontend: `@my-org/dataset-references` (com escopo)
- Nome no Module Federation: `myOrg_datasetReferences` (camelCase)

O arquivo `extension.json` contém os metadados declarados da extensão: nome, versão, autor, descrição e uma lista de capacidades. Ele é essencial para que a aplicação hospedeira saiba como carregar e gerenciar a extensão.

O diretório `frontend` contém o código-fonte dos componentes de frontend da extensão, incluindo componentes React, estilos e assets. O `webpack.config.js` configura o Webpack para construir o código de frontend, enquanto o `tsconfig.json` define a configuração TypeScript do projeto. O `package.json` especifica as dependências e os scripts para construir e testar o código de frontend.

O diretório `backend` contém o código-fonte dos componentes de backend da extensão, incluindo módulos Python, testes e arquivos de configuração. O `pyproject.toml` define o pacote Python e suas dependências, enquanto o `requirements.txt` lista os pacotes Python necessários. A pasta `src` contém os arquivos-fonte funcionais do backend, e o diretório `tests` contém testes unitários do backend, garantindo que a extensão se comporte como esperado e atenda aos requisitos definidos.

O diretório `dist` é construído ao rodar os comandos `build` ou `dev` e contém os arquivos que irão para o bundle. O `manifest.json` contém metadados críticos da extensão, incluindo a maior parte do conteúdo do `extension.json`, mas também outras informações de build, como o nome do arquivo de remote entry do Webpack Module Federation construído. Os arquivos de `dist` são compactados no arquivo `.supx` final. Embora tecnicamente seja um zip, a extensão `.supx` deixa claro que se trata de um pacote de extensão do Superset, com um layout de arquivos específico. Esse arquivo empacotado pode ser distribuído e instalado em instâncias do Superset.

O `README.md` traz documentação e instruções de uso da extensão, incluindo como instalar, configurar e usar suas funcionalidades.

<a id="extension-metadata"></a>

## Metadados da extensão

O `extension.json` contém os metadados necessários para que a aplicação hospedeira identifique e carregue a extensão. As extensões seguem a abordagem de **convenção sobre configuração**: pontos de entrada e configuração de build são determinados por locais de arquivo padronizados, e não por declarações explícitas.

```json
{
  "publisher": "my-org",
  "name": "dataset-references",
  "displayName": "Dataset References",
  "version": "1.0.0",
  "license": "Apache-2.0",
  "permissions": []
}
```

<a id="convention-based-entry-points"></a>

### Pontos de entrada baseados em convenção

As extensões usam locais padronizados para os pontos de entrada:

- **Backend**: `backend/src/{publisher}/{name}/entrypoint.py`
- **Frontend**: `frontend/src/index.tsx`

<a id="build-configuration"></a>

### Configuração de build

A configuração de build do backend fica em `backend/pyproject.toml`:

```toml
[project]
name = "my_org-dataset_references"
version = "1.0.0"
license = "Apache-2.0"

[tool.apache_superset_extensions.build]
# Files to include in the extension build/bundle
include = [
    "src/my_org/dataset_references/**/*.py",
]
exclude = []
```

Os padrões `include` especificam quais arquivos empacotar, enquanto os padrões `exclude` podem filtrar arquivos indesejados (ex.: arquivos de teste, diretórios de cache).

<a id="interacting-with-the-host"></a>

## Interagindo com o hospedeiro

As extensões interagem com o Superset por meio de APIs versionadas e bem definidas, oferecidas pelos pacotes `@apache-superset/core` (frontend) e `apache-superset-core` (backend). Essas APIs foram projetadas para serem estáveis, fáceis de descobrir e consistentes, tanto para extensões nativas quanto externas.

**Nota**: o módulo `superset_core.api` oferece classes abstratas que são substituídas por implementações concretas via injeção de dependências quando o Superset inicializa. Isso permite que as extensões usem as mesmas interfaces que a aplicação hospedeira.

<a id="frontend-apis"></a>

### APIs de frontend

As APIs de extensão de frontend (via `@apache-superset/core`) são organizadas em namespaces lógicos como `authentication`, `commands`, `extensions`, `sqlLab` e outros. Cada namespace agrupa funcionalidades relacionadas, facilitando que os autores de extensões descubram e usem as APIs de que precisam. Por exemplo, o namespace `sqlLab` oferece eventos e métodos específicos do SQL Lab, permitindo que as extensões reajam às ações do usuário e interajam com o ambiente do SQL Lab:

```typescript
export const getCurrentTab: () => Tab | undefined;

export const getDatabases: () => Database[];

export const getTabs: () => Tab[];

export const onDidChangeActivePanel: Event<Panel>;

export const onDidChangeTabTitle: Event<string>;

export const onDidQueryRun: Event<QueryContext>;

export const onDidQueryStop: Event<QueryContext>;
```

O código a seguir mostra mais exemplos das APIs de frontend existentes:

```typescript
import React from 'react';
import { views, commands, sqlLab, authentication, Button } from '@apache-superset/core';
import MyPanel from './MyPanel';

// Register a new panel (view) in SQL Lab and use shared UI components in your extension's React code
views.registerView(
  { id: 'my-extension.panel', name: 'My Panel' },
  'sqllab.panels',
  () => <MyPanel><Button /></MyPanel>,
);

// Register a custom command
commands.registerCommand(
  {
    id: 'my-extension.copy-query',
    title: 'Copy Query',
    description: 'Copy the current query to clipboard',
  },
  () => {
    // Command logic here
  },
);

// Listen for query run events in SQL Lab
sqlLab.onDidQueryRun(queryContext => {
  console.log('Query started on database:', queryContext.tab.databaseId);
});

// Access a CSRF token for secure API requests
authentication.getCSRFToken().then(token => {
  // Use token as needed
});
```

<a id="backend-apis"></a>

### APIs de backend

As APIs de backend (via `apache-superset-core`) seguem um padrão semelhante, dando acesso aos models, sessões e capacidades de consulta do Superset. As extensões podem registrar endpoints de API REST, acessar o banco de metadados e interagir com as funcionalidades centrais do Superset.

Os endpoints de extensões são registrados sob um namespace dedicado `/extensions`, para evitar conflito com os endpoints nativos e também porque não compartilham as mesmas restrições de versão. Ao agrupar todos os endpoints de extensões sob `/extensions`, o Superset estabelece uma fronteira clara entre a funcionalidade central e a das extensões, facilitando gerenciar, documentar e proteger os dois tipos de API.

```python
from superset_core.common.models import Database, get_session
from superset_core.common.daos import DatabaseDAO
from superset_core.rest_api.api import RestApi
from superset_core.rest_api.decorators import api
from flask_appbuilder.api import expose, protect

@api(
    id="dataset_references_api",
    name="Dataset References API",
    description="API for managing dataset references"
)
class DatasetReferencesAPI(RestApi):
    @expose("/datasets", methods=("GET",))
    @protect()
    def get_datasets(self) -> Response:
        """Get all accessible datasets."""
        # Fetch Superset entities via the DAO to apply base filters that filter out entities
        # that the user doesn't have access to
        databases = DatabaseDAO.find_all()

        # ..or apply simple filters on top of base filters
        databases = DatabaseDAO.filter_by(uuid=database.uuid)
        if not databases:
            raise Exception("Database not found")

        return self.response(200, result={"databases": databases})

    @expose("/search", methods=("GET",))
    @protect()
    def search_databases(self) -> Response:
        """Search databases with complex queries."""
        # Perform complex queries using SQLAlchemy Query, also filtering out
        # inaccessible entities
        session = get_session()
        databases_query = session.query(Database).filter(
            Database.database_name.ilike("%abc%")
        )
        databases = DatabaseDAO.query(databases_query)

        return self.response(200, result={"databases": databases})
```

<a id="python-sql-query-results"></a>

#### Resultados de consultas SQL em Python

Extensões que usam `Database.execute_async()` recebem resultados de SELECT como DataFrames
do pandas a partir de `handle.get_result()`, inclusive resultados vazios com nomes de colunas.
Instruções DML têm `data=None`. As duas configurações de `RESULTS_BACKEND_USE_MSGPACK` usam
Arrow IPC para os dados das instruções (codificados em Base64 dentro do transporte JSON), então colunas
escalares seguem a conversão Arrow síncrona. Listas e dicionários aninhados
mantêm os tipos escalares JSON (inclusive inteiros de tamanho arbitrário), `datetime`
(naive ou com offsets fixos `datetime.timezone`, incluindo microssegundos),
`date`, `time`, `timedelta`, `UUID`, `Decimal` e valores `bytes` nos dois transportes. Esses valores correspondem
à execução síncrona, e não à representação em string do
Arrow. Outros tipos aninhados (por exemplo, sets ou tuples) usam a
representação em string do Arrow para toda a coluna afetada, e não objetos Python.
Esse fallback também vale para subclasses de escalares (incluindo escalares numpy e `pandas.Timestamp`) e
para datetimes/times com outras implementações de fuso horário (por exemplo, pytz ou
`zoneinfo.ZoneInfo`). Um log de debug registra cada coluna que usa esse fallback.
Um sidecar ilegível ou uma tag de tipo desconhecida também recai em strings Arrow para
aquela coluna, sem descartar outras colunas ou instruções.

Para esses resultados assíncronos, `SQLLAB_PAYLOAD_MAX_MB` conta o payload descomprimido
com os bytes brutos do Arrow IPC, em vez da representação Base64. Os sidecars de
valores aninhados contam pelo tamanho bruto, descontando no máximo o tamanho da coluna Arrow
correspondente, de modo que cada coluna aninhada conta uma vez, pela maior das suas duas
cópias. Os metadados de envelope e de sidecar também contam. As duas cópias são mantidas
no armazenamento para que um leitor possa recorrer às strings Arrow em tags desconhecidas, o que permite
que o payload descomprimido chegue a cerca do dobro do tamanho contado (mais no modo JSON,
que o codifica em Base64). O MessagePack armazena sidecars como bytes brutos; o JSON usa
Base64. Os payloads armazenados são comprimidos.

Resultados legados no formato de registros JSON continuam legíveis, mas tipos
já convertidos para strings ou floats não podem ser recuperados; rode essas consultas de novo
para obter resultados tipados. Resultados SQL em cache são reconstruídos como DataFrames. Entradas legadas
sem metadados de coluna inferem os nomes das colunas a partir das chaves dos registros e preservam
valores inteiros anuláveis sem convertê-los para float. Uma entrada de cache
ilegível é tratada como cache miss. Esses
handles de resultado em Python são separados do formato JSON da API de resultados do SQL Lab.

<a id="automatic-context-detection"></a>

### Detecção automática de contexto

O decorator [`@api`](https://github.com/apache/superset/blob/master/superset-core/src/superset_core/rest_api/decorators.py) detecta automaticamente se está sendo usado no código do hospedeiro ou de uma extensão:

- **APIs de extensão**: registradas sob `/extensions/{publisher}/{name}/`, com IDs prefixados como `extensions.{publisher}.{name}.{id}`
- **APIs do hospedeiro**: registradas sob `/api/v1/`, com os IDs originais

No futuro, planejamos ampliar as APIs de backend para permitir configurar modelos de segurança, engines de banco, dialetos do SQLAlchemy etc.

<a id="development-mode"></a>

## Modo de desenvolvimento

O modo de desenvolvimento acelera o desenvolvimento de extensões ao permitir ver as mudanças no Superset rapidamente, sem precisar empacotar e enviar repetidamente. Para habilitá-lo, defina a configuração `LOCAL_EXTENSIONS` no seu `superset_config.py`:

```python
LOCAL_EXTENSIONS = [
    "/path/to/your/extension1",
    "/path/to/your/extension2",
]
```

Isso instrui o Superset a carregar e servir as extensões direto do disco, para você iterar rapidamente. Rodar `superset-extensions dev` observa mudanças nos arquivos e reconstrói os assets automaticamente, enquanto o servidor de desenvolvimento do Webpack (iniciado separadamente com `npm run start`) serve os arquivos atualizados assim que são modificados. Isso dá feedback imediato para componentes React, estilos e outros códigos de frontend. Mudanças nos arquivos de backend também são detectadas e sincronizadas imediatamente, garantindo que as atualizações de frontend e backend apareçam no seu ambiente de desenvolvimento.

Exemplo de saída no modo de desenvolvimento:

```
superset-extensions dev

⚙️  Building frontend assets…
✅ Frontend rebuilt
✅ Backend files synced
✅ Manifest updated
👀 Watching for changes in: /dataset_references/frontend, /dataset_references/backend
```

<a id="contributing-extension-compatible-components"></a>

## Contribuindo com componentes compatíveis com extensões

Os componentes de `@apache-superset/core` são documentados automaticamente na documentação para desenvolvedores. Basta adicionar um componente ao pacote e ele aparecerá na documentação de extensões.

<a id="requirements"></a>

### Requisitos

1. **Localização**: o componente deve ficar em `superset-frontend/packages/superset-core/src/ui/components/`
2. **Exportado**: o componente deve ser exportado no `index.ts` do pacote
3. **Story**: o componente deve ter uma story no Storybook

<a id="creating-a-story-for-your-component"></a>

### Criando uma story para o seu componente

Crie um arquivo de story com um export `Interactive` que defina `args` e `argTypes`:

```typescript
// MyComponent.stories.tsx
import { MyComponent } from '.';

export default {
  title: 'Extension Components/MyComponent',
  component: MyComponent,
  parameters: {
    docs: {
      description: {
        component: 'A brief description of what this component does.',
      },
    },
  },
};

// Define an interactive story with args
export const InteractiveMyComponent = (args) => <MyComponent {...args} />;

InteractiveMyComponent.args = {
  variant: 'primary',
  disabled: false,
};

InteractiveMyComponent.argTypes = {
  variant: {
    control: { type: 'select' },
    options: ['primary', 'secondary', 'danger'],
  },
  disabled: {
    control: { type: 'boolean' },
  },
};
```

<a id="how-documentation-is-generated"></a>

### Como a documentação é gerada

Quando o site de documentação é construído (`yarn start` ou `yarn build` no diretório `docs/`):

1. O script `generate-superset-components` varre todas as stories (inclusive as de `superset-core`)
2. Para cada story, gera uma página MDX com:
   - Descrição do componente
   - **Exemplo interativo ao vivo**, com controles extraídos de `argTypes`
   - **Playground de código editável** para experimentação
   - Tabela de props a partir dos `args` da story
   - Trecho de código de uso
   - Links para os arquivos-fonte
3. As páginas aparecem automaticamente em **Developer Docs → Extensions → Components**

<a id="best-practices"></a>

### Boas práticas

- **Use títulos descritivos**: o caminho do título determina a localização do componente na documentação (ex.: `Extension Components/Alert`)
- **Defina argTypes**: eles viram controles interativos na documentação
- **Forneça args padrão**: eles preenchem o estado inicial do exemplo ao vivo
- **Escreva descrições claras**: ajude os desenvolvedores de extensões a entender quando usar cada componente
