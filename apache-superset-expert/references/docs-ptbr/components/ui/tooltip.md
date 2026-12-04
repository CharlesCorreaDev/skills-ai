# Tooltip

O componente Tooltip da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/tooltip). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `title` | text |  | Texto ou conteúdo exibido no tooltip. |
| `mouseEnterDelay` | number |  | Atraso, em segundos, antes de mostrar o tooltip no hover. |
| `mouseLeaveDelay` | number |  | Atraso, em segundos, antes de esconder o tooltip quando o mouse sai. |
| `placement` | select | `bottom`, `bottomLeft`, `bottomRight`, `left`, `leftBottom`, `leftTop`, `right`, `rightBottom`, `rightTop`, `top`, `topLeft`, `topRight` | Posição do tooltip em relação ao elemento gatilho. |
| `trigger` | select | `hover`, `focus`, `click`, `contextMenu` | Como o tooltip é acionado. |
| `color` | color |  | Cor de fundo customizada do tooltip. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Tooltip title="This is a helpful tooltip">
      <Button>Hover me</Button>
    </Tooltip>
  );
}
```

## Posicionamentos

```tsx
function Placements() {
  const placements = ['top', 'bottom', 'left', 'right', 'topLeft', 'topRight', 'bottomLeft', 'bottomRight'];
  return (
    <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
      {placements.map(placement => (
        <Tooltip key={placement} title={placement} placement={placement}>
          <Button>{placement}</Button>
        </Tooltip>
      ))}
    </div>
  );
}
```

## Tipos de gatilho

```tsx
function Triggers() {
  return (
    <div style={{ display: 'flex', gap: 12 }}>
      <Tooltip title="Hover trigger" trigger="hover">
        <Button>Hover</Button>
      </Tooltip>
      <Tooltip title="Click trigger" trigger="click">
        <Button>Click</Button>
      </Tooltip>
      <Tooltip title="Focus trigger" trigger="focus">
        <Button>Focus</Button>
      </Tooltip>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `title` | `string` | `"Simple tooltip text"` | Texto ou conteúdo exibido no tooltip. |
| `mouseEnterDelay` | `number` | `0.1` | Atraso, em segundos, antes de mostrar o tooltip no hover. |
| `mouseLeaveDelay` | `number` | `0.1` | Atraso, em segundos, antes de esconder o tooltip quando o mouse sai. |

## Importação

```tsx
import { Tooltip } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Tooltip/Tooltip.stories.tsx).
