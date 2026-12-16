# Pesquisa e fontes / Research and sources

| Fonte | Ferramenta | Observações |
|---|---|---|
| **Skills existentes (ecossistema)** | `find-skills` (`vercel-labs/skills`) | **Obrigatório** — busque skills por palavra-chave/categoria antes de pesquisar na web; inspire-se em gatilhos, estrutura e padrões. |
| Site / documentação online | `website-for-markdown` | Respeite robots.txt; nunca contorne CAPTCHA/anti-bot. |
| PDF, DOCX, XLSX, PPTX, EPUB | `docs-for-markdown` | Verifique tabelas e ordem de leitura. |
| Vídeo | `video-to-md` | Use capítulos/transcrição. |
| Repositório | leitura direta/clone | Priorize README, docs/, exemplos. |
| Web aberta | busca web | Docs oficiais primeiro; peça aprovação das fontes. |

## Pipeline
1. **Buscar skills relacionadas** → `knowledge/skills-relacionadas.md` (skill `find-skills`).
2. Coletar documentos/sites → `knowledge/raw/`.
3. Limpar (remover navegação, rodapés, duplicatas).
4. Sintetizar por tópico → `knowledge/<topico>.md`.
5. Registrar `sources.md` (URL, data, versão, licença).
6. Decidir destino: essencial → `SKILL.md`; volumoso → `references/`.

Peça sempre ao usuário: "Quais documentos e sites devo estudar?"  
**Antes de buscar na web, sempre rode `find-skills` com palavras-chave do domínio.**
