<a id="provider-http-transport"></a>

# Transporte HTTP do provedor

O Superset fornece um `ProviderTransport` aos provedores de camada semântica. Isso mantém
a política de HTTP no hospedeiro e permite que uma extensão use o mesmo SDK em hospedeiros diferentes.
Os provedores importam apenas `superset_core` para essa capacidade, nunca helpers HTTP do hospedeiro.

<a id="accept-the-capability"></a>

## Aceite a capacidade

Os seguintes pontos de entrada de `SemanticLayer` exigem o argumento nomeado `transport=`:

- `from_configuration(configuration, *, cache_token, context, transport, credentials=None)`
- `get_configuration_schema(configuration=None, *, transport, readiness)`
- `get_runtime_schema(configuration, runtime_data=None, *, transport, readiness)`

Mantenha-o na camada construída e repasse-o às views e aos helpers de descoberta.
Ele é separado do `SemanticExecutionContext` e não muda a identidade de memo nem de
cache. A descoberta de schema estático continua recebendo a capacidade; os provedores não devem
fazer descoberta remota quando nenhuma configuração validada foi fornecida.

<a id="set-budgets-for-a-logical-operation"></a>

## Defina orçamentos para uma operação lógica

```python
import time

from superset_core.semantic_layers.transport import (
    ProviderResponse, ProviderTransport, RequestBudget,
)


def fetch_catalog(transport: ProviderTransport, endpoint: str) -> ProviderResponse:
    budget: RequestBudget = RequestBudget(
        deadline=time.monotonic() + 10.0, max_bytes=4 * 1024 * 1024,
    )
    return transport.request("Example", "GET", endpoint, budget=budget)
```

`deadline` é um tempo monotônico absoluto neste processo, não um timestamp de relógio.
Reutilize esse deadline entre páginas, redirecionamentos e tentativas de polling. O
`max_bytes` de cada chamada limita o corpo da resposta dela. Um callback opcional `consume(size)` recebe
os tamanhos dos chunks antes da verificação do limite por chamada, para que o provedor possa controlar um
orçamento compartilhado da operação. Use uma exceção específica do provedor quando esse orçamento compartilhado
se esgotar.

DNS, conexão, TLS, cabeçalhos e leitura do corpo compartilham o deadline. Uma resposta com timeout ou
truncada nunca é retornada como sucesso. A resolução usa no máximo oito
workers compartilhados e no máximo oito submissões pendentes. Na capacidade máxima, novas
resoluções falham imediatamente com `TIMEOUT`. Um chamador para de esperar no seu deadline,
mas sua submissão continua ocupando capacidade até o worker concluí-la. Um resolvedor do SO
já em execução não pode ser cancelado; esse limite não recupera workers travados. Sockets conectados são interrompidos por um único
agendador compartilhado, iniciado sob demanda. Nenhum dos componentes inicia na importação do módulo.

<a id="responses-and-errors"></a>

## Respostas e erros

`ProviderResponse` contém os bytes completos e limitados do corpo, cabeçalhos imutáveis
sem diferenciar maiúsculas/minúsculas, o status e a URL final. Seu `json()` usa a biblioteca padrão;
erros de decodificação JSON continuam sendo erros do provedor, não do transporte.

O hospedeiro só retorna respostas 2xx. `ProviderRequestError.failure` identifica
`INVALID_URL`, `REFUSED`, `UNREACHABLE`, `TIMEOUT`, `TOO_LARGE`,
`UNSUPPORTED_ENCODING` ou `HTTP_STATUS`. Em `HTTP_STATUS`, `status` contém o
código de status. Essas são falhas de transporte, e não recusas deliberadas de consulta. Nunca
registre em log URLs, credenciais, valores de consulta ou payloads de resposta ao tratá-las.
Erros e logs incluem o nome de exibição do provedor. Passe um rótulo constante como
`MetricFlow` ou `dbt Semantic Layer`, nunca valores de endpoint ou de configuração.
Os rótulos devem começar com uma letra ou dígito ASCII e conter apenas letras ASCII,
dígitos, espaços, underscores ou hífens, até 64 caracteres. Outros rótulos recaem
em `Provider`; rótulos válidos têm os espaços finais removidos. Rótulos que não são string
também usam esse fallback, sem converter o objeto fornecido em string.

