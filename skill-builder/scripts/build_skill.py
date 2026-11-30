#!/usr/bin/env python3
"""
Skill Builder Scaffolder & Universal Installer.
Charles Corrêa — Ecossistema Skills AI.

Generates a fully compliant, token-optimized agent skill structure and installs
it across all known AI agent discovery directories on Windows, Linux, and macOS:
- Antigravity / Gemini: ~/.gemini/config/skills/<skill-name>
- Claude Code / OpenCode: ~/.claude/skills/<skill-name> or .claude/skills
- Cursor / Windsurf: ~/.cursor/skills/ or .cursor/rules
- Universal Repo: .agents/skills/<skill-name>
"""

import argparse
import os
import sys
from pathlib import Path


def create_skill(name: str, description: str, target_dir: Path, title: str = ""):
    skill_title = title or name.replace("-", " ").title()
    skill_folder = target_dir / name
    skill_folder.mkdir(parents=True, exist_ok=True)
    (skill_folder / "references").mkdir(parents=True, exist_ok=True)
    (skill_folder / "scripts").mkdir(parents=True, exist_ok=True)
    (skill_folder / "templates").mkdir(parents=True, exist_ok=True)

    # 1. SKILL.md
    skill_md_content = f"""---
name: {name}
description: {description}
---

# {skill_title} 🛠️⚡
> *Gerado via Skill Builder — Ecossistema Skills AI*

---

## 🎯 Objetivo & Casos de Uso
{description}

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)
1. **Economia de Tokens:** Instruções diretas no SKILL.md; detalhes extensos em `references/`.
2. **Qualidade & Segurança:** Análise estática e checagem de erros antes de qualquer entrega.
3. **Padrão Bilíngue:** Documentações técnicas mantidas em Português (PT-BR) e Inglês (EN).
4. **SemVer 2.0.0:** Versionamento semântico estrito.

---

## 📚 Índice Modular de Referências (Carregamento Sob Demanda)
- [Arquitetura & Processos](references/arquitetura.md): Diretrizes aprofundadas.
- [Templates](templates/): Scaffolding de código e modelos.
- [Scripts](scripts/): Utilitários executáveis.
"""
    (skill_folder / "SKILL.md").write_text(skill_md_content, encoding="utf-8")

    # 2. VERSION & CHANGELOG.md
    (skill_folder / "VERSION").write_text("0.1.0-alpha\n", encoding="utf-8")
    changelog_content = f"""# Changelog - {skill_title}

All notable changes to the `{name}` skill will be documented in this file.

## [0.1.0-alpha] - 2026-11-18
### Added
- Criação inicial da skill `{name}` via **Skill Builder**.
"""
    (skill_folder / "CHANGELOG.md").write_text(changelog_content, encoding="utf-8")

    # 3. README.md & README.en.md (Exaustivos & Bilíngues)
    readme_pt = f"""# {skill_title} 🛠️⚡
> *Gerado via Skill Builder — Ecossistema Skills AI*

[English](README.en.md) | [Documentação Técnica (SKILL.md)](SKILL.md) | [Changelog](CHANGELOG.md)

---

## 1. 📖 Visão Geral Minuciosa
{description}

Esta skill encapsula conhecimento procedimental, padrões de arquitetura e regras canônicas para permitir que qualquer agente de IA opere com máxima fidelidade e consistência técnica neste domínio.

---

## 2. 💡 Por que esta Skill Deve Auxiliar em Suas Tarefas?
1. **Economia de 60% a 90% em Tokens:** Estruturada com divulgação progressiva e referências sob demanda em `references/`.
2. **Erradicação de Alucinações:** Regras canônicas (Fast Quality Gates) e modelos validados em `templates/`.
3. **Padrão Bilíngue Mandatório:** Documentação completa em Português e Inglês.
4. **Instalação Multi-Agente:** Compatível com Antigravity, Claude Code, Cursor e `.agents`.

---

## 3. 🎯 Cenários de Uso e Aplicações Práticas
- Execução de tarefas especializadas no domínio da skill sem necessidade de instruções manuais longas.
- Padronização de código, automações em lote e boas práticas de engenharia de software.

---

## 4. 🛠️ Lista de Comandos e Scripts
Consulte a pasta `scripts/` para utilitários automatizados incluídos nesta skill.

---

## 5. 📦 Guia de Instalação Universal
- **Google Antigravity / Gemini CLI:** `~/.gemini/config/skills/{name}/`
- **Claude Code:** `~/.claude/skills/{name}/`
- **Cursor:** `~/.cursor/skills/{name}/`
- **Repositório Central:** `.agents/skills/{name}/`

---

## 6. 🗣️ Como Invocar
Acione via prompts naturais descrevendo a tarefa associada a `{name}` ou através das palavras-chave configuradas no YAML frontmatter do `SKILL.md`.
"""
    (skill_folder / "README.md").write_text(readme_pt, encoding="utf-8")

    readme_en = f"""# {skill_title} 🛠️⚡
> *Generated via Skill Builder — Skills AI Ecosystem*

[Português (Brasil)](README.md) | [Technical Documentation (SKILL.md)](SKILL.md) | [Changelog](CHANGELOG.md)

---

## 1. 📖 Thorough Overview
{description}

This skill encapsulates procedural knowledge, architectural patterns, and canonical rules allowing any AI agent to operate with maximum technical fidelity in this domain.

---

## 2. 💡 Why This Skill Assists Your Tasks
1. **60% to 90% Token Reduction:** Built with progressive disclosure and on-demand references in `references/`.
2. **Eradicates Hallucinations:** Enforces Fast Quality Gates and pre-verified boilerplates in `templates/`.
3. **Mandatory Bilingual Standard:** Full technical documentation in English and Portuguese.
4. **Multi-Agent Deployment:** Compatible with Antigravity, Claude Code, Cursor, and `.agents`.

---

## 3. 🎯 Usage Scenarios & Practical Applications
- Executing domain-specific tasks without repeating verbose manual prompts.
- Standardizing code, batch workflows, and software engineering best practices.

---

## 4. 🛠️ Tooling & Scripts
Refer to the `scripts/` directory for automated utilities included with this skill.

---

## 5. 📦 Universal Installation Guide
- **Google Antigravity / Gemini CLI:** `~/.gemini/config/skills/{name}/`
- **Claude Code:** `~/.claude/skills/{name}/`
- **Cursor:** `~/.cursor/skills/{name}/`
- **Local Repository:** `.agents/skills/{name}/`
"""
    (skill_folder / "README.en.md").write_text(readme_en, encoding="utf-8")

    # 4. references/arquitetura.md
    ref_arch = f"""# Arquitetura e Diretrizes da Skill {skill_title}

Este documento complementa o `SKILL.md` com instruções aprofundadas sobre fluxos, decisões de design e regras específicas.
"""
    (skill_folder / "references" / "arquitetura.md").write_text(ref_arch, encoding="utf-8")

    print(f"[✓] Skill '{name}' gerada com sucesso em: {skill_folder}")
    return skill_folder


