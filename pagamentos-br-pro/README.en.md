# Pagamentos BR Pro 🏦⚡ (`v0.3.0-beta`)
> *by Charles Corrêa — Skills AI Ecosystem* · [Português](README.md) · [Changelog](CHANGELOG.md) · [SKILL.md](SKILL.md)

Skill specialized in the Brazilian banking ecosystem, **Open Finance Brasil**, and payment rails **strictly compliant with current 2025/2026 regulations** (BACEN, CMN, Associação Open Finance, FEBRABAN, Receita Federal, and PCI-DSS): **Open Finance Brasil** (Governance, Central Directory, FAPI-BR `v2.2.1`, DCR-BR `v2.1.0`, ICP-Brasil Certificates `v3.0` `BRCAC`/`BRSeal`, JWS `PS256`, Open/Customer/Transactional Data, ITP Payment Initiation `v5.0.0`, Automatic Payments / Pix Automático `v2.2.1`, Redirectless Payments JSR/FIDO2 `v2.3.0`, Optimized Journey `v1.0`, Credit Portability `v1.0.0`, Webhooks `v1.3.0`, and NFR/SLAs), **CNAB 240/400**, **Registered & Hybrid Boletos (Bolepix)**, **Pix / BR Code / DICT / Pix Automático**, **41 Payment Intermediaries, Acquirers, Gateways, Digital Wallets, Infoproducts & Cross-Border**, **Transparent Checkout (SAQ-A)**, **WhiteLabel**, **Antifraud/3DS 2.0**, **Payment Split**, and **Idempotent Webhooks**, shipped with SQL/JSON schemas and polyglot examples in **Python, PHP, Node.js, Rust, and Go**.

---

## 🎯 Why Use It?
- **End-to-End Open Finance Brasil Coverage:** audited directly from the official Developer Area (Confluence OFB) and institutional portal — FAPI-BR `v2.2.1` (`private_key_jwt`, PAR, PKCE, JWE `RSA-OAEP`/`A256GCM`), DCR-BR `v2.1.0`, Certificate Standard `v3.0` (`BRCAC` AE Family + `BRSeal` V5 chain), JWS `PS256` (`application/jwt`), Pix Payment Initiation `v5.0.0` (`MANU`, `DICT`, `INIC`, `QRES`/`APES`, `QRDN`/`APDN`), Automatic Payments `v2.2.1`, JSR/FIDO2 `v2.3.0`, Optimized Journey `v1.0`, Credit Portability `v1.0.0`, and exact NFR semantics (`423` monthly operational limit, `429` origin TPM, `504` 15s timeout, `529` global TPS >= 300).
- **Current Rules Only:** covers the **post-2025-02-22 Due Date Factor reset (`1000..9999`)**, **Alphanumeric CNPJ (IN RFB 2.229/2024)**, **FEBRABAN CNAB 240 v11.0 (2026-09-11)** with **Tax Split Payment (CBS/IBS)**, **BACEN Pix API v2.10/v2.11**, and **DOC deprecation**.
- **Declarative Reconciliation (Zero `switch/case` Sprawl):** SQL + JSON (`v1.2.0`) schemas unifying CNAB codes, gateway webhooks, and Open Finance state machines with idempotency and safe fallback.
- **5-Language Reference Implementations:** clean code in **Python 3.12+**, **PHP 8.4+**, **Node.js 22+**, **Rust 2021+**, and **Go 1.22+**.

---

## 🏛️ 12 Functional Subagents Topology
1. **Payments Orchestrator & Regulatory Triage**
2. **CNAB 240 & 400 Specialist (Collections & Payments)**
3. **Boletos, Barcode (ITF-25) & Digitable Line Specialist**
4. **Pix, BR Code (EMV) & DICT API Specialist**
5. **Reconciliation, Statements & Declarative Dictionary Architect**
6. **Polyglot Examples Engineer (Python, PHP, Node.js, Rust & Go)**
7. **Compliance, Security (mTLS/FAPI/PCI/LGPD/Anti-Hallucination) & SemVer Auditor**
8. **Bilingual Technical Documenter (PT-BR / EN)**
9. **Intermediaries, Transparent Checkout, WhiteLabel & Split Specialist**
10. **Antifraud (3DS 2.0), Webhooks & Infoproducts/Cross-Border Specialist**
11. **Open Finance Brasil Specialist: Governance, Data (`[DA]`/`[DC]`), Credit Portability (`[PC]`) & Monitoring**
12. **Open Finance Brasil Specialist: Security (FAPI-BR/DCR/Certs v3), ITP (`[SV]`), JSR (FIDO2) & Webhooks**

