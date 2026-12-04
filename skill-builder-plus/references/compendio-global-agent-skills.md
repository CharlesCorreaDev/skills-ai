# Compêndio Global de Habilidades de Agentes (Agent Skills State-of-the-Art)

Este guia sintetiza as referências mais influentes da literatura contemporânea de Agent Skills (DataCamp 100+ Agent Skills, Maykon Oliveira / Medium, Powerdrill Bloom, YoDev Senior Skills, Kimi Productivity e Scientific Agent Skills K-Dense-AI), consolidando os padrões que regem a engenharia de skills de alto nível no ecossistema Skills AI.

---

## 1. O Salto Evolutivo: De Prompts Frágeis a Procedimentos Determinísticos

Como analisado por Maykon Oliveira e DataCamp, a inteligência artificial autônoma passou por três gerações:

```text
┌─────────────────────────┐     ┌─────────────────────────┐     ┌─────────────────────────────┐
│ 1ª Geração: Mega-Prompts│     │ 2ª Geração: Tool Calling│     │ 3ª Geração: Agent Skills    │
├─────────────────────────┤     ├─────────────────────────┤     ├─────────────────────────────┤
│ • Prompts de 5.000 tokens│ ──> │ • Centenas de schemas   │ ──> │ • Descoberta semântica leve │
│ • Lógica misturada      │     │ • Contexto sobrecarregado│     │ • Divulgação progressiva    │
│ • Frágil e não-auditável│     │ • Alucinações de chamada│     │ • Modularidade sob demanda  │
└─────────────────────────┘     └─────────────────────────┘     └─────────────────────────────┘
```

### O Princípio da Divulgação Progressiva (Progressive Disclosure)
O agente não deve carregar todo o código ou regras de uma só vez na janela de contexto:
1. **Fase 1 (Descoberta):** O agente lê apenas o `name` e a `description` concisa no YAML frontmatter de todas as skills disponíveis (consumo desprezível de tokens).
2. **Fase 2 (Ativação):** Ao identificar a intenção, carrega o `SKILL.md` (regras e mapa de navegação).
3. **Fase 3 (Execução Sob Demanda):** Acessa apenas os arquivos específicos de `references/`, `scripts/` ou `templates/` estritamente necessários para a etapa corrente.

---

## 2. A Taxonomia das 9 Áreas Críticas (DataCamp & Powerdrill)

Toda skill no ecossistema Skills AI se enquadra em uma ou mais categorias estratégicas:

| Categoria | Foco Operacional | Exemplos no Ecossistema |
| :--- | :--- | :--- |
| **1. Pesquisa & Investigação (Search & Research)** | Varredura profunda na web, raspagem e síntese sem ruídos. | `website-for-markdown`, `docs-for-skill` |
| **2. Orquestração de Código (Coding Copilots)** | Engenharia de software, refatoração e execução em lote. | `code-mode-builder`, `python-dev-expert` |
| **3. Git, PRs & Governança de Repositórios** | Conventional commits, reviews rigorosos e SemVer 2.0.0. | `commit-work`, `specs-prs-e-handoff` |
| **4. Cloud Ops, Infra & Free Tier** | Deploy automatizado em nuvens gratuitas e SSH resiliente. | `master-of-gravewright`, `docker-master` |
| **5. Ciência de Dados & Planilhas** | Automação de CSV/Excel, insights estatísticos e gráficos. | `scientific-agent-skills`, `data-analysis` |
| **6. Segurança, SAST & Hardening** | Bloqueio de CVEs de kernel, WAF e varredura de credenciais. | `reverse-engineering-pro` (Scanner), `security-kernel-runtimes` |
| **7. Comunicação & Mensageria** | Integração com gateways de SMS, bots e notificações. | `sms-legal`, `discord-notify` |
| **8. Gestão Pessoal & Segundo Cérebro (PKM)** | Memória episódica contínua, Notion e Markdown persistente. | `second-brain-plus` |
| **9. Design Impecável & Acessibilidade** | Anti-slop visual, neurodiversidade e tipografia de alto craft. | `bootstrap-ux-ui-plus`, `not-today-adhd`, `impeccable` |

---

## 3. Protocolos de Autonomia de Ponta a Ponta

### 3.1. Planejamento Fractal (Fractal Decomposition)
- Divide metas ambiciosas em camadas fractais auto-verificáveis.
- **Regra de Ouro:** Ataque primeiro os pontos de maior incerteza (*Spikes técnicos*) antes de estruturar as partes triviais.

### 3.2. Tabelas Anti-Racionalização (YoDev Senior AI)
- Bloqueia as 5 desculpas padrão dos modelos LLMs:
  - Não pular testes alegando ser protótipo.
  - Não aprovar código sem prova empírica no terminal (`GodMode`).
  - Não deixar stubs vazios (`// TODO`, `pass`).
  - Não negligenciar documentação bilíngue e README exaustivo.
  - Cobrir sempre casos de borda (*Edge Cases*).

### 3.3. Overnight Worker & Autonomia Prolongada
- Serializa checkpoints em disco para permitir que o agente continue trabalhos longos (ex: compilações de RPGs, varreduras de código legado, migrações de banco) sem travar a máquina e sem perder o estado mental da tarefa.

### 3.4. Skills Janitor (Curadoria e Higiene Contínua)
- Monitora a integridade das skills instaladas na máquina do usuário.
- Previne colisões semânticas de nomes e remove instruções obsoletas ou vulneráveis (ex: CVEs de Brotli Node 20, Pillow desatualizado, React2Shell).
