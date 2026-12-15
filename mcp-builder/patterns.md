# MCP Builder - Architecture Patterns & Security Guidelines 🛡️🏗️

## 1. Padrões de Transporte no Model Context Protocol (`2026-07-28`)

### A. Transporte `stdio` (Padrão Recomendado para IDEs e Bundles `.mcpb` Locais)
- O servidor MCP lê requisições JSON-RPC linha a linha de `stdin` e escreve respostas em `stdout`, sem abrir portas de rede.
- **Regra de Ouro (Zero Poluição do `stdout`):** todo log, diagnóstico ou warning deve ir exclusivamente para `stderr` (`error_log()` em PHP, `sys.stderr.write()` em Python, `console.error()` em Node.js, `eprintln!()` em Rust) ou **OpenTelemetry** (`_meta.traceparent`).

### B. Transporte `Streamable HTTP` (Padrão Remoto / Multi-Cliente — Substitui `HTTP+SSE`)
- O antigo transporte `HTTP+SSE` (`/sse` + `/message`) está oficialmente **depreciado (SEP-2596)**.
- Em `2026-07-28`, o protocolo é **stateless** (`Mcp-Session-Id` e `Last-Event-ID` foram removidos): qualquer instância responde qualquer POST em `/mcp` lendo `params._meta`, exigindo os headers `Mcp-Method` e `Mcp-Name` e validando `Host`/`Origin` contra DNS Rebinding.
- Notificações contínuas opt-in usam `subscriptions/listen`, e pedidos adicionais de input ao usuário usam **Multi Round-Trip Requests (MRTR — `resultType: "input_required"`)** em vez de requests reversas iniciadas pelo servidor.

---

## 2. Camada de Segurança (Security Shield & OAuth 2.1)

### A. Sanitização de Entrada, Anti-Prompt Injection & Tool Poisoning
1. Qualquer documentação, descrição de tool ou payload externo deve passar pelo `PromptShield` (`security/prompt_shield.py`):
   - Detecção de jailbreaks, instruções ocultas em descrições de ferramentas (*Tool Poisoning*) e bytes nulos/ANSI C1 (`0x80-0x9F`).
   - **Nunca confie apenas em `ToolAnnotations` (`readOnlyHint`, `destructiveHint`)** vindas de servidores não auditados.
2. Proteção de Segredos e Inspector:
   - Credenciais nunca são hardcoded (use variáveis de ambiente ou `user_config` com `"sensitive": true` em `manifest.json` `.mcpb`).
   - Em sessões Linux headless/SSH/Docker sem keychain, não deixe `~/.mcp-inspector/secrets.json` em texto claro.
3. Autorização OAuth 2.1 (Servidores Remotos):
   - Validar obrigatoriamente o parâmetro `iss` (RFC 9207 / SEP-2468), isolar credenciais por `issuer` (SEP-2352) e preferir **Client ID Metadata Documents** ao DCR RFC 7591 depreciado.

### B. Blindagem do Código Gerado (SAST)
1. **Command Injection:** proibido concatenar strings em shell (`shell=True`, `exec`, `child_process.exec`); usar vetores de argumentos sem interpolação e `CREATE_NO_WINDOW` no Windows.
2. **Path Traversal:** normalizar caminhos (`realpath`, `Path.resolve`) e restringir estritamente a diretórios *allowlisted*.
3. **SQL Injection:** obrigatoriedade absoluta de *Prepared Statements*.

---

## 3. Protocolo Fail-Safe & Auto Issue Reporter

Quando um servidor gerado falhar em compilação, conformidade ou smoke test (`mcp-inspector --cli`):
1. Informe o diagnóstico com transparência ao usuário;
2. Redija segredos e dados sensíveis do log;
3. Registre a falha e solução em `dexter_memory.py` e, se for bug estrutural da skill, reporte via `scripts/skill_maintenance.py issue` para `CharlesCorreaDev/skills-ai`.
