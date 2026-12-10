# Segurança Agentic & Gate Pattern — `bitwarden-manager`

> Baseado em `https://bitwarden.com/solutions/agentic-ai-security/` e nos padrões `mcp-builder` / `code-mode-builder`.

## 1. Princípios Obrigatórios
1. **Zero-Knowledge no Prompt:** Nunca peça ao usuário para colar senha mestre, `BW_SESSION`, `BWS_ACCESS_TOKEN` ou `BW_CLIENTSECRET` no chat. Eles devem residir apenas em variáveis de ambiente do processo host (ou configuração `env` do MCP).
2. **Gate Pattern (Isolamento Host ↔ LLM):**
   - O Servidor MCP executa no host, autentica usando `process.env` e nunca retorna tokens de sessão nas respostas JSON-RPC.
   - Qualquer execução de subprocesso (`bw` / `bws`) usa `execFile` com array de argumentos — **nunca** `exec` com shell string (previne command injection).
3. **Redação por Padrão:**
   - Buscas e listagens (`vault_list_items`, `vault_get_item`, `sm_list_secrets`) mascaram `password`, `totp`, `notes`, `value` e campos ocultos com `***REDACTED***`.
   - Para ler o valor real, o agente deve acionar explicitamente `reveal: true` (ou `vault_reveal_field` / `sm_get_secret` com `reveal: true`), retornando apenas o campo necessário.
4. **Confirmação Explícita em Escrita & Exclusão:**
   - Criar, editar, rotacionar ou excluir itens/segredos exige `confirm: true` na chamada da ferramenta **após** o agente confirmar a ação com o usuário (ou quando `BITWARDEN_ALLOW_WRITE=true` estiver explicitamente autorizado no fluxo).
   - Exclusão permanente (`permanent: true`) é bloqueada por padrão salvo confirmação dupla explícita.
5. **Higienização de Saída:**
   - Todas as saídas do CLI/API passam por sanitização removendo caracteres de controle ANSI/C1 (`0x00-0x1F` exceto `\n`/`\t`, e `0x7F-0x9F`) para mitigar Prompt Injection vindo de notas ou nomes de itens no cofre.

## 2. Boas Práticas de Machine Accounts (`bws`)
- Crie uma Machine Account dedicada por projeto/agente com permissão **Read** (ou **Read/Write** apenas nos projetos necessários).
- Prefira `bws run -- <comando>` para injetar segredos em runtime sem gravar arquivos `.env` em disco.
- Rotacione tokens periodicamente e audite eventos via Public API (`/public/events`).
