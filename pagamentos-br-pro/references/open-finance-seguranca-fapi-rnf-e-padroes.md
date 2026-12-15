# Open Finance Brasil: Segurança (FAPI-BR, DCR, Certificados v3.0), Padrões REST & Requisitos Não Funcionais

> *by Charles Corrêa — Ecossistema Skills AI (`pagamentos-br-pro`)*  
> *Fontes oficiais auditadas (Confluence OFB):* [FAPI-BR v2.2.1](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/1957625885) · [DCR-BR v2.1.0](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/1334116353) · [Padrão de Certificados v3.0](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2127298593) · [Requisitos Não Funcionais](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17956981/Requisitos+n+o+Funcionais) · [Padrões de APIs](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17377278).

---

## 1. Perfil de Segurança FAPI-BR (`v2.2.1`)

O Perfil de Segurança do Open Finance Brasil é uma especialização estrita do **OpenID Financial-grade API 1.0 — Part 2: Advanced (`FAPI-1-Advanced`)** combinada com RFC 8705 (mTLS), PAR, PKCE e escopos dinâmicos FAPI-LIP.

### 1.1 Requisitos Obrigatórios do Authorization Server (AS) e Cliente Confidencial
- **Autenticação do Cliente OAuth:** obrigatória via **`private_key_jwt`** sobre conexão **mTLS** com certificado ICP-Brasil (`BRCAC`).
- **PAR (*Pushed Authorization Requests*):** obrigatório. O `request_uri` deve ter validade mínima de **120 segundos** e **uso único no ponto efetivo de autorização** (e *não* no mero carregamento/pré-fetch de URL pelo navegador ou WebView, evitando invalidação acidental).
- **PKCE (RFC 7636):** obrigatório (`S256`).
- **Parâmetros OIDC obrigatórios:** `response_type = "code id_token"`, `response_mode = "fragment"`, `subject_type = "public"` (`sub` imutável por usuário na transmissora/detentora) e endpoint `/userinfo` ativo.
- **Criptografia obrigatória do `id_token` (JWE):** tanto no callback quanto no `/token`, o `id_token` deve ser criptografado usando **`RSA-OAEP` com `A256GCM`**, utilizando a chave `use: "enc"` publicada no `jwks_uri` do cliente (indicada por `kid` no header JOSE; **vedado** o uso de `x5u`, `x5c`, `jku` ou `jkw`).
- **Contextos de Autenticação (`acr`):**
  - `urn:brasil:openbanking:loa2` (**LoA2** — fator único): mínimo sugerido para compartilhamento de dados (`[DC]`), compatível com o canal eletrônico do banco (Art. 17 Res. Conjunta 1/2020);
  - `urn:brasil:openbanking:loa3` (**LoA3** — MFA real com ao menos 2 fatores distintos: *conhecimento*, *posse* ou *inerência/biometria*; duas senhas não configuram MFA): recomendado para **Iniciação de Pagamento e Contratação**. O cliente confidencial solicita `acr` como `essential` sem fixar valor específico.
- **Tokens e Ciclo de Vida:**
  - `access_token`: expiração obrigatória entre **300 s (mínimo) e 900 s (máximo)**.
  - `refresh_token`: **rotação proibida** (*refresh token rotation* deve estar desabilitada!). Validade não inferior à validade do consentimento. Renovação com subconjunto de escopos limita apenas o `access_token` emitido naquela chamada, sem reduzir a base original autorizada no `refresh_token`.
  - Para consentimentos de pagamento no status `CONSUMED`, o AS **não** emite `refresh_token` (consultas posteriores usam token via `grant_type=client_credentials`).
- **Consistência Fiscal PF/PJ (`access_denied`):**
  - Se o CPF autenticado divergir de `loggedUser` no consentimento → falhar com `error=access_denied`;
  - Se o usuário selecionar/autenticar conta PJ sem `businessEntity` preenchido no consentimento, ou com CNPJ divergente de `businessEntity` → falhar com `error=access_denied`.

### 1.2 Escopos Dinâmicos Parametrizáveis (FAPI-LIP)
Para garantir minimização e vínculo estrito ao recurso autorizado:
- `consent:<consentId>` (ex.: `consent:urn:bancoexemplo:830ce3c6-e9e7-4800-ae93-3e9b29b470f1`) — Dados `[DC]` e Pagamentos `[SV]`;
- `recurring-consent:<recurringConsentId>` — Pagamentos Automáticos / Pix Automático;
- `enrollment:<enrollmentId>` — Vínculo de Dispositivo da Jornada Sem Redirecionamento (JSR).

---

## 2. Dynamic Client Registration & Management — DCR-BR (`v2.1.0`)

1. **Descoberta Exclusiva via Diretório:** clientes obtêm Authorization Servers apenas pelo Diretório de Participantes e consomem o `.well-known/openid-configuration` (priorizando `mtls_endpoint_aliases` da RFC 8705 para `token_endpoint`, `registration_endpoint`, `userinfo_endpoint`, `pushed_authorization_request_endpoint` e `backchannel_authentication_endpoint`).
2. **Registro (`POST /register` — RFC 7591):**
   - Exige conexão **mTLS (`BRCAC`)**;
   - Deve conter `software_statement` (**SSA**) assinado com **`PS256`** pelo Diretório Central, validado contra o JWKS oficial do Diretório:
     - **Produção:** `https://keystore.directory.openbankingbrasil.org.br/openbanking.jwks`
     - **Sandbox:** `https://keystore.sandbox.directory.openbankingbrasil.org.br/openbanking.jwks`
   - **`iat` do SSA:** emitido há **no máximo 5 minutos** do recebimento;
   - **Correspondência X.509 ↔ SSA:** `organizationIdentifier` do certificado deve bater com a organização do SSA e `UID` do certificado deve coincidir com `software_id` do SSA (vedado mais de um cadastro DCR para o mesmo Software Statement);
   - **JWKS por Referência:** proibido enviar `jwks` por valor; obrigatório usar `jwks_uri == software_jwks_uri` contendo chave `use: "enc"`;
   - **Webhooks no DCR:** se `webhook_uris` for enviado, deve ser **exatamente igual** a `software_api_webhook_uris` do SSA (divergência → HTTP `400`, `error="invalid_webhook_uris"`). Se omitido, webhooks ficam desativados para o client.
3. **Manutenção (`GET / PUT / DELETE /register` — RFC 7592):** autenticada via mTLS + `Authorization: Bearer <registration_access_token>` (o AS **não deve rotacionar** o `registration_access_token`).

---

## 3. Padrão de Certificados Open Finance Brasil (`v3.0`) & TLS

Todos os certificados em produção são **ICP-Brasil** com chaves **RSA 2048 bits** e resumo **SHA-256** (algoritmos EC não são usados no OFB porque a cadeia aplicável opera em RSA X.509):

| Perfil | Finalidade | Família / Cadeia ICP-Brasil (`v3.0`) | Atributos Críticos no Subject DN / Extensões |
|---|---|---|---|
| **Certificado Servidor** | Proteger o canal TLS dos hosts de APIs | SSL/TLS Servidor ICP-Brasil (com envio obrigatório da cadeia intermediária) | `serverAuth`, FQDN do host |
| **`BRCAC`** | Autenticação mTLS da aplicação cliente e `private_key_jwt` | Transição iniciada para **Família AE** da ICP-Brasil (coexistência temporária com perfil anterior durante janela de transição) | `organizationIdentifier` (`2.5.4.97`) = `OrganizationId` · `UID` (`0.9.2342.19200300.100.1.1`) = `SoftwareStatementId` · `serialNumber` (`2.5.4.5`) = `CNPJ` · `commonName` / SAN `DNSName` = FQDN/Wildcard · `keyUsage: digitalSignature, keyEncipherment` · `extendedKeyUsage: clientAuth` |
| **`BRSeal`** | Assinatura digital de payloads e objetos **JWS** (nível organização; nunca usar como mTLS) | Mantido na **cadeia V5** atual (migração futura para **Família SE** somente após instrução e cronograma próprios da Associação; proibido exigir Família SE antes) | `UID` (`0.9.2342.19200300.100.1.1`) = `OrganizationId` · `commonName` (`2.5.4.3`) = Razão Social · `keyUsage: critical, digitalSignature` (não depende de `SoftwareStatementId`) |

### Regras Estritas de TLS e Revogação
- **Cipher Suites obrigatórias:** `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256` e `TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384`.
- **Proibido:** *TLS Session Resumption* e *TLS Renegotiation* **devem estar desabilitados**.
- **Validação horária (`cert rescan`):** o Diretório verifica OCSP/CRL a cada hora e move certificados revogados/inativos para o *Inactive Keystore*; participantes devem manter contingência local de validação.

---

## 4. Assinatura de Mensagens JWS (`application/jwt`)

