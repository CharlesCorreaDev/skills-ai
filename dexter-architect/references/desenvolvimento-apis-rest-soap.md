# Desenvolvimento de APIs — REST, SOAP, GraphQL, gRPC

> **Objetivo:** Guia prático para design, implementação, segurança, versionamento e observabilidade de APIs em ambientes enterprise.

---

## 🎯 Princípios de Design de API

| Princípio | Descrição |
|---|---|
| **Design First** | Contrato (OpenAPI/Swagger) antes do código |
| **Consumer First** | API pensada para quem consome, não para quem implementa |
| **Consistência** | Padrões únicos: naming, erros, paginação, versionamento |
| **Evolutividade** | Versionamento sem breaking changes desnecessários |
| **Segurança by Default** | AuthZ/AuthN, rate limiting, validação, audit log |
| **Observabilidade** | Logs estruturados, métricas, traces, SLA/SLO |

---

## 🌐 REST API — Design e Boas Práticas

### Convenções de Naming
| Recurso | Padrão | Exemplo |
|---|---|---|
| **Coleção** | plural, kebab-case | `/api/v1/orders`, `/api/v1/order-items` |
| **Recurso único** | plural + ID | `/api/v1/orders/{orderId}` |
| **Sub-recurso** | aninhado (máx 2 níveis) | `/api/v1/orders/{orderId}/items` |
| **Ações não-CRUD** | verbo + substantivo (sub-resource) | `POST /orders/{id}/cancel` |
| **Query params** | snake_case | `?page=1&per_page=20&status=pending` |

### HTTP Methods Semânticos
| Método | Uso | Idempotente | Body |
|---|---|---|---|
| `GET` | Leitura | ✅ | Não |
| `POST` | Criação | ❌ | Sim |
| `PUT` | Substituição total | ✅ | Sim |
| `PATCH` | Atualização parcial | ❌ | Sim |
| `DELETE` | Exclusão | ✅ | Não |
| `HEAD` | Metadados apenas | ✅ | Não |
| `OPTIONS` | Capacidades/permissões | ✅ | Não |

### Status Codes Essenciais
| Código | Significado | Quando Usar |
|---|---|---|
| `200` | OK | GET, PUT, PATCH sucesso |
| `201` | Created | POST sucesso (retorna recurso + Location) |
| `204` | No Content | DELETE, PUT/PATCH sem body retorno |
| `400` | Bad Request | Validação falhou, body inválido |
| `401` | Unauthorized | Token ausente/inválido/expirado |
| `403` | Forbidden | Token válido mas sem permissão |
| `404` | Not Found | Recurso não existe |
| `409` | Conflict | Conflito de estado (ex: duplicate key) |
| `422` | Unprocessable Entity | Validação semântica falhou |
| `429` | Too Many Requests | Rate limit excedido |
| `500` | Internal Server Error | Erro inesperado (log + correlation ID) |
| `503` | Service Unavailable | Manutenção, circuito aberto |

### Estrutura de Resposta Padronizada
```json
// Sucesso (200, 201)
{
  "data": { "id": "123", "status": "confirmed" },
  "meta": { "timestamp": "2024-01-15T10:30:00Z", "version": "1.0" }
}

// Erro (4xx, 5xx)
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Dados de entrada inválidos",
    "details": [
      { "field": "email", "code": "INVALID_FORMAT", "message": "Email inválido" }
    ]
  },
  "meta": { "timestamp": "2024-01-15T10:30:00Z", "correlation_id": "req-abc123" }
}
```

### Paginação Padrão
```json
// Request
GET /api/v1/orders?page=2&per_page=20&sort=-created_at&status=confirmed

// Response
{
  "data": [...],
  "pagination": {
    "page": 2,
    "per_page": 20,
    "total": 150,
    "total_pages": 8,
    "has_next": true,
    "has_prev": true
  }
}
```

