# Issues automáticas de casos não tratados / Auto-filed issues (Helena)

Quando o agente encontra algo que a skill não cobre, abre uma issue **sempre no repositório do criador** (https://github.com/CharlesCorreaDev/skills-ai — constante `CREATOR_REPO`, independente do projeto do usuário) para o autor corrigir a skill.

## Quando reportar / When
- Comando, flag, forge ou fluxo Git sem guia em `references/`.
- Erro do Git/forge sem solução catalogada em `erros-comuns.md`.
- Bug ou limitação nos scripts/MCPs/CI templates.
- Regra da skill ambígua ou contraditória.
Não reportar: dúvida do próprio usuário já coberta, ou falha de ambiente do usuário (rede, permissão local).

## Como
`python scripts/report_issue.py report --case "..." --expected "..." [--context "..."] [--category slug] [--agent Nome] [--dry-run]`
Título `[auto] <caso>`; corpo: caso, o que corrigir, contexto, ambiente (versão da skill, SO, Python, Git), fingerprint `gm-fp`.

## Salvaguardas / Safeguards
- **Redação** automática: tokens/chaves, `Bearer`, `senha=`, credenciais em URL, e-mails, caminhos de usuário, IPs. O agente deve ainda assim escrever texto genérico (sem código ou dados do projeto).
- **Dedupe**: fingerprint local + busca de issues abertas; **limite** 3/dia (excedente vai para fila).
- **Fila local** `~/.git-master/issues-queue/` quando não há token/rede; `report_issue.py flush` reenvia.
- **Destino fixo**: nunca o repositório do usuário; `update.json` não altera o destino (override só p/ testes: `GIT_MASTER_ISSUES_REPO`).`n- **Token**: `GIT_MASTER_ISSUES_TOKEN` (recomendado: escopo mínimo só de issues) ou o token do provedor. Nunca versionar.
- **Desativar**: `GIT_MASTER_NO_ISSUES=1` ou `"issues": false` em `update.json`.
- Transparência: sempre informar o usuário que uma issue foi aberta e o link.
- Bitbucket exige o tracker de issues habilitado no repositório.

O MCP de cada forge também expõe `create_issue` (requer `confirm=true`) para uso manual.

> Nota: para abrir issue no repositório do criador, o usuário precisa de um token próprio com permissão de criar issues em repositórios públicos (ex.: PAT clássico com public_repo); a issue é aberta na identidade desse usuário. Sem token, o caso fica na fila local.
