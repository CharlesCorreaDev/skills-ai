# Select

Componente de seleção versátil, com modos de seleção única e múltipla, filtro por busca, criação de opções e fontes de dados síncronas e assíncronas.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/select). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `mode` | inline-radio | `single`, `multiple` | Se permite selecionar uma ou várias opções. |
| `placeholder` | text |  | Texto de placeholder quando nenhuma opção está selecionada. |
| `showSearch` | boolean |  | Se mostra um campo de busca para filtrar. |
| `allowNewOptions` | boolean |  | Se o usuário pode criar novas opções digitando um valor que não está na lista. |
| `allowClear` | boolean |  | Se mostra um botão de limpar para resetar a seleção. |
| `allowSelectAll` | boolean |  | Se mostra a opção "Select All" no modo múltiplo. |
| `disabled` | boolean |  | Se o select está desabilitado. |
| `invertSelection` | boolean |  | Mostra um ícone de parada em vez de check nas opções selecionadas, indicando que o clique desmarca. |
| `oneLine` | boolean |  | Força as tags em uma linha, com contagem de excedentes. Exige o modo múltiplo. |
| `maxTagCount` | number |  | Número máximo de tags exibidas no modo múltiplo antes de mostrar a contagem de excedentes. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <div style={{ width: 300 }}>
      <Select
        ariaLabel="demo-select"
        options={[
          { label: 'Dashboards', value: 'dashboards' },
          { label: 'Charts', value: 'charts' },
          { label: 'Datasets', value: 'datasets' },
          { label: 'SQL Lab', value: 'sqllab' },
          { label: 'Settings', value: 'settings' },
        ]}
        placeholder="Select ..."
        showSearch
      />
    </div>
  );
}
```

## Seleção múltipla

```tsx
function MultiSelectDemo() {
  return (
    <div style={{ width: 400 }}>
      <Select
        ariaLabel="multi-select"
        mode="multiple"
        options={[
          { label: 'Dashboards', value: 'dashboards' },
          { label: 'Charts', value: 'charts' },
          { label: 'Datasets', value: 'datasets' },
          { label: 'SQL Lab', value: 'sqllab' },
          { label: 'Settings', value: 'settings' },
        ]}
        placeholder="Select items..."
        allowSelectAll
        maxTagCount={3}
      />
    </div>
  );
}
```

## Permitir novas opções

```tsx
function AllowNewDemo() {
  return (
    <div style={{ width: 300 }}>
      <Select
        ariaLabel="allow-new-select"
        mode="multiple"
        options={[
          { label: 'Red', value: 'red' },
          { label: 'Green', value: 'green' },
          { label: 'Blue', value: 'blue' },
        ]}
        placeholder="Type to add tags..."
        allowNewOptions
        showSearch
      />
    </div>
  );
}
```

## Seleção invertida

```tsx
function InvertedDemo() {
  return (
    <div style={{ width: 400 }}>
      <Select
        ariaLabel="inverted-select"
        mode="multiple"
        options={[
          { label: 'Admin', value: 'admin' },
          { label: 'Editor', value: 'editor' },
          { label: 'Viewer', value: 'viewer' },
          { label: 'Public', value: 'public' },
        ]}
        placeholder="Exclude roles..."
        invertSelection
      />
    </div>
  );
}
```

## Modo de uma linha

```tsx
function OneLineDemo() {
  return (
    <div style={{ width: 300 }}>
      <Select
        ariaLabel="oneline-select"
        mode="multiple"
        options={[
          { label: 'Dashboard 1', value: 'd1' },
          { label: 'Dashboard 2', value: 'd2' },
          { label: 'Dashboard 3', value: 'd3' },
          { label: 'Dashboard 4', value: 'd4' },
          { label: 'Dashboard 5', value: 'd5' },
        ]}
        placeholder="Select dashboards..."
        oneLine
      />
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `mode` | `string` | `"single"` | Se permite selecionar uma ou várias opções. |
| `placeholder` | `string` | `"Select ..."` | Texto de placeholder quando nenhuma opção está selecionada. |
| `showSearch` | `boolean` | `true` | Se mostra um campo de busca para filtrar. |
| `allowNewOptions` | `boolean` | `false` | Se o usuário pode criar novas opções digitando um valor que não está na lista. |
| `allowClear` | `boolean` | `false` | Se mostra um botão de limpar para resetar a seleção. |
| `allowSelectAll` | `boolean` | `true` | Se mostra a opção "Select All" no modo múltiplo. |
| `disabled` | `boolean` | `false` | Se o select está desabilitado. |
| `invertSelection` | `boolean` | `false` | Mostra um ícone de parada em vez de check nas opções selecionadas, indicando que o clique desmarca. |
| `oneLine` | `boolean` | `false` | Força as tags em uma linha, com contagem de excedentes. Exige o modo múltiplo. |
| `maxTagCount` | `number` | `4` | Número máximo de tags exibidas no modo múltiplo antes de mostrar a contagem de excedentes. |
| `options` | `any` | `[{"label":"Such an incredibly awesome long long label","value":"long-label-1"},{"label":"Another incredibly awesome long long label","value":"long-label-2"},{"label":"Option A","value":"A"},{"label":"Option B","value":"B"},{"label":"Option C","value":"C"},{"label":"Option D","value":"D"},{"label":"Option E","value":"E"},{"label":"Option F","value":"F"},{"label":"Option G","value":"G"},{"label":"Option H","value":"H"},{"label":"Option I","value":"I"}]` | - |

## Importação

```tsx
import { Select } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Select/Select.stories.tsx).