### Versionamento
| Estratégia | Exemplo | Prós | Contras |
|---|---|---|---|
| **URL Path** | `/api/v1/orders` | Explícito, cacheável | Quebra clientes em major |
| **Header** | `Accept: application/vnd.api.v1+json` | Limpo, flexível | Menos visível |
| **Query Param** | `?version=1` | Simples | Não cacheável bem |

> **Recomendação:** URL Path (`/api/v1/`) para major versions; Header para negocição de conteúdo.

---

## 📦 SOAP API — Quando e Como

### Quando Usar SOAP
| Cenário | Justificativa |
|---|---|
| **Contrato rígido** (WSDL obrigatório) | Integração B2B, bancário, gov |
| **WS-Security** (assinatura, criptografia, SAML) | Compliance rigoroso |
| **Transações ACID distribuídas** | WS-AtomicTransaction |
| **Contrato first obrigatório** | Governança rígida, validação schema |

### Boas Práticas SOAP
| Prática | Descrição |
|---|---|
| **Document/Literal Wrapped** | Estilo preferido (vs RPC/Encoded) |
| **Schema First** | XSD primeiro, código depois |
| **Namespaces** | Únicos, versionados (`http://empresa.com/schema/v1`) |
| **Faults Padronizados** | `soap:Fault` com `faultcode`, `faultstring`, `detail` |
| **MTOM/XOP** | Para anexos/binários grandes |
| **WS-Addressing** | Para roteamento assíncrono/callback |

---

## 🔄 GraphQL — Quando e Como

### Quando Usar GraphQL
| Cenário | Justificativa |
|---|---|
| **Múltiplos clientes** (web, mobile, terceiros) | Cada um pede o que precisa |
| **Dados altamente relacionais** | Evita over/under-fetching |
| **Evolução rápida de frontend** | Schema evolui sem versionar endpoints |
| **Aggregação de múltiplas fontes** | Gateway único (BFF pattern) |

### Boas Práticas GraphQL
| Prática | Descrição |
|---|---|
| **Schema First** | SDL primeiro, resolvers depois |
| **Naming** | `camelCase` campos, `PascalCase` types, `UPPER_CASE` enums |
| **Pagination** | Relay-style (`first`, `after`, `edges`, `node`, `pageInfo`) |
| **Error Handling** | `errors` array no response, nunca `null` no data |
| **Complexity Analysis** | Limitar profundidade/custo da query |
| **Persisted Queries** | Hash da query no cliente, só hash na rede |

---

## 🚀 gRPC — Alta Performance Interno

### Quando Usar gRPC
| Cenário | Justificativa |
|---|---|
| **Microserviços internos** | Baixa latência, contrato binário |
| **Streaming** (bidirecional, server/client) | Real-time, logs, metrics |
| **Polyglot** | Múltiplas linguagens (protobuf) |
| **Performance crítica** | 5-10x mais rápido que REST JSON |

### Boas Práticas gRPC
| Prática | Descrição |
|---|---|
| **Proto3** | Sintaxe moderna, JSON mapping nativo |
| **Versionamento** | Package versionado (`package api.v1;`) |
| **Naming** | `snake_case` fields, `PascalCase` messages/services |
| **Deadlines/Timeouts** | Sempre definir `context.WithTimeout` |
| **Interceptors** | Auth, logging, metrics, tracing, retry |
| **Health Checking** | `grpc.health.v1.Health/Check` |

---

## 🔐 Segurança de API

### Autenticação e Autorização
| Método | Uso | Implementação |
|---|---|---|
| **Bearer Token (JWT)** | Stateless, microservices | RS256, JWKS rotation, claims validação |
| **API Key** | Server-to-server, parceiros | Hash no DB, rotation, scopes |
| **mTLS** | Zero-trust, service mesh | Certificados mútuos, SPIFFE/SPIRE |
| **OAuth 2.0 / OIDC** | Delegated auth, SSO | Authorization Code + PKCE |

