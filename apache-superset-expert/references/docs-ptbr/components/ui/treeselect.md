# TreeSelect

TreeSelect é um componente de seleção que permite escolher itens de uma estrutura em árvore.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/treeselect). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `allowClear` | boolean |  | Se permite limpar o valor selecionado. |
| `disabled` | boolean |  | Se o componente está desabilitado. |
| `multiple` | boolean |  | Se permite seleções múltiplas. |
| `placeholder` | text |  | Texto de placeholder do campo. |
| `showSearch` | boolean |  | Se mostra o campo de busca. |
| `size` | select | `large`, `middle`, `small` | Tamanho do componente. |
| `treeCheckable` | boolean |  | Se mostra nós da árvore com checkbox. |
| `treeDefaultExpandAll` | boolean |  | Se expande todos os nós da árvore por padrão. |
| `treeLine` | boolean |  | Se mostra as linhas da árvore. |
| `variant` | select | `outlined`, `borderless`, `filled` | Variante do componente. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const [value, setValue] = React.useState(undefined);
  const treeData = [
    {
      title: 'Databases',
      value: 'databases',
      children: [
        { title: 'PostgreSQL', value: 'postgres' },
        { title: 'MySQL', value: 'mysql' },
      ],
    },
    {
      title: 'Charts',
      value: 'charts',
      children: [
        { title: 'Bar Chart', value: 'bar' },
        { title: 'Line Chart', value: 'line' },
      ],
    },
  ];
  return (
    <TreeSelect
      style={{ width: 300 }}
      value={value}
      onChange={setValue}
      treeData={treeData}
      placeholder="Select an item"
      allowClear
      treeDefaultExpandAll
    />
  );
}
```

## Seleção múltipla com checkboxes

```tsx
function MultiSelectTree() {
  const [value, setValue] = React.useState([]);
  const treeData = [
    {
      title: 'Databases',
      value: 'databases',
      children: [
        { title: 'PostgreSQL', value: 'postgres' },
        { title: 'MySQL', value: 'mysql' },
        { title: 'SQLite', value: 'sqlite' },
      ],
    },
    {
      title: 'File Formats',
      value: 'formats',
      children: [
        { title: 'CSV', value: 'csv' },
        { title: 'Excel', value: 'excel' },
      ],
    },
  ];
  return (
    <TreeSelect
      style={{ width: 300 }}
      value={value}
      onChange={setValue}
      treeData={treeData}
      treeCheckable
      placeholder="Select data sources"
      treeDefaultExpandAll
      allowClear
    />
  );
}
```

## Com linhas da árvore

```tsx
function TreeLinesDemo() {
  const treeData = [
    {
      title: 'Dashboards',
      value: 'dashboards',
      children: [
        { title: 'Sales Dashboard', value: 'sales' },
        { title: 'Marketing Dashboard', value: 'marketing' },
      ],
    },
    {
      title: 'Charts',
      value: 'charts',
      children: [
        { title: 'Revenue Chart', value: 'revenue' },
        { title: 'User Growth', value: 'growth' },
      ],
    },
  ];
  return (
    <TreeSelect
      style={{ width: 300 }}
      treeData={treeData}
      treeLine
      treeDefaultExpandAll
      placeholder="Browse items"
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `allowClear` | `boolean` | `true` | Se permite limpar o valor selecionado. |
| `disabled` | `boolean` | `false` | Se o componente está desabilitado. |
| `multiple` | `boolean` | `false` | Se permite seleções múltiplas. |
| `placeholder` | `string` | `"Please select"` | Texto de placeholder do campo. |
| `showSearch` | `boolean` | `true` | Se mostra o campo de busca. |
| `size` | `string` | `"middle"` | Tamanho do componente. |
| `treeCheckable` | `boolean` | `false` | Se mostra nós da árvore com checkbox. |
| `treeDefaultExpandAll` | `boolean` | `true` | Se expande todos os nós da árvore por padrão. |
| `treeLine` | `boolean` | `false` | Se mostra as linhas da árvore. |
| `variant` | `string` | `"outlined"` | Variante do componente. |
| `treeData` | `any` | `[{"title":"Node1","value":"0-0","children":[{"title":"Child Node1","value":"0-0-0"},{"title":"Child Node2","value":"0-0-1"}]},{"title":"Node2","value":"0-1","children":[{"title":"Child Node3","value":"0-1-0"}]}]` | - |

## Importação

```tsx
import { TreeSelect } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/TreeSelect/TreeSelect.stories.tsx).
