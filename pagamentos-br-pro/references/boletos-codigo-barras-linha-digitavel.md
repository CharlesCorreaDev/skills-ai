# Boletos Bancários, Código de Barras (ITF-25), Linha Digitável & CNPJ Alfanumérico

> *Normas vigentes:* **FEBRABAN (Fator de Vencimento pós-22/02/2025)** · **CIP/NPC (Boleto Registrado)** · **COMPE por Imagem** · **IN RFB 2.229/2024 (CNPJ Alfanumérico)**.

---

## 1. Anatomia do Código de Barras (44 Posições — ITF-25)

O código de barras de boletos bancários utiliza a simbologia **Intercalado 2 de 5 (ITF-25)** com exatamente **44 dígitos numéricos**:

| Posições | Tamanho | Campo | Regra Vigente |
|---|---|---|---|
| `01–03` | 3 | **Banco (COMPE)** | Código do banco emissor (ex.: `001`, `237`, `341`, `756`). |
| `04–04` | 1 | **Moeda** | `9` = Real (BRL). |
| `05–05` | 1 | **DAC / DV Geral** | Módulo 11 (pesos `2..9` da direita para a esquerda) sobre as **43 demais posições** (`01–04` + `06–44`). Se resultado = `0`, `1`, `10` ou `11` → **DV = `1`**. |
| `06–09` | 4 | **Fator de Vencimento** | Número de dias calculado em **ciclo modular `1000..9999`** (ou `0000` se sem vencimento). |
| `10–19` | 10 | **Valor Nominal** | Em centavos, zeros à esquerda (ex.: `R$ 150,00` → `0000015000`; `0000000000` se valor aberto). |
| `20–44` | 25 | **Campo Livre** | Estrutura exclusiva definida por cada banco (carteira, agência, conta/convênio, nosso número). |

---

## 2. Fator de Vencimento Pós-22/02/2025 (CRÍTICO!)

A data-base original da FEBRABAN é **07/10/1997**. Em **21/02/2025**, a contagem atingiu o teto de 4 dígitos (`9999`). A partir de **22/02/2025**, o fator reiniciou em **`1000`** num ciclo modular de `9000` dias (válido até 13/10/2049).

```text
1997-10-07 ──▶ Fator 0000 (Base original)
2025-02-21 ──▶ Fator 9999 (Último dia do 1º ciclo)
2025-02-22 ──▶ Fator 1000 (Reinício oficial FEBRABAN!)
2026-12-01 ──▶ Fator 1647 (Exemplo vigente)
```

- **Fórmula vigente (Ida: Data → Fator):**
  ```text
  dias = (data_vencimento - 1997-10-07).days
  resto = dias % 9000
  fator = resto if resto >= 1000 else resto + 9000
  ```
- **Fórmula inversa (Volta: Fator → Data):**
  Para títulos atuais (ciclo vigente pós-2025), se o fator lido em um boleto emitido a partir de 2025 for `< 1000`, ele é inválido; no intervalo `1000..9999` dentro do ciclo atual (`2025-02-22` a `2049-10-13`), soma-se `9000` quando decodificando datas pós-2025 (`base_1997 + (fator + 9000) dias` se `fator < 4000` ou conforme janela temporal do título).

---

## 3. Conversão Código de Barras (44) → Linha Digitável (47)

A linha digitável reorganiza os mesmos 44 dígitos em **5 campos (47 dígitos)** adicionando **3 DVs em Módulo 10**:

| Campo | Composição | Máscara de Exibição |
|---|---|---|
| **Campo 1** | `Bar[0:3]` (Banco) + `Bar[3:4]` (Moeda) + `Bar[19:24]` (5 primeiros dígitos do Campo Livre) + **`DV1` (Mód 10)** | `AAAAA.BBBBB` |
| **Campo 2** | `Bar[24:34]` (10 dígitos seguintes do Campo Livre) + **`DV2` (Mód 10)** | `CCCCC.CCCCCC` |
| **Campo 3** | `Bar[34:44]` (10 últimos dígitos do Campo Livre) + **`DV3` (Mód 10)** | `DDDDD.DDDDDD` |
| **Campo 4** | `Bar[4:5]` (**DV Geral** — 1 dígito) | `E` |
| **Campo 5** | `Bar[5:9]` (Fator de Vencimento 4 dígitos) + `Bar[9:19]` (Valor 10 dígitos) | `FFFFFFFFFFFFFF` |

