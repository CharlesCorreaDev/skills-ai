<a id="architecture"></a>

# Arquitetura

O sistema de extensões do Apache Superset foi projetado para permitir customizações poderosas mantendo estabilidade, segurança e desempenho. Esta página explica os princípios de arquitetura, o design do sistema e os mecanismos técnicos que tornam o ecossistema de extensões possível.

<a id="architectural-principles"></a>

## Princípios de arquitetura

A arquitetura de extensões se baseia em seis princípios centrais, que orientam todas as decisões técnicas e garantem que as extensões possam ser desenvolvidas com segurança e previsibilidade:

<a id="1-lean-core"></a>

### 1. Núcleo enxuto (lean core)

O núcleo do Superset deve permanecer mínimo, com muitas funcionalidades delegadas a extensões. Funcionalidades nativas usam as mesmas APIs e mecanismos de extensão disponíveis a desenvolvedores externos. Essa abordagem:

- Reduz a carga de manutenção e a complexidade
- Incentiva a modularidade
- Permite que a comunidade inove independentemente do código principal

<a id="2-explicit-contribution-points"></a>

### 2. Pontos de contribuição explícitos

Todos os pontos de extensão são claramente definidos e documentados. Os autores de extensões sabem exatamente onde e como podem interagir com o sistema hospedeiro. Contribuições de backend e de frontend são registradas diretamente no código — as de backend por classes decoradas com `@api` (e outros decorators) importadas a partir do entrypoint descoberto automaticamente; as de frontend por chamadas como `views.registerView` e `commands.registerCommand` executadas no carregamento do módulo, em `index.tsx`. Isso dá ao hospedeiro visibilidade clara do que cada extensão oferece, para:

- Gerenciar o ciclo de vida das extensões
- Oferecer uma experiência de usuário consistente
- Validar a compatibilidade das extensões

<a id="3-versioned-and-stable-apis"></a>

### 3. APIs versionadas e estáveis

As interfaces públicas para extensões seguem versionamento semântico, permitindo:

- Evolução segura da plataforma
- Retrocompatibilidade
- Caminhos claros de atualização para os autores de extensões

<a id="4-lazy-loading-and-activation"></a>

### 4. Carregamento e ativação sob demanda (lazy)

As extensões são carregadas e ativadas apenas quando necessário, o que:

- Minimiza o impacto no desempenho
- Reduz o consumo de recursos
- Melhora o tempo de inicialização

<a id="5-composability-and-reuse"></a>

### 5. Composição e reutilização

A arquitetura incentiva a reutilização de pontos de extensão e padrões entre módulos diferentes, promovendo:

- Consistência entre extensões
- Menos duplicação
- Boas práticas compartilhadas

<a id="6-community-driven-evolution"></a>

### 6. Evolução guiada pela comunidade

O sistema evolui com base em feedback e contribuições do mundo real. Novos pontos de extensão e capacidades são adicionados à medida que as necessidades surgem, mantendo a plataforma relevante e flexível.

<a id="system-overview"></a>

## Visão geral do sistema

A arquitetura de extensões gira em torno de três componentes principais que, juntos, criam um ecossistema flexível e fácil de manter:

<a id="core-packages"></a>

### Pacotes centrais

Dois pacotes centrais formam a base do desenvolvimento de extensões:

**Frontend: `@apache-superset/core`**

Este pacote fornece blocos de construção essenciais para extensões de frontend e para a aplicação hospedeira:

- Componentes de UI compartilhados
- Funções utilitárias
- APIs e hooks
- Definições de tipos

Ao centralizar esses recursos, extensões e funcionalidades nativas usam as mesmas APIs, garantindo consistência, segurança de tipos e uma experiência de usuário fluida. O pacote é versionado para permitir a evolução segura da plataforma mantendo a compatibilidade.

**Backend: `apache-superset-core`**

Este pacote expõe classes e APIs essenciais para extensões de backend:

- Conectores de banco de dados
- Extensões de API
- Customização do security manager
- Utilitários e models centrais

Ele depende de bibliotecas críticas como Flask-AppBuilder e SQLAlchemy e segue versionamento semântico para compatibilidade e estabilidade.

<a id="developer-tools"></a>

### Ferramentas de desenvolvimento

**`apache-superset-extensions-cli`**

A CLI oferece comandos abrangentes para o desenvolvimento de extensões:

