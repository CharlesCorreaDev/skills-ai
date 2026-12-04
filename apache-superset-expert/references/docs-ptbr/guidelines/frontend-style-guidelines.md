<a id="frontend-style-guidelines"></a>

# Diretrizes de estilo de frontend

Esta é uma lista de afirmações que descrevem como fazemos desenvolvimento frontend no Superset. Embora possam não valer 100% para todos os arquivos do repositório, representam o padrão-ouro de qualidade e estilo de frontend que buscamos.

- Desenvolvemos em TypeScript.
  - Veja: [SIP-36](https://github.com/apache/superset/issues/9101)
- Usamos React para construir componentes e Redux para gerenciar o estado global da aplicação.
  - Veja: [Diretrizes de estilo e boas práticas de componentes](./frontend/component-style-guidelines.md)
- Preferimos componentes funcionais a componentes de classe e usamos hooks para o estado local dos componentes.
- Usamos componentes do [Ant Design](https://ant.design/) da nossa biblioteca de componentes sempre que possível, construindo componentes próprios apenas quando necessário.
  - Veja: [SIP-48](https://github.com/apache/superset/issues/11283)
- As telas de listagem separam uma busca global em várias colunas dos filtros específicos por campo ("pills"), com as colunas pesquisáveis definidas pelo backend.
  - Veja: [Busca e filtros em telas de listagem](./frontend/list-view-search-and-filters.md)
- Usamos o [@emotion](https://emotion.sh/docs/introduction) para estilizar os componentes, mantendo o estilo junto aos arquivos dos componentes.
  - Veja: [SIP-37](https://github.com/apache/superset/issues/9145)
  - Veja: [Diretrizes e boas práticas de estilização com Emotion](./frontend/emotion-styling-guidelines.md)
- Usamos Jest para testes unitários, React Testing Library para testes de componentes e Playwright para testes ponta a ponta.
  - Veja: [SIP-56](https://github.com/apache/superset/issues/11830)
  - Veja: [Diretrizes e boas práticas de testes](../testing/testing-guidelines.md)
- Adicionamos testes para todo novo componente ou arquivo adicionado ao frontend.
- Organizamos o repositório para que arquivos semelhantes fiquem próximos, e os testes ficam junto dos arquivos que testam.
  - Veja: [SIP-61](https://github.com/apache/superset/issues/12098)
- Preferimos arquivos e componentes pequenos e fáceis de testar.
- Usamos o OXC (oxlint e oxfmt) para corrigir automaticamente erros de lint e formatar o código.
  - Não discutimos estilo de formatação em PRs; confiamos em ferramentas automatizadas para aplicá-lo.
  - Se não existe uma regra de lint, não temos a regra!
  - Veja: [How-tos de linting](../contributing/howtos.md#typescript--javascript)
- Usamos o [React Storybook](https://storybook.js.org/) para pré-visualizar, testar e estabilizar nossos componentes
  - Um Storybook público com os componentes da branch `master` está disponível [aqui](https://apache-superset.github.io/superset-ui/?path=/story/*)
