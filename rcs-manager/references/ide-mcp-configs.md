# Configuração MCP Multi-IDE — `rcs-manager`

Compile o servidor MCP antes de conectar:
```bash
cd rcs-manager/mcp-server
npm install
npm run build
```

Substitua `<CAMINHO_ABSOLUTO>` pelo caminho real até `rcs-manager/mcp-server/dist/index.js`.
Nunca comite chaves de Service Account ou tokens reais no repositório.

## 1. Antigravity (`mcp_config.json`)
```json
{
  "mcpServers": {
    "rcs-manager": {
      "command": "node",
      "args": ["<CAMINHO_ABSOLUTO>/rcs-manager/mcp-server/dist/index.js"],
      "env": {
        "RBM_AGENT_ID": "${env:RBM_AGENT_ID}",
        "RBM_ACCESS_TOKEN": "${env:RBM_ACCESS_TOKEN}",
        "RBM_REGION": "global"
      }
    }
  }
}
```

## 2. Claude Desktop / Claude Code (`claude_desktop_config.json` / `.mcp.json`)
```json
{
  "mcpServers": {
    "rcs-manager": {
      "command": "node",
      "args": ["<CAMINHO_ABSOLUTO>/rcs-manager/mcp-server/dist/index.js"],
      "env": {
        "RBM_AGENT_ID": "seu-agent-id",
        "RBM_ACCESS_TOKEN": "seu-oauth2-bearer-token"
      }
    }
  }
}
```

## 3. Cursor (`.cursor/mcp.json`) e VS Code (`.vscode/mcp.json`)
Use a mesma definição `command: "node"` e `args: ["<CAMINHO_ABSOLUTO>/rcs-manager/mcp-server/dist/index.js"]`, mantendo `RBM_ACCESS_TOKEN` em variável de ambiente ou `input` mascarado.
