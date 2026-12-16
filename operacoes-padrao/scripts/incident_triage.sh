#!/bin/bash
# =============================================================================
# Incident Triage Script — Coleta evidências para diagnóstico rápido
# Uso: bash incident_triage.sh [--output-dir DIR] [--since MINUTES]
# =============================================================================

set -euo pipefail

# Configurações
OUTPUT_DIR="${OUTPUT_DIR:-./incident-$(date +%Y%m%d-%H%M%S)}"
SINCE_MINUTES="${SINCE_MINUTES:-60}"
VERBOSE="${VERBOSE:-false}"

# Parse args
while [[ $# -gt 0 ]]; do
    case $1 in
        --output-dir) OUTPUT_DIR="$2"; shift 2 ;;
        --since) SINCE_MINUTES="$2"; shift 2 ;;
        --verbose) VERBOSE=true; shift ;;
        *) echo "Uso: $0 [--output-dir DIR] [--since MINUTES] [--verbose]"; exit 1 ;;
    esac
done

# Criar diretório de saída
mkdir -p "$OUTPUT_DIR"
EVIDENCE_FILE="$OUTPUT_DIR/evidence-$(date +%Y%m%d-%H%M%S).md"

log() {
    echo "[$(date '+%H:%M:%S')] $*" | tee -a "$EVIDENCE_FILE"
}

header() {
    echo -e "\n## $1\n" | tee -a "$EVIDENCE_FILE"
}

cmd() {
    local cmd="$1"
    local desc="$2"
    log "**$desc**"
    log '\n```bash'
    log "$ $cmd"
    if eval "$cmd" 2>&1 | tee -a "$EVIDENCE_FILE"; then
        log '```'
        log "✅ $desc — OK"
    else
        log '```'
        log "❌ $desc — FALHOU (exit code: ${PIPESTATUS[0]})"
    fi
}

# Iniciar coleta
log "# Evidências de Incidente — $(date)"
log "**Diretório:** $OUTPUT_DIR"
log "**Desde:** ${SINCE_MINUTES} minutos atrás"
log "**Host:** $(hostname)"
log "**User:** $(whoami)"
log ""

# 1. Informações do Sistema
header "1. Informações do Sistema"
cmd "uname -a" "Kernel/OS Info"
cmd "uptime" "Uptime e Load Average"
cmd "free -h" "Memória"
cmd "df -h /" "Disco Raiz"
cmd "docker --version 2>/dev/null || echo 'Docker não instalado'" "Docker Version"
cmd "kubectl version --client 2>/dev/null || echo 'kubectl não instalado'" "Kubectl Version"

# 2. Processos e Recursos
header "2. Processos e Recursos"
cmd "ps aux --sort=-%cpu | head -20" "Top 20 Processos por CPU"
cmd "ps aux --sort=-%mem | head -20" "Top 20 Processos por Memória"
cmd "netstat -tulpn 2>/dev/null | head -30 || ss -tulpn | head -30" "Portas em Escuta"

# 3. Logs Recentes (systemd/journalctl)
header "3. Logs Recentes do Sistema (últimos ${SINCE_MINUTES} min)"
cmd "journalctl --since=\"${SINCE_MINUTES} minutes ago\" --no-pager -p err..crit | tail -100" "Erros Críticos (systemd)"
cmd "journalctl --since=\"${SINCE_MINUTES} minutes ago\" --no-pager -p warning | tail -50" "Warnings (systemd)"

# 4. Docker/Container Logs (se aplicável)
if command -v docker &> /dev/null; then
    header "4. Docker/Container Logs"
    CONTAINERS=$(docker ps --format "{{.Names}}" 2>/dev/null | head -10)
    if [[ -n "$CONTAINERS" ]]; then
        for c in $CONTAINERS; do
            cmd "docker logs --since=${SINCE_MINUTES}m --tail=50 $c 2>&1" "Logs do container: $c"
        done
    else
        log "Nenhum container rodando."
    fi
fi

# 5. Kubernetes (se aplicável)
if command -v kubectl &> /dev/null && kubectl cluster-info &>/dev/null; then
    header "5. Kubernetes Events & Pods"
    cmd "kubectl get events --sort-by='.lastTimestamp' | tail -30" "Eventos Recentes"
    cmd "kubectl get pods -A --field-selector=status.phase!=Running | head -20" "Pods Não-Running"
    cmd "kubectl top pods -A 2>/dev/null | head -20 || echo 'metrics-server não disponível'" "Top Pods por Recursos"
fi

# 6. Git/Code Changes Recentes
header "6. Mudanças Recentes no Código (Git)"
if [[ -d .git ]]; then
    cmd "git log --oneline --since=\"${SINCE_MINUTES} minutes ago\" --all | head -20" "Commits Recentes"
    cmd "git diff --name-only HEAD~10..HEAD 2>/dev/null | head -30" "Arquivos Alterados (últimos 10 commits)"
    cmd "git status --short" "Status Working Tree"
else
    log "Não é um repositório Git."
fi

# 7. Aplicação/Service Logs (customizável)
header "7. Logs da Aplicação (personalize conforme seu stack)"
# Exemplo para Node.js/PM2:
if command -v pm2 &> /dev/null; then
    cmd "pm2 logs --lines=50 --nostream 2>/dev/null" "PM2 Logs"
fi
# Exemplo para systemd service:
SERVICE_NAME="${SERVICE_NAME:-}"
if [[ -n "$SERVICE_NAME" ]]; then
    cmd "journalctl -u $SERVICE_NAME --since=\"${SINCE_MINUTES} minutes ago\" --no-pager | tail -100" "Logs do service: $SERVICE_NAME"
fi
# Adicione aqui seus logs customizados:
# cmd "tail -100 /var/log/minha-app.log" "Logs da Minha App"

# 8. Rede/Conectividade
header "8. Conectividade Básica"
cmd "ping -c 3 8.8.8.8 2>&1 | tail -5" "Ping 8.8.8.8"
cmd "curl -s -o /dev/null -w '%{http_code} %{time_total}s' https://google.com 2>&1" "HTTP Google"
# Adicione health checks dos seus serviços:
# cmd "curl -s -o /dev/null -w '%{http_code}' http://localhost:3000/health" "Health Check Local"

# 9. Disk I/O e Performance
header "9. I/O e Performance de Disco"
cmd "iostat -xz 1 2 2>/dev/null | tail -20 || echo 'iostat não disponível'" "IOSTAT"
cmd "dmesg -T | tail -20" "Kernel Messages Recentes"

# Finalização
header "Resumo"
log "**Coleta finalizada:** $(date)"
log "**Arquivo de evidências:** $EVIDENCE_FILE"
log ""
log "## Próximos Passos (Debugger Sistemático - 5 Whys)"
log "1. Analise as evidências acima"
log "2. Execute: \`python scripts/debugger_5whys.py --evidence $EVIDENCE_FILE\`"
log "3. Documente hipótese raiz no incidente"
log ""
log "## Referência: debugger-sistematico.md (5 Whys + Fishbone + Hypothesis-Driven)"

log "✅ Coleta de evidências concluída: $EVIDENCE_FILE"