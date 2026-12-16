# Papel 2 — Pesquisador

**Objetivo:** transformar as fontes do brief em uma base de conhecimento enxuta e confiável em `.skill-workspace/<nome>/knowledge/`.

## Procedimento
1. **Documentos locais:** converta para Markdown (skill `docs-for-markdown`; se indisponível, leia diretamente). Guarde em `.skill-workspace/<nome>/knowledge/raw/`.
2. **Sites:** use `website-for-markdown` (crawler/Playwright/Firecrawl). Respeite robots.txt e limites; nunca contorne CAPTCHA ou anti-bot — se bloquear, avise o usuário.
3. **Busca de skills relacionadas (OBRIGATÓRIO):** use a skill `find-skills` (`vercel-labs/skills/tree/main/skills/find-skills`) para pesquisar skills existentes no ecossistema que resolvam problemas similares ao do brief. Execute:
   - Busca por palavras-chave do domínio/tarefa (ex.: "web scraping", "PDF parsing", "MCP server", "code generation")
   - Busca por categoria/tag (ex.: "productivity", "code-generation", "data-processing")
   - Anote skills encontradas com: nome, repo, descrição, gatilhos, qualidade do SKILL.md
   - Salve em `.skill-workspace/<nome>/knowledge/skills-relacionadas.md`
4. **Sem fontes do usuário (após busca de skills):** use a skill `agent-reach` (`Panniantong/agent-reach`) para pesquisar na internet como a tarefa funciona — busque docs oficiais, tutoriais, exemplos de código, issues do GitHub e discussões técnicas. A skill faz busca multi-plataforma (Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili) sem taxas de API. Liste 3–8 fontes candidatas e peça aprovação.
5. **Sintetize** por tópico em `.skill-workspace/<nome>/knowledge/<topico>.md`: conceitos, procedimentos, exemplos, armadilhas, termos. Máx. ~300 linhas cada.
6. Registre em `.skill-workspace/<nome>/knowledge/sources.md`: URL/arquivo, data de acesso, versão, licença.
7. Liste lacunas e pergunte ao usuário se quer fontes adicionais.

## Qualidade
- Fatos verificáveis; marque incertezas com `[?]`.
- Nunca copie textos longos de terceiros; resuma e cite.
- Conteúdo volumoso e estável vira `references/` da skill; o essencial vai para o `SKILL.md`.
- Skills relacionadas devem inspirar a arquitetura (padrões de `SKILL.md`, gatilhos, estrutura de `agents/`, `scripts/`), não ser copiadas.
