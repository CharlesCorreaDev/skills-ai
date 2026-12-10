#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal LLM Codebase Exporter & Tree Archifier
Autor: Charles Corrêa
Reverse Engineering Pro (REP)

Gera representações estruturadas de diretórios e conteúdo de arquivos de projetos
otimizadas para consumo de Modelos de Linguagem (LLMs), documentação e RAG.
"""

import os
import sys
import fnmatch
from pathlib import Path

DEFAULT_IGNORES = [
    '.git', '.svn', '.hg', 'node_modules', 'vendor', '__pycache__',
    '.venv', 'venv', 'env', '.env', '.env.*', '.idea', '.vscode', 'dist', 'build',
    '*.pem', '*.key', '*.p12', '*.pfx', 'id_rsa*', 'id_ed25519*',
    '.npmrc', '.pypirc', 'credentials.json', '*secret*', '*credential*',
    '*.pyc', '*.class', '*.exe', '*.dll', '*.so', '*.dylib',
    '*.png', '*.jpg', '*.jpeg', '*.gif', '*.ico', '*.pdf', '*.zip',
    '*.tar', '*.gz', '*.7z', '*.sqlite', '*.db', 'package-lock.json',
    'composer.lock', 'yarn.lock', 'pnpm-lock.yaml'
]

def is_ignored(name, ignore_patterns):
    for pattern in ignore_patterns:
        if fnmatch.fnmatch(name, pattern):
            return True
    return False

def generate_ascii_tree(dir_path, prefix="", ignore_patterns=DEFAULT_IGNORES):
    entries = []
    try:
        entries = sorted(os.listdir(dir_path))
    except PermissionError:
        return [prefix + "[Acesso Negado]"]

    entries = [e for e in entries if not is_ignored(e, ignore_patterns)]
    tree_lines = []

    for index, entry in enumerate(entries):
        is_last = (index == len(entries) - 1)
        connector = "└── " if is_last else "├── "
        full_path = os.path.join(dir_path, entry)
        
        if os.path.isdir(full_path):
            tree_lines.append(prefix + connector + "📁 " + entry + "/")
            new_prefix = prefix + ("    " if is_last else "│   ")
            tree_lines.extend(generate_ascii_tree(full_path, new_prefix, ignore_patterns))
        else:
            size_kb = os.path.getsize(full_path) / 1024.0
            tree_lines.append(prefix + connector + "📄 " + entry + f" ({size_kb:.1f} KB)")

    return tree_lines

def export_codebase_to_llm(root_dir, output_file, max_file_size_kb=500, ignore_patterns=DEFAULT_IGNORES):
    root_path = os.path.abspath(root_dir)
    root_name = os.path.basename(root_path)

    print(f"[*] Analisando diretório: {root_path}")
    print(f"[*] Gerando árvore de arquivos otimizada...")

    tree_lines = ["📁 " + root_name + "/"] + generate_ascii_tree(root_path, ignore_patterns=ignore_patterns)
    tree_block = "\n".join(tree_lines)

    collected_files = []
    for root, dirs, files in os.walk(root_path):
        dirs[:] = [d for d in dirs if not is_ignored(d, ignore_patterns)]
        for f in files:
            if not is_ignored(f, ignore_patterns):
                fp = os.path.join(root, f)
                rel_path = os.path.relpath(fp, root_path)
                try:
                    size_kb = os.path.getsize(fp) / 1024.0
                    if size_kb <= max_file_size_kb:
                        with open(fp, 'r', encoding='utf-8', errors='ignore') as content_file:
                            content = content_file.read()
                            collected_files.append((rel_path, content, size_kb))
                except Exception as e:
                    print(f"[!] Aviso ao ler {rel_path}: {e}")

    print(f"[*] Mapeados {len(collected_files)} arquivos para inclusão.")

    with open(output_file, 'w', encoding='utf-8') as out:
        out.write(f"# CODEBASE DUMP & ESTRUTURA PARA LLM: {root_name}\n")
        out.write(f"> Gerado via Reverse Engineering Pro (REP) — Autor: Charles Corrêa\n\n")
        out.write("## 1. Árvore Estrutural de Diretórios\n\n```text\n")
        out.write(tree_block)
        out.write("\n```\n\n")
        out.write(f"## 2. Conteúdo Integral dos Arquivos ({len(collected_files)} arquivos)\n\n")

        for rel_path, content, size_kb in collected_files:
            ext = os.path.splitext(rel_path)[1].lstrip('.').lower()
            lang = 'text'
            if ext in ['py', 'php', 'js', 'mjs', 'ts', 'go', 'java', 'sql', 'json', 'md', 'html', 'css', 'yaml', 'yml', 'sh', 'ps1']:
                lang = ext

            out.write(f"### Arquivo: `{rel_path}` ({size_kb:.1f} KB)\n\n")
            fence = "````" if "```" in content else "```"
            out.write(f"{fence}{lang}\n")
            out.write(content)
            if not content.endswith('\n'):
                out.write('\n')
            out.write(f"{fence}\n\n---\n\n")

    print(f"[+] Exportação concluída com sucesso em: {output_file}")

if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else '.'
    out = sys.argv[2] if len(sys.argv) > 2 else 'llm_codebase_dump.md'
    export_codebase_to_llm(target, out)
