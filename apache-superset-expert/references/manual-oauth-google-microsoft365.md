# Manual: login com Google e Microsoft 365 (Entra ID) no Apache Superset

Objetivo: usuários entram no Superset com a conta Google (Workspace/Gmail) ou Microsoft 365 (Entra ID, antigo Azure AD), com papéis atribuídos automaticamente.

Fontes: `docs-ptbr/admin-docs/configuration/configuring-superset.md` (§ OAuth2, PKCE, `AUTH_ROLES_MAPPING`), `admin-docs/security/oauth.md` (exemplo completo com Keycloak: padrão de view customizada, logout único, solução de problemas), `api/autenticacao.md`.

> [!NOTE]
> Os trechos específicos de Google e Azure abaixo seguem o padrão do Flask-AppBuilder (FAB) e a configuração genérica OIDC da doc. **Valide na sua versão do Superset/FAB** (nomes de claims e `oauth_user_info` mudam). Teste primeiro em homologação.

## 0. Pré-requisitos comuns
1. **HTTPS** público (`https://superset.suaempresa.com.br`). Atrás de proxy/ingress: `ENABLE_PROXY_FIX = True` (senão o `redirect_uri` sai `http://` e o provedor recusa).
2. **Authlib ≥ 1.2** na imagem do Superset (prefira imagem customizada a instalar no boot):
   ```bash
   pip install "Authlib>=1.2"
   ```
3. **URL de redirecionamento** (o nome do provedor faz parte dela): `https://<host>/oauth-authorized/<nome-do-provedor>` → `.../oauth-authorized/google` e `.../oauth-authorized/azure`.
4. **Segredos fora do código:** leia `client_id`/`client_secret` de variáveis de ambiente/Secret do Kubernetes. Nunca commite.
5. `SECRET_KEY` forte e fixo no Superset.
6. Mantenha **uma conta admin local** (login por senha) para recuperação — se o OAuth quebrar, você não fica trancado. Atenção: com `AUTH_TYPE = AUTH_OAUTH` o login por senha some da tela; crie o admin antes (`superset fab create-admin`) e teste um fallback (ex.: segunda instância/`AUTH_DB` temporário).

## 1. Google

### 1.1 No Google Cloud Console
1. Projeto → **APIs e serviços → Tela de consentimento OAuth**: tipo **Interno** (só Workspace da empresa) ou Externo; preencha nome, e-mail de suporte.
2. **Credenciais → Criar credenciais → ID do cliente OAuth** → tipo **Aplicativo da Web**.
3. **URIs de redirecionamento autorizados:** `https://<host>/oauth-authorized/google`.
4. Copie **Client ID** e **Client Secret**. Escopos: `openid email profile`.

### 1.2 `superset_config.py`
```python
import os
from flask_appbuilder.security.manager import AUTH_OAUTH

AUTH_TYPE = AUTH_OAUTH
ENABLE_PROXY_FIX = True

OAUTH_PROVIDERS = [
    {
        "name": "google",
        "icon": "fa-google",
        "token_key": "access_token",
        "remote_app": {
            "client_id": os.environ["GOOGLE_CLIENT_ID"],
            "client_secret": os.environ["GOOGLE_CLIENT_SECRET"],
            "server_metadata_url": "https://accounts.google.com/.well-known/openid-configuration",
            "client_kwargs": {"scope": "openid email profile"},
            "code_challenge_method": "S256",   # PKCE recomendado
        },
    }
]

AUTH_USER_REGISTRATION = True               # cria o usuário no 1º login
AUTH_USER_REGISTRATION_ROLE = "Gamma"       # menor privilégio útil; nunca Admin
AUTH_ROLES_SYNC_AT_LOGIN = True
```
(Alternativa clássica do FAB, sem `server_metadata_url`: `api_base_url="https://www.googleapis.com/oauth2/v2/"`, `access_token_url="https://accounts.google.com/o/oauth2/token"`, `authorize_url="https://accounts.google.com/o/oauth2/auth"`, `jwks_uri="https://www.googleapis.com/oauth2/v3/certs"`.)

### 1.3 Restringir ao domínio da empresa
- Melhor: tela de consentimento **Interna** (só Workspace da organização).
- Reforço no Superset: recuse e-mails fora do domínio num `CustomSsoSecurityManager` (veja §3).

