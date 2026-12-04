# ModalTrigger

Componente que renderiza um elemento gatilho que abre um modal ao ser clicado. Útil para ações que precisam de confirmação ou entrada adicional.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/modaltrigger). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `isButton` | boolean |  | Se envolve o gatilho em um elemento button. |
| `modalTitle` | text |  | Título exibido no cabeçalho do modal. |
| `modalBody` | text |  | Conteúdo exibido no corpo do modal. |
| `tooltip` | text |  | Texto do tooltip exibido ao passar o mouse sobre o gatilho. |
| `width` | text |  | Largura do modal (ex.: "600px", "80%"). |
| `maxWidth` | text |  | Largura máxima do modal. |
| `responsive` | boolean |  | Se o modal deve ser responsivo. |
| `draggable` | boolean |  | Se o modal pode ser arrastado pelo cabeçalho. |
| `resizable` | boolean |  | Se o modal pode ser redimensionado arrastando os cantos. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <ModalTrigger
      isButton
      triggerNode={<span>Click to Open</span>}
      modalTitle="Example Modal"
      modalBody={<p>This is the modal content. You can put any React elements here.</p>}
      width="500px"
      responsive
    />
  );
}
```

## Com gatilho customizado

```tsx
function CustomTrigger() {
  return (
    <ModalTrigger
      triggerNode={
        <Button buttonStyle="primary">
          <Icons.PlusOutlined /> Add New Item
        </Button>
      }
      modalTitle="Add New Item"
      modalBody={
        <div>
          <p>Fill out the form to add a new item.</p>
          <Input placeholder="Item name" />
        </div>
      }
      width="400px"
    />
  );
}
```

## Arrastável e redimensionável

```tsx
function DraggableModal() {
  return (
    <ModalTrigger
      isButton
      triggerNode={<span>Open Draggable Modal</span>}
      modalTitle="Draggable & Resizable"
      modalBody={<p>Try dragging the header or resizing from the corners!</p>}
      draggable
      resizable
      width="500px"
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `isButton` | `boolean` | `true` | Se envolve o gatilho em um elemento button. |
| `modalTitle` | `string` | `"Modal Title"` | Título exibido no cabeçalho do modal. |
| `modalBody` | `string` | `"This is the modal body content."` | Conteúdo exibido no corpo do modal. |
| `tooltip` | `string` | `"Click to open modal"` | Texto do tooltip exibido ao passar o mouse sobre o gatilho. |
| `width` | `string` | `"600px"` | Largura do modal (ex.: "600px", "80%"). |
| `maxWidth` | `string` | `"1000px"` | Largura máxima do modal. |
| `responsive` | `boolean` | `true` | Se o modal deve ser responsivo. |
| `draggable` | `boolean` | `false` | Se o modal pode ser arrastado pelo cabeçalho. |
| `resizable` | `boolean` | `false` | Se o modal pode ser redimensionado arrastando os cantos. |
| `triggerNode` | `string` | `"Click to Open Modal"` | Elemento clicável que abre o modal ao ser clicado. |

## Importação

```tsx
import { ModalTrigger } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/ModalTrigger/ModalTrigger.stories.tsx).
