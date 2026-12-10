# Secrets Manager (`bws`), SDKs & CI/CD

> Baseado em `https://bitwarden.com/help/secrets-manager-cli/`, `secrets-manager-sdk/`, `github-actions-integration/` e `gitlab-integration/`.

## 1. Por que Secrets Manager para Agentes de IA
O **Bitwarden Secrets Manager** foi projetado para automação, servidores e agentes de IA:
- Usa **Machine Accounts** com tokens (`BWS_ACCESS_TOKEN`) escopados por **Project** (menor privilégio).
- Mantém histórico de versões ao editar segredos.
- Não expõe o cofre pessoal humano.

## 2. Secrets Manager CLI (`bws`)
Defina `BWS_ACCESS_TOKEN` no ambiente antes de executar:

```bash
# Listar projetos e segredos
bws project list --output json
bws secret list --output json

# Ler segredo por UUID
bws secret get <SECRET_UUID>

# Criar segredo (use -- se o valor começar com '-')
bws secret create "API_KEY" -- "valor-aqui" <PROJECT_UUID> --note "Produção"

# Editar segredo (preserva versão anterior no histórico)
bws secret edit <SECRET_UUID> --value "novo-valor" --note "Rotacionado em 2026-12-10"

# Excluir segredo (irreversível — exigir confirmação explícita)
bws secret delete <SECRET_UUID>

# Injetar segredos em runtime sem gravar .env no disco
bws run -- npm start
```

## 3. Secrets Manager SDK (Node.js / TypeScript & Python)
### Node.js / TypeScript (`@bitwarden/sdk-napi`)
```typescript
import { BitwardenClient, DeviceType } from "@bitwarden/sdk-napi";

const client = new BitwardenClient({
  apiUrl: process.env.BW_API_URL ?? "https://api.bitwarden.com",
  identityUrl: process.env.BW_IDENTITY_URL ?? "https://identity.bitwarden.com",
  userAgent: "bitwarden-manager-agent",
  deviceType: DeviceType.SDK,
});

await client.auth().loginAccessToken(process.env.BWS_ACCESS_TOKEN!);
const secret = await client.secrets().get(process.env.SECRET_UUID!);
```

### Python (`bitwarden-sdk`)
```python
import os
from bitwarden_sdk import BitwardenClient, DeviceType, client_settings_from_dict

client = BitwardenClient(client_settings_from_dict({
    "apiUrl": os.getenv("BW_API_URL", "https://api.bitwarden.com"),
    "identityUrl": os.getenv("BW_IDENTITY_URL", "https://identity.bitwarden.com"),
    "deviceType": DeviceType.SDK,
    "userAgent": "bitwarden-manager-python",
}))
client.access_token_login(os.environ["BWS_ACCESS_TOKEN"])
secret = client.secrets().get(os.environ["SECRET_UUID"])
```

> **Endpoints Regionais / Self-Hosted:**
> - Cloud US: `https://api.bitwarden.com` / `https://identity.bitwarden.com`
> - Cloud EU: `https://api.bitwarden.eu` / `https://identity.bitwarden.eu`
> - Self-Hosted: `https://seu-dominio/api` / `https://seu-dominio/identity`

## 4. Integração CI/CD
### GitHub Actions (`bitwarden/sm-action@v3`)
```yaml
- name: Carregar segredos do Bitwarden Secrets Manager
  id: bw-secrets
  uses: bitwarden/sm-action@v3
  with:
    access_token: ${{ secrets.BW_ACCESS_TOKEN }}
    secrets: |
      <SECRET_UUID> > DATABASE_URL
```
- Os valores são mascarados automaticamente nos logs do GitHub Actions.

### GitLab CI/CD (`bws` + variável Masked)
1. Cadastre `BWS_ACCESS_TOKEN` em **Settings → CI/CD → Variables** com **Mask variable** ativado.
2. No job, baixe o binário `bws` e execute `bws run -- ./deploy.sh` ou `bws secret get <UUID> --output value`.
