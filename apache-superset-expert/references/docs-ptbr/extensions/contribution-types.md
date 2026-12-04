<a id="contribution-types"></a>

# Tipos de contribuição

Para facilitar o desenvolvimento de extensões, definimos um conjunto de tipos de contribuição bem definidos que as extensões podem implementar. Esses tipos de contribuição são os blocos de construção das extensões, permitindo que interajam com a aplicação hospedeira e ofereçam novas funcionalidades.

## Frontend

Os tipos de contribuição de frontend permitem que as extensões ampliem a interface do Superset com novas views, comandos e itens de menu. As contribuições de frontend são registradas diretamente no código, a partir do ponto de entrada `index.tsx` da extensão.

### Views

As extensões podem adicionar novas views ou painéis à aplicação hospedeira, como painéis customizados no SQL Lab, dashboards ou outros componentes de UI. As áreas de contribuição têm identificação única (ex.: `sqllab.panels` para painéis do SQL Lab), permitindo integração fluida em partes específicas da aplicação.

```typescript
import { views } from '@apache-superset/core';
import MyPanel from './MyPanel';

views.registerView(
  { id: 'my-extension.main', name: 'My Panel Name' },
  'sqllab.panels',
  MyPanel,
);
```

<a id="where-a-view-can-go"></a>

#### Onde uma view pode ficar

Uma localização é uma string com pontos que nomeia onde a view é renderizada: `sqllab.panels`
é a área de painéis do SQL Lab; `global.page`, uma página própria. Ela é passada para
`registerView`; nada sobre ela é declarado no `extension.json`, que
não carrega nenhuma contribuição.

| Localização | Onde é renderizada | Props |
| --- | --- | --- |
| `navbar.right` | Na extremidade direita da barra de navegação, em todas as páginas | — |
| `home.sectionPrimary` | Uma seção da página Home, antes das seções do próprio Superset | — |
| `home.section` | Uma seção da página Home, depois das seções do próprio Superset | — |
| `dashboard.header` | Ao lado do título do dashboard | — |
| `dashboard.headerActions` | No menu de overflow (`...`) do dashboard | — |
| `dashboard.editActions` | Ao lado de Save, enquanto o dashboard está sendo editado | — |
| `dashboard.panel` | Entre o cabeçalho do dashboard e a grade de gráficos, em largura total | — |
| `dashboard.sidebar` | Uma coluna à direita da grade de gráficos, com no máximo `min(400px, 33vw)` de largura. Conteúdo mais largo é cortado, não rolado, então dimensione as contribuições de forma fluida e renderize popups na raiz da página | — |
| `dashboard.chartActions` | No menu de overflow (`...`) de um gráfico individual | — |
| `dashboard.chartNameCell` | Ao lado do nome de um gráfico individual no dashboard | `{ assetId }` |
| `explore.header` | Ao lado do título do gráfico no Explore | — |
| `explore.panel` | Entre o cabeçalho do Explore e o gráfico, na largura da coluna do gráfico | — |
| `listView.{chart,dashboard,dataset}.nameCell` | Ao lado do nome de um item, na listagem daquele tipo e no arquivo | `ListViewItemProps` |
| `listView.{chart,dashboard,dataset}.actions` | Nos botões de ação de uma linha da listagem | `ListViewItemProps` |
| `listView.{chart,dashboard,dataset}.deleteConfirmation` | No diálogo que pede ao leitor que confirme a exclusão de um item | `{ assetId }` |
| `listView.dashboard.statusCell` | Ao lado do status publicado/rascunho de uma linha de dashboard | `ListViewItemProps` |
| `listView.rls.nameCell` | Ao lado do nome de uma regra, na listagem de Row Level Security | `{ assetId }` |
| `listView.rls.actions` | Nos botões de ação da linha de uma regra | `{ assetId }` |
| `listView.rls.deleteConfirmation` | No diálogo que pede ao leitor que confirme a exclusão de uma regra | `{ assetId }` |
| `rls.ruleForm` | Acima do formulário no modal Add Rule / Edit Rule | `{ assetId? }` |
| `sqllab.{leftSidebar,rightSidebar,panels,editor,statusBar,results,queryHistory}` | Veja [SQL Lab](./extension-points/sqllab.md) | — |

