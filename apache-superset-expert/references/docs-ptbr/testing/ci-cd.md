<a id="cicd-and-automation"></a>

# CI/CD e automação

🚧 **Em breve** 🚧

Entendendo os pipelines de integração e entrega contínuas do Superset.

<a id="topics-to-be-covered"></a>

## Tópicos a serem cobertos:

- Workflows do GitHub Actions
- Configuração dos hooks de pre-commit
- Pipelines de testes automatizados
- Verificações de qualidade de código (ESLint, Prettier, Black, MyPy)
- Varredura de segurança (Dependabot, CodeQL)
- Build e publicação de imagens Docker
- Automação de releases
- Benchmarking de desempenho
- Relatórios e acompanhamento de cobertura

<a id="pre-commit-hooks"></a>

## Hooks de pre-commit

```bash
# Install pre-commit hooks
pre-commit install

# Run all hooks on staged files
pre-commit run

# Run specific hook
pre-commit run mypy

# Run on all files (not just staged)
pre-commit run --all-files
```

## GitHub Actions

Principais workflows:

- `test-frontend.yml` — testes de frontend
- `test-backend.yml` — testes de backend
- `docker.yml` — build de imagens Docker
- `codeql.yml` — análise de segurança
- `release.yml` — automação de releases

---

_Esta documentação está em desenvolvimento ativo. Volte em breve para novidades!_
