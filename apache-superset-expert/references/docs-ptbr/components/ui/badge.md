# Badge

O componente Badge da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/badge). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `count` | number |  | Número exibido no badge. |
| `size` | select | `default`, `small` | Tamanho do badge. |
| `showZero` | boolean |  | Se mostra o badge quando a contagem é zero. |
| `overflowCount` | number |  | Contagem máxima exibida. Mostra contagem+ quando excedida (ex.: 99+). |
| `color` | select | `pink`, `red`, `yellow`, `orange`, `cyan`, `green`, `blue`, `purple`, `geekblue`, `magenta`, `volcano`, `gold`, `lime` | Cor de fundo customizada do badge. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Badge
      count={5}
      size="default"
      overflowCount={99}
    />
  );
}
```

## Badge de status

```tsx
function StatusBadgeDemo() {
  const statuses = ['default', 'success', 'processing', 'warning', 'error'];
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
      {statuses.map(status => (
        <Badge key={status} status={status} text={`Status: ${status}`} />
      ))}
    </div>
  );
}
```

## Galeria de cores

```tsx
function ColorGallery() {
  const colors = ['pink', 'red', 'orange', 'green', 'cyan', 'blue', 'purple'];
  return (
    <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
      {colors.map(color => (
        <Badge key={color} count={9} color={color} />
      ))}
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `count` | `number` | `5` | Número exibido no badge. |
| `size` | `string` | `"default"` | Tamanho do badge. |
| `showZero` | `boolean` | `false` | Se mostra o badge quando a contagem é zero. |
| `overflowCount` | `number` | `99` | Contagem máxima exibida. Mostra contagem+ quando excedida (ex.: 99+). |

## Importação

```tsx
import { Badge } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Badge/Badge.stories.tsx).
