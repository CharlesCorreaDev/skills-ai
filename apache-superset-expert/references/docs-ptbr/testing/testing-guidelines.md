<a id="testing-guidelines-and-best-practices"></a>

# Diretrizes e boas práticas de testes

Consideramos os testes parte importante de uma funcionalidade, e não um esforço adicional ou opcional. Por isso, colocamos os arquivos de teste junto da funcionalidade e às vezes escrevemos os testes antes, para ajudar a validar requisitos e moldar a API dos componentes. Todo novo componente ou arquivo deve ter um arquivo de teste associado, com a extensão `.test`.

Usamos Jest, React Testing Library (RTL) e Playwright para escrever testes unitários, de integração e ponta a ponta. Para cada tipo, temos um conjunto de boas práticas/dicas descrito abaixo:

## Jest

<a id="write-simple-standalone-tests"></a>

### Escreva testes simples e independentes

A importância da simplicidade costuma ser subestimada em casos de teste. Código claro e "burro" deve sempre ser preferido a código complexo. Os casos de teste devem ser praticamente independentes e não envolver lógica externa, a menos que seja absolutamente necessário. Isso porque você quer que o conjunto de testes seja fácil de ler e entender à primeira vista.

<a id="avoid-nesting-when-youre-testing"></a>

### Evite aninhamento nos testes

