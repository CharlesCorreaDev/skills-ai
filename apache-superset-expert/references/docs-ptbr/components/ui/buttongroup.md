# ButtonGroup

ButtonGroup é um contêiner que agrupa vários componentes Button com espaçamento e estilo consistentes.

## Exemplo ao vivo

> O exemplo interativo (com controles ao vivo) está na [página oficial](https://superset.apache.org/developer-docs/components/ui/buttongroup). Controles disponíveis:

| Prop | Tipo de controle | Opções | Descrição |
|---|---|---|---|
| `expand` | boolean |  | Quando true, os botões se expandem para ocupar a largura disponível. |
| `className` | text |  | Nome de classe CSS para estilo customizado. |

## Experimente

Edite o código abaixo para experimentar o componente:

```tsx
function Demo() {
  return (
    <ButtonGroup>
      <Button buttonStyle="tertiary">Button 1</Button>
      <Button buttonStyle="tertiary">Button 2</Button>
      <Button buttonStyle="tertiary">Button 3</Button>
    </ButtonGroup>
  );
}
```

## Props

| Prop | Tipo | Padrão | Descrição |
|------|------|---------|-------------|
| `expand` | `boolean` | `false` | Quando true, os botões se expandem para ocupar a largura disponível. |

## Importação

```tsx
import { ButtonGroup } from '@superset-ui/core/components';
```

---

> 💡 **Melhore esta página**
>
> Esta documentação é gerada automaticamente a partir da story do componente no Storybook.
> Ajude a melhorá-la [editando o arquivo da story](https://github.com/apache/superset/edit/master/superset-frontend/packages/superset-ui-core/src/components/ButtonGroup/ButtonGroup.stories.tsx).
