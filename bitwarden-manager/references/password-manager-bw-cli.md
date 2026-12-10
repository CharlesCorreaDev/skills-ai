# Password Manager CLI (`bw`) & Vault Management API (`bw serve`)

> Baseado em `https://bitwarden.com/help/cli/` e `https://bitwarden.com/help/vault-management-api/`.

## 1. Quando usar `bw` vs `bw serve`
- **`bw` CLI:** ideal para comandos pontuais, automação via MCP (`cli-bridge`), geração de senhas e scripts.
- **`bw serve`:** servidor REST local (`127.0.0.1:8087`) que mantém o cofre descriptografado em memória para integrações HTTP locais rápidas.

## 2. Configuração de Servidor & Autenticação
```bash
# Cloud US (padrão) / EU / Self-Hosted
bw config server https://vault.bitwarden.com
# bw config server https://vault.bitwarden.eu
# bw config server https://vault.sua-empresa.com

# Login interativo ou por API Key (automação)
bw login
bw login --apikey   # lê BW_CLIENTID e BW_CLIENTSECRET do ambiente

# Desbloquear sem expor senha no histórico:
export BW_SESSION="$(bw unlock --raw)"
```

> **Regra de ouro:** Nunca cole `BW_SESSION` ou a senha mestre no prompt do agente. Defina-os no ambiente do processo host ou no cofre de variáveis da IDE/MCP.

## 3. Leitura e Busca (`bw status`, `sync`, `list`, `get`)
```bash
bw status
bw sync
bw list items --search "github"
bw list folders
bw get item <ITEM_ID>
bw get username <ITEM_ID>
bw get totp <ITEM_ID>
# Só revele senha quando estritamente necessário:
bw get password <ITEM_ID>
```

## 4. Cadastro e Edição (`template` → `encode` → `create`/`edit`)
O `bw` exige JSON baseado em template e codificado em Base64 via `bw encode`:

```bash
# 1. Obter template oficial
bw get template item
bw get template item.login

# 2. Exemplo mínimo de payload JSON (Node.js / jq) para criar Login:
# {
#   "type": 1,
#   "name": "Staging API",
#   "notes": "Criado via bitwarden-manager",
#   "login": {
#     "username": "deploy-bot",
#     "password": "<SENHA_GERADA>",
#     "uris": [{ "match": null, "uri": "https://staging.example.com" }]
#   }
# }

# 3. Encodar e criar
echo '<JSON>' | bw encode | bw create item

# 4. Editar item existente (busque antes com bw get item <ID>, altere campos e envie):
echo '<JSON_ATUALIZADO>' | bw encode | bw edit item <ITEM_ID>
```

## 5. Exclusão & Trava
```bash
bw delete item <ITEM_ID>            # Move para a lixeira (reversível)
# bw delete item <ITEM_ID> -p       # Exclusão permanente — EXIGE confirmação explícita
bw lock                             # Trava o cofre ao encerrar
```

## 6. Geradores Oficiais (`bw generate`)
```bash
# Senha forte (24 chars, maiúsculas, minúsculas, números e símbolos)
bw generate --length 24 --uppercase --lowercase --numbers --special

# Passphrase (4 palavras separadas por hífen com número)
bw generate --passphrase --words 4 --separator "-" --includeNumber
```

## 7. Vault Management API (`bw serve`)
```bash
bw serve --hostname 127.0.0.1 --port 8087
```
- **Endpoints principais:**
  - `GET /status`
  - `POST /unlock` (`{ "password": "..." }`) · `POST /lock`
  - `POST /sync`
  - `GET /list/object/items?search=termo`
  - `GET /object/item/{id}` · `POST /object/item` · `PUT /object/item/{id}` · `DELETE /object/item/{id}`
  - `GET /generate?length=20&uppercase=true&numbers=true`
- **Alerta de segurança:** Após `POST /unlock`, `bw serve` não exige header de autenticação nas chamadas locais. Vincule **sempre** a `127.0.0.1` e bloqueie a porta `8087` para outros usuários/rede.
