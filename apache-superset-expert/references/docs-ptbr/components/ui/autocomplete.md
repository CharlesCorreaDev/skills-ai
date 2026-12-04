# AutoComplete

Componente AutoComplete para funcionalidades de busca.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/autocomplete). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `placeholder` | text |  | Texto de placeholder do AutoComplete |
| `style` | object |  | Estilos customizados do AutoComplete |
| `value` | text |  | Opção selecionada |
| `disabled` | boolean |  | Desabilita o AutoComplete |
| `popupMatchSelectWidth` | number |  | Largura do dropdown |
| `allowClear` | boolean |  | Mostra o botão de limpar |
| `autoFocus` | boolean |  | Se recebe foco quando o componente é montado |
| `backfill` | boolean |  | Se preenche o campo com o item selecionado ao navegar pelo teclado |
| `popupClassName` | text |  | className do menu dropdown |
| `filterOption` | boolean |  | Habilita a filtragem das opções com base no que é digitado |
| `notFoundContent` | text |  | Conteúdo exibido quando nenhum resultado corresponde. |
| `open` | boolean |  | Estado aberto controlado do dropdown |
| `status` | select | `error`, `warning` | Define o status de validação |
| `size` | select | `large`, `middle`, `small` | Tamanho da caixa de entrada |
| `variant` | select | `outlined`, `borderless`, `filled` | Variantes do campo |
| `virtual` | boolean |  | Desabilita a rolagem virtual quando definido como false |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <AutoComplete
      placeholder="Type to search..."
      options={[{"value":"Dashboard","label":"Dashboard"},{"value":"Chart","label":"Chart"},{"value":"Dataset","label":"Dataset"},{"value":"Database","label":"Database"},{"value":"Query","label":"Query"}]}
      style={{"width":300}}
      filterOption
    />
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `placeholder` | `string` | `"Type to search..."` | Texto de placeholder do AutoComplete |
| `options` | `any` | `[{"value":"Dashboard","label":"Dashboard"},{"value":"Chart","label":"Chart"},{"value":"Dataset","label":"Dataset"},{"value":"Database","label":"Database"},{"value":"Query","label":"Query"}]` | As opções do dropdown |
| `style` | `any` | `{"width":300}` | Estilos customizados do AutoComplete |
| `filterOption` | `boolean` | `true` | Habilita a filtragem das opções com base no que é digitado |

## Importação

```tsx
import { AutoComplete } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/AutoComplete/AutoComplete.stories.tsx).