O transporte envia `Accept-Encoding: identity` e recusa outras codificações de resposta.
Corpos de respostas não 2xx não são lidos. Os logs contêm apenas o nome sanitizado do provedor, o status e a categoria
da falha. GET pode seguir no máximo três redirecionamentos dentro do mesmo esquema, hostname
e porta efetiva. Outros redirecionamentos falham com `HTTP_STATUS` sem ler seus
corpos. Redirecionamentos não reiniciam o deadline. Não há novas tentativas automáticas.

<a id="destination-policy"></a>

## Política de destinos

URLs com userinfo (`https://user:password@host/`) são recusadas como
`INVALID_URL`, tanto na requisição inicial quanto em redirecionamentos. Forneça as credenciais
pelos cabeçalhos da requisição.

Por padrão, só são permitidos endpoints HTTPS cujas respostas de DNS sejam todas públicas.
O hospedeiro aplica sua política compartilhada `is_safe_ip`, incluindo faixas IPv6 especiais.
Ele se conecta diretamente a um endereço numérico verificado, sem resolver de novo,
preservando o hostname original para o SNI do TLS e a verificação do certificado.

Os operadores podem definir `SEMANTIC_LAYER_ALLOW_INTERNAL_HOSTS = True` no
`superset_config.py` para permitir endereços privados e HTTP para esses provedores.
Essa configuração não muda a política de OAuth nem de webhooks. Ela nunca desabilita orçamentos,
verificação TLS nem restrições de redirecionamento. As duas configurações ignoram variáveis de proxy
do ambiente e nunca obtêm credenciais do `.netrc`. Configure um endpoint de provedor
acessível em vez de depender de um proxy.
No modo allow-internal, `REQUESTS_CA_BUNDLE` (ou `CURL_CA_BUNDLE` como fallback)
pode fornecer o bundle de CAs confiáveis para endpoints TLS privados. A verificação de certificado e de
hostname continua habilitada. A política padrão ignora as duas variáveis.
Não há opt-out por usuário; operadores confiáveis controlam a configuração.

<a id="use-a-fake-in-provider-tests"></a>

## Use um fake nos testes do provedor

Um fake precisa respeitar o mesmo contrato de 2xx-ou-erro. Um fake mínimo com resposta fixa:

```python
import time
from collections.abc import Callable, Mapping
from typing import Any

from superset_core.semantic_layers.transport import (
    ProviderRequestError, ProviderRequestFailure, ProviderResponse,
    ProviderTransport, RequestBudget,
)


class FakeTransport(ProviderTransport):
    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []

    def request(
        self, provider: str, method: str, url: str, *, budget: RequestBudget,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, Any] | None = None, json: Any = None,
        consume: Callable[[int], None] | None = None,
    ) -> ProviderResponse:
        if time.monotonic() >= budget.deadline:
            raise ProviderRequestError(ProviderRequestFailure.TIMEOUT)
        self.calls.append((method, url))
        body: bytes = b'{"metrics": []}'
        if consume is not None:
            consume(len(body))
        if len(body) > budget.max_bytes:
            raise ProviderRequestError(ProviderRequestFailure.TOO_LARGE)
        if time.monotonic() >= budget.deadline:
            raise ProviderRequestError(ProviderRequestFailure.TIMEOUT)
        return ProviderResponse(200, {"Content-Type": "application/json"}, body, url)
```

Adicione falhas específicas de cada fixture lançando `ProviderRequestError`, em vez de
retornar um `ProviderResponse` não 2xx. Mantenha as credenciais fora das chamadas registradas.

Os hooks de schema também exigem o [sinal de prontidão de credenciais](semantic-provider-boundary.md) normalizado pelo hospedeiro. Erros de transporte mantêm seu texto seguro na fronteira da consulta; os provedores não devem substituí-los por um erro genérico de backend.
