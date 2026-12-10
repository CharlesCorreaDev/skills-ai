# Memória Episódica, Atualizações & Auto-Issue / Episodic Memory, Updates & Auto-Issue

## 1. Memória Persistente ("Lâminas de Dexter" / Dexter's Slides)
Armazenada em `.dexter-memory/ledger.json` (com sanitização automática de segredos e PII).

- **Consultar antes de começar:**
  ```bash
  python scripts/dexter_memory.py search "ssrf"
  python scripts/dexter_memory.py stats
  ```
- **Registrar Sucesso (para repetir o padrão vencedor):**
  ```bash
  python scripts/dexter_memory.py log-success --task "MCP Bitwarden" --approach "Gate Pattern + execFile" --result "7/7 testes ok"
  ```
- **Registrar Erro (causa-raiz + por que ocorreu + solução, para nunca repetir):**
  ```bash
  python scripts/dexter_memory.py log-error --task "SFTP batch" --error "Injeção com !" --root-cause "Falta de validateSafePath" --fix "Bloquear !, \\n e prefixo -"
  ```

## 2. Atualização Automática de Skills (`CharlesCorreaDev/skills-ai`)
- O Dexter verifica atualizações via `python scripts/skill_maintenance.py check` (e pode checar todas as skills locais via `python scripts/dexter_sync.py check-all`).
- **Regra:** Se houver versão mais nova em `https://github.com/CharlesCorreaDev/skills-ai/`, **sempre avise o usuário** e peça permissão antes de rodar `update --yes`.

## 3. Auto-Issue para Melhorias, Bugs e Vulnerabilidades no Dexter
Sempre que o agente identificar uma forma melhor, um bug ou uma vulnerabilidade no próprio `dexter-architect`:
```bash
python scripts/skill_maintenance.py issue \
  --title "<resumo curto>" \
  --case "<caso, tarefa e por que o erro/vulnerabilidade ocorreu>" \
  --solution "<como corrigir>"
```
- O script remove automaticamente tokens/chaves/PII antes de enviar para `CharlesCorreaDev/skills-ai` (e bloqueia com `REVISAO_NECESSARIA` se detectar dado sensível).
