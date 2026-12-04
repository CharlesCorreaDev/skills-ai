# Timer

Exibição ao vivo de tempo decorrido, contando a partir de um horário inicial. Usado para mostrar a duração de consultas e do carregamento de dashboards. Exige um timestamp startTime para funcionar.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/timer). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `isRunning` | boolean |  | Se o timer está contando. Alterne para iniciar/parar. |
| `status` | select | `success`, `warning`, `danger`, `info`, `default`, `primary`, `secondary` | Status visual do badge do timer. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  const [isRunning, setIsRunning] = React.useState(true);
  const [startTime] = React.useState(Date.now());
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
      <Timer
        startTime={startTime}
        isRunning={isRunning}
        status="success"
      />
      <Button onClick={() => setIsRunning(r => !r)}>
        {isRunning ? 'Stop' : 'Start'}
      </Button>
    </div>
  );
}
```

## Variantes de status

```tsx
function StatusVariants() {
  const [startTime] = React.useState(Date.now());
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
      {['success', 'warning', 'danger', 'info', 'default', 'primary', 'secondary'].map(status => (
        <div key={status} style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <span style={{ width: 80 }}>{status}</span>
          <Timer startTime={startTime} isRunning status={status} />
        </div>
      ))}
    </div>
  );
}
```

## Timer concluído

```tsx
function CompletedTimer() {
  const start = Date.now() - 5230;
  const end = Date.now();
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
      <Timer
        startTime={start}
        endTime={end}
        isRunning={false}
        status="success"
      />
      <span style={{ color: '#999' }}>Query completed in ~5.2 seconds</span>
    </div>
  );
}
```

## Iniciar e parar

```tsx
function StartStop() {
  const [isRunning, setIsRunning] = React.useState(false);
  const [startTime, setStartTime] = React.useState(null);
  const handleToggle = () => {
    if (!isRunning && !startTime) {
      setStartTime(Date.now());
    }
    setIsRunning(r => !r);
  };
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
      <Timer
        startTime={startTime}
        isRunning={isRunning}
        status={isRunning ? 'warning' : 'success'}
      />
      <Button onClick={handleToggle}>
        {isRunning ? 'Pause' : startTime ? 'Resume' : 'Start'}
      </Button>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `isRunning` | `boolean` | `true` | Se o timer está contando. Alterne para iniciar/parar. |
| `status` | `string` | `"success"` | Status visual do badge do timer. |
| `startTime` | `number` | `1737936000000` | - |

## Importação

```tsx
import { Timer } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Timer/Timer.stories.tsx).
