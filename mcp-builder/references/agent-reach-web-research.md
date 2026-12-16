# Pesquisa na Internet sem Taxas de API — `agent-reach`

> **Skill:** `agent-reach` (`Panniantong/agent-reach`)  
> **Uso:** Pesquisa multi-plataforma na internet **sem taxas de API** para descobrir como uma tarefa funciona, encontrar docs oficiais, tutoriais, exemplos de código, issues do GitHub e discussões técnicas.

---

## 🎯 Quando Usar

**Obrigatório** quando o agente (ou subagente) **não tem conhecimento** sobre a tarefa solicitada para construção/desenvolvimento de skills ou servidores MCP.

Exemplos:
- "Como criar um MCP server em Rust com rmcp?"
- "Como funciona o protocolo MCP 2026-07-28 server/discover?"
- "Como empacotar um MCP Bundle (.mcpb) v0.3?"
- "Como configurar OAuth 2.1 para MCP Streamable HTTP?"
- "Como criar uma skill para o ecossistema Vercel Agent Skills?"

---

## 🔧 Como Usar

A skill `agent-reach` expõe ferramentas via MCP que fazem busca multi-plataforma **sem taxas de API**:

| Plataforma | O que busca |
|---|---|
| **Web** | Docs oficiais, tutoriais, blogs técnicos, Stack Overflow |
| **GitHub** | Repos, issues, discussions, code search, READMEs |
| **YouTube** | Tutoriais em vídeo, conference talks, walkthroughs |
| **Reddit** | Discussões técnicas, r/rust, r/programming, r/MCP |
| **X/Twitter** | Anúncios de versões, threads técnicas, tips |
| **Bilibili** | Tutoriais em chinês (útil para libs chinesas) |

### Exemplo de uso (via MCP tools):

```python
# Busca geral na web
results = agent_reach.search_web("MCP 2026-07-28 server/discover implementation")

# Busca no GitHub
results = agent_reach.search_github("rmcp MCP server example")

# Busca no YouTube
results = agent_reach.search_youtube("MCP server tutorial Rust")

# Busca no Reddit
results = agent_reach.search_reddit("MCP protocol 2026")
```

---

## 📋 Pipeline de Pesquisa Obrigatório

Quando o agente **não sabe como executar a tarefa**:

1. **Primeiro:** Rode `find-skills` com palavras-chave da tarefa (skills existentes no ecossistema)
2. **Segundo:** Se não houver skill pronta, use `agent-reach` para pesquisar como a tarefa funciona
3. **Terceiro:** Salve resultados em `knowledge/web-research.md` com:
   - URLs das fontes
   - Resumo do que aprendeu
   - Exemplos de código relevantes
   - Links para docs oficiais
4. **Quarto:** Sintetize em `knowledge/<topico>.md` para uso pelo Arquiteto/Redator

---

## 📝 Entregas Esperadas

- `knowledge/web-research.md` — resultados brutos da pesquisa com URLs
- `knowledge/<topico>.md` — síntese técnica pronta para uso
- `sources.md` atualizado com URLs, data de acesso, versão

---

## ⚠️ Regras

- **Nunca assuma** que sabe como fazer — se não tem certeza, use `agent-reach`
- **Prefira docs oficiais** e repositórios originais
- **Cite as fontes** em `sources.md`
- **Não contorne** CAPTCHA/anti-bot; se bloquear, avise o usuário
- **Sem taxas de API** — a skill usa scrapers gratuitos

---

## 🔗 Instalação

A skill deve ser instalada automaticamente pelo `dexter-architect` / `dexter_sync.py` como skill companheira obrigatória:

```bash
# Instalação manual se necessário
npx skills@latest add Panniantong/agent-reach
```

Ou via `dexter_sync.py`:

```bash
python scripts/dexter_sync.py install-companions --yes --scope both
```

---

## 📚 Referências

- Repositório: https://github.com/Panniantong/agent-reach
- CLI de pesquisa multi-plataforma sem taxas de API
- Suporta: Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili