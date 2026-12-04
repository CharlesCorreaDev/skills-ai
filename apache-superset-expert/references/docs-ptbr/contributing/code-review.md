<a id="code-review-process"></a>

# Processo de code review

Entenda como funcionam as revisões de código no Apache Superset e como participar de forma efetiva.

<a id="overview"></a>

## Visão geral

O code review é parte crítica da manutenção da qualidade do código e do compartilhamento de conhecimento na equipe. Toda mudança no Superset passa por revisão de pares antes do merge.

<a id="for-authors"></a>

## Para autores

<a id="preparing-for-review"></a>

### Preparando-se para a revisão

<a id="before-requesting-review"></a>

#### Antes de pedir revisão

- [ ] Revise suas próprias mudanças
- [ ] Garanta que o CI passa
- [ ] Adicione testes abrangentes
- [ ] Atualize a documentação
- [ ] Preencha o modelo de PR por completo
- [ ] Adicione capturas de tela para mudanças de UI

<a id="self-review-checklist"></a>

#### Checklist de autorrevisão

```bash
# View your changes
git diff upstream/master

# Check for common issues:
# - Commented out code
# - Debug statements (console.log, print)
# - TODO comments that should be addressed
# - Hardcoded values that should be configurable
# - Missing error handling
# - Performance implications
```

<a id="requesting-review"></a>

### Pedindo revisão

<a id="auto-assignment"></a>

#### Atribuição automática

O GitHub solicita revisões automaticamente com base no arquivo CODEOWNERS.

<a id="manual-assignment"></a>

#### Atribuição manual

Para expertise específica, peça revisores adicionais:

- Mudanças de frontend: marque especialistas em frontend
- Mudanças de backend: marque especialistas em backend
- Mudanças de segurança: marque a equipe de segurança
- Mudanças de banco de dados: marque especialistas em banco

<a id="review-request-message"></a>

#### Mensagem de pedido de revisão

```markdown
@reviewer This PR implements [feature]. Could you please review:

1. The approach taken in [file]
2. Performance implications of [change]
3. Security considerations for [feature]

Thanks!
```

<a id="responding-to-feedback"></a>

### Respondendo ao feedback

<a id="best-practices"></a>

#### Boas práticas

- **Seja receptivo**: revisões melhoram a qualidade do código
- **Faça perguntas**: peça esclarecimento se o feedback não estiver claro
- **Explique decisões**: compartilhe o contexto das suas escolhas
- **Atualize rapidamente**: trate o feedback em tempo hábil

<a id="comment-responses"></a>

#### Respostas a comentários

```markdown
# Acknowledging

"Good catch! Fixed in [commit hash]"

# Explaining

"I chose this approach because [reason]. Would you prefer [alternative]?"

# Questioning

"Could you elaborate on [concern]? I'm not sure I understand the issue."

# Disagreeing respectfully

"I see your point, but I think [current approach] because [reason]. What do you think?"
```

<a id="for-reviewers"></a>

## Para revisores

<a id="review-responsibilities"></a>

### Responsabilidades na revisão

<a id="what-to-review"></a>

#### O que revisar

1. **Corretude**: o código faz o que diz fazer?
2. **Design**: a abordagem é adequada?
3. **Clareza**: o código é legível e fácil de manter?
4. **Testes**: os testes são abrangentes?
5. **Desempenho**: há preocupações de desempenho?
6. **Segurança**: há problemas de segurança?
7. **Documentação**: está bem documentado?

<a id="review-checklist"></a>

### Checklist de revisão

<a id="functionality"></a>

#### Funcionalidade

- [ ] A funcionalidade funciona como descrito
- [ ] Casos de borda são tratados
- [ ] O tratamento de erros é adequado
- [ ] A retrocompatibilidade é mantida

<a id="code-quality"></a>

#### Qualidade de código

- [ ] Segue as convenções do projeto
- [ ] Sem duplicação de código
- [ ] Nomes de variáveis/funções claros
- [ ] Níveis de abstração adequados
- [ ] Princípios SOLID seguidos

<a id="testing"></a>

#### Testes

- [ ] Testes unitários para a lógica de negócio
- [ ] Testes de integração para APIs
- [ ] Testes E2E para fluxos críticos
- [ ] Testes fáceis de manter
- [ ] Boa cobertura de testes

<a id="security"></a>

#### Segurança

- [ ] Validação de entrada
- [ ] Prevenção de SQL injection
- [ ] Prevenção de XSS
- [ ] Proteção contra CSRF
- [ ] Verificações de autenticação/autorização
- [ ] Nenhum dado sensível em logs

<a id="performance"></a>

#### Desempenho

- [ ] Consultas ao banco otimizadas
- [ ] Sem consultas N+1
- [ ] Cache adequado
- [ ] Impacto no tamanho do bundle de frontend
- [ ] Considerações de uso de memória

<a id="providing-feedback"></a>

### Dando feedback

<a id="effective-comments"></a>

#### Comentários efetivos

```python
# ✅ Good: Specific and actionable
"This query could cause N+1 problems. Consider using
`select_related('user')` to fetch users in a single query."

# ❌ Bad: Vague
"This doesn't look right."
```

```typescript
// ✅ Good: Suggests improvement
"Consider using useMemo here to prevent unnecessary
re-renders when dependencies haven't changed."

// ❌ Bad: Just criticism
"This is inefficient."
```

<a id="comment-types"></a>

#### Tipos de comentário

**Use os tipos de comentário do GitHub:**

- **Comment**: feedback geral ou perguntas
- **Approve**: as mudanças estão boas
- **Request Changes**: precisa ser tratado antes do merge

**Convenções de prefixo:**

