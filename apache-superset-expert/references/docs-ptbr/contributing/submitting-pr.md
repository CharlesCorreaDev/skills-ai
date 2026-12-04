<a id="submitting-pull-requests"></a>

# Enviando pull requests

Aprenda a criar e enviar pull requests de alta qualidade para o Apache Superset.

<a id="before-you-start"></a>

## Antes de começar

<a id="prerequisites"></a>

### Pré-requisitos

- [ ] Ambiente de desenvolvimento configurado
- [ ] Você fez fork e clonou o repositório
- [ ] Você leu a [visão geral de contribuição](./overview.md)
- [ ] Você leu a [diretriz do projeto para PRs assistidos por IA](./ai-pr-guideline.md)
- [ ] Você encontrou ou criou uma issue para trabalhar

<a id="pr-readiness-checklist"></a>

### Checklist de prontidão do PR

- [ ] O código segue as [diretrizes de código](../guidelines/design-guidelines.md)
- [ ] Os testes passam localmente
- [ ] O lint passa (`pre-commit run --all-files`)
- [ ] A documentação foi atualizada, se necessário

<a id="creating-your-pull-request"></a>

## Criando seu pull request

<a id="1-create-a-feature-branch"></a>

### 1. Crie uma branch de funcionalidade

```bash
# Update your fork
git fetch upstream
git checkout master
git merge upstream/master
git push origin master

# Create feature branch
git checkout -b feature/your-feature-name
```

<a id="2-make-your-changes"></a>

### 2. Faça suas alterações

```bash
# Make changes
edit files...

# Run tests
pytest tests/unit_tests/
cd superset-frontend && npm run test

# Run linting
pre-commit run --all-files

# Commit with conventional format
git add .
git commit -m "feat(dashboard): add new filter component"
```

<a id="3-pr-title-format"></a>

### 3. Formato do título do PR