---

## 📦 Skill Layout
```text
pagamentos-br-pro/
├── SKILL.md                                                 # Router & 8 mandatory regulatory gates
├── README.md / README.en.md                                 # Bilingual documentation (PT-BR / EN)
├── VERSION / CHANGELOG.md                                   # SemVer 2.0.0 governance
├── schemas/
│   ├── open-finance-consentimentos-e-pagamentos.sql         # Open Finance DDL (JTI 24h, Idemp, JSR, Auto Pix, Portability, Webhook v1.3)
│   ├── cnab-ocorrencias-motivos.sql                         # CNAB DDL (occurrences, reasons, idempotency)
│   ├── gateway-webhooks-e-split.sql                         # Gateway DDL (webhooks, idempotency, split bps)
│   └── catalogo-canonico-eventos.json                       # Canonical event taxonomy v1.2.0 (CNAB + Gateways + Open Finance)
└── references/
    ├── open-finance-ecossistema-governanca-e-dados.md       # Governance, Directory, DA (4 quartiles), DC, Portability v1.0 & UX Monitoring
    ├── open-finance-seguranca-fapi-rnf-e-padroes.md         # FAPI-BR v2.2.1, DCR v2.1.0, Certs v3.0, JWS PS256, REST & NFR (TPM/TPS/SLAs)
    ├── open-finance-iniciacao-pagamentos-jsr-e-webhooks.md  # Payments v5.0, Automatic Pix v2.2.1, JSR/FIDO2 v2.3.0, Optimized Journey & Webhook v1.3
    ├── exemplos-open-finance-poliglota.md                   # JWS PS256, Idempotency, PKCE S256 & Webhook v1.3 in Python, PHP, Node.js, Rust & Go
    ├── auditoria-repositorios-e-fontes.md                   # Audit matrix (34 repos + BACEN/FEBRABAN + 23 Open Finance sources)
    ├── legislacao-consumidor-ecommerce-e-cambio.md          # CDC, Decree 7.962, Pix MED, LGPD, FX/PTAX/IOF & Cryptoassets
    ├── cnab-240-cobranca-e-pagamentos.md                    # FEBRABAN CNAB 240 v11.0/v10.11
    ├── cnab-400-cobranca-e-bancos.md                        # CNAB 400 & 14+ Brazilian banks matrix
    ├── boletos-codigo-barras-linha-digitavel.md             # ITF-25, Digitable Line, post-2025 factor, Alpha CNPJ
    ├── pix-bacen-brcode-e-dict.md                           # Pix API v2.10/v2.11, BR Code EMV/CRC16, DICT & mTLS
    ├── conciliacao-extratos-e-dicionario-ocorrencias.md     # Segment E statements & declarative return parser
    ├── exemplos-poliglotas.md                               # CNAB/Boleto/Pix in Python, PHP, Node.js, Rust & Go
    ├── fatura-boleto-pix-poliglota.md                       # Hybrid Boleto + Pix QR Invoice in 9 languages
    ├── intermediadores-credenciais-e-modelos.md             # Credentials, SAQ-A Checkout, WhiteLabel, Invoicing/Tap
    ├── antifraude-split-e-retorno-automatico.md             # Antifraud/3DS 2.0, Integer Split, Webhooks & Polling
    ├── catalogo-intermediadores-gateways-e-infoprodutos.md  # Official catalog (41 providers/portals)
    └── exemplos-webhooks-e-split-poliglota.md               # HMAC-SHA256, Cents Split & Webhooks in 5 languages
```

---

## Installation

```bash
# CLI install (Linux, macOS, and Windows)
npx skills add CharlesCorreaDev/skills-ai --skill pagamentos-br-pro
```
- **Linux / macOS:** copy `pagamentos-br-pro` into `.agents/skills/pagamentos-br-pro` (project) or `~/.agents/skills/pagamentos-br-pro` (global).
- **Windows (PowerShell):** copy `pagamentos-br-pro` into `.agents\skills\pagamentos-br-pro` (project) or `$HOME\.agents\skills\pagamentos-br-pro` (global).