def install_universally(skill_src_dir: Path, skill_name: str):
    home = Path.home()
    target_paths = [
        home / ".gemini" / "config" / "skills",
        home / ".claude" / "skills",
        home / ".cursor" / "skills",
        Path.cwd() / ".agents" / "skills"
    ]

    print("\n[+] Instalando skill nos ecossistemas de agentes suportados:")
    for dest_base in target_paths:
        try:
            dest_base.mkdir(parents=True, exist_ok=True)
            dest_skill = dest_base / skill_name
            # Copia ou link simbólico
            import shutil
            if dest_skill.exists():
                shutil.rmtree(dest_skill)
            shutil.copytree(skill_src_dir, dest_skill)
            print(f"  [✓] Instalado em: {dest_skill}")
        except Exception as e:
            print(f"  [!] Aviso: Não foi possível instalar em {dest_base}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Skill Builder: Scaffolding e Instalador Universal de Skills para Agentes de IA")
    parser.add_argument("--name", help="Nome da skill em kebab-case (ex: my-awesome-skill)")
    parser.add_argument("--description", help="Descrição detalhada e gatilhos de ativação da skill")
    parser.add_argument("--title", help="Título legível da skill")
    parser.add_argument("--target-dir", default=".", help="Diretório onde a pasta da skill será criada")
    parser.add_argument("--install-global", action="store_true", help="Instala automaticamente em todos os diretórios de agentes da máquina")
    args = parser.parse_args()

    name = args.name or input("Nome da Skill (kebab-case): ").strip()
    description = args.description or input("Descrição e gatilhos de ativação: ").strip()
    title = args.title or ""
    target_dir = Path(args.target_dir)

    created_path = create_skill(name, description, target_dir, title)

    if args.install_global or input("\nDeseja instalar a skill globalmente para todos os agentes de IA? (S/n): ").strip().lower() != "n":
        install_universally(created_path, name)


if __name__ == "__main__":
    main()
