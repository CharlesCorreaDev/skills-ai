import { z } from "zod";
import { computeResourceBudget, sanitizeText } from "./gate.js";
import { loadLedger, logError, logSuccess, searchMemory } from "./memory.js";

export interface DexterToolSpec {
  name: string;
  category: "resource" | "memory" | "orchestration";
  summary: string;
  mutates: boolean;
  inputSchema: z.ZodTypeAny;
  handler: (input: Record<string, unknown>) => Promise<unknown>;
}

const SUBAGENT_ROLES = [
  { id: "01-arquiteto-sdd", domain: "architecture,spec,sdd,graph,planning,n8n,workflow,mcp", file: "agents/01-arquiteto-sdd.md" },
  { id: "02-secops-auditor", domain: "security,owasp,audit,secrets,pentest,sast", file: "agents/02-secops-auditor.md" },
  { id: "03-ux-ui-design", domain: "ux,ui,design,frontend,accessibility,wcag,adhd,canva,hallmark,antialgorithm,artifacts", file: "agents/03-ux-ui-design.md" },
  { id: "04-engenharia-tdd-review", domain: "code,tdd,review,refactor,php,python,sql,git,webapp,terminal,zsh,powerskills", file: "agents/04-engenharia-tdd-review.md" },
  { id: "05-infra-iac-cloud", domain: "infra,cloud,docker,kubernetes,ssh,terraform,cloudflare,n8n,automation,discord,telegram", file: "agents/05-infra-iac-cloud.md" },
  { id: "06-pesquisa-produto-growth", domain: "research,docs,context7,product,seo,marketing,content,apis", file: "agents/06-pesquisa-produto-growth.md" },
  { id: "07-memoria-e-higiene", domain: "memory,cleanup,maintenance,issue,handoff,obsidian", file: "agents/07-memoria-e-higiene.md" },
];

const NonEmptyText = z.string().trim().min(1).max(2000);

export const DEXTER_TOOLS: DexterToolSpec[] = [
  {
    name: "dexter_resource_budget",
    category: "resource",
    summary: "Calcula dinamicamente o teto de 35% de CPU lógica (maxWorkers) e RAM (maxRamMb) da máquina atual.",
    mutates: false,
    inputSchema: z.object({}),
    handler: async () => computeResourceBudget(),
  },
  {
    name: "dexter_memory_search",
    category: "memory",
    summary: "Consulta sucessos e erros anteriores (com causa-raiz e solução) na memória episódica do Dexter.",
    mutates: false,
    inputSchema: z.object({ query: NonEmptyText }),
    handler: async (input) => searchMemory(String(input.query)),
  },
  {
    name: "dexter_memory_log_success",
    category: "memory",
    summary: "Registra um sucesso reutilizável na memória episódica (com redação de segredos).",
    mutates: true,
    inputSchema: z.object({
      task: NonEmptyText,
      approach: NonEmptyText,
      result: NonEmptyText,
    }),
    handler: async (input) =>
      logSuccess({
        task: String(input.task),
        approach: String(input.approach),
        result: String(input.result),
      }),
  },
  {
    name: "dexter_memory_log_error",
    category: "memory",
    summary: "Registra um erro, por que ocorreu (causa-raiz) e a solução aplicada para nunca repeti-lo.",
    mutates: true,
    inputSchema: z.object({
      task: NonEmptyText,
      error: NonEmptyText,
      rootCause: NonEmptyText,
      fix: NonEmptyText,
    }),
    handler: async (input) =>
      logError({
        task: String(input.task),
        error: String(input.error),
        rootCause: String(input.rootCause),
        fix: String(input.fix),
      }),
  },
  {
    name: "dexter_memory_stats",
    category: "memory",
    summary: "Retorna contagem de sucessos e erros registrados na memória do Dexter.",
    mutates: false,
    inputSchema: z.object({}),
    handler: async () => {
      const l = await loadLedger();
      return { successes: l.successes.length, errors: l.errors.length };
    },
  },
  {
    name: "dexter_plan_subagents",
    category: "orchestration",
    summary: "Seleciona os subagentes especializados do Dexter para uma tarefa respeitando o teto de 35% (maxWorkers).",
    mutates: false,
    inputSchema: z.object({ goal: NonEmptyText }),
    handler: async (input) => {
      const budget = computeResourceBudget();
      const cleanGoal = sanitizeText(String(input.goal));
      const q = cleanGoal.toLowerCase();
      const matched = SUBAGENT_ROLES.filter((r) =>
        r.domain.split(",").some((kw) => q.includes(kw))
      );
      const selected = matched.length ? matched : [SUBAGENT_ROLES[0], SUBAGENT_ROLES[3], SUBAGENT_ROLES[6]];
      return {
        goal: cleanGoal,
        maxConcurrentWorkers: budget.maxWorkers,
        maxRamMb: budget.maxRamMb,
        recommendedSubagents: selected.slice(0, budget.maxWorkers),
        alwaysFinishWith: SUBAGENT_ROLES[6],
      };
    },
  },
];

export function searchDexterCatalog(query?: string) {
  const q = (query ?? "").toLowerCase().trim();
  return DEXTER_TOOLS.filter(
    (t) =>
      !q ||
      t.name.toLowerCase().includes(q) ||
      t.category.toLowerCase().includes(q) ||
      t.summary.toLowerCase().includes(q)
  ).map((t) => ({ name: t.name, category: t.category, mutates: t.mutates, summary: t.summary }));
}

export function describeDexterTool(name: string) {
  const found = DEXTER_TOOLS.find((t) => t.name === name);
  if (!found) throw new Error(`Ferramenta '${name}' não encontrada.`);
  return { name: found.name, category: found.category, mutates: found.mutates, summary: found.summary };
}
