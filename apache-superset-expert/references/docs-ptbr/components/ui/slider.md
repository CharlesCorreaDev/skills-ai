# Slider

Controle deslizante para selecionar um valor ou intervalo em uma faixa contínua ou em passos. Suporta valor único, intervalo, orientação vertical, marcas e tooltip.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/slider). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `min` | number |  | Valor mínimo do slider. |
| `max` | number |  | Valor máximo do slider. |
| `defaultValue` | number |  | Valor inicial do slider. |
| `step` | number |  | Incremento entre valores. Use null para o modo só com marcas. |
| `disabled` | boolean |  | Se o slider está desabilitado. |
| `reverse` | boolean |  | Se inverte a direção do slider. |
| `vertical` | boolean |  | Se exibe o slider na vertical. |
| `keyboard` | boolean |  | Se as setas do teclado controlam o slider. |
| `dots` | boolean |  | Se mostra pontos em cada marca de passo. |
| `included` | boolean |  | Se destaca a parte preenchida da trilha. |
| `tooltipOpen` | boolean |  | Se o tooltip de valor fica sempre visível. |
| `tooltipPosition` | select | `top`, `left`, `bottom`, `right`, `topLeft`, `topRight`, `bottomLeft`, `bottomRight`, `leftTop`, `leftBottom`, `rightTop`, `rightBottom` | Posição do tooltip de valor em relação à alça. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <div style={{ width: 400, padding: '20px 0' }}>
      <Slider
        min={0}
        max={100}
        defaultValue={70}
        step={1}
      />
    </div>
  );
}
```

## Slider de intervalo

```tsx
function RangeSliderDemo() {
  return (
    <div style={{ width: 400, padding: '20px 0' }}>
      <h4>Basic Range</h4>
      <Slider range defaultValue={[20, 70]} min={0} max={100} />
      <br />
      <h4>Draggable Track</h4>
      <Slider range={{ draggableTrack: true }} defaultValue={[30, 60]} min={0} max={100} />
    </div>
  );
}
```

## Com marcas

```tsx
function MarksDemo() {
  return (
    <div style={{ width: 400, padding: '20px 0' }}>
      <Slider
        min={0}
        max={100}
        defaultValue={37}
        marks={{
          0: '0°C',
          25: '25°C',
          50: '50°C',
          75: '75°C',
          100: '100°C',
        }}
      />
    </div>
  );
}
```

## Com passos e pontos

```tsx
function SteppedDemo() {
  return (
    <div style={{ width: 400, padding: '20px 0' }}>
      <h4>Step = 10 with Dots</h4>
      <Slider min={0} max={100} defaultValue={30} step={10} dots />
      <br />
      <h4>Step = 25</h4>
      <Slider min={0} max={100} defaultValue={50} step={25} dots
        marks={{ 0: '0', 25: '25', 50: '50', 75: '75', 100: '100' }} />
    </div>
  );
}
```

## Slider vertical

```tsx
function VerticalDemo() {
  return (
    <div style={{ height: 300, display: 'flex', gap: 40, padding: '0 40px' }}>
      <Slider vertical defaultValue={30} />
      <Slider vertical range defaultValue={[20, 60]} />
      <Slider vertical defaultValue={50} dots step={10}
        marks={{ 0: '0', 50: '50', 100: '100' }} />
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `min` | `number` | `0` | Valor mínimo do slider. |
| `max` | `number` | `100` | Valor máximo do slider. |
| `defaultValue` | `number` | `70` | Valor inicial do slider. |
| `step` | `number` | `1` | Incremento entre valores. Use null para o modo só com marcas. |
| `disabled` | `boolean` | `false` | Se o slider está desabilitado. |
| `reverse` | `boolean` | `false` | Se inverte a direção do slider. |
| `vertical` | `boolean` | `false` | Se exibe o slider na vertical. |
| `keyboard` | `boolean` | `true` | Se as setas do teclado controlam o slider. |
| `dots` | `boolean` | `false` | Se mostra pontos em cada marca de passo. |
| `included` | `boolean` | `true` | Se destaca a parte preenchida da trilha. |

## Importação

```tsx
import { Slider } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Slider/Slider.stories.tsx).
