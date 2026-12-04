# API REST do Superset

> Tradução e adaptação de <https://superset.apache.org/developer-docs/api> (fonte: `docs/developer_docs/api.mdx`, branch `master` do repositório `apache/superset`).

O Superset expõe uma **API REST** abrangente que segue a [especificação OpenAPI](https://swagger.io/specification/). Use-a para interagir com o Superset de forma programática: automações, integrações e aplicações customizadas.

## Conteúdo desta seção

| Documento | O que tem |
|---|---|
| [autenticacao.md](autenticacao.md) | JWT (login/refresh), API keys, token CSRF, guest token para embedding |
| [rison-filtros-paginacao.md](rison-filtros-paginacao.md) | Como montar o parâmetro `q` (Rison/JSON), filtros, ordenação e paginação |
| [receitas.md](receitas.md) | Receitas comuns: dados de gráfico, SQL Lab, exportar/importar, embedding, RLS |
| [referencia/README.md](referencia/README.md) | **Referência completa** — 365 operações em 42 grupos, com parâmetros e respostas |
| [referencia/schemas.md](referencia/schemas.md) | Todos os modelos de dados (schemas) da API |
| **Exemplos de conexão** | [Python](exemplos/python.md) · [PHP](exemplos/php.md) · [Node.js](exemplos/nodejs.md) · [Go](exemplos/go.md) · [Rust](exemplos/rust.md) |

O código-fonte completo e executável de cada exemplo está em [`exemplos/codigo/`](exemplos/codigo/).

> **Dica:** toda instalação do Superset publica a própria especificação em `GET /api/v1/_openapi` e uma interface Swagger em `/swagger/v1` (quando `FAB_API_SWAGGER_UI = True` no `superset_config.py`). A especificação da sua versão é a fonte da verdade — endpoints marcados como novos aqui (Canvases, Widgets, Semantic Layers, versionamento) só existem em versões recentes.

---

## Autenticação — início rápido

A maioria dos endpoints exige autenticação via token JWT (ou API key).

```bash
# 1. Obter um token JWT
curl -X POST http://localhost:8088/api/v1/security/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin", "provider": "db"}'

# 2. Usar o access_token da resposta
curl -H "Authorization: Bearer SEU_ACCESS_TOKEN" \
  http://localhost:8088/api/v1/dashboard/
```

### Endpoints de segurança

| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/api/v1/security/csrf_token/` | Obter o token CSRF |
| `POST` | `/api/v1/security/guest_token/` | Obter um guest token (token de convidado) |
| `POST` | `/api/v1/security/login` | Login (retorna `access_token` e, opcionalmente, `refresh_token`) |
| `POST` | `/api/v1/security/refresh` | Renovar o `access_token` usando o `refresh_token` |

Detalhes, fluxo completo e boas práticas em [autenticacao.md](autenticacao.md).

---

## Segredos de conexão de banco de dados

As respostas de criação (`POST /api/v1/database/`) e de atualização (`PUT /api/v1/database/{pk}`) mascaram campos sensíveis em `result.masked_encrypted_extra` com `XXXXXXXXXX`, usando o mesmo mascaramento específico de cada engine que `GET /api/v1/database/{pk}/connection`. Os segredos enviados **continuam armazenados**. Reenviar os valores mascarados em uma atualização posterior preserva os segredos armazenados; envie valores novos para substituí-los.

## Identificadores de editores e visualizadores

Em requisições de criação/atualização de gráficos, dashboards, datasets e relatórios, prefira referências explícitas de principal em `editors`. Gráficos e dashboards também aceitam essas referências em `viewers`:

```json
{
  "editors": [
    {"type": "user", "id": 50},
    {"type": "group", "id": 7}
  ]
}
```

`type` seleciona o espaço de IDs: `user`, `role` ou `group` significam o ID do usuário, papel ou grupo correspondente. `subject` significa o ID interno de Subject. Os tipos são em minúsculas e os IDs explícitos devem ser inteiros positivos. O Superset resolve essas referências dentro do comando de escrita autorizado; quem chama não precisa de permissão para listar o diretório de Subjects. As permissões normais do ativo continuam valendo, assim como a proteção que impede que um usuário não admin remova o próprio acesso de edição. Um principal desconhecido falha na validação; nunca há fallback para o Subject com o mesmo número.

Inteiros "soltos" (formato legado) continuam sendo **IDs de Subject**, não IDs de usuário. Por exemplo, `{"editors": [50]}` identifica o Subject 50, que pode pertencer a um usuário diferente do User 50. O Superset não consegue inferir qual espaço de IDs o chamador pretendia só pelo número. **Não migre um script baseado em ID de usuário apenas renomeando o campo para `editors` e mantendo os inteiros** — use referências explícitas `user`. Esta adição é retrocompatível e não rejeita requisições legadas ambíguas.

Um `PUT` substitui a lista de editores/visualizadores enviada (respeitando as regras de autorretenção), incluindo concessões existentes a papéis/grupos. Inclua todo principal que deve manter o acesso. Omitir o campo preserva a lista atual; uma lista vazia mantém o comportamento existente de limpar/aplicar padrão. Referências explícitas e IDs de Subject podem ser combinados, mas usar referências explícitas em tudo deixa a intenção mais clara. Respostas `GET` continuam identificando editores/visualizadores por ID de Subject — elas **não** estão prontas para serem reenviadas como referências de escrita. Outras APIs baseadas em Subject mantêm seus contratos de entrada.

## Opções de densidade do box plot

A operação de pós-processamento `boxplot` pode incluir curvas de densidade junto às estatísticas já existentes. Adicione estas opções à entrada `post_processing` de uma consulta chart-data:

```json
{
  "operation": "boxplot",
  "options": {
    "groupby": ["region"],
    "metrics": ["income"],
    "whisker_type": "tukey",
    "density_points": 100,
    "density_bandwidth": 1.0
  }
}
```

`density_points` ativa a estimativa de densidade e deve ser um inteiro de 20 a 500. Omiti-lo ou defini-lo como `null` preserva a saída atual do box plot. `density_bandwidth` é um multiplicador finito de 0,1 a 5 sobre a largura de banda escolhida automaticamente (padrão 1,0). O estilo Violin do Box Plot envia 100 pontos e o valor selecionado de **Curve smoothness**; o estilo Box omite as duas opções.

Cada grupo e métrica ganha uma coluna `${metric}__density` contendo `[[valor, densidade], ...]`. A curva vai do mínimo ao máximo finitos observados, incluindo outliers, e sua área trapezoidal é 1. Nulos e observações não finitas são excluídos. Observações vazias produzem `[]`; observações constantes produzem `[[valor, 1.0]]`. Nenhuma coluna de contagem ou status é adicionada, e as estatísticas existentes mantêm seus valores. Métricas de densidade devem ser numéricas; métricas datetime e timedelta são rejeitadas.

## OAuth2 de bancos de dados

O callback OAuth2 de banco em `/api/v1/database/oauth2/` retorna HTTP 400 quando a autorização é negada ou quando o `state` do callback está ausente ou inválido. O texto de erro do provedor não é repassado na resposta; negações usam a mensagem "The OAuth2 provider denied the request". Reinicie o fluxo OAuth2 para tentar de novo.

Quando um banco rejeita um access token OAuth2, a conexão e a inspeção de metadados fazem **um** refresh forçado e tentam novamente. Reabrir uma conexão dentro dessa nova tentativa não dispara outra troca. Se o token substituto também for rejeitado, o Superset pede que o usuário faça login novamente.

## Form data do Explore (submissões HTML legadas)

Submissões de formulário HTML legadas para `POST /explore/` (incluindo a rota tipada `/explore/<datasource_type>/<datasource_id>/`) armazenam em cache a configuração do gráfico enviada e retornam um redirecionamento `303` para `/explore/?form_data_key=...`. Clientes devem seguir o redirecionamento com `GET`. As ações `saveas` e `overwrite` continuam usando seus handlers de salvamento.

---

## Grupos de endpoints

| Grupo | Endpoints | Para que serve |
|---|---|---|
| [Dashboards](referencia/dashboards.md) | 37 | CRUD, embedding, favoritos, exportação (YAML/Excel), versões |
| [Gráficos](referencia/charts.md) | 27 | CRUD, dados (`/chart/data`), screenshots, versões |
| [Datasets](referencia/datasets.md) | 28 | CRUD, colunas/métricas, refresh, versões |
| [Bancos de dados](referencia/database.md) | 34 | Conexões, schemas, tabelas, upload, OAuth2 |
| [Canvases](referencia/canvases.md) | 22 | Nova superfície de layout com rascunhos e versões |
| [Widgets](referencia/widgets.md) | 7 | Widgets usados em canvases |
| [SQL Lab](referencia/sql-lab.md) | 7 | Executar, estimar, formatar SQL e exportar CSV |
| [Consultas](referencia/queries.md) | 17 | Histórico de consultas e consultas salvas |
| [Agendamentos de relatório](referencia/report-schedules.md) | 16 | Alertas e relatórios |
| [Tags](referencia/tags.md) · [Temas](referencia/themes.md) · [Anotações](referencia/annotation-layers.md) · [CSS](referencia/css-templates.md) | 15 · 15 · 14 · 8 | Organização e customização |
| [Camadas semânticas](referencia/semantic-layers.md) · [Views semânticas](referencia/semanticviewrestapi.md) | 11 · 5 | Integração com camadas semânticas externas |
| [Segurança](referencia/security.md), [Papéis](referencia/security-roles.md), [Usuários](referencia/security-users.md), [Grupos](referencia/security-groups.md), [RLS](referencia/row-level-security.md)… | — | Autenticação e controle de acesso |
| [Importação/exportação](referencia/import-export.md), [Cache](referencia/cacherestapi.md), [Logs](referencia/logrestapi.md) | — | Administração |

Lista completa: [referencia/README.md](referencia/README.md).

## Recursos adicionais

- [Post no blog: Superset REST API](https://preset.io/blog/2020-10-01-superset-api/) (inglês)
- [Accessing APIs with Superset](https://preset.io/blog/accessing-apis-with-superset/) (inglês)
