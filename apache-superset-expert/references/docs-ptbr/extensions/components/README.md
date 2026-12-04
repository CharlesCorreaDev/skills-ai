# Componentes para extensões

Estes componentes de UI estão disponíveis para desenvolvedores de extensões do Superset por meio do pacote `@apache-superset/core/components`. Eles mantêm a aparência consistente com o resto do Superset e foram pensados para uso em painéis, views e outros elementos de UI das extensões.

## Componentes disponíveis

- [Alert](./alert.md)

## Uso

Todos os componentes são exportados pelo pacote `@apache-superset/core/components`:

```tsx
import { Alert } from '@apache-superset/core/components';

export function MyExtensionPanel() {
  return <Alert type="info">Welcome to my extension!</Alert>;
}
```

## Adicionando novos componentes

Os componentes de `@apache-superset/core/components` são documentados aqui automaticamente. Para adicionar um novo componente para extensões:

1. Adicione o componente em `superset-frontend/packages/superset-core/src/components/`
2. Exporte-o em `superset-frontend/packages/superset-core/src/components/index.ts`
3. Crie uma story no Storybook com um export `Interactive`:

```tsx
export default {
  title: 'Extension Components/MyComponent',
  component: MyComponent,
  parameters: {
    docs: {
      description: {
        component: 'Description of the component...',
      },
    },
  },
};

export const InteractiveMyComponent = args => <MyComponent {...args} />;

InteractiveMyComponent.args = {
  variant: 'primary',
  disabled: false,
};

InteractiveMyComponent.argTypes = {
  variant: {
    control: { type: 'select' },
    options: ['primary', 'secondary'],
  },
  disabled: {
    control: { type: 'boolean' },
  },
};
```

4. Rode `yarn start` em `docs/` — a página é gerada automaticamente!

## Documentação interativa

Para exemplos interativos com controles, rode o Storybook localmente — veja a [documentação do Storybook](../../testing/storybook.md).