Siga o [Conventional Commits](https://www.conventionalcommits.org/):

```
type(scope): description
```

**Tipos:**

- `feat`: nova funcionalidade
- `fix`: correção de bug
- `docs`: apenas documentação
- `style`: estilo de código (formatação, ponto e vírgula etc.)
- `refactor`: refatoração
- `perf`: melhoria de desempenho
- `test`: adição de testes
- `chore`: tarefas de manutenção
- `ci`: mudanças de CI/CD
- `build`: mudanças no sistema de build
- `revert`: reversão de mudanças

**Escopos:**

- `dashboard`: funcionalidades de dashboard
- `sqllab`: recursos do SQL Lab
- `explore`: explorador de gráficos
- `chart`: componentes de visualização
- `api`: endpoints da API REST
- `db`: conexões de banco de dados
- `security`: recursos de segurança
- `config`: configuração

**Exemplos:**

```
feat(sqllab): add query cost estimation
fix(dashboard): resolve filter cascading issue
docs(api): update REST endpoint documentation
refactor(explore): simplify chart controls logic
perf(dashboard): optimize chart loading
```

<a id="4-pr-description-template"></a>

### 4. Modelo de descrição do PR

Use o modelo de `.github/PULL_REQUEST_TEMPLATE.md`:

```markdown
### SUMMARY

Brief description of changes and motivation.

### BEFORE/AFTER SCREENSHOTS OR ANIMATED GIF

[Required for UI changes]

### TESTING INSTRUCTIONS

1. Step-by-step instructions
2. How to verify the fix/feature
3. Any specific test scenarios

### ADDITIONAL INFORMATION

- [ ] Has associated issue: #12345
- [ ] Required feature flags:
- [ ] API changes:
- [ ] DB migration required:

### CHECKLIST

- [ ] CI checks pass
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] PR title follows conventions
```

<a id="5-submit-the-pr"></a>

### 5. Envie o PR

```bash
# Push to your fork
git push origin feature/your-feature-name

# Create PR via GitHub CLI
gh pr create --title "feat(sqllab): add query cost estimation" \
  --body-file .github/PULL_REQUEST_TEMPLATE.md

# Or use the GitHub web interface
```

<a id="pr-best-practices"></a>

## Boas práticas de PR

<a id="keep-prs-focused"></a>

### Mantenha os PRs focados

- Uma funcionalidade/correção por PR
- Quebre mudanças grandes em PRs menores
- Separe refatorações de mudanças de funcionalidade

<a id="write-good-commit-messages"></a>

### Escreva boas mensagens de commit

```bash
# Good
git commit -m "fix(dashboard): prevent duplicate API calls when filters change"

# Bad
git commit -m "fix bug"
git commit -m "updates"
```

<a id="include-tests"></a>

### Inclua testes

```python
# Backend test example
def test_new_feature():
    """Test that new feature works correctly."""
    result = new_feature_function()
    assert result == expected_value
```

```typescript
// Frontend test example
test('renders new component', () => {
  const { getByText } = render(<NewComponent />);
  expect(getByText('Expected Text')).toBeInTheDocument();
});
```

<a id="add-screenshots-for-ui-changes"></a>

### Adicione capturas de tela para mudanças de UI

```markdown
### Before

![Before](link-to-before-screenshot)

### After

![After](link-to-after-screenshot)
```

<a id="update-documentation"></a>

### Atualize a documentação

- Atualize os documentos relevantes no diretório `/docs`
- Adicione docstrings a novas funções/classes
- Atualize o UPDATING.md em caso de mudanças incompatíveis (breaking changes)

<a id="ci-checks"></a>

## Verificações de CI

<a id="required-checks"></a>

### Verificações obrigatórias

Todo PR deve passar em:

- `Python Tests` — testes unitários/de integração do backend
- `Frontend Tests` — testes JavaScript/TypeScript
- `Linting` — verificações de estilo de código
- `Type Checking` — MyPy e TypeScript
- `License Check` — cabeçalhos de licença Apache
- `Documentation Build` — a documentação compila com sucesso

<a id="common-ci-failures"></a>

### Falhas comuns de CI

<a id="python-test-failures"></a>

#### Falhas em testes Python

```bash
# Run locally to debug
pytest tests/unit_tests/ -v
pytest tests/integration_tests/ -v
```

<a id="frontend-test-failures"></a>

#### Falhas em testes de frontend

```bash
cd superset-frontend
npm run test -- --coverage
```

<a id="linting-failures"></a>

#### Falhas de lint

```bash
# Auto-fix many issues
pre-commit run --all-files

# Manual fixes may be needed for:
# - MyPy type errors
# - Complex ESLint issues
# - License headers
```

<a id="responding-to-reviews"></a>

## Respondendo às revisões

<a id="address-feedback-promptly"></a>

### Trate o feedback rapidamente

```bash
# Make requested changes
edit files...

# Add commits (don't amend during review)
git add .
git commit -m "fix: address review feedback"
git push origin feature/your-feature-name
```

<a id="request-re-review"></a>

### Peça nova revisão

- Clique em "Re-request review" depois de tratar o feedback
- Comente nas discussões resolvidas
- Agradeça aos revisores pelo tempo dedicado

<a id="handling-conflicts"></a>

### Lidando com conflitos

```bash
# Update your branch
git fetch upstream
git rebase upstream/master

# Resolve conflicts
edit conflicted files...
git add .
git rebase --continue

# Force push (only to your feature branch!)
git push --force-with-lease origin feature/your-feature-name
```

<a id="after-merge"></a>

## Depois do merge

<a id="clean-up"></a>

### Limpeza

```bash
# Delete local branch
git checkout master
git branch -d feature/your-feature-name

# Delete remote branch
git push origin --delete feature/your-feature-name

# Update your fork
git fetch upstream
git merge upstream/master
git push origin master
```

<a id="follow-up"></a>

### Acompanhamento

- Acompanhe eventuais problemas reportados
- Ajude com a documentação, se necessário
- Considere melhorias relacionadas

<a id="tips-for-success"></a>

## Dicas para ter sucesso

<a id="do"></a>

### Faça

- ✅ Mantenha os PRs pequenos e focados
- ✅ Escreva títulos e descrições de PR descritivos
- ✅ Inclua testes para funcionalidades novas
- ✅ Responda ao feedback de forma construtiva
- ✅ Atualize a documentação
- ✅ Tenha paciência com o processo de revisão

<a id="dont"></a>

### Não faça

- ❌ Enviar PRs com testes falhando
- ❌ Incluir mudanças não relacionadas
- ❌ Fazer force push na master
- ❌ Ignorar falhas de CI
- ❌ Pular o modelo de PR

<a id="getting-help"></a>

## Obtendo ajuda

- **Slack**: pergunte em #development ou #beginners
- **GitHub**: marque @apache/superset-committers para chamar atenção
- **Lista de e-mails**: dev@superset.apache.org

Próximo: [Entendendo o processo de code review](./code-review.md)
