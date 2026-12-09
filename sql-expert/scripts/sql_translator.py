#!/usr/bin/env python3
"""
SQL Expert - Tradutor Determinístico de Expressões Entre Dialetos (v0.0.1-beta.1)
Autor: Charles Corrêa

Converte idiomatismos comuns entre Firebird, PostgreSQL, MySQL/MariaDB, SQL Server,
Oracle, SQLite e ANSI SQL, emitindo notas explícitas para construções que exigem
revisão manual (como SUSPEND -> RETURN NEXT ou transações autônomas).
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List


DIALECTS = ("ansi", "firebird", "postgresql", "mysql", "mariadb", "mssql", "oracle", "sqlite")


def translate_sql(sql: str, src: str, dst: str) -> Dict[str, Any]:
    out = sql
    notes: List[str] = []

    if src == dst:
        return {
            "from": src,
            "to": dst,
            "translated_sql": out,
            "notes": ["Dialeto de origem e destino são idênticos; nenhuma conversão aplicada."],
        }

    # 1. Nulos: NVL / IFNULL / ISNULL -> COALESCE (universal)
    out = re.sub(r"\b(NVL|IFNULL)\s*\(", "COALESCE(", out, flags=re.IGNORECASE)
    if src == "mssql" and re.search(r"\bISNULL\s*\(", out, re.IGNORECASE):
        out = re.sub(r"\bISNULL\s*\(", "COALESCE(", out, flags=re.IGNORECASE)
        notes.append("ISNULL() convertido para COALESCE() (ANSI SQL).")

    # 2. IIF(cond, a, b) -> CASE WHEN cond THEN a ELSE b END
    iif_pattern = re.compile(r"\bIIF\s*\(\s*([^,]+?)\s*,\s*([^,]+?)\s*,\s*([^)]+?)\s*\)", re.IGNORECASE)
    if iif_pattern.search(out):
        out = iif_pattern.sub(r"CASE WHEN \1 THEN \2 ELSE \3 END", out)
        notes.append("IIF() convertido para expressão CASE WHEN ANSI.")

    # 3. Data/hora atual
    if dst in ("postgresql", "ansi", "firebird", "sqlite"):
        out = re.sub(r"\bGETDATE\s*\(\s*\)", "CURRENT_TIMESTAMP", out, flags=re.IGNORECASE)
        if src == "oracle":
            out = re.sub(r"\bSYSDATE\b", "CURRENT_TIMESTAMP", out, flags=re.IGNORECASE)
    elif dst == "mssql":
        out = re.sub(r"\bNOW\s*\(\s*\)", "GETDATE()", out, flags=re.IGNORECASE)
    elif dst in ("mysql", "mariadb"):
        out = re.sub(r"\bGETDATE\s*\(\s*\)", "NOW()", out, flags=re.IGNORECASE)

    # 4. Firebird GEN_ID(gen, 1) -> PostgreSQL / Oracle / ANSI SEQUENCE
    gen_re = re.compile(r"\bGEN_ID\s*\(\s*([A-Za-z0-9_$]+)\s*,\s*1\s*\)", re.IGNORECASE)
    if gen_re.search(out):
        if dst == "postgresql":
            out = gen_re.sub(r"nextval('\1')", out)
        elif dst in ("oracle", "firebird", "ansi"):
            out = gen_re.sub(r"NEXT VALUE FOR \1", out)
        notes.append("GEN_ID(..., 1) traduzido para acesso padrão à sequence.")

    # 5. Paginação: Firebird SELECT FIRST m SKIP n -> LIMIT/OFFSET ou OFFSET/FETCH
    fb_first_skip = re.compile(
        r"\bSELECT\s+FIRST\s+(\d+)\s+SKIP\s+(\d+)\b", re.IGNORECASE
    )
    fb_first_only = re.compile(r"\bSELECT\s+FIRST\s+(\d+)\b", re.IGNORECASE)

    if fb_first_skip.search(out):
        m = fb_first_skip.search(out)
        limit_n, skip_n = m.group(1), m.group(2)
        out = fb_first_skip.sub("SELECT", out, count=1)
        if dst in ("postgresql", "mysql", "mariadb", "sqlite"):
            out = out.rstrip().rstrip(";") + f" LIMIT {limit_n} OFFSET {skip_n};"
        else:
            out = out.rstrip().rstrip(";") + f" OFFSET {skip_n} ROWS FETCH NEXT {limit_n} ROWS ONLY;"
        notes.append("FIRST m SKIP n convertido para cláusula de paginação no final da query.")
    elif fb_first_only.search(out):
        m = fb_first_only.search(out)
        limit_n = m.group(1)
        if dst == "mssql":
            out = fb_first_only.sub(f"SELECT TOP ({limit_n})", out, count=1)
        elif dst in ("postgresql", "mysql", "mariadb", "sqlite"):
            out = fb_first_only.sub("SELECT", out, count=1).rstrip().rstrip(";") + f" LIMIT {limit_n};"
        else:
            out = fb_first_only.sub("SELECT", out, count=1).rstrip().rstrip(";") + f" FETCH FIRST {limit_n} ROWS ONLY;"
        notes.append("SELECT FIRST N convertido para paginação do dialeto destino.")

    # 6. MSSQL SELECT TOP (n) -> LIMIT / FETCH FIRST / FIRST
    mssql_top = re.compile(r"\bSELECT\s+TOP\s*\(?\s*(\d+)\s*\)?", re.IGNORECASE)
    if src == "mssql" and mssql_top.search(out) and dst != "mssql":
        limit_n = mssql_top.search(out).group(1)
        if dst == "firebird":
            out = mssql_top.sub(f"SELECT FIRST {limit_n}", out, count=1)
        elif dst in ("postgresql", "mysql", "mariadb", "sqlite"):
            out = mssql_top.sub("SELECT", out, count=1).rstrip().rstrip(";") + f" LIMIT {limit_n};"
        else:
            out = mssql_top.sub("SELECT", out, count=1).rstrip().rstrip(";") + f" FETCH FIRST {limit_n} ROWS ONLY;"
        notes.append("SELECT TOP N convertido para paginação do dialeto destino.")

    # 7. Oracle FROM DUAL -> remoção em outros bancos
    if src == "oracle" and dst != "oracle" and re.search(r"\bFROM\s+DUAL\b", out, re.IGNORECASE):
        out = re.sub(r"\s+FROM\s+DUAL\b", "", out, flags=re.IGNORECASE)
        notes.append("Cláusula `FROM DUAL` removida (desnecessária no dialeto destino).")

    # 8. Alertas manuais de migração complexa (Firebird <-> PostgreSQL / MSSQL)
    if src == "firebird" and dst == "postgresql":
        if re.search(r"\bSUSPEND\b", out, re.IGNORECASE):
            notes.append("ATENÇÃO MANUAL: `SUSPEND;` do PSQL Firebird deve virar `RETURN NEXT;` dentro de `RETURNS TABLE (...)` em PL/pgSQL.")
        if re.search(r"\bIN\s+AUTONOMOUS\s+TRANSACTION\b", out, re.IGNORECASE):
            notes.append("ATENÇÃO MANUAL: PostgreSQL não possui `IN AUTONOMOUS TRANSACTION` nativo na mesma transação; avalie `dblink` ou serviço externo.")
        if re.search(r"\bEXECUTE\s+BLOCK\b", out, re.IGNORECASE):
            notes.append("ATENÇÃO MANUAL: `EXECUTE BLOCK` deve ser convertido para `DO $$ BEGIN ... END $$;` (lembrando que `DO $$` não retorna linhas diretamente).")
        if re.search(r"\bBLOB\s+SUB_TYPE\s+(TEXT|1)\b", out, re.IGNORECASE):
            out = re.sub(r"\bBLOB\s+SUB_TYPE\s+(TEXT|1)\b", "TEXT", out, flags=re.IGNORECASE)
            notes.append("BLOB SUB_TYPE TEXT convertido para TEXT.")

    return {
        "skill": "sql-expert",
        "version": "0.0.1-beta.1",
        "from": src,
        "to": dst,
        "translated_sql": out,
        "notes": notes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Tradutor de expressões SQL entre dialetos")
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--file", help="Arquivo .sql de entrada")
    src_group.add_argument("--sql", help="Query SQL inline")
    parser.add_argument("--from", dest="src_dialect", required=True, choices=DIALECTS)
    parser.add_argument("--to", dest="dst_dialect", required=True, choices=DIALECTS)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    raw_sql = Path(args.file).read_text(encoding="utf-8") if args.file else args.sql
    res = translate_sql(raw_sql, args.src_dialect, args.dst_dialect)

    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(res["translated_sql"])
        if res["notes"]:
            print("\n-- Notas de Migração --")
            for n in res["notes"]:
                print(f"-- * {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
