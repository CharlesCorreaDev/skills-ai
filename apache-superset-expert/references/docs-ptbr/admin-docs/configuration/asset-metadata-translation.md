<a id="asset-metadata-translation"></a>

# Tradução de metadados de ativos

A internacionalização nativa do Superset (Flask-Babel / gettext) traduz a
**interface da aplicação** — botões, menus, rótulos, mensagens de erro. Ela **não**
traduz conteúdo criado por usuários, como nomes de gráficos, títulos de dashboards
ou rótulos de eixos/métricas, porque eles são guardados como dados, e não como
strings-fonte traduzíveis.

Este recurso permite que uma implantação localize esses metadados criados por usuários, de modo que um gráfico
chamado "Sales" apareça como "Vendas" para um visualizador brasileiro e "Ventes" para um
francês — enquanto o nome canônico armazenado continua inalterado.

> **Informação — contexto:** isto implementa o caminho de leitura discutido no
> [SIP-161](https://github.com/apache/superset/issues/32854). O core do Superset **não**
> armazena essas traduções. Ele chama um `TRANSLATION_HOOK` fornecido pela implantação
> no momento da renderização; onde as traduções ficam e como são
> escritas fica inteiramente a cargo da implantação (um mapa estático, um serviço externo de tradução
> automática, uma tabela no banco, catálogos gettext `.po`, …). Isso mantém
> o core mínimo e a estratégia de armazenamento/autoria plugável.

<a id="enabling"></a>

## Habilitando

Duas condições precisam ser verdadeiras; caso contrário, a tradução é totalmente pulada
(implantações com um só idioma não pagam custo algum):

1. A [feature flag](configuring-superset.md#feature-flags) `ENABLE_I18N_ASSET_TRANSLATIONS`
   está habilitada.
2. Há mais de um idioma configurado em `LANGUAGES`.

```python
# superset_config.py
FEATURE_FLAGS = {
    "ENABLE_I18N_ASSET_TRANSLATIONS": True,
}

BABEL_DEFAULT_LOCALE = "en"
LANGUAGES = {
    "en": {"flag": "us", "name": "English"},
    "fr": {"flag": "fr", "name": "French"},
}
```

Quando habilitado, o texto canônico é sempre retornado inalterado se:

- o locale ativo for o locale padrão (`BABEL_DEFAULT_LOCALE`), ou
- nem `TRANSLATION_HOOK` nem `TRANSLATION_BATCH_HOOK` estiverem configurados, ou
- o hook retornar um valor falso (nenhuma tradução encontrada), ou
- o hook lançar exceção (o erro é registrado no log; o texto original é preservado).

O texto canônico é **sempre** um fallback seguro, então uma tradução ausente ou quebrada
nunca deixa em branco o nome de um gráfico ou dashboard.

<a id="the-translation_hook"></a>

## O `TRANSLATION_HOOK`

Defina um callable no `superset_config.py`. Ele recebe o texto padrão (canônico)
e o locale de destino, mais contexto em argumentos nomeados para desambiguar strings
idênticas, e retorna o texto traduzido — ou um valor falso para recorrer ao fallback.

```python
def TRANSLATION_HOOK(
    default_text: str,
    locale: str,
    **kwargs,  # e.g. model_name="Dashboard", field_name="dashboard_title"
) -> str | None:
    ...
```

> **Dica:** mantenha `**kwargs` por último, para que contexto futuro possa ser adicionado sem quebrar sua
> implementação. Trate o hook como uma consulta pura e determinística, sempre que possível.

<a id="the-translation_batch_hook"></a>

## O `TRANSLATION_BATCH_HOOK`

O `TRANSLATION_HOOK` é chamado uma vez por string, o que é ok para uma consulta
em memória, mas caro se cada chamada for uma consulta a banco ou uma ida e volta na rede. Renderizar um
dashboard resolve todos os nomes de gráficos nele; uma página de atividade recente resolve
todas as entradas.

Para esses armazenamentos, defina `TRANSLATION_BATCH_HOOK`. O Superset entrega a ele
todas as strings que vai renderizar em um contexto e espera de volta um mapeamento:

```python
def TRANSLATION_BATCH_HOOK(
    default_texts: list[str],
    locale: str,
    **kwargs,  # e.g. model_name="Slice", field_name="slice_name"
) -> dict[str, str | None]:
    ...
```

Chaves ausentes no mapeamento retornado — ou mapeadas para um valor falso —
recaem no texto canônico; então, retornar só as strings para as quais você realmente
tem tradução não tem problema.

Quando definido, ele **substitui totalmente** o `TRANSLATION_HOOK`: buscas individuais são
roteadas por ele como um lote de um elemento, então não é preciso configurar
os dois. O Superset também memoriza as resoluções durante a requisição, então uma
string repetida custa uma única busca, não importa quantas vezes seja renderizada.

> **Nota:** o processamento em lote se aplica onde o Superset tem uma coleção inteira antes de renderizá-la —
> os gráficos de um dashboard e a lista "Recents". Nas páginas de **listagem** de gráficos e dashboards,
> cada linha é serializada de forma independente, então elas continuam resolvendo linha
> a linha; apoie seu hook em um cache ou em um mapa em memória se esse caminho for importante
> para você.

<a id="the-i18n-jinja-macro"></a>

## A macro Jinja `i18n`

Conteúdo que passa por
[templates SQL](sql-templating.md) — SQL de datasets
virtuais, colunas calculadas, expressões de métricas, consultas do SQL Lab — pode aderir à
tradução explicitamente:

```jinja
{{ i18n('Sales') }}
```

Isso é resolvido pelo hook de tradução configurado — em lote ou individual — e
pela mesma condição de habilitação; com o recurso desligado, simplesmente retorna o texto
original.

> **Cuidado:** a macro só existe no processador de templates SQL, então alcança strings
> que o Superset renderiza no servidor como parte de uma consulta. Ela **não** alcança rótulos
> que o frontend renderiza a partir de metadados armazenados — entre eles, rótulos de eixos de gráficos e nomes
> de filtros nativos —, onde `{{ i18n('Sales') }}` apareceria literalmente.

<a id="reference-hook-implementations"></a>

## Implementações de referência do hook

São pontos de partida — copie uma para o `superset_config.py` e adapte.

<a id="1-static-dictionary"></a>

### 1. Dicionário estático

Melhor para um conjunto pequeno e fixo de strings gerenciado por um administrador.

```python
_TRANSLATIONS = {
    ("fr", "Sales"): "Ventes",
    ("fr", "Sales Dashboard"): "Tableau de bord des ventes",
    ("mi", "Sales"): "Hokohoko",
}

def TRANSLATION_HOOK(default_text, locale, **kwargs):
    return _TRANSLATIONS.get((locale, default_text))
```

<a id="2-external-machine-translation-service"></a>

### 2. Serviço externo de tradução automática

Sem autoria humana; as strings são traduzidas sob demanda. Use cache agressivo, já que
o hook é chamado por campo a cada renderização.

```python
from functools import lru_cache
# from google.cloud import translate_v2 as translate
# _client = translate.Client()

@lru_cache(maxsize=10_000)
def _translate(text, locale):
    # return _client.translate(text, target_language=locale)["translatedText"]
    ...

def TRANSLATION_HOOK(default_text, locale, **kwargs):
    try:
        return _translate(default_text, locale)
    except Exception:
        return None  # fall back to canonical text
```

<a id="3-gettext-po-catalogs"></a>

### 3. Catálogos gettext `.po`

Reaproveite o ferramental padrão de tradução (Poedit, Transifex, Weblate) que
o Superset já usa para a interface, com a string-fonte como chave. Mantenha um
domínio de catálogo separado (ex.: `assets`), para que as strings de conteúdo não colidam com
as da interface.

```python
import gettext

_CATALOGS = {
    locale: gettext.translation(
        "assets", localedir="/app/asset_translations", languages=[locale]
    )
    for locale in ("fr", "mi")
}

def TRANSLATION_HOOK(default_text, locale, **kwargs):
    catalog = _CATALOGS.get(locale)
    if not catalog:
        return None
    translated = catalog.gettext(default_text)
    return translated if translated != default_text else None
```

<a id="4-database-backed-with-authoring"></a>

### 4. Baseado em banco de dados (com autoria)

Para implantações em que editores precisam cadastrar traduções na aplicação, apoie o hook
em uma tabela e construa (ou gere) uma pequena tela administrativa que grave nela.
Uma referência autocontida desse padrão — modelo da tabela, hook e um fluxo mínimo de
carga/administração — é fornecida como exemplo, e não incluída no core; veja
o exemplo referenciado no repositório do projeto.

Prefira aqui a forma em lote — uma consulta `IN` por coleção, em vez de uma consulta
por string:

```python
def TRANSLATION_BATCH_HOOK(default_texts, locale, **kwargs):
    return my_translation_store.lookup_many(
        locale=locale,
        texts=default_texts,
        model_name=kwargs.get("model_name"),
        field_name=kwargs.get("field_name"),
    )
```

<a id="what-gets-translated"></a>

## O que é traduzido

| Superfície | Campo |
| --- | --- |
| Lista e cards de gráficos / dashboards | `slice_name` / `dashboard_title` |
| Cabeçalho da visualização do dashboard e títulos dos painéis de gráficos | `dashboard_title` / `slice_name` |
| Cards "Recents" da página inicial | títulos dos itens de atividade recente |
| Conteúdo com template SQL via `{{ i18n(...) }}` | qualquer string envolvida |

Os fluxos de edição (os modais de propriedades de gráficos/dashboards e a edição inline de títulos)
sempre operam sobre o nome **canônico**, então um salvamento nunca sobrescreve o
nome armazenado com uma tradução.
