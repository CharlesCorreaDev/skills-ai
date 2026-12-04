# Heurísticas Avançadas de Produtividade, Autonomia e Blindagem de Skills

Este documento integra os 5 pilares fundamentais da nova geração de skills de agentes autônomos (Kimi.ai, YoDev Senior Skills, DataCamp, Powerdrill e Scientific Agent Skills) ao motor do **Skill Builder**:

---

## 1. 🌀 Decomposição & Planejamento Verificável (Fractal Planning)

O modelo de planejamento fractal divide objetivos complexos de forma recursiva em tarefas que produzem evidências verificáveis antes de prosseguir:

```mermaid
flowchart TD
    Goal([Meta Complexa]) --> UncertaintyFilter[1. Mapeamento de Incertezas Críticas]
    UncertaintyFilter --> Spike[2. Teste Spike no Ponto Mais Frágil]
    Spike -->|Validado| Subtasks[3. Decomposição Fractal em Micro-Entregas]
    Spike -->|Falhou| Replan[Reavaliação e Pivô do Plano]
    Replan --> Spike
    Subtasks --> Verify[4. Verificação com Evidência Objetiva no Terminal]
    Verify --> NextStage([Próxima Camada Fractal])
```

- **Ataque Primeiro à Incerteza (Risk-First Spike):** Se uma skill precisa integrar uma biblioteca externa ou API desconhecida, a primeira subtarefa não é escrever 500 linhas de código, mas rodar um script mínimo de 5 linhas testando a conexão/importação.
- **Critério de Saída Fractal:** Cada etapa deve produzir uma evidência incontestável (arquivo gerado, teste passando, comando com exit code 0).

---

## 2. 🛡️ Tabela Anti-Racionalização (Anti-Shortcut & Anti-Slop Matrix)

Os modelos LLM possuem tendências probabilísticas naturais de pegar atalhos ("racionalizar desculpas") quando enfrentam atritos cognitivos ou tarefas longas. Toda skill criada pelo **Skill Builder** deve incluir ou referenciar a matriz anti-atalho:

| Desculpa Típica do LLM (Racionalização) | Bloqueio Canônico Obrigatório (Fast Gate) | Comportamento Exigido |
| :--- | :--- | :--- |
| *"Isso é apenas um protótipo, não precisa de testes agora."* | **Gate TDD/GodMode:** Nenhum código é considerado pronto sem teste automatizado. | Escrever o teste unitário antes ou junto com o código. |
| *"O código parece correto conceitualmente, podemos prosseguir."* | **Gate Terminal Proof:** Suposição não é evidência. | Executar o código no terminal e inspecionar a saída real. |
| *"Vou deixar a implementação desse método como exercício/TODO."* | **Gate Anti-Stub:** É proibido deixar stubs vazios (`pass`, `// TODO`, `throw NotImplemented`). | Implementar a lógica completa ou falhar explicitamente com erro descritivo. |
| *"A documentação pode ser feita depois."* | **Gate Bilíngue Contínuo:** Código sem docs viola a entrega. | Gerar o `README.md` e referências em PT-BR e EN no mesmo turno. |
| *"O usuário não pediu testes de borda, então não preciso testar."* | **Gate Edge-Case Verification:** Testar valores nulos, arrays vazios, strings gigantes e caracteres especiais. | Cobrir pelo menos 2 casos de borda além do caminho feliz (*happy path*). |

---

## 3. 🌙 Execução Assíncrona & Autonomia (Overnight Worker Protocol)

Inspirado no padrão `overnight-worker`, permite que o agente execute missões de longo fôlego com checkpoints de segurança sem travar o usuário ou perder o progresso:

1. **Estado Serializado em Disco:** Toda missão longa grava seu progresso em `.checkpoint.json` ou `state.md`. Se o contexto estourar ou a sessão reiniciar, o agente retoma do último checkpoint aprovado.
2. **Subtarefas Atômicas com Handoff:** Cada fase de execução gera um artefato de handoff compacto (resumo do que foi feito, o que falta, e decisões tomadas).
3. **Budget de Execução:** Define limites claros de tentativas (ex: no máximo 3 tentativas de autocorreção em um teste antes de pausar e solicitar intervenção humana).

---

## 4. 🧹 Curadoria e Manutenção Contínua (Skills Janitor Protocol)

Evita a entropia e conflito entre dezenas de skills instaladas na máquina do usuário:

1. **Anti-Colisão de Nomes e Triggers:** O `Skill Builder` verifica se a nova skill tem gatilhos conflitantes com skills existentes no diretório `~/.gemini/config/skills/` ou `d:\ProjetosPHP\Repositórios-teste\Skills\`.
2. **Auditoria de Instruções Obsoletas:** Identifica skills antigas com ferramentas depreciadas ou bibliotecas vulneráveis (ex: Node 20 EOL, Pillow < 13, Next.js com React2Shell).
3. **Consolidação de Redundâncias:** Se duas skills realizam tarefas muito semelhantes, sugere fundi-las em uma única suíte modular com carregamento sob demanda.
