# Tree

O componente Tree exibe dados hierárquicos em estrutura de árvore. Permite recursos como seleção, expansão e arrastar e soltar.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/tree). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `checkable` | boolean |  | Adiciona um Checkbox antes dos nós da árvore |
| `defaultExpandAll` | boolean |  | Se expande todos os nós da árvore por padrão |
| `disabled` | boolean |  | Se a árvore está desabilitada |
| `draggable` | boolean |  | Define se a árvore ou o nó pode ser arrastado |
| `multiple` | boolean |  | Permite selecionar vários nós da árvore |
| `selectable` | boolean |  | Se pode ser selecionado |
| `showIcon` | boolean |  | Controla se o nó de ícone é exibido |
| `showLine` | boolean |  | Mostra uma linha de conexão |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const treeData = [
    {
      title: 'Databases',
      key: 'databases',
      children: [
        { title: 'PostgreSQL', key: 'postgres' },
        { title: 'MySQL', key: 'mysql' },
        { title: 'SQLite', key: 'sqlite' },
      ],
    },
    {
      title: 'Charts',
      key: 'charts',
      children: [
        { title: 'Bar Chart', key: 'bar' },
        { title: 'Line Chart', key: 'line' },
        { title: 'Pie Chart', key: 'pie' },
      ],
    },
  ];
  return <Tree treeData={treeData} defaultExpandAll />;
}
```

## Árvore com checkbox

```tsx
function CheckableTree() {
  const [checkedKeys, setCheckedKeys] = React.useState(['postgres']);
  const treeData = [
    {
      title: 'Databases',
      key: 'databases',
      children: [
        { title: 'PostgreSQL', key: 'postgres' },
        { title: 'MySQL', key: 'mysql' },
      ],
    },
    {
      title: 'Charts',
      key: 'charts',
      children: [
        { title: 'Bar Chart', key: 'bar' },
        { title: 'Line Chart', key: 'line' },
      ],
    },
  ];
  return (
    <Tree
      treeData={treeData}
      checkable
      defaultExpandAll
      checkedKeys={checkedKeys}
      onCheck={setCheckedKeys}
    />
  );
}
```

## Com linhas e ícones

```tsx
function LinesAndIcons() {
  const treeData = [
    {
      title: 'Dashboards',
      key: 'dashboards',
      children: [
        { title: 'Sales Dashboard', key: 'sales' },
        { title: 'Marketing Dashboard', key: 'marketing' },
      ],
    },
    {
      title: 'Reports',
      key: 'reports',
      children: [
        { title: 'Weekly Report', key: 'weekly' },
        { title: 'Monthly Report', key: 'monthly' },
      ],
    },
  ];
  return <Tree treeData={treeData} showLine showIcon defaultExpandAll />;
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `checkable` | `boolean` | `false` | Adiciona um Checkbox antes dos nós da árvore |
| `defaultExpandAll` | `boolean` | `false` | Se expande todos os nós da árvore por padrão |
| `disabled` | `boolean` | `false` | Se a árvore está desabilitada |
| `draggable` | `boolean` | `false` | Define se a árvore ou o nó pode ser arrastado |
| `multiple` | `boolean` | `false` | Permite selecionar vários nós da árvore |
| `selectable` | `boolean` | `true` | Se pode ser selecionado |
| `showIcon` | `boolean` | `false` | Controla se o nó de ícone é exibido |
| `showLine` | `boolean` | `false` | Mostra uma linha de conexão |
| `treeData` | `any` | `[{"title":"parent 1","key":"0-0","children":[{"title":"parent 1-0","key":"0-0-0","children":[{"title":"leaf","key":"0-0-0-0"},{"title":"leaf","key":"0-0-0-1"},{"title":"leaf","key":"0-0-0-2"}]},{"title":"parent 1-1","key":"0-0-1","children":[{"title":"leaf","key":"0-0-1-0"}]},{"title":"parent 1-2","key":"0-0-2","children":[{"title":"leaf","key":"0-0-2-0"},{"title":"leaf","key":"0-0-2-1"}]}]}]` | - |
| `defaultExpandedKeys` | `any` | `["0-0","0-0-0"]` | - |

## Importação

```tsx
import { Tree } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Tree/Tree.stories.tsx).
