#!/usr/bin/env python3
"""Valida uma skill (padrão agentskills). Uso: python validate_skill.py <pasta> [--strict]
Retorna código 1 se houver erros."""
import re
import sys
import pathlib


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    d = pathlib.Path(args[0]).resolve()
    errors, warns = [], []
    for f in ("SKILL.md", "README.md", "VERSION", "CHANGELOG.md"):
        if not (d / f).is_file():
            errors.append(f"arquivo obrigatório ausente: {f}")
    sk = d / "SKILL.md"
    if sk.is_file():
        text = sk.read_text(encoding="utf-8")
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not m:
            errors.append("SKILL.md sem frontmatter YAML")
        else:
            fm = dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", m.group(1), re.M))
            if fm.get("description", "").strip() in (">", "|", ">-", "|-"):
                fm["description"] = " ".join(l.strip() for l in m.group(1).split("description:", 1)[1].splitlines()[1:])
            name, desc = fm.get("name", ""), fm.get("description", "")
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
                errors.append(f"name inválido: '{name}'")
            elif name != d.name:
                errors.append(f"name '{name}' difere da pasta '{d.name}'")
            if not desc:
                errors.append("description ausente")
            elif len(desc) > 1024:
                errors.append(f"description > 1024 ({len(desc)})")
            elif not re.search(r"\b(use|usar|when|quando)\b", desc, re.I):
                warns.append("description deveria dizer QUANDO usar")
            extra = set(fm) - {"name", "description"}
            if extra:
                warns.append(f"campos extras no frontmatter: {sorted(extra)}")
        if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", text):
            errors.append("SKILL.md contém bytes de controle inválidos (ex: \\x08)")
        if "\n`mermaid" in text or "\r\n`mermaid" in text:
            errors.append("SKILL.md contém bloco '`mermaid' malformado (use ```mermaid)")
        if "aihero-dev/skills-code-review" in text:
            warns.append("referência morta: aihero-dev/skills-code-review (use mattpocock/skills --skill=code-review)")
        n = len(text.splitlines())
        if n > 500:
            warns.append(f"SKILL.md com {n} linhas (>500): mova detalhes para references/")
        for link in re.findall(r"\]\(((?!http|#|mailto)[^)\s]+)\)", text):
            if not (d / link.split("#")[0]).exists():
                errors.append(f"link quebrado: {link}")
    rd = d / "README.md"
    if rd.is_file():
        rt = rd.read_text(encoding="utf-8")
        tail = rt[rt.lower().rfind("## instala"):] if "## instala" in rt.lower() else ""
        if not tail:
            errors.append("README.md sem seção final '## Instalação / Installation'")
        else:
            for osn in ("linux", "windows", "mac"):
                if osn not in tail.lower():
                    errors.append(f"seção de instalação sem {osn}")
            if "\n## " in tail[3:]:
                errors.append("a seção de instalação deve ser a última do README")
    v = d / "VERSION"
    if v.is_file() and not re.fullmatch(r"\d+\.\d+\.\d+([-+][\w.]+)?", v.read_text().strip()):
        errors.append("VERSION não é SemVer")
    skip_dirs = {"node_modules", ".git", "__pycache__", ".venv", "venv"}
    for p in d.rglob("*"):
        if any(part in skip_dirs for part in p.relative_to(d).parts):
            continue
        if p.is_file() and p.suffix in {".md", ".py", ".json", ".env", ".txt"} and p.stat().st_size < 2_000_000:
            t = p.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,})", t):
                errors.append(f"possível segredo em {p.relative_to(d)}")
    for p in d.rglob("*.md"):
        rel_parts = p.relative_to(d).parts
        if any(part in skip_dirs or part == "references" for part in rel_parts):
            continue
        if re.search(r"\bTODO\b", p.read_text(encoding="utf-8", errors="ignore")):
            errors.append(f"TODO pendente em {p.relative_to(d)}")
    for e in errors:
        print("ERRO:", e)
    for w in warns:
        print("AVISO:", w)
    print(f"{len(errors)} erro(s), {len(warns)} aviso(s)")
    sys.exit(1 if errors or ("--strict" in sys.argv and warns) else 0)


if __name__ == "__main__":
    main()
