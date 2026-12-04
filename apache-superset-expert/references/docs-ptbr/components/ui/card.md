# Card

Componente contêiner para agrupar conteúdo relacionado. Suporta títulos, bordas, estados de carregamento e efeitos de hover.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/card). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `padded` | boolean |  | Se o conteúdo do card tem padding. |
| `title` | text |  | Texto do título exibido no topo do card. |
| `children` | text |  | Conteúdo dentro do card. |
| `bordered` | boolean |  | Se mostra borda em volta do card. |
| `loading` | boolean |  | Se mostra um skeleton de carregamento. |
| `hoverable` | boolean |  | Se o card se eleva no hover. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Card title="Dashboard Overview" bordered>
      This card displays a summary of your dashboard metrics and recent activity.
    </Card>
  );
}
```

## Estados do card

```tsx
function CardStates() {
  return (
    <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
      <Card title="Default" bordered style={{ width: 250 }}>
        Default card content.
      </Card>
      <Card title="Hoverable" bordered hoverable style={{ width: 250 }}>
        Hover over this card.
      </Card>
      <Card title="Loading" bordered loading style={{ width: 250 }}>
        This content is hidden while loading.
      </Card>
      <Card title="No Border" style={{ width: 250 }}>
        Borderless card.
      </Card>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `padded` | `boolean` | `true` | Se o conteúdo do card tem padding. |
| `title` | `string` | `"Dashboard Overview"` | Texto do título exibido no topo do card. |
| `children` | `string` | `"This card displays a summary of your dashboard metrics and recent activity."` | Conteúdo dentro do card. |
| `bordered` | `boolean` | `true` | Se mostra borda em volta do card. |
| `loading` | `boolean` | `false` | Se mostra um skeleton de carregamento. |
| `hoverable` | `boolean` | `false` | Se o card se eleva no hover. |

## Importação

```tsx
import { Card } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Card/Card.stories.tsx).
