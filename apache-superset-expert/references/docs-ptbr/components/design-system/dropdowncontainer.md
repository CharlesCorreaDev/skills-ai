# DropdownContainer

DropdownContainer organiza itens na horizontal e move os que não cabem para um popover em dropdown. Redimensione o contêiner para ver o comportamento de overflow.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/design-system/dropdowncontainer). Controles disponíveis:

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const items = Array.from({ length: 6 }, (_, i) => ({
    id: 'item-' + i,
    element: React.createElement('div', {
      style: {
        minWidth: 120,
        padding: '4px 12px',
        background: '#e6f4ff',
        border: '1px solid #91caff',
        borderRadius: 4,
      },
    }, 'Filter ' + (i + 1)),
  }));
  return (
    <div style={{ width: 400, resize: 'horizontal', overflow: 'auto', border: '1px solid #e8e8e8', padding: 16 }}>
      <DropdownContainer items={items} />
      <div style={{ marginTop: 8, color: '#999', fontSize: 12 }}>
        Drag the right edge to resize and see items overflow into a dropdown
      </div>
    </div>
  );
}
```

## Com filtros de seleção

```tsx
function SelectFilters() {
  const items = ['Region', 'Category', 'Date Range', 'Status', 'Owner'].map(
    (label, i) => ({
      id: 'filter-' + i,
      element: React.createElement('div', {
        style: { minWidth: 150, padding: '4px 12px', background: '#f5f5f5', border: '1px solid #d9d9d9', borderRadius: 4 },
      }, label + ': All'),
    })
  );
  return (
    <div style={{ width: 500, resize: 'horizontal', overflow: 'auto', border: '1px solid #e8e8e8', padding: 16 }}>
      <DropdownContainer items={items} />
    </div>
  );
}
```

## Importação

```tsx
import { DropdownContainer } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/DropdownContainer/DropdownContainer.stories.tsx).
