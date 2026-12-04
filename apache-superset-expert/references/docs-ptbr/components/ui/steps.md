# Steps

Componente de navegação para guiar o usuário por fluxos de várias etapas. Suporta layouts horizontal, vertical e inline, com acompanhamento de progresso.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/steps). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `direction` | select | `horizontal`, `vertical` | Direção do layout dos passos. |
| `current` | number |  | Índice do passo atual (a partir de zero). |
| `labelPlacement` | select | `horizontal`, `vertical` | Posição dos rótulos dos passos em relação ao ícone do passo. |
| `progressDot` | boolean |  | Se usa estilo de ponto em vez de ícones numerados. |
| `size` | select | `default`, `small` | Tamanho dos ícones e do texto dos passos. |
| `status` | select | `wait`, `process`, `finish`, `error` | Status do passo atual. |
| `type` | select | `default`, `navigation`, `inline` | Estilo visual: numerado (padrão), breadcrumb de navegação ou inline compacto. |
| `title` | text |  |  |
| `description` | text |  |  |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Steps
      current={1}
      items={[
        { title: 'Connect Database', description: 'Configure the connection' },
        { title: 'Create Dataset', description: 'Select tables and columns' },
        { title: 'Build Chart', description: 'Choose visualization type' },
      ]}
    />
  );
}
```

## Passos verticais

```tsx
function VerticalSteps() {
  return (
    <Steps
      direction="vertical"
      current={1}
      items={[
        { title: 'Upload CSV', description: 'Select a file from your computer' },
        { title: 'Configure Columns', description: 'Set data types and names' },
        { title: 'Review', description: 'Verify the data looks correct' },
        { title: 'Import', description: 'Save the dataset' },
      ]}
    />
  );
}
```

## Indicadores de status

```tsx
function StatusSteps() {
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 32 }}>
      <div>
        <h4>Error on Step 2</h4>
        <Steps
          current={1}
          status="error"
          items={[
            { title: 'Connection', description: 'Configured' },
            { title: 'Validation', description: 'Failed to validate' },
            { title: 'Complete' },
          ]}
        />
      </div>
      <div>
        <h4>All Complete</h4>
        <Steps
          current={3}
          items={[
            { title: 'Step 1' },
            { title: 'Step 2' },
            { title: 'Step 3' },
          ]}
        />
      </div>
    </div>
  );
}
```

## Estilo de ponto e tamanho pequeno

```tsx
function DotAndSmall() {
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 32 }}>
      <div>
        <h4>Progress Dots</h4>
        <Steps
          progressDot
          current={1}
          items={[
            { title: 'Create', description: 'Define the resource' },
            { title: 'Configure', description: 'Set parameters' },
            { title: 'Deploy', description: 'Go live' },
          ]}
        />
      </div>
      <div>
        <h4>Small Size</h4>
        <Steps
          size="small"
          current={2}
          items={[
            { title: 'Login' },
            { title: 'Verify' },
            { title: 'Done' },
          ]}
        />
      </div>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `direction` | `string` | `"horizontal"` | Direção do layout dos passos. |
| `current` | `number` | `1` | Índice do passo atual (a partir de zero). |
| `labelPlacement` | `string` | `"horizontal"` | Posição dos rótulos dos passos em relação ao ícone do passo. |
| `progressDot` | `boolean` | `false` | Se usa estilo de ponto em vez de ícones numerados. |
| `size` | `string` | `"default"` | Tamanho dos ícones e do texto dos passos. |
| `status` | `string` | `"process"` | Status do passo atual. |
| `type` | `string` | `"default"` | Estilo visual: numerado (padrão), breadcrumb de navegação ou inline compacto. |
| `title` | `string` | `"Step 3"` | - |
| `description` | `string` | `"Description 3"` | - |
| `items` | `any` | `[{"title":"Connect Database","description":"Configure the connection"},{"title":"Create Dataset","description":"Select tables and columns"},{"title":"Build Chart","description":"Choose visualization type"}]` | - |

## Importação

```tsx
import { Steps } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Steps/Steps.stories.tsx).
