#!/usr/bin/env python3
"""Gera references/INDEX.md listando cada .md de references/docs-ptbr com seu título."""
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent / "references"
docs = root / "docs-ptbr"
lines = ["# Índice de Referências / Reference Index", "",
         "Gerado por `scripts/build_index.py`. Abra só o que precisar.", ""]
group = None
for f in sorted(docs.rglob("*.md")):
    rel = f.relative_to(root).as_posix()
    top = f.relative_to(docs).parts[0] if len(f.relative_to(docs).parts) > 1 else "(raiz)"
    if top != group:
        group = top
        lines += ["", f"## {top}", ""]
    title = next((l.lstrip("# ").strip() for l in f.read_text(encoding="utf-8", errors="ignore").splitlines()
                  if l.startswith("#")), f.stem)
    lines.append(f"- [{title}]({rel})")
(root / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("OK", len(lines))
