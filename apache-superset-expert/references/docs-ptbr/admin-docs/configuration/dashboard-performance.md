<a id="dashboard-performance"></a>

# Desempenho de dashboards

A velocidade percebida de um dashboard depende de três coisas independentes: quantos
gráficos precisam renderizar, quantas consultas o backend consegue executar
simultaneamente e com que rapidez o data warehouse subjacente devolve os
resultados. O Superset oferece alavancas para as duas primeiras; a terceira cabe ao
seu warehouse. Esta página cobre as alavancas do lado do dashboard e as orientações
práticas sobre elas.

<a id="is-there-a-maximum-chart-count-per-dashboard"></a>

## Existe um número máximo de gráficos por dashboard?

**Nenhum limite rígido é imposto** — o Superset não tem chave de configuração que
limite o número de gráficos em um dashboard. Na prática, os dashboards se comportam
bem com até algumas dezenas de gráficos. Acima disso, você costuma sentir atrito
no carregamento inicial e nas atualizações de cross-filter / intervalo de tempo, mesmo com
as otimizações de carregamento preguiçoso descritas abaixo.

Limites aproximados para ter em mente:

- **Menos de ~25 gráficos**: em geral, nenhum problema perceptível.
- **25 a 50 gráficos**: ainda ok, mas você começa a querer abas para dividir a
  página em blocos que o usuário realmente olha.
- **Mais de ~50 gráficos**: divida em vários dashboards ou use abas
  agressivamente. O gargalo raramente é o próprio Superset — é o
  warehouse executando dezenas de consultas em paralelo e o navegador
  renderizando dezenas de quadros de gráficos.

São orientações, não garantias. Um dashboard com 100 gráficos tipo sparkline
batendo em um cache rápido se comporta de forma muito diferente de um dashboard com
20 agregações pesadas contra um warehouse "frio".

<a id="lazy-rendering--dashboard_virtualization"></a>
## Renderização preguiçosa — `DASHBOARD_VIRTUALIZATION`

