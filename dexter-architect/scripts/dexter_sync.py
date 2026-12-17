#!/usr/bin/env python3
"""Instalador & Verificador Global/Projeto de Skills (CharlesCorreaDev/skills-ai + Pacote Obrigatorio).

Opera em 1 unico processo sequencial headless (Zero Janelas Novas, CREATE_NO_WINDOW no Windows)
e respeita o teto dinamico de 35% de CPU e RAM, realizando apenas 1 clone raso/esparso por repositorio GitHub.
"""

import argparse
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
# >>> headless-shim (issues #8/#9) >>>
# Zero Janelas Novas no Windows: todo subprocess nasce sem console visivel (CREATE_NO_WINDOW).
if sys.platform == "win32" and not getattr(subprocess, "_headless_patched", False):
    _HS_POPEN = subprocess.Popen

    class _HeadlessPopen(_HS_POPEN):
        def __init__(self, *a, **k):
            fl = k.get("creationflags", 0)
            if not fl & (0x00000010 | 0x00000008):
                k["creationflags"] = fl | 0x08000000  # CREATE_NO_WINDOW
            super().__init__(*a, **k)

    subprocess.Popen = _HeadlessPopen
    subprocess._headless_patched = True
# <<< headless-shim <<<

REPO = "CharlesCorreaDev/skills-ai"
SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent

# --- Resource Throttle (35% CPU/RAM) ---
def _throttle_for_budget(budget: dict) -> None:
    """Aplica throttling real para respeitar o teto de 35% CPU/RAM.
    - Prioridade baixa do processo (nice/ionice no Linux/macOS, priority no Windows)
    - Sleep adaptativo entre operações pesadas
    """
    max_w = budget.get("max_workers", 1)
    # Prioridade baixa do processo atual
    try:
        if sys.platform == "win32":
            import ctypes
            ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)  # IDLE_PRIORITY_CLASS
        else:
            os.nice(10)  # prioridade baixa no Linux/macOS
    except Exception:
        pass
    # Sleep adaptativo inversamente proporcional a max_workers
    # Quanto menos workers permitidos, mais tempo espera entre ops
    base_sleep = 0.5
    adaptive_sleep = base_sleep * (4 / max(1, max_w))
    time.sleep(adaptive_sleep)


def _rglob_skip_junk(root: pathlib.Path, pattern: str) -> list[pathlib.Path]:
    """rglob que pula .git, node_modules, __pycache__, .venv, venv, target, build, dist."""
    skip_dirs = {".git", "node_modules", "__pycache__", ".venv", "venv", "target", "build", "dist", ".next", ".turbo", ".cache"}
    out = []
    for p in root.rglob(pattern):
        # Pula se qualquer parte do caminho estiver em skip_dirs
        if any(part in skip_dirs for part in p.parts):
            continue
        out.append(p)
    return out

