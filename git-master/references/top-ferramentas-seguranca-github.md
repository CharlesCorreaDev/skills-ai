# Top GitHub & Multi-Forge Security Tools / Suite DevSecOps (Camila & Thiago)
Ref: https://pt.aikido.dev/blog/top-github-security-tools

A segurança moderna em repositórios Git opera sob o princípio de **Shift-Left Security** (identificar vulnerabilidades, vazamentos e malwares antes de chegarem à branch principal ou a ambientes produtivos).

Abaixo está o compêndio das principais ferramentas e padrões de segurança de mercado integráveis via CI/CD, hooks locais e bots para GitHub, GitLab, Bitbucket, Gitea, Forgejo e Codeberg.

---

## 1. As 5 Categorias Críticas de Segurança em Repositórios

| Categoria | Finalidade | Principais Ferramentas | Como a Skill Atua |
|---|---|---|---|
| **SAST** (Static Application Security Testing) | Analisa código-fonte em busca de falhas (SQLi, XSS, RCE, IDOR) | **CodeQL**, **Semgrep**, **SonarQube / SonarCloud**, **Aikido** | `scripts/security_scan.py audit` e template `ci/security-suite.yml` |
| **SCA** (Software Composition Analysis) | Monitora CVEs em dependências de pacotes (`composer`, `npm`, `pip`) | **Dependabot**, **Snyk**, **OWASP Dependency-Check**, **Trivy** | Verificação de manifests e lockfiles desatualizados |
| **Secret Detection** (Detecção de Segredos) | Impede commits com chaves AWS, tokens GitHub, `.env`, senhas | **Gitleaks**, **TruffleHog**, **GitHub Secret Scanning** | `scripts/git_perf.py hygiene` + hook `.githooks/pre-commit` |
| **IaC Security** (Infraestrutura como Código) | Inspeciona Dockerfiles, Terraform, Kubernetes e CI YAMLs | **Checkov**, **Tfsec**, **Hadolint**, **Kics** | Checagem de permissões exageradas em workflows |
| **DAST & Antivírus / Malware** | Varredura de malwares e payloads de web shells no repositório | **ClamAV**, **Aikido**, **Git Anti-Virus Scan** | `templates/ci/antivirus-scan.yml` e `security_scan.py` |

---

## 2. Visão Aprofundada das Principais Ferramentas (Top Tools)

### 2.1 Semgrep (SAST Leve, Rápido e Aberto)
- **Por que usar:** Executa em segundos sem precisar compilar o código. Suporta dezenas de linguagens (PHP, Python, JS/TS, Java, Go, C#).
- **Integração em CI:**
  ```yaml
  - name: Semgrep SAST
    uses: semgrep/semgrep-action@v1
    with:
      config: p/default
  ```

### 2.2 Gitleaks (Detecção Rápida de Segredos)
- **Por que usar:** Desenvolvido em Go, ultra-rápido. Pode rodar tanto como hook de pre-commit quanto em GitHub Actions / GitLab CI.
- **Execução local rápida:**
  ```bash
  gitleaks detect --source . -v
  ```

### 2.3 Snyk & Dependabot (SCA / Supply Chain)
- **Por que usar:** Mapeia árvores de dependências diretas e transitivas. Dependabot já vem integrado nativamente no GitHub (basta configurar `.github/dependabot.yml`).
- **Template `.github/dependabot.yml`:**
  ```yaml
  version: 2
  updates:
    - package-ecosystem: "composer"
      directory: "/"
      schedule:
        interval: "weekly"
    - package-ecosystem: "npm"
      directory: "/"
      schedule:
        interval: "weekly"
    - package-ecosystem: "github-actions"
      directory: "/"
      schedule:
        interval: "monthly"
  ```

### 2.4 CodeQL (Análise Semântica Profunda do GitHub)
- **Por que usar:** Converte o código em um banco de dados e executa queries de fluxo de dados (dataflow analysis / taint analysis) para rastrear de onde o input do usuário entra até onde é executado em queries ou comandos de sistema.

### 2.5 Aikido Security
- **Por que usar:** Plataforma consolidada que unifica SAST, SCA, Secret Scanning, Containers e Cloud num único painel, priorizando vulnerabilidades com risco real de explorabilidade e reduzindo falsos-positivos.

---

## 3. Workflow Integrado de DevSecOps (`templates/ci/security-suite.yml`)

A skill provê um modelo pronto que reúne **Semgrep (SAST)** + **Gitleaks (Segredos)** + **Auditoria Estática**:

```yaml
name: DevSecOps Security Suite
on:
  pull_request:
    branches: [main, master, develop]
  push:
    branches: [main, master]

permissions:
  contents: read
  security-events: write

jobs:
  secret-scan:
    name: Gitleaks Secret Detection
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

  sast-scan:
    name: Semgrep SAST
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: semgrep/semgrep-action@v1
        with:
          config: p/default
```

---

## 4. O Checklist do Desenvolvedor Seguro (Shift-Left)

Antes de abrir o PR:
1. `python scripts/security_scan.py audit`: Garante ausência de web shells, backdoors e `sslVerify=false`.
2. `python scripts/git_perf.py hygiene`: Garante ausência de arquivos de credenciais (`.env`, `.pem`) no staging.
3. Não versionar chaves ou senhas mesmo temporariamente.
