#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  echo "Uso: bash scripts/check_env.sh"
  exit 0
fi
echo "== Dexter Architect: Verificacao de Ambiente (Linux/macOS) =="
for t in python3 node npm npx git gh; do
  if command -v "$t" >/dev/null 2>&1; then
    printf "OK   %-8s -> %s\n" "$t" "$(command -v "$t")"
  else
    printf "MISS %-8s -> nao encontrado\n" "$t"
  fi
done
if [[ "$(uname)" == "Darwin" ]]; then
  cpus="$(sysctl -n hw.ncpu 2>/dev/null || echo 1)"
  ram_mb="$(( $(sysctl -n hw.memsize 2>/dev/null || echo 4294967296) / 1024 / 1024 ))"
else
  cpus="$(nproc 2>/dev/null || echo 1)"
  ram_mb="$(free -m 2>/dev/null | awk '/Mem:/ {print $2}' || echo 4096)"
  [[ -z "$ram_mb" ]] && ram_mb=4096
fi
max_w="$(( cpus * 35 / 100 ))"; [[ "$max_w" -lt 1 ]] && max_w=1
max_r="$(( ram_mb * 35 / 100 ))"; [[ "$max_r" -lt 512 ]] && max_r=512
echo "Hardware Cap (35%): logical_cpus=$cpus -> max_workers=$max_w | total_ram_mb=$ram_mb -> max_ram_mb=$max_r"