### 1.4 Papéis por grupo (Google)
O Google **não envia grupos** no login. Opções: (a) papel padrão único (`AUTH_USER_REGISTRATION_ROLE`) e ajuste manual de papéis/grupos no Superset; (b) consultar a API Admin SDK Directory num `CustomSsoSecurityManager` (exige conta de serviço e delegação de domínio); (c) usar o Entra/Keycloak como IdP federado se precisa de grupos.

## 2. Microsoft 365 (Entra ID)

### 2.1 No portal Entra (portal.azure.com → Microsoft Entra ID)
1. **Registros de aplicativo → Novo registro**: nome `Superset`; tipo de conta **Apenas este diretório** (single-tenant, recomendado); **URI de redirecionamento** (plataforma *Web*): `https://<host>/oauth-authorized/azure`.
2. Anote **ID do aplicativo (cliente)** e **ID do diretório (tenant)**.
3. **Certificados e segredos → Novo segredo do cliente**: copie o **Valor** (aparece uma vez) e anote a validade (renovar antes de expirar!).
4. **Permissões de API:** Microsoft Graph → delegadas: `openid`, `email`, `profile`, `User.Read` → **Conceder consentimento do administrador**.
5. **Papéis do aplicativo (App roles)** — para mapear permissões: crie `superset_admin`, `superset_alpha`, `superset_gamma`; em **Aplicativos empresariais → Superset → Usuários e grupos**, atribua usuários/grupos aos papéis. Eles chegam na claim `roles` do ID token. (Alternativa: **Configuração de token → Adicionar declaração de grupos**; chegam como GUIDs e exigem mapear GUID → papel; com muitos grupos o Entra envia "overage" e a claim some.)
6. Em **Aplicativos empresariais → Propriedades**: **Atribuição obrigatória = Sim** para só liberar quem foi atribuído.

### 2.2 `superset_config.py`
```python
import os
from flask_appbuilder.security.manager import AUTH_OAUTH

TENANT = os.environ["AZURE_TENANT_ID"]
AUTH_TYPE = AUTH_OAUTH
ENABLE_PROXY_FIX = True

OAUTH_PROVIDERS = [
    {
        "name": "azure",
        "icon": "fa-windows",
        "token_key": "access_token",
        "remote_app": {
            "client_id": os.environ["AZURE_CLIENT_ID"],
            "client_secret": os.environ["AZURE_CLIENT_SECRET"],
            "server_metadata_url": f"https://login.microsoftonline.com/{TENANT}/v2.0/.well-known/openid-configuration",
            "client_kwargs": {"scope": "openid email profile"},
            "code_challenge_method": "S256",
        },
    }
]

AUTH_USER_REGISTRATION = True
AUTH_USER_REGISTRATION_ROLE = "Public"      # quem não tiver papel mapeado não vê nada
AUTH_ROLES_SYNC_AT_LOGIN = True
AUTH_ROLES_MAPPING = {                      # valor da claim `roles` → papéis do Superset
    "superset_admin": ["Admin"],
    "superset_alpha": ["Alpha"],
    "superset_gamma": ["Gamma"],
}
```
> `AUTH_ROLES_MAPPING` usa os `role_keys` que o gerenciador de segurança devolve. Se na sua versão o provedor `azure` do FAB não repassar `roles`, use o §3 para devolver `role_keys` a partir da claim.
> Use `/{TENANT}/` (ID do diretório) em vez de `common`: `common` aceita contas pessoais/qualquer tenant.