- Geração da estrutura do projeto (scaffolding)
- Geração de código
- Build e empacotamento
- Empacotamento para distribuição

Ao padronizar esses processos, a CLI garante que as extensões sejam construídas de forma consistente, permaneçam compatíveis com as versões do Superset em evolução e sigam as boas práticas.

<a id="host-application"></a>

### Aplicação hospedeira

A aplicação Superset é o ambiente de execução das extensões:

**Gerenciamento de extensões**

- Expõe o endpoint `/api/v1/extensions` para registro e gerenciamento
- Oferece uma interface dedicada para gerenciar extensões
- Armazena os metadados das extensões na tabela `extensions` do banco

**Armazenamento de extensões**

A tabela de extensões contém:

- Nome, versão e autor da extensão
- Metadados e configuração
- Código de frontend e/ou backend já construído

<a id="architecture-diagram"></a>

### Diagrama de arquitetura

O diagrama a seguir ilustra como esses componentes trabalham juntos:

<img width="955" height="586" alt="Arquitetura do sistema de extensões" src="https://github.com/user-attachments/assets/cc2a41df-55a4-48c8-b056-35f7a1e567c6" />

O diagrama mostra:

1. **Projetos de extensão** dependem dos pacotes centrais para o desenvolvimento
2. **Pacotes centrais** fornecem APIs e definições de tipos
3. **A aplicação hospedeira** implementa as APIs e gerencia as extensões
4. **Extensões** se integram perfeitamente ao hospedeiro por meio de interfaces bem definidas

<a id="dynamic-module-loading"></a>

## Carregamento dinâmico de módulos

Um dos aspectos mais sofisticados da arquitetura de extensões é como o código de frontend é carregado dinamicamente em tempo de execução usando o Module Federation do Webpack.

### Module Federation

A arquitetura usa o Module Federation do Webpack para permitir o carregamento dinâmico de assets de frontend. Isso permite que as extensões sejam construídas de forma independente do Superset.

<a id="how-it-works"></a>

### Como funciona

**Configuração da extensão**

As extensões configuram o Webpack para expor seus pontos de entrada:

```javascript
plugins: [
  new ModuleFederationPlugin({
    name: 'my_extension',
    filename: 'remoteEntry.[contenthash].js',
    exposes: {
      './index': './src/index.tsx',
    },
    shared: {
      react: { singleton: true, import: false },
      'react-dom': { singleton: true, import: false },
      antd: { singleton: true, import: false },
      '@apache-superset/core': { singleton: true, import: false },
      '@apache-superset/core/components': { singleton: true, import: false },
    },
  }),
];
```

Essa configuração faz várias coisas importantes:

**`exposes`** — declara quais módulos ficam disponíveis para a aplicação hospedeira. O Superset sempre carrega extensões pedindo o módulo `./index` ao contêiner remoto — essa é uma convenção fixa, não um valor configurável. As extensões devem expor exatamente `'./index': './src/index.tsx'` e colocar todos os registros de API (views, comandos, menus, editores, listeners de eventos) nesse arquivo. O módulo é executado como efeito colateral quando a extensão carrega, então qualquer chamada a `views.registerView`, `commands.registerCommand` etc. feita no nível superior de `index.tsx` roda automaticamente.

