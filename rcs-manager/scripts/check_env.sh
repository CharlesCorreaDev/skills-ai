#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  echo "Uso: bash scripts/check_env.sh"
  exit 0
fi
echo "== RCS Manager: Verificacao de Ambiente (Linux/macOS) =="
for t in node npm; do
  if command -v "$t" >/dev/null 2>&1; then
    printf "OK   %-6s -> %s\n" "$t" "$(command -v "$t")"
  else
    printf "MISS %-6s -> OBRIGATORIO\n" "$t"
  fi
done
for v in RBM_AGENT_ID RBM_ACCESS_TOKEN RBM_REGION; do
  if [[ -n "${!v:-}" ]]; then printf "  %-18s : DEFINIDA (oculta)\n" "$v"; else printf "  %-18s : nao definida\n" "$v"; fi
done
