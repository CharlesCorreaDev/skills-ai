#!/usr/bin/env python3
"""
SQL Expert - Linter Estático de Segurança, Destrutividade e Portabilidade (v0.0.1-beta.1)
Autor: Charles Corrêa

Analisa consultas/scripts SQL sem executar nada contra banco de dados (Read-Only Safe).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List


SUPPORTED_DIALECTS = (
    "ansi",
    "firebird",
    "postgresql",
    "mysql",
    "mariadb",
    "mssql",
    "oracle",
    "sqlite",
    "clickhouse",
    "bigquery",
    "spark",
)


def strip_comments_and_strings(sql: str) -> str:
    """Remove comentários e conteúdo de literais de string preservando estrutura."""
    out: List[str] = []
    i = 0
    n = len(sql)
    while i < n:
        ch = sql[i]
        nxt = sql[i + 1] if i + 1 < n else ""
        if ch == "-" and nxt == "-":
            while i < n and sql[i] != "\n":
                i += 1
            continue
        if ch == "/" and nxt == "*":
            i += 2
            while i + 1 < n and not (sql[i] == "*" and sql[i + 1] == "/"):
                i += 1
            i += 2
            out.append(" ")
            continue
        if ch == "'":
            out.append("''")
            i += 1
            while i < n:
                if sql[i] == "'" and i + 1 < n and sql[i + 1] == "'":
                    i += 2
                    continue
                if sql[i] == "'":
                    i += 1
                    break
                i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def split_statements(cleaned_sql: str) -> List[str]:
    return [s.strip() for s in cleaned_sql.split(";") if s.strip()]


def lint_sql(raw_sql: str, dialect: str = "ansi") -> Dict[str, Any]:
    findings: List[Dict[str, str]] = []
    cleaned = strip_comments_and_strings(raw_sql)
    stmts = split_statements(cleaned)

    for idx, stmt in enumerate(stmts, start=1):
        low = re.sub(r"\s+", " ", stmt).strip().lower()

        # 1. Destrutivos irreversíveis ou sem WHERE
        if re.match(r"^(drop\s+(table|database|schema|view|procedure)|truncate\s+table)\b", low):
            findings.append({
                "severity": "ERROR",
                "rule": "DESTRUCTIVE_DDL",
                "statement": str(idx),
                "message": "Comando destrutivo (DROP/TRUNCATE) exige backup e confirmação explícita (Gate 2).",
            })

        if re.match(r"^delete\s+from\b", low) and not re.search(r"\bwhere\b", low):
            findings.append({
                "severity": "ERROR",
                "rule": "DELETE_WITHOUT_WHERE",
                "statement": str(idx),
                "message": "DELETE sem cláusula WHERE apaga todos os registros da tabela.",
            })

        if re.match(r"^update\b", low) and re.search(r"\bset\b", low) and not re.search(r"\bwhere\b", low):
            findings.append({
                "severity": "ERROR",
                "rule": "UPDATE_WITHOUT_WHERE",
                "statement": str(idx),
                "message": "UPDATE sem cláusula WHERE altera todos os registros da tabela.",
            })

        # 2. SQL dinâmico / risco de injeção
        if re.search(r"\b(execute\s+statement|sp_executesql|exec\s*\()\b", low):
            findings.append({
                "severity": "WARN",
                "rule": "DYNAMIC_SQL",
                "statement": str(idx),
                "message": "SQL dinâmico detectado; garanta uso de parâmetros nomeados/bind e whitelist de identificadores.",
            })

        # 3. Qualidade e SARGability
        if re.search(r"\bselect\s+\*", low) and not re.search(r"\bcount\s*\(\s*\*\s*\)", low):
            findings.append({
                "severity": "WARN",
                "rule": "AVOID_SELECT_STAR",
                "statement": str(idx),
                "message": "Evite SELECT *; liste apenas as colunas necessárias para reduzir I/O e acoplamento de schema.",
            })

        if re.search(r"\bwhere\b.*\b(year|month|day|lower|upper|substring|substr|trim|extract)\s*\(", low):
            findings.append({
                "severity": "WARN",
                "rule": "NON_SARGABLE_PREDICATE",
                "statement": str(idx),
                "message": "Função aplicada sobre coluna no WHERE pode impedir uso de índice B-Tree; prefira faixas (>= / <) ou índice funcional.",
            })

        if re.search(r"\b(offset|limit)\b", low) and re.search(r"^\s*select\b", low) and not re.search(r"\border\s+by\b", low):
            findings.append({
                "severity": "WARN",
                "rule": "PAGINATION_WITHOUT_ORDER_BY",
                "statement": str(idx),
                "message": "Paginação (LIMIT/OFFSET) sem ORDER BY gera ordem não determinística.",
            })

        # 4. Portabilidade de dialeto
        if dialect != "firebird" and re.search(r"\bselect\s+first\s+\d+", low):
            findings.append({
                "severity": "WARN",
                "rule": "DIALECT_FIREBIRD_FIRST",
                "statement": str(idx),
                "message": "Sintaxe `SELECT FIRST N` é específica do Firebird; em ANSI/PG/Oracle use `FETCH FIRST N ROWS ONLY` ou `LIMIT`.",
            })
        if dialect != "mssql" and re.search(r"\bselect\s+(distinct\s+)?top\s*\(?\s*\d+", low):
            findings.append({
                "severity": "WARN",
                "rule": "DIALECT_MSSQL_TOP",
                "statement": str(idx),
                "message": "Sintaxe `SELECT TOP N` é específica de SQL Server/Sybase.",
            })
        if dialect != "oracle" and re.search(r"\bnvl\s*\(", low):
            findings.append({
                "severity": "WARN",
                "rule": "DIALECT_ORACLE_NVL",
                "statement": str(idx),
                "message": "Prefira `COALESCE(a, b)` (ANSI SQL) no lugar de `NVL(a, b)` para portabilidade.",
            })

    # Detecção básica de interpolação perigosa no texto bruto
    if re.search(r"(\$\{[A-Za-z_]\w*\}|\{\s*[A-Za-z_]\w*\s*\})", raw_sql):
        findings.append({
            "severity": "WARN",
            "rule": "TEMPLATE_INTERPOLATION",
            "statement": "0",
            "message": "Placeholder de template (${var} / {var}) detectado no SQL; confirme se não é concatenação direta de input de usuário.",
        })

    errors = sum(1 for f in findings if f["severity"] == "ERROR")
    warns = sum(1 for f in findings if f["severity"] == "WARN")
    return {
        "skill": "sql-expert",
        "version": "0.0.1-beta.1",
        "dialect": dialect,
        "statements": len(stmts),
        "errors": errors,
        "warnings": warns,
        "status": "FAIL" if errors > 0 else ("WARN" if warns > 0 else "OK"),
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Linter estático de segurança e portabilidade SQL")
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--file", help="Caminho do arquivo .sql")
    src_group.add_argument("--sql", help="String SQL inline")
    parser.add_argument("--dialect", choices=SUPPORTED_DIALECTS, default="ansi")
    parser.add_argument("--strict", action="store_true", help="Retorna código 1 também para avisos")
    parser.add_argument("--json", action="store_true", help="Saída em JSON estruturado")
    args = parser.parse_args()

    raw_sql = Path(args.file).read_text(encoding="utf-8") if args.file else args.sql
    report = lint_sql(raw_sql, dialect=args.dialect)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"=== SQL Expert Linter [{report['dialect']}] :: {report['status']} ({report['errors']} erros, {report['warnings']} avisos) ===")
        for f in report["findings"]:
            print(f"[{f['severity']}] stmt#{f['statement']} {f['rule']}: {f['message']}")

    if report["errors"] > 0 or (args.strict and report["warnings"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
