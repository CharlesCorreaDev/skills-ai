<a id="save-configuration-and-reload-metadata"></a>

# Salvar a configuração e recarregar metadados

Salvar a configuração de uma camada semântica incrementa o `cache_version` dela no banco
de metadados, na mesma transação, inclusive quando a configuração não
mudou. Atualizações só da descrição não mudam a versão. Salvamentos que falham
fazem rollback da configuração e da versão. O `configuration_version` continua
identificando o formato da configuração, independentemente da invalidação de cache.

Para mudanças apenas no upstream, abra o editor de configuração da camada salva e selecione
**Reload metadata**. Edições não salvas precisam ser salvas ou descartadas antes. A ação
limpa a geração de cache do hospedeiro, mostra **Cache cleared; reload to fetch metadata**
e fecha o editor. Recarregue a aba do Explore ou do dashboard afetada para buscar os
metadados, usando as proteções existentes do navegador contra perda de alterações não salvas. Salvar mantém
seu comportamento normal de fechar e atualizar; recarregue a aba afetada depois também.

`POST /api/v1/semantic_layer/<uuid>/clear_cache` aceita apenas `{}`. Exige
`can_write` em `SemanticLayer`, acesso àquela camada e autoridade para modificar a conexão
(`current_user_can_modify_object`). Convidados e usuários que só podem editar views
não conseguem limpar uma conexão. Sucesso significa que o incremento no banco foi efetivado; a operação
não faz descoberta no provedor nem atesta a saúde do upstream. Uma falha de leitura
posterior é separada de um Save ou clear bem-sucedido.

<a id="provider-sdk-contract"></a>

## Contrato do SDK para provedores

Os provedores implementam uma única factory, invocada antes da descoberta antecipada:

```python
@classmethod
def from_configuration(
    cls, configuration: dict[str, Any], *, cache_token: str,
    context: SemanticExecutionContext, transport: ProviderTransport,
    credentials: SemanticCredentials | None = None,
) -> SemanticLayer:
    ...
```

O contexto e o canal reservado de credenciais estão descritos no
[contrato de execução](extensions/extension-points/semantic-layers.md#contexto-de-execução). O hospedeiro captura um UUID de camada com escopo de banco/workspace e uma versão
uma vez por sessão de metadados (a sessão comum de requisição/tarefa); essa é a
**geração de metadados** da camada, passada aos provedores como `cache_token`. O namespace é
um digest opaco da identidade durável da instalação armazenada no banco de metadados
ativo, e não seu endereço de conexão. Aliases de host, portas de proxy/padrão, aliases
de banco, credenciais, adaptadores de driver, opções de consulta da conexão e `SECRET_KEY`
não o afetam. `SEMANTIC_LAYER_CACHE_NAMESPACE`, quando não vazio, substitui essa
identidade por um nome de workspace globalmente único fornecido pelo operador. Configure-o
ao compartilhar um banco de metadados entre tenants ou ao clonar um banco para um
workspace isolado: um clone completo também copia a identidade da instalação. Um chamável
pode retornar o workspace ativo, mas os contextos web, Celery e MCP
precisam resolver o mesmo valor para o mesmo workspace. O hospedeiro o captura
uma vez por camada por sessão. Uma sessão de metadados não deve abranger vários workspaces. Nenhuma URL
ou credencial é exposta no token.

Trocar do padrão derivado do endereço causa um cache miss único nos
resultados de camadas semânticas após o deploy. Atualize os processos web, worker e MCP
juntos, para que usem o mesmo esquema de chaves. Um namespace explícito existente mantém
seu esquema de chaves. Depois de restaurar um backup, limpe os caches remanescentes ou troque o
namespace explícito, para evitar a reutilização de gerações capturadas antes da restauração.

Provedores com caches de metadados locais ao processo precisam incluir o token fornecido
junto com o escopo existente de endpoint, credencial, papel e view **antes** de
qualquer busca em dicionário ou descoberta antecipada. As views do SDK que eles retornam ecoam o
token sob o qual foram descobertas em `metadata_cache_token`; nunca rerrotule
membros já em cache com um token posterior. Helpers de schema de runtime que recebem
a configuração da camada também precisam preservar a identidade da operação. Mantenha
as expirações existentes e remova as gerações de dicionário aposentadas para limitar a memória.
Provedores sem caches de metadados locais podem simplesmente repassar o token; isso não
limpa caches do fornecedor nem do servidor do warehouse.
Até que um provedor respeite o token da factory em seus caches, ele não pode
prometer suporte completo à recarga de metadados. A adoção pelo provedor precisa acompanhar o
deploy do hospedeiro para uma invalidação completa.

As chaves de cache de resultados, de fontes de anotação, de compatibilidade e de sugestão de valores do hospedeiro
incluem a geração capturada (`SemanticView.metadata_generation` na view ORM do
hospedeiro), preservando as demais dimensões da chave. O `metadata_cache_token` da view do SDK
é apenas o eco do provedor e nunca entra nas chaves dos caches do hospedeiro.
Os caches de contenção também devem usar a geração do hospedeiro na chave, opcionalmente
junto com o token do provedor; a view ORM do hospedeiro também a expõe como
`metadata_cache_token` para essa integração. Uma view de SDK legada pode retornar
`None`; isso não deve desabilitar a invalidação no hospedeiro. Os tokens dos provedores mantêm seu
contrato existente `str | None`. A integração com a contenção é acompanhada
em [#42760](https://github.com/apache/superset/pull/42760).

Entradas antigas expiram normalmente. Recarregar a página limpa as promises de estrutura do navegador e
reidrata o estado do Explore. Recarregar não cria/exclui views salvas, não amplia
allow-lists, não reescreve seleções de gráficos nem executa gráficos automaticamente. Membros
removidos produzem erros de validação comuns.

Uma busca em andamento durante um clear pode repovoar uma entrada obsoleta; limpe de novo se
necessário. As chaves capturadas normalmente mantêm essa entrada sob a versão antiga. Não
há publicação coordenada, barreira (fencing), polling, revalidação nem garantia de que
todos os workers enxerguem um catálogo upstream idêntico. Respostas já em andamento
não são recolhidas.
