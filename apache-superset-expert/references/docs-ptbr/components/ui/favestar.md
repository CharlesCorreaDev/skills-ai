# FaveStar

Componente FaveStar para marcar itens como favoritos.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/favestar). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `itemId` | number |  | Identificador único do item |
| `isStarred` | boolean |  | Se o item está marcado como favorito. |
| `showTooltip` | boolean |  | Mostra tooltip no hover. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <FaveStar
      itemId={1}
      showTooltip
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `itemId` | `number` | `1` | Identificador único do item |
| `isStarred` | `boolean` | `false` | Se o item está marcado como favorito. |
| `showTooltip` | `boolean` | `true` | Mostra tooltip no hover. |

## Importação

```tsx
import { FaveStar } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/FaveStar/FaveStar.stories.tsx).
