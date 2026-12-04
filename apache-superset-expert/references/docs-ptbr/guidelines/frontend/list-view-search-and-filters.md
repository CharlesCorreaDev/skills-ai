<a id="list-view-search-and-filters"></a>

# Busca e filtros em telas de listagem

A barra de filtros de uma página `ListView` (Charts, Dashboards, Users, Row Level Security etc.) oferece duas coisas diferentes, e cada página decide de quais precisa.

- **Busca global** é a caixa de busca sempre visível no início da barra. Um único termo encontra um registro quando aparece em qualquer uma de várias colunas de texto — do jeito que a busca de Charts encontra um gráfico pelo nome, descrição, tipo ou dataset.
- **Filtros por campo** são as "pills" compactas ao lado. Cada uma leva o rótulo do campo que restringe e contém uma condição explícita sobre ele: uma lista de opções, um intervalo de datas, um intervalo numérico ou um campo de texto.

<a id="when-to-add-global-search"></a>

## Quando adicionar a busca global

Adicione-a quando as pessoas procuram registros pelo que lembram deles: um nome, um e-mail, parte de uma descrição. Users, Groups, Charts e Dashboards funcionam assim.

Deixe-a de fora quando os campos úteis são identificadores, números ou dados estruturados, filtrados deliberadamente. O Action Log não tem busca global: seu ID de dashboard, duração e campos JSON são, cada um, uma pill de campo. Não promova um campo à caixa de busca só porque ele vem primeiro, já que nada na página diz ao usuário qual campo a caixa pesquisa.

<a id="semantics"></a>

## Semântica

- A busca global casa o termo, sem diferenciar maiúsculas/minúsculas, como substring de qualquer coluna pesquisável (OR entre colunas). Com o `BaseAllTextFilter` (veja abaixo), espaços nas pontas são removidos, um termo em branco não filtra e `%`, `_` e `\` casam literalmente.
- A busca global, todos os filtros por campo e os `base_filters` da API são combinados com AND, então a busca nunca amplia o que o usuário pode ver.
- Tudo roda na consulta ao banco por trás do endpoint de listagem paginada. O frontend nunca filtra as linhas já carregadas, e mudar a busca ou um filtro volta para a primeira página.
- A caixa de busca e cada pill são limpas de forma independente, e **Clear all** reseta todas.

<a id="backend-define-the-searchable-columns"></a>

## Backend: defina as colunas pesquisáveis

As colunas pesquisáveis são fixadas no servidor, nunca enviadas pelo cliente. Crie uma subclasse de `BaseAllTextFilter` de `superset/utils/filters.py`, dê a ela um `arg_name` e retorne as colunas em `get_columns`:

```python
from superset.utils.filters import BaseAllTextFilter


class GroupAllTextFilter(BaseAllTextFilter):
    arg_name = "group_all_text"

    def get_columns(self) -> list[ColumnElement[Any]]:
        return [Group.name, Group.label, Group.description]
```

Depois registre-a no `search_filters` da API REST, sob uma coluna que já esteja em `search_columns`:

```python
class SupersetGroupApi(GroupApi):
    search_filters = {"name": [GroupAllTextFilter]}
```

O Flask-AppBuilder resolve `{"col": "name", "opr": "group_all_text", "value": "..."}` para o filtro e rejeita colunas que a API não lista em `search_columns`. Retorne colunas do próprio model listado: uma coluna alcançada por um relacionamento um-para-muitos repetiria a linha uma vez para cada item relacionado que casar.

Vários recursos mais antigos (`chart_all_text`, `title_or_slug`, `css_template_all_text` e outros) são anteriores ao `BaseAllTextFilter` e implementam `BaseFilter` diretamente. Eles também fazem OR de um ILIKE entre suas colunas, mas não removem os espaços do termo nem escapam os caracteres do LIKE, então `_` ou `%` na busca agem como curinga. Use `BaseAllTextFilter` para recursos novos.

<a id="frontend-configure-the-filter-bar"></a>

## Frontend: configure a barra de filtros

Adicione o operador all-text ao `ListViewFilterOperator` em `src/components/ListView/types.ts` e depois declare os filtros na página. O `input` de cada filtro decide como ele é apresentado.

```tsx
const filters: ListViewFilters = [
  {
    Header: t('Search'),
    key: 'search',
    id: 'name',
    input: 'search',
    operator: ListViewFilterOperator.GroupAllText,
    placeholder: t('Search groups'),
    toolTipDescription: t('Searches name, label and description'),
  },
  {
    Header: t('Roles'),
    key: 'roles',
    id: 'roles',
    input: 'select',
    operator: ListViewFilterOperator.RelationManyMany,
    selects: roleOptions,
  },
];
```

- `input: 'search'` é a caixa de busca global. Use no máximo uma por página, com um operador all-text. A barra esconde o rótulo para ficar compacta, então `Header` vira o nome acessível do campo, `placeholder` diz o que está sendo pesquisado (seja breve: a caixa tem 176px de largura) e `toolTipDescription` lista as colunas em um ícone de informação dentro da caixa.
- `input: 'text'` é uma condição de texto livre sobre um único campo, renderizada como uma pill com o rótulo `Header`. Use-a para campos que não devem fazer parte da busca global, como IDs. Adicione `numeric: true` quando o campo for uma coluna inteira: o campo passa a aceitar só dígitos, porque a API interpreta qualquer outro texto como "sem valor" e retorna as linhas em que a coluna está vazia.
- `input: 'select'`, `'datetime_range'` e `'numerical_range'` são as demais pills de campo.

A barra de filtros sempre coloca a busca global primeiro, qualquer que seja a ordem de declaração. Se uma página declarar um segundo filtro `search`, ele é renderizado como pill em vez de ser descartado.

<a id="checklist-for-a-new-list-view"></a>

## Checklist para uma nova tela de listagem

1. Decida se as pessoas procuram os registros por texto. Se não, use apenas pills de campo.
2. Se sim, escreva uma subclasse de `BaseAllTextFilter` listando as colunas e registre-a no `search_filters` da API.
3. Adicione o operador ao `ListViewFilterOperator` e declare um filtro `search` com `placeholder` e `toolTipDescription`.
4. Declare uma pill de campo para cada outra condição de que as pessoas precisam.
5. Teste a classe de filtro contra cada coluna, e o endpoint de listagem com a busca combinada a um filtro de campo e com paginação.