- `nit:` problema menor (não bloqueante)
- `suggestion:` melhoria recomendada
- `question:` pedido de esclarecimento
- `blocker:` precisa ser corrigido
- `praise:` destaque de um bom trabalho

<a id="examples"></a>

#### Exemplos

```markdown
nit: Consider renaming `getData` to `fetchUserData` for clarity

suggestion: This could be simplified using Array.reduce()

question: Is this intentionally not handling the error case?

blocker: This SQL is vulnerable to injection. Please use parameterized queries.

praise: Excellent test coverage! 👍
```

<a id="review-process"></a>

## Processo de revisão

<a id="timeline"></a>

### Prazos

<a id="expected-response-times"></a>

#### Tempos de resposta esperados

- **Revisão inicial**: em até 2–3 dias úteis
- **Revisão de acompanhamento**: em até 1–2 dias úteis
- **Correções críticas**: o quanto antes (marque no Slack)

<a id="escalation"></a>

#### Escalonamento

Se não houver resposta após 3 dias:

1. Chame o revisor nos comentários do PR
2. Pergunte no canal #development do Slack
3. Marque @apache/superset-committers

<a id="approval-requirements"></a>

### Requisitos de aprovação

<a id="minimum-requirements"></a>

#### Requisitos mínimos

- **1 aprovação** de um committer para mudanças menores
- **2 aprovações** para funcionalidades significativas
- **3 aprovações** para mudanças incompatíveis (breaking changes)

<a id="special-cases"></a>

#### Casos especiais

- **Mudanças de segurança**: exigem revisão da equipe de segurança
- **Mudanças de API**: exigem revisão da equipe de API
- **Migrações de banco**: exigem revisão de especialista em banco
- **Mudanças de UI/UX**: exigem revisão de design

<a id="merge-process"></a>

### Processo de merge

<a id="who-can-merge"></a>

#### Quem pode fazer merge

- Committers com acesso de escrita
- Depois de cumpridos todos os requisitos
- O CI precisa passar

<a id="merge-methods"></a>

#### Métodos de merge

- **Squash and merge**: padrão para PRs de funcionalidade
- **Rebase and merge**: para um histórico limpo
- **Create merge commit**: raramente usado

<a id="merge-checklist"></a>

#### Checklist de merge

- [ ] Todo o CI verde
- [ ] Aprovações necessárias obtidas
- [ ] Nenhuma conversa não resolvida
- [ ] Título do PR segue as convenções
- [ ] Milestone definido (se aplicável)

<a id="review-etiquette"></a>

## Etiqueta de revisão

<a id="dos"></a>

### Faça

- ✅ Seja gentil e construtivo
- ✅ Reconheça o tempo e o esforço
- ✅ Dê exemplos específicos
- ✅ Sugira soluções
- ✅ Elogie o bom trabalho
- ✅ Considere diferenças culturais
- ✅ Foque no código, não na pessoa

<a id="donts"></a>

### Não faça

- ❌ Usar linguagem dura ou desdenhosa
- ❌ Discutir infinitamente preferências menores (bikeshedding)
- ❌ Revisar cansado ou frustrado
- ❌ Fazer ataques pessoais
- ❌ Ignorar a descrição do PR
- ❌ Exigir perfeição

<a id="becoming-a-reviewer"></a>

## Tornando-se revisor

<a id="path-to-reviewer"></a>

### Caminho até revisor

1. **Contribua regularmente**: envie PRs de qualidade
2. **Participe das discussões**: compartilhe conhecimento
3. **Revise o código dos outros**: comece com comentários
4. **Desenvolva expertise**: foque em áreas específicas
5. **Seja indicado**: por committers existentes

<a id="reviewer-expectations"></a>

### Expectativas para revisores

- Revisar PRs na sua área de expertise
- Responder em tempo razoável
- Orientar novos contribuidores
- Manter padrões elevados
- Manter-se atualizado com boas práticas

<a id="advanced-topics"></a>

## Tópicos avançados

<a id="reviewing-large-prs"></a>

### Revisando PRs grandes

<a id="strategy"></a>

#### Estratégia

1. **Peça a divisão**: solicite que seja quebrado em PRs menores
2. **Revise em fases**:
   - Arquitetura/abordagem primeiro
   - Detalhes de implementação depois
   - Testes e documentação por último
3. **Use revisões em rascunho**: salve os comentários e envie todos juntos

<a id="cross-team-reviews"></a>

### Revisões entre equipes

<a id="when-needed"></a>

#### Quando são necessárias

- Mudanças que afetam várias equipes
- Componentes/bibliotecas compartilhados
- Mudanças em contratos de API
- Mudanças de schema do banco

<a id="performance-reviews"></a>

### Revisões de desempenho

<a id="tools"></a>

#### Ferramentas

```python
# Backend performance
import cProfile
import pstats

# Profile the code
cProfile.run('function_to_profile()', 'stats.prof')
stats = pstats.Stats('stats.prof')
stats.sort_stats('cumulative').print_stats(10)
```

```typescript
// Frontend performance
// Use React DevTools Profiler
// Chrome DevTools Performance tab
// Lighthouse audits
```

<a id="resources"></a>

## Recursos

<a id="internal"></a>

### Internos

- [Diretrizes de código](../guidelines/design-guidelines.md)
- [Guia de testes](../testing/overview.md)
- [Arquitetura de extensões](../extensions/architecture.md)

<a id="external"></a>

### Externos

- [Guia de code review do Google](https://google.github.io/eng-practices/review/)
- [Boas práticas de code review](https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/)
- [The Art of Readable Code](https://www.oreilly.com/library/view/the-art-of/9781449318482/)

Próximo: [Reportando issues de forma efetiva](./issue-reporting.md)
