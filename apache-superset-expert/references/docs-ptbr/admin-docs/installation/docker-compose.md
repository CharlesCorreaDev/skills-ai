<a id="using-docker-compose"></a>

# Usando o Docker Compose

<img src="https://superset.apache.org/img/docker-compose.webp" width="150" />
<br />
<br />

> **Cuidado:** como o `docker compose` foi feito principalmente para rodar um conjunto de contêineres em **um único host**
> e não atende requisitos de **alta disponibilidade**, não damos suporte nem recomendamos
> usar nossas configurações de `docker compose` em casos de uso de produção. Para ambientes de host
> único, recomendamos usar o [minikube](https://minikube.sigs.k8s.io/docs/start/) junto
> com a documentação de [instalação no Kubernetes](kubernetes.md).

Como mencionado no [guia de início rápido](../../user-docs/quickstart.md), a forma mais rápida de experimentar
o Superset localmente é usar o Docker Compose em um computador Linux ou Mac OSX.
O Superset não tem suporte oficial para Windows. É também a forma mais fácil
de subir rapidamente um **ambiente de desenvolvimento** totalmente funcional.

Há 4 formas principais suportadas de rodar o `docker compose`:

1. **docker-compose.yml:** para desenvolvimento interativo, em que montamos a sua pasta local com os
   arquivos de frontend/backend, que você pode editar e ver as mudanças
   na aplicação em tempo real
1. **docker-compose-light.yml:** uma configuração leve com serviços mínimos (banco de dados,
   aplicação Superset e servidor de desenvolvimento do frontend) para desenvolvimento. Usa cache em memória em vez de Redis
   e foi feita para rodar várias instâncias ao mesmo tempo
1. **docker-compose-non-dev.yml**, em que apenas construímos uma imagem mais imutável a partir do
   branch local e subimos todas as imagens necessárias. Mudanças no branch local
   no momento em que você sobe o ambiente são refletidas, mas mudanças no código
   enquanto está `up` não aparecem na aplicação
1. **docker-compose-image-tag.yml**, em que buscamos uma imagem do Docker Hub, por exemplo da
   versão `5.0.0`, e a subimos para você experimentar. Aqui, o que está no
   branch local não afeta o que está rodando; apenas buscamos e rodamos
   imagens pré-construídas do Docker Hub. Para o `docker compose` funcionar junto com a
   imagem do Postgres que ele sobe, aponte para uma TAG com sufixo `-dev`, como em
   `export TAG=5.0.0-dev` ou `export TAG=4.1.2-dev`, sendo `latest-dev` o padrão.
   As builds `dev` incluem o `psycopg2-binary`, necessário para conectar
   ao banco Postgres iniciado como parte das builds do `docker compose`.

Mais sobre essas abordagens depois de configurar os requisitos.

<a id="requirements"></a>

## Requisitos

Esta documentação pressupõe que você tem o [Docker](https://www.docker.com) e o
[git](https://git-scm.com/) instalados. Também: antes usávamos `docker-compose`, mas isso
está a caminho de ser descontinuado, então agora usamos `docker compose`.

<a id="1-clone-supersets-github-repository"></a>

## 1. Clone o repositório do Superset no GitHub

[Clone o repositório do Superset](https://github.com/apache/superset) no terminal com o
comando:

```bash
git clone --depth=1  https://github.com/apache/superset.git
```

Quando o comando terminar com sucesso, uma nova pasta `superset` deve aparecer no
diretório atual.

<a id="2-launch-superset-through-docker-compose"></a>

## 2. Suba o Superset com o Docker Compose

Vamos supor que você conhece o funcionamento do `docker compose`. Aqui falamos, de modo geral,
em `docker compose up`, embora em alguns casos você queira forçar a verificação de imagens
remotas mais novas com `docker compose pull`, forçar uma build com `docker compose build` ou forçar uma build
sobre as imagens base mais recentes com `docker compose build --pull`. Na maioria dos casos, porém, o simples
comando `up` basta. Consulte a documentação do docker compose para mais informações.

<a id="option-1---for-an-interactive-development-environment"></a>

### Opção 1 — ambiente de desenvolvimento interativo

```bash
# The --build argument insures all the layers are up-to-date
docker compose up --build
```

> **Dica:** no modo de desenvolvimento, o contêiner `superset-node`
> precisa terminar de gerar os assets para a interface renderizar corretamente. Se você só
> quer experimentar o Superset sem mexer no código, siga os passos documentados para
> `production` ou para uma versão específica, abaixo.

> **Dica:** por padrão, montamos aqui a pasta local superset-frontend e rodamos `npm install` e
> `npm run dev`, que dispara o webpack para compilar/empacotar o código do frontend. Dependendo
> do seu ambiente local, principalmente se tiver menos de 16 GB de memória, essas operações podem ficar
> muito lentas. Nesse caso, recomendamos definir a variável de ambiente
> `BUILD_SUPERSET_FRONTEND_IN_DOCKER` como `false` e rodar isso localmente em um terminal.
> Basta disparar `npm i && npm run dev`, o que deve ser MUITO mais rápido.

> **Dica:** às vezes o estado relacionado ao npm fica bagunçado; rodar `npm run prune` na
> pasta `superset-frontend/` apaga as várias pastas `node_module/` dos pacotes
> e ajuda a começar do zero. No contexto do `docker compose`, definir
> `export NPM_RUN_PRUNE=true` antes de rodar `docker compose up` faz isso
> dentro do Docker. Isso deixa a inicialização mais lenta, mas resolve vários problemas relacionados ao npm.

<a id="option-2---lightweight-development-with-multiple-instances"></a>

### Opção 2 — desenvolvimento leve com várias instâncias

Para um ambiente de desenvolvimento mais leve, que usa menos recursos e permite rodar várias instâncias:

```bash
# Single lightweight instance (default port 9001)
docker compose -f docker-compose-light.yml up

# Multiple instances with different ports
NODE_PORT=9001 docker compose -p superset-1 -f docker-compose-light.yml up
NODE_PORT=9002 docker compose -p superset-2 -f docker-compose-light.yml up
NODE_PORT=9003 docker compose -p superset-3 -f docker-compose-light.yml up
```

Essa configuração inclui:

- Banco PostgreSQL (somente rede interna)
- Servidor da aplicação Superset
- Servidor de desenvolvimento do frontend com hot reload do webpack
- Cache em memória (sem Redis)
- Volumes e redes isolados por instância

Acesse cada instância em `http://localhost:{NODE_PORT}` (ex.: `http://localhost:9001`).

<a id="option-3---build-a-set-of-immutable-images-from-the-local-branch"></a>

### Opção 3 — construir um conjunto de imagens imutáveis a partir do branch local

```bash
docker compose -f docker-compose-non-dev.yml up
```

<a id="option-4---boot-up-an-official-release"></a>

### Opção 4 — subir uma versão oficial

```bash
# Set the version you want to run
export TAG=5.0.0
# Fetch the tag you're about to check out (assuming you shallow-cloned the repo)
git fetch --depth=1 origin tag $TAG
# Could also fetch all tags too if you've got bandwidth to spare
# git fetch --tags
# Checkout the corresponding git ref
git checkout $TAG
# Fire up docker compose
docker compose -f docker-compose-image-tag.yml up
```

Aqui, a variável de ambiente TAG pode referenciar várias tags de versão, tags de SHA do Git e tags `master`.
Consulte a documentação relacionada a Docker para conhecer as tags existentes no
Docker Hub.

> **Nota:** nas opções 2 e 3, recomendamos fazer checkout da tag da versão no repositório git
> (ex.: `git checkout 5.0.0`) para resultados mais garantidos. Isso assegura que as configurações `docker-compose.*.yml`
> e os scripts montados de `docker/` estejam em sincronia com a imagem que você quer
> subir.

<a id="docker-compose-tips--configuration"></a>

## Dicas e configuração do `docker compose`

> **Cuidado:** todo o conteúdo de uma instância do Superset — gráficos, dashboards, usuários etc. — fica guardado
> no banco de metadados. Em produção, esse banco precisa de backup. A instalação padrão
> com docker compose guarda esses dados em um banco PostgreSQL dentro de um
> [volume](https://docs.docker.com/storage/volumes/) Docker, que não tem backup.
>
> Repetindo: **A INSTALAÇÃO COM DOCKER-COMPOSE NÃO ESTÁ PRONTA PARA PRODUÇÃO DE FÁBRICA.**

Você deve ver um fluxo de logs dos contêineres sendo iniciados na sua máquina. Quando
essa saída diminuir, você terá uma instância do Superset rodando localmente! Para evitar
a parede de texto nas próximas execuções, adicione a opção `-d` ao fim do comando `docker compose up`.

<a id="configuring-further"></a>

### Configurações adicionais

O que segue é para quem quer configurar como o Superset roda no Docker Compose; caso contrário,
pule para a próxima seção.

Você pode instalar pacotes Python adicionais e aplicar overrides de configuração seguindo os passos
descritos em [docker/README.md](https://github.com/apache/superset/tree/master/docker#configuration)

O `docker/.env` define as variáveis de ambiente padrão de todas as imagens Docker
usadas pelo `docker compose`, e o `docker/.env-local` pode ser usado para sobrescrever esses padrões.
O `docker/.env-local` também está no nosso `.gitignore`,
evitando que desenvolvedores corram o risco de commitar configurações potencialmente sensíveis no repositório.

Uma variável importante é `SUPERSET_LOAD_EXAMPLES`, que determina se o contêiner `superset_init`
vai popular dados e visualizações de exemplo no banco de metadados. Esses exemplos
ajudam a aprender e testar o Superset, mas são desnecessários para usuários experientes e
implantações de produção. O carregamento às vezes leva alguns minutos e bastante
CPU, então talvez você queira desabilitá-lo em um dispositivo com poucos recursos. Depois que os dados e
dashboards de exemplo estão nos bancos, as execuções seguintes do `superset_init` pulam o carregamento; rode
`SUPERSET_FORCE_LOAD_EXAMPLES=yes docker compose up` para recarregar os exemplos mesmo assim.

Para configurações mais avançadas ou dinâmicas, normalmente gerenciadas em um arquivo `superset_config.py`
no seu `PYTHONPATH`, isso pode ser feito fornecendo um
`docker/pythonpath_dev/superset_config_docker.py`, que é ignorado pelo git
(impedindo que você faça commit/push da sua configuração local para o repositório).
O mecanismo está em `docker/pythonpath_dev/superset_config.py`, onde você pode ver
que a lógica executa um `from superset_config_docker import *`

> **Nota:** usuários frequentemente querem conectar o Superset a outros bancos. Hoje, a forma mais fácil de
> fazer isso é modificar o arquivo `docker-compose-non-dev.yml` e adicionar o seu banco como um serviço do qual
> os outros serviços dependem (via `x-superset-depends-on`). Há quem tenha tentado definir
> `network_mode: host` nos serviços do Superset, mas isso geralmente quebra a instalação,
> porque a configuração depende do resolvedor DNS do Docker Compose para os nomes dos serviços.
> Se você tiver uma boa solução para isso, conte para nós!

> **Nota:** o Superset usa o [Scarf Gateway](https://about.scarf.sh/) para coletar dados de
> telemetria. Saber o número de instalações de cada versão do Superset orienta as
> decisões do projeto sobre patches e suporte de longo prazo. O Scarf remove informações pessoais
> identificáveis (PII) e fornece apenas estatísticas agregadas.
>
> Para desativar essa coleta para pacotes baixados pelo Scarf Gateway na sua instalação baseada em
> docker compose, edite a linha `x-superset-image:` nos arquivos `docker-compose.yml` e
> `docker-compose-non-dev.yml`, trocando `apachesuperset.docker.scarf.sh/apache/superset` por
> `apache/superset`, para baixar a imagem direto do Docker Hub.
>
> Para desativar o pixel de telemetria do Scarf, defina a variável de ambiente `SCARF_ANALYTICS` como `false` no
> seu arquivo `docker/.env`. Ela é lida em tempo de execução, então desativa o pixel na imagem pré-construída
> sem recompilar o frontend.

<a id="3-log-in-to-superset"></a>

## 3. Entre no Superset

A sua instância local do Superset também inclui um servidor Postgres para guardar dados e já vem
pré-carregada com alguns datasets de exemplo que acompanham o Superset. Acesse o Superset pelo
navegador em `http://localhost:8088`. Muitos navegadores hoje usam `https` por padrão — se
for o seu caso, garanta que está usando `http`.

Entre com o usuário e a senha padrão:

```bash
username: admin
```

```bash
password: admin
```

<a id="4-connecting-superset-to-your-local-database-instance"></a>

## 4. Conectando o Superset ao seu banco local

Ao rodar o Superset com `docker` ou `docker compose`, ele roda no próprio contêiner, como se
o Superset estivesse em uma máquina totalmente separada. Por isso, tentar conectar ao seu banco
local com o hostname `localhost` não funciona, já que `localhost` se refere ao contêiner em que
o Superset roda, e não à sua máquina host. Felizmente, o Docker oferece uma forma fácil
de acessar recursos de rede da máquina host de dentro de um contêiner, e vamos usar esse
recurso para conectar ao banco local.

As instruções aqui são para conectar ao PostgreSQL (rodando na sua máquina host) a partir do
Superset (rodando no seu contêiner). Outros bancos podem ter configurações um pouco diferentes,
mas a essência é a mesma e se resume a 2 passos:

1. **(Usuários de Mac podem pular este passo)** Configurar a instância local do PostgreSQL/banco para aceitar
   conexões públicas de entrada. Por padrão, o PostgreSQL só aceita conexões de
   `localhost` e, no Docker, a menos que você use `--network=host`, `localhost` se refere a endpoints
   diferentes na máquina host e no contêiner. Permitir que o PostgreSQL aceite
   conexões do Docker exige mudar uma linha nos arquivos `postgresql.conf` e
   `pg_hba.conf`; você encontra facilmente na web links específicos para seu SO / versão do PG.
   Para o Docker, basta liberar os IPs `172.0.0.0/8` em vez de `*`, mas, em todo
   caso, fica o _aviso_ de que fazer isso em um banco de produção _pode_ ter consequências desastrosas, pois
   você estará abrindo o banco para a internet pública.
1. Em vez de `localhost`, tente usar `host.docker.internal` (usuários de Mac, Ubuntu) ou `172.18.0.1`
   (usuários de Linux) como hostname ao conectar ao banco. É um detalhe interno do Docker
   — o que acontece é que, no Mac, o Docker Desktop cria uma entrada DNS para o
   hostname `host.docker.internal`, que resolve para o endereço correto da máquina host, enquanto
   no Linux isso não acontece (pelo menos por padrão). Se nenhum dos 2 hostnames funcionar,
   descubra o hostname exato a usar com `ifconfig` ou
   `ip addr show`, olhando o endereço IP da interface `docker0` que o
   Docker deve ter criado. Se você nem vê a interface `docker0`, tente (se necessário com sudo)
   `docker network inspect bridge` e veja se há uma entrada `"Gateway"`, anotando o endereço
   IP.

<a id="4-to-build-or-not-to-build"></a>

## 4. Fazer build ou não

Ao rodar `docker compose up`, o Docker constrói o que for necessário nos bastidores, mas
pode usar o cache do Docker se os assets já existirem. Rodar `docker compose build` antes de
`docker compose up`, ou o atalho equivalente `docker compose up --build`, garante que suas
imagens Docker correspondam à definição no repositório. Isso só vale para o arquivo principal
docker-compose.yml (padrão), e não para os métodos alternativos definidos acima.
