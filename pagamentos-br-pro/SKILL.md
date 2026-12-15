---
name: pagamentos-br-pro
description: Especialista em ecossistema bancário, Open Finance Brasil e meios de pagamento vigentes — Open Finance (Associação/Governança, Diretório, FAPI-BR v2.2.1, DCR-BR v2.1.0, Certificados ICP-Brasil v3.0 BRCAC/BRSeal, JWS PS256, Dados Abertos/Cadastrais/Transacionais, Iniciação de Pagamentos ITP v5.0, Pagamentos Automáticos/Pix Automático v2.2.1, JSR/FIDO2/Pix por Biometria e Aproximação v2.3.0, Jornada Otimizada, Portabilidade de Crédito v1.0, Webhooks v1.3 e RNF/SLAs), CNAB 240 (FEBRABAN v11.0/v10.11) e CNAB 400, Boletos e Bolepix (ITF-25, Fator pós-22/02/2025, CNPJ Alfanumérico IN RFB 2.229/2024), Pix BACEN (API v2.10/v2.11, BR Code EMV/CRC16, DICT), 41 Intermediadores/Adquirentes/Gateways, Checkout SAQ-A, WhiteLabel, Antifraude/3DS 2.0, Split em centavos e Webhooks com exemplos em Python, PHP, Node.js, Rust e Go. Use ao integrar bancos, Open Finance, Pix, boletos ou gateways; não use para NF-e/contabilidade sem pagamento.
---

# Pagamentos BR Pro 🏦⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Open Finance Brasil, Bancos (CNAB/Boletos/Pix), Intermediadores, Adquirentes & Gateways Brasil (`v0.3.0-beta`)**

[Português](README.md) · [English](README.en.md) · [Changelog](CHANGELOG.md) · [VERSION](VERSION)

---

## 🏛️ Topologia dos 12 Subagentes (Papéis Funcionais)

| # | Papel Funcional | Responsabilidade Principal | Referências Sob Demanda |
|---|---|---|---|
| 1 | **Orquestrador de Pagamentos & Triagem Normativa** | Classifica a demanda e aplica os 8 portões de vigência/segurança | `SKILL.md`, [`references/auditoria-repositorios-e-fontes.md`](references/auditoria-repositorios-e-fontes.md) |
| 2 | **Especialista em CNAB 240 & 400 (Cobrança e Pagamentos)** | Remessa/Retorno posicional FEBRABAN v11.0/v10.11 (`P/Q/R/S/T/U/Y`, `A/B/J/J-52/O/N`) | [`references/cnab-240-cobranca-e-pagamentos.md`](references/cnab-240-cobranca-e-pagamentos.md), [`references/cnab-400-cobranca-e-bancos.md`](references/cnab-400-cobranca-e-bancos.md) |
| 3 | **Especialista em Boletos, Código de Barras & Linha Digitável** | ITF-25 (44), Linha Digitável (47), Módulo 10/11, Fator pós-22/02/2025, CNPJ Alfa, Bolepix | [`references/boletos-codigo-barras-linha-digitavel.md`](references/boletos-codigo-barras-linha-digitavel.md) |
| 4 | **Especialista em Pix, BR Code (EMV) & API DICT (BACEN)** | API Pix v2.10/v2.11 (`cob`/`cobv`/`cobr`/`loc`/`rec`), BR Code EMV/CRC16, DICT, mTLS | [`references/pix-bacen-brcode-e-dict.md`](references/pix-bacen-brcode-e-dict.md) |
| 5 | **Arquiteto de Conciliação & Dicionário Declarativo** | Extratos CNAB 240 Seg. `E`, ocorrências CNAB, webhooks e estados Open Finance unificados | [`references/conciliacao-extratos-e-dicionario-ocorrencias.md`](references/conciliacao-extratos-e-dicionario-ocorrencias.md), [`schemas/catalogo-canonico-eventos.json`](schemas/catalogo-canonico-eventos.json) |
| 6 | **Engenheiro de Exemplos Poliglotas** | Código limpo em Python, PHP, Node.js, Rust e Go (CNAB, Bolepix, Split e Open Finance JWS) | [`references/exemplos-poliglotas.md`](references/exemplos-poliglotas.md), [`references/exemplos-webhooks-e-split-poliglota.md`](references/exemplos-webhooks-e-split-poliglota.md), [`references/exemplos-open-finance-poliglota.md`](references/exemplos-open-finance-poliglota.md) |
| 7 | **Auditor de Vigência, Segurança & SemVer** | Bloqueia normas caducas (DOC, sem registro), exige mTLS/FAPI/PCI/LGPD e anti-alucinação | Regras abaixo + [`VERSION`](VERSION) |
| 8 | **Documentador Técnico Bilíngue (PT-BR / EN)** | Mantém paridade técnica entre PT-BR e EN | [`README.md`](README.md), [`README.en.md`](README.en.md) |
| 9 | **Especialista em Intermediadores, Checkout Transparente, WhiteLabel & Split** | Credenciais, SAQ-A, subcontas KYC/KYB, faturas/carrinho, adquirentes e Split | [`references/intermediadores-credenciais-e-modelos.md`](references/intermediadores-credenciais-e-modelos.md), [`references/catalogo-intermediadores-gateways-e-infoprodutos.md`](references/catalogo-intermediadores-gateways-e-infoprodutos.md) |
| 10 | **Especialista em Antifraude (3DS 2.0), Webhooks & Infoprodutos/Cross-Border** | Device fingerprint, pré-auth/captura, HMAC-SHA256, chargeback, infoprodutos e LATAM | [`references/antifraude-split-e-retorno-automatico.md`](references/antifraude-split-e-retorno-automatico.md), [`schemas/gateway-webhooks-e-split.sql`](schemas/gateway-webhooks-e-split.sql) |
| 11 | **Especialista em Open Finance: Governança, Dados (DA/DC), Portabilidade & Monitoramento** | Res. Conj. 1/2020, Res. BCB 400/2024, Diretório, Dados 4 faixas/tempestividade, `[PC]` v1.0 e UX/SLAs | [`references/open-finance-ecossistema-governanca-e-dados.md`](references/open-finance-ecossistema-governanca-e-dados.md) |
| 12 | **Especialista em Open Finance: Segurança (FAPI-BR/DCR/Certs v3), ITP, JSR (FIDO2) & Webhooks** | FAPI-BR v2.2.1, DCR v2.1.0, `BRCAC`/`BRSeal`, JWS `PS256`, `[SV]` Pagamentos v5.0, Automáticos v2.2.1, JSR v2.3.0, Jornada Otimizada e RNF (`423`/`429`/`529`) | [`references/open-finance-seguranca-fapi-rnf-e-padroes.md`](references/open-finance-seguranca-fapi-rnf-e-padroes.md), [`references/open-finance-iniciacao-pagamentos-jsr-e-webhooks.md`](references/open-finance-iniciacao-pagamentos-jsr-e-webhooks.md) |