O layout de dashboards do Superset é virtualizado no nível das linhas. Gráficos que
estão bem abaixo da posição de rolagem atual do usuário renderizam um placeholder
em vez da visualização até o usuário rolar até eles, e
voltam ao placeholder se ele rolar bem além. O componente do gráfico em si
continua montado o tempo todo — só a visualização é trocada por um
placeholder —, então isso sozinho **não** reduz a carga de consultas no backend; veja
[Busca de dados adiada](#deferred-data-fetch--dashboard_virtualization_defer_data)
abaixo para isso. Vem ligado por padrão.

**Feature flag**: `DASHBOARD_VIRTUALIZATION` (padrão: `True`)

A flag é `stable` e está marcada como em caminho de descontinuação — ou seja, o
comportamento acabará sendo obrigatório, mas a flag ainda existe para que
os operadores possam desligá-la se um layout específico se comportar mal.

**Comportamento** (de `superset-frontend/src/dashboard/components/gridComponents/Row/Row.tsx`):

- A visualização de um gráfico é renderizada quando a linha dele chega a até **1
  altura de viewport** da área visível.
- A visualização de um gráfico volta a ser um placeholder quando a linha dele
  se afasta mais de **4 alturas de viewport** da área visível.
- Abas não selecionadas não renderizam conteúdo algum
  (veja abaixo).
- A volta ao placeholder é pulada no modo **embedded** (assim, um
  dashboard incorporado mantém os gráficos renderizados depois de vistos,
  evitando renderizar de novo ao rolar para cima). As duas metades são puladas na renderização
  **headless / por bot** (para que tarefas de screenshot / relatório carreguem todos os
  gráficos).

<a id="deferred-data-fetch--dashboard_virtualization_defer_data"></a>
## Busca de dados adiada — `DASHBOARD_VIRTUALIZATION_DEFER_DATA`

Por padrão, `DASHBOARD_VIRTUALIZATION` só controla se a *visualização*
de um gráfico é renderizada — o componente do gráfico ainda monta e faz
a requisição de dados imediatamente, qualquer que seja a posição de rolagem.
`DASHBOARD_VIRTUALIZATION_DEFER_DATA` é uma flag complementar que pula
a própria requisição de dados de gráficos que não estão visíveis, útil
para backends em que abrir uma conexão ou compilar uma consulta é caro,
mesmo que o resultado seja descartado. Ela só tem efeito quando
`DASHBOARD_VIRTUALIZATION` também está habilitado — com a virtualização desligada,
todo gráfico é tratado como visível, então não sobra nada para adiar.

**Feature flag**: `DASHBOARD_VIRTUALIZATION_DEFER_DATA` (padrão: `False`)

Habilite-a se você vir picos de carga no warehouse ao *abrir* um dashboard, mesmo
com a maioria dos gráficos fora da tela.

<a id="per-tab-lazy-loading"></a>

## Carregamento preguiçoso por aba

**Isto vem ligado por padrão e não tem flag.** O conteúdo de uma aba só é renderizado
quando o usuário a ativa, então gráficos dentro de uma aba não selecionada não
buscam dados ao abrir o dashboard. Quando o usuário clica na aba, os gráficos
dela montam e buscam dados normalmente.

Na prática: abas são a ferramenta mais eficaz para um dashboard
grande. Dividir 60 gráficos em 4 abas transforma, na prática, a abertura do dashboard
em "carregar ~15 gráficos", e os demais só carregam se o
usuário for procurá-los.

<a id="is-there-a-switch-to-cap-concurrent-chart-queries"></a>

## Existe uma chave para limitar consultas simultâneas de gráficos?

**Não.** O Superset não implementa um limitador de requisições simultâneas
no frontend. Cada gráfico faz sua própria requisição de dados ao montar, e o
navegador cuida do paralelismo — tipicamente ~6 requisições em andamento por origem
com HTTP/1.1, embora HTTP/2 ou HTTP/3 (se a sua implantação terminar o
TLS assim) possam multiplexar bem mais em uma única conexão.
A vazão do backend é limitada pelo número de
workers do Gunicorn na execução síncrona de consultas, ou pelo pool de
workers do Celery quando as [consultas assíncronas](./async-queries-celery.md) estão habilitadas.

Se precisar limitar a carga no warehouse, o lugar certo é:

1. O próprio warehouse (pool de conexões / limites de concorrência).
2. A configuração do Celery no Superset (pool de workers menor quando as
   consultas assíncronas estão ligadas).
3. Dividir gráficos pesados em abas ou dashboards separados (cada
   carregamento de dashboard só busca o que está visível).

<a id="splitting-strategies"></a>

## Estratégias de divisão

Quando um dashboard passa do ponto de desempenho confortável, as opções, em ordem
de esforço, são:

**1. Mover seções para abas.** O mesmo dashboard, mas só os gráficos da aba ativa
buscam dados. É a mudança mais barata e muitas vezes a única necessária.

**2. Usar cache agressivamente.** Um backend de cache Redis (veja
[Cache](./cache.md)) faz com que carregamentos repetidos do dashboard venham do cache,
em vez de bater de novo no warehouse. Isso tem impacto especialmente em
dashboards abertos por muitos usuários em sequência.

**3. Habilitar consultas assíncronas.** A [execução assíncrona de consultas](./async-queries-celery.md)
via Celery desacopla a duração da consulta do tempo de vida da requisição, então um
gráfico lento não bloqueia a página. O usuário vê os outros gráficos aparecerem conforme
as consultas terminam.

**4. Dividir em vários dashboards.** Agrupe gráficos relacionados em dashboards
com propósito específico, em vez de um mega dashboard. Ligue-os a partir de um
dashboard de entrada ou de um menu de navegação.

**5. Pré-agregar no warehouse.** Se a mesma agregação cara
aparece em muitos gráficos, materialize-a como view ou tabela
agendada no warehouse, para que a consulta de cada gráfico seja uma busca barata.

<a id="operational-notes"></a>

## Notas operacionais

- As feature flags acima são definidas no `superset_config.py`, por exemplo:

  ```python
  FEATURE_FLAGS = {
      "DASHBOARD_VIRTUALIZATION": True,
      "DASHBOARD_VIRTUALIZATION_DEFER_DATA": True,
  }
  ```

- Veja [Feature flags](./feature-flags.md) para a lista completa de flags
  suportadas e seus estágios de ciclo de vida.
- Tarefas de screenshot no servidor (alertas, relatórios agendados, thumbnails)
  renderizam o dashboard em um Chromium headless controlado pelo Playwright, que
  ignora intencionalmente a virtualização de linhas, para que o artefato renderizado
  inclua todos os gráficos da aba ativa, e não só os que aparecem sem rolar. O
  "baixar como imagem/PDF" disparado pelo usuário é diferente: ele captura o que está
  renderizado no navegador do próprio usuário, então continua sujeito à
  virtualização como qualquer outra visualização de página. A exportação de metadados/YAML do dashboard
  não renderiza o frontend, então a virtualização também não se aplica
  a ela.
