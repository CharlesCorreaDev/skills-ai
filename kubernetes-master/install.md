# 🚀 Instalação — `kubernetes-master` (`v0.0.1-beta.1`)

> **Autor:** Charles Corrêa · **Plataformas:** Windows · macOS · Linux

## Instalação Rápida
```bash
npx skills@latest add CharlesCorreaDev/skills-ai --skill=kubernetes-master
```

## Instalação Manual

### 🪟 Windows (PowerShell)
```powershell
Copy-Item -Recurse -Force .\kubernetes-master "$HOME\.agents\skills\kubernetes-master"
Copy-Item -Recurse -Force .\kubernetes-master "$HOME\.gemini\config\skills\kubernetes-master"
```

### 🐧 Linux & 🍎 macOS
```bash
mkdir -p ~/.agents/skills ~/.gemini/config/skills ~/.claude/skills ~/.cursor/skills
cp -r ./kubernetes-master ~/.agents/skills/kubernetes-master
cp -r ./kubernetes-master ~/.gemini/config/skills/kubernetes-master
cp -r ./kubernetes-master ~/.claude/skills/kubernetes-master
cp -r ./kubernetes-master ~/.cursor/skills/kubernetes-master
```

## Verificação dos Scripts (Python 3.9+ Stdlib)
```bash
python scripts/k8s_doctor.py --json
python scripts/k8s_manifest_auditor.py --file templates/deployment-hardened.yaml --strict
```
