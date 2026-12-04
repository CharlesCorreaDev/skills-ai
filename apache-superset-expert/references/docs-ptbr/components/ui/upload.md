# Upload

Componente Upload para selecionar e enviar arquivos. Suporta arrastar e soltar, vários arquivos e diferentes estilos de lista.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/upload). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `multiple` | boolean |  | Permite selecionar vários arquivos. |
| `disabled` | boolean |  | Desabilita o botão de upload. |
| `listType` | select | `text`, `picture`, `picture-card`, `picture-circle` | Estilo nativo de exibição da lista de arquivos. |
| `showUploadList` | boolean |  | Se mostra a lista de arquivos enviados. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <Upload>
      <Button>Click to Upload</Button>
    </Upload>
  );
}
```

## Estilo picture card

```tsx
function PictureCard() {
  return (
    <Upload listType="picture-card">
      + Upload
    </Upload>
  );
}
```

## Arrastar e soltar

```tsx
function DragDrop() {
  return (
    <Upload.Dragger>
      <p style={{ fontSize: 48, color: '#999', margin: 0 }}>+</p>
      <p>Click or drag file to this area to upload</p>
      <p style={{ color: '#999' }}>Support for single or bulk upload.</p>
    </Upload.Dragger>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `multiple` | `boolean` | `false` | Permite selecionar vários arquivos. |
| `disabled` | `boolean` | `false` | Desabilita o botão de upload. |
| `listType` | `string` | `"text"` | Estilo nativo de exibição da lista de arquivos. |
| `showUploadList` | `boolean` | `true` | Se mostra a lista de arquivos enviados. |

## Importação

```tsx
import { Upload } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/Upload/Upload.stories.tsx).
