# Typography

Typography exibe texto com vários estilos e formatos. Inclui subcomponentes como Title, Paragraph e Link.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/typography). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `children` | text |  | Conteúdo de texto. |
| `code` | boolean |  | Estilo de código. |
| `copyable` | boolean |  | Se o texto pode ser copiado. |
| `delete` | boolean |  | Estilo de texto riscado (excluído). |
| `disabled` | boolean |  | Conteúdo desabilitado. |
| `ellipsis` | boolean |  | Exibe reticências quando o texto transborda. |
| `keyboard` | boolean |  | Estilo de tecla. |
| `mark` | boolean |  | Estilo marcado/destacado. |
| `italic` | boolean |  | Estilo itálico. |
| `underline` | boolean |  | Estilo sublinhado. |
| `strong` | boolean |  | Estilo negrito. |
| `type` | select | `secondary`, `success`, `warning`, `danger` | Tipo de texto para coloração semântica. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <div>
      <Typography.Text>Default Text</Typography.Text>
      <br />
      <Typography.Text type="secondary">Secondary</Typography.Text>
      <br />
      <Typography.Text type="success">Success</Typography.Text>
      <br />
      <Typography.Text type="warning">Warning</Typography.Text>
      <br />
      <Typography.Text type="danger">Danger</Typography.Text>
      <br />
      <Typography.Text code>Code</Typography.Text>
      <br />
      <Typography.Text keyboard>Keyboard</Typography.Text>
      <br />
      <Typography.Text mark>Marked</Typography.Text>
      <br />
      <Typography.Text underline>Underline</Typography.Text>
      <br />
      <Typography.Text delete>Deleted</Typography.Text>
      <br />
      <Typography.Text strong>Strong</Typography.Text>
      <br />
      <Typography.Text italic>Italic</Typography.Text>
    </div>
  );
}
```

## Todos os subcomponentes

```tsx
function AllSubcomponents() {
  return (
    <div>
      <Typography.Title level={2}>Typography Components</Typography.Title>
      <Typography.Paragraph>
        The Typography component includes several subcomponents for different text needs.
        Use <Typography.Text strong>Title</Typography.Text> for headings,
        <Typography.Text code>Text</Typography.Text> for inline text styling,
        and <Typography.Text mark>Paragraph</Typography.Text> for block content.
      </Typography.Paragraph>
      <Typography.Link href="https://superset.apache.org" target="_blank">
        Learn more about Apache Superset
      </Typography.Link>
    </div>
  );
}
```

## Opções de estilo de texto

```tsx
function TextStyles() {
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
      <Typography.Text code>Code style</Typography.Text>
      <Typography.Text keyboard>Keyboard style</Typography.Text>
      <Typography.Text mark>Highlighted text</Typography.Text>
      <Typography.Text underline>Underlined text</Typography.Text>
      <Typography.Text delete>Deleted text</Typography.Text>
      <Typography.Text strong>Bold text</Typography.Text>
      <Typography.Text italic>Italic text</Typography.Text>
      <Typography.Text type="success">Success type</Typography.Text>
      <Typography.Text type="warning">Warning type</Typography.Text>
      <Typography.Text type="danger">Danger type</Typography.Text>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `children` | `string` | `"Sample Text"` | Conteúdo de texto. |
| `code` | `boolean` | `false` | Estilo de código. |
| `copyable` | `boolean` | `false` | Se o texto pode ser copiado. |
| `delete` | `boolean` | `false` | Estilo de texto riscado (excluído). |
| `disabled` | `boolean` | `false` | Conteúdo desabilitado. |
| `ellipsis` | `boolean` | `false` | Exibe reticências quando o texto transborda. |
| `keyboard` | `boolean` | `false` | Estilo de tecla. |
| `mark` | `boolean` | `false` | Estilo marcado/destacado. |
| `italic` | `boolean` | `false` | Estilo itálico. |
| `underline` | `boolean` | `false` | Estilo sublinhado. |
| `strong` | `boolean` | `false` | Estilo negrito. |

## Importação

```tsx
import { Typography } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Typography/Typography.stories.tsx).
