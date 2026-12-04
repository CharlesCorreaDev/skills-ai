# List

O componente List da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/list). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `bordered` | boolean |  | Se mostra borda em volta da lista. |
| `split` | boolean |  | Se mostra um divisor entre os itens. |
| `size` | select | `default`, `small`, `large` | Tamanho da lista. |
| `loading` | boolean |  | Se mostra um indicador de carregamento. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const data = ['Dashboard Analytics', 'User Management', 'Data Sources'];
  return (
    <List
      bordered
      dataSource={data}
      renderItem={(item) => <List.Item>{item}</List.Item>}
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `bordered` | `boolean` | `false` | Se mostra borda em volta da lista. |
| `split` | `boolean` | `true` | Se mostra um divisor entre os itens. |
| `size` | `string` | `"default"` | Tamanho da lista. |
| `loading` | `boolean` | `false` | Se mostra um indicador de carregamento. |
| `dataSource` | `any` | `["Dashboard Analytics","User Management","Data Sources"]` | - |

## Importação

```tsx
import { List } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/List/List.stories.tsx).