# Especificacao declarativa por repositorio unico (1 clone por repo -> extracao cirurgica de subpastas ou descoberta automatica)
# Formato: {"repo": "owner/name", "subpaths": None (auto-discover todas as SKILL.md) ou lista de (subpath_no_repo, slug_destino)}
MANDATORY_SKILL_SOURCES = [
    # Nucleo de Economia de Tokens, Rigor, SDD, TDD, Code Review & SecOps
    {"repo": "headroomlabs-ai/headroom", "subpaths": None},
    {"repo": "rtk-ai/rtk", "subpaths": None},
    {"repo": "JuliusBrussee/caveman", "subpaths": None},
    {"repo": "dietrichgebert/ponytail", "subpaths": [
        ("skills/ponytail", "ponytail"),
        ("skills/ponytail-audit", "ponytail-audit"),
        ("skills/ponytail-debt", "ponytail-debt"),
        ("skills/ponytail-gain", "ponytail-gain"),
        ("skills/ponytail-help", "ponytail-help"),
        ("skills/ponytail-review", "ponytail-review"),
    ]},
    {"repo": "noobygains/godmode", "subpaths": None},
    {"repo": "addyosmani/agent-skills", "subpaths": [("skills/spec-driven-development", "spec-driven-development")]},
    {
        "repo": "mattpocock/skills",
        "subpaths": [
            ("skills/productivity/grill-me", "grill-me"),
            ("skills/productivity/handoff", "handoff"),
            ("skills/engineering/tdd", "tdd"),
            ("skills/engineering/code-review", "code-review"),
        ],
    },
    {"repo": "awesome-skills/code-review-skill", "subpaths": None},
    {"repo": "multica-ai/andrej-karpathy-skills", "subpaths": None},
    {"repo": "cloudflare/security-audit-skill", "subpaths": None},
    {"repo": "NVIDIA/auto-ontology", "subpaths": None},
    {"repo": "elder-plinius/G0DM0D3", "subpaths": None},
    {"repo": "obra/superpowers", "subpaths": None},
    {"repo": "pbakaus/impeccable", "subpaths": None},
    # Descoberta, Criacao de Skills, Workflow, QA Web, Terminal & Engenharia
    {"repo": "vercel-labs/skills", "subpaths": [("skills/find-skills", "find-skills")]},
    {
        "repo": "anthropics/skills",
        "subpaths": [
            ("skills/skill-creator", "skill-creator"),
            ("skills/frontend-design", "frontend-design"),
        ],
    },
    {
        "repo": "anthropics/claude-plugins-official",
        "subpaths": [("plugins/skill-creator/skills/skill-creator", "skill-creator-claude-official")],
    },
    {"repo": "jahonn/dev-workflow-skill", "subpaths": None},
    {"repo": "AutumnsGrove/ClaudeSkills", "subpaths": [("webapp-testing", "webapp-testing")]},
    {"repo": "TerminalSkills/skills", "subpaths": None},
    {"repo": "Power-Agent/PowerSkills", "subpaths": None},
    # UX/UI, Anti-Slop, Criatividade, Canva & Web Artifacts
    {"repo": "nutlope/hallmark", "subpaths": None},
    {"repo": "mankidev/antialgorithm", "subpaths": None},
    {"repo": "canva-sdks/canva-skills", "subpaths": None},
    {"repo": "ComposioHQ/awesome-claude-skills", "subpaths": [("canvas-design", "canvas-design")]},
    {"repo": "openai/plugins", "subpaths": [("plugins/canva/skills/canva-design-feedback", "canva-design-feedback")]},
    {"repo": "nexu-io/open-design", "subpaths": [("skills/web-artifacts-builder", "web-artifacts-builder")]},
    {
        "repo": "davila7/claude-code-templates",
        "subpaths": [("cli-tool/components/skills/development/web-artifacts-builder", "web-artifacts-builder-cct")],
    },
    # Conteudo, Conhecimento (Obsidian) & Canais (Discord / Telegram)
    {"repo": "coreyhaines31/marketingskills", "subpaths": [("skills/content-strategy", "content-strategy")]},
    {"repo": "obsidianmd/obsidian-skills", "subpaths": [("plugins/obsidian/skills/obsidian-markdown", "obsidian-markdown")]},
    {"repo": "AceDataCloud/Skills", "subpaths": [("skills/discordbot", "discordbot")]},
    {"repo": "awrshift/skill-telegram", "subpaths": None},
    {"repo": "serejaris/telegram-skills", "subpaths": None},
]

# Catalogo opcional sob demanda (ex.: Automacao & Workflows n8n)
CATALOG_DOMAIN_SOURCES = {
    "n8n": [{"repo": "n8n-io/skills", "subpaths": None}],
}

# Lista equivalente em sintaxe npx skills para inspecao/dry-run
COMPANION_SKILLS = [
    "headroomlabs-ai/headroom",
    "rtk-ai/rtk",
    "JuliusBrussee/caveman",
    "dietrichgebert/ponytail",
    "noobygains/godmode",
    "addyosmani/agent-skills --skill=spec-driven-development",
    "mattpocock/skills --skill=grill-me",
    "mattpocock/skills --skill=handoff",
    "mattpocock/skills --skill=tdd",
    "mattpocock/skills --skill=code-review",
    "multica-ai/andrej-karpathy-skills",
    "cloudflare/security-audit-skill",
    "NVIDIA/auto-ontology",
    "elder-plinius/G0DM0D3",
    "obra/superpowers",
    "pbakaus/impeccable",
    "vercel-labs/skills --skill=find-skills",
    "anthropics/skills --skill=skill-creator",
    "anthropics/claude-plugins-official --skill=skill-creator",
    "jahonn/dev-workflow-skill",
    "AutumnsGrove/ClaudeSkills --skill=webapp-testing",
    "TerminalSkills/skills",
    "Power-Agent/PowerSkills",
    "nutlope/hallmark",
    "mankidev/antialgorithm",
    "anthropics/skills --skill=frontend-design",
    "canva-sdks/canva-skills",
    "ComposioHQ/awesome-claude-skills --skill=canvas-design",
    "openai/plugins --skill=canva-design-feedback",
    "nexu-io/open-design --skill=web-artifacts-builder",
    "davila7/claude-code-templates --skill=web-artifacts-builder",
    "coreyhaines31/marketingskills --skill=content-strategy",
    "obsidianmd/obsidian-skills --skill=obsidian-markdown",
    "AceDataCloud/Skills --skill=discordbot",
    "awrshift/skill-telegram",
    "serejaris/telegram-skills",
]

