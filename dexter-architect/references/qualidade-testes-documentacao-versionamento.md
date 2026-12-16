# Qualidade, Testes, Documentação e Versionamento — Boas Práticas

> **Objetivo:** Padrões unificados para qualidade de software, estratégia de testes, documentação técnica e versionamento semântico no ecossistema.

---

## 🧪 Estratégia de Testes — Pirâmide e Práticas

### Pirâmide de Testes (Distribuição Ideal)
| Nível | Foco | % do Total | Velocidade | Escopo |
|---|---|---|---|---|
| **Unitários** | Lógica isolada, funções puras | 60-70% | < 100ms | Função/classe isolada |
| **Integração** | Interação entre componentes | 20-30% | 100ms-5s | Módulos, DB, APIs externas |
| **Contrato (Consumer-Driven)** | Compatibilidade API | 5-10% | 100ms-2s | Consumer ↔ Provider |
| **E2E / UI** | Fluxos críticos usuário | 5-10% | 5s-2min | Jornada completa |

> **Regra:** Testes rápidos e isolados na base; poucos, lentos e caros no topo.

### Testes Unitários — Padrões
| Prática | Descrição |
|---|---|
| **AAA Pattern** | Arrange → Act → Assert (estrutura clara) |
| **Um assert por teste** | Falha clara, diagnóstico direto |
| **Nomes descritivos** | `shouldReturnErrorWhenEmailInvalid()` |
| **Isolamento total** | Mocks/stubs para dependências externas |
| **Determinísticos** | Mesmo input → mesmo output, sempre |
| **Rápidos** | < 10ms cada; suite completa < 30s |
| **Cobertura alvo** | > 80% linhas; > 90% branches críticos |

### Testes de Integração
| Foco | Estratégia |
|---|---|
| **DB real** | Testcontainers (PostgreSQL, Redis, Kafka) — não mock |
| **APIs externas** | WireMock / MockServer / Pact (contract testing) |
| **Mensageria** | Testcontainers Kafka/RabbitMQ / embedded broker |
| **Arquivos/S3** | LocalStack / MinIO / fs mock |

### Testes de Contrato (Consumer-Driven Contracts)
| Ferramenta | Uso |
|---|---|
| **Pact** | Consumer define expectativas; Provider verifica |
| **PactFlow** | Broker para CI/CD, matrix de compatibilidade |
| **Schemathesis** | Property-based testing contra OpenAPI spec |

### Testes E2E
| Princípio | Prática |
|---|---|
| **Poucos, críticos** | Apenas happy paths + 1 erro crítico por fluxo |
| **Dados isolados** | Seed determinístico por teste; cleanup automático |
| **Seletores estáveis** | `data-testid` / `data-cy` — nunca CSS/XPath frágeis |
| **Paralelização** | Playwright / Cypress parallel mode |
| **Flakiness zero** | Retry automático (2x); investigar se falha intermitente |

---

## 📝 Documentação Técnica — Padrões

### Princípios
| Princípio | Aplicação |
|---|---|
| **Docs as Code** | Markdown no repo, versionado, revisado em PR |
| **Living Documentation** | Atualizada no mesmo PR que muda código |
| **Audience-first** | Escreva para quem lê (dev, ops, business) |
| **Single Source of Truth** | Uma fonte por fato; links, não duplicação |
| **Exemplos executáveis** | Code snippets que compilam/testam |

### Estrutura Mínima por Projeto
```
docs/
├── README.md                    # Visão geral, quickstart, links
├── ARCHITECTURE.md              # Decisões arquiteturais (ADRs)
├── API.md                       # Referência da API (OpenAPI link)
├── DEPLOY.md                    # Deploy, rollback, infra
├── DEVELOPMENT.md               # Setup local, scripts, convenções
├── TESTING.md                   # Como rodar testes, estratégia
├── SECURITY.md                  # Threat model, secrets, compliance
├── TROUBLESHOOTING.md           # Problemas comuns + soluções
├── CHANGELOG.md                 # Keep a Changelog format
└── adr/                         # Architecture Decision Records
    ├── 001-use-postgresql.md
    └── 002-adopt-n8n-orchestrator.md
```

