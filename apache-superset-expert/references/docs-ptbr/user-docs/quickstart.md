# Início rápido

**Pronto para experimentar o Apache Superset?** Este guia de início rápido ajuda você a
colocar o Superset para rodar na sua máquina em **3 passos simples**. Ele
pressupõe que você tem o [Docker](https://www.docker.com),
o [Docker Compose](https://docs.docker.com/compose/) e o
[Git](https://git-scm.com/) instalados.

> ⚠️ **Cuidado:** embora recomendemos o `Docker Compose` para um início rápido em ambientes do tipo sandbox
> e outros casos de desenvolvimento, **não
> recomendamos essa configuração para produção**. Para isso, consulte
> a página [Instalando no Kubernetes](../admin-docs/installation/kubernetes.md).

<a id="1-get-superset"></a>

### 1. Obtenha o Superset

```bash
git clone https://github.com/apache/superset
```

<a id="2-start-the-latest-official-release-of-superset"></a>

### 2. Inicie o release oficial mais recente do Superset

```bash
# Enter the repository you just cloned
$ cd superset

# Set the repo to the state associated with the latest official version
$ git checkout tags/6.0.0

# Fire up Superset using Docker Compose
$ docker compose -f docker-compose-image-tag.yml up
```

Isso pode levar um tempo, pois o Docker Compose vai baixar as imagens
de contêiner e carregar alguns exemplos. Quando todos os contêineres
estiverem baixados e a saída se estabilizar, você já pode entrar.

⚠️ Se aparecer uma mensagem de erro como `validating superset\docker-compose-image-tag.yml: services.superset-worker-beat.env_file.0 must be a string`, você precisa atualizar sua versão do `docker-compose`.
Observe que o `docker-compose` está a caminho da descontinuação; use `docker compose`.

<a id="3-log-into-superset"></a>

### 3. Entre no Superset

Agora acesse [http://localhost:8088](http://localhost:8088) e entre com a conta padrão criada:

```bash
username: admin
password: admin
```

A página Home personalizada exige login. Abrir a Home a partir da página de login
ou de um dashboard público redireciona você primeiro para a página de login.

<a id="-congratulations-superset-is-now-up-and-running-on-your-machine-"></a>

#### 🎉 Parabéns! O Superset está rodando na sua máquina! 🎉

<a id="wrapping-up"></a>

### Encerrando

Quando terminar de usar o Superset, você pode parar e excluir o ambiente como qualquer outro ambiente de contêineres:

```bash
docker compose down
```

> 💡 **Dica:** você pode usar o mesmo ambiente mais de uma vez, pois o Superset persiste os dados localmente. Porém, garanta que todos os
> processos sejam parados corretamente com o comando `stop` do Docker Compose. Assim você evita corrupção e/ou perda de dados.

<a id="whats-next"></a>

## E agora?

A partir daqui, você pode:

- [Criar seu primeiro dashboard](using-superset/creating-your-first-dashboard.md)
- [Conectar a um banco de dados](https://superset.apache.org/user-docs/databases/)
- [Usar o Docker Compose](../admin-docs/installation/docker-compose.md)
- [Configurar o Superset](../admin-docs/configuration/configuring-superset.md)
- [Instalar no Kubernetes](../admin-docs/installation/kubernetes.md)

Ou simplesmente explorar a [documentação](README.md)!

**Recursos**

- [Vídeo: Superset em 2 minutos](https://www.youtube.com/watch?v=AqousXQ7YHw)
- [Vídeo: Superset 101](https://www.youtube.com/watch?v=mAIH3hUoxEE)
- [Tutorial: criando seu primeiro dashboard](using-superset/creating-your-first-dashboard.md)
