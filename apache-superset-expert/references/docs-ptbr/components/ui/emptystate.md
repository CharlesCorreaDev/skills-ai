# EmptyState

O componente EmptyState da biblioteca de UI do Superset.

## Todas as variantes

> Galeria visual com todas as variantes disponível na [página oficial](https://superset.apache.org/developer-docs/components/ui/emptystate).

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/emptystate). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `size` | select | `small`, `medium`, `large` | Tamanho do componente de estado vazio. |
| `title` | text |  | Texto do título principal. |
| `description` | text |  | Texto de descrição abaixo do título. |
| `image` | select | `chart.svg`, `document.svg`, `empty-charts.svg`, `empty-dashboard.svg`, `empty-dataset.svg`, `empty-query.svg`, `empty-table.svg`, `empty.svg`, `empty_sql_chart.svg`, `filter-results.svg`, `filter.svg`, `star-circle.svg`, `union.svg`, `vector.svg` | Imagem predefinida a exibir. |
| `buttonText` | text |  | Texto do botão de ação opcional. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <EmptyState
      size="medium"
      title="No Results Found"
      description="Try adjusting your filters or search terms."
      image="filter.svg"
      buttonText="Clear Filters"
      buttonAction={() => alert('Filters cleared!')}
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `size` | `string` | `"medium"` | Tamanho do componente de estado vazio. |
| `title` | `string` | `"No Data Available"` | Texto do título principal. |
| `description` | `string` | `"There is no data to display at this time."` | Texto de descrição abaixo do título. |
| `image` | `string` | `"empty.svg"` | Imagem predefinida a exibir. |
| `buttonText` | `string` | `""` | Texto do botão de ação opcional. |

## Importação

```tsx
import { EmptyState } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/EmptyState/EmptyState.stories.tsx).