MANDATORY_REFERENCE_REPOS = [
    {
        "slug": "agent-reach",
        "repo": "Panniantong/agent-reach",
        "url": "https://github.com/Panniantong/agent-reach",
        "description": "CLI de pesquisa e leitura multi-plataforma sem taxas de API (Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili). Use quando precisar pesquisar fontes vivas e discussoes tecnicas na internet.",
    },
    {
        "slug": "mcpbuilder-ai",
        "repo": "MCP-Builder-ai/mcpbuilder-ai",
        "url": "https://github.com/MCP-Builder-ai/mcpbuilder-ai",
        "description": "SDK e referencia para construcao de assistentes alimentados por MCP (streaming de respostas, consentimento de tools e autenticacao segura de servidores MCP). Use ao integrar clientes/assistentes MCP.",
    },
    {
        "slug": "context7-docs",
        "repo": "upstash/context7",
        "url": "https://github.com/upstash/context7",
        "description": "Plataforma e servidor MCP Context7 para consulta de documentacao atualizada e exemplos reais por versao de bibliotecas, frameworks e SDKs. Use antes de gerar codigo que dependa de APIs externas.",
    },
    {
        "slug": "awesome-python-ref",
        "repo": "vinta/awesome-python",
        "url": "https://github.com/vinta/awesome-python",
        "description": "Catalogo curado definitivo de bibliotecas, frameworks e ferramentas Python por dominio. Use ao selecionar pacotes Python maduros e padronizados em vez de reinventar componentes.",
    },
    {
        "slug": "ohmyzsh-plugins-ref",
        "repo": "ohmyzsh/ohmyzsh",
        "url": "https://github.com/ohmyzsh/ohmyzsh",
        "description": "Framework de produtividade Zsh e referencia de 300+ plugins/aliases de terminal (git, docker, kubectl, terraform, aws, python, node, laravel). Use ao configurar ou otimizar fluxos de shell.",
    },
    {
        "slug": "public-apis-catalog",
        "repo": "public-apis/public-apis",
        "url": "https://github.com/public-apis/public-apis",
        "description": "Indice colaborativo global de APIs publicas e gratuitas classificadas por categoria, autenticacao, HTTPS e CORS. Use ao prototipar integracoes, buscar provedores de dados ou criar conectores/MCPs.",
    },
]

RULE_MARK = "<!-- dexter-architect-global-rule -->"
GLOBAL_RULE_BLOCK = f"""{RULE_MARK}
## Protocolo Padrão Obrigatório (`dexter-architect`)
Antes de iniciar qualquer tarefa de código, arquitetura, automação, segurança ou diagnóstico:
1. **Orquestração & Memória:** Consulte `dexter-architect/SKILL.md` e rode `dexter_memory.py search "<tópico>"` para evitar repetir erros anteriores.
2. **Execução Segura:** Respeite o teto de **35% CPU & RAM**, **Zero Janelas Novas** (headless/inline no Windows/Linux/macOS) e instalações em **1 único processo sequencial**.
3. **Encerramento & Documentação:** Registre o resultado em `dexter_memory.py` (`log-success` / `log-error`) e documente decisões/resultados no cofre `.second-brain/` via `second-brain-plus` (`auto_sync.py --now`).
<!-- /dexter-architect-global-rule -->
"""


