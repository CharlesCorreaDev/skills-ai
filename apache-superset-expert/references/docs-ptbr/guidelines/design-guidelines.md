<a id="design-guidelines"></a>

# Diretrizes de design

Esta área reúne recursos e documentação que apoiam a evolução e o uso correto dos elementos do design system do Superset. Se houver conteúdo a acrescentar a esta seção, ou que precise ser revisto, uma proposta deve ser enviada à lista `dev@superset.apache.org`, com uma proposta em texto ou o link para uma issue do GitHub contendo o markdown a ser adicionado a esta wiki. A lista Dev terá a chance de revisar a proposta e chegar a um consenso tácito (lazy consensus). Um committer poderá então copiar o markdown para esta wiki e torná-lo público.

<a id="capitalization-guidelines"></a>

## Diretrizes de capitalização

### Sentence case

Use capitalização em sentence case para tudo na interface (exceto nas exceções abaixo).

Sentence case é predominantemente minúsculo. Capitalize apenas o caractere inicial da primeira palavra e outras palavras que exigem maiúscula, como:

- **Nomes próprios.** Objetos do produto _não_ são considerados nomes próprios — ex.: dashboards, charts, saved queries etc. Nomes de funcionalidades proprietárias, ex.: SQL Lab, Preset Manager, _são_ considerados nomes próprios
- **Siglas** (ex.: CSS, HTML)
- Ao se referir a **rótulos da UI que são, eles mesmos, capitalizados** a partir do sentence case (ex.: títulos de página — Dashboards page, Charts page, Saved queries page etc.)
- Entrada do usuário refletida na UI. Ex.: uma aba de dashboard nomeada pelo usuário

**Sentence case vs. title case:**

- Title case: "A Dog Takes a Walk in Paris"
- Sentence case: "A dog takes a walk in Paris"

**Por que sentence case?**

- É geralmente aceito como o mais rápido de ler
- É a forma mais fácil de distinguir substantivos comuns de nomes próprios

<a id="how-to-refer-to-ui-elements"></a>

### Como se referir a elementos da UI

Ao escrever sobre um elemento da UI, use a mesma capitalização usada na UI.

Por exemplo, se um campo de entrada tem o rótulo "Name", refira-se a ele como "Name input field". Da mesma forma, se um botão tem o rótulo "Save", o correto é "Save button".

Se uma página do produto se chama "Settings", refira-se a ela assim:
"Edit your personal information on the Settings page".

Muitas vezes uma página tem o mesmo título dos objetos que contém. Nesse caso, refira-se à página como aparece na UI e aos objetos como substantivos comuns:

- Upload a dashboard on the Dashboards page
- Go to Dashboards
- View dashboard
- View all dashboards
- Upload CSS templates on the CSS templates page
- Queries that you save will appear on the Saved queries page
- Create custom queries in SQL Lab then create dashboards

<a id="exceptions-to-sentence-case"></a>

### Exceções ao sentence case

1. **Siglas e abreviações.**
   Exemplos: URL, CSV, XML, CSS, SQL, SSH, URI, NaN, CRON, CC, BCC

2. **Nomes próprios e marcas.**
   Exemplos: Apache, Superset, AntD JavaScript, GeoJSON, Slack, Google Sheets, SQLAlchemy

3. **Termos técnicos derivados de nomes próprios.**
   Exemplos: Jinja, Gaussian, European (como em European time zone)

4. **Nomes de teclas.** Capitalize rótulos de botões e elementos de UI como aparecem na interface do produto.
   Exemplos: Shift (a tecla), Enter key

5. **Consultas nomeadas ou itens com rótulo específico.**
   Exemplos: Query A, Query B

6. **Nomes de bancos de dados.** Sempre capitalize nomes de engines e conectores de banco.
   Exemplos: Presto, Trino, Drill, Hive, Databricks, Google Sheets

<a id="button-design-guidelines"></a>

## Diretrizes de design de botões

<a id="overview"></a>

### Visão geral

**Variantes de botão:**

1. Primary (primário)
2. Secondary (secundário)
3. Tertiary (terciário)
4. Destructive (destrutivo)

**Estilos de botão:** cada variante tem três estilos:

1. Texto
2. Ícone + texto
3. Somente ícone

Botões primários têm um quarto estilo: dropdown.

**Uso:** botões comunicam ações que o usuário pode executar. Não use para navegação; para isso, use links.

**Finalidade:**

| Tipo de botão | Descrição                                                                                     |
| ------------- | --------------------------------------------------------------------------------------------- |
| Primary       | Principal chamada para ação, apenas 1 por página, sem contar modais e cabeçalhos principais   |
| Secondary     | Ações secundárias, sempre acompanhando um primário                                            |
| Tertiary      | Para ações menos proeminentes; pode ser usado isolado ou junto de um botão primário           |
| Destructive   | Para ações que podem ter efeitos destrutivos sobre os dados do usuário                        |

<a id="format"></a>

### Formato

<a id="anatomy"></a>

#### Anatomia

O texto do botão é centralizado usando o estilo Label. Quando combinados, ícones aparecem à esquerda do texto. Se não houver rótulo de texto, um ícone deve indicar a função do botão.

<a id="button-size"></a>

#### Tamanho do botão

