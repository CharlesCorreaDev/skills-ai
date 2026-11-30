# Guia de Transpilação Poliglota e Modernização de Código — REP

Este guia orienta o subagente **Polyglot Re-Architect & Transpiler** quando o usuário solicita recriar ou migrar um sistema estudado para outra linguagem de programação.

---

## 1. Mapeamento de Paradigmas entre Linguagens

| Linguagem de Origem | Linguagem de Destino | Padrão Recomendado | Skill Companheira a Acionar |
| :--- | :--- | :--- | :--- |
| **PHP Legado (v5/v7)** | **Python 3.12+ (FastAPI)** | Converter rotas em endpoints assíncronos com validação via Pydantic v2 e SQLAlchemy 2.0. | `python-dev-expert` |
| **PHP Legado (v5/v7)** | **PHP 8.4+ Moderno** | Refatorar para arquitetura limpa com tipagem estrita, enums, atributos nativos e Flight PHP. | `php-dev-expert`, `flightphp` |
| **Node.js / Express** | **Python (FastAPI / Starlette)** | Mapear middlewares assíncronos e Channels WebSockets equivalentes. | `python-dev-expert` |
| **C / C++ Monolítico** | **Rust 2021+** | Eliminar ponteiros brutos (`unsafe`), substituindo por gerenciamento seguro de posse (*ownership/borrow checker*). | Acionar busca web ou criar via `skill-builder` |
| **Python Script Legado** | **Node.js / TypeScript 5+** | Estruturar em ES Modules limpos com tipos estritos e empacotamento com Vite/Rollup. | `code-mode-builder` |
| **Monólito Desktop** | **Microserviço Containerizado** | Criar Dockerfile multistage leve e orquestração Docker Compose / Podman. | `docker-master` |

---

## 2. Protocolo de Transpilação Segura (Step-by-Step)

1. **Extração da Especificação de Contrato (API Spec):**
   - Antes de escrever uma linha de código na nova linguagem, documente todas as entradas esperadas (tipos, tamanhos, parâmetros obrigatórios) e as saídas correspondentes.
2. **Criação de Testes de Paridade (Golden Master Tests):**
   - Execute o sistema original com casos de teste representativos e registre as respostas geradas (*snapshots*).
3. **Scaffolding da Nova Aplicação:**
   - Crie a estrutura modular limpa utilizando os padrões mais modernos da linguagem de destino.
4. **Implementação da Lógica de Negócios:**
   - Transcreva os algoritmos eliminando débitos técnicos, funções obsoletas ou vulnerabilidades herdadas do código legado.
5. **Verificação dos Golden Master Tests:**
   - Execute a nova aplicação contra os mesmos casos de teste para comprovar paridade funcional de 100%.
