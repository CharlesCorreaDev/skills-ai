# MetadataBar

MetadataBar exibe uma linha de itens de metadados (informações de SQL, editores, última modificação, tags, dashboards etc.) que se recolhem de forma responsiva conforme a largura disponível.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/design-system/metadatabar). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `title` | text |  |  |
| `createdBy` | text |  |  |
| `modifiedBy` | text |  |  |
| `description` | text |  |  |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const items = [
    { type: 'sql', title: 'Click to view query' },
    {
      type: 'editor',
      createdBy: 'Jane Smith',
      editors: ['John Doe', 'Mary Wilson'],
      createdOn: 'a week ago',
    },
    {
      type: 'lastModified',
      value: 'a week ago',
      modifiedBy: 'Jane Smith',
    },
    { type: 'tags', values: ['management', 'research', 'poc'] },
  ];
  return <MetadataBar items={items} />;
}
```

## Metadados mínimos

```tsx
function MinimalMetadata() {
  const items = [
    { type: 'editor', createdBy: 'Admin', editors: ['Admin'], createdOn: 'yesterday' },
    { type: 'lastModified', value: '2 hours ago', modifiedBy: 'Admin' },
  ];
  return <MetadataBar items={items} />;
}
```

## Metadados completos

```tsx
function FullMetadata() {
  const items = [
    { type: 'sql', title: 'SELECT * FROM ...' },
    { type: 'editor', createdBy: 'Jane Smith', editors: ['Jane Smith', 'John Doe', 'Bob Wilson'], createdOn: '2 weeks ago' },
    { type: 'lastModified', value: '3 days ago', modifiedBy: 'John Doe' },
    { type: 'tags', values: ['production', 'finance', 'quarterly'] },
    { type: 'dashboards', title: 'Used in 12 dashboards' },
    { type: 'description', value: 'This chart shows quarterly revenue breakdown by region and product line.' },
    { type: 'rows', title: '1.2M rows' },
    { type: 'table', title: 'public.revenue_data' },
  ];
  return <MetadataBar items={items} />;
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `title` | `string` | `"Added to 3 dashboards"` | - |
| `createdBy` | `string` | `"Jane Smith"` | - |
| `modifiedBy` | `string` | `"Jane Smith"` | - |
| `description` | `string` | `"To preview the list of dashboards go to More settings."` | - |
| `items` | `any` | `[{"type":"sql","title":"Click to view query"},{"type":"editor","createdBy":"Jane Smith","editors":["John Doe","Mary Wilson"],"createdOn":"a week ago"},{"type":"lastModified","value":"a week ago","modifiedBy":"Jane Smith"},{"type":"tags","values":["management","research","poc"]},{"type":"dashboards","title":"Added to 3 dashboards","description":"To preview the list of dashboards go to More settings."}]` | Itens exibidos na barra de metadados. O tipo `editor` mostra editores/criadores. |

## Importação

```tsx
import { MetadataBar } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/MetadataBar/MetadataBar.stories.tsx).
