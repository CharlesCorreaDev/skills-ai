<a id="end-to-end-testing"></a>

# Testes ponta a ponta

O Apache Superset usa o Playwright para testes ponta a ponta.

<a id="running-tests"></a>

## Rodando os testes

```bash
cd superset-frontend

# Run all tests
npm run playwright:test
# or: npx playwright test

# Run specific test file
npx playwright test tests/auth/login.spec.ts

# Run with UI mode for debugging
npm run playwright:ui
# or: npx playwright test --ui

# Run in headed mode (see browser)
npm run playwright:headed
# or: npx playwright test --headed

# Debug specific test file
npm run playwright:debug tests/auth/login.spec.ts
# or: npx playwright test --debug tests/auth/login.spec.ts
```

<a id="project-architecture"></a>

## Arquitetura do projeto

```
superset-frontend/playwright/
├── components/core/     # Reusable UI components
├── pages/              # Page Object Models
├── tests/              # Test files organized by feature
├── utils/              # Shared constants and utilities
└── playwright.config.ts
```

(`components/core/` = componentes de UI reutilizáveis; `pages/` = Page Object Models; `tests/` = arquivos de teste organizados por funcionalidade; `utils/` = constantes e utilitários compartilhados.)

<a id="design-principles"></a>

## Princípios de design

Seguimos os princípios **YAGNI** (You Aren't Gonna Need It — você não vai precisar disso), **DRY** (Don't Repeat Yourself — não se repita) e **KISS** (Keep It Simple, Stupid — mantenha simples):

- Construa apenas o que é necessário agora
- Reutilize padrões e componentes existentes
- Mantenha as soluções simples e fáceis de manter

<a id="page-object-pattern"></a>

## Padrão Page Object

Cada page object encapsula:

- **Ações**: o que você pode fazer na página
- **Consultas**: informações que você pode obter da página
- **Seletores**: centralizados em uma constante privada estática `SELECTORS`
- **SEM asserções**: as asserções ficam nos arquivos de teste

**Exemplo de page object:**

```typescript
export class AuthPage {
  // Selectors centralized in the page object
  private static readonly SELECTORS = {
    LOGIN_FORM: '[data-test="login-form"]',
    USERNAME_INPUT: '[data-test="username-input"]',
  } as const;

  // Actions - what you can do
  async loginWithCredentials(username: string, password: string) {}

  // Queries - information you can get
  async getCurrentUrl(): Promise<string> {}

  // NO assertions - those belong in tests
}
```

**Exemplo de teste:**

```typescript
import { test, expect } from '@playwright/test';
import { AuthPage } from '../../pages/AuthPage';
import { LOGIN } from '../../utils/urls';

test('should login with correct credentials', async ({ page }) => {
  const authPage = new AuthPage(page);
  await authPage.goto();
  await authPage.loginWithCredentials('admin', 'general');

  // Assertions belong in tests, not page objects
  expect(await authPage.getCurrentUrl()).not.toContain(LOGIN);
});
```

<a id="core-components"></a>

## Componentes base

Classes reutilizáveis de interação com elementos comuns da UI (`components/core/`):

- **Form**: contêiner com acesso aos elementos filhos corretamente delimitado
- **Input**: suporta os métodos `fill()`, `type()` e `pressSequentially()`
- **Button**: interações padrão de clique, hover e foco

**Exemplo de uso:**

```typescript
import { Form } from '../components/core';

const loginForm = new Form(page, '[data-test="login-form"]');
const usernameInput = loginForm.getInput('[data-test="username-input"]');
await usernameInput.fill('admin');
```

<a id="test-reports"></a>

## Relatórios de teste

O Playwright gera vários relatórios para dar mais visibilidade:

```bash
# View interactive HTML report (opens automatically on failure)
npm run playwright:report
# or: npx playwright show-report

# View test trace for debugging failures
npx playwright show-trace test-results/[test-name]/trace.zip
```

<a id="report-types"></a>

### Tipos de relatório

- **List Reporter**: mostra o progresso e uma tabela-resumo no terminal
- **Relatório HTML**: interface web interativa com capturas de tela, vídeos e traces
- **Relatório JSON**: formato legível por máquina em `test-results/results.json`
- **GitHub Actions**: anotações no CI para testes que falharam

<a id="debugging-failed-tests"></a>

### Depurando testes que falharam

Quando um teste falha, o Playwright captura automaticamente:

- **Capturas de tela** no ponto da falha
- **Vídeos** de toda a execução do teste
- **Traces** com linha do tempo e atividade de rede
- **Contexto do erro** com informações detalhadas de depuração

Todos os artefatos de depuração ficam disponíveis no relatório HTML para fácil análise.

<a id="configuration"></a>

## Configuração

- **Config**: `playwright.config.ts`
- **URL base**: `http://localhost:8088` (pressupõe o Superset rodando)
- **Navegadores**: apenas Chrome na Fase 1 (YAGNI)
- **Novas tentativas**: 2 no CI, 0 localmente

<a id="contributing-guidelines"></a>

## Diretrizes de contribuição

<a id="adding-new-tests"></a>

### Adicionando novos testes

1. **Verifique os componentes existentes** antes de criar novos
2. **Use page objects** para interagir com as páginas
3. **Mantenha as asserções nos testes**, não nos page objects
4. **Siga as convenções de nome**: `feature.spec.ts`

<a id="adding-new-components"></a>

### Adicionando novos componentes

1. **Siga o YAGNI**: construa apenas o que é imediatamente necessário
2. **Use escopo baseado em Locator** para isolar corretamente os elementos
3. **Aceite tanto seletores string quanto objetos Locator**, via sobrecargas do construtor
4. **Adicione ao `components/core/index.ts`** para facilitar a importação

<a id="adding-new-page-objects"></a>

### Adicionando novos page objects

1. **Centralize os seletores** em uma constante privada estática `SELECTORS`
2. **Importe as constantes compartilhadas** de `utils/urls.ts`
3. **Apenas ações e consultas** — sem asserções
4. **Use os componentes existentes** para interações com o DOM

<a id="best-practices"></a>

## Boas práticas

- **Centralize os seletores** nos page objects
- **Centralize as URLs** em `utils/urls.ts`
- **Use descrições de teste significativas**
- **Mantenha os page objects focados em ações**
- **Coloque as asserções nos testes, não nos page objects**
- **Siga os padrões existentes**, para manter a consistência
