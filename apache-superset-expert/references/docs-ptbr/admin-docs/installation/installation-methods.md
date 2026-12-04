<a id="installation-methods"></a>

# Métodos de instalação

Como você deve instalar o Superset? Aqui está uma comparação das opções. Ajuda ter lido antes a página de [Arquitetura](architecture.md) para entender os diferentes componentes do Superset.

O dilema fundamental é entre você mesmo fazer mais trabalho de detalhe ou usar um caminho de implantação mais complexo que cuida desses detalhes.

## [Docker Compose](docker-compose.md)

**Resumo:** aproveita a conteinerização e continua mais simples que o Kubernetes. É a melhor forma de experimentar o Superset; também é útil para desenvolver e contribuir com o Superset.

Se não for só para demonstração, você precisará de um conhecimento moderado de Docker para customizar a implantação e evitar alguns riscos. Mesmo totalmente otimizado, não é um método tão robusto quanto o Kubernetes para implantações de produção em larga escala.

Você mantém um arquivo superset-config.py e um docker-compose.yml. O Docker Compose sobe todos os serviços necessários — a aplicação Superset, um banco de metadados Postgres, cache Redis, worker e beat do Celery. Eles são conectados entre si automaticamente.

**Responsabilidades**

Você precisa fazer backup do banco de metadados. Isso pode significar fazer backup do serviço rodando como contêiner Docker e do seu volume; o ideal é rodar o Postgres como serviço fora desse contêiner e fazer backup desse serviço.

Você também precisa estender a imagem Docker do Superset. A partir da 7.0.0, a imagem padrão (ex.: as tags `latest` e `<version>`) inclui os drivers para banco de metadados Postgres ou MySQL e o navegador headless necessário para Alertas e Relatórios, mas você ainda precisa instalar o driver do seu data warehouse.

O ideal é construir sua própria imagem do Superset estendendo a imagem padrão, com o que a sua implantação precisa. Veja [Construindo sua própria imagem Docker de produção](docker-builds.md#building-your-own-production-docker-image).

## [Kubernetes (K8s)](kubernetes.md)

**Resumo:** é a forma recomendada de implantar uma instância de produção do Superset, mas exige mais conhecimento — alguém que conheça Kubernetes.

Você implanta o Superset em um cluster K8s. O método recomendado é o [Apache Superset Kubernetes Operator](https://apache.github.io/superset-kubernetes-operator/) oficial. O Helm chart incluído no repositório está descontinuado e não é recomendado para novas implantações.

Uma implantação K8s pode escalar para cima e para baixo conforme o uso e fazer atualizações graduais (rolling updates) sem indisponibilidade — recursos valorizados por implantações grandes.

**Responsabilidades**

Você precisa construir sua própria imagem Docker e fazer backup do banco de metadados, ambos como descrito no Docker Compose acima. Também precisa configurar os recursos do Superset no operator e implantar e manter o cluster Kubernetes.

## [PyPI (Python)](pypi.md)

**Resumo:** é o único método que não exige conhecimento de contêineres. É o que exige mais trabalho manual para implantar, conectar e manter cada componente.

Você instala o Superset como pacote Python e o roda assim, fornecendo seu próprio banco de metadados. O Superset tem documentação sobre essa forma de instalação, mas ela é atualizada com pouca frequência.

Se quiser cache, você configura Redis ou RabbitMQ. Se quiser Alertas e Relatórios, configura o Celery.

**Responsabilidades**

Você precisa colocar os serviços dos componentes para rodar e se comunicar entre si. Precisa organizar os backups do banco de metadados.

Ao atualizar, precisa gerenciar o ambiente do sistema e os pacotes e garantir que todos os componentes tenham dependências funcionais.
