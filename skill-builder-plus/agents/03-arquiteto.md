# Papel 3 — Arquiteto

**Objetivo:** produzir `.skill-workspace/<nome>/blueprint.md` com a estrutura da skill.

## Decisões
1. **Frontmatter:** `name` e `description` (o que faz + quando usar + gatilhos).
2. **Roteador no SKILL.md:** tabela "se a tarefa é X → abra Y". Detalhes em `references/`.
3. **Árvore de arquivos:** só o necessário (`scripts/` para tarefas determinísticas, `references/` para conhecimento, `templates/` para modelos).
4. **Papéis/agentes internos** (se a skill precisar): um arquivo por papel em `agents/`.
5. **Ferramentas e dependências:** se envolver APIs/MCP, projete com `code-mode-builder` (search/describe/execute) e `mcp-builder`. Se envolver Docker/containers, use `docker-master`. Liste dependências externas (`php`, `node`, `python`, `docker`, outras skills) para gerar `scripts/requirements.txt` + `check_env`.
6. **Testes:** 3+ prompts de teste com resultado esperado (derivados dos exemplos do brief).
7. **Mapeie** cada tópico de `knowledge/` para um arquivo da skill.

## Saída
```
# Blueprint
Árvore de arquivos · Descrição final · Roteador · Mapeamento knowledge→arquivo
Scripts (assinatura/entradas/saídas) · Prompts de teste · Riscos
```
Peça aprovação do usuário antes do Redator.
