# Pagamentos BR Pro 🏦⚡ (`v0.3.0-beta`)
> *by Charles Corrêa — Ecossistema Skills AI* · [English](README.en.md) · [Changelog](CHANGELOG.md) · [SKILL.md](SKILL.md)

Skill especializada no ecossistema bancário, **Open Finance Brasil** e meios de pagamento do Brasil **estritamente conforme as normas vigentes em 2025/2026** (BACEN, CMN, Associação Open Finance, FEBRABAN, Receita Federal e PCI-DSS): **Open Finance Brasil** (Governança, Diretório, FAPI-BR `v2.2.1`, DCR-BR `v2.1.0`, Certificados ICP-Brasil `v3.0` `BRCAC`/`BRSeal`, JWS `PS256`, Dados Abertos/Cadastrais/Transacionais, Iniciação de Pagamentos ITP `v5.0.0`, Pagamentos Automáticos/Pix Automático `v2.2.1`, JSR/FIDO2/Pix por Biometria e Aproximação `v2.3.0`, Jornada Otimizada `v1.0`, Portabilidade de Crédito `v1.0.0`, Webhooks `v1.3.0` e RNF/SLAs), **CNAB 240/400**, **Boletos Registrados e Híbridos (Bolepix)**, **Pix / BR Code / DICT / Pix Automático**, **41 Intermediadores, Adquirentes, Gateways, Wallets, Infoprodutos & Cross-Border**, **Checkout Transparente (SAQ-A)**, **WhiteLabel**, **Antifraude/3DS 2.0**, **Split de Pagamento** e **Webhooks Idempotentes**, com schemas SQL/JSON e exemplos em **Python, PHP, Node.js, Rust e Go**.

---

## 🎯 Por que usar?
- **Open Finance Brasil Ponta a Ponta:** especificações reais auditadas da Área do Desenvolvedor (Confluence OFB) e portal oficial — FAPI-BR `v2.2.1` (`private_key_jwt`, PAR, PKCE, JWE `RSA-OAEP`/`A256GCM`), DCR-BR `v2.1.0`, Padrão de Certificados `v3.0` (`BRCAC` Família AE + `BRSeal` cadeia V5), assinatura JWS `PS256` (`application/jwt`), Iniciação Pix `v5.0.0` (`MANU`, `DICT`, `INIC`, `QRES`/`APES`, `QRDN`/`APDN`), Pix Automático `v2.2.1`, JSR/FIDO2 `v2.3.0`, Jornada Otimizada `v1.0`, Portabilidade de Crédito `v1.0.0` e semântica exata de RNF (`423` limite operacional, `429` TPM, `504` timeout 15s e `529` TPS global >= 300).
- **Somente Normas Vigentes:** cobre o **reset do Fator de Vencimento pós-22/02/2025 (`1000..9999`)**, o **CNPJ Alfanumérico (IN RFB 2.229/2024)**, o **Layout FEBRABAN CNAB 240 v11.0 (11/09/2026)** com **Split Payment (CBS/IBS)**, **API Pix v2.10/v2.11** e **fim do DOC**.
- **Conciliação Limpa sem `switch/case`:** camada declarativa (`SQL` + `JSON v1.2.0`) unificando ocorrências CNAB, webhooks de gateways e máquinas de estado do Open Finance com idempotência e fallback seguro.
- **Exemplos Poliglotas:** código idiomático em **Python 3.12+**, **PHP 8.4+**, **Node.js 22+**, **Rust 2021+** e **Go 1.22+** (e fatura híbrida Bolepix em 9 linguagens).

---

## 🏛️ Topologia dos 12 Subagentes
1. **Orquestrador de Pagamentos & Triagem Normativa**
2. **Especialista em CNAB 240 & 400 (Cobrança e Pagamentos)**
3. **Especialista em Boletos, Código de Barras & Linha Digitável**
4. **Especialista em Pix, BR Code (EMV) & API DICT (BACEN)**
5. **Arquiteto de Conciliação & Dicionário Declarativo**
6. **Engenheiro de Exemplos Poliglotas (Python, PHP, Node.js, Rust & Go)**
7. **Auditor de Vigência Normativa, Segurança (mTLS/FAPI/PCI/LGPD/Anti-Alucinação) & SemVer**
8. **Documentador Técnico Bilíngue (PT-BR / EN)**
9. **Especialista em Intermediadores, Checkout Transparente, WhiteLabel & Split**
10. **Especialista em Antifraude (3DS 2.0), Webhooks & Infoprodutos/Cross-Border**
11. **Especialista em Open Finance Brasil: Governança, Dados (`[DA]`/`[DC]`), Portabilidade (`[PC]`) & Monitoramento**
12. **Especialista em Open Finance Brasil: Segurança (FAPI-BR/DCR/Certs v3), ITP (`[SV]`), JSR (FIDO2) & Webhooks**

---

