# Checklist de encerramento de spec antes do merge (Thiago)

## 1. Código e Whitelist
- [ ] `python scripts/check_whitelist.py --base origin/main` → OK
- [ ] Sem resíduos (`.rej`, `.orig`, logs, debug) nem mudanças em manifestos não previstos
- [ ] Contratos (rotas, assinaturas, payloads, segurança) preservados

## 2. Aceite e testes
- [ ] Todas as tasks `[x]` (ou justificativa explícita)
- [ ] Cada `CA-XX` com evidência (teste/saída)
- [ ] Suíte e linters sem regressão

## 3. Documentação
- [ ] spec/plan refletem decisões e exceções de Whitelist
- [ ] `Status: Done` em `spec.md`
- [ ] `handoff.md` sem pendências (`update_handoff.py`)

## 4. Git, versão e PR
- [ ] Commits `<tipo>(<id>): ... [T-XX]`
- [ ] Branch atualizado com a base, sem conflitos
- [ ] CI verde (Whitelist + handoff)
- [ ] Versão SemVer 2.0.0 decidida e `CHANGELOG.md` atualizado (se aplicável)

Comando único:
```
git status --short && git diff --name-only origin/main...HEAD && git log origin/main..HEAD --oneline
```
