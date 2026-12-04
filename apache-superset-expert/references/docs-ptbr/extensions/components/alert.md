# Alert

Componente de alerta para exibir mensagens importantes ao usuário. Encapsula o Alert do Ant Design com padrões sensatos e acessibilidade aprimorada.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/extension/alert). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `type` | select | `info`, `error`, `warning`, `success` |  |
| `closable` | boolean |  |  |
| `showIcon` | boolean |  |  |
| `message` | text |  |  |
| `description` | text |  |  |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Alert
      closable
      type="info"
      message="This is a sample alert message."
      description="Sample description for additional context."
      showIcon
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
| ------------- | --------- | ---------------------------------------------- | -------------------------------------------------------- |
| `closable`    | `boolean` | `true`                                         | Se o Alert pode ser fechado com um botão de fechar. |
| `type`        | `string`  | `"info"`                                       | Tipo do alerta (ex.: info, error, warning, success). |
| `message`     | `string`  | `"This is a sample alert message."`            | Mensagem |
| `description` | `string`  | `"Sample description for additional context."` | Descrição |
| `showIcon`    | `boolean` | `true`                                         | Se exibe um ícone no Alert. |

## Uso em extensões

Este componente está disponível no pacote `@apache-superset/core/components`, que fica automaticamente disponível para as extensões do Superset.

```tsx
import { Alert } from '@apache-superset/core/components';

function MyExtension() {
  return (
    <Alert closable type="info" message="This is a sample alert message." />
  );
}
```

## Links do código-fonte

- [Story file](https://github.com/apache/superset/blob/master/superset-frontend/packages/superset-core/src/components/Alert/Alert.stories.tsx)
- [Component source](https://github.com/apache/superset/blob/master/superset-frontend/packages/superset-core/src/components/Alert/index.tsx)

---

_Esta página foi gerada automaticamente a partir da story do componente no Storybook._
