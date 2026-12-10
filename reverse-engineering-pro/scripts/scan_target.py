#!/usr/bin/env python3
"""
Reverse Engineering Pro (REP) - Automated Scanner & Fingerprinter.
Charles Corrêa — Ecossistema Skills AI.

Inspects a target file, directory, or repository to detect:
- Programming languages and tech stack
- Frameworks and runtimes (Python, Node, PHP, Rust, Go, C/C++, Java, .NET)
- Security flags, hardcoded tokens/secrets, vulnerable patterns
- Architecture overview and file breakdown
- Emits structured Markdown report and triggers Skill Builder if needed.
"""

import argparse
import os
import re
import sys
from pathlib import Path


KNOWN_EXTENSIONS = {
    ".py": "Python",
    ".js": "JavaScript / Node.js",
    ".ts": "TypeScript",
    ".php": "PHP",
    ".rs": "Rust",
    ".go": "Go",
    ".java": "Java",
    ".cs": "C# / .NET",
    ".cpp": "C++",
    ".c": "C",
    ".h": "C/C++ Header",
    ".rb": "Ruby",
    ".swift": "Swift",
    ".kt": "Kotlin",
    ".dart": "Dart / Flutter",
    ".html": "HTML",
    ".css": "CSS"
}

SECRET_PATTERNS = [
    (r"(?i)api[_-]?key\s*[:=]\s*['\"]([^'\"]{10,})['\"]", "API Key"),
    (r"(?i)secret\s*[:=]\s*['\"]([^'\"]{10,})['\"]", "Generic Secret"),
    (r"(?i)token\s*[:=]\s*['\"]([^'\"]{10,})['\"]", "Token"),
    (r"(?i)password\s*[:=]\s*['\"]([^'\"]{6,})['\"]", "Hardcoded Password"),
    (r"ghp_[0-9a-zA-Z]{36}", "GitHub Personal Access Token"),
    (r"xox[baprs]-[0-9a-zA-Z]{10,48}", "Slack Token")
]


def scan_target(target_path: Path):
    target = target_path.resolve()
    if not target.exists():
        print(f"[ERRO] Caminho alvo não encontrado: {target}")
        sys.exit(1)

    print(f"\n[+] Analisando alvo: {target}")

    stats = {
        "is_dir": target.is_dir(),
        "total_files": 0,
        "languages": {},
        "frameworks": set(),
        "secrets_found": [],
        "large_files": [],
        "entrypoints": []
    }

    files_to_scan = []
    if target.is_file():
        files_to_scan.append(target)
    else:
        for root, dirs, files in os.walk(target):
            # Ignorar pastas ocultas e caches
            dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ["node_modules", "vendor", "__pycache__", "venv", ".git"]]
            for file in files:
                files_to_scan.append(Path(root) / file)

    stats["total_files"] = len(files_to_scan)

    for file in files_to_scan:
        ext = file.suffix.lower()
        if ext in KNOWN_EXTENSIONS:
            lang = KNOWN_EXTENSIONS[ext]
            stats["languages"][lang] = stats["languages"].get(lang, 0) + 1

        # Identificação de Frameworks por arquivos característicos
        fname = file.name.lower()
        if fname == "package.json":
            stats["frameworks"].add("Node.js / npm ecosystem")
        elif fname in ["pyproject.toml", "requirements.txt", "pipfile"]:
            stats["frameworks"].add("Python ecosystem")
        elif fname == "composer.json":
            stats["frameworks"].add("PHP Composer ecosystem")
        elif fname == "cargo.toml":
            stats["frameworks"].add("Rust Cargo")
        elif fname == "go.mod":
            stats["frameworks"].add("Go Modules")
        elif fname in ["dockerfile", "docker-compose.yml"]:
            stats["frameworks"].add("Docker Containerized")

        # Varredura de segredos e entrypoints em arquivos de texto leves (< 1MB)
        try:
            if file.stat().st_size < 1_000_000:
                content = file.read_text(encoding="utf-8", errors="ignore")
                
                # Entrypoints comuns
                if re.search(r"if\s+__name__\s*==\s*['\"]__main__['\"]", content) or fname in ["main.py", "index.js", "app.js", "server.js", "main.go", "index.php"]:
                    stats["entrypoints"].append(str(file.relative_to(target) if target.is_dir() else file.name))

                # Secrets regex
                for pattern, secret_type in SECRET_PATTERNS:
                    matches = re.findall(pattern, content)
                    for m in matches:
                        stats["secrets_found"].append({
                            "type": secret_type,
                            "file": str(file.relative_to(target) if target.is_dir() else file.name),
                            "preview": (m[:2] + "..." + m[-2:]) if len(m) >= 16 else "***"
                        })
        except Exception:
            pass

    return stats


