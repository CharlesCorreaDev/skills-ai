<a id="overview"></a>

# Visão geral

O sistema de extensões do Apache Superset permite que organizações construam funcionalidades customizadas sem modificar o código principal. Inspirada no [modelo de extensões do VS Code](https://code.visualstudio.com/api), essa arquitetura resolve um desafio antigo: antes, as equipes precisavam fazer fork do Superset ou modificações invasivas para adicionar recursos como otimizadores de consulta, painéis customizados ou integrações especializadas — o que gerava custo de manutenção e fragmentação do código.

O sistema de extensões introduz uma arquitetura modular, baseada em plugins, em que tanto as funcionalidades nativas quanto as extensões externas usam as mesmas APIs bem definidas. Essa abordagem de "núcleo enxuto" (lean core) garante que qualquer recurso disponível às funcionalidades internas do Superset esteja igualmente acessível às extensões desenvolvidas pela comunidade, estimulando um ecossistema vibrante e reduzindo a carga de manutenção dos contribuidores do núcleo.

<a id="what-are-superset-extensions"></a>

## O que são extensões do Superset?

Extensões do Superset são pacotes autocontidos `.supx` que estendem as capacidades da plataforma por meio de pontos de contribuição padronizados. Cada extensão pode incluir componentes de frontend (React/TypeScript) e de backend (Python), empacotados juntos e carregados dinamicamente em tempo de execução com o Webpack Module Federation.

<a id="extension-capabilities"></a>

## Capacidades das extensões

Extensões podem oferecer:

- **Componentes de UI customizados**: novos painéis, views e elementos interativos
- **Comandos e menus**: ações customizadas acessíveis por menus e atalhos de teclado
- **Endpoints de API REST**: serviços de backend sob o namespace `/extensions/`
- **Tools e prompts MCP**: capacidades para agentes de IA, para assistência aprimorada ao usuário

<a id="ui-components-for-extensions"></a>

## Componentes de UI para extensões

Desenvolvedores de extensões têm acesso a componentes de UI prontos via `@apache-superset/core/components`. Veja todos os componentes disponíveis na página de [Componentes de UI](../components/README.md) e filtre por **Extension Compatible** para ver os que estão disponíveis para extensões.

<a id="next-steps"></a>

## Próximos passos

- **[Início rápido](./quick-start.md)** — construa sua primeira extensão com um passo a passo completo
- **[Arquitetura](./architecture.md)** — princípios de design e visão geral do sistema
- **[Dependências](./dependencies.md)** — gerenciando dependências e entendendo a estabilidade das APIs
- **[Tipos de contribuição](./contribution-types.md)** — pontos de extensão disponíveis
- **[Desenvolvimento](./development.md)** — estrutura do projeto, APIs e fluxo de desenvolvimento
- **[Deploy](./deployment.md)** — empacotamento e implantação de extensões
- **[Integração MCP](./mcp.md)** — adicionando capacidades de agentes de IA com extensões
- **[Segurança](./security.md)** — considerações e boas práticas de segurança
- **[Armazenamento](./storage.md)** — API de armazenamento gerenciado para persistir dados da extensão
- **[Tarefas](./tasks.md)** — framework para criar e gerenciar tarefas de longa duração
- **[Extensões da comunidade](./registry.md)** — navegue pelas extensões compartilhadas pela comunidade
