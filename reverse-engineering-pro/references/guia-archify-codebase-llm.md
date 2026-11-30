# Guia de Archify e Estruturação de Codebases para LLMs 🏛️⚡
> **Autor:** Charles Corrêa  
> **Skill:** Reverse Engineering Pro (REP)  
> **Repositório Oficial:** `https://github.com/tt-a1i/archify`

---

## 1. O que é o Archify (`tt-a1i/archify`)?

O **Archify** é uma suíte visual open-source especializada em transformar ideias, planos de arquitetura e árvores de código em diagramas interativos em HTML autônomo (standalone).

Ele permite que agentes de IA e engenheiros de software gerem representações de sistemas em diversos modelos visuais:
- **Architecture Diagrams:** Camadas de software, microsserviços, gateways e bancos de dados.
- **Workflow & Sequences:** Fluxos de execução, chamadas de ferramentas de agentes e APIs.
- **Tree Diagrams:** Hierarquias profundas de pastas e arquivos de projetos.
- **Dataflow & ERD:** Fluxos de dados, pipelines de telemetria e modelos relacionais.
- **One-Page Explainers:** Páginas executivas compactas resumindo a arquitetura técnica com conclusões antecipadas.

---

## 2. Ingestão e Empacotamento de Codebases para LLMs

Ao analisar repositórios grandes ou preparar código para agentes de IA (Antigravity, Claude Code, Cursor, Copilot):
- **O Desafio dos Tokens:** Enviar arquivos binários, dependências (`node_modules/`, `vendor/`, `.venv/`), imagens e logs estoura a janela de contexto e confunde o raciocínio do modelo.
- **A Solução Estruturada:** Gerar um dump Markdown limpo contendo:
  1. A árvore de diretórios em ASCII (com filtros semânticos).
  2. O conteúdo dos arquivos essenciais delimitado em blocos Markdown com syntax highlighting.
  3. Metadados de tamanho (KB) e contagem de arquivos.

---

## 3. Utilitários Nativos do Reverse Engineering Pro

### A. Exportador de Árvore e Código para LLMs (`scripts/export_llm_codebase.py`)
Gera representações completas em um único arquivo Markdown otimizado para RAG e prompts de IA:

```bash
# Executar a partir da raiz de qualquer projeto:
python reverse-engineering-pro/scripts/export_llm_codebase.py <caminho_do_projeto> <arquivo_saida.md>

# Exemplo no projeto da Receita Federal:
python reverse-engineering-pro/scripts/export_llm_codebase.py "C:\Users\SkyTeamPOA-CharlesCo\Desktop\Receita Federal\projetos_php" php_codebase_dump.md
```

### B. Dissecador e Diagramador Multiplataforma (`scripts/generate_repo_diagram.mjs`)
Extrai a árvore do repositório remoto ou local e gera diagramas Mermaid.js:

```bash
node reverse-engineering-pro/scripts/generate_repo_diagram.mjs https://github.com/tt-a1i/archify --output archify-diagrama.md
```

---

## 4. Integração com Ferramentas Web Recomendadas

| Ferramenta | Finalidade | Como Usar |
| :--- | :--- | :--- |
| **Archify** (`tt-a1i/archify`) | Diagramas interativos em HTML e explainers | Visualização de fluxos e arquitetura no browser |
| **Gitingest** | Converte repositório do GitHub em prompt único para IA | `https://gitingest.com/owner/repo` |
| **Repomix** | Compactação semântica com contagem de tokens | `https://repomix.com/?repo=owner/repo` |
| **GitDiagram** | Árvore visual e diagrama de componentes | `https://gitdiagram.com/owner/repo` |
| **Uithub** | Ingestão sob teto rígido de tokens | `https://uithub.com/owner/repo?maxTokens=500000` |
