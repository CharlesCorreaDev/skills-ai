# Integrações: API REST, MCP e n8n

Este guia mostra as formas de conectar sistemas externos ao Apache Superset — por código
(PHP, Python, Rust, Go e Node.js) e por automação no **n8n** —, usando as duas portas de
entrada que o Superset oferece:

| | **API REST** (`/api/v1/...`) | **MCP server** (`/mcp`) |
| --- | --- | --- |
| O que é | API HTTP/JSON clássica do Superset (Flask-AppBuilder), documentada em OpenAPI | Servidor [Model Context Protocol](https://modelcontextprotocol.io/) que expõe *ferramentas* (`list_dashboards`, `execute_sql`, `generate_chart`…) |
| Processo | O próprio servidor web (porta 8088) | Processo separado: `superset mcp run` (porta 5008) |
| Protocolo | REST (GET/POST/PUT/DELETE) | JSON-RPC 2.0 sobre *Streamable HTTP* (respostas em JSON ou SSE) |
| Autenticação | JWT (`/security/login`), API key, guest token; CSRF em escritas | Bearer: API key do Superset, JWT do seu IdP ou guest token; modo dev sem auth |
| Melhor para | Integrações determinísticas: ETL, exportações, backup, embedding, CI/CD | Agentes de IA (Claude, ChatGPT, n8n AI Agent) e automações que se beneficiam de ferramentas "de alto nível" |
| Cobertura | Tudo (365 operações) | Subconjunto orientado a análise, com limites de tamanho de resposta pensados para LLMs |

**Regra prática:** se o fluxo é fixo e você sabe exatamente qual endpoint chamar, use a **API REST**.
Se quem decide o que consultar é um modelo de IA, use o **MCP**.

## Conteúdo

| Guia | Assunto |
| --- | --- |
| [API REST em 5 linguagens](./api-rest.md) | Clientes prontos (PHP, Python, Rust, Go, Node.js), o mesmo caso de uso em cada linguagem e boas práticas |
| [n8n + API REST](./n8n-api.md) | Workflows prontos para importar: dados de gráfico agendados, SQL Lab com API key e webhook emissor de guest token |
| [MCP server](./mcp.md) | Como o protocolo funciona, autenticação, ferramentas e clientes em PHP, Python, Rust, Go e Node.js |
| [n8n + MCP](./n8n-mcp.md) | Conectar o MCP do Superset a um **AI Agent** do n8n (MCP Client Tool) e chamadas diretas via HTTP Request |

Arquivos de apoio:

```
integracoes/
├── codigo/mcp/          # clientes MCP testados
│   ├── python/          # superset_mcp_fastmcp.py (SDK fastmcp) e superset_mcp_http.py (JSON-RPC cru)
│   ├── nodejs/          # superset-mcp-client.mjs (@modelcontextprotocol/sdk)
│   ├── php/             # SupersetMcpClient.php (curl)
│   ├── go/              # pacote supersetmcp (só biblioteca padrão)
│   └── rust/            # crate superset_mcp (reqwest + tokio)
└── n8n/                 # workflows JSON para importar no n8n
```

Os clientes da **API REST** ficam em [`api/exemplos/codigo/`](../../api/exemplos/codigo/) (documentação de
desenvolvedor) e são reaproveitados aqui.

## Escolhendo a credencial

| Cenário | Credencial recomendada |
| --- | --- |
| Script/serviço interno, n8n, CI/CD | **API key** de uma conta de serviço (`FAB_API_KEY_ENABLED`) — não expira com a sessão e pode ter escopos no MCP |
| Instalação sem API keys habilitadas | Login JWT (`POST /api/v1/security/login`) + refresh |
| Dashboard incorporado no seu site/app | **Guest token**, emitido pelo seu backend (nunca no navegador) |
| Chatbot ao lado de um dashboard incorporado | O mesmo guest token, aceito pelo MCP com `MCP_EMBEDDED_GUEST_AUTH_ENABLED` |
| Cliente MCP em produção com SSO | JWT do seu provedor de identidade (RS256 + JWKS) |

Habilitar API keys (no `superset_config.py`):

```python
FAB_API_KEY_ENABLED = True
FEATURE_FLAGS = {"FAB_API_KEY_ENABLED": True}
```

Depois: menu do usuário → **Info** → **API Keys** → **+ API Key**. A chave aparece uma única vez.
Ela é enviada como `Authorization: Bearer <chave>` tanto na API REST quanto no MCP, e cada
requisição roda com as permissões de quem criou a chave. Detalhes em
[Autenticação na API](../../api/autenticacao.md).

> **Boas práticas.** Crie um usuário de serviço só para integrações, com um papel que tenha
> apenas o necessário (ex.: `Gamma` + acesso aos datasets usados). Guarde chaves e senhas em
> cofre/variáveis de ambiente ou no gerenciador de credenciais do n8n — nunca em código versionado.

## Testes

Todos os clientes e trechos desta seção foram executados contra servidores simulados
(um mock da API REST e um mock do MCP construído com `fastmcp`, a mesma biblioteca do
servidor do Superset, nos modos *stateless* e com sessão). Os nomes e campos das
ferramentas MCP podem variar entre versões do Superset: confira o `inputSchema` retornado por
`tools/list` na sua instalação antes de automatizar chamadas.