## 3. Gerenciador de segurança customizado (domínio, claims, papéis)
`custom_sso_security_manager.py` ao lado do `superset_config.py`:
```python
import logging
from superset.security import SupersetSecurityManager

ALLOWED_DOMAINS = {"suaempresa.com.br"}
log = logging.getLogger(__name__)

class CustomSsoSecurityManager(SupersetSecurityManager):
    def oauth_user_info(self, provider, response=None):
        remote = self.oauth_remotes[provider]
        if provider == "google":
            me = remote.get("https://openidconnect.googleapis.com/v1/userinfo").json()
            email = me.get("email", "")
            if me.get("hd") not in ALLOWED_DOMAINS and email.split("@")[-1] not in ALLOWED_DOMAINS:
                log.warning("Login Google recusado: domínio não permitido")
                return {}
            return {"username": email, "email": email,
                    "first_name": me.get("given_name", ""), "last_name": me.get("family_name", "")}
        if provider == "azure":
            claims = remote.parse_id_token(response) if response else {}
            email = claims.get("email") or claims.get("preferred_username", "")
            return {"username": email, "email": email,
                    "first_name": claims.get("given_name", ""), "last_name": claims.get("family_name", ""),
                    "role_keys": claims.get("roles", [])}
        return super().oauth_user_info(provider, response)
```
No `superset_config.py`:
```python
from custom_sso_security_manager import CustomSsoSecurityManager
CUSTOM_SECURITY_MANAGER = CustomSsoSecurityManager
```
> Dependendo da versão, o método a sobrescrever é `get_oauth_user_info(self, provider, response)` (como no exemplo Keycloak de `security/oauth.md`) em vez de `oauth_user_info`. Veja o que a sua versão chama e retorna `{}`/`None` para negar.

## 4. Os dois juntos
`OAUTH_PROVIDERS` aceita vários itens: a tela de login mostra um botão por provedor. Com **um único** provedor, o Superset pula a escolha e redireciona direto; defina `LOGOUT_REDIRECT_URL` (ou view de logout customizada, `security/oauth.md`) para evitar re-login automático após sair.

## 5. Docker / Kubernetes
- **docker-compose:** coloque as variáveis em `docker/.env-local` (não versionar) e reinicie `superset`; rode `superset init` após mudar papéis.
- **Helm:** crie um Secret (`kubectl create secret generic superset-oauth --from-literal=GOOGLE_CLIENT_ID=... `) e injete via `extraEnvRaw`/`envFromSecret`; monte `superset_config.py` em `configOverrides`; instale Authlib em `bootstrapScript` ou, melhor, na imagem.

## 6. Integração com RLS e permissões
Após o login, o usuário recebe os papéis mapeados; combine com o [guia de RLS](guia-rls-controle-de-acesso.md): papel de dataset (camada A), viewers por grupo (B), RLS por região (C). Para Entra, mapeie App Roles como `superset_vendas_sul` → papel `acesso_vendas`.

## 7. Solução de problemas
| Sintoma | Causa provável / correção |
|---|---|
| `redirect_uri_mismatch` (Google) / `AADSTS50011` (Microsoft) | URI no console ≠ `https://<host>/oauth-authorized/<nome>`; confira `http` vs `https`, barra final e `ENABLE_PROXY_FIX = True` |
| `mismatching_state` / volta ao login em loop | Cookie de sessão perdido: ajuste `SESSION_COOKIE_SECURE=True`, `SESSION_COOKIE_SAMESITE="Lax"`, `SECRET_KEY` igual em todas as réplicas, sticky session/cache de sessão compartilhado |
| `AADSTS700016` / `AADSTS7000215` | Client ID errado / segredo expirado ou ID do segredo em vez do **Valor** |
| `AADSTS50105` | Usuário não atribuído ao app (atribuição obrigatória) |
| Usuário entra sem papel / só vê "Public" | `roles` ausente: confira App Roles atribuídos, `AUTH_ROLES_MAPPING`, `AUTH_ROLES_SYNC_AT_LOGIN` e se o gerenciador devolve `role_keys` |
| `No module named authlib` | Instale `Authlib>=1.2` na imagem |
| Login Google libera qualquer Gmail | Tela de consentimento Externa sem checagem de domínio: use Interna ou o filtro do §3 |
| API/scripts não conseguem logar | `/api/v1/security/login` não funciona com OAuth: use usuário de serviço local ou API key (`api/autenticacao.md`) |
| "Não consigo listar usuários" após criar admin via SSO | Rode `superset init` para sincronizar permissões |

## 8. Segurança (checklist)
- [ ] HTTPS, `SESSION_COOKIE_SECURE`, `SECRET_KEY` forte.
- [ ] Segredos em env/Secret; renovação do segredo Entra agendada (máx. 24 meses).
- [ ] `AUTH_USER_REGISTRATION_ROLE` com privilégio mínimo; Admin só via mapeamento explícito.
- [ ] Single-tenant (Entra) ou consentimento Interno (Google) + filtro de domínio.
- [ ] Atribuição obrigatória ativada no Entra.
- [ ] Conta admin local de emergência testada.
- [ ] Logs sem dados pessoais (não logue o userinfo completo).