Uma localização marcada com — renderiza o componente sem props. Tudo de que esse
componente precisa, ele pede: o contexto vem do namespace da superfície em que
está, do mesmo jeito que um painel do SQL Lab lê `sqlLab.getCurrentTab()`. Isso
mantém o que uma localização fornece fora do contrato publicado da view, para que possa
mudar sem quebrar uma extensão.

As localizações que passam props são as que renderizam **o mesmo componente
uma vez por linha ou por gráfico**. Ali o hospedeiro tem várias instâncias de um
mesmo registro na tela ao mesmo tempo, então não há um ativo "atual" para um namespace
informar, e o ativo é a única coisa que o componente não consegue descobrir
sozinho:

- `{ assetId }` é a chave primária do ativo ao lado do qual o componente é
  renderizado.
- `views.ListViewItemProps` é `{ assetId, archived? }`, descrito em
  [Linhas de listagem](#linhas-de-listagem).

As duas localizações de menu de overflow estão marcadas com —, embora uma delas fique
ao lado de um único gráfico. Uma view contribuída ali é composta em um menu que o
hospedeiro monta, e não renderizada pelo componente de slot que repassa props; então
não recebe nada e lê o que precisa do mesmo jeito que qualquer superfície
de instância única.

```tsx
const ReviewTag = ({ assetId }: { assetId: number }) => ...;

views.registerView<{ assetId: number }>(
  { id: 'acme.reviews.chartNameCell', name: 'Review status' },
  'dashboard.chartNameCell',
  ReviewTag,
);
```

Uma ação contribuída em `dashboard.editActions` é o caso de instância única:
ela pode precisar que as edições atuais do autor sejam efetivadas antes de agir sobre elas,
e não pode efetivá-las sozinha; então lê o namespace do dashboard em vez de
receber algo.

```tsx
const SendForReview = () => {
  const [unsaved, setUnsaved] = useState(dashboard.hasUnsavedChanges());
  useEffect(() => {
    const sub = dashboard.onDidChangeUnsavedChanges(setUnsaved);
    return () => sub.dispose();
  }, []);

  return (
    <Button
      disabled={!unsaved}
      onClick={async () => {
        await dashboard.save();
        requestReview();
      }}
    />
  );
};
```

Nenhuma localização renderiza nada até que uma extensão contribua com ela, então
um Superset sem extensões instaladas tem exatamente o mesmo layout de antes. Várias
extensões podem contribuir com a mesma localização; elas são renderizadas na ordem em que
se registraram.

<a id="the-navigation-bar"></a>

#### A barra de navegação

`navbar.right` fica na extremidade interna do grupo da direita da barra de navegação,
antes dos controles do próprio Superset, e por isso está na tela em todas as páginas.
Isso a torna o lugar para um único controle compacto — um indicador de status, ou um
gatilho para um painel que a extensão controla — e não para algo que precise de
espaço:

```tsx
views.registerView(
  { id: 'acme.reviews.navbar', name: 'Reviews' },
  'navbar.right',
  ReviewsIndicator,
);
```

O lado esquerdo da barra é a própria navegação, e não há localização de view
para ele.

<a id="the-home-page"></a>

#### A página Home

`home.section` adiciona uma seção recolhível de largura total à página Home,
junto de Recents, Dashboards, Charts e Saved queries, e depois delas: o
conteúdo próprio da página continua onde o leitor espera encontrá-lo.

A seção tem o layout de uma das seções do próprio Superset. O `name` da view é o
título, então escreva-o para alguém que ainda não abriu a seção; o
componente é renderizado quando a pessoa a abre, o que significa que nada do que ele busca
é buscado para leitores que nunca a abrem.

```tsx
views.registerView(
  { id: 'acme.reviews.home', name: 'Pending approvals' },
  'home.section',
  ApprovalsSection,
);
```

<a id="list-rows"></a>

#### Linhas de listagem

As localizações `listView` renderizam uma vez por linha e entregam ao componente
`views.ListViewItemProps`, para que ele consiga distinguir as linhas.

```tsx
const RowMarker = ({ assetId, archived }: views.ListViewItemProps) => ...;

views.registerView<views.ListViewItemProps>(
  { id: 'acme.reviews.chartRow', name: 'Review status' },
  'listView.chart.nameCell',
  RowMarker,
);
```

`assetId` é a chave primária do item daquela linha — a única pista que o
componente tem, já que o mesmo componente é renderizado em todas as linhas.

A localização leva o nome do tipo de ativo que a linha contém, não da página em que
a linha está; assim, cada uma é renderizada **pelas duas** listagens que mostram aquele tipo de
ativo: a listagem própria do tipo e o arquivo (**Settings → Recently
Archived**), que lista gráficos, dashboards e datasets arquivados em uma única
página e renderiza a localização que o tipo selecionado implica. Uma extensão que
marca linhas de gráficos, portanto, registra uma vez e aparece nas duas.

As duas listagens diferem no estado em que o ativo está, e isso a localização
não consegue dizer, então a linha diz: `archived` é `true` em uma linha do arquivo
e ausente nas demais. Leia-o antes de oferecer qualquer coisa que aja sobre o ativo
onde ele está — um ativo arquivado não pode ser aberto até que alguém o recupere —
ou antes de descrever o ativo como se estivesse ativo.

Prefira `nameCell` a uma coluna própria para qualquer coisa que normalmente está
ausente. Uma coluna sempre vazia custa largura a todo leitor em toda linha, enquanto
nada ao lado de um nome não ocupa espaço algum.

<a id="row-level-security-rules"></a>

#### Regras de segurança em nível de linha (RLS)

A linha de uma regra carrega o mesmo `views.ListViewItemProps` de qualquer outra linha de listagem,
com `assetId` sendo a chave primária da regra. `archived` nunca é definido: regras são
excluídas de vez, não arquivadas, então não há uma segunda listagem para elas.

Uma regra é criada e editada em um modal, e não em uma página própria, então
o formulário é a região da própria superfície, e não uma das células da listagem; e
`rls.ruleForm` renderiza acima dele — onde o leitor precisa saber que a regra está
retida para revisão antes de começar a editar, e não depois.

Ele recebe `{ assetId?: number }`, que deliberadamente não é
`ListViewItemProps`: uma regra sendo adicionada ainda não tem chave primária, e a ausência de
`assetId` é o que diz à view que ela está diante de uma criação e não de uma edição.

```tsx
const RuleNotice = ({ assetId }: { assetId?: number }) =>
  assetId === undefined ? <NewRuleNotice /> : <RuleStatus ruleId={assetId} />;

views.registerView(
  { id: 'acme.reviews.ruleForm', name: 'Review status' },
  'rls.ruleForm',
  RuleNotice,
);
```

<a id="commands"></a>

### Comandos

As extensões podem definir comandos customizados executáveis na aplicação hospedeira, como ações sensíveis ao contexto ou opções de menu. Cada comando especifica um identificador único, um título, um ícone opcional e uma descrição. Os comandos podem ser invocados pelos usuários por menus, atalhos de teclado ou outros elementos de UI.

```typescript
import { commands } from '@apache-superset/core';

commands.registerCommand(
  {
    id: 'my-extension.copy-query',
    title: 'Copy Query',
    icon: 'CopyOutlined',
    description: 'Copy the current query to clipboard',
  },
  () => {
    // Command implementation
  },
);
```

### Menus

As extensões podem contribuir com novos itens de menu ou menus de contexto na aplicação hospedeira, oferecendo aos usuários ações e opções adicionais. Cada item de menu especifica a view e o comando a executar, a área de destino e a posição (`primary`, `secondary` ou `context`). As áreas de contribuição de menu têm identificação única (ex.: `sqllab.editor` para o editor do SQL Lab).

```typescript
import { menus } from '@apache-superset/core';

menus.registerMenuItem(
  { view: 'sqllab.editor', command: 'my-extension.copy-query' },
  'sqllab.editor',
  'primary',
);

menus.registerMenuItem(
  { view: 'sqllab.editor', command: 'my-extension.prettify' },
  'sqllab.editor',
  'secondary',
);

menus.registerMenuItem(
  { view: 'sqllab.editor', command: 'my-extension.clear' },
  'sqllab.editor',
  'context',
);
```

<a id="editors"></a>

### Editores

As extensões podem substituir os editores de texto padrão do Superset por implementações customizadas. Isso permite experiências de edição aprimoradas com frameworks alternativos como Monaco, CodeMirror ou soluções próprias. Quando uma extensão registra um editor para uma linguagem, ele substitui o editor padrão em todos os lugares que usam aquela linguagem (SQL Lab, Dashboard Properties, editores de CSS etc.).

```typescript
import { editors } from '@apache-superset/core';
import MonacoSQLEditor from './MonacoSQLEditor';

editors.registerEditor(
  {
    id: 'my-extension.monaco-sql',
    name: 'Monaco SQL Editor',
    languages: ['sql'],
  },
  MonacoSQLEditor,
);
```

Veja [Ponto de extensão de editores](./extension-points/editors.md) para detalhes de implementação.

### Chat

As extensões podem adicionar uma interface de chat ao Superset registrando um componente de gatilho e um componente de painel. O hospedeiro controla o layout, o estado aberto/fechado e o modo de exibição — a extensão só fornece a UI. O painel pode ser exibido como uma sobreposição flutuante ou acoplado como uma barra lateral redimensionável ao lado do conteúdo da página, e a preferência do usuário é persistida entre recarregamentos.

```tsx
import { chat } from '@apache-superset/core';
import ChatTrigger from './ChatTrigger';
import ChatPanel from './ChatPanel';

chat.registerChat(
  { id: 'my-org.my-chat', name: 'My Chat' },
  ChatTrigger,
  ChatPanel,
);
```

Veja [Chat](./extension-points/chat.md) para detalhes de implementação.

<a id="charts"></a>

### Gráficos

Desenhe um gráfico a partir do seu form data com `charts.AssetChart`. O hospedeiro roda a
consulta e desenha o resultado com o plugin que o form data indica, então o que você
vê é o que aquele gráfico seria, e você nunca toca na store Redux, nas actions de
chart-data nem no `SuperChart`:

```tsx
import { useMemo } from 'react';
import { charts } from '@apache-superset/core';

function Preview() {
  const formData = useMemo(
    () => ({ viz_type: 'table', datasource: '12__table', row_limit: 50 }),
    [],
  );
  return <charts.AssetChart formData={formData} height={320} />;
}
```

`formData` é o mesmo objeto que o Explore mantém para um gráfico; `viz_type` e
`datasource` (`"<id>__<type>"`) são o que ele precisa. `height` e `width`
têm padrão `"100%"`, o que exige um elemento pai com tamanho próprio. O
componente mostra seu próprio estado de carregamento, a mensagem de erro da própria consulta
quando ela falha e uma mensagem simples quando o form data não indica `viz_type`;
um plugin que lança erro ao desenhar fica contido na área do gráfico.

Passe um `formData` estável: o componente consulta de novo sempre que a identidade dele
muda. Ele consulta como um gráfico não salvo e não salva, não usa cache de um
gráfico salvo, não aplica filtros da página ao redor e não retorna as linhas.

<a id="deferred-writes"></a>

### Escritas adiadas (deferred writes)

Uma extensão pode se colocar entre um salvamento e o ativo que ele alteraria — uma
revisão a quatro olhos, uma publicação agendada, um sistema externo de aprovação — e
responder `202 Accepted` com a escrita registrada, e não executada. O
namespace `deferredWrites` é como o hospedeiro sinaliza isso sem saber qual
extensão o fez, nem se alguma está instalada.

Lendo uma, em um ponto de salvamento:

```ts
import { deferredWrites } from '@apache-superset/core';

// `read` takes the parsed body together with its response. A bare `Response`
// always reads as applied: the marker is in a body that has not been read.
const deferred = deferredWrites.read({ json: await response.json(), response });
if (deferred) {
  // `message` is written by whoever deferred the write, because only they
  // know what happens next. Show it; do not compose your own.
  toast(deferred.message);
  return;
}
```

Anunciando uma, para que outras superfícies fiquem sabendo:

```ts
deferredWrites.announce(deferred);

const subscription = deferredWrites.onDidDefer(write => {
  // a write was accepted and not applied
});

// and, when you are done listening
subscription.dispose();
```

Registrar um oráculo também retorna um `Disposable`. Só um pode estar registrado
por vez, então uma extensão que recarrega precisa retirar o antigo, ou seu
segundo registro é recusado:

```ts
const oracle = deferredWrites.registerOracle({
  wouldDefer: async (assetType, assetIds) =>
    Object.fromEntries(assetIds.map(id => [String(id), false])),
});

// on teardown
oracle.dispose();
```

Uma extensão que retém escritas também responde perguntas sobre elas de antemão,
registrando um oráculo. `wouldDefer` pergunta se uma escrita seria retida;
`mayProceed`, se uma ação pode prosseguir; e `heldVersion`, o que mostrar
no lugar do ativo atual. Sem nada registrado, todas as respostas são as permissivas, então
uma instalação sem essa extensão se comporta exatamente como hoje.

**Isto é um contrato, não uma funcionalidade.** Nada no núcleo chama esses métodos ainda: o
hospedeiro os declara para que uma extensão tenha o que responder, e os pontos de
salvamento que perguntariam vêm depois. Uma extensão pode registrar um oráculo hoje
e nada o consultará.

Um `202` sozinho não significa que uma escrita foi retida. O Superset já responde `202`
para trabalho assíncrono comum — uma sincronização de permissões enfileirada, dados de gráfico
assíncronos globais, capturas de tela, miniaturas, SQL Lab assíncrono — em que o trabalho está
rodando e o resultado está a caminho. Uma escrita retida diz isso no corpo:

```json
{ "deferred": true, "message": "Held for review." }
```

`id` e `count` são opcionais junto desses dois: `id` identifica o que estiver
retendo a escrita, e é oferecido ao hospedeiro como `reference.id` para um
link; `count` diz quantas escritas uma resposta adiou, como em uma exclusão
em lote. Qualquer outra coisa no corpo é ignorada.

`deferred: true` é o que `read` e `isDeferredWrite` procuram. Sem isso,
a resposta é lida como resultado, que é a leitura correta para todos os outros
`202` que o Superset envia.

Deliberadamente não se chama "review". Revisão é um dos motivos para reter uma escrita; o
contrato trata do resultado, não da motivação.

<a id="pages"></a>

### Páginas

As extensões podem adicionar uma página própria: uma tela inteira em uma URL própria,
em oposição a uma view que ocupa um slot dentro de uma tela que o Superset já tem.

Uma página é uma view registrada em uma localização reservada. Não há nada a
declarar no `extension.json`: como toda outra contribuição, uma página é
registrada no código.

```typescript
import { views } from '@apache-superset/core';
import ReviewQueue from './ReviewQueue';

views.registerView(
  { id: 'acme.tools.review-queue', name: 'Review queue' },
  views.PAGE_LOCATION,
  ReviewQueue,
);
```

<a id="choosing-an-id"></a>

#### Escolhendo um id

Você dá o nome da página; o Superset decide onde ela é servida. O hospedeiro a serve em
`/extensions/pages/<id>` — então `acme.tools.review-queue` acima fica em
`/extensions/pages/acme.tools.review-queue`. Todas as páginas ficam sob esse único
prefixo controlado pelo hospedeiro, então o id de uma página não consegue alcançar um endereço que o Superset já
responde.

Prefixe o id com o id da sua própria extensão, como acima. Os ids são globais entre
todas as extensões instaladas, e um id duplicado substitui o registro anterior
com um aviso, assim como um comando duplicado.

O id vira um único segmento de caminho, então não pode conter `/`, `?`, `#` nem
`%`. Registrar um que contenha lança erro, porque a rota nunca casaria com ele
e a página nunca abriria.

<a id="appearing-in-the-navigation"></a>

#### Aparecendo na navegação

Uma página não tem entrada até que você registre um item de menu para ela. O item indica a
página que abre; o rótulo dele é o `name` daquela página.

```typescript
import { menus } from '@apache-superset/core';

menus.registerMenuItem(
  { page: 'acme.tools.review-queue', icon: 'DatabaseOutlined' },
  menus.NAVBAR_LOCATION,
  'primary',
);
```

Para uma tela administrativa, use o dropdown Settings e indique o grupo a que
ela pertence:

```typescript
menus.registerMenuItem(
  { page: 'acme.tools.review-queue', section: 'Manage' },
  menus.SETTINGS_MENU_LOCATION,
  'primary',
);
```

Um grupo que o Superset não renderizou não é inventado — o item simplesmente não aparece,
assim como um item cuja página ninguém registrou. Use `order` para posicionar um item
entre seus irmãos; sem isso, a ordem é a do bundle que terminou de carregar
primeiro, o que depende do tempo de rede e não de algo que você escolheu.

<a id="restricting-who-may-open-a-page"></a>

#### Restringindo quem pode abrir uma página

Indique uma permissão no registro e a página fica fora da
navegação, e se recusa a abrir, para quem não a tiver.

```typescript
views.registerView(
  { id: 'acme.tools.review-queue', name: 'Review queue' },
  views.PAGE_LOCATION,
  ReviewQueue,
  { classPermissionName: 'AcmeReview', methodPermissionName: 'read' },
);
```

A permissão precisa ser uma que já exista. A escolha usual é a que
sua própria classe `@api` define por meio de `class_permission_name` e
`method_permission_name`, para que a página seja protegida pela mesma permissão que os
dados por trás dela e as duas não se descolem. Uma permissão do hospedeiro também serve, como
`{ classPermissionName: 'Dashboard', methodPermissionName: 'read' }`.

Nada é criado para a página. Isso tem duas consequências que vale conhecer:

- Defina `class_permission_name` explicitamente na sua classe de API. O padrão é o
  nome da classe Python, então renomear a classe fecharia a página silenciosamente.
- Nada é concedido a outros papéis na instalação. Uma permissão que sua própria classe `@api`
  define chega ao Admin quando a classe é registrada — o FAB concede uma permissão
  recém-criada ao papel de administrador —, e uma permissão do hospedeiro já é do
  Admin. Qualquer outra pessoa precisa recebê-la por meio de um papel seu na tela
  Roles; até lá, a página a recusa.

Isso controla o alcance e a divulgação, não os dados. Os endpoints da própria página
são a fronteira de segurança e verificam a mesma permissão no servidor; a rota
do shell exige login e serve o shell para qualquer id de página.

Omita a permissão e a página fica aberta a qualquer usuário autenticado.

<a id="hiding-a-page-behind-a-feature-flag"></a>

#### Escondendo uma página atrás de uma feature flag

Não há campo de feature flag. Uma página que deve sumir com uma flag é
uma página que você não registra:

```typescript
if (isEnabled) {
  views.registerView(/* ... */);
  menus.registerMenuItem(/* ... */);
}
```

Sem nada registrado, não há entrada na navegação, e a URL da página mostra
"not found" — a mesma tela de um id digitado errado. Registrar tardiamente não tem problema:
a navegação e o host de páginas se inscrevem, então a entrada aparece no
momento em que é registrada.

<a id="owning-addresses-beneath-your-own"></a>

#### Controlando endereços abaixo do seu

Tudo abaixo do endereço de uma página pertence a ela. Leia o endereço atual
no namespace `navigation` e pegue a parte depois do seu id:

```typescript
import { navigation } from '@apache-superset/core';

const root = '/extensions/pages/acme.tools.review-queue';
const subPath = navigation.getLocation().pathname.slice(root.length);

navigation.navigateTo(`${root}/42`); // a client-side transition
```

`pathname` é relativo à raiz da aplicação, assim como o caminho que você passa a
`navigateTo`. Em um Superset servido sob um prefixo — `/analytics`, por exemplo —, essa
página continua informando `/extensions/pages/acme.tools.review-queue`, e não
`/analytics/extensions/...`, então o código acima funciona sem alterações onde quer que a
instalação esteja montada. Quando você precisar do prefixo, como ao chamar a API com
`fetch`, peça-o:

```typescript
const root = navigation.getApplicationRoot(); // '/analytics', or '' at the domain root
const response = await fetch(`${root}/extensions/acme/tools/reviews/`);
```

`onDidChangeLocation` informa cada mudança, inclusive entre dois endereços
dentro de uma mesma página — o que `getPage` não consegue, já que ambos são `'extension'`. São
funções simples e um evento, e não hooks do React, então funcionam em um
handler de comando ou em qualquer lugar fora de um componente.

Para abrir uma página a partir de outro lugar, execute o comando do próprio hospedeiro:
`commands.executeCommand('core.navigation.openPage', 'acme.tools.review-queue')`.

## Backend

Os tipos de contribuição de backend permitem que as extensões ampliem as capacidades do servidor do Superset. As contribuições de backend são registradas na inicialização, por meio de classes e funções importadas do arquivo `entrypoint.py`, descoberto automaticamente.

<a id="rest-api-endpoints"></a>

### Endpoints de API REST

As extensões podem registrar endpoints de API REST customizados sob o namespace `/extensions/`. Esse namespace dedicado evita conflitos com os endpoints nativos e separa claramente a funcionalidade do núcleo da das extensões.

```python
from flask import Response
from flask_appbuilder.api import expose, permission_name, protect, safe
from superset_core.rest_api.api import RestApi
from superset_core.rest_api.decorators import api

@api(
    id="my_extension_api",
    name="My Extension API",
    description="Custom API endpoints for my extension",
)
class MyExtensionAPI(RestApi):
    openapi_spec_tag = "My Extension"
    class_permission_name = "my_extension_api"

    @expose("/hello", methods=("GET",))
    @protect()
    @safe
    @permission_name("read")
    def hello(self) -> Response:
        return self.response(200, result={"message": "Hello from extension!"})

# Import the class in entrypoint.py to register it
from .api import MyExtensionAPI
```

**Nota**: o decorator [`@api`](https://github.com/apache/superset/blob/master/superset-core/src/superset_core/rest_api/decorators.py) detecta automaticamente o contexto e gera os caminhos adequados:

- **Contexto de extensão**: `/extensions/{publisher}/{name}/`, com o ID prefixado como `extensions.{publisher}.{name}.{id}`
- **Contexto do hospedeiro**: `/api/v1/`, com o ID original

Para uma extensão com publisher `my-org` e nome `dataset-tools`, o endpoint acima ficaria acessível em:

```
/extensions/my-org/dataset-tools/hello
```

Você também pode informar um parâmetro `resource_name` para adicionar mais um segmento ao caminho:

```python
@api(
    id="analytics_api",
    name="Analytics API",
    resource_name="analytics",  # Adds /analytics to the path
)
class AnalyticsAPI(RestApi):

    @expose("/insights", methods=("GET",))
    @protect()
    @safe
    @permission_name("read")
    def insights(self) -> Response:
        # This endpoint will be available at:
        # /extensions/my-org/dataset-tools/analytics/insights
        return self.response(200, result={"insights": []})
```

<a id="mcp-tools"></a>

### Tools MCP

As extensões podem registrar funções Python como tools MCP que agentes de IA conseguem descobrir e chamar. As tools oferecem funcionalidade executável, como processamento de dados, análises customizadas ou integração com serviços externos. Cada tool especifica um nome único e uma descrição opcional que ajuda os agentes de IA a decidir quando usá-la.

```python
from superset_core.mcp.decorators import tool

@tool(
    name="my-extension.get_summary",
    description="Get a summary of recent query activity",
    tags=["analytics", "queries"],
)
def get_summary() -> dict:
    """Returns a summary of recent query activity."""
    return {"status": "success", "result": {"queries_today": 42}}
```

Veja [Integração MCP](./mcp.md) para detalhes de implementação.

<a id="mcp-prompts"></a>

### Prompts MCP

As extensões podem registrar prompts MCP que oferecem orientação interativa e contexto a agentes de IA. Os prompts ajudam os agentes a entender fluxos de trabalho específicos do domínio, boas práticas ou passos de solução de problemas para os casos de uso da sua extensão.

```python
from superset_core.mcp.decorators import prompt
from fastmcp import Context

@prompt(
    "my-extension.analysis_guide",
    title="Analysis Guide",
    description="Step-by-step guidance for data analysis workflows",
)
async def analysis_guide(ctx: Context) -> str:
    """Provides guidance for data analysis workflows."""
    return """
    # Data Analysis Guide

    Follow these steps for effective analysis:

    1. **Explore your data** - Review available datasets and schema
    2. **Build your query** - Use SQL Lab to craft and test queries
    3. **Visualize results** - Choose the right chart type for your data

    What would you like to analyze today?
    """
```

Veja [Integração MCP](./mcp.md) para detalhes de implementação.

<a id="semantic-layers"></a>

### Camadas semânticas

As extensões podem registrar implementações customizadas de camada semântica, que permitem ao Superset se conectar a frameworks externos de modelagem de dados. Cada camada semântica define como autenticar, descobrir views semânticas (tabelas/métricas/dimensões) e executar consultas no sistema externo.

```python
from superset_core.semantic_layers.decorators import semantic_layer
from superset_core.semantic_layers.layer import SemanticLayer

from my_extension.config import MyConfig
from my_extension.view import MySemanticView


@semantic_layer(
    id="my_platform",
    name="My Data Platform",
    description="Connect to My Data Platform's semantic layer",
)
class MySemanticLayer(SemanticLayer[MyConfig, MySemanticView]):
    configuration_class = MyConfig
    ...
```

Veja [Ponto de extensão de camadas semânticas](./extension-points/semantic-layers.md) para detalhes de implementação.
