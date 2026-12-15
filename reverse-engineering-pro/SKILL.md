---
name: reverse-engineering-pro
description: Suíte de Engenharia Reversa Profissional (REP), Archify e Análise Arquitetural de Repositórios Git/GitLab/GitHub para agentes de IA. Use when reverse-engineering repositories, mapping architecture, or auditing legacy codebases.
---

# Reverse Engineering Pro 🛠️⚡
> *Autor: Charles Corrêa — Ecossistema Skills AI*

Suíte completa de Engenharia Reversa, Análise Estrutural Estática/Dinâmica, Descompilação, Transpilação Poliglota, Archify e Ingestão/Diagramação Arquitetural de Repositórios (GitHub, GitLab, Bitbucket e locais).

---

## 🎯 Objetivo & Casos de Uso
1. **Inspeção e Auditoria de Repositórios Remotos:** Estudar programas, bibliotecas e serviços hospedados no GitHub, GitLab e outros repositórios Git sem clonagem pesada desnecessária.
2. **Engenharia Reversa de Livros de Regras & Manuais (Ruleset Reverse Engineering):** Desconstrução completa de sistemas de regras (ex.: Savage Worlds, D&D, Tormenta20) a partir de PDFs oficiais, confrontando com implementações de código aberto (Foundry VTT, Gravewright, Roll20) para mapeamento de paridade e automações de GM.
3. **Higienização de Ingestão de Documentos Complexos:** Limpeza de camadas vetoriais duplicadas (drop shadows), remoção de caracteres de controle espúrios (`IND`, `BS`, `0x80-0x9F`), recomposição de tabelas GFM desarticuladas e recomposição léxica de fontes manuscritas/artísticas.
4. **Ingestão e Dump Otimizado para LLMs:** Utilizar ferramentas web (Archify, Gitingest, GitDiagram, Repomix, Uithub, DeepWiki, Star History) e o script nativo `scripts/export_llm_codebase.py` para extrair árvores estruturadas e código limpo com economia de até 90% em tokens.
5. **Diagramação Arquitetural e Visual (Archify & Mermaid.js):** Conhecimento nativo do motor visual Archify (`tt-a1i/archify`) e do dissecador `scripts/generate_repo_diagram.mjs` para criar árvores, fluxos de dados, workflows, diagramas de classe e explainers em HTML autônomo e Mermaid.
6. **Descompilação & Extração:** Binários (ELF, PE, Mach-O), bytecodes (Java .class/.jar, .NET CLR, Python .pyc, WASM, DEX/APK) e bundles web minificados.
7. **Transpilação Poliglota Fiel:** Reescrita equivalente de regras de negócio, cálculos tributários/matemáticos de alta precisão e algoritmos entre linguagens (Java -> PHP 8.4+, Python 3.12+, Node.js/TS 22+, Go, Rust).

---

## 🌐 Ferramentas de Ingestão Web, Archify & Inspeção de Repositórios

Para estudar sistemas de terceiros diretamente no navegador ou via ferramentas de agregação otimizadas para IA:

### 1. Ingestão em Nuvem e Diagramação Web (GitHub)
| Ferramenta | Template de URL / Referência | Exemplo de Uso | Finalidade Principal |
| :--- | :--- | :--- | :--- |
| **Archify** | `https://github.com/tt-a1i/archify` | `archify.si` | Gera diagramas arquiteturais interativos, árvores e explainers em HTML autônomo |
| **Gitingest** | `https://gitingest.com/{{owner}}/{{repo}}` | `https://gitingest.com/ReceitaFederal/calculadora-rtc-regime-regular` | Converte o repositório inteiro em prompt de texto otimizado para LLMs |
| **GitDiagram** | `https://gitdiagram.com/{{owner}}/{{repo}}` | `https://gitdiagram.com/ReceitaFederal/calculadora-rtc-simples-nacional` | Gera diagrama visual interativo instantâneo do repositório |
| **Repomix** | `https://repomix.com/?repo={{owner}}/{{repo}}` | `https://repomix.com/?repo=ReceitaFederal/calculadora-rtc-gerador-danfse` | Compacta arquivos de código com empacotamento semântico |
| **Uithub** | `https://uithub.com/{{owner}}/{{repo}}?maxTokens=500000` | `https://uithub.com/ReceitaFederal/calculadora-rtc-regime-regular?maxTokens=500000` | Ingestão com corte e orçamento estrito de tokens |
| **DeepWiki** | `https://deepwiki.com/{{owner}}/{{repo}}` | `https://deepwiki.com/ReceitaFederal/calculadora-rtc-gerador-danfse` | Documentação gerada por IA sobre arquitetura e módulos |
| **Star History** | `https://www.star-history.com/?type=date&repos={{owner}}/{{repo}}` | `https://www.star-history.com/?type=date&repos=ReceitaFederal/calculadora-rtc-regime-regular` | Linha do tempo de adoção e popularidade técnica |

