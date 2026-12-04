<a id="embedding-superset"></a>

# Incorporando (embedding) o Superset

Dashboards do Superset podem ser incorporados diretamente em aplicações host usando o pacote `@superset-ui/embedded-sdk`.

> **Pré-requisitos**
>
> - A feature flag `EMBEDDED_SUPERSET` precisa estar habilitada.
> - O domínio de embedding e as origens permitidas precisam ser configurados por um administrador.

<a id="quick-start"></a>

## Início rápido

Instale o SDK:

```bash
npm install @superset-ui/embedded-sdk
```

Incorpore um dashboard:

```javascript
import { embedDashboard } from '@superset-ui/embedded-sdk';

embedDashboard({
  id: 'dashboard-uuid-here', // from Dashboard → Embed
  supersetDomain: 'https://superset.example.com',
  mountPoint: document.getElementById('superset-container'),
  fetchGuestToken: () => fetchTokenFromYourBackend(),
  dashboardUiConfig: {
    hideTitle: true,
    filters: { expanded: false },
  },
});
```

`fetchGuestToken` precisa retornar um **guest token** obtido pelo seu servidor, chamando o endpoint `/api/v1/security/guest_token/` do Superset com uma conta de serviço. Não chame esse endpoint a partir de código no navegador.

> **Veja também:** exemplos de emissão do guest token em PHP, Python, Rust, Go e Node.js em
> [API REST em 5 linguagens](../integracoes/api-rest.md), e um webhook emissor pronto no n8n em
> [n8n + API REST](../integracoes/n8n-api.md).

<a id="guest-data-access"></a>

## Acesso a dados por convidados

Guest tokens de embedding dão acesso às fontes de dados alcançáveis pelos dashboards
autorizados, e não a consultas do SQL Lab nem à execução de SQL ad hoc. Gráficos
não podem usar um datasource `query` do SQL Lab. Citar um gráfico ou dashboard autorizado
em uma requisição não dá ao convidado acesso a uma consulta armazenada, mesmo quando o
papel de convidado tem permissão de ler as tabelas subjacentes. Requisições a `/api/v1/explore/form_data`
e aos endpoints POST e GET de permalink do Explore
(`/api/v1/explore/permalink` e `/api/v1/explore/permalink/<key>`)
para um datasource de consulta não autorizado retornam HTTP 403, como requisições a datasets não autorizados.

<a id="chart-display-names"></a>

## Nomes de exibição nos gráficos

Gráficos de dashboard e chips de cross-filter usam os nomes de exibição configurados para colunas e métricas
mesmo quando quem visualiza não tem acesso direto ao dataset SQL subjacente. Isso
também vale para convidados de embedding. Defina o verbose name de uma coluna ou métrica salva
no editor de datasets, ou informe um rótulo customizado no editor do gráfico. Campos sem
nome de exibição configurado mantêm os nomes originais.

Para quem não tem acesso ao dataset, a API de datasets do dashboard fornece esses
nomes em `chart_display_labels`, indexados por ID do gráfico e depois pelo identificador do campo ou da métrica.
Quem tem acesso ao dataset usa o `verbose_map` existente; a API
omite `chart_display_labels` e pula as verificações por gráfico necessárias para gerá-lo.
Cada entrada contém rótulos dos controles de exibição salvos reconhecidos em um gráfico acessível
daquele dashboard. Campos usados só em filtros ou ordenação, partes internas de expressões e campos
do dataset ausentes desses controles são excluídos. Uma atualização do query context em segundo
plano não pode acrescentar rótulos de outros campos. Gráficos Table, AG Grid e
Handlebars excluem controles ocultos pelo modo de consulta salvo; o Handlebars
não usa métricas de porcentagem. As demais visualizações usam a lista compartilhada de
nomes de controles reconhecidos, sem verificar se o plugin renderiza cada
controle. Gráficos legados, criados via API ou importados podem, portanto, manter rótulos de
controles salvos não usados, como um `all_columns` esquecido em um gráfico de pizza. Identificadores
gerados como `__timestamp` mantêm seus rótulos de fallback existentes.
Os guest tokens precisam autorizar o dashboard e, quando há uma allowlist `datasets`,
o dataset SQL. Views semânticas não fornecem esse mapa.

Security managers customizados podem especializar
`can_access_dashboard_chart_labels(dashboard, chart, *, guest_dashboard_access=None, datasource_access=None)`
para restringir o acesso aos rótulos de quem não tem acesso ao datasource. O hook é pulado
para quem tem acesso ao datasource, que recebe o `verbose_map` existente; sobrescrever
esse hook não restringe esse mapa. A implementação padrão também
respeita overrides existentes de `can_access_chart` e `raise_for_access` e a
configuração `EXTRA_RAISE_FOR_ACCESS_BYPASS`. No security manager nativo,
verificações de convidados reutilizam a concessão do dashboard. Verificações de não convidados reutilizam a decisão
de datasource negado da requisição e os editores e visualizadores de gráficos pré-carregados, sem repetir
consultas de permissão de datasource para cada gráfico.

---

## Callbacks

### `resolvePermalinkUrl`

Quando um usuário copia um permalink de um dashboard incorporado, o Superset gera uma URL no próprio domínio. No contexto de embedding, essa URL normalmente não faz sentido para os usuários da aplicação host — o dashboard é renderizado dentro da aplicação, não na URL do Superset.

O callback `resolvePermalinkUrl` permite que a aplicação host intercepte a geração do permalink e devolva uma URL no domínio dela:

```javascript
embedDashboard({
  id: 'my-dashboard-uuid',
  supersetDomain: 'https://superset.example.com',
  mountPoint: document.getElementById('superset-container'),
  fetchGuestToken: () => fetchGuestToken(),
  /**
   * Called when Superset generates a permalink.
   * @param {Object} args - { key: string } — the permalink key
   * @returns {string | null} - your host URL, or null to use Superset's default
   */
  resolvePermalinkUrl: ({ key }) => {
    return `https://myapp.example.com/dashboard?permalink=${key}`;
  },
});
```

Se o callback retornar `null` ou não for fornecido, o Superset usa o próprio permalink como fallback.

<a id="permalink-origin-rewriting"></a>

### Reescrita da origem do permalink

Esta reescrita só se aplica ao caminho de permalink fora do embedding — não tem efeito em dashboards incorporados. Quando o Superset não está incorporado, ele reescreve a origem de qualquer URL de permalink que gera para `window.location.origin` antes de mostrá-la ao usuário, o que evita que um Superset atrás de proxy ou implantado em subdiretório entregue um permalink apontando para um hostname interno inacessível ao navegador do usuário.

Quando o Superset **está** incorporado, essa reescrita é totalmente ignorada, qualquer que seja a flag abaixo: o valor retornado por um callback `resolvePermalinkUrl` é usado como está, e, se não houver callback (ou ele falhar), a URL fornecida pelo backend também é devolvida como está.

Se o seu proxy reverso repassa corretamente `X-Forwarded-Host` e você prefere que os permalinks fora do embedding levem a origem literal do backend, desative a reescrita com `EMBEDDED_DISABLE_PERMALINK_ORIGIN_REWRITE`:

```python
# superset_config.py
EMBEDDED_DISABLE_PERMALINK_ORIGIN_REWRITE = True
```

O padrão é `False` (reescrita habilitada) e só afeta permalinks fora do embedding. Inverter o padrão faria regredir a implantação comum com proxy/subdiretório, expondo um host interno inacessível nos permalinks copiados.

---

<a id="feature-flags-for-embedded-mode"></a>

## Feature flags do modo embedded

### `DISABLE_EMBEDDED_SUPERSET_LOGOUT`

Oculta o botão de logout quando o Superset está incorporado em uma aplicação host. Útil quando a aplicação host gerencia o ciclo de vida da sessão e você não quer que os usuários saiam por acidente da sessão do Superset incorporado:

```python
# superset_config.py
FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True,
    "DISABLE_EMBEDDED_SUPERSET_LOGOUT": True,
}
```

Quando habilitada, o item **Logout** é removido do menu do avatar do usuário na visualização incorporada. A sessão ainda pode ser invalidada no servidor revogando o guest token.

### `EMBEDDED_SUPERSET`

Precisa ser `True` para habilitar o SDK de embedding e o endpoint de guest token. Sem essa flag, `embedDashboard` não carrega.

### `EMBEDDED_CREDENTIAL_FALLBACK`

Permite que uma conexão de banco que autentica usuários logados individualmente via OAuth2
também guarde um único usuário Snowflake com senha ou par de chaves PEM, usado
**apenas** para requisições de convidados de embedding.

Isso existe porque os dois modelos de autenticação não se encontram. Um visualizador de embedding entra
com um guest token, e não com uma conta do Superset, então não há token OAuth2 por usuário
a resolver para ele — e um visualizador externo pode nem ter identidade no banco
analítico. Sem um fallback, dashboards incorporados em uma conexão OAuth2 por usuário
não conseguem rodar consultas.

```python
# superset_config.py
FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True,
    "EMBEDDED_CREDENTIAL_FALLBACK": True,
}
```

Com as duas flags ligadas, engines que suportam (atualmente o Snowflake) mostram uma seção **Embedded
guest credentials** na aba **Basic** do diálogo de conexão. A seção
só é editável quando a conexão tem um cliente OAuth2 e **Impersonate logged in
user** está ligado; caso contrário, fica desabilitada e informa o que falta.

<a id="before-turning-the-flag-on"></a>

#### Antes de ligar a flag

Ligar a flag faz com que dashboards incorporados em algumas conexões existentes deixem de
carregar para visualizadores de embedding. Uma conexão Snowflake com **Impersonate logged in
user** ligado, mas sem cliente OAuth2 (nada em **OAuth2 client information** e nenhuma
entrada `DATABASE_OAUTH2_CLIENTS` para Snowflake), atendia visualizadores de embedding com sua
conta base, porque impersonation sem OAuth2 nunca mudava o login no Snowflake. Com
a flag ligada, o Superset recusa esses visualizadores, em vez de atendê-los com uma identidade
que ninguém escolheu para eles. O visualizador vê *This chart can't be shown here because its
database connection isn't set up for embedded dashboards*, e o log do servidor tem um aviso
`Refused an embedded viewer's query on database connection ...` que nomeia a
conexão e a correção. Com `GLOBAL_ASYNC_QUERIES` ligado, o visualizador vê a mensagem genérica
*An error occurred while fetching the data.*, e o aviso é o mesmo.
Usuários logados não são afetados.

