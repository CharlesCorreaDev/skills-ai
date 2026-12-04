# Avatar

O componente Avatar da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/avatar). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `children` | text |  | Texto ou iniciais exibidos dentro do avatar. |
| `alt` | text |  |  |
| `gap` | number |  | Espaçamento entre letras dentro do avatar. |
| `shape` | select | `circle`, `square` | Formato do avatar. |
| `size` | select | `small`, `default`, `large` | Tamanho do avatar. |
| `src` | text |  | URL da imagem do avatar. Se informada, substitui o conteúdo filho. |
| `draggable` | boolean |  |  |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Avatar
      alt=""
      gap={4}
      shape="circle"
      size="default"
      src=""
    >
      AB
    </Avatar>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `children` | `string` | `"AB"` | Texto ou iniciais exibidos dentro do avatar. |
| `alt` | `string` | `""` | - |
| `gap` | `number` | `4` | Espaçamento entre letras dentro do avatar. |
| `shape` | `string` | `"circle"` | Formato do avatar. |
| `size` | `string` | `"default"` | Tamanho do avatar. |
| `src` | `string` | `""` | URL da imagem do avatar. Se informada, substitui o conteúdo filho. |
| `draggable` | `boolean` | `false` | - |

## Importação

```tsx
import { Avatar } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Avatar/Avatar.stories.tsx).
