# User Identity & Attribution Preferences
- **Author / Developer Attribution**: O autor de todos os projetos e skills deve ser sempre referenciado estritamente como **Charles Corrêa**.
- **Exceção Exclusiva de RPG / VTT**: As **únicas** skills autorizadas a referenciar o autor como **GM Charles Corrêa** (Game Master) são:
  1. `master-of-gravewright` (Gravewright VTT)
  2. `master-of-foundryvtt` (Foundry VTT)
- Todas as demais skills (ex.: `skill-builder`, `reverse-engineering-pro`, `code-mode-builder`, `docker-master`, `php-dev-expert`, `python-dev-expert`, etc.), documentações, scripts e manuais técnicos devem usar impreterivelmente **Charles Corrêa** sem o prefixo "GM".

# Hardware Resource Cap (35% Strict Limit — Todos os Projetos)
- **Abrangência Global:** Esta regra vale **para toda e qualquer tarefa, neste ou em qualquer outro projeto/repositório**.
- **Detecção Dinâmica Obrigatória (Qualquer Máquina / OS):** Antes de executar paralelismo, builds, subagentes ou lotes CLI, inspecione CPU lógica e RAM total do host atual (Linux: `nproc` + `free -m`; macOS: `sysctl -n hw.ncpu hw.memsize`; Windows: `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize`) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Regra Anti-OOM:** Nunca abra múltiplas janelas/processos irrestritos em paralelo (processe sequencialmente em 1 processo ou em lotes `<= max_workers`, aplicando `-j<max_workers>`, `GOMAXPROCS=<max_workers>` e `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