### Algoritmos Oficiais dos Dígitos Verificadores
- **Módulo 10 (Campos 1, 2 e 3 da Linha Digitável):**
  1. Percorra os dígitos da **direita para a esquerda** multiplicando alternadamente por `2, 1, 2, 1...`.
  2. Se o produto for `>= 10`, some os dígitos do produto (ex.: `14 → 1 + 4 = 5`, equivalente a `p - 9`).
  3. Some tudo, obtenha `resto = soma % 10`.
  4. `dv = 0` se `resto == 0`, senão `10 - resto`.
- **Módulo 11 (DV Geral — Posição 5 do Código de Barras):**
  1. Concatene as 43 posições (`Bar[0:4] + Bar[5:44]`).
  2. Percorra da **direita para a esquerda** multiplicando pelos pesos cíclicos `2, 3, 4, 5, 6, 7, 8, 9, 2, 3...`.
  3. `resto = soma % 11` e `dv = 11 - resto`.
  4. Se `dv` for `0`, `1`, `10` ou `11` (ou `resto` em `{0, 1, 10}`), force **`dv = 1`**.

---

## 4. Campo Livre (Posições `20–44` — 25 Dígitos) nos Principais Bancos

| Banco | Composição Exata dos 25 Dígitos do Campo Livre |
|---|---|
| **001 — Banco do Brasil** *(Convênio 7 dígitos)* | `000000` (6 zeros) + `Convênio` (7) + `Complemento/NossoNúmero` (10) + `Carteira` (2, ex. `17`) |
| **237 — Bradesco** | `Agência sem DV` (4) + `Carteira` (2, ex. `09`) + `NossoNúmero` (11) + `Conta sem DV` (7) + `0` (1) |
| **341 — Itaú** *(Carteiras padrão ex. `109`)* | `Carteira` (3) + `NossoNúmero` (8) + `DAC NossoNúmero` (1) + `Agência` (4) + `Conta` (5) + `DAC Ag/Conta` (1) + `000` (3) |
| **033 — Santander** | `9` (1 fixo) + `Código Beneficiário/PSK` (7) + `NossoNúmero com DV` (13) + `IOF` (1, `0`) + `Tipo Modalidade/Carteira` (3, ex. `101`) |
| **104 — Caixa (SIGCB)** | `Código Beneficiário` (6) + `DV Beneficiário` (1) + `NN[0..2]` (3) + `Constante Emissão` (1, `4`=beneficiário) + `NN[3..5]` (3) + `Constante Cobrança` (1, `1`=registrada) + `NN[6..14]` (9) + `DV Campo Livre` (1) |

*(Consulte sempre o manual vigente do convênio antes de gerar campo livre de carteiras especiais.)*

---

## 5. CNPJ Alfanumérico (IN RFB 2.229/2024 — Vigente desde Julho/2026)

Desde **31/07/2026**, novos CNPJs podem conter letras maiúsculas **`A–Z`** nas 12 primeiras posições, coexistindo para sempre com os CNPJs numéricos antigos:

| Atributo | Regra Vigente |
|---|---|
| Formato | **`[A-Z0-9]{12}[0-9]{2}`** (14 posições; os 2 DVs finais permanecem numéricos) |
| Sanitização | **Proibido** usar `\D`; converta para maiúsculas e remova apenas `[^A-Z0-9]` |
| Cálculo dos DVs | Mesmo **Módulo 11** (pesos `5..2, 9..2` para DV1 e `6..2, 9..2` para DV2), usando **`valor = ord(caractere) - 48`** |
| Exemplos de conversão | `'0' → 0`, `'9' → 9`, `'A' → 17`, `'B' → 18`, …, `'Z' → 42` |
| Vetor Oficial de Teste | `12ABC34501DE35` → DVs válidos `3` e `5` |

---

## 6. Boleto Registrado (CIP/NPC), Boleto Híbrido (Bolepix) & COMPE por Imagem

- **Boleto Sempre Registrado:** todo título precisa conter **CPF ou CNPJ válido do pagador**, valor, vencimento e prévio registro no banco (API ou CNAB) na Câmara Interbancária de Pagamentos (CIP/NPC).
- **Boleto Híbrido (Bolepix):** exibe no mesmo documento PDF o **Código de Barras + Linha Digitável** e o **QR Code Pix + Copia e Cola**. Ao ser pago por qualquer um dos dois canais, o outro é liquidado/baixado automaticamente (`REMOVIDA_PELO_PSP_BOLETO` / `CONCLUIDA_POR_OUTRO_ARRANJO` na API Pix).
- **COMPE por Imagem (FEBRABAN):** ao gerar PDF/imagem para impressão, garanta **resolução mínima de 200 DPI** (recomendado 300 DPI), barras ITF-25 nítidas em preto puro (`#000000`) sobre fundo branco (`#FFFFFF`) e *quiet zone* lateral limpa de no mínimo `6,5 mm` para leitura em caixa eletrônico e aplicativo bancário.
