# Reverse Engineering Pro (REP) 🕵️‍♂️🔬
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Multiagente de Engenharia Reversa, Auditoria de Segurança & Transpilação Poliglota**

[English](README.en.md) · [Documentação Técnica (SKILL.md)](SKILL.md)

---

## 1. 📖 Visão Geral Minuciosa
O **Reverse Engineering Pro (REP)** é uma suíte profissional de inteligência e engenharia reversa para agentes de IA. Ele transforma tarefas intimidadoras de desconstrução de softwares legados, binários fechados, scripts compilados, pacotes npm/pip ou repositórios desconhecidos em um processo científico, reprodutível e totalmente documentado em Markdown.

A suíte analisa minuciosamente como o sistema foi construído, em quais linguagens e frameworks, detalha suas ferramentas e dependências, mapeia os fluxos de trabalho e dados, audita vulnerabilidades de segurança e fornece mecanismos para transpilar ou reconstruir o código na linguagem solicitada pelo desenvolvedor.

---

## 2. 💡 Por que o REP Deve Auxiliar em Suas Tarefas?
1. **Compreensão Instantânea de Código Legado:** Elimina semanas de leitura manual de código não documentado através de fingerprinting automatizado e descompilação estruturada.
2. **Auditoria de Segurança & CVEs Críticas:** Identifica credenciais vazadas, tokens de API embutidos e checa conformidade contra vulnerabilidades graves de kernel (NoisyTCP, Vghost, Fragnesia, Copyfail, COW) e runtimes (Broccoli2Shell no Node.js, Pillow EPS no Python, PHP2Shell no PHP, React2Shell no Next.js).
3. **Mapeamento de Arquitetura em Diagramas Visuais:** Gera fluxogramas e diagramas de sequência em Mermaid automaticamente para documentar o ciclo de vida dos dados.
4. **Modernização e Transpilação Segura:** Se você precisa migrar um backend PHP antigo para Python FastAPI ou Rust, o REP cria testes de paridade (*Golden Master Tests*) e guia a reconstrução sem perda de regras de negócio.
5. **Síntese Autônoma de Skills via Skill Builder:** Transforma o conhecimento dissecado em uma nova skill permanente para reutilização contínua.

---

## 3. 🎯 Cenários de Uso e Aplicação Prática

| Cenário | Descrição | Comportamento do Agente |
| :--- | :--- | :--- |
| **Auditoria de Binário ou App Compilado** | O usuário fornece um binário ELF/PE, `.jar`, `.apk`, pacote `.pyc` ou bundle minificado. | O REP aciona o `Decompiler Specialist`, extrai strings legíveis, ASTs e reconstrói o código-fonte aproximado. |
| **Migração / Portabilidade de Stack** | O usuário deseja reescrever um sistema de uma linguagem antiga para uma stack moderna. | O `Polyglot Transpiler` mapeia os contratos de API, cria testes de paridade e aciona as skills locais (`python-dev-expert`, `php-dev-expert`, etc.). |
| **Varredura de Segurança Pré-Deploy** | Análise de um repositório git em busca de credenciais expostas ou falhas arquiteturais. | O scanner `scripts/scan_target.py` lista segredos mascarados, permissões de arquivos e relata riscos no relatório. |
| **Documentação Técnica Reversa** | Criação de manuais de sistemas herdados sem documentação oficial. | O `Technical Writer` gera relatórios completos em Português e Inglês com diagramas e tabelas de API. |

---

## 4. 🚀 Exemplos Práticos de Prompt & Execução

### Exemplo 1: Engenharia Reversa de um Repositório
**Prompt do Usuário:**
> "Faça a engenharia reversa do projeto na pasta `./legado-api`, descubra a stack, liste as brechas de segurança e crie um relatório em Markdown."

**Comportamento do Agente:**
1. Roda `python scripts/scan_target.py ./legado-api --output relatorio_reversa.md`.
2. Identifica linguagens, dependências e possíveis chaves de API estáticas.
3. Analisa os endpoints e gera diagramas de fluxo em Mermaid.
4. Entrega o relatório completo estruturado.

### Exemplo 2: Transpilação para Outra Linguagem
**Prompt do Usuário:**
> "Agora reescreva as funções principais desse módulo em Python 3.12 usando FastAPI."

**Comportamento do Agente:**
1. Consulta a skill local `python-dev-expert`.
2. Cria os testes de paridade de dados.
3. Transpila o código mantendo 100% de compatibilidade de respostas.
4. Aciona o `Skill Builder` para registrar a nova skill se for um padrão reaproveitável.

---

## 5. 🛠️ Lista de Comandos e Recursos

| Script / Ferramenta | Finalidade | Como Usar |
| :--- | :--- | :--- |
| `scripts/scan_target.py` | Scanner e Fingerprinter automático de linguagens, ecossistemas e segredos. | `python scripts/scan_target.py <caminho> [--output arquivo.md]` |

---

## 6. 📦 Como Instalar o REP Universalmente

O **Reverse Engineering Pro** é distribuído e instalado automaticamente nos seguintes diretórios:
- **Google Antigravity & Gemini CLI:** `~/.gemini/config/skills/reverse-engineering-pro/`
- **Claude Code & OpenCode:** `~/.claude/skills/reverse-engineering-pro/`
- **Cursor & Windsurf:** `~/.cursor/skills/reverse-engineering-pro/`
- **Repositório Central:** `d:\ProjetosPHP\Repositórios-teste\Skills\.agents\skills\reverse-engineering-pro/`

---

## 7. 🗣️ Como Chamar e Invocar a Skill

O agente aciona o REP automaticamente ao identificar:
- *"Faça a engenharia reversa de [programa/sistema/binário]"*
- *"Analise como esse software foi feito, quais ferramentas e linguagens ele usa"*
- *"Verifique as vulnerabilidades e o fluxo de trabalho desse repositório"*
- *"Transpile ou migre esse projeto para [outra linguagem]"*
- `/reverse-engineering-pro` ou `/rep`
