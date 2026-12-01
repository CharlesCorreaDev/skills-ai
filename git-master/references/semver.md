# SemVer 2.0.0 (Isabela)
Fontes: https://semver.org/lang/pt-BR/ · https://semver.org/ · https://semver.org/lang/es/ — Ferramenta: `scripts/semver_bump.py`.

## Resumo normativo / Normative summary
1. API pública declarada (docs/código) é pré-requisito. / A public API must be declared.
2. Versão `X.Y.Z` (MAJOR.MINOR.PATCH), inteiros não negativos, **sem zeros à esquerda**.
3. Versão lançada **nunca** é modificada; mudanças = nova versão. / Released versions are immutable.
4. `0.y.z`: desenvolvimento inicial; tudo pode mudar. `1.0.0` define a API pública estável.
5. **PATCH**: correções compatíveis. **MINOR**: funcionalidade compatível nova ou depreciação; pode incrementar por melhorias internas substanciais; zera PATCH. **MAJOR**: mudança incompatível; zera MINOR e PATCH.
6. **Pré-release**: `-` + identificadores `[0-9A-Za-z-]` separados por `.` (sem zeros à esquerda em numéricos): `1.0.0-alpha.1`, `1.0.0-rc.2`. Precede a versão normal.
7. **Build metadata**: `+` + identificadores; **ignorada na precedência**: `1.0.0+20130313144700`.
8. **Precedência**: compara MAJOR, MINOR, PATCH numericamente; pré-release < normal; identificadores numéricos comparados como inteiros, alfanuméricos em ordem ASCII, numérico < alfanumérico, conjunto maior > menor.
   `1.0.0-alpha < 1.0.0-alpha.1 < 1.0.0-alpha.beta < 1.0.0-beta < 1.0.0-beta.2 < 1.0.0-beta.11 < 1.0.0-rc.1 < 1.0.0`.
9. Regex oficial está em `semver_bump.py` (`SEMVER`).

## Mapeamento Conventional Commits → bump
`BREAKING CHANGE`/`!:` → MAJOR · `feat` → MINOR · `fix`/`perf` → PATCH · `docs/chore/test` → sem bump. Em `0.y.z`, breaking pode virar MINOR (aviso emitido).

## Release (com confirmação do usuário)
1. `python scripts/semver_bump.py --from-commits <atual> --since v<atual>` ou bump explícito.
2. Atualizar `VERSION`/manifest e `CHANGELOG.md` (Keep a Changelog: Added/Changed/Deprecated/Removed/Fixed/Security).
3. Commit `chore(release): vX.Y.Z` → `git tag -a vX.Y.Z -m "Release X.Y.Z"` → `git push origin vX.Y.Z` (só com autorização).
4. Tag no Git leva prefixo `v`; a versão em si não (`1.2.3`).
5. Rótulos: `alpha` → `beta` → `rc` (ex.: esta skill: `0.1.0-beta`).
