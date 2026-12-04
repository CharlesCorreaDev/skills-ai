# Skeleton

Componente Skeleton de carregamento, com placeholders de avatar, título, parágrafo, botão e campo de entrada.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/skeleton). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `active` | boolean |  | Mostra efeito de animação. |
| `avatar` | boolean |  | Mostra placeholder de avatar. |
| `loading` | boolean |  | Exibe o skeleton quando true. |
| `title` | boolean |  | Mostra placeholder de título. |
| `shape` | select | `circle`, `square` | Formato do skeleton de avatar/botão. |
| `size` | select | `large`, `small`, `default` | Tamanho dos elementos do skeleton. |
| `block` | boolean |  | Opção para ajustar a largura do botão à largura do elemento pai. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Skeleton
      active
      loading
      title
      shape="circle"
      size="default"
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `active` | `boolean` | `true` | Mostra efeito de animação. |
| `avatar` | `boolean` | `false` | Mostra placeholder de avatar. |
| `loading` | `boolean` | `true` | Exibe o skeleton quando true. |
| `title` | `boolean` | `true` | Mostra placeholder de título. |
| `shape` | `string` | `"circle"` | Formato do skeleton de avatar/botão. |
| `size` | `string` | `"default"` | Tamanho dos elementos do skeleton. |
| `block` | `boolean` | `false` | Opção para ajustar a largura do botão à largura do elemento pai. |

## Importação

```tsx
import { Skeleton } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Skeleton/Skeleton.stories.tsx).
