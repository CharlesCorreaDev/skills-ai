<a id="emotion-styling-guidelines-and-best-practices"></a>

# Diretrizes e boas práticas de estilização com Emotion

<a id="emotion-styling-guidelines"></a>

## Diretrizes de estilização com Emotion

<a id="do-these-things"></a>

### FAÇA:

- **USE** `styled` quando quiser incluir seletores de classe adicionais (aninhados) nos estilos
- **USE** componentes `styled` quando pretender exportar um componente estilizado para reutilização em outro lugar
- **USE** `css` quando quiser complementar/mesclar conjuntos de estilos por composição
- **USE** `css` quando estiver criando um conjunto de estilos pequeno ou de uso único para um componente
- **MOVA** as definições de estilo do uso direto na prop `css` para uma variável externa quando ficarem longas
- **PREFIRA** tagged template literals (`css={css`...`}`) a objetos de estilo sempre que possível, para máxima portabilidade/consistência dos estilos (obs.: o suporte do TypeScript pode ser menor, mas plugins de IDE como [este](https://marketplace.visualstudio.com/items?itemName=jpoissonnier.vscode-styled-components) facilitam a vida)
- **USE** `useTheme` para obter variáveis do tema. `withTheme` só deve ser usado para encapsular componentes legados baseados em classe.

<a id="dont-do-these-things"></a>

### NÃO FAÇA:

- **NÃO use** `styled` para ajustes de estilo pequenos e de uso único, que seriam mais fáceis de ler/revisar inline
- **NÃO exporte** componentes AntD incompletos (garanta que todos os seus componentes compostos sejam exportados)

<a id="emotion-tips-and-strategies"></a>

## Dicas e estratégias com Emotion

A primeira coisa a considerar ao adicionar estilos a um elemento é quanto aquele estilo pode ser reutilizado em outras áreas do Superset. Aqui, sempre pese a favor da reutilização. Ninguém quer caçar inconsistências de estilo ou depurar pequenas sobreposições infinitas espalhadas pelo código. Quanto mais conseguirmos consolidar, menos quem vier depois terá que descobrir. Reduzir, reutilizar, reciclar.

<a id="when-to-use-css-or-styled"></a>

## Quando usar `css` ou `styled`

Em resumo, qualquer um serve para praticamente qualquer caso! E você verá os dois usados de forma quase intercambiável no código existente. Mas precisamos de um critério quando surge a escolha, então eis uma forma de pensar:

Um bom uso da sintaxe `styled` é quando você quer reutilizar um componente estilizado. Em outras palavras, se quiser exportar variações de um componente para uso, assim:

```jsx
const StatusThing = styled.div`
  padding: 10px;
  border-radius: 10px;
`;

export const InfoThing = styled(StatusThing)`
  background: blue;
  &::before {
    content: 'ℹ️';
  }
`;

export const WarningThing = styled(StatusThing)`
  background: orange;
  &::before {
    content: '⚠️';
  }
`;

export const TerribleThing = styled(StatusThing)`
  background: red;
  &::before {
    content: '🔥';
  }
`;
```

Você também pode usar `styled` quando estiver construindo um componente maior e só quiser algumas partes customizadas para uso interno no seu JSX. Por exemplo:

```jsx
const SeparatorOnlyUsedInThisComponent = styled.hr`
  height: 12px;
  border: 0;
  box-shadow: inset 0 12px 12px -12px rgba(0, 0, 0, 0.5);
`;

function SuperComplicatedComponent(props) {
  return (
    <>
      Daily standup for {user.name}!
      <SeparatorOnlyUsedInThisComponent />
      <h2>Yesterday:</h2>
      // spit out a list of accomplishments
      <SeparatorOnlyUsedInThisComponent />
      <h2>Today:</h2>
      // spit out a list of plans
      <SeparatorOnlyUsedInThisComponent />
      <h2>Tomorrow:</h2>
      // spit out a list of goals
    </>
  );
}
```

A prop `css`, na prática, tem todas as mesmas capacidades de estilização do `styled`, mas há casos de uso específicos em que ela se destaca. Por exemplo, se você só quer estilizar um elemento do componente, pode adicionar os estilos inline assim:

```jsx
function SomeFanciness(props) {
  return (
    <>
      Here's an awesome report card for {user.name}!
      <div
        css={css`
          box-shadow: 5px 5px 10px #ccc;
          border-radius: 10px;
        `}
      >
        <h2>Yesterday:</h2>
        // ...some stuff
        <h2>Today:</h2>
        // ...some stuff
        <h2>Tomorrow:</h2>
        // ...some stuff
      </div>
    </>
  );
}
```

Você também pode definir os estilos como uma variável, fora do JSX. Isso é útil se os estilos ficarem longos e você quiser tirá-los do caminho. Também é útil se quiser aplicar os mesmos estilos a tipos de elemento diferentes, como faria com uma classe CSS em elementos variados. Um exemplo exagerado:

```jsx
function FakeGlobalNav(props) {
  const menuItemStyles = css`
    display: block;
    border-bottom: 1px solid cadetblue;
    font-family: 'Comic Sans', cursive;
  `;

  return (
    <Nav>
      <a css={menuItemStyles} href="#">
        One link
      </a>
      <Link css={menuItemStyles} to={url}>
        Another link
      </Link>
      <div css={menuItemStyles} onClick={() => alert('clicked')}>
        Another link
      </div>
    </Nav>
  );
}
```

<a id="css-tips-and-tricks"></a>

## Dicas e truques de CSS

<a id="css-lets-you-write-actual-css"></a>

### `css` permite escrever CSS de verdade

Por padrão, a prop `css` usa a sintaxe de objeto com definições de estilo em JS, assim:

```jsx
<div
  css={{
    borderRadius: 10,
    marginTop: 10,
    backgroundColor: '#00FF00',
  }}
>
  Howdy
</div>
```

Mas você também pode usar o interpolador `css` para fugir da sintaxe de estilo em JS. Não fica mais limpo?

```jsx
<div
  css={css`
    border-radius: 10px;
    margin-top: 10px;
    background-color: #00ff00;
  `}
>
  Howdy
</div>
```

Você pode dizer "tanto faz… leio e escrevo a sintaxe JS sem problemas". Ótimo. Mas… digamos que você esteja migrando alguns dos nossos estilos LESS legados… agora é copiar e colar! Ou se quiser migrar de/para a sintaxe `styled`… também é copiar e colar!

<a id="you-can-combine-css-definitions-with-array-syntax"></a>

### Você pode combinar definições `css` com a sintaxe de array

Você pode usar vários grupos de estilos com o interpolador `css` e combiná-los/sobrescrevê-los com a sintaxe de array, assim:

```jsx
function AnotherSillyExample(props) {
  const shadowedCard = css`
    box-shadow: 2px 2px 4px #999;
    padding: 4px;
  `;
  const infoCard = css`
    background-color: #33f;
    border-radius: 4px;
  `;
  const overrideInfoCard = css`
    background-color: #f33;
  `;
  return (
    <div className="App">
      Combining two classes:
      <div css={[shadowedCard, infoCard]}>Hello</div>
      Combining again, but now with overrides:
      <div css={[shadowedCard, infoCard, overrideInfoCard]}>Hello</div>
    </div>
  );
}
```

<a id="style-variations-with-props"></a>

### Variações de estilo com props

Você pode dar a qualquer componente uma prop customizada e referenciá-la nos estilos do componente, usando a prop para ativar uma "variação" daquele componente.

Por exemplo, vamos criar um componente estilizado que funciona como um card. Claro que isso poderia ser feito com qualquer componente AntD, ou qualquer outro. Mas faremos com um simples `div` para ilustrar:

```jsx
const SuperCard = styled.div`
  ${({ theme, cutout }) => `
    padding: ${theme.gridUnit * 2}px;
    border-radius: ${theme.borderRadius}px;
    box-shadow: 10px 5px 10px #ccc ${cutout && 'inset'};
    border: 1px solid ${cutout ? 'transparent' : theme.colors.secondary.light3};
  `}
`;
```

Depois é só usar o componente como `<SuperCard>Algum conteúdo</SuperCard>` ou com a prop (possivelmente dinâmica): `<SuperCard cutout>Algum conteúdo</SuperCard>`

<a id="styled-component-tips"></a>

## Dicas para componentes styled

<a id="no-need-to-use-theme-the-hard-way"></a>

### Não é preciso usar `theme` do jeito difícil

É muito tentador (e comum) usar a prop `theme` inline no template literal, assim:

```jsx
const SomeStyledThing = styled.div`
  padding: ${({ theme }) => theme.gridUnit * 2}px;
  border-radius: ${({ theme }) => theme.borderRadius}px;
  border: 1px solid ${({ theme }) => theme.colors.secondary.light3};
`;
```

Em vez disso, você pode deixar mais fácil de ler/digitar escrevendo assim:

```jsx
const SomeStyledThing = styled.div`
  ${({ theme }) => `
    padding: ${theme.gridUnit * 2}px;
    border-radius: ${theme.borderRadius}px;
    border: 1px solid ${theme.colors.secondary.light3};
  `}
`;
```

<a id="extend-an-antd-component-with-custom-styling"></a>

## Estender um componente AntD com estilo customizado

Como dito, você quer manter o estilo o mais próximo possível da raiz do sistema de componentes, para minimizar estilos/sobrescritas repetitivos, e pesar a favor da reutilização. Em alguns casos, isso significa ajustar globalmente um dos nossos componentes base para combinar com o design system. No Superset, esse é o Ant Design (AntD).

O AntD usa um truque interessante chamado componentes compostos. Por exemplo, o componente `Menu` também permite usar `Menu.Item`, `Menu.SubMenu`, `Menu.ItemGroup` e `Menu.Divider`.

<a id="the-objectassign-trick"></a>

### O truque do `Object.assign`

Digamos que você queira sobrescrever um componente AntD chamado `Foo`, e que `Foo.Bar` exiba um CSS customizado para o componente composto `Bar`. Dá para fazer isso de forma eficaz assim:

```jsx
import { Foo as AntdFoo } from 'antd';

export const StyledBar = styled(AntdFoo.Bar)`
  border-radius: ${({ theme }) => theme.borderRadius}px;
`;

export const Foo = Object.assign(AntdFoo, {
  Bar: StyledBar,
});
```

Depois você pode importar esse `Foo` customizado e usar `Foo.Bar` normalmente. Provavelmente é bom salvar sua criação em `src/components` para máxima reutilização e adicionar uma entrada no Storybook, para que futuros engenheiros vejam o que você criou e designers entendam melhor como ela se encaixa no Superset Design System.