## 📦 Estrutura da Skill
```text
pagamentos-br-pro/
├── SKILL.md                                                 # Roteador e 8 portões obrigatórios
├── README.md / README.en.md                                 # Documentação bilíngue (PT-BR / EN)
├── VERSION / CHANGELOG.md                                   # Governança SemVer 2.0.0
├── schemas/
│   ├── open-finance-consentimentos-e-pagamentos.sql         # DDL Open Finance (JTI 24h, Idemp, JSR, Pix Auto, Portabilidade, Webhook v1.3)
│   ├── cnab-ocorrencias-motivos.sql                         # DDL CNAB (ocorrências, motivos e idempotência)
│   ├── gateway-webhooks-e-split.sql                         # DDL Gateways (webhooks, idempotência e split bps)
│   └── catalogo-canonico-eventos.json                       # Taxonomia canônica v1.2.0 (CNAB + Gateways + Open Finance)
└── references/
    ├── open-finance-ecossistema-governanca-e-dados.md       # Governança, Diretório, DA (4 faixas), DC, Portabilidade v1.0 e Monitoramento/UX
    ├── open-finance-seguranca-fapi-rnf-e-padroes.md         # FAPI-BR v2.2.1, DCR v2.1.0, Certificados v3.0, JWS PS256, REST e RNF (TPM/TPS/SLAs)
    ├── open-finance-iniciacao-pagamentos-jsr-e-webhooks.md  # Pagamentos v5.0, Pix Automático v2.2.1, JSR/FIDO2 v2.3.0, Jornada Otimizada e Webhook v1.3
    ├── exemplos-open-finance-poliglota.md                   # JWS PS256, Idempotência, PKCE S256 e Webhook v1.3 em Python, PHP, Node.js, Rust e Go
    ├── auditoria-repositorios-e-fontes.md                   # Matriz de auditoria (34 repos + BACEN/FEBRABAN + 23 fontes Open Finance)
    ├── legislacao-consumidor-ecommerce-e-cambio.md          # CDC, Decreto 7.962, MED, LGPD, Câmbio/PTAX/IOF e Criptoativos
    ├── cnab-240-cobranca-e-pagamentos.md                    # FEBRABAN CNAB 240 v11.0/v10.11 (Cobrança & Pagamentos)
    ├── cnab-400-cobranca-e-bancos.md                        # CNAB 400 e matriz dos 14+ principais bancos BR
    ├── boletos-codigo-barras-linha-digitavel.md             # ITF-25, Linha Digitável, Fator pós-2025, CNPJ Alfa, Bolepix
    ├── pix-bacen-brcode-e-dict.md                           # API Pix v2.10/v2.11, BR Code EMV/CRC16, DICT e mTLS
    ├── conciliacao-extratos-e-dicionario-ocorrencias.md     # Extratos Seg. E + Camada Declarativa de Retorno
    ├── exemplos-poliglotas.md                               # CNAB/Boleto/Pix em Python, PHP, Node.js, Rust e Go
    ├── fatura-boleto-pix-poliglota.md                       # Fatura Híbrida Boleto + QR Pix em 9 linguagens
    ├── intermediadores-credenciais-e-modelos.md             # Credenciais, Checkout SAQ-A, WhiteLabel, Faturas/Tap
    ├── antifraude-split-e-retorno-automatico.md             # Antifraude/3DS 2.0, Split centavos, Webhooks e Polling
    ├── catalogo-intermediadores-gateways-e-infoprodutos.md  # Catálogo oficial (41 provedores/portais)
    └── exemplos-webhooks-e-split-poliglota.md               # HMAC-SHA256, Split centavos e Webhooks em 5 linguagens
```

---

## 💡 Exemplos de Prompts
- *"Implemente em Go e Node.js a assinatura e validação JWS `PS256` (`application/jwt`) da API `[SV] Pagamentos v5.0.0` do Open Finance Brasil com controle anti-replay de `jti` (24h) e `x-idempotency-key`."*
- *"Como funciona a Jornada Otimizada v1.0 combinando Vínculo de Dispositivo JSR (FIDO2) com Saldo/Limites e quais erros `422` a Detentora deve retornar?"*
- *"Diferencie os códigos `423`, `429`, `504` e `529` nos Requisitos Não Funcionais do Open Finance Brasil e calcule o limite TPM para uma receptora com 2,5 milhões de consentimentos ativos."*
- *"Calcule o fator de vencimento para 2026-12-01, valide o CNPJ alfanumérico `12ABC34501DE35` e gere a linha digitável em Go e PHP."*
- *"Modele o fluxo de Portabilidade de Crédito v1.0.0 via Open Finance entre IF Proponente e IF Credora Original."*

---

## Instalação / Installation

### Instalação via Terminal (Linux, macOS e Windows)
```bash
# Via npx skills (universal para Antigravity, Claude Code, Cursor, Codex, Gemini CLI)
npx skills add CharlesCorreaDev/skills-ai --skill pagamentos-br-pro
```

### Instalação Manual por Sistema Operacional
- **Linux:** copie a pasta `pagamentos-br-pro` para `.agents/skills/pagamentos-br-pro` (no projeto) ou `~/.agents/skills/pagamentos-br-pro` (global).
- **macOS:** copie a pasta `pagamentos-br-pro` para `.agents/skills/pagamentos-br-pro` (no projeto) ou `~/.agents/skills/pagamentos-br-pro` (global).
- **Windows (PowerShell):** copie a pasta `pagamentos-br-pro` para `.agents\skills\pagamentos-br-pro` (no projeto) ou `$HOME\.agents\skills\pagamentos-br-pro` (global).