def generate_markdown_report(target: Path, stats: dict, output_file: Path = None):
    report = f"""# Relatório de Engenharia Reversa — Reverse Engineering Pro (REP)

**Alvo Analisado:** `{target.name}`  
**Caminho Absoluto:** `{target}`  
**Total de Arquivos:** {stats['total_files']}  

---

## 1. 🔍 Fingerprinting de Linguagens e Stack Tecnológica

### Distribuição de Linguagens Detectadas:
"""
    if stats["languages"]:
        sorted_langs = sorted(stats["languages"].items(), key=lambda x: x[1], reverse=True)
        for lang, count in sorted_langs:
            report += f"- **{lang}:** {count} arquivos\n"
    else:
        report += "- Nenhuma linguagem padrão detectada ou arquivo binário proprietário.\n"

    report += "\n### Ecossistemas e Frameworks Identificados:\n"
    if stats["frameworks"]:
        for fw in stats["frameworks"]:
            report += f"- [✓] {fw}\n"
    else:
        report += "- Nenhum manifesto de dependência padrão detectado.\n"

    report += "\n### Pontos de Entrada (Entrypoints) Identificados:\n"
    if stats["entrypoints"]:
        for ep in stats["entrypoints"][:10]:
            report += f"- `{ep}`\n"
    else:
        report += "- Nenhum entrypoint convencional identificado.\n"

    report += "\n---\n\n## 2. 🛡️ Auditoria Inicial de Segurança e Credenciais Vazadas\n\n"
    if stats["secrets_found"]:
        report += f"⚠️ **Foram encontrados {len(stats['secrets_found'])} possíveis segredos/chaves expostas no código:**\n\n"
        for s in stats["secrets_found"][:15]:
            report += f"- **{s['type']}** em `{s['file']}` (Valor mascarado: `{s['preview']}`)\n"
    else:
        report += "✅ Nenhuma credencial estática óbvia detectada nas varreduras heurísticas.\n"

    report += """
---

## 3. 🗺️ Próximos Passos Sugeridos

1. **Descompilação / AST Deep-Dive:** Acione o subagente `Decompiler Specialist` para análise estrutural dos fluxos lógicos.
2. **Portabilidade de Código:** Se desejar migrar este sistema para outra linguagem, indique a linguagem de destino ao agente.
3. **Síntese de Conhecimento:** Caso deseje criar uma skill dedicada para este projeto, utilize o `Skill Builder` com:
   `python ../skill-builder/scripts/build_skill.py --name <nome-da-skill>`
"""

    if output_file:
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(report, encoding="utf-8")
        print(f"[✓] Relatório em Markdown gravado com sucesso em: {output_file}")

    print("\n" + "=" * 65)
    print("RELATÓRIO RESUMIDO DE ENGENHARIA REVERSA:")
    print("=" * 65)
    print(f"Arquivos: {stats['total_files']}")
    print(f"Linguagens: {list(stats['languages'].keys())}")
    print(f"Frameworks: {list(stats['frameworks'])}")
    print(f"Alertas de Segurança: {len(stats['secrets_found'])}")
    print("=" * 65)

    return report


def main():
    parser = argparse.ArgumentParser(description="REP Scanner: Varredura e Fingerprinting Automatizado para Engenharia Reversa")
    parser.add_argument("target", help="Caminho do arquivo, projeto ou repositório alvo")
    parser.add_argument("--output", "-o", help="Caminho do arquivo Markdown para salvar o relatório")
    args = parser.parse_args()

    target_path = Path(args.target)
    stats = scan_target(target_path)
    output_file = Path(args.output) if args.output else (Path.cwd() / f"reverse_engineering_report_{target_path.name}.md")
    generate_markdown_report(target_path, stats, output_file)


if __name__ == "__main__":
    main()
