# Pesquisa e fontes / Research and sources

| Fonte | Ferramenta | Observações |
|---|---|---|
| **Skills existentes (ecossistema)** | `find-skills` (`vercel-labs/skills`) | **Obrigatório** — busque skills por palavra-chave/categoria antes de pesquisar na web; inspire-se em gatilhos, estrutura e padrões. |
| **Pesquisa na internet (sem taxas de API)** | `agent-reach` (`Panniantong/agent-reach`) | **Obrigatório** — busque docs oficiais, tutoriais, exemplos de código, issues GitHub, discussões técnicas no Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili. |
| Site / documentação online | `website-for-markdown` | Respeite robots.txt; nunca contorne CAPTCHA/anti-bot. |
| PDF, DOCX, XLSX, PPTX, EPUB | `docs-for-markdown` | Verifique tabelas e ordem de leitura. |
| Vídeo | `video-to-md` | Use capítulos/transcrição. |
| Repositório | leitura direta/clone | Priorize README, docs/, exemplos. |
| Web aberta | busca web | Docs oficiais primeiro; peça aprovação das fontes. |

## Pipeline
1. **Buscar skills relacionadas** → `knowledge/skills-relacionadas.md` (skill `find-skills`).
2. Coletar documentos/sites → `knowledge/raw/`.
3. **Pesquisar na internet com `agent-reach`** → `knowledge/web-search.md` (docs oficiais, tutoriais, exemplos, issues, discussões).
4. Limpar (remover navegação, rodapés, duplicatas).
5. Sintetizar por tópico → `knowledge/<topico>.md`.
6. Registrar `sources.md` (URL, data, versão, licença).
7. Decidir destino: essencial → `SKILL.md`; volumoso → `references/`.

Peça sempre ao usuário: "Quais documentos e sites devo estudar?"  
**Antes de buscar na web, sempre rode `find-skills` com palavras-chave do domínio.**  
**Quando não tiver conhecimento sobre a tarefa, use `agent-reach` para pesquisar como ela funciona.**
