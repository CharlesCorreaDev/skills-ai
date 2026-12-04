<a id="sql-lab-extension-points"></a>

# Pontos de extensão do SQL Lab

O SQL Lab oferece 4 pontos de extensão em que as extensões podem contribuir com componentes de UI customizados. Cada área tem um propósito específico e suporta tipos diferentes de customização. Essas áreas vão evoluir conforme novas funcionalidades forem adicionadas ao SQL Lab.

<a id="layout-overview"></a>

## Visão geral do layout

```
┌──────────┬─────────────────────────────────────────┬─────────────┐
│          │                                         │             │
│          │                                         │             │
│          │                Editor                   │             │
│          │                                         │             │
│   Left   │                                         │    Right    │
│  Sidebar ├─────────────────────────────────────────┤   Sidebar   │
│          │                                         │             │
│          │                Panels                   │             │
│          │                                         │             │
│          │                                         │             │
│          │                                         │             │
└──────────┴─────────────────────────────────────────┴─────────────┘
```

(Left Sidebar = barra lateral esquerda; Editor; Panels = painéis; Right Sidebar = barra lateral direita.)

| Ponto de extensão           | ID                    | Views | Menus | Descrição                                        |
| --------------------------- | --------------------- | ----- | ----- | ------------------------------------------------ |
| **Barra lateral esquerda**  | `sqllab.leftSidebar`  | —     | ✓     | Ações de menu do explorador de bancos            |
| **Editor**                  | `sqllab.editor`       | ✓\*   | ✓     | Editores customizados + ações da barra de ferramentas |
| **Barra lateral direita**   | `sqllab.rightSidebar` | ✓     | —     | Painéis customizados (assistentes de IA, análise de consultas) |
| **Painéis**                 | `sqllab.panels`       | ✓     | ✓     | Abas customizadas + ações da barra de ferramentas (perfil de dados) |

\*Views de editor são contribuídas por [Contribuições de editor](./editors.md), e não por contribuições de view padrão.

<a id="customization-types"></a>

## Tipos de customização

### Views

As extensões podem adicionar views customizadas (componentes React) na **barra lateral direita** e nos **painéis**. As views aparecem como novos painéis ou abas nas respectivas áreas.

### Menus

As extensões podem adicionar ações de barra de ferramentas na **barra lateral esquerda**, no **editor** e nos **painéis**. As contribuições de menu suportam:

```
┌───────────────────────────────────────────────────────────────┐
│  [Button] [Button]   [•••]                                    │
├───────────────────────────────────────────────────────────────┤
│                          Area Content                         │
└───────────────────────────────────────────────────────────────┘
```

| Tipo de ação          | Local                       | Caso de uso                                                    |
| --------------------- | --------------------------- | -------------------------------------------------------------- |
| **Ações primárias**   | Botões da barra de ferramentas | Ações frequentes (ex.: executar, atualizar, adicionar)      |
| **Ações secundárias** | Menu de 3 pontos (•••)      | Ações menos comuns (ex.: exportar, configurações)              |

<a id="custom-editors"></a>

### Editores customizados

As extensões podem substituir o editor SQL padrão por implementações customizadas (Monaco, CodeMirror etc.). Veja [Contribuições de editor](./editors.md) para detalhes.

<a id="examples"></a>

## Exemplos

<a id="adding-a-panel"></a>

### Adicionando um painel

Este exemplo adiciona um painel "Data Profiler" ao SQL Lab:

```typescript
import React from 'react';
import { views } from '@apache-superset/core';
import DataProfilerPanel from './DataProfilerPanel';

views.registerView(
  { id: 'my-extension.data-profiler', name: 'Data Profiler' },
  'sqllab.panels',
  () => <DataProfilerPanel />,
);
```

<a id="adding-actions-to-the-editor"></a>

### Adicionando ações ao editor

Este exemplo adiciona ações primárias, secundárias e de contexto ao editor:

```typescript
import { commands, menus, sqlLab } from '@apache-superset/core';

commands.registerCommand(
  {
    id: 'my-extension.format',
    title: 'Format Query',
    icon: 'FormatPainterOutlined',
  },
  async () => {
    const tab = sqlLab.getCurrentTab();
    if (tab) {
      const editor = await tab.getEditor();
      // Format the SQL query
    }
  },
);

commands.registerCommand(
  { id: 'my-extension.explain', title: 'Explain Query' },
  async () => {
    const tab = sqlLab.getCurrentTab();
    if (tab) {
      const editor = await tab.getEditor();
      // Show query explanation
    }
  },
);

commands.registerCommand(
  { id: 'my-extension.copy-as-cte', title: 'Copy as CTE' },
  async () => {
    const tab = sqlLab.getCurrentTab();
    if (tab) {
      const editor = await tab.getEditor();
      // Copy selected text as CTE
    }
  },
);

menus.registerMenuItem(
  { view: 'builtin.editor', command: 'my-extension.format' },
  'sqllab.editor',
  'primary',
);
menus.registerMenuItem(
  { view: 'builtin.editor', command: 'my-extension.explain' },
  'sqllab.editor',
  'secondary',
);
menus.registerMenuItem(
  { view: 'builtin.editor', command: 'my-extension.copy-as-cte' },
  'sqllab.editor',
  'context',
);
```

<a id="next-steps"></a>

## Próximos passos

- **[Tipos de contribuição](../contribution-types.md)** — conheça outros tipos de contribuição (comandos, menus)
- **[Desenvolvimento](../development.md)** — prepare seu ambiente de desenvolvimento
- **[Início rápido](../quick-start.md)** — construa uma extensão completa
