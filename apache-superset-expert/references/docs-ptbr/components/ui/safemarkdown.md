# SafeMarkdown

O componente SafeMarkdown da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/safemarkdown). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `htmlSanitization` | boolean |  | Habilita a sanitização de HTML (recomendado para entrada do usuário) |
| `source` | text |  | String Markdown a renderizar |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <SafeMarkdown
      htmlSanitization
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `htmlSanitization` | `boolean` | `true` | Habilita a sanitização de HTML (recomendado para entrada do usuário) |

## Importação

```tsx
import { SafeMarkdown } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/SafeMarkdown/SafeMarkdown.stories.tsx).
