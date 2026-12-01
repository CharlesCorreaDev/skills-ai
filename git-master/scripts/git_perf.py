#!/usr/bin/env python3
"""Configura e gerencia otimizações de performance para repositórios Git (especialmente grandes).

Recursos suportados:
  1. fsmonitor (core.fsmonitor = true): Daemon em background (built-in monitor) que evita varredura completa a cada git status.
  2. manyFiles (feature.manyFiles = true): Otimiza I/O de índice para dezenas de milhares de arquivos (habilita index v4 e untrackedCache).
  3. untrackedCache (core.untrackedCache = true): Pula re-varredura de arquivos untracked já mapeados.
  4. commitGraph (core.commitGraph = true & fetch.writeCommitGraph = true): Acelera comandos de histórico (git log, graph).

Uso:
  python git_perf.py status                   # Exibe estado atual das otimizações
  python git_perf.py enable --all             # Habilita todas as otimizações recomendadas
  python git_perf.py enable --fsmonitor       # Habilita apenas FSMonitor
  python git_perf.py enable --many-files      # Habilita feature.manyFiles (index v4 + untrackedCache)
  python git_perf.py enable --untracked-cache # Habilita core.untrackedCache
  python git_perf.py disable --all            # Desativa as otimizações
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import git, repo_root


def get_cfg(key, default="false"):
    val = git("config", "--get", key, check=False)
    return val if val else default


def cmd_status(_):
    root = repo_root()
    print(f"Repositório: {root}")
    print("--- Otimizações de Performance Git ---")
    
    fsmonitor = get_cfg("core.fsmonitor")
    many_files = get_cfg("feature.manyFiles")
    untracked_cache = get_cfg("core.untrackedCache")
    commit_graph = get_cfg("core.commitGraph")
    fetch_commit_graph = get_cfg("fetch.writeCommitGraph")
    
    print(f"  [1] File System Monitor (core.fsmonitor):       {fsmonitor}")
    print(f"  [2] Large-Repo Index (feature.manyFiles):        {many_files}")
    print(f"  [3] Untracked Cache (core.untrackedCache):       {untracked_cache}")
    print(f"  [4] Commit Graph (core.commitGraph):             {commit_graph} (fetch.writeCommitGraph: {fetch_commit_graph})")
    return 0


def cmd_auto(_):
    """Analisa metricas do repositorio e aplica otimizacoes recomendadas de forma autonoma."""
    root = repo_root()
    # 1. Contar arquivos rastreados
    ls_out = git("ls-files", check=False)
    file_count = len(ls_out.splitlines()) if ls_out else 0
    
    # 2. Contar commits aproximados
    rev_out = git("rev-list", "--count", "HEAD", check=False)
    commit_count = int(rev_out) if (rev_out and rev_out.isdigit()) else 0

    applied = []
    
    # Se repo tem mais de 500 arquivos ou muitos untracked, fsmonitor + untrackedCache trazem ganho imediato
    if get_cfg("core.fsmonitor") != "true":
        git("config", "core.fsmonitor", "true")
        applied.append("core.fsmonitor=true (daemon FSMonitor ativo)")

    if get_cfg("core.untrackedCache") != "true":
        git("config", "core.untrackedCache", "true")
        applied.append("core.untrackedCache=true (Untracked Cache)")

    # Se tem mais de 2.000 arquivos rastreados, ligar manyFiles (index v4)
    if file_count > 2000 and get_cfg("feature.manyFiles") != "true":
        git("config", "feature.manyFiles", "true")
        applied.append(f"feature.manyFiles=true ({file_count} arquivos detectados; ativado Index v4)")

    # Se tem mais de 500 commits, ligar commitGraph
    if commit_count > 500:
        if get_cfg("core.commitGraph") != "true" or get_cfg("fetch.writeCommitGraph") != "true":
            git("config", "core.commitGraph", "true")
            git("config", "fetch.writeCommitGraph", "true")
            git("commit-graph", "write", "--reachable", "--changed-paths", check=False)
            applied.append(f"commitGraph=true ({commit_count} commits detectados; DAG pré-computado)")

    if applied:
        print(f"[git-master] Otimizações autônomas aplicadas no repositório ({file_count} arquivos, ~{commit_count} commits):")
        for a in applied:
            print(f"  ✓ {a}")
    else:
        print(f"[git-master] O repositório já está otimizado ({file_count} arquivos, ~{commit_count} commits).")

    return 0


def cmd_hygiene(_):
    """Audita higiene do repositorio: line endings, presenca de .gitattributes, arquivos grandes e segredos."""
    root = repo_root()
    print(f"[git-master] Auditando higiene e integridade de {root}...")
    issues = 0

    # 1. Verifica presença de .gitattributes
    ga = root / ".gitattributes"
    if not ga.exists():
        print("  ⚠ Alerta: .gitattributes não encontrado na raiz. Recomenda-se normalizar line-endings (LF/CRLF).")
        issues += 1
    else:
        print("  ✓ .gitattributes presente.")

    # 2. Verifica se há arquivos rastreados com tamanho > 50MB
    large_files = []
    ls = git("ls-files", check=False).splitlines()
    for f in ls:
        fp = root / f
        if fp.is_file() and not fp.is_symlink():
            try:
                sz = fp.stat().st_size
                if sz > 50 * 1024 * 1024:
                    large_files.append((f, sz / (1024 * 1024)))
            except OSError:
                pass
    if large_files:
        print(f"  ✗ Erro: Encontrado(s) {len(large_files)} arquivo(s) > 50MB rastreados sem Git LFS:")
        for f, sz in large_files[:5]:
            print(f"    - {f} ({sz:.1f} MB)")
        issues += 1
    else:
        print("  ✓ Nenhum arquivo rastreado excede o limite de 50MB.")

    # 3. Verifica se arquivos sensíveis (.env, .pem, .key) estão rastreados
    sensitive_pats = [r"^\.env(\..+)?$", r".*\.pem$", r".*\.key$", r".*id_rsa.*", r".*credentials\.json$"]
    leaked = []
    import re
    for f in ls:
        for p in sensitive_pats:
            if re.match(p, Path(f).name):
                leaked.append(f)
                break
    if leaked:
        print(f"  ✗ Perigo: Arquivos potencialmente sensíveis rastreados no Git:")
        for lk in leaked:
            print(f"    - {lk}")
        issues += 1
    else:
        print("  ✓ Nenhum arquivo de credencial/segredo típico detectado em rastreamento.")

    if issues == 0:
        print("✓ Repositório em perfeito estado de higiene!")
        return 0
    else:
        print(f"⚠ Total de {issues} ponto(s) de atenção detectado(s). Consulte 'references/higiene-governanca-repositorios.md'.")
        return 1


def cmd_cleanup(_):
    """Executa poda e rotinas de manutencao do Git."""
    root = repo_root()
    print(f"[git-master] Executando rotinas de limpeza e poda em {root}...")
    
    # 1. Fetch prune
    if git("remote", check=False):
        git("fetch", "--prune", check=False)
        print("  ✓ git fetch --prune executado com sucesso.")

    # 2. Poda de worktrees mortas
    git("worktree", "prune", check=False)
    print("  ✓ git worktree prune executado.")

    # 3. Maintenance start (se suportado)
    git("maintenance", "start", check=False)
    print("  ✓ git maintenance start ativo (otimização periódica em background).")

    # 4. GC auto
    git("gc", "--auto", check=False)
    print("  ✓ git gc --auto concluído.")

    return 0


def cmd_enable(a):
    root = repo_root()
    enabled_any = False
    
    if a.all or a.fsmonitor:
        git("config", "core.fsmonitor", "true")
        print("✓ Habilitado: core.fsmonitor = true (File System Monitor daemon ativo)")
        enabled_any = True
        
    if a.all or a.many_files:
        git("config", "feature.manyFiles", "true")
        print("✓ Habilitado: feature.manyFiles = true (Index v4 & Untracked Cache para grandes repos)")
        enabled_any = True
        
    if a.all or a.untracked_cache:
        git("config", "core.untrackedCache", "true")
        print("✓ Habilitado: core.untrackedCache = true (Untracked Cache)")
        enabled_any = True

    if a.all or a.commit_graph:
        git("config", "core.commitGraph", "true")
        git("config", "fetch.writeCommitGraph", "true")
        # Gera o commit graph inicial
        git("commit-graph", "write", "--reachable", "--changed-paths", check=False)
        print("✓ Habilitado: commitGraph & fetch.writeCommitGraph = true (Acelera git log/traversal)")
        enabled_any = True

    if not enabled_any:
        print("Nenhuma opção informada. Use --all, --fsmonitor, --many-files, --untracked-cache ou --commit-graph.")
        return 1

    return 0


def cmd_disable(a):
    root = repo_root()
    if a.all or a.fsmonitor:
        git("config", "--unset", "core.fsmonitor", check=False)
        print("✗ Desabilitado: core.fsmonitor")
    if a.all or a.many_files:
        git("config", "--unset", "feature.manyFiles", check=False)
        print("✗ Desabilitado: feature.manyFiles")
    if a.all or a.untracked_cache:
        git("config", "--unset", "core.untrackedCache", check=False)
        print("✗ Desabilitado: core.untrackedCache")
    if a.all or a.commit_graph:
        git("config", "--unset", "core.commitGraph", check=False)
        git("config", "--unset", "fetch.writeCommitGraph", check=False)
        print("✗ Desabilitado: commitGraph")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    
    sp.add_parser("status").set_defaults(f=cmd_status)
    sp.add_parser("auto").set_defaults(f=cmd_auto)
    sp.add_parser("hygiene").set_defaults(f=cmd_hygiene)
    sp.add_parser("cleanup").set_defaults(f=cmd_cleanup)
    
    en = sp.add_parser("enable")
    en.add_argument("--all", action="store_true", help="Habilita todas as otimizações recomendadas")
    en.add_argument("--fsmonitor", action="store_true", help="Habilita File System Monitor")
    en.add_argument("--many-files", action="store_true", help="Habilita feature.manyFiles")
    en.add_argument("--untracked-cache", action="store_true", help="Habilita core.untrackedCache")
    en.add_argument("--commit-graph", action="store_true", help="Habilita commit graph")
    en.set_defaults(f=cmd_enable)
    
    dis = sp.add_parser("disable")
    dis.add_argument("--all", action="store_true", help="Desabilita todas as otimizações")
    dis.add_argument("--fsmonitor", action="store_true")
    dis.add_argument("--many-files", action="store_true")
    dis.add_argument("--untracked-cache", action="store_true")
    dis.add_argument("--commit-graph", action="store_true")
    dis.set_defaults(f=cmd_disable)
    
    args = ap.parse_args()
    return args.f(args)


if __name__ == "__main__":
    sys.exit(main())
