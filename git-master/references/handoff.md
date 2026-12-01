# Handoff aplicado ao Git (Henrique)

Handoff = transferir **estado verificável do Git** + **contexto operacional** entre pessoas, agentes, máquinas ou janelas de contexto. Referências: https://github.com/mattpocock/dictionary-of-ai-coding/blob/main/dictionary/Handoff.md · https://github.com/cablate/ai-toolkit/blob/master/skills/handoff/SKILL.md · https://github.com/dazuiba/handoff · https://openai.github.io/openai-agents-python/handoffs/ · https://github.com/44-pixels/handover-mcp/tree/main/skills

## Dois pilares
1. **Git real**: branch, HEAD, `status --short`, `diff --stat HEAD`, `stash list`, patch/bundle se não há remoto.
2. **Contexto**: tarefa `[~]`, decisões, descobertas, bloqueios, próximo passo acionável.

## Protocolo
- **Escrever** (checkpoint): `python scripts/update_handoff.py [handoff.md]` (só substitui o bloco `GIT_SNAPSHOT`) + atualizar tarefas, decisões e próximo passo (1–2 ações exatas com caminhos/comandos).
- **Ler** (retomada): ler spec→plan→tasks→handoff; comparar snapshot com `git status --short`/`git diff --stat HEAD`; divergência → parar e perguntar.
- **Gatilhos**: a cada 2 tarefas/fase, ambiguidade, pausa, limite de contexto, troca de máquina.
- **Entre máquinas**: `git diff HEAD > handoff-<id>.patch` (com `git add -N` para novos) + `handoff.md` informando commit base.
- **Encerramento**: snapshot final sem pendências, ou arquivar/remover patches temporários.
- Nunca grave segredos/tokens no handoff.

## Prompt de retomada
`Leia AGENTS.md e specs/<id>-<slug>/handoff.md, reconcilie com git status e continue do próximo passo registrado.`
