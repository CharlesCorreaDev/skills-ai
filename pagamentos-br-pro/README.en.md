# Pagamentos BR Pro 🏦⚡ (`v0.2.0-beta`)
> *by Charles Corrêa — Skills AI Ecosystem* · [Português](README.md) · [Changelog](CHANGELOG.md) · [SKILL.md](SKILL.md)

Skill specialized in the Brazilian banking and payment ecosystem **strictly compliant with current 2025/2026 regulations** (FEBRABAN, Central Bank of Brazil — BACEN, Receita Federal, and PCI-DSS): **CNAB 240/400**, **Registered & Hybrid Boletos (Bolepix)**, **Pix / BR Code / DICT / Pix Automático**, **Payment Intermediaries, Acquirers, Gateways, Digital Wallets, Infoproducts & Cross-Border** (41 providers cataloged), **Transparent Checkout (SAQ-A)**, **WhiteLabel**, **Antifraud/3DS 2.0**, **Payment Split**, and **Idempotent Webhooks**, shipped with SQL/JSON schemas and polyglot examples in **Python, PHP, Node.js, Rust, and Go**.

---

## 🎯 Why Use It?
- **Current Rules Only:** filters out obsolete advice — covers the **post-2025-02-22 Due Date Factor reset (`1000..9999`)**, **Alphanumeric CNPJ (IN RFB 2.229/2024)**, **FEBRABAN CNAB 240 v11.0 (2026-09-11)** with **Tax Split Payment (CBS/IBS)**, **BACEN Pix API v2.10/v2.11** (with Pix Automático), and **DOC deprecation**.
- **Real Repository Audit:** classifies 34+ open-source repositories and official portals into active/valid, partial, and discarded (archived, pre-2025 obsolete, or false positives).
- **Declarative Reconciliation (Zero `switch/case` Sprawl):** SQL + JSON schemas translating bank-specific occurrence and reason codes into a canonical event taxonomy with idempotency and safe unknown-code fallback.
- **5-Language Reference Implementations:** clean standard-library examples in **Python 3.12+**, **PHP 8.4+**, **Node.js 22+**, **Rust 2021+**, and **Go 1.22+**.

---

## 🏛️ 10 Functional Subagents Topology
1. **Payments Orchestrator & Regulatory Triage**
2. **CNAB 240 & 400 Specialist (Collections & Payments)**
3. **Boletos, Barcode (ITF-25) & Digitable Line Specialist**
4. **Pix, BR Code (EMV) & DICT API Specialist**
5. **Reconciliation, Statements & Declarative Dictionary Architect**
6. **Polyglot Examples Engineer (Python, PHP, Node.js, Rust & Go)**
7. **Compliance, Security (mTLS/PCI/LGPD/Anti-Hallucination) & SemVer Auditor**
8. **Bilingual Technical Documenter (PT-BR / EN)**
9. **Intermediaries, Transparent Checkout, WhiteLabel & Split Specialist**
10. **Antifraud (3DS 2.0), Webhooks & Infoproducts/Cross-Border Specialist**

---

## 📦 Skill Layout
```text
pagamentos-br-pro/
├── SKILL.md                                                 # Router & 7 mandatory regulatory gates
├── README.md / README.en.md                                 # Bilingual documentation (PT-BR / EN)
├── VERSION / CHANGELOG.md                                   # SemVer 2.0.0 governance
├── schemas/
│   ├── cnab-ocorrencias-motivos.sql                         # CNAB DDL (occurrences, reasons, idempotency)
│   ├── gateway-webhooks-e-split.sql                         # Gateway DDL (webhooks, idempotency, split bps)
│   └── catalogo-canonico-eventos.json                       # Canonical event taxonomy (CNAB + Gateways v1.1.0)
└── references/
    ├── auditoria-repositorios-e-fontes.md                   # Audit matrix (34 repos + BACEN/FEBRABAN sources)
    ├── cnab-240-cobranca-e-pagamentos.md                    # FEBRABAN CNAB 240 v11.0/v10.11
    ├── cnab-400-cobranca-e-bancos.md                        # CNAB 400 & 14+ Brazilian banks matrix
    ├── boletos-codigo-barras-linha-digitavel.md             # ITF-25, Digitable Line, post-2025 factor, Alpha CNPJ
    ├── pix-bacen-brcode-e-dict.md                           # Pix API v2.10/v2.11, BR Code EMV/CRC16, DICT & mTLS
    ├── conciliacao-extratos-e-dicionario-ocorrencias.md     # Segment E statements & declarative return parser
    ├── exemplos-poliglotas.md                               # CNAB/Boleto/Pix in Python, PHP, Node.js, Rust & Go
    ├── intermediadores-credenciais-e-modelos.md             # Credentials, SAQ-A Checkout, WhiteLabel, Invoicing/Tap
    ├── antifraude-split-e-retorno-automatico.md             # Antifraud/3DS 2.0, Integer Split, Webhooks & Polling
    ├── catalogo-intermediadores-gateways-e-infoprodutos.md  # Official catalog (41 providers/portals)
    └── exemplos-webhooks-e-split-poliglota.md               # HMAC-SHA256, Cents Split & Webhooks in 5 languages
```

---

## 💡 Example Prompts
- *"Compute the post-2025-02-22 due date factor for 2026-12-01, validate alphanumeric CNPJ `12ABC34501DE35`, and output the 47-digit line in Go and PHP."*
- *"Design the declarative CNAB return occurrence/rejection dictionary in SQL without `switch/case` sprawl."*
- *"Generate an EMV Pix BR Code with CRC16-CCITT-FALSE in Rust and Python following BACEN's initiation manual."*
- *"What changed in FEBRABAN CNAB 240 v11.0 for Hybrid Boleto (Pix) and Tax Split Payment (CBS/IBS)?"*