---

## 🛡️ Regras Críticas e Portões de Vigência (OBRIGATÓRIO)

1. **Fator de Vencimento Pós-22/02/2025:** nunca subtraia `(data - 1997-10-07)` sem ciclo modular `1000..9999` (`limit = dias % 9000; limit if limit >= 1000 else limit + 9000`; `0000` sem vencimento).
2. **CNPJ Alfanumérico (IN RFB 2.229/2024):** padrão `[A-Z0-9]{12}[0-9]{2}`, sanitizar com `[^A-Z0-9]` após uppercase (proibido `\D`), DV via `ord(c) - 48`.
3. **Boleto Sempre Registrado (CIP/NPC) & Fim do DOC:** cobrança sem registro é proibida; em pagamentos CNAB 240, use TED ou Pix (`45`), nunca DOC.
4. **Camada Declarativa (CNAB, Gateways & Open Finance):** zero `switch/case` espalhado; códigos bancários como `VARCHAR`, motivos ligados à ocorrência pai, fallback `OCORRENCIA_DESCONHECIDA` / `EVENTO_DESCONHECIDO` sem descarte.
5. **Segurança Bancária, LGPD & Anti-Alucinação:** mTLS obrigatório onde exigido, nunca versionar `.pem`/`.pfx`/chaves, mascarar PII em logs, nunca inventar posições CNAB, limites de RNF ou endpoints fora dos manuais oficiais.
6. **PCI-DSS SAQ-A & Valores em Centavos Inteiros:** no Checkout Transparente, PAN/CVV devem ser tokenizados **exclusivamente no frontend** via SDK do PSP. Todo valor monetário, limite JSR e cálculo de Split deve operar em **centavos inteiros / basis points** (zero `float`/`double`), com invariante `soma(partes) == valor_bruto_centavos`.
7. **Webhooks em Tempo Constante, Idempotência & Reconciliação Ativa:** em gateways, validar HMAC-SHA256 em tempo constante; no Open Finance (`v1.3.0`), autenticar via mTLS `BRCAC`, espelhar `x-webhook-interaction-id` e responder HTTP `202 Accepted` imediato sem redirecionamento `3XX`.
8. **Open Finance Brasil (FAPI-BR v2.2.1, JWS `PS256` & RNF):** exigir `private_key_jwt` + PAR (`request_uri` >= 120s, uso único na autorização) + PKCE (`S256`) + `id_token` JWE (`RSA-OAEP`/`A256GCM`), desabilitar rotação de `refresh_token` e TLS Session Resumption/Renegotiation, assinar payloads `[SV]` em `application/jwt` (`PS256`, `jti` único por 24h → `403`, `iat` ±60s, falha → `400 BAD_SIGNATURE` **antes** de `x-idempotency-key` → `422 ERRO_IDEMPOTENCIA`) e distinguir estritamente HTTP `423` (limite operacional mensal), `429` (TPM por origem + `Retry-After`), `504` (timeout 15s) e `529` (TPS global >= 300).

