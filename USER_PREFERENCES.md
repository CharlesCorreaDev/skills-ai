# User Identity & Attribution Preferences
- **Author / Developer Attribution**: O autor de todos os projetos e skills deve ser sempre referenciado estritamente como **Charles Corrêa**.
- **Exceção Exclusiva de RPG / VTT**: As **únicas** skills autorizadas a referenciar o autor como **GM Charles Corrêa** (Game Master) são:
  1. `master-of-gravewright` (Gravewright VTT)
  2. `master-of-foundryvtt` (Foundry VTT)
- Todas as demais skills (ex.: `skill-builder`, `reverse-engineering-pro`, `code-mode-builder`, `docker-master`, `php-dev-expert`, `python-dev-expert`, etc.), documentações, scripts e manuais técnicos devem usar impreterivelmente **Charles Corrêa** sem o prefixo "GM".

# Hardware Resource Cap (35% Strict Limit — Todos os Projetos)
- **Abrangência Global:** Esta regra vale **para toda e qualquer tarefa, seja neste ou em qualquer outro projeto/repositório**.
- **Baseline Medida desta Máquina:** CPU `Intel(R) Core(TM) i5-10400 @ 2.90GHz` (`6` núcleos físicos / `12` threads lógicas) · RAM Total `15.65 GB` (`16027 MB`).
- **Teto Máximo Obrigatório (35%):** máximo **4 workers/threads/subagentes/janelas simultâneas** (`floor(12 × 0.35) = 4`) e **5.48 GB (`5609 MB`)** de RAM combinada.
- **Regra Universal (Qualquer Máquina):** antes de executar paralelismo, builds, subagentes ou lotes CLI, calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`; nunca abra múltiplas janelas/processos irrestritos em paralelo (processe sequencialmente ou em lotes `<= max_workers`).
