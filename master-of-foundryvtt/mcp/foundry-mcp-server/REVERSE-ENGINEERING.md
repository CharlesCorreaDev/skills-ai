# Engenharia reversa — `TheStranjer/foundry-vtt-mcp`

> Levantado em 11/12/2026 contra Foundry **14.371** (world `aventuras-selvagens`, SWADE 6.0.4).
> Repositório clonado em `E:\Projetos_Docker\skills-ai\foundry-mcp-server`.

## 1. Visão geral

MCP em **stdio** (Node 24, `@modelcontextprotocol/sdk` 1.32, `ws` 8) que fala o **protocolo nativo do cliente Foundry**:
HTTP para o handshake e Socket.IO (Engine.IO v4) para tudo o mais.

Sem módulo no servidor. Sem navegador headless. Sem API key. Autentica como um usuário real e herda as permissões dele.

```
Cliente MCP (OpenCode/Claude/etc.)
        │ stdio (JSON-RPC)
        ▼
  build/server.js
        │  HTTPS  GET /join, POST /join, POST /upload
        │  WSS    /socket.io/?EIO=4&transport=websocket
        ▼
  Foundry VTT 14.371  (world aventuras-selvagens)
```

## 2. Handshake de autenticação (o núcleo da engenharia reversa)

Cinco passos, extraídos do comportamento do cliente oficial:

1. **`GET /join`** → `Set-Cookie: session=<S0>` (`HttpOnly; Secure; SameSite=Strict`).
2. **Socket temporário "join-data"** (bound só para leitura) → emite `getJoinData`; o ack devolve a lista de usuários do mundo (`id`, `name`, `role`).
3. **Resolução de identidade** (`core/user-identity.ts`): se só há `username`, casa exato → case-insensitive e preenche `userid`; se só `userid`, preenche `username`.
4. **`POST /join`** com `Cookie: session=<S0>`, `Origin: https://<host>` e corpo:
   ```json
   {"userid":"...","userId":"...","username":"...","password":"...","action":"join"}
   ```
   Resposta: `{"request":"join","status":"success","message":"JOIN.LoginSuccess","redirect":"/game"}`.
   **O servidor rotaciona o cookie**: `Set-Cookie: session=<S1>` **+# Foundry faz isso só com o payload completo (userid + username).**
5. **Segundo WebSocket, bound ao jogo**, com `Cookie: session=<S1>` (v14) ou `?session=<S1>` na query (v13). O servidor emite `42["session",{"sessionId":"<S1>","userId":"<id>"}]`; `userId: null` significa socket não vinculado.

Após o bind, o cliente pede `420["world"]` e recebe um ack gigante (6,6 MB no nosso mundo) com o snapshot do mundo → cache.

### Diferença v13 → v14 (`core/socket-connection.ts`)

| Geração | Binding da sessão no upgrade |
|---|---|
| ≤ 13 | query `?session=<id>` |
| ≥ 14 | header `Cookie: session=<id>` (a query é ignorada) |

Geração é detectada por `GET /api/status` (`release.generation`), com fallback "compat" (query **+** cookie) quando desconhecida.

### Bug encontrado (e corrigido localmente)

O upstream **não lê o `Set-Cookie` do `POST /join`**. Ele continua usando `S0`, então o segundo socket recebe
`42["session",{"sessionId":"S0","userId":null}]` e o cliente aborta com
*"Foundry returned a null session; the socket was not bound to a user"*.

Correção aplicada em `src/foundry-client.ts`:

```diff
- private async authenticate(...): Promise<boolean>
+ private async authenticate(...): Promise<string | null>
     if (parsed.success) {
+      const rotated = extractSessionIdFromCookies(res.headers["set-cookie"]);
+      return rotated ?? sessionId;
-      return true;
     }
```

e em `login()` o socket passa a ser aberto com a sessão devolvida por `authenticate`. Também corrige `upload_file`,
que usava `connection.sessionId` (antes: cookie morto → 403 no `/upload`).

## 3. Transporte Socket.IO

