<a id="editor-contributions"></a>

# Contribuições de editor

As extensões podem substituir os editores de texto padrão do Superset por implementações customizadas. Isso permite oferecer experiências de edição aprimoradas com frameworks de editor alternativos, como Monaco, CodeMirror ou soluções próprias.

<a id="overview"></a>

## Visão geral

O Superset usa editores de texto em vários lugares da aplicação:

| Linguagem    | Locais                                                      |
| ------------ | ----------------------------------------------------------- |
| `sql`        | SQL Lab, popovers de métrica/filtro                         |
| `json`       | Dashboard Properties, modal de anotações, modal de temas    |
| `css`        | Dashboard Properties, modal de templates CSS                |
| `markdown`   | Componente Markdown do dashboard                            |
| `yaml`       | Editor de Template Params                                   |
| `javascript` | Contextos de editor JavaScript customizado                  |
| `python`     | Contextos de editor Python customizado                      |
| `text`       | Contextos de editor de texto simples                        |

Ao registrar um editor para uma linguagem, sua extensão substitui o editor Ace padrão em **todos** os locais que usam aquela linguagem.

<a id="implementing-an-editor"></a>

## Implementando um editor

Seu componente de editor precisa implementar a interface `EditorProps` e expor um `EditorHandle` via `forwardRef`. Para as definições completas das interfaces, veja `@apache-superset/core/api/editors.ts`.

<a id="key-editorprops"></a>

### Principais EditorProps

```typescript
interface EditorProps {
  /** Controlled value */
  value: string;
  /** Content change handler */
  onChange: (value: string) => void;
  /** Language mode for syntax highlighting */
  language: EditorLanguage;
  /** Keyboard shortcuts to register */
  hotkeys?: EditorHotkey[];
  /** Callback when editor is ready with imperative handle */
  onReady?: (handle: EditorHandle) => void;
  /** Host-specific context (e.g., database info from SQL Lab) */
  metadata?: Record<string, unknown>;
  // ... additional props for styling, annotations, etc.
}
```

<a id="key-editorhandle-methods"></a>

### Principais métodos do EditorHandle

```typescript
interface EditorHandle {
  /** Focus the editor */
  focus(): void;
  /** Get the current editor content */
  getValue(): string;
  /** Get the current cursor position */
  getCursorPosition(): Position;
  /** Move the cursor to a specific position */
  moveCursorToPosition(position: Position): void;
  /** Set the selection range */
  setSelection(selection: Range): void;
  /** Scroll to a specific line */
  scrollToLine(line: number): void;
  // ... additional methods for text manipulation, annotations, etc.
}
```

<a id="example-implementation"></a>

## Exemplo de implementação

Eis um exemplo de editor SQL baseado em Monaco implementando as interfaces principais mostradas acima:

### MonacoSQLEditor.tsx

```typescript
import { forwardRef, useRef, useImperativeHandle, useEffect } from 'react';
import * as monaco from 'monaco-editor';
import type { editors } from '@apache-superset/core';

const MonacoSQLEditor = forwardRef<editors.EditorHandle, editors.EditorProps>(
  (props, ref) => {
    const { value, onChange, hotkeys, onReady } = props;
    const containerRef = useRef<HTMLDivElement>(null);
    const editorRef = useRef<monaco.editor.IStandaloneCodeEditor | null>(null);

    // Implement EditorHandle interface
    const handle: editors.EditorHandle = {
      focus: () => editorRef.current?.focus(),
      getValue: () => editorRef.current?.getValue() ?? '',
      getCursorPosition: () => {
        const pos = editorRef.current?.getPosition();
        return { line: (pos?.lineNumber ?? 1) - 1, column: (pos?.column ?? 1) - 1 };
      },
      // ... implement remaining methods
    };

    useImperativeHandle(ref, () => handle, []);

    useEffect(() => {
      if (!containerRef.current) return;

      const editor = monaco.editor.create(containerRef.current, { value, language: 'sql' });
      editorRef.current = editor;

      editor.onDidChangeModelContent(() => onChange(editor.getValue()));

      // Register hotkeys
      hotkeys?.forEach(hotkey => {
        editor.addAction({
          id: hotkey.name,
          label: hotkey.name,
          run: () => hotkey.exec(handle),
        });
      });

      onReady?.(handle);
      return () => editor.dispose();
    }, []);

    return <div ref={containerRef} style={{ height: '100%', width: '100%' }} />;
  },
);

export default MonacoSQLEditor;
```

### index.tsx

Registre o editor no carregamento do módulo, a partir do ponto de entrada da extensão:

```typescript
import { editors } from '@apache-superset/core';
import MonacoSQLEditor from './MonacoSQLEditor';

editors.registerEditor(
  {
    id: 'my-extension.monaco-sql',
    name: 'Monaco SQL Editor',
    languages: ['sql'],
  },
  MonacoSQLEditor,
);
```

<a id="handling-hotkeys"></a>

## Tratando atalhos de teclado (hotkeys)

O Superset passa os atalhos de teclado pela prop `hotkeys`. Cada hotkey inclui uma função `exec` que recebe o `EditorHandle`:

```typescript
interface EditorHotkey {
  name: string;
  key: string; // e.g., "Ctrl-Enter", "Alt-Shift-F"
  description?: string;
  exec: (handle: EditorHandle) => void;
}
```

Seu editor precisa registrar esses atalhos no framework de editor e chamar `exec(handle)` quando forem acionados.

<a id="keywords"></a>

## Palavras-chave (keywords)

O Superset passa sugestões estáticas de autocompletar pela prop `keywords`. Elas incluem nomes de tabelas, nomes de colunas e funções SQL, com base no contexto do banco atual:

```typescript
interface EditorKeyword {
  name: string;
  value?: string; // Text to insert (defaults to name)
  meta?: string; // Category like "table", "column", "function"
  score?: number; // Sorting priority
}
```

Seu editor deve convertê-las para o formato de completion do seu framework e registrá-las no autocompletar.

<a id="completion-providers"></a>

## Provedores de completion

Para autocompletar dinâmico (ex.: buscar sugestões enquanto o usuário digita), implemente e registre um `CompletionProvider` via `EditorHandle`:

```typescript
const provider: CompletionProvider = {
  id: 'my-sql-completions',
  triggerCharacters: ['.', ' '],
  provideCompletions: async (content, position, context) => {
    // Use context.metadata for database info
    // Return array of CompletionItem
    return [
      { label: 'SELECT', insertText: 'SELECT', kind: 'keyword' },
      // ...
    ];
  },
};

// Register during editor initialization
const disposable = handle.registerCompletionProvider(provider);
```

<a id="next-steps"></a>

## Próximos passos

- **[Pontos de extensão do SQL Lab](./sqllab.md)** — conheça outras customizações do SQL Lab
- **[Tipos de contribuição](../contribution-types.md)** — explore outros tipos de contribuição
- **[Desenvolvimento](../development.md)** — prepare seu ambiente de desenvolvimento
