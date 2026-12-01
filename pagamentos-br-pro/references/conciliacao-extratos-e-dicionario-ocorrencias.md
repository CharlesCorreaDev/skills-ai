# Extratos Bancários FEBRABAN e Camada Declarativa de Ocorrências & Rejeições

> *Normas vinculadas:* [Padronização de Extratos FEBRABAN](https://portal.febraban.org.br/pagina/3345/33/pt-br/padronizacao-extratos) · [Códigos Publicados FEBRABAN](https://portal.febraban.org.br/CodigosPublicados) · Schemas em [`schemas/cnab-ocorrencias-motivos.sql`](../schemas/cnab-ocorrencias-motivos.sql) e [`schemas/catalogo-canonico-eventos.json`](../schemas/catalogo-canonico-eventos.json).

---

## 1. Padronização de Extratos Bancários (CNAB 240 — Segmento `E`)

Para conciliação automática de conta corrente via arquivo (sem *screen scraping*):
- **Header de Lote (`1`):** Operação `E` (Extrato para Conciliação), Serviço `04` (Conciliação Bancária), contendo Agência, Conta e **Saldo Inicial** (Data, Valor e Situação `D`/`C`).
- **Detalhe (`3` — Segmento `E`):** um registro por lançamento em conta com:
  - Natureza do lançamento (`DPV` disponível / `SCR` vinculado / `SSR` bloqueado).
  - Tipo de Complemento e Complemento do Lançamento (histórico / contraparte).
  - **Data Contábil** e **Data do Lançamento** (`DDMMAAAA`).
  - **Valor do Lançamento** (centavos) + **Tipo (`D` Débito / `C` Crédito)**.
  - **Categoria do Lançamento** (tabela padrão FEBRABAN: ex. `101` Cheques, `102` Encargos, `104` Lançamento a Crédito, `117` Transferência/Pix, `201` Depósitos) + Código Histórico do Banco + Número do Documento.
- **Trailer de Lote (`5`):** **Saldo Final** (`Data`, `Valor`, `Situação D/C`), Somatório de Débitos e Somatório de Créditos para batimento contábil exato.

---

## 2. Arquitetura Declarativa para Ocorrências e Rejeições CNAB

> **Regra de Ouro:** Para evitar um mar de `switch/case` espalhado pelo código de conciliação, a tradução de ocorrências e rejeições deve funcionar como uma **camada de mapeamento declarativa** (em banco de dados ou JSON/YAML versionado por **banco + layout + produto**), convertendo códigos específicos do banco para uma **taxonomia canônica única** do domínio.

### 2.1 Catálogo Canônico de Eventos (Domínio Fechado)
O motor de conciliação enxerga apenas estes identificadores (definidos em [`schemas/catalogo-canonico-eventos.json`](../schemas/catalogo-canonico-eventos.json)):

1. **`TITULO_REGISTRADO`**: entrada confirmada no banco; título passa para ativo/em aberto (`impacto_status_titulo = 'REGISTRADO'`).
2. **`TITULO_LIQUIDADO`**: pagamento confirmado; dispara baixa financeira, cálculo de encargos/descontos e lançamento de tarifa (`impacto_status_titulo = 'LIQUIDADO'`, `gera_movimento_financeiro = true`).
3. **`TITULO_BAIXADO`**: baixado sem liquidação (a pedido do cedente, decurso de prazo ou protesto baixado).
4. **`TITULO_REJEITADO_ENTRADA`**: banco recusou o registro inicial; título volta para correção.
5. **`INSTRUCAO_CONFIRMADA`**: alteração de vencimento, abatimento, protesto ou negativação aceita pelo banco (`impacto_status_titulo = NULL`).
6. **`INSTRUCAO_REJEITADA`**: comando posterior recusado; título permanece registrado, mas o sistema alerta falha na instrução (`impacto_status_titulo = NULL`).
7. **`TARIFA_DEBITADA`**: cobrança de custas/tarifas sem alterar o status principal do título (`impacto_status_titulo = NULL`, `gera_movimento_financeiro = true`).
8. **`OCORRENCIA_INFORMATIVA`**: avisos de cartório, sustação ou movimentações que geram apenas log no histórico (`impacto_status_titulo = NULL`).
9. **`OCORRENCIA_DESCONHECIDA`** *(Fallback obrigatório)*: código novo/não mapeado; **nunca descarte a linha** — salve o código bruto e envie para fila de revisão operacional.

### 2.2 Por que Contexto Completo + `impacto_status_titulo NULL`?
- Um mesmo código (ex.: `'09'` ou `'17'`) pode significar ações distintas entre bancos diferentes ou entre **CNAB 240** e **CNAB 400** do mesmo banco. Por isso a chave única é sempre `(codigo_banco, produto, layout, codigo_ocorrencia_banco)`.
- Permitir `impacto_status_titulo = NULL` impede que uma tarifa de manutenção (`28`) ou instrução rejeitada (`26`) derrube erroneamente um título que já está `REGISTRADO` ou `LIQUIDADO`.

### 2.3 Por que Motivos Devem Ser Amarrados à Ocorrência Pai?
No retorno CNAB 240 (Segmento `T`, posições `214–223`), vêm até **5 códigos de motivo concatenados de 2 em 2 caracteres** (10 posições). No CNAB 400, variam conforme o banco em blocos de 2 chars.

Esses subcódigos **não são globais**: o motivo `'08'` na ocorrência `'03'` (*Entrada Rejeitada: Nosso número inválido*) significa algo completamente diferente de `'08'` na ocorrência `'28'` (*Débito de Tarifas: Manutenção*). Por isso a chave de busca da tabela `cnab_motivos_mapa` inclui obrigatoriamente `codigo_ocorrencia_banco`.

### 2.4 Fluxo de Resolução em 3 Passos no Parser
1. **Busca a ocorrência** por `(codigo_banco, produto, layout, codigo_ocorrencia_banco)`. Se não existir, retorna `OCORRENCIA_DESCONHECIDA` com o código bruto preservado e alerta operacional.
2. **Fatia e traduz os motivos** (quando `exige_motivos == true` ou string bruta não vazia):
   - Quebra a string bruta em blocos fixos de **2 caracteres** (`str_split($raw, 2)` / fatias `[i:i+2]`).
   - Descarta blocos vazios (`"00"`, `"  "`).
   - Busca `(codigo_banco, produto, layout, codigo_ocorrencia_banco, codigo_motivo_banco)`. Se não encontrar, preserva `{"codigo": subcodigo, "categoria_motivo": "OUTROS", "acao_sugerida": "REVISAO_MANUAL", "descricao": "Motivo não mapeado no dicionário"}`.
3. **Entrega o DTO normalizado** ao motor de conciliação (registrando `sha256_arquivo + numero_linha` em `cnab_retornos_processados` para garantir idempotência).

### 2.5 Boas Práticas Obrigatórias de Manutenção
- **Versione os dicionários no Git** (JSON/PHP/migrations) para revisão em Pull Requests e carregue em memória/Redis durante o processamento em lote.
- **Sempre trate códigos como `VARCHAR`**, nunca como inteiro — preserva zeros à esquerda (`'02'`, `'08'`) e letras (`'A1'`, `'B8'`).
- **Separe `descricao_oficial` de `mensagem_amigavel`**: a primeira serve para abrir chamado/homologar com o suporte do banco; a segunda orienta o operador financeiro no ERP.