### Rate Limiting
| Estratégia | Algoritmo | Uso |
|---|---|---|
| **Fixed Window** | Contador por janela | Simples, burst no boundary |
| **Sliding Window** | Janela deslizante | Suave, mais preciso |
| **Token Bucket** | Tokens + refill | Burst controlado, suave |
| **Leaky Bucket** | Fila + vazão constante | Estrito, sem burst |

### Headers de Segurança Obrigatórios
```http
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Content-Security-Policy: default-src 'none'; frame-ancestors 'none'
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), microphone=()
```

---

## 📝 Documentação e Contratos

### OpenAPI 3.1 — Checklist Mínimo
- [ ] `info`: title, version, description, contact, license
- [ ] `servers`: dev, staging, prod URLs
- [ ] `components.schemas`: todos os schemas reutilizáveis
- [ ] `components.securitySchemes`: auth definitions
- [ ] `components.parameters`: parâmetros reutilizáveis (pagination, etc)
- [ ] `components.responses`: respostas padrão (400, 401, 404, 500)
- [ ] `paths`: todos os endpoints com summary, description, operationId
- [ ] `responses`: todos os códigos possíveis com content schema
- [ ] `security`: global ou por operação
- [ ] `examples`: request/response examples para cada endpoint

### Ferramentas de Documentação
| Ferramenta | Uso |
|---|---|
| **Scalar / Swagger UI / Redoc** | UI interativa da spec |
| **Spectral** | Linting da spec (CI/CD) |
| **Dredd / Pact** | Contract testing |
| **Prism / Mockoon** | Mock server da spec |
| **Postman / Insomnia** | Collection import/export |

---

## 🧪 Testes de API

### Pirâmide de Testes
| Nível | Foco | Ferramentas | % |
|---|---|---|---|
| **Contract** | Schema válido, breaking changes | Spectral, Pact, OpenAPI Validator | 20% |
| **Unit** | Lógica de negócio isolada | Jest, PyTest, Go test, JUnit | 50% |
| **Integration** | Endpoints reais, DB real | Testcontainers, Postman, REST Assured | 20% |
| **Contract (Consumer-Driven)** | Pact consumer/provider | Pact, PactFlow | 10% |

### Checklist de Qualidade por Endpoint
- [ ] Validação de entrada (schema + sanitização)
- [ ] Tratamento de erros (4xx, 5xx) com códigos padronizados
- [ ] Idempotência (PUT, DELETE, POST idempotent)
- [ ] Paginação (se lista)
- [ ] Filtros/ordenação consistentes
- [ ] Rate limiting headers (`X-RateLimit-*`)
- [ ] Correlation ID propagado (`X-Correlation-ID`)
- [ ] Logs estruturados (request/response, latency, user_id)
- [ ] Métricas (latency p50/p95/p99, error rate, throughput)
- [ ] Tracing (OpenTelemetry, W3C TraceContext)

---

## 📊 Observabilidade de API

### Métricas RED (Request, Error, Duration)
| Métrica | PromQL Exemplo | Alert Target |
|---|---|---|
| **Rate** | `rate(http_requests_total[5m])` | Throughput baseline |
| **Errors** | `rate(http_requests_total{status=~"5.."}[5m])` | < 0.1% |
| **Duration** | `histogram_quantile(0.95, rate(http_duration_seconds_bucket[5m]))` | p95 < 200ms |

### SLO/SLA Exemplo
| Métrica | Target | Janela |
|---|---|---|
| **Availability** | 99.9% | 30 dias |
| **Latency p95** | < 200ms | 5 min |
| **Error Rate** | < 0.1% | 5 min |
| **Throughput** | > 1000 req/s | 5 min |

---

## 📚 Referências

- **REST API Design** — Microsoft API Guidelines, Google API Improvement Proposals
- **OpenAPI 3.1 Spec** — github.com/OAI/OpenAPI-Specification
- **SOAP 1.2 Spec** — W3C
- **GraphQL Spec** — graphql.org/spec
- **gRPC** — grpc.io/docs
- **API Security** — OWASP API Security Top 10
- **API Design** — "API Design Patterns" (JJ Geewax), "Building Microservices" (Sam Newman)