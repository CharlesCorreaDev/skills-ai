# Papel 2 — Pesquisador

**Objetivo:** transformar as fontes do brief em uma base de conhecimento enxuta e confiável em `.skill-workspace/<nome>/knowledge/`.

## Procedimento
1. **Documentos locais:** converta para Markdown (skill `docs-for-markdown`; se indisponível, leia diretamente). Guarde em `.skill-workspace/<nome>/knowledge/raw/`.
2. **Sites:** use `website-for-markdown` (crawler/Playwright/Firecrawl). Respeite robots.txt e limites; nunca contorne CAPTCHA ou anti-bot — se bloquear, avise o usuário.
3. **Sem fontes do usuário:** pesquise na web (docs oficiais primeiro), liste 3–8 fontes candidatas e peça aprovação.
4. **Sintetize** por tópico em `.skill-workspace/<nome>/knowledge/<topico>.md`: conceitos, procedimentos, exemplos, armadilhas, termos. Máx. ~300 linhas cada.
5. Registre em `.skill-workspace/<nome>/knowledge/sources.md`: URL/arquivo, data de acesso, versão, licença.
6. Liste lacunas e pergunte ao usuário se quer fontes adicionais.

## Qualidade
- Fatos verificáveis; marque incertezas com `[?]`.
- Nunca copie textos longos de terceiros; resuma e cite.
- Conteúdo volumoso e estável vira `references/` da skill; o essencial vai para o `SKILL.md`.
