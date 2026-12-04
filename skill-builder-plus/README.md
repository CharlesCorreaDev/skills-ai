# Skill Builder Plus 🏗️🧠

> Versão `1.1.0-beta` · Ecossistema Skills AI · by Charles Corrêa
> 🇺🇸 English summary at the end of the "O que é" section.

## O que é
Uma **suíte de agentes de IA** que cria skills personalizadas no padrão aberto *agentskills* (pasta com `SKILL.md`) para **qualquer agente e qualquer modelo** (Antigravity, Claude Code, Codex, Cursor, Gemini CLI…).

Em vez de pedir "crie uma skill" e receber algo genérico, você passa por um processo guiado: o agente **entrevista você**, **estuda seus documentos e sites**, **projeta** a estrutura, **escreve** os arquivos e **valida** o resultado.

> 🇺🇸 A 5-role agent pipeline (interview → research → design → write → validate) that builds custom skills for any AI agent/model, grounded in the documents and websites you provide.

## Para que serve
- Criar uma skill nova do zero a partir de uma ideia.
- Transformar manuais, PDFs, documentações e sites em skills que o agente realmente entende.
- Melhorar, auditar ou empacotar uma skill existente.
- Garantir padrão: arquivos obrigatórios, descrição que ativa no momento certo, segurança e instruções de instalação.

## Como funciona: os 5 papéis
| # | Papel | O que faz | Entrega |
|---|---|---|---|
| 1 | **Entrevistador** (`grill-me`) | Pergunta uma coisa por vez, com resposta recomendada: objetivo, gatilhos, exemplos, ferramentas, agentes alvo, idioma. Pede documentos e sites. | `brief.md` |
| 2 | **Pesquisador** | Converte documentos (`docs-for-markdown`) e sites (`website-for-markdown`) em Markdown e sintetiza uma base de conhecimento com fontes. Pesquisa na web se você não tiver fontes (com sua aprovação). | `knowledge/` |
| 3 | **Arquiteto** | Define frontmatter, roteador do `SKILL.md`, árvore de arquivos, scripts, testes. Usa `code-mode-builder` e `mcp-builder` quando há APIs/ferramentas. | `blueprint.md` |
| 4 | **Redator** | Gera todos os arquivos; revisa o texto com `humanizer-plus` e `not-today-adhd`. | A skill pronta |
| 5 | **Validador** | Roda `validate_skill.py`, testa gatilhos e prompts, revisa segurança. | Relatório |

Cada papel é um arquivo em `agents/`. Com subagentes, o agente delega; sem eles, assume cada papel em sequência.

## O que toda skill gerada contém
`SKILL.md`, `README.md`, `VERSION`, `CHANGELOG.md` (obrigatórios) + `scripts/`, `references/`, `templates/` quando necessários. O README sempre termina com instalação para Linux, macOS e Windows.

## Estrutura desta skill
```
skill-builder-plus/
├── SKILL.md                    # pipeline e regras de ouro (PT-BR/EN)
├── agents/01..05-*.md          # instruções de cada papel
├── scripts/
│   ├── scaffold_skill.py       # cria o esqueleto (--target escolhe o agente)
│   ├── validate_skill.py       # valida estrutura, frontmatter, links, README
│   └── skill_maintenance.py    # checagem semanal de versão + issues de melhoria
└── references/                 # anatomia, pesquisa/fontes, compatibilidade
```

## Exemplo de uso
Peça ao agente: *"Use a skill-builder-plus para criar uma skill de Kubernetes."* Responda às perguntas, envie links e arquivos, aprove o blueprint. Ou manualmente:
```bash
python scripts/scaffold_skill.py minha-skill --dir ./skills --target claude
python scripts/validate_skill.py ./skills/minha-skill
```

## Manutenção automática (beta)
- **Semanal:** `python scripts/skill_maintenance.py check` avisa se há versão nova em https://github.com/CharlesCorreaDev/skills-ai/ e só atualiza com a sua autorização.
- **Melhorias:** ao achar falha ou atalho, o agente abre uma issue nesse repositório (sem segredos) pedindo atualização da skill.

## Instalação / Installation

### Linux
- **Manual:** copie a pasta `skill-builder-plus/` para `<projeto>/.agents/skills/` ou `~/.gemini/config/skills/`.
- **Terminal:** `mkdir -p ~/.gemini/config/skills && cp -r skill-builder-plus ~/.gemini/config/skills/`

### macOS
- **Manual:** no Finder, copie `skill-builder-plus` para `~/.gemini/config/skills/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:** `mkdir -p ~/.gemini/config/skills && cp -R skill-builder-plus ~/.gemini/config/skills/`

### Windows
- **Manual:** copie a pasta `skill-builder-plus` para `%USERPROFILE%\.gemini\config\skills\` ou `<projeto>\.agents\skills\`.
- **PowerShell:** `New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null; Copy-Item -Recurse -Force .\skill-builder-plus "$env:USERPROFILE\.gemini\config\skills\"`

Outros agentes (Claude Code, Codex, Cursor, Gemini CLI): troque a pasta destino conforme `references/compatibilidade-agentes.md`. Reinicie o agente após instalar.
