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

### 1.1 Portais Oficiais e Especificações Auditadas do Open Finance Brasil (23 Fontes — `200 OK`)

| Portal / Especificação Oficial | Status HTTP | Papel Normativo e Técnico |
|---|---|---|
| [Portal Institucional Open Finance Brasil](https://openfinancebrasil.org.br/) · [O que é](https://openfinancebrasil.org.br/o-que-e-o-open-finance/) · [Associação](https://openfinancebrasil.org.br/associacao-open-finance/) · [Publicações](https://openfinancebrasil.org.br/publicacoes/) | **200 OK** | Governança oficial da Associação Open Finance, relatórios anuais (2022–2025) e indicadores do ecossistema (100M+ contas, 60Bi+ chamadas, 743 instituições). |
| [Consumidor](https://openfinancebrasil.org.br/consumidor/) · [Pra Você](https://openfinancebrasil.org.br/pra-voce/) · [Pra Sua Empresa](https://openfinancebrasil.org.br/pra-sua-empresa/) · [Lab do Potencial Financeiro](https://openfinancebrasil.org.br/lab-do-potencial-financeiro/) · [Guia de Termos](https://openfinancebrasil.org.br/guia-de-termos-do-open-finance-brasil/) | **200 OK** | Jornadas PF/PJ/MEI, glossário canônico (ITP, Detentora, Transmissora, Receptora, Pix por Aproximação, Pix por Biometria, Transferência Inteligente, Portabilidade). |
| [Quem Participa](https://openfinancebrasil.org.br/quem-participa/) · [Regulamentação e Governança](https://openfinancebrasil.org.br/regulamentacao-e-governanca/) · [Como Participar](https://openfinancebrasil.org.br/como-participar/) | **200 OK** | Resolução Conjunta nº 1/2020, Res. BCB nº 400/2024, IN BCB nº 485/2024, cadastro no Diretório Central e certificação dupla (Funcional + OIDF Segurança). |
| [Monitoramento](https://openfinancebrasil.org.br/monitoramento/) · [Dados de Performance](https://openfinancebrasil.org.br/dados-de-performance/) · [Desenvolvedor](https://openfinancebrasil.org.br/desenvolvedor/) | **200 OK** | Régua regulatória 0 a 10 (aprovação `>= 7`, crítico `< 5`), resiliência/governança/produtos e painel público (`dashboard.openfinancebrasil.org.br`). |
| [Especificações de APIs (Confluence OFB `17367659`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17367659/Especifica+es+de+APIs) & [Histórico de Alterações (`17379274`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17379274/Hist+rico+de+Altera+es) | **200 OK** | Hub técnico oficial: `[DA]` Dados Abertos, `[DC]` Consentimento `v3.3.0`/Recursos `v3.1.0`/Contas/Cartão/Crédito/Investimentos, `[SV]` Pagamentos `v5.0.0`, Pagamentos Automáticos `v2.2.1`, JSR `v2.3.0`, `[PC]` Portabilidade `v1.0.0`, `[JO]` Jornada Otimizada `v1.0` e `Webhook v1.3.0`. |
| [Segurança (Confluence OFB `240648193`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/240648193/Seguran+a) | **200 OK** | FAPI-BR `v2.2.1`, DCR-BR `v2.1.0`, CIBA-BR `v2.1.0-beta2`, Padrão de Certificados ICP-Brasil `v3.0` (`BRCAC` Família AE e `BRSeal` cadeia V5) e assinatura JWS `PS256` (`application/jwt`). |
| [Requisitos Não Funcionais (`17956981`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17956981/Requisitos+n+o+Funcionais) · [Problemas (`17379123`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17379123/Problemas) · [Suporte (`17379146`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17379146/Suporte) | **200 OK** | Limites TPM por QCA (`429`), TPS global mín. 300 (`529`), Limites Operacionais mensais (`423`, `pagination-key`), P95 (`1,5s`/`2s`/`4s`), Disponibilidade (`95%/24h`, `99,5%/3m`), Timeout `15s` (`504`), Indisponibilidade Programada (`12h`) e Service Desk. |
| [Monitoramento da Jornada do Cliente (`551059457`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/551059457/Monitoramento+da+Jornada+do+Cliente) · [Modelo de Especificação do Painel (`1319567407`)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/1319567407/Modelo+de+Especifica+o+do+Painel) | **200 OK** | Ciclos de 60 dias de auditoria UX em produção (IN BCB 706/2026 e SLA de 10 dias úteis IN 588) e template padrão de especificação de dashboards analíticos. |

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