def ensure_global_agent_rules(project_root: pathlib.Path | None = None) -> list[str]:
    home = pathlib.Path.home()
    targets = [
        home / ".gemini" / "GEMINI.md",
        home / ".claude" / "CLAUDE.md",
        home / ".codex" / "AGENTS.md",
    ]
    if project_root:
        targets.append(project_root / "AGENTS.md")
    updated = []
    for t in targets:
        t.parent.mkdir(parents=True, exist_ok=True)
        txt = t.read_text(encoding="utf-8") if t.is_file() else ""
        if RULE_MARK in txt:
            continue
        sep = "\n\n" if txt and not txt.endswith("\n\n") else ("\n" if txt and not txt.endswith("\n") else "")
        t.write_text(txt + sep + GLOBAL_RULE_BLOCK, encoding="utf-8")
        updated.append(str(t))
    return updated


def resolve_target_dirs(scope: str = "global", project_dir: pathlib.Path | None = None) -> list[pathlib.Path]:
    home = pathlib.Path.home()
    dirs: list[pathlib.Path] = []
    if scope in ("global", "both"):
        dirs.extend([
            home / ".gemini" / "config" / "skills",
            home / ".agents" / "skills",
        ])
    if scope in ("project", "both"):
        p_root = (project_dir or REPO_ROOT).resolve()
        dirs.append(p_root / ".agents" / "skills")
    unique: list[pathlib.Path] = []
    seen = set()
    for d in dirs:
        key = str(d.resolve()) if d.exists() else str(d)
        if key not in seen:
            seen.add(key)
            unique.append(d)
    return unique


def list_local_skills(base: pathlib.Path) -> list[pathlib.Path]:
    if not base.is_dir():
        return []
    return sorted([
        d for d in base.iterdir()
        if d.is_dir() and not d.name.startswith(".") and (d / "SKILL.md").is_file()
    ])


def _local_skill_needs_sync(src_dir: pathlib.Path, dst_dir: pathlib.Path, force: bool = False) -> bool:
    if force or not (dst_dir / "SKILL.md").is_file():
        return True
    src_ver = (src_dir / "VERSION").read_text(encoding="utf-8", errors="ignore").strip() if (src_dir / "VERSION").is_file() else ""
    dst_ver = (dst_dir / "VERSION").read_text(encoding="utf-8", errors="ignore").strip() if (dst_dir / "VERSION").is_file() else ""
    if src_ver != dst_ver:
        return True
    s_stat = (src_dir / "SKILL.md").stat()
    d_stat = (dst_dir / "SKILL.md").stat()
    return s_stat.st_size != d_stat.st_size or int(s_stat.st_mtime) > int(d_stat.st_mtime)


def _safe_rmtree(path: pathlib.Path) -> None:
    if path.is_symlink() or os.path.islink(path):
        path.unlink()
        return
    if os.name == "nt" and path.exists():
        try:
            st = os.lstat(path)
            if getattr(st, "st_file_attributes", 0) & 0x400:  # FILE_ATTRIBUTE_REPARSE_POINT (junction/symlink)
                os.rmdir(path)
                return
        except OSError:
            pass
    if path.exists():
        shutil.rmtree(path)


def _copy_skill_folder(src_dir: pathlib.Path, slug: str, dest_roots: list[pathlib.Path], incremental: bool = False, force: bool = False) -> int:
    ignore_fn = shutil.ignore_patterns("node_modules", ".git", "__pycache__", ".dexter-memory", ".venv", "venv")
    copied = 0
    for root in dest_roots:
        root.mkdir(parents=True, exist_ok=True)
        dst = root / slug
        if src_dir.resolve() == dst.resolve():
            continue
        if incremental and not _local_skill_needs_sync(src_dir, dst, force=force):
            continue
        _safe_rmtree(dst)
        shutil.copytree(src_dir, dst, ignore=ignore_fn)
        copied += 1
    return copied


def _write_direct_skill(slug: str, content: str, dest_roots: list[pathlib.Path]) -> None:
    for root in dest_roots:
        target_dir = root / slug
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "SKILL.md").write_text(content, encoding="utf-8")


def _discover_skill_dirs_in_clone(clone_dir: pathlib.Path, repo_slug: str) -> list[tuple[pathlib.Path, str]]:
    """Encontra todas as pastas de skill validas dentro de um clone raso."""
    found: list[tuple[pathlib.Path, str]] = []
    for sk in sorted(_rglob_skip_junk(clone_dir, "SKILL.md")):
        parent = sk.parent
        if parent == clone_dir:
            # SKILL.md na raiz do repositorio: tenta ler `name:` do frontmatter ou usa nome do repo
            slug = repo_slug.lower()
            try:
                txt = sk.read_text(encoding="utf-8", errors="ignore")
                m = re.search(r"^name:\s*([a-z0-9][a-z0-9-]*)\s*$", txt, re.M)
                if m:
                    slug = m.group(1).strip()
            except Exception:
                pass
            found.append((clone_dir, slug))
        else:
            slug = parent.name.lower()
            found.append((parent, slug))
    return found


