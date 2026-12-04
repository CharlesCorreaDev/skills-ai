<a id="development-how-tos"></a>

# Guias práticos de desenvolvimento (how-tos)

Este guia traz instruções específicas para tarefas comuns de desenvolvimento no Superset.

<a id="contributing-to-documentation"></a>

## Contribuindo com a documentação

O site de documentação é construído com o [Docusaurus](https://docusaurus.io/). Toda a documentação fica na pasta `docs`, escrita em Markdown.

<a id="local-development"></a>

### Desenvolvimento local

Para preparar seu ambiente local de desenvolvimento da documentação:

```bash
cd docs
npm install
npm run start
```

O site ficará disponível em http://localhost:3000

### Build

Para gerar um build de produção:

```bash
npm run build
npm run serve  # Test the build locally
```

<a id="deployment"></a>

### Deploy

A documentação é publicada automaticamente quando mudanças são mergeadas na master.

<a id="creating-visualization-plugins"></a>

## Criando plugins de visualização

Plugins de visualização permitem adicionar tipos de gráfico customizados ao Superset. Eles são construídos como pacotes npm que se integram ao frontend do Superset.

<a id="prerequisites"></a>

### Pré-requisitos

- Node.js 18+
- npm ou yarn
- Um ambiente local de desenvolvimento do Superset

<a id="creating-a-simple-hello-world-viz-plugin"></a>

### Criando um plugin de visualização "Hello World" simples

1. **Instale o gerador Yeoman do Superset**:

```bash
npm install -g @superset-ui/generator-superset
```

2. **Crie um novo plugin**:

```bash
mkdir superset-plugin-chart-hello-world
cd superset-plugin-chart-hello-world
yo @superset-ui/superset
```

3. **Siga as perguntas**:

- Nome do pacote: `superset-plugin-chart-hello-world`
- Tipo de gráfico: escolha o tipo preferido
- Incluir storybook: Sim (recomendado para desenvolvimento)

4. **Desenvolva seu plugin**:
   O gerador cria uma estrutura completa de plugin com TypeScript, componentes React e configuração de build.

5. **Teste o plugin localmente**:

```bash
npm run dev
```

6. **Vincule ao seu Superset local**:

```bash
npm link
# In your Superset frontend directory:
npm link superset-plugin-chart-hello-world
```

7. **Importe e registre no Superset**:
   Edite `superset-frontend/src/visualizations/presets/MainPreset.ts` para incluir seu plugin.

<a id="sharing-colors-in-composed-charts"></a>

### Compartilhando cores em gráficos compostos

`ChartProps.colorScale` aceita um `CategoricalColorScale` opcional. Uma visualização
pai pode passar a mesma escala para as transformações dos gráficos filhos, de modo que as categorias
usem cores consistentes em toda a composição. Crie uma escala nova para cada transformação
do pai usando o esquema de cores selecionado. Plugins filhos devem usar explicitamente
a escala fornecida, recorrendo à própria escala quando ela não vier.

O Cartodiagram usa esse contrato com gráficos de pizza para coordenar as cores das categorias
entre os pontos do mapa no Explore.

<a id="testing"></a>

## Testes

<a id="python-testing"></a>

### Testes em Python

Rode os testes Python com pytest:

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit_tests/test_specific.py

# Run with coverage
pytest --cov=superset

# Run only unit tests
pytest tests/unit_tests

# Run only integration tests
pytest tests/integration_tests
```

<a id="testing-with-local-presto-connections"></a>

#### Testando com conexões Presto locais

Para testar contra o Presto:

```bash
# Start Presto locally using Docker
docker run -p 8080:8080 \
  --name presto \
  -d prestodb/presto

# Configure in superset_config.py
SQLALCHEMY_DATABASE_URI = 'presto://localhost:8080/hive/default'
```

<a id="frontend-testing"></a>

### Testes de frontend

Rode os testes de frontend com Jest:

```bash
cd superset-frontend

# Run all tests
npm run test

# Run with coverage
npm run test -- --coverage

# Run in watch mode
npm run test -- --watch

# Run specific test file
npm run test -- MyComponent.test.tsx

# Cap the worker pool (default is 80% of cores) on a shared or busy machine
JEST_MAX_WORKERS=2 npm run test -- MyComponent.test.tsx
```

<a id="e2e-integration-testing"></a>

### Testes de integração E2E

Usamos o Playwright para testes ponta a ponta.

#### Playwright

```bash
# Navigate to frontend directory
cd superset-frontend

# Run all Playwright tests
npm run playwright:test
# or: npx playwright test

# Run with interactive UI for debugging
npm run playwright:ui
# or: npx playwright test --ui

# Run in headed mode (see browser)
npm run playwright:headed
# or: npx playwright test --headed

# Run specific test file
npx playwright test tests/auth/login.spec.ts

# Run with debug mode (step through tests)
npm run playwright:debug tests/auth/login.spec.ts
# or: npx playwright test --debug tests/auth/login.spec.ts

# Generate test report
npm run playwright:report
```

<a id="testing-microsoft-teams-notifications"></a>

### Testando notificações do Microsoft Teams

Para a configuração em produção, veja o [guia de configuração do Microsoft Teams](../admin-docs/configuration/alerts-reports.md#microsoft-teams-configuration).

Os testes de backend em `tests/unit_tests/integrations/teams/` exercitam o SDK real
com transportes HTTP falsos. Instale o extra `teams` para rodar os testes de autenticação e
transporte em vez de pulá-los. Os testes de contrato de notificação em
`tests/unit_tests/reports/notifications/teams_tests.py` rodam sem o SDK.

O teste de regressão no navegador em `playwright/tests/reports/teams-alerts.spec.ts` exige
uma instância do Superset rodando, um usuário admin de teste, Reports e Teams habilitados, ao menos
um destino configurado e um banco de teste selecionável. Uma integração não configurada
pula esse teste opcional. Use uma implantação de teste isolada,
com UUIDs fictícios e um segredo falso; nenhum app ou instalação da Microsoft é
necessário para esse teste. Ele simula a disponibilidade dos destinos, cria apenas alertas
inativos, bloqueia requisições de execução, verifica as chaves de destinatário salvas e exclui o
agendamento ao final. Ele nunca clica em **Trigger now**. Rode-o a partir de
`superset-frontend`:

```bash
npx playwright test playwright/tests/reports/teams-alerts.spec.ts --project=chromium
```

<a id="debugging-server-app"></a>

### Depurando a aplicação do servidor

Para depurar o backend Flask:

<a id="using-pycharmintellij"></a>

#### Usando PyCharm/IntelliJ

1. Crie uma nova configuração Python
2. Defina o caminho do script como `superset/app.py`
3. Defina as variáveis de ambiente:
   - `FLASK_ENV=development`
   - `SUPERSET_CONFIG_PATH=/path/to/superset_config.py`
4. Defina breakpoints e rode em modo debug

<a id="using-vs-code"></a>

#### Usando VS Code

1. Adicione ao `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: Flask",
      "type": "python",
      "request": "launch",
      "module": "flask",
      "env": {
        "FLASK_APP": "superset/app.py",
        "FLASK_ENV": "development"
      },
      "args": ["run", "--no-debugger", "--no-reload"],
      "jinja": true
    }
  ]
}
```

2. Defina breakpoints e pressione F5 para depurar

<a id="debugging-server-app-in-kubernetes-environment"></a>

### Depurando a aplicação do servidor em Kubernetes

Para depurar o Flask rodando em um POD dentro de um cluster Kubernetes, garanta que o pod rode como root e tenha a capability `SYS_PTRACE`. Essas configurações não devem ser usadas em produção.

```yaml
securityContext:
  capabilities:
    add: ['SYS_PTRACE']
