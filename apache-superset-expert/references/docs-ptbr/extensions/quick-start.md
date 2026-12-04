<a id="quick-start"></a>

# Início rápido

Este guia mostra como criar sua primeira extensão do Superset — um painel "Hello World" simples que exibe uma mensagem buscada de um endpoint de API no backend. Você vai aprender a estrutura e os padrões essenciais para construir extensões full-stack do Superset.

<a id="prerequisites"></a>

## Pré-requisitos

Antes de começar, garanta que você tem:

- Node.js e npm compatíveis com a sua versão do Superset
- Python compatível com a sua versão do Superset
- Um ambiente de desenvolvimento do Superset rodando
- Conhecimento básico de React, TypeScript e Flask

<a id="step-1-install-the-extensions-cli"></a>

## Passo 1: instale a CLI de extensões

Primeiro, instale a CLI de extensões do Apache Superset:

```bash
pip install apache-superset-extensions-cli
```

<a id="step-2-create-a-new-extension"></a>

## Passo 2: crie uma nova extensão

Use a CLI para gerar a estrutura de um novo projeto de extensão. Extensões podem incluir funcionalidade de frontend, de backend ou ambas, conforme a necessidade. Este início rápido demonstra uma extensão full-stack, com componentes de UI no frontend e endpoints de API no backend, para mostrar o padrão completo de integração.

```bash
superset-extensions init
```

A CLI pedirá informações em um fluxo de três etapas com publisher:

```
Extension display name: Hello World
Extension name (hello-world): hello-world
Publisher (e.g., my-org): my-org
Initial version [0.1.0]: 0.1.0
License [Apache-2.0]: Apache-2.0
Include frontend? [Y/n]: Y
Include backend? [Y/n]: Y
```

**Namespaces de publisher**: as extensões usam namespaces organizacionais, de forma parecida com as extensões do VS Code, garantindo nomes sem colisão entre organizações:

- **Pacote NPM**: `@my-org/hello-world` (pacote com escopo para distribuição do frontend)
- **Nome no Module Federation**: `myOrg_helloWorld` (identificador JavaScript sem colisão)
- **Pacote de backend**: `my_org-hello_world` (nome de distribuição Python sem colisão)
- **Namespace Python**: `my_org.hello_world`

Essa abordagem garante que extensões de organizações diferentes não entrem em conflito, mesmo usando o mesmo nome técnico (ex.: `acme.dashboard-widgets` e `corp.dashboard-widgets` podem coexistir).

Isso cria uma estrutura de projeto completa:

```
hello-world/
├── extension.json           # Extension metadata and configuration
├── backend/                 # Backend Python code
│   ├── src/
│   │   └── my_org/
│   │       └── hello_world/
│   │           └── entrypoint.py  # Backend registration
│   └── pyproject.toml
└── frontend/                # Frontend TypeScript/React code
    ├── src/
    │   └── index.tsx        # Frontend entry point
    ├── package.json
    ├── tsconfig.json
    └── webpack.config.js
```

(`extension.json` = metadados e configuração da extensão; `backend/` = código Python, com `entrypoint.py` fazendo o registro; `frontend/` = código TypeScript/React, com `src/index.tsx` como ponto de entrada.)

<a id="step-3-configure-extension-metadata"></a>

## Passo 3: configure os metadados da extensão

O `extension.json` gerado contém os metadados da extensão.

```json
{
  "publisher": "my-org",
  "name": "hello-world",
  "displayName": "Hello World",
  "version": "0.1.0",
  "license": "Apache-2.0",
  "permissions": ["can_read"]
}
```

**Campos principais:**

- `publisher`: namespace organizacional da extensão
- `name`: identificador técnico (kebab-case)
- `displayName`: nome legível exibido aos usuários
- `permissions`: lista de permissões que a extensão exige

<a id="step-4-create-backend-api"></a>

## Passo 4: crie a API de backend

A CLI gerou um `backend/src/my_org/hello_world/entrypoint.py` básico. Vamos criar um endpoint de API.

**Crie `backend/src/my_org/hello_world/api.py`**

