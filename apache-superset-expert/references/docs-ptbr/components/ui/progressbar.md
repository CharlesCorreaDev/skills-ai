# ProgressBar

Componente de barra de progresso para exibir o status de conclusão. Suporta os tipos de exibição linha, círculo e dashboard (medidor).

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/progressbar). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `percent` | number |  | Percentual de conclusão (0–100). |
| `status` | select | `normal`, `success`, `exception`, `active` | Status atual da barra de progresso. |
| `type` | select | `line`, `circle`, `dashboard` | Tipo de exibição: linha, círculo ou medidor (dashboard). |
| `striped` | boolean |  | Se mostra animação listrada na barra. |
| `showInfo` | boolean |  | Se mostra o texto de porcentagem. |
| `strokeLinecap` | select | `round`, `butt`, `square` | Formato das extremidades da barra de progresso. |
| `strokeColor` | color |  | Cor do preenchimento da barra de progresso. |
| `trailColor` | color |  | Cor da parte não preenchida. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <ProgressBar
      percent={75}
      status="normal"
      type="line"
      showInfo
    />
  );
}
```

## Todos os tipos de progresso

```tsx
function AllTypesDemo() {
  return (
    <div style={{ display: 'flex', gap: 40, alignItems: 'center' }}>
      <div style={{ flex: 1 }}>
        <h4>Line</h4>
        <ProgressBar percent={75} type="line" />
      </div>
      <div>
        <h4>Circle</h4>
        <ProgressBar percent={75} type="circle" />
      </div>
      <div>
        <h4>Dashboard</h4>
        <ProgressBar percent={75} type="dashboard" />
      </div>
    </div>
  );
}
```

## Variantes de status

```tsx
function StatusDemo() {
  const statuses = ['normal', 'success', 'exception', 'active'];
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      {statuses.map(status => (
        <div key={status} style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <span style={{ width: 80 }}>{status}</span>
          <ProgressBar percent={75} status={status} type="line" style={{ flex: 1 }} />
        </div>
      ))}
    </div>
  );
}
```

## Cores customizadas

```tsx
function CustomColors() {
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      <ProgressBar percent={50} strokeColor="#1890ff" />
      <ProgressBar percent={70} strokeColor="#52c41a" />
      <ProgressBar percent={30} strokeColor="#faad14" trailColor="#f0f0f0" />
      <ProgressBar percent={90} strokeColor="#ff4d4f" />
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `percent` | `number` | `75` | Percentual de conclusão (0–100). |
| `status` | `string` | `"normal"` | Status atual da barra de progresso. |
| `type` | `string` | `"line"` | Tipo de exibição: linha, círculo ou medidor (dashboard). |
| `striped` | `boolean` | `false` | Se mostra animação listrada na barra. |
| `showInfo` | `boolean` | `true` | Se mostra o texto de porcentagem. |
| `strokeLinecap` | `string` | `"round"` | Formato das extremidades da barra de progresso. |

## Importação

```tsx
import { ProgressBar } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/ProgressBar/ProgressBar.stories.tsx).
