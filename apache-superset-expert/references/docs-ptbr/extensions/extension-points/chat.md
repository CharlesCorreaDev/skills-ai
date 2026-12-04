<a id="chat-contributions"></a>

# Contribuições de chat

As extensões podem adicionar uma interface de chat ao Superset registrando um gatilho e um painel. O hospedeiro controla o layout, o estado aberto/fechado e o modo de exibição — a extensão só precisa fornecer os componentes de UI.

<a id="overview"></a>

## Visão geral

Um registro de chat consiste em dois componentes React:

| Componente  | Papel                                                                                                                                              |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Trigger** | Ponto de entrada sempre visível (ex.: um botão flutuante). Renderizado no canto inferior direito no modo flutuante, ou como sobreposição fixa no modo painel. |
| **Panel**   | A UI do chat em si (lista de mensagens, campo de entrada etc.). Montado pelo hospedeiro no modo de exibição ativo.                                  |

<a id="display-modes"></a>

## Modos de exibição

O hospedeiro suporta dois modos de exibição, que o usuário ou a extensão podem alternar em tempo de execução:

| Modo       | Comportamento                                                                                                     |
| ---------- | ----------------------------------------------------------------------------------------------------------------- |
| `floating` | O painel flutua sobre o conteúdo da página, ancorado no canto inferior direito.                                   |
| `panel`    | O painel fica acoplado ao lado direito da aplicação como uma barra lateral redimensionável, ao lado do conteúdo. |

O último modo selecionado pelo usuário e o estado aberto/fechado são persistidos entre recarregamentos de página.

Alternar o modo de exibição mantém o mesmo painel montado, preservando a conversa,
o rascunho, os resultados de tools expandidos e o estado de UI em andamento. Fechar o chat
ainda desmonta o painel; as extensões continuam responsáveis pela própria limpeza ao desmontar.

<a id="registering-a-chat"></a>

## Registrando um chat

Chame `chat.registerChat` a partir do ponto de entrada da extensão, com um descritor, uma factory de gatilho e uma factory de painel:

```tsx
import { chat } from '@apache-superset/core';
import ChatTrigger from './ChatTrigger';
import ChatPanel from './ChatPanel';

chat.registerChat(
  { id: 'my-org.my-chat', name: 'My Chat' },
  ChatTrigger,
  ChatPanel,
);
```

Só um registro de chat fica ativo por vez. Se uma segunda extensão chamar `registerChat`, ela substitui a primeira e um aviso é registrado em log.

<a id="opening-and-closing-the-chat"></a>

## Abrindo e fechando o chat

O componente de gatilho é responsável por alternar o painel. Use `chat.isOpen()`, `chat.open()` e `chat.close()` para controlar a visibilidade:

```tsx
import { chat } from '@apache-superset/core';

export default function ChatTrigger() {
  return (
    <button onClick={() => (chat.isOpen() ? chat.close() : chat.open())}>
      💬
    </button>
  );
}
```

Você também pode assinar eventos de abertura/fechamento a partir de qualquer componente:

```tsx
useEffect(() => {
  const { dispose } = chat.onDidOpen(() => console.log('chat opened'));
  return dispose;
}, []);
```

<a id="changing-the-display-mode"></a>

## Alterando o modo de exibição

Chame `chat.setDisplayMode` para alternar entre os modos `'floating'` e `'panel'`. No componente de painel, assine `onDidChangeDisplayMode` para reagir às mudanças (inclusive as disparadas pelo usuário):

```tsx
import { useState, useEffect } from 'react';
import { chat } from '@apache-superset/core';

export default function ChatPanel() {
  const [mode, setMode] = useState(chat.getDisplayMode());

  useEffect(() => {
    const { dispose } = chat.onDidChangeDisplayMode(m => setMode(m));
    return dispose;
  }, []);

  return (
    <div style={{ height: mode === 'panel' ? '100%' : '80vh' }}>
      <button
        onClick={() =>
          chat.setDisplayMode(mode === 'panel' ? 'floating' : 'panel')
        }
      >
        {mode === 'panel' ? 'Float' : 'Dock'}
      </button>
      {/* message list and input */}
    </div>
  );
}
```

<a id="chat-api-reference"></a>

## Referência da API de chat

Todos os métodos estão disponíveis no namespace `chat` de `@apache-superset/core`:

| Método / evento                            | Descrição                                                                                                                                   |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `registerChat(descriptor, trigger, panel)` | Registra uma extensão de chat. Retorna um `Disposable` para cancelar o registro.                                                            |
| `open()`                                   | Abre o painel do chat. Não faz nada se já estiver aberto ou se não houver registro.                                                         |
| `close()`                                  | Fecha o painel do chat.                                                                                                                     |
| `isOpen()`                                 | Retorna `true` se o painel estiver aberto.                                                                                                  |
| `getDisplayMode()`                         | Retorna o modo de exibição atual (`'floating'` ou `'panel'`).                                                                               |
| `setDisplayMode(mode)`                     | Alterna entre os modos `'floating'` e `'panel'`.                                                                                            |
| `onDidOpen(listener)`                      | Assina eventos de abertura do painel. Retorna um `Disposable`.                                                                              |
| `onDidClose(listener)`                     | Assina eventos de fechamento do painel. Retorna um `Disposable`.                                                                            |
| `onDidChangeDisplayMode(listener)`         | Assina mudanças de modo de exibição. Retorna um `Disposable`.                                                                               |
| `onDidRegisterChat(listener)`              | Assina eventos de registro.                                                                                                                 |
| `onDidUnregisterChat(listener)`            | Assina eventos de cancelamento de registro.                                                                                                 |
| `onDidResizePanel(listener)`               | Assina eventos de redimensionamento do painel (apenas modo painel). Nem todo hospedeiro oferece redimensionador — não dependa desse evento. Retorna um `Disposable`. |

<a id="next-steps"></a>

## Próximos passos

- **[Tipos de contribuição](../contribution-types.md)** — explore outros tipos de contribuição
- **[Desenvolvimento](../development.md)** — prepare seu ambiente de desenvolvimento