**`shared`** — evita a duplicação de bibliotecas comuns como React e Ant Design e, no caso de `@apache-superset/core`, é o mecanismo que dá a cada extensão um contexto isolado (veja abaixo). A configuração `singleton: true` garante que exista apenas uma instância _lógica_ de cada biblioteca — para `react`/`react-dom`/`antd`, isso significa reutilizar a instância real do hospedeiro; para `@apache-superset/core`, significa que o contêiner da extensão aceita o módulo que o loader do hospedeiro fornecer na inicialização, que não é o mesmo objeto para todas as extensões (veja [Resolução em tempo de execução](#resolução-em-tempo-de-execução)).

O Module Federation compara a chave compartilhada com a requisição exata, então `@apache-superset/core/components` precisa de uma chave própria — a entrada acima não a cobre. Sem ela, uma extensão que importa um componente empacota a própria cópia do pacote e do `@emotion/react` por trás dele, e um componente que lê o tema não encontra `ThemeContext` nessa segunda cópia e lança erro na primeira renderização.

Essas duas chaves — `@apache-superset/core` e `@apache-superset/core/components` — são as únicas que o hospedeiro compartilha, e a lista de referência é o bloco `shared` do próprio `superset-frontend/webpack.config.js` do hospedeiro, não o conjunto de subcaminhos que o hospedeiro por acaso importa. O hospedeiro importa `@apache-superset/core/theme` e `@apache-superset/core/translation` no próprio código sem compartilhar nenhum dos dois, então adicionar uma chave para um deles não o torna compartilhado. Declará-lo com `import: false` é pior do que deixá-lo de fora: `import: false` diz ao webpack para não empacotar um fallback e, como nada fornece essa chave em tempo de execução, a extensão falha ao carregar em vez de recorrer ao fallback. Um import de qualquer subcaminho não compartilhado deve simplesmente ficar fora da lista, e ele é empacotado na extensão como antes.

<a id="runtime-resolution"></a>

### Resolução em tempo de execução

O diagrama a seguir ilustra o processo de carregamento de módulos:

<img width="913" height="558" alt="Fluxo do Module Federation" src="https://github.com/user-attachments/assets/e5e4d2ae-e8b5-4d17-a2a1-3667c65f25ca" />

Eis o que acontece em tempo de execução:

1. **Registro da extensão**: quando uma extensão é registrada, o Superset armazena a URL do remote entry dela
2. **Carregamento dinâmico**: quando a extensão é ativada, o hospedeiro busca o arquivo de remote entry, inicializa o compartilhamento do Module Federation (`__webpack_init_sharing__`) e procura o contêiner da extensão em `window`
3. **Injeção de escopo por extensão**: antes de chamar `container.init()`, o loader monta uma **cópia por contêiner** do share scope do webpack, na qual a entrada `@apache-superset/core` é substituída por um módulo sintético — uma cópia das implementações `window.superset` do próprio hospedeiro, com `extensions.getContext` vinculado ao objeto de contexto isolado daquela extensão. Como o Module Federation faz cache do módulo resolvido por contêiner, todo import de `@apache-superset/core` dentro daquela extensão resolve para essa cópia pré-vinculada durante toda a vida do contêiner; e como cada contêiner recebe seu próprio objeto de escopo independente, extensões carregadas em paralelo não conseguem ver o contexto umas das outras.
4. **Execução**: o código da extensão roda com acesso às APIs do hospedeiro (por meio da sua instância de `@apache-superset/core` por extensão) e às dependências compartilhadas (`react`, `react-dom`, `antd`)

<a id="host-api-setup"></a>

### Configuração das APIs no hospedeiro

Do lado do Superset, as implementações reais por trás de `@apache-superset/core` (`commands`, `views`, `menus`, `extensions` etc.) são atribuídas a `window.superset` durante o bootstrap da aplicação, assim que o usuário atual é conhecido:

```typescript
// eslint-disable-next-line no-restricted-syntax
import * as supersetCore from '@apache-superset/core';
import { commands, views, menus, extensions /* ... */ } from 'src/core';

window.superset = {
  ...supersetCore,
  commands,
  views,
  menus,
  extensions,
  // ...
};
```

Isso roda antes de qualquer extensão ser carregada. `window.superset` não é, em si, o que o import de `@apache-superset/core` de uma extensão resolve — é o objeto de origem que o loader lê ao montar a instância com escopo de cada contêiner (veja [Resolução em tempo de execução](#resolução-em-tempo-de-execução)), de modo que todas as extensões acabam compartilhando os mesmos singletons subjacentes de `commands`/`views`/`menus`, mas cada uma com seu próprio `extensions.getContext()`.

<a id="benefits"></a>

### Benefícios

Essa arquitetura traz vários benefícios-chave:

- **Desenvolvimento independente**: as extensões podem ser construídas separadamente do código do Superset
- **Isolamento de versões**: cada extensão pode ter seu próprio ciclo de release
- **Dependências compartilhadas**: bibliotecas comuns são compartilhadas, reduzindo uso de memória e tamanho do bundle
- **Segurança de tipos**: os tipos TypeScript fluem do pacote central para as extensões

<a id="next-steps"></a>

## Próximos passos

Agora que você entende a arquitetura, explore:

- **[Dependências](./dependencies.md)** — gerenciando dependências e entendendo a estabilidade das APIs
- **[Início rápido](./quick-start.md)** — construa sua primeira extensão
- **[Tipos de contribuição](./contribution-types.md)** — que tipos de extensão você pode construir
- **[Desenvolvimento](./development.md)** — estrutura do projeto, APIs e fluxo de desenvolvimento
