# Label

O componente Label da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/label). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `type` | select | `default`, `info`, `success`, `warning`, `error`, `primary` | Estilo visual do rótulo. |
| `children` | text |  | Texto do rótulo. |
| `monospace` | boolean |  | Usa fonte monoespaçada. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Label
      type="default"
    >
      Label text
    </Label>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `type` | `string` | `"default"` | Estilo visual do rótulo. |
| `children` | `string` | `"Label text"` | Texto do rótulo. |
| `monospace` | `boolean` | `false` | Usa fonte monoespaçada. |

## Importação

```tsx
import { Label } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Label/Label.stories.tsx).