---

## 📚 Índice Modular (Carregamento Sob Demanda)

### Open Finance Brasil (`references/`)
- [Ecossistema, Governança (Res. BCB 400), Diretório, Dados (`[DA]`/`[DC]`), Portabilidade (`[PC]` v1.0) & Monitoramento/UX](references/open-finance-ecossistema-governanca-e-dados.md)
- [Segurança (FAPI-BR v2.2.1, DCR-BR v2.1.0, Certificados ICP-Brasil v3.0, JWS `PS256`), Padrões REST & RNF (TPM/TPS/SLAs)](references/open-finance-seguranca-fapi-rnf-e-padroes.md)
- [Iniciação de Pagamentos (`[SV]` v5.0.0), Pix Automático (`v2.2.1`), JSR/FIDO2 (`v2.3.0`), Jornada Otimizada & Webhooks (`v1.3.0`)](references/open-finance-iniciacao-pagamentos-jsr-e-webhooks.md)
- [Exemplos Poliglotas — Open Finance JWS (`PS256`), Idempotência, PKCE & Webhook (Python, PHP, Node.js, Rust e Go)](references/exemplos-open-finance-poliglota.md)

### Referências Bancárias & Normativas (`references/`)
- [Auditoria de Repositórios e Fontes Vigentes vs. Descartadas (Bancos + 23 Fontes Open Finance)](references/auditoria-repositorios-e-fontes.md)
- [Legislação Brasileira: CDC, Garantias, E-commerce, Câmbio, Importados e Cripto (`ctresb/leis`)](references/legislacao-consumidor-ecommerce-e-cambio.md)
- [CNAB 240 (Cobrança e Pagamentos — FEBRABAN v11.0 / v10.11)](references/cnab-240-cobranca-e-pagamentos.md)
- [CNAB 400 e Matriz de Bancos Brasileiros](references/cnab-400-cobranca-e-bancos.md)
- [Boletos, Código de Barras (ITF-25), Linha Digitável & CNPJ Alfanumérico](references/boletos-codigo-barras-linha-digitavel.md)
- [Pix BACEN (API v2.10/v2.11), BR Code (EMV/CRC16) & API DICT](references/pix-bacen-brcode-e-dict.md)
- [Extratos FEBRABAN e Dicionário Declarativo de Ocorrências/Rejeições](references/conciliacao-extratos-e-dicionario-ocorrencias.md)
- [Exemplos Poliglotas — CNAB, Boletos, CNPJ Alfa & Pix](references/exemplos-poliglotas.md)
- [Fatura Híbrida: Boleto (ITF-25) + QR Code Pix no Mesmo Documento (9 Linguagens)](references/fatura-boleto-pix-poliglota.md)

### Intermediadores, Adquirentes, Gateways, Checkout & Split (`references/`)
- [Intermediadores, Credenciais, Checkout Transparente & WhiteLabel](references/intermediadores-credenciais-e-modelos.md)
- [Antifraude (3DS 2.0), Split de Pagamento & Retorno Automático (Webhooks)](references/antifraude-split-e-retorno-automatico.md)
- [Catálogo Completo: Intermediadores, Adquirentes, Wallets, Infoprodutos & Cross-Border](references/catalogo-intermediadores-gateways-e-infoprodutos.md)
- [Exemplos Poliglotas — Webhooks HMAC, Split em Centavos & Gateways](references/exemplos-webhooks-e-split-poliglota.md)

### Schemas Declarativos (`schemas/`)
- [DDL Open Finance: Consentimentos, Jornada Otimizada, Anti-Replay `jti`, Idempotência, Pix/JSR, Portabilidade & Webhooks](schemas/open-finance-consentimentos-e-pagamentos.sql)
- [DDL CNAB Ocorrências, Motivos e Idempotência](schemas/cnab-ocorrencias-motivos.sql)
- [DDL Gateways, Webhooks e Split em Centavos](schemas/gateway-webhooks-e-split.sql)
- [Catálogo Canônico de Eventos JSON v1.2.0 (Bancos + Gateways + Open Finance)](schemas/catalogo-canonico-eventos.json)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM) e Execução Headless

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura & Zero Janelas Novas:** Proibido abrir novas janelas/terminais (`Start-Process` sem `-NoNewWindow`, `cmd /c start`, `wt.exe`, `subprocess` sem `CREATE_NO_WINDOW`, `gnome-terminal`, `open -a Terminal`). Processe **headless/inline** na sessão atual, em 1 processo sequencial ou em lotes `<= max_workers` (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
