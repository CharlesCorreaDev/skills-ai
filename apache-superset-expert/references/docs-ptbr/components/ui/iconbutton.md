# IconButton

O IconButton é um botão versátil que combina um ícone com um rótulo de texto. Foi pensado para situações em que você quer exibir um ícone junto de um texto em um único elemento clicável.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/iconbutton). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `buttonText` | text |  | Texto dentro do botão. |
| `altText` | text |  | Texto alternativo do botão. Se não informado, o texto do botão é usado como alt por padrão. |
| `padded` | boolean |  | Adiciona espaçamento entre o ícone e o texto do botão. |
| `icon` | text |  | Ícone dentro do botão (URL ou caminho). |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <IconButton
      buttonText="IconButton"
      altText="Icon button alt text"
      padded
      icon="https://superset.apache.org/img/superset-logo-horiz.svg"
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `buttonText` | `string` | `"IconButton"` | Texto dentro do botão. |
| `altText` | `string` | `"Icon button alt text"` | Texto alternativo do botão. Se não informado, o texto do botão é usado como alt por padrão. |
| `padded` | `boolean` | `true` | Adiciona espaçamento entre o ícone e o texto do botão. |
| `icon` | `string` | `"https://superset.apache.org/img/superset-logo-horiz.svg"` | Ícone dentro do botão (URL ou caminho). |

## Importação

```tsx
import { IconButton } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/IconButton/IconButton.stories.tsx).