Atualize cada uma dessas conexões antes de ligar a flag, de uma de duas formas:

- **Continuar atendendo visualizadores de embedding com a conta base:** na aba **Advanced**,
  em **Security**, desligue **Impersonate logged in user**. Em uma conexão sem
  cliente OAuth2, isso não muda nada para usuários logados, que já usavam a
  conta base.
- **Atender visualizadores de embedding com uma conta dedicada:** configure um cliente OAuth2 e
  **Embedded guest credentials** como descrito abaixo. Os usuários logados passam então a entrar
  no Snowflake individualmente via OAuth2.

<a id="setting-up-the-credential"></a>

#### Configurando a credencial

1. Habilite `EMBEDDED_SUPERSET` e `EMBEDDED_CREDENTIAL_FALLBACK` (acima).
2. Abra a conexão Snowflake para edição. Na aba **Basic**, expanda **OAuth2
   client information** e informe client ID, client secret, URIs de autorização e de
   token e o escopo. Como alternativa, configure um cliente para toda a implantação para o
   Snowflake em `DATABASE_OAUTH2_CLIENTS`.
3. Na aba **Advanced**, em **Security**, ligue **Impersonate logged in user**.
   Em uma conexão nova, essa opção só aparece depois de conectar; então conecte primeiro e
   depois edite a conexão.
4. De volta à aba **Basic**, expanda **Embedded guest credentials**, informe o usuário
   Snowflake, escolha **Password** ou **Key pair** e preencha o segredo.
5. Salve. O cabeçalho da seção mostra **Configured** quando há uma credencial armazenada.

Configure explicitamente os escopos OAuth2 do Snowflake de acordo com a sua integração. Por
exemplo, `session:role:ANALYST refresh_token` seleciona o papel `ANALYST` e pede um
refresh token. Omitir o escopo de papel usa o papel padrão do usuário; o diálogo não
preenche um escopo nem exige um escopo de papel específico.

