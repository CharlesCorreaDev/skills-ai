# Domínios disponíveis

> Tag OpenAPI original: `Available Domains` — 1 endpoint(s).

Domínios disponíveis para a instância (domain sharding).

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/available_domains/`](#get-api-v1-available-domains) | Obter todos os domínios disponíveis |

---

<a id="get-api-v1-available-domains"></a>

## GET /api/v1/available_domains/

**Obter todos os domínios disponíveis**

<sub>Original: _Get all available domains_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`AvailableDomainsSchema`](schemas.md#availabledomainsschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |

