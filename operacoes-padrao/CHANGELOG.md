# Changelog - Operações Padrão 📋⚙️

## [0.1.0-beta] - 2026-12-16

### Added
- **Criação inicial da skill transversal `operacoes-padrao`**
- **Referência consolidada**: `references/sops-e-playbooks-operacionais.md`
  - SOPs Foundry VTT (criação módulo, release, deploy cloud, atualização core)
  - SOPs Gravewright VTT (deploy ECS/Django, frontend WebGPU, bridge Cross-VTT)
  - Playbooks: Incident Response (P0/P1 com 5 Whys), Release Management
  - Templates padronizados: SOP, Playbook, ADR
  - Métricas KPI operacionais (Deploy Success Rate, MTTR, Change Failure Rate, Lead Time)
- **Scripts de automação**:
  - `scripts/check_sop_compliance.py` — validação de conformidade de SOPs
  - `scripts/incident_triage.sh` — coleta de evidências para triagem de incidentes
  - `scripts/release_checklist.py` — checklist interativo pré-release
- **Templates reutilizáveis**:
  - `templates/SOP-template.md`
  - `templates/Playbook-template.md`
  - `templates/ADR-template.md`
- **Integração com ecossistema**:
  - Referências `debugger-sistematico.md` e `framework-decisao.md` do dexter-architect
  - Integração com master-of-foundryvtt, master-of-gravewright, dexter-architect
  - Disponível como biblioteca transversal para qualquer skill/projeto

---

*Formato baseado em [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) e [Semantic Versioning](https://semver.org/spec/v2.0.0.html).*