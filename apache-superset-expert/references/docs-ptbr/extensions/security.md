<a id="security"></a>

# Segurança

Por padrão, as extensões ficam desabilitadas e precisam ser habilitadas explicitamente com a feature flag `ENABLE_EXTENSIONS`. As extensões nativas fazem parte do código do Superset e seguem os mesmos padrões de segurança e processos de revisão do resto da aplicação.

Para extensões externas, os administradores são responsáveis por avaliar e verificar a segurança de qualquer extensão que decidam instalar, assim como fariam ao instalar pacotes de terceiros do NPM ou do PyPI. Neste momento, todas as extensões rodam no mesmo contexto da aplicação hospedeira, sem sandbox adicional. Ou seja, extensões externas podem afetar a segurança e o desempenho de um ambiente Superset da mesma forma que qualquer outra dependência instalada.

Planejamos introduzir no futuro um modelo opcional de execução em sandbox para extensões (como parte de um SIP adicional). Até lá, os administradores devem ter cautela e seguir boas práticas ao escolher e implantar extensões de terceiros. Um diretório de extensões da comunidade está disponível na página [Extensões da comunidade](./registry.md). Observe que essas extensões não são verificadas pelo projeto Apache Superset — os administradores devem avaliar cada extensão antes da instalação.

**Quaisquer vulnerabilidades de desempenho ou segurança introduzidas por extensões externas devem ser reportadas diretamente ao autor da extensão, e não como vulnerabilidades do Superset.**

Quaisquer preocupações de segurança relativas às extensões nativas (incluídas no monorepo do Superset) devem ser reportadas à lista de e-mails de segurança do Superset, para triagem e resolução pelos mantenedores.
