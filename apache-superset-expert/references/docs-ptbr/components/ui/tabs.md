# Tabs

Componente de abas para alternar entre views ou seções de conteúdo. Suporta vários estilos, posições e tamanhos de abas.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/tabs). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `defaultActiveKey` | text |  |  |
| `type` | inline-radio | `line`, `card`, `editable-card` | Estilo das abas. Opções: line, card, editable-card. |
| `tabPosition` | inline-radio | `top`, `bottom`, `left`, `right` | Posição das abas. Opções: top, bottom, left, right. |
| `size` | inline-radio | `small`, `middle`, `large` | Tamanho das abas. |
| `animated` | boolean |  | Se anima as transições de aba. |
| `centered` | boolean |  | Se centraliza as abas. |
| `tabBarGutter` | number |  | Espaço entre as abas. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Tabs
      defaultActiveKey="1"
      items={[
        { key: '1', label: 'Tab 1', children: 'Content of Tab Pane 1' },
        { key: '2', label: 'Tab 2', children: 'Content of Tab Pane 2' },
        { key: '3', label: 'Tab 3', children: 'Content of Tab Pane 3' },
      ]}
    />
  );
}
```

## Estilo de card

```tsx
function CardTabs() {
  return (
    <Tabs
      type="card"
      defaultActiveKey="1"
      items={[
        { key: '1', label: 'Dashboards', children: 'View and manage your dashboards.' },
        { key: '2', label: 'Charts', children: 'Browse all saved charts.' },
        { key: '3', label: 'Datasets', children: 'Explore available datasets.' },
      ]}
    />
  );
}
```

## Posições das abas

```tsx
function TabPositions() {
  const items = [
    { key: '1', label: 'Tab 1', children: 'Content 1' },
    { key: '2', label: 'Tab 2', children: 'Content 2' },
    { key: '3', label: 'Tab 3', children: 'Content 3' },
  ];
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 24 }}>
      {['top', 'bottom', 'left', 'right'].map(pos => (
        <div key={pos}>
          <h4>{pos}</h4>
          <Tabs tabPosition={pos} defaultActiveKey="1" items={items} />
        </div>
      ))}
    </div>
  );
}
```

## Com ícones

```tsx
function IconTabs() {
  return (
    <Tabs
      defaultActiveKey="1"
      items={[
        { key: '1', label: <><Icons.DashboardOutlined /> Dashboards</>, children: 'Dashboard content here.' },
        { key: '2', label: <><Icons.LineChartOutlined /> Charts</>, children: 'Chart content here.' },
        { key: '3', label: <><Icons.DatabaseOutlined /> Datasets</>, children: 'Dataset content here.' },
        { key: '4', label: <><Icons.ConsoleSqlOutlined /> SQL Lab</>, children: 'SQL Lab content here.' },
      ]}
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `defaultActiveKey` | `string` | `"1"` | - |
| `type` | `string` | `"line"` | Estilo das abas. Opções: line, card, editable-card. |
| `tabPosition` | `string` | `"top"` | Posição das abas. Opções: top, bottom, left, right. |
| `size` | `string` | `"middle"` | Tamanho das abas. |
| `animated` | `boolean` | `true` | Se anima as transições de aba. |
| `centered` | `boolean` | `false` | Se centraliza as abas. |
| `tabBarGutter` | `number` | `8` | Espaço entre as abas. |
| `items` | `any` | `[{"key":"1","label":"Tab 1","children":"Content of Tab Pane 1"},{"key":"2","label":"Tab 2","children":"Content of Tab Pane 2"},{"key":"3","label":"Tab 3","children":"Content of Tab Pane 3"}]` | - |

## Importação

```tsx
import { Tabs } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Tabs/Tabs.stories.tsx).