- Dimensões padrão: 160px de largura × 32px de altura
- Texto: 11px, Inter Medium, tudo em maiúsculas
- Cantos: raio de borda de 4px
- Padding mínimo: 8px em volta do texto
- A largura pode diminuir se o espaço for limitado, mas mantenha o padding mínimo

<a id="button-groups"></a>

#### Grupos de botões

- Agrupe botões relacionados para estabelecer hierarquia visual
- Evite sobrecarregar o usuário com ações demais
- Limite as chamadas para ação; use botões terciários/ghost em layouts com 3+ ações
- Mantenha estilos consistentes dentro dos grupos, quando possível
- Espace os botões 8px entre si, na vertical ou na horizontal

<a id="content-guidelines"></a>

#### Diretrizes de conteúdo

Os rótulos de botão devem ser claros e previsíveis. Use o formato "\{verbo\} + \{substantivo\}", exceto em ações comuns como "Done", "Close", "Cancel", "Add" ou "Delete". Essa fórmula dá o contexto necessário e ajuda na tradução, embora interfaces compactas ou necessidades de localização possam justificar exceções.

<a id="error-message-design-guidelines"></a>

## Diretrizes de design de mensagens de erro

<a id="definition"></a>

### Definição

Erros de interface aparecem quando a aplicação não consegue fazer o que o usuário quer, tipicamente porque:

- A aplicação falha tecnicamente ao completar a solicitação
- A aplicação não entende a entrada do usuário
- O usuário tenta combinar operações que não funcionam juntas

Em todos os casos, encontrar erros aumenta o atrito e a frustração do usuário. Oferecer uma experiência de erro que ajude o usuário a entender o que aconteceu e qual o próximo passo é fundamental para construir confiança e aumentar o engajamento.

<a id="general-best-practices"></a>

### Boas práticas gerais

**A melhor experiência de erro é não ter erro.** Antes de implementar padrões de erro, pense no que a interface pode fazer, antes que o usuário encontre o erro, para evitar que ele aconteça. Por exemplo:

- Oferecer tooltips ou microtextos que ajudem o usuário a entender como interagir com a interface
- Desabilitar partes da UI até que as condições desejadas sejam atendidas (ex.: desabilitar o botão Save até que os campos obrigatórios do formulário sejam preenchidos)
- Corrigir um erro automaticamente (ex.: corrigir erros de digitação)

**Reporte apenas erros que importam ao usuário.** Os únicos erros que devem aparecer na interface são os que exigem reconhecimento e ação do usuário (mesmo que a ação seja "tente novamente mais tarde" ou "contate o suporte").

**Não comece o usuário em um estado de erro.** Se forem necessárias entradas do usuário para exibir a interface inicial (ex.: um gráfico no Explore), use estados vazios ou destaque de campos para conduzir o usuário à ação necessária.

<a id="patterns"></a>

### Padrões

<a id="pattern-selection"></a>

#### Escolha do padrão

Escolha um padrão por erro (ex.: não implemente um padrão inline e um de banner para o mesmo erro).

| Quando o erro...                                | Use...        |
| ----------------------------------------------- | ------------- |
| Está diretamente ligado a um controle da UI     | Erro inline   |
| Não está diretamente ligado a um controle da UI | Erro em banner |

#### Inline

Erros inline são usados quando a origem do erro está diretamente ligada a um controle da UI (campo de texto, seletor etc.), como quando o usuário não preenche um campo obrigatório ou digita um número em um campo de texto.

<a id="anatomy"></a>

##### Anatomia

Use o componente `LabeledErrorBoundInput` para esse padrão.

1. **Mensagem**: orienta como preencher o campo corretamente.

<a id="implementation-details"></a>

##### Detalhes de implementação

- Quando relevante, role a tela até o controle da UI com o erro
- Quando houver vários erros inline, role até o erro mais acima

#### Banner

Erros em banner são usados quando a origem do erro não está diretamente ligada a um controle da UI (campo de texto, seletor etc.), como uma falha técnica ou um problema de carregamento.

<a id="anatomy"></a>

##### Anatomia

Use o componente `ErrorAlert` para esse padrão.

1. **Título** (opcional): resumo do erro em 1–2 palavras
2. **Mensagem**: o que deu errado e o que o usuário deve fazer em seguida
3. **Opção de expandir** (opcional): "See more"/"See less"
4. **Detalhes** (opcional): contexto adicional útil
5. **Modal** (opcional): para restrições de espaço, usando `ToastType.DANGER`

<a id="implementation-details"></a>

##### Detalhes de implementação

- Posicione o banner perto da área de conteúdo mais relacionada ao erro
- Para erros de gráfico no Explore, use a área do gráfico
- Para erros em modais, use o rodapé do modal
- Para erros que afetam a aplicação inteira, use o topo da tela

<a id="content-guidelines"></a>

### Diretrizes de conteúdo

Mensagens de erro efetivas comunicam:

1. O que deu errado
2. O que o usuário deve fazer em seguida

Mensagens de erro devem ser:

- Claras e precisas, sem margem para interpretações erradas
- Curtas e concisas
- Compreensíveis por usuários não técnicos
- Sem culpar o usuário e sem linguagem negativa

**Exemplo:**

❌ "Cannot delete a datasource that has slices attached to it."

✅ "Please delete all charts using this dataset before deleting the dataset."
