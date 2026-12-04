# Input

O componente Input da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/input). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `allowClear` | boolean |  |  |
| `disabled` | boolean |  |  |
| `showCount` | boolean |  |  |
| `type` | select | `text`, `password`, `email`, `number`, `tel`, `url`, `search` | Tipo do input HTML |
| `variant` | select | `outlined`, `borderless`, `filled` | Variante de estilo do campo |
| `defaultValue` | text |  | Valor padrão do campo |
| `id` | text |  | Atributo HTML id |
| `maxLength` | number |  | Tamanho máximo do campo |
| `status` | select | `error`, `warning` | Status de validação |
| `size` | select | `large`, `middle`, `small` | Tamanho do campo |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Input
      type="text"
      variant="outlined"
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `allowClear` | `boolean` | `false` | - |
| `disabled` | `boolean` | `false` | - |
| `showCount` | `boolean` | `false` | - |
| `type` | `string` | `"text"` | Tipo do input HTML |
| `variant` | `string` | `"outlined"` | Variante de estilo do campo |

## Importação

```tsx
import { Input } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Input/Input.stories.tsx).
