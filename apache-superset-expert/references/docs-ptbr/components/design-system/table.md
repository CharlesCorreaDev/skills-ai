# Table

Componente de tabela de dados com ordenação, paginação, seleção de linhas, colunas redimensionáveis e reordenáveis, e virtualização para grandes volumes de dados.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/design-system/table). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `size` | select | `small`, `middle`, `large` | Tamanho da tabela. |
| `bordered` | boolean |  | Se mostra todas as bordas da tabela. |
| `loading` | boolean |  | Se a tabela está em estado de carregamento. |
| `sticky` | boolean |  | Se o cabeçalho da tabela é fixo (sticky). |
| `resizable` | boolean |  | Se as colunas podem ser redimensionadas arrastando as bordas. |
| `reorderable` | boolean |  | EXPERIMENTAL: se as colunas podem ser reordenadas arrastando. Pode não funcionar em todos os contextos. |
| `usePagination` | boolean |  | Se habilita a paginação. Quando habilitada, a tabela exibe 5 linhas por página. |
| `key` | number |  |  |
| `name` | text |  |  |
| `category` | text |  |  |
| `price` | number |  |  |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const data = [
    { key: 1, name: 'PostgreSQL', type: 'Database', status: 'Active' },
    { key: 2, name: 'MySQL', type: 'Database', status: 'Active' },
    { key: 3, name: 'SQLite', type: 'Database', status: 'Inactive' },
    { key: 4, name: 'Presto', type: 'Query Engine', status: 'Active' },
  ];
  const columns = [
    { title: 'Name', dataIndex: 'name', key: 'name', width: 150 },
    { title: 'Type', dataIndex: 'type', key: 'type' },
    { title: 'Status', dataIndex: 'status', key: 'status', width: 100 },
  ];
  return <Table data={data} columns={columns} size="small" />;
}
```

## Com paginação

```tsx
function PaginatedTable() {
  const data = Array.from({ length: 20 }, (_, i) => ({
    key: i,
    name: 'Record ' + (i + 1),
    value: Math.round(Math.random() * 1000),
    category: ['A', 'B', 'C'][i % 3],
  }));
  const columns = [
    { title: 'Name', dataIndex: 'name', key: 'name' },
    { title: 'Value', dataIndex: 'value', key: 'value', width: 100 },
    { title: 'Category', dataIndex: 'category', key: 'category', width: 100 },
  ];
  return (
    <Table
      data={data}
      columns={columns}
      size="small"
      pageSizeOptions={['5', '10']}
      defaultPageSize={5}
    />
  );
}
```

## Estado de carregamento

```tsx
function LoadingTable() {
  const columns = [
    { title: 'Name', dataIndex: 'name', key: 'name' },
    { title: 'Status', dataIndex: 'status', key: 'status' },
  ];
  return <Table data={[]} columns={columns} size="small" loading />;
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `size` | `string` | `"small"` | Tamanho da tabela. |
| `bordered` | `boolean` | `false` | Se mostra todas as bordas da tabela. |
| `loading` | `boolean` | `false` | Se a tabela está em estado de carregamento. |
| `sticky` | `boolean` | `true` | Se o cabeçalho da tabela é fixo (sticky). |
| `resizable` | `boolean` | `false` | Se as colunas podem ser redimensionadas arrastando as bordas. |
| `reorderable` | `boolean` | `false` | EXPERIMENTAL: se as colunas podem ser reordenadas arrastando. Pode não funcionar em todos os contextos. |
| `usePagination` | `boolean` | `false` | Se habilita a paginação. Quando habilitada, a tabela exibe 5 linhas por página. |
| `key` | `number` | `5` | - |
| `name` | `string` | `"1GB USB Flash Drive"` | - |
| `category` | `string` | `"Portable Storage"` | - |
| `price` | `number` | `9.99` | - |
| `height` | `number` | `350` | - |
| `defaultPageSize` | `number` | `5` | - |
| `pageSizeOptions` | `any` | `["5","10"]` | - |
| `data` | `any` | `[{"key":1,"name":"Floppy Disk 10 pack","category":"Disk Storage","price":9.99},{"key":2,"name":"DVD 100 pack","category":"Optical Storage","price":27.99},{"key":3,"name":"128 GB SSD","category":"Harddrive","price":49.99},{"key":4,"name":"4GB 144mhz","category":"Memory","price":19.99},{"key":5,"name":"1GB USB Flash Drive","category":"Portable Storage","price":9.99},{"key":6,"name":"256 GB SSD","category":"Harddrive","price":89.99},{"key":7,"name":"1 TB SSD","category":"Harddrive","price":349.99},{"key":8,"name":"16 GB DDR4","category":"Memory","price":59.99},{"key":9,"name":"32 GB DDR5","category":"Memory","price":129.99},{"key":10,"name":"Blu-ray 50 pack","category":"Optical Storage","price":34.99},{"key":11,"name":"64 GB USB Drive","category":"Portable Storage","price":14.99},{"key":12,"name":"2 TB HDD","category":"Harddrive","price":59.99}]` | - |
| `columns` | `any` | `[{"title":"Name","dataIndex":"name","key":"name","width":200},{"title":"Category","dataIndex":"category","key":"category","width":150},{"title":"Price","dataIndex":"price","key":"price","width":100}]` | - |

## Importação

```tsx
import { Table } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Table/Table.stories.tsx).