def _clone_and_extract_source(
    source: dict,
    tmp_root: pathlib.Path,
    dest_roots: list[pathlib.Path],
    env: dict,
    budget: dict,
) -> tuple[list[str], str | None]:
    repo = source["repo"]
    subpaths = source["subpaths"]
    safe_name = re.sub(r"[^a-zA-Z0-9_.-]+", "_", repo)
    clone_dir = tmp_root / safe_name
    repo_url = f"https://github.com/{repo}.git"

    try:
        if subpaths:
            proc = subprocess.run(
                ["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", repo_url, str(clone_dir)],
                env=env,
                capture_output=True,
                text=True,
                timeout=90,
                check=False,
            )
            _throttle_for_budget(budget)
            if proc.returncode != 0:
                return [], f"{repo}: clone falhou ({proc.stderr.strip()[:160]})"
            sparse_dirs = [sp for sp, _ in subpaths]
            subprocess.run(
                ["git", "-C", str(clone_dir), "sparse-checkout", "set", *sparse_dirs],
                env=env,
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
            installed_slugs = []
            missing = []
            for sp, target_slug in subpaths:
                candidate = clone_dir / sp
                if (candidate / "SKILL.md").is_file():
                    _copy_skill_folder(candidate, target_slug, dest_roots)
                    installed_slugs.append(target_slug)
                else:
                    # Tenta busca flexivel pelo nome da pasta caso o monorepo tenha movido o caminho
                    alt = [p.parent for p in _rglob_skip_junk(clone_dir, "SKILL.md") if p.parent.name == pathlib.Path(sp).name]
                    if alt:
                        _copy_skill_folder(alt[0], target_slug, dest_roots)
                        installed_slugs.append(target_slug)
                    else:
                        missing.append(sp)
                _throttle_for_budget(budget)
            err_msg = f"{repo}: subpaths ausentes {missing}" if missing else None
            return installed_slugs, err_msg
        else:
            proc = subprocess.run(
                ["git", "clone", "--depth", "1", "--filter=blob:none", repo_url, str(clone_dir)],
                env=env,
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            )
            _throttle_for_budget(budget)
            if proc.returncode != 0:
                return [], f"{repo}: clone falhou ({proc.stderr.strip()[:160]})"
            repo_short = repo.split("/")[-1]
            discovered = _discover_skill_dirs_in_clone(clone_dir, repo_short)
            if not discovered:
                # Materializa wrapper de referencia a partir do README se o repo ainda nao tiver SKILL.md
                readme_file = next((p for p in (clone_dir / "README.md", clone_dir / "readme.md") if p.is_file()), None)
                excerpt = "\n".join(readme_file.read_text(encoding="utf-8", errors="replace").splitlines()[:100]) if readme_file else ""
                slug = re.sub(r"[^a-z0-9-]+", "-", repo_short.lower()).strip("-")
                md = (
                    f"---\nname: {slug}\n"
                    f"description: Referencia obrigatoria instalada pelo dexter-architect a partir de {repo}. Use quando trabalhar com {repo_short}.\n---\n\n"
                    f"# {repo}\n\nFonte oficial: https://github.com/{repo}\n\n{excerpt}\n"
                )
                _write_direct_skill(slug, md, dest_roots)
                return [slug], None
            installed_slugs = []
            for folder, slug in discovered:
                clean_slug = re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-")
                if not clean_slug:
                    continue
                _copy_skill_folder(folder, clean_slug, dest_roots)
                installed_slugs.append(clean_slug)
                _throttle_for_budget(budget)
            return installed_slugs, None
    except Exception as exc:
        return [], f"{repo}: {exc}"
    finally:
        if clone_dir.exists():
            shutil.rmtree(clone_dir, ignore_errors=True)


def _install_reference_repos(dest_roots: list[pathlib.Path], budget: dict) -> list[str]:
    installed_refs = []
    for ref in MANDATORY_REFERENCE_REPOS:
        _throttle_for_budget(budget)
        slug = ref["slug"]
        readme_excerpt = ""
        for br in ("main", "master"):
            raw_url = f"https://raw.githubusercontent.com/{ref['repo']}/{br}/README.md"
            try:
                req = urllib.request.Request(raw_url, headers={"User-Agent": "dexter-architect-sync/0.2"})
                with urllib.request.urlopen(req, timeout=12) as resp:
                    lines = resp.read().decode("utf-8", errors="replace").splitlines()[:120]
                    readme_excerpt = "\n".join(lines).strip()
                    break
            except Exception:
                continue
        md = (
            f"---\n"
            f"name: {slug}\n"
            f"description: {ref['description']}\n"
            f"---\n\n"
            f"# {ref['repo']} (Dexter Mandatory Arsenal Reference)\n\n"
            f"- **Repositório Oficial:** {ref['url']}\n"
            f"- **Gerenciado por:** `dexter-architect` (`dexter_sync.py`)\n\n"
        )
        if readme_excerpt:
            md += f"## Resumo Oficial Upstream (`README.md`)\n\n{readme_excerpt}\n"
        _write_direct_skill(slug, md, dest_roots)
        installed_refs.append(slug)
    return installed_refs


def cmd_check_all() -> int:
    skills = list_local_skills(REPO_ROOT)
    print(f"Skills locais encontradas: {len(skills)}")
    updates = []
    for s in skills:
        ver_file = s / "VERSION"
        loc = ver_file.read_text(encoding="utf-8").strip() if ver_file.is_file() else "unknown"
        url = f"https://raw.githubusercontent.com/{REPO}/main/{s.name}/VERSION"
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                rem = r.read().decode().strip()
        except Exception:
            rem = "unreachable"
        if rem != "unreachable" and rem != loc and loc != "unknown":
            updates.append({"skill": s.name, "local": loc, "remote": rem})
    print(json.dumps({"checked": len(skills), "updates_available": updates}, indent=2))
    return 0


def cmd_install_repo(
    yes: bool,
    skip_companions: bool = False,
    scope: str = "global",
    project_dir: pathlib.Path | None = None,
    include_n8n: bool = False,
) -> int:
    if not yes:
        print(
            f"Modo dry-run (scope={scope}): passe --yes para instalar/atualizar todas as skills de CharlesCorreaDev/skills-ai "
            f"+ {len(COMPANION_SKILLS)} skills companheiras obrigatorias + {len(MANDATORY_REFERENCE_REPOS)} repositorios de referencia."
        )
        return 0
    targets = resolve_target_dirs(scope=scope, project_dir=project_dir)
    local_skills = list_local_skills(REPO_ROOT)
    tmp_dir = None
    try:
        if len(local_skills) < 5:
            if not shutil.which("git"):
                sys.exit("git não encontrado para clonar CharlesCorreaDev/skills-ai.")
            tmp_dir = pathlib.Path(tempfile.mkdtemp(prefix="dexter-repo-"))
            subprocess.run(
                ["git", "clone", "--depth", "1", f"https://github.com/{REPO}.git", str(tmp_dir / "repo")],
                check=True,
            )
            local_skills = list_local_skills(tmp_dir / "repo")

        synced_copies = 0
        for s in local_skills:
            synced_copies += _copy_skill_folder(s, s.name, targets, incremental=True)
        print(f"Skills autorais verificadas: {len(local_skills)} ({synced_copies} copia(s) atualizada(s)/instalada(s) incrementalmente).", flush=True)
        updated_rules = ensure_global_agent_rules(project_dir or (REPO_ROOT if scope in ("project", "both") else None))
        if updated_rules:
            print("Regra global do dexter-architect aplicada em:", ", ".join(updated_rules))
    finally:
        if tmp_dir and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)

    if not skip_companions:
        return cmd_install_companions(yes=True, dry_run=False, scope=scope, project_dir=project_dir, include_n8n=include_n8n)
    return 0


