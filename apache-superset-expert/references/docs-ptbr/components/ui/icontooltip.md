# IconTooltip

O componente IconTooltip da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/icontooltip). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `tooltip` | text |  | Texto exibido no tooltip. |
| `placement` | select | `bottom`, `bottomLeft`, `bottomRight`, `left`, `leftBottom`, `leftTop`, `right`, `rightBottom`, `rightTop`, `top`, `topLeft`, `topRight` | Posição do tooltip em relação ao ícone. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <IconTooltip tooltip="Helpful information">
      <Icons.InfoCircleOutlined iconSize="l" />
    </IconTooltip>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `tooltip` | `string` | `"Tooltip"` | Texto exibido no tooltip. |

## Importação

```tsx
import { IconTooltip } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/IconTooltip/IconTooltip.stories.tsx).
