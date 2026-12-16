# SOPs & Playbooks Operacionais — Padrão Unificado

> **Objetivo:** Padronizar processos operacionais, reduzir variabilidade, permitir automação e garantir execução consistente em Foundry VTT, Gravewright VTT e skills relacionadas.

---

## 🎯 Princípios Fundamentais

| Princípio | Descrição |
|---|---|
| **Single Source of Truth** | Um SOP por processo; versão única em `references/sops/` |
| **Automação First** | Se executa > 2x/mês → script/automação obrigatória |
| **Idempotência** | Re-executar não causa efeitos colaterais |
| **Observabilidade** | Logs estruturados, métricas, alertas em cada passo |
| **Rollback Garantido** | Todo SOP tem plano de reversão testado |
| **Versionamento** | SemVer 2.0.0; changelog por SOP |

---

## 📋 Template Padrão de SOP

```markdown
# SOP-XXX: [Nome do Processo]

## Metadados
- **ID:** SOP-XXX
- **Versão:** 1.0.0
- **Owner:** @username / Subagente responsável
- **Frequência:** Sob demanda / Diária / Semanal / Mensal / Release
- **Tempo estimado:** XX min
- **Última revisão:** YYYY-MM-DD
- **Próxima revisão:** YYYY-MM-DD

## Objetivo
[O que este processo entrega? Qual problema resolve?]

## Escopo
- **Aplica-se a:** [Foundry VTT / Gravewright / Ambos / Skills específicas]
- **Não se aplica a:** [Exceções]

## Pré-requisitos
- [ ] Acesso/permissões necessárias
- [ ] Ferramentas instaladas (versões)
- [ ] Variáveis de ambiente configuradas
- [ ] Backup/rollback point criado

## Passos do Processo

### 1. Preparação
```bash
# Comandos de preparação
# Validações de pré-condição
```

### 2. Execução
```bash
# Passo a passo numerado
# Cada passo com validação de sucesso
```

### 3. Validação Pós-Execução
- [ ] Checklist de sucesso
- [ ] Métricas esperadas atingidas
- [ ] Logs/artefatos gerados

### 4. Pós-Processamento
- [ ] Limpeza de temporários
- [ ] Notificações enviadas
- [ ] Documentação atualizada

## Rollback Plan
```bash
# Passos para reverter se falhar
# Tempo estimado de rollback: XX min
```

## Métricas de Sucesso
- [ ] Taxa de sucesso: > 99%
- [ ] Tempo médio: < XX min
- [ ] Zero intervenção manual não planejada

## Riscos & Mitigações
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| [Risco 1] | Alta/Média/Baixa | Alto/Médio/Baixo | [Ação preventiva] |

## Referências
- [Documentação oficial]
- [Runbooks relacionados]
- [ADRs relacionados]

## Changelog
| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0 | YYYY-MM-DD | @user | Criação inicial |
```

---

## 🎮 SOPs Específicos — Foundry VTT

### SOP-FV-001: Criação de Módulo/Sistema (FNF)
**Frequência:** Por demanda | **Tempo:** 15-30 min
**Owner:** Subagente 3 (Scaffolder FNF)

```bash
# 1. Verificar versão Foundry alvo
python scripts/check_releases.py --installed <versao>

# 2. Gerar scaffolding FNF
npm create foundry@latest meu-modulo -- --template=module
cd meu-modulo
npm install

# 3. Configurar TypeDataModel + ApplicationV2
# Editar src/module.ts, template.json

# 4. Validar build
npm run build
npm run lint
npm test

# 5. Commit + tag SemVer
git add .
git commit -m "feat: add meu-modulo v0.1.0"
git tag -a v0.1.0 -m "Initial release"
```

**Validação:** `npm run build` sem erros + testes passam

---

### SOP-FV-002: Release de Módulo/Sistema
**Frequência:** Por release | **Tempo:** 10-20 min
**Owner:** Subagente 11 (Version Gatekeeper)

```bash
# 1. Verificar changelog atualizado
cat CHANGELOG.md

# 2. Bump version (patch/minor/major)
npm version patch --no-git-tag-version
# ou minor/major

# 3. Build final
npm run build

# 4. Testes completos
npm test

# 5. Tag + push
git add .
git commit -m "chore: release v1.2.3"
git tag -a v1.2.3 -m "Release v1.2.3"
git push origin main --tags

# 5. Publicar no Foundry Package Registry
npm publish --access public
```

**Validação:** Pacote publicado em `https://foundryvtt.com/packages/`

---

