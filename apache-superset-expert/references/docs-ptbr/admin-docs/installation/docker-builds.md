<a id="docker-builds-images-and-tags"></a>

# Builds, imagens e tags Docker

A comunidade do Apache Superset usa Docker extensivamente para desenvolvimento, release
e implantação em produção do Superset. Esta página detalha nossas builds Docker e os esquemas
de nomes de tags, para ajudar os usuários a se orientar entre as opções.

As imagens são construídas — e algumas são publicadas no [repositório do Superset no Docker Hub](https://hub.docker.com/r/apache/superset) — usando GitHub Actions.
Conjuntos diferentes de imagens são construídos e/ou publicados em momentos diferentes:

- **Releases publicadas** (`release`): publicadas pelo workflow de release após a
  aprovação do release manager, usando tags como `7.0.0` e a tag `latest`.
- **Validação de pull requests** (`pull_request`): pull requests constroem os presets
  `superset`, `dev` e `lean` para validar o Dockerfile. Essas
  imagens de validação são carregadas no runner de CI e não são publicadas.
- **Ambientes Showtime de pull requests**: ambientes efêmeros disparados por mantenedores
  publicam imagens com tags como `pr-5252-a1b2c3d-ci`.
- **Merges no branch `master`** (`push`): publicadas com tags de SHA endereçáveis
  por commit e a família de tags `master`.
- **Merges em branches de release** (`push`): construídas localmente só para validação.
  As imagens oficiais de release são publicadas pelo release manager depois que a votação
  da release termina e a release é aprovada.

<a id="build-presets"></a>

## Presets de build

Temos um conjunto de "presets" de build, cada um representando uma combinação de
parâmetros da build, na maioria apontando para uma camada-alvo diferente
e/ou uma imagem base diferente.

Estes são os presets publicados no Docker Hub:

- `superset`: a imagem Docker padrão, com frontend e backend. Tags
  sem sufixo de build_preset são builds `superset` (ex.: `latest`, `7.0.0`, `master`, ...).
  Ela traz os drivers mais comuns de metadados/análise (`psycopg2-binary` para PostgreSQL e
  `mysqlclient` para MySQL), as dependências do MCP server e um Chromium headless (via
  Playwright) para Alertas e Relatórios e geração de thumbnails, então funciona de imediato.
  Você ainda precisa adicionar os drivers necessários para conectar aos seus bancos
  analíticos específicos.
- `lean`: uma imagem mínima, com frontend e backend, mas **sem drivers de banco**
  — publicada com tags `-lean` (ex.: `latest-lean`, `7.0.0-lean`, `master-lean`).
  Isso vale para os bancos analíticos **E para o banco de metadados**, então você precisa
  adicionar `mysqlclient` ou `psycopg2-binary`, conforme o banco de metadados
  escolhido, mais os drivers necessários para os seus bancos analíticos. Use quando
  quiser a menor imagem possível e controle total sobre o que é instalado.
- `dev`: para desenvolvimento, com utilitários de desenvolvimento e acesso root. Inclui
  alguns drivers de banco comuns, como `mysqlclient`, `psycopg2-binary` e
  outros usados em desenvolvimento/CI. As imagens `-dev` publicadas não incluem navegador
  headless; para adicionar o Chromium, construa o alvo `dev` com `--build-arg INCLUDE_CHROMIUM=true`.
- `py311` e `py312`: semelhantes à lean, mas com outra versão do Python.

As tags de release seguem esse padrão de nomes `superset`/`lean` a partir da 7.0.0. Em releases anteriores
(6.1.0 e antes), a tag simples (ex.: `6.1.0`) é a imagem mínima; onde existe uma tag `-lean`
para uma dessas releases, ela é a mesma imagem mínima.

Imagens `websocket` e `dockerize` independentes não são publicadas. O servidor WebSocket
de tempo real vem nas imagens `superset`, `lean` e `dev` e pode
ser iniciado com `/app/docker/entrypoints/run-websocket.sh`. Os init containers do Helm
usam a imagem principal do Superset para checar dependências.

Os alvos Docker `ci` e `showtime` compartilham um entrypoint que roda a inicialização
do contêiner antes de iniciar o servidor e para se a inicialização terminar com
status diferente de zero. Nenhum dos dois faz parte da matriz de presets publicada acima: as imagens `ci`
ficam no runner de CI, enquanto as imagens `showtime` são publicadas pelo Showtime
com as tags `pr-<PR>-<sha>-ci` descritas abaixo.
`SERVER_THREADS_AMOUNT` tem padrão `8` quando não definido ou vazio, e um
valor explícito é preservado. O servidor então substitui o processo do entrypoint, para
receber os sinais diretamente e para que seu status de saída vire o status do contêiner.

<a id="key-tags-examples"></a>

## Exemplos das principais tags

- `latest`: a build da release oficial mais recente, "com pilhas incluídas" (drivers comuns, MCP e
  navegador headless).
- `latest-lean`: a variante mínima da build da release oficial mais recente, sem drivers
  de banco.
- `latest-dev`: a imagem `-dev` da build da release oficial mais recente, com utilitários de
  desenvolvimento e acesso root (sem navegador headless).
- `master`: a build mais recente do branch `master`, implicitamente com o preset `superset` (padrão)
- `master-lean`: semelhante a `master`, mas na variante mínima, sem drivers de banco.
- `master-dev`: a imagem `-dev` construída a partir do branch `master`, com utilitários de desenvolvimento
  e acesso root (sem navegador headless).
- `pr-5252-a1b2c3d-ci`: uma imagem Showtime para um commit específico de um pull request.
- `30948dc401b40982cb7c0dbf6ebbe443b2748c1b-dev`: uma build para
  esse SHA específico, que pode vir de um merge no `master` ou de uma build oficial de release.

Para entender ou modificar a matriz de builds e as convenções de tags,
veja o subcomando [supersetbot docker](https://github.com/apache-superset/supersetbot)
e a GitHub Action [docker.yml](https://github.com/apache/superset/blob/master/.github/workflows/docker.yml).

<a id="building-your-own-production-docker-image"></a>

## Construindo sua própria imagem Docker de produção

A imagem padrão `apache/superset` já traz os drivers comuns de metadados/análise
(`psycopg2-binary`, `mysqlclient`), as dependências do MCP server e um Chromium headless; então,
em muitas implantações, nenhuma imagem customizada é necessária. Você ainda vai querer construir sua própria imagem quando
precisar de drivers adicionais de bancos analíticos, ou quando preferir partir da imagem mínima
`-lean` e instalar só o necessário.

Aqui está um Dockerfile de exemplo que faz isso. Siga os comentários para customizá-lo para
a versão do Superset e os drivers de banco desejados.

Você construiria a imagem com `docker build -t mysuperset:latest .` ou `docker build -t ourcompanysuperset:7.0.0 .`

```Dockerfile
# Start from the minimal lean image (no drivers) and add exactly what you need.
# Replace this with the release tag you deploy.
FROM apache/superset:7.0.0-lean

USER root

# Set environment variable for Playwright
ENV PLAYWRIGHT_BROWSERS_PATH=/usr/local/share/playwright-browsers

# Playwright's bundled Node needs libatomic before it can install browser dependencies.
RUN /app/docker/apt-install.sh libatomic1

# Install packages using uv into the virtual environment
RUN . /app/.venv/bin/activate && \
    uv pip install \
    # install psycopg2 for using PostgreSQL metadata store - could be a MySQL package if using that backend:
    psycopg2-binary \
    # add the driver(s) for your data warehouse(s), in this example we're showing for Microsoft SQL Server:
    pymssql \
    # package needed for using single-sign on authentication:
    Authlib \
    # Playwright with Chromium takes the screenshots for Alerts & Reports and thumbnails.
    # It is required as of 7.0.0, which removed Selenium support.
    playwright \
    && playwright install-deps \
    && PLAYWRIGHT_BROWSERS_PATH=/usr/local/share/playwright-browsers playwright install chromium

# Switch back to the superset user
USER superset

CMD ["/app/docker/entrypoints/run-server.sh"]
```

<a id="adding-translations-to-a-custom-image"></a>

### Adicionando traduções a uma imagem customizada

O padrão acima — um Dockerfile pequeno que só estende `FROM apache/superset:...` — não consegue adicionar
traduções depois. Quando uma tag oficial é publicada, suas camadas de frontend e backend
já tiveram os arquivos de tradução não ingleses removidos, a menos que `BUILD_TRANSLATIONS`
tenha sido definido na build (veja abaixo), e não sobra uma árvore de fontes `superset/translations` na
imagem final para compilar.

Para ter traduções na sua imagem (por exemplo, a interface em **português do Brasil**, `pt_BR`), você precisa construir a partir do código-fonte completo do Superset (um
clone ou fork deste repositório), em vez de estender uma tag publicada. A forma mais eficiente de fazer isso
é acrescentar suas customizações como mais um estágio no fim do próprio `Dockerfile` do repositório, para que
o Docker reutilize as camadas upstream em cache e reconstrua só o que o seu estágio adiciona:

```Dockerfile
# Append this to the end of the repo's Dockerfile
# Keep this tag in sync with the branch/tag of the repo you cloned, so the
# translation files built from source match the keys the runtime expects:
FROM apache/superset:7.0.0 AS my-custom-image
USER root

# Pull the translation files out of the earlier build stages (frontend
# .json in `superset-node`, backend .mo in `python-translation-compiler`).
# Those stages' own cleanup only matches single-character extensions, so
# the source `.po` files can still be present here; strip them explicitly
# so this stage only keeps the compiled translations.
COPY --from=superset-node /app/superset/translations superset/translations
COPY --from=python-translation-compiler /app/translations_mo superset/translations
RUN find superset/translations -name '*.po' -delete

USER superset
```

Depois, construa com:

```bash
docker build --target=my-custom-image --build-arg=BUILD_TRANSLATIONS=true -t mysuperset:7.0.0 .
```

Você pode combinar isso com o padrão de drivers/dependências acima, adicionando o seu próprio
passo `RUN uv pip install ...` antes de voltar para `USER superset`. Veja a
[issue #35959](https://github.com/apache/superset/issues/35959) com a discussão que deu origem a esse padrão
— crédito à comunidade por chegar a ele.

<a id="key-args-in-dockerfile"></a>

## Principais ARGs do Dockerfile

- `BUILD_TRANSLATIONS`: se as traduções não inglesas devem ser compiladas na imagem.
  Quando `true`, a build do frontend converte os arquivos `*.po` em JSON por locale e o
  backend roda `pybabel compile` para gerar arquivos `*.mo`; em qualquer caso, os arquivos-fonte `*.po`
  são removidos em seguida. Quando `false` (o padrão), esses passos de compilação
  são pulados e só o `en` vai na imagem. Isso só tem efeito ao construir a imagem a partir do código-fonte
  (`docker build` com o próprio `Dockerfile` deste repositório); não tem efeito em um Dockerfile
  downstream que só estende uma tag já publicada — veja
  "Adicionando traduções a uma imagem customizada" acima. O passo `pybabel compile`
  do backend ignora o código de saída, então um arquivo `.po` com erro de compilação não faz a build falhar;
  confira nos logs da build os avisos do `pybabel` se os textos de backend de um locale não aparecerem.
- `DEV_MODE`: se a build do frontend deve ser pulada; isso é usado pelo nosso ambiente de desenvolvimento com `docker-compose`,
  em que montamos o volume local e fazemos a build com `webpack` em modo `--watch`, ou seja, conforme você
  altera o código no sistema de arquivos local, o webpack, de dentro de uma imagem Docker usada para esse
  fim, reconstrói o frontend continuamente. Esse ARG faz a build inicial do
  `docker-compose` levar muito menos tempo e recursos
- `INCLUDE_CHROMIUM`: se o Chromium deve ser incluído na build do backend, para ser
  usado como navegador headless em cargas relacionadas a "Alertas e Relatórios" e geração de thumbnails
- `PY_VER`: especifica a imagem base do backend Python; não recomendamos alterar
  essa configuração se você não estiver trabalhando com compatibilidade para frente ou para trás

<a id="caching"></a>

## Cache

Para acelerar as builds, seguimos as boas práticas do Docker e usamos `apache/superset-cache`.

<a id="about-database-drivers"></a>

## Sobre drivers de banco

A imagem padrão `apache/superset` traz os drivers de que a maioria das implantações precisa para o
banco de metadados — `psycopg2-binary` (PostgreSQL) e `mysqlclient` (MySQL) —, mas não
tenta cobrir todos os bancos analíticos, já que manter suporte amplo a bancos seria
ao mesmo tempo difícil (dezenas de bancos, drivers Python e dependências do SO) e
ineficiente (builds mais longas, imagens maiores, menos acertos no cache de camadas, ...).

As imagens `-lean` vêm deliberadamente **sem** nenhum driver de banco. Para implantações
que querem a menor pegada possível, ou que precisam de drivers além dos incluídos por padrão,
recomendamos derivar da imagem `-lean` e adicionar exatamente o suporte a bancos de que você precisa.

<a id="on-supporting-different-platforms-namely-arm64-and-amd64"></a>

## Sobre o suporte a plataformas diferentes (arm64 E amd64)

As imagens de release publicadas e as builds de push no branch `master` são multiplataforma,
suportando `linux/arm64` e `linux/amd64`. Isso permite que construções de nível mais alto,
como `helm` e `docker compose`, apontem para essas imagens e sejam
efetivamente multiplataforma também.

As builds de validação de pull requests e de branches de release usam `linux/amd64` e carregam a
imagem no runner de CI. As imagens dos ambientes Showtime de pull requests também usam
`linux/amd64`.

<a id="working-with-apple-silicon"></a>

### Trabalhando com Apple Silicon

A geração atual de computadores da Apple usa CPUs ARM, e o Docker
rodando em Macs parece exigir `linux/arm64/v8` (pelo menos o M2 de um usuário estava
configurado assim). Definir a variável de ambiente
`DOCKER_DEFAULT_PLATFORM` como `linux/amd64` parece funcionar para
aproveitar e construir em cima das builds do Superset fornecidas aqui.

```bash
export DOCKER_DEFAULT_PLATFORM=linux/amd64
```

Presumivelmente, `linux/arm64/v8` seria mais otimizado para essa geração
de chips, porém menos compatível em todo o ecossistema ARM.
