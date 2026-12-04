<a id="issue-reporting"></a>

# Reportando issues

Aprenda a reportar bugs e pedir funcionalidades para o Apache Superset de forma efetiva.

> **Nota da tradução:** os modelos abaixo foram mantidos em inglês de propósito — issues e PRs no repositório `apache/superset` devem ser escritos em inglês.

<a id="before-opening-an-issue"></a>

## Antes de abrir uma issue

<a id="pre-issue-checklist"></a>

### Checklist prévio

1. **Pesquise issues existentes**

   ```
   Search: https://github.com/apache/superset/issues
   - Use keywords from your error message
   - Check both open and closed issues
   - Look for similar problems
   ```

2. **Consulte a documentação**
   - [Documentação do usuário](https://superset.apache.org/docs/intro)
   - [FAQ](https://superset.apache.org/docs/frequently-asked-questions)
   - [Guia de configuração](https://superset.apache.org/docs/configuration/configuring-superset)

3. **Verifique a versão**

   ```bash
   # Check Superset version
   superset version

   # Try latest version
   pip install --upgrade apache-superset
   ```

4. **Reproduza de forma consistente**
   - Você consegue reproduzir o problema?
   - Acontece toda vez?
   - Que ações específicas o disparam?

<a id="bug-reports"></a>

## Relatos de bug

<a id="bug-report-template"></a>

### Modelo de relato de bug

```markdown
### Bug Description

A clear and concise description of the bug.

### How to Reproduce

1. Go to '...'
2. Click on '...'
3. Scroll down to '...'
4. See error

### Expected Behavior

What you expected to happen.

### Actual Behavior

What actually happened. Include error messages.

### Screenshots/Videos

If applicable, add screenshots or recordings.

### Environment

- Superset version: [e.g., 3.0.0]
- Python version: [e.g., 3.11.7]
- Node version: [e.g., 18.17.0]
- Database: [e.g., PostgreSQL 14]
- Browser: [e.g., Chrome 120]
- OS: [e.g., Ubuntu 22.04]

### Additional Context

- Using Docker: Yes/No
- Configuration overrides:
- Feature flags enabled:
- Authentication method:
```

<a id="what-makes-a-good-bug-report"></a>

### O que faz um bom relato de bug

<a id="-good-example"></a>

#### ✅ Bom exemplo

```markdown
### Bug Description

When filtering a dashboard with a date range filter, charts using
SQL Lab datasets don't update, while charts using regular datasets do.

### How to Reproduce

1. Create a dashboard with 2 charts:
   - Chart A: Uses a SQL Lab virtual dataset
   - Chart B: Uses a regular table dataset
2. Add a date range filter (last 30 days)
3. Apply the filter
4. Chart B updates, Chart A shows no change

### Expected Behavior

Both charts should filter to show last 30 days of data.

### Actual Behavior

Only Chart B updates. Chart A still shows all data.
No error messages in browser console or server logs.

### Screenshots

[Dashboard before filter]: attachment1.png
[Dashboard after filter]: attachment2.png
[Network tab showing requests]: attachment3.png

### Environment

- Superset version: 3.0.0
- Python version: 3.11.16
- Database: PostgreSQL 14.9
- Browser: Chrome 120.0.6099.71
- OS: macOS 14.2
```

<a id="-poor-example"></a>

#### ❌ Exemplo ruim

```markdown
Dashboard filters don't work. Please fix.
```

<a id="required-information"></a>

### Informações necessárias

<a id="error-messages"></a>

#### Mensagens de erro

```python
# Include full error traceback
Traceback (most recent call last):
  File "...", line X, in function
    error details
SupersetException: Detailed error message
```

#### Logs

```bash
# Backend logs
docker logs superset_app 2>&1 | tail -100

# Or from development
tail -f ~/.superset/superset.log
```

<a id="browser-console"></a>

#### Console do navegador

```javascript
// Include JavaScript errors
// Chrome: F12 → Console tab
// Include network errors
// Chrome: F12 → Network tab
```

<a id="configuration"></a>

#### Configuração

```python
# Relevant config from superset_config.py
FEATURE_FLAGS = {
    "ENABLE_TEMPLATE_PROCESSING": True,
    # ... other flags
}
```

<a id="feature-requests"></a>

## Pedidos de funcionalidade

<a id="feature-request-template"></a>

### Modelo de pedido de funcionalidade

```markdown
### Is your feature request related to a problem?

A clear description of the problem you're trying to solve.

### Describe the solution you'd like

A clear description of what you want to happen.

### Describe alternatives you've considered

Other solutions or features you've considered.

### Additional context

Any other context, mockups, or examples.

### Are you willing to contribute?

- [ ] Yes, I can implement this feature
- [ ] Yes, I can help test
- [ ] No, but I can provide feedback
```

<a id="good-feature-requests-include"></a>

### Bons pedidos de funcionalidade incluem

1. **Caso de uso claro**

   ```markdown
   As a [type of user], I want [feature] so that [benefit].

   Example:
   As a data analyst, I want to schedule dashboard screenshots
   so that I can automatically send reports to stakeholders.
   ```

2. **Mockups/designs**
   - Mockups de UI
   - Diagramas de fluxo
   - Especificações de API

3. **Análise de impacto**
   - Quem se beneficia?
   - Quantos usuários são afetados?
   - Implicações de desempenho?

<a id="security-issues"></a>

## Questões de segurança

<a id="-important-security-vulnerabilities"></a>

### 🔴 IMPORTANTE: vulnerabilidades de segurança

**NÃO** crie issues públicas para vulnerabilidades de segurança!

Em vez disso:

1. E-mail: security@apache.org
2. Assunto: `[Superset] Security Vulnerability`
3. Inclua:
   - Descrição da vulnerabilidade
   - Passos para reproduzir
   - Impacto potencial
   - Correção sugerida (se houver)

<a id="security-issue-template"></a>

### Modelo para questão de segurança

```markdown
Send to: security@apache.org

### Vulnerability Description

[Describe the security issue]

### Type

- [ ] SQL Injection
- [ ] XSS
- [ ] CSRF
- [ ] Authentication Bypass
- [ ] Information Disclosure
- [ ] Other: [specify]

### Affected Versions

[List affected versions]

### Steps to Reproduce

[Detailed steps - be specific]

### Impact

[What can an attacker do?]

### Suggested Fix

[If you have suggestions]
```

<a id="issue-labels"></a>

## Rótulos de issue

<a id="priority-labels"></a>

### Rótulos de prioridade

- `P0`: crítico — sistema inutilizável
- `P1`: alto — funcionalidade importante quebrada
- `P2`: médio — importante, mas há contorno
- `P3`: baixo — desejável

<a id="type-labels"></a>

### Rótulos de tipo

- `bug`: algo não está funcionando
- `feature`: pedido de nova funcionalidade
- `enhancement`: melhoria em funcionalidade existente
- `documentation`: melhorias na documentação
- `question`: dúvida de uso

<a id="component-labels"></a>

### Rótulos de componente

- `dashboard`: funcionalidades de dashboard
- `sqllab`: SQL Lab
- `explore`: construtor de gráficos
- `visualization`: tipos de gráfico
- `api`: API REST
- `security`: relacionado a segurança

<a id="status-labels"></a>

### Rótulos de status

- `needs-triage`: aguardando revisão
- `confirmed`: bug confirmado
- `in-progress`: em andamento
- `blocked`: bloqueado por dependência
- `stale`: sem atividade há mais de 30 dias

<a id="issue-lifecycle"></a>

## Ciclo de vida da issue

<a id="1-creation"></a>

### 1. Criação

- O usuário cria a issue com o modelo
- Recebe automaticamente o rótulo `needs-triage`

<a id="2-triage"></a>

### 2. Triagem

- Um mantenedor revisa em até 7 dias
- Rótulos aplicados (prioridade, tipo, componente)
- Perguntas feitas, se necessário

<a id="3-confirmation"></a>

### 3. Confirmação

- Bug reproduzido ou funcionalidade discutida
- Rótulo muda para `confirmed`
- Atribuída a um milestone, se aplicável

<a id="4-development"></a>

### 4. Desenvolvimento

- Um contribuidor assume a issue
- Rótulo muda para `in-progress`
- PR vinculado à issue

<a id="5-resolution"></a>

### 5. Resolução

- PR mergeado
- Issue fechada automaticamente
- Ou fechada manualmente com explicação

<a id="following-up"></a>

## Acompanhamento

<a id="if-no-response"></a>

### Se não houver resposta

Depois de 7 dias sem resposta:

```markdown
@apache/superset-committers This issue hasn't been triaged yet.
Could someone please take a look?
```

<a id="providing-updates"></a>

### Fornecendo atualizações

```markdown
Update: I found that this only happens when [condition].
Here's additional debugging information: [details]
```

<a id="issue-staleness"></a>

### Issues paradas (stale)

- Um bot marca como stale após 30 dias de inatividade
- Fecha após mais 7 dias sem atividade
- Para manter aberta: comente com atualizações

<a id="tips-for-success"></a>

## Dicas para ter sucesso

<a id="dos"></a>

### Faça

- ✅ Pesquise antes de criar
- ✅ Use os modelos
- ✅ Forneça informações completas
- ✅ Inclua capturas de tela/vídeos
- ✅ Responda às perguntas
- ✅ Teste com a versão mais recente
- ✅ Uma issue por relato

<a id="donts"></a>

### Não faça

- ❌ Comentários "+1" ou "eu também" (use reações)
- ❌ Vários problemas em um relato
- ❌ Descrições vagas
- ❌ Capturas de tela de texto (copie e cole)
- ❌ Dados privados/sensíveis nos relatos
- ❌ Exigir correções imediatas

<a id="useful-commands"></a>

## Comandos úteis

<a id="gathering-system-info"></a>

### Coletando informações do sistema

```bash
# Full environment info
python -c "
import sys
import superset
import sqlalchemy
import pandas
import numpy

print(f'Python: {sys.version}')
print(f'Superset: {superset.__version__}')
print(f'SQLAlchemy: {sqlalchemy.__version__}')
print(f'Pandas: {pandas.__version__}')
print(f'NumPy: {numpy.__version__}')
"

# Database versions
superset shell
>>> from superset import db
>>> print(db.engine.dialect.server_version_info)
```

<a id="creating-minimal-reproductions"></a>

### Criando reproduções mínimas

```python
# Create test script
# minimal_repro.py
from superset import create_app

app = create_app()
with app.app_context():
    # Your reproduction code here
    pass
```

<a id="getting-help"></a>

## Obtendo ajuda

<a id="before-creating-an-issue"></a>

### Antes de criar uma issue

1. **Slack**: pergunte em #troubleshooting
2. **GitHub Discussions**: pesquise/pergunte
3. **Stack Overflow**: tag `apache-superset`
4. **Lista de e-mails**: user@superset.apache.org

<a id="issue-not-a-bug"></a>

### Não é um bug?

Considere:

- **Pedido de funcionalidade**: use o modelo de pedido de funcionalidade
- **Dúvida**: use o GitHub Discussions
- **Ajuda com configuração**: pergunte no Slack
- **Ajuda com desenvolvimento**: veja o [Guia de contribuição](./overview.md)

Próximo: [Entendendo o processo de release](./release-process.md)
