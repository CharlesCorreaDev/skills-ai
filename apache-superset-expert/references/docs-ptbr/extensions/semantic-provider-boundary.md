<a id="semantic-provider-readiness-and-failures"></a>

# Prontidão e falhas de provedores semânticos

<a id="schema-discovery"></a>

## Descoberta de schema

Os dois métodos de schema exigem os argumentos nomeados `transport` e `readiness`. Importe
`SemanticCredentialReadiness` de `superset_core.semantic_layers.config` (também
exportado por `superset_core.semantic_layers`). É um Enum simples, não uma string.

```python
@classmethod
def get_configuration_schema(
    cls, configuration: MyConfig | None = None, *,
    transport: ProviderTransport, readiness: SemanticCredentialReadiness,
) -> dict[str, Any]:
    schema: dict[str, Any] = MyConfig.model_json_schema()
    if readiness is not SemanticCredentialReadiness.RESOLVED:
        return schema
    if configuration is None or not configuration.password:
        return schema
    # Discover only after provider-specific required-field checks.
    # Use the supplied transport for any HTTP request.
    return schema
```

Aplique a mesma verificação positiva de identidade em `get_runtime_schema(configuration,
runtime_data=None, *, transport, readiness)`. Strings como `"resolved"`, booleanos
e objetos não relacionados não devem habilitar a descoberta. Um schema estático não deve fazer
nenhuma atividade de rede nem busca de credenciais, e não deve ecoar segredos em defaults/opções.
Prontidão não é configuração completa nem acesso autenticado/autorizado.
Os provedores continuam validando os campos obrigatórios e as sobrescritas de runtime da allowlist.
Um objeto de configuração vazio não tem segredos não resolvidos e é `RESOLVED`;
provedores com campos obrigatórios ainda precisam rejeitar configurações incompletas por conta própria.

O hospedeiro verifica os valores de prévia enviados antes que a validação parcial possa descartar um
campo não resolvido. Uma prévia não busca nem restaura segredos salvos. Os schemas de
runtime usam a conexão salva depois da verificação de acesso à camada existente. Só o hospedeiro
entende sua convenção de mascaramento; campos do payload do cliente nunca selecionam a
keyword de prontidão confiável. Chamadas de mascaramento estático e de fallback passam explicitamente
UNRESOLVED. Hospedeiros que usam o SDK diretamente devem fornecer um estado explícito usando suas próprias regras de resolução
de segredos, sem adotar a máscara do Superset.

Este é um upgrade coordenado da API de schema. Atualize todas as sobrescritas e chamadores diretos
junto com a fixação de versão do hospedeiro/core que contém transport e readiness; não há fallback
que tente de novo sem os argumentos de segurança. `SemanticLayer.from_configuration` também
ganha o parâmetro obrigatório, apenas nomeado, `transport: ProviderTransport`; atualize
as factories dos provedores e os chamadores diretos junto com a fixação do hospedeiro/core. Os parâmetros existentes
`cache_token`, `context` e `credentials` mantêm seus contratos.
Nenhum limite de parser SQL nem política de memo é adicionado ao SDK.

<a id="error-signals"></a>

## Sinais de erro

| Situação | Sinal | Comportamento do hospedeiro |
| --- | --- | --- |
| Intenção de consulta inválida ou não suportada | `SemanticQueryRejectedError` com um `SemanticQueryErrorCode` | Orientação acionável fixa, HTTP 400 |
| Falha de transporte | `ProviderRequestError` original do SDK | Sua mensagem sanitizada, HTTP 400 na consulta |
| Falha terminal de execução ou resultado inválido | `SemanticBackendError()` | Orientação genérica fixa de backend, HTTP 500 |
| Cobertura do resultado incompleta ou não verificável | `SemanticResultCompletenessError` | Orientação de completude existente; nunca sucesso parcial |

Use INVALID_QUERY para um payload de consulta rejeitado, inclusive erros de compilação da consulta.
Mantenha uma falha de cobertura de página de resultados separada da rejeição da consulta inicial/de polling.
Se um orçamento de recuperação impedir a prova de cobertura, mantenha a classificação de completude
do provedor; outros erros de transporte se propagam inalterados. Um status remoto de falha
não é cancelamento do Python. Preserve o fluxo de controle de segurança, OAuth e cancelamento.
Nunca tente de novo sem um filtro, nem retorne um resultado vazio/parcial como sucesso em caso de falha.
Falhas de transporte durante a preparação da consulta (incluindo construção do provedor e
descoberta de dimensões/métricas), o despacho e a preparação de valores de filtro usam a mesma
normalização segura. O `get_table` do MCP preserva seu envelope QueryError com
orientação segura do hospedeiro. Os endpoints de estrutura e schema da camada semântica mantêm
seus próprios contratos de resposta.

Lance erros/recusas de backend recém-traduzidos com `from None`; nunca coloque respostas do backend,
credenciais ou SQL no texto público deles. O hospedeiro valida os campos de falha/status do transporte
e reconstrói as mensagens com um rótulo de provedor recém-sanitizado.
Campos alterados e formatadores de subclasses não conseguem fornecer texto público; campos de transporte
malformados viram falhas genéricas de backend.

Falhas tipadas do SDK registram categorias de evento fixas, sem causas nem tracebacks.
Exceções inesperadas registram o tipo em ERROR e mantêm o traceback completo e a
cadeia de exceções em DEBUG, apenas no servidor. Mantenha esses logs de diagnóstico restritos
a operadores confiáveis: eles podem conter detalhes do provedor. As respostas públicas continuam sendo
uma orientação genérica fixa e não incluem a cadeia de exceções. A mesma política de logs
vale para o enriquecimento de schema, os schemas de runtime e a descoberta de estrutura.