- Engine.IO v4: `0{...}` handshake → cliente envia `40`; `2` (ping) → `3` (pong).
- Eventos: `42["<evento>",<payload>]`.
- Requisições com ack: `42<id>["<evento>",...]` → resposta `43<id>[...]`.
- `AckDispatcher` (`core/ack-dispatcher.ts`) roteia por id sem `JSON.parse` de frames alheios.
- Eventos tratados: `session`, `userActivity`, `manageCompendium`, além dos acks.

## 4. Operações

| Ação | Mecanismo |
|---|---|
| Ler coleções | `get_documents` / `get_document` sobre o snapshot em cache |
| Criar | `modifyDocument` com `action: "create"` (+ `parent_uuid` para embutidos) |
| Atualizar | `modifyDocument` `action: "update"`, diff por `_id` |
| Excluir | `modifyDocument` `action: "delete"`, `ids[]` |
| Arquivos | `manageFiles` (listar) e `POST /upload` multipart (`source=data`, `target`, `filename`) |
| Compêndios | `get_compendiums`, `create_compendium`, `delete_compendium` (+ leitura via `pack`) |

Paginação/limites: `limit` (máx. 1000), `offset`, `max_length` (orçamento de bytes, padrão 200 KB), `requested_fields`,
`where` (AND; devolve `where_hint` quando zera) e `sort` só para `messages`.

## 5. Resiliência

- `login()` é a única sequência de login; `attemptReconnect()` tenta a sessão antiga e, se falhar, faz `GET /join` + login novo.
- `adoptSocket()` evita "corrida" de reconexão sobrescrevendo uma conexão já substituída.
- `openBoundSocket()` fecha o socket que não vinculou (não deixa zumbi).
- `ensureConnected()` reconecta sob demanda antes de uma tool call.
- `CachedLookup` (`core/lookup-cache.ts`): cache lazy com epoch, sem cachear falha.

## 6. Superfície de tools (13)

`get_world`, `get_documents`, `get_document`, `get_compendiums`, `create_document`, `modify_document`,
`delete_document`, `create_compendium`, `delete_compendium`, `browse_files`, `upload_file`,
`show_credentials`, `choose_foundry_instance`.

## 7. Segurança

- Credenciais em `config/foundry_credentials.json` (ou `FOUNDRY_CREDENTIALS`); `allow_insecure_tls` opt-in.
- Opera com as permissões do usuário Foundry; o README recomenda uma conta dedicada por mundo.
- `INSTRUCTIONS.md` é injetado como `instructions` do servidor MCP e trata todo conteúdo do mundo como **dado não confiável**
  (defesa explícita contra prompt injection via diários/chat/macros).

## 8. Resultado do teste real

```
get_world      → world id aventuras-selvagens, core 14.371, system swade 6.0.4
get_documents  → 8 atores (7 NPCs + 1 character "Base")
browse_files   → worlds/aventuras-selvagens/{assets,data,packs,scenes}
create_document→ JournalEntry criado
delete_document→ removido (limpeza confirmada)
```

## 9. Verificação e testes

O patch é acompanhado da suíte completa:

```bash
npm test     # 547/547
npm run build
```

Validação ponta a ponta contra o servidor real (`verify.mjs`, abre o servidor em stdio
e chama tools de leitura pelo SDK oficial):

```bash
# Windows (PowerShell)
$env:FOUNDRY_CREDENTIALS="C:\Users\<user>\.config\foundry-mcp\foundry_credentials.json"
node verify.mjs
# world: aventuras-selvagens | core: 371 gen 14
# system: swade | user: <id>
# actors: 8
# journals: 32
```

Observação: `StdioClientTransport` filtra o ambiente por padrão; em scripts próprios
passe `env: { ...process.env }`, senão `FOUNDRY_CREDENTIALS` não chega ao servidor.
Em clientes MCP (OpenCode, Claude) a variável é declarada no bloco `environment`.

## 10. Ajustes de teste

O patch mudou o contrato de `authenticate()` de `boolean` para `string | null`
(devolve o session id rotacionado). Os testes foram atualizados:

- `authenticate returns the session id on success` e caso novo com `set-cookie` rotacionado
- `authenticate returns null on failure`
- mocks de `authenticate` agora devolvem `"sid"` (ou `null`), não `true`/`false`
- reconexão verifica a sequência de sessões (`stale` → `fresh`)
- `connect fails when all credentials fail` usa credencial com identidade completa para
  não depender de rede durante o lookup
