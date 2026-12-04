# Guia prático: quem vê o quê (dashboards + RLS) / Access control guide

Cenário-alvo: *"o usuário X só vê dashboards da região Sul; pode ver Vendas, mas não Faturamento; e dentro de Vendas só enxerga as linhas da filial dele."*

Fontes: `docs-ptbr/admin-docs/security/security.md`, `admin-docs/configuration/feature-flags.md`, `api/receitas.md` (§7), `api/referencia/row-level-security.md`.

## 1. Entenda as 3 camadas (cada uma resolve um problema diferente)

| Camada | Pergunta que responde | Mecanismo | Onde configurar |
|---|---|---|---|
| **A. Quais datasets (tabelas) o usuário acessa** | "Pode ver Faturamento?" | Permissões `datasource access` num **papel (Role)** | Security → List Roles |
| **B. Quais dashboards/gráficos ele vê** | "Vê este dashboard específico?" | **Viewers por sujeito** (`ENABLE_VIEWERS`) — ou `DASHBOARD_RBAC` em versões antigas | Propriedades do dashboard |
| **C. Quais linhas ele vê** | "Só a região Sul?" | **RLS** (Row Level Security): cláusula SQL aplicada ao dataset | Security → Row Level Security |

> RLS **não** esconde dashboards: ela filtra **linhas de datasets**. Para esconder o dashboard de Faturamento, use A e/ou B.

Regra de ouro: **separe papéis de capacidade (Gamma, sql_lab) de grupos de pertencimento (Sul, Financeiro)**. A documentação recomenda **Grupos** (e Usuários) para dar acesso a recursos; papéis ficam para "pode ler dashboard / escrever gráfico".

## 2. Passo a passo recomendado

### Passo 0 — Pré-requisitos
- Usuários comuns com **somente o papel Gamma** (Admin/Alpha têm acesso a todas as fontes e, como não estão nas regras de RLS, enxergam tudo).
- Crie **Grupos** no FAB por perfil/região: `regiao_sul`, `regiao_sudeste`, `financeiro`, `comercial`.

### Passo 1 — Camada A: liberar só os datasets certos (por papel)
1. Security → List Roles → **+** → nome `acesso_vendas`.
2. Em *Permissions*, adicione `datasource access on [banco].[vendas]` (digite o nome da tabela). **Não** adicione `faturamento`.
3. Crie `acesso_faturamento` só com o dataset de faturamento e atribua apenas ao pessoal do financeiro.
4. Atribua o papel Gamma **+** o(s) papel(éis) de dataset ao usuário.
- Sem acesso ao dataset, o dashboard de Faturamento **não aparece** (acesso baseado em datasets) e abrir o link direto dá erro de acesso negado. Opcional: `PERMISSION_INSTRUCTIONS_LINK` mostra link de "pedir acesso".

### Passo 2 — Camada B: dashboard específico por grupo (opcional, mais fino)
1. `superset_config.py`: `FEATURE_FLAGS = {"ENABLE_VIEWERS": True}` (em versões antigas: `DASHBOARD_RBAC`).
2. Abra o dashboard → Propriedades → **Viewers** → adicione o grupo (ex.: `regiao_sul`) e **publique** o dashboard.
3. Com lista de viewers não vazia, **só** editores e viewers acessam (além da regra de dataset). `ASSIGN_CREATOR_GROUPS_AS_VIEWERS` compartilha automaticamente com os grupos do criador.
- Use quando dois dashboards usam o **mesmo dataset** mas têm públicos diferentes.

### Passo 3 — Camada C: RLS por região/filial
Dataset `vendas` com coluna `regiao`.

**Pela UI:** Security → Row Level Security → **+**:
| Campo | Valor |
|---|---|
| Name | `Vendas - Sul` |
| Filter type | `Regular` |
| Tables | `vendas` |
| Subjects (Groups/Roles/Users) | grupo `regiao_sul` |
| Clause | `regiao = 'SUL'` |
| Group key | `regiao` |

Repita para `Sudeste` etc. (mesmo `group_key`).