```

Veja [definir capabilities para um contêiner](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-capabilities-for-a-container) para mais detalhes.

Com o pod rodando como root e com a capability `SYS_PTRACE`, será possível depurar a app Flask.

Você pode seguir as mesmas instruções do `docker compose`. Entre no pod e instale a biblioteca e os pacotes necessários: gdb, netstat e debugpy.

Em ambientes Kubernetes, os nós muitas vezes não são acessíveis de fora do cluster, então o VSCode não conseguirá se conectar remotamente à porta 5678 de um nó. Para isso, crie um túnel que encaminhe a porta 5678 para sua máquina local.

```bash
kubectl port-forward  pod/superset-<some random id> 5678:5678
```

Agora você pode iniciar o depurador do VSCode com a mesma configuração acima. O VSCode se conectará a 127.0.0.1:5678, que o kubectl encaminha para o POD remoto.

### Storybook

Veja a [documentação do Storybook](../testing/storybook.md) para rodar o Storybook localmente e adicionar novas stories.

<a id="contributing-translations"></a>

## Contribuindo com traduções

O Superset usa o Flask-Babel para internacionalização.

<a id="enabling-language-selection"></a>

### Habilitando a seleção de idioma

Edite o `superset_config.py`:

```python
LANGUAGES = {
    'en': {'flag': 'us', 'name': 'English'},
    'fr': {'flag': 'fr', 'name': 'French'},
    'zh': {'flag': 'cn', 'name': 'Chinese'},
}
```

<a id="creating-a-new-language-dictionary"></a>

### Criando um novo dicionário de idioma

```bash
# Initialize a new language
pybabel init -i superset/translations/messages.pot -d superset/translations -l de
```

<a id="extracting-new-strings-for-translation"></a>

### Extraindo novas strings para tradução

```bash
# Extract backend and frontend strings into messages.pot, then update every
# language catalog from it
./scripts/translations/babel_update.sh
```

Rode o script em vez de chamar `pybabel extract` diretamente. Ele passa as palavras-chave
que o frontend usa (`t`, `tn`, `tct`), extrai os comentários `i18n:` para tradutores
e aplica os marcadores de do-not-translate. Um `pybabel extract`
puro não faz nada disso. A verificação de divergência do template no CI
(`scripts/translations/check_pot_drift.py`) falha quando as strings do template
diferem do que a extração do script encontra.

<a id="keeping-a-sentence-in-one-string"></a>

### Mantendo uma frase em uma única string

Mantenha cada frase em uma única chamada `t()`. Uma frase quebrada em várias chamadas
em volta de um link tem ordem de palavras fixa, e os tradutores não conseguem escrever
uma frase gramaticalmente correta no idioma deles.

Para um link dentro de um texto de ajuda ou tooltip, uma forma de manter a frase inteira
é um link markdown com um placeholder nomeado para a URL, renderizado com o
`SafeMarkdown` de `@superset-ui/core/components`. A ajuda de "Datetime format"
do editor de datasets funciona assim:

```tsx
<SafeMarkdown
  // i18n: translate the whole sentence, including the link text; keep the
  // [text](%(…)s) link syntax and the placeholder unchanged
  source={t('Read the [ISO 8601](%(iso_url)s) article.', {
    iso_url: 'https://en.wikipedia.org/wiki/ISO_8601',
  })}