Para autenticação por par de chaves, informe o usuário Snowflake, sua chave privada PEM e uma
passphrase opcional; registre a chave pública correspondente nesse usuário Snowflake. A
credencial é armazenada criptografada no *Secure Extra* da conexão, em
`embedded_credentials`. Senhas, chaves privadas e passphrases são mascaradas na leitura,
enquanto o usuário continua visível, para que um administrador veja com qual usuário do banco
as consultas de embedding rodam.

A credencial precisa estar completa: um usuário sem senha ou chave privada, ou o
contrário, é rejeitado quando as duas flags de embedding estão habilitadas. Um usuário só com espaços
é inválido. A validação usa as regras de credencial do engine e rejeita JSON malformado
ou valores de credencial que não sejam objetos. Ela verifica a credencial editada, então uma credencial
importada incompleta pode ser completada ou limpa.

Para remover a credencial, expanda **Embedded guest credentials**, clique em **Remove embedded
guest credentials** (ou limpe todos os campos) e salve. Isso exclui a chave
`embedded_credentials` do *Secure Extra*. A remoção continua disponível mesmo com a seção
desabilitada em outros aspectos.

<a id="requirements-and-limitations"></a>

#### Requisitos e limitações

- `EMBEDDED_SUPERSET` e `EMBEDDED_CREDENTIAL_FALLBACK` precisam estar habilitadas. Enquanto
  qualquer uma estiver desligada, uma credencial armazenada é preservada, não é usada e não bloqueia
  edições não relacionadas, mas uma credencial nova ou alterada é recusada.
- A conexão precisa de um cliente OAuth2 — **OAuth2 client information** por conexão
  ou uma entrada `DATABASE_OAUTH2_CLIENTS` para toda a implantação — e **Impersonate logged in
  user** precisa estar ligado. Caso contrário, o Superset se recusa a salvar a credencial, e ela nunca
  se aplica a uma conexão sem OAuth2. Um cliente com ID ou segredo em branco conta
  como ausência de cliente. Enquanto houver credencial armazenada, desligar a impersonation é recusado;
  remova a credencial primeiro.
- Visualizadores de embedding rodam com o **papel Snowflake padrão** da conta de embedding. O
  papel e o authenticator configurados na conexão não são usados nas conexões de convidados.
- A conta de embedding precisa de `USAGE` no warehouse da conexão.
- Segredos suportados: senha, programmatic access token do Snowflake informado como
  senha, ou par de chaves (chave privada PEM com passphrase opcional).
- Alertas, relatórios, testes de conexão e usuários logados nunca usam a credencial; eles
  continuam usando a credencial da própria conexão ou seu token OAuth2 por usuário.
- **Consultas assíncronas rodam usuários logados com a conta base.** Com
  `GLOBAL_ASYNC_QUERIES` ligado, consultas de convidados usam a mesma credencial de fallback das
  consultas síncronas de convidados. Já as consultas de gráficos de usuários logados em uma conexão
  Snowflake OAuth2 rodam no worker assíncrono com a credencial base da própria conexão,
  e não com o token OAuth2 do usuário; assim, grants do Snowflake e row access
  policies vinculadas ao usuário não se aplicam, e as consultas são atribuídas à conta
  base. Isso é anterior ao `EMBEDDED_CREDENTIAL_FALLBACK`, e a flag não muda
  esse comportamento. Deixe `GLOBAL_ASYNC_QUERIES` desligado em implantações que dependem de OAuth2 por usuário.
- **Ligue o Per user caching em conexões OAuth2.** Resultados de convidados sempre ganham
  uma partição de cache própria (abaixo), mas usuários logados não, a menos que **Per user caching**
  (**Advanced** → **Security**) esteja ligado, ou a feature flag `CACHE_IMPERSONATION` ou
  `CACHE_QUERY_BY_USER` esteja habilitada. Sem nenhuma delas, usuários logados
  compartilham uma entrada de cache por consulta, então um usuário pode ver um resultado obtido com
  a identidade OAuth2 de outro usuário, inclusive linhas que as políticas Snowflake dele
  ocultariam, até a entrada expirar.
- **Conexões criadas no modo SQLAlchemy URI** não mostram a seção **OAuth2 client
  information** nem a **Embedded guest credentials**, e uma conexão existente
  não pode ser trocada para o formulário dinâmico durante a edição. Para essa
  conexão, defina `oauth2_client_info` e `embedded_credentials` diretamente em
  **Secure extra** (**Advanced** → **Security**), ou configure um cliente
  para toda a implantação em `DATABASE_OAUTH2_CLIENTS`.
