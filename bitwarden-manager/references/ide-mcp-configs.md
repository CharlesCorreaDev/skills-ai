# Configuração MCP Multi-IDE — `bitwarden-manager`

Antes de configurar, compile o servidor MCP:
```bash
cd bitwarden-manager/mcp-server
npm install
npm run build
```

Substitua `<CAMINHO_ABSOLUTO>` pelo caminho real até `bitwarden-manager/mcp-server/dist/index.js`.
Nunca comite arquivos de configuração contendo `BW_SESSION` ou `BWS_ACCESS_TOKEN` reais.

## 1. Antigravity (`mcp_config.json`)
```json
{
  "mcpServers": {
    "bitwarden-manager": {
      "command": "node",
      "args": ["<CAMINHO_ABSOLUTO>/bitwarden-manager/mcp-server/dist/index.js"],
      "env": {
        "BWS_ACCESS_TOKEN": "${env:BWS_ACCESS_TOKEN}",
        "BW_SESSION": "${env:BW_SESSION}",
        "BITWARDEN_SERVER_URL": "https://vault.bitwarden.com"
      }
    }
  }
}
```

## 2. Claude Desktop / Claude Code (`claude_desktop_config.json` / `.mcp.json`)
```json
{
  "mcpServers": {
    "bitwarden-manager": {
      "command": "node",
      "args": ["<CAMINHO_ABSOLUTO>/bitwarden-manager/mcp-server/dist/index.js"],
      "env": {
        "BWS_ACCESS_TOKEN": "SEU_TOKEN_AQUI",
        "BW_SESSION": "SUA_SESSAO_OU_VAZIO"
      }
    }
  }
}
```

## 3. Cursor (`.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "bitwarden-manager": {
      "command": "node",
      "args": ["<CAMINHO_ABSOLUTO>/bitwarden-manager/mcp-server/dist/index.js"],
      "env": {
        "BWS_ACCESS_TOKEN": "${env:BWS_ACCESS_TOKEN}",
        "BW_SESSION": "${env:BW_SESSION}"
      }
    }
  }
}
```

## 4. VS Code / GitHub Copilot (`.vscode/mcp.json`)
```json
{
  "servers": {
    "bitwarden-manager": {
      "type": "stdio",
      "command": "node",
      "args": ["<CAMINHO_ABSOLUTO>/bitwarden-manager/mcp-server/dist/index.js"],
      "env": {
        "BWS_ACCESS_TOKEN": "${input:bws_token}"
      }
    }
  },
  "inputs": [
    {
      "id": "bws_token",
      "type": "promptString",
      "description": "Bitwarden Secrets Manager Access Token (BWS_ACCESS_TOKEN)",
      "password": true
    }
  ]
}
```