**Pela API** (veja `scripts/superset_client.py`):
```bash
python scripts/superset_client.py POST /api/v1/rowlevelsecurity/ --json '{
  "name": "Vendas - Sul", "filter_type": "Regular",
  "tables": [42], "subjects": [7],
  "clause": "regiao = '\''SUL'\''", "group_key": "regiao"
}'
```
(`subjects` em versões novas; em versões antigas o campo é `roles`. Confira `GET /api/v1/rowlevelsecurity/_info`.)

### Semântica de `Regular` × `Base` e `group_key`
- **Regular:** aplica o filtro **a quem está** em *Subjects*. Quem não está em nenhuma regra Regular **vê tudo** do dataset → combine com a camada A.
- **Base:** aplica a **todos, exceto** quem está em *Subjects*. É o modo "negar por padrão": ex.: Base `1 = 0` com exceção para `diretoria` → só a diretoria enxerga linhas.
- Mesmo `group_key` → regras combinadas com **OR** (usuário em Sul **e** Sudeste vê as duas regiões). `group_key` diferentes → **AND**.
- A cláusula é SQL puro (WHERE) e aceita Jinja, ex.: `regiao = '{{ current_username() }}'` ou macros de usuário — valide em ambiente de teste.

## 3. Receita completa para o exemplo

| Objetivo | Configuração |
|---|---|
| Maria só vê **Vendas** da **Sul**, não vê Faturamento | Gamma + papel `acesso_vendas`; grupo `regiao_sul`; RLS Regular `regiao='SUL'` em `vendas` para `regiao_sul` |
| João vê **Vendas** (todas as regiões) | Gamma + `acesso_vendas`; sem RLS para ele **ou** RLS Base com exceção |
| Ana (financeiro) vê **Faturamento** | Gamma + `acesso_faturamento`; grupo `financeiro` como Viewer do dashboard |
| Dois dashboards, mesmo dataset, públicos diferentes | Camada B (Viewers por grupo) |
| Portal externo / cliente final | Embedded + **guest token** com `rls: [{"clause": "cliente_id = 123"}]` (`api/receitas.md` §6, `user-docs/using-superset/embedding.md`) |

## 4. Armadilhas (leia antes de entregar)
1. **Admin e Alpha acessam todos os datasets e só sofrem RLS se estiverem nos *Subjects* de uma regra** (regra Base os afeta a menos que sejam exceção). Teste sempre com um usuário Gamma real.
2. **SQL Lab:** por padrão a RLS **não** vale no SQL Lab. `RLS_IN_SQLLAB=True` existe mas pode quebrar consultas ou ser contornado — o doc manda usar com cuidado. Alternativa segura: **não dar o papel `sql_lab`** a usuários restritos.
3. **Dataset sem regra = sem filtro.** Para "negar por padrão" use regra `Base`.
4. **Datasets baseados em SQL/virtuais:** RLS é aplicada às tabelas referenciadas; confira que o dataset virtual não contorna a coluna filtrada.
5. **Cache:** resultados são cacheados por consulta já com a cláusula de RLS; ao alterar regras, valide com usuários diferentes e, se preciso, invalide o cache (`api/referencia/cacherestapi.md`).
6. **Papéis sincronizados:** `superset init` sobrescreve permissões dos papéis nativos (Admin, Alpha, Gamma, sql_lab, Public). Crie **papéis próprios** (`acesso_vendas`) em vez de editar Gamma.
7. **Usuários anônimos:** papel `Public` + datasets explícitos; evite para dados sensíveis.
8. **Auditoria:** `GET /api/v1/log/` (`api/receitas.md` §9) para ver quem acessou o quê.
9. **Versões:** o doc local usa *subjects* e `ENABLE_VIEWERS`; versões anteriores usam `roles` e `DASHBOARD_RBAC`. Pergunte a versão antes de instruir.

## 5. Checklist de validação
- [ ] Usuário só com Gamma + papéis de dataset (sem Alpha/Admin/sql_lab).
- [ ] Dashboard de Faturamento não aparece na lista dele e o link direto retorna acesso negado.
- [ ] Vendas mostra só linhas da região dele (compare `COUNT(*)` com um Admin).
- [ ] Usuário em dois grupos regionais vê a união (mesmo `group_key`).
- [ ] Usuário sem regra alguma foi tratado (regra Base ou sem acesso ao dataset).
- [ ] Testado em chart, dashboard e export CSV.
