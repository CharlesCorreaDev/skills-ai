# Git Master 🌿 (v0.1.0-beta)
> *by Charles Corrêa* · [Português](README.md) · [Changelog](CHANGELOG.md)

A skill that turns the agent into a **Git** specialist (local and remote) to organize repositories with **SDD** (Spec-Driven Development), **SemVer 2.0.0** and **handoff**, aware of the **GitHub, GitLab, Bitbucket, Codeberg, Gitea and Forgejo** APIs and shipping 6 **MCP** servers.

## Why
Whitelist-bounded scope, verifiable tasks, continuity across AI sessions/machines, predictable versioning, and safe Git usage (destructive actions require confirmation).

## Team
Helena (orchestrator) · Rafael (local) · Beatriz (merge/rebase/conflicts) · Lucas (remote) · Marina (recovery) · Eduardo (specs) · Camila (Whitelist/CI) · Henrique (handoff) · Isabela (SemVer) · Gabriel (forges/MCP) · Sofia (web ingestion) · Thiago (audit) · Letícia (docs).

## Quick install
- Project: `.agents/skills/git-master/` · Global: `~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.cursor/skills/`, `~/.agents/skills/`.
- In the target repo: `python <skill>/scripts/install.py` (hook, AGENTS.md, CI, scripts).
- MCPs: copy `templates/mcp-config.json`, replace `<SKILL>`, export tokens.

## Prompt examples
- "Create a fix spec for the PIX webhook timeout" → `new_spec.py pix-webhook-timeout fix --commit`.
- "Next version from commits since v1.2.3?" → `semver_bump.py --from-commits 1.2.3 --since v1.2.3`.
- "I squashed and lost a commit" → Marina: reflog/fsck.
- "List open PRs on Codeberg org/repo" → `codeberg_list_pull_requests`.
- "Resume spec 014" → read spec→plan→tasks→handoff + reconcile with Git.

## Scripts
`new_spec.py`, `update_handoff.py`, `check_whitelist.py`, `semver_bump.py`, `install.py`, `mcp/forge_*.py`.

## References
See `references/` (command catalog, conflicts/recovery, common errors, SDD, whitelist/hooks/CI, handoff, SemVer, forge APIs, web ingestion, closing checklist, sources). Official docs: https://git-scm.com/ · https://semver.org/

## Unhandled cases`nThe agent files an automatic issue on the skill repository (secret redaction, dedupe, local queue). Disable with `GIT_MASTER_NO_ISSUES=1`. See `references/issues-automaticos.md`.`n`n## Beta status
MCPs: no pagination, no merge/close actions. Requires Python 3.9+ and Git.
