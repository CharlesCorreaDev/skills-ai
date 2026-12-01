#!/usr/bin/env python3
"""Auditor de segurança, malware, web-shells e configurações de risco em repositórios Git.

Uso:
  python security_scan.py audit              # Varre o repositório em busca de ameaças e misconfigs
  python security_scan.py fix-ssl            # Corrige SSL para schannel (evita conflito com Avast/MITM)
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import git, repo_root

# Padrões comumente associados a Web Shells, droppers ou scripts maliciosos de C2
SUSPICIOUS_PATTERNS = [
    (r"eval\s*\(\s*base64_decode\s*\(", "PHP base64 eval (potencial web-shell)"),
    (r"passthru\s*\(\s*\$_(GET|POST|REQUEST)", "PHP passthru com entrada direta não sanitizada"),
    (r"system\s*\(\s*\$_(GET|POST|REQUEST)", "PHP system com entrada direta não sanitizada"),
    (r"shell_exec\s*\(\s*\$_(GET|POST|REQUEST)", "PHP shell_exec com entrada direta"),
    (r"(?i)powershell(\.exe)?\s+(-enc|-encodedcommand)\s+[A-Za-z0-9+/=]{20,}", "PowerShell encoded payload"),
    (r"(?i)IEX\s*\(\s*New-Object\s+Net\.WebClient\s*\)\.DownloadString", "PowerShell web dropper"),
    (r"(?i)curl\s+-[sS]*L?\s+https?://\S+\s*\|\s*(ba)?sh", "Piped curl-to-bash direto"),
]

SUSPICIOUS_EXTENSIONS = {
    ".exe", ".scr", ".pif", ".dll", ".vbs", ".hta", ".cpl", ".msi", ".jar"
}


def cmd_audit(_):
    root = repo_root()
    print(f"[git-master] Iniciando auditoria de segurança e antivírus em {root}...")
    issues = 0

    # 1. Checagem de configurações perigosas do Git
    ssl_verify = git("config", "--get", "http.sslVerify", check=False)
    if ssl_verify.lower() == "false":
        print("  ✗ PERIGO CRÍTICO: http.sslVerify = false detectado! O Git está aceitando conexões HTTPS sem validação de certificado (vulnerável a MITM).")
        print("    Execute: python scripts/security_scan.py fix-ssl")
        issues += 1
    else:
        print("  ✓ Configuração SSL do Git segura (http.sslVerify != false).")

    # 2. Varredura de extensões binárias perigosas não declaradas no LFS
    ls = git("ls-files", check=False).splitlines()
    found_binaries = []
    for f in ls:
        ext = Path(f).suffix.lower()
        if ext in SUSPICIOUS_EXTENSIONS:
            found_binaries.append(f)

    if found_binaries:
        print(f"  ⚠ Alerta: {len(found_binaries)} arquivo(s) com extensão executável rastreado(s):")
        for b in found_binaries[:5]:
            print(f"    - {b}")
        issues += 1
    else:
        print("  ✓ Nenhum binário ou executável suspeito rastreado.")

    # 3. Varredura estática de payloads de malware / web shells
    found_payloads = []
    text_extensions = {".php", ".js", ".py", ".sh", ".ps1", ".bat", ".cmd", ".html", ".txt"}
    
    for f in ls:
        fp = root / f
        if fp.is_file() and fp.suffix.lower() in text_extensions:
            try:
                content = fp.read_text(encoding="utf-8", errors="ignore")
                for pat, desc in SUSPICIOUS_PATTERNS:
                    if re.search(pat, content):
                        found_payloads.append((f, desc))
                        break
            except OSError:
                pass

    if found_payloads:
        print(f"  ✗ AMEAÇA DETECTADA: {len(found_payloads)} arquivo(s) com assinaturas de web shell / dropper:")
        for path, desc in found_payloads:
            print(f"    - {path}: {desc}")
        issues += 1
    else:
        print("  ✓ Nenhuma assinatura de web shell ou dropper identificada.")

    if issues == 0:
        print("\n✓ Auditoria de segurança concluída sem ameaças detectadas!")
        return 0
    else:
        print(f"\n⚠ Foram identificados {issues} item(ns) de atenção de segurança. Consulte 'references/seguranca-antivirus-git.md'.")
        return 1


def cmd_fix_ssl(_):
    root = repo_root()
    # Remove sslVerify=false se existir e ativa schannel no Windows
    git("config", "--unset", "http.sslVerify", check=False)
    import platform
    if platform.system() == "Windows":
        git("config", "--global", "http.sslBackend", "schannel")
        print("✓ Configurado http.sslBackend = schannel (utiliza o repositório de certificados nativo do Windows).")
        print("✓ Isso resolve conflitos de inspeção HTTPS de antivírus (Avast, AVG, etc.) sem desabilitar o SSL.")
    else:
        print("✓ http.sslVerify seguro restaurado.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    sp.add_parser("audit").set_defaults(f=cmd_audit)
    sp.add_parser("fix-ssl").set_defaults(f=cmd_fix_ssl)

    args = ap.parse_args()
    return args.f(args)


if __name__ == "__main__":
    sys.exit(main())
