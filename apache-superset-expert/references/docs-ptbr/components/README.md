# Componentes de UI

> Tradução de <https://superset.apache.org/developer-docs/components/>. O site oficial tem um índice interativo com filtros (incluindo o filtro **Extension Compatible**), galerias visuais e playgrounds ao vivo; aqui estão a descrição, os controles, as props e os exemplos de código de cada componente.

## Categorias

- **[Componentes centrais (UI)](ui/README.md)** — 46 componentes: Button, Select, Modal, Table, Tabs, Tooltip etc.
- **[Componentes de layout (Design System)](design-system/README.md)** — 7 componentes: Flex, Grid, Layout, Space, Table, MetadataBar, DropdownContainer
- **[Componentes para extensões](../extensions/components/README.md)** — componentes de `@apache-superset/core/components`, disponíveis para extensões (ex.: [Alert](../extensions/components/alert.md))

---

## Design System

Um design system é um conjunto completo de padrões destinado a gerenciar o design em escala usando componentes e padrões reutilizáveis.

O Superset Design System usa os princípios do [Atomic Design](https://bradfrost.com/blog/post/atomic-web-design/), com terminologia adaptada:

| Atomic Design | Átomos | Moléculas | Organismos | Templates | Páginas / telas |
|---|:---:|:---:|:---:|:---:|:---:|
| **Superset Design** | Foundations (fundamentos) | Components (componentes) | Patterns (padrões) | Templates | Features (funcionalidades) |

<img src="https://superset.apache.org/img/atomic-design.png" alt="Átomos = Foundations, Moléculas = Components, Organismos = Patterns, Templates = Templates, Páginas/telas = Features" style="max-width: 100%" />

## Uso

Todos os componentes são exportados de `@superset-ui/core/components`:

```tsx
import { Button, Modal, Select } from '@superset-ui/core/components';
```

## Contribuindo

Esta documentação é gerada automaticamente a partir das stories do Storybook. Para adicionar ou atualizar a documentação de um componente:

1. Crie ou atualize o arquivo `.stories.tsx` do componente
2. Adicione um `title` e uma `description` descritivos no meta da story
3. Exporte uma story interativa com `args` para as props configuráveis
4. Rode `yarn generate:superset-components` no diretório `docs/`

> **Info — trabalho em andamento:** esta biblioteca de componentes está sendo documentada ativamente. Veja a página [TODO de componentes](TODO.md) para a lista de componentes aguardando documentação.

---

*Gerado automaticamente a partir da story [Design System/Introduction](https://github.com/apache/superset/blob/master/superset-frontend/packages/superset-ui-core/src/components/DesignSystem.stories.tsx) do Storybook.*