Evite blocos `describe` em favor de testes inline. Se os testes começarem a crescer e você sentir necessidade de agrupá-los, prefira quebrá-los em vários arquivos de teste. Veja este ótimo [artigo](https://kentcdodds.com/blog/avoid-nesting-when-youre-testing) de [Kent C. Dodds](https://kentcdodds.com/) sobre o tema.

<a id="no-warnings"></a>

### Nada de warnings!

Seus testes não devem disparar warnings. Isso é muito comum ao testar funcionalidades assíncronas. É muito difícil ler resultados de teste cheios de warnings.

<a id="example"></a>

### Exemplo

Veja um exemplo de teste [aqui](https://github.com/apache/superset/blob/e6c5bf4/superset-frontend/src/common/hooks/useChangeEffect/useChangeEffect.test.ts).

## React Testing Library (RTL)

<a id="keep-accessibility-in-mind-when-writing-your-tests"></a>

### Pense em acessibilidade ao escrever seus testes

Um dos pontos mais importantes da RTL é a acessibilidade, e esse também é um ponto muito importante para nós. Devemos seguir ao máximo a [Prioridade](https://testing-library.com/docs/queries/about/#priority) da RTL ao buscar elementos nos testes. `getByTestId` não é visível ao usuário e só deve ser usado quando o elemento não for acessível de outra forma.

<a id="dont-use-act-unnecessarily"></a>

### Não use `act` sem necessidade

`render` e `fireEvent` já são envolvidos em `act`, então envolvê-los novamente em `act` é um erro comum. Algumas soluções para os warnings relacionados a `act` podem ser encontradas [aqui](https://kentcdodds.com/blog/fix-the-not-wrapped-in-act-warning).

<a id="be-specific-when-using-byrole"></a>

### Seja específico ao usar *ByRole

Com a opção `name`, apontamos para os itens pelo nome acessível. Por exemplo:

```jsx
screen.getByRole('button', { name: /hello world/i });
```

Usar a propriedade `name` também evita que os testes quebrem no futuro caso outros componentes com o mesmo papel sejam adicionados.

### userEvent vs fireEvent

Prefira a biblioteca [user-event](https://github.com/testing-library/user-event), que oferece uma simulação mais avançada das interações do navegador do que o método nativo [fireEvent](https://testing-library.com/docs/dom-testing-library/api-events/#fireevent).

<a id="usage-of-waitfor"></a>

### Uso do waitFor

- [Prefira `find`](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library#using-waitfor-to-wait-for-elements-that-can-be-queried-with-find) a `waitFor` ao buscar elementos. Embora ambos alcancem o mesmo objetivo, a versão `find` é mais simples e dá mensagens de erro melhores.
- Prefira [uma asserção por vez](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library#having-multiple-assertions-in-a-single-waitfor-callback). Com várias asserções dentro de um `waitFor`, podemos acabar esperando o timeout do bloco inteiro antes de ver a falha, mesmo que ela tenha ocorrido na primeira asserção. Com uma única asserção, melhoramos o tempo de execução dos testes.
- Não execute [efeitos colaterais](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library#performing-side-effects-in-waitfor) dentro do `waitFor`. O callback pode ser chamado um número não determinístico de vezes e com frequência variável (é chamado em intervalos e também quando há mutações no DOM). Ou seja, seu efeito colateral pode rodar várias vezes.

<a id="example"></a>

### Exemplo

Veja um exemplo de teste [aqui](https://github.com/apache/superset/blob/master/superset-frontend/src/dashboard/components/PublishedStatus/PublishedStatus.test.tsx).

## Playwright

<a id="prefer-to-use-playwright-for-e2e-testing-and-rtl-for-integration-testing"></a>

### Prefira o Playwright para testes e2e e a RTL para testes de integração

Aqui é importante distinguir testes e2e de testes de integração. Este [artigo](https://www.onpathtesting.com/blog/end-to-end-vs-integration-testing) traz uma excelente definição:

> Testes ponta a ponta verificam se o seu software funciona corretamente do início ao fim de um determinado fluxo do usuário. Eles replicam o comportamento esperado do usuário e vários cenários de uso para garantir que o software funcione como um todo. Testes ponta a ponta usam um ambiente e dados equivalentes aos de produção para simular situações reais e podem envolver também as integrações do seu software com aplicações externas.

> Um projeto de software típico é composto de várias unidades, geralmente codificadas por desenvolvedores diferentes. Testes de integração combinam essas unidades logicamente e as testam como um grupo.
> Essencialmente, testes de integração verificam se os módulos ou serviços que compõem sua aplicação funcionam bem juntos. O propósito desse nível de teste é expor defeitos na interação entre esses módulos quando integrados.

Não use o Playwright quando a RTL puder fazer melhor e mais rápido. Testes que se encaixam na categoria de integração pertencem à RTL, que é muito mais rápida e dá feedback mais imediato. O Playwright deve ser usado principalmente para testes ponta a ponta, replicando a experiência do usuário, com fluxos positivos e negativos. Veja [Testes ponta a ponta](./e2e-testing.md) para a configuração e as convenções do Playwright.

<a id="isolated-and-standalone-tests"></a>

### Testes isolados e independentes

Os testes nunca devem depender de outros testes para passar. Crie os dados de que um teste precisa pelos helpers de API e pela fixture `testAssets`, que limpa o que rastreou, em vez de depender de estado deixado por outro teste.

<a id="accessibility-and-resilience"></a>

### Acessibilidade e resiliência

Os mesmos princípios de acessibilidade da seção de RTL valem aqui. Use seletores acessíveis ao buscar elementos. Esses princípios também ajudam a isolar os seletores de eventuais mudanças de CSS e JS e melhoram a resiliência dos testes.

<a id="references"></a>

## Referências

- [Avoid Nesting when you're Testing](https://kentcdodds.com/blog/avoid-nesting-when-youre-testing)
- [RTL — Queries](https://testing-library.com/docs/queries/about/#priority)
- [Fix the "not wrapped in act(...)" warning](https://kentcdodds.com/blog/fix-the-not-wrapped-in-act-warning)
- [Common mistakes with React Testing Library](https://kentcdodds.com/blog/common-mistakes-with-react-testing-library)
- [ARIA Roles](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles)
- [Playwright — Best Practices](https://playwright.dev/docs/best-practices)
- [End-to-end vs integration tests: what's the difference?](https://www.onpathtesting.com/blog/end-to-end-vs-integration-testing)
