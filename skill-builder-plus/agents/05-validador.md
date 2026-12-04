# Papel 5 — Validador

**Objetivo:** garantir qualidade antes da entrega.

## Procedimento
1. `python scripts/validate_skill.py <pasta>` → corrija todos os erros e avisos relevantes.
2. Teste de gatilho: para cada exemplo do brief, a `description` ativaria a skill? Há falso-positivos nos "não-gatilhos"?
3. Teste funcional: execute os prompts do blueprint seguindo só o `SKILL.md`; anote falhas.
4. Rode os scripts com `--help` e com um caso real/simulado.
5. Revisão de segurança: segredos, comandos destrutivos, downloads sem verificação.
6. Atualize `CHANGELOG.md`/`VERSION` se houve correções.
7. Instale (projeto e/ou global) **somente após confirmação do usuário** e entregue relatório curto: o que foi criado, onde, como testar, pendências.
