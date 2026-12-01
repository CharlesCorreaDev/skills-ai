# CNAB 240 — Cobrança e Pagamentos (FEBRABAN v11.0 / v10.11)

> *Norma vigente:* **Layout Padrão CNAB 240 v11.0 (11/09/2026)** e **v10.11 (21/08/2023)**.

---

## 1. Estrutura Física e Regras Gerais de Formatação

- **Comprimento fixo:** exatamente **240 caracteres** por linha + terminador **`\r\n` (CRLF)** em remessas e retornos.
- **Encoding & Sanitização:** ASCII / ISO-8859-1 sem acentos, cedilha (`ç → c`) ou caracteres de controle.
- **Tipos de campo:**
  - `Num` (numérico): alinhado à **direita**, preenchido com zeros à esquerda (`0`). Valores monetários são informados **em centavos sem ponto/vírgula** (2 casas decimais implícitas, ex.: `R$ 150,40` → `00000000015040`).
  - `Alfa` (alfanumérico): alinhado à **esquerda**, preenchido com espaços em branco (` `) à direita, preferencialmente em maiúsculas.
  - **Datas:** formato `DDMMAAAA` (ou `00000000` quando não aplicável). Horas: `HHMMSS`.

### Hierarquia dos 5 Tipos de Registro (Posição 8 — 1 dígito)

```text
0 — Header de Arquivo        (1 por arquivo: banco, empresa, NSA, data/hora geração, versão layout)
 ├── 1 — Header de Lote      (1 por lote: tipo operação C=Cobrança/P=Pagamento, serviço, forma lançamento)
 │    ├── 3 — Detalhe        (Segmentos sequenciais: P/Q/R/S/Y ou T/U/Y; A/B/J/J-52/O/N)
 │    └── 5 — Trailer de Lote(Total de registros do lote, somatória de títulos/valores)
 └── 9 — Trailer de Arquivo  (Total de lotes e total geral de linhas do arquivo)
```

---

## 2. O que Mudou nas Normas Vigentes (v10.11 → v11.0 — 11/09/2026)

1. **CNPJ Alfanumérico (IN RFB 2.229/2024):** os campos de número de inscrição (`14` posições ou `15` com zero à esquerda quando `Tipo Inscrição = 2`) passam a aceitar caracteres **`A–Z` e `0–9` nas 12 primeiras posições** da raiz/filial, mantendo os **2 dígitos verificadores numéricos**. Nunca converta ou armazene esses campos como `INT`/`BIGINT`.
2. **Reforma Tributária (Split Payment — CBS / IBS):** inclusão de campos e detalhamentos nos registros de cobrança/liquidação para destaque e retenção de tributos sobre consumo (CBS e IBS) ligados ao título liquidado por boleto ou Pix.
3. **Duplicata Escritural:** campos ampliados para vínculo e rastreabilidade com registradoras de duplicatas escriturais.
4. **Boleto Híbrido (Bolepix):** integração oficial de chaves/TXID/URL Pix nos segmentos `Y` da remessa e retorno.

---

## 3. Cobrança Bancária CNAB 240

### 3.1 Remessa (Empresa → Banco)
| Segmento | Obrigatório | Conteúdo Principal |
|---|---|---|
| **P** | **Sim** | Banco/Lote, Código de Movimento (`01` Entrada, `02` Pedido de Baixa, `06` Alteração Vencimento, `09` Protestar, `31` Alteração Outros Dados), Agência/Conta, **Nosso Número**, Carteira, Número do Documento, Vencimento, Valor Nominal, Espécie (`02` DM, `04` DS, `32` Boleto Proposta), Juros/Mora, Desconto 1. |
| **Q** | **Sim** | Dados do Pagador: Tipo Inscrição (`1` CPF, `2` CNPJ alfanumérico), Inscrição, Nome, Endereço, Bairro, CEP, Cidade, UF e Sacador/Avalista. |
| **R** | Opcional | Descontos 2 e 3, Multa (código `1` valor fixo / `2` percentual), Informações/Mensagens ao Pagador, Dados de Débito Automático. |
| **S** | Opcional | Mensagens de texto livre para impressão no boleto (Tipo de Impressão `1`/`2` ou `3` bloco de até 4 linhas). |
| **Y (Y-03 / Y-04 / Y-53)** | Condicional | **Boleto Híbrido (Pix):** Chave Pix / Tipo de Chave, `txid` ou URL do payload Pix (`location`) e detalhamentos de Split/Avalista/Cheque conforme manual do banco. |