### README.md — Template Obrigatório
```markdown
# Nome do Projeto

> Descrição em 1 frase: o que faz, para quem, valor principal.

## 🚀 Quick Start
```bash
# Pré-requisitos
# Instalação
# Executar localmente
```

## 🏗️ Arquitetura
- Diagrama (Mermaid/PlantUML)
- Principais componentes
- Fluxos de dados críticos

## 🔧 Desenvolvimento
- Setup (Docker/DevContainer)
- Scripts úteis (`make test`, `make lint`, `make dev`)
- Convenções (commits, branches, code style)

## 🧪 Testes
```bash
make test        # Unit + Integration
make test:e2e    # E2E (requer infra)
make test:contract # Contract tests
```

## 🚀 Deploy
- Ambientes (dev/staging/prod)
- Pipeline CI/CD
- Rollback procedure

## 📚 Documentação Adicional
- [API Reference](API.md)
- [Architecture Decisions](adr/)
- [Security](SECURITY.md)

## 📄 Licença
MIT — [LICENSE](LICENSE)
```

### ADR — Architecture Decision Record
```markdown
# ADR-XXX: [Título da Decisão]

## Status
Proposto / Aceito / Rejeitado / Obsoleto / Substituído por ADR-YYY

## Contexto
[O que está acontecendo? Qual o problema? Dados, métricas, dores.]

## Decisão
[O que decidimos fazer? Específico e acionável.]

## Consequências
### Positivas
- [Benefício 1]
- [Benefício 2]

### Negativas / Trade-offs
- [Custo/Risco 1]
- [Trade-off 1]

## Alternativas Consideradas
| Opção | Prós | Contras | Por que rejeitada |
|---|---|---|---|
| A | ... | ... | ... |

## Critérios de Sucesso
- [Métrica 1: target, prazo]
- [Métrica 2: target, prazo]

## Owner / DRI
@username

## Referências
[Links relevantes]
```

---

## 🔖 Versionamento — SemVer 2.0.0 + Conventional Commits

### Semantic Versioning 2.0.0
| Tipo | Formato | Quando |
|---|---|---|
| **MAJOR** | `X.0.0` | Breaking changes in API/interface |
| **MINOR** | `X.Y.0` | Nova funcionalidade backward-compatible |
| **PATCH** | `X.Y.Z` | Bug fix backward-compatible |
| **Pre-release** | `X.Y.Z-alpha.1`, `beta.1`, `rc.1` | Pré-lançamento |
| **Build metadata** | `X.Y.Z+build.123` | Metadados de build (não afeta precedência) |

### Conventional Commits 1.0.0
```
<type>[scope opcional]: <descrição curta>

[body opcional]

[footer(s) opcional]
```

| Type | Significado | Version Bump |
|---|---|---|
| `feat` | Nova funcionalidade | MINOR |
| `fix` | Correção de bug | PATCH |
| `docs` | Documentação apenas | — |
| `style` | Formatação, sem mudança lógica | — |
| `refactor` | Refatoração sem mudança comportamento | — |
| `perf` | Melhoria performance | PATCH |
| `test` | Adição/ajuste de testes | — |
| `build` | Build system, deps | — |
| `ci` | CI/CD configs | — |
| `chore` | Manutenção, chores | — |
| `revert` | Reverte commit anterior | — |

### Exemplos
```
feat(api): adiciona endpoint de cancelamento de pedido

- Implementa POST /orders/{id}/cancel
- Adiciona validação de status elegível
- Inclui testes de integração

Closes #123
```

```
fix(db): corrige deadlock em transferência concorrente

- Altera ordem de locks (sempre menor ID primeiro)
- Adiciona NOWAIT para falha rápida
- Adiciona teste de concorrência

Fixes #456
```

```
feat(api)!: remove endpoint deprecated /v1/users

BREAKING CHANGE: Endpoint /v1/users removido.
Use /v2/users com novo schema de resposta.
Migração documentada em docs/migration-v2.md.
```

### Versionamento de API (OpenAPI)
| Estratégia | Exemplo | Uso |
|---|---|---|
| **URL Path** | `/api/v1/orders` | Major versions (padrão recomendado) |
| **Header Accept** | `Accept: application/vnd.api.v1+json` | Negociação de conteúdo |
| **Query Param** | `?version=1` | Legado, simplicidade |

---

## 🔧 Qualidade de Código — Padrões e Ferramentas

