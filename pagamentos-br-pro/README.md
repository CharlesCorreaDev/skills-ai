# Pagamentos BR Pro 🏦⚡ (`v0.2.0-beta`)
> *by Charles Corrêa — Ecossistema Skills AI* · [English](README.en.md) · [Changelog](CHANGELOG.md) · [SKILL.md](SKILL.md)

Skill especializada no ecossistema bancário e meios de pagamento do Brasil **estritamente conforme as normas vigentes em 2025/2026** (FEBRABAN, BACEN, Receita Federal e PCI-DSS): **CNAB 240/400**, **Boletos Registrados e Híbridos (Bolepix)**, **Pix / BR Code / DICT / Pix Automático**, **Intermediadores, Adquirentes, Gateways, Carteiras Digitais, Infoprodutos & Cross-Border** (41 provedores catalogados), **Checkout Transparente (SAQ-A)**, **WhiteLabel**, **Antifraude/3DS 2.0**, **Split de Pagamento** e **Webhooks Idempotentes**, com schemas SQL/JSON e exemplos em **Python, PHP, Node.js, Rust e Go**.

---

## 🎯 Por que usar?
- **Somente Normas Vigentes:** filtra automaticamente armadilhas de tutoriais antigos — cobre o **reset do Fator de Vencimento pós-22/02/2025 (`1000..9999`)**, o **CNPJ Alfanumérico (IN RFB 2.229/2024)**, o **Layout FEBRABAN CNAB 240 v11.0 (11/09/2026)** com **Split Payment (CBS/IBS)**, **API Pix v2.10/v2.11** (com Pix Automático) e **fim do DOC**.
- **Auditoria Real de Repositórios:** classifica os 34+ repositórios open source e manuais oficiais entre ativos/válidos, parciais e descartados (arquivados, obsoletos pré-2025 ou falsos-positivos).
- **Conciliação Limpa sem `switch/case`:** modela uma camada declarativa (`SQL` + `JSON`) que traduz códigos específicos de cada banco para uma taxonomia canônica única com idempotência e fallback seguro.
- **Exemplos em 5 Linguagens:** código idiomático pronto em **Python 3.12+**, **PHP 8.4+**, **Node.js 22+**, **Rust 2021+** e **Go 1.22+**.

---

## 🏛️ Topologia dos 10 Subagentes
1. **Orquestrador de Pagamentos & Triagem Normativa**
2. **Especialista em CNAB 240 & 400 (Cobrança e Pagamentos)**
3. **Especialista em Boletos, Código de Barras & Linha Digitável**
4. **Especialista em Pix, BR Code (EMV) & API DICT (BACEN)**
5. **Arquiteto de Conciliação & Dicionário Declarativo**
6. **Engenheiro de Exemplos Poliglotas (Python, PHP, Node.js, Rust & Go)**
7. **Auditor de Vigência Normativa, Segurança (mTLS/PCI/LGPD/Anti-Alucinação) & SemVer**
8. **Documentador Técnico Bilíngue (PT-BR / EN)**
9. **Especialista em Intermediadores, Checkout Transparente, WhiteLabel & Split**
10. **Especialista em Antifraude (3DS 2.0), Webhooks & Infoprodutos/Cross-Border**

---

## 📦 Estrutura da Skill
```text
pagamentos-br-pro/
├── SKILL.md                                                 # Roteador e 7 portões obrigatórios
├── README.md / README.en.md                                 # Documentação bilíngue (PT-BR / EN)
├── VERSION / CHANGELOG.md                                   # Governança SemVer 2.0.0
├── schemas/
│   ├── cnab-ocorrencias-motivos.sql                         # DDL CNAB (ocorrências, motivos e idempotência)
│   ├── gateway-webhooks-e-split.sql                         # DDL Gateways (webhooks, idempotência e split bps)
│   └── catalogo-canonico-eventos.json                       # Taxonomia canônica (CNAB + Gateways v1.1.0)
└── references/
    ├── auditoria-repositorios-e-fontes.md                   # Matriz de auditoria (34 repos + fontes BACEN/FEBRABAN)
    ├── cnab-240-cobranca-e-pagamentos.md                    # FEBRABAN CNAB 240 v11.0/v10.11 (Cobrança & Pagamentos)
    ├── cnab-400-cobranca-e-bancos.md                        # CNAB 400 e matriz dos 14+ principais bancos BR
    ├── boletos-codigo-barras-linha-digitavel.md             # ITF-25, Linha Digitável, Fator pós-2025, CNPJ Alfa, Bolepix
    ├── pix-bacen-brcode-e-dict.md                           # API Pix v2.10/v2.11, BR Code EMV/CRC16, DICT e mTLS
    ├── conciliacao-extratos-e-dicionario-ocorrencias.md     # Extratos Seg. E + Camada Declarativa de Retorno
    ├── exemplos-poliglotas.md                               # CNAB/Boleto/Pix em Python, PHP, Node.js, Rust e Go
    ├── intermediadores-credenciais-e-modelos.md             # Credenciais, Checkout SAQ-A, WhiteLabel, Faturas/Tap
    ├── antifraude-split-e-retorno-automatico.md             # Antifraude/3DS 2.0, Split centavos, Webhooks e Polling
    ├── catalogo-intermediadores-gateways-e-infoprodutos.md  # Catálogo oficial (41 provedores/portais)
    └── exemplos-webhooks-e-split-poliglota.md               # HMAC-SHA256, Split centavos e Webhooks em 5 linguagens
```

---

## 💡 Exemplos de Prompts
- *"Calcule o fator de vencimento para 2026-12-01, valide o CNPJ alfanumérico `12ABC34501DE35` e gere a linha digitável em Go e PHP."*
- *"Modele a camada declarativa de retorno CNAB 240/400 no PostgreSQL sem `switch/case` para Bradesco, Itaú, BB e Sicredi."*
- *"Gere um BR Code Pix estático e dinâmico com CRC16-CCITT-FALSE em Rust e Python conforme o Manual de Iniciação do BACEN."*
- *"Quais campos novos do FEBRABAN CNAB 240 v11.0 preciso mapear para Boleto Híbrido (Pix) e Split Tributário (CBS/IBS)?"*
- *"Quais repositórios open source de cobrança bancária em Python/PHP ainda são confiáveis hoje?"*
