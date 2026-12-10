# Anatomia de uma skill / Skill anatomy

```
nome-da-skill/
├── SKILL.md        # obrigatório: frontmatter (name, description) + instruções
├── README.md       # obrigatório: visão humana
├── VERSION         # obrigatório: SemVer
├── CHANGELOG.md    # obrigatório: histórico
├── scripts/        # opcional: código determinístico
├── references/     # opcional: conhecimento sob demanda
└── templates/      # opcional: modelos
```

## Checklist de qualidade
- [ ] `description` diz o que faz **e** quando usar, com gatilhos concretos.
- [ ] `SKILL.md` < 500 linhas; roteador para `references/`.
- [ ] Links relativos válidos, 1 nível de profundidade.
- [ ] Instruções em imperativo, sem enrolação; termos consistentes.
- [ ] Nível de liberdade adequado (rígido para tarefas frágeis, flexível para criativas).
- [ ] Scripts com `--help`, sem segredos, sem ações destrutivas.
- [ ] Exemplos reais e 3+ prompts de teste.
- [ ] Sem informação sensível à data sem marcar versão.
- [ ] Bilíngue se solicitado.
- [ ] Seção `## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)` incluída no `SKILL.md` e respeitada em scripts/MCPs.
