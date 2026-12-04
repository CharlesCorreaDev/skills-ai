<a id="installing-superset-from-pypi"></a>

# Instalando o Superset pelo PyPI

<img src="https://superset.apache.org/img/pypi.png" width="150" />
<br />
<br />

Esta página descreve como instalar o Superset usando o pacote `apache_superset` [publicado no PyPI](https://pypi.org/project/apache_superset/).

<a id="os-dependencies"></a>

## Dependências do sistema operacional

O Superset guarda as informações de conexão com bancos no seu banco de metadados. Para isso, usamos
a biblioteca Python cryptography para criptografar as senhas das conexões. Infelizmente, essa biblioteca tem dependências
no nível do sistema operacional.

**Debian e Ubuntu**

O comando a seguir garante que as dependências necessárias estejam instaladas (testado no Ubuntu 20.04, 22.04 e 24.04):

```bash
sudo apt-get install build-essential libssl-dev libffi-dev python3-dev python3-pip python3-venv libsasl2-dev libldap2-dev libpq-dev default-libmysqlclient-dev pkg-config
```

Consulte o arquivo
[pyproject.toml](https://github.com/apache/superset/blob/master/pyproject.toml) para a lista de
versões do Python suportadas oficialmente pelo Superset e instale um interpretador `python3` compatível para
a sua distribuição. O pacote `libpq-dev` só é necessário se você pretende conectar a (ou usar) um
banco PostgreSQL; caso contrário, pode omiti-lo.

**Fedora e distribuições Linux derivadas do RHEL**

Instale os pacotes a seguir com o gerenciador de pacotes `yum`:

```bash
sudo yum install gcc gcc-c++ libffi-devel python3-devel python3-pip python3-wheel openssl-devel cyrus-sasl-devel openldap-devel
```

Em versões mais recentes do CentOS e do Fedora, talvez seja preciso instalar um conjunto um pouco diferente de pacotes com o `dnf`:

```bash
sudo dnf install gcc gcc-c++ libffi-devel python3-devel python3-pip python3-wheel openssl-devel cyrus-sasl-devel openldap-devel
```

Além disso, no CentOS, talvez seja preciso atualizar o pip para a instalação funcionar:

```bash
pip3 install --upgrade pip
```

**SLES e openSUSE**

Instale os pacotes a seguir com o gerenciador de pacotes `zypper`:

```bash
sudo zypper install gcc gcc-c++ libffi-devel python3-devel python3-pip python3-wheel libopenssl-devel cyrus-sasl-devel openldap2-devel
```

**Mac OS X**

Se você não está na versão mais recente do OS X, recomendamos atualizar, pois vimos que muitos
problemas enfrentados pelas pessoas estão ligados a versões antigas do Mac OS X. Depois de atualizar, instale a
versão mais recente das ferramentas de linha de comando do XCode:

```bash
xcode-select --install
```

Não recomendamos usar o Python instalado no sistema. Em vez disso, instale primeiro o gerenciador
[homebrew](https://brew.sh/) e depois rode os comandos:

```bash
brew install readline pkg-config libffi openssl mysql postgresql@14
```

Instale uma versão recente do Python. Consulte o arquivo
[pyproject.toml](https://github.com/apache/superset/blob/master/pyproject.toml) para a lista de versões
do Python suportadas oficialmente pelo Superset. Recomendamos usar um gerenciador de versões do Python
como o [pyenv](https://github.com/pyenv/pyenv)
(e também o [pyenv-virtualenv](https://github.com/pyenv/pyenv-virtualenv)).

Vamos também garantir que temos as versões mais recentes do `pip` e do `setuptools`:

```bash
pip install --upgrade setuptools pip
```

Por fim, talvez seja preciso definir LDFLAGS e CFLAGS para que certos pacotes Python compilem corretamente. Exporte essas variáveis com:

```bash
export LDFLAGS="-L$(brew --prefix openssl)/lib"
export CFLAGS="-I$(brew --prefix openssl)/include"
```

Elas ficarão disponíveis ao instalar os requisitos com o pip.

<a id="python-virtual-environment"></a>

## Ambiente virtual Python

Recomendamos fortemente instalar o Superset dentro de um ambiente virtual.

Você pode criar e ativar um ambiente virtual com os comandos a seguir. Garanta que está usando uma versão compatível do Python. Pode ser preciso usar explicitamente, por exemplo, `python3.11` em vez de `python3`.

```bash
# virtualenv is shipped in Python 3.6+ as venv instead of pyvenv.
# See https://docs.python.org/3.6/library/venv.html
python3 -m venv venv
. venv/bin/activate
```

Ou com o pyenv-virtualenv:

```bash
# Here we name the virtual env 'superset'
pyenv virtualenv superset
pyenv activate superset
```

Com o ambiente virtual ativado, todos os pacotes Python que você instalar ou desinstalar
ficarão confinados a esse ambiente. Para sair do ambiente, rode `deactivate` na
linha de comando.

<a id="installing-and-initializing-superset"></a>

### Instalando e inicializando o Superset

Primeiro, instale o `apache_superset`:

```bash
pip install apache_superset
```

Ao instalar a partir de um checkout do código-fonte em vez do PyPI, gere primeiro os
arquivos do frontend, que um checkout não inclui:
`(cd superset-frontend && npm ci && npm run build)`. Depois instale o pacote core
do mesmo checkout junto com o Superset. Na raiz do repositório, rode:

```bash
python -m pip install ./superset-core .
```

Isso mantém as APIs core da aplicação e os requisitos de dependências alinhados com
a revisão do código-fonte. O pacote core publicado pode pertencer a outra versão.
Para uma instalação editável de desenvolvimento, veja a
[configuração do ambiente de desenvolvimento](../../contributing/development-setup.md#flask-server).

Depois, defina as configurações obrigatórias SECRET_KEY e FLASK_APP:

```bash
export SUPERSET_SECRET_KEY=YOUR-SECRET-KEY # For production use, make sure this is a strong key, for example generated using `openssl rand -base64 42`. See https://superset.apache.org/admin-docs/configuration/configuring-superset#specifying-a-secret_key
export FLASK_APP=superset
```

Em seguida, inicialize o banco de dados:

```bash
superset db upgrade
```

Termine a instalação rodando os comandos a seguir:

```bash
# Create an admin user in your metadata database (use `admin` as username to be able to load the examples)
superset fab create-admin

# Load some data to play with
superset load_examples

# Create default roles and permissions
superset init

# To start a development web server on port 8088, use -p to bind to another port
superset run -p 8088 --with-threads --reload

# For debugging with interactive console (⚠️ localhost only)
# superset run -p 8088 --with-threads --reload --debugger
```

> **Atenção — nota de segurança:** a flag `--debugger` habilita o console interativo do Werkzeug em `/console`. Use-a só em desenvolvimento local e nunca faça bind em `0.0.0.0` nem exponha o servidor à rede com o debug habilitado.

Se tudo deu certo, você deve conseguir acessar `hostname:porta` no navegador (por exemplo,
localmente, por padrão em `localhost:8088`) e entrar com o usuário e a senha que criou.
