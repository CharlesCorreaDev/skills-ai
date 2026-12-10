# Catálogo de Skills & Ecossistema Estudado / Studied Skills Catalog

## 1. Skills Locais (`CharlesCorreaDev/skills-ai`)
Instale/sincronize globalmente com `python scripts/dexter_sync.py install-repo --yes`:
- **Construtores & Qualidade:** `skill-builder-plus`, `mcp-builder`, `code-mode-builder`, `humanizer-plus`, `not-today-adhd`, `second-brain-plus`, `git-master`.
- **Infra, Cloud & Segurança:** `docker-master`, `kubernetes-master`, `cloud-webops-architect`, `cloudflare-expert`, `ssh-master`, `bitwarden-manager`.
- **Desenvolvimento & Dados:** `php-dev-expert`, `python-dev-expert`, `sql-expert`, `apache-superset-expert`, `bootstrap-ux-ui-plus`, `reverse-engineering-pro`.
- **Mensageria, Conteúdo & Web:** `sms-legal`, `rcs-manager`, `pagamentos-br-pro`, `web-navigator-pro`, `website-for-markdown`, `website-for-skill`, `docs-for-markdown`, `docs-for-skill`, `video-to-md`, `image-to-prompt`, `book-formatter`, `escritor-pro`, `master-of-foundryvtt`, `master-of-gravewright`.

## 2. Skills Companheiras & Repositórios Estudados por Domínio
| Domínio / Domain | Skills & Repositórios / Skills & Repositories | Subagente Dexter |
|---|---|---|
| **Orquestração & Specs** | `obra/superpowers`, `bmad-code-org/BMAD-METHOD`, `bmad-loop`, `affaan-m/ecc`, `addyosmani/agent-skills`, `spec-driven-development`, `grill-me`, `handoff`, `OthmanAdi/planning-with-files`, `rohitg00/pro-workflow`, `wshobson/agents`, `VoltAgent/awesome-agent-skills`, `NousResearch/hermes-agent`, `dagoSte/squadra`, `VigIA-Orchestrator`, `SkillForge` | `01-arquiteto-sdd.md` |
| **Tokens & Memória** | `headroom`, `rtk`, `caveman`, `ponytail`, `sleepytoken`, `thedotmack/claude-mem`, `NevaMind-AI/memU`, `google/elephant-goldfish-model`, `BayramAnnakov/claude-reflect`, `alexgreensh/attention-span` | `07-memoria-e-higiene.md` |
| **Grafo & Docs Vivas** | `Graphify-Labs/graphify`, `Egonex-AI/Understand-Anything`, `upstash/context7`, `Panniantong/agent-reach`, `tt-a1i/archify`, `SeeCode`, `obsidian-skills`, `siyuan-note/siyuan` | `01` / `06` |
| **Segurança & AppSec** | `cloudflare/security-audit-skill`, `openai/codex-security`, `OWASP/wstg`, `OWASP/mastg`, `promptfoo`, `google/secure-aggregation`, `google/mantis`, `ComplianceAsCode/content`, `elementalsouls/Claude-BugHunter`, `Claude-Guardian`, `SnailSploit/Claude-Red`, `usestrix/strix`, `KeygraphHQ/shannon`, `vxcontrol/pentagi`, `0xsyr0/Awesome-Cybersecurity-Handbooks`, `jakob-pennington/awesome-devsecops` | `02-secops-auditor.md` |
| **UX/UI & Design** | `impeccable`, `nextlevelbuilder/ui-ux-pro-max-skill`, `leonxlnx/taste-skill`, `unslop-ui`, `unslop-anything`, `superdesign-skill`, `design-dna`, `thedaviddias/Front-End-Checklist`, `diagram-design`, `remotion`/`motion-skills` | `03-ux-ui-design.md` |
| **TDD, Review & Rigor** | `tdd`, `aihero-dev/skills-code-review`, `andrej-karpathy-skills`, `godmode`, `NVIDIA/auto-ontology`, `NVIDIA/SkillSpector`, `coldteadotai/pr-lens` | `04-engenharia-tdd-review.md` |
| **Cloud, IaC & DevOps** | `antonbabenko/terraform-skill`, `aws-samples/well-architected-iac-analyzer`, `vog01r/terraform-observability-gcp-iac`, `itsmostafa/aws-agent-skills`, `icm-architect`, `AbdulAHAD968/IAC-Using-Docker-and-Python` | `05-infra-iac-cloud.md` |
| **Produto, SEO & Dados** | `deanpeters/Product-Manager-Skills`, `phuryn/product-engineering`, `coreyhaines31/marketingskills`, `seo-audit-skill`, `K-Dense-AI/scientific-agent-skills`, `mvanhorn/last30days-skill`, `career-ops-hq/career-ops` | `06-pesquisa-produto-growth.md` |

## 3. Instalação Automática de Skills Companheiras (`npx skills`)
Consulte o catálogo e instale somente o necessário (em lotes `<= max_workers`):
```bash
python scripts/dexter_sync.py install-companions --dry-run
python scripts/dexter_sync.py install-companions --yes
```
