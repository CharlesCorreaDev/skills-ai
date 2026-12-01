# CNAB 400 e Matriz Comparativa dos Bancos Brasileiros

> *Fontes de referência auditadas:* `eduardokum/laravel-boleto`, `Maxwbh/pyCobranca` ([matriz](https://maxwbh.github.io/pyCobranca/bancos/)), `openboleto/OpenCnabPHP` e `whyrnld/banco-inter-api-skill`.

---

## 1. Estrutura Física do CNAB 400

- **Comprimento fixo:** exatamente **400 caracteres** por linha + **`\r\n` (CRLF)**.
- **Registros padrão:**
  - `0` — Header de Arquivo (identificação do banco, código/convênio da empresa, data de gravação, sequencial de remessa).
  - `1` — Registro Detalhe (dados completos de um título em 400 bytes: carteira, nosso número, documento, vencimento, valor, espécie, instrução, dados do pagador).
  - `2`, `3`, `4`, `5`, `7` — Registros opcionais específicos de cada banco (mensagens adicionais, rateio de crédito, e-mail do pagador, **dados de QR Code Pix/Bolepix** em bancos que estenderam o CNAB 400).
  - `9` — Trailer de Arquivo (quantidade total de registros e encerramento).

### Quando escolher API REST vs CNAB 240 vs CNAB 400?
1. **API REST Bancária (Preferencial para tempo real):** emissão instantânea de boleto + QR Code Pix no ato da compra, webhook de liquidação imediata e baixa/alteração sem esperar arquivo retorno D+1 (ex.: Inter v3, BB v2, Itaú, Sicoob v3, Sicredi, BTG).
2. **CNAB 240 (Preferencial para lotes em arquivo):** padrão unificado FEBRABAN (`v11.0` / `v10.11`), obrigatório para **Pagamentos** (`A/B/J/O/N`) e **Extratos** (`E`), além de suportar Split Tributário e CNPJ alfanumérico nativamente.
3. **CNAB 400:** usar apenas para **Cobrança** quando a carteira/convênio do cliente no banco exigir esse formato legado (ex.: certas carteiras do Bradesco, Itaú, Safra ou C6).

---

## 2. Matriz dos Principais Bancos Brasileiros (Vigentes)

| Código | Banco | CNAB 240 | CNAB 400 | API / Bolepix | Particularidades Críticas (Carteira & Nosso Número) |
|:---:|---|:---:|:---:|:---:|---|
| **001** | **Banco do Brasil** | ✅ | ✅ | ✅ API Cobrança v2 | Convênio de **7 dígitos** (padrão atual): Nosso Número de **17 dígitos** (7 do convênio + 10 sequenciais), **sem DV** no código de barras/remessa. Carteira padrão `17` (variação `019`/`027` etc.). |
| **033** | **Santander** | ✅ | ✅ | ✅ API Workspace | Carteira `101` (Cobrança Simples Rápida c/ Registro). Nosso Número de **12 dígitos + 1 DV** (Módulo 11). Atenção ao **Código de Transmissão** de 20 dígitos no CNAB 400. |
| **041** | **Banrisul** | ✅ | ✅ | Parcial | Nosso Número de **8 dígitos + 2 DVs** (duplo dígito calculado em Módulo 10 seguido de Módulo 11). |
| **077** | **Banco Inter** | — | ✅ | ✅ **API v3 (Preferencial)** | Preferir **API v3 (OAuth 2.0 + mTLS)**: emite **Boleto Híbrido (Bolepix)** com `codigoSolicitacao`, `nossoNumero` gerado pelo próprio Inter e Webhook automático. |
| **085** | **Ailos (Cooperativas)** | ✅ | — | ✅ | Opera exclusivamente por **CNAB 240** / API. Exige código da cooperativa + conta + Nosso Número sequencial. |
| **104** | **Caixa (CEF — SIGCB)** | ✅ | — | ✅ Bolepix | Padrão **SIGCB** em **CNAB 240** (CNAB 400 SIGCB obsoleto). Carteira registrada `14`; Nosso Número **17 dígitos** (`14` + 15 sequenciais) + DV Módulo 11 no campo livre. |
| **136** | **Unicred** | ✅ | ✅ | ✅ | Nosso Número de **10 dígitos + 1 DV** (Módulo 11). Carteira registrada padrão `021`/`009`. |
| **208** | **BTG Pactual** | ✅ | — | ✅ API Empresas | Forte adoção de API REST + Bolepix e CNAB 240 para grandes fluxos corporativos. |
| **237** | **Bradesco** | ✅ | ✅ | ✅ API Bradesco | Carteira registrada `09`. Nosso Número **11 dígitos + 1 DV** (Módulo 11 base `7`; se resto = `1`, **DV = `'P'`**; se resto = `0`, DV = `0`). CNAB 400 amplamente exigido em convênios antigos. |
| **336** | **C6 Bank** | — | ✅ | ✅ Bolepix | Opera em CNAB 400 / API; carteira `20`/`21` registrada. |
| **341** | **Itaú** | ✅ | ✅ | ✅ API Boletocode | Carteira registrada `109` (ou `112`). Nosso Número **8 dígitos + 1 DAC** (Módulo 10 calculado sobre `Agência(4) + Conta(5) + Carteira(3) + NossoNúmero(8)`). |
| **422** | **Safra** | — | ✅ | ✅ | Nosso Número **9 dígitos** (com último dígito verificador Módulo 11). |
| **748** | **Sicredi** | ✅ | ✅ | ✅ API Cobrança | Nosso Número **9 dígitos** no formato `AA/BXXXXX-D` (`AA` = 2 dígitos do ano, `B` = byte de geração `2..9`, `XXXXX` = sequencial, `D` = DV Módulo 11). Exige código do posto (2 dígitos). |
| **756** | **Sicoob** | ✅ | ✅ | ✅ API Sicoob v3 | Carteira `1`. Nosso Número **7 dígitos + 1 DV** calculado com Módulo 11 usando **constante multiplicadora fixa `3197`** sobre `Cooperativa(4) + Cliente(10) + NossoNúmero(7)`. |

---

## 3. Pontos Comuns de Rejeição em Homologação por Banco

1. **Banco do Brasil (`001`):** informar DV no Nosso Número quando o convênio tem 7 posições (o convênio de 7 dígitos **não possui DV** no campo Nosso Número).
2. **Bradesco (`237`):** tratar o dígito verificador `'P'` (resto 1 no Módulo 11 base 7) como inteiro ou descartá-lo no CNAB 400.
3. **Itaú (`341`):** calcular o DAC apenas sobre os 8 dígitos do Nosso Número em vez de incluir `Agência + Conta + Carteira + NossoNúmero` (exceto carteiras especiais `126`, `131`, `146`, `150`, `168`).
4. **Sicredi (`748`):** esquecer o byte de geração (`2` para emissão pelo cedente via arquivo/sistema) ou o código do posto de atendimento (`posto`).
5. **Sicoob (`756`):** usar pesos padrão `2..9` em vez da constante cíclica `3, 1, 9, 7` no cálculo do DV do Nosso Número.
