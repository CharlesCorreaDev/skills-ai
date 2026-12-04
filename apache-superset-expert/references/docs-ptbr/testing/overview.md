<a id="overview"></a>

# Visão geral

O Apache Superset segue uma estratégia de testes abrangente, que garante qualidade, confiabilidade e manutenibilidade do código. Esta seção cobre todos os aspectos de testes no ecossistema Superset, dos testes unitários aos fluxos de teste ponta a ponta.

<a id="testing-philosophy"></a>

## Filosofia de testes

O Superset adota a abordagem da pirâmide de testes:

- **Testes unitários**: testes rápidos e isolados de componentes e funções individuais
- **Testes de integração**: testes que verificam a interação entre componentes e os endpoints de API
- **Testes ponta a ponta**: testes da jornada completa do usuário em ambiente de navegador

<a id="testing-documentation"></a>

## Documentação de testes

<a id="frontend-testing"></a>

### Testes de frontend

- **[Testes de frontend](./frontend-testing.md)** — Jest, React Testing Library e estratégias de teste de componentes

<a id="backend-testing"></a>

### Testes de backend

- **[Testes de backend](./backend-testing.md)** — pytest, testes de banco e padrões de teste de API

<a id="end-to-end-testing"></a>

### Testes ponta a ponta

- **[Testes E2E](./e2e-testing.md)** — testes com Playwright para fluxos completos de usuário

<a id="cicd-integration"></a>

### Integração com CI/CD

- **[CI/CD](./ci-cd.md)** — integração contínua, testes automatizados e pipelines de deploy

<a id="testing-tools--frameworks"></a>

## Ferramentas e frameworks de teste

### Frontend

- **Jest**: framework de testes JavaScript para testes unitários e de integração
- **React Testing Library**: utilitários de teste de componentes focados no comportamento do usuário
- **Playwright**: testes ponta a ponta modernos para aplicações web
- **Storybook**: ambiente de desenvolvimento de componentes e testes visuais

### Backend

- **pytest**: framework de testes Python com fixtures e plugins poderosos
- **Utilitários de teste do SQLAlchemy**: testes de banco e gerenciamento de transações
- **Flask Test Client**: testes de endpoints de API e simulação de requisições

<a id="best-practices"></a>

## Boas práticas

<a id="writing-effective-tests"></a>

### Escrevendo testes efetivos

1. **Teste o comportamento, não a implementação**: foque no que o código deve fazer, não em como faz
2. **Mantenha os testes independentes**: cada teste deve poder rodar isoladamente
3. **Use nomes descritivos**: o nome do teste deve descrever claramente o que é testado
4. **Arrange, Act, Assert**: estruture os testes com fases claras de preparação, execução e verificação

<a id="test-organization"></a>

### Organização dos testes

- **Colocalização**: coloque os arquivos de teste perto do código que testam
- **Convenções de nome**: use padrões consistentes de nome para arquivos e funções de teste
- **Categorias**: organize os testes por tipo (unitário, integração, e2e)
- **Gestão de dados de teste**: use factories e fixtures para dados de teste consistentes

<a id="running-tests"></a>

## Rodando os testes

<a id="quick-commands"></a>

### Comandos rápidos

```bash
# Frontend unit tests
npm run test

# Backend unit tests
pytest tests/unit_tests/

# End-to-end tests
npm run playwright:test

# All tests with coverage
npm run test:coverage
```

<a id="test-development-workflow"></a>

### Fluxo de desenvolvimento com testes

1. **Escreva um teste que falha**: comece com um teste que descreve o comportamento desejado
2. **Implemente a funcionalidade**: escreva o mínimo de código para o teste passar
3. **Refatore**: melhore a qualidade do código mantendo os testes verdes
4. **Verifique a cobertura**: garanta cobertura adequada para o código novo

<a id="testing-in-development"></a>

## Testes durante o desenvolvimento

<a id="test-driven-development-tdd"></a>

### Desenvolvimento guiado por testes (TDD)

- Escreva os testes antes da implementação
- Use os testes para guiar decisões de design
- Mantenha ciclos de feedback rápidos

<a id="continuous-testing"></a>

### Testes contínuos

- Rode os testes automaticamente a cada mudança de código
- Integre os testes ao fluxo de desenvolvimento
- Use hooks de pre-commit para validação

<a id="getting-started"></a>

## Primeiros passos

1. **Prepare o ambiente de testes**: siga o guia de configuração do ambiente de desenvolvimento
2. **Rode os testes existentes**: familiarize-se com a suíte de testes
3. **Escreva seu primeiro teste**: comece com um teste unitário simples
4. **Aprenda os padrões**: estude os testes existentes para conhecer padrões e convenções

<a id="topics-to-be-covered"></a>

## Tópicos a serem cobertos:

- Estratégia e pirâmide de testes
- Desenvolvimento guiado por testes (TDD) para plugins
- Integração contínua e testes automatizados
- Cobertura de código e métricas de qualidade
- Visão geral de ferramentas e frameworks de teste
- Dados mock e fixtures de teste
- Testes de desempenho e benchmarking
- Automação de testes de acessibilidade
- Testes em vários navegadores e dispositivos
- Estratégias de teste de regressão

<a id="testing-levels"></a>

## Níveis de teste

<a id="unit-testing"></a>

### Testes unitários

- **Testes de componentes** — componentes React individuais
- **Testes de funções** — transformação de dados e funções utilitárias
- **Testes de hooks** — hooks React customizados
- **Testes de serviços** — clientes de API e lógica de negócio

<a id="integration-testing"></a>

### Testes de integração

- **Integração de API** — comunicação com serviços de backend
- **Integração de componentes** — fluxos com vários componentes
- **Testes de fluxo de dados** — processamento de dados ponta a ponta
- **Testes de ciclo de vida de plugins** — instalação e ativação

<a id="end-to-end-testing"></a>

### Testes ponta a ponta

- **Testes de fluxo de usuário** — jornadas completas do usuário
- **Testes entre navegadores** — compatibilidade de navegadores
- **Testes de desempenho** — testes de carga e estresse
- **Testes de acessibilidade** — leitores de tela e navegação por teclado

<a id="testing-tools"></a>

## Ferramentas de teste

- **Jest** — framework de testes unitários e de integração
- **React Testing Library** — utilitários de teste de componentes
- **Playwright** — testes ponta a ponta
- **Storybook** — desenvolvimento e teste de componentes

---

_Esta documentação está em desenvolvimento ativo. Volte em breve para novidades!_
