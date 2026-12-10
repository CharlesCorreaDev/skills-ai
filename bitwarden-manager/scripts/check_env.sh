#!/usr/bin/env bash
set -euo pipefail

if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  echo "Uso: bash scripts/check_env.sh"
  echo "Verifica Node.js, npm e os CLIs oficiais do Bitwarden (bw e bws)."
  exit 0
fi

echo "== Bitwarden Manager: Verificacao de Ambiente (Linux/macOS) =="
for t in node npm bw bws; do
  if command -v "$t" >/dev/null 2>&1; then
    ver="$("$t" --version 2>/dev/null | head -n 1 || true)"
    printf "OK   %-6s -> %s (%s)\n" "$t" "$(command -v "$t")" "$ver"
  else
    req="OPCIONAL"
    [[ "$t" == "node" || "$t" == "npm" ]] && req="OBRIGATORIO"
    printf "MISS %-6s -> nao encontrado (%s)\n" "$t" "$req"
  fi
done

echo ""
echo "== Variaveis de Sessao (apenas presenca, sem exibir valores) =="
for v in BW_SESSION BWS_ACCESS_TOKEN BW_CLIENTID BW_CLIENTSECRET BITWARDEN_ALLOW_WRITE; do
  if [[ -n "${!v:-}" ]]; then
    printf "  %-22s : DEFINIDA (oculta)\n" "$v"
  else
    printf "  %-22s : nao definida\n" "$v"
  fi
done