```python
from flask import Response
from flask_appbuilder.api import expose, protect, safe
from superset_core.rest_api.api import RestApi
from superset_core.rest_api.decorators import api


@api(
    id="hello_world_api",
    name="Hello World API",
    description="API endpoints for the Hello World extension"
)
class HelloWorldAPI(RestApi):
    openapi_spec_tag = "Hello World"
    class_permission_name = "hello_world"

    @expose("/message", methods=("GET",))
    @protect()
    @safe
    def get_message(self) -> Response:
        """Gets a hello world message
        ---
        get:
          description: >-
            Get a hello world message from the backend
          responses:
            200:
              description: Hello world message
              content:
                application/json:
                  schema:
                    type: object
                    properties:
                      result:
                        type: object
                        properties:
                          message:
                            type: string
            401:
              $ref: '#/components/responses/401'
        """
        return self.response(
            200,
            result={"message": "Hello from the backend!"}
        )
```

**Pontos-chave:**

- Usa o decorator [`@api`](https://github.com/apache/superset/blob/master/superset-core/src/superset_core/rest_api/decorators.py), com detecção automática de contexto
- Estende `RestApi` de `superset_core.rest_api.api`
- Usa os decorators do Flask-AppBuilder (`@expose`, `@protect`, `@safe`)
- Retorna respostas com `self.response(status_code, result=data)`
- O endpoint ficará acessível em `/extensions/my-org/hello-world/message` (contexto de extensão automático)
- As docstrings OpenAPI são cruciais — o Flask-AppBuilder as usa para gerar automaticamente a documentação interativa da API em `/swagger/v1`, permitindo explorar endpoints, entender schemas e testar a API direto do navegador

**Atualize `backend/src/my_org/hello_world/entrypoint.py`**

Substitua o print gerado pela importação da API, para disparar o registro:

```python
# Importing the API class triggers the @api decorator registration
from .api import HelloWorldAPI  # noqa: F401
```

O decorator [`@api`](https://github.com/apache/superset/blob/master/superset-core/src/superset_core/rest_api/decorators.py) detecta automaticamente o contexto da extensão e registra sua API com o namespace correto.

<a id="step-5-create-frontend-component"></a>

## Passo 5: crie o componente de frontend

A CLI gera os arquivos de configuração do frontend. Abaixo estão as configurações principais que habilitam a integração via Module Federation com o Superset.

**`frontend/package.json`**

O pacote `@apache-superset/core` deve aparecer tanto em `peerDependencies` (para declarar compatibilidade em tempo de execução) quanto em `devDependencies` (para fornecer os tipos TypeScript durante o build):

```json
{
  "name": "@my-org/hello-world",
  "version": "0.1.0",
  "private": true,
  "license": "Apache-2.0",
  "scripts": {
    "start": "webpack serve --mode development",
    "build": "webpack --stats-error-details --mode production"
  },
  "peerDependencies": {
    "@apache-superset/core": "^x.x.x",
    "react": "^x.x.x",
    "react-dom": "^x.x.x"
  },
  "devDependencies": {
    "@apache-superset/core": "^x.x.x",
    "@types/react": "^x.x.x",
    "ts-loader": "^x.x.x",
    "typescript": "^x.x.x",
    "webpack": "^5.x.x",
    "webpack-cli": "^x.x.x",
    "webpack-dev-server": "^x.x.x"
  }
}
```

**`frontend/webpack.config.js`**

A configuração do webpack exige ajustes específicos para o Module Federation. `@apache-superset/core` é declarado como singleton `shared` junto com `react`/`react-dom`/`antd` — o Superset injeta uma instância do pacote por extensão no share scope do contêiner no momento do carregamento, então a configuração de webpack da extensão só precisa marcá-lo como `shared` com `singleton: true`, sem resolvê-lo. `import: false` em cada entrada compartilhada significa que a extensão não empacota a própria cópia e usa a instância fornecida pelo host (ou, no caso de `@apache-superset/core`, pelo loader). `remoteEntry.[contenthash].js` dá ao arquivo de remote entry um hash de conteúdo, para invalidar cache.

**Convenção**: o Superset sempre carrega extensões pedindo o módulo `./index` ao contêiner do Module Federation. A entrada `exposes` deve ser exatamente `'./index': './src/index.tsx'` — não renomeie nem adicione outras entradas. Todos os registros de API precisam ser alcançáveis a partir desse arquivo. Veja [Arquitetura](./architecture.md#module-federation) para a explicação completa.

```javascript
const path = require('path');
const { ModuleFederationPlugin } = require('webpack').container;
const packageConfig = require('./package');
const extensionConfig = require('../extension.json');

module.exports = (env, argv) => {
  const isProd = argv.mode === 'production';

  return {
    entry: isProd ? {} : './src/index.tsx',
    mode: isProd ? 'production' : 'development',
    devServer: {
      port: 3000,
      headers: {
        'Access-Control-Allow-Origin': '*',
      },
    },
    output: {
      clean: true,
      filename: isProd ? undefined : '[name].[contenthash].js',
      chunkFilename: '[name].[contenthash].js',
      path: path.resolve(__dirname, 'dist'),
      publicPath: `/api/v1/extensions/${extensionConfig.publisher}/${extensionConfig.name}/`,
    },
    resolve: {
      extensions: ['.ts', '.tsx', '.js', '.jsx'],
    },
    module: {
      rules: [
        {
          test: /\.tsx?$/,
          use: 'ts-loader',
          exclude: /node_modules/,
        },
      ],
    },
    plugins: [
      new ModuleFederationPlugin({
        name: 'myOrg_helloWorld',
        filename: 'remoteEntry.[contenthash].js',
        exposes: {
          './index': './src/index.tsx',
        },
        shared: {
          react: {
            singleton: true,
            requiredVersion: packageConfig.peerDependencies.react,
            import: false, // Use host's React, don't bundle
          },
          'react-dom': {
            singleton: true,
            requiredVersion: packageConfig.peerDependencies['react-dom'],
            import: false,
          },
          antd: {
            singleton: true,
            requiredVersion: packageConfig.peerDependencies['antd'],
            import: false,
          },
          '@apache-superset/core': {
            singleton: true,
            import: false, // Resolved to a per-extension instance by the loader
          },
          '@apache-superset/core/components': {
            // A subpath needs a key of its own; the entry above does not
            // cover it, and without this the components are bundled into
            // the extension and lose the host's theme.
            singleton: true,
            import: false,
          },
        },
      }),
    ],
  };
};
```

**`frontend/tsconfig.json`**

```json
{
  "compilerOptions": {
    "target": "es5",
    "module": "esnext",
    "moduleResolution": "node10",
    "jsx": "react",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src"]
}
```

**Crie `frontend/src/HelloWorldPanel.tsx`**

Crie um novo arquivo para a implementação do componente:

```tsx
import React, { useEffect, useState } from 'react';
import { authentication } from '@apache-superset/core';

const HelloWorldPanel: React.FC = () => {
  const [message, setMessage] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    const fetchMessage = async () => {
      try {
        const csrfToken = await authentication.getCSRFToken();
        const response = await fetch('/extensions/my-org/hello-world/message', {
          method: 'GET',
          headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrfToken!,
          },
        });

        if (!response.ok) {
          throw new Error(`Server returned ${response.status}`);
        }

        const data = await response.json();
        setMessage(data.result.message);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'An error occurred');
      } finally {
        setLoading(false);
      }
    };

    fetchMessage();
  }, []);

  if (loading) {
    return (
      <div style={{ padding: '20px', textAlign: 'center' }}>
        <p>Loading...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div style={{ padding: '20px', color: 'red' }}>
        <strong>Error:</strong> {error}
      </div>
    );
  }

  return (
    <div style={{ padding: '20px' }}>
      <h3>Hello World Extension</h3>
      <div
        style={{
          padding: '16px',
          backgroundColor: '#f6ffed',
          border: '1px solid #b7eb8f',
          borderRadius: '4px',
          marginBottom: '16px',
        }}
      >
        <strong>{message}</strong>
      </div>
      <p>This message was fetched from the backend API! 🎉</p>
    </div>
  );
};

export default HelloWorldPanel;
```

**Atualize `frontend/src/index.tsx`**

Este arquivo é o único ponto de entrada que o Superset carrega de cada extensão. Todos os registros — views, comandos, menus, editores, listeners de eventos — devem ser feitos aqui (ou importados e executados a partir daqui). Substitua o código gerado por:

```tsx
import React from 'react';
import { views } from '@apache-superset/core';
import HelloWorldPanel from './HelloWorldPanel';

views.registerView(
  { id: 'my-org.hello-world.main', name: 'Hello World' },
  'sqllab.panels',
  () => <HelloWorldPanel />,
);
```

**Padrões principais:**

- `views.registerView` é chamado no carregamento do módulo — não é preciso ciclo de vida `activate`/`deactivate`
- O primeiro argumento é um descritor `{ id, name }`; o segundo é a área de contribuição (ex.: `sqllab.panels`); o terceiro é uma factory que retorna o componente React
- `authentication.getCSRFToken()` obtém o token CSRF para chamadas de API (usado dentro dos componentes)
- Chamadas fetch para `/extensions/{publisher}/{name}/{endpoint}` chegam à sua API de backend

<a id="step-6-install-dependencies"></a>

## Passo 6: instale as dependências

Instale as dependências do frontend:

```bash
cd frontend
npm install
cd ..
```

<a id="step-7-package-the-extension"></a>

## Passo 7: empacote a extensão

Crie um bundle `.supx` para deploy:

```bash
superset-extensions bundle
```

Esse comando automaticamente:

- Constrói os assets de frontend com Webpack e Module Federation
- Coleta os arquivos-fonte Python do backend
- Cria um diretório `dist/` com:
  - `manifest.json` — metadados do build e referências aos assets
  - `frontend/dist/` — assets de frontend construídos (remoteEntry.js, chunks)
  - `backend/` — arquivos-fonte Python
- Empacota tudo em `my-org.hello-world-0.1.0.supx` — um arquivo zip com a estrutura específica exigida pelo Superset

<a id="step-8-deploy-to-superset"></a>

## Passo 8: faça o deploy no Superset

Para implantar a extensão, você precisa habilitar o suporte a extensões e configurar de onde o Superset deve carregá-las.

**Configure o Superset**

Adicione o seguinte ao seu `superset_config.py`:

```python
# Enable extensions feature
FEATURE_FLAGS = {
    "ENABLE_EXTENSIONS": True,
}

# Set the directory where extensions are stored
EXTENSIONS_PATH = "/path/to/extensions/folder"
```

**Copie o bundle da extensão**

Copie o arquivo `.supx` para o caminho de extensões configurado:

```bash
cp my-org.hello-world-0.1.0.supx /path/to/extensions/folder/
```

**Reinicie o Superset**

Reinicie a instância do Superset para carregar a extensão:

```bash
# Restart your Superset server
superset run
```

O Superset vai extrair e validar os metadados da extensão, carregar os assets, registrar a extensão com suas capacidades e deixá-la disponível para uso.

<a id="step-9-test-your-extension"></a>

## Passo 9: teste sua extensão

1. **Abra o SQL Lab** no Superset
2. Procure o painel **"Hello World"** no dropdown de painéis ou na barra lateral
3. Abra o painel — ele deve exibir "Hello from the backend!"
4. Verifique se a mensagem foi buscada do seu endpoint de API

<a id="understanding-the-flow"></a>

## Entendendo o fluxo

Eis o que acontece quando sua extensão carrega:

1. **O Superset inicia**: lê o `manifest.json` do bundle `.supx` e carrega o entrypoint de backend
2. **Registro no backend**: o `entrypoint.py` importa sua classe de API, disparando o decorator [`@api`](https://github.com/apache/superset/blob/master/superset-core/src/superset_core/rest_api/decorators.py), que a registra automaticamente
3. **O frontend carrega**: quando o SQL Lab abre, o Superset busca o arquivo de remote entry
4. **Module Federation**: o Webpack carrega o módulo da extensão; o import de `@apache-superset/core` da extensão resolve para uma instância por extensão, injetada pelo loader no share scope do contêiner
5. **Registro**: o módulo executa no carregamento, chamando `views.registerView` para registrar seu painel
6. **Renderização**: quando o usuário abre o painel, o React renderiza `<HelloWorldPanel />`
7. **Chamada de API**: o componente busca dados de `/extensions/my-org/hello-world/message`
8. **Resposta do backend**: sua API Flask retorna a mensagem hello world
9. **Exibição**: o componente mostra a mensagem ao usuário

<a id="next-steps"></a>

## Próximos passos

Agora que você tem uma extensão funcionando, explore:

- **[Desenvolvimento](./development.md)** — estrutura do projeto, APIs e fluxo de desenvolvimento
- **[Tipos de contribuição](./contribution-types.md)** — outros pontos de contribuição além de painéis
- **[Deploy](./deployment.md)** — empacotamento e implantação da extensão
- **[Segurança](./security.md)** — boas práticas de segurança para extensões

Ainda não há uma extensão real completa incluída neste repositório. Para exemplos funcionais, navegue pelo [registro de extensões da comunidade](./registry.md). A estrutura construída neste guia espelha os templates distribuídos em [`superset-extensions-cli/src/superset_extensions_cli/templates`](https://github.com/apache/superset/tree/master/superset-extensions-cli/src/superset_extensions_cli/templates), a referência mais próxima no repositório para o layout de projeto esperado.
