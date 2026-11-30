# Arquitetura dos 10 Subagentes — Reverse Engineering Pro (REP) 🕵️‍♂️🔬

A suíte **Reverse Engineering Pro (REP)** opera sob uma linha de montagem federada de 10 subagentes especializados, cobrindo desde a recepção e descompilação de código até a análise de segurança, fluxo de dados, transpilação poliglota e síntese em novas skills de IA.

```mermaid
flowchart TD
    User([Usuário / Alvo a Desconstruir]) --> Showrunner[1. Showrunner & Intake Analyst]
    Showrunner --> Fingerprinter[2. Fingerprinter & Tech Stack Detective]
    Fingerprinter --> CodeDecompiler[3. Decompiler & Disassembly Specialist]
    CodeDecompiler --> ArchitectureMapper[4. Architecture & Workflow Cartographer]
    ArchitectureMapper --> DataFlowTracer[5. Data Flow & Protocol Tracer]
    DataFlowTracer --> SecurityAuditor[6. Security, CVE & Hardening Auditor]
    SecurityAuditor --> PolyglotTranspiler[7. Polyglot Re-Architect & Transpiler]
    PolyglotTranspiler --> QAEvaluator[8. Functional Parity & QA Evaluator]
    QAEvaluator --> SkillSynthesizer[9. Skill Builder & Knowledge Synthesizer]
    SkillSynthesizer --> TechnicalWriter[10. Bilingual Documentation Architect]
    TechnicalWriter --> User([Relatório Completo, Código Modernizado e Nova Skill Criada])
```

---

## 🇧🇷 Papéis e Atribuições Detalhadas dos 10 Subagentes

1. **Showrunner & Intake Analyst:**
   - Entrevista o usuário através de perguntas estratégicas (`grill-me`) para delimitar o alvo: repositório git, pasta de fontes, binário compilado, pacote npm/pip/gem, extensão de navegador, APK ou firmware.
   - Define o objetivo: engenharia reversa para documentação, auditoria de segurança (pentest/SAST), modernização legada ou porte para outra stack.

2. **Fingerprinter & Tech Stack Detective:**
   - Executa o scanner automático `scripts/scan_target.py`.
   - Analisa assinaturas mágicas de arquivos (`magic bytes`), cabeçalhos binários (ELF, PE, Mach-O), manifestos (`package.json`, `pyproject.toml`, `composer.json`, `Cargo.toml`, `go.mod`).
   - Identifica versões exatas de compiladores, empacotadores (Webpack, Vite, PyInstaller, Electron) e dependências de terceiros.

3. **Decompiler & Disassembly Specialist:**
   - Domina a engenharia de descompilação e análise estática de código fechado:
     - Java/Kotlin: `jadx`, `jd-gui`
     - .NET/C#: `ILspy`, `dnSpy`
     - Python compilado (.pyc): `uncompyle6`, `decompyle++`
     - Binários C/C++/Rust: `Ghidra`, `radare2`, `strings`, `objdump`
     - WebAssembly: `wasm2c`, `wasm-decompile`
   - Reconstrói árvores sintáticas (AST), desofusca variáveis renomeadas e reconstitui contratos de classes e métodos.

4. **Architecture & Workflow Cartographer:**
   - Mapeia o padrão arquitetural predominante: MVC, Clean Architecture, Microserviços, Event-Driven, ECS ou Monólito.
   - Gera diagramas de fluxo de trabalho e hierarquia de módulos em Mermaid para documentar as decisões estruturais.

5. **Data Flow & Protocol Tracer:**
   - Rastreia o ciclo de vida dos dados desde o ponto de entrada (HTTP request, WebSocket, CLI argument, fila de mensagens) até a persistência (banco de dados, cache, arquivos de estado).
   - Mapeia esquemas de serialização de dados (JSON, Protocol Buffers, MessagePack, XML) e formatos de payload.

6. **Security, CVE & Hardening Auditor:**
   - Conduz análise profunda de vulnerabilidades estáticas (SAST) e dinâmicas:
     - Identificação de credenciais, chaves privadas e tokens de API embutidos.
     - Checagem contra CVEs críticas de runtime (Node.js Broccoli2Shell, Python Pillow EPS, PHP2Shell, Next.js React2Shell).
     - Checagem de vulnerabilidades clássicas: injeção de comando/SQL, SSRF, desserialização insegura, race conditions e estouro de buffer.

7. **Polyglot Re-Architect & Transpiler:**
   - Se o usuário desejar recriar ou migrar o sistema para uma linguagem de sua preferência:
   - Converte algoritmos garantindo paridade funcional estrita, aproveitando os recursos modernos da linguagem de destino.
   - Aciona as skills especializadas do ecossistema local (ex: `python-dev-expert`, `php-dev-expert`, `bootstrap-ux-ui-plus`, `mcp-builder`). Se a tecnologia não tiver skill instalada, pesquisa na internet ou aciona o `Skill Builder`.

8. **Functional Parity & QA Evaluator:**
   - Cria suítes de testes unitários e de integração para validar se a versão recriada produz exatamente os mesmos resultados, respostas de API e saídas que o sistema original.

9. **Skill Builder & Knowledge Synthesizer (Auto-Skill Gate):**
   - **Gatilho de Automação:** Transforma toda a base de conhecimento aprendida durante a engenharia reversa em uma nova skill permanente, instalando-a via `skill-builder` para que qualquer agente possa operar o sistema no futuro sem redescobri-lo do zero.

10. **Bilingual Documentation Architect:**
    - Elabora relatórios executivos completos, manuais técnicos de API e documentação passo a passo em formato Markdown bilíngue (Português PT-BR e Inglês EN).