Obrigatória em requisições e respostas das APIs de Serviços (`[SV]` Pagamentos, Pagamentos Automáticos, Vínculo JSR) e onde especificado:
- **HTTP Header:** `Content-Type: application/jwt` (e `Accept: application/jwt` quando aplicável), formato *JWS Compact Serialization* (`Base64url(Header).Base64url(Payload).Base64url(Signature)`).
- **JOSE Header obrigatório:**
  ```json
  { "alg": "PS256", "kid": "<identificador-chave-no-jwks-diretorio>", "typ": "JWT" }
  ```
- **Claims obrigatórias no Payload JWT (validada ANTES da idempotência):**
  - `iss`: `organisationId` do emissor no Diretório (tanto na request quanto na response);
  - `aud`:
    - **Na Requisição (Cliente → Detentora):** URL exata e completa do endpoint acionado;
    - **Na Resposta (Detentora → Cliente):** `organisationId` da instituição cliente (ITP/Receptora);
  - `jti`: UUIDv4 (RFC 4122) **único por `clientId` durante 86.400 segundos (24 horas)**. Reutilização dentro de 24h → **HTTP `403 Forbidden`**;
  - `iat`: Unix Timestamp numérico (`GMT+0`) com tolerância máxima de **`±60 segundos`** para *clock skew*;
  - `data`: objeto de negócio da API.
- **Falha criptográfica de assinatura na Detentora:** retornar **HTTP `400 Bad Request`** com `errors[].code = "BAD_SIGNATURE"`. A verificação deve usar **exclusivamente** as chaves públicas obtidas do JWKS do Diretório (`org_jwks_uri`).

---

## 5. Padrões REST, URI, Cabeçalhos e Códigos HTTP

- **Estrutura Canônica de URI:** `<host>/open-banking/<api>/v<major>/<recurso>` (ex.: `https://api.banco.com.br/open-banking/payments/v5/pix/payments`). A versão completa `major.minor.patch` trafega no header de resposta **`x-v`** (ex.: `x-v: 5.0.0`).
- **Cabeçalhos Críticos:**
  - `x-fapi-interaction-id` (UUID RFC 4122): **obrigatório** em todos os endpoints de recursos protegidos (o AS/RS deve recusar requisições sem ele e espelhar o mesmo valor na resposta);
  - `x-idempotency-key`: obrigatório em `POST`/`PATCH` idempotentes de Serviços/Portabilidade;
  - `x-webhook-interaction-id` (UUID RFC 4122): obrigatório nas notificações de Webhook (request da Detentora e espelhado na response da Receptora/ITP);
  - `x-fapi-auth-date`, `x-fapi-customer-ip-address`, `x-customer-user-agent`: condicionais quando há sessão ativa do usuário final;
  - `Retry-After`: obrigatório nas respostas HTTP `429`.

### Semântica Distinta dos Códigos de Bloqueio e Erro no Open Finance

| HTTP Status | Significado Exclusivo no Open Finance Brasil |
|---|---|
| **`200` / `201` / `202` / `204`** | `200` consulta (array vazio `[]` se sem registros) · `201` recurso criado · `202` aceito assincronamente (Webhook e `Resources`) · `204` exclusão (`DELETE`). |
| **`400 Bad Request`** | Payload/parâmetro malformado, `invalid_webhook_uris` no DCR ou falha de assinatura JWS (`BAD_SIGNATURE`). |
| **`401 Unauthorized`** | Token ausente, expirado ou inválido. |
| **`403 Forbidden`** | Escopo insuficiente, violação de política ou **replay de `jti` (< 24h)** / `iss` divergente do `clientId`. |
| **`404 Not Found`** | Recurso inexistente **ou produto/endpoint não ofertado e não cadastrado pela instituição no Diretório**. |
| **`422 Unprocessable Entity`** | Violação de regra de negócio (ex.: `ERRO_IDEMPOTENCIA`, `COMBINACAO_PERMISSOES_INCORRETA`, `EM_ANDAMENTO`). |
| **`423 Locked`** | **Exclusivo para estouro de Limite Operacional mensal** por cliente/recurso/endpoint. |
| **`429 Too Many Requests`** | **Exclusivo para estouro de Limite de Tráfego por origem (TPM)** — deve incluir header `Retry-After` e é desprezado no cálculo de latência. |
| **`504 Gateway Timeout`** | Timeout do servidor atingido (**limite máximo de 15 segundos**). |
| **`529 Site is overloaded`** | **Exclusivo para estouro do Limite Global de Requisições Simultâneas (TPS)** da instituição. |

