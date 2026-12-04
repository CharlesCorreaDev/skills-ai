# Loading

O componente Loading da biblioteca de UI do Superset.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/loading). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `size` | select | `s`, `m`, `l` | Tamanho do spinner: s (40px), m (70px) ou l (100px). |
| `position` | select | `normal`, `floating`, `inline` | Estilo de posição: normal (fluxo inline), floating (sobreposição) ou inline. |
| `muted` | boolean |  | Se mostra uma versão discreta do spinner. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <div>
      {['normal', 'floating', 'inline'].map(position => (
        <div
          key={position}
          style={{
            marginBottom: 40,
            padding: 20,
            border: '1px solid #eee',
            position: 'relative',
            minHeight: 80,
          }}
        >
          <h4 style={{ marginTop: 0 }}>{position}</h4>
          <Loading position={position} size="m" />
        </div>
      ))}
    </div>
  );
}
```

## Vitrine de tamanho e opacidade

```tsx
function SizeShowcase() {
  const sizes = ['s', 'm', 'l'];
  return (
    <div style={{ padding: 20 }}>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 20, alignItems: 'center' }}>
        <div><strong>Size</strong></div>
        <div><strong>Normal</strong></div>
        <div><strong>Muted</strong></div>
        <div><strong>Usage</strong></div>
        {sizes.map(size => (
          <React.Fragment key={size}>
            <div style={{ fontWeight: 'bold' }}>
              {size.toUpperCase()} ({size === 's' ? '40px' : size === 'm' ? '70px' : '100px'})
            </div>
            <div style={{ textAlign: 'center', padding: 10, border: '1px solid #eee' }}>
              <Loading size={size} position="normal" />
            </div>
            <div style={{ textAlign: 'center', padding: 10, border: '1px solid #eee' }}>
              <Loading size={size} muted position="normal" />
            </div>
            <div style={{ fontSize: 12, color: '#666' }}>
              {size === 's' && 'Filter bars, inline'}
              {size === 'm' && 'Explore pages'}
              {size === 'l' && 'Full page loading'}
            </div>
          </React.Fragment>
        ))}
      </div>
    </div>
  );
}
```

## Exemplos contextuais

```tsx
function ContextualDemo() {
  return (
    <div style={{ padding: 20 }}>
      <h4>Filter Bar (size="s", muted)</h4>
      <div style={{ height: 40, backgroundColor: '#f5f5f5', display: 'flex', alignItems: 'center', padding: '0 10px', gap: 10, marginBottom: 30 }}>
        <span>Filter 1:</span>
        <Loading size="s" muted position="normal" />
        <span>Filter 2:</span>
        <Loading size="s" muted position="normal" />
      </div>

      <h4>Dashboard Grid (size="s", muted)</h4>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 10, marginBottom: 30 }}>
        {[1, 2, 3].map(i => (
          <div key={i} style={{ height: 100, backgroundColor: '#fafafa', border: '1px solid #ddd', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Loading size="s" muted position="normal" />
          </div>
        ))}
      </div>

      <h4>Main Loading (size="l")</h4>
      <div style={{ height: 200, display: 'flex', alignItems: 'center', justifyContent: 'center', border: '2px dashed #ccc' }}>
        <Loading size="l" position="normal" />
      </div>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `size` | `string` | `"m"` | Tamanho do spinner: s (40px), m (70px) ou l (100px). |
| `position` | `string` | `"normal"` | Estilo de posição: normal (fluxo inline), floating (sobreposição) ou inline. |
| `muted` | `boolean` | `false` | Se mostra uma versão discreta do spinner. |

## Importação

```tsx
import { Loading } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Loading/Loading.stories.tsx).
