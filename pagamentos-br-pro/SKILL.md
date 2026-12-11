---
name: pagamentos-br-pro
description: Especialista em ecossistema bancário e meios de pagamento do Brasil vigente — CNAB 240 (FEBRABAN v11.0 / v10.11) e CNAB 400 (Cobrança e Pagamentos), Boletos Bancários e Híbridos/Bolepix (ITF-25, Linha Digitável, Módulo 10/11, Fator pós-22/02/2025, CNPJ Alfanumérico IN RFB 2.229/2024), Pix BACEN (API v2.10/v2.11, BR Code EMV/CRC16, DICT, Pix Automático), Intermediadores, Adquirentes e Gateways (Mercado Pago, PagBank, Pagar.me, Asaas, Iugu, Vindi, Efí Pay, Safe2Pay, Cobre Fácil, InfinitePay, Barte, PagBrasil, Inter, Cielo, Rede, Getnet, Google Pay, NuPay, PicPay, PayPal, Hotmart, Kiwify, Eduzz, Monetizze, Cakto, Kirvano, Stripe, EBANX, dLocal), Checkout Transparente (SAQ-A), WhiteLabel, Carrinho/Faturas, Antifraude/3DS 2.0, Split de Pagamento e Webhooks com exemplos em Python, PHP, Node.js, Rust e Go. Não use para emissão de NF-e/contabilidade fiscal sem fluxo de pagamento.
---

# Pagamentos BR Pro 🏦⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Bancos (CNAB/Boletos/Pix), Intermediadores, Adquirentes & Gateways Brasil (v0.2.0-beta)**

[Português](README.md) · [English](README.en.md) · [Changelog](CHANGELOG.md) · [VERSION](VERSION)

---

## 🏛️ Topologia dos 10 Subagentes (Papéis Funcionais)

| # | Papel Funcional | Responsabilidade Principal | Referências Sob Demanda |
|---|---|---|---|
| 1 | **Orquestrador de Pagamentos & Triagem Normativa** | Classifica a demanda e aplica os portões de vigência/segurança | `SKILL.md`, [`references/auditoria-repositorios-e-fontes.md`](references/auditoria-repositorios-e-fontes.md) |
| 2 | **Especialista em CNAB 240 & 400 (Cobrança e Pagamentos)** | Remessa/Retorno posicional FEBRABAN v11.0/v10.11 (`P/Q/R/S/T/U/Y`, `A/B/J/J-52/O/N`) | [`references/cnab-240-cobranca-e-pagamentos.md`](references/cnab-240-cobranca-e-pagamentos.md), [`references/cnab-400-cobranca-e-bancos.md`](references/cnab-400-cobranca-e-bancos.md) |
| 3 | **Especialista em Boletos, Código de Barras & Linha Digitável** | ITF-25 (44), Linha Digitável (47), Módulo 10/11, Fator pós-22/02/2025, CNPJ Alfa, Bolepix | [`references/boletos-codigo-barras-linha-digitavel.md`](references/boletos-codigo-barras-linha-digitavel.md) |
| 4 | **Especialista em Pix, BR Code (EMV) & API DICT (BACEN)** | API Pix v2.10/v2.11 (`cob`/`cobv`/`cobr`/`loc`/`rec`), BR Code EMV/CRC16, DICT, mTLS | [`references/pix-bacen-brcode-e-dict.md`](references/pix-bacen-brcode-e-dict.md) |
| 5 | **Arquiteto de Conciliação & Dicionário Declarativo** | Extratos CNAB 240 Seg. `E`, ocorrências/motivos CNAB e webhooks unificados | [`references/conciliacao-extratos-e-dicionario-ocorrencias.md`](references/conciliacao-extratos-e-dicionario-ocorrencias.md), [`schemas/`](schemas/cnab-ocorrencias-motivos.sql) |
| 6 | **Engenheiro de Exemplos Poliglotas** | Código sem deps externas em Python, PHP, Node.js, Rust e Go | [`references/exemplos-poliglotas.md`](references/exemplos-poliglotas.md), [`references/exemplos-webhooks-e-split-poliglota.md`](references/exemplos-webhooks-e-split-poliglota.md) |
| 7 | **Auditor de Vigência, Segurança & SemVer** | Bloqueia normas caducas (DOC, sem registro), exige mTLS/PCI/LGPD e anti-alucinação | Regras abaixo + [`VERSION`](VERSION) |
| 8 | **Documentador Técnico Bilíngue (PT-BR / EN)** | Mantém paridade técnica entre PT-BR e EN | [`README.md`](README.md), [`README.en.md`](README.en.md) |
| 9 | **Especialista em Intermediadores, Checkout Transparente, WhiteLabel & Split** | Credenciais, SAQ-A, subcontas KYC/KYB, faturas/carrinho, adquirentes e Split | [`references/intermediadores-credenciais-e-modelos.md`](references/intermediadores-credenciais-e-modelos.md), [`references/catalogo-intermediadores-gateways-e-infoprodutos.md`](references/catalogo-intermediadores-gateways-e-infoprodutos.md) |
| 10 | **Especialista em Antifraude (3DS 2.0), Webhooks & Infoprodutos/Cross-Border** | Device fingerprint, pré-auth/captura, HMAC-SHA256, chargeback, infoprodutos e LATAM | [`references/antifraude-split-e-retorno-automatico.md`](references/antifraude-split-e-retorno-automatico.md), [`schemas/gateway-webhooks-e-split.sql`](schemas/gateway-webhooks-e-split.sql) |

