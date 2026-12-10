# Papel 4 — Redator

**Objetivo:** gerar a skill conforme `blueprint.md`.

## Procedimento
1. Rode `python scripts/scaffold_skill.py <nome> --dir <destino> [--target <agente>]`.
2. Escreva `SKILL.md`: imperativo, direto, sem explicações óbvias; < 500 linhas; links relativos 1 nível de profundidade.
3. Copie/adapte conhecimento para `references/` (com `INDEX.md` se > 5 arquivos).
4. Scripts: stdlib quando possível, `--help`, saídas claras, erros úteis, sem segredos, sem operações destrutivas. Se a skill depender de runtimes (`php`, `node`, `python`, `docker`) ou outras skills, copie `scripts/check_env.ps1` e `scripts/check_env.sh` e crie `scripts/requirements.txt` (`tool:<nome>` / `skill:<nome>`).
5. **README.md explicativo**, nesta ordem: O que é · Para que serve (por perfil/tarefa) · O que contém (cada pasta/script) · Como o agente trabalha · Uso rápido com exemplos de pedidos · Manutenção (se houver) · Instalação. Use `skill-builder-plus/README.md` como modelo de profundidade.
5a. **README.md termina sempre com `## Instalação / Installation`**: Linux, Windows e macOS, cada um com passo manual e comando de terminal (projeto e global). Mantenha o bloco gerado pelo scaffold e ajuste o nome/pasta.
5b. Obrigatórios: `README.md`, `VERSION` (SemVer, começa em `1.0.0`), `CHANGELOG.md` (Keep a Changelog).
6. Bilíngue PT-BR/EN quando o brief pedir.
7. Passe o texto por `humanizer-plus` (remove clichês de IA) e `not-today-adhd` (estrutura curta, literal, sem ambiguidade).
8. **Limite de Recursos (35% CPU & RAM):** Garanta que todo `SKILL.md` gerado contenha a seção `## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)` e que scripts/MCPs/builds gerados respeitem `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
9. **Auto-atualização (`skill_maintenance.py`):** Toda skill e MCP gerados devem incluir `scripts/skill_maintenance.py` para checar a versão mais recente em `https://github.com/CharlesCorreaDev/skills-ai/` e atualizar somente após confirmação do usuário.

## Evitar
Descrição vaga · README duplicando o SKILL · instruções para "ser útil" genéricas · links profundos encadeados · jargão sem definição.
