# Changelog - Not Today, ADHD! (Hoje não, TDAH! ⚡)

## [1.2.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as alterações notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/), e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

---

## [1.2.0-beta] - 2026-11-12

### Added / Adicionado
- **Integração de Ergonomia Sensorial e Autismo (TEA):**
  - Incorporação dos achados da Dissertação de Mestrado UFPE (2025) por Lucas Silva e estudos do *Interference Journal*.
  - Diretrizes para linguagem literal (eliminação de figuras ambíguas e metáforas confusas), pareamento constante de ícone + texto e mitigação de sobrecarga acústica.
  - Padrão de largura de leitura de 45 a 65 caracteres por linha (*Revista Projética / UEL*).
  - Atualização completa de `references/cognitive-formatting.md`.

---

## [1.1.0-beta] - 2026-11-05

### Adicionado
- **Detecção Sensitiva Automática:** Ativação autônoma da skill quando o modelo percebe sinais de sobrecarga cognitiva, paralisia de tarefa, hesitação por fadiga de decisão ou perda de rastro mental.
- **Orquestração Dinâmica do Ecossistema:** Capacidade de acionar táticas combinadas de 13 ferramentas e repositórios de referência (`adhd-copilot`, `neurodivergent-memory`, `modo-tdah`, `tdah-ia`, etc.).
- **Script de Instalação e Sincronização:** `scripts/install_ecosystem.py` para download, clonagem rasa e atualização contínua dos repositórios de suporte.
- **Comando `/tdah sync`:** Atalho de console para atualizar localmente a base de conhecimento e as ferramentas do ecossistema.
- **Arquivos Padrão de Skill:** `VERSION`, `README.md` e `CHANGELOG.md`.

---

## [1.0.0-beta] - 2026-11-05

### Adicionado
- **Lançamento Inicial da Skill:** Estrutura base da skill focada em neuroacessibilidade e produtividade para TDAH.
- **Micro-Chunking e Leitura Biônica:** Resumo obrigatório no topo (**TL;DR**), eliminação de prolixidade, quebras de linhas curtas e âncoras visuais em negrito.
- **Mapeamento de Repositórios:** Criação de `references/repos-benchmarks.md` consolidando repositórios mundiais e da comunidade brasileira sobre TDAH.
- **Guia de Ergonomia Cognitiva:** Criação de `references/cognitive-formatting.md` com suporte para memória de trabalho e disfunção executiva.