### 3.2 Retorno (Banco → Empresa)
| Segmento | Obrigatório | Conteúdo Principal |
|---|---|---|
| **T** | **Sim** | Código de Ocorrência (pos. `16–17`), Identificação do Título/Nosso Número, Carteira, Número do Documento, Vencimento, Valor do Título, Banco/Agência Cobradora, Valor da Tarifa/Custas, **Motivos de Rejeição/Baixa (pos. `214–223` — até 5 subcódigos de 2 chars)**. |
| **U** | **Sim** | Dados financeiros da liquidação/baixa: Juros/Multa/Encargos, Desconto Concedido, Abatimento, IOF, **Valor Pago pelo Pagador**, **Valor Líquido a ser Creditado**, Outras Despesas, Data da Ocorrência e **Data da Efetivação do Crédito**. |
| **Y** | Condicional | Informações adicionais de liquidação via Pix (`e2eid`/canal) ou Split Tributário quando aplicável. |

---

## 4. Pagamentos CNAB 240 (Contas a Pagar — Empresa → Banco)

> [!IMPORTANT]
> **Fim do DOC (2024):** Não utilize Forma de Lançamento `03` (DOC) em novas implementações — o arranjo DOC foi encerrado no Brasil. Use **TED** (`41`/`43`) ou **Pix Transferência** (`45`).

| Segmentos | Forma de Lançamento (Header de Lote) | Finalidade |
|---|---|---|
| **A + B** | `01` Crédito em Conta · `41`/`43` TED · `45` **Pix Transferência** | Transferências para favorecidos. Na forma `45` (Pix), o **Segmento B** carrega a Forma de Iniciação (`01` Telefone, `02` E-mail, `03` CPF/CNPJ, `04` Chave Aleatória EVP, `05` Dados Bancários), a Chave Pix e/ou `txid`. |
| **J + J-52** | `30`/`31` Títulos de Cobrança · `47` **Pix QR Code** | Pagamento de boletos (próprio banco ou outros bancos via código de barras 44 posições) e pagamento de **QR Code Pix** (estático ou dinâmico). O **Segmento J-52** detalha Pagador/Beneficiário ou URL/TXID do QR Code. |
| **O** | `11` Pagamento de Contas e Tributos com Código de Barras | Concessionárias (água, luz, gás, telecom), IPTU, DARF/GPS com código de barras padrão arrecadação (iniciado por `8`). |
| **N** | `16` DARF Normal · `17` GPS · `18` DARF Simples · `35` FGTS | Tributos e guias **sem código de barras**, com layout específico nas posições `18–195` conforme tipo de tributo. |

---

## 5. Checklist de Homologação CNAB 240
1. Validar que **todas as linhas** têm exatamente `240` bytes antes do `\r\n`.
2. Garantir **NSA** (Número Sequencial de Arquivo) estritamente crescente a cada remessa enviada em produção/homologação.
3. Conferir somatória de registros no **Trailer de Lote (`5`)** (inclui Header `1` + Detalhes `3` + Trailer `5`) e no **Trailer de Arquivo (`9`)** (inclui Header `0` + todos os lotes + Trailer `9`).
4. Conferir somatória de valores nominais no Trailer de Lote (quando exigido pelo banco).
5. Tratar todos os campos de inscrição (`CPF`/`CNPJ`) e códigos de ocorrência/motivo como **texto alfanumérico (`VARCHAR`)** com preservação de zeros à esquerda.
