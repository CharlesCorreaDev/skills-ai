<a id="network-and-security-settings"></a>

# Configurações de rede e segurança

## CORS

> **Nota:** em versões do Superset anteriores à `5.x`, é preciso instalar o `flask-cors` com `pip install flask-cors` para habilitar o suporte a CORS.

As seguintes chaves do `superset_config.py` configuram o CORS:

- `ENABLE_CORS`: precisa ser `True` para habilitar o CORS
- `CORS_OPTIONS`: opções repassadas ao Flask-CORS
  ([documentação](https://flask-cors.readthedocs.io/en/latest/api.html#extension))

<a id="http-headers"></a>

## Cabeçalhos HTTP

O Superset inclui o [flask-talisman](https://pypi.org/project/talisman/),
que se descreve como uma pequena extensão Flask que define cabeçalhos HTTP que ajudam a
proteger contra alguns problemas comuns de segurança em aplicações web.

<a id="html-embedding-of-dashboards-and-charts"></a>

## Incorporação de dashboards e gráficos em HTML

Há duas formas de incorporar um dashboard: usando o [SDK](https://www.npmjs.com/package/@superset-ui/embedded-sdk) ou incorporando um link direto. No segundo caso, qualquer pessoa que conheça o link consegue acessar o dashboard.

<a id="embedding-a-public-direct-link-to-a-dashboard"></a>

### Incorporando um link direto público para um dashboard

Isso funciona alterando primeiro a content security policy (CSP) do [flask-talisman](https://github.com/GoogleCloudPlatform/flask-talisman) para permitir que certos domínios exibam conteúdo do Superset. Depois, um dashboard pode se tornar publicamente acessível, ou seja, **contornando a autenticação**. Uma vez público, a URL do dashboard pode ser colocada em um iframe no HTML de outro site.

<a id="changing-flask-talisman-csp"></a>

#### Alterando a CSP do flask-talisman

Adicione ao `superset_config.py` a seção `TALISMAN_CONFIG` inteira do `config.py` e inclua uma seção `frame-ancestors`:

```python
TALISMAN_ENABLED = True
TALISMAN_CONFIG = {
    "content_security_policy": {
    ...
 "frame-ancestors": ["*.my-domain.com", "*.another-domain.com"],
    ...
```

Reinicie o Superset para essa mudança de configuração ter efeito.

<a id="making-a-dashboard-public"></a>

#### Tornando um dashboard público

Há duas abordagens para tornar dashboards acessíveis publicamente:

**Opção 1: acesso baseado em datasets (mais simples)**

1. Defina `PUBLIC_ROLE_LIKE = "Public"` no `superset_config.py`
2. Dê ao papel Public acesso aos datasets relevantes (Menu → Security → List Roles → Public)
3. Todos os dashboards publicados que usam esses datasets ficam visíveis para usuários anônimos

**Opção 2: acesso no nível do dashboard (controle seletivo)**

1. Defina `PUBLIC_ROLE_LIKE = "Public"` no `superset_config.py`
2. Adicione a [feature flag](feature-flags.md) `'ENABLE_VIEWERS': True`
3. Edite as propriedades de cada dashboard e adicione o sujeito do papel "Public" como visualizador
4. Só os dashboards publicados com o sujeito do papel Public atribuído explicitamente ficam visíveis para usuários anônimos

Veja a [documentação do papel Public](../security/security.md#public) para mais detalhes.

<a id="embedding-a-public-dashboard"></a>

#### Incorporando um dashboard público

Agora qualquer pessoa pode acessar diretamente a URL do dashboard. Você pode incorporá-lo em um iframe assim:

```html
<iframe
  width="600"
  height="400"
  seamless
  frameborder="0"
  scrolling="no"
  src="https://superset.my-domain.com/superset/dashboard/10/?standalone=1&height=400"
>
</iframe>
```

<a id="embedding-a-chart"></a>

#### Incorporando um gráfico

O código de incorporação de um gráfico pode ser gerado na tela de edição do gráfico, clicando no canto superior direito em `...` > `Share` > `Embed code`

<a id="enabling-embedding-via-the-sdk"></a>

### Habilitando a incorporação via SDK

Clicar em `...`, ao lado de `EDIT DASHBOARD`, no canto superior direito da página do dashboard, deve abrir um menu com a opção "Embed dashboard".

Para habilitar essa opção, adicione a linha a seguir ao arquivo `.env`:

```text
SUPERSET_FEATURE_EMBEDDED_SUPERSET=true
```

<a id="hiding-the-logout-button-in-embedded-contexts"></a>

### Ocultando o botão de logout em contextos incorporados

Quando o Superset é incorporado em uma aplicação que gerencia a autenticação via SSO (OAuth2, SAML ou JWT), o botão de logout deve ficar oculto, já que a sessão é gerenciada pela aplicação pai.

Para ocultar o botão de logout em contextos incorporados, adicione ao `superset_config.py`:

```python
FEATURE_FLAGS = {
    "DISABLE_EMBEDDED_SUPERSET_LOGOUT": True,
}
```

Essa flag só oculta o botão de logout quando o Superset detecta que está rodando dentro de um iframe. Usuários que acessam o Superset diretamente (sem incorporação) continuam vendo o botão de logout, qualquer que seja essa configuração.

> **Nota:** ao incorporar com SSO, defina também `SESSION_COOKIE_SAMESITE = 'None'` e `SESSION_COOKIE_SECURE = True`. Veja a [documentação de segurança](../security/securing_superset.md) para detalhes.

<a id="csrf-settings"></a>

## Configurações de CSRF

Da mesma forma, o [flask-wtf](https://flask-wtf.readthedocs.io/en/0.15.x/config/) é usado para gerenciar
algumas configurações de CSRF. Se você precisar isentar endpoints de CSRF (por exemplo, se estiver
rodando um endpoint customizado de postback de autenticação), adicione os endpoints a `WTF_CSRF_EXEMPT_LIST`:

<a id="ssh-tunneling"></a>

## Túnel SSH

1. Ative a feature flag
   - Mude [`SSH_TUNNELING`](https://github.com/apache/superset/blob/eb8386e3f0647df6d1bbde8b42073850796cc16f/superset/config.py#L489) para `True`
   - Se quiser mais segurança ao estabelecer o túnel, permitimos sobrescrever a classe `SSHTunnelManager` [aqui](https://github.com/apache/superset/blob/eb8386e3f0647df6d1bbde8b42073850796cc16f/superset/config.py#L507)
   - Você também pode definir o [`SSH_TUNNEL_LOCAL_BIND_ADDRESS`](https://github.com/apache/superset/blob/eb8386e3f0647df6d1bbde8b42073850796cc16f/superset/config.py#L508), o endereço do host em que o túnel ficará acessível na sua VPC

2. Crie o banco com o túnel SSH habilitado
   - Com a feature flag habilitada, você verá a opção de túnel SSH.
   - Clique na opção para habilitar o túnel SSH e adicione as credenciais.
     - O Superset permite dois tipos de autenticação (básica + chave privada). Essas credenciais devem vir do seu provedor de serviço.

3. Verifique se os dados estão fluindo
   - Com o túnel SSH habilitado, vá ao SQL Lab e escreva uma consulta para verificar se os dados estão chegando corretamente.

## Domain sharding

> **Nota:** o domain sharding está descontinuado desde o Superset 5.0.0 e será removido no Superset 6.0.0. Habilite o HTTP2 para manter mais conexões abertas por domínio.

O Chrome permite até 6 conexões abertas por domínio ao mesmo tempo. Quando há mais de 6 gráficos no
dashboard, muitas vezes as requisições ficam em fila esperando o próximo socket disponível.
O [PR 5039](https://github.com/apache/superset/pull/5039) adicionou domain sharding ao Superset,
e esse recurso só é habilitado por configuração (por padrão o Superset não permite
requisições entre domínios).

Adicione a seguinte configuração ao seu arquivo `superset_config.py`:

- `SUPERSET_WEBSERVER_DOMAINS`: lista de hostnames permitidos para o recurso de domain sharding.

Crie os shards de domínio como subdomínios do domínio principal para que a autorização
funcione corretamente nos novos domínios. Por exemplo:

- `SUPERSET_WEBSERVER_DOMAINS=['superset-1.mydomain.com','superset-2.mydomain.com','superset-3.mydomain.com','superset-4.mydomain.com']`

ou adicione a configuração a seguir ao `superset_config.py` se os shards não forem subdomínios do domínio principal.

- `SESSION_COOKIE_DOMAIN = '.mydomain.com'`

## Middleware

O Superset permite adicionar seu próprio middleware. Para isso, atualize a chave
`ADDITIONAL_MIDDLEWARE` no seu `superset_config.py`. `ADDITIONAL_MIDDLEWARE` deve ser uma lista
das suas classes de middleware adicionais.

Por exemplo, para usar `AUTH_REMOTE_USER` atrás de um servidor proxy como o nginx, é preciso adicionar uma
classe de middleware simples que copie o valor de `HTTP_X_PROXY_REMOTE_USER` (ou de qualquer outro cabeçalho customizado
do proxy) para a variável de ambiente `REMOTE_USER` do Gunicorn.