- **Desligar Impersonate logged in user move os visualizadores de embedding para a conta
  base.** A credencial só se aplica enquanto a impersonation está ligada. Com ela desligada,
  visualizadores de embedding consultam com a credencial da própria conexão, assim como os
  usuários logados, que também deixam de entrar via OAuth2. O diálogo de conexão recusa esse
  salvamento enquanto **Embedded guest credentials** estiverem definidas; limpe-as primeiro. Um
  `PUT /api/v1/database/<id>` que envia só `impersonate_user: false` é aceito
  e mantém a credencial armazenada, sem uso, até a impersonation voltar.

Entenda o que isso concede antes de habilitar:

- **Todos os visualizadores de embedding daquela conexão consultam como um único usuário do banco.** Guest
  tokens não carregam identidade de banco, então atribuição por usuário e qualquer
  segurança em nível de linha do lado do banco vinculada ao usuário não se aplicam. Use uma conta dedicada com o
  acesso mais restrito de que os dashboards incorporados precisam, e aplique restrições por visualizador
  com as regras de [segurança em nível de linha](#security-notes) do próprio Superset no guest token.
- **Usuários logados não são afetados.** Eles continuam se autenticando individualmente via
  OAuth2 e não têm caminho até a credencial armazenada.
- **A claim `username` do guest token nunca é usada para conectar.** Quem emite o
  token controla essa claim, por isso ela é deliberadamente mantida fora da identidade da conexão.
  Hooks de connection-mutator recebem o usuário de conexão de fallback selecionado.
- **Um visualizador de embedding nunca cai silenciosamente na credencial base da conexão.**
  Com essa flag ligada, um convidado em uma conexão com impersonation habilitada e sem
  cliente OAuth2, ou sem credencial aplicável — nenhuma configurada, ou uma
  incompleta —, é recusado com erro, em vez de conectado com a conta que a URL da
  conexão carrega. O visualizador só é informado de que a conexão do gráfico não está
  configurada para dashboards incorporados (com `GLOBAL_ASYNC_QUERIES` ligado, um erro genérico);
  o log do servidor nomeia a conexão e a correção.
  Implantações que deixam a flag desligada mantêm o comportamento existente.
- **Resultados de convidados ficam em cache separado.** Consultas rodadas com a credencial de fallback ganham
  partição de cache própria, distinta de todo usuário logado, para que um visualizador
  de embedding e um usuário logado nunca compartilhem um resultado em cache (ou, com
  `GLOBAL_ASYNC_QUERIES`, uma tarefa de consulta deduplicada) do mesmo gráfico. Credenciais ausentes ou incompletas também recebem uma chave de cache separada, para que
  um cache aquecido de usuário logado não contorne a recusa por credencial ausente.
- Desligar a flag de novo é um kill switch, não uma exclusão: a credencial armazenada deixa de
  ser oferecida e de ser usada, mas é preservada.

---

<a id="url-parameters"></a>

## Parâmetros de URL

Os parâmetros de URL abaixo podem ser passados pela opção `urlParams` em `dashboardUiConfig` ou acrescentados à URL do iframe incorporado:

| Parâmetro        | Valores            | Efeito                                                                           |
| ---------------- | ------------------ | -------------------------------------------------------------------------------- |
| `standalone`     | `0`, `1`, `2`, `3` | `0`: normal; `1`: oculta navegação; `2`: navegação + título; `3`: navegação + título + abas |
| `show_filters`   | `0`, `1`           | Mostra ou oculta a barra de filtros nativos                                      |
| `expand_filters` | `0`, `1`           | Começa com a barra de filtros expandida ou recolhida                             |

---

<a id="embedding-a-single-chart"></a>

## Incorporando um único gráfico

Gráficos individuais também podem ser incorporados isoladamente, fora de um dashboard, usando um permalink do gráfico. No Explore, gere um permalink do gráfico e acrescente parâmetros de URL:

```
/explore/p/<permalink-key>/?standalone=1&show_download=1
```

| Parâmetro       | Valores  | Efeito                                                                       |
| --------------- | -------- | ---------------------------------------------------------------------------- |
| `standalone`    | `0`, `1` | `0`: visualização normal do Explore; `1`: oculta o cabeçalho e os controles do Explore |
| `show_download` | `0`, `1` | Mostra um controle compacto de download (CSV, JSON, Excel) no gráfico standalone |

`show_download` é opcional e não tem efeito fora de `standalone=1`. O controle de download ainda respeita as permissões de exportação de quem visualiza — fica oculto para quem não as tem, mesmo com o parâmetro definido. Com a feature flag `GRANULAR_EXPORT_CONTROLS` habilitada, exige a permissão `can_export_data` em `Superset`; caso contrário, usa `can_csv` em `Superset`.

O botão **Embed Code** do Explore em um gráfico também gera uma dessas URLs de permalink dentro de um `<iframe>`, oferecendo um embed em iframe autenticado pela sessão. É um fluxo separado do embedding de dashboards acima: não passa pelo `@superset-ui/embedded-sdk`, por guest tokens nem pelas opções de `dashboardUiConfig` — quem visualiza precisa de uma sessão do Superset existente com a permissão `can read on Explore`, além de acesso ao próprio gráfico. Ver o mesmo gráfico em um dashboard não exige essa permissão, então um papel limitado a visualizar dashboards recebe acesso negado nessa URL.

Um porém quando a página host fica em um site diferente do Superset: a configuração padrão `SESSION_COOKIE_SAMESITE = "Lax"` mantém o cookie de sessão fora de requisições de iframe entre sites, então o visualizador cai na página de login em vez do gráfico. Servir os dois a partir do mesmo site evita isso; caso contrário, defina `SESSION_COOKIE_SAMESITE = "None"` junto com `SESSION_COOKIE_SECURE = True` e permita a origem host no `frame-ancestors` do seu `TALISMAN_CONFIG`. Mesmo com essa configuração, navegadores que bloqueiam cookies de terceiros por padrão (incluindo o Safari) ainda podem redirecionar o visualizador para a página de login. Nesses casos, hospede o iframe no mesmo site do Superset, ou use o fluxo de guest token do SDK de embedding de dashboards acima.

---

<a id="security-notes"></a>

## Notas de segurança

- **Guest tokens expiram** — a validade é controlada pela configuração `GUEST_TOKEN_JWT_EXP_SECONDS` (padrão: 5 minutos). Renove os tokens antes que expirem com um mecanismo de refresh na sua aplicação host.
- **Escopo de datasource** — o acesso a gráficos e filtros nativos é vinculado tanto ao tipo do datasource quanto ao seu identificador. Alvos legados de filtros nativos sem tipo referem-se a datasets SQL. Quando a allowlist opcional `datasets` do guest token está presente, só os datasets SQL listados são alcançáveis, e views semânticas são negadas.
- **Segurança em nível de linha** — passe regras `rls` na requisição do guest token para restringir quais linhas ficam visíveis para o usuário incorporado. Views semânticas não conseguem aplicar cláusulas SQL de guest token, então consultas e leituras de resultados em cache são rejeitadas quando uma regra global ou uma regra com escopo na view semântica se aplica. Para hosts, uma regra global de convidado recusa deliberadamente todas as views semânticas, e uma regra com escopo de dataset também pode recusar uma view semântica, mesmo que a regra se destinasse a um dataset SQL. Permissões de leitura não sobrepõem essas restrições. Views semânticas continuam acessíveis quando nenhuma regra de convidado se aplica; datasets SQL continuam aplicando as regras cabíveis.
- **Domínios permitidos** — restrinja quais origens host podem incorporar um dashboard definindo **Allowed Domains** por dashboard no modal de configurações _Embed_. O Superset compara o header `Referer` da requisição com essa lista antes de servir a visualização incorporada; uma lista vazia permite qualquer origem, então configure-a explicitamente em produção.
- **Erros ocultados** — respostas da API para um guest token informam o genérico `An error occurred while fetching the data.` em vez do erro real, já que erros de engine citam nomes de catálogos, schemas, tabelas e colunas. Erros gerados pelo próprio Superset — acesso negado, timeouts, validação de payload — mantêm a mensagem, e o erro completo está sempre disponível nos logs do servidor.
- **Conexões OAuth2 e convidados** — um convidado não consegue concluir uma autorização OAuth2, então o Superset não inicia uma para ele, e um visualizador de embedding em uma conexão OAuth2 sem credencial aplicável nunca é levado a um fluxo de login que não consegue concluir. Com `EMBEDDED_CREDENTIAL_FALLBACK` desligado, a tentativa de conexão falha com o erro de autenticação do driver do banco, e o visualizador vê a mensagem genérica `An error occurred while fetching the data.`. Com ela ligada, em uma conexão cujo engine suporta o fallback (Snowflake) e que tem **Impersonate logged in user** ligado, o Superset recusa a consulta antes de conectar, e o visualizador vê uma mensagem dizendo que a conexão do gráfico não está configurada para dashboards incorporados, sem nomear a conexão. Qualquer outra conexão segue o caminho normal, como com a flag desligada. Em ambos os casos, o motivo fica nos logs do servidor. Para servir dashboards incorporados a partir dessa conexão, veja [`EMBEDDED_CREDENTIAL_FALLBACK`](#embedded_credential_fallback).

<a id="guest-token-request-header-size-diagnostics"></a>

## Diagnóstico do tamanho do header do guest token

Emitir um guest token com sucesso não garante que o token passe pelos proxies da sua
implantação. Os limites se aplicam aos **bytes do JWT codificado mais o overhead do
header**, e não ao número de regras RLS ou identificadores. Um proxy pode rejeitar a
requisição de autenticação seguinte antes de ela chegar ao Superset, inclusive com uma resposta
HTTP 400 em HTML em vez de JSON. Um 400, por si só, não comprova problema de tamanho.

Operadores podem definir um orçamento de diagnóstico específico da implantação no `superset_config.py`:

```python
# Example only: choose a budget for your complete proxy path.
GUEST_TOKEN_HEADER_MAX_BYTES = 16 * 1024
```

O padrão é `None` (sem avisos de orçamento). Orçamentos inteiros positivos contam os bytes UTF-8
de `GUEST_TOKEN_HEADER_NAME`, `: `, o token codificado e `\r\n`
(quatro bytes de enquadramento). Só tamanhos **estritamente maiores** que o orçamento geram aviso;
igualdade não. É uma contabilidade de diagnóstico consistente, não uma previsão da contabilidade
de cada proxy no nível do protocolo, da compressão HTTP/2 ou de limites de headers totais.
Deixe uma margem de segurança e valide a sua implantação real, incluindo nomes de header
customizados. Zero, negativos, não inteiros ou não numéricos (incluindo strings e
booleanos) desabilitam os avisos, assim como valores acima do maior inteiro seguro do JavaScript
(2^53 − 1). Floats com valor inteiro são aceitos. Converta strings de variáveis de ambiente
para inteiros na configuração da implantação para habilitar o orçamento.

Os metadados de auditoria de emissão incluem `token_bytes`, `header_bytes`,
`header_budget_bytes` e `header_budget_exceeded`. A emissão continua retornando HTTP 200
com o mesmo token e formato de resposta. O bootstrap do embedding expõe o orçamento
e o nome de header configurado; recarregue o iframe após mudar a configuração da implantação.
O cliente incorporado mede os tokens iniciais e renovados e avisa no
console do desenvolvedor apenas com os tamanhos. Falhas iniciais de autenticação recebem uma sugestão
específica só quando o token da requisição excede o orçamento e a falha não tem
status ou tem HTTP 400/431/494; outros status e refreshes ambíguos em andamento
usam o erro genérico. Avisos de refresh não reiniciam a autenticação.
Esses diagnósticos não registram JWTs, claims decodificadas, SQL de RLS nem headers de requisição.

As [cotas do AWS Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-limits.html)
listam um limite não ajustável de 16 K por header. Aumentar o orçamento de diagnóstico do Superset
não aumenta esse limite nem adiciona suporte a tokens grandes.

Para reduzir o tamanho do payload, substitua listas grandes de IDs inline na RLS por uma subconsulta
compacta a uma tabela de permissões (entitlements), quando o banco suportar. Mantenha as mesmas
restrições de tenant/usuário, derive a identidade do backend confiável que emite o token
e verifique se o acesso às linhas e o desempenho das consultas são equivalentes antes de implantar.
Não remova a RLS nem amplie permissões para diminuir o token.