---

## 🛡️ Regras Críticas e Portões de Vigência (OBRIGATÓRIO)

1. **Fator de Vencimento Pós-22/02/2025:** nunca subtraia `(data - 1997-10-07)` sem ciclo modular `1000..9999` (`limit = dias % 9000; limit if limit >= 1000 else limit + 9000`; `0000` sem vencimento).
2. **CNPJ Alfanumérico (IN RFB 2.229/2024):** padrão `[A-Z0-9]{12}[0-9]{2}`, sanitizar com `[^A-Z0-9]` após uppercase (proibido `\D`), DV via `ord(c) - 48`.
3. **Boleto Sempre Registrado (CIP/NPC) & Fim do DOC:** cobrança sem registro é proibida; em pagamentos CNAB 240, use TED ou Pix (`45`), nunca DOC.
4. **Camada Declarativa (CNAB & Webhooks):** zero `switch/case` espalhado; códigos bancários como `VARCHAR`, motivos ligados à ocorrência pai, fallback `OCORRENCIA_DESCONHECIDA` / `EVENTO_DESCONHECIDO` sem descarte.
5. **Segurança Bancária, LGPD & Anti-Alucinação:** mTLS obrigatório onde exigido, nunca versionar `.pem`/`.pfx`/chaves, mascarar PII em logs, nunca inventar posições CNAB ou endpoints fora dos manuais oficiais.
6. **PCI-DSS SAQ-A & Valores em Centavos Inteiros:** no Checkout Transparente, dados crus de cartão (PAN/CVV) devem ser tokenizados **exclusivamente no frontend** via SDK do PSP (nunca tocar o backend). Todo valor monetário e cálculo de Split deve operar em **centavos inteiros / basis points** (zero `float`/`double`), com invariante `soma(partes) == valor_bruto_centavos`.
7. **Webhooks em Tempo Constante, Idempotência & Reconciliação Ativa:** validar assinatura HMAC-SHA256 em tempo constante (`hmac.compare_digest` / `hash_equals` / `timingSafeEqual`), responder HTTP `200`/`204` rápido enfileirando o payload, garantir idempotência por `(provedor, event_id)` e manter polling de reconciliação para eventos perdidos.

---

## 📚 Índice Modular (Carregamento Sob Demanda)

### Referências Bancárias & Normativas (`references/`)
- [Auditoria de Repositórios e Fontes Vigentes vs. Descartadas](references/auditoria-repositorios-e-fontes.md)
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
- [DDL CNAB Ocorrências, Motivos e Idempotência](schemas/cnab-ocorrencias-motivos.sql)
- [DDL Gateways, Webhooks e Split em Centavos](schemas/gateway-webhooks-e-split.sql)
- [Catálogo Canônico de Eventos JSON (Bancos + Gateways)](schemas/catalogo-canonico-eventos.json)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
