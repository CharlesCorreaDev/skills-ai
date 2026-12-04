# Divider

O componente Divider da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/divider). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `dashed` | boolean |  | Se a linha é tracejada (obsoleto; use variant). |
| `variant` | select | `dashed`, `dotted`, `solid` | Estilo de linha do divisor. |
| `orientation` | select | `left`, `right`, `center` | Posição do título dentro do divisor. |
| `orientationMargin` | text |  | Margem entre a borda do divisor e o título. |
| `plain` | boolean |  | Usa estilo simples, sem título em negrito. |
| `type` | select | `horizontal`, `vertical` | Direção do divisor. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <>
      <p>Horizontal divider with title (orientationMargin applies here):</p>
      <Divider orientation="left" orientationMargin={0}>Left Title</Divider>
      <Divider orientation="right" orientationMargin={50}>Right Title</Divider>
      <Divider>Center Title</Divider>
      <p>Vertical divider (use container gap for spacing):</p>
      <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
        <span>Link</span>
        <Divider type="vertical" />
        <span>Link</span>
        <Divider type="vertical" />
        <span>Link</span>
      </div>
    </>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `dashed` | `boolean` | `false` | Se a linha é tracejada (obsoleto; use variant). |
| `variant` | `string` | `"solid"` | Estilo de linha do divisor. |
| `orientation` | `string` | `"center"` | Posição do título dentro do divisor. |
| `orientationMargin` | `string` | `""` | Margem entre a borda do divisor e o título. |
| `plain` | `boolean` | `true` | Usa estilo simples, sem título em negrito. |
| `type` | `string` | `"horizontal"` | Direção do divisor. |

## Importação

```tsx
import { Divider } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Divider/Divider.stories.tsx).
