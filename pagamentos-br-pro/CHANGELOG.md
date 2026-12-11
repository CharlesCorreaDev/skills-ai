# Changelog - Pagamentos BR Pro 🏦⚡

## [0.2.1-beta] - 2026-12-10

### Added / Adicionado
- **Fatura Híbrida Boleto + Pix (`references/fatura-boleto-pix-poliglota.md`):** guia de geração de fatura única com Código de Barras ITF-25 (44) + Linha Digitável (47) + QR Code Pix (Bolepix) em **PHP, Python, Node.js, JavaScript, Go, Rust, C#, VB.NET e Delphi**.
- **Embasamento Legal (`references/legislacao-consumidor-ecommerce-e-cambio.md`):** cobertura de CDC (Lei nº 8.078/1990 — direito de arrependimento de 7 dias, garantia legal de 30/90 dias, transparência de juros), Lei do E-commerce (Decreto nº 7.962/2013), Arranjos de Pagamento/MED/LGPD (Lei nº 12.865/2013, Res. BCB 1/2020, Lei nº 13.709/2018), Novo Marco Legal do Câmbio/Importados (Lei nº 14.286/2021, PTAX, IOF e Remessa Conforme) e Pagamentos com Bitcoin/Criptoativos (Lei nº 14.478/2022, Decreto nº 11.563/2023 e IN RFB 1.888/2019), com referência ao repositório aberto [`ctresb/leis`](https://github.com/ctresb/leis).

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todos os marcos notáveis da skill `pagamentos-br-pro` são documentados neste arquivo seguindo [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [SemVer 2.0.0](https://semver.org/lang/pt-BR/).

---

## [0.2.0-beta] - 2026-12-01

### Added / Adicionado
- **Expansão Completa para Intermediadores, Adquirentes, Gateways, Checkout, Antifraude, Split & Webhooks:**
  - **Topologia expandida para 10 Subagentes Funcionais** incluindo especialistas em Checkout/WhiteLabel/Split e Antifraude/Webhooks/Cross-Border, além de 2 novos portões obrigatórios (PCI-DSS SAQ-A + centavos inteiros; HMAC em tempo constante + idempotência).
  - **Guia de Credenciais, Checkout & WhiteLabel (`references/intermediadores-credenciais-e-modelos.md`):** obtenção de chaves (`Public` vs `Secret`, OAuth 2.0, mTLS, Basic, `MerchantId/Key`), Sandbox vs Produção, Checkout Transparente SAQ-A, Subcontas KYC/KYB, Carrinho/Frete/Faturas/Recorrência, Tap-to-Pay e Google Pay.
  - **Antifraude, Split & Retorno Automático (`references/antifraude-split-e-retorno-automatico.md`):** pré-autorização + análise + captura, Device Fingerprint, 3DS 2.0, gestão de chargebacks, Split comercial em centavos inteiros (`bps`, invariante de soma e mapa de provedores) vs Split Tributário, e pipeline de webhooks em 5 etapas + reconciliação ativa.
  - **Catálogo de 41 Provedores e Portais (`references/catalogo-intermediadores-gateways-e-infoprodutos.md`):** Mercado Pago, PagBank, Pagar.me, Asaas, Iugu, Vindi, Efí Pay, Safe2Pay, Cobre Fácil, InfinitePay, Barte, PagBrasil, Inter, Yampi, Cielo, Rede, Getnet, Stone Online (aviso de migração p/ Pagar.me v5), Elo, Amex, SumUp, Authorize.Net, Google Pay, NuPay, PicPay, PayPal, Neteller, Hotmart, Kiwify, Eduzz, Monetizze, HeroSpark, PerfectPay, Cakto, Kirvano, Payhip, Stripe, EBANX, dLocal, Wise e Payoneer.
  - **Schemas & Exemplos Poliglotas (`schemas/gateway-webhooks-e-split.sql`, `schemas/catalogo-canonico-eventos.json` v1.1.0, `references/exemplos-webhooks-e-split-poliglota.md`):** DDL de eventos, idempotência e regras de split + implementações em Python, PHP, Node.js, Rust e Go.

---

## [0.1.0-beta] - 2026-12-01

### Added / Adicionado
- **Lançamento Inicial da Skill `pagamentos-br-pro` (`v0.1.0-beta`)** por Charles Corrêa:
  - **Topologia de 8 Subagentes Funcionais** cobrindo triagem normativa, CNAB 240/400, Boletos/ITF-25, Pix/BR Code/DICT, Conciliação/Dicionário Declarativo, Exemplos Poliglotas, Segurança/Vigência e Documentação Bilíngue.
  - **Auditoria Completa de Vigência (`references/auditoria-repositorios-e-fontes.md`):** validação via API GitHub e HTTP dos 34 repositórios e portais oficiais BACEN/FEBRABAN/Bancos, separando referências ativas (2025/2026) de falsos-positivos (CNAB cloud-native), arquivados e obsoletos pré-2025.
  - **CNAB 240 & CNAB 400 (`references/cnab-240-cobranca-e-pagamentos.md`, `references/cnab-400-cobranca-e-bancos.md`):** cobertura do Layout FEBRABAN CNAB 240 v11.0 (11/09/2026 — CNPJ alfanumérico, Split Payment CBS/IBS, Duplicata Escritural, Boleto Híbrido/Segmento Y) e v10.11, além da matriz de bancos (`001`, `033`, `041`, `077`, `085`, `104`, `136`, `208`, `237`, `336`, `341`, `422`, `748`, `756`).
  - **Boletos, Código de Barras & Linha Digitável (`references/boletos-codigo-barras-linha-digitavel.md`):** ITF-25 (44 posições), Linha Digitável (47), Módulo 10/11, Fator de Vencimento pós-22/02/2025 (ciclo `1000..9999`), CNPJ Alfanumérico (IN RFB 2.229/2024 com `ord(c) - 48`), Boleto Híbrido e COMPE por Imagem.
  - **Pix BACEN, BR Code & DICT (`references/pix-bacen-brcode-e-dict.md`):** especificação `bacen/pix-api` v2.10.0 / v2.11.0-rc1 (incluindo Pix Automático `/rec`, `/cobr`, `/solicrec`, Split Tributário e status de Boleto Híbrido), BR Code EMV TLV + CRC16-CCITT-FALSE e API DICT.
  - **Conciliação & Camada Declarativa (`references/conciliacao-extratos-e-dicionario-ocorrencias.md`, `schemas/`):** DDL SQL (`cnab_ocorrencias_mapa`, `cnab_motivos_mapa`, `cnab_retornos_processados`) e catálogo JSON canônico com fallback `OCORRENCIA_DESCONHECIDA`.
  - **Exemplos Poliglotas (`references/exemplos-poliglotas.md`):** implementações vigentes e sem dependências externas em **Python, PHP, Node.js, Rust e Go**.
  - **Documentação Bilíngue:** `README.md` (PT-BR) e `README.en.md` (EN).
