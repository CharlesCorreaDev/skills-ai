# Segurança no Git: Antivírus, Falsos-Positivos, Supply Chain & GitHub Advanced Security (Camila & Thiago)

Este guia documenta os riscos de segurança cibernética específicos do Git, a proteção contra códigos maliciosos no histórico, estratégias de auditoria e resolução de conflitos com antivírus/EDR (Windows Defender, Avast, ClamAV, KicomAV).

---

## 1. Riscos Reais e Ataques ao Ecossistema Git

1. **Uso de Repositórios Públicos como C2 (Command & Control):**
   - Cibercriminosos utilizam commits, issues e releases no GitHub para hospedar payloads, atualizar instruções de malware e burlar assinaturas do Windows Defender (utilizando domínios legítimos como `raw.githubusercontent.com`).
2. **Commit Poisoning e Trojans no Histórico:**
   - Inserção de binários compilados ofuscados, scripts em PowerShell/Bash maliciosos ou dependências com backdoor (Supply Chain Attacks).
3. **Falsos-Positivos em Ferramentas Git (Windows Defender / Avast / EDRs):**
   - Utilitários do Git for Windows (como `git.exe`, `sh.exe`, `bash.exe`, `gpg.exe`) ou comandos de terminal frequentemente são sinalizados por heurísticas de antivírus como falso-positivo.
   - O tráfego HTTPS/SSH do Git Bash pode ser interceptado por recursos "Web Shield" ou "HTTPS Scanning" (inspeção MITM de antivírus como Avast/AVG), quebrando a validação de certificados SSL (`SSL certificate problem: self signed certificate in certificate chain`).

---

## 2. GitHub Advanced Security (GHAS) & Code Scanning

Em pipelines corporativos ou projetos open source críticos, a segurança deve ser automatizada em camadas:
- **Secret Scanning & Push Protection:** Bloqueia pushes contendo chaves de API conhecidas (AWS, Azure, OpenAI, Google Cloud) antes mesmo de serem gravadas no servidor.
- **CodeQL (SAST):** Análise estática profunda para detecção de vulnerabilidades (SQLi, XSS, RCE, Path Traversal) em PRs.
- **Dependabot / Supply Chain:** Varredura contínua de CVEs em dependências (`composer.lock`, `package-lock.json`, `requirements.txt`).

---

## 3. Varredura Antivírus em CI/CD (GitHub Action / ClamAV)

Para garantir que nenhum commit ou PR introduza malwares, web shells ou binários infectados:

### Workflow de Antivírus em PRs (`templates/ci/antivirus-scan.yml`):
Utiliza engines open-source (como ClamAV / Git Anti-Virus Scan) para varrer arquivos novos ou modificados em cada Pull Request:

```yaml
name: Antivirus Security Scan
on:
  pull_request:
    branches: [main, master, develop]
  push:
    branches: [main, master]

jobs:
  av-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Antivirus Scan com ClamAV
        run: |
          sudo apt-get update && sudo apt-get install -y clamav clamav-daemon
          sudo freshclam
          # Varre arquivos modificados no PR
          git diff --name-only origin/${{ github.base_ref || 'main' }}...HEAD | xargs -r clamscan -v --infected
```

---

## 4. Diagnóstico e Resolução de Bloqueios de Antivírus / Falsos-Positivos

Se o Git for bloqueado localmente por antivírus ou EDR:

### Caso 1: Git Bash quebrado por inspeção MITM do Antivírus (Avast/AVG/Kaspersky)
- **Sintoma:** `fatal: unable to access ... SSL certificate problem: unable to get local issuer certificate`
- **Causa:** O antivírus insere seu próprio certificado raiz para inspecionar tráfego HTTPS.
- **Solução Segura:** Apontar o Git para o bundle de certificados do sistema Windows (Schannel) em vez do OpenSSL interno:
  ```bash
  git config --global http.sslBackend schannel
  ```
  *(Evite terminantemente rodar `git config --global http.sslVerify false`, pois remove toda a segurança criptográfica!)*

### Caso 2: Windows Defender ou EDR sinalizando executáveis do Git
- **Sintoma:** `git.exe: Access is denied` ou `Permission denied` intermitente ao rodar comandos.
- **Diagnóstico:** Verificar o hash SHA-256 do instalador baixado contra as assinaturas oficiais do repositório `git-for-windows`.
- **Mitigação:** Adicionar a pasta do Git (`C:\Program Files\Git`) e o processo `git.exe` à lista de exclusões confiáveis do Windows Defender se a integridade do binário estiver validada.

---

## 5. Script Local de Auditoria de Segurança: `python scripts/security_scan.py`

A skill disponibiliza um script determinístico que inspeciona o repositório em busca de ameaças:
1. **Verificação de Padrões Maliciosos / Web Shells:** Procura por funções comuns de exploração (`eval(base64_decode`, `passthru(`, `system($_GET`, `Invoke-Expression (New-Object Net.WebClient)`).
2. **Detecção de Executáveis e Binários Ocultos:** Identifica arquivos com extensão executável (`.exe`, `.dll`, `.scr`, `.bat`, `.vbs`, `.sh`) comitados sem controle.
3. **Auditoria de Configurações Inseguras do Git:** Checa se `http.sslVerify` foi desativado incorretamente.

Uso:
```bash
python scripts/security_scan.py audit
```
