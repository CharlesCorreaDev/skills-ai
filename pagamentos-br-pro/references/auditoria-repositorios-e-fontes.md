# Auditoria de Repositórios e Fontes Oficiais (Vigência 2025/2026)

> *by Charles Corrêa — Ecossistema Skills AI* • **Engenharia Reversa e Curadoria de Fontes (`pagamentos-br-pro`)**

Todas as fontes e repositórios fornecidos foram inspecionados em **01/12/2026** via API do GitHub e requisições HTTP diretas, separando rigorosamente **o que está vigente hoje** do que está arquivado, obsoleto (pré-reset do fator de vencimento / pré-Pix / pré-CNPJ alfanumérico) ou é falso-positivo.

---

## 1. Fontes Oficiais Normativas & Portais Técnicos Vigentes

| Fonte | Status HTTP / GitHub | Papel Normativo |
|---|---|---|
| [`bacen/pix-api`](https://github.com/bacen/pix-api) | **ATIVO** (★3014, `2026-10-29`, `v2.10.0` estável / `v2.11.0-rc1`) | Especificação OpenAPI oficial do Pix BACEN (`cob`, `cobv`, `lotecobv`, `loc`, `pix`, `devolucao`, `rec`/`cobr` Pix Automático, webhooks e Split Tributário). |
| [Manual de Padrões para Iniciação do Pix (BACEN)](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/II_ManualdePadroesparaIniciacaodoPix.pdf) | **200 OK** (PDF) | Norma oficial do **BR Code** (EMV QRCPS-MPM), tags TLV `00..63`, cálculo **CRC16-CCITT-FALSE** e QR estático/dinâmico. |
| [API DICT — BACEN](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html) | **200 OK** (HTML) | Diretório de Identificadores de Contas Transacionais (chaves Pix, consultas, portabilidade/reivindicação, infrações e MED). |
| [Layout Padrão CNAB 240 v11.0 (11/09/2026)](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Layout%20padrao%20CNAB240%20V%2011_0%20-%202026_09_11.pdf) | **200 OK** (PDF) | **Norma CNAB 240 vigente:** CNPJ Alfanumérico, Reforma Tributária (Split Payment CBS/IBS), Duplicata Escritural e Boleto Híbrido. |
| [Layout Padrão CNAB 240 v10.11 (21/08/2023)](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Layout%20padrao%20CNAB240%20V%2010%2011%20-%2021_08_2023.pdf) | **200 OK** (PDF) | Referência de transição ainda aceita pela maioria dos bancos comerciais durante a migração para v11.0. |
| [Portal Layout FEBRABAN](https://portal.febraban.org.br/pagina/3425/33/pt-br/layout-febraban) | **200 OK** | Hub oficial dos layouts CNAB 240, CNAB 150 e notas técnicas. |
| [Padronização de Extratos FEBRABAN](https://portal.febraban.org.br/pagina/3345/33/pt-br/padronizacao-extratos) | **200 OK** | Norma de conciliação de extratos em CNAB 240 (Segmento `E`). |
| [Códigos de Bancos Publicados (FEBRABAN)](https://portal.febraban.org.br/CodigosPublicados) | **200 OK** | Relação oficial de códigos COMPE e ISPB das instituições participantes. |
| [COMPE por Imagem (FEBRABAN)](https://portal.febraban.org.br/pagina/3169/33/pt-br/compe-por-imagem) | **200 OK** | Requisitos técnicos de leitura ótica/impressão para compensação por imagem de boletos/cheques. |
| [Portal Leiautes Banco do Brasil](https://www.bb.com.br/site/pro-seu-negocio/aplicativos-leiautes-de-arquivos/) | **WAF (403 p/ bots)** | Portal oficial BB (acessar via navegador para baixar leiautes específicos de convênios BB). |
| [Campos do Boleto Bancário (Facil123)](https://facil123.com.br/blog/boleto-bancario-campos/) | **200 OK** | Guia didático complementar sobre anatomia dos campos impressos do boleto. |
| [Laravel Boleto Docs](https://laravel-boleto.readthedocs.io/en/latest/) | **200 OK** | Documentação técnica oficial do `eduardokum/laravel-boleto`. |
| [PyCobrança — Matriz de 19 Bancos](https://maxwbh.github.io/pyCobranca/bancos/) | **200 OK** | Matriz atualizada de 19 bancos (Boleto, Pix/Bolepix, CNAB 240/400 e CNPJ Alfanumérico). |

---

## 2. Repositórios Open Source ATIVOS e VÁLIDOS

| Repositório | Linguagem | Último Push / Estrelas | O que Aproveitar (Vigente) |
|---|---|---|---|
| `eduardokum/laravel-boleto` | PHP | `2026-11-03` (★629) | Referência máxima em PHP: 27 bancos, fator de vencimento cíclico pós-2025 validado, CNAB 240 (10 bancos) e CNAB 400 (26 bancos). |
| `kivanio/brcobranca` | Ruby | `2026-10-01` (★380) | Referência consolidada em Ruby para emissão de boletos e arquivos CNAB. |
| `openboleto/OpenCnabPHP` | PHP | `2026-06-08` (★214) | Arquitetura declarativa de layouts em `src/resources/B001..B756` (13 bancos + genérico). |
| `akretion/boleto_cnab_api` | Ruby | `2026-11-04` (★59) | Wrapper API REST ativo sobre `brcobranca`. |
| `whyrnld/banco-inter-api-skill` | Python | `2026-08-20` (★21) | Referência moderna para API Banco Inter v3 (OAuth 2.0 + mTLS, Pix, Pix Automático, Bolepix, Webhooks). |
| `Maxwbh/pyCobranca` | Python | `2026-12-01` (★10) | Engine moderna em Python puro: 19 bancos, CNAB 240/400, Bolepix e **CNPJ Alfanumérico (IN RFB 2.229/2024)**. |
| `Maxwbh/cobranca-api` | Python | `2026-12-01` (★8) | API REST complementar sobre `pyCobranca`. |
| `adrianotrentim/bancobr-net` | C# | `2026-11-12` (★6) | Referência ativa em .NET para bancos brasileiros. |
| `marcelo-lourenco/cnab` | JavaScript | `2026-06-22` (★6) | Inspetor visual posicional para CNAB 150/240/400. |
| `marcelo-lourenco/cnab-convert` | JavaScript | `2025-01-27` (★4) | Simulador de conversão Remessa → Retorno para testes/homologação. |
| `redlotus-dev/farialimer` | Python | `2026-04-08` (★6) | Parser/writer moderno para documentos financeiros brasileiros. |
| `eosloan/cnab-tools` | TypeScript | `2026-06-16` (★3) | Utilitários CNAB em TypeScript. |
| `armelingu/opencnab` | Python | `2026-11-09` (★2) | Biblioteca Python ativa para leitura/geração CNAB 240/400. |

---

## 3. Referências Parciais (Usar Apenas Estrutura / Validar Vigência)

- `glauberportella/cnab-layouts` (★43, YAML, `2021-11-21`): excelente modelo declarativo YAML por segmento/campo, mas exige revisão para **FEBRABAN v11.0**, CNPJ alfanumérico e Pix.
- `Ewersonfc/CNABPagamento` (★4, PHP, `2022-09-14`): boa referência para estrutura de segmentos de Pagamentos (`A/B/J/O/N`); remover qualquer referência a DOC.
- `eulixir/ex_cnab` (Elixir, `2024-01-17`), `flavioheleno/bank-utils` (PHP, `2023-04-24`), `BoletoSimples/boletosimples-docs` & `boletosimples-ruby` (`2023`, hoje API proprietária Kobana).

---

## 4. Repositórios DESCARTADOS (NÃO Usar como Referência Normativa)

| Repositório | Motivo do Descarte |
|---|---|
| `garethr/pycnab` | **Falso-positivo:** trata de *Cloud Native Application Bundles* (CNAB de contêineres), não de padrão bancário FEBRABAN. |
| `jlegrone/rules_cnab` | **Falso-positivo:** regras Bazel para *Cloud Native Application Bundles*. |
| `JamesK-AI/Python-PDF-Bank-Statement-Parser` | **Fora de escopo:** extrator de PDFs bancários genéricos internacionais (não segue CNAB/FEBRABAN). |
| `manoelcampos/retorno-boletophp` | **ARCHIVED** (`2022-11-16`, PHP 5.5 legado). |
| `akretion/odoo-boleto-cnab` | **ARCHIVED** (`2021-07-17`). |
| `edenir-anschau/cnab-caixa` | **ARCHIVED** (`2025-12-21`). |
| `gpupo/brazilian-banking-automation` | **ARCHIVED** (`2024-05-07`). |
| `BoletoSimples/CNAB-Rapido` (`2015`), `thiagohenrique0810/Atari` (`2017`), `naylonkessler/smart-cnab` (`2017`), `kmee/cnab240` (`2019`), `Trust-Code/python-cnab` (`2021`), `vintasoftware/aurorae` (`2022`), `lucasbrahm/pyboletox` (`2022`) | **Obsoletos/Inativos pré-2025:** anteriores ao reset do Fator de Vencimento (22/02/2025), Boleto Híbrido (Pix) e CNPJ Alfanumérico (2026). |
