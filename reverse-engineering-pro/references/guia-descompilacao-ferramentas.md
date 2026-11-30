# Metodologia de Descompilação e Ferramental Técnico — REP

Este guia técnico reúne os procedimentos operacionais e ferramentas recomendadas para descompilação, análise estática e engenharia reversa de acordo com o tipo de alvo:

---

## 1. Matriz de Ferramentas por Tipo de Alvo

| Tipo de Binário / Código | Ferramentas Recomendadas | Procedimento Operacional |
| :--- | :--- | :--- |
| **Executáveis Nativos (ELF / PE / Mach-O)** | `Ghidra`, `radare2`, `objdump`, `strings` | 1. Extrair strings legíveis com `strings -a`.<br>2. Identificar seções e símbolos com `objdump -x`.<br>3. Descompilar funções em C com Ghidra headless. |
| **Pacotes Python Compilados (`.pyc` / PyInstaller)** | `pyinstaller-extractor`, `decompyle++`, `uncompyle6` | 1. Extrair o arquivo com `pycdc` ou `pyinstxtractor.py`.<br>2. Reconstruir arquivos `.py` a partir do bytecode. |
| **Aplicações Java / Kotlin / Android (`.jar` / `.apk`)** | `jadx`, `jd-gui`, `apktool` | 1. Descompactar recursos com `apktool d app.apk`.<br>2. Descompilar bytecode DEX/JVM em classes Java com `jadx -d out/ app.apk`. |
| **Binários .NET / C# (`.dll` / `.exe`)** | `ILSpy CLI`, `dnSpy`, `dotPeek` | 1. Inspecionar metadados de assemblies com ILSpy.<br>2. Exportar projeto C# equivalente. |
| **JavaScript / Webpack / Bundles Minificados** | `source-map-unpacker`, `prettier`, `terser` | 1. Buscar `.map` associado para restaurar fontes originais.<br>2. Formatar e desofuscar nomes de variáveis com AST parser. |
| **WebAssembly (`.wasm`)** | `wasm2wat`, `wasm2c`, `wasm-decompile` | 1. Converter binário WASM para texto WebAssembly (WAT) com `wasm2wat`.<br>2. Mapear chamadas de importação e exportação de memória. |

---

## 2. Checklist de Descoberta de Arquitetura

1. **Camada de Entrada (Inbound Ports & APIs):**
   - O sistema escuta conexões de rede? Quais portas e protocolos (HTTP, WebSockets, gRPC, TCP cru)?
   - Existem rotas RESTful ou endpoints GraphQL documentados ou inferidos?

2. **Camada de Lógica de Negócios (Domain Logic):**
   - Quais são as entidades principais (atores, usuários, transações, mensagens)?
   - Onde residem os validadores de entrada e processamento de regras?

3. **Camada de Persistência (Storage & Data):**
   - Utiliza bancos de dados relacionais (PostgreSQL, MySQL, SQLite) ou NoSQL (MongoDB, Redis, LevelDB)?
   - Como os arquivos de configuração são lidos (`.env`, `config.json`, registros)?

4. **Camada de Segurança & Autorização:**
   - Como as requisições são autenticadas (JWT, Sessões com cookies, API Keys)?
   - Há controle de permissões por perfil (RBAC) ou verificação de mesma origem (CORS, CSRF)?
