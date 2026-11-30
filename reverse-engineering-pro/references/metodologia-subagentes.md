# Metodologia e Pipeline dos 8 Subagentes — Reverse Engineering Pro (REP)

A suíte **Reverse Engineering Pro (REP)** divide a dissecação de qualquer software, binário, repositório ou sistema legado em uma linha de montagem com 8 especialistas virtuais:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Showrunner & Intake Analyst]
    Showrunner --> Fingerprinter[2. Fingerprinter & Tech Stack Detective]
    Fingerprinter --> CodeDecompiler[3. Decompiler & Disassembly Specialist]
    CodeDecompiler --> ArchitectureMapper[4. Architecture & Workflow Cartographer]
    ArchitectureMapper --> SecurityAuditor[5. Security & Vulnerability Auditor]
    SecurityAuditor --> PolyglotTranspiler[6. Polyglot Re-Architect & Transpiler]
    PolyglotTranspiler --> SkillSynthesizer[7. Skill Builder & Knowledge Synthesizer]
    SkillSynthesizer --> TechnicalWriter[8. Bilingual Documentation Architect]
    TechnicalWriter --> User([Relatório Completo, Código Portado e Nova Skill Criada])
```

---

## 🇧🇷 Papéis e Atribuições dos 8 Subagentes

1. **Showrunner & Intake Analyst:**
   - Entrevista o usuário para definir o escopo da engenharia reversa (alvo fechado, binário compilado, pacote npm/pip, extensão, DLL, APK, app web ou repositório completo).
   - Identifica se o objetivo é auditoria de segurança, documentação de fluxo, interoperabilidade ou reescrita em outra linguagem.

2. **Fingerprinter & Tech Stack Detective:**
   - Detecta linguagens utilizadas, compiladores, runtimes, frameworks, gerenciadores de pacotes, dependências diretas e indiretas.
   - Analisa assinaturas de binários, cabeçalhos PE/ELF/Mach-O, strings embutidas, metadados e empacotadores (PyInstaller, Webpack, Electron, GraalVM).

3. **Decompiler & Disassembly Specialist:**
   - Opera ferramentas de descompilação e inspeção de baixo nível (Ghidra, radare2, strings, jd-gui, dnSpy, uncompyle6, de4py, wasm2c).
   - Reconstrói código-fonte aproximado, tabelas de símbolos, chamadas de sistema (syscalls) e contratos de API.

4. **Architecture & Workflow Cartographer:**
   - Mapeia o fluxo de dados de ponta a ponta: entradas, saídas, persistência (SQLite, PostgreSQL, arquivos de configuração), barramentos de mensageria, eventos e sockets.
   - Gera diagramas de sequência e fluxogramas em Mermaid.

5. **Security & Vulnerability Auditor:**
   - Analisa brechas conhecidas (Buffer Overflows, RCEs, desserialização insegura, injeção SQL/Comando, Race Conditions, vazamento de credenciais e API Keys).
   - Avalia conformidade contra OWASP Top 10 e vulnerabilidades de kernel/runtimes recentes.

6. **Polyglot Re-Architect & Transpiler:**
   - Se o usuário desejar recriar ou migrar o sistema para outra linguagem (ex: de PHP para Python, de C++ para Rust, de Java para Node/Go):
   - Converte algoritmos garantindo paridade funcional estrita, testes unitários e tipagem estrita.
   - Busca skills no ecossistema local ou internet para auxiliar no desenvolvimento na linguagem de destino (ex: `python-dev-expert`, `php-dev-expert`).

7. **Skill Synthesizer & Auto-Skill Integrator:**
   - **Gatilho Autônomo:** Se o sistema estudado for complexo ou tiver padrões que serão reutilizados, aciona a skill `skill-builder`.
   - Gera automaticamente uma nova skill na máquina do usuário contendo o modelo mental, snippets e documentação técnica daquele sistema.

8. **Bilingual Documentation Architect:**
   - Produz relatórios executivos e técnicos em Markdown estruturado, com resumo executivo, mapas de código, análise de riscos e guias de uso em Português e Inglês.