### SOP-FV-003: Deploy de Módulo em Servidor Foundry (Cloud)
**Frequência:** Por deploy | **Tempo:** 10-15 min
**Owner:** Subagente 12 (Cloud DevOps)

```bash
# 1. Conectar via SSH/Tunnel
ssh user@server

# 2. Backup do módulo atual
cp -r /foundry/data/modules/meu-modulo /backups/meu-modulo-$(date +%F)

# 2. Baixar nova versão
cd /foundry/data/modules
rm -rf meu-modulo
wget https://github.com/user/meu-modulo/releases/download/v1.2.3/module.zip
unzip module.zip -d meu-modulo

# 3. Reiniciar Foundry (se necessário)
systemctl restart foundry

# 4. Validar health check
curl -f http://localhost:30000/api/modules/meu-modulo
```

**Rollback:**
```bash
systemctl stop foundry
rm -rf /foundry/data/modules/meu-modulo
cp -r /backups/meu-modulo-<data> /foundry/data/modules/meu-modulo
systemctl start foundry
```

---

### SOP-FV-004: Atualização de Versão do Foundry Core
**Frequência:** Semanal (check) / Mensal (aplicação)
**Owner:** Subagente 1 (Showrunner) + Subagente 11 (Version Gatekeeper)

```bash
# 1. Check releases
python scripts/check_releases.py --installed <versao_atual>

# 2. Se nova versão:
#   a. Ler release notes
#   b. Verificar breaking changes na API
#   c. Testar em staging
#   d. Agendar janela de manutenção
#   e. Aplicar em produção
#   f. Validar módulos compatíveis
#   e. Rollback se necessário
```

---

## 🎲 SOPs Específicos — Gravewright VTT

### SOP-GW-001: Deploy de Sistema/Regra (ECS + Django)
**Frequência:** Por release | **Tempo:** 20-30 min
**Owner:** Subagente 5 (ECS Backend) + Subagente 12 (Cloud DevOps)

```bash
# 1. Build da imagem Docker
docker build -t gravewright-system:v1.2.0 .

# 2. Push para registry
docker tag gravewright-system:v1.2.0 registry.example.com/gravewright:v1.2.0
docker push registry.example.com/gravewright:v1.2.0

# 3. Deploy via docker-compose / k8s
docker-compose pull
docker-compose up -d --no-deps --force-recreate backend

# 4. Migrations Django
docker-compose exec backend python manage.py migrate

# 5. Health check
curl -f https://api.gravewright.com/health
```

---

### SOP-GW-002: Deploy Frontend (Canvas WebGPU + React)
**Owner:** Subagente 6 (Frontend) + Subagente 12 (Cloud)

```bash
# 1. Build production
npm run build

# 2. Upload para CDN / S3 / Cloudflare R2
aws s3 sync dist/ s3://gravewright-assets/v1.2.0/ --cache-control max-age=31536000

# 3. Invalidate Cloudflare cache
curl -X POST "https://api.cloudflare.com/client/v4/zones/:zone_id/purge_cache" \
  -H "Authorization: Bearer $CF_TOKEN" \
  -d '{"files":["https://assets.gravewright.com/*"]}'

# 3. Verificar
curl -f https://gravewright.com/app.js
```

---

### SOP-GW-003: Bridge Cross-VTT (Foundry → Gravewright)
**Frequência:** Por demanda de migração
**Owner:** Subagente 9 (Cross-VTT Bridge)

```bash
# 1. Exportar dados Foundry
python scripts/export_foundry_world.py --world "Minha Campanha" --output export.json

# 2. Validar schema
python scripts/validate_gw_schema.py export.json

# 3. Importar no Gravewright
python scripts/import_gw_world.py --input export.json --target-system swade

# 4. Validação paridade
python scripts/validate_parity.py --source foundry --target gravewright
```

---

## 🔄 Playbooks Operacionais

### Playbook: Incident Response (P0/P1)

```markdown
# Playbook-INC-001: Resposta a Incidente Crítico

## Trigger
- Alert P0: API down, data loss, security breach
- Alert P1: Performance degradada > 50%, feature crítica quebrada

## Fluxo (máx 15 min para primeira resposta)

### 1. Detecção & Triagem (0-5 min)
- [ ] Alert recebido → Acknowledged no PagerDuty/Slack
- [ ] Verificar dashboard: https://grafana.example.com/d/incident
- [ ] Classificar: P0 (total down) / P1 (degradado) / P2 (parcial)
- [ ] Notificar on-call + stakeholders (#incidents channel)

### 2. Diagnóstico (5-15 min)
- [ ] Executar `scripts/incident_triage.sh` (coleta logs, métricas, traces)
- [ ] Verificar: logs recentes, deployments recentes, mudanças de config
- [ ] Hipóteses top 3 (usar debugger-sistematico.md)

### 3. Mitigação (15-60 min)
- [ ] Aplicar workaround (feature flag off, rollback, scale up)
- [ ] Documentar ações em `incident-YYYYMMDD-HHMM.md`
- [ ] Comunicar status a cada 15 min

### 4. Resolução & Post-Mortem
- [ ] Root cause identificado (5 Whys)
- [ ] Fix definitivo + deploy
- [ ] Blameless post-mortem em 48h
- [ ] Action items → tickets no GitHub
```

