#!/usr/bin/env sh
set -eu
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
INSTALLER="$SCRIPT_DIR/scripts/install.py"

DRY_RUN=0
for arg in "$@"; do
  if [ "$arg" = "--dry-run" ]; then
    DRY_RUN=1
  fi
done

find_python() {
  for cand in python3 python; do
    if command -v "$cand" >/dev/null 2>&1; then
      if "$cand" -c "import sys; sys.exit(0 if sys.version_info[0]==3 else 1)" >/dev/null 2>&1; then
        echo "$cand"
        return 0
      fi
    fi
  done
  return 1
}

run_privileged() {
  if [ "$(id -u)" -eq 0 ]; then
    "$@"
  elif command -v sudo >/dev/null 2>&1; then
    sudo "$@"
  else
    return 1
  fi
}

install_python_os() {
  OS_NAME="$(uname -s 2>/dev/null || echo Unknown)"
  echo "Python 3 nao encontrado em $OS_NAME. Iniciando instalacao automatica..." >&2

  if [ "$OS_NAME" = "Darwin" ]; then
    if command -v brew >/dev/null 2>&1; then
      brew install python@3.12 >&2 || true
    fi
  elif [ "$OS_NAME" = "Linux" ]; then
    if command -v apt-get >/dev/null 2>&1; then
      (run_privileged apt-get update && run_privileged apt-get install -y python3 python3-pip) >&2 || true
    elif command -v dnf >/dev/null 2>&1; then
      run_privileged dnf install -y python3 python3-pip >&2 || true
    elif command -v yum >/dev/null 2>&1; then
      run_privileged yum install -y python3 python3-pip >&2 || true
    elif command -v pacman >/dev/null 2>&1; then
      run_privileged pacman -Sy --noconfirm python python-pip >&2 || true
    elif command -v zypper >/dev/null 2>&1; then
      run_privileged zypper install -y python3 python3-pip >&2 || true
    elif command -v apk >/dev/null 2>&1; then
      run_privileged apk add --no-cache python3 py3-pip >&2 || true
    fi
  fi

  if find_python >/dev/null 2>&1; then
    return 0
  fi

  # Fallback sem root via uv (macOS e Linux)
  if ! command -v uv >/dev/null 2>&1 && command -v curl >/dev/null 2>&1; then
    curl -LsSf https://astral.sh/uv/install.sh | sh >&2 || true
    export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
  fi
  if command -v uv >/dev/null 2>&1; then
    uv python install 3.12 >&2 || true
  fi
}

PY_BIN="$(find_python || true)"
if [ -z "$PY_BIN" ]; then
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] Python 3 nao encontrado; seria instalado automaticamente via brew/apt/dnf/uv."
    exit 0
  fi
  install_python_os
  PY_BIN="$(find_python || true)"
fi

if [ -n "$PY_BIN" ]; then
  exec "$PY_BIN" "$INSTALLER" "$@"
fi

if command -v uv >/dev/null 2>&1; then
  exec uv run --python 3.12 "$INSTALLER" "$@"
fi

echo "Erro: Nao foi possivel localizar ou instalar Python 3.9+ automaticamente." >&2
exit 1
