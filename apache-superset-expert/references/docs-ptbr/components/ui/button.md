# Button

O componente Button da biblioteca de UI do Superset.

## Todas as variantes

> Galeria visual com todas as variantes disponível na [página oficial](https://superset.apache.org/developer-docs/components/ui/button).

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/button). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `buttonStyle` | select | `primary`, `secondary`, `dashed`, `danger`, `link` | Variante de estilo do botão. |
| `buttonSize` | select | `xsmall`, `small`, `default` | Tamanho do botão. |
| `children` | text |  | Texto ou conteúdo do botão. |
| `target` | select |  |  |
| `href` | select |  |  |
| `disabled` | boolean |  | Se o botão está desabilitado. |
| `loading` | boolean |  | Se mostra o spinner de carregamento. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Button
      buttonStyle="primary"
      buttonSize="default"
    >
      Button!
    </Button>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `buttonStyle` | `string` | `"primary"` | Variante de estilo do botão. |
| `buttonSize` | `string` | `"default"` | Tamanho do botão. |
| `children` | `string` | `"Button!"` | Texto ou conteúdo do botão. |

## Importação

```tsx
import { Button } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Button/Button.stories.tsx).