---

## 6. Requisitos Não Funcionais (RNF — SLAs, TPM, TPS e Limites Operacionais)

### 6.1 Limites de Tráfego por Origem — TPM (Minuto Cheio `00s000ms..59s999ms` → HTTP `429`)
Medidos por **IP** (endpoints sem autenticação) ou por **`organizationId`** (endpoints autenticados):
- **Alta frequência** (escalonada pela **QCA** — Quantidade de Consentimentos Ativos entre Receptora e Transmissora):
  - `0 < QCA <= 1.000.000` → **2.500 TPM**
  - `1.000.000 < QCA <= 2.000.000` → **5.000 TPM**
  - `2.000.000 < QCA <= 3.000.000` → **8.000 TPM**
  - `3.000.000 < QCA <= 6.000.000` → **10.000 TPM**
  - `QCA > 6.000.000` → **+2.000 TPM** a cada faixa adicional de 2 milhões (ex.: `6–8M` → `12.000 TPM`).
- **Média-alta frequência:** **2.000 TPM** · **Média frequência:** **1.500 TPM** · **Baixa frequência:** **1.000 TPM**.
- **Isentos de limite TPM por origem (PROIBIDO limitar por TPM):** APIs de Segurança (`/token` FAPI, DCR/DCM), APIs de Consentimento (`/consents`), APIs de Recursos (`/resources`) e **todo o Grupo de APIs de Serviços (`[SV]` Pagamentos, Automáticos, JSR)**.

### 6.2 Limite Global — TPS (HTTP `529`)
- Capacidade mínima obrigatória de **300 TPS** simultâneos (excluindo tráfego interno e endpoints customizados de extensibilidade).
- **Gatilho de Ampliação (+150 TPS em até 2 meses):** se o contador de segundos com tráfego `> 90%` do limite vigente (inicialmente `> 270 TPS`) superar **10% da quinzena por 3 quinzenas consecutivas**, a instituição deve ampliar o teto em **+150 TPS** (mantendo evidências por 12 meses para o BACEN).

### 6.3 Limites Operacionais Mensais (Opcionais para `[DC]`, Vedados em Segurança/DA/Consents/Resources/Serviços → HTTP `423`)
Contabilizados por `(mês, endpoint, recurso/produto, CPF/CNPJ, receptora)`. Apenas respostas **`2XX`** contam. Chamadas subsequentes de paginação usando o query param **`pagination-key`** (enviado pela Transmissora via HATEOAS, válido por **60 minutos**) **não contam** como nova chamada:
- **Baixa frequência:** mín. **8 chamadas/mês**
- **Média frequência:** mín. **30 chamadas/mês**
- **Média-alta frequência:** mín. **120 chamadas/mês**
- **Alta frequência:** mín. **240 chamadas/mês**
- **Saldos e Limites de Contas (`/accounts/{id}/balances` e `/overdraft-limits`):** mín. **420 chamadas/mês**.

### 6.4 Desempenho (P95), Timeout, Disponibilidade e Indisponibilidade Programada
- **Latência P95 máxima:** **1.500 ms** (Alta e Média-alta) · **2.000 ms** (Média) · **4.000 ms** (Baixa).
- **Timeout:** **15 segundos** → HTTP `504`.
- **Disponibilidade Mínima:** **>= 95% a cada 24 horas** e **>= 99,5% a cada 3 meses** por endpoint granular (monitorada via `GET /discovery/status` a cada 30s com timeout de 1s; erros `5XX` contam como falha do servidor, `4XX` não). Para **APIs de Serviços (`[SV]`)**, exige-se a **mesma disponibilidade do arranjo subjacente** (ex.: Pix 24x7).
- **Indisponibilidade Programada (`/outages` + Portal Service Desk — IN BCB 588/615):**
  - Antecedência mínima de **12 horas** (ou até **12h00 do último dia útil anterior** para janelas em sábados, domingos e feriados, prevalecendo o que for maior);
  - Campos mínimos obrigatórios: `outageTime`, `duration`, `isPartial`, `explanation` (e escopo de endpoints se parcial);
  - **Importante:** toda indisponibilidade — **programada ou não programada** — **conta integralmente no cálculo do SLA**; o aviso prévio evita apenas a reclassificação operacional como falha não programada nos painéis e relatórios da Governança.