/>
```

A URL fica fora da string traduzida. O `SafeMarkdown` bloqueia
links `javascript:`, sanitiza ou escapa HTML e renderiza crases como código.
Verifique os limites antes de usá-lo:

- Ele envolve o texto em um parágrafo, então não cabe dentro de um rótulo inline
  nem de um botão.
- Não renderiza nada até que as bibliotecas de markdown carreguem.
- Seus links abrem na mesma aba. Um link markdown não tem atributo `target`,
  e o sanitizador remove um escrito em HTML.

<a id="adding-context-for-translators"></a>

### Adicionando contexto para tradutores

Uma string traduzível chega ao catálogo sem o código ao redor, então um termo
que é inequívoco no contexto pode ser traduzido errado isoladamente. Exemplos já
publicados incluem `Slug` traduzido como o animal (lesma), `Host` como anfitrião e `Backend`
como driver.

Para anexar contexto, coloque um comentário marcado com `i18n:` na linha imediatamente acima da
chamada:

```python
# i18n: the short identifier in a dashboard's URL, not the animal
"slug": _("Slug"),
```

```tsx
// i18n: the kind of system behind a connection: a database engine
// (PostgreSQL, MySQL) or a semantic layer; not a server tier or a driver
Header: t('Backend'),
```

O `babel_update.sh` extrai esses comentários com `--add-comments=i18n:`, então eles chegam à
entrada no `messages.pot` como `#. i18n: ...` e o `pybabel update` os propaga
para todos os catálogos de idioma, do mesmo jeito que o marcador do-not-translate descrito
abaixo:

```
#. i18n: the short identifier in a dashboard's URL, not the animal
msgid "Slug"
msgstr ""
```

A posição do comentário decide se ele é extraído:

- Uma linha em branco entre o comentário e a chamada descarta o comentário.
- Um comentário dentro dos parênteses da chamada é descartado.
- Em Python, o comentário é descartado quando a string começa na linha seguinte a
  `_(` e depois da string vem apenas um comentário, como `# noqa: E501`, ou nada.
  Coloque a string na mesma linha de `_(`, ou siga-a com uma vírgula.
  Uma chamada `t(` quebrada em linhas no TypeScript mantém o comentário.
- Quando há duas chamadas na mesma linha, só a primeira recebe o comentário. Coloque
  cada chamada em sua própria linha.
- Toda linha de comentário entre a linha `i18n:` e a chamada é publicada junto com
  a nota. Coloque diretivas de lint e outros comentários acima da linha `i18n:`.

Um comentário descartado não gera erro, e a verificação de divergência não o enxerga. Depois do
`babel_update.sh`, confirme que a nota está na entrada, por exemplo com
`grep -B3 'msgid "Slug"' superset/translations/messages.pot`.

Escreva o comentário para alguém que não vê o código: diga a que o termo se refere
e onde uma tradução poderia plausivelmente errar. Uma nota apenas orienta a
tradução; para manter uma string sem tradução, adicione-a ao registro
do-not-translate descrito abaixo.

Para termos que valem para um idioma inteiro, veja o
[Guia de tradução](./translation-guide.md).

O `scripts/translations/backfill_po.py` também envia o comentário ao modelo como uma
nota do desenvolvedor. Em uma execução real, a nota não mudou a escolha do modelo quando
todas as traduções de referência usavam outro sentido, então revise as traduções automáticas
de strings com nota. Depois de alterar um comentário, rode de novo o `babel_update.sh`: a
verificação de divergência do template no CI falha quando o comentário `i18n:` de uma string no código
não corresponde mais ao `messages.pot`.

Contexto por string desambigua uma entrada. Ele não garante consistência
entre entradas — um termo usado para dois conceitos ao longo de um catálogo é um
problema do catálogo inteiro e exige uma decisão de terminologia por idioma.

<a id="updating-language-files"></a>

### Atualizando os arquivos de idioma

O `babel_update.sh` atualiza todos os catálogos de idioma a partir do `messages.pot`. Não
rode `pybabel update` sozinho: o babel adiciona a flag `python-format` a rótulos
como `% calculation`, e o `msgfmt` então rejeita suas traduções. O
script remove essa flag depois da atualização.

<a id="applying-translations"></a>

### Aplicando as traduções

```bash
# Frontend
cd superset-frontend
npm run build-translation

# Backend
pybabel compile --use-fuzzy -d superset/translations
```