def cmd_install_companions(
    yes: bool,
    dry_run: bool = False,
    scope: str = "global",
    project_dir: pathlib.Path | None = None,
    include_n8n: bool = False,
    only_repos: list[str] | None = None,
) -> int:
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        from dexter_memory import get_resource_budget
        budget = get_resource_budget()
    except Exception:
        max_w = max(1, math.floor((os.cpu_count() or 1) * 0.35))
        budget = {
            "max_workers": max_w,
            "max_ram_mb": 1024,
            "env_hints": {
                "GOMAXPROCS": str(max_w),
                "NODE_OPTIONS": "--max-old-space-size=1024",
            },
        }
    max_w = budget["max_workers"]
    targets = resolve_target_dirs(scope=scope, project_dir=project_dir)

    if dry_run or not yes:
        print(f"Modo dry-run (scope={scope}, max_workers={max_w}, max_ram_mb={budget['max_ram_mb']}): {len(COMPANION_SKILLS)} skills companheiras obrigatorias:")
        for c in COMPANION_SKILLS:
            print(f"  npx skills@latest add {c}")
        if include_n8n:
            print("  [catalogo n8n] npx skills@latest add n8n-io/skills")
        print(f"Repositorios/referencias obrigatorias ({len(MANDATORY_REFERENCE_REPOS)}):")
        for r in MANDATORY_REFERENCE_REPOS:
            print(f"  [{r['slug']}] {r['url']}")
        print("Destinos:", [str(t) for t in targets])
        print("Passe --yes após confirmação do usuário para instalar em 1 único processo sequencial headless.")
        return 0

    if not shutil.which("git"):
        sys.exit("git não encontrado no PATH para clonar repositórios de skills.")

    env = os.environ.copy()
    env.update(budget.get("env_hints", {}))
    env["GIT_TERMINAL_PROMPT"] = "0"

    sources = list(MANDATORY_SKILL_SOURCES)
    if include_n8n:
        sources.extend(CATALOG_DOMAIN_SOURCES["n8n"])
    if only_repos:
        only_set = {r.lower() for r in only_repos}
        sources = [s for s in sources if s["repo"].lower() in only_set]

    installed_all: list[str] = []
    errors: list[str] = []
    tmp_root = pathlib.Path(tempfile.mkdtemp(prefix="dexter-companions-"))
    try:
        for idx, src in enumerate(sources, 1):
            print(f"[{idx}/{len(sources)}] Sincronizando {src['repo']}...", flush=True)
            slugs, err = _clone_and_extract_source(src, tmp_root, targets, env, budget)
            installed_all.extend(slugs)
            if err:
                errors.append(err)
            _throttle_for_budget(budget)
        installed_refs = _install_reference_repos(targets, budget)
    finally:
        if tmp_root.exists():
            shutil.rmtree(tmp_root, ignore_errors=True)

    unique_installed = sorted(set(installed_all))
    print(
        json.dumps(
            {
                "scope": scope,
                "targets": [str(t) for t in targets],
                "sources_processed": len(sources),
                "companion_skill_folders_installed": len(unique_installed),
                "reference_skills_installed": installed_refs,
                "warnings": errors,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Dexter Architect — Instalador e Verificador Global/Projeto de Skills")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-all", help="Verifica versões de todas as skills locais contra GitHub")

    s_ir = sub.add_parser("install-repo", help="Instala todas as skills de CharlesCorreaDev/skills-ai + pacote obrigatorio")
    s_ir.add_argument("--yes", action="store_true")
    s_ir.add_argument("--skip-companions", action="store_true")
    s_ir.add_argument("--scope", choices=["global", "project", "both"], default="global")
    s_ir.add_argument("--project-dir", type=pathlib.Path, default=None)
    s_ir.add_argument("--include-n8n", action="store_true", help="Inclui tambem n8n-io/skills do catalogo de automacao")

    s_ic = sub.add_parser("install-companions", help="Instala o pacote obrigatorio de skills companheiras + referencias em 1 processo sequencial")
    s_ic.add_argument("--yes", action="store_true")
    s_ic.add_argument("--dry-run", action="store_true")
    s_ic.add_argument("--scope", choices=["global", "project", "both"], default="global")
    s_ic.add_argument("--project-dir", type=pathlib.Path, default=None)
    s_ic.add_argument("--include-n8n", action="store_true", help="Inclui tambem n8n-io/skills do catalogo de automacao")
    s_ic.add_argument("--only", nargs="*", default=None, help="Filtra repositorios especificos (ex: mattpocock/skills)")

    args = p.parse_args()

    if args.cmd == "check-all":
        return cmd_check_all()
    if args.cmd == "install-repo":
        return cmd_install_repo(args.yes, args.skip_companions, args.scope, args.project_dir, args.include_n8n)
    if args.cmd == "install-companions":
        return cmd_install_companions(args.yes, args.dry_run, args.scope, args.project_dir, args.include_n8n, args.only)
    return 1


if __name__ == "__main__":
    sys.exit(main())