---

### Playbook: Release Management

```markdown
# Playbook-REL-001: Release Management (Foundry + Gravewright)

## Fase 1: Preparação (T-7 dias)
- [ ] Changelog consolidado (todas as PRs merged)
- [ ] Version bump planejado (semver)
- [ ] Release notes draft
- [ ] Stakeholders notificados

## Fase 2: Staging (T-2 dias)
- [ ] Deploy em staging
- [ ] Testes E2E completos
- [ ] Performance benchmark
- [ ] Security scan (SAST/DAST)

## Fase 3: Release Candidate (T-1 dia)
- [ ] Tag RC criada
- [ ] Deploy em canary (5% tráfego)
- [ ] Monitoramento 4h sem erros

## Fase 4: Produção (Dia D)
- [ ] Tag final
- [ ] Deploy produção
- [ ] Smoke tests críticos
- [ ] Comunicação release notes

## Fase 5: Pós-Release (D+1 a D+7)
- [ ] Monitoramento intensificado
- [ ] Rollback se taxa erro > 1%
- [ ] Post-mortem se incidentes
- [ ] Changelog final publicado
```

---

## 📊 Métricas Operacionais (KPIs)

| KPI | Target | Frequência | Owner |
|---|---|---|---|
| **Deploy Success Rate** | > 99% | Semanal | Subagente 12 |
| **Mean Time to Recovery (MTTR)** | < 30 min | Mensal | Subagente 12 |
| **Change Failure Rate** | < 5% | Mensal | Subagente 10 (QA) |
| **Lead Time for Changes** | < 1 dia | Semanal | Subagente 11 |
| **SOP Compliance** | 100% | Por execução | Owner do SOP |
| **Rollback Rate** | < 2% | Mensal | Subagente 12 |

---

## 🔗 Integração com dexter-architect

| Componente | Referência |
|---|---|
| Debugger Sistemático | `dexter-architect/references/debugger-sistematico.md` |
| Framework Decisão | `dexter-architect/references/framework-decisao.md` |
| Priorização de tarefas operacionais | Eisenhower / ICE no `framework-decisao.md` |
| Incident Response | Playbook-INC-001 usa `debugger-sistematico.md` (5 Whys) |

---

## 📂 Estrutura de Arquivos Sugerida

```
references/
├── sops-e-playbooks-operacionais.md     # Este arquivo
├── sops/
│   ├── SOP-FV-001-criacao-modulo.md
│   ├── SOP-FV-002-release-modulo.md
│   ├── SOP-FV-003-deploy-cloud.md
│   ├── SOP-FV-004-atualizacao-core.md
│   ├── SOP-GW-001-deploy-sistema.md
│   ├── SOP-GW-002-deploy-frontend.md
│   └── SOP-GW-003-bridge-cross-vtt.md
├── playbooks/
│   ├── Playbook-INC-001-incident-response.md
│   └── Playbook-REL-001-release-management.md
└── templates/
    ├── SOP-template.md
    ├── Playbook-template.md
    └── ADR-template.md
```

---

## 📚 Referências Externas

- `tiagopgr/skills-ia/Operações/Criador de SOP (Procedimento Operacional Padrão).md`
- `tiagopgr/skills-ia/Operações/Criador de SOP Operacional.md`
- `tiagopgr/skills-ia/Operações/Criador de SOP para Processos Recorrentes.md`
- `tiagopgr/skills-ia/Operações/Criação de Playbooks Operacionais.md`
- `tiagopgr/skills-ia/Operações/SOP de Atendimento ao Cliente.md`
- `tiagopgr/skills-ia/Operações/SOP de Processo Financeiro.md`
- `tiagopgr/skills-ia/Operações/SOP de Rotinas da Loja Virtual.md`
- `tiagopgr/skills-ia/Operações/SOP — Procedimento Operacional Padrão.md`
- `debugger-sistematico.md` — para root cause analysis em incidents
- `framework-decisao.md` — para priorização de incidentes e mudanças