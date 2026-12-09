# Publicação Open-Source de Agent Skills (`skills.sh` & Vercel Agent Skills)

> **Autor:** Charles Corrêa · **Versão:** `1.6.0-beta`  
> **Fonte Oficial:** [Vercel — Agent Skills: Creating, Installing, and Sharing Reusable Agent Context](https://vercel.com/kb/guide/agent-skills-creating-installing-and-sharing-reusable-agent-context) · [skills.sh](https://skills.sh/)

---

## 1. Como Funciona a Publicação no Ecossistema `skills.sh`

No ecossistema aberto **Agent Skills** (`agentskills.io` + `vercel-labs/skills`), **não existe formulário burocrático nem aprovação manual** para publicar uma skill open-source para todo mundo usar:

1. **Estruture a pasta da skill seguindo o padrão aberto:**
   ```text
   minha-skill/
   ├── SKILL.md        # Obrigatório: frontmatter (name, description) + instruções
   ├── README.md       # Documentação + seção ## Instalação / Installation (Linux/macOS/Windows)
   ├── VERSION         # SemVer 2.0.0 (ex.: 1.0.0)
   ├── CHANGELOG.md    # Keep a Changelog
   ├── scripts/        # Opcional: scripts determinísticos
   ├── references/     # Opcional: guias modulares (Progressive Disclosure)
   └── templates/      # Opcional: modelos/configs
   ```
2. **Valide antes de publicar:**
   ```bash
   python scripts/validate_skill.py <pasta-da-skill> --strict
   ```
3. **Publique em um repositório público no GitHub** (com `LICENSE` open-source, ex.: `MIT` ou `Apache-2.0`, e **zero** credenciais/tokens/dados privados).
4. **Torne instalável com 1 comando (`npx skills`):**
   ```bash
   # Instalar todas as skills do repositório
   npx skills add <owner>/<repo>

   # Instalar uma skill específica globalmente para todos os agentes
   npx skills add <owner>/<repo> --skill <nome-da-skill> -g -a '*' -y

   # Apenas listar as skills detectadas no repositório
   npx skills add <owner>/<repo> --list
   ```
5. **Indexação Automática no Diretório `skills.sh`:**
   - Quando você ou outros usuários executam `npx skills add <owner>/<repo>` (sem desabilitar telemetria), o diretório público **[skills.sh](https://skills.sh/)** detecta, indexa e ranqueia automaticamente as skills do repositório público!
   - Equipes também podem versionar dependências de skills no projeto via **`skills-lock.json`** (`npx skills experimental_install`).

---

## 2. Comandos Essenciais da CLI `skills` (`vercel-labs/skills`)

| Ação | Comando |
| :--- | :--- |
| Criar esqueleto mínimo oficial | `npx skills init minha-skill` |
| Listar skills de um repositório | `npx skills add <owner>/<repo> --list` |
| Instalar todas para todos os agentes | `npx skills add <owner>/<repo> --all -y` |
| Instalar globalmente (`-g`) | `npx skills add <owner>/<repo> -g --skill <nome> -y` |
| Usar uma skill sem instalar | `npx skills use <owner>/<repo>@<nome>` |
| Buscar skills na comunidade | `npx skills find <palavra-chave>` |
| Atualizar skills instaladas | `npx skills update -g -y` |

---

## 3. Checklist Antes de Tornar Público

- [ ] `validate_skill.py --strict` retorna **`0 erro(s), 0 aviso(s)`**.
- [ ] `npx skills add <owner>/<repo> --list` lista a(s) skill(s) corretamente.
- [ ] Frontmatter tem apenas `name` (igual à pasta) e `description` clara (≤ 1024 chars, dizendo o que faz e quando usar).
- [ ] Nenhum segredo, API key, IP privado ou caminho local sensível está dentro dos arquivos.
- [ ] `LICENSE` (MIT/Apache-2.0) e `README.md` com instruções de instalação (`npx skills add ...`) presentes.
