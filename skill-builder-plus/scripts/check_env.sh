#!/usr/bin/env bash
# Verifica dependências da skill-builder-plus (somente leitura; NÃO instala nada).
# Uso: bash scripts/check_env.sh [php node ...]   (ferramentas extras exigidas pela skill a criar)
PROJECT_DIR="$(pwd)"
OS="$(uname -s)"
case "$OS" in Darwin) PM="mac";; *) PM="apt";; esac

# nome|comandos|flag versão|fase|obrigatório|mac|apt
TOOLS="python|python3 python|--version|scripts de scaffold/validação/manutenção|1|brew install python|sudo apt install -y python3
git|git|--version|atualização da skill e clone de repositórios|0|brew install git|sudo apt install -y git
gh|gh|--version|abrir issues de melhoria (depois: gh auth login)|0|brew install gh|sudo apt install -y gh
node|node|--version|skills com scripts Node/MCP, Playwright|0|brew install node|sudo apt install -y nodejs npm
php|php|--version|skills para projetos PHP|0|brew install php|sudo apt install -y php-cli
uv|uv|--version|plano B para rodar Python sem instalação global|0|brew install uv|curl -LsSf https://astral.sh/uv/install.sh | sh
docker|docker|--version|skills com sandbox/containers|0|brew install --cask docker|sudo apt install -y docker.io
java|java|-version|skills para projetos Java|0|brew install openjdk|sudo apt install -y default-jre
go|go|version|skills para projetos Go|0|brew install go|sudo apt install -y golang
rust|cargo|--version|skills para projetos Rust|0|brew install rustup|sudo apt install -y cargo"

WANT="python git gh $*"
# Modo skill gerada: requirements.txt ao lado do script define o que verificar (tool:php | skill:nome)
REQ="$(dirname "$0")/requirements.txt"
SKILL_PAIRS=("grill-me:Entrevistador" "website-for-markdown:Pesquisador (sites)" "docs-for-markdown:Pesquisador (documentos)" "code-mode-builder:Arquiteto (APIs/ferramentas)" "mcp-builder:Arquiteto (servidor MCP)" "not-today-adhd:Redator (texto acessível)" "humanizer-plus:Redator (revisão de texto)" "docker-master:Arquiteto/Redator (containers/Docker)")
if [ -f "$REQ" ]; then
  WANT="$(grep -E "^tool:" "$REQ" | sed "s/^tool://" | tr -d "\r" | tr "\n" " ")"
  SKILL_PAIRS=(); while IFS= read -r l; do SKILL_PAIRS+=("${l#skill:}:dependência desta skill"); done < <(grep -E "^skill:" "$REQ" | tr -d "\r")
fi
echo "== Ferramentas ($OS)"
MISSING=""
for k in $WANT; do
  line="$(echo "$TOOLS" | grep "^$k|")"
  [ -z "$line" ] && { echo "?  $k (desconhecida: instale conforme a necessidade)"; continue; }
  IFS='|' read -r name cmds flag fase req mac apt <<< "$line"
  found=""
  for c in $cmds; do command -v "$c" >/dev/null 2>&1 && { found="$c"; break; }; done
  if [ -n "$found" ]; then echo "OK  $k  ($($found $flag 2>&1 | head -n1))"
  else
    [ "$req" = "1" ] && echo "FALTA (obrigatório)  $k  -> usado em: $fase" || echo "falta (opcional)  $k  -> usado em: $fase"
    MISSING="$MISSING $k"
  fi
done

echo; echo "== Skills auxiliares"
ROOTS=".agents/skills .claude/skills .codex/skills .cursor/skills .gemini/skills . $HOME/.gemini/config/skills $HOME/.agents/skills $HOME/.claude/skills $HOME/.codex/skills $HOME/.cursor/skills $HOME/.gemini/skills"
MISS_SK=""
for pair in "${SKILL_PAIRS[@]}"; do
  s="${pair%%:*}"; role="${pair#*:}"; hit=""
  for r in $ROOTS; do [ -f "$r/$s/SKILL.md" ] && { hit=1; break; }; done
  [ -n "$hit" ] && echo "OK  $s" || { echo "falta  $s  -> $role"; MISS_SK="$MISS_SK $s"; }
done

echo; echo "== Como instalar (rode só com autorização do usuário)"
for k in $MISSING; do
  line="$(echo "$TOOLS" | grep "^$k|")"; IFS='|' read -r name cmds flag fase req mac apt <<< "$line"
  [ "$PM" = "mac" ] && echo "[$k] $mac" || echo "[$k] $apt"
done
[ -n "$MISS_SK" ] && echo "[skills] copie cada skill faltante para ./.agents/skills/ ou a pasta global do agente. Sem ela, o agente executa o papel manualmente."
[ -z "$MISSING$MISS_SK" ] && echo "Tudo pronto."
case "$MISSING" in *python*) exit 1;; esac
exit 0