---

## 🏛️ Geração de Árvore e Dumps Estruturados para LLMs (`scripts/export_llm_codebase.py`)

Gera representações unificadas de diretórios em ASCII com empacotamento integral dos arquivos-fonte relevantes, filtrando lixo (binários, lockfiles, node_modules, vendor):

```bash
# Exportar qualquer projeto ou diretório para LLM/RAG em arquivo único Markdown:
python reverse-engineering-pro/scripts/export_llm_codebase.py <caminho_do_projeto> <arquivo_saida.md>

# Exemplo prático:
python reverse-engineering-pro/scripts/export_llm_codebase.py "./meu-projeto" "llm_dump.md"
```

---

## 📊 Dissecador Nativo Multiplataforma (`scripts/generate_repo_diagram.mjs`)

Para repositórios hospedados no **GitLab** (ex.: `gitlab.com/owner/repo`), **GitHub** ou pastas locais no disco:
O script consulta as APIs REST públicas com fallback automático para git shallow clone seguro (`--depth 1` temporário), gerando diagramas Mermaid.js e relatório detalhado:

```bash
# Analisar repositório do GitLab:
node reverse-engineering-pro/scripts/generate_repo_diagram.mjs https://gitlab.com/peginc/swade

# Analisar repositório do GitHub:
node reverse-engineering-pro/scripts/generate_repo_diagram.mjs https://github.com/ReceitaFederal/calculadora-rtc-regime-regular

# Salvar relatório com diagrama Mermaid em arquivo Markdown:
node reverse-engineering-pro/scripts/generate_repo_diagram.mjs https://github.com/ReceitaFederal/calculadora-rtc-gerador-danfse --output danfse-diagrama.md
```

---

## 🔌 Integração com Servidores MCP (Model Context Protocol)

### 1. GitLab MCP Server
```json
{
  "mcpServers": {
    "gitlab": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-gitlab"],
      "env": {
        "GITLAB_PERSONAL_ACCESS_TOKEN": "<GLPAT_TOKEN>",
        "GITLAB_API_URL": "https://gitlab.com/api/v4"
      }
    }
  }
}
```

### 2. GitHub MCP Server
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<GH_TOKEN>"
      }
    }
  }
}
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)
1. **Economia de Tokens:** Instruções diretas no SKILL.md; detalhes extensos em `references/`.
2. **Qualidade & Segurança:** Análise estática, isolamento de sandbox (`ast`, `JexlSandbox`) e checagem de erros antes de qualquer entrega.
3. **Padrão Bilíngue:** Documentações técnicas mantidas em Português (PT-BR) e Inglês (EN).
4. **SemVer 2.0.0:** Versionamento semântico estrito.

---

## 📚 Índice Modular de Referências
- [Guia Archify e Estruturação de Codebases para LLMs](references/guia-archify-codebase-llm.md)
- [Ferramentas de Descompilação](references/guia-descompilacao-ferramentas.md)
- [Guia de Transpilação Poliglota](references/guia-transpilacao-poliglota.md)
- [Arquitetura de Subagentes REP](references/arquitetura-subagentes-rep.md)
- [Dissecador Multi-Repositório](scripts/generate_repo_diagram.mjs)
- [Exportador de Árvore e Código LLM](scripts/export_llm_codebase.py)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
