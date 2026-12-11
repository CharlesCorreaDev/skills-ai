<!-- dexter-architect-global-rule -->
## Protocolo Padrão Obrigatório (`dexter-architect`)
Antes de iniciar qualquer tarefa de código, arquitetura, automação, segurança ou diagnóstico:
1. **Orquestração & Memória:** Consulte `dexter-architect/SKILL.md` e rode `dexter_memory.py search "<tópico>"` para evitar repetir erros anteriores.
2. **Execução Segura:** Respeite o teto de **35% CPU & RAM**, **Zero Janelas Novas** (headless/inline no Windows/Linux/macOS) e instalações em **1 único processo sequencial**.
3. **Encerramento & Documentação:** Registre o resultado em `dexter_memory.py` (`log-success` / `log-error`) e documente decisões/resultados no cofre `.second-brain/` via `second-brain-plus` (`auto_sync.py --now`).
<!-- /dexter-architect-global-rule -->
