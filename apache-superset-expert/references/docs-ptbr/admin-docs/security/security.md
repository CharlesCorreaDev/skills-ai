# Segurança

A autenticação e a autorização no Superset são feitas pelo Flask AppBuilder (FAB), um framework de desenvolvimento de aplicações
construído sobre o Flask. O FAB fornece autenticação, gestão de usuários, permissões e papéis.
Leia a [documentação de segurança](https://flask-appbuilder.readthedocs.io/en/latest/security.html) dele.

<a id="provided-roles"></a>

### Papéis fornecidos

O Superset vem com um conjunto de papéis gerenciados pelo próprio Superset. Você pode contar
que esses papéis se manterão atualizados conforme o Superset evolui (e conforme você atualiza as versões).

Embora usuários **Admin** possam, não recomendamos alterar as
permissões associadas a cada papel (por exemplo, removendo ou adicionando permissões). As permissões
de cada papel são ressincronizadas para os valores originais quando você roda
o comando **superset init** (geralmente feito entre versões do Superset).

Uma tabela com as permissões desses papéis está em [/RESOURCES/STANDARD_ROLES.md](https://github.com/apache/superset/blob/master/RESOURCES/STANDARD_ROLES.md).

### Admin

Os admins têm todos os direitos possíveis, inclusive conceder ou revogar direitos de outros
usuários e alterar gráficos e dashboards de outras pessoas.

> #### Modelo de ameaças e limites de privilégio: o papel Admin
>
> O Apache Superset tem um modelo de permissões granular em que usuários com o papel Admin são considerados totalmente confiáveis. Os admins têm controle completo sobre a configuração da aplicação, a renderização da interface e os controles de acesso.
>
> Consequentemente, ações feitas por um Admin que alteram o comportamento ou a apresentação da aplicação — como injetar CSS customizado, modificar templates Jinja ou alterar flags de segurança — são capacidades administrativas intencionais, por design.
>
> Conforme a regra 4.1 de CNA da MITRE, uma vulnerabilidade precisa representar a violação de uma política de segurança explícita. Como o papel Admin é definido como uma fronteira operacional confiável, ações executadas com privilégios de Admin não atravessam um perímetro de segurança. Portanto, vetores de exploração que exigem estritamente acesso de Admin não são classificados como vulnerabilidades de segurança e não são elegíveis a CVE.

### Alpha

Usuários Alpha têm acesso a todas as fontes de dados, mas não podem conceder nem revogar acesso
de outros usuários. Também só podem alterar os objetos de que são donos. Usuários Alpha podem adicionar e alterar fontes de dados.

### Gamma

Usuários Gamma têm acesso limitado. Só podem consumir dados de fontes de dados
às quais receberam acesso por outro papel complementar. Só têm acesso para
ver gráficos e dashboards feitos a partir das fontes de dados que podem acessar. Atualmente, usuários Gamma
não podem alterar nem adicionar fontes de dados. Supomos que sejam principalmente consumidores de conteúdo, embora possam criar gráficos e dashboards.

Também: quando usuários Gamma olham as listagens de dashboards e gráficos, eles
só veem os objetos a que têm acesso.

### sql_lab

O papel **sql_lab** dá acesso ao SQL Lab. Enquanto usuários **Admin** têm acesso
a todos os bancos por padrão, usuários **Alpha** e **Gamma** precisam receber acesso banco a banco.

Além do papel base `sql_lab`, duas permissões adicionais do SQL Lab precisam ser concedidas explicitamente a quem precisar desses recursos:

| Permissão                             | Recurso                                         |
| ------------------------------------- | ----------------------------------------------- |
| `can_estimate_query_cost` on `SQLLab` | Estimar o custo da consulta antes de rodá-la    |
| `can_format_sql` on `SQLLab`          | Formatar o SQL usando o dialeto do banco        |

Conceda-as em **Security → List Roles**, adicionando as permissões ao papel desejado.

### Public

O papel **Public** é o papel nativo mais restritivo, feito especificamente para usuários
anônimos/não autenticados que precisam ver dashboards. Ele dá acesso mínimo, somente leitura, para:

- Ver dashboards e gráficos
- Usar filtros interativos de dashboards
- Acessar permalinks de dashboards e gráficos
- Ler dashboards incorporados
- Ver anotações nos gráficos

O papel Public exclui explicitamente:

- Qualquer permissão de escrita em dashboards, gráficos ou datasets
- Acesso ao SQL Lab
- Funcionalidade de compartilhamento
- Perfil de usuário ou recursos administrativos
- Acesso pelo menu à maioria dos recursos do Superset

Usuários anônimos recebem automaticamente o papel Public quando `AUTH_ROLE_PUBLIC` está configurado
(uma configuração do Flask-AppBuilder). A configuração `PUBLIC_ROLE_LIKE` é **opcional** e controla quais
permissões são sincronizadas no papel Public quando você roda `superset init`:

```python
# Optional: Sync sensible default permissions to the Public role
PUBLIC_ROLE_LIKE = "Public"

# Alternative: Copy permissions from Gamma for broader access
# PUBLIC_ROLE_LIKE = "Gamma"
```

Se preferir configurar manualmente as permissões do papel Public, ou usar atribuições de visualizadores
de dashboards por sujeito, não é preciso definir `PUBLIC_ROLE_LIKE`.

**Notas importantes:**

- **O acesso aos dados continua sendo exigido por padrão:** o papel Public só concede permissões de interface/API.
  Você também precisa dar acesso aos datasets específicos necessários para ver um dashboard. Como nos outros
  papéis, isso pode ser feito de duas formas:

  - **Acesso baseado em datasets:** os dashboards só aparecem na lista e ficam acessíveis se o usuário
    tiver permissão em pelo menos um dos seus datasets. Dê acesso aos datasets editando o papel Public
    na interface do Superset (Menu -> Security -> List Roles -> Public) e adicionando as
    fontes de dados relevantes. Todos os dashboards publicados que usam esses datasets ficam visíveis.

  - **Acesso a dashboards por sujeito:** com `ENABLE_VIEWERS` habilitado, usuários anônimos podem
    ver dashboards publicados em que o sujeito do papel "Public" foi adicionado explicitamente como
    visualizador. Se `VIEWER_PROMISCUOUS_MODE` estiver habilitado, o acesso de visualizador pode dispensar as verificações
    de permissão de datasets na renderização do dashboard.

- **Sincronização de papéis:** as permissões dos papéis nativos (Admin, Alpha, Gamma, sql_lab e Public,
  quando `PUBLIC_ROLE_LIKE = "Public"`) são sincronizadas quando você roda `superset init`. Edições manuais
  de permissões nesses papéis podem ser sobrescritas em atualizações. Para customizar as permissões do papel Public,
  você pode:
  - Editar o papel Public diretamente e não definir `PUBLIC_ROLE_LIKE` (as permissões não serão
    sobrescritas pelo `superset init`)
  - Copiar o papel Public com "Copy Role" na interface web do Superset, salvá-lo com outro nome
    (ex.: "Public_Custom"), customizar as permissões e depois atualizar **as duas** configurações:
    `PUBLIC_ROLE_LIKE = "Public_Custom"` e `AUTH_ROLE_PUBLIC = "Public_Custom"`

<a id="managing-data-source-access-for-gamma-roles"></a>

### Gerenciando o acesso a fontes de dados para papéis Gamma

Veja como dar a usuários acesso apenas a datasets específicos. Primeiro, garanta que os usuários com
acesso limitado tenham [só] o papel Gamma atribuído. Depois, crie um novo papel (Menu -> Security -> List Roles) clicando no sinal +.

Essa nova janela permite dar um nome ao papel, atribuí-lo a usuários e selecionar as
tabelas no dropdown **Permissions**. Para selecionar as fontes de dados que quer associar ao papel, basta clicar no dropdown e digitar para buscar os nomes das tabelas.

Depois você pode confirmar com os usuários do papel **Gamma** que eles veem os
objetos (dashboards e gráficos) associados às tabelas que acabou de liberar.

<a id="actionable-access-denied-messages"></a>

### Mensagens de acesso negado acionáveis

Quando um usuário abre um gráfico ou dashboard construído sobre um dataset a que não tem acesso, o Superset
pode mostrar um erro em linguagem simples explicando que o acesso foi negado (nomeando as tabelas nos erros
do SQL Lab) e, quando conhecidos, os donos do dataset a contatar. Isso só vale onde o payload estruturado
de acesso negado chega à interface; alguns caminhos, como `/api/v1/chart/data`, retornam um 403 simples,
e aí nem os contatos dos donos nem o link "Request access" aparecem. Você também pode direcionar os usuários ao seu próprio processo de pedido de acesso definindo
`PERMISSION_INSTRUCTIONS_LINK` no `superset_config.py`:

```python
PERMISSION_INSTRUCTIONS_LINK = (
    "https://access.example.com/request?dataset={datasource_id}&table={table_names}&user={username}"
)
```

A URL pode incluir qualquer um dos placeholders a seguir, substituídos por valores codificados para URL,
para que o link possa abrir diretamente uma ferramenta interna de chamados ou pedidos de acesso com o
recurso negado já preenchido:

- `{datasource_id}` — id do dataset negado (só em erros de gráfico/dashboard)
- `{table_names}` — nomes das tabelas negadas, separados por vírgula (só em erros de SQL Lab/tabela)
- `{username}` — o nome de usuário de quem pediu

Não existe, de propósito, um placeholder `{datasource_name}`: o link vai para um usuário que acabou de ter
esse dataset negado, então incluir o nome revelaria um recurso que ele não tem direito de ver.

Só os placeholders que se aplicam ao tipo de erro são preenchidos; os demais são substituídos
por string vazia, então um único modelo de URL pode cobrir negações de gráfico/dashboard e de SQL Lab.
Uma URL sem placeholders é usada como está, e deixar `PERMISSION_INSTRUCTIONS_LINK` sem definir (o
padrão) só omite o link "Request access". A orientação de contato exibida junto não
depende do link: erros de gráfico/dashboard nomeiam os donos do dataset quando conhecidos, enquanto erros de SQL
Lab/tabela não trazem informação de dono e sempre dizem ao usuário para procurar o administrador do Superset.

<a id="subjects"></a>

### Sujeitos (subjects)

Um **sujeito** é uma identidade unificada que pode receber acesso a recursos do Superset, como
dashboards, gráficos e datasets. Há três tipos de sujeito:

- **User** — um usuário individual do Superset
- **Group** — um grupo do FAB
- **Role** — um papel do FAB (ex.: Alpha, Gamma ou qualquer papel customizado)

Os sujeitos são usados em todo o Superset para atribuir **editores** (que podem modificar um recurso) e
**visualizadores** (que podem vê-lo). Para novas atribuições por recurso, o Superset usa por padrão
**Users** e **Groups** nos seletores de sujeitos de dashboards, gráficos e alertas/relatórios. O seletor de
segurança em nível de linha também inclui **Roles** por padrão, para preservar fluxos de RLS baseados em papéis. Grupos
são a forma recomendada de dar acesso a um conjunto de pessoas, porque representam pertencimento
organizacional, enquanto os papéis continuam focados em conceder capacidades, como "pode ler dashboards" ou
"pode escrever gráficos".

Sujeitos do tipo papel continuam suportados por compatibilidade com recursos que antes usavam
papéis diretamente, incluindo atribuições de papéis em Row Level Security e `DASHBOARD_RBAC`. Atribuições
existentes a sujeitos papel continuam sendo aplicadas, mesmo quando os papéis não aparecem na configuração
padrão do seletor. O seletor de RLS expõe papéis por padrão; os outros seletores não expõem papéis
como novos valores, a menos que configurados. Papéis não são recomendados para novas
atribuições por recurso, porque usar papéis tanto para permissões quanto para pertencimento a recursos
mistura duas preocupações distintas.

Os administradores podem controlar quais tipos de sujeito aparecem nos seletores com
`SUBJECTS_RELATED_TYPES`. Por padrão, essa configuração expõe só usuários e grupos:

```python
from superset.subjects.types import SubjectType

SUBJECTS_RELATED_TYPES = [
    SubjectType.USER,
    SubjectType.GROUP,
]
```

Defina `SUBJECTS_RELATED_TYPES = None` para expor todos os tipos de sujeito globalmente, inclusive papéis.

O seletor de RLS tem o seguinte padrão específico, para que regras de RLS baseadas em papéis continuem
selecionáveis:

```python
from superset.subjects.types import SubjectType

SUBJECTS_RELATED_TYPES = [
    SubjectType.USER,
    SubjectType.GROUP,
]

SUBJECTS_RELATED_TYPES_RLS = [
    SubjectType.USER,
    SubjectType.ROLE,
    SubjectType.GROUP,
]
```

Os overrides de dashboards, gráficos e alertas/relatórios ficam `None` por padrão e herdam a configuração
global de usuários e grupos. Defina explicitamente um override específico para customizar o seletor.

Os overrides por entidade disponíveis são:

- `SUBJECTS_RELATED_TYPES_DASHBOARDS` para os seletores de editores/visualizadores de dashboards
- `SUBJECTS_RELATED_TYPES_CHARTS` para os seletores de editores/visualizadores de gráficos
- `SUBJECTS_RELATED_TYPES_RLS` para os seletores de sujeitos de Row Level Security
- `SUBJECTS_RELATED_TYPES_ALERT_REPORTS` para os seletores de editores de alertas/relatórios

Quando um override está definido, ele substitui `SUBJECTS_RELATED_TYPES` naquele seletor. Quando é `None`,
o seletor herda o padrão global.

<a id="looking-up-subjects-via-api"></a>

#### Consultando sujeitos pela API

O Superset expõe uma API REST somente leitura para resolver sujeitos:

```
GET /api/v1/security/subject/
```

O principal caso de uso é o **mapeamento de ids** — dado o id de um usuário, papel ou grupo, quem chama
(inclusive extensões) pode buscar a entidade de sujeito correspondente, e vice-versa. O acesso é controlado pela
permissão `can_read` no recurso `Subject`, concedida **só a Admins** por
padrão, já que os sujeitos enumeram todos os usuários, papéis e grupos da instância. Quem chama sem
essa permissão recebe `403`. Só o `GET` (list, get, info) é exposto — não há create,
update nem delete, porque os sujeitos são derivados automaticamente de usuários, papéis e grupos e
mantidos em sincronia internamente.

**Resolva o sujeito de um id de principal** usando a sintaxe de consulta [Rison](https://github.com/Nanonid/rison):

```
GET /api/v1/security/subject/?q=(filters:!((col:user_id,opr:eq,value:5)))
GET /api/v1/security/subject/?q=(filters:!((col:role_id,opr:eq,value:3)))
GET /api/v1/security/subject/?q=(filters:!((col:group_id,opr:eq,value:2)))
```

**Filtre por tipo de sujeito ou status ativo:**

```
GET /api/v1/security/subject/?q=(filters:!((col:type,opr:eq,value:1)))
GET /api/v1/security/subject/?q=(filters:!((col:active,opr:eq,value:!t)))
```

A coluna `type` é um enum inteiro: `1` para User, `2` para Role, `3` para Group
(`superset.subjects.types.SubjectType`).

**Busque pelo rótulo:**

```
GET /api/v1/security/subject/?q=(filters:!((col:label,opr:subject_all_text,value:finance)))
```

Cada sujeito na resposta inclui ids escalares planos (`user_id`, `role_id`, `group_id`), em vez
de um objeto aninhado, para que quem chama compare diretamente com o id que já tem — só o
campo de id correspondente ao `type` do sujeito vem preenchido; os outros são `null`.

<a id="extending-editorship-with-extra_editors_resolver"></a>

#### Estendendo a edição com EXTRA_EDITORS_RESOLVER

Implantações que concedem acesso de edição a um dashboard ou gráfico por um mecanismo fora da
lista de `editors` baseada em sujeitos do próprio Superset — por exemplo, um sistema de permissões por pasta ou um
serviço de diretório interno — podem plugar essa lógica com `EXTRA_EDITORS_RESOLVER`:

```python
def extra_editors_resolver(resource):
    # `resource` is the Dashboard or Slice instance being checked.
    # Return Subject instances, raw subject ids, or dicts with an `id` key.
    return [...]


EXTRA_EDITORS_RESOLVER = extra_editors_resolver
```

O resultado do resolver é unido aos `editors` do próprio recurso nas verificações de edição: ele
alimenta `is_editor`, `raise_for_editorship`, save-as e a restauração de exclusões lógicas. Quando
`EXTRA_EDITORS_RESOLVER` está configurado, o comportamento usual de prevenção de bloqueio — readicionar
automaticamente um não admin que se remove dos editores de um recurso — é pulado, já que a
implantação tem sua própria forma de manter o recurso editável. Esse pulo vale globalmente para a configuração,
e não por recurso: ele se aplica mesmo em um recurso para o qual o resolver hoje não retorna
sujeitos; então um resolver que não garanta um editor alternativo para todo recurso pode permitir que o
último editor se remova e deixe o recurso não editável por não admins.

Os ids de sujeitos resolvidos também aparecem como `extra_editors` nas respostas `GET` de gráficos e
dashboards, para que clientes da API distingam a edição concedida pelo resolver da própria lista de
`editors` do recurso. Esse campo é anexado depois da serialização e não faz parte do schema de resposta
OpenAPI, então clientes de API gerados não o verão como campo tipado.

Como o resolver é Python arbitrário por implantação, e não uma condição expressável em SQL,
a edição que ele concede não pode ser refletida na filtragem das listagens (por exemplo, o arquivo de
exclusões lógicas é limitado aos editores por uma consulta SQL). Ele ainda roda uma vez por linha nas respostas de listagem de gráficos e
dashboards para preencher `extra_editors`; então um resolver externo lento ou indisponível
afeta requisições comuns de listagem, e não só verificações diretas por objeto.

<a id="widening-and-narrowing-list-visibility"></a>

#### Ampliando e restringindo a visibilidade nas listagens

Dois hooks de configuração permitem a uma implantação ajustar quais gráficos e dashboards um principal vê nas consultas
de listagem. Eles formam um par: um só pode ampliar um conjunto de resultados, o outro só pode restringi-lo.

`EXTRA_ACCESS_QUERY_FILTERS` concede visibilidade a ativos que os caminhos de papéis não alcançariam. Suas
condições entram com OR em `ChartFilter` e `DashboardAccessFilter`; então ele pode adicionar linhas e nunca
removê-las:

```python
EXTRA_ACCESS_QUERY_FILTERS = {
    "charts": lambda user_id: ...,      # ids to additionally make visible
    "dashboards": lambda user_id: ...,
}
```

`EXTRA_ACCESS_QUERY_EXCLUSIONS` é o oposto: os ids que ele indica são retidos, como um
`AND NOT`:

```python
EXTRA_ACCESS_QUERY_EXCLUSIONS = {
    "charts": lambda user_id: ...,                 # ids to withhold
    "report_target_dashboards": lambda user_id: ...,
}
```

Cada callable recebe o id do usuário atual — ou `None` em uma requisição anônima — e retorna os
ids dos ativos como uma `Query` do ORM, um `select()` do Core ou um `.subquery()`; os três são aceitos.

Alguns detalhes regem o comportamento:

- As exclusões são aplicadas **antes** dos atalhos `is_admin()` e `can_access_all_datasources()`,
  porque esses são os principais que os caminhos de papéis deixam de restringir. Uma exclusão
  portanto retém um ativo também de um Admin.
- Convidados de embedding são **isentos**. Um guest token já limita quem o tem aos dashboards que
  nomeia e falha fechado; então restringir mais faria o conteúdo de um dashboard incorporado
  depender de um estado que o token desconhece.
- Requisições anônimas **não** são isentas. Uma implantação que serve dashboards publicados pelo
  papel Public tem chamadores sem id de usuário, e pular uma regra de retenção para eles revelaria
  em vez de ocultar — então o callable é chamado com `None` e decide por conta própria.
- Os dois hooks alimentam `ChartFilter` e `DashboardAccessFilter`, que também são os filtros base do DAO.
  Uma entrada, portanto, cobre listagens, `find_by_ids` — e, com isso, as exportações — e
  buscas de campos relacionados ao mesmo tempo, além dos endpoints REST de detalhe: um dashboard retido fica
  ausente de `/api/v1/dashboard/<id>` e de `/api/v1/dashboard/<uuid>`, que o alcança
  por um ramo que pula o filtro base.

Uma exclusão define o que é *oferecido* a um principal; não é uma verificação de acesso. O Superset
decide se um principal pode ler um ativo em `raise_for_access`; então uma implantação
que precisa que um ativo seja ilegível, e não apenas não listado, aplica isso ali,
com um security manager customizado. Os dois se complementam: a verificação torna o ativo
ilegível, e a exclusão o mantém fora dos lugares em que seria oferecido.

As chaves `report_target_charts` e `report_target_dashboards` são uma variante mais estreita, consultada
apenas onde o alvo de um relatório agendado é escolhido ou validado. Um relatório é renderizado pelo
principal que `ALERT_REPORTS_EXECUTORS` indicar, e não pelo autor; então "este usuário pode ler este
ativo?" e "este usuário pode agendar um relatório sobre ele?" são perguntas distintas que uma implantação pode responder
de forma diferente.

Um filtro de listagem não é uma fronteira de autorização: um id enviado diretamente a uma API nunca passa
por ele. A criação e a atualização de relatórios, portanto, consultam a mesma exclusão onde o id enviado
é resolvido e o recusam com 403. Uma implantação que acrescente seus próprios caminhos de comando deve fazer o
mesmo, em vez de contar com o ativo ausente de um seletor.

<a id="dashboard-access-control"></a>

### Controle de acesso a dashboards

O acesso a dashboards é gerenciado por editores (sujeitos com permissão de edição no dashboard).
O acesso de quem não é editor pode ser gerenciado de duas formas. Os dashboards precisam estar publicados para
ficar visíveis a outros usuários.

<a id="dataset-based-access-default"></a>

#### Acesso baseado em datasets (padrão)

Por padrão, os usuários podem ver dashboards publicados se tiverem acesso a pelo menos um dataset
usado neles. Dê acesso a datasets adicionando as permissões das fontes de dados relevantes
a um papel (Menu → Security → List Roles).

É a abordagem mais simples, mas dá acesso "tudo ou nada" com base nas permissões de datasets —
se um usuário tem acesso a um dataset, ele vê todos os dashboards publicados que usam esse dataset.

<a id="dashboard-and-chart-level-access"></a>

#### Acesso no nível de dashboards e gráficos

Para um controle fino sobre quais dashboards e gráficos usuários ou grupos específicos podem acessar,
habilite os visualizadores por sujeito:

```python
FEATURE_FLAGS = {
    "ENABLE_VIEWERS": True,
}
```

Com isso habilitado, você pode atribuir sujeitos visualizadores a cada dashboard ou gráfico nas propriedades dele.
Os usuários veem os recursos a que estão atribuídos diretamente ou indiretamente, por um sujeito grupo.
Sujeitos papel também podem ser habilitados por compatibilidade, mas grupos são recomendados em novas atribuições
de visualizadores.

`ENABLE_VIEWERS` pode ser adotado aos poucos. Dashboards e gráficos sem visualizadores atribuídos mantêm
o comportamento implícito existente de acesso por dataset: usuários com acesso ao dataset subjacente continuam
vendo os dashboards publicados que usam esse dataset e os gráficos baseados nele. Atribuir um ou
mais visualizadores muda aquele recurso específico para acesso explícito de visualizadores para quem não é editor. Remover todos os
visualizadores devolve o recurso ao fallback baseado em datasets. Visualizadores explícitos são o modelo preferido
daqui em diante; o fallback implícito pode ser descontinuado e removido em uma versão principal futura.

**Considerações importantes:**

- O acesso de visualizador usa as verificações normais de datasets, a menos que `VIEWER_PROMISCUOUS_MODE` esteja habilitado
- Com `VIEWER_PROMISCUOUS_MODE`, os visualizadores listados de um dashboard publicado podem ler os
  gráficos dele e seus datasets enquanto veem esse dashboard, sem permissões no nível de datasets,
  como no legado `DASHBOARD_RBAC`. A concessão fica no dashboard: ela não dá
  acesso aos gráficos ou datasets em outros lugares (por exemplo, no Explore ou no SQL Lab) e
  não se estende aos editores, que precisam de acesso normal aos dados. Da mesma forma, os visualizadores listados
  de um gráfico podem carregar os dados desse gráfico, e só desse, sem permissões no nível de datasets;
  os editores do gráfico precisam de acesso normal. Como os editores controlam a lista de
  visualizadores, eles podem compartilhar os dados com qualquer um que adicionarem como visualizador. Habilite isso só se
  for aceitável para todos os dashboards e gráficos da implantação.
- Dashboards e gráficos sem visualizadores atribuídos recaem no acesso baseado em datasets
- O dashboard ainda precisa estar publicado para ficar visível

Este recurso é especialmente útil para:

- Tornar públicos dashboards específicos, mantendo outros privados
- Dar acesso a dashboards sem expor os datasets subjacentes para outros usos
- Criar padrões de acesso por dashboard que não se alinham às permissões de datasets

<a id="assigning-the-creators-groups-automatically"></a>

#### Atribuindo automaticamente os grupos do criador

```python
FEATURE_FLAGS = {
    "ENABLE_VIEWERS": True,
    "ASSIGN_CREATOR_GROUPS_AS_VIEWERS": True,
}
```

Isso exige `ENABLE_VIEWERS` — sozinho não tem efeito, já que funciona preenchendo o
relacionamento `viewers` que `ENABLE_VIEWERS` controla.

Com isso habilitado, um dashboard ou gráfico recém-criado é compartilhado, somente leitura, com todos os grupos a que
o criador pertence, a menos que o payload de criação indique visualizadores explicitamente. Vale para todo caminho
que cria um ativo: a API REST, `/dashboard/new/`, o save-as do Explore, a cópia de dashboards,
os comandos de importação e as ferramentas MCP. Datasets não são afetados, já que têm editores, mas não
visualizadores.

Em dashboards, o acesso de visualizador exige também que o dashboard esteja **publicado** — a mesma
regra que vale para todo visualizador de dashboard. Até um novo dashboard ser publicado, os grupos do criador
não veem nada e, como agora ele tem visualizadores, o fallback baseado em datasets também não se aplica mais a ele;
os membros dos grupos só ganham acesso quando ele for publicado. Gráficos não têm essa exigência de publicação, então a
concessão de visualizador de um gráfico novo tem efeito imediato. Mas o relacionamento de visualizador
controla o acesso ao gráfico em si; renderizar seus **dados** ainda passa pela verificação normal de permissão
do datasource, a menos que `VIEWER_PROMISCUOUS_MODE` esteja habilitado — um membro do grupo sem acesso ao
dataset subjacente consegue abrir o gráfico, mas não carrega os dados.

Isso **restringe** o acesso, em vez de ampliá-lo. Como um ativo sem visualizadores recai
no acesso baseado em datasets, dar um visualizador aos novos ativos torna esse fallback inalcançável para eles:
um colega que antes conseguia abrir um dashboard novo por ter acesso ao dataset deixa de conseguir,
a menos que compartilhe um dos grupos do criador. Ativos existentes não são tocados — só os ativos
criados depois de habilitar a feature flag são afetados.

A mesma restrição afeta a execução em segundo plano com identidade fixa. Alertas, relatórios e
thumbnails que rodam como uma conta de serviço `FixedExecutor` (via `ALERT_REPORTS_EXECUTE_AS` ou
`THUMBNAIL_EXECUTE_AS`) alcançam um gráfico ou dashboard pelo fallback de dataset quando essa conta
não é editora nem visualizadora. Quando um novo ativo fica limitado aos grupos do criador, esse
fallback some; então a renderização falha em `raise_for_access`, a menos que a conta executora seja admin,
editora ou compartilhe um desses grupos. Se um executor fixo precisar renderizar ativos de que não é dono,
dê a ele o acesso necessário (torne-o admin ou adicione-o aos grupos relevantes) — ou deixe a
feature flag desligada.

A configuração atribui grupos como *visualizadores*, e não editores; então os membros dos grupos têm acesso somente leitura e
não podem modificar nem excluir o ativo.

<a id="sql-execution-security-considerations"></a>

### Considerações de segurança na execução de SQL

O Apache Superset inclui recursos pensados para oferecer salvaguardas ao interagir com bancos conectados, como a configuração `DISALLOWED_SQL_FUNCTIONS`. Ela busca impedir a execução de funções de banco ou variáveis de sistema potencialmente perigosas diretamente pelas interfaces do Superset, como o SQL Lab.

Porém, é crucial entender o seguinte:

**O Superset não é um firewall de banco de dados**: as verificações nativas do Superset, como `DISALLOWED_SQL_FUNCTIONS`, são uma camada de proteção, mas não garantem segurança completa contra todas as ameaças no nível do banco nem contra técnicas avançadas de contorno (como métodos específicos de injeção via comentários). Elas devem ser vistas como complemento, e não substituto, de uma segurança robusta no banco.

**A configuração é fundamental**: a eficácia das salvaguardas do Superset depende muito da configuração adequada pelo administrador. Isso inclui manter a lista `DISALLOWED_SQL_FUNCTIONS`, gerenciar com cuidado as feature flags (como `ENABLE_TEMPLATE_PROCESSING`) e configurar adequadamente as demais opções de segurança.

**A segurança do banco é primordial**: a responsabilidade final por proteger o acesso ao banco, controlar permissões e impedir a execução não autorizada de funções é dos administradores de banco (DBAs) e das equipes de segurança que gerenciam a instância do banco.

**Práticas recomendadas no banco**: recomendamos fortemente aplicar boas práticas de segurança no nível do banco, incluindo:

- **Menor privilégio**: conectar o Superset com contas de banco dedicadas, com as permissões mínimas necessárias para o funcionamento do Superset (normalmente leitura nos schemas/tabelas necessários).
- **Papéis e permissões do banco**: usar papéis e permissões nativos do banco para restringir o acesso a funções sensíveis, variáveis de sistema (como `@@hostname`), schemas ou tabelas.
- **Segurança de rede**: usar controles no nível da rede, como firewalls ou proxies de banco, para restringir conexões.
- **Auditoria**: habilitar auditoria no banco para monitorar as consultas executadas e os padrões de acesso.

Combinando as salvaguardas configuráveis do Superset com práticas fortes de segurança no banco, você obtém uma postura de segurança mais robusta e em camadas.

**Acesso a amostras de datasets**: o endpoint `get_samples()` agora aplica controle de acesso no nível do datasource. Os usuários só conseguem buscar linhas de amostra de datasets aos quais receberam acesso explícito — a mesma verificação de permissão aplicada ao rodar consultas de gráficos. Isso fecha uma brecha anterior em que acesso não autenticado ou com poucos privilégios podia obter dados de amostra.

<a id="rest-api-for-user--role-management"></a>

### API REST para gestão de usuários e papéis

O Flask-AppBuilder suporta uma API REST para CRUD de usuários,
mas esse recurso está em beta e não vem habilitado no Superset.
Para habilitá-lo, defina o seguinte na configuração do Superset:

```python
FAB_ADD_SECURITY_API = True
```

Depois de configurado, a documentação dos endpoints adicionais de "Security" aparece no Swagger para você explorar.

<a id="api-key-authentication"></a>

### Autenticação por API key

O Superset suporta API keys de longa duração para contas de serviço, pipelines de CI/CD e integrações programáticas (incluindo clientes MCP).

> **Veja também:** exemplos de uso de API keys em PHP, Python, Rust, Go, Node.js e no n8n estão em
> [Integrações](../../user-docs/integracoes/README.md).

<a id="enabling-api-key-authentication"></a>

#### Habilitando a autenticação por API key

A autenticação por API key vem **desabilitada por padrão**. Para ligá-la, defina o valor de configuração do Flask-AppBuilder no `superset_config.py` e também habilite a feature flag correspondente, para expor a interface de gestão:

```python
FAB_API_KEY_ENABLED = True

FEATURE_FLAGS = {
    "FAB_API_KEY_ENABLED": True,
}
```

O valor de configuração registra o blueprint `ApiKeyApi` no backend; a feature flag controla se a interface de gestão de chaves aparece para o usuário. Veja a documentação de [Feature flags](../configuration/feature-flags.md) para mais sobre configuração de feature flags.

<a id="creating-an-api-key"></a>

#### Criando uma API key

Depois de habilitado, cada usuário gerencia as próprias chaves na página de perfil:

1. Abra o menu do usuário (canto superior direito) e clique em **Info** para ir à página User Info
2. Expanda a seção **API Keys**
3. Clique em **+ API Key**
4. Informe um nome e, opcionalmente, selecione escopos de recursos
5. Copie o token gerado — ele só é exibido uma vez

Só usuários com as permissões `can_read` e `can_write` em `ApiKey` (concedidas por padrão aos Admins) podem gerenciar API keys.

<a id="using-an-api-key"></a>

#### Usando uma API key

Passe a chave como token Bearer no cabeçalho `Authorization`:

```
Authorization: Bearer <your-api-key>
```

Isso funciona em todos os endpoints da API REST e no MCP server. A requisição é executada com as permissões do usuário que criou a chave.

<a id="api-key-scopes"></a>

#### Escopos de API keys

O diálogo de criação pode restringir uma API key a ações de recursos do MCP, como
`superset:dashboard:read` ou `superset:chart:write`. Um escopo é uma restrição
adicional: ele nunca concede uma permissão que o usuário criador ainda não
tenha pelo RBAC do Superset. Escopos de escrita também cobrem as operações de atualização e exclusão
daquele recurso; `superset:sqllab:write` cobre a execução de SQL.

Chaves criadas sem escopos mantêm o comportamento legado, só com RBAC. As restrições de chaves
com escopo descritas aqui são aplicadas pelo MCP server; as rotas normais da API REST
continuam aplicando as verificações de RBAC existentes do Superset.

<a id="use-cases"></a>

#### Casos de uso

- **Pipelines de CI/CD** — exportações e importações automatizadas de gráficos/dashboards
- **Integrações MCP** — conectar assistentes de IA sem login interativo
- **Serviços externos** — dashboards incorporados em outras aplicações
- **Contas de serviço** — credenciais de longa duração que não expiram com os cookies de sessão

> **Cuidado:** guarde as API keys com segurança. Qualquer pessoa com uma chave válida pode fazer requisições em nome do usuário que a criou. Revogue as chaves imediatamente se forem comprometidas, excluindo-as da seção **API Keys** da sua página User Info.

<a id="customizing-permissions"></a>

### Customizando permissões

As permissões expostas pelo FAB são muito granulares e permitem um alto grau de
customização. O FAB cria automaticamente muitas permissões para cada modelo
criado (can_add, can_delete, can_show, can_edit, …) e para cada view.
Além disso, o Superset pode expor permissões mais granulares, como **all_datasource_access**.

**Não recomendamos alterar os 3 papéis base, pois o Superset é construído sobre um conjunto de
premissas a respeito deles**. É possível, porém, criar seus próprios papéis e combiná-los com os existentes.

<a id="permissions"></a>

### Permissões

Os papéis são compostos por um conjunto de permissões, e o Superset tem muitas categorias de
permissões. Estas são as diferentes categorias:

- Modelo e ação: modelos são entidades como Dashboard, Slice ou User. Cada modelo tem
  um conjunto fixo de permissões, como **can_edit**, **can_show**, **can_delete**, **can_list**, **can_add**
  e assim por diante. Por exemplo, você pode permitir que um usuário exclua dashboards adicionando **can_delete** na
  entidade Dashboard a um papel e dando esse papel ao usuário.
- Views: views são páginas web individuais, como a do Explore ou a do SQL Lab.
  Quando concedidas a um usuário, ele vê essa view nos itens de menu e consegue carregar a página.
- Fonte de dados: para cada fonte de dados, é criada uma permissão. Se o usuário não tiver
  a permissão `all_datasource_access` concedida, ele só verá os gráficos ou explorará as fontes de dados que lhe foram concedidas
- Banco de dados: conceder acesso a um banco permite ao usuário acessar todas as
  fontes de dados desse banco e consultá-lo no SQL Lab, desde que as permissões específicas
  do SQL Lab tenham sido concedidas ao usuário

<a id="restricting-access-to-a-subset-of-data-sources"></a>

### Restringindo o acesso a um subconjunto de fontes de dados

Recomendamos dar ao usuário o papel **Gamma** mais os papéis que acrescentam
acesso a fontes de dados específicas. Recomendamos criar papéis individuais para
cada perfil de acesso. Por exemplo, os usuários do time Financeiro podem ter acesso a um conjunto de
bancos e fontes de dados; essas permissões podem ser consolidadas em um único papel.
Os usuários com esse perfil então recebem o papel **Gamma** como base para
os modelos e views que podem acessar, e esse papel Finance, que é uma coleção de permissões sobre objetos de dados.

Um usuário pode ter vários papéis associados. Por exemplo, um executivo do time
Financeiro poderia receber os papéis **Gamma**, **Finance** e **Executive**. O papel **Executive**
poderia dar acesso a um conjunto de fontes de dados e dashboards disponíveis só para executivos.
Na tela **Dashboards**, o usuário só vê aqueles a que tem acesso,
com base nos papéis e permissões atribuídos.

<a id="row-level-security"></a>

### Segurança em nível de linha (Row Level Security)

Com os filtros de segurança em nível de linha (no menu **Security**), você pode criar filtros
atribuídos a um dataset específico e a um conjunto de sujeitos.
Se quiser que os membros do time Financeiro só acessem
as linhas em que `department = "finance"`, você pode:

- Criar um filtro de Row Level Security com essa cláusula (`department = "finance"`)
- Depois atribuir a cláusula ao sujeito do papel **Finance** e ao dataset a que se aplica

O campo **clause**, que pode conter texto arbitrário, é então acrescentado à cláusula WHERE da
instrução SQL gerada. Assim, você pode até criar um filtro
para os últimos 30 dias e aplicá-lo a um sujeito específico, com uma cláusula
como `date_field > DATE_SUB(NOW(), INTERVAL 30 DAY)`. Também é possível usar
várias condições: `client_id = 6` AND `advertiser="foo"` etc.

As cláusulas de RLS também suportam **templates Jinja** quando `ENABLE_TEMPLATE_PROCESSING` está habilitado, então você pode escrever filtros dinâmicos como
`user_id = '{{ current_username() }}'` para restringir linhas conforme o usuário logado.

<a id="filter-types"></a>

#### Tipos de filtro

Há dois tipos de filtro de RLS:

- **Regular** — a cláusula é aplicada quando o usuário que consulta corresponde a um dos
  sujeitos atribuídos ao filtro. Use para restringir o que usuários, papéis ou grupos específicos
  podem ver.
- **Base** — a cláusula é aplicada a **todos** os usuários, _exceto_ os que correspondem aos sujeitos
  atribuídos. Use para definir uma restrição padrão da qual sujeitos privilegiados (ex.: o sujeito do papel Admin)
  ficam isentos. Por exemplo, um filtro Base com cláusula `1 = 0` e o sujeito do papel Admin
  ocultaria todas as linhas de todos, exceto do Admin — útil como base de "negar por padrão".

<a id="group-keys-and-filter-combination"></a>

#### Chaves de grupo e combinação de filtros

Todos os filtros de RLS aplicáveis são combinados antes de entrar na consulta. As regras de
combinação são:

- Filtros com a **mesma chave de grupo** são combinados com **OR** (qualquer correspondência dentro
  do grupo basta).
- Grupos de filtros diferentes (chaves de grupo diferentes, ou sem chave de grupo) são combinados com
  **AND** (todos os grupos precisam corresponder).
- Filtros **sem chave de grupo** são tratados, cada um, como um grupo próprio e sempre entram com AND.

Por exemplo, se um dataset tem três filtros:

| Filtro | Cláusula                   | Chave de grupo |
| ------ | -------------------------- | -------------- |
| F1     | `department = 'Finance'`   | `department`   |
| F2     | `department = 'Marketing'` | `department`   |
| F3     | `region = 'Europe'`        | `region`       |

A cláusula WHERE resultante seria:

```sql
(department = 'Finance' OR department = 'Marketing') AND (region = 'Europe')
```

> **Cuidado — filtros conflitantes:** é possível criar filtros que conflitam e produzem um resultado vazio. Por
> exemplo, os filtros `client_id = 4` e `client_id = 5` **sem uma chave de grupo compartilhada**
> são combinados com AND, gerando `client_id = 4 AND client_id = 5`, que nunca
> é verdadeiro.
>
> Se a intenção é que sejam alternativas, atribua a eles a **mesma chave de grupo**, para que
> sejam combinados com OR.

<a id="rls-and-virtual-sql-based-datasets"></a>

#### RLS e datasets virtuais (baseados em SQL)

Os filtros de RLS são atribuídos a **datasets**, e não diretamente às tabelas do banco. Isso
tem implicações importantes ao trabalhar com datasets virtuais (baseados em SQL):

- **Datasets físicos** (baseados diretamente em uma tabela ou view) — os filtros de RLS atribuídos ao
  dataset são acrescentados como cláusulas WHERE à consulta.
- **Datasets virtuais** (definidos por uma consulta SQL customizada) — os filtros de RLS atribuídos diretamente ao
  dataset virtual são aplicados à consulta _externa_ que envolve o SQL do dataset.
  Além disso, os filtros de RLS dos **datasets físicos subjacentes** referenciados no SQL do
  dataset virtual são injetados na subconsulta interna de cada tabela referenciada.

Quando `ALLOW_ADHOC_SUBQUERY` está habilitado, subconsultas em colunas, métricas e filtros de gráficos
também recebem os filtros de RLS dos datasets referenciados, e esses filtros entram na
chave de cache do gráfico. Cada predicado é associado à sua tabela qualificada na
chave de cache; então atribuições diferentes dos mesmos predicados a tabelas diferentes
não compartilham resultados em cache. Para nomes de tabela não qualificados em engines que não mudam de schema
por consulta, o schema de execução da conexão tem precedência quando pode ser
descoberto. O schema configurado no dataset continua como fallback para a busca de RLS e as
chaves de cache quando nem os parâmetros de conexão nem o inspector fornecem um schema.
As chaves de cache de RLS de expressões são coletadas sem montar a consulta do gráfico nem rodar
pré-consultas de limite de séries; a descoberta de schema é compartilhada com a busca de RLS do SQL do dataset.
Para descobrir predicados, cada template de expressão é renderizado com o contexto que a execução da consulta
usa (inclusive o de uma pré-consulta de limite de séries), antes da busca no cache e
sem chamar macros que dependem do warehouse ou de quem visualiza. Parâmetros de template e as macros
que só leem os filtros e parâmetros de URL da requisição (`filter_values`, `get_filters`,
`url_param`) são avaliados. Outras macros, como `presto.latest_partition`, `dataset`,
`metric`, `get_time_filter` e as funções `current_user_*`, não são chamadas: uma
expressão que usa uma delas recebe uma chave de cache limitada ao usuário atual, em vez dos
predicados de RLS. Sintaxe de template literal produzida por um template não é avaliada de novo.

Por exemplo, se você tem:

1. Um dataset físico `orders` com o filtro de RLS `region = 'US'`
2. Um dataset virtual definido como `SELECT * FROM orders WHERE status = 'active'`

Um usuário afetado pelo filtro de RLS verá, na prática:

```sql
SELECT * FROM (
  SELECT * FROM orders WHERE (region = 'US') AND status = 'active'
) ...
```

**Considerações-chave para datasets virtuais:**

- Em geral, você **não** precisa duplicar filtros de RLS nos datasets físico e virtual
  — os filtros do dataset físico são aplicados automaticamente na hora da consulta.
- Se você atribuir um filtro de RLS diretamente a um dataset virtual, a cláusula precisa referenciar
  colunas disponíveis na _saída_ do dataset virtual, e não necessariamente as colunas da tabela
  subjacente.
- No **SQL Lab**, a RLS só é aplicada quando a feature flag `RLS_IN_SQLLAB` está habilitada:
  consultas a tabelas que têm datasets associados com filtros de RLS recebem então
  os predicados adequados injetados automaticamente.
- Ao distinguir uma referência a CTE de uma tabela física, o parser SQL normaliza a caixa das
  letras ASCII em nomes sem aspas no PostgreSQL, Oracle e Snowflake, preservando
  nomes entre aspas. Ele não adivinha mapeamentos de caixa fora do ASCII, que podem depender do
  conjunto de caracteres do banco. Uma referência a CTE que difira só na caixa de letras não ASCII
  pode, portanto, receber uma verificação de acesso a tabela ou um filtro de RLS extra. Use a mesma
  grafia não ASCII na declaração da CTE e nas referências para evitar isso.

<a id="rls-indicator-in-the-dataset-list-and-explore"></a>

#### Indicador de RLS na lista de datasets e no Explore

Quando um dataset tem um ou mais filtros de RLS aplicáveis, o Superset mostra um selo de cadeado
ao lado do nome do dataset na lista **Datasets** e ao lado do seletor de dataset
no **Explore**. Passar o mouse sobre o selo mostra uma tooltip com o nome de cada
filtro aplicável, o tipo (Regular ou Base), a chave de grupo (se houver), os sujeitos atribuídos
(rotulados "Roles" na tooltip, mas podem incluir usuários e grupos) e a
cláusula.

Esse selo também mostra filtros herdados das tabelas físicas
referenciadas por um dataset virtual (baseado em SQL), como descrito acima. Filtros herdados
são marcados como "from underlying table" na tooltip, e uma nota de resumo aparece
sempre que algum dos filtros listados for herdado, e não atribuído diretamente ao
dataset. A detecção de filtros herdados depende de o parser SQL do Superset conseguir
identificar as tabelas referenciadas e associá-las a um dataset físico por nome,
schema e banco; então é "melhor esforço": referências não interpretáveis ou não associadas não
exibirão um filtro no selo, mesmo que ele se aplique na hora da consulta.

O selo é só um auxílio de visibilidade — não muda quais filtros são aplicados a
uma consulta. Use a API REST de RLS descrita abaixo se precisar confirmar exatamente quais
filtros afetam um dataset.

<a id="checking-rls-filters-via-the-api"></a>

#### Verificando filtros de RLS pela API

Você pode usar a API REST de RLS para auditar quais filtros estão configurados e quais datasets
eles afetam. Isso exige a permissão `can_read` no recurso `Row Level Security`.

**Listar todas as regras de RLS:**

```
GET /api/v1/rowlevelsecurity/
```

**Filtrar as regras de RLS de um dataset específico** (com a sintaxe de consulta [Rison](https://github.com/Nanonid/rison)):

```
GET /api/v1/rowlevelsecurity/?q=(filters:!((col:tables,opr:rel_m_m,value:<dataset_id>)))
```

**Filtrar as regras de RLS por sujeito:**

```
GET /api/v1/rowlevelsecurity/?q=(filters:!((col:subjects,opr:rel_m_m,value:<subject_id>)))
```

**Ver detalhes de uma regra específica** (incluindo cláusula, datasets atribuídos e sujeitos):

```
GET /api/v1/rowlevelsecurity/<id>
```

A resposta inclui o `name` do filtro, `filter_type` (Regular ou Base), `clause`,
`group_key`, as `tables` atribuídas (com id, schema e table_name) e os `subjects` atribuídos.

> **Dica — auditando a RLS de datasets virtuais:** para achar todas as regras de RLS que podem afetar um dataset virtual, consulte o endpoint
> de listagem filtrando pelo ID desse dataset, para as regras atribuídas diretamente. Depois, verifique também
> os datasets físicos referenciados no SQL do dataset virtual, já que os filtros de RLS deles
> também são aplicados na hora da consulta.

<a id="user-sessions"></a>

### Sessões de usuário

O Superset usa o [Flask](https://pypi.org/project/Flask/)
e o [Flask-Login](https://pypi.org/project/Flask-Login/) para gerenciar as sessões de usuário.

Cookies de sessão são usados para manter informações de sessão e o estado do usuário entre requisições;
embora não contenham informações pessoais do usuário, servem para identificar
uma sessão de usuário no servidor.
O cookie de sessão é criptografado com a `SECRET_KEY` da aplicação e não pode ser lido pelo cliente.
Por isso é muito importante manter a `SECRET_KEY` em segredo e com um valor aleatório seguro, único e complexo.

O Flask e o Flask-Login oferecem várias opções de configuração para controlar o comportamento das sessões.

- Configurações relevantes do Flask:

`SESSION_COOKIE_HTTPONLY`: (padrão: `False`): controla se os cookies devem ser definidos com a flag `HttpOnly`.

`SESSION_COOKIE_SECURE`: (padrão: `False`) os navegadores só enviam cookies em requisições via
HTTPS se o cookie estiver marcado como "secure". A aplicação precisa ser servida via HTTPS para isso fazer sentido.

`SESSION_COOKIE_SAMESITE`: (padrão: "Lax") impede o navegador de enviar este cookie em requisições entre sites.

`PERMANENT_SESSION_LIFETIME`: (padrão: "31 dias") a duração de uma sessão permanente, como objeto `datetime.timedelta`.

<a id="switching-to-server-side-sessions"></a>

#### Mudando para sessões no servidor

Sessões no servidor têm vantagens de segurança e desempenho sobre sessões no cliente.
Habilitando sessões no servidor, os dados da sessão ficam no servidor e só um ID de sessão
é enviado ao cliente. Quando um usuário faz login, uma sessão é criada no servidor e o ID da sessão
é enviado ao cliente em um cookie. O cliente envia o ID da sessão a cada requisição, e o
servidor o usa para recuperar os dados da sessão.
No logout, a sessão é destruída no servidor e o cookie de sessão é excluído no cliente.
Isso reduz o risco de ataques de replay e de sequestro de sessão.

O Superset usa o [Flask-Session](https://flask-session.readthedocs.io/en/latest/) para gerenciar sessões no servidor.
Para habilitar essa extensão, defina:

```python
SESSION_SERVER_SIDE = True
```

O Flask-Session oferece várias interfaces de backend de sessão para o Flask. Veja o
[guia de proteção para produção](securing_superset.md#session-management-security-critical)
para um exemplo completo com Redis.

<a id="reset-a-user-password-from-the-command-line"></a>

### Redefinindo a senha de um usuário pela linha de comando

Para contas que usam a autenticação por banco do Superset (`AUTH_TYPE = AUTH_DB`),
um operador com acesso ao servidor do Superset pode redefinir uma senha esquecida
com a CLI do Flask AppBuilder. Rode o comando no mesmo ambiente e com a
mesma configuração da aplicação Superset em execução, para que ele se conecte ao
banco de metadados correto:

```bash
superset fab reset-password --username alice
```

Troque `alice` pelo **nome de usuário** da conta, e não pelo nome de exibição nem pelo e-mail.
O comando pede a nova senha duas vezes e oculta o que você digita.
Omitir `--password` mantém a nova senha fora do comando e do histórico do shell.

No Docker Compose do repositório, rode-o dentro do contêiner da aplicação:

```bash
docker compose exec superset superset fab reset-password --username alice
```

Use os mesmos arquivos e opções de projeto do Compose que você usou para subir a
implantação. O nome de serviço `superset` funciona qualquer que seja o nome gerado do contêiner.
Se o comando informar que o usuário não foi encontrado, confira o nome de usuário e a
configuração do banco de metadados antes de tentar de novo.

Para contas autenticadas por LDAP, OAuth ou outro meio externo, redefina a senha
no provedor de identidade. Este comando atualiza a senha guardada no
banco de metadados do Superset; ele não muda as credenciais em um provedor de
identidade externo.

### Content Security Policy (CSP)

O Superset usa a extensão [Talisman](https://pypi.org/project/flask-talisman/) para permitir implementar uma
[Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP), uma
camada extra de segurança que ajuda a detectar e mitigar certos tipos de ataque, incluindo
Cross-Site Scripting (XSS) e injeção de dados.

Uma CSP permite que os administradores do servidor reduzam ou eliminem os vetores pelos quais o XSS pode
ocorrer, especificando os domínios que o navegador deve considerar fontes válidas de scripts executáveis.
Um navegador compatível com CSP só executa scripts carregados de arquivos vindos desses domínios permitidos,
ignorando todos os outros (inclusive scripts inline e atributos HTML de tratamento de eventos).

Uma política é descrita por uma série de diretivas, cada uma descrevendo a política para
um tipo de recurso ou área. Veja as diretivas possíveis
[aqui](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy).

É extremamente importante configurar corretamente uma Content Security Policy ao implantar o Superset, para
evitar vários tipos de ataque. O Superset oferece duas variáveis no `config.py` para implantar uma CSP:

- `TALISMAN_ENABLED` tem padrão `True`; defina como `False` para desabilitar a CSP
- `TALISMAN_CONFIG` contém a definição da política em si (_veja o exemplo abaixo_) e quaisquer
  outros argumentos a passar ao Talisman.

> **Nota da tradução:** o [guia de proteção para produção](./securing_superset.md) afirma que, a partir do Superset 4.0, o
> Talisman vem desabilitado por padrão (`TALISMAN_ENABLED = False`). Confira o valor no `config.py` da sua versão e
> defina-o explicitamente no seu `superset_config.py`.

Em modo de produção, o Superset verifica na inicialização se há uma
CSP. Se não houver, emite um aviso com os riscos de segurança. Em ambientes
onde as políticas de CSP são definidas fora do Superset, por outro software, os administradores podem desativar
esse aviso com a chave `CONTENT_SECURITY_POLICY_WARNING` no `config.py`.

<a id="csp-requirements"></a>

#### Requisitos de CSP

- O Superset precisa da diretiva CSP `style-src unsafe-inline` para funcionar.

  ```
  style-src 'self' 'unsafe-inline'
  ```

- Só scripts marcados com um [nonce](https://content-security-policy.com/nonce/) podem ser carregados e executados.
  O nonce é uma string aleatória gerada automaticamente pelo Talisman a cada carregamento de página.
  Você obtém o valor atual do nonce chamando a macro Jinja `csp_nonce()`.

  ```html
  <script nonce="{{ csp_nonce() }}">
    /* my script */
  </script>
  ```

- Alguns dashboards carregam imagens via data URIs e exigem `data:` no `img-src`

  ```
  img-src 'self' data:
  ```

- Gráficos MapBox usam workers e precisam se conectar aos servidores do MapBox, além da origem do Superset

  ```
  worker-src 'self' blob:
  connect-src 'self' https://api.mapbox.com https://events.mapbox.com
  ```

- Gráficos Cartodiagram pedem dados de mapas (imagens e JSON) a recursos externos que podem ser editados pelos usuários,
  e por isso exigem uma lista de domínios permitidos ou um curinga (`'*'`) em `img-src` e `connect-src`.

- As demais diretivas CSP têm padrão `'self'`, limitando o conteúdo à mesma origem do servidor do Superset.

Para ajustar a configuração de CSP fornecida às suas necessidades, siga as instruções e exemplos da
[Content Security Policy Reference](https://content-security-policy.com/)

<a id="other-talisman-security-considerations"></a>

#### Outras considerações de segurança do Talisman

Definir `TALISMAN_ENABLED = True` ativa a proteção do Talisman com seus argumentos padrão,
dos quais `content_security_policy` é só um. Eles estão na
[documentação do Talisman](https://pypi.org/project/flask-talisman/), em _Options_.
Em geral, melhoram a segurança, mas os administradores devem saber que existem.

Em particular, a opção `force_https = True` (`False` por padrão) pode quebrar Alertas e Relatórios
do Superset se os workers estiverem configurados para acessar os gráficos por um `WEBDRIVER_BASEURL` começando
com `http://`. Desde que a implantação do Superset exija https antes, por exemplo,
via balanceador de carga ou gateway de aplicação, deve ser aceitável manter essa
opção desabilitada. Caso contrário, você pode habilitar `force_https` assim:

```python
TALISMAN_CONFIG = {
    "force_https": True,
    "content_security_policy": { ...
```

<a id="configuring-talisman-in-superset"></a>

#### Configurando o Talisman no Superset

As configurações do Talisman no Superset podem ser alteradas pelo superset_config.py. Se precisar ajustar políticas de segurança, você pode sobrescrever a configuração padrão.

Exemplo: sobrescrevendo a configuração do Talisman no superset_config.py para carregar imagens do S3 ou de outras fontes externas.

```python
TALISMAN_CONFIG = {
    "content_security_policy": {
        "base-uri": ["'self'"],
        "default-src": ["'self'"],
        "img-src": [
            "'self'",
            "blob:",
            "data:",
            "https://apachesuperset.gateway.scarf.sh",
            "https://static.scarf.sh/",
            # "https://cdn.brandfolder.io", # Uncomment when SLACK_ENABLE_AVATARS is True  # noqa: E501
            "ows.terrestris.de",
            "aws.s3.com", # Add Your Bucket or external data source
        ],
        "worker-src": ["'self'", "blob:"],
        "connect-src": [
            "'self'",
            "https://api.mapbox.com",
            "https://events.mapbox.com",
        ],
        "object-src": "'none'",
        "style-src": [
            "'self'",
            "'unsafe-inline'",
        ],
        "script-src": ["'self'", "'strict-dynamic'"],
    },
    "content_security_policy_nonce_in": ["script-src"],
    "force_https": False,
    "session_cookie_secure": False,
}
```

Para mais informações sobre a configuração do Talisman, veja
https://superset.apache.org/admin-docs/configuration/networking-settings/#changing-flask-talisman-csp
(tradução em [Configurações de rede e segurança](../configuration/networking-settings.md#changing-flask-talisman-csp)).

<a id="reporting-security-vulnerabilities"></a>

### Reportando vulnerabilidades de segurança

A Apache Software Foundation adota uma postura rigorosa para eliminar problemas de segurança em seus
projetos de software. O Apache Superset é muito sensível e receptivo a problemas relacionados a seus
recursos e funcionalidades.

Se você tiver preocupações sobre a segurança do Superset ou descobrir uma vulnerabilidade ou ameaça
potencial, não hesite em contatar a Apache Security Team pelo e-mail
security@apache.org. No e-mail, informe o nome do projeto, Superset, com a descrição do
problema ou ameaça potencial. Recomendamos também indicar como reproduzir o
problema. A equipe de segurança e a comunidade do Superset vão responder depois de avaliar e
analisar o que foi encontrado.

ATENÇÃO: reporte o problema de segurança pelo e-mail de segurança antes de divulgá-lo
publicamente. A ASF Security Team mantém uma página descrevendo como vulnerabilidades
e ameaças potenciais são tratadas; veja [a página deles](https://apache.org/security/committers.html)
para mais detalhes.
