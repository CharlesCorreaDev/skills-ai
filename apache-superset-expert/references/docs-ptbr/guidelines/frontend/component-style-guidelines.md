<a id="component-style-guidelines-and-best-practices"></a>

# Diretrizes de estilo e boas práticas de componentes

Esta documentação ilustra como abordamos o desenvolvimento de componentes no Superset e traz exemplos para ajudar você a escrever novos componentes ou atualizar os existentes seguindo os padrões aprovados pela comunidade.

Este guia se destina principalmente a componentes reutilizáveis. Sempre que possível, todo componente novo deve ser pensado para reutilização.

<a id="general-guidelines"></a>

## Diretrizes gerais

- Usamos o [Ant Design](https://ant.design/) como biblioteca de componentes. Não construa um componente novo se o Ant Design já oferece um; em vez disso, estenda ou customize o que a biblioteca oferece
- Sempre estilize seu componente com Emotion e prefira as variáveis do tema sempre que aplicável. Veja: [Diretrizes e boas práticas de estilização com Emotion](./emotion-styling-guidelines.md)
- Todos os componentes devem ser reutilizáveis sempre que possível
- Todos os componentes devem seguir a estrutura e as boas práticas detalhadas abaixo

<a id="directory-and-component-structure"></a>

### Estrutura de diretórios e de componentes

```
superset-frontend/src/components
   {ComponentName}/
      index.tsx
      {ComponentName}.test.tsx
      {ComponentName}.stories.tsx
```

**Diretório raiz de componentes:** componentes destinados a reutilização em diferentes partes da aplicação devem ficar no diretório `superset-frontend/src/components`. Componentes específicos de uma única parte da aplicação devem ficar no diretório mais próximo de onde são usados, por exemplo `superset-frontend/src/Explore/components`

**Exportando o componente:** todos os componentes em `superset-frontend/src/components` devem ser exportados a partir de `superset-frontend/src/components/index.ts`, para facilitar a importação por outros componentes

**Nome do diretório do componente:** use `PascalCase` no nome do diretório

**Storybook:** os componentes devem vir com um arquivo de storybook sempre que aplicável, com a convenção de nome `\{ComponentName\}.stories.tsx`. Mais detalhes sobre o Storybook abaixo

**Testes unitários e ponta a ponta:** todos os componentes devem vir com testes unitários usando Jest e React Testing Library. O nome do arquivo deve seguir a convenção `\{ComponentName\}.test.tsx`. Leia as [Diretrizes e boas práticas de testes](../../testing/testing-guidelines.md) para mais detalhes

**Nomes de referência:** use `PascalCase` para componentes React e `camelCase` para instâncias de componentes

**RUIM:**

```jsx
import mainNav from './MainNav';
```

**BOM:**

```jsx
import MainNav from './MainNav';
```

**RUIM:**

```jsx
const NavItem = <MainNav />;
```

**BOM:**

```jsx
const navItem = <MainNav />;
```

**Nome do componente:** use o nome do arquivo como nome do componente

**RUIM:**

```jsx
import MainNav from './MainNav/index';
```

**BOM:**

```jsx
import MainNav from './MainNav';
```

**Nomes de props:** não use props relacionadas ao DOM para outros propósitos

**RUIM:**

```jsx
<MainNav style="big" />
```

**BOM:**

```jsx
<MainNav variant="big" />
```

**Importando dependências:** importe apenas o necessário

**RUIM:**

```jsx
import * as React from 'react';
```

**BOM:**

```jsx
import React, { useState } from 'react';
```

**Export default vs. exports nomeados:** como recomenda o [TypeScript](https://www.typescriptlang.org/docs/handbook/modules.html), "se o propósito principal de um módulo é abrigar um export específico, considere exportá-lo como default. Isso torna a importação e o uso um pouco mais fáceis". Se estiver exportando vários objetos, use exports nomeados.

_Como export default_

```jsx
import MainNav from './MainNav';
```

_Como export nomeado_

```jsx
import { MainNav, SecondaryNav } from './Navbars';
```

**Papéis ARIA:** garanta sempre que está escrevendo componentes acessíveis, usando os [papéis ARIA](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques) oficiais

## Use TypeScript

Todos os componentes devem ser escritos em TypeScript, com extensão `.ts` ou `.tsx`

### type vs interface

Valide todas as props com os tipos corretos. Isso substitui a validação em tempo de execução oferecida pela biblioteca prop-types.

```tsx
type HeadingProps = {
  param: string;
};

export default function Heading({ children }: HeadingProps) {
  return <h2>{children}</h2>;
}
```

Use `type` para as props e o estado do componente. Use `interface` quando quiser permitir _declaration merging_.

<a id="define-default-values-for-non-required-props"></a>

### Defina valores padrão para props não obrigatórias

Para melhorar a legibilidade e reduzir suposições, adicione sempre valores padrão para props não obrigatórias, quando aplicável, por exemplo:

```tsx
const applyDiscount = (price: number, discount = 0.05) =>
  price * (1 - discount);
```

<a id="functional-components-and-hooks"></a>

## Componentes funcionais e hooks

Preferimos componentes funcionais e o uso de hooks a componentes de classe.

### useState

Declare sempre o tipo explicitamente, a menos que ele possa ser facilmente inferido pela declaração.

```tsx
const [customer, setCustomer] = useState<ICustomer | null>(null);
```

### useReducer

Prefira sempre `useReducer` a `useState` quando o estado tiver lógica complexa.

<a id="usememo-and-usecallback"></a>

### useMemo e useCallback

Sempre memoize quando os componentes recebem funções ou objetos complexos como props, para evitar re-renderizações desnecessárias.

<a id="custom-hooks"></a>

### Hooks customizados

Todos os hooks customizados devem ficar no diretório `/src/hooks`. Antes de criar um novo hook, verifique se ele já não existe entre os hooks customizados.

## Storybook

Cada componente deve vir com seu próprio arquivo de storybook.

**Um componente por story:** cada arquivo de storybook deve conter apenas um componente, a menos que sejam necessárias variantes substancialmente diferentes

**Variantes do componente:** se o comportamento do componente muda substancialmente com certas props, é melhor separar a story em tipos diferentes. Veja `superset-frontend/packages/superset-ui-core/src/components/Select/Select.stories.tsx` como exemplo.

**Estado isolado:** o storybook deve mostrar como o componente funciona isoladamente, com o mínimo possível de dependências

**Use args:** deve ser possível testar o componente com todas as variantes das props disponíveis. Recomendamos usar [args](https://storybook.js.org/docs/react/writing-stories/args)
