# MCP Inspector v2, MCP Bundles (`.mcpb`) & Extensão Oficial Skills Over MCP (`SEP-2640`)

> *by Charles Corrêa — Ecossistema Skills AI (`mcp-builder`)*  
> *Fontes primárias auditadas:* [`modelcontextprotocol/inspector`](https://github.com/modelcontextprotocol/inspector) · [`modelcontextprotocol/mcpb`](https://github.com/modelcontextprotocol/mcpb) · [`modelcontextprotocol/ext-skills`](https://github.com/modelcontextprotocol/ext-skills).

---

## 1. MCP Inspector v2 (`@modelcontextprotocol/inspector`) — Testes Determinísticos

O pacote oficial `@modelcontextprotocol/inspector` (linha **v2**, exigindo Node `^22.23.4 || ^24.22.1 || >=26.12.1`) fornece **4 interfaces** de inspeção e homologação de servidores MCP:

```bash
# 1. Web UI (Vite + React + Mantine — padrao interativo)
npx @modelcontextprotocol/inspector uvx mcp-server-git
npx @modelcontextprotocol/inspector --transport http --server-url http://127.0.0.1:3001/mcp

# 2. CLI (scriptavel para CI/CD, smoke tests com --format json + jq e loops rapidos de agentes)
npx @modelcontextprotocol/inspector --cli

# 3. TUI (interface interativa no terminal com Ink, zero navegador)
npx @modelcontextprotocol/inspector --tui

# 4. mcpdo (experimental: conecta 1 vez via daemon local implicito e executa multiplos comandos)
npx -p @modelcontextprotocol/inspector mcpdo --help
```

### ⚠️ Regra Crítica de Segurança de Segredos no Inspector v2
- Por padrão, o Inspector armazena tokens OAuth, `client_secret` e variáveis `env:` de servidores `stdio` no **Keychain nativo do SO** (Credential Manager / macOS Keychain / Linux Secret Service `libsecret`).
- **Em ambientes sem keychain** (servidores Linux headless, sessões SSH, contêineres Docker com volume montado, WSL sem Secret Service), o Inspector **grava os segredos em texto claro em `~/.mcp-inspector/secrets.json`**, a menos que uma chave de criptografia seja fornecida ou o modo *memory-only* seja ativado!
- **Portão `mcp-builder` / `dexter-architect`:** em CI/CD, SSH e contêineres, use sempre armazenamento **apenas em memória** (ou criptografado) e limpe qualquer `~/.mcp-inspector/secrets.json` residual ao encerrar (*No-Trace*). Para UI HTTPS local, utilize `INSPECTOR_TLS_KEY_PATH`, `INSPECTOR_TLS_CERT_PATH` e `ALLOWED_ORIGINS`.

---

## 2. MCP Bundles — `MCPB` (`modelcontextprotocol/mcpb`, antigo `DXT`)

> **Renomeação Oficial:** o antigo projeto **DXT (*Desktop Extensions*, `.dxt`)** foi oficialmente renomeado para **MCPB (*MCP Bundles*, `.mcpb`)**: a CLI `dxt` agora é **`mcpb`** e o pacote npm é **`@anthropic-ai/mcpb`**.

Um arquivo **`.mcpb`** é um pacote ZIP autocontido (análogo a `.vsix` do VS Code ou `.crx` do Chrome) contendo um servidor MCP local + um **`manifest.json` (`manifest_version: "0.3"`)**, permitindo instalação em **1 clique** em hosts desktop (como Claude para Windows e macOS) com tela automática de configuração de variáveis e auto-update.

### 2.1 Fluxo de Empacotamento CLI
```bash
npm install -g @anthropic-ai/mcpb
mcpb init   # Gera manifest.json interativo/estruturado
mcpb pack   # Empacota o diretorio em <nome>.mcpb
```

### 2.2 Anatomia Canônica do `manifest.json` (`v0.3`)
```json
{
  "manifest_version": "0.3",
  "name": "meu-servidor-mcp",
  "display_name": "Meu Servidor MCP Seguro",
  "version": "1.0.0",
  "description": "Servidor MCP local empacotado com MCPB",
  "author": {
    "name": "Charles Corrêa"
  },
  "server": {
    "type": "node",
    "entry_point": "server/index.js",
    "mcp_config": {
      "command": "node",
      "args": ["${__dirname}/server/index.js"],
      "env": {
        "API_TOKEN": "${user_config.api_token}",
        "ALLOWED_DIR": "${user_config.allowed_dir}"
      }
    }
  },
  "user_config": {
    "api_token": {
      "type": "string",
      "title": "Token da API",
      "description": "Armazenado com seguranca pelo host desktop",
      "sensitive": true,
      "required": true
    },
    "allowed_dir": {
      "type": "directory",
      "title": "Pasta Permitida",
      "description": "Escopo local autorizado para leitura",
      "required": true
    }
  },
  "tools": [
    { "name": "inspect_files", "description": "Lista arquivos autorizados" }
  ],
  "license": "Apache-2.0"
}
```

### 2.3 Escolha de Runtime para `.mcpb` (`server.type`)
- **`"node"` (Recomendado para zero atrito):** empacote `node_modules` de produção (`npm ci --omit=dev`). Como hosts desktop como Claude já embarcam Node.js, o `.mcpb` roda *out-of-the-box* no Windows e macOS sem exigir runtime externo.
- **`"uv"` (MCPB v0.4+ — Recomendado para Python):** inclua apenas `pyproject.toml` sem congelar binários nativos; o host gerencia Python e dependências via `uv` de forma multiplataforma (evita a quebra clássica do `"python"` tradicional ao empacotar extensões C compiladas como `pydantic` em `server/lib/`).
- **`"binary"`:** executáveis estáticos compilados em **Go** ou **Rust (`rmcp`)** para Windows (`.exe`), macOS e Linux.

---

## 3. Extensão Oficial Skills Over MCP (`io.modelcontextprotocol/skills` — `SEP-2640`)

Mantida em [`modelcontextprotocol/ext-skills`](https://github.com/modelcontextprotocol/ext-skills) sobre a revisão base **`2026-07-28`**, padroniza como um servidor MCP **publica e entrega Agent Skills ([`agentskills.io`](https://agentskills.io/specification)) diretamente pelo protocolo MCP** usando a primitiva de **Resources**, sem exigir instalação manual prévia de arquivos no disco do cliente!

### 3.1 Negociação de Capacidade em `server/discover`
O servidor deve declarar `"resources": {}` e a extensão `"io.modelcontextprotocol/skills"` em `capabilities.extensions`:
```json
{
  "capabilities": {
    "resources": {},
    "extensions": {
      "io.modelcontextprotocol/skills": {
        "directoryRead": true
      }
    }
  }
}
```

### 3.2 Esquema de URIs `skill://` e Métodos RPC da Extensão
- **Mapeamento de Arquivos para Resources:**
  - `SKILL.md` obrigatória → `skill://<skill-path>/SKILL.md` (`mimeType: "text/markdown"`, onde o último segmento de `<skill-path>` **DEVE** ser idêntico ao campo `name` do frontmatter YAML, ex.: `skill://acme/pagamentos-br-pro/SKILL.md`);
  - Arquivos auxiliares → `skill://<skill-path>/references/guia.md`, `skill://<skill-path>/scripts/check.py` (lidos via `resources/read` padrão);
  - Raiz do diretório → `skill://<skill-path>` (sem barra final).
  - **Regra de Segurança RFC 3986:** o primeiro segmento ocupa o *authority* da URI apenas como namespace organizacional — clientes **JAMAIS** devem tentar resolução DNS ou conexão de rede sobre ele!
- **3 Métodos Introduzidos pela Extensão:**
  1. **`skills/list`:** enumera todas as skills publicadas pelo servidor (retornando o frontmatter literal e o manifesto completo de arquivos com **digests criptográficos** de integridade);
  2. **`skills/get`:** retorna a entrada `Skill` completa de uma única skill por URI;
  3. **`resources/directory/read`** *(somente se `directoryRead: true`)*: lista os filhos diretos de um diretório de recurso (`#/$defs/ReadResourceDirectoryResult` no JSON Schema 2020-12 `https://modelcontextprotocol.io/ext-skills/beta/schema.json`).

### 3.3 Governança de Segurança e Skills Aninhadas (*Nested Skills*)
- **Consentimento Fresco por Skill:** aprovar uma skill pai **NÃO** aprova skills aninhadas em subdiretórios. Antes da ativação explícita com novo consentimento do usuário, qualquer `SKILL.md` aninhada é tratada apenas como markdown informativo comum (o host **não deve** aplicar seu frontmatter nem `allowed-tools`).
- **Validação Semântica Obrigatória no Host:** além do JSON Schema 2020-12 offline (`schema/beta/schema.json`), o host/servidor deve validar a integridade dos *digests* do manifesto, a igualdade entre URI e `frontmatter.name`, `resultType: "complete"` e o portão de aprovação de `allowed-tools`.
