#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  echo "Uso: bash scripts/check_env.sh"
  exit 0
fi
echo "== SSH Master: Verificacao de Ambiente (Linux/macOS) =="
for t in ssh scp sftp ssh-keygen ssh-agent ssh-keyscan cloudflared node npm; do
  if command -v "$t" >/dev/null 2>&1; then
    printf "OK   %-12s -> %s\n" "$t" "$(command -v "$t")"
  else
    printf "MISS %-12s -> nao encontrado\n" "$t"
  fi
done
