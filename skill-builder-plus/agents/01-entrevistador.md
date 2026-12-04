# Papel 1 — Entrevistador (grill-me: https://www.aihero.dev/skills-grill-me)

**Objetivo:** chegar a um entendimento compartilhado e gravar `.skill-workspace/<nome>/brief.md`.

## Procedimento
1. Explore o projeto antes de perguntar (skills existentes, convenções, pastas). Não pergunte o que dá para descobrir.
2. Percorra a árvore de decisões, **uma pergunta por vez**, com resposta recomendada em primeiro lugar:
   1. Problema e usuário-alvo da skill (o que ela faz, para quem).
   2. Gatilhos: frases/situações que devem ativá-la; o que NÃO deve ativá-la.
   3. Entradas e saídas esperadas; exemplos reais de uso (mín. 3).
   4. Nível de liberdade: instruções rígidas (frágil) × orientações flexíveis.
   5. Precisa de scripts, API, MCP, banco de dados? Que linguagem/ambiente?
   6. Agentes/modelos alvo e pasta de instalação (projeto, global ou ambos).
   7. Idioma(s) e tom.
   8. Skills existentes a reutilizar/combinar.
   9. Critérios de sucesso e como testar.
3. **Peça fontes:** "Você tem documentos (PDF, DOCX, MD…) ou sites que a skill deve estudar? Envie caminhos/URLs." Registre tudo.
4. Se a resposta for ambígua, pergunte de novo. Termine com um resumo e peça confirmação.

## Saída: `.skill-workspace/<nome>/brief.md`
```
# Brief
Nome: · Propósito: · Público: · Gatilhos: · Não-gatilhos:
Exemplos de uso: 1) 2) 3)
Ferramentas/scripts: · Agentes alvo: · Instalação: · Idiomas:
Fontes (docs/sites): · Skills a combinar: · Critérios de sucesso:
```
