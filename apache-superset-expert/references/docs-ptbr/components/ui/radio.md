# Radio

Componente de botão de rádio para escolher uma opção entre várias. Suporta botões de rádio avulsos, estilizados como botões e agrupados, com configuração de layout.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/radio). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `value` | text |  | Valor associado a este botão de rádio. |
| `disabled` | boolean |  | Se o botão de rádio está desabilitado. |
| `checked` | boolean |  | Se o botão de rádio está marcado (modo controlado). |
| `children` | text |  | Texto do rótulo exibido ao lado do botão de rádio. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Radio
      value="radio1"
    >
      Radio
    </Radio>
  );
}
```

## Variantes de botão de rádio

```tsx
function RadioButtonDemo() {
  const [value, setValue] = React.useState('line');
  return (
    <Radio.Group value={value} onChange={e => setValue(e.target.value)}>
      <Radio.Button value="line">Line Chart</Radio.Button>
      <Radio.Button value="bar">Bar Chart</Radio.Button>
      <Radio.Button value="pie">Pie Chart</Radio.Button>
    </Radio.Group>
  );
}
```

## Grupo de rádio vertical

```tsx
function VerticalDemo() {
  const [value, setValue] = React.useState('option1');
  return (
    <Radio.Group value={value} onChange={e => setValue(e.target.value)}>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
        <Radio value="option1">First option</Radio>
        <Radio value="option2">Second option</Radio>
        <Radio value="option3">Third option</Radio>
      </div>
    </Radio.Group>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `value` | `string` | `"radio1"` | Valor associado a este botão de rádio. |
| `disabled` | `boolean` | `false` | Se o botão de rádio está desabilitado. |
| `checked` | `boolean` | `false` | Se o botão de rádio está marcado (modo controlado). |
| `children` | `string` | `"Radio"` | Texto do rótulo exibido ao lado do botão de rádio. |

## Importação

```tsx
import { Radio } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Radio/Radio.stories.tsx).
