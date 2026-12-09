# 🚀 Instalação — `sql-expert` (`v0.0.1-beta.1`)

> **Autor:** Charles Corrêa · **Plataformas:** Windows · macOS · Linux

## Instalação Rápida via `skills` CLI
```bash
npx skills@latest add CharlesCorreaDev/skills-ai --skill=sql-expert
```

## Instalação Manual por Sistema Operacional

### 🪟 Windows (PowerShell)
```powershell
Copy-Item -Recurse -Force .\sql-expert "$HOME\.agents\skills\sql-expert"
Copy-Item -Recurse -Force .\sql-expert "$HOME\.gemini\config\skills\sql-expert"
```

### 🐧 Linux & 🍎 macOS
```bash
mkdir -p ~/.agents/skills ~/.gemini/config/skills ~/.claude/skills ~/.cursor/skills
cp -r ./sql-expert ~/.agents/skills/sql-expert
cp -r ./sql-expert ~/.gemini/config/skills/sql-expert
cp -r ./sql-expert ~/.claude/skills/sql-expert
cp -r ./sql-expert ~/.cursor/skills/sql-expert
```

## Verificação dos Scripts (Python 3.9+ Stdlib — Zero Dependências Externas)
```bash
python scripts/sql_linter.py --help
python scripts/sql_translator.py --help
```
