# ListViewCard

ListViewCard é um card usado para exibir itens em telas de listagem, com imagem, título, descrição e seções de capa opcionais.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/listviewcard). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `title` | text |  | Título exibido no card. |
| `loading` | boolean |  | Se o card está em estado de carregamento. |
| `url` | text |  | URL para a qual o card aponta. |
| `imgURL` | text |  | URL da imagem principal do card. |
| `description` | text |  | Texto de descrição exibido no card. |
| `coverLeft` | text |  | Conteúdo da seção esquerda da capa. |
| `coverRight` | text |  | Conteúdo da seção direita da capa. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <ListViewCard
      title="Superset Card Title"
      url="/superset/dashboard/births/"
      imgURL="https://picsum.photos/seed/superset/300/200"
      description="Lorem ipsum dolor sit amet, consectetur adipiscing elit..."
      coverLeft="Left Section"
      coverRight="Right Section"
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `title` | `string` | `"Superset Card Title"` | Título exibido no card. |
| `loading` | `boolean` | `false` | Se o card está em estado de carregamento. |
| `url` | `string` | `"/superset/dashboard/births/"` | URL para a qual o card aponta. |
| `imgURL` | `string` | `"https://picsum.photos/seed/superset/300/200"` | URL da imagem principal do card. |
| `description` | `string` | `"Lorem ipsum dolor sit amet, consectetur adipiscing elit..."` | Texto de descrição exibido no card. |
| `coverLeft` | `string` | `"Left Section"` | Conteúdo da seção esquerda da capa. |
| `coverRight` | `string` | `"Right Section"` | Conteúdo da seção direita da capa. |

## Importação

```tsx
import { ListViewCard } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/ListViewCard/ListViewCard.stories.tsx).