O `--use-fuzzy` inclui entradas `#, fuzzy` nos arquivos `.mo` compilados. O Superset
serve traduções fuzzy de propósito: o build do frontend (`npm run
build-translation`, via `scripts/po2json.js`) já as inclui,
o `flask fab babel-compile` (usado pelas imagens de release)
compila com `-f`, e o `Dockerfile` de produção também compila com `--use-fuzzy`.
Isso mantém traduções geradas por máquina (e outros rascunhos) visíveis
na interface, em vez de voltar ao inglês enquanto aguardam revisão.

<a id="backfilling-missing-translations-with-ai"></a>

### Preenchendo traduções faltantes com IA

Para idiomas com muitas strings sem tradução, o repositório inclui um script que
usa o Claude para gerar rascunhos de tradução para as entradas faltantes. Todas as
strings geradas por IA são marcadas como `#, fuzzy` e recebem um comentário de
atribuição, para que os revisores humanos saibam que precisam ser verificadas.

Observe que `#, fuzzy` marca uma tradução como _precisando de revisão_, não como _retida_:
tanto o build de frontend quanto o de backend servem entradas fuzzy (veja [Aplicando
as traduções](#aplicando-as-traduções) acima), então uma string gerada por IA aparece
na interface assim que é construída e publicada. Os revisores devem verificar cada
entrada e remover a flag `#, fuzzy` para promovê-la a tradução confirmada.

O script nunca mexe em entradas que precisam ficar literais — nomes de ícones, valores
de enum, palavras-chave SQL, nomes de campos de API e placeholders de exemplo. Elas estão
registradas em `superset/translations/do-not-translate.txt`;
o `scripts/translations/apply_do_not_translate.py` as marca no `messages.pot`
com um comentário extraído `#. do-not-translate` (rodado automaticamente
pelo `babel_update.sh`), que o `pybabel update` então propaga para todos os
catálogos. Para marcar uma nova string como do-not-translate, adicione seu msgid ao registro.
O preenchimento também respeita esse marcador e qualquer comentário legado de tradutor
do tipo do-not-translate (ex.: o `# Не переводить` do catálogo `ru`), deixando essas entradas
sem tradução para que recaiam no token de origem.

<a id="prerequisites"></a>

#### Pré-requisitos

```bash
pip install -r superset/translations/requirements.txt
```

O Claude Code precisa estar instalado e autenticado (`claude --version` deve
funcionar). O script chama `claude -p` internamente — não é preciso uma chave de API separada.

<a id="step-1--build-the-translation-index"></a>

#### Passo 1 — Construir o índice de traduções

O índice reúne todas as strings já traduzidas em todos os idiomas e
serve de contexto entre idiomas para a IA. Reconstrua-o sempre que os arquivos `.po`
mudarem significativamente:

```bash
python scripts/translations/build_translation_index.py
# Writes: superset/translations/translation_index.json
```

<a id="step-2--preview-with-a-dry-run"></a>

#### Passo 2 — Pré-visualizar com um dry run

Veja o que seria traduzido sem gravar nada:

```bash
python scripts/translations/backfill_po.py --lang fr --limit 20 --dry-run
```

A saída mostra cada string, sua tradução e uma tag de contexto:

- Sem tag — 3+ idiomas de referência disponíveis (alta confiança)
- `[ctx:N]` — apenas N outros idiomas têm essa string (confiança menor)
- `[ctx:0]` — nenhum outro idioma tem essa string ainda; só o inglês foi usado

<a id="step-3--run-the-backfill"></a>

#### Passo 3 — Rodar o preenchimento

```bash
python scripts/translations/backfill_po.py --lang fr
```

Opções:

| Flag              | Padrão    | Descrição                                                              |
| ----------------- | --------- | ---------------------------------------------------------------------- |
| `--lang LANG`     | obrigatório | Código ISO do idioma (`fr`, `de`, `ja`, …)                           |
| `--batch-size N`  | 50        | Strings por requisição ao Claude                                       |
| `--limit N`       | ilimitado | Para depois de N entradas                                              |
| `--min-context N` | 0         | Pula entradas com menos de N traduções de referência                   |
| `--model MODEL`   | `sonnet`  | ID do modelo Claude, ou um alias como `sonnet` para o mais recente     |
| `--dry-run`       | desligado | Imprime sem gravar                                                     |
| `--no-fuzzy`      | desligado | Não marca as entradas como fuzzy                                       |

Um alias de modelo é resolvido para o ID concreto uma vez por execução, e é esse ID
que aparece no comentário `# Machine-translated via backfill_po.py (…)` de cada entrada.
Depois de gravar, o script reserializa o catálogo com o Babel no
mesmo formato que o `babel_update.sh` produz, então o diff contém apenas as novas
traduções.

Use `--min-context 2` para pular strings com menos de 2 traduções de referência
em outros idiomas. Essas strings têm mais chance de ser ambíguas
(rótulos curtos, fragmentos de UI), em que o significado correto não pode ser inferido
sem contexto adicional.

<a id="step-4--review-and-commit"></a>

#### Passo 4 — Revisar e commitar

Abra o `.po` de destino e procure por `fuzzy`. Para cada entrada gerada:

1. Verifique se a tradução está correta para o contexto da interface.
2. Remova o comentário `# Machine-translated via backfill_po.py` e a linha da
   flag `#, fuzzy` quando estiver satisfeito.
3. Se a tradução estiver errada, corrija o `msgstr` antes de remover a flag.
4. Faça commit do arquivo `.po` — **não** faça commit do `translation_index.json` (ele está
   no gitignore e é regenerado localmente).

<a id="running-via-npm"></a>

#### Rodando via npm

A partir de `superset-frontend/`:

```bash
# Rebuild index
npm run translations:build-index

# Backfill (pass arguments after --)
npm run translations:backfill -- --lang fr --dry-run
```

Para preencher vários idiomas de uma vez, oito em paralelo, use
o `scripts/translations/backfill_all.sh` (todos os catálogos exceto `en` quando nenhum
idioma é informado):

```bash
scripts/translations/backfill_all.sh fr de ja
```

Ele também pode rodar pelo [Apache LLMAO](https://llm.apache.org), o gateway de modelos
da ASF, com uma chave pessoal do LLMAO em `LLMAO_KEY`:

```bash
LLMAO_KEY=... scripts/translations/backfill_all.sh --provider llmao fr
```

O LLMAO usa `gemma4-26b` por padrão, em lotes de 20 para ficar abaixo do
limite de 8.192 tokens de saída do gateway. Com `LLMAO_KEY` definida, uma execução padrão com
o Claude também recorre ao LLMAO quando o Claude não está acessível, e tenta
lá novamente qualquer idioma em que o Claude deixou entradas com falha. Passe `--no-fallback` para
desligar isso.

<a id="scheduled-backfill-in-ci"></a>

#### Preenchimento agendado no CI

O workflow `Backfill Translations`
(`.github/workflows/backfill-translations.yml`) roda o preenchimento em todos os
catálogos toda terça-feira, o dia seguinte à sincronização semanal dos catálogos, e abre um PR
com o resultado. Ele pula a execução enquanto um PR de preenchimento anterior estiver aberto,
então revise-o e faça merge (ou feche) para liberar a execução da semana seguinte. Ele
traduz com o Claude pelo segredo `ANTHROPIC_API_KEY` e recorre ao
Apache LLMAO (segredo `LLMAO_KEY`) do mesmo jeito que o `backfill_all.sh`. Também
pode ser iniciado manualmente pela aba Actions, opcionalmente limitado a
idiomas específicos, ou com outro provedor ou modelo.

## Linting

### Python

Usamos o Ruff para lint e formatação de Python:

```bash
# Auto-format using ruff
ruff format .

# Lint check with ruff
ruff check .

# Lint fix with ruff
ruff check --fix .
```

Os hooks de pre-commit rodam automaticamente no `git commit`, se instalados.

### TypeScript / JavaScript

Usamos uma abordagem híbrida de lint que combina o OXC (Oxidation Compiler) para regras padrão e um verificador customizado baseado em AST para padrões específicos do Superset.

<a id="quick-commands"></a>

#### Comandos rápidos

```bash
cd superset-frontend

# Run both OXC and custom rules
npm run lint:full

# Run OXC linter only (faster for most checks)
npm run lint

# Fix auto-fixable issues with OXC
npm run lint-fix

# Run custom rules checker only
npm run check:custom-rules

# Run tsc (typescript) checks
npm run type

# Format with Oxfmt
npm run format
```

<a id="architecture"></a>

#### Arquitetura

O sistema de lint tem dois componentes:

1. **Linter OXC** (`oxlint`) — linter em Rust, 50 a 100 vezes mais rápido que o ESLint
   - Trata todas as regras padrão de JavaScript/TypeScript
   - Configurado via `oxlint.json`
   - Roda com `npm run lint` ou `npm run lint-fix`

2. **Verificador de regras customizadas** — verificador em Node.js baseado em AST para padrões específicos do Superset
   - Proíbe cores literais (use as cores do tema)
   - Impede o uso de FontAwesome (use os Icons de @superset-ui/core)
   - Valida o uso de templates de i18n (sem variáveis de template)
   - Roda com `npm run check:custom-rules`

<a id="why-this-approach"></a>

#### Por que essa abordagem?

- **Lint 50 a 100 vezes mais rápido** que o ESLint nas regras padrão, via OXC
- **Compatível com a Apache** — sem binários customizados, amigável à ASF
- **Fácil de manter** — regras customizadas em JavaScript, não em Rust
- **Flexível** — pode evoluir à medida que o OXC ganhar suporte a plugins

<a id="troubleshooting"></a>

#### Solução de problemas

**Erro "Plugin 'basic-custom-plugin' not found"**

Garanta que está usando a configuração explícita:

```bash
npx oxlint --config oxlint.json
```

**Regras customizadas não rodam**

Verifique se as dependências de parsing de AST estão instaladas:

```bash
npm ls @babel/parser @babel/traverse glob
```

<a id="adding-new-custom-rules"></a>

#### Adicionando novas regras customizadas

1. Edite `scripts/check-custom-rules.js`
2. Adicione uma nova função de verificação seguindo o padrão de visitor de AST
3. Chame a função em `processFile()`
4. Teste com `npm run check:custom-rules`

<a id="github-ephemeral-environments"></a>

## Ambientes efêmeros no GitHub

Para cada PR, um ambiente efêmero é implantado automaticamente para testes.

Padrão de acesso: `https://pr-{PR_NUMBER}.superset.apache.org`

Características:

- Implantado automaticamente na criação/atualização do PR
- Inclui dados de exemplo
- Destruído quando o PR é fechado
- Útil para revisão de UI/UX

<a id="tips-and-tricks"></a>

## Dicas e truques

<a id="using-docker-for-development"></a>

### Usando Docker no desenvolvimento

```bash
# Rebuild specific service
docker compose build superset

# View logs
docker compose logs -f superset

# Execute commands in container
docker compose exec superset bash

# Reset database
docker compose down -v
docker compose up
```

### Hot reloading

**Frontend**: o Webpack dev server oferece hot module replacement automaticamente.

**Backend**: use o modo debug do Flask:

```bash
FLASK_ENV=development superset run -p 8088 --with-threads --reload
```

<a id="performance-profiling"></a>

### Profiling de desempenho

Para profiling de Python:

```python
# In superset_config.py
PROFILING = True
```

Para profiling de React:

- Use o Profiler do React DevTools
- Habilite performance marks no Chrome DevTools

<a id="database-migrations"></a>

### Migrações de banco

```bash
# Create a new migration
superset db migrate -m "Description of changes"

# Apply migrations
superset db upgrade

# Downgrade
superset db downgrade
```

<a id="useful-aliases"></a>

### Aliases úteis

Adicione ao perfil do seu shell:

```bash
alias sdev='FLASK_ENV=development superset run -p 8088 --with-threads --reload'
alias stest='pytest tests/unit_tests'
alias slint='pre-commit run --all-files'
alias sfront='cd superset-frontend && npm run dev-server'
```

<a id="common-issues-and-solutions"></a>

## Problemas comuns e soluções

<a id="nodenpm-issues"></a>

### Problemas com Node/npm

```bash
# Clear npm cache
npm cache clean --force

# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

<a id="python-environment-issues"></a>

### Problemas com o ambiente Python

```bash
# Recreate virtual environment
deactivate
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements/development.txt
pip install -e .
```

<a id="database-issues"></a>

### Problemas com o banco

```bash
# Reset local database
superset db downgrade -r base
superset db upgrade
superset init
```

<a id="port-already-in-use"></a>

### Porta já em uso

```bash
# Find process using port
lsof -i :8088
# Kill process
kill -9 [PID]
```

<a id="reporting-security-vulnerabilities"></a>

## Reportando vulnerabilidades de segurança

Reporte vulnerabilidades de segurança para **private@superset.apache.org**.

Caso um membro da comunidade descubra uma falha de segurança no Superset, é importante seguir as [Diretrizes de Segurança da Apache](https://www.apache.org/security/committers.html) e liberar uma correção o mais rápido possível, antes da divulgação pública. Reportar vulnerabilidades pelo canal comum de Issues do GitHub não é o ideal, pois expõe a falha antes que uma correção possa ser aplicada.

<a id="sql-lab-async-configuration"></a>

## Configuração assíncrona do SQL Lab

É possível configurar um banco local para operar em modo `async`, para trabalhar em funcionalidades relacionadas a `async`.

Para isso, você precisa:

- Adicionar mais uma entrada de banco de dados. Recomendamos copiar a string de conexão do banco chamado `main` e então habilitar o `SQL Lab` e as funcionalidades que quiser usar. Não esqueça de marcar a caixa `Async`
- Configurar um results backend. Eis um exemplo local com `FileSystemCache`, não recomendado para produção, mas perfeito para testes (armazena o cache em `/tmp`)

  ```python
  from flask_caching.backends.filesystemcache import FileSystemCache
  RESULTS_BACKEND = FileSystemCache('/tmp/sqllab')
  ```

- Iniciar um worker Celery

  ```bash
  celery --app=superset.tasks.celery_app:app worker -O fair
  ```

Observe que:

- para mudanças que afetam a lógica do worker, é preciso reiniciar o processo `celery worker` para que elas tenham efeito.
- a fila de mensagens usada é um banco `sqlite`, com o broker experimental do `SQLAlchemy`. Serve para testes, mas não é recomendado em produção
- em alguns casos, você pode querer criar um contexto mais alinhado ao seu ambiente de produção, usando broker e results backend semelhantes

<a id="async-chart-queries"></a>

## Consultas assíncronas de gráficos

É possível configurar as consultas de gráficos para operar em modo `async`. Isso é especialmente útil para dashboards com muitos gráficos, que de outra forma podem ser afetados pelos limites de conexão do navegador. Para habilitar consultas assíncronas em dashboards e no Explore, são necessárias as seguintes dependências:

- Redis 5.0+ (a funcionalidade usa [Redis Streams](https://redis.io/topics/streams-intro))
- Backends de cache habilitados via as configurações `CACHE_CONFIG` e `DATA_CACHE_CONFIG`
- Workers Celery configurados e rodando para processar as tarefas assíncronas

<a id="need-help"></a>

## Precisa de ajuda?

- Consulte o [FAQ](https://superset.apache.org/docs/frequently-asked-questions)
- Pergunte no [Slack](https://apache-superset.slack.com)
- Pesquise as [Issues do GitHub](https://github.com/apache/superset/issues)
- Publique no [GitHub Discussions](https://github.com/apache/superset/discussions)
