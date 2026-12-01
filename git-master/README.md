# Git Master 🌿 (v0.1.0-beta)
> *by Charles Corrêa* · [English](README.en.md) · [Changelog](CHANGELOG.md)

Skill que transforma o agente em especialista em **Git** (local e remoto) para organizar repositórios com **SDD** (Spec-Driven Development), **SemVer 2.0.0** e **handoff**, com conhecimento das APIs de **GitHub, GitLab, Bitbucket, Codeberg, Gitea e Forgejo** e 6 servidores **MCP**.

## Por que usar
Escopo fechado por Whitelist, tarefas verificáveis, continuidade entre sessões de IA/máquinas, versionamento previsível e comandos Git seguros (ações destrutivas só com confirmação).

## Equipe
Helena (orquestra) · Rafael (local) · Beatriz (merge/rebase/conflitos) · Lucas (remoto) · Marina (resgate) · Eduardo (specs) · Camila (Whitelist/CI) · Henrique (handoff) · Isabela (SemVer) · Gabriel (forges/MCP) · Sofia (ingestão web) · Thiago (auditoria) · Letícia (docs).

## Instalação rápida
- Projeto: `.agents/skills/git-master/` · Global: `~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.cursor/skills/`, `~/.agents/skills/`.
- No repositório alvo: `python <skill>/scripts/install.py` (hook, AGENTS.md, CI, scripts).
- MCPs: copie `templates/mcp-config.json`, troque `<SKILL>` e exporte os tokens.

## Exemplos de prompt
- "Crie uma spec fix para timeout no webhook PIX" → `new_spec.py timeout-webhook-pix fix --commit`.
- "Qual a próxima versão pelos commits desde v1.2.3?" → `semver_bump.py --from-commits 1.2.3 --since v1.2.3`.
- "Dei squash e perdi um commit" → Marina: reflog/fsck.
- "Liste PRs abertos no Codeberg de org/repo" → `codeberg_list_pull_requests`.
- "Retome a spec 014" → leitura spec→plan→tasks→handoff + reconciliação.

## Comandos
| Script | Função |
|---|---|
| `new_spec.py` | spec + branch |
| `update_handoff.py` | snapshot Git no handoff |
| `check_whitelist.py` | audita escopo (hook/CI) |
| `semver_bump.py` | valida/incrementa/compara SemVer |
| `install.py` | instala governança no projeto |
| `mcp/forge_*.py` | MCPs dos 6 forges |

## Referências (`references/`)
`comandos-git` · `conflitos-recuperacao` · `erros-comuns` · `sdd-specs` · `whitelist-hooks-ci` · `handoff` · `semver` · `forges-api` · `ingestao-web` · `checklist-encerramento` · `fontes` (cada arquivo traz PT-BR e resumos EN).

## Casos não tratados`nO agente abre uma issue automática no repositório da skill (com redação de segredos, dedupe e fila local). Desative com `GIT_MASTER_NO_ISSUES=1`. Veja `references/issues-automaticos.md`.`n`n## Status beta
Sem paginação nos MCPs; sem ações de merge/close via API. Requer Python 3.9+ e Git.
