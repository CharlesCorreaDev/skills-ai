#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Docker Master - Environment Inspector & Runtime Advisor
Detecta automaticamente o Sistema Operacional, a presença de Docker/Kiri/Podman,
estado detalhado do WSL / WSL 2 e emite diagnósticos e recomendações.
"""

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
# >>> headless-shim (issues #8/#9) >>>
# Zero Janelas Novas no Windows: todo subprocess nasce sem console visivel (CREATE_NO_WINDOW).
import sys as _hs_sys
if _hs_sys.platform == "win32" and not getattr(subprocess, "_headless_patched", False):
    _HS_POPEN = subprocess.Popen

    class _HeadlessPopen(_HS_POPEN):
        def __init__(self, *a, **k):
            fl = k.get("creationflags", 0)
            if not fl & (0x00000010 | 0x00000008):  # respeita CREATE_NEW_CONSOLE/DETACHED_PROCESS explicitos
                k["creationflags"] = fl | 0x08000000  # CREATE_NO_WINDOW
            super().__init__(*a, **k)

    subprocess.Popen = _HeadlessPopen
    subprocess._headless_patched = True
# <<< headless-shim <<<
import sys
from pathlib import Path


def get_command_output(cmd, timeout=5):
    """Executa comando CLI com WSL_UTF8=1 para evitar saída UTF-16LE no Windows."""
    env = {**os.environ, "WSL_UTF8": "1"}
    try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            timeout=timeout,
            check=False,
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except Exception:
        return None


def _parse_wsl_version(ver_output):
    """Extrai versões de WSL, Kernel e WSLg de forma agnóstica ao idioma (EN/PT-BR)."""
    info = {}
    if not ver_output:
        return info
    for raw_line in ver_output.splitlines():
        line = raw_line.strip()
        if not line or ":" not in line:
            continue
        label, val = [part.strip() for part in line.split(":", 1)]
        low = label.lower()
        if "wslg" in low:
            info["wslg_version"] = val
        elif "kernel" in low:
            info["kernel_version"] = val
        elif "wsl" in low and "version" in low or low.startswith("versão do wsl"):
            info["wsl_version"] = val
    return info


def _parse_wsl_distros(list_output):
    """Faz parse da saída de `wsl -l -v` em EN ou PT-BR."""
    distros = []
    if not list_output:
        return distros
    for raw_line in list_output.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        is_default = line.startswith("*")
        if is_default:
            line = line[1:].strip()
        # Ignora cabeçalho (NAME STATE VERSION / NOME ESTADO VERSÃO)
        if re.match(r"^(NAME|NOME)\s+", line, re.IGNORECASE):
            continue
        m = re.match(r"^(.+?)\s+(Running|Stopped|Em execu[çc][ãa]o|Parado)\s+([12])$", line, re.IGNORECASE)
        if m:
            distros.append(
                {
                    "name": m.group(1).strip(),
                    "default": is_default,
                    "state": m.group(2).strip(),
                    "version": int(m.group(3)),
                }
            )
    return distros


def _read_wslconfig(path: Path):
    """Lê chaves relevantes de %USERPROFILE%\\.wslconfig."""
    keys = {}
    watched = {"memory", "processors", "swap", "networkingmode", "dnstunneling", "automemoryreclaim", "sparsevhd"}
    try:
        for raw_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw_line.split("#", 1)[0].split(";", 1)[0].strip()
            if "=" in line and not line.startswith("["):
                k, v = [p.strip() for p in line.split("=", 1)]
                if k.lower() in watched:
                    keys[k] = v
    except OSError:
        pass
    return keys


def detect_wsl(recommendations):
    """Detecta detalhes do WSL no host Windows ou quando executado dentro do WSL."""
    system = platform.system()
    wsl_info = {"available": False, "inside_wsl": False}

    if system == "Windows":
        wsl_bin = shutil.which("wsl")
        if not wsl_bin:
            return wsl_info
        wsl_info["available"] = True
        wsl_info.update(_parse_wsl_version(get_command_output([wsl_bin, "--version"])))
        distros = _parse_wsl_distros(get_command_output([wsl_bin, "-l", "-v"]))
        wsl_info["distros"] = distros

        for d in distros:
            if d["version"] == 1:
                recommendations.append(
                    f"⚠️ A distro WSL '{d['name']}' está na versão 1. Para rodar contêineres (Kiri/Docker/Podman), "
                    f"converta com: wsl --set-version {d['name']} 2"
                )

        wslconfig_path = Path.home() / ".wslconfig"
        wsl_info["wslconfig_exists"] = wslconfig_path.exists()
        if wslconfig_path.exists():
            wsl_info["wslconfig"] = _read_wslconfig(wslconfig_path)
        else:
            recommendations.append(
                "💡 Arquivo %USERPROFILE%\\.wslconfig não encontrado. Crie-o a partir de "
                "templates/wsl/.wslconfig.example (autoMemoryReclaim=gradual, networkingMode=mirrored, dnsTunneling=true)."
            )

    elif system == "Linux":
        distro_name = os.environ.get("WSL_DISTRO_NAME")
        proc_ver = ""
        try:
            proc_ver = Path("/proc/version").read_text(encoding="utf-8", errors="replace")
        except OSError:
            pass
        if distro_name or "microsoft" in proc_ver.lower():
            wsl_info["available"] = True
            wsl_info["inside_wsl"] = True
            if distro_name:
                wsl_info["distro"] = distro_name
            cwd = os.getcwd()
            wsl_info["cwd"] = cwd
            if cwd.startswith("/mnt/"):
                recommendations.append(
                    f"🚨 ALERTA DE I/O 9P: diretório atual '{cwd}' está em volume Windows (/mnt/*). "
                    "Mova o projeto para /home/<usuario>/... no ext4 nativo para evitar lentidão extrema em contêineres."
                )
            wsl_conf = Path("/etc/wsl.conf")
            systemd_enabled = Path("/run/systemd/system").exists()
            if not systemd_enabled and wsl_conf.exists():
                txt = wsl_conf.read_text(encoding="utf-8", errors="replace").lower()
                systemd_enabled = bool(re.search(r"systemd\s*=\s*true", txt))
            wsl_info["systemd_active"] = systemd_enabled

    return wsl_info


def detect_runtime():
    report = {
        "os": platform.system(),
        "os_release": platform.release(),
        "arch": platform.machine(),
        "docker_cli": shutil.which("docker") is not None,
        "kiri_cli": shutil.which("kiri") is not None,
        "kiri_forge_cli": shutil.which("kfg") is not None,
        "podman_cli": shutil.which("podman") is not None,
        "dive_cli": shutil.which("dive") is not None,
        "docker_version": None,
        "kiri_version": None,
        "kiri_forge_version": None,
        "podman_version": None,
        "active_runtime": "Desconhecido",
        "wsl": {},
        "recommendations": [],
    }

    if report["docker_cli"]:
        report["docker_version"] = get_command_output(["docker", "--version"])

    if report["kiri_cli"]:
        report["kiri_version"] = get_command_output(["kiri", "--version"])

    if report["kiri_forge_cli"]:
        report["kiri_forge_version"] = get_command_output(["kfg", "version"])

    if report["podman_cli"]:
        report["podman_version"] = get_command_output(["podman", "--version"])

    info_output = get_command_output(["docker", "info"])
    if info_output:
        low = info_output.lower()
        if "kiri" in low:
            report["active_runtime"] = "Kiri (Runkiri) ⚡"
        elif "podman" in low:
            report["active_runtime"] = "Podman (Emulated) 🦭"
        else:
            report["active_runtime"] = "Docker Engine / Docker Desktop"

    if report["active_runtime"] == "Docker Engine / Docker Desktop":
        report["recommendations"].append(
            "⚠️ O Docker Desktop tradicional retém RAM e consome muita bateria. "
            "Recomendamos migrar para o Kiri (https://runkiri.com/) para daemon único em Rust, inicialização em milissegundos e devolução dinâmica de memória."
        )

    if not report["kiri_forge_cli"]:
        report["recommendations"].append(
            "🔨 O Kiri Forge (kfg) não foi detectado no PATH. Para builds sem daemon com cache por arquivo e layer splicing: https://runkiri.com/forge/"
        )

    if not report["dive_cli"]:
        report["recommendations"].append(
            "💡 O Dive não está instalado. Instale-o para auditar o tamanho das camadas das suas imagens: https://github.com/wagoodman/dive"
        )

    report["wsl"] = detect_wsl(report["recommendations"])
    return report


def print_report(data):
    print("=" * 60)
    print("🐳 Docker Master - Diagnóstico de Runtime e Recomendações")
    print("=" * 60)
    print(f"🖥️  Sistema Operacional: {data['os']} {data['os_release']} ({data['arch']})")
    print(f"📦 Runtime Ativo no Socket: {data['active_runtime']}")
    print(f"🛠️  Docker CLI: {'Instalado (' + data['docker_version'] + ')' if data['docker_version'] else 'Não encontrado'}")
    print(f"🦭 Podman CLI: {'Instalado (' + data['podman_version'] + ')' if data['podman_version'] else 'Não encontrado'}")
    print(f"⚡ Kiri CLI: {'Detectado (' + data['kiri_version'] + ')' if data.get('kiri_version') else ('Detectado' if data['kiri_cli'] else 'Não detectado')}")
    print(f"🔨 Kiri Forge (kfg): {'Detectado (' + data['kiri_forge_version'] + ')' if data.get('kiri_forge_version') else ('Detectado' if data.get('kiri_forge_cli') else 'Não detectado')}")
    print(f"🔍 Dive: {'Disponível' if data['dive_cli'] else 'Ausente'}")

    wsl = data.get("wsl") or {}
    if wsl.get("available"):
        print("\n🐧 Diagnóstico WSL / WSL2:")
        if wsl.get("inside_wsl"):
            print(f"  Ambiente: Dentro do WSL ({wsl.get('distro', 'distro desconhecida')})")
            print(f"  systemd ativo: {'Sim' if wsl.get('systemd_active') else 'Não'}")
        else:
            ver_parts = [p for p in (
                f"WSL {wsl['wsl_version']}" if wsl.get("wsl_version") else None,
                f"Kernel {wsl['kernel_version']}" if wsl.get("kernel_version") else None,
                f"WSLg {wsl['wslg_version']}" if wsl.get("wslg_version") else None,
            ) if p]
            if ver_parts:
                print(f"  Versões: {' | '.join(ver_parts)}")
            distros = wsl.get("distros") or []
            if distros:
                formatted = ", ".join(
                    f"{'*' if d['default'] else ''}{d['name']} ({d['state']}, v{d['version']})" for d in distros
                )
                print(f"  Distros: {formatted}")
            cfg = wsl.get("wslconfig")
            if wsl.get("wslconfig_exists") and cfg:
                summary = ", ".join(f"{k}={v}" for k, v in cfg.items())
                print(f"  .wslconfig: {summary}")
            elif wsl.get("wslconfig_exists"):
                print("  .wslconfig: Presente")

    if data["recommendations"]:
        print("\n🎯 Recomendações de Otimização:")
        for rec in data["recommendations"]:
            print(f"  {rec}")

    print("=" * 60)


def main():
    ap = argparse.ArgumentParser(description="Docker Master - Environment & WSL Inspector")
    ap.add_argument("--json", action="store_true", help="Emite saída estruturada em JSON")
    args = ap.parse_args()

    data = detect_runtime()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print_report(data)


if __name__ == "__main__":
    main()
