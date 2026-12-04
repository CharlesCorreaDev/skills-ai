<a id="upgrading-superset"></a>

# Atualizando o Superset

## Docker Compose

Primeiro, desligue os contêineres em execução no Docker Compose:

```bash
docker compose down
```

Depois, atualize via git a pasta que espelha o repositório `superset`:

```bash
git pull origin master
```

Em seguida, reinicie os contêineres; as imagens Docker alteradas serão baixadas automaticamente:

```bash
docker compose up
```

<a id="updating-superset-manually"></a>

## Atualizando o Superset manualmente

Para atualizar o Superset em uma instalação nativa, rode os comandos:

```bash
pip install apache_superset --upgrade
```

<a id="upgrading-the-metadata-database"></a>

## Atualizando o banco de metadados

Migre o banco de metadados rodando:

```bash
superset db upgrade
superset init
```

Embora atualizar o Superset não deva excluir seus gráficos e dashboards, recomendamos seguir as boas
práticas e fazer backup do banco de metadados antes de atualizar. Antes de atualizar a produção,
recomendamos atualizar um ambiente de homologação (staging) e, por fim, atualizar a produção fora do horário de pico.

<a id="breaking-changes"></a>

## Mudanças incompatíveis (breaking changes)

Para a lista detalhada de mudanças incompatíveis e notas de migração de cada versão, veja o
[UPDATING.md](https://github.com/apache/superset/blob/master/UPDATING.md).

Esse arquivo documenta mudanças que quebram compatibilidade e orienta a migração entre
versões principais, incluindo:

- Mudanças de configuração
- Mudanças na API
- Migrações de banco
- Recursos descontinuados
