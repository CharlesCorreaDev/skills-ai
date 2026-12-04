<a id="setting-up-a-development-environment"></a>

# Configurando um ambiente de desenvolvimento

A documentação desta seção é uma colcha de retalhos de conhecimento que reflete as
muitas formas de rodar o Superset (`docker compose`, apenas "docker", direto na máquina ("metal"), usando
um Makefile).

> **Nota:** hoje recomendamos e damos suporte mais ativo ao `docker compose` como forma principal
> de rodar o Superset em desenvolvimento — e de preservar sua sanidade. **A maioria das pessoas deve ficar
> nas primeiras seções ("Fork e clone", "docker compose" e "Instalando ferramentas de desenvolvimento")**.

<a id="fork-and-clone"></a>

## Fork e clone

Primeiro, [faça um fork do repositório no GitHub](https://help.github.com/articles/about-forks/)
e depois clone-o.

Alternativamente, você pode clonar o repositório principal diretamente, mas não conseguirá enviar pull requests.

```bash
git clone git@github.com:your-username/superset.git
cd superset
```

<a id="docker-compose-recommended"></a>

## docker compose (recomendado!)

Preparar tudo para encaixar um "hello world" em qualquer parte do Superset deve ser tão simples quanto

```bash
# getting docker compose to fire up services, and rebuilding if some docker layers have changed
# using the `--build` suffix may be slower and optional if layers like py dependencies haven't changed
docker compose up --build
```

Observe que:

- isso vai baixar/construir imagens docker e rodar um cluster de serviços, incluindo:
  - um **servidor web Flask** do Superset, montando o código Python local
  - um **worker Celery** do Superset, também montando o código Python local
  - um **serviço Node** do Superset, montando, compilando e empacotando os assets JS/TS
  - um **serviço Node de websocket** para alimentar o backend assíncrono
  - **Postgres** como banco de metadados e para armazenar datasets, gráficos e dashboards de exemplo, que
    devem ser populados na inicialização
  - **Redis** como fila de mensagens do backend assíncrono e backend de cache
- os exemplos são carregados no banco na primeira inicialização
- todos os demais detalhes e referências estão no
  [docker-compose.yml](https://github.com/apache/superset/blob/master/docker-compose.yml)
- o repositório local é montado dentro dos serviços, ou seja, alterar
  o código no host se reflete nas imagens docker
- o Superset é servido em localhost:9000/
- você pode entrar com admin/admin

> **Nota:** instalar e construir os módulos Node do Apache Superset dentro do `superset-node` pode levar
> bastante tempo. Isso é normal, dado o tamanho das dependências. Tenha
> paciência enquanto o processo termina — longas esperas não indicam problema na sua configuração.
> Se a demora parecer excessiva, verifique sua conexão de internet ou os recursos do sistema.

> ⚠️ **Cuidado:** como o `docker compose` foi feito principalmente para rodar um conjunto de contêineres em **um único host**
> e, por isso, não consegue oferecer **alta disponibilidade** de forma confiável, não damos suporte nem recomendamos
> usar nossa configuração de `docker compose` em cenários de produção. Para ambientes de host único,
> recomendamos usar o [minikube](https://minikube.sigs.k8s.io/docs/start/) junto com
> nossa documentação de [instalação no k8s](https://superset.apache.org/docs/installation/running-on-kubernetes).

<a id="supported-environment-variables"></a>

### Variáveis de ambiente suportadas

Afetam o processo de build do Docker:

- **SUPERSET_BUILD_TARGET (padrão=dev):** qual `--target` construir; normalmente `lean` ou `dev`
- **INCLUDE_CHROMIUM (padrão=false):** se inclui o Playwright e o navegador headless Chromium no build, necessários para Alertas e Relatórios e para miniaturas (screenshots)
- **BUILD_TRANSLATIONS (padrão=false):** se compila as traduções a partir dos arquivos .po disponíveis
- **SUPERSET_LOAD_EXAMPLES (padrão=yes):** se carrega os exemplos no banco na inicialização;
  economize um tempo precioso com `SUPERSET_LOAD_EXAMPLES=no docker compose up`. Quando os dados e dashboards
  de exemplo já estão no banco, as execuções seguintes de `docker compose up` pulam a carga;
  rode `SUPERSET_FORCE_LOAD_EXAMPLES=yes docker compose up` para recarregá-los mesmo assim.
- **SUPERSET_LOG_LEVEL (padrão=info)**: pode ser debug, info, warning, error, critical,
  para logs mais detalhados
- **SUPERSET_DEBUG_ENABLED (padrão=false)**: habilita o depurador Werkzeug com console interativo.
  Defina `true` para depurar: `SUPERSET_DEBUG_ENABLED=true docker compose up`

Para mais variáveis que afetam a configuração, veja este
[superset_config.py](https://github.com/apache/superset/blob/master/docker/pythonpath_dev/superset_config.py),
usado no contexto do `docker compose` para mapear variáveis de ambiente para a configuração do Superset.

<a id="accessing-the-postgres-database"></a>

### Acessando o banco Postgres

Às vezes é útil acessar diretamente o banco no contêiner docker.
Você pode entrar em um shell `psql` (o cliente oficial do Postgres) com:

```bash
docker compose exec db psql -U superset
```

O banco também fica exposto na porta 5432, então você pode se conectar com seu cliente
Postgres favorito, ou até pelo próprio SQL Lab no Superset, criando uma nova conexão
para `localhost:5432`.

<a id="nuking-the-postgres-database"></a>

### Apagando ("nuking") o banco Postgres

Às vezes o banco de desenvolvimento fica em um estado ruim — é comum, por exemplo, ao trocar
de branches que contêm migrações, quando o carimbo de versão do banco gerenciado pelo `alembic`
deixa de existir depois da troca.

Nesse caso, a solução fácil é apagar o banco Postgres e começar do zero. Todo o estado do banco
será perdido, então tenha cuidado.

```bash
# first stop docker-compose if it's running
docker-compose down
# delete the volume containing the database
docker volume rm superset_db_home
# restart docker-compose, which will init a fresh database and load examples
docker-compose up
```

<a id="running-multiple-instances"></a>

### Rodando várias instâncias

Se precisar rodar vários clones do Superset ao mesmo tempo (por exemplo, testando branches diferentes),
use `make up` em vez de `docker compose up`:

```bash
make up
```

Isso automaticamente:

- gera um nome de projeto único a partir do nome do diretório
- encontra portas livres (incrementando a partir de 8088, 9000 etc. se já estiverem em uso)
- mostra as URLs atribuídas antes de iniciar

Cada clone recebe contêineres e volumes isolados, então eles podem rodar lado a lado sem conflitos.

Comandos disponíveis (rodar na raiz do repositório):

| Comando            | Descrição                                   |
| ------------------ | ------------------------------------------- |
| `make up`          | Inicia os serviços (primeiro plano)         |
| `make up-detached` | Inicia os serviços (segundo plano)          |
| `make down`        | Para todos os serviços                      |
| `make ps`          | Mostra os contêineres em execução           |
| `make logs`        | Acompanha os logs dos contêineres           |
| `make ports`       | Mostra as URLs e portas atribuídas          |
| `make open`        | Abre o navegador no servidor de dev         |
| `make nuke`        | Para, remove volumes e imagens locais       |

A partir de um subdiretório, use: `make -C $(git rev-parse --show-toplevel) up`

> ⚠️ **Atenção:** use sempre esses comandos em vez de um `docker compose down` puro, que não conhece o nome de projeto correto da sua instância.

<a id="github-codespaces-cloud-development"></a>

## GitHub Codespaces (desenvolvimento na nuvem)

O GitHub Codespaces oferece um ambiente de desenvolvimento completo e pré-configurado na nuvem. É ideal para:

- contribuições rápidas sem configuração local
- ambientes consistentes entre membros da equipe
- trabalhar a partir de dispositivos que não rodam Docker localmente
- experimentação segura em ambientes isolados

> **Info:** agradecemos ao GitHub por oferecer esse excelente serviço de desenvolvimento na nuvem, que torna
> a contribuição para o Apache Superset mais acessível a desenvolvedores do mundo todo.

<a id="getting-started-with-codespaces"></a>

### Primeiros passos com Codespaces

1. **Crie um Codespace**: use este link pré-configurado, que prepara tudo o que você precisa:

   [**Abrir Codespace do Superset →**](https://github.com/codespaces/new?skip_quickstart=true&machine=standardLinux32gb&repo=39464018&ref=master&devcontainer_path=.devcontainer%2Fdevcontainer.json&geo=UsWest)

   > ⚠️ **Importante**: você deve selecionar no mínimo o tipo de máquina **4 CPU / 16 GB RAM** (pré-selecionado no link acima).
   > Instâncias menores não têm recursos suficientes para rodar o Superset adequadamente.

2. **Aguarde a configuração**: a configuração inicial leva vários minutos. O Codespace vai:
   - construir o contêiner de desenvolvimento
   - instalar todas as dependências
   - iniciar todos os serviços necessários (PostgreSQL, Redis etc.)
   - inicializar o banco com dados de exemplo

3. **Acesse o Superset**: quando estiver pronto, veja a aba **PORTS** do VS Code e procure a porta `9001`.
   Clique no ícone de globo para abrir o Superset no navegador.
   - Credenciais padrão: `admin` / `admin`

<a id="key-features"></a>

### Principais recursos

- **Recarga automática**: arquivos Python e TypeScript recarregam ao salvar
- **Extensões pré-instaladas**: extensões do VS Code para Python, TypeScript e ferramentas de banco
- **Várias instâncias**: rode vários Codespaces para branches/funcionalidades diferentes
- **Acesso SSH**: conecte pelo terminal com `gh cs ssh` ou pela interface web do GitHub
- **Integração com VS Code**: funciona perfeitamente com o app desktop do VS Code

<a id="managing-codespaces"></a>

### Gerenciando Codespaces

- **Listar Codespaces ativos**: `gh cs list`
- **Entrar via SSH**: `gh cs ssh`
- **Parar um Codespace**: pela interface do GitHub ou `gh cs stop`
- **Excluir um Codespace**: pela interface do GitHub ou `gh cs delete`

<a id="debugging-and-logs"></a>

### Depuração e logs

Como o Codespaces usa o `docker-compose-light.yml`, você pode monitorar todos os serviços:

```bash
# Stream logs from all services
docker compose -f docker-compose-light.yml logs -f

# Stream logs from a specific service
docker compose -f docker-compose-light.yml logs -f superset

# View last 100 lines and follow
docker compose -f docker-compose-light.yml logs --tail=100 -f

# List all running services
docker compose -f docker-compose-light.yml ps
```

> 💡 **Dica:** Codespaces param automaticamente após 30 minutos de inatividade para economizar recursos.
> Seu trabalho é preservado e você pode reiniciar a qualquer momento.

<a id="installing-development-tools"></a>

## Instalando ferramentas de desenvolvimento

> **Nota:** embora o `docker compose` simplifique boa parte da configuração, ainda há
> muita coisa que você vai querer configurar localmente para alimentar sua IDE, como
> **hooks de commit**, **linters** e **executores de testes**. Dá para fazer isso
> dentro das imagens docker com comandos como `docker compose exec superset_app bash`,
> mas muita gente prefere rodar essas ferramentas no host.

<a id="python-environment"></a>

### Ambiente Python

Supondo que você já tenha uma forma de criar ambientes Python,
como `pyenv`, `virtualenv` ou outra, basta
instalar nosso pacote de dependências de desenvolvimento com versões fixadas, depois de instalar
os pré-requisitos citados em [Dependências do sistema operacional](https://superset.apache.org/docs/installation/pypi/#os-dependencies)

```bash
pip install -r requirements/development.txt
```

### Git hooks

O Superset usa hooks de pre-commit do Git por meio do [pre-commit](https://pre-commit.com/).
Para instalar, rode:

```bash
pre-commit install
```

Isso instala os hooks no seu repositório local. A partir daí, uma série de verificações
roda automaticamente a cada commit.

<a id="running-pre-commit-manually"></a>

#### Rodando o pre-commit manualmente

Você também pode rodar as verificações do pre-commit manualmente de várias formas:

- **Rodar em todos os arquivos (igual ao CI):**

  Para rodar as verificações em todos os arquivos do repositório:

  ```bash
  pre-commit run --all-files
  ```

  É o mesmo conjunto de verificações que roda no CI, garantindo que suas alterações atendem aos padrões do projeto.

- **Rodar em um arquivo específico:**

  Para verificar ou corrigir um arquivo específico, informe o caminho:

  ```bash
  pre-commit run --files path/to/your/file.py
  ```

  As verificações rodam apenas nos arquivos informados.

- **Rodar uma verificação específica:**

  Para rodar um hook específico em todos os arquivos ou em um arquivo em particular:

  ```bash
  pre-commit run <hook_id> --all-files
  ```

  Ou para um arquivo específico:

  ```bash
  pre-commit run <hook_id> --files path/to/your/file.py
  ```

  Troque `<hook_id>` pelo ID do hook desejado. A lista de hooks
  disponíveis está no arquivo `.pre-commit-config.yaml`.

<a id="working-with-llms"></a>

## Trabalhando com LLMs

<a id="environment-setup"></a>

### Preparação do ambiente

Garanta que o Docker Compose esteja rodando antes de iniciar sessões com LLMs:

```bash
docker compose up
```

Valide o ambiente:

```bash
curl -f http://localhost:8088/health && echo "✅ Superset ready"
```

<a id="llm-session-best-practices"></a>

### Boas práticas em sessões com LLMs

- Sempre valide o ambiente primeiro com as verificações de saúde acima
- Use comandos de validação focados: `pre-commit run` (não `--all-files`)
- **Leia primeiro o [LLMS.md](https://github.com/apache/superset/blob/master/LLMS.md)** — contém diretrizes completas de desenvolvimento, padrões de código e informações críticas sobre refatorações
- **Verifique os arquivos específicos de cada plataforma**, quando existirem:
  - `CLAUDE.md` — para ferramentas Claude/Anthropic
  - `CURSOR.md` — para o editor Cursor
  - `GEMINI.md` — para ferramentas Google Gemini
  - `GPT.md` — para ferramentas OpenAI/ChatGPT
- Siga as diretrizes de migração para TypeScript e evite os padrões obsoletos listados no LLMS.md

<a id="key-development-commands"></a>

### Principais comandos de desenvolvimento

```bash
# Frontend development
cd superset-frontend
npm run dev          # Development server on http://localhost:9000
npm run test         # Run all tests
npm run test -- filename.test.tsx  # Run single test file
npm run lint         # Linting and type checking

# Backend validation
pre-commit run mypy  # Type checking
pytest              # Run all tests
pytest tests/unit_tests/specific_test.py  # Run single test file
pytest tests/unit_tests/  # Run all tests in directory
```

Para contexto detalhado de desenvolvimento, preparação do ambiente e diretrizes de código, veja o [LLMS.md](https://github.com/apache/superset/blob/master/LLMS.md).

<a id="alternatives-to-docker-compose"></a>

## Alternativas ao `docker compose`

> ⚠️ **Cuidado:** esta parte da documentação reúne informações sobre como montar
> ambientes de desenvolvimento sem `docker compose`, documentadas/suportadas em graus
> variados. Tem sido difícil manter essa variedade de métodos e garantir que funcionem
> em todos os ambientes.

<a id="flask-server"></a>

### Servidor Flask

<a id="os-dependencies"></a>

#### Dependências do sistema operacional

Garanta que sua máquina atende às [dependências do sistema operacional](https://superset.apache.org/docs/installation/pypi#os-dependencies) antes de seguir os passos.
Você também precisa instalar o MySQL.

Garanta que está usando Python 3.11 ou 3.12 e então prossiga:

```bash
# Create a virtual environment and activate it (recommended)
python3 -m venv venv # setup a python3 virtualenv
source venv/bin/activate

# Install external dependencies
pip install -r requirements/development.txt

# Install Superset and its matching core in editable (development) mode
pip install -e ./superset-core -e .

# Initialize the database
superset db upgrade

# Create an admin user in your metadata database (use `admin` as username to be able to load the examples)
superset fab create-admin

# Create default roles and permissions
superset init

# Load some data to play with.
# Note: you MUST have previously created an admin user with the username `admin` for this command to work.
superset load-examples

# Start the Flask dev web server from inside your virtualenv.
# Note that your page may not have CSS at this point.
# See instructions below on how to build the front-end assets.
superset run -p 8088 --with-threads --reload --debugger --debug
```

Ou instale pelo nosso Makefile:

```bash
# Create a virtual environment and activate it (recommended)
$ python3 -m venv venv # setup a python3 virtualenv
$ source venv/bin/activate

# install pip packages + pre-commit
$ make install

# Install superset pip packages and setup env only
$ make superset

# Setup pre-commit only
$ make pre-commit
```

**Nota: a variável de ambiente FLASK_APP não deveria precisar ser definida, pois hoje é controlada
pelo `.flaskenv`; porém, se necessário, ela deve ser `superset.app:create_app()`**

Se você alterou os templates gerenciados pelo FAB — que não são construídos da mesma forma que os assets de front-end mais novos, feitos em React —, precisa iniciar a aplicação sem o argumento `--with-threads`, assim:
`superset run -p 8088 --reload --debugger --debug`

<a id="dependencies"></a>

#### Dependências

Se você adicionar uma nova dependência ou atualizar uma existente (conforme a seção `install_requires` do `setup.py`), precisa recompilar (congelar) as dependências Python para garantir que, no CI, nos testes etc., o build seja determinístico. Isso pode ser feito com:

```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements/development.txt
./scripts/uv-pip-compile.sh
```

Ao atualizar a versão de um único pacote, rode `./scripts/uv-pip-compile.sh` com a flag `-P`:

```bash
./scripts/uv-pip-compile.sh -P some-package-to-upgrade
```

Para atualizar todas as dependências conforme as restrições definidas em `setup.py` e `requirements/*.in`, rode `./scripts/uv-pip-compile.sh --upgrade`

```bash
./scripts/uv-pip-compile.sh --upgrade
```

Isso deve ser feito periodicamente, mas recomenda-se testar a aplicação manualmente com cuidado para garantir que nenhuma quebra não detectada pelos testes unitários e de integração foi introduzida.

<a id="logging-to-the-browser-console"></a>

#### Enviando logs para o console do navegador

Disponível apenas no Python 3. Ao depurar a aplicação, você pode enviar os logs do servidor diretamente para o console do navegador usando o pacote [ConsoleLog](https://github.com/betodealmeida/consolelog). É preciso alterar a app, adicionando ao seu `config.py` ou `superset_config.py`:

```python
from console_log import ConsoleLog

def FLASK_APP_MUTATOR(app):
    app.wsgi_app = ConsoleLog(app.wsgi_app, app.logger)
```

Depois, rode o servidor WSGI com o tipo de worker correto:

```bash
gunicorn "superset.app:create_app()" -k "geventwebsocket.gunicorn.workers.GeventWebSocketWorker" -b 127.0.0.1:8088 --reload
```

### Frontend

Os assets de frontend (TypeScript, JavaScript, CSS e imagens) precisam ser compilados para exibir a interface web corretamente. O diretório `superset-frontend` contém todos os assets de frontend gerenciados pelo NPM. Algumas páginas legadas têm assets adicionais empacotados com o Flask-AppBuilder (ex.: jQuery e bootstrap); esses não são gerenciados pelo NPM e podem ser descontinuados no futuro.

<a id="prerequisite"></a>

#### Pré-requisitos

<a id="nvm-and-node"></a>

##### nvm e node

Primeiro, garanta que está usando estas versões de Node.js e npm:

- `Node.js`: versão 24 (veja `superset-frontend/.nvmrc` para a versão exata)
- `npm`: versão 11

Recomendamos usar o [nvm](https://github.com/nvm-sh/nvm) para gerenciar o ambiente Node:

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.37.0/install.sh | bash

in case it shows '-bash: nvm: command not found'
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"  # This loads nvm
[ -s "$NVM_DIR/bash_completion" ] && \. "$NVM_DIR/bash_completion"  # This loads nvm bash_completion

cd superset-frontend
nvm install
nvm use
```

Ou, se você usa o shell padrão do macOS a partir do Catalina (`zsh`), tente:

```zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.37.0/install.sh)"
```

Se tiver interesse, experimente também o [avn](https://github.com/nvm-sh/nvm#deeper-shell-integration) para trocar automaticamente para a versão de Node exigida pelo frontend do Superset.

##### zstd

O `npm run dev-server` faz proxy das requisições para o seu Superset local e reescreve o HTML retornado, então precisa descomprimir respostas enviadas com `Content-Encoding: zstd`. Ele faz isso com o [`simple-zstd`](https://www.npmjs.com/package/simple-zstd), que encapsula o binário `zstd` do sistema em vez de embutir um. Esse binário precisa estar no seu `PATH`:

```bash
# macOS
brew install zstd

# Ubuntu/Debian
sudo apt install zstd

# openSUSE
sudo zypper install zstd

# Windows
choco install zstd
```

O `simple-zstd` procura o binário quando é importado pela primeira vez, não quando uma resposta é descomprimida; assim, a falta do `zstd` derruba o dev server na inicialização com:

```
Error: Can not access zstd! Is it installed?
    at Object.<anonymous> (.../node_modules/simple-zstd/dist/src/index.js:102:11)
```

A mensagem cita a dependência, mas surge de dentro do `webpack.proxy-config.js` enquanto a configuração do webpack carrega, o que parece uma falha de ferramenta de build e não a falta de um pacote do sistema.

<a id="install-dependencies"></a>

#### Instalar dependências

Instale as dependências de terceiros listadas no `package.json` com:

```bash
# From the root of the repository
cd superset-frontend

# Install dependencies from `package-lock.json`
npm ci
```

O Superset usa o [Scarf](https://docs.scarf.sh) para coletar telemetria/analytics sobre as versões instaladas, incluindo o pacote npm `scarf-js` e um pixel de analytics. Como dito em outras partes desta documentação, o Scarf reúne estatísticas agregadas para fins de estratégia de segurança/releases e não captura nem retém dados pessoais (PII). [Leia aqui](https://docs.scarf.sh/package-analytics/) sobre o pacote `scarf-js` e as formas de desativá-lo; você pode desativar o pacote npm _e_ o pixel definindo a variável de ambiente `SCARF_ANALYTICS` como `false`, ou desativar apenas o pixel adicionando esta configuração em `superset-frontent/package.json`:

```json
// your-package/package.json
{
  // ...
  "scarfSettings": {
    "enabled": false
  }
  // ...
}
```

<a id="build-assets"></a>

#### Construir os assets

Há três tipos de assets que você pode construir:

1. `npm run build`: assets de produção, CSS/JS minificados e otimizados
2. `npm run dev-server`: assets de desenvolvimento local, com sourcemaps e hot refresh
3. `npm run build-instrumented`: código instrumentado para coletar cobertura de código nos testes ponta a ponta

Se, usando esses comandos, você encontrar um erro relacionado ao limite de file watchers:

```bash
Error: ENOSPC: System limit for number of file watchers reached
```

O erro ocorre porque o número de arquivos monitorados pelo sistema atingiu o limite.
Você pode resolvê-lo aumentando o número de watchers do inotify.

O valor atual pode ser consultado com:

```bash
cat /proc/sys/fs/inotify/max_user_watches
```

Edite o arquivo `/etc/sysctl.conf` para aumentar esse valor.
O valor deve ser definido conforme a memória do sistema [(veja esta resposta no StackOverflow para mais contexto)](https://stackoverflow.com/questions/535768/what-is-a-reasonable-amount-of-inotify-watches-with-linux).

Abra o arquivo em um editor e adicione no final uma linha com o valor máximo de watches.

```bash
fs.inotify.max_user_watches=524288
```

Salve o arquivo e saia do editor.
Para confirmar que deu certo, rode o comando abaixo para carregar o novo valor de max_user_watches do `sysctl.conf`:

```bash
sudo sysctl -p
```

#### Webpack dev server

Por padrão, o dev server sobe em `http://localhost:9000` e faz proxy das requisições de backend para `http://localhost:8088`.

Então, um fluxo de desenvolvimento típico é:

1. [rodar o Superset localmente](#servidor-flask) com Flask, na porta `8088` — mas sem acessá-lo diretamente,<br/>

   ```bash
   # Install Superset and dependencies, plus load your virtual environment first, as detailed above.
   superset run -p 8088 --with-threads --reload --debugger --debug
   ```

2. em paralelo, rodar o Webpack dev server localmente na porta `9000`,<br/>

   ```bash
   npm run dev-server
   ```

3. acessar `http://localhost:9000` (o servidor Webpack, _não_ o Flask) no navegador. Isso usa os assets de front-end com hot reload do servidor de desenvolvimento Webpack, enquanto redireciona as chamadas de back-end para o Flask/Superset: suas alterações no código do Superset — de front ou back-end — aparecem ao vivo no navegador.

É possível mudar as configurações do servidor Webpack:

```bash
# Start the dev server at http://localhost:9000
npm run dev-server

# Run the dev server on a non-default port
npm run dev-server -- --port=9001

# Proxy backend requests to a Flask server running on a non-default port
npm run dev-server -- --env=--supersetPort=8081

# Proxy to a remote backend but serve local assets
npm run dev-server -- --env=--superset=https://superset-dev.example.com
```

A opção `--superset=` é útil se você quiser depurar um problema de produção ou precisar montar o Superset atrás de um firewall. Ela permite rodar o servidor Flask em outro ambiente enquanto os assets continuam sendo construídos localmente, para a melhor experiência de desenvolvimento.

<a id="other-npm-commands"></a>

#### Outros comandos npm

Também há outros comandos NPM úteis:

1. `npm run build-dev`: constrói os assets em modo de desenvolvimento.
2. `npm run dev`: constrói os assets de dev em modo watch, reconstruindo automaticamente quando um arquivo muda

#### Docker (docker compose)

Veja a documentação [aqui](https://superset.apache.org/docs/installation/docker-compose)

<a id="updating-npm-packages"></a>

#### Atualizando pacotes NPM

Use o npm da forma prescrita, garantindo que o
`superset-frontend/package-lock.json` seja atualizado conforme as boas práticas
do `npm`.

#### Feature flags

O Superset tem um sistema de feature flags para todo o servidor, que facilita o desenvolvimento incremental de funcionalidades. Para adicionar uma nova feature flag, basta alterar o `superset_config.py` com algo assim:

```python
FEATURE_FLAGS = {
    'SCOPED_FILTER': True,
}
```

Se quiser usar a mesma flag no código cliente, adicione-a também ao enum TypeScript FeatureFlag em [@superset-ui/core](https://github.com/apache/superset/blob/master/superset-frontend/packages/superset-ui-core/src/utils/featureFlags.ts). Por exemplo:

```typescript
export enum FeatureFlag {
  SCOPED_FILTER = 'SCOPED_FILTER',
}
```

O `superset/config.py` contém `DEFAULT_FEATURE_FLAGS`, que é sobrescrito pelas
flags definidas em FEATURE_FLAGS no `superset_config.py`. Por exemplo, `DEFAULT_FEATURE_FLAGS = { 'FOO': True, 'BAR': False }` em `superset/config.py` e `FEATURE_FLAGS = { 'BAR': True, 'BAZ': True }` em `superset_config.py` resultam
nas flags combinadas `{ 'FOO': True, 'BAR': True, 'BAZ': True }`.

O status atual de cada flag (estável, em teste etc.) está na documentação de [Feature Flags](../admin-docs/configuration/feature-flags.md).

## Git hooks

O Superset usa hooks de pre-commit do Git por meio do [pre-commit](https://pre-commit.com/). Para instalar, rode:

```bash
pip3 install -r requirements/development.txt
pre-commit install
```

Agora uma série de verificações rodará a cada git commit.

## Linting

Veja os [how-tos](./howtos.md#linting)

<a id="github-actions-and-act"></a>

## GitHub Actions e `act`

> 💡 **Dica:** a compatibilidade dos GHAs do Superset com o `act` não está totalmente testada. Rodar o `act` localmente pode
> ou não funcionar para cada action, e pode exigir ajustes finos e tratamento local de segredos.
> Para os GHAs mais complexos e difíceis de rodar localmente, recomendamos iterar
> direto na infraestrutura do GHA, fazendo push em uma branch e acompanhando os logs.
> Para iterações mais direcionadas, veja o subcomando `gh workflow run --ref {BRANCH}` da GitHub CLI.

Para automação e CI/CD, o Superset usa extensivamente o GitHub Actions (GHA). Todos os
workflows e demais arquivos ficam na pasta `.github/`. Isso inclui:

- rodar as suítes de testes unitários do backend (`tests/`)
- rodar as suítes de testes do frontend (`superset-frontend/src/**.*.test.*`)
- rodar os testes ponta a ponta com Playwright (`superset-frontend/playwright/`)
- lint de todo o código, incluindo Python, TypeScript e JavaScript, YAML e além
- verificar diversas outras regras e convenções

Quando você abre um pull request (PR), os workflows adequados do GitHub Actions rodam
automaticamente conforme as mudanças na sua branch. É perfeitamente razoável
(e obrigatório!) contar com essa automação. A desvantagem é que ela é basicamente
tudo-ou-nada e não dá muito controle para mirar testes específicos ou
iterar rapidamente.

Às vezes pode ser mais conveniente rodar os workflows localmente. Para isso
usamos o [act](https://github.com/nektos/act), uma ferramenta que roda workflows do GitHub Actions
localmente. Ela simula o ambiente do GitHub Actions, permitindo testar e depurar
workflows na sua máquina antes de enviar as mudanças ao repositório. Mais
sobre como usá-lo na próxima seção.

> **Nota:** tanto no GHA quanto no `act`, podemos rodar uma matriz mais complexa de testes, contra diferentes
> engines de banco (PostgreSQL, MySQL, SQLite) e diferentes versões de Python.
> Isso garante compatibilidade e estabilidade em vários ambientes.

<a id="using-act"></a>

### Usando o `act`

Primeiro, instale o `act` -> https://nektosact.com/

Para listar os workflows:

```bash
act --list
```

Para rodar um workflow específico:

```bash
act pull_request --job {workflow_name} --secret GITHUB_TOKEN=$GITHUB_TOKEN --container-architecture linux/amd64
```

No exemplo acima, observe que:

- miramos um workflow específico com `--job`
- passamos um segredo com `--secret`, já que muitos jobs precisam de acesso de leitura (público) ao repositório
- simulamos um evento `pull_request` passando-o como primeiro argumento;
  da mesma forma, poderíamos simular um `push` ou outro evento
- especificamos `--container-architecture`, que costuma emular o GHA de forma mais fiel

> **Nota:** o `act` é uma ferramenta rica, com todo tipo de recurso: simular diferentes
> eventos (pull_request, push, ...), semântica para passar segredos quando necessário e muito
> mais. Para mais informações, veja a [documentação do act](https://nektosact.com/).

> **Nota:** alguns jobs exigem segredos para interagir com sistemas e contas externas que você
> talvez não tenha. Nesses casos, pode ser preciso contar com o CI remoto ou parametrizar o
> job para mirar outro ambiente/sandbox, ou o seu próprio, com os segredos correspondentes.

---

<a id="testing"></a>

## Testes

<a id="python-testing"></a>

### Testes em Python

<a id="unit-tests"></a>

#### Testes unitários

Para testes unitários em `tests/unit_tests/`, normalmente basta rodar localmente:

```bash
pytest tests/unit_tests/*
```

<a id="integration-tests"></a>

#### Testes de integração

Para testes de integração mais complexos definidos com pytest (não confundir com nossos testes ponta a ponta com Playwright), muitos testes exigem um ambiente de teste funcional. Alguns precisam de banco de dados, Celery e possivelmente outros serviços ou bibliotecas instalados.

<a id="running-tests-with-act"></a>

### Rodando testes com o `act`

Para rodar testes de integração localmente com o `act`, siga antes as instruções da seção [GitHub Actions e `act`](#github-actions-e-act). Você pode rodar workflows ou jobs específicos que incluem testes de integração. Por exemplo:

```bash
act --job test-python-38 --secret GITHUB_TOKEN=$GITHUB_TOKEN --event pull_request --container-architecture linux/amd64
```

<a id="running-locally-using-a-test-script"></a>

#### Rodando localmente com um script de teste

Também há um script utilitário no código do Superset para rodar os testes de integração em Python. O [readme está aqui](https://github.com/apache/superset/tree/master/scripts/tests).

Para rodar todos os testes de integração, por exemplo, execute este script a partir da raiz:

```bash
scripts/tests/run.sh
```

Os testes unitários em `./tests/unit_tests` rodam com pytest. É uma forma simples de rodar um teste isolado que não precisa de banco de dados:

```bash
pytest ./link_to_test.py
```

<a id="frontend-testing"></a>

### Testes de frontend

Usamos [Jest](https://jestjs.io/) e [React Testing Library](https://testing-library.com/docs/react-testing-library/intro/) para testar TypeScript. Os testes rodam com:

```bash
cd superset-frontend
npm run test
```

Para rodar um único arquivo de teste:

```bash
npm run test -- path/to/file.js
```

O Jest usa 80% dos núcleos da máquina por padrão. Em uma máquina compartilhada ou ocupada, limite o pool de workers com `JEST_MAX_WORKERS` (um número ou porcentagem):

```bash
JEST_MAX_WORKERS=2 npm run test -- path/to/file.js
```

<a id="known-issues-and-workarounds"></a>

#### Problemas conhecidos e contornos

**Jest travando (problema do MessageChannel)**

Se os testes Jest travarem com "Jest did not exit one second after the test run has completed", provavelmente é o problema do MessageChannel do rc-overflow (componentes do Ant Design v5).

**Causa raiz**: o `rc-overflow@1.4.1` cria handles de MessageChannel para detectar overflow responsivo, que continuam abertos depois que os testes terminam.

**Contorno atual**: o MessageChannel é mockado como `undefined` em `spec/helpers/jsDomWithFetchAPI.ts`, forçando o rc-overflow a usar o fallback com requestAnimationFrame.

**Para verificar se ainda é necessário**: remova as linhas que mockam o MessageChannel e rode `npm test -- --shard=4/8`. Se os testes travarem, o contorno ainda é necessário.

**Condições para remoção futura**: o contorno pode ser removido quando:

- o rc-overflow passar a limpar corretamente os MessagePorts em ambientes de teste
- o Jest passar a tratar melhor a limpeza de MessageChannel/MessagePort
- o Ant Design deixar de usar o rc-overflow
- nós deixarmos de usar o Ant Design v5

**Veja**: [PR #34871](https://github.com/apache/superset/pull/34871) para os detalhes técnicos completos.

<a id="debugging-server-app"></a>

### Depurando a aplicação do servidor

#### Local

Para depurar localmente com o VSCode, configure um arquivo de launch `.vscode/launch.json` como:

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
        "FLASK_APP": "superset",
        "SUPERSET_ENV": "development"
      },
      "args": ["run", "-p 8088", "--with-threads", "--reload", "--debugger"],
      "jinja": true,
      "justMyCode": true
    }
  ]
}
```

<a id="raw-docker-without-docker-compose"></a>

#### Docker puro (sem `docker compose`)

Siga estas instruções para depurar a aplicação Flask rodando dentro de um contêiner docker. Isso
roda um servidor web do Superset mínimo.

Primeiro, adicione o seguinte ao arquivo `./docker-compose.yaml`:

```diff
superset:
    env_file: docker/.env
    image: *superset-image
    container_name: superset_app
    command: ["/app/docker/docker-bootstrap.sh", "app"]
    restart: unless-stopped
+   cap_add:
+     - SYS_PTRACE
    ports:
      - 8088:8088
+     - 5678:5678
    user: "root"
    depends_on: *superset-depends-on
    volumes: *superset-volumes
```

Inicie o Superset normalmente

```bash
docker compose up --build
```

Instale as bibliotecas e pacotes necessários no contêiner.

Entre no contêiner superset_app

```bash
docker exec -it superset_app /bin/bash
root@39ce8cf9d6ab:/app#
```

Rode os comandos abaixo dentro do contêiner

```bash
apt update
apt install -y gdb
apt install -y net-tools
pip install debugpy
```

Encontre o PID do processo Flask. Use o primeiro PID: a app Flask recria um subprocesso sempre que você altera qualquer código Python, por isso é importante usar o primeiro.

```bash
ps -ef

UID        PID  PPID  C STIME TTY          TIME CMD
root         1     0  0 14:09 ?        00:00:00 bash /app/docker/docker-bootstrap.sh app
root         6     1  4 14:09 ?        00:00:04 /usr/local/bin/python /usr/bin/flask run -p 8088 --with-threads --reload --debugger --host=0.0.0.0
root        10     6  7 14:09 ?        00:00:07 /usr/local/bin/python /usr/bin/flask run -p 8088 --with-threads --reload --debugger --host=0.0.0.0
```

Injete o debugpy no processo Flask em execução. Neste caso, PID 6.

```bash
python3 -m debugpy --listen 0.0.0.0:5678 --pid 6
```

Verifique se o debugpy está escutando na porta 5678

```bash
netstat -tunap

Active Internet connections (servers and established)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 0.0.0.0:5678            0.0.0.0:*               LISTEN      462/python
tcp        0      0 0.0.0.0:8088            0.0.0.0:*               LISTEN      6/python
```

Agora você pode anexar um depurador ao processo. No VSCode, configure o arquivo de launch `.vscode/launch.json` assim:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Attach to Superset App in Docker Container",
      "type": "python",
      "request": "attach",
      "connect": {
        "host": "127.0.0.1",
        "port": 5678
      },
      "pathMappings": [
        {
          "localRoot": "${workspaceFolder}",
          "remoteRoot": "/app"
        }
      ]
    }
  ]
}
```

O VSCode não vai parar nos breakpoints de imediato. Anexamos ao PID 6, mas ele ainda não conhece nenhum subprocesso. Para "acordar" o depurador, modifique um arquivo Python. Isso faz o Flask recarregar o código e criar um novo subprocesso, que será detectado pelo VSCode, ativando os breakpoints.

<a id="debugging-server-app-in-kubernetes-environment"></a>

### Depurando a aplicação do servidor em Kubernetes

Para depurar o Flask rodando em um POD dentro de um cluster Kubernetes, garanta que o pod roda como root e tem a capability SYS_TRACE. Essas configurações não devem ser usadas em produção.

```yaml
securityContext:
  capabilities:
    add: ['SYS_PTRACE']
```

Veja [definir capabilities para um contêiner](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-capabilities-for-a-container) para mais detalhes.

Com o pod rodando como root e com a capability SYS_PTRACE, será possível depurar a app Flask.

Você pode seguir as mesmas instruções do `docker compose`: entre no pod e instale a biblioteca e os pacotes necessários — gdb, netstat e debugpy.

Em ambientes Kubernetes, é comum os nós não serem acessíveis de fora do cluster, então o VSCode não conseguirá se conectar remotamente à porta 5678 de um nó. Para isso, crie um túnel que faça port forward da 5678 para sua máquina local.

```bash
kubectl port-forward  pod/superset-<some random id> 5678:5678
```

Agora você pode iniciar o depurador do VSCode com a mesma configuração acima. O VSCode se conectará a 127.0.0.1:5678, que o kubectl encaminha para o POD remoto.

### Storybook

O Superset inclui um [Storybook](https://storybook.js.org/) para pré-visualizar o layout/estilo de vários componentes e suas variações. Para abrir o Storybook:

```bash
cd superset-frontend
npm run storybook
```

Ao contribuir com novos componentes React, tente adicionar uma Story junto ao arquivo `jsx/tsx` do componente.

<a id="tips"></a>

## Dicas

<a id="adding-a-new-datasource"></a>

### Adicionando uma nova fonte de dados

1. Crie Models e Views para a fonte de dados, dentro da pasta superset, como um novo `my_models.py`
   com models para cluster, datasources, colunas e métricas, e um `my_views.py` com clustermodelview
   e datasourcemodelview.

1. Crie os arquivos de migração de banco para os novos models

1. Defina esta variável no `config.py` para registrar o model da fonte de dados e o módulo de origem:

   Por exemplo:

   ```python
   ADDITIONAL_MODULE_DS_MAP = {'superset.my_models': ['MyDatasource', 'MyOtherDatasource']}
   ```

   Isso registra MyDatasource e MyOtherDatasource, do módulo superset.my_models, no registro de fontes.

<a id="visualization-plugins"></a>

### Plugins de visualização

A criação de novos plugins, quer você queira contribuí-los de volta ou não, está bem documentada
[na documentação](./howtos.md#creating-visualization-plugins) e [neste post](https://preset.io/blog/building-custom-viz-plugins-in-superset-v2).

Para contribuir um plugin para o Superset, ele deve atender aos seguintes critérios:

- ser aplicável à comunidade em geral, e não a um caso de uso muito especializado
- ser escrito em TypeScript
- ter testes unitários/e2e suficientes
- usar namespaces adequados, por exemplo pasta `plugin-chart-whatever` e pacote `@superset-ui/plugin-chart-whatever`
- usar variáveis de tema via Emotion, conforme passadas pelo ThemeProvider
- tratar erros adequadamente (nenhum dado retornado, dados malformados, controles inválidos etc.)
- ter documentação na forma de um `README.md` preenchido
- ter um ícone significativo e único
- acima de tudo, vir acompanhado de um _compromisso de manutenção_ por parte dos autores originais

As submissões serão consideradas para inclusão (ou remoção) caso a caso.

<a id="adding-a-db-migration"></a>

### Adicionando uma migração de banco

1. Altere o model desejado. Este exemplo adiciona uma `Column` ao model Annotations.

   [Commit de exemplo](https://github.com/apache/superset/commit/6c25f549384d7c2fc288451222e50493a7b14104)

1. Gere o arquivo de migração

   ```bash
   superset db migrate -m 'add_metadata_column_to_annotation_model'
   ```

   Isso gera um arquivo em `migrations/version/{SHA}_this_will_be_in_the_migration_filename.py`.

   [Commit de exemplo](https://github.com/apache/superset/commit/d3e83b0fd572c9d6c1297543d415a332858e262)

1. Atualize o banco

   ```bash
   superset db upgrade
   ```

   A saída deve ser parecida com:

   ```log
   INFO  [alembic.runtime.migration] Context impl SQLiteImpl.
   INFO  [alembic.runtime.migration] Will assume transactional DDL.
   INFO  [alembic.runtime.migration] Running upgrade 1a1d627ebd8e -> 40a0a483dd12, add_metadata_column_to_annotation_model.py
   ```

1. Adicione a coluna à view

   Como há uma coluna nova, precisamos adicioná-la à Model view do AppBuilder.

   [Commit de exemplo](https://github.com/apache/superset/pull/5745/commits/6220966e2a0a0cf3e6d87925491f8920fe8a3458)

1. Teste o método `down` da migração

   ```bash
   superset db downgrade
   ```

   A saída deve ser parecida com:

   ```log
   INFO  [alembic.runtime.migration] Context impl SQLiteImpl.
   INFO  [alembic.runtime.migration] Will assume transactional DDL.
   INFO  [alembic.runtime.migration] Running downgrade 40a0a483dd12 -> 1a1d627ebd8e, add_metadata_column_to_annotation_model.py
   ```

<a id="merging-db-migrations"></a>

### Mesclando migrações de banco

Quando duas migrações colidem, você recebe uma mensagem de erro como esta:

```text
alembic.util.exc.CommandError: Multiple head revisions are present for
given argument 'head'; please specify a specific target
revision, '<branchname>@head' to narrow to a specific head,
or 'heads' for all heads`
```

Para corrigir:

1. Obtenha as heads de migração

   ```bash
   superset db heads
   ```

   Isso deve listar dois ou mais hashes de migração. Ex.:

   ```bash
   1412ec1e5a7b (head)
   67da9ef1ef9c (head)
   ```

2. Escolha uma delas como revisão pai, abra o script da outra revisão
   e atualize `Revises` e `down_revision` para a nova revisão pai. Ex.:

   ```diff
   --- a/67da9ef1ef9c_add_hide_left_bar_to_tabstate.py
   +++ b/67da9ef1ef9c_add_hide_left_bar_to_tabstate.py
   @@ -17,14 +17,14 @@
   """add hide_left_bar to tabstate

   Revision ID: 67da9ef1ef9c
   -Revises: c501b7c653a3
   +Revises: 1412ec1e5a7b
   Create Date: 2021-02-22 11:22:10.156942

   """

   # revision identifiers, used by Alembic.
   revision = "67da9ef1ef9c"
   -down_revision = "c501b7c653a3"
   +down_revision = "1412ec1e5a7b"

   import sqlalchemy as sa
   from alembic import op
   ```

   Alternativamente, você pode rodar `superset db merge` para criar um script de migração
   apenas para mesclar as heads.

   ```bash
   superset db merge {HASH1} {HASH2}
   ```

3. Atualize o banco para o novo ponto de controle

   ```bash
   superset db upgrade
   ```
