# Keycloak

<a id="complete-example-keycloak-with-pkce-and-group-mapping"></a>

## Exemplo completo: Keycloak com PKCE e mapeamento de grupos

Este exemplo mostra uma integração completa do Keycloak com o Superset, incluindo:

* **PKCE** (Proof Key for Code Exchange) sobre um cliente confidencial
* **Mapeamento de grupos para papéis**: grupos do Keycloak são mapeados para papéis do Superset a cada login (`AUTH_ROLES_SYNC_AT_LOGIN`)
* **Controle de acesso**: usuários que se autenticam com sucesso, mas não pertencem a nenhum grupo mapeado, são recusados com uma mensagem explícita, em vez de entrarem silenciosamente
* **Logout único** (RP-Initiated Logout): sair do Superset também encerra a sessão SSO do Keycloak, usando `id_token_hint`
* **Deep links**: após o login, os usuários voltam para a página que pediram originalmente

Para as configurações genéricas de OAuth2 em que este exemplo se baseia, veja [Configuração customizada de OAuth2](../configuration/configuring-superset.md#custom-oauth2-configuration).

<a id="prerequisites"></a>

## Pré-requisitos

<a id="superset-image"></a>

### Imagem do Superset

O pacote [`Authlib`](https://authlib.org/) (versão 1.2 ou superior) precisa estar instalado na imagem do Superset. Prefira construir uma imagem customizada a instalá-lo na inicialização do contêiner.

<a id="1-keycloak-client-settings"></a>

### 1. Configurações do cliente no Keycloak

Crie um cliente OIDC confidencial (ex.: `my_superset_clientid`) com:

* **Valid redirect URIs**: `https://<superset-host>/oauth-authorized/keycloak`
* **Valid post logout redirect URIs**: o valor exato de `SUPERSET_PUBLIC_URL` (veja [Configuração do Helm chart](#helm-chart-configuration)), ex.: `https://<superset-host>/`. O Keycloak rejeita o redirecionamento de logout se não corresponder.

<a id="2-enable-pkce"></a>

### 2. Habilite o PKCE

Defina **Proof Key for Code Exchange Code Challenge Method** como **S256** em:

`Clients -> my_superset_clientid -> Advanced -> Advanced settings`

<a id="3-expose-group-membership-in-the-userinfo-response"></a>

### 3. Exponha os grupos do usuário na resposta de userinfo

> **Atenção:** o Keycloak **não** expõe uma claim `groups` por padrão. Sem este mapper, todos os usuários serão recusados com "no authorized group", mesmo que estejam corretamente atribuídos no Keycloak.

Adicione um mapper **Group Membership** ao cliente:

`Clients -> my_superset_clientid -> Client scopes -> my_superset_clientid-dedicated -> Add mapper -> By configuration -> Group Membership`

* **Token Claim Name**: `groups`
* **Full group path**: **OFF** — caso contrário, os grupos vêm como `/my_superset_clientid_admin` (com barra no início) e o mapeamento de papéis falha silenciosamente
* **Add to userinfo**: **ON**
* **Add to ID token** / **Add to access token**: podem ficar **OFF** — os grupos são lidos só do endpoint userinfo, e tokens menores mantêm o cookie de sessão do Superset abaixo do limite de tamanho do navegador (o `id_token` é guardado na sessão para o logout)

<a id="4-create-the-groups"></a>

### 4. Crie os grupos

Garanta que os grupos a seguir existam no Keycloak e que os usuários estejam em pelo menos um deles:

* `<my_superset_clientid>_admin`
* `<my_superset_clientid>_alpha`
* `<my_superset_clientid>_gamma`
* `<my_superset_clientid>_public`

O mapeamento entre grupos do Keycloak e papéis do Superset é definido por `AUTH_ROLES_MAPPING` na configuração abaixo. Usuários que não pertencem a nenhum dos grupos mapeados veem uma página explícita de acesso negado, sem entrar.

> **Nota:** este exemplo renderiza páginas de erro diretamente no callback OAuth, em vez de usar mensagens `flash()` do Flask seguidas de redirecionamento. Dependendo da versão do Superset, a página de login em React pode nem exibir mensagens flash (elas foram removidas na 6.1 e depois restauradas); nesse caso, um `flash()` + redirecionamento falha silenciosamente e o usuário fica pulando entre o Superset e o Keycloak (cuja sessão SSO continua ativa) sem explicação. Uma resposta renderizada diretamente funciona em todas as versões. O padrão de herdar de `AuthOAuthView` depende de a rota de callback `/oauth-authorized/<provider>` ser atendida pelo Flask-AppBuilder — confira na sua versão de destino, pois os pontos de extensão do fluxo de login evoluem.

> **Nota:** o formato da URL do issuer depende da versão do Keycloak. Distribuições legadas (baseadas em Wildfly, < 17) usam `https://<keycloak-host>/auth/realms/<REALM>`, enquanto as modernas (baseadas em Quarkus) usam `https://<keycloak-host>/realms/<REALM>` — sem o prefixo `/auth`.

<a id="kubernetes-secret"></a>

## Secret do Kubernetes

Crie um Secret com as credenciais OIDC, para que elas nunca apareçam nos seus values do Helm (e, portanto, nunca acabem no Git):

```bash
kubectl create secret generic superset-oidc \
  --namespace superset \
  --from-literal=CLIENT_ID='my_superset_clientid' \
  --from-literal=CLIENT_SECRET='xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx' \
  --from-literal=OIDC_ISSUER='https://mykeycloak.example.com/realms/MYREALM'
```

Em um fluxo GitOps, prefira provisionar esse Secret pelo seu ferramental de gestão de segredos (ex.: External Secrets Operator, Sealed Secrets), em vez de criá-lo de forma imperativa.

<a id="helm-chart-configuration"></a>

## Configuração do Helm chart

Referencie o Secret com `envFromSecrets`, em vez de colocar os valores em `extraSecretEnv`. A URL pública do Superset não é segredo e é definida com `extraEnv`:

```yaml
envFromSecrets:
  - superset-oidc

extraEnv:
  # Externally reachable base URL of Superset, used as the post-logout redirect.
  # Must match "Valid post logout redirect URIs" on the Keycloak client exactly.
  SUPERSET_PUBLIC_URL: 'https://superset.example.com/'

configOverrides:
  enable_proxy_fix: |
    # Required when Superset runs behind an ingress / reverse proxy terminating TLS.
    # Without it, the login redirect_uri is generated with http:// and Keycloak
    # rejects the authorization request.
    ENABLE_PROXY_FIX = True

  enable_oauth: |
    import logging
    import os
    from urllib.parse import urlencode

    import jwt
    from flask import redirect, request, session
    from flask_appbuilder import expose
    from flask_appbuilder.security.manager import AUTH_OAUTH
    from flask_appbuilder.security.views import AuthOAuthView
    from flask_appbuilder.utils.base import get_safe_redirect
    from flask_login import login_user
    from markupsafe import escape
    from superset.security import SupersetSecurityManager

    log = logging.getLogger(__name__)

    AUTH_TYPE = AUTH_OAUTH
    AUTH_USER_REGISTRATION = True
    AUTH_ROLES_SYNC_AT_LOGIN = True
    AUTH_USER_REGISTRATION_ROLE = None

    PROVIDER_NAME = 'keycloak'
    # Fail fast at startup if a required setting is missing
    CLIENT_ID = os.environ['CLIENT_ID']
    CLIENT_SECRET = os.environ['CLIENT_SECRET']
    OIDC_ISSUER = os.environ['OIDC_ISSUER']
    # Fixed, externally configured URL: deriving it from the incoming request
    # breaks behind most ingresses (internal host name, http scheme).
    SUPERSET_PUBLIC_URL = os.environ['SUPERSET_PUBLIC_URL']
    OIDC_BASE_URL = f'{OIDC_ISSUER}/protocol/openid-connect'
    OIDC_METADATA_URL = f'{OIDC_ISSUER}/.well-known/openid-configuration'
    OIDC_USERINFO_URL = f'{OIDC_BASE_URL}/userinfo'
    OIDC_LOGOUT_URL = f'{OIDC_BASE_URL}/logout'

    OAUTH_PROVIDERS = [
        {
            'name': PROVIDER_NAME,
            'token_key': 'access_token',
            'icon': 'fa-circle-o',
            'remote_app': {
                # Authorization and token endpoints are discovered from the metadata
                'server_metadata_url': OIDC_METADATA_URL,
                'api_base_url': OIDC_BASE_URL,
                'client_id': CLIENT_ID,
                'client_secret': CLIENT_SECRET,
                'client_kwargs': {
                    'scope': 'openid email profile',
                    # Authlib reads the PKCE method from client_kwargs and then sends
                    # code_challenge on authorize and code_verifier on token exchange.
                    'code_challenge_method': 'S256',
                    # Seconds; applies to every call to Keycloak (metadata, token, userinfo)
                    # so an unresponsive IdP cannot hang web workers.
                    'default_timeout': 10,
                },
            },
        }
    ]

    # Keycloak group -> Superset role mapping.
    # Make sure these groups exist in Keycloak (see Prerequisites).
    AUTH_ROLES_MAPPING = {
        f'{CLIENT_ID}_admin': ['Admin'],
        f'{CLIENT_ID}_alpha': ['Alpha'],
        f'{CLIENT_ID}_gamma': ['Gamma'],
        f'{CLIENT_ID}_public': ['Public'],
    }


    def error_page(title, message, login_url, status):
        # Rendered directly instead of flash() + redirect (see the note in Prerequisites).
        return (
            '<html><body style="font-family: sans-serif; text-align: center; margin-top: 10%">'
            f'<h2>{escape(title)}</h2>'
            f'<p>{escape(message)}</p>'
            f'<p>Contact your administrator, then <a href="{escape(login_url)}">try again</a>.</p>'
            '</body></html>',
            status,
        )


    class CustomOAuthView(AuthOAuthView):
        # Override the logout method to also terminate the Keycloak SSO session
        # (OIDC RP-Initiated Logout). The id_token stored at login time is passed
        # as id_token_hint so Keycloak can identify the session without prompting.
        @expose('/logout/', methods=['GET', 'POST'])
        def logout(self):
            id_token = session.get('oidc_id_token')
            super().logout()
            session.clear()
            params = {
                'client_id': CLIENT_ID,
                'post_logout_redirect_uri': SUPERSET_PUBLIC_URL,
            }
            if id_token:
                params['id_token_hint'] = id_token
            # urlencode() percent-encodes the values, as required for query parameters
            return redirect(f'{OIDC_LOGOUT_URL}?{urlencode(params)}')

        # Override the callback to reject users without an authorized group
        @expose('/oauth-authorized/<provider>')
        def oauth_authorized(self, provider):
            login_url = self.appbuilder.get_url_for_login
            sm = self.appbuilder.sm
            if provider not in sm.oauth_remotes:
                return error_page('Sign-in failed', 'Unknown provider.', login_url, 404)

            # Any failure while talking to Keycloak or provisioning the user
            # renders an error page instead of an HTTP 500.
            try:
                # Step 1: exchange the authorization code for tokens
                # (Authlib verifies the state and sends the PKCE code verifier)
                resp = sm.oauth_remotes[provider].authorize_access_token()

                # Step 2: fetch user info, including groups, from the OIDC provider
                userinfo = sm.get_oauth_user_info(provider, resp)
                role_keys = userinfo.get('role_keys', [])
                known_groups = [g for g in role_keys if g in AUTH_ROLES_MAPPING]

                # Step 3: reject users who are not in any mapped group
                if not known_groups:
                    log.warning(
                        'Login rejected for user %s: no authorized group, groups received: %s',
                        userinfo.get('username'),
                        role_keys,
                    )
                    return error_page(
                        'Access denied',
                        'Your account is not a member of any authorized group.',
                        login_url,
                        403,
                    )

                # Step 4: create or update the user in the database with their roles
                userinfo['role_keys'] = known_groups
                user = sm.auth_user_oauth(userinfo)
            except Exception:
                log.exception('OAuth callback failed for provider %s', provider)
                return error_page(
                    'Sign-in failed',
                    'An error occurred while signing in with the identity provider.',
                    login_url,
                    500,
                )

            if user is None:
                log.warning('auth_user_oauth returned None for user %s', userinfo.get('username'))
                return error_page(
                    'Access denied',
                    'Your account could not be provisioned.',
                    login_url,
                    403,
                )

            # Step 5: keep the id_token for RP-Initiated Logout, log in and
            # redirect to the originally requested page, if any
            session['oidc_id_token'] = resp.get('id_token')
            login_user(user, remember=False)
            return redirect(self._next_url_from_state())

        def _next_url_from_state(self):
            # Flask-AppBuilder's login view stores the "next" URL in a JWT passed
            # through the OAuth state parameter.
            try:
                state = jwt.decode(
                    request.args['state'], session['oauth_state'], algorithms=['HS256']
                )
                return get_safe_redirect(state['next'][0])
            except (jwt.InvalidTokenError, KeyError, IndexError):
                return self.appbuilder.get_url_for_index


    class CustomSsoSecurityManager(SupersetSecurityManager):
        # Override the default OAuth view with our custom one
        authoauthview = CustomOAuthView

        # Fetch groups from the userinfo endpoint and expose them as role_keys
        # for AUTH_ROLES_MAPPING. Only the username is logged: the full userinfo
        # payload contains personal data (email, name).
        def get_oauth_user_info(self, provider, response):
            if provider == PROVIDER_NAME:
                me = self.oauth_remotes[provider].get(OIDC_USERINFO_URL)
                me.raise_for_status()
                data = me.json()
                log.debug('Received userinfo for user %s', data.get('preferred_username'))

                # Requires the "Group Membership" mapper on the Keycloak client
                # (see Prerequisites), with "Full group path" disabled.
                return {
                    'username': data.get('preferred_username'),
                    'email': data.get('email'),
                    'first_name': data.get('given_name'),
                    'last_name': data.get('family_name'),
                    'role_keys': data.get('groups', []),
                }
            return super().get_oauth_user_info(provider, response)


    # Set our custom security manager
    CUSTOM_SECURITY_MANAGER = CustomSsoSecurityManager
```

> **Nota da tradução:** os textos exibidos ao usuário dentro do código (`'Access denied'`, `'Sign-in failed'` etc.) podem ser traduzidos livremente para português na sua implantação.

<a id="troubleshooting"></a>

## Solução de problemas

| Sintoma | Causa provável |
| --- | --- |
| Todos os usuários são recusados com "no authorized group", e o log mostra `groups received: []` | O mapper **Group Membership** não existe no cliente do Keycloak, ou **Add to userinfo** está desabilitado |
| O log mostra `groups received: ['/my_superset_clientid_admin']` (barra no início) | **Full group path** está habilitado no mapper — desligue-o |
| Erro do Keycloak `Invalid parameter: redirect_uri` no login | O `redirect_uri` foi gerado como `http://` atrás do ingress — defina `ENABLE_PROXY_FIX = True`; confira também as **Valid redirect URIs** do cliente |
| Erro do Keycloak `Invalid redirect uri` no logout | `SUPERSET_PUBLIC_URL` não corresponde exatamente a uma entrada de **Valid post logout redirect URIs** (atenção à barra final) |
| Página "Sign-in failed", e o log mostra `mismatching_state` | O cookie de sessão se perdeu entre o redirecionamento ao Keycloak e o callback — confira se `SESSION_COOKIE_SECURE` / `SESSION_COOKIE_SAMESITE` servem ao seu ambiente e se o cookie não está grande demais (veja as configurações do mapper nos Pré-requisitos) |
| `404` no endpoint de token ou de autenticação | Caminho de issuer errado para a sua versão do Keycloak — confira o prefixo `/auth` (veja a nota nos Pré-requisitos) |
