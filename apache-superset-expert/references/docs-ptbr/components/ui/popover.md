# Popover

Card flutuante que aparece ao passar o mouse ou clicar em um elemento gatilho. Suporta posicionamento configurável, comportamento do gatilho e conteúdo customizado.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/popover). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `content` | text |  | Conteúdo exibido no corpo do popover. |
| `title` | text |  | Título exibido no cabeçalho do popover. |
| `arrow` | boolean |  | Se mostra a seta do popover apontando para o gatilho. |
| `color` | color |  | Cor de fundo do popover. |
| `placement` | select | `topLeft`, `top`, `topRight`, `leftTop`, `left`, `leftBottom`, `rightTop`, `right`, `rightBottom`, `bottomLeft`, `bottom`, `bottomRight` | Posição do popover em relação ao elemento gatilho. |
| `trigger` | select | `hover`, `click`, `focus` | Evento que faz o popover aparecer. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Popover
      content="Popover sample content"
      title="Popover title"
      arrow
    >
      <Button>Hover me</Button>
    </Popover>
  );
}
```

## Acionado por clique

```tsx
function ClickPopover() {
  return (
    <Popover
      content="This popover appears on click."
      title="Click Popover"
      trigger="click"
    >
      <Button>Click me</Button>
    </Popover>
  );
}
```

## Posicionamentos

```tsx
function PlacementsDemo() {
  return (
    <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap', justifyContent: 'center', padding: '60px 0' }}>
      {['top', 'right', 'bottom', 'left'].map(placement => (
        <Popover
          key={placement}
          content={`This popover is placed on the ${placement}`}
          title={placement}
          placement={placement}
        >
          <Button>{placement}</Button>
        </Popover>
      ))}
    </div>
  );
}
```

## Conteúdo rico

```tsx
function RichPopover() {
  return (
    <Popover
      title="Dashboard Info"
      content={
        <div>
          <p><strong>Created by:</strong> Admin</p>
          <p><strong>Last modified:</strong> Jan 2025</p>
          <p><strong>Charts:</strong> 12</p>
        </div>
      }
    >
      <Button buttonStyle="primary">
        <Icons.InfoCircleOutlined /> View Details
      </Button>
    </Popover>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `content` | `string` | `"Popover sample content"` | Conteúdo exibido no corpo do popover. |
| `title` | `string` | `"Popover title"` | Título exibido no cabeçalho do popover. |
| `arrow` | `boolean` | `true` | Se mostra a seta do popover apontando para o gatilho. |
| `color` | `string` | `"#fff"` | Cor de fundo do popover. |

## Importação

```tsx
import { Popover } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Popover/Popover.stories.tsx).
