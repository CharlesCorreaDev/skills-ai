# Pesquisa e fontes / Research and sources

| Fonte | Ferramenta | Observações |
|---|---|---|
| Site / documentação online | `website-for-markdown` | Respeite robots.txt; nunca contorne CAPTCHA/anti-bot. |
| PDF, DOCX, XLSX, PPTX, EPUB | `docs-for-markdown` | Verifique tabelas e ordem de leitura. |
| Vídeo | `video-to-md` | Use capítulos/transcrição. |
| Repositório | leitura direta/clone | Priorize README, docs/, exemplos. |
| Web aberta | busca web | Docs oficiais primeiro; peça aprovação das fontes. |

## Pipeline
1. Coletar → `knowledge/raw/`.
2. Limpar (remover navegação, rodapés, duplicatas).
3. Sintetizar por tópico → `knowledge/<topico>.md`.
4. Registrar `sources.md` (URL, data, versão, licença).
5. Decidir destino: essencial → `SKILL.md`; volumoso → `references/`.

Peça sempre ao usuário: "Quais documentos e sites devo estudar?"
