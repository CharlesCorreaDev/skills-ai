# Ingestão web, Archify e inspeção de repositórios (Sofia)
Para estudar repositórios de terceiros sem clonar (somente leitura; **repos privados/sensíveis não devem ser enviados a serviços terceiros sem autorização do usuário**). Substitua `{{owner}}`/`{{repo}}`.

| Ferramenta | Template | Exemplo | Finalidade |
|---|---|---|---|
| Archify | https://github.com/tt-a1i/archify · archify.si | — | Diagramas arquiteturais interativos, árvores e explainers em HTML autônomo |
| Gitingest | `https://gitingest.com/{{owner}}/{{repo}}` | `https://gitingest.com/ReceitaFederal/calculadora-rtc-regime-regular` | Repo inteiro em texto otimizado para LLM |
| GitDiagram | `https://gitdiagram.com/{{owner}}/{{repo}}` | `https://gitdiagram.com/ReceitaFederal/calculadora-rtc-simples-nacional` | Diagrama visual interativo |
| Repomix | `https://repomix.com/?repo={{owner}}/{{repo}}` | `https://repomix.com/?repo=ReceitaFederal/calculadora-rtc-gerador-danfse` | Empacotamento semântico de código |
| Uithub | `https://uithub.com/{{owner}}/{{repo}}?maxTokens=500000` | `https://uithub.com/ReceitaFederal/calculadora-rtc-regime-regular?maxTokens=500000` | Ingestão com orçamento de tokens |
| DeepWiki | `https://deepwiki.com/{{owner}}/{{repo}}` | `https://deepwiki.com/ReceitaFederal/calculadora-rtc-gerador-danfse` | Documentação gerada por IA |
| Star History | `https://www.star-history.com/?type=date&repos={{owner}}/{{repo}}` | `https://www.star-history.com/?type=date&repos=ReceitaFederal/calculadora-rtc-regime-regular` | Linha do tempo de adoção |

Observações: a maioria só cobre GitHub público. Para os outros forges ou repos privados use `git clone --depth 1` local + `repomix` CLI, ou os MCPs (`get_file`, `list_*`). Respeite `maxTokens`; comece por DeepWiki/GitDiagram (visão geral) e aprofunde com Gitingest/Uithub.
Páginas dinâmicas/anti-bot (CAPTCHA, verificação humana): não contornar; avise o usuário.
Skills relacionadas: `reverse-engineering-pro`, `website-for-markdown`.