### Code Style (Por Linguagem)
| Linguagem | Linter | Formatter | Config |
|---|---|---|---|
| **TypeScript/JS** | ESLint (airbnb-typescript) | Prettier | `eslint.config.js`, `prettier.config.js` |
| **Python** | Ruff (substitui flake8/black/isort) | Ruff | `pyproject.toml` |
| **Go** | golangci-lint | gofmt/goimports | `.golangci.yml` |
| **Rust** | Clippy | rustfmt | `rustfmt.toml`, `clippy.toml` |
| **Java** | SpotBugs + Checkstyle | google-java-format | `checkstyle.xml` |
| **PHP** | PHPStan (level 9) + PHP_CodeSniffer | PHP-CS-Fixer | `phpstan.neon`, `.php-cs-fixer.php` |

### Git Hooks (Husky / Lefthook)
```yaml
# lefthook.yml
pre-commit:
  commands:
    lint:
      glob: "*.{ts,tsx,js,jsx}"
      run: pnpm lint-staged
    format:
      glob: "*.{ts,tsx,js,jsx,json,md,yml,yaml}"
      run: prettier --write {staged_files}
    typecheck:
      glob: "*.{ts,tsx}"
      run: pnpm tsc --noEmit
    test:
      glob: "*.{test,spec}.{ts,tsx}"
      run: pnpm test --passWithNoTests {staged_files}

pre-push:
  commands:
    test-all:
      run: pnpm test --coverage
    build:
      run: pnpm build
```

### Code Review — Checklist
| Categoria | Verificação |
|---|---|
| **Corretude** | Lógica atende requisito? Edge cases cobertos? |
| **Segurança** | Validação entrada, SQL injection, XSS, secrets, authZ |
| **Performance** | N+1 queries, loops desnecessários, memory leaks |
| **Testes** | Unit + Integration + E2E (se crítico); coverage ≥ 80% |
| **Documentação** | README, ADR, comments em código complexo, OpenAPI |
| **Observabilidade** | Logs estruturados, métricas, traces, correlation ID |
| **Segurança** | Dependencies audit (`npm audit`, `cargo audit`, `pip-audit`) |
| **DX** | Nomes claros, erros informativos, DX para próximo dev |

---

## 📦 Dependency Management

### Políticas
| Política | Regra |
|---|---|
| **Lockfile obrigatório** | `package-lock.json`, `Cargo.lock`, `go.sum`, `poetry.lock`, `composer.lock` |
| **Atualizações** | `dependabot` / `renovate` automático; PRs semanais |
| **Vulnerabilidades** | `npm audit` / `cargo audit` / `pip-audit` / `govulncheck` no CI; block critical/high |
| **Licenças** | `license-checker` / `cargo deny` / `pip-licenses` — block GPL/AGPL se proprietário |
| **Tamanho** | Bundle analysis (`webpack-bundle-analyzer`, `cargo bloat`) — alert se > threshold |

---

## 📊 Métricas de Qualidade (Quality Gates)

| Métrica | Target | Ferramenta |
|---|---|---|
| **Code Coverage** | ≥ 80% (linhas); ≥ 90% (branches críticos) | Coverage tools |
| **Cyclomatic Complexity** | ≤ 10 por função; ≤ 20 por arquivo | SonarQube, CodeClimate |
| **Cognitive Complexity** | ≤ 15 por função | SonarQube |
| **Duplicated Lines** | < 3% | SonarQube |
| **Technical Debt Ratio** | < 5% | SonarQube |
| **Security Hotspots** | 0 critical/high | SonarQube, Snyk, Semgrep |
| **Dependency Vulnerabilities** | 0 critical/high | Dependabot, Renovate, Snyk |
| **License Compliance** | 0 non-permissive | FOSSA, license-checker |
| **Build Time** | < 10 min (CI) | CI metrics |
| **Deploy Frequency** | ≥ 1/dia (main) | DORA metrics |
| **Lead Time for Changes** | < 1 dia | DORA metrics |
| **MTTR** | < 30 min | DORA metrics |
| **Change Failure Rate** | < 5% | DORA metrics |

---

## 📚 Referências

- **Semantic Versioning 2.0.0** — semver.org
- **Conventional Commits 1.0.0** — conventionalcommits.org
- **Keep a Changelog** — keepachangelog.com
- **Testing Pyramid** — Martin Fowler / Mike Cohn
- **Contract Testing** — Pact.io
- **Clean Code** — Robert C. Martin
- **Effective Testing** — Maurício Aniche
- **Building Evolutionary Architectures** — Ford, Parsons, Kua
- **TiagoPGR skills-ia** — QA, Code Review, TDD, Security Audit skills