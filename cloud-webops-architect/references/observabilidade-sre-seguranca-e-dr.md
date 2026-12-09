# 📊 Observabilidade SRE, Hardening & Disaster Recovery

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Os 3 Pilares de Observabilidade + Alertas Acionáveis

- **Métricas:** Prometheus + Node Exporter + cAdvisor + Grafana (ou Netdata para diagnóstico instantâneo de CPU/RAM/I/O).
- **Logs Centralizados:** Grafana Loki / Vector / Cloud Logging em formato JSON estruturado com `request_id` e `trace_id`.
- **Traces & Uptime:** OpenTelemetry + checagem externa sintética (`/healthz`, TLS expiry, latência P95/P99).
- **Regra de Alertas:** Alerte em **sintomas para o usuário** (taxa de erro 5xx > 1%, latência P95 alta, disco > 85%, certificado TLS < 21 dias) — nunca spam de CPU momentânea.

## 2. Checklist Rápido de Hardening de Servidor

- [ ] SSH apenas com chave **Ed25519**, `PermitRootLogin no`, `PasswordAuthentication no`.
- [ ] **Fail2Ban** ou **CrowdSec** ativo protegendo SSH e endpoints sensíveis.
- [ ] Atualizações automáticas de segurança (`unattended-upgrades` / `dnf-automatic`).
- [ ] Portas de banco e cache (`5432`, `3306`, `3050`, `6379`, `27017`) escutando apenas em `127.0.0.1` ou IP privado da VPN/VPC.

## 3. Disaster Recovery (RPO / RTO)

- Defina claramente **RPO** (máximo de dados que pode perder, ex.: 5 min com WAL PITR) e **RTO** (tempo máximo para voltar ao ar, ex.: 15 min).
- Mantenha backups **3-2-1** com cópia imutável *off-site* em Object Storage e **execute um simulado de restauração completo** periodicamente.
