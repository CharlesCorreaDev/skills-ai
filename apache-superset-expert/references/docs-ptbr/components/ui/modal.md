# Modal

Componente de diálogo modal para exibir conteúdo que exige atenção ou interação do usuário. Suporta botões customizáveis, arrastar/redimensionar e diálogos de confirmação.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/modal). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `disablePrimaryButton` | boolean |  | Se o botão primário está desabilitado. |
| `primaryButtonName` | text |  | Texto do botão de ação primário. |
| `primaryButtonStyle` | select | `primary`, `secondary`, `dashed`, `danger`, `link` | Estilo do botão de ação primário. |
| `show` | boolean |  | Se o modal está visível. Use o exemplo "Experimente" abaixo para uma demonstração funcional. |
| `title` | text |  | Título exibido no cabeçalho do modal. |
| `resizable` | boolean |  | Se o modal pode ser redimensionado arrastando os cantos. |
| `draggable` | boolean |  | Se o modal pode ser arrastado pelo cabeçalho. |
| `width` | number |  | Largura do modal, em pixels. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function ModalDemo() {
  const [isOpen, setIsOpen] = React.useState(false);
  return (
    <>
      <Button onClick={() => setIsOpen(true)}>Open Modal</Button>
      <Modal
        show={isOpen}
        onHide={() => setIsOpen(false)}
        title="Example Modal"
        primaryButtonName="Submit"
        onHandledPrimaryAction={() => {
          alert('Submitted!');
          setIsOpen(false);
        }}
      >
        <p>This is the modal content. Click Submit or close the modal.</p>
      </Modal>
    </>
  );
}
```

## Modal de perigo

```tsx
function DangerModal() {
  const [isOpen, setIsOpen] = React.useState(false);
  return (
    <>
      <Button buttonStyle="danger" onClick={() => setIsOpen(true)}>Delete Item</Button>
      <Modal
        show={isOpen}
        onHide={() => setIsOpen(false)}
        title="Confirm Delete"
        primaryButtonName="Delete"
        primaryButtonStyle="danger"
        onHandledPrimaryAction={() => {
          alert('Deleted!');
          setIsOpen(false);
        }}
      >
        <p>Are you sure you want to delete this item? This action cannot be undone.</p>
      </Modal>
    </>
  );
}
```

## Diálogos de confirmação

```tsx
function ConfirmationDialogs() {
  return (
    <div style={{ display: 'flex', gap: 8 }}>
      <Button onClick={() => Modal.confirm({
        title: 'Confirm Action',
        content: 'Are you sure you want to proceed?',
        okText: 'Yes',
      })}>Confirm</Button>
      <Button onClick={() => Modal.warning({
        title: 'Warning',
        content: 'This action may have consequences.',
      })}>Warning</Button>
      <Button onClick={() => Modal.error({
        title: 'Error',
        content: 'Something went wrong.',
      })}>Error</Button>
    </div>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `disablePrimaryButton` | `boolean` | `false` | Se o botão primário está desabilitado. |
| `primaryButtonName` | `string` | `"Submit"` | Texto do botão de ação primário. |
| `primaryButtonStyle` | `string` | `"primary"` | Estilo do botão de ação primário. |
| `show` | `boolean` | `false` | Se o modal está visível. Use o exemplo "Experimente" abaixo para uma demonstração funcional. |
| `title` | `string` | `"I'm a modal!"` | Título exibido no cabeçalho do modal. |
| `resizable` | `boolean` | `false` | Se o modal pode ser redimensionado arrastando os cantos. |
| `draggable` | `boolean` | `false` | Se o modal pode ser arrastado pelo cabeçalho. |
| `width` | `number` | `500` | Largura do modal, em pixels. |

## Importação

```tsx
import { Modal } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Modal/Modal.stories.tsx).
