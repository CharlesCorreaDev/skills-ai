# EditableTitle

O componente EditableTitle da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/editabletitle). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `canEdit` | boolean |  | Se o título pode ser editado. |
| `editing` | boolean |  | Se o título está em modo de edição. |
| `emptyText` | text |  | Texto exibido quando o título está vazio. |
| `noPermitTooltip` | text |  | Tooltip exibido quando o usuário não tem permissão de edição. |
| `showTooltip` | boolean |  | Se mostra tooltip no hover. |
| `title` | text |  | Texto do título a exibir. |
| `defaultTitle` | text |  | Título padrão quando nenhum é informado. |
| `placeholder` | text |  | Texto de placeholder durante a edição. |
| `certifiedBy` | text |  | Nome da pessoa/equipe que certificou este item. |
| `certificationDetails` | text |  | Detalhes adicionais ou descrição da certificação. |
| `maxWidth` | number |  | Largura máxima do título, em pixels. |
| `autoSize` | boolean |  | Se ajusta o tamanho automaticamente ao conteúdo. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <EditableTitle
      title="My Dashboard"
      canEdit
      showTooltip
      certifiedBy="Data Team"
      certificationDetails="Verified Q1 2024"
      onSaveTitle={(newTitle) => console.log('Saved:', newTitle)}
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `canEdit` | `boolean` | `true` | Se o título pode ser editado. |
| `editing` | `boolean` | `false` | Se o título está em modo de edição. |
| `emptyText` | `string` | `"Empty text"` | Texto exibido quando o título está vazio. |
| `noPermitTooltip` | `string` | `"Not permitted"` | Tooltip exibido quando o usuário não tem permissão de edição. |
| `showTooltip` | `boolean` | `true` | Se mostra tooltip no hover. |
| `title` | `string` | `"Title"` | Texto do título a exibir. |
| `defaultTitle` | `string` | `"Default title"` | Título padrão quando nenhum é informado. |
| `placeholder` | `string` | `"Placeholder"` | Texto de placeholder durante a edição. |
| `certifiedBy` | `string` | `""` | Nome da pessoa/equipe que certificou este item. |
| `certificationDetails` | `string` | `""` | Detalhes adicionais ou descrição da certificação. |
| `maxWidth` | `number` | `100` | Largura máxima do título, em pixels. |
| `autoSize` | `boolean` | `true` | Se ajusta o tamanho automaticamente ao conteúdo. |

## Importação

```tsx
import { EditableTitle } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/EditableTitle/EditableTitle.stories.tsx).
