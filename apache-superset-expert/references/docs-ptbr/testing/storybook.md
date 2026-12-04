# Storybook

O Superset usa o [Storybook](https://storybook.js.org/) para desenvolver e testar componentes de UI de forma isolada. O Storybook oferece uma sandbox para construir componentes de forma independente, fora da aplicação principal.

<a id="public-storybook"></a>

## Storybook público

Um Storybook público com os componentes da branch `master` está disponível em:

**[apache-superset.github.io/superset-ui](https://apache-superset.github.io/superset-ui/?path=/story/*)**

<a id="running-locally"></a>

## Rodando localmente

<a id="main-superset-storybook"></a>

### Storybook principal do Superset

Para rodar o Storybook principal do Superset localmente:

```bash
cd superset-frontend

# Start Storybook (opens at http://localhost:6006)
npm run storybook

# Build static Storybook
npm run build-storybook
```

<a id="superset-ui-package-storybook"></a>

### Storybook dos pacotes @superset-ui

Os pacotes `@superset-ui` têm um Storybook separado para o desenvolvimento da biblioteca de componentes:

```bash
cd superset-frontend

# Install dependencies and bootstrap packages
npm ci && npm run bootstrap

# Start the @superset-ui Storybook (opens at http://localhost:9001)
cd packages/superset-ui-demo
npm run storybook
```

<a id="adding-stories"></a>

## Adicionando stories

<a id="to-an-existing-package"></a>

### Em um pacote existente

Se já existem stories para o pacote, estenda o array `examples` no arquivo de story do pacote:

```
storybook/stories/<package>/index.js
```

<a id="to-a-new-package"></a>

### Em um pacote novo

1. Adicione as dependências do pacote:

   ```bash
   npm install <package>
   ```

2. Crie uma pasta de story com o nome do pacote:

   ```bash
   mkdir storybook/stories/superset-ui-<package>/
   ```

3. Crie um arquivo `index.js` com a configuração da story:

   ```javascript
   export default {
     examples: [
       {
         storyPath: '@superset-ui/package',
         storyName: 'My Story',
         renderStory: () => <MyComponent />,
       },
     ],
   };
   ```

   Use o separador `|` para stories aninhadas:

   ```javascript
   storyPath: '@superset-ui/package|Category|Subcategory';
   ```

<a id="best-practices"></a>

## Boas práticas

- **Isole os componentes**: as stories devem renderizar os componentes isoladamente, sem contexto da aplicação
- **Mostre variações**: crie stories para diferentes estados, tamanhos e configurações
- **Documente as props**: use os controles do Storybook para expor props configuráveis
- **Teste casos de borda**: inclua stories para estados de carregamento, erro e vazio
